# Devirtualized pseudocode — chain driver_140451518

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140451518` |
| seed | `0x1c5f838fa16fab23` |
| insns_emulated | `3659` |
| expected_insns | `961` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a60` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 945 |
| raw mem_writes | 6338 |
| stmts after lifting | 2169 |
| constant-only writes before fold | 1020 |
| constant-only writes after fold  | 1020 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 505 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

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
   t18 = (v4117 ^ v4113)
   t19 = (v4119 * v4113)
   t20 = (v4130 >> 0x3c)
   t21 = (v4139 >> 0x20)
   t22 = (v4141 >> (zext<64>(extract<7:0>(v4132)) & 0x3f))
   t23 = (v4157 ^ v4155)
   t24 = (v4159 * v4155)
   t25 = (v4170 >> 0x3c)
   t26 = (v4179 >> 0x20)
   t27 = (v4181 >> (zext<64>(extract<7:0>(v4172)) & 0x3f))
   t28 = (v4148 ^ v4126)
   t29 = (v4195 * v4113)
   t30 = (v4188 ^ v4166)
   t31 = (v4206 * v4155)
   t32 = (v4213 ^ v4202)
   t33 = (v4224 + v4217)
   t34 = (v4236 ^ v4234)
   t35 = (v4238 * v4234)
   t36 = (v4249 >> 0x3c)
   t37 = (v4258 >> 0x20)
   t38 = (v4260 >> (zext<64>(extract<7:0>(v4251)) & 0x3f))
   t39 = (v4267 ^ v4245)
   t40 = (v4274 * v4234)
   t41 = (v4281 ^ v4202)
   t42 = (v4292 ^ v4285)
   t43 = (v4303 ^ v4301)
   t44 = (v4305 * v4301)
   t45 = (v4316 >> 0x3c)
   t46 = (v4325 >> 0x20)
   t47 = (v4327 >> (zext<64>(extract<7:0>(v4318)) & 0x3f))
   t48 = (v4334 ^ v4312)
   t49 = (v4341 * v4301)
   t50 = (v4348 ^ v4202)
   t51 = (v4359 ^ v4352)
   t52 = (v4361 | v4294)
   t53 = concat(0x0, ((v4380 == 1) ? 0x1 : 0x0))
   t54 = (v4386 ^ v4384)
   t55 = (v4388 * v4384)
   t56 = (v4399 >> 0x3c)
   t57 = (v4408 >> 0x20)
   t58 = (v4410 >> (zext<64>(extract<7:0>(v4401)) & 0x3f))
   t59 = (v4417 ^ v4395)
   t60 = (v4424 * v4384)
   t61 = (v4431 ^ v4202)
   t62 = concat(0x0, ((v4457 == 1) ? 0x1 : 0x0))
   t63 = (v4583 ^ v4581)
   t64 = (v4585 * v4581)
   t65 = (v4596 >> 0x3c)
   t66 = (v4605 >> 0x20)
   t67 = (v4607 >> (zext<64>(extract<7:0>(v4598)) & 0x3f))
   t68 = zext<?>(v4621)
   t69 = (v4614 ^ v4592)
   t70 = (v4642 * v4581)
   t71 = (v4655 ^ v4653)
   t72 = (v4657 * v4653)
   t73 = (v4668 >> 0x3c)
   t74 = (v4677 >> 0x20)
   t75 = (v4679 >> (zext<64>(extract<7:0>(v4670)) & 0x3f))
   t76 = (v4686 ^ v4664)
   t77 = (v4693 * v4653)
   t78 = (v4700 ^ v4649)
   t79 = (v4711 ^ v4704)
   t80 = (v4722 ^ v4720)
   t81 = (v4724 * v4720)
   t82 = (v4735 >> 0x3c)
   t83 = (v4744 >> 0x20)
   t84 = (v4746 >> (zext<64>(extract<7:0>(v4737)) & 0x3f))
   t85 = (v4753 ^ v4731)
   t86 = (v4760 * v4720)
   t87 = (v4767 ^ v4649)
   t88 = (v4778 ^ v4771)
   t89 = (v4226 * v4629)
   t90 = (v4804 - v4787)
   t91 = (v4780 | v4713)
   t92 = concat(extract<63:8>(v4629), ((v4836 == 1) ? 0x1 : 0x0))
   t93 = concat(extract<63:8>(v4629), (((v4836 == 1) ? 0x1 : 0x0) & 0x1))
   t94 = (v4871 ^ v4858)
   t95 = (v4873 * v4858)
   t96 = (v4884 >> 0x3c)
   t97 = (v4893 >> 0x20)
   t98 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
   t99 = (v4902 ^ v4880)
  t100 = (v4909 * v4858)
  t101 = (v4916 ^ v4649)
  t102 = (v4927 ^ v4920)
  t103 = concat(0x0, ((v4934 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v4952)
  t105 = zext<?>(v4955)
  t106 = (v4978 ^ v4976)
  t107 = (v4980 * v4976)
  t108 = (v4991 >> 0x3c)
  t109 = (v5000 >> 0x20)
  t110 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
  t111 = (v5009 ^ v4987)
  t112 = (v5016 * v4976)
  t113 = (v5023 ^ v4649)
  t114 = (v4827 + v4787)
  t115 = (v5053 - v5045)
  t116 = (v5063 + v5055)
  t117 = (v5065 * v4963)
  t118 = (v5113 + v5045)
  t119 = (v5296 - v5117)
  t120 = (v5509 - v5117)
  t121 = (v5511 - v5319)
  t122 = (v5531 ^ v5527)
  t123 = (v5533 * v5527)
  t124 = (v5544 >> 0x3c)
  t125 = (v5553 >> 0x20)
  t126 = (v5555 >> (zext<64>(extract<7:0>(v5546)) & 0x3f))
  t127 = (v5569 + v5519)
  t128 = (v5562 ^ v5540)
  t129 = (v5579 * v5527)
  t130 = (v5592 ^ v5590)
  t131 = (v5594 * v5590)
  t132 = (v5605 >> 0x3c)
  t133 = (v5614 >> 0x20)
  t134 = (v5616 >> (zext<64>(extract<7:0>(v5607)) & 0x3f))
  t135 = (v5623 ^ v5601)
  t136 = (v5630 * v5590)
  t137 = (v5586 ^ v5637)
  t138 = (v5650 ^ v5648)
  t139 = (v5652 * v5648)
  t140 = (v5663 >> 0x3c)
  t141 = (v5672 >> 0x20)
  t142 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
  t143 = (v5688 ^ v5641)
  t144 = (v5681 ^ v5659)
  t145 = (v5697 * v5648)
  t146 = (v5704 ^ v5637)
  t147 = (v5715 ^ v5708)
  t148 = (v5717 | v5690)
  t149 = (v5733 ^ v5731)
  t150 = (v5735 * v5731)
  t151 = (v5746 >> 0x3c)
  t152 = (v5755 >> 0x20)
  t153 = (v5757 >> (zext<64>(extract<7:0>(v5748)) & 0x3f))
  t154 = (v5764 ^ v5742)
  t155 = (v5771 * v5731)
  t156 = (v5778 ^ v5637)
  t157 = (v5789 ^ v5782)
  t158 = (v5813 + v5117)
  t159 = (v5823 - v5815)
  t160 = (v5791 | v5724)
  t161 = concat(0x0, ((v5855 == 1) ? 0x1 : 0x0))
  t162 = (v5529 ^ v5868)
  t163 = (v5870 * v5868)
  t164 = (v5881 >> 0x3c)
  t165 = (v5890 >> 0x20)
  t166 = (v5892 >> (zext<64>(extract<7:0>(v5883)) & 0x3f))
  t167 = (v5899 ^ v5877)
  t168 = (v5906 * v5868)
  t169 = (v5913 ^ v5637)
  t170 = (v5917 - v5117)
  t171 = (v5924 - v5319)
  t172 = (v5956 + v5948)
  t173 = (v5815 + v4459)
  t174 = (v5982 + v5974)
  t175 = (v6024 * v6026)
  t176 = (v6028 + v6036)
  t177 = (v6052 | v4956)
  t178 = (v6044 * v6054)
  t179 = (v6104 - v6100)
  t180 = (v6017 + v6100)
  t181 = (v6132 - v6124)
  t182 = (v6134 - v6120)
  t183 = (v6142 + v6032)
  t184 = (v6026 & 0xffffffffffff0000)
  t185 = (v6158 + v6036)
  t186 = (v6165 + v6188)
  t187 = (v6190 - v6100)
  t188 = (v6198 - v6120)
  t189 = (v6124 + v6120)
  t190 = (v6287 + v6279)
  t191 = (v6351 - v6353)
  t192 = zext<?>(v6413)
  t193 = zext<?>(v6421)
  t194 = zext<?>(v6445)
  t195 = (v6460 >> 0x1d)
  t196 = zext<?>(v6487)
  t197 = zext<?>(v6490)
  t198 = concat(0x0, (((~(v6507) & ~(v6511)) == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, (((~(v6524) & ~(v6528)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v6532)
  t201 = zext<?>(v6543)
  t202 = zext<?>(v6551)
  t203 = zext<?>(v6560)
  t204 = zext<?>(v6569)
  t205 = (v6561 << 0x1d)
  t206 = (v6411 >> 0x3a)
  t207 = concat(0x0, extract<7:0>(v6591))
  t208 = concat(0x0, (((~(v6616) & ~(v6620)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v6624)
  t210 = concat(extract<63:8>(v6625), ((v6638 == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, ((((~(v6507) & ~(v6511)) == 1) ? 0x1 : 0x0) & ((v6638 == 1) ? 0x1 : 0x0)))
  t212 = concat(0x0, (((((~(v6507) & ~(v6511)) == 1) ? 0x1 : 0x0) & ((v6638 == 1) ? 0x1 : 0x0)) | (((~(v6616) & ~(v6620)) == 1) ? 0x1 : 0x0)))
  t213 = concat(extract<63:8>(v6625), (((~(v6658) & ~(v6662)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6666)
  t215 = zext<?>(v6675)
  t216 = concat(extract<63:8>(v6544), ((v6689 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, (extract<7:0>(v6591) + (((((~(v6507) & ~(v6511)) == 1) ? 0x1 : 0x0) & ((v6638 == 1) ? 0x1 : 0x0)) | (((~(v6616) & ~(v6620)) == 1) ? 0x1 : 0x0))))
  t218 = concat(0x0, ((((~(v6524) & ~(v6528)) == 1) ? 0x1 : 0x0) & ((v6689 == 1) ? 0x1 : 0x0)))
  t219 = concat(0x0, (((((~(v6524) & ~(v6528)) == 1) ? 0x1 : 0x0) & ((v6689 == 1) ? 0x1 : 0x0)) | (((~(v6658) & ~(v6662)) == 1) ? 0x1 : 0x0)))
  t220 = concat(0x0, ((((((~(v6524) & ~(v6528)) == 1) ? 0x1 : 0x0) & ((v6689 == 1) ? 0x1 : 0x0)) | (((~(v6658) & ~(v6662)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6591)))
  t221 = concat(0x0, ((extract<7:0>(v6591) + (((((~(v6507) & ~(v6511)) == 1) ? 0x1 : 0x0) & ((v6638 == 1) ? 0x1 : 0x0)) | (((~(v6616) & ~(v6620)) == 1) ? 0x1 : 0x0))) - ((((((~(v6524) & ~(v6528)) == 1) ? 0x1 : 0x0) & ((v6689 == 1) ? 0x1 : 0x0)) | (((~(v6658) & ~(v6662)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6591))))
  t222 = (v6739 & v6584)
  t223 = zext<?>(v6749)
  t224 = (v6750 << 0x3a)
  t225 = (v6741 | v6752)
  t226 = (v6766 - v6759)
  t227 = (v6788 | v6790)
  t228 = (v6801 * v6812)
  t229 = (v6810 + v6820)
  t230 = (v6832 - v6820)
  t231 = (v6812 - v6820)
  t232 = concat(extract<63:8>(v6854), 0x0)
  t233 = (v6891 | v4831)
  t234 = concat(extract<63:8>(v6893), ((v6898 == 0) ? 0x1 : 0x0))
  t235 = concat(extract<63:8>(v6893), (((v6898 == 0) ? 0x1 : 0x0) & 0xbe))
  t236 = zext<?>(v6926)
  t237 = (v6918 | v6927)
  t238 = (v6943 * v6936)
  t239 = (v6949 + v6945)
  t240 = (v6951 * v3815)
  t241 = concat(extract<63:8>(v6945), ((v6969 == 0) ? 0x1 : 0x0))
  t242 = concat(0x0, ((v6969 == 0) ? 0x1 : 0x0))
  t243 = zext<?>(v6985)
  t244 = concat(extract<63:8>(v6986), 0x0)
  t245 = concat(extract<63:8>(v6988), (((v6969 == 0) ? 0x1 : 0x0) & 0x7))
  t246 = concat(extract<63:8>(v6591), (((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0))
  t247 = concat(extract<63:8>(v6945), (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v7049)
  t249 = concat(extract<63:8>(v7050), ((((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0) - (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)))
  t250 = zext<?>(v7060)
  t251 = concat(extract<63:8>(v7050), (((((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0) - (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)) << 0x3))
  t252 = concat(extract<63:8>(v7061), (((((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0) - (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)) & 0x7))
  t253 = zext<?>(v7091)
  t254 = concat(extract<63:8>(v7092), ((((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0) & 0x7))
  t255 = concat(0xd06d2de04d7ea7, ((v7099 == 1) ? 0x1 : 0x0))
  t256 = concat(0xd06d2de04d7ea7, (((v7099 == 1) ? 0x1 : 0x0) & (((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0)))
  t257 = concat(extract<63:8>(v7061), (((~(v7112) & ~(v7116)) == 1) ? 0x1 : 0x0))
  t258 = concat(0x0, (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, -((((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)))
  t260 = concat(0x0, ((v7219 == 1) ? 0x1 : 0x0))
  t261 = concat(0x0, (((v7219 == 1) ? 0x1 : 0x0) & (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)))
  t262 = concat(0x0, ((((v7219 == 1) ? 0x1 : 0x0) & (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)) | (((~(v7112) & ~(v7116)) == 1) ? 0x1 : 0x0)))
  t263 = concat(0xd06d2de04d7ea7, ((((v7099 == 1) ? 0x1 : 0x0) & (((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0)) - ((((v7219 == 1) ? 0x1 : 0x0) & (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)) | (((~(v7112) & ~(v7116)) == 1) ? 0x1 : 0x0))))
  t264 = concat(0xd06d2de04d7ea7, (((((v7099 == 1) ? 0x1 : 0x0) & (((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0)) - ((((v7219 == 1) ? 0x1 : 0x0) & (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)) | (((~(v7112) & ~(v7116)) == 1) ? 0x1 : 0x0))) << 0x6))
  t265 = concat(extract<63:8>(v7050), ((((((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0) - (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)) << 0x3) & 0x3f))
  t266 = concat(extract<63:8>(v7050), (((((((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0) - (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)) << 0x3) & 0x3f) | (((((v7099 == 1) ? 0x1 : 0x0) & (((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0)) - ((((v7219 == 1) ? 0x1 : 0x0) & (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)) | (((~(v7112) & ~(v7116)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t267 = (v7266 & 0xffffffffffffff00)
  t268 = zext<?>(v7276)
  t269 = (v7277 | v7268)
  t270 = (v7286 - v7279)
  t271 = (v7319 * v7321)
  t272 = (v7327 + v7323)
  t273 = (v7329 * v7337)
  t274 = (v7337 * v7343)
  t275 = (v7349 * v7345)
  t276 = (v7351 + v7343)
  t277 = -(v7343)
  t278 = (v7373 * v7345)
  t279 = (v7365 + v7375)
  t280 = (v7355 + v7389)
  t281 = (v7375 - v7389)
  t282 = (v7441 + v5027)
  t283 = (v7443 * v4956)
  t284 = (v7455 - v7451)
  t285 = (v7465 + v7457)
  t286 = (v7451 + v4459)
  t287 = (v7483 + v7475)
  t288 = (v7516 * v7321)
  t289 = (v7323 - v7339)
  t290 = (v7530 + v7522)
  t291 = (v7522 - v7540)
  t292 = (v7552 + v7544)
  t293 = (v7574 + v7566)
  t294 = (v7596 + v7588)
  t295 = (v7518 + v2842)
  t296 = (v7610 + v7339)
  t297 = (v7618 + v7540)
  t298 = (v7658 + v7650)
  t299 = (v7660 + v5996)
  t300 = (v7844 * v7842)
  t301 = (v7850 >> 0x20)
  t302 = (v7859 >> 0x3c)
  t303 = (v7852 >> (zext<64>(extract<7:0>(v7861)) & 0x3f))
  t304 = (v7868 ^ v7846)
  t305 = (v7877 * v7842)
  t306 = (v7884 ^ v7838)
  t307 = (v7840 << 0x30)
  t308 = (v7895 | v7734)
  t309 = (v7909 * v7888)
  t310 = -(v7911)
  t311 = (v7927 * v7888)
  t312 = (v7933 ^ v7838)
  t313 = (v7935 ^ v7929)
  t314 = (v7949 * v7888)
  t315 = (v7955 - v7951)
  t316 = extract<63:56>(v2048)
  t317 = extract<55:48>(v2048)
  t318 = extract<47:40>(v2048)
  t319 = extract<39:32>(v2048)
  t320 = extract<31:24>(v2048)
  t321 = extract<23:16>(v2048)
  t322 = extract<15:8>(v2048)
  t323 = extract<63:56>(v2050)
  t324 = extract<55:48>(v2050)
  t325 = extract<47:40>(v2050)
  t326 = extract<39:32>(v2050)
  t327 = extract<31:24>(v2050)
  t328 = extract<23:16>(v2050)
  t329 = extract<15:8>(v2050)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2058)
  t338 = extract<55:48>(v2058)
  t339 = extract<47:40>(v2058)
  t340 = extract<39:32>(v2058)
  t341 = extract<31:24>(v2058)
  t342 = extract<23:16>(v2058)
  t343 = extract<15:8>(v2058)
  t344 = extract<63:56>(v2056)
  t345 = extract<55:48>(v2056)
  t346 = extract<47:40>(v2056)
  t347 = extract<39:32>(v2056)
  t348 = extract<31:24>(v2056)
  t349 = extract<23:16>(v2056)
  t350 = extract<15:8>(v2056)
  t351 = extract<63:56>(v2051)
  t352 = extract<55:48>(v2051)
  t353 = extract<47:40>(v2051)
  t354 = extract<39:32>(v2051)
  t355 = extract<31:24>(v2051)
  t356 = extract<23:16>(v2051)
  t357 = extract<15:8>(v2051)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2055)
  t366 = extract<55:48>(v2055)
  t367 = extract<47:40>(v2055)
  t368 = extract<39:32>(v2055)
  t369 = extract<31:24>(v2055)
  t370 = extract<23:16>(v2055)
  t371 = extract<15:8>(v2055)
  t372 = extract<63:56>(v2057)
  t373 = extract<55:48>(v2057)
  t374 = extract<47:40>(v2057)
  t375 = extract<39:32>(v2057)
  t376 = extract<31:24>(v2057)
  t377 = extract<23:16>(v2057)
  t378 = extract<15:8>(v2057)
  t379 = extract<63:56>(v2403)
  t380 = extract<55:48>(v2403)
  t381 = extract<47:40>(v2403)
  t382 = extract<39:32>(v2403)
  t383 = extract<31:24>(v2403)
  t384 = extract<23:16>(v2403)
  t385 = extract<15:8>(v2403)
  t386 = extract<63:56>(v2059)
  t387 = extract<55:48>(v2059)
  t388 = extract<47:40>(v2059)
  t389 = extract<39:32>(v2059)
  t390 = extract<31:24>(v2059)
  t391 = extract<23:16>(v2059)
  t392 = extract<15:8>(v2059)
  t393 = extract<63:56>(v2049)
  t394 = extract<55:48>(v2049)
  t395 = extract<47:40>(v2049)
  t396 = extract<39:32>(v2049)
  t397 = extract<31:24>(v2049)
  t398 = extract<23:16>(v2049)
  t399 = extract<15:8>(v2049)
  t400 = extract<63:56>(v2792)
  t401 = extract<55:48>(v2792)
  t402 = extract<47:40>(v2792)
  t403 = extract<39:32>(v2792)
  t404 = extract<31:24>(v2792)
  t405 = extract<23:16>(v2792)
  t406 = extract<15:8>(v2792)
  t407 = extract<63:56>(v3762)
  t408 = extract<55:48>(v3762)
  t409 = extract<47:40>(v3762)
  t410 = extract<39:32>(v3762)
  t411 = extract<31:24>(v3762)
  t412 = extract<23:16>(v3762)
  t413 = extract<15:8>(v3762)
  t414 = extract<63:56>(v3815)
  t415 = extract<55:48>(v3815)
  t416 = extract<47:40>(v3815)
  t417 = extract<39:32>(v3815)
  t418 = extract<31:24>(v3815)
  t419 = extract<23:16>(v3815)
  t420 = extract<15:8>(v3815)
  t421 = (v3972 - v3819)
  t422 = (extract<31:0>(v3981) + zext<?>(v3990))
  t423 = extract<63:56>(v4055)
  t424 = extract<55:48>(v4055)
  t425 = extract<47:40>(v4055)
  t426 = extract<39:32>(v4055)
  t427 = extract<31:24>(v4055)
  t428 = extract<23:16>(v4055)
  t429 = extract<15:8>(v4055)
  t430 = (v4435 - v4442)
  t431 = extract<63:56>(v4472)
  t432 = extract<55:48>(v4472)
  t433 = extract<47:40>(v4472)
  t434 = extract<39:32>(v4472)
  t435 = extract<31:24>(v4472)
  t436 = extract<23:16>(v4472)
  t437 = extract<15:8>(v4472)
  t438 = extract<63:56>(v4485)
  t439 = extract<55:48>(v4485)
  t440 = extract<47:40>(v4485)
  t441 = extract<39:32>(v4485)
  t442 = extract<31:24>(v4485)
  t443 = extract<23:16>(v4485)
  t444 = extract<15:8>(v4485)
  t445 = extract<63:56>(v4498)
  t446 = extract<55:48>(v4498)
  t447 = extract<47:40>(v4498)
  t448 = extract<39:32>(v4498)
  t449 = extract<31:24>(v4498)
  t450 = extract<23:16>(v4498)
  t451 = extract<15:8>(v4498)
  t452 = extract<63:56>(v4511)
  t453 = extract<55:48>(v4511)
  t454 = extract<47:40>(v4511)
  t455 = extract<39:32>(v4511)
  t456 = extract<31:24>(v4511)
  t457 = extract<23:16>(v4511)
  t458 = extract<15:8>(v4511)
  t459 = extract<63:56>(v4526)
  t460 = extract<55:48>(v4526)
  t461 = extract<47:40>(v4526)
  t462 = extract<39:32>(v4526)
  t463 = extract<31:24>(v4526)
  t464 = extract<23:16>(v4526)
  t465 = extract<15:8>(v4526)
  t466 = (extract<31:0>(v4579) & extract<31:0>(v4382))
  t467 = extract<63:56>(v4622)
  t468 = extract<55:48>(v4622)
  t469 = extract<47:40>(v4622)
  t470 = extract<39:32>(v4622)
  t471 = extract<31:24>(v4621)
  t472 = extract<23:16>(v4621)
  t473 = extract<15:8>(v4621)
  t474 = extract<63:56>(v4831)
  t475 = extract<55:48>(v4831)
  t476 = extract<47:40>(v4831)
  t477 = extract<39:32>(v4831)
  t478 = extract<31:24>(v4831)
  t479 = extract<23:16>(v4831)
  t480 = extract<15:8>(v4831)
  t481 = extract<63:56>(v4524)
  t482 = extract<55:48>(v4524)
  t483 = extract<47:40>(v4524)
  t484 = extract<39:32>(v4524)
  t485 = extract<31:24>(v4524)
  t486 = extract<23:16>(v4524)
  t487 = extract<15:8>(v4524)
  t488 = extract<63:56>(v4929)
  t489 = extract<55:48>(v4929)
  t490 = extract<47:40>(v4929)
  t491 = extract<39:32>(v4929)
  t492 = extract<31:24>(v4929)
  t493 = extract<23:16>(v4929)
  t494 = extract<15:8>(v4929)
  t495 = (((v4836 == 1) ? 0x1 : 0x0) & 0x1)
  t496 = zext<?>(v4951)
  t497 = (extract<31:0>(v4949) & v4952)
  t498 = extract<63:56>(v4956)
  t499 = extract<55:48>(v4956)
  t500 = extract<47:40>(v4956)
  t501 = extract<39:32>(v4956)
  t502 = extract<31:24>(v4955)
  t503 = extract<23:16>(v4955)
  t504 = extract<15:8>(v4955)
  t505 = extract<63:56>(v5027)
  t506 = extract<55:48>(v5027)
  t507 = extract<47:40>(v5027)
  t508 = extract<39:32>(v5027)
  t509 = extract<31:24>(v5027)
  t510 = extract<23:16>(v5027)
  t511 = extract<15:8>(v5027)
  t512 = extract<63:56>(v5996)
  t513 = extract<55:48>(v5996)
  t514 = extract<47:40>(v5996)
  t515 = extract<39:32>(v5996)
  t516 = extract<31:24>(v5996)
  t517 = extract<23:16>(v5996)
  t518 = extract<15:8>(v5996)
  t519 = extract<63:56>(v6054)
  t520 = extract<55:48>(v6054)
  t521 = extract<47:40>(v6054)
  t522 = extract<39:32>(v6054)
  t523 = extract<31:24>(v6054)
  t524 = extract<23:16>(v6054)
  t525 = extract<15:8>(v6054)
  t526 = extract<63:56>(v6314)
  t527 = extract<55:48>(v6314)
  t528 = extract<47:40>(v6314)
  t529 = extract<39:32>(v6314)
  t530 = extract<31:24>(v6314)
  t531 = extract<23:16>(v6314)
  t532 = extract<15:8>(v6314)
  t533 = extract<63:56>(v6388)
  t534 = extract<55:48>(v6388)
  t535 = extract<47:40>(v6388)
  t536 = extract<39:32>(v6388)
  t537 = extract<31:24>(v6388)
  t538 = extract<23:16>(v6388)
  t539 = extract<15:8>(v6388)
  t540 = extract<31:0>(v6411)
  t541 = (v6421 & 0x1fffffff)
  t542 = extract<31:0>(v6462)
  t543 = -(v6445)
  t544 = (v6487 + extract<31:0>(v6513))
  t545 = (v6532 & 0x1fffffff)
  t546 = (v6532 - v6490)
  t547 = (v6551 - extract<31:0>(v6530))
  t548 = (0x1fffffff & v6560)
  t549 = -(v6543)
  t550 = (extract<31:0>(v6462) + extract<31:0>(v6513))
  t551 = (v6624 & 0x1fffffff)
  t552 = (v6569 - v6543)
  t553 = (v6490 + extract<31:0>(v6530))
  t554 = -(v6666)
  t555 = (v6675 & 0x1fffffff)
  t556 = ((extract<7:0>(v6591) + (((((~(v6507) & ~(v6511)) == 1) ? 0x1 : 0x0) & ((v6638 == 1) ? 0x1 : 0x0)) | (((~(v6616) & ~(v6620)) == 1) ? 0x1 : 0x0))) - ((((((~(v6524) & ~(v6528)) == 1) ? 0x1 : 0x0) & ((v6689 == 1) ? 0x1 : 0x0)) | (((~(v6658) & ~(v6662)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6591)))
  t557 = zext<?>(v6748)
  t558 = (((v6898 == 0) ? 0x1 : 0x0) & 0xbe)
  t559 = zext<?>(v6925)
  t560 = extract<31:0>(v6963)
  t561 = extract<31:0>(v6976)
  t562 = (((v6969 == 0) ? 0x1 : 0x0) - (((v6969 == 0) ? 0x1 : 0x0) & 0x7))
  t563 = -((((v6969 == 0) ? 0x1 : 0x0) & 0x7))
  t564 = extract<31:0>(v7013)
  t565 = extract<31:0>(v7052)
  t566 = ((((((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0) - (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)) & 0x7) - ((((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0) & 0x7))
  t567 = extract<63:56>(v7120)
  t568 = extract<55:48>(v7120)
  t569 = extract<47:40>(v7120)
  t570 = extract<39:32>(v7120)
  t571 = extract<31:24>(v7120)
  t572 = extract<23:16>(v7120)
  t573 = extract<15:8>(v7120)
  t574 = extract<63:56>(v7133)
  t575 = extract<55:48>(v7133)
  t576 = extract<47:40>(v7133)
  t577 = extract<39:32>(v7133)
  t578 = extract<31:24>(v7133)
  t579 = extract<23:16>(v7133)
  t580 = extract<15:8>(v7133)
  t581 = extract<63:56>(v7146)
  t582 = extract<55:48>(v7146)
  t583 = extract<47:40>(v7146)
  t584 = extract<39:32>(v7146)
  t585 = extract<31:24>(v7146)
  t586 = extract<23:16>(v7146)
  t587 = extract<15:8>(v7146)
  t588 = extract<63:56>(v6780)
  t589 = extract<55:48>(v6780)
  t590 = extract<47:40>(v6780)
  t591 = extract<39:32>(v6780)
  t592 = extract<31:24>(v6780)
  t593 = extract<23:16>(v6780)
  t594 = extract<15:8>(v6780)
  t595 = extract<63:56>(v6874)
  t596 = extract<55:48>(v6874)
  t597 = extract<47:40>(v6874)
  t598 = extract<39:32>(v6874)
  t599 = extract<31:24>(v6874)
  t600 = extract<23:16>(v6874)
  t601 = extract<15:8>(v6874)
  t602 = extract<63:56>(v6959)
  t603 = extract<55:48>(v6959)
  t604 = extract<47:40>(v6959)
  t605 = extract<39:32>(v6959)
  t606 = extract<31:24>(v6959)
  t607 = extract<23:16>(v6959)
  t608 = extract<15:8>(v6959)
  t609 = (-((((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)) & 0x7)
  t610 = (((((((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0) - (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)) << 0x3) & 0x3f) | (((((v7099 == 1) ? 0x1 : 0x0) & (((~(v7007) & ~(v7011)) == 1) ? 0x1 : 0x0)) - ((((v7219 == 1) ? 0x1 : 0x0) & (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)) | (((~(v7112) & ~(v7116)) == 1) ? 0x1 : 0x0))) << 0x6))
  t611 = zext<?>(v7275)
  t612 = extract<63:56>(v7300)
  t613 = extract<55:48>(v7300)
  t614 = extract<47:40>(v7300)
  t615 = extract<39:32>(v7300)
  t616 = extract<31:24>(v7300)
  t617 = extract<23:16>(v7300)
  t618 = extract<15:8>(v7300)
  t619 = extract<63:56>(v7422)
  t620 = extract<55:48>(v7422)
  t621 = extract<47:40>(v7422)
  t622 = extract<39:32>(v7422)
  t623 = extract<31:24>(v7422)
  t624 = extract<23:16>(v7422)
  t625 = extract<15:8>(v7422)
  t626 = extract<63:56>(v7497)
  t627 = extract<55:48>(v7497)
  t628 = extract<47:40>(v7497)
  t629 = extract<39:32>(v7497)
  t630 = extract<31:24>(v7497)
  t631 = extract<23:16>(v7497)
  t632 = extract<15:8>(v7497)
  t633 = extract<63:56>(v7716)
  t634 = extract<55:48>(v7716)
  t635 = extract<47:40>(v7716)
  t636 = extract<39:32>(v7716)
  t637 = extract<31:24>(v7716)
  t638 = extract<23:16>(v7716)
  t639 = extract<15:8>(v7716)
  t640 = extract<63:56>(v7724)
  t641 = extract<55:48>(v7724)
  t642 = extract<47:40>(v7724)
  t643 = extract<39:32>(v7724)
  t644 = extract<31:24>(v7724)
  t645 = extract<23:16>(v7724)
  t646 = extract<15:8>(v7724)
  t647 = extract<63:56>(v7756)
  t648 = extract<55:48>(v7756)
  t649 = extract<47:40>(v7756)
  t650 = extract<39:32>(v7756)
  t651 = extract<31:24>(v7756)
  t652 = extract<23:16>(v7756)
  t653 = extract<15:8>(v7756)
  t654 = extract<63:56>(v7754)
  t655 = extract<55:48>(v7754)
  t656 = extract<47:40>(v7754)
  t657 = extract<39:32>(v7754)
  t658 = extract<31:24>(v7754)
  t659 = extract<23:16>(v7754)
  t660 = extract<15:8>(v7754)
  t661 = extract<7:0>(v7902)
  t662 = (0x2 * extract<7:0>(v7902))
  t663 = (0x3 * extract<7:0>(v7902))
  t664 = (0x4 * extract<7:0>(v7902))
  t665 = (0x5 * extract<7:0>(v7902))
  t666 = (0x6 * extract<7:0>(v7902))
  t667 = (0x7 * extract<7:0>(v7902))
  t668 = (0x8 * extract<7:0>(v7902))
  t669 = (0x9 * extract<7:0>(v7902))
  t670 = (0xa * extract<7:0>(v7902))
  t671 = (0xb * extract<7:0>(v7902))
  t672 = (0xc * extract<7:0>(v7902))
  t673 = (0xd * extract<7:0>(v7902))
  t674 = (0xe * extract<7:0>(v7902))
  t675 = (0xf * extract<7:0>(v7902))
  t676 = (0x10 * extract<7:0>(v7902))
  t677 = (0x11 * extract<7:0>(v7902))
  t678 = (0x12 * extract<7:0>(v7902))
  t679 = (0x13 * extract<7:0>(v7902))
  t680 = (0x14 * extract<7:0>(v7902))
  t681 = (0x15 * extract<7:0>(v7902))
  t682 = (0x16 * extract<7:0>(v7902))
  t683 = (0x17 * extract<7:0>(v7902))
  t684 = (0x18 * extract<7:0>(v7902))
  t685 = (0x19 * extract<7:0>(v7902))
  t686 = (0x1a * extract<7:0>(v7902))
  t687 = (0x1b * extract<7:0>(v7902))
  t688 = (0x1c * extract<7:0>(v7902))
  t689 = (0x1d * extract<7:0>(v7902))
  t690 = (0x1e * extract<7:0>(v7902))
  t691 = (0x1f * extract<7:0>(v7902))
  t692 = (0x20 * extract<7:0>(v7902))
  t693 = (0x21 * extract<7:0>(v7902))
  t694 = (0x22 * extract<7:0>(v7902))
  t695 = (0x23 * extract<7:0>(v7902))
  t696 = (0x24 * extract<7:0>(v7902))
  t697 = (0x25 * extract<7:0>(v7902))
  t698 = (0x26 * extract<7:0>(v7902))
  t699 = (0x27 * extract<7:0>(v7902))
  t700 = (0x28 * extract<7:0>(v7902))
  t701 = (0x29 * extract<7:0>(v7902))
  t702 = (0x2a * extract<7:0>(v7902))
  t703 = (0x2b * extract<7:0>(v7902))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141776f80: mov rax, qword ptr [r12]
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

    // 0x1407c117d: add r14, rsi
    r14 = v2971;

    // 0x1407c11b0: add r8, rsi
    r8 = v3055;

    // 0x1407c11f0: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1407c120b: imul rdi, rsi
    rdi = v3166;

    // 0x1407c122f: imul rdx, r11
    rdx = v3205;

    // 0x1407c125d: add rdi, rsi
    rdi = v3260;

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

    // 0x1407c147f: add rcx, rsi
    rcx = v3811;

    // 0x1407c1496: mov r13, qword ptr [rbp - 0x78]
    r13 = v2792;

    // 0x1407c149a: mov rsi, r13
    rsi = v4115;

    // 0x1407c149d: xor rsi, rax
    rsi = t18;

    // 0x1407c14a0: imul rsi, rax
    rsi = t19;

    // 0x1407c14a4: mov rcx, rsi
    rcx = v4126;

    // 0x1407c14a7: shr rcx, 0x3c
    rcx = t20;

    // 0x1407c14ab: mov rdx, rsi
    rdx = v4126;

    // 0x1407c14ae: shr rdx, 0x20
    rdx = t21;

    // 0x1407c14b2: shr rdx, cl
    rdx = t22;

    // 0x1407c14bf: mov r9, r13
    r9 = v4115;

    // 0x1407c14c2: xor r9, rdi
    r9 = t23;

    // 0x1407c14c5: imul r9, rdi
    r9 = t24;

    // 0x1407c14c9: mov rcx, r9
    rcx = v4166;

    // 0x1407c14cc: shr rcx, 0x3c
    rcx = t25;

    // 0x1407c14d0: mov r10, r9
    r10 = v4166;

    // 0x1407c14d3: shr r10, 0x20
    r10 = t26;

    // 0x1407c14d7: shr r10, cl
    r10 = t27;

    // 0x1407c14da: xor rdx, rsi
    rdx = t28;

    // 0x1407c14dd: imul rdx, rax
    rdx = t29;

    // 0x1407c14e1: xor r10, r9
    r10 = t30;

    // 0x1407c14e4: imul r10, rdi
    r10 = t31;

    // 0x1407c14e8: xor r10, rdx
    r10 = t32;

    // 0x1407c14f5: add rax, r10
    rax = t33;

    // 0x1407c1502: mov rdi, r13
    rdi = v4115;

    // 0x1407c1505: xor rdi, rsi
    rdi = t34;

    // 0x1407c1508: imul rdi, rsi
    rdi = t35;

    // 0x1407c150c: mov rcx, rdi
    rcx = v4245;

    // 0x1407c150f: shr rcx, 0x3c
    rcx = t36;

    // 0x1407c1513: mov r9, rdi
    r9 = v4245;

    // 0x1407c1516: shr r9, 0x20
    r9 = t37;

    // 0x1407c151a: shr r9, cl
    r9 = t38;

    // 0x1407c151d: xor r9, rdi
    r9 = t39;

    // 0x1407c1520: imul r9, rsi
    r9 = t40;

    // 0x1407c1524: xor r9, rdx
    r9 = t41;

    // 0x1407c1531: xor rdi, r9
    rdi = t42;

    // 0x1407c153e: mov r9, r13
    r9 = v4115;

    // 0x1407c1541: xor r9, rsi
    r9 = t43;

    // 0x1407c1544: imul r9, rsi
    r9 = t44;

    // 0x1407c1548: mov rcx, r9
    rcx = v4312;

    // 0x1407c154b: shr rcx, 0x3c
    rcx = t45;

    // 0x1407c154f: mov r10, r9
    r10 = v4312;

    // 0x1407c1552: shr r10, 0x20
    r10 = t46;

    // 0x1407c1556: shr r10, cl
    r10 = t47;

    // 0x1407c1559: xor r10, r9
    r10 = t48;

    // 0x1407c155c: imul r10, rsi
    r10 = t49;

    // 0x1407c1560: xor r10, rdx
    r10 = t50;

    // 0x1407c156d: xor rcx, r10
    rcx = t51;

    // 0x1407c1572: or rcx, rdi
    rcx = t52;

    // 0x1407c1575: sete sil
    rsi = t53;

    // 0x1407c1583: mov r9, r13
    r9 = v4115;

    // 0x1407c1586: xor r9, rdi
    r9 = t54;

    // 0x1407c1589: imul r9, rdi
    r9 = t55;

    // 0x1407c158d: mov rcx, r9
    rcx = v4395;

    // 0x1407c1590: shr rcx, 0x3c
    rcx = t56;

    // 0x1407c1594: mov r10, r9
    r10 = v4395;

    // 0x1407c1597: shr r10, 0x20
    r10 = t57;

    // 0x1407c159b: shr r10, cl
    r10 = t58;

    // 0x1407c159e: xor r10, r9
    r10 = t59;

    // 0x1407c15a1: imul r10, rdi
    r10 = t60;

    // 0x1407c15a5: xor r10, rdx
    r10 = t61;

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

    // 0x1407c161b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2990;

    // 0x1407c1634: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3063;

    // 0x1407c163c: sete dl
    rdx = t62;

    // 0x1407c163f: mov r11, rdx
    r11 = v4577;

    // 0x1407c164c: mov r10, r12
    r10 = v4524;

    // 0x1407c164f: xor r10, r9
    r10 = t63;

    // 0x1407c1652: imul r10, r9
    r10 = t64;

    // 0x1407c1656: mov rcx, r10
    rcx = v4592;

    // 0x1407c1659: shr rcx, 0x3c
    rcx = t65;

    // 0x1407c165d: mov rdx, r10
    rdx = v4592;

    // 0x1407c1660: shr rdx, 0x20
    rdx = t66;

    // 0x1407c1664: shr rdx, cl
    rdx = t67;

    // 0x1407c1667: and r11d, esi
    r11 = t68;

    // 0x1407c166a: mov rbx, r11
    rbx = v4622;

    // 0x1407c1674: xor rdx, r10
    rdx = t69;

    // 0x1407c1677: imul rdx, r9
    rdx = t70;

    // 0x1407c1685: mov r9, r12
    r9 = v4524;

    // 0x1407c1688: xor r9, rsi
    r9 = t71;

    // 0x1407c168b: imul r9, rsi
    r9 = t72;

    // 0x1407c168f: mov rcx, r9
    rcx = v4664;

    // 0x1407c1692: shr rcx, 0x3c
    rcx = t73;

    // 0x1407c1696: mov r10, r9
    r10 = v4664;

    // 0x1407c1699: shr r10, 0x20
    r10 = t74;

    // 0x1407c169d: shr r10, cl
    r10 = t75;

    // 0x1407c16a0: xor r10, r9
    r10 = t76;

    // 0x1407c16a3: imul r10, rsi
    r10 = t77;

    // 0x1407c16a7: xor r10, rdx
    r10 = t78;

    // 0x1407c16b4: xor r9, r10
    r9 = t79;

    // 0x1407c16c1: mov r10, r12
    r10 = v4524;

    // 0x1407c16c4: xor r10, rsi
    r10 = t80;

    // 0x1407c16c7: imul r10, rsi
    r10 = t81;

    // 0x1407c16cb: mov rcx, r10
    rcx = v4731;

    // 0x1407c16ce: shr rcx, 0x3c
    rcx = t82;

    // 0x1407c16d2: mov r11, r10
    r11 = v4731;

    // 0x1407c16d5: shr r11, 0x20
    r11 = t83;

    // 0x1407c16d9: shr r11, cl
    r11 = t84;

    // 0x1407c16dc: xor r11, r10
    r11 = t85;

    // 0x1407c16df: imul r11, rsi
    r11 = t86;

    // 0x1407c16e3: xor r11, rdx
    r11 = t87;

    // 0x1407c16f0: xor r8, r11
    r8 = t88;

    // 0x1407c16f3: imul rax, rbx
    rax = t89;

    // 0x1407c16f7: mov r10, qword ptr [rbp - 0x28]
    r10 = v3133;

    // 0x1407c16fe: mov r14, qword ptr [rbp - 0x38]
    r14 = v2805;

    // 0x1407c170f: sub rsi, rax
    rsi = t90;

    // 0x1407c1719: imul rsi, rcx
    rsi = v4806;

    // 0x1407c171d: or r8, r9
    r8 = t91;

    // 0x1407c1727: sete bl
    rbx = t92;

    // 0x1407c172a: and bl, r10b
    rbx = t93;

    // 0x1407c173b: mov r10, r12
    r10 = v4524;

    // 0x1407c173e: xor r10, r9
    r10 = t94;

    // 0x1407c1741: imul r10, r9
    r10 = t95;

    // 0x1407c1745: mov rcx, r10
    rcx = v4880;

    // 0x1407c1748: shr rcx, 0x3c
    rcx = t96;

    // 0x1407c174c: mov r11, r10
    r11 = v4880;

    // 0x1407c174f: shr r11, 0x20
    r11 = t97;

    // 0x1407c1753: shr r11, cl
    r11 = t98;

    // 0x1407c1756: xor r11, r10
    r11 = t99;

    // 0x1407c1759: imul r11, r9
    r11 = t100;

    // 0x1407c175d: xor r11, rdx
    r11 = t101;

    // 0x1407c176a: xor rcx, r11
    rcx = t102;

    // 0x1407c177a: sete r9b
    r9 = t103;

    // 0x1407c177e: movzx ecx, bl
    rcx = t104;

    // 0x1407c1781: and r9d, ecx
    r9 = t105;

    // 0x1407c1784: mov rbx, r9
    rbx = v4956;

    // 0x1407c1795: mov r10, r12
    r10 = v4524;

    // 0x1407c1798: xor r10, r9
    r10 = t106;

    // 0x1407c179b: imul r10, r9
    r10 = t107;

    // 0x1407c179f: mov rcx, r10
    rcx = v4987;

    // 0x1407c17a2: shr rcx, 0x3c
    rcx = t108;

    // 0x1407c17a6: mov r11, r10
    r11 = v4987;

    // 0x1407c17a9: shr r11, 0x20
    r11 = t109;

    // 0x1407c17ad: shr r11, cl
    r11 = t110;

    // 0x1407c17b0: xor r11, r10
    r11 = t111;

    // 0x1407c17b3: imul r11, r9
    r11 = t112;

    // 0x1407c17b7: xor r11, rdx
    r11 = t113;

    // 0x1407c17c1: add rsi, rax
    rsi = t114;

    // 0x1407c17c4: mov rax, r11
    rax = v5027;

    // 0x1407c17c7: sub rax, rsi
    rax = t115;

    // 0x1407c17d4: add rdi, rax
    rdi = t116;

    // 0x1407c17e1: mov r10, r15
    r10 = v4575;

    // 0x1407c17e4: xor r10, r9
    r10 = v5073;

    // 0x1407c17eb: mov rcx, r10
    rcx = v5084;

    // 0x1407c17f2: mov rax, r10
    rax = v5084;

    // 0x1407c17fc: imul rdi, rbx
    rdi = t117;

    // 0x1407c1800: add rdi, rsi
    rdi = t118;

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
    rsi = t119;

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
    rax = t120;

    // 0x1407c194b: sub rax, rsi
    rax = t121;

    // 0x1407c1958: mov rdx, r13
    rdx = v4115;

    // 0x1407c195b: mov r11, r13
    r11 = v4115;

    // 0x1407c195e: xor r11, r9
    r11 = t122;

    // 0x1407c1961: imul r11, r9
    r11 = t123;

    // 0x1407c1965: mov rcx, r11
    rcx = v5540;

    // 0x1407c1968: shr rcx, 0x3c
    rcx = t124;

    // 0x1407c196c: mov r10, r11
    r10 = v5540;

    // 0x1407c196f: shr r10, 0x20
    r10 = t125;

    // 0x1407c1973: shr r10, cl
    r10 = t126;

    // 0x1407c1980: add r13, rax
    r13 = t127;

    // 0x1407c1983: xor r10, r11
    r10 = t128;

    // 0x1407c1986: imul r10, r9
    r10 = t129;

    // 0x1407c1994: mov r11, rdx
    r11 = v5529;

    // 0x1407c1997: xor r11, r9
    r11 = t130;

    // 0x1407c199a: imul r11, r9
    r11 = t131;

    // 0x1407c199e: mov rcx, r11
    rcx = v5601;

    // 0x1407c19a1: shr rcx, 0x3c
    rcx = t132;

    // 0x1407c19a5: mov rax, r11
    rax = v5601;

    // 0x1407c19a8: shr rax, 0x20
    rax = t133;

    // 0x1407c19ac: shr rax, cl
    rax = t134;

    // 0x1407c19af: xor rax, r11
    rax = t135;

    // 0x1407c19b2: imul rax, r9
    rax = t136;

    // 0x1407c19b6: xor r10, rax
    r10 = t137;

    // 0x1407c19c3: mov r11, rdx
    r11 = v5529;

    // 0x1407c19c6: xor r11, r9
    r11 = t138;

    // 0x1407c19c9: imul r11, r9
    r11 = t139;

    // 0x1407c19cd: mov rcx, r11
    rcx = v5659;

    // 0x1407c19d0: shr rcx, 0x3c
    rcx = t140;

    // 0x1407c19d4: mov rbx, r11
    rbx = v5659;

    // 0x1407c19d7: shr rbx, 0x20
    rbx = t141;

    // 0x1407c19db: shr rbx, cl
    rbx = t142;

    // 0x1407c19e8: xor rcx, r10
    rcx = t143;

    // 0x1407c19eb: xor rbx, r11
    rbx = t144;

    // 0x1407c19ee: imul rbx, r9
    rbx = t145;

    // 0x1407c19f2: xor rbx, rax
    rbx = t146;

    // 0x1407c19ff: xor r11, rbx
    r11 = t147;

    // 0x1407c1a02: or r11, rcx
    r11 = t148;

    // 0x1407c1a0f: mov r10, rdx
    r10 = v5529;

    // 0x1407c1a12: xor r10, r9
    r10 = t149;

    // 0x1407c1a15: imul r10, r9
    r10 = t150;

    // 0x1407c1a19: mov rcx, r10
    rcx = v5742;

    // 0x1407c1a1c: shr rcx, 0x3c
    rcx = t151;

    // 0x1407c1a20: mov rbx, r10
    rbx = v5742;

    // 0x1407c1a23: shr rbx, 0x20
    rbx = t152;

    // 0x1407c1a27: shr rbx, cl
    rbx = t153;

    // 0x1407c1a2a: xor rbx, r10
    rbx = t154;

    // 0x1407c1a2d: imul rbx, r9
    rbx = t155;

    // 0x1407c1a31: xor rbx, rax
    rbx = t156;

    // 0x1407c1a3e: xor rcx, rbx
    rcx = t157;

    // 0x1407c1a45: mov r9, qword ptr [rbp - 0x20]
    r9 = v2840;

    // 0x1407c1a4f: lea r10, [rsi + r13]
    r10 = v5319;

    // 0x1407c1a53: add r10, rdi
    r10 = t158;

    // 0x1407c1a60: sub r12, r10
    r12 = t159;

    // 0x1407c1a6e: or rcx, r11
    rcx = t160;

    // 0x1407c1a77: sete r15b
    r15 = t161;

    // 0x1407c1a88: xor rdx, r9
    rdx = t162;

    // 0x1407c1a8b: imul rdx, r9
    rdx = t163;

    // 0x1407c1a8f: mov rcx, rdx
    rcx = v5877;

    // 0x1407c1a92: shr rcx, 0x3c
    rcx = t164;

    // 0x1407c1a96: mov r11, rdx
    r11 = v5877;

    // 0x1407c1a99: shr r11, 0x20
    r11 = t165;

    // 0x1407c1a9d: shr r11, cl
    r11 = t166;

    // 0x1407c1aa0: xor r11, rdx
    r11 = t167;

    // 0x1407c1aa3: imul r11, r9
    r11 = t168;

    // 0x1407c1aa7: xor r11, rax
    r11 = t169;

    // 0x1407c1aaa: sub r11, rdi
    r11 = t170;

    // 0x1407c1aad: sub r11, rsi
    r11 = t171;

    // 0x1407c1ab0: sub r11, r13
    r11 = v5932;

    // 0x1407c1ab3: sub r11, r12
    r11 = v5940;

    // 0x1407c1ac0: add rax, r11
    rax = t172;

    // 0x1407c1ac3: add r10, qword ptr [rbp - 0x68]
    r10 = t173;

    // 0x1407c1ac7: add r10, r12
    r10 = v5966;

    // 0x1407c1ad4: add rcx, r10
    rcx = t174;

    // 0x1407c1adb: add rcx, rax
    rcx = v5984;

    // 0x1407c1af9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4472;

    // 0x1407c1b00: imul rdx, rdi
    rdx = t175;

    // 0x1407c1b0e: mov r10, r9
    r10 = v6032;

    // 0x1407c1b14: add rdx, r10
    rdx = t176;

    // 0x1407c1b17: mov r11, qword ptr [rbp - 0x18]
    r11 = v4814;

    // 0x1407c1b1b: or r11, qword ptr [rbp - 0x48]
    r11 = t177;

    // 0x1407c1b2c: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4558;

    // 0x1407c1b33: mov rsi, rbx
    rsi = v6089;

    // 0x1407c1b39: imul rdx, r11
    rdx = t178;

    // 0x1407c1b3d: add rsi, r10
    rsi = v6036;

    // 0x1407c1b40: sub rsi, rdx
    rsi = t179;

    // 0x1407c1b43: imul rsi, qword ptr [rbp - 0x28]
    rsi = v6112;

    // 0x1407c1b48: add rax, rdx
    rax = t180;

    // 0x1407c1b4b: mov rcx, rdi
    rcx = v6026;

    // 0x1407c1b4e: sub rcx, rax
    rcx = t181;

    // 0x1407c1b51: sub rcx, rsi
    rcx = t182;

    // 0x1407c1b54: add rcx, r9
    rcx = t183;

    // 0x1407c1b57: and rdi, 0xffffffffffff0000
    rdi = t184;

    // 0x1407c1b5e: add rdi, r10
    rdi = t185;

    // 0x1407c1b73: add rdi, r9
    rdi = t186;

    // 0x1407c1b76: sub rdi, rdx
    rdi = t187;

    // 0x1407c1b79: sub rdi, rsi
    rdi = t188;

    // 0x1407c1b7c: add rax, rsi
    rax = t189;

    // 0x1407c1b7f: mov rdx, rcx
    rdx = v6150;

    // 0x1407c1b8a: mov rsi, rdi
    rsi = v6206;

    // 0x1407c1b8d: sub rsi, rdx
    rsi = v6239;

    // 0x1407c1b90: sub rcx, rdx
    rcx = v6150;

    // 0x1407c1b93: add rax, rdx
    rax = v6214;

    // 0x1407c1b96: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5833;

    // 0x1407c1b9e: sub rcx, rsi
    rcx = v6249;

    // 0x1407c1ba1: add rax, rsi
    rax = v6257;

    // 0x1407c1bae: add rsi, rax
    rsi = t190;

    // 0x1407c1bb1: mov r12, r15
    r12 = v5861;

    // 0x1407c1bbc: add rsi, rcx
    rsi = v6289;

    // 0x1407c1bcf: or r15, qword ptr [rbp - 0x110]
    r15 = v2893;

    // 0x1407c1bd6: mov rax, qword ptr [rbp - 0x30]
    rax = v4485;

    // 0x1407c1bda: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4511;

    // 0x1407c1be1: sub rax, rcx
    rax = t191;

    // 0x1407c1be4: or r12, rdx
    r12 = v6265;

    // 0x1407c1be7: or r15, r12
    r15 = v6363;

    // 0x1407c1bea: or r15, r8
    r15 = v5473;

    // 0x1407c1bf1: add rax, rcx
    rax = v6353;

    // 0x1407c1bf8: mov rsi, rbx
    rsi = v6089;

    // 0x1407c1bfd: mov r8, qword ptr [rbp - 0x80]
    r8 = v4524;

    // 0x1407c1c01: or eax, r8d
    rax = t192;

    // 0x1407c1c04: lea edi, [rbx + r8]
    rdi = t193;

    // 0x1407c1c08: mov edx, edi
    rdx = t193;

    // 0x1407c1c17: and edx, r11d
    rdx = t194;

    // 0x1407c1c1d: mov rcx, r8
    rcx = v6411;

    // 0x1407c1c20: shr rcx, 0x1d
    rcx = t195;

    // 0x1407c1c24: mov r10, rbx
    r10 = v6089;

    // 0x1407c1c31: lea ebx, [r10 + rcx]
    rbx = t196;

    // 0x1407c1c35: or r10d, ecx
    r10 = t197;

    // 0x1407c1c3d: seta r13b
    r13 = t198;

    // 0x1407c1c45: seta al
    rax = t199;

    // 0x1407c1c48: add ebx, r13d
    rbx = t200;

    // 0x1407c1c4b: mov edx, ebx
    rdx = t200;

    // 0x1407c1c4d: and edx, r11d
    rdx = t201;

    // 0x1407c1c50: sub ebx, r10d
    rbx = t202;

    // 0x1407c1c53: sub ebx, eax
    rbx = t203;

    // 0x1407c1c55: and r11d, ebx
    r11 = t204;

    // 0x1407c1c58: shl rbx, 0x1d
    rbx = t205;

    // 0x1407c1c5c: or rdi, rbx
    rdi = v6577;

    // 0x1407c1c5f: shr r8, 0x3a
    r8 = t206;

    // 0x1407c1c69: or bl, r8b
    rbx = t207;

    // 0x1407c1c6f: seta r14b
    r14 = t208;

    // 0x1407c1c73: add ecx, r13d
    rcx = t209;

    // 0x1407c1c7c: sete cl
    rcx = t210;

    // 0x1407c1c7f: and r13b, cl
    r13 = t211;

    // 0x1407c1c82: or r13b, r14b
    r13 = t212;

    // 0x1407c1c88: seta cl
    rcx = t213;

    // 0x1407c1c8b: add r10d, eax
    r10 = t214;

    // 0x1407c1c8e: neg r10d
    r10 = t215;

    // 0x1407c1c98: sete dl
    rdx = t216;

    // 0x1407c1c9b: add sil, r8b
    rsi = t207;

    // 0x1407c1c9e: add sil, r13b
    rsi = t217;

    // 0x1407c1ca1: and al, dl
    rax = t218;

    // 0x1407c1ca3: or al, cl
    rax = t219;

    // 0x1407c1ca5: add al, bl
    rax = t220;

    // 0x1407c1ca7: sub sil, al
    rsi = t221;

    // 0x1407c1cb4: and rax, rdi
    rax = t222;

    // 0x1407c1cb7: movzx ecx, sil
    rcx = t223;

    // 0x1407c1cbb: shl rcx, 0x3a
    rcx = t224;

    // 0x1407c1cbf: or rax, rcx
    rax = t225;

    // 0x1407c1cc2: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4498;

    // 0x1407c1cc9: sub r13, rax
    r13 = t226;

    // 0x1407c1cd0: add r13, rax
    r13 = v6759;

    // 0x1407c1cd3: mov rax, qword ptr [rbp - 0x18]
    rax = v6054;

    // 0x1407c1cd7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5306;

    // 0x1407c1cdb: or rax, rdx
    rax = t227;

    // 0x1407c1cde: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5473;

    // 0x1407c1ce2: or rax, rdi
    rax = v6792;

    // 0x1407c1ce5: mov r10, qword ptr [rbp - 0x60]
    r10 = v3304;

    // 0x1407c1ce9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3718;

    // 0x1407c1cf3: imul rax, r10
    rax = t228;

    // 0x1407c1cf7: add rcx, rax
    rcx = t229;

    // 0x1407c1cfa: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4055;

    // 0x1407c1d01: sub rsi, rax
    rsi = t230;

    // 0x1407c1d04: sub r10, rax
    r10 = t231;

    // 0x1407c1d0c: add rcx, rsi
    rcx = v6824;

    // 0x1407c1d0f: sub r10, rsi
    r10 = v6842;

    // 0x1407c1d17: add r10, rcx
    r10 = v6854;

    // 0x1407c1d1a: mov cl, byte ptr [rbp - 2]
    rcx = t232;

    // 0x1407c1d20: mov rax, qword ptr [rbp - 0xa0]
    rax = v4929;

    // 0x1407c1d27: or rax, qword ptr [rbp - 0xb8]
    rax = t233;

    // 0x1407c1d2e: setne al
    rax = t234;

    // 0x1407c1d31: or al, cl
    rax = t234;

    // 0x1407c1d33: and al, r9b
    rax = t235;

    // 0x1407c1d36: mov rcx, r12
    rcx = v6363;

    // 0x1407c1d39: or rcx, rdx
    rcx = v6790;

    // 0x1407c1d3c: movzx eax, al
    rax = t236;

    // 0x1407c1d3f: or rcx, rax
    rcx = t237;

    // 0x1407c1d42: or rcx, rdi
    rcx = v6929;

    // 0x1407c1d4f: imul rdx, rcx
    rdx = t238;

    // 0x1407c1d5d: add rax, rdx
    rax = t239;

    // 0x1407c1d60: imul rax, qword ptr [rbp - 0xf0]
    rax = t240;

    // 0x1407c1d68: mov r11, qword ptr [rbp - 0x108]
    r11 = v3762;

    // 0x1407c1d72: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4541;

    // 0x1407c1d7c: setns dl
    rdx = t241;

    // 0x1407c1d7f: or cl, dl
    rcx = t242;

    // 0x1407c1d81: lea edi, [r14 + rdx]
    rdi = t243;

    // 0x1407c1d85: mov ebx, edi
    rbx = t243;

    // 0x1407c1d87: sub dil, cl
    rdi = t244;

    // 0x1407c1d8a: and bl, 7
    rbx = t245;

    // 0x1407c1d8f: seta r8b
    r8 = t246;

    // 0x1407c1d93: and dil, 7
    rdi = t244;

    // 0x1407c1d9a: seta dl
    rdx = t247;

    // 0x1407c1da7: mov r9, qword ptr [rbp - 0x118]
    r9 = v3272;

    // 0x1407c1dae: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4094;

    // 0x1407c1db9: mov ecx, r8d
    rcx = t248;

    // 0x1407c1dbc: sub cl, dl
    rcx = t249;

    // 0x1407c1dbe: mov ebx, ecx
    rbx = t250;

    // 0x1407c1dc0: shl cl, 3
    rcx = t251;

    // 0x1407c1dc3: or cl, dil
    rcx = t251;

    // 0x1407c1dc6: and bl, 7
    rbx = t252;

    // 0x1407c1dcd: lea edi, [r8 + r14]
    rdi = t253;

    // 0x1407c1dd1: and dil, 7
    rdi = t254;

    // 0x1407c1dd5: sete r9b
    r9 = t255;

    // 0x1407c1dd9: and r9b, r8b
    r9 = t256;

    // 0x1407c1ddf: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2673;

    // 0x1407c1de3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5996;

    // 0x1407c1dea: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6314;

    // 0x1407c1df2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6388;

    // 0x1407c1e08: seta bl
    rbx = t257;

    // 0x1407c1e12: mov r10, rdi
    r10 = v7118;

    // 0x1407c1e15: mov rax, r14
    rax = v7084;

    // 0x1407c1e18: add al, dl
    rax = t258;

    // 0x1407c1e1a: neg al
    rax = t259;

    // 0x1407c1e1e: sete al
    rax = t260;

    // 0x1407c1e21: and al, dl
    rax = t261;

    // 0x1407c1e23: or al, bl
    rax = t262;

    // 0x1407c1e25: sub r9b, al
    r9 = t263;

    // 0x1407c1e28: shl r9b, 6
    r9 = t264;

    // 0x1407c1e2c: and cl, 0x3f
    rcx = t265;

    // 0x1407c1e2f: or cl, r9b
    rcx = t266;

    // 0x1407c1e32: mov rax, r11
    rax = v6963;

    // 0x1407c1e35: and rax, 0xffffffffffffff00
    rax = t267;

    // 0x1407c1e3b: movzx ecx, cl
    rcx = t268;

    // 0x1407c1e3e: or rcx, rax
    rcx = t269;

    // 0x1407c1e41: mov rax, r11
    rax = v6963;

    // 0x1407c1e44: sub rax, rcx
    rax = t270;

    // 0x1407c1e4b: add rax, rcx
    rax = v7279;

    // 0x1407c1e5f: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4622;

    // 0x1407c1e66: imul rax, r9
    rax = t271;

    // 0x1407c1e74: add rcx, rax
    rcx = t272;

    // 0x1407c1e77: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6054;

    // 0x1407c1e7b: imul rcx, rdx
    rcx = t273;

    // 0x1407c1e7f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4526;

    // 0x1407c1e86: imul rdx, rdi
    rdx = t274;

    // 0x1407c1e94: imul rsi, rdx
    rsi = t275;

    // 0x1407c1e98: add rsi, rdi
    rsi = t276;

    // 0x1407c1e9b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5140;

    // 0x1407c1ea2: sub r8, rdi
    r8 = t277;

    // 0x1407c1eaf: imul rdi, rdx
    rdi = t278;

    // 0x1407c1eb3: add r8, rdi
    r8 = t279;

    // 0x1407c1eb6: mov r11, qword ptr [rbp - 0x28]
    r11 = v5306;

    // 0x1407c1eba: imul r8, r11
    r8 = v7379;

    // 0x1407c1ebe: add rsi, r8
    rsi = t280;

    // 0x1407c1ec1: sub rdi, r8
    rdi = t281;

    // 0x1407c1ec4: mov r8, qword ptr [rbp - 0x50]
    r8 = v5473;

    // 0x1407c1ec8: or r12, r8
    r12 = v7409;

    // 0x1407c1ecf: add rdi, rsi
    rdi = v7393;

    // 0x1407c1ee3: add rdx, qword ptr [rbp - 0xd8]
    rdx = t282;

    // 0x1407c1eea: imul rdx, qword ptr [rbp - 0x48]
    rdx = t283;

    // 0x1407c1eef: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5491;

    // 0x1407c1ef6: sub rdi, rdx
    rdi = t284;

    // 0x1407c1f03: add rsi, rdi
    rsi = t285;

    // 0x1407c1f06: add rdx, qword ptr [rbp - 0x68]
    rdx = t286;

    // 0x1407c1f14: add rdi, rdx
    rdi = t287;

    // 0x1407c1f1b: add rdi, rsi
    rdi = v7485;

    // 0x1407c1f2f: imul rdx, r9
    rdx = t288;

    // 0x1407c1f33: sub rax, rcx
    rax = t289;

    // 0x1407c1f40: add rsi, rax
    rsi = t290;

    // 0x1407c1f43: imul rsi, r11
    rsi = v7532;

    // 0x1407c1f47: sub rax, rsi
    rax = t291;

    // 0x1407c1f54: add rdi, rax
    rdi = t292;

    // 0x1407c1f5b: sub rax, rdi
    rax = v7544;

    // 0x1407c1f68: add r8, rax
    r8 = t293;

    // 0x1407c1f70: sub rax, r8
    rax = v7566;

    // 0x1407c1f7d: add r9, rax
    r9 = t294;

    // 0x1407c1f85: add rdx, qword ptr [rbp - 0x70]
    rdx = t295;

    // 0x1407c1f89: add rdx, rcx
    rdx = t296;

    // 0x1407c1f8c: add rdx, rsi
    rdx = t297;

    // 0x1407c1f8f: add rdx, rdi
    rdx = v7626;

    // 0x1407c1f92: add rdx, r8
    rdx = v7634;

    // 0x1407c1f95: add rdx, r9
    rdx = v7642;

    // 0x1407c1fa2: add rax, rdx
    rax = t298;

    // 0x1407c1fa5: add rax, qword ptr [rbp - 0x20]
    rax = t299;

    // 0x1407c1fa9: mov r12, r10
    r12 = v7194;

    // 0x1407c1fb3: pop rbp
    rbp = v2057;

    // 0x1403da9ad: mov rsp, r12
    rsp = v7676;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7133;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7146;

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
    r9 = v6780;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6874;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6959;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7300;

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
    rdx = v7422;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7710;

    // 0x14014ff7b: mov rax, rcx
    rax = v7704;

    // 0x14014ff88: mov r10, rsi
    r10 = v7838;

    // 0x14014ff8b: imul r10, r8
    r10 = t300;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7846;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t301;

    // 0x14014ff96: mov rcx, r10
    rcx = v7846;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t302;

    // 0x14014ff9d: shr rbx, cl
    rbx = t303;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7760;

    // 0x14014ffa3: xor rbx, r10
    rbx = t304;

    // 0x14014ffa6: imul rbx, r8
    rbx = t305;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t306;

    // 0x14014ffad: shl rax, 0x30
    rax = t307;

    // 0x14014ffb1: or rax, r9
    rax = t308;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t309;

    // 0x14014ffc9: neg rcx
    rcx = t310;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t311;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t312;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t313;

    // 0x14014fff8: imul rdx, rbx
    rdx = t314;

    // 0x140150003: sub r9, rdx
    r9 = t315;

    // 0x140150006: mov rdx, rax
    rdx = v7902;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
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
    *(uint8_t*)0x7fff001fee77 = t323;
    *(uint8_t*)0x7fff001fee76 = t324;
    *(uint8_t*)0x7fff001fee75 = t325;
    *(uint8_t*)0x7fff001fee74 = t326;
    *(uint8_t*)0x7fff001fee73 = t327;
    *(uint8_t*)0x7fff001fee72 = t328;
    *(uint8_t*)0x7fff001fee71 = t329;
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
    *(uint8_t*)0x7fff001fee97 = t330;
    *(uint8_t*)0x7fff001fee96 = t331;
    *(uint8_t*)0x7fff001fee95 = t332;
    *(uint8_t*)0x7fff001fee94 = t333;
    *(uint8_t*)0x7fff001fee93 = t334;
    *(uint8_t*)0x7fff001fee92 = t335;
    *(uint8_t*)0x7fff001fee91 = t336;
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
    *(uint8_t*)0x7fff001feecf = t337;
    *(uint8_t*)0x7fff001feece = t338;
    *(uint8_t*)0x7fff001feecd = t339;
    *(uint8_t*)0x7fff001feecc = t340;
    *(uint8_t*)0x7fff001feecb = t341;
    *(uint8_t*)0x7fff001feeca = t342;
    *(uint8_t*)0x7fff001feec9 = t343;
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
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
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
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t358;
    *(uint8_t*)0x7fff001fef3e = t359;
    *(uint8_t*)0x7fff001fef3d = t360;
    *(uint8_t*)0x7fff001fef3c = t361;
    *(uint8_t*)0x7fff001fef3b = t362;
    *(uint8_t*)0x7fff001fef3a = t363;
    *(uint8_t*)0x7fff001fef39 = t364;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t365;
    *(uint8_t*)0x7fff001fef46 = t366;
    *(uint8_t*)0x7fff001fef45 = t367;
    *(uint8_t*)0x7fff001fef44 = t368;
    *(uint8_t*)0x7fff001fef43 = t369;
    *(uint8_t*)0x7fff001fef42 = t370;
    *(uint8_t*)0x7fff001fef41 = t371;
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
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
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
    *(uint8_t*)0x7fff001fef97 = t379;
    *(uint8_t*)0x7fff001fef96 = t380;
    *(uint8_t*)0x7fff001fef95 = t381;
    *(uint8_t*)0x7fff001fef94 = t382;
    *(uint8_t*)0x7fff001fef93 = t383;
    *(uint8_t*)0x7fff001fef92 = t384;
    *(uint8_t*)0x7fff001fef91 = t385;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t386;
    *(uint8_t*)0x7fff001fef9e = t387;
    *(uint8_t*)0x7fff001fef9d = t388;
    *(uint8_t*)0x7fff001fef9c = t389;
    *(uint8_t*)0x7fff001fef9b = t390;
    *(uint8_t*)0x7fff001fef9a = t391;
    *(uint8_t*)0x7fff001fef99 = t392;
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
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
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

    // 0x14045152f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141776f91: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141776fa2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407c10c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407c10d4: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t400;
    *(uint8_t*)0x7fff001fedbe = t401;
    *(uint8_t*)0x7fff001fedbd = t402;
    *(uint8_t*)0x7fff001fedbc = t403;
    *(uint8_t*)0x7fff001fedbb = t404;
    *(uint8_t*)0x7fff001fedba = t405;
    *(uint8_t*)0x7fff001fedb9 = t406;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1407c10fc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe01b20996d2afe9a;

    // 0x1407c1119: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1dec98a6a40ad2ca;

    // 0x1407c1122: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2861;

    // 0x1407c1132: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1dec98a6a40ad2c9;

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
    *(uint64_t*)0x7fff001fede8 = v3036;

    // 0x1407c11b3: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3063;

    // 0x1407c11ce: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x34e31eac0bb7e2f5;

    // 0x1407c11d1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1407c11e1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x34e31eac0bb7e2f6;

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
    *(uint8_t*)0x7fff001fed2f = t407;
    *(uint8_t*)0x7fff001fed2e = t408;
    *(uint8_t*)0x7fff001fed2d = t409;
    *(uint8_t*)0x7fff001fed2c = t410;
    *(uint8_t*)0x7fff001fed2b = t411;
    *(uint8_t*)0x7fff001fed2a = t412;
    *(uint8_t*)0x7fff001fed29 = t413;
    *(uint64_t*)0x7fff001fed28 = v3762;

    // 0x1407c1418: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t414;
    *(uint8_t*)0x7fff001fed46 = t415;
    *(uint8_t*)0x7fff001fed45 = t416;
    *(uint8_t*)0x7fff001fed44 = t417;
    *(uint8_t*)0x7fff001fed43 = t418;
    *(uint8_t*)0x7fff001fed42 = t419;
    *(uint8_t*)0x7fff001fed41 = t420;
    *(uint64_t*)0x7fff001fed40 = v3815;

    // 0x1407c144e: cmp rcx, rbx
    *(bytes<0>*)<sym> = t421;

    // 0x1407c1451: adc r8d, edx
    *(bytes<0>*)<sym> = t422;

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
    *(uint8_t*)0x7fff001fed77 = t423;
    *(uint8_t*)0x7fff001fed76 = t424;
    *(uint8_t*)0x7fff001fed75 = t425;
    *(uint8_t*)0x7fff001fed74 = t426;
    *(uint8_t*)0x7fff001fed73 = t427;
    *(uint8_t*)0x7fff001fed72 = t428;
    *(uint8_t*)0x7fff001fed71 = t429;
    *(uint64_t*)0x7fff001fed70 = v4055;

    // 0x1407c1485: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4094;

    // 0x1407c15b4: cmp r10, rcx
    *(bytes<0>*)<sym> = t430;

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
    *(uint8_t*)0x7fff001fedaf = t431;
    *(uint8_t*)0x7fff001fedae = t432;
    *(uint8_t*)0x7fff001fedad = t433;
    *(uint8_t*)0x7fff001fedac = t434;
    *(uint8_t*)0x7fff001fedab = t435;
    *(uint8_t*)0x7fff001fedaa = t436;
    *(uint8_t*)0x7fff001feda9 = t437;
    *(uint64_t*)0x7fff001feda8 = v4472;

    // 0x1407c15cd: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t438;
    *(uint8_t*)0x7fff001fee06 = t439;
    *(uint8_t*)0x7fff001fee05 = t440;
    *(uint8_t*)0x7fff001fee04 = t441;
    *(uint8_t*)0x7fff001fee03 = t442;
    *(uint8_t*)0x7fff001fee02 = t443;
    *(uint8_t*)0x7fff001fee01 = t444;
    *(uint64_t*)0x7fff001fee00 = v4485;

    // 0x1407c15d8: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t445;
    *(uint8_t*)0x7fff001fed6e = t446;
    *(uint8_t*)0x7fff001fed6d = t447;
    *(uint8_t*)0x7fff001fed6c = t448;
    *(uint8_t*)0x7fff001fed6b = t449;
    *(uint8_t*)0x7fff001fed6a = t450;
    *(uint8_t*)0x7fff001fed69 = t451;
    *(uint64_t*)0x7fff001fed68 = v4498;

    // 0x1407c15e6: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t452;
    *(uint8_t*)0x7fff001fed9e = t453;
    *(uint8_t*)0x7fff001fed9d = t454;
    *(uint8_t*)0x7fff001fed9c = t455;
    *(uint8_t*)0x7fff001fed9b = t456;
    *(uint8_t*)0x7fff001fed9a = t457;
    *(uint8_t*)0x7fff001fed99 = t458;
    *(uint64_t*)0x7fff001fed98 = v4511;

    // 0x1407c15fb: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t459;
    *(uint8_t*)0x7fff001fed36 = t460;
    *(uint8_t*)0x7fff001fed35 = t461;
    *(uint8_t*)0x7fff001fed34 = t462;
    *(uint8_t*)0x7fff001fed33 = t463;
    *(uint8_t*)0x7fff001fed32 = t464;
    *(uint8_t*)0x7fff001fed31 = t465;
    *(uint64_t*)0x7fff001fed30 = v4526;

    // 0x1407c160a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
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
    *(bytes<0>*)<sym> = t466;

    // 0x1407c166d: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t467;
    *(uint8_t*)0x7fff001fed56 = t468;
    *(uint8_t*)0x7fff001fed55 = t469;
    *(uint8_t*)0x7fff001fed54 = t470;
    *(uint8_t*)0x7fff001fed53 = t471;
    *(uint8_t*)0x7fff001fed52 = t472;
    *(uint8_t*)0x7fff001fed51 = t473;
    *(uint64_t*)0x7fff001fed50 = v4622;

    // 0x1407c1715: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4814;

    // 0x1407c1720: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t474;
    *(uint8_t*)0x7fff001fed7e = t475;
    *(uint8_t*)0x7fff001fed7d = t476;
    *(uint8_t*)0x7fff001fed7c = t477;
    *(uint8_t*)0x7fff001fed7b = t478;
    *(uint8_t*)0x7fff001fed7a = t479;
    *(uint8_t*)0x7fff001fed79 = t480;
    *(uint64_t*)0x7fff001fed78 = v4831;

    // 0x1407c1737: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t481;
    *(uint8_t*)0x7fff001fedb6 = t482;
    *(uint8_t*)0x7fff001fedb5 = t483;
    *(uint8_t*)0x7fff001fedb4 = t484;
    *(uint8_t*)0x7fff001fedb3 = t485;
    *(uint8_t*)0x7fff001fedb2 = t486;
    *(uint8_t*)0x7fff001fedb1 = t487;
    *(uint64_t*)0x7fff001fedb0 = v4524;

    // 0x1407c176d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t488;
    *(uint8_t*)0x7fff001fed96 = t489;
    *(uint8_t*)0x7fff001fed95 = t490;
    *(uint8_t*)0x7fff001fed94 = t491;
    *(uint8_t*)0x7fff001fed93 = t492;
    *(uint8_t*)0x7fff001fed92 = t493;
    *(uint8_t*)0x7fff001fed91 = t494;
    *(uint64_t*)0x7fff001fed90 = v4929;

    // 0x1407c177e: movzx ecx, bl
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x1407c1781: and r9d, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x1407c1787: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t498;
    *(uint8_t*)0x7fff001fedee = t499;
    *(uint8_t*)0x7fff001feded = t500;
    *(uint8_t*)0x7fff001fedec = t501;
    *(uint8_t*)0x7fff001fedeb = t502;
    *(uint8_t*)0x7fff001fedea = t503;
    *(uint8_t*)0x7fff001fede9 = t504;
    *(uint64_t*)0x7fff001fede8 = v4956;

    // 0x1407c17ba: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t505;
    *(uint8_t*)0x7fff001fed5e = t506;
    *(uint8_t*)0x7fff001fed5d = t507;
    *(uint8_t*)0x7fff001fed5c = t508;
    *(uint8_t*)0x7fff001fed5b = t509;
    *(uint8_t*)0x7fff001fed5a = t510;
    *(uint8_t*)0x7fff001fed59 = t511;
    *(uint64_t*)0x7fff001fed58 = v5027;

    // 0x1407c188b: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xbe;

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

    // 0x1407c1ade: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t512;
    *(uint8_t*)0x7fff001fee16 = t513;
    *(uint8_t*)0x7fff001fee15 = t514;
    *(uint8_t*)0x7fff001fee14 = t515;
    *(uint8_t*)0x7fff001fee13 = t516;
    *(uint8_t*)0x7fff001fee12 = t517;
    *(uint8_t*)0x7fff001fee11 = t518;
    *(uint64_t*)0x7fff001fee10 = v5996;

    // 0x1407c1b1f: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t519;
    *(uint8_t*)0x7fff001fee1e = t520;
    *(uint8_t*)0x7fff001fee1d = t521;
    *(uint8_t*)0x7fff001fee1c = t522;
    *(uint8_t*)0x7fff001fee1b = t523;
    *(uint8_t*)0x7fff001fee1a = t524;
    *(uint8_t*)0x7fff001fee19 = t525;
    *(uint64_t*)0x7fff001fee18 = v6054;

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
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5861;

    // 0x1407c1bbf: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t526;
    *(uint8_t*)0x7fff001fedfe = t527;
    *(uint8_t*)0x7fff001fedfd = t528;
    *(uint8_t*)0x7fff001fedfc = t529;
    *(uint8_t*)0x7fff001fedfb = t530;
    *(uint8_t*)0x7fff001fedfa = t531;
    *(uint8_t*)0x7fff001fedf9 = t532;
    *(uint64_t*)0x7fff001fedf8 = v6314;

    // 0x1407c1bf4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t533;
    *(uint8_t*)0x7fff001fee06 = t534;
    *(uint8_t*)0x7fff001fee05 = t535;
    *(uint8_t*)0x7fff001fee04 = t536;
    *(uint8_t*)0x7fff001fee03 = t537;
    *(uint8_t*)0x7fff001fee02 = t538;
    *(uint8_t*)0x7fff001fee01 = t539;
    *(uint64_t*)0x7fff001fee00 = v6388;

    // 0x1407c1c01: or eax, r8d
    *(bytes<0>*)<sym> = t540;

    // 0x1407c1c04: lea edi, [rbx + r8]
    *(bytes<0>*)<sym> = t540;

    // 0x1407c1c17: and edx, r11d
    *(bytes<0>*)<sym> = t541;

    // 0x1407c1c31: lea ebx, [r10 + rcx]
    *(bytes<0>*)<sym> = t542;

    // 0x1407c1c35: or r10d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x1407c1c3b: cmp eax, edx
    *(bytes<0>*)<sym> = t543;

    // 0x1407c1c43: cmp edi, edx
    *(bytes<0>*)<sym> = t543;

    // 0x1407c1c48: add ebx, r13d
    *(bytes<0>*)<sym> = t544;

    // 0x1407c1c4d: and edx, r11d
    *(bytes<0>*)<sym> = t545;

    // 0x1407c1c50: sub ebx, r10d
    *(bytes<0>*)<sym> = t546;

    // 0x1407c1c53: sub ebx, eax
    *(bytes<0>*)<sym> = t547;

    // 0x1407c1c55: and r11d, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x1407c1c6c: cmp r14d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x1407c1c73: add ecx, r13d
    *(bytes<0>*)<sym> = t550;

    // 0x1407c1c76: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t551;

    // 0x1407c1c85: cmp r11d, edx
    *(bytes<0>*)<sym> = t552;

    // 0x1407c1c8b: add r10d, eax
    *(bytes<0>*)<sym> = t553;

    // 0x1407c1c8e: neg r10d
    *(bytes<0>*)<sym> = t554;

    // 0x1407c1c91: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t555;

    // 0x1407c1cb7: movzx ecx, sil
    *(bytes<0>*)<sym> = t556;
    *(bytes<0>*)<sym> = t557;

    // 0x1407c1d3c: movzx eax, al
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x1407c1d6f: test r11d, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x1407c1d81: lea edi, [r14 + rdx]
    *(bytes<0>*)<sym> = t561;

    // 0x1407c1d8d: cmp dl, bl
    *(bytes<0>*)<sym> = t562;

    // 0x1407c1d97: cmp dil, bl
    *(bytes<0>*)<sym> = t563;

    // 0x1407c1db5: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7036;

    // 0x1407c1db9: mov ecx, r8d
    *(bytes<0>*)<sym> = t564;

    // 0x1407c1dbe: mov ebx, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x1407c1dcd: lea edi, [r8 + r14]
    *(bytes<0>*)<sym> = t564;

    // 0x1407c1ddc: cmp bl, dil
    *(bytes<0>*)<sym> = t566;

    // 0x1407c1de7: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = t567;
    *(uint8_t*)0x7fff001fee46 = t568;
    *(uint8_t*)0x7fff001fee45 = t569;
    *(uint8_t*)0x7fff001fee44 = t570;
    *(uint8_t*)0x7fff001fee43 = t571;
    *(uint8_t*)0x7fff001fee42 = t572;
    *(uint8_t*)0x7fff001fee41 = t573;
    *(uint64_t*)0x7fff001fee40 = v7120;

    // 0x1407c1dee: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t574;
    *(uint8_t*)0x7fff001fee4e = t575;
    *(uint8_t*)0x7fff001fee4d = t576;
    *(uint8_t*)0x7fff001fee4c = t577;
    *(uint8_t*)0x7fff001fee4b = t578;
    *(uint8_t*)0x7fff001fee4a = t579;
    *(uint8_t*)0x7fff001fee49 = t580;
    *(uint64_t*)0x7fff001fee48 = v7133;

    // 0x1407c1df6: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t581;
    *(uint8_t*)0x7fff001fee76 = t582;
    *(uint8_t*)0x7fff001fee75 = t583;
    *(uint8_t*)0x7fff001fee74 = t584;
    *(uint8_t*)0x7fff001fee73 = t585;
    *(uint8_t*)0x7fff001fee72 = t586;
    *(uint8_t*)0x7fff001fee71 = t587;
    *(uint64_t*)0x7fff001fee70 = v7146;

    // 0x1407c1dfa: mov qword ptr [rdi + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t588;
    *(uint8_t*)0x7fff001fef2e = t589;
    *(uint8_t*)0x7fff001fef2d = t590;
    *(uint8_t*)0x7fff001fef2c = t591;
    *(uint8_t*)0x7fff001fef2b = t592;
    *(uint8_t*)0x7fff001fef2a = t593;
    *(uint8_t*)0x7fff001fef29 = t594;
    *(uint64_t*)0x7fff001fef28 = v6780;

    // 0x1407c1e01: mov qword ptr [rdi + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t595;
    *(uint8_t*)0x7fff001fef36 = t596;
    *(uint8_t*)0x7fff001fef35 = t597;
    *(uint8_t*)0x7fff001fef34 = t598;
    *(uint8_t*)0x7fff001fef33 = t599;
    *(uint8_t*)0x7fff001fef32 = t600;
    *(uint8_t*)0x7fff001fef31 = t601;
    *(uint64_t*)0x7fff001fef30 = v6874;

    // 0x1407c1e0b: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t602;
    *(uint8_t*)0x7fff001fef3e = t603;
    *(uint8_t*)0x7fff001fef3d = t604;
    *(uint8_t*)0x7fff001fef3c = t605;
    *(uint8_t*)0x7fff001fef3b = t606;
    *(uint8_t*)0x7fff001fef3a = t607;
    *(uint8_t*)0x7fff001fef39 = t608;
    *(uint64_t*)0x7fff001fef38 = v6959;

    // 0x1407c1e1c: test al, 7
    *(bytes<0>*)<sym> = t609;

    // 0x1407c1e3b: movzx ecx, cl
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x1407c1e4e: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t612;
    *(uint8_t*)0x7fff001fef66 = t613;
    *(uint8_t*)0x7fff001fef65 = t614;
    *(uint8_t*)0x7fff001fef64 = t615;
    *(uint8_t*)0x7fff001fef63 = t616;
    *(uint8_t*)0x7fff001fef62 = t617;
    *(uint8_t*)0x7fff001fef61 = t618;
    *(uint64_t*)0x7fff001fef60 = v7300;

    // 0x1407c1ed2: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t619;
    *(uint8_t*)0x7fff001fefb6 = t620;
    *(uint8_t*)0x7fff001fefb5 = t621;
    *(uint8_t*)0x7fff001fefb4 = t622;
    *(uint8_t*)0x7fff001fefb3 = t623;
    *(uint8_t*)0x7fff001fefb2 = t624;
    *(uint8_t*)0x7fff001fefb1 = t625;
    *(uint64_t*)0x7fff001fefb0 = v7422;

    // 0x1407c1f1e: mov qword ptr [r10 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t626;
    *(uint8_t*)0x7fff001fefde = t627;
    *(uint8_t*)0x7fff001fefdd = t628;
    *(uint8_t*)0x7fff001fefdc = t629;
    *(uint8_t*)0x7fff001fefdb = t630;
    *(uint8_t*)0x7fff001fefda = t631;
    *(uint8_t*)0x7fff001fefd9 = t632;
    *(uint64_t*)0x7fff001fefd8 = v7497;

    // 0x1403da9b0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa9;
    *(uint64_t*)0x7fff001fee38 = 0x1403da9b5;

    // 0x1403da9bd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa9;
    *(uint64_t*)0x7fff001feff8 = 0x1403da9c1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t633;
    *(uint8_t*)0x7fff001feff6 = t634;
    *(uint8_t*)0x7fff001feff5 = t635;
    *(uint8_t*)0x7fff001feff4 = t636;
    *(uint8_t*)0x7fff001feff3 = t637;
    *(uint8_t*)0x7fff001feff2 = t638;
    *(uint8_t*)0x7fff001feff1 = t639;
    *(uint64_t*)0x7fff001feff0 = v7716;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t640;
    *(uint8_t*)0x7fff001fefee = t641;
    *(uint8_t*)0x7fff001fefed = t642;
    *(uint8_t*)0x7fff001fefec = t643;
    *(uint8_t*)0x7fff001fefeb = t644;
    *(uint8_t*)0x7fff001fefea = t645;
    *(uint8_t*)0x7fff001fefe9 = t646;
    *(uint64_t*)0x7fff001fefe8 = v7724;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t647;
    *(uint8_t*)0x7fff001fefe6 = t648;
    *(uint8_t*)0x7fff001fefe5 = t649;
    *(uint8_t*)0x7fff001fefe4 = t650;
    *(uint8_t*)0x7fff001fefe3 = t651;
    *(uint8_t*)0x7fff001fefe2 = t652;
    *(uint8_t*)0x7fff001fefe1 = t653;
    *(uint64_t*)0x7fff001fefe0 = v7756;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t654;
    *(uint8_t*)0x7fff001fefde = t655;
    *(uint8_t*)0x7fff001fefdd = t656;
    *(uint8_t*)0x7fff001fefdc = t657;
    *(uint8_t*)0x7fff001fefdb = t658;
    *(uint8_t*)0x7fff001fefda = t659;
    *(uint8_t*)0x7fff001fefd9 = t660;
    *(uint64_t*)0x7fff001fefd8 = v7754;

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
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;
```
