# Devirtualized pseudocode — chain driver_1403e60ce

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e60ce` |
| seed | `0xd4c21235fe4b6645` |
| insns_emulated | `4000` |
| expected_insns | `1055` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2546a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1951 |
| raw mem_writes | 5565 |
| stmts after lifting | 3924 |
| constant-only writes before fold | 1998 |
| constant-only writes after fold  | 1998 |
| byte-stores coalesced | 186 |
| stmts killed by DCE | 1344 |
| CSE duplicate RHS avoided | 97 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.01 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2546c
```

## CSE common sub-expressions

```
    t1 = (v3613 ^ v3611)
    t2 = (v3615 * v3611)
    t3 = (v3626 >> 0x3c)
    t4 = (v3635 >> 0x20)
    t5 = (v3637 >> (zext<64>(extract<7:0>(v3628)) & 0x3f))
    t6 = (v3644 ^ v3622)
    t7 = (v3651 * v3611)
    t8 = (v3664 ^ v3662)
    t9 = (v3666 * v3662)
   t10 = (v3677 >> 0x3c)
   t11 = (v3686 >> 0x20)
   t12 = (v3688 >> (zext<64>(extract<7:0>(v3679)) & 0x3f))
   t13 = (v3695 ^ v3673)
   t14 = (v3702 * v3662)
   t15 = (v3709 ^ v3658)
   t16 = (v3720 ^ v3713)
   t17 = (v3742 ^ v3729)
   t18 = (v3744 * v3729)
   t19 = (v3755 >> 0x3c)
   t20 = (v3764 >> 0x20)
   t21 = (v3766 >> (zext<64>(extract<7:0>(v3757)) & 0x3f))
   t22 = (v3773 ^ v3751)
   t23 = (v3780 * v3729)
   t24 = (v3787 ^ v3658)
   t25 = (v3800 ^ v3798)
   t26 = (v3802 * v3798)
   t27 = (v3813 >> 0x3c)
   t28 = (v3822 >> 0x20)
   t29 = (v3824 >> (zext<64>(extract<7:0>(v3815)) & 0x3f))
   t30 = (v3838 ^ v3791)
   t31 = (v3840 | v3722)
   t32 = (v3831 ^ v3809)
   t33 = (v3854 * v3798)
   t34 = (v3861 ^ v3658)
   t35 = (v3872 ^ v3865)
   t36 = (v3874 | v3847)
   t37 = concat(extract<63:8>(v3722), ((v3915 == 0) ? 0x1 : 0x0))
   t38 = (v3919 >> 0x3c)
   t39 = (v3928 >> 0x1e)
   t40 = zext<?>(v3939)
   t41 = zext<?>(v3942)
   t42 = zext<?>(v3950)
   t43 = zext<?>(v3953)
   t44 = zext<?>(v3961)
   t45 = zext<?>(v3975)
   t46 = zext<?>(v3991)
   t47 = zext<?>(v4000)
   t48 = concat(extract<63:8>(v3921), (extract<7:0>(v3921) + zext<?>(v4010)))
   t49 = concat(extract<63:8>(v3921), ((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8))
   t50 = concat(extract<63:8>(v3921), (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3))
   t51 = (v4038 >> 0x3f)
   t52 = concat(0x6d39f9, (0xdf ^ extract<7:0>(v4040)))
   t53 = zext<?>(v4056)
   t54 = concat(extract<63:8>(v4057), (extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)))
   t55 = concat(extract<63:8>(v4057), ((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0xdf ^ extract<7:0>(v4040))))
   t56 = concat(extract<63:8>(v4057), (((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0xdf ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)))
   t57 = concat(extract<63:8>(v4057), ((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0xdf ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1))
   t58 = concat(extract<63:8>(v4057), (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0xdf ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0)))
   t59 = concat(extract<63:8>(v4040), (extract<7:0>(v4040) ^ (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0xdf ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0))))
   t60 = concat(extract<63:8>(v4040), ((extract<7:0>(v4040) ^ (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0xdf ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0))) & (0xdf ^ extract<7:0>(v4040))))
   t61 = concat(extract<63:8>(v4040), (((extract<7:0>(v4040) ^ (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0xdf ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0))) & (0xdf ^ extract<7:0>(v4040))) ^ (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0xdf ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0))))
   t62 = zext<?>(v4145)
   t63 = (v4148 * v4146)
   t64 = (v4164 - v4150)
   t65 = (v4150 + v3883)
   t66 = (v4082 - v4180)
   t67 = (v4194 + v4190)
   t68 = (v4202 - v4212)
   t69 = (v4224 + v4216)
   t70 = (v4180 + v3326)
   t71 = (v4234 + v4212)
   t72 = (v4242 + v4252)
   t73 = (v4287 * v4154)
   t74 = (v4289 - v4326)
   t75 = (v4326 + v4270)
   t76 = (v4299 - v4338)
   t77 = (v4350 + v4346)
   t78 = (v4358 - v4366)
   t79 = (v4378 + v4370)
   t80 = (v4338 + v3326)
   t81 = (v4388 + v4366)
   t82 = (v4407 + v4415)
   t83 = (v4459 * v4154)
   t84 = (v4461 - v4498)
   t85 = (v4498 + v4440)
   t86 = (v4471 - v4521)
   t87 = (v4533 + v4529)
   t88 = (v4541 - v4549)
   t89 = (v4561 + v4553)
   t90 = (v4521 + v3200)
   t91 = (v4571 + v4549)
   t92 = (v4579 + v4587)
   t93 = (v4689 ^ v4687)
   t94 = (v4691 * v4687)
   t95 = (v4702 >> 0x3c)
   t96 = (v4711 >> 0x20)
   t97 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t98 = (v4720 ^ v4698)
   t99 = (v4736 ^ v4734)
  t100 = (v4738 * v4734)
  t101 = (v4749 >> 0x3c)
  t102 = (v4758 >> 0x20)
  t103 = (v4760 >> (zext<64>(extract<7:0>(v4751)) & 0x3f))
  t104 = (v4727 * v4687)
  t105 = (v4767 ^ v4745)
  t106 = (v4778 * v4734)
  t107 = (v4774 ^ v4785)
  t108 = (v4798 ^ v4796)
  t109 = (v4800 * v4796)
  t110 = (v4811 >> 0x3c)
  t111 = (v4820 >> 0x20)
  t112 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
  t113 = (v4836 + v4789)
  t114 = (v4829 ^ v4807)
  t115 = (v4846 * v4796)
  t116 = (v4853 ^ v4785)
  t117 = (v4864 ^ v4857)
  t118 = (v4875 ^ v4873)
  t119 = (v4888 * v4873)
  t120 = (v4899 >> 0x3c)
  t121 = (v4908 >> 0x20)
  t122 = (v4910 >> (zext<64>(extract<7:0>(v4901)) & 0x3f))
  t123 = (v4917 ^ v4895)
  t124 = (v4924 * v4873)
  t125 = (v4931 ^ v4785)
  t126 = (v4942 ^ v4935)
  t127 = (v4944 | v4866)
  t128 = concat(0x0, ((v4963 == 1) ? 0x1 : 0x0))
  t129 = (v4969 ^ v4967)
  t130 = (v4971 * v4967)
  t131 = (v4982 >> 0x3c)
  t132 = (v4991 >> 0x20)
  t133 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
  t134 = (v5000 ^ v4978)
  t135 = (v5007 * v4967)
  t136 = (v5014 ^ v4785)
  t137 = concat(0x0, ((v5033 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v5039)
  t139 = (v4838 * v5040)
  t140 = (v5062 - v5058)
  t141 = (v5064 * v4154)
  t142 = (v5072 + v5058)
  t143 = (v5397 - v5076)
  t144 = (v5518 - v5076)
  t145 = (v5520 - v5407)
  t146 = (v5578 + v5528)
  t147 = (v5634 + v5076)
  t148 = (v5644 - v5636)
  t149 = (v5606 - v5076)
  t150 = (v5671 - v5407)
  t151 = (v5687 - v5667)
  t152 = (v5743 + v5695)
  t153 = (v6106 - v5076)
  t154 = (v6108 - v5407)
  t155 = (v6124 - v5667)
  t156 = (v6132 - v5835)
  t157 = (v6148 + v6140)
  t158 = (v5636 + v3255)
  t159 = (v6158 + v5667)
  t160 = (v6166 + v5835)
  t161 = (v6237 >> 0x3e)
  t162 = (v6246 - v6239)
  t163 = (v6258 | v4154)
  t164 = (v6265 | v5040)
  t165 = (v6298 >> 0x30)
  t166 = (v6307 * v6248)
  t167 = (v6300 - v6239)
  t168 = (v6239 + v6320)
  t169 = (v6324 - v6320)
  t170 = (v6248 - v6320)
  t171 = (v6332 + v6356)
  t172 = (v6368 - v6356)
  t173 = (v6387 + v6360)
  t174 = concat(extract<63:8>(v6360), 0xde)
  t175 = (v6421 - v6423)
  t176 = zext<?>(v6435)
  t177 = zext<?>(v6443)
  t178 = (v6444 | v6391)
  t179 = (v6425 * v6451)
  t180 = (v6480 + v6423)
  t181 = zext<?>(v6505)
  t182 = zext<?>(v6510)
  t183 = zext<?>(v6518)
  t184 = zext<?>(v6523)
  t185 = zext<?>(v6592)
  t186 = zext<?>(v6597)
  t187 = zext<?>(v6605)
  t188 = zext<?>(v6608)
  t189 = zext<?>(v6623)
  t190 = zext<?>(v6638)
  t191 = (v6646 >> 0x1e)
  t192 = zext<?>(v6655)
  t193 = zext<?>(v6658)
  t194 = (v6673 >> 0x1e)
  t195 = zext<?>(v6682)
  t196 = zext<?>(v6685)
  t197 = zext<?>(v6693)
  t198 = zext<?>(v6696)
  t199 = zext<?>(v6704)
  t200 = zext<?>(v6709)
  t201 = concat(0x0, (((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, (((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0))
  t203 = (v6508 >> 0x3c)
  t204 = (v6759 >> 0x3c)
  t205 = zext<?>(v6768)
  t206 = concat(extract<63:8>(v6761), (extract<7:0>(v6761) | extract<7:0>(v6752)))
  t207 = concat(extract<63:8>(v6769), (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752))))
  t208 = zext<?>(v6786)
  t209 = zext<?>(v6795)
  t210 = zext<?>(v6802)
  t211 = (v6796 << 0x1e)
  t212 = (v6810 | v6639)
  t213 = zext<?>(v6824)
  t214 = zext<?>(v6827)
  t215 = concat(extract<63:8>(v6686), (((~(v6837) & ~(v6841)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v6845)
  t217 = concat(extract<63:8>(v6846), ((v6859 == 1) ? 0x1 : 0x0))
  t218 = concat(0x0, ((((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0) & ((v6859 == 1) ? 0x1 : 0x0)))
  t219 = concat(0x0, (((((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0) & ((v6859 == 1) ? 0x1 : 0x0)) | (((~(v6837) & ~(v6841)) == 1) ? 0x1 : 0x0)))
  t220 = concat(0x0, ((((((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0) & ((v6859 == 1) ? 0x1 : 0x0)) | (((~(v6837) & ~(v6841)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752)))))
  t221 = concat(extract<63:8>(v6828), (((~(v6887) & ~(v6891)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v6895)
  t223 = zext<?>(v6904)
  t224 = concat(extract<63:8>(v6803), ((v6918 == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0)))
  t226 = concat(extract<63:8>(v6828), ((((~(v6887) & ~(v6891)) == 1) ? 0x1 : 0x0) | ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0))))
  t227 = concat(0x0, (((((((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0) & ((v6859 == 1) ? 0x1 : 0x0)) | (((~(v6837) & ~(v6841)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752)))) - ((((~(v6887) & ~(v6891)) == 1) ? 0x1 : 0x0) | ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0)))))
  t228 = zext<?>(v6945)
  t229 = (v6946 << 0x3c)
  t230 = (v6817 & v6955)
  t231 = (v6957 | v6948)
  t232 = (v6971 - v6964)
  t233 = (v6981 * v6973)
  t234 = concat(0x0, (((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v7023)
  t236 = (v7024 << 0x1e)
  t237 = (v7034 | v6639)
  t238 = zext<?>(v7050)
  t239 = zext<?>(v7058)
  t240 = zext<?>(v7067)
  t241 = concat(extract<63:8>(v6803), (((~(v7077) & ~(v7081)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v7102)
  t243 = concat(0xbb19a512581caa, ((v7116 == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, ((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) & ((v7116 == 1) ? 0x1 : 0x0)))
  t245 = concat(0x0, (((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) & ((v7116 == 1) ? 0x1 : 0x0)) | (((~(v7077) & ~(v7081)) == 1) ? 0x1 : 0x0)))
  t246 = concat(0x0, ((((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) & ((v7116 == 1) ? 0x1 : 0x0)) | (((~(v7077) & ~(v7081)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752)))))
  t247 = (0xfffffffffffc4116 + (v7150 + v7152))
  t248 = concat(extract<63:8>(v6803), (((~(v7144) & ~(v7148)) == 1) ? 0x1 : 0x0))
  t249 = concat(extract<63:8>(v6803), ((((~(v7144) & ~(v7148)) == 1) ? 0x1 : 0x0) | ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0))))
  t250 = (v7041 & v7228)
  t251 = concat(0x0, (((((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) & ((v7116 == 1) ? 0x1 : 0x0)) | (((~(v7077) & ~(v7081)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752)))) - ((((~(v7144) & ~(v7148)) == 1) ? 0x1 : 0x0) | ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0)))))
  t252 = zext<?>(v7246)
  t253 = (v7247 << 0x3c)
  t254 = (v7230 | v7249)
  t255 = (v7256 - v6964)
  t256 = (v6983 + v6964)
  t257 = (v7263 - v6983)
  t258 = (v7281 - v6983)
  t259 = (v7271 + v7293)
  t260 = (v7283 - v7293)
  t261 = (v7313 + v7297)
  t262 = (v7336 * v5040)
  t263 = (v7342 + v7338)
  t264 = (v7344 * v4154)
  t265 = (v7361 * v7363)
  t266 = (v7338 - v7346)
  t267 = (v7150 + v7392)
  t268 = (v7423 * v7419)
  t269 = (v7425 + v7365)
  t270 = (v7437 * v7419)
  t271 = (v7463 * v7363)
  t272 = (v7465 + v7439)
  t273 = (v7392 - v7406)
  t274 = (v7342 + v7490)
  t275 = (v7521 * v7461)
  t276 = (v7523 + v7439)
  t277 = (v7429 + v7517)
  t278 = (v7672 - v7517)
  t279 = (v7674 + v7657)
  t280 = (v7664 + v7716)
  t281 = (v7706 - v7716)
  t282 = (v7736 + v7728)
  t283 = (v7780 - v7782)
  t284 = (v7792 + v7782)
  t285 = (v7815 - v7782)
  t286 = (v7825 + v7782)
  t287 = (v7848 - v7850)
  t288 = (v7852 * v6451)
  t289 = (v7860 + v7850)
  t290 = (v8027 * v5040)
  t291 = (v8041 + v8033)
  t292 = (v8033 - v8051)
  t293 = (v8063 + v8055)
  t294 = (v8055 - v8073)
  t295 = (v8087 + v8077)
  t296 = (v8029 + v3326)
  t297 = (v8101 + v7346)
  t298 = (v8109 + v7402)
  t299 = (v8125 + v8051)
  t300 = (v8133 + v8085)
  t301 = (v8157 + v8149)
  t302 = (v8159 + v7154)
  t303 = (v11827 - v11829)
  t304 = zext<?>(v11913)
  t305 = zext<?>(v11921)
  t306 = zext<?>(v11994)
  t307 = zext<?>(v11999)
  t308 = zext<?>(v12023)
  t309 = (v12070 >> 0x1e)
  t310 = zext<?>(v12079)
  t311 = zext<?>(v12082)
  t312 = zext<?>(v12092)
  t313 = zext<?>(v12100)
  t314 = concat(0x0, (((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0))
  t315 = (v11911 >> 0x3c)
  t316 = zext<?>(v12163)
  t317 = concat(0x0, extract<7:0>(v12147))
  t318 = concat(extract<63:8>(v12164), 0x0)
  t319 = zext<?>(v12181)
  t320 = zext<?>(v12196)
  t321 = (v12190 << 0x1e)
  t322 = zext<?>(v12220)
  t323 = concat(extract<63:8>(v12083), 0x0)
  t324 = concat(extract<63:8>(v12221), (((~(v12279) & ~(v12283)) == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v12287)
  t326 = zext<?>(v12296)
  t327 = concat(extract<63:8>(v12197), ((v12310 == 1) ? 0x1 : 0x0))
  t328 = concat(0x0, ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0)))
  t329 = concat(extract<63:8>(v12221), ((((~(v12279) & ~(v12283)) == 1) ? 0x1 : 0x0) | ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0))))
  t330 = concat(0x0, -(((((~(v12279) & ~(v12283)) == 1) ? 0x1 : 0x0) | ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0)))))
  t331 = zext<?>(v12337)
  t332 = (v12338 << 0x3c)
  t333 = (v12211 & v12347)
  t334 = (v12349 | v12340)
  t335 = (v12363 - v12356)
  t336 = concat(0x0, (((~(v12390) & ~(v12394)) == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v12415)
  t338 = (v12416 << 0x1e)
  t339 = zext<?>(v12442)
  t340 = zext<?>(v12450)
  t341 = zext<?>(v12459)
  t342 = concat(extract<63:8>(v12197), (((~(v12469) & ~(v12473)) == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v12494)
  t344 = concat(0xbb19a512581caa, ((v12508 == 1) ? 0x1 : 0x0))
  t345 = concat(0x0, ((((~(v12390) & ~(v12394)) == 1) ? 0x1 : 0x0) & ((v12508 == 1) ? 0x1 : 0x0)))
  t346 = concat(0x0, (((((~(v12390) & ~(v12394)) == 1) ? 0x1 : 0x0) & ((v12508 == 1) ? 0x1 : 0x0)) | (((~(v12469) & ~(v12473)) == 1) ? 0x1 : 0x0)))
  t347 = (0xfffffffffffc4116 + (v12542 + v12544))
  t348 = concat(extract<63:8>(v12197), (((~(v12536) & ~(v12540)) == 1) ? 0x1 : 0x0))
  t349 = concat(extract<63:8>(v12197), ((((~(v12536) & ~(v12540)) == 1) ? 0x1 : 0x0) | ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0))))
  t350 = (v12433 & v12620)
  t351 = concat(0x0, ((((((~(v12390) & ~(v12394)) == 1) ? 0x1 : 0x0) & ((v12508 == 1) ? 0x1 : 0x0)) | (((~(v12469) & ~(v12473)) == 1) ? 0x1 : 0x0)) - ((((~(v12536) & ~(v12540)) == 1) ? 0x1 : 0x0) | ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0)))))
  t352 = zext<?>(v12638)
  t353 = (v12639 << 0x3c)
  t354 = (v12622 | v12641)
  t355 = (v12648 - v12356)
  t356 = (v12753 * v12755)
  t357 = (v12855 * v12755)
  t358 = (v12913 * v12853)
  t359 = (v13066 + v13049)
  t360 = (v13128 + v13120)
  t361 = -(v13305)
  t362 = (v13323 + v13315)
  t363 = (v13357 + v13349)
  t364 = (v13390 + v13305)
  t365 = (v13392 + v11494)
  t366 = (v13551 + v12546)
  t367 = (v13733 * v13731)
  t368 = (v13739 >> 0x20)
  t369 = (v13748 >> 0x3c)
  t370 = (v13741 >> (zext<64>(extract<7:0>(v13750)) & 0x3f))
  t371 = (v13757 ^ v13735)
  t372 = (v13766 * v13731)
  t373 = (v13773 ^ v13727)
  t374 = (v13798 * v13777)
  t375 = -(v13800)
  t376 = (v13816 * v13777)
  t377 = (v13822 ^ v13727)
  t378 = (v13824 ^ v13818)
  t379 = (v13838 * v13777)
  t380 = (v13844 - v13840)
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
  t465 = extract<63:56>(v3274)
  t466 = extract<55:48>(v3274)
  t467 = extract<47:40>(v3274)
  t468 = extract<39:32>(v3274)
  t469 = extract<31:24>(v3274)
  t470 = extract<23:16>(v3274)
  t471 = extract<15:8>(v3274)
  t472 = extract<63:56>(v3287)
  t473 = extract<55:48>(v3287)
  t474 = extract<47:40>(v3287)
  t475 = extract<39:32>(v3287)
  t476 = extract<31:24>(v3287)
  t477 = extract<23:16>(v3287)
  t478 = extract<15:8>(v3287)
  t479 = extract<63:56>(v3313)
  t480 = extract<55:48>(v3313)
  t481 = extract<47:40>(v3313)
  t482 = extract<39:32>(v3313)
  t483 = extract<31:24>(v3313)
  t484 = extract<23:16>(v3313)
  t485 = extract<15:8>(v3313)
  t486 = extract<63:56>(v3328)
  t487 = extract<55:48>(v3328)
  t488 = extract<47:40>(v3328)
  t489 = extract<39:32>(v3328)
  t490 = extract<31:24>(v3328)
  t491 = extract<23:16>(v3328)
  t492 = extract<15:8>(v3328)
  t493 = extract<63:56>(v3341)
  t494 = extract<55:48>(v3341)
  t495 = extract<47:40>(v3341)
  t496 = extract<39:32>(v3341)
  t497 = extract<31:24>(v3341)
  t498 = extract<23:16>(v3341)
  t499 = extract<15:8>(v3341)
  t500 = extract<63:56>(v3354)
  t501 = extract<55:48>(v3354)
  t502 = extract<47:40>(v3354)
  t503 = extract<39:32>(v3354)
  t504 = extract<31:24>(v3354)
  t505 = extract<23:16>(v3354)
  t506 = extract<15:8>(v3354)
  t507 = extract<63:56>(v3367)
  t508 = extract<55:48>(v3367)
  t509 = extract<47:40>(v3367)
  t510 = extract<39:32>(v3367)
  t511 = extract<31:24>(v3367)
  t512 = extract<23:16>(v3367)
  t513 = extract<15:8>(v3367)
  t514 = extract<63:56>(v3380)
  t515 = extract<55:48>(v3380)
  t516 = extract<47:40>(v3380)
  t517 = extract<39:32>(v3380)
  t518 = extract<31:24>(v3380)
  t519 = extract<23:16>(v3380)
  t520 = extract<15:8>(v3380)
  t521 = extract<63:56>(v3393)
  t522 = extract<55:48>(v3393)
  t523 = extract<47:40>(v3393)
  t524 = extract<39:32>(v3393)
  t525 = extract<31:24>(v3393)
  t526 = extract<23:16>(v3393)
  t527 = extract<15:8>(v3393)
  t528 = extract<31:0>(v3930)
  t529 = (v3939 & 0x3fffffff)
  t530 = extract<31:0>(v3609)
  t531 = (v3950 & 0x3fffffff)
  t532 = extract<31:0>((0x3 + v3609))
  t533 = extract<63:56>(v3609)
  t534 = extract<55:48>(v3609)
  t535 = extract<47:40>(v3609)
  t536 = extract<39:32>(v3609)
  t537 = extract<31:24>(v3609)
  t538 = extract<23:16>(v3609)
  t539 = extract<15:8>(v3609)
  t540 = (v3961 & 0x3fffffff)
  t541 = (v3975 - v3953)
  t542 = (extract<31:0>(v3930) + zext<?>(v3985))
  t543 = (v3991 & 0x3fffffff)
  t544 = (v4000 - v3942)
  t545 = extract<31:0>(v4040)
  t546 = (((extract<7:0>(v4040) ^ (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0xdf ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0))) & (0xdf ^ extract<7:0>(v4040))) ^ (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0xdf ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0)))
  t547 = zext<?>(v4144)
  t548 = extract<63:56>(v4419)
  t549 = extract<55:48>(v4419)
  t550 = extract<47:40>(v4419)
  t551 = extract<39:32>(v4419)
  t552 = extract<31:24>(v4419)
  t553 = extract<23:16>(v4419)
  t554 = extract<15:8>(v4419)
  t555 = extract<63:56>(v4154)
  t556 = extract<55:48>(v4154)
  t557 = extract<47:40>(v4154)
  t558 = extract<39:32>(v4154)
  t559 = extract<31:24>(v4145)
  t560 = extract<23:16>(v4145)
  t561 = extract<15:8>(v4145)
  t562 = extract<63:56>(v4591)
  t563 = extract<55:48>(v4591)
  t564 = extract<47:40>(v4591)
  t565 = extract<39:32>(v4591)
  t566 = extract<31:24>(v4591)
  t567 = extract<23:16>(v4591)
  t568 = extract<15:8>(v4591)
  t569 = extract<63:56>(v4266)
  t570 = extract<55:48>(v4266)
  t571 = extract<47:40>(v4266)
  t572 = extract<39:32>(v4266)
  t573 = extract<31:24>(v4266)
  t574 = extract<23:16>(v4266)
  t575 = extract<15:8>(v4266)
  t576 = (v5018 - v5025)
  t577 = (extract<31:0>(v5037) & extract<31:0>(v4965))
  t578 = extract<63:56>(v5040)
  t579 = extract<55:48>(v5040)
  t580 = extract<47:40>(v5040)
  t581 = extract<39:32>(v5040)
  t582 = extract<31:24>(v5039)
  t583 = extract<23:16>(v5039)
  t584 = extract<15:8>(v5039)
  t585 = extract<63:56>(v6197)
  t586 = extract<55:48>(v6197)
  t587 = extract<47:40>(v6197)
  t588 = extract<39:32>(v6197)
  t589 = extract<31:24>(v6197)
  t590 = extract<23:16>(v6197)
  t591 = extract<15:8>(v6197)
  t592 = extract<63:56>(v6279)
  t593 = extract<55:48>(v6279)
  t594 = extract<47:40>(v6279)
  t595 = extract<39:32>(v6279)
  t596 = extract<31:24>(v6279)
  t597 = extract<23:16>(v6279)
  t598 = extract<15:8>(v6279)
  t599 = extract<63:56>(v6393)
  t600 = extract<55:48>(v6393)
  t601 = extract<47:40>(v6393)
  t602 = extract<39:32>(v6393)
  t603 = extract<31:24>(v6393)
  t604 = extract<23:16>(v6393)
  t605 = extract<15:8>(v6393)
  t606 = (extract<31:0>(v6279) & 0xde)
  t607 = (v6435 & 0x1)
  t608 = extract<63:56>(v6451)
  t609 = extract<55:48>(v6451)
  t610 = extract<47:40>(v6451)
  t611 = extract<39:32>(v6451)
  t612 = extract<31:24>(v6451)
  t613 = extract<23:16>(v6451)
  t614 = extract<15:8>(v6451)
  t615 = extract<63:56>(v6484)
  t616 = extract<55:48>(v6484)
  t617 = extract<47:40>(v6484)
  t618 = extract<39:32>(v6484)
  t619 = extract<31:24>(v6484)
  t620 = extract<23:16>(v6484)
  t621 = extract<15:8>(v6484)
  t622 = extract<31:0>(v6503)
  t623 = (v6505 | extract<31:0>(v6508))
  t624 = extract<31:0>((v6235 + v6508))
  t625 = (v6518 - v6510)
  t626 = extract<31:0>(v6508)
  t627 = (v6592 & 0x3fffffff)
  t628 = (v6605 & 0x3fffffff)
  t629 = extract<31:24>(v6608)
  t630 = extract<23:16>(v6608)
  t631 = extract<15:8>(v6608)
  t632 = (v6518 & 0x3fffffff)
  t633 = extract<31:24>(v6623)
  t634 = extract<23:16>(v6623)
  t635 = extract<15:8>(v6623)
  t636 = extract<7:0>(v6623)
  t637 = (v6523 & 0x3fffffff)
  t638 = extract<31:0>(v6648)
  t639 = (v6655 & 0x3fffffff)
  t640 = extract<31:24>(v6658)
  t641 = extract<23:16>(v6658)
  t642 = extract<15:8>(v6658)
  t643 = extract<7:0>(v6658)
  t644 = extract<31:0>(v6675)
  t645 = (v6682 & 0x3fffffff)
  t646 = (v6693 | extract<31:0>(v6675))
  t647 = extract<31:0>((v6648 + v6675))
  t648 = (v6704 - v6696)
  t649 = (v6597 - v6623)
  t650 = (v6638 - v6623)
  t651 = extract<31:0>((v6761 + v6752))
  t652 = (v6709 - extract<31:0>(v6750))
  t653 = extract<31:0>((v6787 + v6733))
  t654 = (v6795 & 0x3fffffff)
  t655 = extract<31:0>((v6733 + v6705))
  t656 = (v6824 & 0x3fffffff)
  t657 = (v6685 - v6827)
  t658 = (extract<31:0>(v6648) + extract<31:0>(v6733))
  t659 = (v6845 & 0x3fffffff)
  t660 = (v6802 - v6827)
  t661 = (v6696 + extract<31:0>(v6750))
  t662 = -(v6895)
  t663 = (v6904 & 0x3fffffff)
  t664 = (((((((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0) & ((v6859 == 1) ? 0x1 : 0x0)) | (((~(v6837) & ~(v6841)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752)))) - ((((~(v6887) & ~(v6891)) == 1) ? 0x1 : 0x0) | ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0))))
  t665 = zext<?>(v6944)
  t666 = (v6608 - v6623)
  t667 = extract<63:56>(v7010)
  t668 = extract<55:48>(v7010)
  t669 = extract<47:40>(v7010)
  t670 = extract<39:32>(v7010)
  t671 = extract<31:24>(v7010)
  t672 = extract<23:16>(v7010)
  t673 = extract<15:8>(v7010)
  t674 = (v6786 + extract<31:0>(v7004))
  t675 = (v7023 & 0x3fffffff)
  t676 = (v6704 + extract<31:0>(v7004))
  t677 = (v7058 & 0x3fffffff)
  t678 = (v6658 - v7067)
  t679 = (extract<31:0>(v6675) + extract<31:0>(v7004))
  t680 = (v7102 & 0x3fffffff)
  t681 = (v7050 - v7067)
  t682 = extract<63:56>(v7154)
  t683 = extract<55:48>(v7154)
  t684 = extract<47:40>(v7154)
  t685 = extract<39:32>(v7154)
  t686 = extract<31:24>(v7154)
  t687 = extract<23:16>(v7154)
  t688 = extract<15:8>(v7154)
  t689 = extract<63:56>(v7180)
  t690 = extract<55:48>(v7180)
  t691 = extract<47:40>(v7180)
  t692 = extract<39:32>(v7180)
  t693 = extract<31:24>(v7180)
  t694 = extract<23:16>(v7180)
  t695 = extract<15:8>(v7180)
  t696 = extract<63:56>(v7193)
  t697 = extract<55:48>(v7193)
  t698 = extract<47:40>(v7193)
  t699 = extract<39:32>(v7193)
  t700 = extract<31:24>(v7193)
  t701 = extract<23:16>(v7193)
  t702 = extract<15:8>(v7193)
  t703 = (((((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) & ((v7116 == 1) ? 0x1 : 0x0)) | (((~(v7077) & ~(v7081)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752)))) - ((((~(v7144) & ~(v7148)) == 1) ? 0x1 : 0x0) | ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0))))
  t704 = zext<?>(v7245)
  t705 = extract<63:56>(v7317)
  t706 = extract<55:48>(v7317)
  t707 = extract<47:40>(v7317)
  t708 = extract<39:32>(v7317)
  t709 = extract<31:24>(v7317)
  t710 = extract<23:16>(v7317)
  t711 = extract<15:8>(v7317)
  t712 = extract<63:56>(v7346)
  t713 = extract<55:48>(v7346)
  t714 = extract<47:40>(v7346)
  t715 = extract<39:32>(v7346)
  t716 = extract<31:24>(v7346)
  t717 = extract<23:16>(v7346)
  t718 = extract<15:8>(v7346)
  t719 = extract<63:56>(v7402)
  t720 = extract<55:48>(v7402)
  t721 = extract<47:40>(v7402)
  t722 = extract<39:32>(v7402)
  t723 = extract<31:24>(v7402)
  t724 = extract<23:16>(v7402)
  t725 = extract<15:8>(v7402)
  t726 = extract<63:56>(v7527)
  t727 = extract<55:48>(v7527)
  t728 = extract<47:40>(v7527)
  t729 = extract<39:32>(v7527)
  t730 = extract<31:24>(v7527)
  t731 = extract<23:16>(v7527)
  t732 = extract<15:8>(v7527)
  t733 = extract<63:56>(v7752)
  t734 = extract<55:48>(v7752)
  t735 = extract<47:40>(v7752)
  t736 = extract<39:32>(v7752)
  t737 = extract<31:24>(v7752)
  t738 = extract<23:16>(v7752)
  t739 = extract<15:8>(v7752)
  t740 = extract<63:56>(v7796)
  t741 = extract<55:48>(v7796)
  t742 = extract<47:40>(v7796)
  t743 = extract<39:32>(v7796)
  t744 = extract<31:24>(v7796)
  t745 = extract<23:16>(v7796)
  t746 = extract<15:8>(v7796)
  t747 = extract<63:56>(v7829)
  t748 = extract<55:48>(v7829)
  t749 = extract<47:40>(v7829)
  t750 = extract<39:32>(v7829)
  t751 = extract<31:24>(v7829)
  t752 = extract<23:16>(v7829)
  t753 = extract<15:8>(v7829)
  t754 = extract<63:56>(v7864)
  t755 = extract<55:48>(v7864)
  t756 = extract<47:40>(v7864)
  t757 = extract<39:32>(v7864)
  t758 = extract<31:24>(v7864)
  t759 = extract<23:16>(v7864)
  t760 = extract<15:8>(v7864)
  t761 = extract<63:56>(v8183)
  t762 = extract<55:48>(v8183)
  t763 = extract<47:40>(v8183)
  t764 = extract<39:32>(v8183)
  t765 = extract<31:24>(v8183)
  t766 = extract<23:16>(v8183)
  t767 = extract<15:8>(v8183)
  t768 = extract<63:56>(v8673)
  t769 = extract<55:48>(v8673)
  t770 = extract<47:40>(v8673)
  t771 = extract<39:32>(v8673)
  t772 = extract<31:24>(v8673)
  t773 = extract<23:16>(v8673)
  t774 = extract<15:8>(v8673)
  t775 = extract<63:56>(v8692)
  t776 = extract<55:48>(v8692)
  t777 = extract<47:40>(v8692)
  t778 = extract<39:32>(v8692)
  t779 = extract<31:24>(v8692)
  t780 = extract<23:16>(v8692)
  t781 = extract<15:8>(v8692)
  t782 = extract<63:56>(v8705)
  t783 = extract<55:48>(v8705)
  t784 = extract<47:40>(v8705)
  t785 = extract<39:32>(v8705)
  t786 = extract<31:24>(v8705)
  t787 = extract<23:16>(v8705)
  t788 = extract<15:8>(v8705)
  t789 = extract<63:56>(v8731)
  t790 = extract<55:48>(v8731)
  t791 = extract<47:40>(v8731)
  t792 = extract<39:32>(v8731)
  t793 = extract<31:24>(v8731)
  t794 = extract<23:16>(v8731)
  t795 = extract<15:8>(v8731)
  t796 = extract<63:56>(v8746)
  t797 = extract<55:48>(v8746)
  t798 = extract<47:40>(v8746)
  t799 = extract<39:32>(v8746)
  t800 = extract<31:24>(v8746)
  t801 = extract<23:16>(v8746)
  t802 = extract<15:8>(v8746)
  t803 = extract<63:56>(v8759)
  t804 = extract<55:48>(v8759)
  t805 = extract<47:40>(v8759)
  t806 = extract<39:32>(v8759)
  t807 = extract<31:24>(v8759)
  t808 = extract<23:16>(v8759)
  t809 = extract<15:8>(v8759)
  t810 = extract<63:56>(v8772)
  t811 = extract<55:48>(v8772)
  t812 = extract<47:40>(v8772)
  t813 = extract<39:32>(v8772)
  t814 = extract<31:24>(v8772)
  t815 = extract<23:16>(v8772)
  t816 = extract<15:8>(v8772)
  t817 = extract<63:56>(v8785)
  t818 = extract<55:48>(v8785)
  t819 = extract<47:40>(v8785)
  t820 = extract<39:32>(v8785)
  t821 = extract<31:24>(v8785)
  t822 = extract<23:16>(v8785)
  t823 = extract<15:8>(v8785)
  t824 = extract<63:56>(v8798)
  t825 = extract<55:48>(v8798)
  t826 = extract<47:40>(v8798)
  t827 = extract<39:32>(v8798)
  t828 = extract<31:24>(v8798)
  t829 = extract<23:16>(v8798)
  t830 = extract<15:8>(v8798)
  t831 = extract<63:56>(v8811)
  t832 = extract<55:48>(v8811)
  t833 = extract<47:40>(v8811)
  t834 = extract<39:32>(v8811)
  t835 = extract<31:24>(v8811)
  t836 = extract<23:16>(v8811)
  t837 = extract<15:8>(v8811)
  t838 = extract<63:56>(v11603)
  t839 = extract<55:48>(v11603)
  t840 = extract<47:40>(v11603)
  t841 = extract<39:32>(v11603)
  t842 = extract<31:24>(v11603)
  t843 = extract<23:16>(v11603)
  t844 = extract<15:8>(v11603)
  t845 = extract<63:56>(v11888)
  t846 = extract<55:48>(v11888)
  t847 = extract<47:40>(v11888)
  t848 = extract<39:32>(v11888)
  t849 = extract<31:24>(v11888)
  t850 = extract<23:16>(v11888)
  t851 = extract<15:8>(v11888)
  t852 = extract<31:0>(v11911)
  t853 = (v11994 & 0x3fffffff)
  t854 = (v11921 & 0x3fffffff)
  t855 = extract<31:24>(v12023)
  t856 = extract<23:16>(v12023)
  t857 = extract<15:8>(v12023)
  t858 = extract<7:0>(v12023)
  t859 = extract<31:0>(v12072)
  t860 = (v12079 & 0x3fffffff)
  t861 = -(v12023)
  t862 = extract<31:0>(v12147)
  t863 = -(extract<31:0>(v12145))
  t864 = (v12181 & 0x3fffffff)
  t865 = (v12100 & 0x3fffffff)
  t866 = (v12196 - v12220)
  t867 = (v12092 + extract<31:0>(v12145))
  t868 = -(v12287)
  t869 = (v12296 & 0x3fffffff)
  t870 = -(((((~(v12279) & ~(v12283)) == 1) ? 0x1 : 0x0) | ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0))))
  t871 = zext<?>(v12336)
  t872 = (v12181 + extract<31:0>(v12396))
  t873 = (v12415 & 0x3fffffff)
  t874 = (v12100 + extract<31:0>(v12396))
  t875 = (v12450 & 0x3fffffff)
  t876 = -(v12459)
  t877 = (extract<31:0>(v12072) + extract<31:0>(v12396))
  t878 = (v12494 & 0x3fffffff)
  t879 = (v12442 - v12459)
  t880 = extract<63:56>(v12546)
  t881 = extract<55:48>(v12546)
  t882 = extract<47:40>(v12546)
  t883 = extract<39:32>(v12546)
  t884 = extract<31:24>(v12546)
  t885 = extract<23:16>(v12546)
  t886 = extract<15:8>(v12546)
  t887 = extract<63:56>(v12585)
  t888 = extract<55:48>(v12585)
  t889 = extract<47:40>(v12585)
  t890 = extract<39:32>(v12585)
  t891 = extract<31:24>(v12585)
  t892 = extract<23:16>(v12585)
  t893 = extract<15:8>(v12585)
  t894 = ((((((~(v12390) & ~(v12394)) == 1) ? 0x1 : 0x0) & ((v12508 == 1) ? 0x1 : 0x0)) | (((~(v12469) & ~(v12473)) == 1) ? 0x1 : 0x0)) - ((((~(v12536) & ~(v12540)) == 1) ? 0x1 : 0x0) | ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0))))
  t895 = zext<?>(v12637)
  t896 = extract<63:56>(v12709)
  t897 = extract<55:48>(v12709)
  t898 = extract<47:40>(v12709)
  t899 = extract<39:32>(v12709)
  t900 = extract<31:24>(v12709)
  t901 = extract<23:16>(v12709)
  t902 = extract<15:8>(v12709)
  t903 = extract<63:56>(v12919)
  t904 = extract<55:48>(v12919)
  t905 = extract<47:40>(v12919)
  t906 = extract<39:32>(v12919)
  t907 = extract<31:24>(v12919)
  t908 = extract<23:16>(v12919)
  t909 = extract<15:8>(v12919)
  t910 = extract<63:56>(v13144)
  t911 = extract<55:48>(v13144)
  t912 = extract<47:40>(v13144)
  t913 = extract<39:32>(v13144)
  t914 = extract<31:24>(v13144)
  t915 = extract<23:16>(v13144)
  t916 = extract<15:8>(v13144)
  t917 = extract<63:56>(v13221)
  t918 = extract<55:48>(v13221)
  t919 = extract<47:40>(v13221)
  t920 = extract<39:32>(v13221)
  t921 = extract<31:24>(v13221)
  t922 = extract<23:16>(v13221)
  t923 = extract<15:8>(v13221)
  t924 = extract<63:56>(v13371)
  t925 = extract<55:48>(v13371)
  t926 = extract<47:40>(v13371)
  t927 = extract<39:32>(v13371)
  t928 = extract<31:24>(v13371)
  t929 = extract<23:16>(v13371)
  t930 = extract<15:8>(v13371)
  t931 = extract<63:56>(v13400)
  t932 = extract<55:48>(v13400)
  t933 = extract<47:40>(v13400)
  t934 = extract<39:32>(v13400)
  t935 = extract<31:24>(v13400)
  t936 = extract<23:16>(v13400)
  t937 = extract<15:8>(v13400)
  t938 = extract<63:56>(v13605)
  t939 = extract<55:48>(v13605)
  t940 = extract<47:40>(v13605)
  t941 = extract<39:32>(v13605)
  t942 = extract<31:24>(v13605)
  t943 = extract<23:16>(v13605)
  t944 = extract<15:8>(v13605)
  t945 = extract<63:56>(v13613)
  t946 = extract<55:48>(v13613)
  t947 = extract<47:40>(v13613)
  t948 = extract<39:32>(v13613)
  t949 = extract<31:24>(v13613)
  t950 = extract<23:16>(v13613)
  t951 = extract<15:8>(v13613)
  t952 = extract<63:56>(v13645)
  t953 = extract<55:48>(v13645)
  t954 = extract<47:40>(v13645)
  t955 = extract<39:32>(v13645)
  t956 = extract<31:24>(v13645)
  t957 = extract<23:16>(v13645)
  t958 = extract<15:8>(v13645)
  t959 = extract<63:56>(v13643)
  t960 = extract<55:48>(v13643)
  t961 = extract<47:40>(v13643)
  t962 = extract<39:32>(v13643)
  t963 = extract<31:24>(v13643)
  t964 = extract<23:16>(v13643)
  t965 = extract<15:8>(v13643)
  t966 = extract<7:0>(v13791)
  t967 = (0x2 * extract<7:0>(v13791))
  t968 = (0x3 * extract<7:0>(v13791))
  t969 = (0x4 * extract<7:0>(v13791))
  t970 = (0x5 * extract<7:0>(v13791))
  t971 = (0x6 * extract<7:0>(v13791))
  t972 = (0x7 * extract<7:0>(v13791))
  t973 = (0x8 * extract<7:0>(v13791))
  t974 = (0x9 * extract<7:0>(v13791))
  t975 = (0xa * extract<7:0>(v13791))
  t976 = (0xb * extract<7:0>(v13791))
  t977 = (0xc * extract<7:0>(v13791))
  t978 = (0xd * extract<7:0>(v13791))
  t979 = (0xe * extract<7:0>(v13791))
  t980 = (0xf * extract<7:0>(v13791))
  t981 = (0x10 * extract<7:0>(v13791))
  t982 = (0x11 * extract<7:0>(v13791))
  t983 = (0x12 * extract<7:0>(v13791))
  t984 = (0x13 * extract<7:0>(v13791))
  t985 = (0x14 * extract<7:0>(v13791))
  t986 = (0x15 * extract<7:0>(v13791))
  t987 = (0x16 * extract<7:0>(v13791))
  t988 = (0x17 * extract<7:0>(v13791))
  t989 = (0x18 * extract<7:0>(v13791))
  t990 = (0x19 * extract<7:0>(v13791))
  t991 = (0x1a * extract<7:0>(v13791))
  t992 = (0x1b * extract<7:0>(v13791))
  t993 = (0x1c * extract<7:0>(v13791))
  t994 = (0x1d * extract<7:0>(v13791))
  t995 = (0x1e * extract<7:0>(v13791))
  t996 = (0x1f * extract<7:0>(v13791))
  t997 = (0x20 * extract<7:0>(v13791))
  t998 = (0x21 * extract<7:0>(v13791))
  t999 = (0x22 * extract<7:0>(v13791))
  t1000 = (0x23 * extract<7:0>(v13791))
  t1001 = (0x24 * extract<7:0>(v13791))
  t1002 = (0x25 * extract<7:0>(v13791))
  t1003 = (0x26 * extract<7:0>(v13791))
  t1004 = (0x27 * extract<7:0>(v13791))
  t1005 = (0x28 * extract<7:0>(v13791))
  t1006 = (0x29 * extract<7:0>(v13791))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14263b1f0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142900b52: mov rbp, rsp
    rbp = v2770;

    // 0x142900b5c: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x142900b64: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142900b6c: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x142900bb2: mov rax, rcx
    rax = v2853;

    // 0x142900bb5: mov r13, rcx
    r13 = v2853;

    // 0x142900bc9: mov r10, rdx
    r10 = v2794;

    // 0x142900bcc: xor r10, r8
    r10 = v2884;

    // 0x142900bd3: mov rcx, r10
    rcx = v2895;

    // 0x142900bda: mov rsi, r10
    rsi = v2895;

    // 0x142900c02: mov r8, rdx
    r8 = v2794;

    // 0x142900c05: xor r8, rax
    r8 = v2945;

    // 0x142900c0c: mov rcx, r8
    rcx = v2956;

    // 0x142900c13: mov r10, r8
    r10 = v2956;

    // 0x142900c3e: mov r10, rdx
    r10 = v2794;

    // 0x142900c48: xor r10, rax
    r10 = v3012;

    // 0x142900c4f: mov rcx, r10
    rcx = v3034;

    // 0x142900c56: mov r14, r10
    r14 = v3034;

    // 0x142900c7d: or rcx, r8
    rcx = v3005;

    // 0x142900c8d: mov r10, rdx
    r10 = v2794;

    // 0x142900c90: xor r10, r8
    r10 = v3117;

    // 0x142900c97: mov rcx, r10
    rcx = v3128;

    // 0x142900c9e: mov r14, r10
    r14 = v3128;

    // 0x142900cc9: mov rdx, rcx
    rdx = v3189;

    // 0x142900cd3: mov rsi, rbx
    rsi = v2792;

    // 0x142900cd6: mov rax, rbx
    rax = v2792;

    // 0x142900cec: imul r9, rdx
    r9 = v2926;

    // 0x142900cf0: mov r8, rdx
    r8 = v3196;

    // 0x142900cfa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142900d05: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2829;

    // 0x142900d09: imul rcx, rdi
    rcx = v3247;

    // 0x142900d0d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142900d16: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142900d28: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142900d34: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x142900d3c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x142900d48: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x142900d57: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142900d66: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142900d75: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142900d81: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142900d9e: mov r9, r15
    r9 = v2796;

    // 0x142900dba: mov r10, r11
    r10 = v3198;

    // 0x142900de5: mov r14, r13
    r14 = v2863;

    // 0x142900df8: imul rax, rdx
    rax = v3500;

    // 0x142900e0f: imul r15, r8
    r15 = v3529;

    // 0x142900e1c: imul r14, rdi
    r14 = v3571;

    // 0x142900e2d: mov rdx, qword ptr [rax + rcx]
    rdx = v3367;

    // 0x142900e3b: mov r14, rdx
    r14 = v3609;

    // 0x142900e3e: xor r14, rax
    r14 = t1;

    // 0x142900e41: imul r14, rax
    r14 = t2;

    // 0x142900e45: mov rcx, r14
    rcx = v3622;

    // 0x142900e48: shr rcx, 0x3c
    rcx = t3;

    // 0x142900e4c: mov r10, r14
    r10 = v3622;

    // 0x142900e4f: shr r10, 0x20
    r10 = t4;

    // 0x142900e53: shr r10, cl
    r10 = t5;

    // 0x142900e56: xor r10, r14
    r10 = t6;

    // 0x142900e59: imul r10, rax
    r10 = t7;

    // 0x142900e67: mov r14, rdx
    r14 = v3609;

    // 0x142900e6a: xor r14, rax
    r14 = t8;

    // 0x142900e6d: imul r14, rax
    r14 = t9;

    // 0x142900e71: mov rcx, r14
    rcx = v3673;

    // 0x142900e74: shr rcx, 0x3c
    rcx = t10;

    // 0x142900e78: mov r15, r14
    r15 = v3673;

    // 0x142900e7b: shr r15, 0x20
    r15 = t11;

    // 0x142900e7f: shr r15, cl
    r15 = t12;

    // 0x142900e82: xor r15, r14
    r15 = t13;

    // 0x142900e85: imul r15, rax
    r15 = t14;

    // 0x142900e89: xor r15, r10
    r15 = t15;

    // 0x142900e96: xor r14, r15
    r14 = t16;

    // 0x142900eaa: mov r12, rdx
    r12 = v3609;

    // 0x142900ead: xor r12, r15
    r12 = t17;

    // 0x142900eb0: imul r12, r15
    r12 = t18;

    // 0x142900eb4: mov rcx, r12
    rcx = v3751;

    // 0x142900eb7: shr rcx, 0x3c
    rcx = t19;

    // 0x142900ebb: mov rax, r12
    rax = v3751;

    // 0x142900ebe: shr rax, 0x20
    rax = t20;

    // 0x142900ec2: shr rax, cl
    rax = t21;

    // 0x142900ec5: xor rax, r12
    rax = t22;

    // 0x142900ec8: imul rax, r15
    rax = t23;

    // 0x142900ecc: xor rax, r10
    rax = t24;

    // 0x142900ed9: mov r12, rdx
    r12 = v3609;

    // 0x142900edc: xor r12, r15
    r12 = t25;

    // 0x142900edf: imul r12, r15
    r12 = t26;

    // 0x142900ee3: mov rcx, r12
    rcx = v3809;

    // 0x142900ee6: shr rcx, 0x3c
    rcx = t27;

    // 0x142900eea: mov r13, r12
    r13 = v3809;

    // 0x142900eed: shr r13, 0x20
    r13 = t28;

    // 0x142900ef1: shr r13, cl
    r13 = t29;

    // 0x142900efe: xor rcx, rax
    rcx = t30;

    // 0x142900f01: or rcx, r14
    rcx = t31;

    // 0x142900f04: xor r13, r12
    r13 = t32;

    // 0x142900f07: imul r13, r15
    r13 = t33;

    // 0x142900f0b: xor r13, r10
    r13 = t34;

    // 0x142900f18: xor rax, r13
    rax = t35;

    // 0x142900f3f: or rax, rcx
    rax = t36;

    // 0x142900f42: setne r14b
    r14 = t37;

    // 0x142900f46: mov rax, rdx
    rax = v3609;

    // 0x142900f49: shr rax, 0x3c
    rax = t38;

    // 0x142900f4d: mov rcx, rdx
    rcx = v3609;

    // 0x142900f50: shr rcx, 0x1e
    rcx = t39;

    // 0x142900f59: mov r15d, ecx
    r15 = t40;

    // 0x142900f5c: and r15d, edi
    r15 = t41;

    // 0x142900f5f: mov r12d, edx
    r12 = t42;

    // 0x142900f62: and r12d, edi
    r12 = t43;

    // 0x142900f65: lea r13d, [rdx + 3]
    r13 = t44;

    // 0x142900f70: and r13d, edi
    r13 = t45;

    // 0x142900f76: adc ecx, 0
    rcx = t46;

    // 0x142900f79: and ecx, edi
    rcx = t47;

    // 0x142900f7e: adc al, 0
    rax = t48;

    // 0x142900f80: and al, 8
    rax = t49;

    // 0x142900f82: shr al, 3
    rax = t50;

    // 0x142900f85: mov r15, rdx
    r15 = v3609;

    // 0x142900f88: shr r15, 0x3f
    r15 = t51;

    // 0x142900f8f: xor r12b, r15b
    r12 = t52;

    // 0x142900f92: mov r13d, r15d
    r13 = t53;

    // 0x142900f95: xor r13b, al
    r13 = t54;

    // 0x142900f98: and r13b, r12b
    r13 = t55;

    // 0x142900f9b: xor r13b, al
    r13 = t56;

    // 0x142900fab: mov rcx, r8
    rcx = v3892;

    // 0x142900fbe: xor r13b, 1
    r13 = t57;

    // 0x142900fc2: and r13b, r14b
    r13 = t58;

    // 0x142900fc5: xor r15b, r13b
    r15 = t59;

    // 0x142900fc8: and r15b, r12b
    r15 = t60;

    // 0x142900fcb: xor r15b, r13b
    r15 = t61;

    // 0x142900fce: movzx ecx, r15b
    rcx = t62;

    // 0x142900fd6: imul r14, rcx
    r14 = t63;

    // 0x142900fda: mov r15, rcx
    r15 = v4146;

    // 0x142900fe3: sub rsi, r14
    rsi = t64;

    // 0x142900fe6: add r14, r10
    r14 = t65;

    // 0x142900fe9: mov r10, qword ptr [rbp - 0x38]
    r10 = v3196;

    // 0x142900fed: imul rdx, r10
    rdx = v4101;

    // 0x142900ff1: sub rax, r14
    rax = t66;

    // 0x142900ff4: add rax, rdx
    rax = t67;

    // 0x142900ff7: mov r12, qword ptr [rbp - 0x58]
    r12 = v3445;

    // 0x142900ffb: imul rsi, r12
    rsi = v4172;

    // 0x142900fff: sub rax, rsi
    rax = t68;

    // 0x14290100c: add rcx, rax
    rcx = t69;

    // 0x14290100f: add r14, rbx
    r14 = t70;

    // 0x142901012: add r14, rsi
    r14 = t71;

    // 0x142901015: mov r13, qword ptr [rbp - 0x10]
    r13 = v2829;

    // 0x142901019: imul rcx, r13
    rcx = v4226;

    // 0x14290101d: add r14, rcx
    r14 = t72;

    // 0x14290102a: mov r14, qword ptr [rax + r14]
    r14 = v3367;

    // 0x14290105c: mov r11, r9
    r11 = v3419;

    // 0x14290106f: imul rdi, r15
    rdi = t73;

    // 0x142901073: sub rcx, rdi
    rcx = t74;

    // 0x142901076: add rdi, rax
    rdi = t75;

    // 0x142901079: imul rsi, r10
    rsi = v4318;

    // 0x14290107d: sub rdx, rdi
    rdx = t76;

    // 0x142901080: add rdx, rsi
    rdx = t77;

    // 0x142901083: imul rcx, r12
    rcx = v4330;

    // 0x142901087: sub rdx, rcx
    rdx = t78;

    // 0x142901094: add rax, rdx
    rax = t79;

    // 0x142901097: add rdi, rbx
    rdi = t80;

    // 0x1429010a1: add rdi, rcx
    rdi = t81;

    // 0x1429010a4: imul rax, r13
    rax = v4380;

    // 0x1429010a8: add rdi, rax
    rdi = t82;

    // 0x1429010cc: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2853;

    // 0x1429010e8: mov r9, rsi
    r9 = v4478;

    // 0x1429010f8: imul rdi, r15
    rdi = t83;

    // 0x142901103: sub rax, rdi
    rax = t84;

    // 0x142901106: add rdi, rcx
    rdi = t85;

    // 0x142901109: imul rsi, r10
    rsi = v4490;

    // 0x14290110d: sub rdx, rdi
    rdx = t86;

    // 0x142901110: add rdx, rsi
    rdx = t87;

    // 0x142901113: imul rax, r12
    rax = v4513;

    // 0x142901117: sub rdx, rax
    rdx = t88;

    // 0x142901124: add rcx, rdx
    rcx = t89;

    // 0x142901127: add rdi, qword ptr [rbp - 0x30]
    rdi = t90;

    // 0x14290112b: add rdi, rax
    rdi = t91;

    // 0x14290112e: imul rcx, r13
    rcx = v4563;

    // 0x142901132: add rdi, rcx
    rdi = t92;

    // 0x142901176: imul rdx, r13
    rdx = v4638;

    // 0x14290118e: mov rax, r14
    rax = v4266;

    // 0x142901191: xor rax, rdx
    rax = t93;

    // 0x142901194: imul rax, rdx
    rax = t94;

    // 0x142901198: mov rcx, rax
    rcx = v4698;

    // 0x14290119b: shr rcx, 0x3c
    rcx = t95;

    // 0x14290119f: mov r8, rax
    r8 = v4698;

    // 0x1429011a2: shr r8, 0x20
    r8 = t96;

    // 0x1429011a6: shr r8, cl
    r8 = t97;

    // 0x1429011a9: xor r8, rax
    r8 = t98;

    // 0x1429011b6: mov r9, r14
    r9 = v4266;

    // 0x1429011b9: xor r9, rsi
    r9 = t99;

    // 0x1429011bc: imul r9, rsi
    r9 = t100;

    // 0x1429011c0: mov rcx, r9
    rcx = v4745;

    // 0x1429011c3: shr rcx, 0x3c
    rcx = t101;

    // 0x1429011c7: mov rax, r9
    rax = v4745;

    // 0x1429011ca: shr rax, 0x20
    rax = t102;

    // 0x1429011ce: shr rax, cl
    rax = t103;

    // 0x1429011d1: imul r8, rdx
    r8 = t104;

    // 0x1429011d5: xor rax, r9
    rax = t105;

    // 0x1429011d8: imul rax, rsi
    rax = t106;

    // 0x1429011dc: xor r8, rax
    r8 = t107;

    // 0x1429011e9: mov r9, r14
    r9 = v4266;

    // 0x1429011ec: xor r9, rdx
    r9 = t108;

    // 0x1429011ef: imul r9, rdx
    r9 = t109;

    // 0x1429011f3: mov rcx, r9
    rcx = v4807;

    // 0x1429011f6: shr rcx, 0x3c
    rcx = t110;

    // 0x1429011fa: mov r10, r9
    r10 = v4807;

    // 0x1429011fd: shr r10, 0x20
    r10 = t111;

    // 0x142901201: shr r10, cl
    r10 = t112;

    // 0x14290120e: add rsi, r8
    rsi = t113;

    // 0x142901211: xor r10, r9
    r10 = t114;

    // 0x142901214: imul r10, rdx
    r10 = t115;

    // 0x142901218: xor r10, rax
    r10 = t116;

    // 0x142901225: xor r8, r10
    r8 = t117;

    // 0x142901232: mov r9, r14
    r9 = v4266;

    // 0x14290123c: xor r9, rdx
    r9 = t118;

    // 0x14290123f: imul r9, rdx
    r9 = t119;

    // 0x142901243: mov rcx, r9
    rcx = v4895;

    // 0x142901246: shr rcx, 0x3c
    rcx = t120;

    // 0x14290124a: mov r10, r9
    r10 = v4895;

    // 0x14290124d: shr r10, 0x20
    r10 = t121;

    // 0x142901251: shr r10, cl
    r10 = t122;

    // 0x142901254: xor r10, r9
    r10 = t123;

    // 0x142901257: imul r10, rdx
    r10 = t124;

    // 0x14290125b: xor r10, rax
    r10 = t125;

    // 0x142901268: xor rcx, r10
    rcx = t126;

    // 0x14290126d: or rcx, r8
    rcx = t127;

    // 0x142901270: sete dl
    rdx = t128;

    // 0x14290127d: mov r9, r14
    r9 = v4266;

    // 0x142901280: xor r9, r8
    r9 = t129;

    // 0x142901283: imul r9, r8
    r9 = t130;

    // 0x142901287: mov rcx, r9
    rcx = v4978;

    // 0x14290128a: shr rcx, 0x3c
    rcx = t131;

    // 0x14290128e: mov r10, r9
    r10 = v4978;

    // 0x142901291: shr r10, 0x20
    r10 = t132;

    // 0x142901295: shr r10, cl
    r10 = t133;

    // 0x142901298: xor r10, r9
    r10 = t134;

    // 0x14290129b: imul r10, r8
    r10 = t135;

    // 0x14290129f: xor r10, rax
    r10 = t136;

    // 0x1429012b4: sete al
    rax = t137;

    // 0x1429012b7: and eax, edx
    rax = t138;

    // 0x1429012bd: imul rsi, rax
    rsi = t139;

    // 0x1429012cb: sub rbx, rsi
    rbx = t140;

    // 0x1429012ce: imul rbx, r15
    rbx = t141;

    // 0x1429012d2: add rbx, rsi
    rbx = t142;

    // 0x1429012df: mov r10, qword ptr [rbp - 0x18]
    r10 = v3300;

    // 0x1429012e3: mov rsi, r10
    rsi = v5086;

    // 0x1429012ed: mov rcx, rsi
    rcx = v5097;

    // 0x1429012f4: mov rax, rsi
    rax = v5097;

    // 0x142901308: mov r9, r10
    r9 = v5086;

    // 0x14290130b: mov rdi, r10
    rdi = v5086;

    // 0x142901315: mov rcx, r9
    rcx = v5139;

    // 0x14290131c: mov r10, r9
    r10 = v5139;

    // 0x14290134e: mov r8, rdi
    r8 = v5130;

    // 0x142901358: mov rcx, r8
    rcx = v5217;

    // 0x14290135f: mov r9, r8
    r9 = v5217;

    // 0x14290138a: mov r9, rdi
    r9 = v5130;

    // 0x14290138d: mov r15, rdi
    r15 = v5130;

    // 0x142901397: mov rcx, r9
    rcx = v5286;

    // 0x14290139e: mov r10, r9
    r10 = v5286;

    // 0x1429013c2: mov r14, r11
    r14 = v4306;

    // 0x1429013d7: mov r9, r12
    r9 = v4210;

    // 0x1429013eb: sub r13, rbx
    r13 = t143;

    // 0x1429013ee: imul r13, rsi
    r13 = v5399;

    // 0x1429013fb: mov rdi, rsi
    rdi = v5425;

    // 0x142901408: mov rsi, r15
    rsi = v5277;

    // 0x142901412: mov rcx, rsi
    rcx = v5440;

    // 0x142901419: mov r8, rsi
    r8 = v5440;

    // 0x142901426: mov r10, rdi
    r10 = v5469;

    // 0x14290143e: mov rdx, r8
    rdx = v5500;

    // 0x142901441: sub rdx, rbx
    rdx = t144;

    // 0x142901444: sub rdx, r13
    rdx = t145;

    // 0x142901451: mov r12, qword ptr [rbp - 0x98]
    r12 = v2794;

    // 0x142901458: mov rdi, r12
    rdi = v5538;

    // 0x14290145b: xor rdi, rsi
    rdi = v5536;

    // 0x142901462: mov rcx, rdi
    rcx = v5549;

    // 0x142901469: mov rax, rdi
    rax = v5549;

    // 0x14290147d: add r9, rdx
    r9 = t146;

    // 0x14290148b: mov rdi, rax
    rdi = v5599;

    // 0x142901496: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2829;

    // 0x14290149f: lea r14, [r9 + r13]
    r14 = v5407;

    // 0x1429014a3: add r14, rbx
    r14 = t147;

    // 0x1429014b0: sub r11, r14
    r11 = t148;

    // 0x1429014ba: imul r11, rax
    r11 = v5646;

    // 0x1429014be: sub rdi, rbx
    rdi = t149;

    // 0x1429014c1: sub rdi, r13
    rdi = t150;

    // 0x1429014c4: sub rdi, r9
    rdi = v5679;

    // 0x1429014c7: sub rdi, r11
    rdi = t151;

    // 0x1429014d4: mov r15, r12
    r15 = v5538;

    // 0x1429014d7: xor r15, r8
    r15 = v5703;

    // 0x1429014de: mov rcx, r15
    rcx = v5714;

    // 0x1429014e5: mov r10, r15
    r10 = v5714;

    // 0x1429014f9: add rsi, rdi
    rsi = t152;

    // 0x14290150d: mov r15, r12
    r15 = v5538;

    // 0x142901510: xor r15, r8
    r15 = v5764;

    // 0x142901517: mov rcx, r15
    rcx = v5775;

    // 0x14290151e: mov rdi, r15
    rdi = v5775;

    // 0x14290152f: mov rax, qword ptr [rbp - 0x38]
    rax = v3196;

    // 0x142901539: imul rsi, rax
    rsi = v5745;

    // 0x14290155e: mov rax, r12
    rax = v5538;

    // 0x142901561: xor rax, r10
    rax = v5865;

    // 0x142901568: mov rcx, rax
    rcx = v5876;

    // 0x14290156f: mov r15, rax
    r15 = v5876;

    // 0x1429015a4: mov rax, r12
    rax = v5538;

    // 0x1429015a7: xor rax, rdx
    rax = v5949;

    // 0x1429015ae: mov rcx, rax
    rcx = v5960;

    // 0x1429015b5: mov r15, rax
    r15 = v5960;

    // 0x1429015e4: mov r10, rax
    r10 = v6028;

    // 0x1429015f1: mov rdx, r12
    rdx = v5538;

    // 0x1429015f4: xor rdx, rax
    rdx = v6037;

    // 0x1429015fb: mov rcx, rdx
    rcx = v6048;

    // 0x142901602: mov r8, rdx
    r8 = v6048;

    // 0x14290161d: mov rax, r8
    rax = v6088;

    // 0x142901620: sub rax, rbx
    rax = t153;

    // 0x142901623: sub rax, r13
    rax = t154;

    // 0x142901626: sub rax, r9
    rax = v6116;

    // 0x142901629: sub rax, r11
    rax = t155;

    // 0x14290162c: sub rax, rsi
    rax = t156;

    // 0x142901639: add rcx, rax
    rcx = t157;

    // 0x14290163c: add r14, qword ptr [rbp - 0xb0]
    r14 = t158;

    // 0x142901643: add r14, r11
    r14 = t159;

    // 0x142901646: add r14, rsi
    r14 = t160;

    // 0x142901654: add r14, rcx
    r14 = v6174;

    // 0x14290165e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4306;

    // 0x14290166a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4266;

    // 0x142901671: mov rax, rdi
    rax = v6235;

    // 0x142901674: shr rax, cl
    rax = t161;

    // 0x142901677: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3274;

    // 0x14290167b: sub rsi, rax
    rsi = t162;

    // 0x14290167e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5469;

    // 0x142901682: or rcx, qword ptr [rbp - 0x48]
    rcx = v5379;

    // 0x142901686: or rcx, qword ptr [rbp - 0xa0]
    rcx = t163;

    // 0x14290168d: or rcx, qword ptr [rbp - 0x30]
    rcx = t164;

    // 0x142901691: mov r8, rcx
    r8 = v6272;

    // 0x142901694: mov rcx, rdx
    rcx = v6216;

    // 0x14290169d: mov rdx, rdi
    rdx = v6235;

    // 0x1429016a0: shr rdx, cl
    rdx = t165;

    // 0x1429016a3: mov rcx, r8
    rcx = v6279;

    // 0x1429016ad: imul rcx, rsi
    rcx = t166;

    // 0x1429016b1: sub rdx, rax
    rdx = t167;

    // 0x1429016b4: add rax, rcx
    rax = t168;

    // 0x1429016b7: sub rdx, rcx
    rdx = t169;

    // 0x1429016ba: sub rsi, rcx
    rsi = t170;

    // 0x1429016bd: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6340;

    // 0x1429016c2: add rax, rdx
    rax = t171;

    // 0x1429016c5: mov rcx, rsi
    rcx = v6348;

    // 0x1429016c8: sub rcx, rdx
    rcx = t172;

    // 0x1429016cb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5817;

    // 0x1429016cf: or rdx, r10
    rdx = v6378;

    // 0x1429016d2: imul rcx, rdx
    rcx = v6370;

    // 0x1429016d6: mov rsi, rdx
    rsi = v6380;

    // 0x1429016d9: add rcx, rax
    rcx = t173;

    // 0x1429016e0: mov al, byte ptr [rbp - 4]
    rax = t174;

    // 0x1429016e3: or al, byte ptr [rbp - 0x70]
    rax = t174;

    // 0x1429016e6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3287;

    // 0x1429016ea: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3380;

    // 0x1429016ee: sub rcx, rdx
    rcx = t175;

    // 0x1429016f4: and r8d, eax
    r8 = t176;

    // 0x1429016f7: and r8d, 1
    r8 = t177;

    // 0x1429016fb: or r8, rsi
    r8 = t178;

    // 0x142901706: imul rcx, r8
    rcx = t179;

    // 0x14290170a: add rcx, rdx
    rcx = t180;

    // 0x142901711: mov r14, rdi
    r14 = v6235;

    // 0x142901714: mov ecx, r14d
    rcx = t181;

    // 0x142901717: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3313;

    // 0x14290171b: or ecx, edx
    rcx = t182;

    // 0x14290171d: lea r11d, [rdi + rdx]
    r11 = t183;

    // 0x142901721: mov r8d, r11d
    r8 = t183;

    // 0x142901724: sub r11d, ecx
    r11 = t184;

    // 0x14290172c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3300;

    // 0x142901730: sub rcx, r12
    rcx = v6541;

    // 0x142901733: or rdi, rsi
    rdi = v6391;

    // 0x14290173a: imul rcx, rdi
    rcx = v6543;

    // 0x14290173e: add rcx, r12
    rcx = v6569;

    // 0x142901745: mov ebx, edx
    rbx = t185;

    // 0x14290174c: and ebx, eax
    rbx = t186;

    // 0x14290174e: mov ecx, r14d
    rcx = t187;

    // 0x142901751: and ecx, eax
    rcx = t188;

    // 0x142901756: and r8d, eax
    r8 = t189;

    // 0x142901760: and r11d, eax
    r11 = t190;

    // 0x142901763: mov rsi, r14
    rsi = v6503;

    // 0x142901766: shr rsi, 0x1e
    rsi = t191;

    // 0x14290176a: mov ecx, esi
    rcx = t192;

    // 0x14290176c: and ecx, eax
    rcx = t193;

    // 0x142901771: mov r10, rdx
    r10 = v6508;

    // 0x142901774: shr r10, 0x1e
    r10 = t194;

    // 0x142901778: mov r15d, r10d
    r15 = t195;

    // 0x14290177b: and r15d, eax
    r15 = t196;

    // 0x14290177e: mov edi, esi
    rdi = t197;

    // 0x142901780: or edi, r10d
    rdi = t198;

    // 0x142901783: lea r9d, [rsi + r10]
    r9 = t199;

    // 0x142901787: mov ecx, r9d
    rcx = t199;

    // 0x14290178a: sub ecx, edi
    rcx = t200;

    // 0x142901791: seta al
    rax = t201;

    // 0x14290179a: seta r13b
    r13 = t202;

    // 0x14290179e: shr rdx, 0x3c
    rdx = t203;

    // 0x1429017a2: mov rbx, r14
    rbx = v6503;

    // 0x1429017a5: shr rbx, 0x3c
    rbx = t204;

    // 0x1429017a9: lea r8d, [rbx + rdx]
    r8 = t205;

    // 0x1429017ad: or bl, dl
    rbx = t206;

    // 0x1429017af: sub r8b, bl
    r8 = t207;

    // 0x1429017b2: sub ecx, r13d
    rcx = t208;

    // 0x1429017b5: lea r14d, [rcx + rax]
    r14 = t209;

    // 0x1429017b9: mov ebx, r14d
    rbx = t209;

    // 0x1429017c2: and ebx, r12d
    rbx = t210;

    // 0x1429017c5: shl r14, 0x1e
    r14 = t211;

    // 0x1429017c9: or r14, r11
    r14 = t212;

    // 0x1429017cc: lea edx, [rax + r9]
    rdx = t213;

    // 0x1429017d0: and edx, r12d
    rdx = t214;

    // 0x1429017d6: seta r15b
    r15 = t215;

    // 0x1429017da: add esi, eax
    rsi = t216;

    // 0x1429017e2: sete sil
    rsi = t217;

    // 0x1429017e6: and al, sil
    rax = t218;

    // 0x1429017e9: or al, r15b
    rax = t219;

    // 0x1429017ec: add al, r8b
    rax = t220;

    // 0x1429017f1: seta dl
    rdx = t221;

    // 0x1429017f4: add edi, r13d
    rdi = t222;

    // 0x1429017f7: neg edi
    rdi = t223;

    // 0x1429017ff: sete bl
    rbx = t224;

    // 0x142901802: and r13b, bl
    r13 = t225;

    // 0x142901805: or dl, r13b
    rdx = t226;

    // 0x142901808: sub al, dl
    rax = t227;

    // 0x14290180a: movzx edx, al
    rdx = t228;

    // 0x14290180d: shl rdx, 0x3c
    rdx = t229;

    // 0x14290181b: and r14, rax
    r14 = t230;

    // 0x14290181e: or r14, rdx
    r14 = t231;

    // 0x142901821: mov r15, qword ptr [rbp - 0x78]
    r15 = v3328;

    // 0x142901825: sub r15, r14
    r15 = t232;

    // 0x142901828: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6279;

    // 0x14290182f: imul r12, r15
    r12 = t233;

    // 0x142901835: mov eax, dword ptr [rbp - 0x8c]
    rax = t189;

    // 0x14290183e: seta sil
    rsi = t234;

    // 0x14290184c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4419;

    // 0x142901853: mov rax, qword ptr [rdx + rdi]
    rax = v3367;

    // 0x14290185b: add ecx, esi
    rcx = t235;

    // 0x14290185d: mov edx, ecx
    rdx = t235;

    // 0x14290185f: shl rcx, 0x1e
    rcx = t236;

    // 0x142901863: or rcx, r11
    rcx = t237;

    // 0x14290186b: and edx, eax
    rdx = t238;

    // 0x14290186d: add r9d, esi
    r9 = t239;

    // 0x142901870: and r9d, eax
    r9 = t240;

    // 0x142901877: seta bl
    rbx = t241;

    // 0x142901884: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4591;

    // 0x14290188b: mov rax, qword ptr [rbp - 0xe8]
    rax = v4668;

    // 0x142901896: add r10d, esi
    r10 = t242;

    // 0x1429018a0: sete dil
    rdi = t243;

    // 0x1429018a4: and sil, dil
    rsi = t244;

    // 0x1429018a7: or sil, bl
    rsi = t245;

    // 0x1429018aa: add sil, r8b
    rsi = t246;

    // 0x1429018ba: mov rax, qword ptr [rbp - 0xc0]
    rax = v6197;

    // 0x1429018c1: lea rax, [r10 + rax - 0x3beea]
    rax = t247;

    // 0x1429018cd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2673;

    // 0x1429018d7: mov rax, qword ptr [rbp - 0x80]
    rax = v6393;

    // 0x1429018df: mov rax, qword ptr [rbp - 0x28]
    rax = v6484;

    // 0x1429018e7: mov rax, qword ptr [rbp - 0x18]
    rax = v6573;

    // 0x1429018ef: seta bl
    rbx = t248;

    // 0x1429018f2: or bl, r13b
    rbx = t249;

    // 0x1429018ff: and rcx, rax
    rcx = t250;

    // 0x142901902: sub sil, bl
    rsi = t251;

    // 0x142901905: movzx eax, sil
    rax = t252;

    // 0x142901909: shl rax, 0x3c
    rax = t253;

    // 0x14290190d: or rcx, rax
    rcx = t254;

    // 0x142901910: sub rcx, r14
    rcx = t255;

    // 0x142901913: lea rax, [r12 + r14]
    rax = t256;

    // 0x142901917: sub rcx, r12
    rcx = t257;

    // 0x14290191a: mov rdx, r15
    rdx = v6973;

    // 0x14290191d: sub rdx, r12
    rdx = t258;

    // 0x142901920: mov r9, qword ptr [rbp - 0x20]
    r9 = v5654;

    // 0x142901924: imul rcx, r9
    rcx = v7273;

    // 0x142901928: add rax, rcx
    rax = t259;

    // 0x14290192b: sub rdx, rcx
    rdx = t260;

    // 0x14290192e: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7305;

    // 0x142901933: add rdx, rax
    rdx = t261;

    // 0x142901947: imul r13, qword ptr [rbp - 0x30]
    r13 = t262;

    // 0x142901956: lea rax, [r14 + r13]
    rax = t263;

    // 0x14290195a: imul rax, qword ptr [rbp - 0xa0]
    rax = t264;

    // 0x142901970: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3341;

    // 0x142901977: imul rcx, rdx
    rcx = t265;

    // 0x14290197b: mov r11, r9
    r11 = v7291;

    // 0x14290197e: mov r8, qword ptr [rbp - 0x48]
    r8 = v5379;

    // 0x14290198f: imul rsi, r8
    rsi = v7380;

    // 0x14290199d: imul rdi, r8
    rdi = v7386;

    // 0x1429019a1: sub r13, rax
    r13 = t266;

    // 0x1429019a4: lea rax, [r10 + r13]
    rax = t267;

    // 0x1429019a8: imul rax, r8
    rax = v7400;

    // 0x1429019ac: mov r15, rax
    r15 = v7402;

    // 0x1429019b3: imul r8, rdx
    r8 = v7363;

    // 0x1429019c1: imul r10, r8
    r10 = t268;

    // 0x1429019c5: add r10, rcx
    r10 = t269;

    // 0x1429019d2: imul rcx, r8
    rcx = t270;

    // 0x1429019f9: imul rax, rdx
    rax = t271;

    // 0x1429019fd: add rax, rcx
    rax = t272;

    // 0x142901a00: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5469;

    // 0x142901a04: or r11, rbx
    r11 = v7373;

    // 0x142901a0b: sub r13, r15
    r13 = t273;

    // 0x142901a0e: add r14, r13
    r14 = t274;

    // 0x142901a15: or rbx, r9
    rbx = v7291;

    // 0x142901a18: imul rbx, rax
    rbx = v7469;

    // 0x142901a1c: mov rax, rdx
    rax = v7363;

    // 0x142901a1f: imul rax, r12
    rax = t275;

    // 0x142901a23: add rax, rcx
    rax = t276;

    // 0x142901a37: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2794;

    // 0x142901a3e: mov rax, rdx
    rax = v7548;

    // 0x142901a41: xor rax, r15
    rax = v7546;

    // 0x142901a48: mov rcx, rax
    rcx = v7559;

    // 0x142901a4f: mov r12, rax
    r12 = v7559;

    // 0x142901a66: xor rdx, r9
    rdx = v7595;

    // 0x142901a6d: mov rcx, rdx
    rcx = v7604;

    // 0x142901a74: mov rax, rdx
    rax = v7604;

    // 0x142901a99: add r10, rbx
    r10 = t277;

    // 0x142901a9c: mov r9, qword ptr [rbp - 0x88]
    r9 = v7527;

    // 0x142901aa3: sub r9, rbx
    r9 = t278;

    // 0x142901ac1: add rdx, r9
    rdx = v7674;

    // 0x142901ac4: add r9, rcx
    r9 = t279;

    // 0x142901ac7: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5817;

    // 0x142901acb: imul rdx, rbx
    rdx = v7698;

    // 0x142901acf: add r10, rdx
    r10 = t280;

    // 0x142901ad2: sub r9, rdx
    r9 = t281;

    // 0x142901adf: add rax, r9
    rax = t282;

    // 0x142901ae2: mov r15, qword ptr [rbp - 0xd0]
    r15 = v6035;

    // 0x142901aed: add rax, r10
    rax = v7720;

    // 0x142901af0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x142901b03: mov rax, qword ptr [rbp - 0x118]
    rax = v3354;

    // 0x142901b0a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3609;

    // 0x142901b11: sub rax, rcx
    rax = t283;

    // 0x142901b14: imul r11, rax
    r11 = v7784;

    // 0x142901b18: add r11, rcx
    r11 = t284;

    // 0x142901b23: mov rax, qword ptr [rbp - 0x110]
    rax = v3367;

    // 0x142901b2a: sub rax, rcx
    rax = t285;

    // 0x142901b2d: imul rax, qword ptr [rbp - 0x60]
    rax = v7817;

    // 0x142901b32: add rax, rcx
    rax = t286;

    // 0x142901b3d: mov rax, qword ptr [rbp - 0x120]
    rax = v3393;

    // 0x142901b44: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7010;

    // 0x142901b48: sub rax, rcx
    rax = t287;

    // 0x142901b4b: imul rax, qword ptr [rbp - 0x70]
    rax = t288;

    // 0x142901b50: add rax, rcx
    rax = t289;

    // 0x142901b69: sub rdi, r8
    rdi = v7388;

    // 0x142901b73: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3255;

    // 0x142901b7a: sub rdi, rax
    rdi = v7893;

    // 0x142901b90: add rsi, r8
    rsi = v7941;

    // 0x142901b93: add rsi, rax
    rsi = v7949;

    // 0x142901ba7: add rax, rcx
    rax = v7967;

    // 0x142901bd8: imul rcx, qword ptr [rbp - 0x30]
    rcx = t290;

    // 0x142901bdd: sub r13, r14
    r13 = v7490;

    // 0x142901bea: add rax, r13
    rax = t291;

    // 0x142901bed: imul rax, qword ptr [rbp - 0x20]
    rax = v8043;

    // 0x142901bf2: sub r13, rax
    r13 = t292;

    // 0x142901bff: add rdx, r13
    rdx = t293;

    // 0x142901c02: imul rdx, rbx
    rdx = v8065;

    // 0x142901c06: sub r13, rdx
    r13 = t294;

    // 0x142901c09: mov rsi, rdx
    rsi = v8073;

    // 0x142901c16: add rdx, r13
    rdx = t295;

    // 0x142901c1d: add rcx, qword ptr [rbp - 0x100]
    rcx = t296;

    // 0x142901c24: add rcx, qword ptr [rbp - 0x18]
    rcx = t297;

    // 0x142901c28: add rcx, qword ptr [rbp - 0x28]
    rcx = t298;

    // 0x142901c2c: add rcx, r14
    rcx = v8117;

    // 0x142901c2f: add rcx, rax
    rcx = t299;

    // 0x142901c32: add rcx, rsi
    rcx = t300;

    // 0x142901c35: add rcx, rdx
    rcx = v8141;

    // 0x142901c42: add rax, rcx
    rax = t301;

    // 0x142901c45: add rax, qword ptr [rbp - 0x78]
    rax = t302;

    // 0x142901c50: pop rbp
    rbp = v2057;

    // 0x142900b52: mov rbp, rsp
    rbp = v8188;

    // 0x142900b5c: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x142900b64: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142900b6c: mov r15, qword ptr [r12 + 0x198]
    r15 = v7979;

    // 0x142900bb2: mov rax, rcx
    rax = v8271;

    // 0x142900bb5: mov r13, rcx
    r13 = v8271;

    // 0x142900bc9: mov r10, rdx
    r10 = v8212;

    // 0x142900bcc: xor r10, r8
    r10 = v8302;

    // 0x142900bd3: mov rcx, r10
    rcx = v8313;

    // 0x142900bda: mov rsi, r10
    rsi = v8313;

    // 0x142900c02: mov r8, rdx
    r8 = v8212;

    // 0x142900c05: xor r8, rax
    r8 = v8363;

    // 0x142900c0c: mov rcx, r8
    rcx = v8374;

    // 0x142900c13: mov r10, r8
    r10 = v8374;

    // 0x142900c3e: mov r10, rdx
    r10 = v8212;

    // 0x142900c48: xor r10, rax
    r10 = v8430;

    // 0x142900c4f: mov rcx, r10
    rcx = v8452;

    // 0x142900c56: mov r14, r10
    r14 = v8452;

    // 0x142900c7d: or rcx, r8
    rcx = v8423;

    // 0x142900c8d: mov r10, rdx
    r10 = v8212;

    // 0x142900c90: xor r10, r8
    r10 = v8535;

    // 0x142900c97: mov rcx, r10
    rcx = v8546;

    // 0x142900c9e: mov r14, r10
    r14 = v8546;

    // 0x142900cc9: mov rdx, rcx
    rdx = v8607;

    // 0x142900cd3: mov rsi, rbx
    rsi = v8210;

    // 0x142900cd6: mov rax, rbx
    rax = v8210;

    // 0x142900cec: imul r9, rdx
    r9 = v8344;

    // 0x142900cf0: mov r8, rdx
    r8 = v8614;

    // 0x142900cfa: mov rax, qword ptr [r12]
    rax = v7154;

    // 0x142900d05: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8247;

    // 0x142900d0d: mov rax, qword ptr [r12 + 8]
    rax = v7180;

    // 0x142900d16: mov rax, qword ptr [r12 + 0x30]
    rax = v7193;

    // 0x142900d1f: mov rax, qword ptr [r12 + 0x48]
    rax = v7206;

    // 0x142900d28: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142900d34: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x142900d3c: mov rax, qword ptr [r12 + 0xe8]
    rax = v7317;

    // 0x142900d48: mov rax, qword ptr [r12 + 0xf8]
    rax = v7752;

    // 0x142900d57: mov rax, qword ptr [r12 + 0x100]
    rax = v7796;

    // 0x142900d66: mov rdx, qword ptr [r12 + 0x120]
    rdx = v7829;

    // 0x142900d75: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142900d81: mov rax, qword ptr [r12 + 0x170]
    rax = v7864;

    // 0x142900d9e: mov r9, r15
    r9 = v8214;

    // 0x142900dba: mov r10, r11
    r10 = v8616;

    // 0x142900de5: mov r14, r13
    r14 = v8281;

    // 0x142900dff: sub r10, rax
    r10 = v8959;

    // 0x142900e0f: imul r15, r8
    r15 = v8947;

    // 0x142900e19: add rcx, rax
    rcx = v8997;

    // 0x142900e20: add rcx, r14
    rcx = v9005;

    // 0x142900e3b: mov r14, rdx
    r14 = v9027;

    // 0x142900e3e: xor r14, rax
    r14 = v9029;

    // 0x142900e45: mov rcx, r14
    rcx = v9040;

    // 0x142900e4c: mov r10, r14
    r10 = v9040;

    // 0x142900e67: mov r14, rdx
    r14 = v9027;

    // 0x142900e6a: xor r14, rax
    r14 = v9080;

    // 0x142900e71: mov rcx, r14
    rcx = v9091;

    // 0x142900e78: mov r15, r14
    r15 = v9091;

    // 0x142900eaa: mov r12, rdx
    r12 = v9027;

    // 0x142900ead: xor r12, r15
    r12 = v9147;

    // 0x142900eb4: mov rcx, r12
    rcx = v9169;

    // 0x142900ebb: mov rax, r12
    rax = v9169;

    // 0x142900ed9: mov r12, rdx
    r12 = v9027;

    // 0x142900edc: xor r12, r15
    r12 = v9216;

    // 0x142900ee3: mov rcx, r12
    rcx = v9227;

    // 0x142900eea: mov r13, r12
    r13 = v9227;

    // 0x142900f46: mov rax, rdx
    rax = v9027;

    // 0x142900f4d: mov rcx, rdx
    rcx = v9027;

    // 0x142900f85: mov r15, rdx
    r15 = v9027;

    // 0x142900fab: mov rcx, r8
    rcx = v9310;

    // 0x142900fda: mov r15, rcx
    r15 = v9553;

    // 0x142900fe3: sub rsi, r14
    rsi = v9571;

    // 0x142900fe6: add r14, r10
    r14 = v9301;

    // 0x142900fe9: mov r10, qword ptr [rbp - 0x38]
    r10 = v8614;

    // 0x142900fed: imul rdx, r10
    rdx = v9510;

    // 0x142900ff7: mov r12, qword ptr [rbp - 0x58]
    r12 = v8863;

    // 0x142900fff: sub rax, rsi
    rax = v9609;

    // 0x142901012: add r14, rsi
    r14 = v9641;

    // 0x142901015: mov r13, qword ptr [rbp - 0x10]
    r13 = v8247;

    // 0x14290101d: add r14, rcx
    r14 = v9649;

    // 0x14290105c: mov r11, r9
    r11 = v8837;

    // 0x142901073: sub rcx, rdi
    rcx = v9696;

    // 0x142901076: add rdi, rax
    rdi = v9677;

    // 0x142901079: imul rsi, r10
    rsi = v9725;

    // 0x142901087: sub rdx, rcx
    rdx = v9765;

    // 0x1429010a1: add rdi, rcx
    rdi = v9795;

    // 0x1429010a8: add rdi, rax
    rdi = v9814;

    // 0x1429010cc: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8271;

    // 0x1429010e8: mov r9, rsi
    r9 = v9885;

    // 0x142901103: sub rax, rdi
    rax = v9868;

    // 0x142901106: add rdi, rcx
    rdi = v9847;

    // 0x142901109: imul rsi, r10
    rsi = v9897;

    // 0x142901117: sub rdx, rax
    rdx = v9948;

    // 0x14290112b: add rdi, rax
    rdi = v9978;

    // 0x142901132: add rdi, rcx
    rdi = v9986;

    // 0x14290117a: add rcx, rdx
    rcx = v10063;

    // 0x14290118e: mov rax, r14
    rax = v9673;

    // 0x142901191: xor rax, rdx
    rax = v10094;

    // 0x142901198: mov rcx, rax
    rcx = v10105;

    // 0x14290119f: mov r8, rax
    r8 = v10105;

    // 0x1429011b6: mov r9, r14
    r9 = v9673;

    // 0x1429011b9: xor r9, rsi
    r9 = v10141;

    // 0x1429011c0: mov rcx, r9
    rcx = v10152;

    // 0x1429011c7: mov rax, r9
    rax = v10152;

    // 0x1429011e9: mov r9, r14
    r9 = v9673;

    // 0x1429011ec: xor r9, rdx
    r9 = v10203;

    // 0x1429011f3: mov rcx, r9
    rcx = v10214;

    // 0x1429011fa: mov r10, r9
    r10 = v10214;

    // 0x142901232: mov r9, r14
    r9 = v9673;

    // 0x14290123c: xor r9, rdx
    r9 = v10280;

    // 0x142901243: mov rcx, r9
    rcx = v10302;

    // 0x14290124a: mov r10, r9
    r10 = v10302;

    // 0x14290127d: mov r9, r14
    r9 = v9673;

    // 0x142901280: xor r9, r8
    r9 = v10374;

    // 0x142901287: mov rcx, r9
    rcx = v10385;

    // 0x14290128e: mov r10, r9
    r10 = v10385;

    // 0x1429012cb: sub rbx, rsi
    rbx = v10468;

    // 0x1429012d2: add rbx, rsi
    rbx = v10464;

    // 0x1429012df: mov r10, qword ptr [rbp - 0x18]
    r10 = v8718;

    // 0x1429012e3: mov rsi, r10
    rsi = v10492;

    // 0x1429012ed: mov rcx, rsi
    rcx = v10503;

    // 0x1429012f4: mov rax, rsi
    rax = v10503;

    // 0x142901308: mov r9, r10
    r9 = v10492;

    // 0x14290130b: mov rdi, r10
    rdi = v10492;

    // 0x142901315: mov rcx, r9
    rcx = v10545;

    // 0x14290131c: mov r10, r9
    r10 = v10545;

    // 0x14290134e: mov r8, rdi
    r8 = v10536;

    // 0x142901358: mov rcx, r8
    rcx = v10623;

    // 0x14290135f: mov r9, r8
    r9 = v10623;

    // 0x14290138a: mov r9, rdi
    r9 = v10536;

    // 0x14290138d: mov r15, rdi
    r15 = v10536;

    // 0x142901397: mov rcx, r9
    rcx = v10692;

    // 0x14290139e: mov r10, r9
    r10 = v10692;

    // 0x1429013c2: mov r14, r11
    r14 = v9713;

    // 0x1429013d7: mov r9, r12
    r9 = v9617;

    // 0x1429013eb: sub r13, rbx
    r13 = v10803;

    // 0x1429013fb: mov rdi, rsi
    rdi = v10831;

    // 0x142901408: mov rsi, r15
    rsi = v10683;

    // 0x142901412: mov rcx, rsi
    rcx = v10846;

    // 0x142901419: mov r8, rsi
    r8 = v10846;

    // 0x142901426: mov r10, rdi
    r10 = v10875;

    // 0x14290143e: mov rdx, r8
    rdx = v10906;

    // 0x142901441: sub rdx, rbx
    rdx = v10924;

    // 0x142901444: sub rdx, r13
    rdx = v10926;

    // 0x142901451: mov r12, qword ptr [rbp - 0x98]
    r12 = v8212;

    // 0x142901458: mov rdi, r12
    rdi = v10944;

    // 0x14290145b: xor rdi, rsi
    rdi = v10942;

    // 0x142901462: mov rcx, rdi
    rcx = v10955;

    // 0x142901469: mov rax, rdi
    rax = v10955;

    // 0x14290148b: mov rdi, rax
    rdi = v11005;

    // 0x142901496: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8247;

    // 0x1429014a3: add r14, rbx
    r14 = v10482;

    // 0x1429014b0: sub r11, r14
    r11 = v11050;

    // 0x1429014be: sub rdi, rbx
    rdi = v11012;

    // 0x1429014c1: sub rdi, r13
    rdi = v11077;

    // 0x1429014c4: sub rdi, r9
    rdi = v11085;

    // 0x1429014c7: sub rdi, r11
    rdi = v11093;

    // 0x1429014d4: mov r15, r12
    r15 = v10944;

    // 0x1429014d7: xor r15, r8
    r15 = v11109;

    // 0x1429014de: mov rcx, r15
    rcx = v11120;

    // 0x1429014e5: mov r10, r15
    r10 = v11120;

    // 0x14290150d: mov r15, r12
    r15 = v10944;

    // 0x142901510: xor r15, r8
    r15 = v11170;

    // 0x142901517: mov rcx, r15
    rcx = v11181;

    // 0x14290151e: mov rdi, r15
    rdi = v11181;

    // 0x14290152f: mov rax, qword ptr [rbp - 0x38]
    rax = v8614;

    // 0x14290155e: mov rax, r12
    rax = v10944;

    // 0x142901561: xor rax, r10
    rax = v11271;

    // 0x142901568: mov rcx, rax
    rcx = v11282;

    // 0x14290156f: mov r15, rax
    r15 = v11282;

    // 0x1429015a4: mov rax, r12
    rax = v10944;

    // 0x1429015a7: xor rax, rdx
    rax = v11355;

    // 0x1429015ae: mov rcx, rax
    rcx = v11366;

    // 0x1429015b5: mov r15, rax
    r15 = v11366;

    // 0x1429015e4: mov r10, rax
    r10 = v11434;

    // 0x1429015f1: mov rdx, r12
    rdx = v10944;

    // 0x1429015f4: xor rdx, rax
    rdx = v11443;

    // 0x1429015fb: mov rcx, rdx
    rcx = v11454;

    // 0x142901602: mov r8, rdx
    r8 = v11454;

    // 0x14290161d: mov rax, r8
    rax = v11494;

    // 0x142901620: sub rax, rbx
    rax = v11512;

    // 0x142901623: sub rax, r13
    rax = v11514;

    // 0x142901626: sub rax, r9
    rax = v11522;

    // 0x142901629: sub rax, r11
    rax = v11530;

    // 0x14290162c: sub rax, rsi
    rax = v11538;

    // 0x14290163c: add r14, qword ptr [rbp - 0xb0]
    r14 = v8673;

    // 0x142901643: add r14, r11
    r14 = v11564;

    // 0x142901646: add r14, rsi
    r14 = v11572;

    // 0x142901654: add r14, rcx
    r14 = v11580;

    // 0x14290165e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9713;

    // 0x14290166a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v9673;

    // 0x142901671: mov rax, rdi
    rax = v11641;

    // 0x142901677: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8692;

    // 0x14290167b: sub rsi, rax
    rsi = v11652;

    // 0x14290167e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10875;

    // 0x142901682: or rcx, qword ptr [rbp - 0x48]
    rcx = v10785;

    // 0x142901686: or rcx, qword ptr [rbp - 0xa0]
    rcx = v9561;

    // 0x14290168d: or rcx, qword ptr [rbp - 0x30]
    rcx = v10446;

    // 0x142901691: mov r8, rcx
    r8 = v11678;

    // 0x142901694: mov rcx, rdx
    rcx = v11622;

    // 0x14290169d: mov rdx, rdi
    rdx = v11641;

    // 0x1429016a3: mov rcx, r8
    rcx = v11685;

    // 0x1429016b1: sub rdx, rax
    rdx = v11706;

    // 0x1429016b4: add rax, rcx
    rax = v11726;

    // 0x1429016b7: sub rdx, rcx
    rdx = v11730;

    // 0x1429016ba: sub rsi, rcx
    rsi = v11654;

    // 0x1429016c2: add rax, rdx
    rax = v11762;

    // 0x1429016c5: mov rcx, rsi
    rcx = v11754;

    // 0x1429016c8: sub rcx, rdx
    rcx = v11774;

    // 0x1429016cb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11223;

    // 0x1429016cf: or rdx, r10
    rdx = v11441;

    // 0x1429016d6: mov rsi, rdx
    rsi = v11786;

    // 0x1429016d9: add rcx, rax
    rcx = v11766;

    // 0x1429016e6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8705;

    // 0x1429016ea: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8798;

    // 0x1429016ee: sub rcx, rdx
    rcx = t303;

    // 0x1429016fb: or r8, rsi
    r8 = v11797;

    // 0x14290170a: add rcx, rdx
    rcx = v11829;

    // 0x142901711: mov r14, rdi
    r14 = v11641;

    // 0x142901717: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8731;

    // 0x14290171b: or ecx, edx
    rcx = t304;

    // 0x14290171d: lea r11d, [rdi + rdx]
    r11 = t305;

    // 0x142901721: mov r8d, r11d
    r8 = t305;

    // 0x14290172c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8718;

    // 0x142901730: sub rcx, r12
    rcx = v11943;

    // 0x142901733: or rdi, rsi
    rdi = v11936;

    // 0x14290173a: imul rcx, rdi
    rcx = v11945;

    // 0x14290173e: add rcx, r12
    rcx = v11971;

    // 0x142901745: mov ebx, edx
    rbx = t306;

    // 0x14290174c: and ebx, eax
    rbx = t307;

    // 0x142901756: and r8d, eax
    r8 = t308;

    // 0x142901763: mov rsi, r14
    rsi = v11907;

    // 0x142901771: mov r10, rdx
    r10 = v11911;

    // 0x142901774: shr r10, 0x1e
    r10 = t309;

    // 0x142901778: mov r15d, r10d
    r15 = t310;

    // 0x14290177b: and r15d, eax
    r15 = t311;

    // 0x142901780: or edi, r10d
    rdi = t312;

    // 0x142901783: lea r9d, [rsi + r10]
    r9 = t313;

    // 0x142901787: mov ecx, r9d
    rcx = t313;

    // 0x14290179a: seta r13b
    r13 = t314;

    // 0x14290179e: shr rdx, 0x3c
    rdx = t315;

    // 0x1429017a2: mov rbx, r14
    rbx = v11907;

    // 0x1429017a9: lea r8d, [rbx + rdx]
    r8 = t316;

    // 0x1429017ad: or bl, dl
    rbx = t317;

    // 0x1429017af: sub r8b, bl
    r8 = t318;

    // 0x1429017b2: sub ecx, r13d
    rcx = t319;

    // 0x1429017b5: lea r14d, [rcx + rax]
    r14 = t319;

    // 0x1429017b9: mov ebx, r14d
    rbx = t319;

    // 0x1429017c2: and ebx, r12d
    rbx = t320;

    // 0x1429017c5: shl r14, 0x1e
    r14 = t321;

    // 0x1429017c9: or r14, r11
    r14 = v12204;

    // 0x1429017cc: lea edx, [rax + r9]
    rdx = t313;

    // 0x1429017d0: and edx, r12d
    rdx = t322;

    // 0x1429017d6: seta r15b
    r15 = t323;

    // 0x1429017f1: seta dl
    rdx = t324;

    // 0x1429017f4: add edi, r13d
    rdi = t325;

    // 0x1429017f7: neg edi
    rdi = t326;

    // 0x1429017ff: sete bl
    rbx = t327;

    // 0x142901802: and r13b, bl
    r13 = t328;

    // 0x142901805: or dl, r13b
    rdx = t329;

    // 0x142901808: sub al, dl
    rax = t330;

    // 0x14290180a: movzx edx, al
    rdx = t331;

    // 0x14290180d: shl rdx, 0x3c
    rdx = t332;

    // 0x14290181b: and r14, rax
    r14 = t333;

    // 0x14290181e: or r14, rdx
    r14 = t334;

    // 0x142901821: mov r15, qword ptr [rbp - 0x78]
    r15 = v8746;

    // 0x142901825: sub r15, r14
    r15 = t335;

    // 0x142901828: mov r12, qword ptr [rbp - 0xb8]
    r12 = v11685;

    // 0x142901835: mov eax, dword ptr [rbp - 0x8c]
    rax = t308;

    // 0x14290183e: seta sil
    rsi = t336;

    // 0x14290184c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9826;

    // 0x14290185b: add ecx, esi
    rcx = t337;

    // 0x14290185d: mov edx, ecx
    rdx = t337;

    // 0x14290185f: shl rcx, 0x1e
    rcx = t338;

    // 0x142901863: or rcx, r11
    rcx = v12426;

    // 0x14290186b: and edx, eax
    rdx = t339;

    // 0x14290186d: add r9d, esi
    r9 = t340;

    // 0x142901870: and r9d, eax
    r9 = t341;

    // 0x142901877: seta bl
    rbx = t342;

    // 0x142901884: mov r11, qword ptr [rbp - 0xf0]
    r11 = v9998;

    // 0x14290188b: mov rax, qword ptr [rbp - 0xe8]
    rax = v10075;

    // 0x142901896: add r10d, esi
    r10 = t343;

    // 0x1429018a0: sete dil
    rdi = t344;

    // 0x1429018a4: and sil, dil
    rsi = t345;

    // 0x1429018a7: or sil, bl
    rsi = t346;

    // 0x1429018aa: add sil, r8b
    rsi = t346;

    // 0x1429018ba: mov rax, qword ptr [rbp - 0xc0]
    rax = v11603;

    // 0x1429018c1: lea rax, [r10 + rax - 0x3beea]
    rax = t347;

    // 0x1429018cd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7760;

    // 0x1429018d7: mov rax, qword ptr [rbp - 0x80]
    rax = v11799;

    // 0x1429018df: mov rax, qword ptr [rbp - 0x28]
    rax = v11888;

    // 0x1429018e7: mov rax, qword ptr [rbp - 0x18]
    rax = v11975;

    // 0x1429018ef: seta bl
    rbx = t348;

    // 0x1429018f2: or bl, r13b
    rbx = t349;

    // 0x1429018ff: and rcx, rax
    rcx = t350;

    // 0x142901902: sub sil, bl
    rsi = t351;

    // 0x142901905: movzx eax, sil
    rax = t352;

    // 0x142901909: shl rax, 0x3c
    rax = t353;

    // 0x14290190d: or rcx, rax
    rcx = t354;

    // 0x142901910: sub rcx, r14
    rcx = t355;

    // 0x142901913: lea rax, [r12 + r14]
    rax = v12356;

    // 0x142901917: sub rcx, r12
    rcx = v12655;

    // 0x14290191a: mov rdx, r15
    rdx = v12365;

    // 0x14290191d: sub rdx, r12
    rdx = v12673;

    // 0x142901920: mov r9, qword ptr [rbp - 0x20]
    r9 = v11060;

    // 0x142901928: add rax, rcx
    rax = v12663;

    // 0x14290192b: sub rdx, rcx
    rdx = v12675;

    // 0x142901933: add rdx, rax
    rdx = v12689;

    // 0x142901956: lea rax, [r14 + r13]
    rax = v12734;

    // 0x142901970: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8759;

    // 0x142901977: imul rcx, rdx
    rcx = t356;

    // 0x14290197b: mov r11, r9
    r11 = v12683;

    // 0x14290197e: mov r8, qword ptr [rbp - 0x48]
    r8 = v10785;

    // 0x142901982: or r11, r8
    r11 = v12763;

    // 0x1429019a1: sub r13, rax
    r13 = v12730;

    // 0x1429019a4: lea rax, [r10 + r13]
    rax = v12542;

    // 0x1429019ac: mov r15, rax
    r15 = v12794;

    // 0x1429019c5: add r10, rcx
    r10 = v12757;

    // 0x1429019e0: add r8, rdi
    r8 = v12835;

    // 0x1429019f9: imul rax, rdx
    rax = t357;

    // 0x1429019fd: add rax, rcx
    rax = v12857;

    // 0x142901a00: mov rbx, qword ptr [rbp - 0x40]
    rbx = v10875;

    // 0x142901a04: or r11, rbx
    r11 = v12869;

    // 0x142901a0b: sub r13, r15
    r13 = v12784;

    // 0x142901a0e: add r14, r13
    r14 = v12734;

    // 0x142901a15: or rbx, r9
    rbx = v12683;

    // 0x142901a1c: mov rax, rdx
    rax = v12755;

    // 0x142901a1f: imul rax, r12
    rax = t358;

    // 0x142901a23: add rax, rcx
    rax = v12915;

    // 0x142901a37: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8212;

    // 0x142901a3e: mov rax, rdx
    rax = v12940;

    // 0x142901a41: xor rax, r15
    rax = v12938;

    // 0x142901a48: mov rcx, rax
    rcx = v12951;

    // 0x142901a4f: mov r12, rax
    r12 = v12951;

    // 0x142901a66: xor rdx, r9
    rdx = v12987;

    // 0x142901a6d: mov rcx, rdx
    rcx = v12996;

    // 0x142901a74: mov rax, rdx
    rax = v12996;

    // 0x142901a99: add r10, rbx
    r10 = v12821;

    // 0x142901a9c: mov r9, qword ptr [rbp - 0x88]
    r9 = v12919;

    // 0x142901aa3: sub r9, rbx
    r9 = v13064;

    // 0x142901ac1: add rdx, r9
    rdx = v13066;

    // 0x142901ac4: add r9, rcx
    r9 = t359;

    // 0x142901ac7: mov rbx, qword ptr [rbp - 0x38]
    rbx = v11223;

    // 0x142901acf: add r10, rdx
    r10 = v13056;

    // 0x142901ad2: sub r9, rdx
    r9 = v13098;

    // 0x142901adf: add rax, r9
    rax = t360;

    // 0x142901ae2: mov r15, qword ptr [rbp - 0xd0]
    r15 = v11441;

    // 0x142901aed: add rax, r10
    rax = v13112;

    // 0x142901af0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7760;

    // 0x142901aff: or r11, qword ptr [rbp - 0x10]
    r11 = v11797;

    // 0x142901b03: mov rax, qword ptr [rbp - 0x118]
    rax = v8772;

    // 0x142901b0a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9027;

    // 0x142901b11: sub rax, rcx
    rax = v13172;

    // 0x142901b18: add r11, rcx
    r11 = v13174;

    // 0x142901b23: mov rax, qword ptr [rbp - 0x110]
    rax = v8785;

    // 0x142901b2a: sub rax, rcx
    rax = v13207;

    // 0x142901b2d: imul rax, qword ptr [rbp - 0x60]
    rax = v13209;

    // 0x142901b32: add rax, rcx
    rax = v13217;

    // 0x142901b3d: mov rax, qword ptr [rbp - 0x120]
    rax = v8811;

    // 0x142901b44: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12402;

    // 0x142901b48: sub rax, rcx
    rax = v13240;

    // 0x142901b50: add rax, rcx
    rax = v13242;

    // 0x142901b69: sub rdi, r8
    rdi = v12780;

    // 0x142901b6c: add rax, rdi
    rax = v13277;

    // 0x142901b73: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8673;

    // 0x142901b7a: sub rdi, rax
    rdi = v13285;

    // 0x142901b7d: sub rdi, rdx
    rdi = t361;

    // 0x142901b8a: add rcx, rdi
    rcx = t362;

    // 0x142901b8d: add rsi, rdx
    rsi = v13305;

    // 0x142901b90: add rsi, r8
    rsi = v13333;

    // 0x142901b93: add rsi, rax
    rsi = v13341;

    // 0x142901ba0: add rax, rsi
    rax = t363;

    // 0x142901ba7: add rax, rcx
    rax = v13359;

    // 0x142901bbc: add rax, rdx
    rax = t364;

    // 0x142901bbf: add rax, qword ptr [rbp - 0xd8]
    rax = t365;

    // 0x142901bdd: sub r13, r14
    r13 = v12882;

    // 0x142901bea: add rax, r13
    rax = v13433;

    // 0x142901bf2: sub r13, rax
    r13 = v13425;

    // 0x142901bff: add rdx, r13
    rdx = v13455;

    // 0x142901c06: sub r13, rdx
    r13 = v13447;

    // 0x142901c09: mov rsi, rdx
    rsi = v13465;

    // 0x142901c16: add rdx, r13
    rdx = v13479;

    // 0x142901c1d: add rcx, qword ptr [rbp - 0x100]
    rcx = v8744;

    // 0x142901c24: add rcx, qword ptr [rbp - 0x18]
    rcx = v13493;

    // 0x142901c28: add rcx, qword ptr [rbp - 0x28]
    rcx = v13501;

    // 0x142901c2c: add rcx, r14
    rcx = v13509;

    // 0x142901c2f: add rcx, rax
    rcx = v13517;

    // 0x142901c32: add rcx, rsi
    rcx = v13525;

    // 0x142901c35: add rcx, rdx
    rcx = v13533;

    // 0x142901c45: add rax, qword ptr [rbp - 0x78]
    rax = t366;

    // 0x142901c50: pop rbp
    rbp = v8183;

    // 0x14045040e: mov rsp, r12
    rsp = v13152;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12572;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12585;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12598;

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
    r9 = v12709;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13144;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13188;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13221;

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
    rdx = v13256;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13599;

    // 0x14014ff7b: mov rax, rcx
    rax = v13593;

    // 0x14014ff88: mov r10, rsi
    r10 = v13727;

    // 0x14014ff8b: imul r10, r8
    r10 = t367;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13735;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t368;

    // 0x14014ff96: mov rcx, r10
    rcx = v13735;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t369;

    // 0x14014ff9d: shr rbx, cl
    rbx = t370;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13649;

    // 0x14014ffa3: xor rbx, r10
    rbx = t371;

    // 0x14014ffa6: imul rbx, r8
    rbx = t372;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t373;

    // 0x14014ffb1: or rax, r9
    rax = v13623;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t374;

    // 0x14014ffc9: neg rcx
    rcx = t375;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t376;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t377;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t378;

    // 0x14014fff8: imul rdx, rbx
    rdx = t379;

    // 0x140150003: sub r9, rdx
    r9 = t380;

    // 0x140150006: mov rdx, rax
    rdx = v13791;

    // 0x140150009: call r9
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
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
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

    // 0x1403e60e5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14263b201: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14263b212: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142900b51: push rbp
    *(uint8_t*)0x7fff001fee37 = t437;
    *(uint8_t*)0x7fff001fee36 = t438;
    *(uint8_t*)0x7fff001fee35 = t439;
    *(uint8_t*)0x7fff001fee34 = t440;
    *(uint8_t*)0x7fff001fee33 = t441;
    *(uint8_t*)0x7fff001fee32 = t442;
    *(uint8_t*)0x7fff001fee31 = t443;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142900b7e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2d1db4092c4b7bc9;

    // 0x142900b91: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2d1db4092c4b7bca;

    // 0x142900b97: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2829;

    // 0x142900bb8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2853;

    // 0x142900c41: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x142900c67: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2941;

    // 0x142900cbc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142900cf3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3196;

    // 0x142900cfe: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3255;

    // 0x142900d12: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t465;
    *(uint8_t*)0x7fff001fedb6 = t466;
    *(uint8_t*)0x7fff001fedb5 = t467;
    *(uint8_t*)0x7fff001fedb4 = t468;
    *(uint8_t*)0x7fff001fedb3 = t469;
    *(uint8_t*)0x7fff001fedb2 = t470;
    *(uint8_t*)0x7fff001fedb1 = t471;
    *(uint64_t*)0x7fff001fedb0 = v3274;

    // 0x142900d1b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t472;
    *(uint8_t*)0x7fff001fee0e = t473;
    *(uint8_t*)0x7fff001fee0d = t474;
    *(uint8_t*)0x7fff001fee0c = t475;
    *(uint8_t*)0x7fff001fee0b = t476;
    *(uint8_t*)0x7fff001fee0a = t477;
    *(uint8_t*)0x7fff001fee09 = t478;
    *(uint64_t*)0x7fff001fee08 = v3287;

    // 0x142900d24: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3300;

    // 0x142900d30: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t479;
    *(uint8_t*)0x7fff001fedce = t480;
    *(uint8_t*)0x7fff001fedcd = t481;
    *(uint8_t*)0x7fff001fedcc = t482;
    *(uint8_t*)0x7fff001fedcb = t483;
    *(uint8_t*)0x7fff001fedca = t484;
    *(uint8_t*)0x7fff001fedc9 = t485;
    *(uint64_t*)0x7fff001fedc8 = v3313;

    // 0x142900d44: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t486;
    *(uint8_t*)0x7fff001fedbe = t487;
    *(uint8_t*)0x7fff001fedbd = t488;
    *(uint8_t*)0x7fff001fedbc = t489;
    *(uint8_t*)0x7fff001fedbb = t490;
    *(uint8_t*)0x7fff001fedba = t491;
    *(uint8_t*)0x7fff001fedb9 = t492;
    *(uint64_t*)0x7fff001fedb8 = v3328;

    // 0x142900d50: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t493;
    *(uint8_t*)0x7fff001fedae = t494;
    *(uint8_t*)0x7fff001fedad = t495;
    *(uint8_t*)0x7fff001fedac = t496;
    *(uint8_t*)0x7fff001fedab = t497;
    *(uint8_t*)0x7fff001fedaa = t498;
    *(uint8_t*)0x7fff001feda9 = t499;
    *(uint64_t*)0x7fff001feda8 = v3341;

    // 0x142900d5f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t500;
    *(uint8_t*)0x7fff001fed1e = t501;
    *(uint8_t*)0x7fff001fed1d = t502;
    *(uint8_t*)0x7fff001fed1c = t503;
    *(uint8_t*)0x7fff001fed1b = t504;
    *(uint8_t*)0x7fff001fed1a = t505;
    *(uint8_t*)0x7fff001fed19 = t506;
    *(uint64_t*)0x7fff001fed18 = v3354;

    // 0x142900d6e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t507;
    *(uint8_t*)0x7fff001fed26 = t508;
    *(uint8_t*)0x7fff001fed25 = t509;
    *(uint8_t*)0x7fff001fed24 = t510;
    *(uint8_t*)0x7fff001fed23 = t511;
    *(uint8_t*)0x7fff001fed22 = t512;
    *(uint8_t*)0x7fff001fed21 = t513;
    *(uint64_t*)0x7fff001fed20 = v3367;

    // 0x142900d7d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t514;
    *(uint8_t*)0x7fff001fedd6 = t515;
    *(uint8_t*)0x7fff001fedd5 = t516;
    *(uint8_t*)0x7fff001fedd4 = t517;
    *(uint8_t*)0x7fff001fedd3 = t518;
    *(uint8_t*)0x7fff001fedd2 = t519;
    *(uint8_t*)0x7fff001fedd1 = t520;
    *(uint64_t*)0x7fff001fedd0 = v3380;

    // 0x142900d89: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t521;
    *(uint8_t*)0x7fff001fed16 = t522;
    *(uint8_t*)0x7fff001fed15 = t523;
    *(uint8_t*)0x7fff001fed14 = t524;
    *(uint8_t*)0x7fff001fed13 = t525;
    *(uint8_t*)0x7fff001fed12 = t526;
    *(uint8_t*)0x7fff001fed11 = t527;
    *(uint64_t*)0x7fff001fed10 = v3393;

    // 0x142900d90: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001fed0f = t507;
    *(uint8_t*)0x7fff001fed0e = t508;
    *(uint8_t*)0x7fff001fed0d = t509;
    *(uint8_t*)0x7fff001fed0c = t510;
    *(uint8_t*)0x7fff001fed0b = t511;
    *(uint8_t*)0x7fff001fed0a = t512;
    *(uint8_t*)0x7fff001fed09 = t513;
    *(uint64_t*)0x7fff001fed08 = v3367;

    // 0x142900db0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x878eb204c182c524;

    // 0x142900db6: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3445;

    // 0x142900dc0: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3460;

    // 0x142900dc4: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3200;

    // 0x142900ea3: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x142900f59: mov r15d, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x142900f5c: and r15d, edi
    *(bytes<0>*)<sym> = t529;

    // 0x142900f5f: mov r12d, edx
    *(bytes<0>*)<sym> = t530;

    // 0x142900f62: and r12d, edi
    *(bytes<0>*)<sym> = t531;

    // 0x142900f65: lea r13d, [rdx + 3]
    *(bytes<0>*)<sym> = t532;

    // 0x142900f69: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t533;
    *(uint8_t*)0x7fff001fed2e = t534;
    *(uint8_t*)0x7fff001fed2d = t535;
    *(uint8_t*)0x7fff001fed2c = t536;
    *(uint8_t*)0x7fff001fed2b = t537;
    *(uint8_t*)0x7fff001fed2a = t538;
    *(uint8_t*)0x7fff001fed29 = t539;
    *(uint64_t*)0x7fff001fed28 = v3609;

    // 0x142900f70: and r13d, edi
    *(bytes<0>*)<sym> = t540;

    // 0x142900f73: cmp r13d, r12d
    *(bytes<0>*)<sym> = t541;

    // 0x142900f76: adc ecx, 0
    *(bytes<0>*)<sym> = t542;

    // 0x142900f79: and ecx, edi
    *(bytes<0>*)<sym> = t543;

    // 0x142900f7b: cmp ecx, r15d
    *(bytes<0>*)<sym> = t544;

    // 0x142900f92: mov r13d, r15d
    *(bytes<0>*)<sym> = t545;

    // 0x142900fce: movzx ecx, r15b
    *(bytes<0>*)<sym> = t546;
    *(bytes<0>*)<sym> = t547;

    // 0x14290109a: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v3326;

    // 0x1429010ab: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t548;
    *(uint8_t*)0x7fff001fed3e = t549;
    *(uint8_t*)0x7fff001fed3d = t550;
    *(uint8_t*)0x7fff001fed3c = t551;
    *(uint8_t*)0x7fff001fed3b = t552;
    *(uint8_t*)0x7fff001fed3a = t553;
    *(uint8_t*)0x7fff001fed39 = t554;
    *(uint64_t*)0x7fff001fed38 = v4419;

    // 0x1429010fc: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t555;
    *(uint8_t*)0x7fff001fed96 = t556;
    *(uint8_t*)0x7fff001fed95 = t557;
    *(uint8_t*)0x7fff001fed94 = t558;
    *(uint8_t*)0x7fff001fed93 = t559;
    *(uint8_t*)0x7fff001fed92 = t560;
    *(uint8_t*)0x7fff001fed91 = t561;
    *(uint64_t*)0x7fff001fed90 = v4154;

    // 0x142901135: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t562;
    *(uint8_t*)0x7fff001fed46 = t563;
    *(uint8_t*)0x7fff001fed45 = t564;
    *(uint8_t*)0x7fff001fed44 = t565;
    *(uint8_t*)0x7fff001fed43 = t566;
    *(uint8_t*)0x7fff001fed42 = t567;
    *(uint8_t*)0x7fff001fed41 = t568;
    *(uint64_t*)0x7fff001fed40 = v4591;

    // 0x14290117d: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4668;

    // 0x142901235: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t569;
    *(uint8_t*)0x7fff001fed6e = t570;
    *(uint8_t*)0x7fff001fed6d = t571;
    *(uint8_t*)0x7fff001fed6c = t572;
    *(uint8_t*)0x7fff001fed6b = t573;
    *(uint8_t*)0x7fff001fed6a = t574;
    *(uint8_t*)0x7fff001fed69 = t575;
    *(uint64_t*)0x7fff001fed68 = v4266;

    // 0x1429012ac: cmp r10, rax
    *(bytes<0>*)<sym> = t576;

    // 0x1429012b7: and eax, edx
    *(bytes<0>*)<sym> = t577;

    // 0x1429012b9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t578;
    *(uint8_t*)0x7fff001fee06 = t579;
    *(uint8_t*)0x7fff001fee05 = t580;
    *(uint8_t*)0x7fff001fee04 = t581;
    *(uint8_t*)0x7fff001fee03 = t582;
    *(uint8_t*)0x7fff001fee02 = t583;
    *(uint8_t*)0x7fff001fee01 = t584;
    *(uint64_t*)0x7fff001fee00 = v5040;

    // 0x1429013d3: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4306;

    // 0x1429013dd: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5379;

    // 0x142901429: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5469;

    // 0x142901437: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v5500;

    // 0x14290148e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5599;

    // 0x1429014b6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5654;

    // 0x142901535: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5817;

    // 0x14290154d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9c8f0b873d92e554;

    // 0x142901593: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3d397d91017decd3;

    // 0x1429015d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf870a3e79e06e405;

    // 0x142901616: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v6088;

    // 0x142901649: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v6035;

    // 0x142901657: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t585;
    *(uint8_t*)0x7fff001fed76 = t586;
    *(uint8_t*)0x7fff001fed75 = t587;
    *(uint8_t*)0x7fff001fed74 = t588;
    *(uint8_t*)0x7fff001fed73 = t589;
    *(uint8_t*)0x7fff001fed72 = t590;
    *(uint8_t*)0x7fff001fed71 = t591;
    *(uint64_t*)0x7fff001fed70 = v6197;

    // 0x1429016a6: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t592;
    *(uint8_t*)0x7fff001fed7e = t593;
    *(uint8_t*)0x7fff001fed7d = t594;
    *(uint8_t*)0x7fff001fed7c = t595;
    *(uint8_t*)0x7fff001fed7b = t596;
    *(uint8_t*)0x7fff001fed7a = t597;
    *(uint8_t*)0x7fff001fed79 = t598;
    *(uint64_t*)0x7fff001fed78 = v6279;

    // 0x1429016dc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t599;
    *(uint8_t*)0x7fff001fedb6 = t600;
    *(uint8_t*)0x7fff001fedb5 = t601;
    *(uint8_t*)0x7fff001fedb4 = t602;
    *(uint8_t*)0x7fff001fedb3 = t603;
    *(uint8_t*)0x7fff001fedb2 = t604;
    *(uint8_t*)0x7fff001fedb1 = t605;
    *(uint64_t*)0x7fff001fedb0 = v6393;

    // 0x1429016f4: and r8d, eax
    *(bytes<0>*)<sym> = t606;

    // 0x1429016f7: and r8d, 1
    *(bytes<0>*)<sym> = t607;

    // 0x1429016fe: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t608;
    *(uint8_t*)0x7fff001fedc6 = t609;
    *(uint8_t*)0x7fff001fedc5 = t610;
    *(uint8_t*)0x7fff001fedc4 = t611;
    *(uint8_t*)0x7fff001fedc3 = t612;
    *(uint8_t*)0x7fff001fedc2 = t613;
    *(uint8_t*)0x7fff001fedc1 = t614;
    *(uint64_t*)0x7fff001fedc0 = v6451;

    // 0x142901702: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6391;

    // 0x14290170d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t615;
    *(uint8_t*)0x7fff001fee0e = t616;
    *(uint8_t*)0x7fff001fee0d = t617;
    *(uint8_t*)0x7fff001fee0c = t618;
    *(uint8_t*)0x7fff001fee0b = t619;
    *(uint8_t*)0x7fff001fee0a = t620;
    *(uint8_t*)0x7fff001fee09 = t621;
    *(uint64_t*)0x7fff001fee08 = v6484;

    // 0x142901714: mov ecx, r14d
    *(bytes<0>*)<sym> = t622;

    // 0x14290171b: or ecx, edx
    *(bytes<0>*)<sym> = t623;

    // 0x14290171d: lea r11d, [rdi + rdx]
    *(bytes<0>*)<sym> = t624;

    // 0x142901724: sub r11d, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x142901736: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v6551;

    // 0x142901741: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6573;

    // 0x142901745: mov ebx, edx
    *(bytes<0>*)<sym> = t626;

    // 0x14290174c: and ebx, eax
    *(bytes<0>*)<sym> = t627;

    // 0x14290174e: mov ecx, r14d
    *(bytes<0>*)<sym> = t622;

    // 0x142901751: and ecx, eax
    *(bytes<0>*)<sym> = t628;

    // 0x142901753: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = t629;
    *(uint8_t*)0x7fff001fede2 = t630;
    *(uint8_t*)0x7fff001fede1 = t631;
    *(uint32_t*)0x7fff001fede0 = v6608;

    // 0x142901756: and r8d, eax
    *(bytes<0>*)<sym> = t632;

    // 0x142901759: mov dword ptr [rbp - 0x8c], r8d
    *(uint8_t*)0x7fff001feda7 = t633;
    *(uint8_t*)0x7fff001feda6 = t634;
    *(uint8_t*)0x7fff001feda5 = t635;
    *(uint8_t*)0x7fff001feda4 = t636;
    *(uint32_t*)0x7fff001feda4 = v6623;

    // 0x142901760: and r11d, eax
    *(bytes<0>*)<sym> = t637;

    // 0x14290176a: mov ecx, esi
    *(bytes<0>*)<sym> = t638;

    // 0x14290176c: and ecx, eax
    *(bytes<0>*)<sym> = t639;

    // 0x14290176e: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = t640;
    *(uint8_t*)0x7fff001fee2e = t641;
    *(uint8_t*)0x7fff001fee2d = t642;
    *(uint8_t*)0x7fff001fee2c = t643;
    *(uint32_t*)0x7fff001fee2c = v6658;

    // 0x142901778: mov r15d, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x14290177b: and r15d, eax
    *(bytes<0>*)<sym> = t645;

    // 0x14290177e: mov edi, esi
    *(bytes<0>*)<sym> = t638;

    // 0x142901780: or edi, r10d
    *(bytes<0>*)<sym> = t646;

    // 0x142901783: lea r9d, [rsi + r10]
    *(bytes<0>*)<sym> = t647;

    // 0x14290178a: sub ecx, edi
    *(bytes<0>*)<sym> = t648;

    // 0x14290178e: cmp ebx, r8d
    *(bytes<0>*)<sym> = t649;

    // 0x142901797: cmp r11d, r8d
    *(bytes<0>*)<sym> = t650;

    // 0x1429017a9: lea r8d, [rbx + rdx]
    *(bytes<0>*)<sym> = t651;

    // 0x1429017b2: sub ecx, r13d
    *(bytes<0>*)<sym> = t652;

    // 0x1429017b5: lea r14d, [rcx + rax]
    *(bytes<0>*)<sym> = t653;

    // 0x1429017c2: and ebx, r12d
    *(bytes<0>*)<sym> = t654;

    // 0x1429017cc: lea edx, [rax + r9]
    *(bytes<0>*)<sym> = t655;

    // 0x1429017d0: and edx, r12d
    *(bytes<0>*)<sym> = t656;

    // 0x1429017d3: cmp r15d, edx
    *(bytes<0>*)<sym> = t657;

    // 0x1429017da: add esi, eax
    *(bytes<0>*)<sym> = t658;

    // 0x1429017dc: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t659;

    // 0x1429017ef: cmp ebx, edx
    *(bytes<0>*)<sym> = t660;

    // 0x1429017f4: add edi, r13d
    *(bytes<0>*)<sym> = t661;

    // 0x1429017f7: neg edi
    *(bytes<0>*)<sym> = t662;

    // 0x1429017f9: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t663;

    // 0x14290180a: movzx edx, al
    *(bytes<0>*)<sym> = t664;
    *(bytes<0>*)<sym> = t665;

    // 0x14290183b: cmp dword ptr [rbp - 0x50], eax
    *(bytes<0>*)<sym> = t666;

    // 0x142901857: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t667;
    *(uint8_t*)0x7fff001fedce = t668;
    *(uint8_t*)0x7fff001fedcd = t669;
    *(uint8_t*)0x7fff001fedcc = t670;
    *(uint8_t*)0x7fff001fedcb = t671;
    *(uint8_t*)0x7fff001fedca = t672;
    *(uint8_t*)0x7fff001fedc9 = t673;
    *(uint64_t*)0x7fff001fedc8 = v7010;

    // 0x14290185b: add ecx, esi
    *(bytes<0>*)<sym> = t674;

    // 0x14290186b: and edx, eax
    *(bytes<0>*)<sym> = t675;

    // 0x14290186d: add r9d, esi
    *(bytes<0>*)<sym> = t676;

    // 0x142901870: and r9d, eax
    *(bytes<0>*)<sym> = t677;

    // 0x142901873: cmp dword ptr [rbp - 4], r9d
    *(bytes<0>*)<sym> = t678;

    // 0x142901892: mov qword ptr [rdi + r11], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v7089;

    // 0x142901896: add r10d, esi
    *(bytes<0>*)<sym> = t679;

    // 0x142901899: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t680;

    // 0x1429018ad: cmp edx, r9d
    *(bytes<0>*)<sym> = t681;

    // 0x1429018c9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t682;
    *(uint8_t*)0x7fff001fedbe = t683;
    *(uint8_t*)0x7fff001fedbd = t684;
    *(uint8_t*)0x7fff001fedbc = t685;
    *(uint8_t*)0x7fff001fedbb = t686;
    *(uint8_t*)0x7fff001fedba = t687;
    *(uint8_t*)0x7fff001fedb9 = t688;
    *(uint64_t*)0x7fff001fedb8 = v7154;

    // 0x1429018d4: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t682;
    *(uint8_t*)0x7fff001fee46 = t683;
    *(uint8_t*)0x7fff001fee45 = t684;
    *(uint8_t*)0x7fff001fee44 = t685;
    *(uint8_t*)0x7fff001fee43 = t686;
    *(uint8_t*)0x7fff001fee42 = t687;
    *(uint8_t*)0x7fff001fee41 = t688;
    *(uint64_t*)0x7fff001fee40 = v7154;

    // 0x1429018db: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t689;
    *(uint8_t*)0x7fff001fee4e = t690;
    *(uint8_t*)0x7fff001fee4d = t691;
    *(uint8_t*)0x7fff001fee4c = t692;
    *(uint8_t*)0x7fff001fee4b = t693;
    *(uint8_t*)0x7fff001fee4a = t694;
    *(uint8_t*)0x7fff001fee49 = t695;
    *(uint64_t*)0x7fff001fee48 = v7180;

    // 0x1429018e3: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t696;
    *(uint8_t*)0x7fff001fee76 = t697;
    *(uint8_t*)0x7fff001fee75 = t698;
    *(uint8_t*)0x7fff001fee74 = t699;
    *(uint8_t*)0x7fff001fee73 = t700;
    *(uint8_t*)0x7fff001fee72 = t701;
    *(uint8_t*)0x7fff001fee71 = t702;
    *(uint64_t*)0x7fff001fee70 = v7193;

    // 0x1429018eb: mov qword ptr [rdi + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v7206;

    // 0x142901905: movzx eax, sil
    *(bytes<0>*)<sym> = t703;
    *(bytes<0>*)<sym> = t704;

    // 0x142901936: mov qword ptr [rdi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t705;
    *(uint8_t*)0x7fff001fef2e = t706;
    *(uint8_t*)0x7fff001fef2d = t707;
    *(uint8_t*)0x7fff001fef2c = t708;
    *(uint8_t*)0x7fff001fef2b = t709;
    *(uint8_t*)0x7fff001fef2a = t710;
    *(uint8_t*)0x7fff001fef29 = t711;
    *(uint64_t*)0x7fff001fef28 = v7317;

    // 0x142901962: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t712;
    *(uint8_t*)0x7fff001fee1e = t713;
    *(uint8_t*)0x7fff001fee1d = t714;
    *(uint8_t*)0x7fff001fee1c = t715;
    *(uint8_t*)0x7fff001fee1b = t716;
    *(uint8_t*)0x7fff001fee1a = t717;
    *(uint8_t*)0x7fff001fee19 = t718;
    *(uint64_t*)0x7fff001fee18 = v7346;

    // 0x1429019af: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t719;
    *(uint8_t*)0x7fff001fee0e = t720;
    *(uint8_t*)0x7fff001fee0d = t721;
    *(uint8_t*)0x7fff001fee0c = t722;
    *(uint8_t*)0x7fff001fee0b = t723;
    *(uint8_t*)0x7fff001fee0a = t724;
    *(uint8_t*)0x7fff001fee09 = t725;
    *(uint64_t*)0x7fff001fee08 = v7402;

    // 0x142901a26: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t726;
    *(uint8_t*)0x7fff001fedae = t727;
    *(uint8_t*)0x7fff001fedad = t728;
    *(uint8_t*)0x7fff001fedac = t729;
    *(uint8_t*)0x7fff001fedab = t730;
    *(uint8_t*)0x7fff001fedaa = t731;
    *(uint8_t*)0x7fff001feda9 = t732;
    *(uint64_t*)0x7fff001feda8 = v7527;

    // 0x142901af7: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t733;
    *(uint8_t*)0x7fff001fef3e = t734;
    *(uint8_t*)0x7fff001fef3d = t735;
    *(uint8_t*)0x7fff001fef3c = t736;
    *(uint8_t*)0x7fff001fef3b = t737;
    *(uint8_t*)0x7fff001fef3a = t738;
    *(uint8_t*)0x7fff001fef39 = t739;
    *(uint64_t*)0x7fff001fef38 = v7752;

    // 0x142901b1b: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t740;
    *(uint8_t*)0x7fff001fef46 = t741;
    *(uint8_t*)0x7fff001fef45 = t742;
    *(uint8_t*)0x7fff001fef44 = t743;
    *(uint8_t*)0x7fff001fef43 = t744;
    *(uint8_t*)0x7fff001fef42 = t745;
    *(uint8_t*)0x7fff001fef41 = t746;
    *(uint64_t*)0x7fff001fef40 = v7796;

    // 0x142901b35: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t747;
    *(uint8_t*)0x7fff001fef66 = t748;
    *(uint8_t*)0x7fff001fef65 = t749;
    *(uint8_t*)0x7fff001fef64 = t750;
    *(uint8_t*)0x7fff001fef63 = t751;
    *(uint8_t*)0x7fff001fef62 = t752;
    *(uint8_t*)0x7fff001fef61 = t753;
    *(uint64_t*)0x7fff001fef60 = v7829;

    // 0x142901b53: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t754;
    *(uint8_t*)0x7fff001fefb6 = t755;
    *(uint8_t*)0x7fff001fefb5 = t756;
    *(uint8_t*)0x7fff001fefb4 = t757;
    *(uint8_t*)0x7fff001fefb3 = t758;
    *(uint8_t*)0x7fff001fefb2 = t759;
    *(uint8_t*)0x7fff001fefb1 = t760;
    *(uint64_t*)0x7fff001fefb0 = v7864;

    // 0x142901baa: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7979;

    // 0x142901bc6: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8008;

    // 0x142900b51: push rbp
    *(uint8_t*)0x7fff001fee37 = t761;
    *(uint8_t*)0x7fff001fee36 = t762;
    *(uint8_t*)0x7fff001fee35 = t763;
    *(uint8_t*)0x7fff001fee34 = t764;
    *(uint8_t*)0x7fff001fee33 = t765;
    *(uint8_t*)0x7fff001fee32 = t766;
    *(uint8_t*)0x7fff001fee31 = t767;
    *(uint64_t*)0x7fff001fee30 = v8183;

    // 0x142900b7e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9c00f64c8031adf3;

    // 0x142900b91: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9c00f64c8031adf4;

    // 0x142900b97: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8247;

    // 0x142900bb8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8271;

    // 0x142900c41: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8212;

    // 0x142900c67: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8359;

    // 0x142900cbc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142900cf3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8614;

    // 0x142900cfe: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t768;
    *(uint8_t*)0x7fff001fed86 = t769;
    *(uint8_t*)0x7fff001fed85 = t770;
    *(uint8_t*)0x7fff001fed84 = t771;
    *(uint8_t*)0x7fff001fed83 = t772;
    *(uint8_t*)0x7fff001fed82 = t773;
    *(uint8_t*)0x7fff001fed81 = t774;
    *(uint64_t*)0x7fff001fed80 = v8673;

    // 0x142900d12: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t775;
    *(uint8_t*)0x7fff001fedb6 = t776;
    *(uint8_t*)0x7fff001fedb5 = t777;
    *(uint8_t*)0x7fff001fedb4 = t778;
    *(uint8_t*)0x7fff001fedb3 = t779;
    *(uint8_t*)0x7fff001fedb2 = t780;
    *(uint8_t*)0x7fff001fedb1 = t781;
    *(uint64_t*)0x7fff001fedb0 = v8692;

    // 0x142900d1b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t782;
    *(uint8_t*)0x7fff001fee0e = t783;
    *(uint8_t*)0x7fff001fee0d = t784;
    *(uint8_t*)0x7fff001fee0c = t785;
    *(uint8_t*)0x7fff001fee0b = t786;
    *(uint8_t*)0x7fff001fee0a = t787;
    *(uint8_t*)0x7fff001fee09 = t788;
    *(uint64_t*)0x7fff001fee08 = v8705;

    // 0x142900d24: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8718;

    // 0x142900d30: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t789;
    *(uint8_t*)0x7fff001fedce = t790;
    *(uint8_t*)0x7fff001fedcd = t791;
    *(uint8_t*)0x7fff001fedcc = t792;
    *(uint8_t*)0x7fff001fedcb = t793;
    *(uint8_t*)0x7fff001fedca = t794;
    *(uint8_t*)0x7fff001fedc9 = t795;
    *(uint64_t*)0x7fff001fedc8 = v8731;

    // 0x142900d44: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t796;
    *(uint8_t*)0x7fff001fedbe = t797;
    *(uint8_t*)0x7fff001fedbd = t798;
    *(uint8_t*)0x7fff001fedbc = t799;
    *(uint8_t*)0x7fff001fedbb = t800;
    *(uint8_t*)0x7fff001fedba = t801;
    *(uint8_t*)0x7fff001fedb9 = t802;
    *(uint64_t*)0x7fff001fedb8 = v8746;

    // 0x142900d50: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t803;
    *(uint8_t*)0x7fff001fedae = t804;
    *(uint8_t*)0x7fff001fedad = t805;
    *(uint8_t*)0x7fff001fedac = t806;
    *(uint8_t*)0x7fff001fedab = t807;
    *(uint8_t*)0x7fff001fedaa = t808;
    *(uint8_t*)0x7fff001feda9 = t809;
    *(uint64_t*)0x7fff001feda8 = v8759;

    // 0x142900d5f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t810;
    *(uint8_t*)0x7fff001fed1e = t811;
    *(uint8_t*)0x7fff001fed1d = t812;
    *(uint8_t*)0x7fff001fed1c = t813;
    *(uint8_t*)0x7fff001fed1b = t814;
    *(uint8_t*)0x7fff001fed1a = t815;
    *(uint8_t*)0x7fff001fed19 = t816;
    *(uint64_t*)0x7fff001fed18 = v8772;

    // 0x142900d6e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t817;
    *(uint8_t*)0x7fff001fed26 = t818;
    *(uint8_t*)0x7fff001fed25 = t819;
    *(uint8_t*)0x7fff001fed24 = t820;
    *(uint8_t*)0x7fff001fed23 = t821;
    *(uint8_t*)0x7fff001fed22 = t822;
    *(uint8_t*)0x7fff001fed21 = t823;
    *(uint64_t*)0x7fff001fed20 = v8785;

    // 0x142900d7d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t824;
    *(uint8_t*)0x7fff001fedd6 = t825;
    *(uint8_t*)0x7fff001fedd5 = t826;
    *(uint8_t*)0x7fff001fedd4 = t827;
    *(uint8_t*)0x7fff001fedd3 = t828;
    *(uint8_t*)0x7fff001fedd2 = t829;
    *(uint8_t*)0x7fff001fedd1 = t830;
    *(uint64_t*)0x7fff001fedd0 = v8798;

    // 0x142900d89: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t831;
    *(uint8_t*)0x7fff001fed16 = t832;
    *(uint8_t*)0x7fff001fed15 = t833;
    *(uint8_t*)0x7fff001fed14 = t834;
    *(uint8_t*)0x7fff001fed13 = t835;
    *(uint8_t*)0x7fff001fed12 = t836;
    *(uint8_t*)0x7fff001fed11 = t837;
    *(uint64_t*)0x7fff001fed10 = v8811;

    // 0x142900d90: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001fed07 = t817;
    *(uint8_t*)0x7fff001fed06 = t818;
    *(uint8_t*)0x7fff001fed05 = t819;
    *(uint8_t*)0x7fff001fed04 = t820;
    *(uint8_t*)0x7fff001fed03 = t821;
    *(uint8_t*)0x7fff001fed02 = t822;
    *(uint8_t*)0x7fff001fed01 = t823;
    *(uint64_t*)0x7fff001fed00 = v8785;

    // 0x142900db0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf671f4481568f74e;

    // 0x142900db6: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v8863;

    // 0x142900dc0: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v8878;

    // 0x142900dc4: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8618;

    // 0x142900ea3: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v7760;

    // 0x142900f69: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9027;

    // 0x142900f73: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x3;

    // 0x142900f7b: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290109a: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v8744;

    // 0x1429010ab: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xd9;
    *(uint8_t*)0x7fff001fed3e = 0x9;
    *(uint8_t*)0x7fff001fed3d = 0x87;
    *(uint8_t*)0x7fff001fed3c = 0x2;
    *(uint8_t*)0x7fff001fed3b = 0x8d;
    *(uint8_t*)0x7fff001fed3a = 0xf4;
    *(uint8_t*)0x7fff001fed39 = 0x54;
    *(uint64_t*)0x7fff001fed38 = v9826;

    // 0x1429010fc: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9561;

    // 0x142901135: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x44;
    *(uint8_t*)0x7fff001fed46 = 0xe6;
    *(uint8_t*)0x7fff001fed45 = 0xda;
    *(uint8_t*)0x7fff001fed44 = 0xec;
    *(uint8_t*)0x7fff001fed43 = 0xa8;
    *(uint8_t*)0x7fff001fed42 = 0x3;
    *(uint8_t*)0x7fff001fed41 = 0x45;
    *(uint64_t*)0x7fff001fed40 = v9998;

    // 0x14290117d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v10075;

    // 0x142901235: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9673;

    // 0x1429012ac: cmp r10, rax
    *(bytes<0>*)<sym> = 0x69088363ab8a137d;

    // 0x1429012b9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10446;

    // 0x1429013d3: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x65;
    *(uint8_t*)0x7fff001fede6 = 0x53;
    *(uint8_t*)0x7fff001fede5 = 0x3d;
    *(uint8_t*)0x7fff001fede4 = 0x1f;
    *(uint64_t*)0x7fff001fede0 = v9713;

    // 0x1429013dd: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10785;

    // 0x142901429: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10875;

    // 0x142901437: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x97;
    *(uint8_t*)0x7fff001fed56 = 0xf0;
    *(uint8_t*)0x7fff001fed55 = 0x5c;
    *(uint8_t*)0x7fff001fed54 = 0xed;
    *(uint8_t*)0x7fff001fed53 = 0x36;
    *(uint8_t*)0x7fff001fed52 = 0x68;
    *(uint8_t*)0x7fff001fed51 = 0xa1;
    *(uint64_t*)0x7fff001fed50 = v10906;

    // 0x14290148e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x2d;
    *(uint8_t*)0x7fff001fedde = 0x60;
    *(uint8_t*)0x7fff001feddd = 0xe7;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x79;
    *(uint8_t*)0x7fff001fedda = 0xfd;
    *(uint8_t*)0x7fff001fedd9 = 0x16;
    *(uint64_t*)0x7fff001fedd8 = v11005;

    // 0x1429014b6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11060;

    // 0x142901535: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11223;

    // 0x14290154d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9c8f0b873d92e554;

    // 0x142901593: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3d397d91017decd3;

    // 0x1429015d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf870a3e79e06e405;

    // 0x142901616: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xea;
    *(uint8_t*)0x7fff001fed5e = 0x98;
    *(uint8_t*)0x7fff001fed5d = 0x2b;
    *(uint8_t*)0x7fff001fed5c = 0x4b;
    *(uint8_t*)0x7fff001fed5b = 0xad;
    *(uint8_t*)0x7fff001fed5a = 0xbf;
    *(uint8_t*)0x7fff001fed59 = 0x9d;
    *(uint64_t*)0x7fff001fed58 = v11494;

    // 0x142901649: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11441;

    // 0x142901657: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t838;
    *(uint8_t*)0x7fff001fed76 = t839;
    *(uint8_t*)0x7fff001fed75 = t840;
    *(uint8_t*)0x7fff001fed74 = t841;
    *(uint8_t*)0x7fff001fed73 = t842;
    *(uint8_t*)0x7fff001fed72 = t843;
    *(uint8_t*)0x7fff001fed71 = t844;
    *(uint64_t*)0x7fff001fed70 = v11603;

    // 0x1429016a6: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11685;

    // 0x1429016dc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11799;

    // 0x1429016fe: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11855;

    // 0x142901702: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11797;

    // 0x14290170d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t845;
    *(uint8_t*)0x7fff001fee0e = t846;
    *(uint8_t*)0x7fff001fee0d = t847;
    *(uint8_t*)0x7fff001fee0c = t848;
    *(uint8_t*)0x7fff001fee0b = t849;
    *(uint8_t*)0x7fff001fee0a = t850;
    *(uint8_t*)0x7fff001fee09 = t851;
    *(uint64_t*)0x7fff001fee08 = v11888;

    // 0x14290171b: or ecx, edx
    *(bytes<0>*)<sym> = t852;

    // 0x14290171d: lea r11d, [rdi + rdx]
    *(bytes<0>*)<sym> = t852;

    // 0x142901736: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11953;

    // 0x142901741: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11975;

    // 0x142901745: mov ebx, edx
    *(bytes<0>*)<sym> = t852;

    // 0x14290174c: and ebx, eax
    *(bytes<0>*)<sym> = t853;

    // 0x142901753: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x142901756: and r8d, eax
    *(bytes<0>*)<sym> = t854;

    // 0x142901759: mov dword ptr [rbp - 0x8c], r8d
    *(uint8_t*)0x7fff001feda7 = t855;
    *(uint8_t*)0x7fff001feda6 = t856;
    *(uint8_t*)0x7fff001feda5 = t857;
    *(uint8_t*)0x7fff001feda4 = t858;
    *(uint32_t*)0x7fff001feda4 = v12023;

    // 0x14290176e: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x142901778: mov r15d, r10d
    *(bytes<0>*)<sym> = t859;

    // 0x14290177b: and r15d, eax
    *(bytes<0>*)<sym> = t860;

    // 0x142901780: or edi, r10d
    *(bytes<0>*)<sym> = t859;

    // 0x142901783: lea r9d, [rsi + r10]
    *(bytes<0>*)<sym> = t859;

    // 0x14290178e: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142901797: cmp r11d, r8d
    *(bytes<0>*)<sym> = t861;

    // 0x1429017a9: lea r8d, [rbx + rdx]
    *(bytes<0>*)<sym> = t862;

    // 0x1429017b2: sub ecx, r13d
    *(bytes<0>*)<sym> = t863;

    // 0x1429017c2: and ebx, r12d
    *(bytes<0>*)<sym> = t864;

    // 0x1429017d0: and edx, r12d
    *(bytes<0>*)<sym> = t865;

    // 0x1429017d3: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429017dc: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429017ef: cmp ebx, edx
    *(bytes<0>*)<sym> = t866;

    // 0x1429017f4: add edi, r13d
    *(bytes<0>*)<sym> = t867;

    // 0x1429017f7: neg edi
    *(bytes<0>*)<sym> = t868;

    // 0x1429017f9: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t869;

    // 0x14290180a: movzx edx, al
    *(bytes<0>*)<sym> = t870;
    *(bytes<0>*)<sym> = t871;

    // 0x14290183b: cmp dword ptr [rbp - 0x50], eax
    *(bytes<0>*)<sym> = t861;

    // 0x142901857: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12402;

    // 0x14290185b: add ecx, esi
    *(bytes<0>*)<sym> = t872;

    // 0x14290186b: and edx, eax
    *(bytes<0>*)<sym> = t873;

    // 0x14290186d: add r9d, esi
    *(bytes<0>*)<sym> = t874;

    // 0x142901870: and r9d, eax
    *(bytes<0>*)<sym> = t875;

    // 0x142901873: cmp dword ptr [rbp - 4], r9d
    *(bytes<0>*)<sym> = t876;

    // 0x142901892: mov qword ptr [rdi + r11], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12481;

    // 0x142901896: add r10d, esi
    *(bytes<0>*)<sym> = t877;

    // 0x142901899: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t878;

    // 0x1429018ad: cmp edx, r9d
    *(bytes<0>*)<sym> = t879;

    // 0x1429018c9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t880;
    *(uint8_t*)0x7fff001fedbe = t881;
    *(uint8_t*)0x7fff001fedbd = t882;
    *(uint8_t*)0x7fff001fedbc = t883;
    *(uint8_t*)0x7fff001fedbb = t884;
    *(uint8_t*)0x7fff001fedba = t885;
    *(uint8_t*)0x7fff001fedb9 = t886;
    *(uint64_t*)0x7fff001fedb8 = v12546;

    // 0x1429018d4: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t880;
    *(uint8_t*)0x7fff001fee46 = t881;
    *(uint8_t*)0x7fff001fee45 = t882;
    *(uint8_t*)0x7fff001fee44 = t883;
    *(uint8_t*)0x7fff001fee43 = t884;
    *(uint8_t*)0x7fff001fee42 = t885;
    *(uint8_t*)0x7fff001fee41 = t886;
    *(uint64_t*)0x7fff001fee40 = v12546;

    // 0x1429018db: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12572;

    // 0x1429018e3: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t887;
    *(uint8_t*)0x7fff001fee76 = t888;
    *(uint8_t*)0x7fff001fee75 = t889;
    *(uint8_t*)0x7fff001fee74 = t890;
    *(uint8_t*)0x7fff001fee73 = t891;
    *(uint8_t*)0x7fff001fee72 = t892;
    *(uint8_t*)0x7fff001fee71 = t893;
    *(uint64_t*)0x7fff001fee70 = v12585;

    // 0x1429018eb: mov qword ptr [rdi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v12598;

    // 0x142901905: movzx eax, sil
    *(bytes<0>*)<sym> = t894;
    *(bytes<0>*)<sym> = t895;

    // 0x142901936: mov qword ptr [rdi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t896;
    *(uint8_t*)0x7fff001fef2e = t897;
    *(uint8_t*)0x7fff001fef2d = t898;
    *(uint8_t*)0x7fff001fef2c = t899;
    *(uint8_t*)0x7fff001fef2b = t900;
    *(uint8_t*)0x7fff001fef2a = t901;
    *(uint8_t*)0x7fff001fef29 = t902;
    *(uint64_t*)0x7fff001fef28 = v12709;

    // 0x142901962: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12738;

    // 0x1429019af: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12794;

    // 0x142901a26: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t903;
    *(uint8_t*)0x7fff001fedae = t904;
    *(uint8_t*)0x7fff001fedad = t905;
    *(uint8_t*)0x7fff001fedac = t906;
    *(uint8_t*)0x7fff001fedab = t907;
    *(uint8_t*)0x7fff001fedaa = t908;
    *(uint8_t*)0x7fff001feda9 = t909;
    *(uint64_t*)0x7fff001feda8 = v12919;

    // 0x142901af7: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t910;
    *(uint8_t*)0x7fff001fef3e = t911;
    *(uint8_t*)0x7fff001fef3d = t912;
    *(uint8_t*)0x7fff001fef3c = t913;
    *(uint8_t*)0x7fff001fef3b = t914;
    *(uint8_t*)0x7fff001fef3a = t915;
    *(uint8_t*)0x7fff001fef39 = t916;
    *(uint64_t*)0x7fff001fef38 = v13144;

    // 0x142901b1b: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v13188;

    // 0x142901b35: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t917;
    *(uint8_t*)0x7fff001fef66 = t918;
    *(uint8_t*)0x7fff001fef65 = t919;
    *(uint8_t*)0x7fff001fef64 = t920;
    *(uint8_t*)0x7fff001fef63 = t921;
    *(uint8_t*)0x7fff001fef62 = t922;
    *(uint8_t*)0x7fff001fef61 = t923;
    *(uint64_t*)0x7fff001fef60 = v13221;

    // 0x142901b53: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13256;

    // 0x142901baa: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t924;
    *(uint8_t*)0x7fff001fefde = t925;
    *(uint8_t*)0x7fff001fefdd = t926;
    *(uint8_t*)0x7fff001fefdc = t927;
    *(uint8_t*)0x7fff001fefdb = t928;
    *(uint8_t*)0x7fff001fefda = t929;
    *(uint8_t*)0x7fff001fefd9 = t930;
    *(uint64_t*)0x7fff001fefd8 = v13371;

    // 0x142901bc6: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t931;
    *(uint8_t*)0x7fff001fefe6 = t932;
    *(uint8_t*)0x7fff001fefe5 = t933;
    *(uint8_t*)0x7fff001fefe4 = t934;
    *(uint8_t*)0x7fff001fefe3 = t935;
    *(uint8_t*)0x7fff001fefe2 = t936;
    *(uint8_t*)0x7fff001fefe1 = t937;
    *(uint64_t*)0x7fff001fefe0 = v13400;

    // 0x140450411: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x140450416;

    // 0x14045041e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x4;
    *(uint64_t*)0x7fff001feff8 = 0x140450422;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t938;
    *(uint8_t*)0x7fff001feff6 = t939;
    *(uint8_t*)0x7fff001feff5 = t940;
    *(uint8_t*)0x7fff001feff4 = t941;
    *(uint8_t*)0x7fff001feff3 = t942;
    *(uint8_t*)0x7fff001feff2 = t943;
    *(uint8_t*)0x7fff001feff1 = t944;
    *(uint64_t*)0x7fff001feff0 = v13605;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t945;
    *(uint8_t*)0x7fff001fefee = t946;
    *(uint8_t*)0x7fff001fefed = t947;
    *(uint8_t*)0x7fff001fefec = t948;
    *(uint8_t*)0x7fff001fefeb = t949;
    *(uint8_t*)0x7fff001fefea = t950;
    *(uint8_t*)0x7fff001fefe9 = t951;
    *(uint64_t*)0x7fff001fefe8 = v13613;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t952;
    *(uint8_t*)0x7fff001fefe6 = t953;
    *(uint8_t*)0x7fff001fefe5 = t954;
    *(uint8_t*)0x7fff001fefe4 = t955;
    *(uint8_t*)0x7fff001fefe3 = t956;
    *(uint8_t*)0x7fff001fefe2 = t957;
    *(uint8_t*)0x7fff001fefe1 = t958;
    *(uint64_t*)0x7fff001fefe0 = v13645;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t959;
    *(uint8_t*)0x7fff001fefde = t960;
    *(uint8_t*)0x7fff001fefdd = t961;
    *(uint8_t*)0x7fff001fefdc = t962;
    *(uint8_t*)0x7fff001fefdb = t963;
    *(uint8_t*)0x7fff001fefda = t964;
    *(uint8_t*)0x7fff001fefd9 = t965;
    *(uint64_t*)0x7fff001fefd8 = v13643;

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
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;
```
