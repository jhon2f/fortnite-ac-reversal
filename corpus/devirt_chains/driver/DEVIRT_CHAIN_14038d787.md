# Devirtualized pseudocode — chain driver_14038d787

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038d787` |
| seed | `0xd968554d0c6ff34a` |
| insns_emulated | `3929` |
| expected_insns | `1380` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25936` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1329 |
| raw mem_writes | 6238 |
| stmts after lifting | 2747 |
| constant-only writes before fold | 1319 |
| constant-only writes after fold  | 1319 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 732 |
| CSE duplicate RHS avoided | 103 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25938
```

## CSE common sub-expressions

```
    t1 = (v3568 ^ v3564)
    t2 = (v3570 * v3564)
    t3 = (v3581 >> 0x3c)
    t4 = (v3590 >> 0x20)
    t5 = (v3592 >> (zext<64>(extract<7:0>(v3583)) & 0x3f))
    t6 = (v3599 ^ v3577)
    t7 = (v3006 ^ v3613)
    t8 = (v3615 * v3613)
    t9 = (v3626 >> 0x3c)
   t10 = (v3635 >> 0x20)
   t11 = (v3637 >> (zext<64>(extract<7:0>(v3628)) & 0x3f))
   t12 = (v3606 * v3564)
   t13 = (v3644 ^ v3622)
   t14 = (v3655 * v3613)
   t15 = (v3651 ^ v3662)
   t16 = concat(0x0, ((v3696 == 1) ? 0x1 : 0x0))
   t17 = (v3719 ^ v3704)
   t18 = (v3721 * v3704)
   t19 = (v3732 >> 0x3c)
   t20 = (v3741 >> 0x20)
   t21 = (v3743 >> (zext<64>(extract<7:0>(v3734)) & 0x3f))
   t22 = (v3750 ^ v3728)
   t23 = (v3757 * v3704)
   t24 = (v3764 ^ v3662)
   t25 = concat(extract<63:8>(v3566), ((v3783 == 1) ? 0x1 : 0x0))
   t26 = (v3800 ^ v3798)
   t27 = (v3802 * v3798)
   t28 = (v3813 >> 0x3c)
   t29 = (v3822 >> 0x20)
   t30 = (v3824 >> (zext<64>(extract<7:0>(v3815)) & 0x3f))
   t31 = (v3831 ^ v3809)
   t32 = (v3838 * v3798)
   t33 = (v3845 ^ v3662)
   t34 = zext<?>(v3856)
   t35 = concat(extract<63:8>(v3857), (((v3783 == 1) ? 0x1 : 0x0) & ((v3696 == 1) ? 0x1 : 0x0)))
   t36 = concat(0x0, ((v3881 == 1) ? 0x1 : 0x0))
   t37 = (v3896 ^ v3892)
   t38 = (v3898 * v3892)
   t39 = (v3909 >> 0x3c)
   t40 = (v3918 >> 0x20)
   t41 = (v3920 >> (zext<64>(extract<7:0>(v3911)) & 0x3f))
   t42 = (v3927 ^ v3905)
   t43 = (v3934 * v3892)
   t44 = (v3947 ^ v3945)
   t45 = (v3949 * v3945)
   t46 = (v3960 >> 0x3c)
   t47 = (v3969 >> 0x20)
   t48 = (v3971 >> (zext<64>(extract<7:0>(v3962)) & 0x3f))
   t49 = (v3978 ^ v3956)
   t50 = (v3985 * v3945)
   t51 = (v3992 ^ v3941)
   t52 = (v4005 ^ v4003)
   t53 = (v4007 * v4003)
   t54 = (v4018 >> 0x3c)
   t55 = (v4038 >> 0x20)
   t56 = (v4040 >> (zext<64>(extract<7:0>(v4020)) & 0x3f))
   t57 = (v4054 ^ v3996)
   t58 = (v4047 ^ v4014)
   t59 = (v4063 * v4003)
   t60 = (v4070 ^ v3941)
   t61 = (v4081 ^ v4074)
   t62 = zext<?>(v4091)
   t63 = zext<?>(v4101)
   t64 = (v4083 | v4056)
   t65 = concat(0x0, ((v4121 == 1) ? 0x1 : 0x0))
   t66 = (v3894 ^ v4132)
   t67 = (v4134 * v4132)
   t68 = (v4145 >> 0x3c)
   t69 = (v4154 >> 0x20)
   t70 = (v4156 >> (zext<64>(extract<7:0>(v4147)) & 0x3f))
   t71 = (v4163 ^ v4141)
   t72 = (v4170 * v4132)
   t73 = (v4177 ^ v3941)
   t74 = concat(0x0, ((v4196 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4213)
   t76 = zext<?>(v4216)
   t77 = zext<?>(v4224)
   t78 = (v4260 * v4225)
   t79 = (v4252 + v4262)
   t80 = (v4408 * v4266)
   t81 = (v4440 + v4459)
   t82 = (v4598 * v4266)
   t83 = (v4606 - v4578)
   t84 = (v4620 + v4618)
   t85 = (v5533 ^ v5529)
   t86 = (v5535 * v5529)
   t87 = (v5546 >> 0x3c)
   t88 = (v5555 >> 0x20)
   t89 = (v5557 >> (zext<64>(extract<7:0>(v5548)) & 0x3f))
   t90 = (v5564 ^ v5542)
   t91 = (v5604 * v5529)
   t92 = (v5617 ^ v5615)
   t93 = (v5619 * v5615)
   t94 = (v5630 >> 0x3c)
   t95 = (v5639 >> 0x20)
   t96 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t97 = (v5648 ^ v5626)
   t98 = (v5655 * v5615)
   t99 = (v5662 ^ v5611)
  t100 = (v5675 ^ v5673)
  t101 = (v5677 * v5673)
  t102 = (v5688 >> 0x3c)
  t103 = (v5697 >> 0x20)
  t104 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
  t105 = (v5713 ^ v5666)
  t106 = (v5706 ^ v5684)
  t107 = (v5722 * v5673)
  t108 = (v5729 ^ v5611)
  t109 = (v5740 ^ v5733)
  t110 = (v5742 | v5715)
  t111 = (v5758 ^ v5756)
  t112 = (v5760 * v5756)
  t113 = (v5771 >> 0x3c)
  t114 = (v5780 >> 0x20)
  t115 = (v5782 >> (zext<64>(extract<7:0>(v5773)) & 0x3f))
  t116 = (v5789 ^ v5767)
  t117 = (v5796 * v5756)
  t118 = (v5803 ^ v5611)
  t119 = (v5814 ^ v5807)
  t120 = (v5816 | v5749)
  t121 = concat(0x0, ((v5870 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v5876)
  t123 = (v5899 ^ v5897)
  t124 = (v5901 * v5897)
  t125 = (v5912 >> 0x3c)
  t126 = (v5921 >> 0x20)
  t127 = (v5923 >> (zext<64>(extract<7:0>(v5914)) & 0x3f))
  t128 = (v5930 ^ v5908)
  t129 = (v5937 * v5897)
  t130 = (v5944 ^ v5611)
  t131 = (v5974 - v5966)
  t132 = (v5984 + v5976)
  t133 = (v5996 ^ v5994)
  t134 = (v5998 * v5994)
  t135 = (v6009 >> 0x3c)
  t136 = (v6018 >> 0x20)
  t137 = (v6020 >> (zext<64>(extract<7:0>(v6011)) & 0x3f))
  t138 = (v5986 * v5884)
  t139 = (v6034 + v5966)
  t140 = (v6027 ^ v6005)
  t141 = (v6046 * v5994)
  t142 = (v6059 ^ v6057)
  t143 = (v6061 * v6057)
  t144 = (v6072 >> 0x3c)
  t145 = (v6081 >> 0x20)
  t146 = (v6083 >> (zext<64>(extract<7:0>(v6074)) & 0x3f))
  t147 = (v6090 ^ v6068)
  t148 = (v6097 * v6057)
  t149 = (v6053 ^ v6104)
  t150 = (v6117 ^ v6115)
  t151 = (v6119 * v6115)
  t152 = (v6130 >> 0x3c)
  t153 = (v6139 >> 0x20)
  t154 = (v6141 >> (zext<64>(extract<7:0>(v6132)) & 0x3f))
  t155 = (v6155 ^ v6108)
  t156 = (v6148 ^ v6126)
  t157 = (v6164 * v6115)
  t158 = (v6171 ^ v6104)
  t159 = (v6182 ^ v6175)
  t160 = (v6184 | v6157)
  t161 = (v6200 ^ v6198)
  t162 = (v6202 * v6198)
  t163 = (v6213 >> 0x3c)
  t164 = (v6222 >> 0x20)
  t165 = (v6224 >> (zext<64>(extract<7:0>(v6215)) & 0x3f))
  t166 = (v6231 ^ v6209)
  t167 = (v6238 * v6198)
  t168 = (v6245 ^ v6104)
  t169 = (v6256 ^ v6249)
  t170 = (v6289 - v6038)
  t171 = (v6258 | v6191)
  t172 = concat(0x0, ((v6321 == 1) ? 0x1 : 0x0))
  t173 = (v6338 ^ v6336)
  t174 = (v6340 * v6336)
  t175 = (v6351 >> 0x3c)
  t176 = (v6360 >> 0x20)
  t177 = (v6362 >> (zext<64>(extract<7:0>(v6353)) & 0x3f))
  t178 = (v6369 ^ v6347)
  t179 = (v6376 * v6336)
  t180 = (v6383 ^ v6104)
  t181 = (v6387 - v6038)
  t182 = (v6410 + v6402)
  t183 = (v6717 - v6709)
  t184 = (v6779 - v6771)
  t185 = (v6038 + v2792)
  t186 = (v6821 + v6813)
  t187 = (v6986 * v6988)
  t188 = (v6966 - v6990)
  t189 = (v7002 + v6994)
  t190 = (v6978 - v7018)
  t191 = concat(0x0, (((v4196 == 1) ? 0x1 : 0x0) & v4129))
  t192 = concat(extract<63:8>(v3566), (((v3783 == 1) ? 0x1 : 0x0) & v3889))
  t193 = concat(extract<63:8>(v3566), ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))
  t194 = zext<?>(v7138)
  t195 = concat(0x0, ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0))))
  t196 = concat(extract<63:8>(v7148), (extract<7:0>((v7131 + v7087)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))))
  t197 = -(v7077)
  t198 = concat(extract<63:8>(v3566), (((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0))
  t199 = concat(extract<63:8>(v3566), ((((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0) - zext<?>(v7198)))
  t200 = concat(extract<63:8>(v3566), (((((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0) - zext<?>(v7198)) << 0x5))
  t201 = concat(extract<63:8>(v7148), ((extract<7:0>((v7131 + v7087)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))) & 0x1f))
  t202 = concat(extract<63:8>(v7148), (((extract<7:0>((v7131 + v7087)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0) - zext<?>(v7198)) << 0x5)))
  t203 = (v7235 & v7233)
  t204 = zext<?>(v7245)
  t205 = (v7246 | v7237)
  t206 = (v7255 * v7248)
  t207 = (v7261 + v7257)
  t208 = (v7302 - v7304)
  t209 = (v7314 * v7306)
  t210 = (v7304 + v7316)
  t211 = (v7322 - v7329)
  t212 = (v7345 + v7337)
  t213 = (v7306 - v7359)
  t214 = zext<?>(v7393)
  t215 = zext<?>(v7396)
  t216 = zext<?>(v7404)
  t217 = zext<?>(v7407)
  t218 = zext<?>(v7415)
  t219 = zext<?>(v7424)
  t220 = zext<?>(v7427)
  t221 = zext<?>(v7435)
  t222 = zext<?>(v7444)
  t223 = zext<?>(v7447)
  t224 = zext<?>(v7456)
  t225 = (v7464 >> 0x1c)
  t226 = zext<?>(v7473)
  t227 = zext<?>(v7476)
  t228 = (v7484 >> 0x1b)
  t229 = zext<?>(v7493)
  t230 = concat(0x0, (((~(v7510) & ~(v7514)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v7526)
  t232 = zext<?>(v7537)
  t233 = zext<?>(v7546)
  t234 = (v7547 << 0x1c)
  t235 = (v7457 | v7557)
  t236 = zext<?>(v7571)
  t237 = (v7579 >> 0x38)
  t238 = (v7300 >> 0x37)
  t239 = concat(extract<63:8>(v7588), (extract<7:0>(v7588) & 0xfe))
  t240 = zext<?>(v7602)
  t241 = zext<?>(v7610)
  t242 = zext<?>(v7619)
  t243 = concat(extract<63:8>(v7620), ((v7633 == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, ((((~(v7510) & ~(v7514)) == 1) ? 0x1 : 0x0) & ((v7633 == 1) ? 0x1 : 0x0)))
  t245 = concat(extract<63:8>(v7572), (((~(v7646) & ~(v7650)) == 1) ? 0x1 : 0x0))
  t246 = concat(extract<63:8>(v7572), ((((~(v7646) & ~(v7650)) == 1) ? 0x1 : 0x0) | ((((~(v7510) & ~(v7514)) == 1) ? 0x1 : 0x0) & ((v7633 == 1) ? 0x1 : 0x0))))
  t247 = concat(extract<63:8>(v7572), (((((~(v7646) & ~(v7650)) == 1) ? 0x1 : 0x0) | ((((~(v7510) & ~(v7514)) == 1) ? 0x1 : 0x0) & ((v7633 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7588) & 0xfe)))
  t248 = concat(extract<63:8>(v7581), (extract<7:0>(v7581) + zext<?>(v7670)))
  t249 = concat(extract<63:8>(v7581), ((extract<7:0>(v7581) + zext<?>(v7670)) - (((((~(v7646) & ~(v7650)) == 1) ? 0x1 : 0x0) | ((((~(v7510) & ~(v7514)) == 1) ? 0x1 : 0x0) & ((v7633 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7588) & 0xfe))))
  t250 = concat(extract<63:8>(v7581), (((extract<7:0>(v7581) + zext<?>(v7670)) - (((((~(v7646) & ~(v7650)) == 1) ? 0x1 : 0x0) | ((((~(v7510) & ~(v7514)) == 1) ? 0x1 : 0x0) & ((v7633 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7588) & 0xfe))) + 0x7f))
  t251 = zext<?>(v7701)
  t252 = (v7702 << 0x38)
  t253 = (v7564 & v7711)
  t254 = (v7713 | v7704)
  t255 = (v7738 - v7383)
  t256 = zext<?>(v7832)
  t257 = zext<?>(v7840)
  t258 = zext<?>(v7884)
  t259 = (v7917 >> 0x17)
  t260 = zext<?>(v7928)
  t261 = zext<?>(v7931)
  t262 = concat(0x0, (((~(v7948) & ~(v7952)) == 1) ? 0x1 : 0x0))
  t263 = concat(0x0, (((~(v7965) & ~(v7969)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v7973)
  t265 = zext<?>(v7984)
  t266 = zext<?>(v7992)
  t267 = zext<?>(v8001)
  t268 = zext<?>(v8010)
  t269 = (v8002 << 0x17)
  t270 = (v8032 >> 0x2e)
  t271 = zext<?>(v8054)
  t272 = concat(0x0, (((~(v8071) & ~(v8075)) == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v8079)
  t274 = concat(0x0, ((v8100 == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v8104)
  t276 = zext<?>(v8112)
  t277 = concat(0x0, (((~(v8129) & ~(v8133)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v8137)
  t279 = zext<?>(v8146)
  t280 = concat(0x0, ((v8167 == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v8171)
  t282 = zext<?>(v8179)
  t283 = zext<?>(v8187)
  t284 = zext<?>(v8196)
  t285 = zext<?>(v8205)
  t286 = zext<?>(v8214)
  t287 = (v8223 & v8025)
  t288 = (v8215 << 0x2e)
  t289 = (v8225 | v8232)
  t290 = (v8034 - v8239)
  t291 = (v8291 * v8300)
  t292 = (v8316 - v8239)
  t293 = (v8323 - v8312)
  t294 = (v8339 + v8331)
  t295 = (v8300 - v8312)
  t296 = (v8312 + v8239)
  t297 = (v8400 - v8402)
  t298 = (v8439 + v8402)
  t299 = zext<?>(v8518)
  t300 = (v8553 >> 0x1e)
  t301 = zext<?>(v8562)
  t302 = zext<?>(v8565)
  t303 = concat(0x0, (((~(v8582) & ~(v8586)) == 1) ? 0x1 : 0x0))
  t304 = concat(0x0, (((~(v8601) & ~(v8605)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v8609)
  t306 = zext<?>(v8620)
  t307 = zext<?>(v8628)
  t308 = zext<?>(v8637)
  t309 = zext<?>(v8646)
  t310 = (v8638 << 0x1e)
  t311 = (v8677 >> 0x3c)
  t312 = concat(0x0, extract<7:0>(v8679))
  t313 = concat(0x0, (((~(v8697) & ~(v8701)) == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v8705)
  t315 = concat(extract<63:8>(v8706), ((v8719 == 1) ? 0x1 : 0x0))
  t316 = concat(0x0, ((((~(v8582) & ~(v8586)) == 1) ? 0x1 : 0x0) & ((v8719 == 1) ? 0x1 : 0x0)))
  t317 = concat(0x0, (((((~(v8582) & ~(v8586)) == 1) ? 0x1 : 0x0) & ((v8719 == 1) ? 0x1 : 0x0)) | (((~(v8697) & ~(v8701)) == 1) ? 0x1 : 0x0)))
  t318 = concat(extract<63:8>(v8706), (((~(v8739) & ~(v8743)) == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v8747)
  t320 = zext<?>(v8756)
  t321 = concat(extract<63:8>(v8621), ((v8770 == 1) ? 0x1 : 0x0))
  t322 = concat(0x0, (extract<7:0>(v8679) + (((((~(v8582) & ~(v8586)) == 1) ? 0x1 : 0x0) & ((v8719 == 1) ? 0x1 : 0x0)) | (((~(v8697) & ~(v8701)) == 1) ? 0x1 : 0x0))))
  t323 = concat(0x0, ((((~(v8601) & ~(v8605)) == 1) ? 0x1 : 0x0) & ((v8770 == 1) ? 0x1 : 0x0)))
  t324 = concat(0x0, (((((~(v8601) & ~(v8605)) == 1) ? 0x1 : 0x0) & ((v8770 == 1) ? 0x1 : 0x0)) | (((~(v8739) & ~(v8743)) == 1) ? 0x1 : 0x0)))
  t325 = concat(0x0, ((((((~(v8601) & ~(v8605)) == 1) ? 0x1 : 0x0) & ((v8770 == 1) ? 0x1 : 0x0)) | (((~(v8739) & ~(v8743)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8679)))
  t326 = concat(0x0, ((extract<7:0>(v8679) + (((((~(v8582) & ~(v8586)) == 1) ? 0x1 : 0x0) & ((v8719 == 1) ? 0x1 : 0x0)) | (((~(v8697) & ~(v8701)) == 1) ? 0x1 : 0x0))) - ((((((~(v8601) & ~(v8605)) == 1) ? 0x1 : 0x0) & ((v8770 == 1) ? 0x1 : 0x0)) | (((~(v8739) & ~(v8743)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8679))))
  t327 = (v8820 & v8661)
  t328 = zext<?>(v8830)
  t329 = (v8831 << 0x3c)
  t330 = (v8822 | v8833)
  t331 = (v8239 - v8840)
  t332 = (v8855 + v8840)
  t333 = (v8883 - v8859)
  t334 = (v8876 * v8885)
  t335 = -(v8859)
  t336 = (v8859 + v8893)
  t337 = (v9232 - v8893)
  t338 = (v9250 - v8893)
  t339 = concat(extract<63:8>(v9371), (v4090 & v3889))
  t340 = zext<?>(v9392)
  t341 = (v9393 | v9384)
  t342 = (v9402 * v9395)
  t343 = (v9461 - v9459)
  t344 = (v9473 + v9459)
  t345 = (v9496 - v9498)
  t346 = (v9508 + v9498)
  t347 = (v9550 * v9552)
  t348 = (v9558 - v9554)
  t349 = (v9574 + v9566)
  t350 = (v9598 - v9590)
  t351 = -(v9616)
  t352 = (v9697 - v9699)
  t353 = (v9699 + v2792)
  t354 = (v9719 + v9717)
  t355 = (v9783 * v9552)
  t356 = (v9777 - v9785)
  t357 = (v9797 + v9789)
  t358 = (v9819 + v9811)
  t359 = (v9841 + v9833)
  t360 = (v9855 + v9781)
  t361 = (v9875 + v9785)
  t362 = (v9923 + v9915)
  t363 = (v9925 + v6906)
  t364 = (v10107 * v10105)
  t365 = (v10113 >> 0x20)
  t366 = (v10122 >> 0x3c)
  t367 = (v10115 >> (zext<64>(extract<7:0>(v10124)) & 0x3f))
  t368 = (v10131 ^ v10109)
  t369 = (v10140 * v10105)
  t370 = (v10147 ^ v10101)
  t371 = (v10103 << 0x30)
  t372 = (v10158 | v9997)
  t373 = (v10172 * v10151)
  t374 = -(v10174)
  t375 = (v10190 * v10151)
  t376 = (v10196 ^ v10101)
  t377 = (v10198 ^ v10192)
  t378 = (v10212 * v10151)
  t379 = (v10218 - v10214)
  t380 = extract<63:56>(v2048)
  t381 = extract<55:48>(v2048)
  t382 = extract<47:40>(v2048)
  t383 = extract<39:32>(v2048)
  t384 = extract<31:24>(v2048)
  t385 = extract<23:16>(v2048)
  t386 = extract<15:8>(v2048)
  t387 = extract<63:56>(v2050)
  t388 = extract<55:48>(v2050)
  t389 = extract<47:40>(v2050)
  t390 = extract<39:32>(v2050)
  t391 = extract<31:24>(v2050)
  t392 = extract<23:16>(v2050)
  t393 = extract<15:8>(v2050)
  t394 = extract<63:56>(v2054)
  t395 = extract<55:48>(v2054)
  t396 = extract<47:40>(v2054)
  t397 = extract<39:32>(v2054)
  t398 = extract<31:24>(v2054)
  t399 = extract<23:16>(v2054)
  t400 = extract<15:8>(v2054)
  t401 = extract<63:56>(v2058)
  t402 = extract<55:48>(v2058)
  t403 = extract<47:40>(v2058)
  t404 = extract<39:32>(v2058)
  t405 = extract<31:24>(v2058)
  t406 = extract<23:16>(v2058)
  t407 = extract<15:8>(v2058)
  t408 = extract<63:56>(v2056)
  t409 = extract<55:48>(v2056)
  t410 = extract<47:40>(v2056)
  t411 = extract<39:32>(v2056)
  t412 = extract<31:24>(v2056)
  t413 = extract<23:16>(v2056)
  t414 = extract<15:8>(v2056)
  t415 = extract<63:56>(v2051)
  t416 = extract<55:48>(v2051)
  t417 = extract<47:40>(v2051)
  t418 = extract<39:32>(v2051)
  t419 = extract<31:24>(v2051)
  t420 = extract<23:16>(v2051)
  t421 = extract<15:8>(v2051)
  t422 = extract<63:56>(v2053)
  t423 = extract<55:48>(v2053)
  t424 = extract<47:40>(v2053)
  t425 = extract<39:32>(v2053)
  t426 = extract<31:24>(v2053)
  t427 = extract<23:16>(v2053)
  t428 = extract<15:8>(v2053)
  t429 = extract<63:56>(v2055)
  t430 = extract<55:48>(v2055)
  t431 = extract<47:40>(v2055)
  t432 = extract<39:32>(v2055)
  t433 = extract<31:24>(v2055)
  t434 = extract<23:16>(v2055)
  t435 = extract<15:8>(v2055)
  t436 = extract<63:56>(v2057)
  t437 = extract<55:48>(v2057)
  t438 = extract<47:40>(v2057)
  t439 = extract<39:32>(v2057)
  t440 = extract<31:24>(v2057)
  t441 = extract<23:16>(v2057)
  t442 = extract<15:8>(v2057)
  t443 = extract<63:56>(v2403)
  t444 = extract<55:48>(v2403)
  t445 = extract<47:40>(v2403)
  t446 = extract<39:32>(v2403)
  t447 = extract<31:24>(v2403)
  t448 = extract<23:16>(v2403)
  t449 = extract<15:8>(v2403)
  t450 = extract<63:56>(v2059)
  t451 = extract<55:48>(v2059)
  t452 = extract<47:40>(v2059)
  t453 = extract<39:32>(v2059)
  t454 = extract<31:24>(v2059)
  t455 = extract<23:16>(v2059)
  t456 = extract<15:8>(v2059)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v2805)
  t465 = extract<55:48>(v2805)
  t466 = extract<47:40>(v2805)
  t467 = extract<39:32>(v2805)
  t468 = extract<31:24>(v2805)
  t469 = extract<23:16>(v2805)
  t470 = extract<15:8>(v2805)
  t471 = extract<63:56>(v2818)
  t472 = extract<55:48>(v2818)
  t473 = extract<47:40>(v2818)
  t474 = extract<39:32>(v2818)
  t475 = extract<31:24>(v2818)
  t476 = extract<23:16>(v2818)
  t477 = extract<15:8>(v2818)
  t478 = extract<63:56>(v2831)
  t479 = extract<55:48>(v2831)
  t480 = extract<47:40>(v2831)
  t481 = extract<39:32>(v2831)
  t482 = extract<31:24>(v2831)
  t483 = extract<23:16>(v2831)
  t484 = extract<15:8>(v2831)
  t485 = extract<63:56>(v2935)
  t486 = extract<55:48>(v2935)
  t487 = extract<47:40>(v2935)
  t488 = extract<39:32>(v2935)
  t489 = extract<31:24>(v2935)
  t490 = extract<23:16>(v2935)
  t491 = extract<15:8>(v2935)
  t492 = extract<63:56>(v2954)
  t493 = extract<55:48>(v2954)
  t494 = extract<47:40>(v2954)
  t495 = extract<39:32>(v2954)
  t496 = extract<31:24>(v2954)
  t497 = extract<23:16>(v2954)
  t498 = extract<15:8>(v2954)
  t499 = extract<63:56>(v2980)
  t500 = extract<55:48>(v2980)
  t501 = extract<47:40>(v2980)
  t502 = extract<39:32>(v2980)
  t503 = extract<31:24>(v2980)
  t504 = extract<23:16>(v2980)
  t505 = extract<15:8>(v2980)
  t506 = extract<63:56>(v2993)
  t507 = extract<55:48>(v2993)
  t508 = extract<47:40>(v2993)
  t509 = extract<39:32>(v2993)
  t510 = extract<31:24>(v2993)
  t511 = extract<23:16>(v2993)
  t512 = extract<15:8>(v2993)
  t513 = (v3681 - v3688)
  t514 = extract<63:56>(v3566)
  t515 = extract<55:48>(v3566)
  t516 = extract<47:40>(v3566)
  t517 = extract<39:32>(v3566)
  t518 = extract<31:24>(v3566)
  t519 = extract<23:16>(v3566)
  t520 = extract<15:8>(v3566)
  t521 = (v3768 - v3775)
  t522 = extract<31:0>(v3785)
  t523 = (v3849 - v3866)
  t524 = ((v3881 == 1) ? 0x1 : 0x0)
  t525 = extract<31:0>(v3883)
  t526 = (((v3783 == 1) ? 0x1 : 0x0) & ((v3696 == 1) ? 0x1 : 0x0))
  t527 = zext<?>(v4090)
  t528 = extract<31:24>(v4091)
  t529 = extract<23:16>(v4091)
  t530 = extract<15:8>(v4091)
  t531 = (v4091 & extract<31:0>(v3883))
  t532 = extract<31:0>(v4123)
  t533 = (v4181 - v4188)
  t534 = (v4213 & extract<31:0>(v4200))
  t535 = (v4216 | v4101)
  t536 = extract<63:56>(v4266)
  t537 = extract<55:48>(v4266)
  t538 = extract<47:40>(v4266)
  t539 = extract<39:32>(v4266)
  t540 = extract<31:24>(v4224)
  t541 = extract<23:16>(v4224)
  t542 = extract<15:8>(v4224)
  t543 = (extract<31:0>(v5874) & 0x1)
  t544 = extract<63:56>(v5877)
  t545 = extract<55:48>(v5877)
  t546 = extract<47:40>(v5877)
  t547 = extract<39:32>(v5877)
  t548 = extract<31:24>(v5876)
  t549 = extract<23:16>(v5876)
  t550 = extract<15:8>(v5876)
  t551 = extract<63:56>(v5948)
  t552 = extract<55:48>(v5948)
  t553 = extract<47:40>(v5948)
  t554 = extract<39:32>(v5948)
  t555 = extract<31:24>(v5948)
  t556 = extract<23:16>(v5948)
  t557 = extract<15:8>(v5948)
  t558 = extract<63:56>(v6906)
  t559 = extract<55:48>(v6906)
  t560 = extract<47:40>(v6906)
  t561 = extract<39:32>(v6906)
  t562 = extract<31:24>(v6906)
  t563 = extract<23:16>(v6906)
  t564 = extract<15:8>(v6906)
  t565 = extract<31:0>((v7131 + v7087))
  t566 = (((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)) - extract<7:0>((v7131 + v7087)))
  t567 = (extract<7:0>((v7131 + v7087)) - (extract<7:0>((v7131 + v7087)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))))
  t568 = (((extract<7:0>((v7131 + v7087)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0) - zext<?>(v7198)) << 0x5))
  t569 = zext<?>(v7244)
  t570 = extract<63:56>(v7281)
  t571 = extract<55:48>(v7281)
  t572 = extract<47:40>(v7281)
  t573 = extract<39:32>(v7281)
  t574 = extract<31:24>(v7281)
  t575 = extract<23:16>(v7281)
  t576 = extract<15:8>(v7281)
  t577 = extract<31:0>(v7300)
  t578 = (v7393 & 0xfffffff)
  t579 = (v7404 & 0x2a35908)
  t580 = (v7407 + v7407)
  t581 = extract<31:0>((0xaa35908 + v7300))
  t582 = (v7424 & 0xfffffff)
  t583 = -(v7415)
  t584 = extract<31:0>((v7300 + v7436))
  t585 = (v7444 + 0xaa35908)
  t586 = (v7447 & 0xfffffff)
  t587 = extract<31:0>(v7466)
  t588 = (v7473 & 0xfffffff)
  t589 = (extract<31:0>(v7486) & 0x6801905)
  t590 = (v7456 - v7427)
  t591 = (v7427 - v7396)
  t592 = ((extract<31:0>(v7466) + 0x3400c82) + zext<?>(v7520))
  t593 = (v7526 - v7493)
  t594 = (v7537 - extract<31:0>(v7516))
  t595 = (v7546 & 0xfffffff)
  t596 = (v7526 & 0xfffffff)
  t597 = (v7493 + extract<31:0>(v7516))
  t598 = -(v7610)
  t599 = (v7619 & 0xfffffff)
  t600 = (v7571 - v7602)
  t601 = (v7602 - v7476)
  t602 = (((extract<7:0>(v7581) + zext<?>(v7670)) - (((((~(v7646) & ~(v7650)) == 1) ? 0x1 : 0x0) | ((((~(v7510) & ~(v7514)) == 1) ? 0x1 : 0x0) & ((v7633 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7588) & 0xfe))) + 0x7f)
  t603 = zext<?>(v7700)
  t604 = extract<63:56>(v7720)
  t605 = extract<55:48>(v7720)
  t606 = extract<47:40>(v7720)
  t607 = extract<39:32>(v7720)
  t608 = extract<31:24>(v7720)
  t609 = extract<23:16>(v7720)
  t610 = extract<15:8>(v7720)
  t611 = extract<63:56>(v7807)
  t612 = extract<55:48>(v7807)
  t613 = extract<47:40>(v7807)
  t614 = extract<39:32>(v7807)
  t615 = extract<31:24>(v7807)
  t616 = extract<23:16>(v7807)
  t617 = extract<15:8>(v7807)
  t618 = extract<31:0>(v7830)
  t619 = extract<31:24>(v7830)
  t620 = extract<23:16>(v7830)
  t621 = extract<15:8>(v7830)
  t622 = extract<7:0>(v7830)
  t623 = (v7840 & 0x7fffff)
  t624 = extract<31:0>(v7921)
  t625 = -(v7884)
  t626 = (v7928 + extract<31:0>(v7954))
  t627 = (v7973 & 0x7fffff)
  t628 = (v7973 - v7931)
  t629 = (v7992 - extract<31:0>(v7971))
  t630 = (0x7fffff & v8001)
  t631 = extract<31:0>(v8036)
  t632 = -(v7984)
  t633 = (extract<31:0>(v7921) + extract<31:0>(v7954))
  t634 = (v8079 & 0x7fffff)
  t635 = (extract<31:0>(v8102) & extract<31:0>(v7954))
  t636 = (v8104 | extract<31:0>(v8077))
  t637 = (v8010 - v7984)
  t638 = (v7931 + extract<31:0>(v7971))
  t639 = -(v8137)
  t640 = (v8146 & 0x7fffff)
  t641 = (extract<31:0>(v8169) & extract<31:0>(v7971))
  t642 = (v8171 | extract<31:0>(v8135))
  t643 = (v8179 + v8054)
  t644 = (v8196 + v8112)
  t645 = (v8205 - v8187)
  t646 = extract<63:56>(v8443)
  t647 = extract<55:48>(v8443)
  t648 = extract<47:40>(v8443)
  t649 = extract<39:32>(v8443)
  t650 = extract<31:24>(v8443)
  t651 = extract<23:16>(v8443)
  t652 = extract<15:8>(v8443)
  t653 = (v7840 & 0x3fffffff)
  t654 = extract<31:0>(v8555)
  t655 = -(v8518)
  t656 = (v8562 + extract<31:0>(v8590))
  t657 = (v8609 & 0x3fffffff)
  t658 = (v8609 - v8565)
  t659 = (v8628 - extract<31:0>(v8607))
  t660 = (0x3fffffff & v8637)
  t661 = -(v8620)
  t662 = (extract<31:0>(v8555) + extract<31:0>(v8590))
  t663 = (v8705 & 0x3fffffff)
  t664 = (v8646 - v8620)
  t665 = (v8565 + extract<31:0>(v8607))
  t666 = -(v8747)
  t667 = (v8756 & 0x3fffffff)
  t668 = ((extract<7:0>(v8679) + (((((~(v8582) & ~(v8586)) == 1) ? 0x1 : 0x0) & ((v8719 == 1) ? 0x1 : 0x0)) | (((~(v8697) & ~(v8701)) == 1) ? 0x1 : 0x0))) - ((((((~(v8601) & ~(v8605)) == 1) ? 0x1 : 0x0) & ((v8770 == 1) ? 0x1 : 0x0)) | (((~(v8739) & ~(v8743)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8679)))
  t669 = zext<?>(v8829)
  t670 = extract<63:56>(v9079)
  t671 = extract<55:48>(v9079)
  t672 = extract<47:40>(v9079)
  t673 = extract<39:32>(v9079)
  t674 = extract<31:24>(v9079)
  t675 = extract<23:16>(v9079)
  t676 = extract<15:8>(v9079)
  t677 = extract<63:56>(v9092)
  t678 = extract<55:48>(v9092)
  t679 = extract<47:40>(v9092)
  t680 = extract<39:32>(v9092)
  t681 = extract<31:24>(v9092)
  t682 = extract<23:16>(v9092)
  t683 = extract<15:8>(v9092)
  t684 = extract<63:56>(v9105)
  t685 = extract<55:48>(v9105)
  t686 = extract<47:40>(v9105)
  t687 = extract<39:32>(v9105)
  t688 = extract<31:24>(v9105)
  t689 = extract<23:16>(v9105)
  t690 = extract<15:8>(v9105)
  t691 = extract<63:56>(v8385)
  t692 = extract<55:48>(v8385)
  t693 = extract<47:40>(v8385)
  t694 = extract<39:32>(v8385)
  t695 = extract<31:24>(v8385)
  t696 = extract<23:16>(v8385)
  t697 = extract<15:8>(v8385)
  t698 = extract<63:56>(v9129)
  t699 = extract<55:48>(v9129)
  t700 = extract<47:40>(v9129)
  t701 = extract<39:32>(v9129)
  t702 = extract<31:24>(v9129)
  t703 = extract<23:16>(v9129)
  t704 = extract<15:8>(v9129)
  t705 = extract<63:56>(v9288)
  t706 = extract<55:48>(v9288)
  t707 = extract<47:40>(v9288)
  t708 = extract<39:32>(v9288)
  t709 = extract<31:24>(v9288)
  t710 = extract<23:16>(v9288)
  t711 = extract<15:8>(v9288)
  t712 = (v4090 & v3889)
  t713 = zext<?>(v9391)
  t714 = extract<63:56>(v9477)
  t715 = extract<55:48>(v9477)
  t716 = extract<47:40>(v9477)
  t717 = extract<39:32>(v9477)
  t718 = extract<31:24>(v9477)
  t719 = extract<23:16>(v9477)
  t720 = extract<15:8>(v9477)
  t721 = extract<63:56>(v9512)
  t722 = extract<55:48>(v9512)
  t723 = extract<47:40>(v9512)
  t724 = extract<39:32>(v9512)
  t725 = extract<31:24>(v9512)
  t726 = extract<23:16>(v9512)
  t727 = extract<15:8>(v9512)
  t728 = extract<63:56>(v9678)
  t729 = extract<55:48>(v9678)
  t730 = extract<47:40>(v9678)
  t731 = extract<39:32>(v9678)
  t732 = extract<31:24>(v9678)
  t733 = extract<23:16>(v9678)
  t734 = extract<15:8>(v9678)
  t735 = extract<63:56>(v9733)
  t736 = extract<55:48>(v9733)
  t737 = extract<47:40>(v9733)
  t738 = extract<39:32>(v9733)
  t739 = extract<31:24>(v9733)
  t740 = extract<23:16>(v9733)
  t741 = extract<15:8>(v9733)
  t742 = extract<63:56>(v9979)
  t743 = extract<55:48>(v9979)
  t744 = extract<47:40>(v9979)
  t745 = extract<39:32>(v9979)
  t746 = extract<31:24>(v9979)
  t747 = extract<23:16>(v9979)
  t748 = extract<15:8>(v9979)
  t749 = extract<63:56>(v9987)
  t750 = extract<55:48>(v9987)
  t751 = extract<47:40>(v9987)
  t752 = extract<39:32>(v9987)
  t753 = extract<31:24>(v9987)
  t754 = extract<23:16>(v9987)
  t755 = extract<15:8>(v9987)
  t756 = extract<63:56>(v10019)
  t757 = extract<55:48>(v10019)
  t758 = extract<47:40>(v10019)
  t759 = extract<39:32>(v10019)
  t760 = extract<31:24>(v10019)
  t761 = extract<23:16>(v10019)
  t762 = extract<15:8>(v10019)
  t763 = extract<63:56>(v10017)
  t764 = extract<55:48>(v10017)
  t765 = extract<47:40>(v10017)
  t766 = extract<39:32>(v10017)
  t767 = extract<31:24>(v10017)
  t768 = extract<23:16>(v10017)
  t769 = extract<15:8>(v10017)
  t770 = extract<7:0>(v10165)
  t771 = (0x2 * extract<7:0>(v10165))
  t772 = (0x3 * extract<7:0>(v10165))
  t773 = (0x4 * extract<7:0>(v10165))
  t774 = (0x5 * extract<7:0>(v10165))
  t775 = (0x6 * extract<7:0>(v10165))
  t776 = (0x7 * extract<7:0>(v10165))
  t777 = (0x8 * extract<7:0>(v10165))
  t778 = (0x9 * extract<7:0>(v10165))
  t779 = (0xa * extract<7:0>(v10165))
  t780 = (0xb * extract<7:0>(v10165))
  t781 = (0xc * extract<7:0>(v10165))
  t782 = (0xd * extract<7:0>(v10165))
  t783 = (0xe * extract<7:0>(v10165))
  t784 = (0xf * extract<7:0>(v10165))
  t785 = (0x10 * extract<7:0>(v10165))
  t786 = (0x11 * extract<7:0>(v10165))
  t787 = (0x12 * extract<7:0>(v10165))
  t788 = (0x13 * extract<7:0>(v10165))
  t789 = (0x14 * extract<7:0>(v10165))
  t790 = (0x15 * extract<7:0>(v10165))
  t791 = (0x16 * extract<7:0>(v10165))
  t792 = (0x17 * extract<7:0>(v10165))
  t793 = (0x18 * extract<7:0>(v10165))
  t794 = (0x19 * extract<7:0>(v10165))
  t795 = (0x1a * extract<7:0>(v10165))
  t796 = (0x1b * extract<7:0>(v10165))
  t797 = (0x1c * extract<7:0>(v10165))
  t798 = (0x1d * extract<7:0>(v10165))
  t799 = (0x1e * extract<7:0>(v10165))
  t800 = (0x1f * extract<7:0>(v10165))
  t801 = (0x20 * extract<7:0>(v10165))
  t802 = (0x21 * extract<7:0>(v10165))
  t803 = (0x22 * extract<7:0>(v10165))
  t804 = (0x23 * extract<7:0>(v10165))
  t805 = (0x24 * extract<7:0>(v10165))
  t806 = (0x25 * extract<7:0>(v10165))
  t807 = (0x26 * extract<7:0>(v10165))
  t808 = (0x27 * extract<7:0>(v10165))
  t809 = (0x28 * extract<7:0>(v10165))
  t810 = (0x29 * extract<7:0>(v10165))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410dad0c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414db69a: mov rbp, rsp
    rbp = v2770;

    // 0x1414db6a4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1414db6af: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1414db6b8: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1414db6c4: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1414db6d0: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1414db6d8: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1414db706: mov r11, rcx
    r11 = v2879;

    // 0x1414db71d: mov rax, rdx
    rax = v2844;

    // 0x1414db720: mov rbx, rdx
    rbx = v2844;

    // 0x1414db73d: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1414db74d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1414db755: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1414db764: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1414db773: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1414db782: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1414db791: mov r15, qword ptr [r12 + 0x170]
    r15 = v2049;

    // 0x1414db82d: mov rdx, rcx
    rdx = v3175;

    // 0x1414db84a: mov rax, rdx
    rax = v3183;

    // 0x1414db84d: mov rdi, rdx
    rdi = v3183;

    // 0x1414db86f: mov rcx, rsi
    rcx = v2952;

    // 0x1414db8ea: imul r10, r8
    r10 = v3382;

    // 0x1414db919: mov rdi, rdx
    rdi = v3441;

    // 0x1414db92a: mov rax, r14
    rax = v3475;

    // 0x1414db93d: mov r8, rcx
    r8 = v3495;

    // 0x1414db979: mov r9, r15
    r9 = v3006;

    // 0x1414db97c: mov rax, r15
    rax = v3006;

    // 0x1414db97f: xor rax, rsi
    rax = t1;

    // 0x1414db982: imul rax, rsi
    rax = t2;

    // 0x1414db986: mov rcx, rax
    rcx = v3577;

    // 0x1414db989: shr rcx, 0x3c
    rcx = t3;

    // 0x1414db98d: mov rdx, rax
    rdx = v3577;

    // 0x1414db990: shr rdx, 0x20
    rdx = t4;

    // 0x1414db994: shr rdx, cl
    rdx = t5;

    // 0x1414db997: xor rdx, rax
    rdx = t6;

    // 0x1414db9a4: xor r15, rbx
    r15 = t7;

    // 0x1414db9a7: imul r15, rbx
    r15 = t8;

    // 0x1414db9ab: mov rcx, r15
    rcx = v3622;

    // 0x1414db9ae: shr rcx, 0x3c
    rcx = t9;

    // 0x1414db9b2: mov rax, r15
    rax = v3622;

    // 0x1414db9b5: shr rax, 0x20
    rax = t10;

    // 0x1414db9b9: shr rax, cl
    rax = t11;

    // 0x1414db9bc: imul rdx, rsi
    rdx = t12;

    // 0x1414db9c0: xor rax, r15
    rax = t13;

    // 0x1414db9c3: imul rax, rbx
    rax = t14;

    // 0x1414db9cf: xor rdx, rax
    rdx = t15;

    // 0x1414db9df: sete dil
    rdi = t16;

    // 0x1414db9f1: mov r15, r9
    r15 = v3566;

    // 0x1414db9fb: mov rsi, r9
    rsi = v3566;

    // 0x1414db9fe: xor rsi, rdx
    rsi = t17;

    // 0x1414dba01: imul rsi, rdx
    rsi = t18;

    // 0x1414dba05: mov rcx, rsi
    rcx = v3728;

    // 0x1414dba08: shr rcx, 0x3c
    rcx = t19;

    // 0x1414dba0c: mov rbx, rsi
    rbx = v3728;

    // 0x1414dba0f: shr rbx, 0x20
    rbx = t20;

    // 0x1414dba13: shr rbx, cl
    rbx = t21;

    // 0x1414dba16: xor rbx, rsi
    rbx = t22;

    // 0x1414dba19: imul rbx, rdx
    rbx = t23;

    // 0x1414dba1d: xor rbx, rax
    rbx = t24;

    // 0x1414dba2d: sete r9b
    r9 = t25;

    // 0x1414dba3f: mov rsi, r15
    rsi = v3706;

    // 0x1414dba42: xor rsi, rdx
    rsi = t26;

    // 0x1414dba45: imul rsi, rdx
    rsi = t27;

    // 0x1414dba49: mov rcx, rsi
    rcx = v3809;

    // 0x1414dba4c: shr rcx, 0x3c
    rcx = t28;

    // 0x1414dba50: mov rbx, rsi
    rbx = v3809;

    // 0x1414dba53: shr rbx, 0x20
    rbx = t29;

    // 0x1414dba57: shr rbx, cl
    rbx = t30;

    // 0x1414dba5a: xor rbx, rsi
    rbx = t31;

    // 0x1414dba5d: imul rbx, rdx
    rbx = t32;

    // 0x1414dba61: xor rbx, rax
    rbx = t33;

    // 0x1414dba64: mov r15d, r9d
    r15 = t34;

    // 0x1414dba67: and r15b, dil
    r15 = t35;

    // 0x1414dba7a: sete r9b
    r9 = t36;

    // 0x1414dba8c: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x1414dba90: mov rdx, r8
    rdx = v3894;

    // 0x1414dba93: xor rdx, rsi
    rdx = t37;

    // 0x1414dba96: imul rdx, rsi
    rdx = t38;

    // 0x1414dba9a: mov rcx, rdx
    rcx = v3905;

    // 0x1414dba9d: shr rcx, 0x3c
    rcx = t39;

    // 0x1414dbaa1: mov rbx, rdx
    rbx = v3905;

    // 0x1414dbaa4: shr rbx, 0x20
    rbx = t40;

    // 0x1414dbaa8: shr rbx, cl
    rbx = t41;

    // 0x1414dbaab: xor rbx, rdx
    rbx = t42;

    // 0x1414dbaae: imul rbx, rsi
    rbx = t43;

    // 0x1414dbabc: mov rsi, r8
    rsi = v3894;

    // 0x1414dbabf: xor rsi, rdi
    rsi = t44;

    // 0x1414dbac2: imul rsi, rdi
    rsi = t45;

    // 0x1414dbac6: mov rcx, rsi
    rcx = v3956;

    // 0x1414dbac9: shr rcx, 0x3c
    rcx = t46;

    // 0x1414dbacd: mov rax, rsi
    rax = v3956;

    // 0x1414dbad0: shr rax, 0x20
    rax = t47;

    // 0x1414dbad4: shr rax, cl
    rax = t48;

    // 0x1414dbad7: xor rax, rsi
    rax = t49;

    // 0x1414dbada: imul rax, rdi
    rax = t50;

    // 0x1414dbade: xor rax, rbx
    rax = t51;

    // 0x1414dbaeb: mov rsi, r8
    rsi = v3894;

    // 0x1414dbaee: xor rsi, rdi
    rsi = t52;

    // 0x1414dbaf1: imul rsi, rdi
    rsi = t53;

    // 0x1414dbaf5: mov rcx, rsi
    rcx = v4014;

    // 0x1414dbaf8: shr rcx, 0x3c
    rcx = t54;

    // 0x1414dbb03: mov r12, rsi
    r12 = v4014;

    // 0x1414dbb06: shr r12, 0x20
    r12 = t55;

    // 0x1414dbb0a: shr r12, cl
    r12 = t56;

    // 0x1414dbb17: xor rcx, rax
    rcx = t57;

    // 0x1414dbb1a: xor r12, rsi
    r12 = t58;

    // 0x1414dbb1d: imul r12, rdi
    r12 = t59;

    // 0x1414dbb21: xor r12, rbx
    r12 = t60;

    // 0x1414dbb2e: xor rdx, r12
    rdx = t61;

    // 0x1414dbb31: movzx eax, r15b
    rax = t62;

    // 0x1414dbb3b: and eax, r9d
    rax = t63;

    // 0x1414dbb40: or rdx, rcx
    rdx = t64;

    // 0x1414dbb43: sete sil
    rsi = t65;

    // 0x1414dbb54: xor r8, rdx
    r8 = t66;

    // 0x1414dbb57: imul r8, rdx
    r8 = t67;

    // 0x1414dbb5b: mov rcx, r8
    rcx = v4141;

    // 0x1414dbb5e: shr rcx, 0x3c
    rcx = t68;

    // 0x1414dbb62: mov r15, r8
    r15 = v4141;

    // 0x1414dbb65: shr r15, 0x20
    r15 = t69;

    // 0x1414dbb69: shr r15, cl
    r15 = t70;

    // 0x1414dbb6c: xor r15, r8
    r15 = t71;

    // 0x1414dbb6f: imul r15, rdx
    r15 = t72;

    // 0x1414dbb73: xor r15, rbx
    r15 = t73;

    // 0x1414dbb88: sete cl
    rcx = t74;

    // 0x1414dbb8f: mov edx, esi
    rdx = t75;

    // 0x1414dbb91: and edx, ecx
    rdx = t76;

    // 0x1414dbb93: or edx, eax
    rdx = t77;

    // 0x1414dbb98: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3666;

    // 0x1414dbb9c: sub r11, rcx
    r11 = v4232;

    // 0x1414dbbac: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3545;

    // 0x1414dbbb0: imul rsi, rdx
    rsi = t78;

    // 0x1414dbbb4: mov rdi, rdx
    rdi = v4225;

    // 0x1414dbbb7: add rax, rsi
    rax = t79;

    // 0x1414dbbba: mov r11, qword ptr [rbp - 0x60]
    r11 = v2952;

    // 0x1414dbbc1: add r10, rcx
    r10 = v4278;

    // 0x1414dbbc4: mov r15, qword ptr [rbp - 0x30]
    r15 = v2881;

    // 0x1414dbbcc: add r10, rax
    r10 = v4286;

    // 0x1414dbbfd: mov r10, qword ptr [rbp - 0x20]
    r10 = v3339;

    // 0x1414dbc01: imul rbx, r10
    rbx = v4347;

    // 0x1414dbc25: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3516;

    // 0x1414dbc39: mov r8, qword ptr [rbp - 0x10]
    r8 = v3441;

    // 0x1414dbc44: sub rcx, rax
    rcx = v4422;

    // 0x1414dbc58: imul rdx, rdi
    rdx = t80;

    // 0x1414dbc5c: add rsi, rdx
    rsi = t81;

    // 0x1414dbc62: add rbx, rax
    rbx = v4471;

    // 0x1414dbc69: add rbx, rsi
    rbx = v4479;

    // 0x1414dbc96: imul rdx, r10
    rdx = v4527;

    // 0x1414dbcbe: add r12, rdx
    r12 = v4539;

    // 0x1414dbcc1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2844;

    // 0x1414dbcd6: imul rax, rdi
    rax = t82;

    // 0x1414dbcda: sub rax, r12
    rax = t83;

    // 0x1414dbcdd: mov rdx, rax
    rdx = v4610;

    // 0x1414dbcea: add rax, rdx
    rax = t84;

    // 0x1414dbcf4: add r12, rax
    r12 = v4634;

    // 0x1414dbd31: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2967;

    // 0x1414dbd38: mov rsi, r9
    rsi = v4710;

    // 0x1414dbd3e: mov rcx, r9
    rcx = v4710;

    // 0x1414dbd4f: mov r14, r10
    r14 = v4737;

    // 0x1414dbd5d: mov r11, rdx
    r11 = v4750;

    // 0x1414dbd6b: add r11, r13
    r11 = v4763;

    // 0x1414dbd6e: mov rdi, r11
    rdi = v4767;

    // 0x1414dbd71: add r11, r14
    r11 = v4743;

    // 0x1414dbd81: add rax, rax
    rax = v4787;

    // 0x1414dbd8e: add r14, r11
    r14 = v4802;

    // 0x1414dbd91: mov r15, r14
    r15 = v4804;

    // 0x1414dbd94: sub r14, rax
    r14 = v4804;

    // 0x1414dbdbf: imul r8, qword ptr [rbp - 0x20]
    r8 = v4700;

    // 0x1414dbdde: mov rdx, r11
    rdx = v4777;

    // 0x1414dbde7: mov r9, rax
    r9 = v4900;

    // 0x1414dbe07: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4300;

    // 0x1414dbe29: mov rcx, r9
    rcx = v5002;

    // 0x1414dbe47: mov rax, qword ptr [rbp - 0x60]
    rax = v2952;

    // 0x1414dbe68: mov r13, qword ptr [rbp - 0x98]
    r13 = v2846;

    // 0x1414dbe7a: sub rcx, rdx
    rcx = v5115;

    // 0x1414dbe8a: add rdx, rax
    rdx = v5078;

    // 0x1414dbe9f: add rdi, rsi
    rdi = v5155;

    // 0x1414dbeac: mov r15, r10
    r15 = v4971;

    // 0x1414dbeaf: mov rdx, r10
    rdx = v4971;

    // 0x1414dbeb2: xor rdx, rax
    rdx = v5175;

    // 0x1414dbeb9: mov rcx, rdx
    rcx = v5188;

    // 0x1414dbec0: mov r11, rdx
    r11 = v5188;

    // 0x1414dbed4: mov r8, r10
    r8 = v4971;

    // 0x1414dbed7: xor r8, rsi
    r8 = v5217;

    // 0x1414dbede: mov rcx, r8
    rcx = v5228;

    // 0x1414dbee5: mov r10, r8
    r10 = v5228;

    // 0x1414dbf17: mov rsi, r15
    rsi = v5177;

    // 0x1414dbf1a: xor rsi, rax
    rsi = v5296;

    // 0x1414dbf21: mov rcx, rsi
    rcx = v5307;

    // 0x1414dbf28: mov r8, rsi
    r8 = v5307;

    // 0x1414dbf53: mov r8, r15
    r8 = v5177;

    // 0x1414dbf56: xor r8, rsi
    r8 = v5363;

    // 0x1414dbf5d: mov rcx, r8
    rcx = v5374;

    // 0x1414dbf64: mov r10, r8
    r10 = v5374;

    // 0x1414dbf99: mov rsi, r15
    rsi = v5177;

    // 0x1414dbf9c: xor rsi, rax
    rsi = v5446;

    // 0x1414dbfa3: mov rcx, rsi
    rcx = v5457;

    // 0x1414dbfaa: mov r8, rsi
    r8 = v5457;

    // 0x1414dbfde: mov r8, rcx
    r8 = v5525;

    // 0x1414dbfeb: mov r14, qword ptr [rbp - 0x58]
    r14 = v2935;

    // 0x1414dbfef: mov rsi, r14
    rsi = v5531;

    // 0x1414dbff2: xor rsi, rax
    rsi = t85;

    // 0x1414dbff5: imul rsi, rax
    rsi = t86;

    // 0x1414dbff9: mov rcx, rsi
    rcx = v5542;

    // 0x1414dbffc: shr rcx, 0x3c
    rcx = t87;

    // 0x1414dc000: mov r9, rsi
    r9 = v5542;

    // 0x1414dc003: shr r9, 0x20
    r9 = t88;

    // 0x1414dc007: shr r9, cl
    r9 = t89;

    // 0x1414dc01b: mov r10, r8
    r10 = v5584;

    // 0x1414dc025: xor r9, rsi
    r9 = t90;

    // 0x1414dc028: imul r9, rax
    r9 = t91;

    // 0x1414dc036: mov rdi, r14
    rdi = v5531;

    // 0x1414dc039: xor rdi, rsi
    rdi = t92;

    // 0x1414dc03c: imul rdi, rsi
    rdi = t93;

    // 0x1414dc040: mov rcx, rdi
    rcx = v5626;

    // 0x1414dc043: shr rcx, 0x3c
    rcx = t94;

    // 0x1414dc047: mov rax, rdi
    rax = v5626;

    // 0x1414dc04a: shr rax, 0x20
    rax = t95;

    // 0x1414dc04e: shr rax, cl
    rax = t96;

    // 0x1414dc051: xor rax, rdi
    rax = t97;

    // 0x1414dc054: imul rax, rsi
    rax = t98;

    // 0x1414dc058: xor rax, r9
    rax = t99;

    // 0x1414dc065: mov rdi, r14
    rdi = v5531;

    // 0x1414dc068: xor rdi, rsi
    rdi = t100;

    // 0x1414dc06b: imul rdi, rsi
    rdi = t101;

    // 0x1414dc06f: mov rcx, rdi
    rcx = v5684;

    // 0x1414dc072: shr rcx, 0x3c
    rcx = t102;

    // 0x1414dc076: mov r8, rdi
    r8 = v5684;

    // 0x1414dc079: shr r8, 0x20
    r8 = t103;

    // 0x1414dc07d: shr r8, cl
    r8 = t104;

    // 0x1414dc08a: xor rcx, rax
    rcx = t105;

    // 0x1414dc08d: xor r8, rdi
    r8 = t106;

    // 0x1414dc090: imul r8, rsi
    r8 = t107;

    // 0x1414dc094: xor r8, r9
    r8 = t108;

    // 0x1414dc0a1: xor rax, r8
    rax = t109;

    // 0x1414dc0a4: or rax, rcx
    rax = t110;

    // 0x1414dc0b1: mov rdi, r14
    rdi = v5531;

    // 0x1414dc0b4: xor rdi, rsi
    rdi = t111;

    // 0x1414dc0b7: imul rdi, rsi
    rdi = t112;

    // 0x1414dc0bb: mov rcx, rdi
    rcx = v5767;

    // 0x1414dc0be: shr rcx, 0x3c
    rcx = t113;

    // 0x1414dc0c2: mov r8, rdi
    r8 = v5767;

    // 0x1414dc0c5: shr r8, 0x20
    r8 = t114;

    // 0x1414dc0c9: shr r8, cl
    r8 = t115;

    // 0x1414dc0cc: xor r8, rdi
    r8 = t116;

    // 0x1414dc0cf: imul r8, rsi
    r8 = t117;

    // 0x1414dc0d3: xor r8, r9
    r8 = t118;

    // 0x1414dc0e0: xor rcx, r8
    rcx = t119;

    // 0x1414dc0e7: mov r8, qword ptr [rbp - 0x20]
    r8 = v3339;

    // 0x1414dc0fb: sub rdi, rdx
    rdi = v5838;

    // 0x1414dc105: imul rdi, rsi
    rdi = v5840;

    // 0x1414dc109: or rcx, rax
    rcx = t120;

    // 0x1414dc111: sete al
    rax = t121;

    // 0x1414dc114: and eax, r8d
    rax = t122;

    // 0x1414dc117: mov r10, rax
    r10 = v5877;

    // 0x1414dc128: mov rsi, r14
    rsi = v5531;

    // 0x1414dc12b: xor rsi, rax
    rsi = t123;

    // 0x1414dc12e: imul rsi, rax
    rsi = t124;

    // 0x1414dc132: mov rcx, rsi
    rcx = v5908;

    // 0x1414dc135: shr rcx, 0x3c
    rcx = t125;

    // 0x1414dc139: mov r8, rsi
    r8 = v5908;

    // 0x1414dc13c: shr r8, 0x20
    r8 = t126;

    // 0x1414dc140: shr r8, cl
    r8 = t127;

    // 0x1414dc143: xor r8, rsi
    r8 = t128;

    // 0x1414dc146: imul r8, rax
    r8 = t129;

    // 0x1414dc14a: xor r8, r9
    r8 = t130;

    // 0x1414dc154: add rdi, rdx
    rdi = v5861;

    // 0x1414dc157: mov rax, r8
    rax = v5948;

    // 0x1414dc15a: sub rax, rdi
    rax = t131;

    // 0x1414dc167: add rsi, rax
    rsi = t132;

    // 0x1414dc174: mov r8, r14
    r8 = v5531;

    // 0x1414dc177: xor r8, rdx
    r8 = t133;

    // 0x1414dc17a: imul r8, rdx
    r8 = t134;

    // 0x1414dc17e: mov rcx, r8
    rcx = v6005;

    // 0x1414dc181: shr rcx, 0x3c
    rcx = t135;

    // 0x1414dc185: mov rax, r8
    rax = v6005;

    // 0x1414dc188: shr rax, 0x20
    rax = t136;

    // 0x1414dc18c: shr rax, cl
    rax = t137;

    // 0x1414dc18f: imul rsi, r10
    rsi = t138;

    // 0x1414dc193: add rsi, rdi
    rsi = t139;

    // 0x1414dc196: xor rax, r8
    rax = t140;

    // 0x1414dc199: imul rax, rdx
    rax = t141;

    // 0x1414dc1a7: mov r8, r14
    r8 = v5531;

    // 0x1414dc1aa: xor r8, rdx
    r8 = t142;

    // 0x1414dc1ad: imul r8, rdx
    r8 = t143;

    // 0x1414dc1b1: mov rcx, r8
    rcx = v6068;

    // 0x1414dc1b4: shr rcx, 0x3c
    rcx = t144;

    // 0x1414dc1b8: mov rdi, r8
    rdi = v6068;

    // 0x1414dc1bb: shr rdi, 0x20
    rdi = t145;

    // 0x1414dc1bf: shr rdi, cl
    rdi = t146;

    // 0x1414dc1c2: xor rdi, r8
    rdi = t147;

    // 0x1414dc1c5: imul rdi, rdx
    rdi = t148;

    // 0x1414dc1c9: xor rax, rdi
    rax = t149;

    // 0x1414dc1d6: mov r8, r14
    r8 = v5531;

    // 0x1414dc1d9: xor r8, rdx
    r8 = t150;

    // 0x1414dc1dc: imul r8, rdx
    r8 = t151;

    // 0x1414dc1e0: mov rcx, r8
    rcx = v6126;

    // 0x1414dc1e3: shr rcx, 0x3c
    rcx = t152;

    // 0x1414dc1e7: mov r9, r8
    r9 = v6126;

    // 0x1414dc1ea: shr r9, 0x20
    r9 = t153;

    // 0x1414dc1ee: shr r9, cl
    r9 = t154;

    // 0x1414dc1fb: xor rcx, rax
    rcx = t155;

    // 0x1414dc1fe: xor r9, r8
    r9 = t156;

    // 0x1414dc201: imul r9, rdx
    r9 = t157;

    // 0x1414dc205: xor r9, rdi
    r9 = t158;

    // 0x1414dc212: xor rax, r9
    rax = t159;

    // 0x1414dc215: or rax, rcx
    rax = t160;

    // 0x1414dc222: mov r8, r14
    r8 = v5531;

    // 0x1414dc225: xor r8, rdx
    r8 = t161;

    // 0x1414dc228: imul r8, rdx
    r8 = t162;

    // 0x1414dc22c: mov rcx, r8
    rcx = v6209;

    // 0x1414dc22f: shr rcx, 0x3c
    rcx = t163;

    // 0x1414dc233: mov r9, r8
    r9 = v6209;

    // 0x1414dc236: shr r9, 0x20
    r9 = t164;

    // 0x1414dc23a: shr r9, cl
    r9 = t165;

    // 0x1414dc23d: xor r9, r8
    r9 = t166;

    // 0x1414dc240: imul r9, rdx
    r9 = t167;

    // 0x1414dc244: xor r9, rdi
    r9 = t168;

    // 0x1414dc251: xor rcx, r9
    rcx = t169;

    // 0x1414dc25d: mov r9, qword ptr [rbp - 0x10]
    r9 = v3441;

    // 0x1414dc271: sub rdx, rsi
    rdx = t170;

    // 0x1414dc280: or rcx, rax
    rcx = t171;

    // 0x1414dc288: sete al
    rax = t172;

    // 0x1414dc28e: mov r12, rax
    r12 = v6327;

    // 0x1414dc29b: mov r8, r14
    r8 = v5531;

    // 0x1414dc29e: xor r8, rax
    r8 = t173;

    // 0x1414dc2a1: imul r8, rax
    r8 = t174;

    // 0x1414dc2a5: mov rcx, r8
    rcx = v6347;

    // 0x1414dc2a8: shr rcx, 0x3c
    rcx = t175;

    // 0x1414dc2ac: mov r9, r8
    r9 = v6347;

    // 0x1414dc2af: shr r9, 0x20
    r9 = t176;

    // 0x1414dc2b3: shr r9, cl
    r9 = t177;

    // 0x1414dc2b6: xor r9, r8
    r9 = t178;

    // 0x1414dc2b9: imul r9, rax
    r9 = t179;

    // 0x1414dc2bd: xor r9, rdi
    r9 = t180;

    // 0x1414dc2c0: sub r9, rsi
    r9 = t181;

    // 0x1414dc2c3: sub r9, rdx
    r9 = v6394;

    // 0x1414dc2d0: add rdi, r9
    rdi = t182;

    // 0x1414dc2dd: mov rbx, r11
    rbx = v5523;

    // 0x1414dc2e0: mov r9, r11
    r9 = v5523;

    // 0x1414dc2e3: xor r9, rax
    r9 = v6420;

    // 0x1414dc2ea: mov rcx, r9
    rcx = v6433;

    // 0x1414dc2f1: mov r8, r9
    r8 = v6433;

    // 0x1414dc308: xor r11, r10
    r11 = v6469;

    // 0x1414dc30f: mov rcx, r11
    rcx = v6478;

    // 0x1414dc316: mov r9, r11
    r9 = v6478;

    // 0x1414dc338: mov r10, rbx
    r10 = v6422;

    // 0x1414dc342: xor r10, rax
    r10 = v6529;

    // 0x1414dc349: mov rcx, r10
    rcx = v6551;

    // 0x1414dc350: mov r11, r10
    r11 = v6551;

    // 0x1414dc38b: mov r10, rbx
    r10 = v6422;

    // 0x1414dc38e: xor r10, r9
    r10 = v6623;

    // 0x1414dc395: mov rcx, r10
    rcx = v6634;

    // 0x1414dc39c: mov r11, r10
    r11 = v6634;

    // 0x1414dc3bd: mov r11, r12
    r11 = v6334;

    // 0x1414dc3c4: mov r10, qword ptr [rbp - 0x30]
    r10 = v2881;

    // 0x1414dc3ce: lea r9, [rsi + rdx]
    r9 = v6038;

    // 0x1414dc3d2: add r9, rdi
    r9 = v6707;

    // 0x1414dc3df: sub rcx, r9
    rcx = t183;

    // 0x1414dc3f8: or eax, dword ptr [rbp - 0x50]
    rax = t77;

    // 0x1414dc3fe: mov r10, rax
    r10 = v6762;

    // 0x1414dc401: add r9, rcx
    r9 = v6709;

    // 0x1414dc40e: sub rax, r9
    rax = t184;

    // 0x1414dc411: add rsi, qword ptr [rbp - 0xd0]
    rsi = t185;

    // 0x1414dc418: add rsi, rdx
    rsi = v6789;

    // 0x1414dc41b: add rsi, rdi
    rsi = v6797;

    // 0x1414dc41e: add rsi, rcx
    rsi = v6805;

    // 0x1414dc42b: add rcx, rsi
    rcx = t186;

    // 0x1414dc42e: mov rdi, rcx
    rdi = v6823;

    // 0x1414dc43a: mov rsi, r15
    rsi = v5177;

    // 0x1414dc443: mov r14, r13
    r14 = v5106;

    // 0x1414dc44c: mov rdx, r15
    rdx = v5177;

    // 0x1414dc44f: mov rbx, r15
    rbx = v5177;

    // 0x1414dc460: mov r13, r10
    r13 = v6769;

    // 0x1414dc463: add rdi, rax
    rdi = v6831;

    // 0x1414dc46a: sub rdx, rsi
    rdx = v6893;

    // 0x1414dc472: add rdx, rsi
    rdx = v6852;

    // 0x1414dc482: mov r10, r14
    r10 = v6861;

    // 0x1414dc485: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2952;

    // 0x1414dc489: sub rsi, rdx
    rsi = v6956;

    // 0x1414dc48f: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x1414dc493: mov rcx, r8
    rcx = v6974;

    // 0x1414dc496: sub rcx, rdx
    rcx = v6976;

    // 0x1414dc499: mov r12, rcx
    r12 = v6978;

    // 0x1414dc49c: mov r9, qword ptr [rbp - 0x20]
    r9 = v5877;

    // 0x1414dc4a0: imul r12, r9
    r12 = t187;

    // 0x1414dc4a4: sub rsi, r12
    rsi = t188;

    // 0x1414dc4b1: add rdi, rsi
    rdi = t189;

    // 0x1414dc4b4: mov r14, qword ptr [rbp - 0x18]
    r14 = v6299;

    // 0x1414dc4bc: lea rax, [r12 + rdi]
    rax = v6990;

    // 0x1414dc4c0: sub rcx, rax
    rcx = t190;

    // 0x1414dc4c3: add rax, rdx
    rax = v7018;

    // 0x1414dc4c6: add r12, rdx
    r12 = v6990;

    // 0x1414dc4c9: add r12, rdi
    r12 = v7036;

    // 0x1414dc4d0: mov r15, r11
    r15 = v6690;

    // 0x1414dc4d7: add rax, rcx
    rax = v7028;

    // 0x1414dc4da: add r12, rcx
    r12 = v7044;

    // 0x1414dc4dd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4200;

    // 0x1414dc4e1: and dil, byte ptr [rbp - 0x70]
    rdi = t191;

    // 0x1414dc4e5: mov r11, r10
    r11 = v6954;

    // 0x1414dc4f1: mov rdx, rbx
    rdx = v6880;

    // 0x1414dc4f7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3785;

    // 0x1414dc4fb: and sil, byte ptr [rbp - 0x44]
    rsi = t192;

    // 0x1414dc4ff: and sil, byte ptr [rbp - 0x80]
    rsi = t193;

    // 0x1414dc503: lea ecx, [rsi + rdi]
    rcx = t194;

    // 0x1414dc506: and dil, sil
    rdi = t195;

    // 0x1414dc509: mov ebx, ecx
    rbx = t194;

    // 0x1414dc50b: sub bl, dil
    rbx = t196;

    // 0x1414dc50e: sub rdx, r12
    rdx = t197;

    // 0x1414dc516: add rax, rdx
    rax = v7069;

    // 0x1414dc519: neg r12
    r12 = t197;

    // 0x1414dc51f: seta sil
    rsi = t198;

    // 0x1414dc525: sbb sil, 0
    rsi = t199;

    // 0x1414dc529: shl sil, 5
    rsi = t200;

    // 0x1414dc52d: and bl, 0x1f
    rbx = t201;

    // 0x1414dc530: or bl, sil
    rbx = t202;

    // 0x1414dc53a: mov rcx, r8
    rcx = v6974;

    // 0x1414dc53d: and rcx, rsi
    rcx = t203;

    // 0x1414dc540: movzx esi, bl
    rsi = t204;

    // 0x1414dc543: or rsi, rcx
    rsi = t205;

    // 0x1414dc550: imul rcx, rsi
    rcx = t206;

    // 0x1414dc554: sub r12, rdx
    r12 = v7178;

    // 0x1414dc557: add r12, rcx
    r12 = t207;

    // 0x1414dc55e: add r12, rax
    r12 = v7170;

    // 0x1414dc565: mov r10, qword ptr [rbp - 0x88]
    r10 = v2818;

    // 0x1414dc56c: mov rax, r10
    rax = v7300;

    // 0x1414dc56f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2993;

    // 0x1414dc576: sub rax, rsi
    rax = t208;

    // 0x1414dc579: mov rcx, r9
    rcx = v6988;

    // 0x1414dc57c: imul rcx, rax
    rcx = t209;

    // 0x1414dc58d: add rsi, rcx
    rsi = t210;

    // 0x1414dc590: sub rdx, rsi
    rdx = t211;

    // 0x1414dc59d: add rdi, rdx
    rdi = t212;

    // 0x1414dc5a4: add rcx, rdi
    rcx = v7316;

    // 0x1414dc5a7: sub rax, rcx
    rax = t213;

    // 0x1414dc5aa: add rdi, rsi
    rdi = v7329;

    // 0x1414dc5ad: mov r14, rdi
    r14 = v7375;

    // 0x1414dc5b0: mov rcx, rax
    rcx = v7367;

    // 0x1414dc5bd: mov ebx, r10d
    rbx = t214;

    // 0x1414dc5c0: and ebx, r15d
    rbx = t215;

    // 0x1414dc5c3: mov edx, r10d
    rdx = t216;

    // 0x1414dc5c6: and edx, 0x2a35908
    rdx = t217;

    // 0x1414dc5cc: add edx, edx
    rdx = t218;

    // 0x1414dc5ce: lea r9d, [r10 + 0xaa35908]
    r9 = t219;

    // 0x1414dc5d5: and r9d, r15d
    r9 = t220;

    // 0x1414dc5d8: neg edx
    rdx = t221;

    // 0x1414dc5da: lea r11d, [r10 + rdx]
    r11 = t222;

    // 0x1414dc5de: add r11d, 0xaa35908
    r11 = t223;

    // 0x1414dc5e5: and r11d, r15d
    r11 = t224;

    // 0x1414dc5e8: mov rdx, r10
    rdx = v7300;

    // 0x1414dc5eb: shr rdx, 0x1c
    rdx = t225;

    // 0x1414dc5ef: mov esi, edx
    rsi = t226;

    // 0x1414dc5f1: and esi, r15d
    rsi = t227;

    // 0x1414dc5f4: mov r8, r10
    r8 = v7300;

    // 0x1414dc5f7: shr r8, 0x1b
    r8 = t228;

    // 0x1414dc5fb: and r8d, 0x6801905
    r8 = t229;

    // 0x1414dc607: seta dil
    rdi = t230;

    // 0x1414dc60e: adc edx, 0x3400c82
    rdx = t231;

    // 0x1414dc614: mov r9d, edx
    r9 = t231;

    // 0x1414dc617: sub r9d, r8d
    r9 = t232;

    // 0x1414dc61a: sub r9d, edi
    r9 = t233;

    // 0x1414dc61d: mov ebx, r9d
    rbx = t233;

    // 0x1414dc620: shl r9, 0x1c
    r9 = t234;

    // 0x1414dc624: or r11, r9
    r11 = t235;

    // 0x1414dc627: and ebx, r15d
    rbx = t236;

    // 0x1414dc62a: mov r9, r10
    r9 = v7300;

    // 0x1414dc62d: shr r9, 0x38
    r9 = t237;

    // 0x1414dc631: shr r10, 0x37
    r10 = t238;

    // 0x1414dc635: and r10b, 0xfe
    r10 = t239;

    // 0x1414dc639: and edx, r15d
    rdx = t240;

    // 0x1414dc63c: add r8d, edi
    r8 = t241;

    // 0x1414dc63f: neg r8d
    r8 = t242;

    // 0x1414dc649: sete r8b
    r8 = t243;

    // 0x1414dc64d: and dil, r8b
    rdi = t244;

    // 0x1414dc652: seta bl
    rbx = t245;

    // 0x1414dc655: or bl, dil
    rbx = t246;

    // 0x1414dc658: or bl, r10b
    rbx = t247;

    // 0x1414dc65d: adc r9b, 0
    r9 = t248;

    // 0x1414dc661: sub r9b, bl
    r9 = t249;

    // 0x1414dc664: add r9b, 0x7f
    r9 = t250;

    // 0x1414dc668: movzx edx, r9b
    rdx = t251;

    // 0x1414dc66c: shl rdx, 0x38
    rdx = t252;

    // 0x1414dc67a: and r11, rsi
    r11 = t253;

    // 0x1414dc67d: or r11, rdx
    r11 = t254;

    // 0x1414dc687: mov rdx, r11
    rdx = v7720;

    // 0x1414dc68a: sub rdx, r14
    rdx = t255;

    // 0x1414dc68d: sub rdx, rcx
    rdx = v7740;

    // 0x1414dc690: sub rax, rcx
    rax = v7367;

    // 0x1414dc693: add r14, rcx
    r14 = v7383;

    // 0x1414dc69b: sub rax, rdx
    rax = v7756;

    // 0x1414dc69e: add r14, rdx
    r14 = v7764;

    // 0x1414dc6a9: add r14, rax
    r14 = v7784;

    // 0x1414dc6b0: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5177;

    // 0x1414dc6ba: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2831;

    // 0x1414dc6c1: or eax, ecx
    rax = t256;

    // 0x1414dc6c3: lea esi, [rcx + r13]
    rsi = t257;

    // 0x1414dc6cd: mov r8, rcx
    r8 = v7830;

    // 0x1414dc6d0: mov r10d, esi
    r10 = t257;

    // 0x1414dc6e4: and esi, edx
    rsi = t258;

    // 0x1414dc6e9: mov rax, r13
    rax = v7826;

    // 0x1414dc6f6: mov r9, r8
    r9 = v7850;

    // 0x1414dc6f9: mov rbx, r8
    rbx = v7850;

    // 0x1414dc6fc: shr r9, 0x17
    r9 = t259;

    // 0x1414dc700: lea r8d, [rax + r9]
    r8 = t260;

    // 0x1414dc704: or eax, r9d
    rax = t261;

    // 0x1414dc70c: seta r15b
    r15 = t262;

    // 0x1414dc715: seta dil
    rdi = t263;

    // 0x1414dc719: add r8d, r15d
    r8 = t264;

    // 0x1414dc71c: mov ecx, r8d
    rcx = t264;

    // 0x1414dc71f: and ecx, edx
    rcx = t265;

    // 0x1414dc721: sub r8d, eax
    r8 = t266;

    // 0x1414dc724: sub r8d, edi
    r8 = t267;

    // 0x1414dc727: and edx, r8d
    rdx = t268;

    // 0x1414dc72a: shl r8, 0x17
    r8 = t269;

    // 0x1414dc72e: or r10, r8
    r10 = v8018;

    // 0x1414dc731: mov rsi, rbx
    rsi = v7919;

    // 0x1414dc734: mov r12, rbx
    r12 = v7919;

    // 0x1414dc737: shr rsi, 0x2e
    rsi = t270;

    // 0x1414dc73b: mov r8, r13
    r8 = v7826;

    // 0x1414dc745: or ebx, esi
    rbx = t271;

    // 0x1414dc74d: seta r14b
    r14 = t272;

    // 0x1414dc751: add r9d, r15d
    r9 = t273;

    // 0x1414dc75e: sete r11b
    r11 = t274;

    // 0x1414dc762: and r11d, r15d
    r11 = t275;

    // 0x1414dc765: or r11d, r14d
    r11 = t276;

    // 0x1414dc76d: seta r9b
    r9 = t277;

    // 0x1414dc771: add eax, edi
    rax = t278;

    // 0x1414dc773: neg eax
    rax = t279;

    // 0x1414dc77c: sete cl
    rcx = t280;

    // 0x1414dc77f: and ecx, edi
    rcx = t281;

    // 0x1414dc781: or ecx, r9d
    rcx = t282;

    // 0x1414dc784: add ecx, ebx
    rcx = t283;

    // 0x1414dc786: add r8d, esi
    r8 = t284;

    // 0x1414dc789: add r8d, r11d
    r8 = t285;

    // 0x1414dc78c: sub r8d, ecx
    r8 = t286;

    // 0x1414dc799: and r14, r10
    r14 = t287;

    // 0x1414dc79c: shl r8, 0x2e
    r8 = t288;

    // 0x1414dc7a0: or r14, r8
    r14 = t289;

    // 0x1414dc7ac: or rdx, qword ptr [rbp - 0x38]
    rdx = v6690;

    // 0x1414dc7b4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3309;

    // 0x1414dc7bb: or rcx, qword ptr [rbp - 0x18]
    rcx = v6299;

    // 0x1414dc7bf: or rcx, qword ptr [rbp - 0x20]
    rcx = v5877;

    // 0x1414dc7c3: or rcx, rdx
    rcx = v8284;

    // 0x1414dc7c6: mov r11, r12
    r11 = v8034;

    // 0x1414dc7c9: sub r12, r14
    r12 = t290;

    // 0x1414dc7cc: imul rcx, r12
    rcx = t291;

    // 0x1414dc7d0: mov rsi, rcx
    rsi = v8308;

    // 0x1414dc7e4: sub rcx, r14
    rcx = t292;

    // 0x1414dc7e7: sub rcx, rsi
    rcx = t293;

    // 0x1414dc7f4: add rdx, rcx
    rdx = t294;

    // 0x1414dc7f7: sub r12, rsi
    r12 = t295;

    // 0x1414dc7fa: lea rcx, [rsi + r14]
    rcx = t296;

    // 0x1414dc803: add rcx, rdx
    rcx = v8357;

    // 0x1414dc806: sub r12, rdx
    r12 = v8349;

    // 0x1414dc809: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6904;

    // 0x1414dc811: add r12, rcx
    r12 = v8363;

    // 0x1414dc81a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2935;

    // 0x1414dc81e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2805;

    // 0x1414dc822: sub rcx, rdx
    rcx = t297;

    // 0x1414dc82b: or rax, rsi
    rax = v8414;

    // 0x1414dc835: imul rcx, rax
    rcx = v8404;

    // 0x1414dc839: add rcx, rdx
    rcx = t298;

    // 0x1414dc84a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2844;

    // 0x1414dc866: add rdx, rcx
    rdx = v8464;

    // 0x1414dc872: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5177;

    // 0x1414dc87e: mov edx, dword ptr [rbp - 0x9c]
    rdx = t257;

    // 0x1414dc884: and edx, edi
    rdx = t299;

    // 0x1414dc886: mov r13, qword ptr [rbp - 0x68]
    r13 = v7854;

    // 0x1414dc88d: mov r15, r9
    r15 = v8505;

    // 0x1414dc89a: mov rcx, r11
    rcx = v8298;

    // 0x1414dc89d: shr rcx, 0x1e
    rcx = t300;

    // 0x1414dc8a1: lea r11d, [r15 + rcx]
    r11 = t301;

    // 0x1414dc8a5: or r15d, ecx
    r15 = t302;

    // 0x1414dc8ac: mov eax, edx
    rax = t299;

    // 0x1414dc8ae: seta sil
    rsi = t303;

    // 0x1414dc8b7: seta dl
    rdx = t304;

    // 0x1414dc8ba: add r11d, esi
    r11 = t305;

    // 0x1414dc8bd: mov ebx, r11d
    rbx = t305;

    // 0x1414dc8c0: and ebx, edi
    rbx = t306;

    // 0x1414dc8c2: sub r11d, r15d
    r11 = t307;

    // 0x1414dc8c5: sub r11d, edx
    r11 = t308;

    // 0x1414dc8c8: and edi, r11d
    rdi = t309;

    // 0x1414dc8cb: shl r11, 0x1e
    r11 = t310;

    // 0x1414dc8cf: or r13, r11
    r13 = v8654;

    // 0x1414dc8d2: mov r11, r9
    r11 = v8505;

    // 0x1414dc8d9: mov rax, qword ptr [rbp - 0xc8]
    rax = v2831;

    // 0x1414dc8e0: shr rax, 0x3c
    rax = t311;

    // 0x1414dc8e7: or r8b, al
    r8 = t312;

    // 0x1414dc8ed: seta r10b
    r10 = t313;

    // 0x1414dc8f1: add ecx, esi
    rcx = t314;

    // 0x1414dc8f9: sete cl
    rcx = t315;

    // 0x1414dc8fc: and sil, cl
    rsi = t316;

    // 0x1414dc8ff: or sil, r10b
    rsi = t317;

    // 0x1414dc904: seta cl
    rcx = t318;

    // 0x1414dc907: add r15d, edx
    r15 = t319;

    // 0x1414dc90a: neg r15d
    r15 = t320;

    // 0x1414dc914: sete bl
    rbx = t321;

    // 0x1414dc917: add r11b, al
    r11 = t312;

    // 0x1414dc91a: add r11b, sil
    r11 = t322;

    // 0x1414dc91d: and dl, bl
    rdx = t323;

    // 0x1414dc91f: or dl, cl
    rdx = t324;

    // 0x1414dc921: add dl, r8b
    rdx = t325;

    // 0x1414dc924: sub r11b, dl
    r11 = t326;

    // 0x1414dc931: and rax, r13
    rax = t327;

    // 0x1414dc934: movzx ecx, r11b
    rcx = t328;

    // 0x1414dc938: shl rcx, 0x3c
    rcx = t329;

    // 0x1414dc93c: or rax, rcx
    rax = t330;

    // 0x1414dc93f: sub r14, rax
    r14 = t331;

    // 0x1414dc942: imul r14, qword ptr [rbp - 0x28]
    r14 = v8847;

    // 0x1414dc947: add r14, rax
    r14 = t332;

    // 0x1414dc94a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6690;

    // 0x1414dc94e: or rsi, qword ptr [rbp - 0x18]
    rsi = v6299;

    // 0x1414dc952: or rsi, qword ptr [rbp - 0x20]
    rsi = v5877;

    // 0x1414dc956: mov r15, qword ptr [rbp - 0x110]
    r15 = v2954;

    // 0x1414dc95d: sub r15, r14
    r15 = t333;

    // 0x1414dc960: imul rsi, r15
    rsi = t334;

    // 0x1414dc96e: mov r10, r9
    r10 = v8505;

    // 0x1414dc9bb: or r9, rdi
    r9 = v9015;

    // 0x1414dc9d7: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2673;

    // 0x1414dc9de: mov r10, qword ptr [rbp - 0x30]
    r10 = v6906;

    // 0x1414dc9e5: mov r8, qword ptr [rbp - 0x80]
    r8 = v7281;

    // 0x1414dc9ed: mov r8, qword ptr [rbp - 0x78]
    r8 = v7807;

    // 0x1414dc9f9: mov r8, qword ptr [rbp - 0x58]
    r8 = v8443;

    // 0x1414dca04: mov r8, qword ptr [rbp - 0x40]
    r8 = v8484;

    // 0x1414dca0f: mov r12, rdi
    r12 = v9077;

    // 0x1414dca3b: sub r9, r14
    r9 = t335;

    // 0x1414dca3e: add r9, rax
    r9 = v9224;

    // 0x1414dca41: lea rax, [r14 + rsi]
    rax = t336;

    // 0x1414dca45: sub r9, rsi
    r9 = t337;

    // 0x1414dca48: mov rcx, r15
    rcx = v8885;

    // 0x1414dca4b: sub rcx, rsi
    rcx = t338;

    // 0x1414dca4e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6727;

    // 0x1414dca56: add rax, r9
    rax = v9240;

    // 0x1414dca59: sub rcx, r9
    rcx = v9252;

    // 0x1414dca5c: mov r14, qword ptr [rbp - 0x50]
    r14 = v6904;

    // 0x1414dca64: add rcx, rax
    rcx = v9266;

    // 0x1414dca6e: mov rax, qword ptr [rbp - 0x118]
    rax = v3411;

    // 0x1414dca75: or rax, qword ptr [rbp - 0x70]
    rax = v9307;

    // 0x1414dca79: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2967;

    // 0x1414dca80: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5050;

    // 0x1414dca8a: imul rcx, rax
    rcx = v9320;

    // 0x1414dca9b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2846;

    // 0x1414dcaa5: sub rax, rcx
    rax = v9344;

    // 0x1414dcaa8: mov rsi, rcx
    rsi = v9332;

    // 0x1414dcab8: mov eax, dword ptr [rbp - 0xa0]
    rax = t62;

    // 0x1414dcabe: and al, byte ptr [rbp - 0x44]
    rax = t339;

    // 0x1414dcac1: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3183;

    // 0x1414dcad2: movzx eax, al
    rax = t340;

    // 0x1414dcad5: or rax, rdx
    rax = t341;

    // 0x1414dcae2: imul rdx, rax
    rdx = t342;

    // 0x1414dcaea: sub rdx, rsi
    rdx = v9404;

    // 0x1414dcaed: add rsi, rcx
    rsi = v9408;

    // 0x1414dcaf0: sub rdx, rcx
    rdx = v9412;

    // 0x1414dcaf7: add rdx, rsi
    rdx = v9420;

    // 0x1414dcb02: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3566;

    // 0x1414dcb09: mov rax, qword ptr [rbp - 0x128]
    rax = v2980;

    // 0x1414dcb10: sub rax, rsi
    rax = t343;

    // 0x1414dcb13: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8421;

    // 0x1414dcb1a: imul rax, rdx
    rax = v9463;

    // 0x1414dcb1e: add rax, rsi
    rax = t344;

    // 0x1414dcb29: mov rax, qword ptr [rbp - 0xb8]
    rax = v2993;

    // 0x1414dcb30: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7720;

    // 0x1414dcb37: sub rax, rcx
    rax = t345;

    // 0x1414dcb3a: imul rax, rdx
    rax = v9500;

    // 0x1414dcb3e: add rax, rcx
    rax = t346;

    // 0x1414dcb56: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6422;

    // 0x1414dcb5d: sub rsi, rdi
    rsi = v9459;

    // 0x1414dcb60: mov rcx, rsi
    rcx = v9542;

    // 0x1414dcb63: mov r8, qword ptr [rbp - 0x20]
    r8 = v5877;

    // 0x1414dcb67: imul rcx, r8
    rcx = t347;

    // 0x1414dcb6b: sub rax, rdi
    rax = v9533;

    // 0x1414dcb6e: sub rax, rcx
    rax = t348;

    // 0x1414dcb7b: add rdx, rax
    rdx = t349;

    // 0x1414dcb7e: mov r10, qword ptr [rbp - 0x18]
    r10 = v6299;

    // 0x1414dcb86: add rdx, rcx
    rdx = v9554;

    // 0x1414dcb89: mov rcx, rsi
    rcx = v9542;

    // 0x1414dcb8c: sub rcx, rdx
    rcx = t350;

    // 0x1414dcb8f: mov rax, rcx
    rax = v9600;

    // 0x1414dcb92: mov r11, qword ptr [rbp - 0x38]
    r11 = v6690;

    // 0x1414dcb9a: add rdx, rax
    rdx = v9590;

    // 0x1414dcb9d: sub rcx, rax
    rcx = v9600;

    // 0x1414dcba0: mov rax, rdi
    rax = v9540;

    // 0x1414dcba3: add rax, rdx
    rax = v9616;

    // 0x1414dcba6: neg rdx
    rdx = t351;

    // 0x1414dcbad: add rax, rdx
    rax = v9634;

    // 0x1414dcbb0: mov rsi, rax
    rsi = v9654;

    // 0x1414dcbb3: mov rax, rcx
    rax = v9624;

    // 0x1414dcbb6: sub rax, rdx
    rax = v9664;

    // 0x1414dcbbd: add rax, rsi
    rax = v9662;

    // 0x1414dcbd2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5948;

    // 0x1414dcbd9: sub rax, rcx
    rax = t352;

    // 0x1414dcbdc: add rcx, qword ptr [rbp - 0xd0]
    rcx = t353;

    // 0x1414dcbe3: mov rdx, rcx
    rdx = v9709;

    // 0x1414dcbf0: add rcx, rdx
    rcx = t354;

    // 0x1414dcbf7: add rcx, rax
    rcx = v9721;

    // 0x1414dcc02: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5584;

    // 0x1414dcc09: or rcx, qword ptr [rbp - 0x28]
    rcx = v5848;

    // 0x1414dcc17: imul rax, rcx
    rax = v9761;

    // 0x1414dcc2c: imul r9, rcx
    r9 = v9769;

    // 0x1414dcc3e: imul rcx, r8
    rcx = t355;

    // 0x1414dcc42: sub r9, rcx
    r9 = t356;

    // 0x1414dcc4f: add rdx, r9
    rdx = t357;

    // 0x1414dcc56: sub r9, rdx
    r9 = v9789;

    // 0x1414dcc63: add rdi, r9
    rdi = t358;

    // 0x1414dcc6a: sub r9, rdi
    r9 = v9811;

    // 0x1414dcc77: add r8, r9
    r8 = t359;

    // 0x1414dcc7e: sub r9, r8
    r9 = v9833;

    // 0x1414dcc81: add r9, rsi
    r9 = t360;

    // 0x1414dcc8c: add rax, rcx
    rax = t361;

    // 0x1414dcc8f: add rax, rdx
    rax = v9883;

    // 0x1414dcc92: add rax, rdi
    rax = v9891;

    // 0x1414dcc95: add rax, r8
    rax = v9899;

    // 0x1414dcc98: add rax, r9
    rax = v9907;

    // 0x1414dcca5: add rcx, rax
    rcx = t362;

    // 0x1414dcca8: add rcx, qword ptr [rbp - 0x30]
    rcx = t363;

    // 0x1414dccb3: pop rbp
    rbp = v2057;

    // 0x1403dbecb: mov rsp, r12
    rsp = v9155;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9092;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9105;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8385;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9129;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9288;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9440;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9477;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9512;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9678;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9973;

    // 0x14014ff7b: mov rax, rcx
    rax = v9967;

    // 0x14014ff88: mov r10, rsi
    r10 = v10101;

    // 0x14014ff8b: imul r10, r8
    r10 = t364;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10109;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t365;

    // 0x14014ff96: mov rcx, r10
    rcx = v10109;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t366;

    // 0x14014ff9d: shr rbx, cl
    rbx = t367;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10023;

    // 0x14014ffa3: xor rbx, r10
    rbx = t368;

    // 0x14014ffa6: imul rbx, r8
    rbx = t369;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t370;

    // 0x14014ffad: shl rax, 0x30
    rax = t371;

    // 0x14014ffb1: or rax, r9
    rax = t372;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t373;

    // 0x14014ffc9: neg rcx
    rcx = t374;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t375;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t376;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t377;

    // 0x14014fff8: imul rdx, rbx
    rdx = t378;

    // 0x140150003: sub r9, rdx
    r9 = t379;

    // 0x140150006: mov rdx, rax
    rdx = v10165;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t380;
    *(uint8_t*)0x7fff001fee4e = t381;
    *(uint8_t*)0x7fff001fee4d = t382;
    *(uint8_t*)0x7fff001fee4c = t383;
    *(uint8_t*)0x7fff001fee4b = t384;
    *(uint8_t*)0x7fff001fee4a = t385;
    *(uint8_t*)0x7fff001fee49 = t386;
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
    *(uint8_t*)0x7fff001fee77 = t387;
    *(uint8_t*)0x7fff001fee76 = t388;
    *(uint8_t*)0x7fff001fee75 = t389;
    *(uint8_t*)0x7fff001fee74 = t390;
    *(uint8_t*)0x7fff001fee73 = t391;
    *(uint8_t*)0x7fff001fee72 = t392;
    *(uint8_t*)0x7fff001fee71 = t393;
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
    *(uint8_t*)0x7fff001fee97 = t394;
    *(uint8_t*)0x7fff001fee96 = t395;
    *(uint8_t*)0x7fff001fee95 = t396;
    *(uint8_t*)0x7fff001fee94 = t397;
    *(uint8_t*)0x7fff001fee93 = t398;
    *(uint8_t*)0x7fff001fee92 = t399;
    *(uint8_t*)0x7fff001fee91 = t400;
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
    *(uint8_t*)0x7fff001feecf = t401;
    *(uint8_t*)0x7fff001feece = t402;
    *(uint8_t*)0x7fff001feecd = t403;
    *(uint8_t*)0x7fff001feecc = t404;
    *(uint8_t*)0x7fff001feecb = t405;
    *(uint8_t*)0x7fff001feeca = t406;
    *(uint8_t*)0x7fff001feec9 = t407;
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
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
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
    *(uint8_t*)0x7fff001fef2f = t415;
    *(uint8_t*)0x7fff001fef2e = t416;
    *(uint8_t*)0x7fff001fef2d = t417;
    *(uint8_t*)0x7fff001fef2c = t418;
    *(uint8_t*)0x7fff001fef2b = t419;
    *(uint8_t*)0x7fff001fef2a = t420;
    *(uint8_t*)0x7fff001fef29 = t421;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t422;
    *(uint8_t*)0x7fff001fef3e = t423;
    *(uint8_t*)0x7fff001fef3d = t424;
    *(uint8_t*)0x7fff001fef3c = t425;
    *(uint8_t*)0x7fff001fef3b = t426;
    *(uint8_t*)0x7fff001fef3a = t427;
    *(uint8_t*)0x7fff001fef39 = t428;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t429;
    *(uint8_t*)0x7fff001fef46 = t430;
    *(uint8_t*)0x7fff001fef45 = t431;
    *(uint8_t*)0x7fff001fef44 = t432;
    *(uint8_t*)0x7fff001fef43 = t433;
    *(uint8_t*)0x7fff001fef42 = t434;
    *(uint8_t*)0x7fff001fef41 = t435;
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
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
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
    *(uint8_t*)0x7fff001fef97 = t443;
    *(uint8_t*)0x7fff001fef96 = t444;
    *(uint8_t*)0x7fff001fef95 = t445;
    *(uint8_t*)0x7fff001fef94 = t446;
    *(uint8_t*)0x7fff001fef93 = t447;
    *(uint8_t*)0x7fff001fef92 = t448;
    *(uint8_t*)0x7fff001fef91 = t449;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t450;
    *(uint8_t*)0x7fff001fef9e = t451;
    *(uint8_t*)0x7fff001fef9d = t452;
    *(uint8_t*)0x7fff001fef9c = t453;
    *(uint8_t*)0x7fff001fef9b = t454;
    *(uint8_t*)0x7fff001fef9a = t455;
    *(uint8_t*)0x7fff001fef99 = t456;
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
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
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

    // 0x14038d79e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410dad1d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410dad2e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414db699: push rbp
    *(uint8_t*)0x7fff001fee37 = t436;
    *(uint8_t*)0x7fff001fee36 = t437;
    *(uint8_t*)0x7fff001fee35 = t438;
    *(uint8_t*)0x7fff001fee34 = t439;
    *(uint8_t*)0x7fff001fee33 = t440;
    *(uint8_t*)0x7fff001fee32 = t441;
    *(uint8_t*)0x7fff001fee31 = t442;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414db6a8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc3;
    *(uint8_t*)0x7fff001fed66 = 0x39;
    *(uint8_t*)0x7fff001fed65 = 0xea;
    *(uint8_t*)0x7fff001fed64 = 0xa;
    *(uint8_t*)0x7fff001fed63 = 0x23;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x16;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1414db6b4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t464;
    *(uint8_t*)0x7fff001fedf6 = t465;
    *(uint8_t*)0x7fff001fedf5 = t466;
    *(uint8_t*)0x7fff001fedf4 = t467;
    *(uint8_t*)0x7fff001fedf3 = t468;
    *(uint8_t*)0x7fff001fedf2 = t469;
    *(uint8_t*)0x7fff001fedf1 = t470;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1414db6bd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t471;
    *(uint8_t*)0x7fff001fedae = t472;
    *(uint8_t*)0x7fff001fedad = t473;
    *(uint8_t*)0x7fff001fedac = t474;
    *(uint8_t*)0x7fff001fedab = t475;
    *(uint8_t*)0x7fff001fedaa = t476;
    *(uint8_t*)0x7fff001feda9 = t477;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x1414db6c9: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t478;
    *(uint8_t*)0x7fff001fed6e = t479;
    *(uint8_t*)0x7fff001fed6d = t480;
    *(uint8_t*)0x7fff001fed6c = t481;
    *(uint8_t*)0x7fff001fed6b = t482;
    *(uint8_t*)0x7fff001fed6a = t483;
    *(uint8_t*)0x7fff001fed69 = t484;
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x1414db6ea: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdd891d3e12279b8f;

    // 0x1414db700: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdd891d3e12279b90;

    // 0x1414db723: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x1414db745: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t485;
    *(uint8_t*)0x7fff001fedde = t486;
    *(uint8_t*)0x7fff001feddd = t487;
    *(uint8_t*)0x7fff001feddc = t488;
    *(uint8_t*)0x7fff001feddb = t489;
    *(uint8_t*)0x7fff001fedda = t490;
    *(uint8_t*)0x7fff001fedd9 = t491;
    *(uint64_t*)0x7fff001fedd8 = v2935;

    // 0x1414db75d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t492;
    *(uint8_t*)0x7fff001fed26 = t493;
    *(uint8_t*)0x7fff001fed25 = t494;
    *(uint8_t*)0x7fff001fed24 = t495;
    *(uint8_t*)0x7fff001fed23 = t496;
    *(uint8_t*)0x7fff001fed22 = t497;
    *(uint8_t*)0x7fff001fed21 = t498;
    *(uint64_t*)0x7fff001fed20 = v2954;

    // 0x1414db76c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2967;

    // 0x1414db77b: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t499;
    *(uint8_t*)0x7fff001fed0e = t500;
    *(uint8_t*)0x7fff001fed0d = t501;
    *(uint8_t*)0x7fff001fed0c = t502;
    *(uint8_t*)0x7fff001fed0b = t503;
    *(uint8_t*)0x7fff001fed0a = t504;
    *(uint8_t*)0x7fff001fed09 = t505;
    *(uint64_t*)0x7fff001fed08 = v2980;

    // 0x1414db78a: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t506;
    *(uint8_t*)0x7fff001fed7e = t507;
    *(uint8_t*)0x7fff001fed7d = t508;
    *(uint8_t*)0x7fff001fed7c = t509;
    *(uint8_t*)0x7fff001fed7b = t510;
    *(uint8_t*)0x7fff001fed7a = t511;
    *(uint8_t*)0x7fff001fed79 = t512;
    *(uint64_t*)0x7fff001fed78 = v2993;

    // 0x1414db799: mov qword ptr [rdx + r14], r9
    *(uint8_t*)0x7fff001fecff = t478;
    *(uint8_t*)0x7fff001fecfe = t479;
    *(uint8_t*)0x7fff001fecfd = t480;
    *(uint8_t*)0x7fff001fecfc = t481;
    *(uint8_t*)0x7fff001fecfb = t482;
    *(uint8_t*)0x7fff001fecfa = t483;
    *(uint8_t*)0x7fff001fecf9 = t484;
    *(uint64_t*)0x7fff001fecf8 = v2831;

    // 0x1414db7be: mov qword ptr [rdx + r14], r8
    *(uint8_t*)0x7fff001fecff = t485;
    *(uint8_t*)0x7fff001fecfe = t486;
    *(uint8_t*)0x7fff001fecfd = t487;
    *(uint8_t*)0x7fff001fecfc = t488;
    *(uint8_t*)0x7fff001fecfb = t489;
    *(uint8_t*)0x7fff001fecfa = t490;
    *(uint8_t*)0x7fff001fecf9 = t491;
    *(uint64_t*)0x7fff001fecf8 = v2935;

    // 0x1414db7e3: mov qword ptr [rdx + r14], r10
    *(uint8_t*)0x7fff001fecff = t506;
    *(uint8_t*)0x7fff001fecfe = t507;
    *(uint8_t*)0x7fff001fecfd = t508;
    *(uint8_t*)0x7fff001fecfc = t509;
    *(uint8_t*)0x7fff001fecfb = t510;
    *(uint8_t*)0x7fff001fecfa = t511;
    *(uint8_t*)0x7fff001fecf9 = t512;
    *(uint64_t*)0x7fff001fecf8 = v2993;

    // 0x1414db808: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2881;

    // 0x1414db80c: mov qword ptr [rax + r14], rdi
    *(uint8_t*)0x7fff001fecff = t499;
    *(uint8_t*)0x7fff001fecfe = t500;
    *(uint8_t*)0x7fff001fecfd = t501;
    *(uint8_t*)0x7fff001fecfc = t502;
    *(uint8_t*)0x7fff001fecfb = t503;
    *(uint8_t*)0x7fff001fecfa = t504;
    *(uint8_t*)0x7fff001fecf9 = t505;
    *(uint64_t*)0x7fff001fecf8 = v2980;

    // 0x1414db850: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x4f;
    *(uint8_t*)0x7fff001fed16 = 0x49;
    *(uint8_t*)0x7fff001fed15 = 0x78;
    *(uint8_t*)0x7fff001fed14 = 0x99;
    *(uint8_t*)0x7fff001fed13 = 0x82;
    *(uint8_t*)0x7fff001fed12 = 0x60;
    *(uint8_t*)0x7fff001fed11 = 0x69;
    *(uint64_t*)0x7fff001fed10 = v3183;

    // 0x1414db85e: mov qword ptr [rax + r14], rcx
    *(uint64_t*)0x7fff001fecf8 = v3196;

    // 0x1414db8a3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5a1dc3e2fc12417;

    // 0x1414db8aa: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3309;

    // 0x1414db8be: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5a1dc3e2fc12418;

    // 0x1414db8c5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3339;

    // 0x1414db8c9: mov qword ptr [rdx + r14], rdi
    *(uint8_t*)0x7fff001fecff = 0x4f;
    *(uint8_t*)0x7fff001fecfe = 0x49;
    *(uint8_t*)0x7fff001fecfd = 0x78;
    *(uint8_t*)0x7fff001fecfc = 0x99;
    *(uint8_t*)0x7fff001fecfb = 0x82;
    *(uint8_t*)0x7fff001fecfa = 0x60;
    *(uint8_t*)0x7fff001fecf9 = 0x69;
    *(uint64_t*)0x7fff001fecf8 = v3206;

    // 0x1414db8fa: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf1761b860fae4e37;

    // 0x1414db900: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3411;

    // 0x1414db913: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf1761b860fae4e38;

    // 0x1414db91c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3441;

    // 0x1414db923: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2952;

    // 0x1414db957: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3516;

    // 0x1414db96b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3545;

    // 0x1414db9cb: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3666;

    // 0x1414db9dc: cmp rdx, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x1414db9f4: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t514;
    *(uint8_t*)0x7fff001fed2e = t515;
    *(uint8_t*)0x7fff001fed2d = t516;
    *(uint8_t*)0x7fff001fed2c = t517;
    *(uint8_t*)0x7fff001fed2b = t518;
    *(uint8_t*)0x7fff001fed2a = t519;
    *(uint8_t*)0x7fff001fed29 = t520;
    *(uint64_t*)0x7fff001fed28 = v3566;

    // 0x1414dba2a: cmp rbx, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x1414dba31: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t514;
    *(uint8_t*)0x7fff001fedbe = t515;
    *(uint8_t*)0x7fff001fedbd = t516;
    *(uint8_t*)0x7fff001fedbc = t517;
    *(uint8_t*)0x7fff001fedbb = t518;
    *(uint8_t*)0x7fff001fedba = t519;
    *(uint8_t*)0x7fff001fedb9 = t520;
    *(uint64_t*)0x7fff001fedb8 = v3785;

    // 0x1414dba64: mov r15d, r9d
    *(bytes<0>*)<sym> = t522;

    // 0x1414dba77: cmp rbx, rax
    *(bytes<0>*)<sym> = t523;

    // 0x1414dba7e: mov dword ptr [rbp - 0x44], r9d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t524;
    *(uint32_t*)0x7fff001fedec = t525;

    // 0x1414dbafc: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1414dbb31: movzx eax, r15b
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x1414dbb35: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t528;
    *(uint8_t*)0x7fff001fed92 = t529;
    *(uint8_t*)0x7fff001fed91 = t530;
    *(uint8_t*)0x7fff001fed90 = v4090;
    *(uint32_t*)0x7fff001fed90 = v4091;

    // 0x1414dbb3b: and eax, r9d
    *(bytes<0>*)<sym> = t531;

    // 0x1414dbb47: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = t532;

    // 0x1414dbb80: cmp r15, rcx
    *(bytes<0>*)<sym> = t533;

    // 0x1414dbb8b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4200;

    // 0x1414dbb8f: mov edx, esi
    *(bytes<0>*)<sym> = t532;

    // 0x1414dbb91: and edx, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x1414dbb93: or edx, eax
    *(bytes<0>*)<sym> = t535;

    // 0x1414dbbcf: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4300;

    // 0x1414dbc54: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t536;
    *(uint8_t*)0x7fff001fede6 = t537;
    *(uint8_t*)0x7fff001fede5 = t538;
    *(uint8_t*)0x7fff001fede4 = t539;
    *(uint8_t*)0x7fff001fede3 = t540;
    *(uint8_t*)0x7fff001fede2 = t541;
    *(uint8_t*)0x7fff001fede1 = t542;
    *(uint64_t*)0x7fff001fede0 = v4266;

    // 0x1414dbd01: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x88;
    *(uint8_t*)0x7fff001fed9e = 0x24;
    *(uint8_t*)0x7fff001fed9d = 0x71;
    *(uint8_t*)0x7fff001fed9c = 0x92;
    *(uint8_t*)0x7fff001fed9b = 0x55;
    *(uint8_t*)0x7fff001fed9a = 0x37;
    *(uint8_t*)0x7fff001fed99 = 0x63;
    *(uint64_t*)0x7fff001fed98 = v2846;

    // 0x1414dbd0b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4663;

    // 0x1414dbdf0: cmp r13, rdi
    *(bytes<0>*)<sym> = v4763;

    // 0x1414dbdf7: cmp rax, rdi
    *(bytes<0>*)<sym> = v4900;

    // 0x1414dbe1d: cmp r15, rdx
    *(bytes<0>*)<sym> = v4918;

    // 0x1414dbe26: cmp r15, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414dbe3c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x81;
    *(uint8_t*)0x7fff001fed46 = 0x5b;
    *(uint8_t*)0x7fff001fed45 = 0xcb;
    *(uint8_t*)0x7fff001fed44 = 0x6e;
    *(uint8_t*)0x7fff001fed43 = 0x7c;
    *(uint8_t*)0x7fff001fed42 = 0x38;
    *(uint8_t*)0x7fff001fed41 = 0x24;
    *(uint64_t*)0x7fff001fed40 = v5050;

    // 0x1414dbfca: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc43a5cfdb093f5ca;

    // 0x1414dc014: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5167;

    // 0x1414dc01e: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5584;

    // 0x1414dc101: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5848;

    // 0x1414dc114: and eax, r8d
    *(bytes<0>*)<sym> = t543;

    // 0x1414dc11a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t544;
    *(uint8_t*)0x7fff001fee16 = t545;
    *(uint8_t*)0x7fff001fee15 = t546;
    *(uint8_t*)0x7fff001fee14 = t547;
    *(uint8_t*)0x7fff001fee13 = t548;
    *(uint8_t*)0x7fff001fee12 = t549;
    *(uint8_t*)0x7fff001fee11 = t550;
    *(uint64_t*)0x7fff001fee10 = v5877;

    // 0x1414dc14d: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t551;
    *(uint8_t*)0x7fff001fed56 = t552;
    *(uint8_t*)0x7fff001fed55 = t553;
    *(uint8_t*)0x7fff001fed54 = t554;
    *(uint8_t*)0x7fff001fed53 = t555;
    *(uint8_t*)0x7fff001fed52 = t556;
    *(uint8_t*)0x7fff001fed51 = t557;
    *(uint64_t*)0x7fff001fed50 = v5948;

    // 0x1414dc25a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xbc;

    // 0x1414dc278: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6299;

    // 0x1414dc33b: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6422;

    // 0x1414dc3e5: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6727;

    // 0x1414dc452: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5177;

    // 0x1414dc466: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t558;
    *(uint8_t*)0x7fff001fee06 = t559;
    *(uint8_t*)0x7fff001fee05 = t560;
    *(uint8_t*)0x7fff001fee04 = t561;
    *(uint8_t*)0x7fff001fee03 = t562;
    *(uint8_t*)0x7fff001fee02 = t563;
    *(uint8_t*)0x7fff001fee01 = t564;
    *(uint64_t*)0x7fff001fee00 = v6906;

    // 0x1414dc4d3: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6690;

    // 0x1414dc503: lea ecx, [rsi + rdi]
    *(bytes<0>*)<sym> = t565;

    // 0x1414dc51c: cmp sil, cl
    *(bytes<0>*)<sym> = t566;

    // 0x1414dc523: cmp cl, bl
    *(bytes<0>*)<sym> = t567;

    // 0x1414dc540: movzx esi, bl
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x1414dc561: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t570;
    *(uint8_t*)0x7fff001fedb6 = t571;
    *(uint8_t*)0x7fff001fedb5 = t572;
    *(uint8_t*)0x7fff001fedb4 = t573;
    *(uint8_t*)0x7fff001fedb3 = t574;
    *(uint8_t*)0x7fff001fedb2 = t575;
    *(uint8_t*)0x7fff001fedb1 = t576;
    *(uint64_t*)0x7fff001fedb0 = v7281;

    // 0x1414dc5bd: mov ebx, r10d
    *(bytes<0>*)<sym> = t577;

    // 0x1414dc5c0: and ebx, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x1414dc5c3: mov edx, r10d
    *(bytes<0>*)<sym> = t577;

    // 0x1414dc5c6: and edx, 0x2a35908
    *(bytes<0>*)<sym> = t579;

    // 0x1414dc5cc: add edx, edx
    *(bytes<0>*)<sym> = t580;

    // 0x1414dc5ce: lea r9d, [r10 + 0xaa35908]
    *(bytes<0>*)<sym> = t581;

    // 0x1414dc5d5: and r9d, r15d
    *(bytes<0>*)<sym> = t582;

    // 0x1414dc5d8: neg edx
    *(bytes<0>*)<sym> = t583;

    // 0x1414dc5da: lea r11d, [r10 + rdx]
    *(bytes<0>*)<sym> = t584;

    // 0x1414dc5de: add r11d, 0xaa35908
    *(bytes<0>*)<sym> = t585;

    // 0x1414dc5e5: and r11d, r15d
    *(bytes<0>*)<sym> = t586;

    // 0x1414dc5ef: mov esi, edx
    *(bytes<0>*)<sym> = t587;

    // 0x1414dc5f1: and esi, r15d
    *(bytes<0>*)<sym> = t588;

    // 0x1414dc5fb: and r8d, 0x6801905
    *(bytes<0>*)<sym> = t589;

    // 0x1414dc604: cmp r11d, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x1414dc60b: cmp r9d, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x1414dc60e: adc edx, 0x3400c82
    *(bytes<0>*)<sym> = t592;

    // 0x1414dc617: sub r9d, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x1414dc61a: sub r9d, edi
    *(bytes<0>*)<sym> = t594;

    // 0x1414dc627: and ebx, r15d
    *(bytes<0>*)<sym> = t595;

    // 0x1414dc639: and edx, r15d
    *(bytes<0>*)<sym> = t596;

    // 0x1414dc63c: add r8d, edi
    *(bytes<0>*)<sym> = t597;

    // 0x1414dc63f: neg r8d
    *(bytes<0>*)<sym> = t598;

    // 0x1414dc642: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t599;

    // 0x1414dc650: cmp ebx, edx
    *(bytes<0>*)<sym> = t600;

    // 0x1414dc65b: cmp edx, esi
    *(bytes<0>*)<sym> = t601;

    // 0x1414dc668: movzx edx, r9b
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x1414dc680: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t604;
    *(uint8_t*)0x7fff001fedae = t605;
    *(uint8_t*)0x7fff001fedad = t606;
    *(uint8_t*)0x7fff001fedac = t607;
    *(uint8_t*)0x7fff001fedab = t608;
    *(uint8_t*)0x7fff001fedaa = t609;
    *(uint8_t*)0x7fff001feda9 = t610;
    *(uint64_t*)0x7fff001feda8 = v7720;

    // 0x1414dc6a1: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6904;

    // 0x1414dc6ac: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t611;
    *(uint8_t*)0x7fff001fedbe = t612;
    *(uint8_t*)0x7fff001fedbd = t613;
    *(uint8_t*)0x7fff001fedbc = t614;
    *(uint8_t*)0x7fff001fedbb = t615;
    *(uint8_t*)0x7fff001fedba = t616;
    *(uint8_t*)0x7fff001fedb9 = t617;
    *(uint64_t*)0x7fff001fedb8 = v7807;

    // 0x1414dc6c1: or eax, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x1414dc6c3: lea esi, [rcx + r13]
    *(bytes<0>*)<sym> = t618;

    // 0x1414dc6c7: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = t619;
    *(uint8_t*)0x7fff001fed96 = t620;
    *(uint8_t*)0x7fff001fed95 = t621;
    *(uint8_t*)0x7fff001fed94 = t622;
    *(uint32_t*)0x7fff001fed94 = v7840;

    // 0x1414dc6d6: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7854;

    // 0x1414dc6e4: and esi, edx
    *(bytes<0>*)<sym> = t623;

    // 0x1414dc700: lea r8d, [rax + r9]
    *(bytes<0>*)<sym> = t624;

    // 0x1414dc704: or eax, r9d
    *(bytes<0>*)<sym> = t624;

    // 0x1414dc70a: cmp ecx, esi
    *(bytes<0>*)<sym> = t625;

    // 0x1414dc712: cmp r10d, esi
    *(bytes<0>*)<sym> = t625;

    // 0x1414dc719: add r8d, r15d
    *(bytes<0>*)<sym> = t626;

    // 0x1414dc71f: and ecx, edx
    *(bytes<0>*)<sym> = t627;

    // 0x1414dc721: sub r8d, eax
    *(bytes<0>*)<sym> = t628;

    // 0x1414dc724: sub r8d, edi
    *(bytes<0>*)<sym> = t629;

    // 0x1414dc727: and edx, r8d
    *(bytes<0>*)<sym> = t630;

    // 0x1414dc745: or ebx, esi
    *(bytes<0>*)<sym> = t631;

    // 0x1414dc74a: cmp r11d, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x1414dc751: add r9d, r15d
    *(bytes<0>*)<sym> = t633;

    // 0x1414dc757: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t634;

    // 0x1414dc762: and r11d, r15d
    *(bytes<0>*)<sym> = t635;

    // 0x1414dc765: or r11d, r14d
    *(bytes<0>*)<sym> = t636;

    // 0x1414dc76b: cmp edx, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x1414dc771: add eax, edi
    *(bytes<0>*)<sym> = t638;

    // 0x1414dc773: neg eax
    *(bytes<0>*)<sym> = t639;

    // 0x1414dc777: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t640;

    // 0x1414dc77f: and ecx, edi
    *(bytes<0>*)<sym> = t641;

    // 0x1414dc781: or ecx, r9d
    *(bytes<0>*)<sym> = t642;

    // 0x1414dc784: add ecx, ebx
    *(bytes<0>*)<sym> = t643;

    // 0x1414dc786: add r8d, esi
    *(bytes<0>*)<sym> = t631;

    // 0x1414dc789: add r8d, r11d
    *(bytes<0>*)<sym> = t644;

    // 0x1414dc78c: sub r8d, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x1414dc7b0: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8257;

    // 0x1414dc82e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8421;

    // 0x1414dc83c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t646;
    *(uint8_t*)0x7fff001fedde = t647;
    *(uint8_t*)0x7fff001feddd = t648;
    *(uint8_t*)0x7fff001feddc = t649;
    *(uint8_t*)0x7fff001feddb = t650;
    *(uint8_t*)0x7fff001fedda = t651;
    *(uint8_t*)0x7fff001fedd9 = t652;
    *(uint64_t*)0x7fff001fedd8 = v8443;

    // 0x1414dc869: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v8484;

    // 0x1414dc884: and edx, edi
    *(bytes<0>*)<sym> = t653;

    // 0x1414dc8a1: lea r11d, [r15 + rcx]
    *(bytes<0>*)<sym> = t654;

    // 0x1414dc8a5: or r15d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x1414dc8aa: cmp eax, edx
    *(bytes<0>*)<sym> = t655;

    // 0x1414dc8b4: cmp r13d, eax
    *(bytes<0>*)<sym> = t655;

    // 0x1414dc8ba: add r11d, esi
    *(bytes<0>*)<sym> = t656;

    // 0x1414dc8c0: and ebx, edi
    *(bytes<0>*)<sym> = t657;

    // 0x1414dc8c2: sub r11d, r15d
    *(bytes<0>*)<sym> = t658;

    // 0x1414dc8c5: sub r11d, edx
    *(bytes<0>*)<sym> = t659;

    // 0x1414dc8c8: and edi, r11d
    *(bytes<0>*)<sym> = t660;

    // 0x1414dc8ea: cmp r10d, ebx
    *(bytes<0>*)<sym> = t661;

    // 0x1414dc8f1: add ecx, esi
    *(bytes<0>*)<sym> = t662;

    // 0x1414dc8f3: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t663;

    // 0x1414dc902: cmp edi, ebx
    *(bytes<0>*)<sym> = t664;

    // 0x1414dc907: add r15d, edx
    *(bytes<0>*)<sym> = t665;

    // 0x1414dc90a: neg r15d
    *(bytes<0>*)<sym> = t666;

    // 0x1414dc90d: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t667;

    // 0x1414dc934: movzx ecx, r11b
    *(bytes<0>*)<sym> = t668;
    *(bytes<0>*)<sym> = t669;

    // 0x1414dc988: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414dc996: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1414dc9be: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414dc9cc: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414dc9d4: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x1414dc9e2: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = t670;
    *(uint8_t*)0x7fff001fee46 = t671;
    *(uint8_t*)0x7fff001fee45 = t672;
    *(uint8_t*)0x7fff001fee44 = t673;
    *(uint8_t*)0x7fff001fee43 = t674;
    *(uint8_t*)0x7fff001fee42 = t675;
    *(uint8_t*)0x7fff001fee41 = t676;
    *(uint64_t*)0x7fff001fee40 = v9079;

    // 0x1414dc9e9: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t677;
    *(uint8_t*)0x7fff001fee4e = t678;
    *(uint8_t*)0x7fff001fee4d = t679;
    *(uint8_t*)0x7fff001fee4c = t680;
    *(uint8_t*)0x7fff001fee4b = t681;
    *(uint8_t*)0x7fff001fee4a = t682;
    *(uint8_t*)0x7fff001fee49 = t683;
    *(uint64_t*)0x7fff001fee48 = v9092;

    // 0x1414dc9f1: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t684;
    *(uint8_t*)0x7fff001fee76 = t685;
    *(uint8_t*)0x7fff001fee75 = t686;
    *(uint8_t*)0x7fff001fee74 = t687;
    *(uint8_t*)0x7fff001fee73 = t688;
    *(uint8_t*)0x7fff001fee72 = t689;
    *(uint8_t*)0x7fff001fee71 = t690;
    *(uint64_t*)0x7fff001fee70 = v9105;

    // 0x1414dc9f5: mov qword ptr [rdi + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t691;
    *(uint8_t*)0x7fff001fee96 = t692;
    *(uint8_t*)0x7fff001fee95 = t693;
    *(uint8_t*)0x7fff001fee94 = t694;
    *(uint8_t*)0x7fff001fee93 = t695;
    *(uint8_t*)0x7fff001fee92 = t696;
    *(uint8_t*)0x7fff001fee91 = t697;
    *(uint64_t*)0x7fff001fee90 = v8385;

    // 0x1414dc9fd: mov qword ptr [rdi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t698;
    *(uint8_t*)0x7fff001feece = t699;
    *(uint8_t*)0x7fff001feecd = t700;
    *(uint8_t*)0x7fff001feecc = t701;
    *(uint8_t*)0x7fff001feecb = t702;
    *(uint8_t*)0x7fff001feeca = t703;
    *(uint8_t*)0x7fff001feec9 = t704;
    *(uint64_t*)0x7fff001feec8 = v9129;

    // 0x1414dca08: mov qword ptr [rdi + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9142;

    // 0x1414dca19: test eax, 0xff00001
    *(bytes<0>*)<sym> = 0xff00001;

    // 0x1414dca67: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t705;
    *(uint8_t*)0x7fff001fef2e = t706;
    *(uint8_t*)0x7fff001fef2d = t707;
    *(uint8_t*)0x7fff001fef2c = t708;
    *(uint8_t*)0x7fff001fef2b = t709;
    *(uint8_t*)0x7fff001fef2a = t710;
    *(uint8_t*)0x7fff001fef29 = t711;
    *(uint64_t*)0x7fff001fef28 = v9288;

    // 0x1414dcad2: movzx eax, al
    *(bytes<0>*)<sym> = t712;
    *(bytes<0>*)<sym> = t713;

    // 0x1414dcafa: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9440;

    // 0x1414dcb21: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t714;
    *(uint8_t*)0x7fff001fef96 = t715;
    *(uint8_t*)0x7fff001fef95 = t716;
    *(uint8_t*)0x7fff001fef94 = t717;
    *(uint8_t*)0x7fff001fef93 = t718;
    *(uint8_t*)0x7fff001fef92 = t719;
    *(uint8_t*)0x7fff001fef91 = t720;
    *(uint64_t*)0x7fff001fef90 = v9477;

    // 0x1414dcb41: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t721;
    *(uint8_t*)0x7fff001fef9e = t722;
    *(uint8_t*)0x7fff001fef9d = t723;
    *(uint8_t*)0x7fff001fef9c = t724;
    *(uint8_t*)0x7fff001fef9b = t725;
    *(uint8_t*)0x7fff001fef9a = t726;
    *(uint8_t*)0x7fff001fef99 = t727;
    *(uint64_t*)0x7fff001fef98 = v9512;

    // 0x1414dcbc0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t728;
    *(uint8_t*)0x7fff001fefb6 = t729;
    *(uint8_t*)0x7fff001fefb5 = t730;
    *(uint8_t*)0x7fff001fefb4 = t731;
    *(uint8_t*)0x7fff001fefb3 = t732;
    *(uint8_t*)0x7fff001fefb2 = t733;
    *(uint8_t*)0x7fff001fefb1 = t734;
    *(uint64_t*)0x7fff001fefb0 = v9678;

    // 0x1414dcbfa: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t735;
    *(uint8_t*)0x7fff001fefde = t736;
    *(uint8_t*)0x7fff001fefdd = t737;
    *(uint8_t*)0x7fff001fefdc = t738;
    *(uint8_t*)0x7fff001fefdb = t739;
    *(uint8_t*)0x7fff001fefda = t740;
    *(uint8_t*)0x7fff001fefd9 = t741;
    *(uint64_t*)0x7fff001fefd8 = v9733;

    // 0x1403dbece: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x1403dbed3;

    // 0x1403dbedb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xbe;
    *(uint64_t*)0x7fff001feff8 = 0x1403dbedf;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t742;
    *(uint8_t*)0x7fff001feff6 = t743;
    *(uint8_t*)0x7fff001feff5 = t744;
    *(uint8_t*)0x7fff001feff4 = t745;
    *(uint8_t*)0x7fff001feff3 = t746;
    *(uint8_t*)0x7fff001feff2 = t747;
    *(uint8_t*)0x7fff001feff1 = t748;
    *(uint64_t*)0x7fff001feff0 = v9979;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t749;
    *(uint8_t*)0x7fff001fefee = t750;
    *(uint8_t*)0x7fff001fefed = t751;
    *(uint8_t*)0x7fff001fefec = t752;
    *(uint8_t*)0x7fff001fefeb = t753;
    *(uint8_t*)0x7fff001fefea = t754;
    *(uint8_t*)0x7fff001fefe9 = t755;
    *(uint64_t*)0x7fff001fefe8 = v9987;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t756;
    *(uint8_t*)0x7fff001fefe6 = t757;
    *(uint8_t*)0x7fff001fefe5 = t758;
    *(uint8_t*)0x7fff001fefe4 = t759;
    *(uint8_t*)0x7fff001fefe3 = t760;
    *(uint8_t*)0x7fff001fefe2 = t761;
    *(uint8_t*)0x7fff001fefe1 = t762;
    *(uint64_t*)0x7fff001fefe0 = v10019;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t763;
    *(uint8_t*)0x7fff001fefde = t764;
    *(uint8_t*)0x7fff001fefdd = t765;
    *(uint8_t*)0x7fff001fefdc = t766;
    *(uint8_t*)0x7fff001fefdb = t767;
    *(uint8_t*)0x7fff001fefda = t768;
    *(uint8_t*)0x7fff001fefd9 = t769;
    *(uint64_t*)0x7fff001fefd8 = v10017;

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
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;
```
