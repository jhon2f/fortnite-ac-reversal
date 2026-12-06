# Devirtualized pseudocode — chain driver_1404071d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404071d7` |
| seed | `0xa43ef3733ced6717` |
| insns_emulated | `4000` |
| expected_insns | `2065` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2546a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1951 |
| raw mem_writes | 5565 |
| stmts after lifting | 3924 |
| constant-only writes before fold | 2010 |
| constant-only writes after fold  | 2010 |
| byte-stores coalesced | 186 |
| stmts killed by DCE | 1364 |
| CSE duplicate RHS avoided | 96 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.62 |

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
   t52 = concat(0x70cc03, (0x6d ^ extract<7:0>(v4040)))
   t53 = zext<?>(v4056)
   t54 = concat(extract<63:8>(v4057), (extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)))
   t55 = concat(extract<63:8>(v4057), ((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0x6d ^ extract<7:0>(v4040))))
   t56 = concat(extract<63:8>(v4057), (((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0x6d ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)))
   t57 = concat(extract<63:8>(v4057), ((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0x6d ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1))
   t58 = concat(extract<63:8>(v4057), (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0x6d ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0)))
   t59 = concat(extract<63:8>(v4040), (extract<7:0>(v4040) ^ (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0x6d ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0))))
   t60 = concat(extract<63:8>(v4040), ((extract<7:0>(v4040) ^ (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0x6d ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0))) & (0x6d ^ extract<7:0>(v4040))))
   t61 = concat(extract<63:8>(v4040), (((extract<7:0>(v4040) ^ (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0x6d ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0))) & (0x6d ^ extract<7:0>(v4040))) ^ (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0x6d ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0))))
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
   t72 = (v4287 * v4154)
   t73 = (v4289 - v4326)
   t74 = (v4326 + v4270)
   t75 = (v4299 - v4338)
   t76 = (v4350 + v4346)
   t77 = (v4358 - v4366)
   t78 = (v4378 + v4370)
   t79 = (v4338 + v3326)
   t80 = (v4388 + v4366)
   t81 = (v4459 * v4154)
   t82 = (v4461 - v4498)
   t83 = (v4498 + v4440)
   t84 = (v4471 - v4521)
   t85 = (v4533 + v4529)
   t86 = (v4541 - v4549)
   t87 = (v4561 + v4553)
   t88 = (v4521 + v3200)
   t89 = (v4571 + v4549)
   t90 = (v4689 ^ v4687)
   t91 = (v4691 * v4687)
   t92 = (v4702 >> 0x3c)
   t93 = (v4711 >> 0x20)
   t94 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t95 = (v4720 ^ v4698)
   t96 = (v4736 ^ v4734)
   t97 = (v4738 * v4734)
   t98 = (v4749 >> 0x3c)
   t99 = (v4758 >> 0x20)
  t100 = (v4760 >> (zext<64>(extract<7:0>(v4751)) & 0x3f))
  t101 = (v4727 * v4687)
  t102 = (v4767 ^ v4745)
  t103 = (v4778 * v4734)
  t104 = (v4774 ^ v4785)
  t105 = (v4798 ^ v4796)
  t106 = (v4800 * v4796)
  t107 = (v4811 >> 0x3c)
  t108 = (v4820 >> 0x20)
  t109 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
  t110 = (v4836 + v4789)
  t111 = (v4829 ^ v4807)
  t112 = (v4846 * v4796)
  t113 = (v4853 ^ v4785)
  t114 = (v4864 ^ v4857)
  t115 = (v4875 ^ v4873)
  t116 = (v4888 * v4873)
  t117 = (v4899 >> 0x3c)
  t118 = (v4908 >> 0x20)
  t119 = (v4910 >> (zext<64>(extract<7:0>(v4901)) & 0x3f))
  t120 = (v4917 ^ v4895)
  t121 = (v4924 * v4873)
  t122 = (v4931 ^ v4785)
  t123 = (v4942 ^ v4935)
  t124 = (v4944 | v4866)
  t125 = concat(0x0, ((v4963 == 1) ? 0x1 : 0x0))
  t126 = (v4969 ^ v4967)
  t127 = (v4971 * v4967)
  t128 = (v4982 >> 0x3c)
  t129 = (v4991 >> 0x20)
  t130 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
  t131 = (v5000 ^ v4978)
  t132 = (v5007 * v4967)
  t133 = (v5014 ^ v4785)
  t134 = concat(0x0, ((v5033 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v5039)
  t136 = (v4838 * v5040)
  t137 = (v5062 - v5058)
  t138 = (v5064 * v4154)
  t139 = (v5072 + v5058)
  t140 = (v5397 - v5076)
  t141 = (v5518 - v5076)
  t142 = (v5520 - v5407)
  t143 = (v5578 + v5528)
  t144 = (v5634 + v5076)
  t145 = (v5644 - v5636)
  t146 = (v5606 - v5076)
  t147 = (v5671 - v5407)
  t148 = (v5743 + v5695)
  t149 = (v6106 - v5076)
  t150 = (v6108 - v5407)
  t151 = (v6148 + v6140)
  t152 = (v5636 + v3255)
  t153 = (v6237 >> 0xc)
  t154 = (v6246 - v6239)
  t155 = (v6258 | v4154)
  t156 = (v6265 | v5040)
  t157 = (v6298 >> 0x3e)
  t158 = (v6307 * v6248)
  t159 = (v6300 - v6239)
  t160 = (v6239 + v6320)
  t161 = (v6324 - v6320)
  t162 = (v6248 - v6320)
  t163 = concat(extract<63:8>(v6360), 0x6c)
  t164 = concat(extract<63:8>(v6360), 0x6d)
  t165 = (v6421 - v6423)
  t166 = zext<?>(v6435)
  t167 = zext<?>(v6443)
  t168 = (v6425 * v6451)
  t169 = (v6480 + v6423)
  t170 = zext<?>(v6505)
  t171 = zext<?>(v6510)
  t172 = zext<?>(v6518)
  t173 = zext<?>(v6523)
  t174 = zext<?>(v6592)
  t175 = zext<?>(v6597)
  t176 = zext<?>(v6605)
  t177 = zext<?>(v6608)
  t178 = zext<?>(v6623)
  t179 = zext<?>(v6638)
  t180 = (v6646 >> 0x1e)
  t181 = zext<?>(v6655)
  t182 = zext<?>(v6658)
  t183 = (v6673 >> 0x1e)
  t184 = zext<?>(v6682)
  t185 = zext<?>(v6685)
  t186 = zext<?>(v6693)
  t187 = zext<?>(v6696)
  t188 = zext<?>(v6704)
  t189 = zext<?>(v6709)
  t190 = concat(0x0, (((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0))
  t191 = concat(0x0, (((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0))
  t192 = (v6508 >> 0x3c)
  t193 = (v6759 >> 0x3c)
  t194 = zext<?>(v6768)
  t195 = concat(extract<63:8>(v6761), (extract<7:0>(v6761) | extract<7:0>(v6752)))
  t196 = concat(extract<63:8>(v6769), (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752))))
  t197 = zext<?>(v6786)
  t198 = zext<?>(v6795)
  t199 = zext<?>(v6802)
  t200 = (v6796 << 0x1e)
  t201 = (v6810 | v6639)
  t202 = zext<?>(v6824)
  t203 = zext<?>(v6827)
  t204 = concat(extract<63:8>(v6686), (((~(v6837) & ~(v6841)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6845)
  t206 = concat(extract<63:8>(v6846), ((v6859 == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, ((((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0) & ((v6859 == 1) ? 0x1 : 0x0)))
  t208 = concat(0x0, (((((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0) & ((v6859 == 1) ? 0x1 : 0x0)) | (((~(v6837) & ~(v6841)) == 1) ? 0x1 : 0x0)))
  t209 = concat(0x0, ((((((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0) & ((v6859 == 1) ? 0x1 : 0x0)) | (((~(v6837) & ~(v6841)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752)))))
  t210 = concat(extract<63:8>(v6828), (((~(v6887) & ~(v6891)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6895)
  t212 = zext<?>(v6904)
  t213 = concat(extract<63:8>(v6803), ((v6918 == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0)))
  t215 = concat(extract<63:8>(v6828), ((((~(v6887) & ~(v6891)) == 1) ? 0x1 : 0x0) | ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0))))
  t216 = concat(0x0, (((((((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0) & ((v6859 == 1) ? 0x1 : 0x0)) | (((~(v6837) & ~(v6841)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752)))) - ((((~(v6887) & ~(v6891)) == 1) ? 0x1 : 0x0) | ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0)))))
  t217 = zext<?>(v6945)
  t218 = (v6946 << 0x3c)
  t219 = (v6817 & v6955)
  t220 = (v6957 | v6948)
  t221 = (v6971 - v6964)
  t222 = (v6981 * v6973)
  t223 = concat(0x0, (((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v7023)
  t225 = (v7024 << 0x1e)
  t226 = (v7034 | v6639)
  t227 = zext<?>(v7050)
  t228 = zext<?>(v7058)
  t229 = zext<?>(v7067)
  t230 = concat(extract<63:8>(v6803), (((~(v7077) & ~(v7081)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v7102)
  t232 = concat(0xbb19a512581caa, ((v7116 == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, ((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) & ((v7116 == 1) ? 0x1 : 0x0)))
  t234 = concat(0x0, (((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) & ((v7116 == 1) ? 0x1 : 0x0)) | (((~(v7077) & ~(v7081)) == 1) ? 0x1 : 0x0)))
  t235 = concat(0x0, ((((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) & ((v7116 == 1) ? 0x1 : 0x0)) | (((~(v7077) & ~(v7081)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752)))))
  t236 = (0xfffffffffffc4116 + (v7150 + v7152))
  t237 = concat(extract<63:8>(v6803), (((~(v7144) & ~(v7148)) == 1) ? 0x1 : 0x0))
  t238 = concat(extract<63:8>(v6803), ((((~(v7144) & ~(v7148)) == 1) ? 0x1 : 0x0) | ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0))))
  t239 = (v7041 & v7228)
  t240 = concat(0x0, (((((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) & ((v7116 == 1) ? 0x1 : 0x0)) | (((~(v7077) & ~(v7081)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752)))) - ((((~(v7144) & ~(v7148)) == 1) ? 0x1 : 0x0) | ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0)))))
  t241 = zext<?>(v7246)
  t242 = (v7247 << 0x3c)
  t243 = (v7230 | v7249)
  t244 = (v7256 - v6964)
  t245 = (v6983 + v6964)
  t246 = (v7263 - v6983)
  t247 = (v7281 - v6983)
  t248 = (v7336 * v5040)
  t249 = (v7342 + v7338)
  t250 = (v7344 * v4154)
  t251 = (v7361 * v7363)
  t252 = (v7338 - v7346)
  t253 = (v7150 + v7392)
  t254 = (v7423 * v7419)
  t255 = (v7425 + v7365)
  t256 = (v7437 * v7419)
  t257 = (v7463 * v7363)
  t258 = (v7465 + v7439)
  t259 = (v7392 - v7406)
  t260 = (v7342 + v7490)
  t261 = (v7521 * v7461)
  t262 = (v7523 + v7439)
  t263 = (v7674 + v7657)
  t264 = (v7736 + v7728)
  t265 = (v7780 - v7782)
  t266 = (v7792 + v7782)
  t267 = (v7815 - v7782)
  t268 = (v7825 + v7782)
  t269 = (v7848 - v7850)
  t270 = (v7852 * v6451)
  t271 = (v7860 + v7850)
  t272 = (v8027 * v5040)
  t273 = (v8041 + v8033)
  t274 = (v8063 + v8055)
  t275 = (v8087 + v8077)
  t276 = (v8029 + v3326)
  t277 = (v8101 + v7346)
  t278 = (v8109 + v7402)
  t279 = (v8157 + v8149)
  t280 = (v8159 + v7154)
  t281 = (v11827 - v11829)
  t282 = zext<?>(v11913)
  t283 = zext<?>(v11921)
  t284 = zext<?>(v11994)
  t285 = zext<?>(v11999)
  t286 = zext<?>(v12023)
  t287 = (v12070 >> 0x1e)
  t288 = zext<?>(v12079)
  t289 = zext<?>(v12082)
  t290 = zext<?>(v12092)
  t291 = zext<?>(v12100)
  t292 = concat(0x0, (((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0))
  t293 = (v11911 >> 0x3c)
  t294 = zext<?>(v12163)
  t295 = concat(0x0, extract<7:0>(v12147))
  t296 = concat(extract<63:8>(v12164), 0x0)
  t297 = zext<?>(v12181)
  t298 = zext<?>(v12196)
  t299 = (v12190 << 0x1e)
  t300 = zext<?>(v12220)
  t301 = concat(extract<63:8>(v12083), 0x0)
  t302 = concat(extract<63:8>(v12221), (((~(v12279) & ~(v12283)) == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v12287)
  t304 = zext<?>(v12296)
  t305 = concat(extract<63:8>(v12197), ((v12310 == 1) ? 0x1 : 0x0))
  t306 = concat(0x0, ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0)))
  t307 = concat(extract<63:8>(v12221), ((((~(v12279) & ~(v12283)) == 1) ? 0x1 : 0x0) | ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0))))
  t308 = concat(0x0, -(((((~(v12279) & ~(v12283)) == 1) ? 0x1 : 0x0) | ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0)))))
  t309 = zext<?>(v12337)
  t310 = (v12338 << 0x3c)
  t311 = (v12211 & v12347)
  t312 = (v12349 | v12340)
  t313 = (v12363 - v12356)
  t314 = concat(0x0, (((~(v12390) & ~(v12394)) == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v12415)
  t316 = (v12416 << 0x1e)
  t317 = zext<?>(v12442)
  t318 = zext<?>(v12450)
  t319 = zext<?>(v12459)
  t320 = concat(extract<63:8>(v12197), (((~(v12469) & ~(v12473)) == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v12494)
  t322 = concat(0xbb19a512581caa, ((v12508 == 1) ? 0x1 : 0x0))
  t323 = concat(0x0, ((((~(v12390) & ~(v12394)) == 1) ? 0x1 : 0x0) & ((v12508 == 1) ? 0x1 : 0x0)))
  t324 = concat(0x0, (((((~(v12390) & ~(v12394)) == 1) ? 0x1 : 0x0) & ((v12508 == 1) ? 0x1 : 0x0)) | (((~(v12469) & ~(v12473)) == 1) ? 0x1 : 0x0)))
  t325 = (0xfffffffffffc4116 + (v12542 + v12544))
  t326 = concat(extract<63:8>(v12197), (((~(v12536) & ~(v12540)) == 1) ? 0x1 : 0x0))
  t327 = concat(extract<63:8>(v12197), ((((~(v12536) & ~(v12540)) == 1) ? 0x1 : 0x0) | ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0))))
  t328 = (v12433 & v12620)
  t329 = concat(0x0, ((((((~(v12390) & ~(v12394)) == 1) ? 0x1 : 0x0) & ((v12508 == 1) ? 0x1 : 0x0)) | (((~(v12469) & ~(v12473)) == 1) ? 0x1 : 0x0)) - ((((~(v12536) & ~(v12540)) == 1) ? 0x1 : 0x0) | ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0)))))
  t330 = zext<?>(v12638)
  t331 = (v12639 << 0x3c)
  t332 = (v12622 | v12641)
  t333 = (v12648 - v12356)
  t334 = (v12753 * v12755)
  t335 = (v12855 * v12755)
  t336 = (v12913 * v12853)
  t337 = (v13066 + v13049)
  t338 = (v13128 + v13120)
  t339 = -(v13305)
  t340 = (v13323 + v13315)
  t341 = (v13357 + v13349)
  t342 = (v13390 + v13305)
  t343 = (v13392 + v11494)
  t344 = (v13551 + v12546)
  t345 = (v13733 * v13731)
  t346 = (v13739 >> 0x20)
  t347 = (v13748 >> 0x3c)
  t348 = (v13741 >> (zext<64>(extract<7:0>(v13750)) & 0x3f))
  t349 = (v13757 ^ v13735)
  t350 = (v13766 * v13731)
  t351 = (v13773 ^ v13727)
  t352 = (v13798 * v13777)
  t353 = -(v13800)
  t354 = (v13816 * v13777)
  t355 = (v13822 ^ v13727)
  t356 = (v13824 ^ v13818)
  t357 = (v13838 * v13777)
  t358 = (v13844 - v13840)
  t359 = extract<63:56>(v2048)
  t360 = extract<55:48>(v2048)
  t361 = extract<47:40>(v2048)
  t362 = extract<39:32>(v2048)
  t363 = extract<31:24>(v2048)
  t364 = extract<23:16>(v2048)
  t365 = extract<15:8>(v2048)
  t366 = extract<63:56>(v2050)
  t367 = extract<55:48>(v2050)
  t368 = extract<47:40>(v2050)
  t369 = extract<39:32>(v2050)
  t370 = extract<31:24>(v2050)
  t371 = extract<23:16>(v2050)
  t372 = extract<15:8>(v2050)
  t373 = extract<63:56>(v2054)
  t374 = extract<55:48>(v2054)
  t375 = extract<47:40>(v2054)
  t376 = extract<39:32>(v2054)
  t377 = extract<31:24>(v2054)
  t378 = extract<23:16>(v2054)
  t379 = extract<15:8>(v2054)
  t380 = extract<63:56>(v2058)
  t381 = extract<55:48>(v2058)
  t382 = extract<47:40>(v2058)
  t383 = extract<39:32>(v2058)
  t384 = extract<31:24>(v2058)
  t385 = extract<23:16>(v2058)
  t386 = extract<15:8>(v2058)
  t387 = extract<63:56>(v2056)
  t388 = extract<55:48>(v2056)
  t389 = extract<47:40>(v2056)
  t390 = extract<39:32>(v2056)
  t391 = extract<31:24>(v2056)
  t392 = extract<23:16>(v2056)
  t393 = extract<15:8>(v2056)
  t394 = extract<63:56>(v2051)
  t395 = extract<55:48>(v2051)
  t396 = extract<47:40>(v2051)
  t397 = extract<39:32>(v2051)
  t398 = extract<31:24>(v2051)
  t399 = extract<23:16>(v2051)
  t400 = extract<15:8>(v2051)
  t401 = extract<63:56>(v2053)
  t402 = extract<55:48>(v2053)
  t403 = extract<47:40>(v2053)
  t404 = extract<39:32>(v2053)
  t405 = extract<31:24>(v2053)
  t406 = extract<23:16>(v2053)
  t407 = extract<15:8>(v2053)
  t408 = extract<63:56>(v2055)
  t409 = extract<55:48>(v2055)
  t410 = extract<47:40>(v2055)
  t411 = extract<39:32>(v2055)
  t412 = extract<31:24>(v2055)
  t413 = extract<23:16>(v2055)
  t414 = extract<15:8>(v2055)
  t415 = extract<63:56>(v2057)
  t416 = extract<55:48>(v2057)
  t417 = extract<47:40>(v2057)
  t418 = extract<39:32>(v2057)
  t419 = extract<31:24>(v2057)
  t420 = extract<23:16>(v2057)
  t421 = extract<15:8>(v2057)
  t422 = extract<63:56>(v2403)
  t423 = extract<55:48>(v2403)
  t424 = extract<47:40>(v2403)
  t425 = extract<39:32>(v2403)
  t426 = extract<31:24>(v2403)
  t427 = extract<23:16>(v2403)
  t428 = extract<15:8>(v2403)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2049)
  t437 = extract<55:48>(v2049)
  t438 = extract<47:40>(v2049)
  t439 = extract<39:32>(v2049)
  t440 = extract<31:24>(v2049)
  t441 = extract<23:16>(v2049)
  t442 = extract<15:8>(v2049)
  t443 = extract<63:56>(v3274)
  t444 = extract<55:48>(v3274)
  t445 = extract<47:40>(v3274)
  t446 = extract<39:32>(v3274)
  t447 = extract<31:24>(v3274)
  t448 = extract<23:16>(v3274)
  t449 = extract<15:8>(v3274)
  t450 = extract<63:56>(v3287)
  t451 = extract<55:48>(v3287)
  t452 = extract<47:40>(v3287)
  t453 = extract<39:32>(v3287)
  t454 = extract<31:24>(v3287)
  t455 = extract<23:16>(v3287)
  t456 = extract<15:8>(v3287)
  t457 = extract<63:56>(v3313)
  t458 = extract<55:48>(v3313)
  t459 = extract<47:40>(v3313)
  t460 = extract<39:32>(v3313)
  t461 = extract<31:24>(v3313)
  t462 = extract<23:16>(v3313)
  t463 = extract<15:8>(v3313)
  t464 = extract<63:56>(v3328)
  t465 = extract<55:48>(v3328)
  t466 = extract<47:40>(v3328)
  t467 = extract<39:32>(v3328)
  t468 = extract<31:24>(v3328)
  t469 = extract<23:16>(v3328)
  t470 = extract<15:8>(v3328)
  t471 = extract<63:56>(v3341)
  t472 = extract<55:48>(v3341)
  t473 = extract<47:40>(v3341)
  t474 = extract<39:32>(v3341)
  t475 = extract<31:24>(v3341)
  t476 = extract<23:16>(v3341)
  t477 = extract<15:8>(v3341)
  t478 = extract<63:56>(v3354)
  t479 = extract<55:48>(v3354)
  t480 = extract<47:40>(v3354)
  t481 = extract<39:32>(v3354)
  t482 = extract<31:24>(v3354)
  t483 = extract<23:16>(v3354)
  t484 = extract<15:8>(v3354)
  t485 = extract<63:56>(v3367)
  t486 = extract<55:48>(v3367)
  t487 = extract<47:40>(v3367)
  t488 = extract<39:32>(v3367)
  t489 = extract<31:24>(v3367)
  t490 = extract<23:16>(v3367)
  t491 = extract<15:8>(v3367)
  t492 = extract<63:56>(v3380)
  t493 = extract<55:48>(v3380)
  t494 = extract<47:40>(v3380)
  t495 = extract<39:32>(v3380)
  t496 = extract<31:24>(v3380)
  t497 = extract<23:16>(v3380)
  t498 = extract<15:8>(v3380)
  t499 = extract<63:56>(v3393)
  t500 = extract<55:48>(v3393)
  t501 = extract<47:40>(v3393)
  t502 = extract<39:32>(v3393)
  t503 = extract<31:24>(v3393)
  t504 = extract<23:16>(v3393)
  t505 = extract<15:8>(v3393)
  t506 = extract<31:0>(v3930)
  t507 = (v3939 & 0x3fffffff)
  t508 = extract<31:0>(v3609)
  t509 = (v3950 & 0x3fffffff)
  t510 = extract<31:0>((0x3 + v3609))
  t511 = extract<63:56>(v3609)
  t512 = extract<55:48>(v3609)
  t513 = extract<47:40>(v3609)
  t514 = extract<39:32>(v3609)
  t515 = extract<31:24>(v3609)
  t516 = extract<23:16>(v3609)
  t517 = extract<15:8>(v3609)
  t518 = (v3961 & 0x3fffffff)
  t519 = (v3975 - v3953)
  t520 = (extract<31:0>(v3930) + zext<?>(v3985))
  t521 = (v3991 & 0x3fffffff)
  t522 = (v4000 - v3942)
  t523 = extract<31:0>(v4040)
  t524 = (((extract<7:0>(v4040) ^ (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0x6d ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0))) & (0x6d ^ extract<7:0>(v4040))) ^ (((((extract<7:0>(v4040) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) & (0x6d ^ extract<7:0>(v4040))) ^ (((extract<7:0>(v3921) + zext<?>(v4010)) & 0x8) >> 0x3)) ^ 0x1) & ((v3915 == 0) ? 0x1 : 0x0)))
  t525 = zext<?>(v4144)
  t526 = extract<63:56>(v4419)
  t527 = extract<55:48>(v4419)
  t528 = extract<47:40>(v4419)
  t529 = extract<39:32>(v4419)
  t530 = extract<31:24>(v4419)
  t531 = extract<23:16>(v4419)
  t532 = extract<15:8>(v4419)
  t533 = extract<63:56>(v4154)
  t534 = extract<55:48>(v4154)
  t535 = extract<47:40>(v4154)
  t536 = extract<39:32>(v4154)
  t537 = extract<31:24>(v4145)
  t538 = extract<23:16>(v4145)
  t539 = extract<15:8>(v4145)
  t540 = extract<63:56>(v4591)
  t541 = extract<55:48>(v4591)
  t542 = extract<47:40>(v4591)
  t543 = extract<39:32>(v4591)
  t544 = extract<31:24>(v4591)
  t545 = extract<23:16>(v4591)
  t546 = extract<15:8>(v4591)
  t547 = extract<63:56>(v4266)
  t548 = extract<55:48>(v4266)
  t549 = extract<47:40>(v4266)
  t550 = extract<39:32>(v4266)
  t551 = extract<31:24>(v4266)
  t552 = extract<23:16>(v4266)
  t553 = extract<15:8>(v4266)
  t554 = (v5018 - v5025)
  t555 = (extract<31:0>(v5037) & extract<31:0>(v4965))
  t556 = extract<63:56>(v5040)
  t557 = extract<55:48>(v5040)
  t558 = extract<47:40>(v5040)
  t559 = extract<39:32>(v5040)
  t560 = extract<31:24>(v5039)
  t561 = extract<23:16>(v5039)
  t562 = extract<15:8>(v5039)
  t563 = extract<63:56>(v6197)
  t564 = extract<55:48>(v6197)
  t565 = extract<47:40>(v6197)
  t566 = extract<39:32>(v6197)
  t567 = extract<31:24>(v6197)
  t568 = extract<23:16>(v6197)
  t569 = extract<15:8>(v6197)
  t570 = extract<63:56>(v6279)
  t571 = extract<55:48>(v6279)
  t572 = extract<47:40>(v6279)
  t573 = extract<39:32>(v6279)
  t574 = extract<31:24>(v6279)
  t575 = extract<23:16>(v6279)
  t576 = extract<15:8>(v6279)
  t577 = extract<63:56>(v6393)
  t578 = extract<55:48>(v6393)
  t579 = extract<47:40>(v6393)
  t580 = extract<39:32>(v6393)
  t581 = extract<31:24>(v6393)
  t582 = extract<23:16>(v6393)
  t583 = extract<15:8>(v6393)
  t584 = (extract<31:0>(v6279) & 0x6d)
  t585 = (v6435 & 0x1)
  t586 = extract<63:56>(v6451)
  t587 = extract<55:48>(v6451)
  t588 = extract<47:40>(v6451)
  t589 = extract<39:32>(v6451)
  t590 = extract<31:24>(v6443)
  t591 = extract<23:16>(v6443)
  t592 = extract<15:8>(v6443)
  t593 = extract<63:56>(v6484)
  t594 = extract<55:48>(v6484)
  t595 = extract<47:40>(v6484)
  t596 = extract<39:32>(v6484)
  t597 = extract<31:24>(v6484)
  t598 = extract<23:16>(v6484)
  t599 = extract<15:8>(v6484)
  t600 = extract<31:0>(v6503)
  t601 = (v6505 | extract<31:0>(v6508))
  t602 = extract<31:0>((v6235 + v6508))
  t603 = (v6518 - v6510)
  t604 = extract<31:0>(v6508)
  t605 = (v6592 & 0x3fffffff)
  t606 = (v6605 & 0x3fffffff)
  t607 = extract<31:24>(v6608)
  t608 = extract<23:16>(v6608)
  t609 = extract<15:8>(v6608)
  t610 = (v6518 & 0x3fffffff)
  t611 = extract<31:24>(v6623)
  t612 = extract<23:16>(v6623)
  t613 = extract<15:8>(v6623)
  t614 = extract<7:0>(v6623)
  t615 = (v6523 & 0x3fffffff)
  t616 = extract<31:0>(v6648)
  t617 = (v6655 & 0x3fffffff)
  t618 = extract<31:24>(v6658)
  t619 = extract<23:16>(v6658)
  t620 = extract<15:8>(v6658)
  t621 = extract<7:0>(v6658)
  t622 = extract<31:0>(v6675)
  t623 = (v6682 & 0x3fffffff)
  t624 = (v6693 | extract<31:0>(v6675))
  t625 = extract<31:0>((v6648 + v6675))
  t626 = (v6704 - v6696)
  t627 = (v6597 - v6623)
  t628 = (v6638 - v6623)
  t629 = extract<31:0>((v6761 + v6752))
  t630 = (v6709 - extract<31:0>(v6750))
  t631 = extract<31:0>((v6787 + v6733))
  t632 = (v6795 & 0x3fffffff)
  t633 = extract<31:0>((v6733 + v6705))
  t634 = (v6824 & 0x3fffffff)
  t635 = (v6685 - v6827)
  t636 = (extract<31:0>(v6648) + extract<31:0>(v6733))
  t637 = (v6845 & 0x3fffffff)
  t638 = (v6802 - v6827)
  t639 = (v6696 + extract<31:0>(v6750))
  t640 = -(v6895)
  t641 = (v6904 & 0x3fffffff)
  t642 = (((((((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0) & ((v6859 == 1) ? 0x1 : 0x0)) | (((~(v6837) & ~(v6841)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752)))) - ((((~(v6887) & ~(v6891)) == 1) ? 0x1 : 0x0) | ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0))))
  t643 = zext<?>(v6944)
  t644 = (v6608 - v6623)
  t645 = extract<63:56>(v7010)
  t646 = extract<55:48>(v7010)
  t647 = extract<47:40>(v7010)
  t648 = extract<39:32>(v7010)
  t649 = extract<31:24>(v7010)
  t650 = extract<23:16>(v7010)
  t651 = extract<15:8>(v7010)
  t652 = (v6786 + extract<31:0>(v7004))
  t653 = (v7023 & 0x3fffffff)
  t654 = (v6704 + extract<31:0>(v7004))
  t655 = (v7058 & 0x3fffffff)
  t656 = (v6658 - v7067)
  t657 = (extract<31:0>(v6675) + extract<31:0>(v7004))
  t658 = (v7102 & 0x3fffffff)
  t659 = (v7050 - v7067)
  t660 = extract<63:56>(v7154)
  t661 = extract<55:48>(v7154)
  t662 = extract<47:40>(v7154)
  t663 = extract<39:32>(v7154)
  t664 = extract<31:24>(v7154)
  t665 = extract<23:16>(v7154)
  t666 = extract<15:8>(v7154)
  t667 = extract<63:56>(v7180)
  t668 = extract<55:48>(v7180)
  t669 = extract<47:40>(v7180)
  t670 = extract<39:32>(v7180)
  t671 = extract<31:24>(v7180)
  t672 = extract<23:16>(v7180)
  t673 = extract<15:8>(v7180)
  t674 = extract<63:56>(v7193)
  t675 = extract<55:48>(v7193)
  t676 = extract<47:40>(v7193)
  t677 = extract<39:32>(v7193)
  t678 = extract<31:24>(v7193)
  t679 = extract<23:16>(v7193)
  t680 = extract<15:8>(v7193)
  t681 = (((((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) & ((v7116 == 1) ? 0x1 : 0x0)) | (((~(v7077) & ~(v7081)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v6761 + v6752)) - (extract<7:0>(v6761) | extract<7:0>(v6752)))) - ((((~(v7144) & ~(v7148)) == 1) ? 0x1 : 0x0) | ((((~(v6744) & ~(v6748)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0))))
  t682 = zext<?>(v7245)
  t683 = extract<63:56>(v7317)
  t684 = extract<55:48>(v7317)
  t685 = extract<47:40>(v7317)
  t686 = extract<39:32>(v7317)
  t687 = extract<31:24>(v7317)
  t688 = extract<23:16>(v7317)
  t689 = extract<15:8>(v7317)
  t690 = extract<63:56>(v7346)
  t691 = extract<55:48>(v7346)
  t692 = extract<47:40>(v7346)
  t693 = extract<39:32>(v7346)
  t694 = extract<31:24>(v7346)
  t695 = extract<23:16>(v7346)
  t696 = extract<15:8>(v7346)
  t697 = extract<63:56>(v7402)
  t698 = extract<55:48>(v7402)
  t699 = extract<47:40>(v7402)
  t700 = extract<39:32>(v7402)
  t701 = extract<31:24>(v7402)
  t702 = extract<23:16>(v7402)
  t703 = extract<15:8>(v7402)
  t704 = extract<63:56>(v7527)
  t705 = extract<55:48>(v7527)
  t706 = extract<47:40>(v7527)
  t707 = extract<39:32>(v7527)
  t708 = extract<31:24>(v7527)
  t709 = extract<23:16>(v7527)
  t710 = extract<15:8>(v7527)
  t711 = extract<63:56>(v7752)
  t712 = extract<55:48>(v7752)
  t713 = extract<47:40>(v7752)
  t714 = extract<39:32>(v7752)
  t715 = extract<31:24>(v7752)
  t716 = extract<23:16>(v7752)
  t717 = extract<15:8>(v7752)
  t718 = extract<63:56>(v7796)
  t719 = extract<55:48>(v7796)
  t720 = extract<47:40>(v7796)
  t721 = extract<39:32>(v7796)
  t722 = extract<31:24>(v7796)
  t723 = extract<23:16>(v7796)
  t724 = extract<15:8>(v7796)
  t725 = extract<63:56>(v7829)
  t726 = extract<55:48>(v7829)
  t727 = extract<47:40>(v7829)
  t728 = extract<39:32>(v7829)
  t729 = extract<31:24>(v7829)
  t730 = extract<23:16>(v7829)
  t731 = extract<15:8>(v7829)
  t732 = extract<63:56>(v7864)
  t733 = extract<55:48>(v7864)
  t734 = extract<47:40>(v7864)
  t735 = extract<39:32>(v7864)
  t736 = extract<31:24>(v7864)
  t737 = extract<23:16>(v7864)
  t738 = extract<15:8>(v7864)
  t739 = extract<63:56>(v8183)
  t740 = extract<55:48>(v8183)
  t741 = extract<47:40>(v8183)
  t742 = extract<39:32>(v8183)
  t743 = extract<31:24>(v8183)
  t744 = extract<23:16>(v8183)
  t745 = extract<15:8>(v8183)
  t746 = extract<63:56>(v8673)
  t747 = extract<55:48>(v8673)
  t748 = extract<47:40>(v8673)
  t749 = extract<39:32>(v8673)
  t750 = extract<31:24>(v8673)
  t751 = extract<23:16>(v8673)
  t752 = extract<15:8>(v8673)
  t753 = extract<63:56>(v8692)
  t754 = extract<55:48>(v8692)
  t755 = extract<47:40>(v8692)
  t756 = extract<39:32>(v8692)
  t757 = extract<31:24>(v8692)
  t758 = extract<23:16>(v8692)
  t759 = extract<15:8>(v8692)
  t760 = extract<63:56>(v8705)
  t761 = extract<55:48>(v8705)
  t762 = extract<47:40>(v8705)
  t763 = extract<39:32>(v8705)
  t764 = extract<31:24>(v8705)
  t765 = extract<23:16>(v8705)
  t766 = extract<15:8>(v8705)
  t767 = extract<63:56>(v8731)
  t768 = extract<55:48>(v8731)
  t769 = extract<47:40>(v8731)
  t770 = extract<39:32>(v8731)
  t771 = extract<31:24>(v8731)
  t772 = extract<23:16>(v8731)
  t773 = extract<15:8>(v8731)
  t774 = extract<63:56>(v8746)
  t775 = extract<55:48>(v8746)
  t776 = extract<47:40>(v8746)
  t777 = extract<39:32>(v8746)
  t778 = extract<31:24>(v8746)
  t779 = extract<23:16>(v8746)
  t780 = extract<15:8>(v8746)
  t781 = extract<63:56>(v8759)
  t782 = extract<55:48>(v8759)
  t783 = extract<47:40>(v8759)
  t784 = extract<39:32>(v8759)
  t785 = extract<31:24>(v8759)
  t786 = extract<23:16>(v8759)
  t787 = extract<15:8>(v8759)
  t788 = extract<63:56>(v8772)
  t789 = extract<55:48>(v8772)
  t790 = extract<47:40>(v8772)
  t791 = extract<39:32>(v8772)
  t792 = extract<31:24>(v8772)
  t793 = extract<23:16>(v8772)
  t794 = extract<15:8>(v8772)
  t795 = extract<63:56>(v8785)
  t796 = extract<55:48>(v8785)
  t797 = extract<47:40>(v8785)
  t798 = extract<39:32>(v8785)
  t799 = extract<31:24>(v8785)
  t800 = extract<23:16>(v8785)
  t801 = extract<15:8>(v8785)
  t802 = extract<63:56>(v8798)
  t803 = extract<55:48>(v8798)
  t804 = extract<47:40>(v8798)
  t805 = extract<39:32>(v8798)
  t806 = extract<31:24>(v8798)
  t807 = extract<23:16>(v8798)
  t808 = extract<15:8>(v8798)
  t809 = extract<63:56>(v8811)
  t810 = extract<55:48>(v8811)
  t811 = extract<47:40>(v8811)
  t812 = extract<39:32>(v8811)
  t813 = extract<31:24>(v8811)
  t814 = extract<23:16>(v8811)
  t815 = extract<15:8>(v8811)
  t816 = extract<63:56>(v11603)
  t817 = extract<55:48>(v11603)
  t818 = extract<47:40>(v11603)
  t819 = extract<39:32>(v11603)
  t820 = extract<31:24>(v11603)
  t821 = extract<23:16>(v11603)
  t822 = extract<15:8>(v11603)
  t823 = extract<63:56>(v11888)
  t824 = extract<55:48>(v11888)
  t825 = extract<47:40>(v11888)
  t826 = extract<39:32>(v11888)
  t827 = extract<31:24>(v11888)
  t828 = extract<23:16>(v11888)
  t829 = extract<15:8>(v11888)
  t830 = extract<31:0>(v11911)
  t831 = (v11994 & 0x3fffffff)
  t832 = (v11921 & 0x3fffffff)
  t833 = extract<31:24>(v12023)
  t834 = extract<23:16>(v12023)
  t835 = extract<15:8>(v12023)
  t836 = extract<7:0>(v12023)
  t837 = extract<31:0>(v12072)
  t838 = (v12079 & 0x3fffffff)
  t839 = -(v12023)
  t840 = extract<31:0>(v12147)
  t841 = -(extract<31:0>(v12145))
  t842 = (v12181 & 0x3fffffff)
  t843 = (v12100 & 0x3fffffff)
  t844 = (v12196 - v12220)
  t845 = (v12092 + extract<31:0>(v12145))
  t846 = -(v12287)
  t847 = (v12296 & 0x3fffffff)
  t848 = -(((((~(v12279) & ~(v12283)) == 1) ? 0x1 : 0x0) | ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0))))
  t849 = zext<?>(v12336)
  t850 = (v12181 + extract<31:0>(v12396))
  t851 = (v12415 & 0x3fffffff)
  t852 = (v12100 + extract<31:0>(v12396))
  t853 = (v12450 & 0x3fffffff)
  t854 = -(v12459)
  t855 = (extract<31:0>(v12072) + extract<31:0>(v12396))
  t856 = (v12494 & 0x3fffffff)
  t857 = (v12442 - v12459)
  t858 = extract<63:56>(v12546)
  t859 = extract<55:48>(v12546)
  t860 = extract<47:40>(v12546)
  t861 = extract<39:32>(v12546)
  t862 = extract<31:24>(v12546)
  t863 = extract<23:16>(v12546)
  t864 = extract<15:8>(v12546)
  t865 = extract<63:56>(v12585)
  t866 = extract<55:48>(v12585)
  t867 = extract<47:40>(v12585)
  t868 = extract<39:32>(v12585)
  t869 = extract<31:24>(v12585)
  t870 = extract<23:16>(v12585)
  t871 = extract<15:8>(v12585)
  t872 = ((((((~(v12390) & ~(v12394)) == 1) ? 0x1 : 0x0) & ((v12508 == 1) ? 0x1 : 0x0)) | (((~(v12469) & ~(v12473)) == 1) ? 0x1 : 0x0)) - ((((~(v12536) & ~(v12540)) == 1) ? 0x1 : 0x0) | ((((~(v12139) & ~(v12143)) == 1) ? 0x1 : 0x0) & ((v12310 == 1) ? 0x1 : 0x0))))
  t873 = zext<?>(v12637)
  t874 = extract<63:56>(v12709)
  t875 = extract<55:48>(v12709)
  t876 = extract<47:40>(v12709)
  t877 = extract<39:32>(v12709)
  t878 = extract<31:24>(v12709)
  t879 = extract<23:16>(v12709)
  t880 = extract<15:8>(v12709)
  t881 = extract<63:56>(v12919)
  t882 = extract<55:48>(v12919)
  t883 = extract<47:40>(v12919)
  t884 = extract<39:32>(v12919)
  t885 = extract<31:24>(v12919)
  t886 = extract<23:16>(v12919)
  t887 = extract<15:8>(v12919)
  t888 = extract<63:56>(v13144)
  t889 = extract<55:48>(v13144)
  t890 = extract<47:40>(v13144)
  t891 = extract<39:32>(v13144)
  t892 = extract<31:24>(v13144)
  t893 = extract<23:16>(v13144)
  t894 = extract<15:8>(v13144)
  t895 = extract<63:56>(v13221)
  t896 = extract<55:48>(v13221)
  t897 = extract<47:40>(v13221)
  t898 = extract<39:32>(v13221)
  t899 = extract<31:24>(v13221)
  t900 = extract<23:16>(v13221)
  t901 = extract<15:8>(v13221)
  t902 = extract<63:56>(v13371)
  t903 = extract<55:48>(v13371)
  t904 = extract<47:40>(v13371)
  t905 = extract<39:32>(v13371)
  t906 = extract<31:24>(v13371)
  t907 = extract<23:16>(v13371)
  t908 = extract<15:8>(v13371)
  t909 = extract<63:56>(v13400)
  t910 = extract<55:48>(v13400)
  t911 = extract<47:40>(v13400)
  t912 = extract<39:32>(v13400)
  t913 = extract<31:24>(v13400)
  t914 = extract<23:16>(v13400)
  t915 = extract<15:8>(v13400)
  t916 = extract<63:56>(v13605)
  t917 = extract<55:48>(v13605)
  t918 = extract<47:40>(v13605)
  t919 = extract<39:32>(v13605)
  t920 = extract<31:24>(v13605)
  t921 = extract<23:16>(v13605)
  t922 = extract<15:8>(v13605)
  t923 = extract<63:56>(v13613)
  t924 = extract<55:48>(v13613)
  t925 = extract<47:40>(v13613)
  t926 = extract<39:32>(v13613)
  t927 = extract<31:24>(v13613)
  t928 = extract<23:16>(v13613)
  t929 = extract<15:8>(v13613)
  t930 = extract<63:56>(v13645)
  t931 = extract<55:48>(v13645)
  t932 = extract<47:40>(v13645)
  t933 = extract<39:32>(v13645)
  t934 = extract<31:24>(v13645)
  t935 = extract<23:16>(v13645)
  t936 = extract<15:8>(v13645)
  t937 = extract<63:56>(v13643)
  t938 = extract<55:48>(v13643)
  t939 = extract<47:40>(v13643)
  t940 = extract<39:32>(v13643)
  t941 = extract<31:24>(v13643)
  t942 = extract<23:16>(v13643)
  t943 = extract<15:8>(v13643)
  t944 = extract<7:0>(v13791)
  t945 = (0x2 * extract<7:0>(v13791))
  t946 = (0x3 * extract<7:0>(v13791))
  t947 = (0x4 * extract<7:0>(v13791))
  t948 = (0x5 * extract<7:0>(v13791))
  t949 = (0x6 * extract<7:0>(v13791))
  t950 = (0x7 * extract<7:0>(v13791))
  t951 = (0x8 * extract<7:0>(v13791))
  t952 = (0x9 * extract<7:0>(v13791))
  t953 = (0xa * extract<7:0>(v13791))
  t954 = (0xb * extract<7:0>(v13791))
  t955 = (0xc * extract<7:0>(v13791))
  t956 = (0xd * extract<7:0>(v13791))
  t957 = (0xe * extract<7:0>(v13791))
  t958 = (0xf * extract<7:0>(v13791))
  t959 = (0x10 * extract<7:0>(v13791))
  t960 = (0x11 * extract<7:0>(v13791))
  t961 = (0x12 * extract<7:0>(v13791))
  t962 = (0x13 * extract<7:0>(v13791))
  t963 = (0x14 * extract<7:0>(v13791))
  t964 = (0x15 * extract<7:0>(v13791))
  t965 = (0x16 * extract<7:0>(v13791))
  t966 = (0x17 * extract<7:0>(v13791))
  t967 = (0x18 * extract<7:0>(v13791))
  t968 = (0x19 * extract<7:0>(v13791))
  t969 = (0x1a * extract<7:0>(v13791))
  t970 = (0x1b * extract<7:0>(v13791))
  t971 = (0x1c * extract<7:0>(v13791))
  t972 = (0x1d * extract<7:0>(v13791))
  t973 = (0x1e * extract<7:0>(v13791))
  t974 = (0x1f * extract<7:0>(v13791))
  t975 = (0x20 * extract<7:0>(v13791))
  t976 = (0x21 * extract<7:0>(v13791))
  t977 = (0x22 * extract<7:0>(v13791))
  t978 = (0x23 * extract<7:0>(v13791))
  t979 = (0x24 * extract<7:0>(v13791))
  t980 = (0x25 * extract<7:0>(v13791))
  t981 = (0x26 * extract<7:0>(v13791))
  t982 = (0x27 * extract<7:0>(v13791))
  t983 = (0x28 * extract<7:0>(v13791))
  t984 = (0x29 * extract<7:0>(v13791))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401d2f2b: mov rax, qword ptr [r12]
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

    // 0x142900e20: add rcx, r14
    rcx = v3587;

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

    // 0x14290101d: add r14, rcx
    r14 = v4242;

    // 0x14290102a: mov r14, qword ptr [rax + r14]
    r14 = v3367;

    // 0x14290105c: mov r11, r9
    r11 = v3419;

    // 0x14290106f: imul rdi, r15
    rdi = t72;

    // 0x142901073: sub rcx, rdi
    rcx = t73;

    // 0x142901076: add rdi, rax
    rdi = t74;

    // 0x142901079: imul rsi, r10
    rsi = v4318;

    // 0x14290107d: sub rdx, rdi
    rdx = t75;

    // 0x142901080: add rdx, rsi
    rdx = t76;

    // 0x142901083: imul rcx, r12
    rcx = v4330;

    // 0x142901087: sub rdx, rcx
    rdx = t77;

    // 0x142901094: add rax, rdx
    rax = t78;

    // 0x142901097: add rdi, rbx
    rdi = t79;

    // 0x1429010a1: add rdi, rcx
    rdi = t80;

    // 0x1429010a8: add rdi, rax
    rdi = v4407;

    // 0x1429010cc: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2853;

    // 0x1429010e8: mov r9, rsi
    r9 = v4478;

    // 0x1429010f8: imul rdi, r15
    rdi = t81;

    // 0x142901103: sub rax, rdi
    rax = t82;

    // 0x142901106: add rdi, rcx
    rdi = t83;

    // 0x142901109: imul rsi, r10
    rsi = v4490;

    // 0x14290110d: sub rdx, rdi
    rdx = t84;

    // 0x142901110: add rdx, rsi
    rdx = t85;

    // 0x142901113: imul rax, r12
    rax = v4513;

    // 0x142901117: sub rdx, rax
    rdx = t86;

    // 0x142901124: add rcx, rdx
    rcx = t87;

    // 0x142901127: add rdi, qword ptr [rbp - 0x30]
    rdi = t88;

    // 0x14290112b: add rdi, rax
    rdi = t89;

    // 0x142901132: add rdi, rcx
    rdi = v4579;

    // 0x14290117a: add rcx, rdx
    rcx = v4656;

    // 0x14290118e: mov rax, r14
    rax = v4266;

    // 0x142901191: xor rax, rdx
    rax = t90;

    // 0x142901194: imul rax, rdx
    rax = t91;

    // 0x142901198: mov rcx, rax
    rcx = v4698;

    // 0x14290119b: shr rcx, 0x3c
    rcx = t92;

    // 0x14290119f: mov r8, rax
    r8 = v4698;

    // 0x1429011a2: shr r8, 0x20
    r8 = t93;

    // 0x1429011a6: shr r8, cl
    r8 = t94;

    // 0x1429011a9: xor r8, rax
    r8 = t95;

    // 0x1429011b6: mov r9, r14
    r9 = v4266;

    // 0x1429011b9: xor r9, rsi
    r9 = t96;

    // 0x1429011bc: imul r9, rsi
    r9 = t97;

    // 0x1429011c0: mov rcx, r9
    rcx = v4745;

    // 0x1429011c3: shr rcx, 0x3c
    rcx = t98;

    // 0x1429011c7: mov rax, r9
    rax = v4745;

    // 0x1429011ca: shr rax, 0x20
    rax = t99;

    // 0x1429011ce: shr rax, cl
    rax = t100;

    // 0x1429011d1: imul r8, rdx
    r8 = t101;

    // 0x1429011d5: xor rax, r9
    rax = t102;

    // 0x1429011d8: imul rax, rsi
    rax = t103;

    // 0x1429011dc: xor r8, rax
    r8 = t104;

    // 0x1429011e9: mov r9, r14
    r9 = v4266;

    // 0x1429011ec: xor r9, rdx
    r9 = t105;

    // 0x1429011ef: imul r9, rdx
    r9 = t106;

    // 0x1429011f3: mov rcx, r9
    rcx = v4807;

    // 0x1429011f6: shr rcx, 0x3c
    rcx = t107;

    // 0x1429011fa: mov r10, r9
    r10 = v4807;

    // 0x1429011fd: shr r10, 0x20
    r10 = t108;

    // 0x142901201: shr r10, cl
    r10 = t109;

    // 0x14290120e: add rsi, r8
    rsi = t110;

    // 0x142901211: xor r10, r9
    r10 = t111;

    // 0x142901214: imul r10, rdx
    r10 = t112;

    // 0x142901218: xor r10, rax
    r10 = t113;

    // 0x142901225: xor r8, r10
    r8 = t114;

    // 0x142901232: mov r9, r14
    r9 = v4266;

    // 0x14290123c: xor r9, rdx
    r9 = t115;

    // 0x14290123f: imul r9, rdx
    r9 = t116;

    // 0x142901243: mov rcx, r9
    rcx = v4895;

    // 0x142901246: shr rcx, 0x3c
    rcx = t117;

    // 0x14290124a: mov r10, r9
    r10 = v4895;

    // 0x14290124d: shr r10, 0x20
    r10 = t118;

    // 0x142901251: shr r10, cl
    r10 = t119;

    // 0x142901254: xor r10, r9
    r10 = t120;

    // 0x142901257: imul r10, rdx
    r10 = t121;

    // 0x14290125b: xor r10, rax
    r10 = t122;

    // 0x142901268: xor rcx, r10
    rcx = t123;

    // 0x14290126d: or rcx, r8
    rcx = t124;

    // 0x142901270: sete dl
    rdx = t125;

    // 0x14290127d: mov r9, r14
    r9 = v4266;

    // 0x142901280: xor r9, r8
    r9 = t126;

    // 0x142901283: imul r9, r8
    r9 = t127;

    // 0x142901287: mov rcx, r9
    rcx = v4978;

    // 0x14290128a: shr rcx, 0x3c
    rcx = t128;

    // 0x14290128e: mov r10, r9
    r10 = v4978;

    // 0x142901291: shr r10, 0x20
    r10 = t129;

    // 0x142901295: shr r10, cl
    r10 = t130;

    // 0x142901298: xor r10, r9
    r10 = t131;

    // 0x14290129b: imul r10, r8
    r10 = t132;

    // 0x14290129f: xor r10, rax
    r10 = t133;

    // 0x1429012b4: sete al
    rax = t134;

    // 0x1429012b7: and eax, edx
    rax = t135;

    // 0x1429012bd: imul rsi, rax
    rsi = t136;

    // 0x1429012cb: sub rbx, rsi
    rbx = t137;

    // 0x1429012ce: imul rbx, r15
    rbx = t138;

    // 0x1429012d2: add rbx, rsi
    rbx = t139;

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
    r13 = t140;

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
    rdx = t141;

    // 0x142901444: sub rdx, r13
    rdx = t142;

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
    r9 = t143;

    // 0x14290148b: mov rdi, rax
    rdi = v5599;

    // 0x142901496: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2829;

    // 0x14290149f: lea r14, [r9 + r13]
    r14 = v5407;

    // 0x1429014a3: add r14, rbx
    r14 = t144;

    // 0x1429014b0: sub r11, r14
    r11 = t145;

    // 0x1429014be: sub rdi, rbx
    rdi = t146;

    // 0x1429014c1: sub rdi, r13
    rdi = t147;

    // 0x1429014c4: sub rdi, r9
    rdi = v5679;

    // 0x1429014c7: sub rdi, r11
    rdi = v5687;

    // 0x1429014d4: mov r15, r12
    r15 = v5538;

    // 0x1429014d7: xor r15, r8
    r15 = v5703;

    // 0x1429014de: mov rcx, r15
    rcx = v5714;

    // 0x1429014e5: mov r10, r15
    r10 = v5714;

    // 0x1429014f9: add rsi, rdi
    rsi = t148;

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
    rax = t149;

    // 0x142901623: sub rax, r13
    rax = t150;

    // 0x142901626: sub rax, r9
    rax = v6116;

    // 0x142901629: sub rax, r11
    rax = v6124;

    // 0x14290162c: sub rax, rsi
    rax = v6132;

    // 0x142901639: add rcx, rax
    rcx = t151;

    // 0x14290163c: add r14, qword ptr [rbp - 0xb0]
    r14 = t152;

    // 0x142901643: add r14, r11
    r14 = v6158;

    // 0x142901646: add r14, rsi
    r14 = v6166;

    // 0x142901654: add r14, rcx
    r14 = v6174;

    // 0x14290165e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4306;

    // 0x14290166a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4266;

    // 0x142901671: mov rax, rdi
    rax = v6235;

    // 0x142901674: shr rax, cl
    rax = t153;

    // 0x142901677: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3274;

    // 0x14290167b: sub rsi, rax
    rsi = t154;

    // 0x14290167e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5469;

    // 0x142901682: or rcx, qword ptr [rbp - 0x48]
    rcx = v5379;

    // 0x142901686: or rcx, qword ptr [rbp - 0xa0]
    rcx = t155;

    // 0x14290168d: or rcx, qword ptr [rbp - 0x30]
    rcx = t156;

    // 0x142901691: mov r8, rcx
    r8 = v6272;

    // 0x142901694: mov rcx, rdx
    rcx = v6216;

    // 0x14290169d: mov rdx, rdi
    rdx = v6235;

    // 0x1429016a0: shr rdx, cl
    rdx = t157;

    // 0x1429016a3: mov rcx, r8
    rcx = v6279;

    // 0x1429016ad: imul rcx, rsi
    rcx = t158;

    // 0x1429016b1: sub rdx, rax
    rdx = t159;

    // 0x1429016b4: add rax, rcx
    rax = t160;

    // 0x1429016b7: sub rdx, rcx
    rdx = t161;

    // 0x1429016ba: sub rsi, rcx
    rsi = t162;

    // 0x1429016c2: add rax, rdx
    rax = v6332;

    // 0x1429016c5: mov rcx, rsi
    rcx = v6348;

    // 0x1429016c8: sub rcx, rdx
    rcx = v6368;

    // 0x1429016cb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5817;

    // 0x1429016cf: or rdx, r10
    rdx = v6035;

    // 0x1429016d6: mov rsi, rdx
    rsi = v6380;

    // 0x1429016d9: add rcx, rax
    rcx = v6360;

    // 0x1429016e0: mov al, byte ptr [rbp - 4]
    rax = t163;

    // 0x1429016e3: or al, byte ptr [rbp - 0x70]
    rax = t164;

    // 0x1429016e6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3287;

    // 0x1429016ea: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3380;

    // 0x1429016ee: sub rcx, rdx
    rcx = t165;

    // 0x1429016f4: and r8d, eax
    r8 = t166;

    // 0x1429016f7: and r8d, 1
    r8 = t167;

    // 0x1429016fb: or r8, rsi
    r8 = v6444;

    // 0x142901706: imul rcx, r8
    rcx = t168;

    // 0x14290170a: add rcx, rdx
    rcx = t169;

    // 0x142901711: mov r14, rdi
    r14 = v6235;

    // 0x142901714: mov ecx, r14d
    rcx = t170;

    // 0x142901717: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3313;

    // 0x14290171b: or ecx, edx
    rcx = t171;

    // 0x14290171d: lea r11d, [rdi + rdx]
    r11 = t172;

    // 0x142901721: mov r8d, r11d
    r8 = t172;

    // 0x142901724: sub r11d, ecx
    r11 = t173;

    // 0x14290172c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3300;

    // 0x142901730: sub rcx, r12
    rcx = v6541;

    // 0x142901733: or rdi, rsi
    rdi = v6534;

    // 0x14290173a: imul rcx, rdi
    rcx = v6543;

    // 0x14290173e: add rcx, r12
    rcx = v6569;

    // 0x142901745: mov ebx, edx
    rbx = t174;

    // 0x14290174c: and ebx, eax
    rbx = t175;

    // 0x14290174e: mov ecx, r14d
    rcx = t176;

    // 0x142901751: and ecx, eax
    rcx = t177;

    // 0x142901756: and r8d, eax
    r8 = t178;

    // 0x142901760: and r11d, eax
    r11 = t179;

    // 0x142901763: mov rsi, r14
    rsi = v6503;

    // 0x142901766: shr rsi, 0x1e
    rsi = t180;

    // 0x14290176a: mov ecx, esi
    rcx = t181;

    // 0x14290176c: and ecx, eax
    rcx = t182;

    // 0x142901771: mov r10, rdx
    r10 = v6508;

    // 0x142901774: shr r10, 0x1e
    r10 = t183;

    // 0x142901778: mov r15d, r10d
    r15 = t184;

    // 0x14290177b: and r15d, eax
    r15 = t185;

    // 0x14290177e: mov edi, esi
    rdi = t186;

    // 0x142901780: or edi, r10d
    rdi = t187;

    // 0x142901783: lea r9d, [rsi + r10]
    r9 = t188;

    // 0x142901787: mov ecx, r9d
    rcx = t188;

    // 0x14290178a: sub ecx, edi
    rcx = t189;

    // 0x142901791: seta al
    rax = t190;

    // 0x14290179a: seta r13b
    r13 = t191;

    // 0x14290179e: shr rdx, 0x3c
    rdx = t192;

    // 0x1429017a2: mov rbx, r14
    rbx = v6503;

    // 0x1429017a5: shr rbx, 0x3c
    rbx = t193;

    // 0x1429017a9: lea r8d, [rbx + rdx]
    r8 = t194;

    // 0x1429017ad: or bl, dl
    rbx = t195;

    // 0x1429017af: sub r8b, bl
    r8 = t196;

    // 0x1429017b2: sub ecx, r13d
    rcx = t197;

    // 0x1429017b5: lea r14d, [rcx + rax]
    r14 = t198;

    // 0x1429017b9: mov ebx, r14d
    rbx = t198;

    // 0x1429017c2: and ebx, r12d
    rbx = t199;

    // 0x1429017c5: shl r14, 0x1e
    r14 = t200;

    // 0x1429017c9: or r14, r11
    r14 = t201;

    // 0x1429017cc: lea edx, [rax + r9]
    rdx = t202;

    // 0x1429017d0: and edx, r12d
    rdx = t203;

    // 0x1429017d6: seta r15b
    r15 = t204;

    // 0x1429017da: add esi, eax
    rsi = t205;

    // 0x1429017e2: sete sil
    rsi = t206;

    // 0x1429017e6: and al, sil
    rax = t207;

    // 0x1429017e9: or al, r15b
    rax = t208;

    // 0x1429017ec: add al, r8b
    rax = t209;

    // 0x1429017f1: seta dl
    rdx = t210;

    // 0x1429017f4: add edi, r13d
    rdi = t211;

    // 0x1429017f7: neg edi
    rdi = t212;

    // 0x1429017ff: sete bl
    rbx = t213;

    // 0x142901802: and r13b, bl
    r13 = t214;

    // 0x142901805: or dl, r13b
    rdx = t215;

    // 0x142901808: sub al, dl
    rax = t216;

    // 0x14290180a: movzx edx, al
    rdx = t217;

    // 0x14290180d: shl rdx, 0x3c
    rdx = t218;

    // 0x14290181b: and r14, rax
    r14 = t219;

    // 0x14290181e: or r14, rdx
    r14 = t220;

    // 0x142901821: mov r15, qword ptr [rbp - 0x78]
    r15 = v3328;

    // 0x142901825: sub r15, r14
    r15 = t221;

    // 0x142901828: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6279;

    // 0x14290182f: imul r12, r15
    r12 = t222;

    // 0x142901835: mov eax, dword ptr [rbp - 0x8c]
    rax = t178;

    // 0x14290183e: seta sil
    rsi = t223;

    // 0x14290184c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4419;

    // 0x142901853: mov rax, qword ptr [rdx + rdi]
    rax = v3367;

    // 0x14290185b: add ecx, esi
    rcx = t224;

    // 0x14290185d: mov edx, ecx
    rdx = t224;

    // 0x14290185f: shl rcx, 0x1e
    rcx = t225;

    // 0x142901863: or rcx, r11
    rcx = t226;

    // 0x14290186b: and edx, eax
    rdx = t227;

    // 0x14290186d: add r9d, esi
    r9 = t228;

    // 0x142901870: and r9d, eax
    r9 = t229;

    // 0x142901877: seta bl
    rbx = t230;

    // 0x142901884: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4591;

    // 0x14290188b: mov rax, qword ptr [rbp - 0xe8]
    rax = v4668;

    // 0x142901896: add r10d, esi
    r10 = t231;

    // 0x1429018a0: sete dil
    rdi = t232;

    // 0x1429018a4: and sil, dil
    rsi = t233;

    // 0x1429018a7: or sil, bl
    rsi = t234;

    // 0x1429018aa: add sil, r8b
    rsi = t235;

    // 0x1429018ba: mov rax, qword ptr [rbp - 0xc0]
    rax = v6197;

    // 0x1429018c1: lea rax, [r10 + rax - 0x3beea]
    rax = t236;

    // 0x1429018cd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2673;

    // 0x1429018d7: mov rax, qword ptr [rbp - 0x80]
    rax = v6393;

    // 0x1429018df: mov rax, qword ptr [rbp - 0x28]
    rax = v6484;

    // 0x1429018e7: mov rax, qword ptr [rbp - 0x18]
    rax = v6573;

    // 0x1429018ef: seta bl
    rbx = t237;

    // 0x1429018f2: or bl, r13b
    rbx = t238;

    // 0x1429018ff: and rcx, rax
    rcx = t239;

    // 0x142901902: sub sil, bl
    rsi = t240;

    // 0x142901905: movzx eax, sil
    rax = t241;

    // 0x142901909: shl rax, 0x3c
    rax = t242;

    // 0x14290190d: or rcx, rax
    rcx = t243;

    // 0x142901910: sub rcx, r14
    rcx = t244;

    // 0x142901913: lea rax, [r12 + r14]
    rax = t245;

    // 0x142901917: sub rcx, r12
    rcx = t246;

    // 0x14290191a: mov rdx, r15
    rdx = v6973;

    // 0x14290191d: sub rdx, r12
    rdx = t247;

    // 0x142901920: mov r9, qword ptr [rbp - 0x20]
    r9 = v5654;

    // 0x142901928: add rax, rcx
    rax = v7271;

    // 0x14290192b: sub rdx, rcx
    rdx = v7283;

    // 0x142901933: add rdx, rax
    rdx = v7297;

    // 0x142901947: imul r13, qword ptr [rbp - 0x30]
    r13 = t248;

    // 0x142901956: lea rax, [r14 + r13]
    rax = t249;

    // 0x14290195a: imul rax, qword ptr [rbp - 0xa0]
    rax = t250;

    // 0x142901970: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3341;

    // 0x142901977: imul rcx, rdx
    rcx = t251;

    // 0x14290197b: mov r11, r9
    r11 = v7291;

    // 0x14290197e: mov r8, qword ptr [rbp - 0x48]
    r8 = v5379;

    // 0x142901982: or r11, r8
    r11 = v7371;

    // 0x14290198f: imul rsi, r8
    rsi = v7380;

    // 0x14290199d: imul rdi, r8
    rdi = v7386;

    // 0x1429019a1: sub r13, rax
    r13 = t252;

    // 0x1429019a4: lea rax, [r10 + r13]
    rax = t253;

    // 0x1429019a8: imul rax, r8
    rax = v7400;

    // 0x1429019ac: mov r15, rax
    r15 = v7402;

    // 0x1429019b3: imul r8, rdx
    r8 = v7363;

    // 0x1429019c1: imul r10, r8
    r10 = t254;

    // 0x1429019c5: add r10, rcx
    r10 = t255;

    // 0x1429019d2: imul rcx, r8
    rcx = t256;

    // 0x1429019f9: imul rax, rdx
    rax = t257;

    // 0x1429019fd: add rax, rcx
    rax = t258;

    // 0x142901a00: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5469;

    // 0x142901a04: or r11, rbx
    r11 = v7373;

    // 0x142901a0b: sub r13, r15
    r13 = t259;

    // 0x142901a0e: add r14, r13
    r14 = t260;

    // 0x142901a15: or rbx, r9
    rbx = v7291;

    // 0x142901a1c: mov rax, rdx
    rax = v7363;

    // 0x142901a1f: imul rax, r12
    rax = t261;

    // 0x142901a23: add rax, rcx
    rax = t262;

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
    r10 = v7429;

    // 0x142901a9c: mov r9, qword ptr [rbp - 0x88]
    r9 = v7527;

    // 0x142901aa3: sub r9, rbx
    r9 = v7672;

    // 0x142901ac1: add rdx, r9
    rdx = v7674;

    // 0x142901ac4: add r9, rcx
    r9 = t263;

    // 0x142901ac7: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5817;

    // 0x142901acf: add r10, rdx
    r10 = v7664;

    // 0x142901ad2: sub r9, rdx
    r9 = v7706;

    // 0x142901adf: add rax, r9
    rax = t264;

    // 0x142901ae2: mov r15, qword ptr [rbp - 0xd0]
    r15 = v6035;

    // 0x142901aed: add rax, r10
    rax = v7720;

    // 0x142901af0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x142901aff: or r11, qword ptr [rbp - 0x10]
    r11 = v7479;

    // 0x142901b03: mov rax, qword ptr [rbp - 0x118]
    rax = v3354;

    // 0x142901b0a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3609;

    // 0x142901b11: sub rax, rcx
    rax = t265;

    // 0x142901b14: imul r11, rax
    r11 = v7784;

    // 0x142901b18: add r11, rcx
    r11 = t266;

    // 0x142901b23: mov rax, qword ptr [rbp - 0x110]
    rax = v3367;

    // 0x142901b2a: sub rax, rcx
    rax = t267;

    // 0x142901b2d: imul rax, qword ptr [rbp - 0x60]
    rax = v7817;

    // 0x142901b32: add rax, rcx
    rax = t268;

    // 0x142901b3d: mov rax, qword ptr [rbp - 0x120]
    rax = v3393;

    // 0x142901b44: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7010;

    // 0x142901b48: sub rax, rcx
    rax = t269;

    // 0x142901b4b: imul rax, qword ptr [rbp - 0x70]
    rax = t270;

    // 0x142901b50: add rax, rcx
    rax = t271;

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
    rcx = t272;

    // 0x142901bdd: sub r13, r14
    r13 = v7490;

    // 0x142901bea: add rax, r13
    rax = t273;

    // 0x142901bf2: sub r13, rax
    r13 = v8033;

    // 0x142901bff: add rdx, r13
    rdx = t274;

    // 0x142901c06: sub r13, rdx
    r13 = v8055;

    // 0x142901c09: mov rsi, rdx
    rsi = v8073;

    // 0x142901c16: add rdx, r13
    rdx = t275;

    // 0x142901c1d: add rcx, qword ptr [rbp - 0x100]
    rcx = t276;

    // 0x142901c24: add rcx, qword ptr [rbp - 0x18]
    rcx = t277;

    // 0x142901c28: add rcx, qword ptr [rbp - 0x28]
    rcx = t278;

    // 0x142901c2c: add rcx, r14
    rcx = v8117;

    // 0x142901c2f: add rcx, rax
    rcx = v8125;

    // 0x142901c32: add rcx, rsi
    rcx = v8133;

    // 0x142901c35: add rcx, rdx
    rcx = v8141;

    // 0x142901c42: add rax, rcx
    rax = t279;

    // 0x142901c45: add rax, qword ptr [rbp - 0x78]
    rax = t280;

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
    rcx = t281;

    // 0x1429016fb: or r8, rsi
    r8 = v11797;

    // 0x14290170a: add rcx, rdx
    rcx = v11829;

    // 0x142901711: mov r14, rdi
    r14 = v11641;

    // 0x142901717: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8731;

    // 0x14290171b: or ecx, edx
    rcx = t282;

    // 0x14290171d: lea r11d, [rdi + rdx]
    r11 = t283;

    // 0x142901721: mov r8d, r11d
    r8 = t283;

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
    rbx = t284;

    // 0x14290174c: and ebx, eax
    rbx = t285;

    // 0x142901756: and r8d, eax
    r8 = t286;

    // 0x142901763: mov rsi, r14
    rsi = v11907;

    // 0x142901771: mov r10, rdx
    r10 = v11911;

    // 0x142901774: shr r10, 0x1e
    r10 = t287;

    // 0x142901778: mov r15d, r10d
    r15 = t288;

    // 0x14290177b: and r15d, eax
    r15 = t289;

    // 0x142901780: or edi, r10d
    rdi = t290;

    // 0x142901783: lea r9d, [rsi + r10]
    r9 = t291;

    // 0x142901787: mov ecx, r9d
    rcx = t291;

    // 0x14290179a: seta r13b
    r13 = t292;

    // 0x14290179e: shr rdx, 0x3c
    rdx = t293;

    // 0x1429017a2: mov rbx, r14
    rbx = v11907;

    // 0x1429017a9: lea r8d, [rbx + rdx]
    r8 = t294;

    // 0x1429017ad: or bl, dl
    rbx = t295;

    // 0x1429017af: sub r8b, bl
    r8 = t296;

    // 0x1429017b2: sub ecx, r13d
    rcx = t297;

    // 0x1429017b5: lea r14d, [rcx + rax]
    r14 = t297;

    // 0x1429017b9: mov ebx, r14d
    rbx = t297;

    // 0x1429017c2: and ebx, r12d
    rbx = t298;

    // 0x1429017c5: shl r14, 0x1e
    r14 = t299;

    // 0x1429017c9: or r14, r11
    r14 = v12204;

    // 0x1429017cc: lea edx, [rax + r9]
    rdx = t291;

    // 0x1429017d0: and edx, r12d
    rdx = t300;

    // 0x1429017d6: seta r15b
    r15 = t301;

    // 0x1429017f1: seta dl
    rdx = t302;

    // 0x1429017f4: add edi, r13d
    rdi = t303;

    // 0x1429017f7: neg edi
    rdi = t304;

    // 0x1429017ff: sete bl
    rbx = t305;

    // 0x142901802: and r13b, bl
    r13 = t306;

    // 0x142901805: or dl, r13b
    rdx = t307;

    // 0x142901808: sub al, dl
    rax = t308;

    // 0x14290180a: movzx edx, al
    rdx = t309;

    // 0x14290180d: shl rdx, 0x3c
    rdx = t310;

    // 0x14290181b: and r14, rax
    r14 = t311;

    // 0x14290181e: or r14, rdx
    r14 = t312;

    // 0x142901821: mov r15, qword ptr [rbp - 0x78]
    r15 = v8746;

    // 0x142901825: sub r15, r14
    r15 = t313;

    // 0x142901828: mov r12, qword ptr [rbp - 0xb8]
    r12 = v11685;

    // 0x142901835: mov eax, dword ptr [rbp - 0x8c]
    rax = t286;

    // 0x14290183e: seta sil
    rsi = t314;

    // 0x14290184c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9826;

    // 0x14290185b: add ecx, esi
    rcx = t315;

    // 0x14290185d: mov edx, ecx
    rdx = t315;

    // 0x14290185f: shl rcx, 0x1e
    rcx = t316;

    // 0x142901863: or rcx, r11
    rcx = v12426;

    // 0x14290186b: and edx, eax
    rdx = t317;

    // 0x14290186d: add r9d, esi
    r9 = t318;

    // 0x142901870: and r9d, eax
    r9 = t319;

    // 0x142901877: seta bl
    rbx = t320;

    // 0x142901884: mov r11, qword ptr [rbp - 0xf0]
    r11 = v9998;

    // 0x14290188b: mov rax, qword ptr [rbp - 0xe8]
    rax = v10075;

    // 0x142901896: add r10d, esi
    r10 = t321;

    // 0x1429018a0: sete dil
    rdi = t322;

    // 0x1429018a4: and sil, dil
    rsi = t323;

    // 0x1429018a7: or sil, bl
    rsi = t324;

    // 0x1429018aa: add sil, r8b
    rsi = t324;

    // 0x1429018ba: mov rax, qword ptr [rbp - 0xc0]
    rax = v11603;

    // 0x1429018c1: lea rax, [r10 + rax - 0x3beea]
    rax = t325;

    // 0x1429018cd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7760;

    // 0x1429018d7: mov rax, qword ptr [rbp - 0x80]
    rax = v11799;

    // 0x1429018df: mov rax, qword ptr [rbp - 0x28]
    rax = v11888;

    // 0x1429018e7: mov rax, qword ptr [rbp - 0x18]
    rax = v11975;

    // 0x1429018ef: seta bl
    rbx = t326;

    // 0x1429018f2: or bl, r13b
    rbx = t327;

    // 0x1429018ff: and rcx, rax
    rcx = t328;

    // 0x142901902: sub sil, bl
    rsi = t329;

    // 0x142901905: movzx eax, sil
    rax = t330;

    // 0x142901909: shl rax, 0x3c
    rax = t331;

    // 0x14290190d: or rcx, rax
    rcx = t332;

    // 0x142901910: sub rcx, r14
    rcx = t333;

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
    rcx = t334;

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
    rax = t335;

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
    rax = t336;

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
    r9 = t337;

    // 0x142901ac7: mov rbx, qword ptr [rbp - 0x38]
    rbx = v11223;

    // 0x142901acf: add r10, rdx
    r10 = v13056;

    // 0x142901ad2: sub r9, rdx
    r9 = v13098;

    // 0x142901adf: add rax, r9
    rax = t338;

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
    rdi = t339;

    // 0x142901b8a: add rcx, rdi
    rcx = t340;

    // 0x142901b8d: add rsi, rdx
    rsi = v13305;

    // 0x142901b90: add rsi, r8
    rsi = v13333;

    // 0x142901b93: add rsi, rax
    rsi = v13341;

    // 0x142901ba0: add rax, rsi
    rax = t341;

    // 0x142901ba7: add rax, rcx
    rax = v13359;

    // 0x142901bbc: add rax, rdx
    rax = t342;

    // 0x142901bbf: add rax, qword ptr [rbp - 0xd8]
    rax = t343;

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
    rax = t344;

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
    r10 = t345;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13735;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t346;

    // 0x14014ff96: mov rcx, r10
    rcx = v13735;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t347;

    // 0x14014ff9d: shr rbx, cl
    rbx = t348;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13649;

    // 0x14014ffa3: xor rbx, r10
    rbx = t349;

    // 0x14014ffa6: imul rbx, r8
    rbx = t350;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t351;

    // 0x14014ffb1: or rax, r9
    rax = v13623;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t352;

    // 0x14014ffc9: neg rcx
    rcx = t353;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t354;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t355;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t356;

    // 0x14014fff8: imul rdx, rbx
    rdx = t357;

    // 0x140150003: sub r9, rdx
    r9 = t358;

    // 0x140150006: mov rdx, rax
    rdx = v13791;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t359;
    *(uint8_t*)0x7fff001fee4e = t360;
    *(uint8_t*)0x7fff001fee4d = t361;
    *(uint8_t*)0x7fff001fee4c = t362;
    *(uint8_t*)0x7fff001fee4b = t363;
    *(uint8_t*)0x7fff001fee4a = t364;
    *(uint8_t*)0x7fff001fee49 = t365;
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
    *(uint8_t*)0x7fff001fee77 = t366;
    *(uint8_t*)0x7fff001fee76 = t367;
    *(uint8_t*)0x7fff001fee75 = t368;
    *(uint8_t*)0x7fff001fee74 = t369;
    *(uint8_t*)0x7fff001fee73 = t370;
    *(uint8_t*)0x7fff001fee72 = t371;
    *(uint8_t*)0x7fff001fee71 = t372;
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
    *(uint8_t*)0x7fff001fee97 = t373;
    *(uint8_t*)0x7fff001fee96 = t374;
    *(uint8_t*)0x7fff001fee95 = t375;
    *(uint8_t*)0x7fff001fee94 = t376;
    *(uint8_t*)0x7fff001fee93 = t377;
    *(uint8_t*)0x7fff001fee92 = t378;
    *(uint8_t*)0x7fff001fee91 = t379;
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
    *(uint8_t*)0x7fff001feecf = t380;
    *(uint8_t*)0x7fff001feece = t381;
    *(uint8_t*)0x7fff001feecd = t382;
    *(uint8_t*)0x7fff001feecc = t383;
    *(uint8_t*)0x7fff001feecb = t384;
    *(uint8_t*)0x7fff001feeca = t385;
    *(uint8_t*)0x7fff001feec9 = t386;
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
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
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
    *(uint8_t*)0x7fff001fef2f = t394;
    *(uint8_t*)0x7fff001fef2e = t395;
    *(uint8_t*)0x7fff001fef2d = t396;
    *(uint8_t*)0x7fff001fef2c = t397;
    *(uint8_t*)0x7fff001fef2b = t398;
    *(uint8_t*)0x7fff001fef2a = t399;
    *(uint8_t*)0x7fff001fef29 = t400;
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
    *(uint8_t*)0x7fff001fef3f = t401;
    *(uint8_t*)0x7fff001fef3e = t402;
    *(uint8_t*)0x7fff001fef3d = t403;
    *(uint8_t*)0x7fff001fef3c = t404;
    *(uint8_t*)0x7fff001fef3b = t405;
    *(uint8_t*)0x7fff001fef3a = t406;
    *(uint8_t*)0x7fff001fef39 = t407;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t408;
    *(uint8_t*)0x7fff001fef46 = t409;
    *(uint8_t*)0x7fff001fef45 = t410;
    *(uint8_t*)0x7fff001fef44 = t411;
    *(uint8_t*)0x7fff001fef43 = t412;
    *(uint8_t*)0x7fff001fef42 = t413;
    *(uint8_t*)0x7fff001fef41 = t414;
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
    *(uint8_t*)0x7fff001fef67 = t415;
    *(uint8_t*)0x7fff001fef66 = t416;
    *(uint8_t*)0x7fff001fef65 = t417;
    *(uint8_t*)0x7fff001fef64 = t418;
    *(uint8_t*)0x7fff001fef63 = t419;
    *(uint8_t*)0x7fff001fef62 = t420;
    *(uint8_t*)0x7fff001fef61 = t421;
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
    *(uint8_t*)0x7fff001fef97 = t422;
    *(uint8_t*)0x7fff001fef96 = t423;
    *(uint8_t*)0x7fff001fef95 = t424;
    *(uint8_t*)0x7fff001fef94 = t425;
    *(uint8_t*)0x7fff001fef93 = t426;
    *(uint8_t*)0x7fff001fef92 = t427;
    *(uint8_t*)0x7fff001fef91 = t428;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t429;
    *(uint8_t*)0x7fff001fef9e = t430;
    *(uint8_t*)0x7fff001fef9d = t431;
    *(uint8_t*)0x7fff001fef9c = t432;
    *(uint8_t*)0x7fff001fef9b = t433;
    *(uint8_t*)0x7fff001fef9a = t434;
    *(uint8_t*)0x7fff001fef99 = t435;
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
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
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

    // 0x1404071ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401d2f3c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401d2f4d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142900b51: push rbp
    *(uint8_t*)0x7fff001fee37 = t415;
    *(uint8_t*)0x7fff001fee36 = t416;
    *(uint8_t*)0x7fff001fee35 = t417;
    *(uint8_t*)0x7fff001fee34 = t418;
    *(uint8_t*)0x7fff001fee33 = t419;
    *(uint8_t*)0x7fff001fee32 = t420;
    *(uint8_t*)0x7fff001fee31 = t421;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142900b7e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xeebc53442fdd8557;

    // 0x142900b91: cmp r15, rax
    *(bytes<0>*)<sym> = 0xeebc53442fdd8558;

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
    *(uint8_t*)0x7fff001fedb7 = t443;
    *(uint8_t*)0x7fff001fedb6 = t444;
    *(uint8_t*)0x7fff001fedb5 = t445;
    *(uint8_t*)0x7fff001fedb4 = t446;
    *(uint8_t*)0x7fff001fedb3 = t447;
    *(uint8_t*)0x7fff001fedb2 = t448;
    *(uint8_t*)0x7fff001fedb1 = t449;
    *(uint64_t*)0x7fff001fedb0 = v3274;

    // 0x142900d1b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t450;
    *(uint8_t*)0x7fff001fee0e = t451;
    *(uint8_t*)0x7fff001fee0d = t452;
    *(uint8_t*)0x7fff001fee0c = t453;
    *(uint8_t*)0x7fff001fee0b = t454;
    *(uint8_t*)0x7fff001fee0a = t455;
    *(uint8_t*)0x7fff001fee09 = t456;
    *(uint64_t*)0x7fff001fee08 = v3287;

    // 0x142900d24: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3300;

    // 0x142900d30: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t457;
    *(uint8_t*)0x7fff001fedce = t458;
    *(uint8_t*)0x7fff001fedcd = t459;
    *(uint8_t*)0x7fff001fedcc = t460;
    *(uint8_t*)0x7fff001fedcb = t461;
    *(uint8_t*)0x7fff001fedca = t462;
    *(uint8_t*)0x7fff001fedc9 = t463;
    *(uint64_t*)0x7fff001fedc8 = v3313;

    // 0x142900d44: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t464;
    *(uint8_t*)0x7fff001fedbe = t465;
    *(uint8_t*)0x7fff001fedbd = t466;
    *(uint8_t*)0x7fff001fedbc = t467;
    *(uint8_t*)0x7fff001fedbb = t468;
    *(uint8_t*)0x7fff001fedba = t469;
    *(uint8_t*)0x7fff001fedb9 = t470;
    *(uint64_t*)0x7fff001fedb8 = v3328;

    // 0x142900d50: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t471;
    *(uint8_t*)0x7fff001fedae = t472;
    *(uint8_t*)0x7fff001fedad = t473;
    *(uint8_t*)0x7fff001fedac = t474;
    *(uint8_t*)0x7fff001fedab = t475;
    *(uint8_t*)0x7fff001fedaa = t476;
    *(uint8_t*)0x7fff001feda9 = t477;
    *(uint64_t*)0x7fff001feda8 = v3341;

    // 0x142900d5f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t478;
    *(uint8_t*)0x7fff001fed1e = t479;
    *(uint8_t*)0x7fff001fed1d = t480;
    *(uint8_t*)0x7fff001fed1c = t481;
    *(uint8_t*)0x7fff001fed1b = t482;
    *(uint8_t*)0x7fff001fed1a = t483;
    *(uint8_t*)0x7fff001fed19 = t484;
    *(uint64_t*)0x7fff001fed18 = v3354;

    // 0x142900d6e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t485;
    *(uint8_t*)0x7fff001fed26 = t486;
    *(uint8_t*)0x7fff001fed25 = t487;
    *(uint8_t*)0x7fff001fed24 = t488;
    *(uint8_t*)0x7fff001fed23 = t489;
    *(uint8_t*)0x7fff001fed22 = t490;
    *(uint8_t*)0x7fff001fed21 = t491;
    *(uint64_t*)0x7fff001fed20 = v3367;

    // 0x142900d7d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t492;
    *(uint8_t*)0x7fff001fedd6 = t493;
    *(uint8_t*)0x7fff001fedd5 = t494;
    *(uint8_t*)0x7fff001fedd4 = t495;
    *(uint8_t*)0x7fff001fedd3 = t496;
    *(uint8_t*)0x7fff001fedd2 = t497;
    *(uint8_t*)0x7fff001fedd1 = t498;
    *(uint64_t*)0x7fff001fedd0 = v3380;

    // 0x142900d89: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t499;
    *(uint8_t*)0x7fff001fed16 = t500;
    *(uint8_t*)0x7fff001fed15 = t501;
    *(uint8_t*)0x7fff001fed14 = t502;
    *(uint8_t*)0x7fff001fed13 = t503;
    *(uint8_t*)0x7fff001fed12 = t504;
    *(uint8_t*)0x7fff001fed11 = t505;
    *(uint64_t*)0x7fff001fed10 = v3393;

    // 0x142900d90: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001fed07 = t485;
    *(uint8_t*)0x7fff001fed06 = t486;
    *(uint8_t*)0x7fff001fed05 = t487;
    *(uint8_t*)0x7fff001fed04 = t488;
    *(uint8_t*)0x7fff001fed03 = t489;
    *(uint8_t*)0x7fff001fed02 = t490;
    *(uint8_t*)0x7fff001fed01 = t491;
    *(uint64_t*)0x7fff001fed00 = v3367;

    // 0x142900db0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x492d513fc514ceb2;

    // 0x142900db6: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3445;

    // 0x142900dc0: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3460;

    // 0x142900dc4: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3200;

    // 0x142900ea3: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x142900f59: mov r15d, ecx
    *(bytes<0>*)<sym> = t506;

    // 0x142900f5c: and r15d, edi
    *(bytes<0>*)<sym> = t507;

    // 0x142900f5f: mov r12d, edx
    *(bytes<0>*)<sym> = t508;

    // 0x142900f62: and r12d, edi
    *(bytes<0>*)<sym> = t509;

    // 0x142900f65: lea r13d, [rdx + 3]
    *(bytes<0>*)<sym> = t510;

    // 0x142900f69: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t511;
    *(uint8_t*)0x7fff001fed2e = t512;
    *(uint8_t*)0x7fff001fed2d = t513;
    *(uint8_t*)0x7fff001fed2c = t514;
    *(uint8_t*)0x7fff001fed2b = t515;
    *(uint8_t*)0x7fff001fed2a = t516;
    *(uint8_t*)0x7fff001fed29 = t517;
    *(uint64_t*)0x7fff001fed28 = v3609;

    // 0x142900f70: and r13d, edi
    *(bytes<0>*)<sym> = t518;

    // 0x142900f73: cmp r13d, r12d
    *(bytes<0>*)<sym> = t519;

    // 0x142900f76: adc ecx, 0
    *(bytes<0>*)<sym> = t520;

    // 0x142900f79: and ecx, edi
    *(bytes<0>*)<sym> = t521;

    // 0x142900f7b: cmp ecx, r15d
    *(bytes<0>*)<sym> = t522;

    // 0x142900f92: mov r13d, r15d
    *(bytes<0>*)<sym> = t523;

    // 0x142900fce: movzx ecx, r15b
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x14290109a: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v3326;

    // 0x1429010ab: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t526;
    *(uint8_t*)0x7fff001fed3e = t527;
    *(uint8_t*)0x7fff001fed3d = t528;
    *(uint8_t*)0x7fff001fed3c = t529;
    *(uint8_t*)0x7fff001fed3b = t530;
    *(uint8_t*)0x7fff001fed3a = t531;
    *(uint8_t*)0x7fff001fed39 = t532;
    *(uint64_t*)0x7fff001fed38 = v4419;

    // 0x1429010fc: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t533;
    *(uint8_t*)0x7fff001fed96 = t534;
    *(uint8_t*)0x7fff001fed95 = t535;
    *(uint8_t*)0x7fff001fed94 = t536;
    *(uint8_t*)0x7fff001fed93 = t537;
    *(uint8_t*)0x7fff001fed92 = t538;
    *(uint8_t*)0x7fff001fed91 = t539;
    *(uint64_t*)0x7fff001fed90 = v4154;

    // 0x142901135: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t540;
    *(uint8_t*)0x7fff001fed46 = t541;
    *(uint8_t*)0x7fff001fed45 = t542;
    *(uint8_t*)0x7fff001fed44 = t543;
    *(uint8_t*)0x7fff001fed43 = t544;
    *(uint8_t*)0x7fff001fed42 = t545;
    *(uint8_t*)0x7fff001fed41 = t546;
    *(uint64_t*)0x7fff001fed40 = v4591;

    // 0x14290117d: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4668;

    // 0x142901235: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t547;
    *(uint8_t*)0x7fff001fed6e = t548;
    *(uint8_t*)0x7fff001fed6d = t549;
    *(uint8_t*)0x7fff001fed6c = t550;
    *(uint8_t*)0x7fff001fed6b = t551;
    *(uint8_t*)0x7fff001fed6a = t552;
    *(uint8_t*)0x7fff001fed69 = t553;
    *(uint64_t*)0x7fff001fed68 = v4266;

    // 0x1429012ac: cmp r10, rax
    *(bytes<0>*)<sym> = t554;

    // 0x1429012b7: and eax, edx
    *(bytes<0>*)<sym> = t555;

    // 0x1429012b9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t556;
    *(uint8_t*)0x7fff001fee06 = t557;
    *(uint8_t*)0x7fff001fee05 = t558;
    *(uint8_t*)0x7fff001fee04 = t559;
    *(uint8_t*)0x7fff001fee03 = t560;
    *(uint8_t*)0x7fff001fee02 = t561;
    *(uint8_t*)0x7fff001fee01 = t562;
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
    *(uint8_t*)0x7fff001fed77 = t563;
    *(uint8_t*)0x7fff001fed76 = t564;
    *(uint8_t*)0x7fff001fed75 = t565;
    *(uint8_t*)0x7fff001fed74 = t566;
    *(uint8_t*)0x7fff001fed73 = t567;
    *(uint8_t*)0x7fff001fed72 = t568;
    *(uint8_t*)0x7fff001fed71 = t569;
    *(uint64_t*)0x7fff001fed70 = v6197;

    // 0x1429016a6: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t570;
    *(uint8_t*)0x7fff001fed7e = t571;
    *(uint8_t*)0x7fff001fed7d = t572;
    *(uint8_t*)0x7fff001fed7c = t573;
    *(uint8_t*)0x7fff001fed7b = t574;
    *(uint8_t*)0x7fff001fed7a = t575;
    *(uint8_t*)0x7fff001fed79 = t576;
    *(uint64_t*)0x7fff001fed78 = v6279;

    // 0x1429016dc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t577;
    *(uint8_t*)0x7fff001fedb6 = t578;
    *(uint8_t*)0x7fff001fedb5 = t579;
    *(uint8_t*)0x7fff001fedb4 = t580;
    *(uint8_t*)0x7fff001fedb3 = t581;
    *(uint8_t*)0x7fff001fedb2 = t582;
    *(uint8_t*)0x7fff001fedb1 = t583;
    *(uint64_t*)0x7fff001fedb0 = v6393;

    // 0x1429016f4: and r8d, eax
    *(bytes<0>*)<sym> = t584;

    // 0x1429016f7: and r8d, 1
    *(bytes<0>*)<sym> = t585;

    // 0x1429016fe: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t586;
    *(uint8_t*)0x7fff001fedc6 = t587;
    *(uint8_t*)0x7fff001fedc5 = t588;
    *(uint8_t*)0x7fff001fedc4 = t589;
    *(uint8_t*)0x7fff001fedc3 = t590;
    *(uint8_t*)0x7fff001fedc2 = t591;
    *(uint8_t*)0x7fff001fedc1 = t592;
    *(uint64_t*)0x7fff001fedc0 = v6451;

    // 0x142901702: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6391;

    // 0x14290170d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t593;
    *(uint8_t*)0x7fff001fee0e = t594;
    *(uint8_t*)0x7fff001fee0d = t595;
    *(uint8_t*)0x7fff001fee0c = t596;
    *(uint8_t*)0x7fff001fee0b = t597;
    *(uint8_t*)0x7fff001fee0a = t598;
    *(uint8_t*)0x7fff001fee09 = t599;
    *(uint64_t*)0x7fff001fee08 = v6484;

    // 0x142901714: mov ecx, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x14290171b: or ecx, edx
    *(bytes<0>*)<sym> = t601;

    // 0x14290171d: lea r11d, [rdi + rdx]
    *(bytes<0>*)<sym> = t602;

    // 0x142901724: sub r11d, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x142901736: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v6551;

    // 0x142901741: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6573;

    // 0x142901745: mov ebx, edx
    *(bytes<0>*)<sym> = t604;

    // 0x14290174c: and ebx, eax
    *(bytes<0>*)<sym> = t605;

    // 0x14290174e: mov ecx, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x142901751: and ecx, eax
    *(bytes<0>*)<sym> = t606;

    // 0x142901753: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = t607;
    *(uint8_t*)0x7fff001fede2 = t608;
    *(uint8_t*)0x7fff001fede1 = t609;
    *(uint32_t*)0x7fff001fede0 = v6608;

    // 0x142901756: and r8d, eax
    *(bytes<0>*)<sym> = t610;

    // 0x142901759: mov dword ptr [rbp - 0x8c], r8d
    *(uint8_t*)0x7fff001feda7 = t611;
    *(uint8_t*)0x7fff001feda6 = t612;
    *(uint8_t*)0x7fff001feda5 = t613;
    *(uint8_t*)0x7fff001feda4 = t614;
    *(uint32_t*)0x7fff001feda4 = v6623;

    // 0x142901760: and r11d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x14290176a: mov ecx, esi
    *(bytes<0>*)<sym> = t616;

    // 0x14290176c: and ecx, eax
    *(bytes<0>*)<sym> = t617;

    // 0x14290176e: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = t618;
    *(uint8_t*)0x7fff001fee2e = t619;
    *(uint8_t*)0x7fff001fee2d = t620;
    *(uint8_t*)0x7fff001fee2c = t621;
    *(uint32_t*)0x7fff001fee2c = v6658;

    // 0x142901778: mov r15d, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x14290177b: and r15d, eax
    *(bytes<0>*)<sym> = t623;

    // 0x14290177e: mov edi, esi
    *(bytes<0>*)<sym> = t616;

    // 0x142901780: or edi, r10d
    *(bytes<0>*)<sym> = t624;

    // 0x142901783: lea r9d, [rsi + r10]
    *(bytes<0>*)<sym> = t625;

    // 0x14290178a: sub ecx, edi
    *(bytes<0>*)<sym> = t626;

    // 0x14290178e: cmp ebx, r8d
    *(bytes<0>*)<sym> = t627;

    // 0x142901797: cmp r11d, r8d
    *(bytes<0>*)<sym> = t628;

    // 0x1429017a9: lea r8d, [rbx + rdx]
    *(bytes<0>*)<sym> = t629;

    // 0x1429017b2: sub ecx, r13d
    *(bytes<0>*)<sym> = t630;

    // 0x1429017b5: lea r14d, [rcx + rax]
    *(bytes<0>*)<sym> = t631;

    // 0x1429017c2: and ebx, r12d
    *(bytes<0>*)<sym> = t632;

    // 0x1429017cc: lea edx, [rax + r9]
    *(bytes<0>*)<sym> = t633;

    // 0x1429017d0: and edx, r12d
    *(bytes<0>*)<sym> = t634;

    // 0x1429017d3: cmp r15d, edx
    *(bytes<0>*)<sym> = t635;

    // 0x1429017da: add esi, eax
    *(bytes<0>*)<sym> = t636;

    // 0x1429017dc: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t637;

    // 0x1429017ef: cmp ebx, edx
    *(bytes<0>*)<sym> = t638;

    // 0x1429017f4: add edi, r13d
    *(bytes<0>*)<sym> = t639;

    // 0x1429017f7: neg edi
    *(bytes<0>*)<sym> = t640;

    // 0x1429017f9: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t641;

    // 0x14290180a: movzx edx, al
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x14290183b: cmp dword ptr [rbp - 0x50], eax
    *(bytes<0>*)<sym> = t644;

    // 0x142901857: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t645;
    *(uint8_t*)0x7fff001fedce = t646;
    *(uint8_t*)0x7fff001fedcd = t647;
    *(uint8_t*)0x7fff001fedcc = t648;
    *(uint8_t*)0x7fff001fedcb = t649;
    *(uint8_t*)0x7fff001fedca = t650;
    *(uint8_t*)0x7fff001fedc9 = t651;
    *(uint64_t*)0x7fff001fedc8 = v7010;

    // 0x14290185b: add ecx, esi
    *(bytes<0>*)<sym> = t652;

    // 0x14290186b: and edx, eax
    *(bytes<0>*)<sym> = t653;

    // 0x14290186d: add r9d, esi
    *(bytes<0>*)<sym> = t654;

    // 0x142901870: and r9d, eax
    *(bytes<0>*)<sym> = t655;

    // 0x142901873: cmp dword ptr [rbp - 4], r9d
    *(bytes<0>*)<sym> = t656;

    // 0x142901892: mov qword ptr [rdi + r11], rax
    *(uint64_t*)0x7fff001fed00 = v7089;

    // 0x142901896: add r10d, esi
    *(bytes<0>*)<sym> = t657;

    // 0x142901899: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t658;

    // 0x1429018ad: cmp edx, r9d
    *(bytes<0>*)<sym> = t659;

    // 0x1429018c9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t660;
    *(uint8_t*)0x7fff001fedbe = t661;
    *(uint8_t*)0x7fff001fedbd = t662;
    *(uint8_t*)0x7fff001fedbc = t663;
    *(uint8_t*)0x7fff001fedbb = t664;
    *(uint8_t*)0x7fff001fedba = t665;
    *(uint8_t*)0x7fff001fedb9 = t666;
    *(uint64_t*)0x7fff001fedb8 = v7154;

    // 0x1429018d4: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t660;
    *(uint8_t*)0x7fff001fee46 = t661;
    *(uint8_t*)0x7fff001fee45 = t662;
    *(uint8_t*)0x7fff001fee44 = t663;
    *(uint8_t*)0x7fff001fee43 = t664;
    *(uint8_t*)0x7fff001fee42 = t665;
    *(uint8_t*)0x7fff001fee41 = t666;
    *(uint64_t*)0x7fff001fee40 = v7154;

    // 0x1429018db: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t667;
    *(uint8_t*)0x7fff001fee4e = t668;
    *(uint8_t*)0x7fff001fee4d = t669;
    *(uint8_t*)0x7fff001fee4c = t670;
    *(uint8_t*)0x7fff001fee4b = t671;
    *(uint8_t*)0x7fff001fee4a = t672;
    *(uint8_t*)0x7fff001fee49 = t673;
    *(uint64_t*)0x7fff001fee48 = v7180;

    // 0x1429018e3: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t674;
    *(uint8_t*)0x7fff001fee76 = t675;
    *(uint8_t*)0x7fff001fee75 = t676;
    *(uint8_t*)0x7fff001fee74 = t677;
    *(uint8_t*)0x7fff001fee73 = t678;
    *(uint8_t*)0x7fff001fee72 = t679;
    *(uint8_t*)0x7fff001fee71 = t680;
    *(uint64_t*)0x7fff001fee70 = v7193;

    // 0x1429018eb: mov qword ptr [rdi + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v7206;

    // 0x142901905: movzx eax, sil
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x142901936: mov qword ptr [rdi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t683;
    *(uint8_t*)0x7fff001fef2e = t684;
    *(uint8_t*)0x7fff001fef2d = t685;
    *(uint8_t*)0x7fff001fef2c = t686;
    *(uint8_t*)0x7fff001fef2b = t687;
    *(uint8_t*)0x7fff001fef2a = t688;
    *(uint8_t*)0x7fff001fef29 = t689;
    *(uint64_t*)0x7fff001fef28 = v7317;

    // 0x142901962: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t690;
    *(uint8_t*)0x7fff001fee1e = t691;
    *(uint8_t*)0x7fff001fee1d = t692;
    *(uint8_t*)0x7fff001fee1c = t693;
    *(uint8_t*)0x7fff001fee1b = t694;
    *(uint8_t*)0x7fff001fee1a = t695;
    *(uint8_t*)0x7fff001fee19 = t696;
    *(uint64_t*)0x7fff001fee18 = v7346;

    // 0x1429019af: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t697;
    *(uint8_t*)0x7fff001fee0e = t698;
    *(uint8_t*)0x7fff001fee0d = t699;
    *(uint8_t*)0x7fff001fee0c = t700;
    *(uint8_t*)0x7fff001fee0b = t701;
    *(uint8_t*)0x7fff001fee0a = t702;
    *(uint8_t*)0x7fff001fee09 = t703;
    *(uint64_t*)0x7fff001fee08 = v7402;

    // 0x142901a26: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t704;
    *(uint8_t*)0x7fff001fedae = t705;
    *(uint8_t*)0x7fff001fedad = t706;
    *(uint8_t*)0x7fff001fedac = t707;
    *(uint8_t*)0x7fff001fedab = t708;
    *(uint8_t*)0x7fff001fedaa = t709;
    *(uint8_t*)0x7fff001feda9 = t710;
    *(uint64_t*)0x7fff001feda8 = v7527;

    // 0x142901af7: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t711;
    *(uint8_t*)0x7fff001fef3e = t712;
    *(uint8_t*)0x7fff001fef3d = t713;
    *(uint8_t*)0x7fff001fef3c = t714;
    *(uint8_t*)0x7fff001fef3b = t715;
    *(uint8_t*)0x7fff001fef3a = t716;
    *(uint8_t*)0x7fff001fef39 = t717;
    *(uint64_t*)0x7fff001fef38 = v7752;

    // 0x142901b1b: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t718;
    *(uint8_t*)0x7fff001fef46 = t719;
    *(uint8_t*)0x7fff001fef45 = t720;
    *(uint8_t*)0x7fff001fef44 = t721;
    *(uint8_t*)0x7fff001fef43 = t722;
    *(uint8_t*)0x7fff001fef42 = t723;
    *(uint8_t*)0x7fff001fef41 = t724;
    *(uint64_t*)0x7fff001fef40 = v7796;

    // 0x142901b35: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t725;
    *(uint8_t*)0x7fff001fef66 = t726;
    *(uint8_t*)0x7fff001fef65 = t727;
    *(uint8_t*)0x7fff001fef64 = t728;
    *(uint8_t*)0x7fff001fef63 = t729;
    *(uint8_t*)0x7fff001fef62 = t730;
    *(uint8_t*)0x7fff001fef61 = t731;
    *(uint64_t*)0x7fff001fef60 = v7829;

    // 0x142901b53: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t732;
    *(uint8_t*)0x7fff001fefb6 = t733;
    *(uint8_t*)0x7fff001fefb5 = t734;
    *(uint8_t*)0x7fff001fefb4 = t735;
    *(uint8_t*)0x7fff001fefb3 = t736;
    *(uint8_t*)0x7fff001fefb2 = t737;
    *(uint8_t*)0x7fff001fefb1 = t738;
    *(uint64_t*)0x7fff001fefb0 = v7864;

    // 0x142901baa: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7979;

    // 0x142901bc6: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8008;

    // 0x142900b51: push rbp
    *(uint8_t*)0x7fff001fee37 = t739;
    *(uint8_t*)0x7fff001fee36 = t740;
    *(uint8_t*)0x7fff001fee35 = t741;
    *(uint8_t*)0x7fff001fee34 = t742;
    *(uint8_t*)0x7fff001fee33 = t743;
    *(uint8_t*)0x7fff001fee32 = t744;
    *(uint8_t*)0x7fff001fee31 = t745;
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
    *(uint8_t*)0x7fff001fed87 = t746;
    *(uint8_t*)0x7fff001fed86 = t747;
    *(uint8_t*)0x7fff001fed85 = t748;
    *(uint8_t*)0x7fff001fed84 = t749;
    *(uint8_t*)0x7fff001fed83 = t750;
    *(uint8_t*)0x7fff001fed82 = t751;
    *(uint8_t*)0x7fff001fed81 = t752;
    *(uint64_t*)0x7fff001fed80 = v8673;

    // 0x142900d12: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t753;
    *(uint8_t*)0x7fff001fedb6 = t754;
    *(uint8_t*)0x7fff001fedb5 = t755;
    *(uint8_t*)0x7fff001fedb4 = t756;
    *(uint8_t*)0x7fff001fedb3 = t757;
    *(uint8_t*)0x7fff001fedb2 = t758;
    *(uint8_t*)0x7fff001fedb1 = t759;
    *(uint64_t*)0x7fff001fedb0 = v8692;

    // 0x142900d1b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t760;
    *(uint8_t*)0x7fff001fee0e = t761;
    *(uint8_t*)0x7fff001fee0d = t762;
    *(uint8_t*)0x7fff001fee0c = t763;
    *(uint8_t*)0x7fff001fee0b = t764;
    *(uint8_t*)0x7fff001fee0a = t765;
    *(uint8_t*)0x7fff001fee09 = t766;
    *(uint64_t*)0x7fff001fee08 = v8705;

    // 0x142900d24: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8718;

    // 0x142900d30: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t767;
    *(uint8_t*)0x7fff001fedce = t768;
    *(uint8_t*)0x7fff001fedcd = t769;
    *(uint8_t*)0x7fff001fedcc = t770;
    *(uint8_t*)0x7fff001fedcb = t771;
    *(uint8_t*)0x7fff001fedca = t772;
    *(uint8_t*)0x7fff001fedc9 = t773;
    *(uint64_t*)0x7fff001fedc8 = v8731;

    // 0x142900d44: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t774;
    *(uint8_t*)0x7fff001fedbe = t775;
    *(uint8_t*)0x7fff001fedbd = t776;
    *(uint8_t*)0x7fff001fedbc = t777;
    *(uint8_t*)0x7fff001fedbb = t778;
    *(uint8_t*)0x7fff001fedba = t779;
    *(uint8_t*)0x7fff001fedb9 = t780;
    *(uint64_t*)0x7fff001fedb8 = v8746;

    // 0x142900d50: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t781;
    *(uint8_t*)0x7fff001fedae = t782;
    *(uint8_t*)0x7fff001fedad = t783;
    *(uint8_t*)0x7fff001fedac = t784;
    *(uint8_t*)0x7fff001fedab = t785;
    *(uint8_t*)0x7fff001fedaa = t786;
    *(uint8_t*)0x7fff001feda9 = t787;
    *(uint64_t*)0x7fff001feda8 = v8759;

    // 0x142900d5f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t788;
    *(uint8_t*)0x7fff001fed1e = t789;
    *(uint8_t*)0x7fff001fed1d = t790;
    *(uint8_t*)0x7fff001fed1c = t791;
    *(uint8_t*)0x7fff001fed1b = t792;
    *(uint8_t*)0x7fff001fed1a = t793;
    *(uint8_t*)0x7fff001fed19 = t794;
    *(uint64_t*)0x7fff001fed18 = v8772;

    // 0x142900d6e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t795;
    *(uint8_t*)0x7fff001fed26 = t796;
    *(uint8_t*)0x7fff001fed25 = t797;
    *(uint8_t*)0x7fff001fed24 = t798;
    *(uint8_t*)0x7fff001fed23 = t799;
    *(uint8_t*)0x7fff001fed22 = t800;
    *(uint8_t*)0x7fff001fed21 = t801;
    *(uint64_t*)0x7fff001fed20 = v8785;

    // 0x142900d7d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t802;
    *(uint8_t*)0x7fff001fedd6 = t803;
    *(uint8_t*)0x7fff001fedd5 = t804;
    *(uint8_t*)0x7fff001fedd4 = t805;
    *(uint8_t*)0x7fff001fedd3 = t806;
    *(uint8_t*)0x7fff001fedd2 = t807;
    *(uint8_t*)0x7fff001fedd1 = t808;
    *(uint64_t*)0x7fff001fedd0 = v8798;

    // 0x142900d89: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t809;
    *(uint8_t*)0x7fff001fed16 = t810;
    *(uint8_t*)0x7fff001fed15 = t811;
    *(uint8_t*)0x7fff001fed14 = t812;
    *(uint8_t*)0x7fff001fed13 = t813;
    *(uint8_t*)0x7fff001fed12 = t814;
    *(uint8_t*)0x7fff001fed11 = t815;
    *(uint64_t*)0x7fff001fed10 = v8811;

    // 0x142900d90: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001fed07 = t795;
    *(uint8_t*)0x7fff001fed06 = t796;
    *(uint8_t*)0x7fff001fed05 = t797;
    *(uint8_t*)0x7fff001fed04 = t798;
    *(uint8_t*)0x7fff001fed03 = t799;
    *(uint8_t*)0x7fff001fed02 = t800;
    *(uint8_t*)0x7fff001fed01 = t801;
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
    *(uint8_t*)0x7fff001fed77 = t816;
    *(uint8_t*)0x7fff001fed76 = t817;
    *(uint8_t*)0x7fff001fed75 = t818;
    *(uint8_t*)0x7fff001fed74 = t819;
    *(uint8_t*)0x7fff001fed73 = t820;
    *(uint8_t*)0x7fff001fed72 = t821;
    *(uint8_t*)0x7fff001fed71 = t822;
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
    *(uint8_t*)0x7fff001fee0f = t823;
    *(uint8_t*)0x7fff001fee0e = t824;
    *(uint8_t*)0x7fff001fee0d = t825;
    *(uint8_t*)0x7fff001fee0c = t826;
    *(uint8_t*)0x7fff001fee0b = t827;
    *(uint8_t*)0x7fff001fee0a = t828;
    *(uint8_t*)0x7fff001fee09 = t829;
    *(uint64_t*)0x7fff001fee08 = v11888;

    // 0x14290171b: or ecx, edx
    *(bytes<0>*)<sym> = t830;

    // 0x14290171d: lea r11d, [rdi + rdx]
    *(bytes<0>*)<sym> = t830;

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
    *(bytes<0>*)<sym> = t830;

    // 0x14290174c: and ebx, eax
    *(bytes<0>*)<sym> = t831;

    // 0x142901753: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x142901756: and r8d, eax
    *(bytes<0>*)<sym> = t832;

    // 0x142901759: mov dword ptr [rbp - 0x8c], r8d
    *(uint8_t*)0x7fff001feda7 = t833;
    *(uint8_t*)0x7fff001feda6 = t834;
    *(uint8_t*)0x7fff001feda5 = t835;
    *(uint8_t*)0x7fff001feda4 = t836;
    *(uint32_t*)0x7fff001feda4 = v12023;

    // 0x14290176e: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x142901778: mov r15d, r10d
    *(bytes<0>*)<sym> = t837;

    // 0x14290177b: and r15d, eax
    *(bytes<0>*)<sym> = t838;

    // 0x142901780: or edi, r10d
    *(bytes<0>*)<sym> = t837;

    // 0x142901783: lea r9d, [rsi + r10]
    *(bytes<0>*)<sym> = t837;

    // 0x14290178e: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142901797: cmp r11d, r8d
    *(bytes<0>*)<sym> = t839;

    // 0x1429017a9: lea r8d, [rbx + rdx]
    *(bytes<0>*)<sym> = t840;

    // 0x1429017b2: sub ecx, r13d
    *(bytes<0>*)<sym> = t841;

    // 0x1429017c2: and ebx, r12d
    *(bytes<0>*)<sym> = t842;

    // 0x1429017d0: and edx, r12d
    *(bytes<0>*)<sym> = t843;

    // 0x1429017d3: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429017dc: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429017ef: cmp ebx, edx
    *(bytes<0>*)<sym> = t844;

    // 0x1429017f4: add edi, r13d
    *(bytes<0>*)<sym> = t845;

    // 0x1429017f7: neg edi
    *(bytes<0>*)<sym> = t846;

    // 0x1429017f9: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t847;

    // 0x14290180a: movzx edx, al
    *(bytes<0>*)<sym> = t848;
    *(bytes<0>*)<sym> = t849;

    // 0x14290183b: cmp dword ptr [rbp - 0x50], eax
    *(bytes<0>*)<sym> = t839;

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
    *(bytes<0>*)<sym> = t850;

    // 0x14290186b: and edx, eax
    *(bytes<0>*)<sym> = t851;

    // 0x14290186d: add r9d, esi
    *(bytes<0>*)<sym> = t852;

    // 0x142901870: and r9d, eax
    *(bytes<0>*)<sym> = t853;

    // 0x142901873: cmp dword ptr [rbp - 4], r9d
    *(bytes<0>*)<sym> = t854;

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
    *(bytes<0>*)<sym> = t855;

    // 0x142901899: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t856;

    // 0x1429018ad: cmp edx, r9d
    *(bytes<0>*)<sym> = t857;

    // 0x1429018c9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t858;
    *(uint8_t*)0x7fff001fedbe = t859;
    *(uint8_t*)0x7fff001fedbd = t860;
    *(uint8_t*)0x7fff001fedbc = t861;
    *(uint8_t*)0x7fff001fedbb = t862;
    *(uint8_t*)0x7fff001fedba = t863;
    *(uint8_t*)0x7fff001fedb9 = t864;
    *(uint64_t*)0x7fff001fedb8 = v12546;

    // 0x1429018d4: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t858;
    *(uint8_t*)0x7fff001fee46 = t859;
    *(uint8_t*)0x7fff001fee45 = t860;
    *(uint8_t*)0x7fff001fee44 = t861;
    *(uint8_t*)0x7fff001fee43 = t862;
    *(uint8_t*)0x7fff001fee42 = t863;
    *(uint8_t*)0x7fff001fee41 = t864;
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
    *(uint8_t*)0x7fff001fee77 = t865;
    *(uint8_t*)0x7fff001fee76 = t866;
    *(uint8_t*)0x7fff001fee75 = t867;
    *(uint8_t*)0x7fff001fee74 = t868;
    *(uint8_t*)0x7fff001fee73 = t869;
    *(uint8_t*)0x7fff001fee72 = t870;
    *(uint8_t*)0x7fff001fee71 = t871;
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
    *(bytes<0>*)<sym> = t872;
    *(bytes<0>*)<sym> = t873;

    // 0x142901936: mov qword ptr [rdi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t874;
    *(uint8_t*)0x7fff001fef2e = t875;
    *(uint8_t*)0x7fff001fef2d = t876;
    *(uint8_t*)0x7fff001fef2c = t877;
    *(uint8_t*)0x7fff001fef2b = t878;
    *(uint8_t*)0x7fff001fef2a = t879;
    *(uint8_t*)0x7fff001fef29 = t880;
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
    *(uint8_t*)0x7fff001fedaf = t881;
    *(uint8_t*)0x7fff001fedae = t882;
    *(uint8_t*)0x7fff001fedad = t883;
    *(uint8_t*)0x7fff001fedac = t884;
    *(uint8_t*)0x7fff001fedab = t885;
    *(uint8_t*)0x7fff001fedaa = t886;
    *(uint8_t*)0x7fff001feda9 = t887;
    *(uint64_t*)0x7fff001feda8 = v12919;

    // 0x142901af7: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t888;
    *(uint8_t*)0x7fff001fef3e = t889;
    *(uint8_t*)0x7fff001fef3d = t890;
    *(uint8_t*)0x7fff001fef3c = t891;
    *(uint8_t*)0x7fff001fef3b = t892;
    *(uint8_t*)0x7fff001fef3a = t893;
    *(uint8_t*)0x7fff001fef39 = t894;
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
    *(uint8_t*)0x7fff001fef67 = t895;
    *(uint8_t*)0x7fff001fef66 = t896;
    *(uint8_t*)0x7fff001fef65 = t897;
    *(uint8_t*)0x7fff001fef64 = t898;
    *(uint8_t*)0x7fff001fef63 = t899;
    *(uint8_t*)0x7fff001fef62 = t900;
    *(uint8_t*)0x7fff001fef61 = t901;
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
    *(uint8_t*)0x7fff001fefdf = t902;
    *(uint8_t*)0x7fff001fefde = t903;
    *(uint8_t*)0x7fff001fefdd = t904;
    *(uint8_t*)0x7fff001fefdc = t905;
    *(uint8_t*)0x7fff001fefdb = t906;
    *(uint8_t*)0x7fff001fefda = t907;
    *(uint8_t*)0x7fff001fefd9 = t908;
    *(uint64_t*)0x7fff001fefd8 = v13371;

    // 0x142901bc6: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t909;
    *(uint8_t*)0x7fff001fefe6 = t910;
    *(uint8_t*)0x7fff001fefe5 = t911;
    *(uint8_t*)0x7fff001fefe4 = t912;
    *(uint8_t*)0x7fff001fefe3 = t913;
    *(uint8_t*)0x7fff001fefe2 = t914;
    *(uint8_t*)0x7fff001fefe1 = t915;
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
    *(uint8_t*)0x7fff001feff7 = t916;
    *(uint8_t*)0x7fff001feff6 = t917;
    *(uint8_t*)0x7fff001feff5 = t918;
    *(uint8_t*)0x7fff001feff4 = t919;
    *(uint8_t*)0x7fff001feff3 = t920;
    *(uint8_t*)0x7fff001feff2 = t921;
    *(uint8_t*)0x7fff001feff1 = t922;
    *(uint64_t*)0x7fff001feff0 = v13605;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t923;
    *(uint8_t*)0x7fff001fefee = t924;
    *(uint8_t*)0x7fff001fefed = t925;
    *(uint8_t*)0x7fff001fefec = t926;
    *(uint8_t*)0x7fff001fefeb = t927;
    *(uint8_t*)0x7fff001fefea = t928;
    *(uint8_t*)0x7fff001fefe9 = t929;
    *(uint64_t*)0x7fff001fefe8 = v13613;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t930;
    *(uint8_t*)0x7fff001fefe6 = t931;
    *(uint8_t*)0x7fff001fefe5 = t932;
    *(uint8_t*)0x7fff001fefe4 = t933;
    *(uint8_t*)0x7fff001fefe3 = t934;
    *(uint8_t*)0x7fff001fefe2 = t935;
    *(uint8_t*)0x7fff001fefe1 = t936;
    *(uint64_t*)0x7fff001fefe0 = v13645;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t937;
    *(uint8_t*)0x7fff001fefde = t938;
    *(uint8_t*)0x7fff001fefdd = t939;
    *(uint8_t*)0x7fff001fefdc = t940;
    *(uint8_t*)0x7fff001fefdb = t941;
    *(uint8_t*)0x7fff001fefda = t942;
    *(uint8_t*)0x7fff001fefd9 = t943;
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
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;
```
