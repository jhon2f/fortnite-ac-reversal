# Devirtualized pseudocode — chain bdll_1803abe5e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803abe5e` |
| seed | `0xd2f0a3dbe3080e2d` |
| insns_emulated | `3451` |
| expected_insns | `1022` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x260b6f9be64fefea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 974 |
| raw mem_writes | 5796 |
| stmts after lifting | 2120 |
| constant-only writes before fold | 980 |
| constant-only writes after fold  | 980 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 475 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x260b6f9be64fdd6c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x260b6f9be64fefec
```

## CSE common sub-expressions

```
    t1 = (v2952 ^ v2950)
    t2 = (v2954 * v2950)
    t3 = (v2965 >> 0x3c)
    t4 = (v2974 >> 0x20)
    t5 = (v2976 >> (zext<64>(extract<7:0>(v2967)) & 0x3f))
    t6 = (v2983 ^ v2961)
    t7 = (v2998 * v2950)
    t8 = (v3011 ^ v3009)
    t9 = (v3013 * v3009)
   t10 = (v3024 >> 0x3c)
   t11 = (v3033 >> 0x20)
   t12 = (v3035 >> (zext<64>(extract<7:0>(v3026)) & 0x3f))
   t13 = (v3042 ^ v3020)
   t14 = (v3049 * v3009)
   t15 = (v3056 ^ v3005)
   t16 = (v3069 ^ v3060)
   t17 = (v3080 ^ v3078)
   t18 = (v3093 * v3078)
   t19 = (v3104 >> 0x3c)
   t20 = (v3113 >> 0x20)
   t21 = (v3115 >> (zext<64>(extract<7:0>(v3106)) & 0x3f))
   t22 = (v3122 ^ v3100)
   t23 = (v3129 * v3078)
   t24 = (v3136 ^ v3067)
   t25 = (v3158 ^ v3140)
   t26 = (v3160 | v3071)
   t27 = concat(0x0, ((v3179 == 1) ? 0x1 : 0x0))
   t28 = (v3185 ^ v3183)
   t29 = (v3187 * v3183)
   t30 = (v3198 >> 0x3c)
   t31 = (v3207 >> 0x20)
   t32 = (v3209 >> (zext<64>(extract<7:0>(v3200)) & 0x3f))
   t33 = (v3216 ^ v3194)
   t34 = (v3223 * v3183)
   t35 = (v3230 ^ v3067)
   t36 = concat(0x0, ((v3249 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3255)
   t38 = (v3274 * v3256)
   t39 = (v3276 + v2234)
   t40 = (v3405 * v3338)
   t41 = (v3413 & v3411)
   t42 = (v3422 & v3411)
   t43 = (v3431 + 0x1c)
   t44 = (v3433 & v3411)
   t45 = (v3457 >> 0x23)
   t46 = zext<?>(v3466)
   t47 = zext<?>(v3511)
   t48 = (v3512 << 0x23)
   t49 = (v3520 | v3443)
   t50 = (v3536 - v3527)
   t51 = concat(extract<63:8>(v3407), 0x0)
   t52 = (v3681 & v3411)
   t53 = (v3690 + 0x1c)
   t54 = (v3692 & v3411)
   t55 = zext<?>(v3716)
   t56 = concat(0x0, (((~(v3734) & ~(v3738)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v3750)
   t58 = (v3751 << 0x23)
   t59 = (v3759 | v3700)
   t60 = (v3784 - v3766)
   t61 = (v3809 * v3325)
   t62 = zext<?>(v3815)
   t63 = concat(extract<63:8>(v3816), 0x0)
   t64 = zext<?>(v3825)
   t65 = zext<?>(v3832)
   t66 = concat(extract<63:8>(v3826), (extract<7:0>((v3550 + v3811)) - extract<7:0>((v3818 + v3818))))
   t67 = zext<?>(v3843)
   t68 = concat(extract<63:8>(v3844), 0x0)
   t69 = zext<?>(v3853)
   t70 = zext<?>(v3856)
   t71 = concat(extract<63:8>(v3857), 0x0)
   t72 = zext<?>(v3871)
   t73 = concat(extract<63:8>(v3872), (extract<7:0>(v3828) & 0x7))
   t74 = concat(extract<63:8>(v3830), (extract<7:0>((v3550 + v3811)) & 0x7))
   t75 = zext<?>(v3888)
   t76 = concat(extract<63:8>(v3889), 0x0)
   t77 = zext<?>(v3898)
   t78 = zext<?>(v3914)
   t79 = zext<?>(v3922)
   t80 = concat(extract<63:8>(v3915), (extract<7:0>(v3914) & 0x7))
   t81 = concat(0x0, (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0))
   t82 = concat(extract<63:8>(v3826), ((extract<7:0>((v3550 + v3811)) - extract<7:0>((v3818 + v3818))) & 0x7))
   t83 = concat(extract<63:8>(v3828), (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0))
   t84 = concat(extract<63:8>(v3923), (extract<7:0>((v3891 + v3915)) + (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)))
   t85 = zext<?>(v3967)
   t86 = concat(extract<63:8>(v3923), ((extract<7:0>((v3891 + v3915)) + (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) - (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)))
   t87 = zext<?>(v3986)
   t88 = concat(extract<63:8>(v3923), (((extract<7:0>((v3891 + v3915)) + (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) - (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) << 0x3))
   t89 = concat(extract<63:8>(v3923), ((((extract<7:0>((v3891 + v3915)) + (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) - (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v3550 + v3811)) - extract<7:0>((v3818 + v3818))) & 0x7)))
   t90 = zext<?>(v4003)
   t91 = concat(extract<63:8>(v3968), ((extract<7:0>((v3891 + v3915)) + (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) & 0x7))
   t92 = concat(extract<63:8>(v3987), (((extract<7:0>((v3891 + v3915)) + (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) - (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) & 0x7))
   t93 = zext<?>(v4027)
   t94 = concat(extract<63:8>(v4028), (extract<7:0>(v3901) >> 0x6))
   t95 = concat(extract<63:8>(v3915), (((~(v4046) & ~(v4050)) == 1) ? 0x1 : 0x0))
   t96 = concat(extract<63:8>(v3889), (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0))
   t97 = concat(extract<63:8>(v3826), ((v4067 == 1) ? 0x1 : 0x0))
   t98 = concat(extract<63:8>(v3826), (((v4067 == 1) ? 0x1 : 0x0) & (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)))
   t99 = concat(extract<63:8>(v3826), ((((v4067 == 1) ? 0x1 : 0x0) & (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) | (((~(v4046) & ~(v4050)) == 1) ? 0x1 : 0x0)))
  t100 = concat(extract<63:8>(v3968), (((~(v4087) & ~(v4091)) == 1) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v3857), (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0))
  t102 = concat(extract<63:8>(v3857), -((((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)))
  t103 = concat(0x0, ((v4116 == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, (((v4116 == 1) ? 0x1 : 0x0) & (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)))
  t105 = concat(0x0, ((((v4116 == 1) ? 0x1 : 0x0) & (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) | (((~(v4087) & ~(v4091)) == 1) ? 0x1 : 0x0)))
  t106 = (v4136 ^ v4134)
  t107 = (v4138 * v4134)
  t108 = (v4149 >> 0x3c)
  t109 = (v4158 >> 0x20)
  t110 = (v4160 >> (zext<64>(extract<7:0>(v4151)) & 0x3f))
  t111 = (v4167 ^ v4145)
  t112 = (v4190 * v4134)
  t113 = (v4197 ^ v3067)
  t114 = (v4208 + v4201)
  t115 = concat(extract<63:8>(v4028), ((extract<7:0>(v3901) >> 0x6) + ((((v4067 == 1) ? 0x1 : 0x0) & (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) | (((~(v4046) & ~(v4050)) == 1) ? 0x1 : 0x0))))
  t116 = concat(extract<63:8>(v4028), (((extract<7:0>(v3901) >> 0x6) + ((((v4067 == 1) ? 0x1 : 0x0) & (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) | (((~(v4046) & ~(v4050)) == 1) ? 0x1 : 0x0))) - ((((v4116 == 1) ? 0x1 : 0x0) & (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) | (((~(v4087) & ~(v4091)) == 1) ? 0x1 : 0x0))))
  t117 = concat(extract<63:8>(v4028), ((((extract<7:0>(v3901) >> 0x6) + ((((v4067 == 1) ? 0x1 : 0x0) & (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) | (((~(v4046) & ~(v4050)) == 1) ? 0x1 : 0x0))) - ((((v4116 == 1) ? 0x1 : 0x0) & (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) | (((~(v4087) & ~(v4091)) == 1) ? 0x1 : 0x0))) << 0x6))
  t118 = concat(extract<63:8>(v4538), (((((extract<7:0>((v3891 + v3915)) + (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) - (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v3550 + v3811)) - extract<7:0>((v3818 + v3818))) & 0x7)) & 0x3f))
  t119 = concat(extract<63:8>(v4538), ((((((extract<7:0>((v3891 + v3915)) + (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) - (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v3550 + v3811)) - extract<7:0>((v3818 + v3818))) & 0x7)) & 0x3f) | ((((extract<7:0>(v3901) >> 0x6) + ((((v4067 == 1) ? 0x1 : 0x0) & (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) | (((~(v4046) & ~(v4050)) == 1) ? 0x1 : 0x0))) - ((((v4116 == 1) ? 0x1 : 0x0) & (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) | (((~(v4087) & ~(v4091)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t120 = (v4210 * v3256)
  t121 = (v4587 - v4561)
  t122 = (v4621 ^ v4619)
  t123 = (v4623 * v4619)
  t124 = (v4634 >> 0x3c)
  t125 = (v4643 >> 0x20)
  t126 = (v4645 >> (zext<64>(extract<7:0>(v4636)) & 0x3f))
  t127 = (v4652 ^ v4630)
  t128 = (v4668 ^ v4666)
  t129 = (v4670 * v4666)
  t130 = (v4681 >> 0x3c)
  t131 = (v4690 >> 0x20)
  t132 = (v4692 >> (zext<64>(extract<7:0>(v4683)) & 0x3f))
  t133 = (v4659 * v4619)
  t134 = (v4699 ^ v4677)
  t135 = (v4710 * v4666)
  t136 = (v4717 ^ v4706)
  t137 = (v4730 ^ v4728)
  t138 = (v4732 * v4728)
  t139 = (v4743 >> 0x3c)
  t140 = (v4752 >> 0x20)
  t141 = (v4754 >> (zext<64>(extract<7:0>(v4745)) & 0x3f))
  t142 = (v4768 ^ v4721)
  t143 = (v4761 ^ v4739)
  t144 = (v4777 * v4728)
  t145 = (v4784 ^ v4706)
  t146 = (v4795 ^ v4788)
  t147 = (v4797 | v4770)
  t148 = (v4813 ^ v4811)
  t149 = (v4826 * v4811)
  t150 = (v4837 >> 0x3c)
  t151 = (v4846 >> 0x20)
  t152 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
  t153 = (v4855 ^ v4833)
  t154 = (v4862 * v4811)
  t155 = (v4869 ^ v4706)
  t156 = (v4880 ^ v4873)
  t157 = (v4882 | v4804)
  t158 = concat(0x0, ((v4901 == 0) ? 0x1 : 0x0))
  t159 = concat(extract<63:8>(v4896), ((v4901 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v4926)
  t161 = (v4951 ^ v4949)
  t162 = (v4953 * v4949)
  t163 = (v4964 >> 0x3c)
  t164 = (v4973 >> 0x20)
  t165 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
  t166 = (v4982 ^ v4960)
  t167 = (v4989 * v4949)
  t168 = (v4996 ^ v4706)
  t169 = (v5026 - v5018)
  t170 = (v5036 + v5028)
  t171 = (v5260 - v5092)
  t172 = (v5448 - v5092)
  t173 = (v5471 + v5463)
  t174 = concat(extract<63:8>(v5463), 0x0)
  t175 = (v5705 - v5697)
  t176 = (v5894 - v5092)
  t177 = (v5928 + v5920)
  t178 = (v5697 + v3299)
  t179 = zext<?>(v5999)
  t180 = (v6011 * v6009)
  t181 = (v6035 * v6021)
  t182 = (v6021 - v6042)
  t183 = (v6013 - v6054)
  t184 = zext<?>(v6144)
  t185 = zext<?>(v6147)
  t186 = (v6174 * v6148)
  t187 = (v6180 - v6182)
  t188 = (v6192 * v6184)
  t189 = (v6182 + v6194)
  t190 = (v6176 - v6200)
  t191 = (v6142 - v6200)
  t192 = (v6198 - v6246)
  t193 = (v6284 ^ v6286)
  t194 = (v6288 * v6286)
  t195 = (v6299 >> 0x3c)
  t196 = (v6308 >> 0x20)
  t197 = (v6310 >> (zext<64>(extract<7:0>(v6301)) & 0x3f))
  t198 = (v6317 ^ v6295)
  t199 = (v6349 * v6286)
  t200 = (v6362 ^ v6360)
  t201 = (v6364 * v6360)
  t202 = (v6375 >> 0x3c)
  t203 = (v6384 >> 0x20)
  t204 = (v6386 >> (zext<64>(extract<7:0>(v6377)) & 0x3f))
  t205 = (v6393 ^ v6371)
  t206 = (v6400 * v6360)
  t207 = (v6407 ^ v6356)
  t208 = (v6418 ^ v6411)
  t209 = (v6427 * v6420)
  t210 = (v6442 * v6444)
  t211 = (v6446 - v6435)
  t212 = (v6450 + v6429)
  t213 = (v6444 - v6435)
  t214 = (v6466 + v6474)
  t215 = (v6476 * v3256)
  t216 = (v6466 - v6478)
  t217 = (v6490 + v6482)
  t218 = (v6458 - v6478)
  t219 = (v6520 + v6512)
  t220 = (v6542 + v6474)
  t221 = (v6478 + v6435)
  t222 = (v6582 + v6574)
  t223 = zext<?>(v6654)
  t224 = (v6662 | v6655)
  t225 = (v6669 * v6628)
  t226 = (v6690 >> 0x18)
  t227 = zext<?>(v6744)
  t228 = (v6756 << 0x18)
  t229 = zext<?>(v6773)
  t230 = zext<?>(v6778)
  t231 = (v6779 | v6766)
  t232 = zext<?>(v6841)
  t233 = zext<?>(v6849)
  t234 = (v6776 >> 0x30)
  t235 = zext<?>(v6912)
  t236 = concat(extract<63:16>(v6910), (extract<15:0>(v6910) + zext<?>(v6944)))
  t237 = zext<?>(v6958)
  t238 = (v6967 << 0x30)
  t239 = (v6786 & v6982)
  t240 = (v6984 | v6975)
  t241 = (v6998 & v6991)
  t242 = (v6991 >> 0x26)
  t243 = (v7014 * v7007)
  t244 = (v7020 * v7000)
  t245 = (v7022 + v7016)
  t246 = zext<?>(v7036)
  t247 = zext<?>(v7039)
  t248 = zext<?>(v7047)
  t249 = zext<?>(v7056)
  t250 = zext<?>(v7059)
  t251 = zext<?>(v7067)
  t252 = zext<?>(v7076)
  t253 = zext<?>(v7079)
  t254 = zext<?>(v7088)
  t255 = (v7096 >> 0x18)
  t256 = (v7105 >> 0x17)
  t257 = zext<?>(v7114)
  t258 = concat(0x0, ((v7131 == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, (((~(v7148) & ~(v7152)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v7160)
  t261 = zext<?>(v7167)
  t262 = zext<?>(v7178)
  t263 = zext<?>(v7183)
  t264 = zext<?>(v7191)
  t265 = zext<?>(v7200)
  t266 = zext<?>(v7209)
  t267 = (v7201 << 0x18)
  t268 = (v7089 | v7217)
  t269 = (v7231 >> 0x30)
  t270 = (v7026 >> 0x2f)
  t271 = zext<?>(v7247)
  t272 = concat(0x0, ((v7267 == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v7271)
  t274 = concat(0x0, ((v7288 == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v7296)
  t276 = zext<?>(v7304)
  t277 = zext<?>(v7312)
  t278 = concat(0x0, ((v7333 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v7337)
  t280 = (0x412f + (v7360 + v7362))
  t281 = concat(0x0, (((~(v7354) & ~(v7358)) == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v7444)
  t283 = zext<?>(v7452)
  t284 = zext<?>(v7460)
  t285 = zext<?>(v7465)
  t286 = zext<?>(v7474)
  t287 = zext<?>(v7477)
  t288 = (v7224 & v7486)
  t289 = (v7478 << 0x30)
  t290 = (v7488 | v7495)
  t291 = -(v7502)
  t292 = (v7556 * v7547)
  t293 = (v7564 + v7502)
  t294 = (v7587 + v5000)
  t295 = (v7718 * v7518)
  t296 = (v7360 + v7720)
  t297 = (v7744 + v7736)
  t298 = (v7766 + v7758)
  t299 = (v7788 + v7780)
  t300 = (v7810 + v7802)
  t301 = (v7832 + v7824)
  t302 = (v7894 + v7886)
  t303 = (v7896 + v7364)
  t304 = extract<63:56>(v2059)
  t305 = extract<55:48>(v2059)
  t306 = extract<47:40>(v2059)
  t307 = extract<39:32>(v2059)
  t308 = extract<31:24>(v2059)
  t309 = extract<23:16>(v2059)
  t310 = extract<15:8>(v2059)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2048)
  t326 = extract<55:48>(v2048)
  t327 = extract<47:40>(v2048)
  t328 = extract<39:32>(v2048)
  t329 = extract<31:24>(v2048)
  t330 = extract<23:16>(v2048)
  t331 = extract<15:8>(v2048)
  t332 = extract<63:56>(v2049)
  t333 = extract<55:48>(v2049)
  t334 = extract<47:40>(v2049)
  t335 = extract<39:32>(v2049)
  t336 = extract<31:24>(v2049)
  t337 = extract<23:16>(v2049)
  t338 = extract<15:8>(v2049)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2054)
  t347 = extract<55:48>(v2054)
  t348 = extract<47:40>(v2054)
  t349 = extract<39:32>(v2054)
  t350 = extract<31:24>(v2054)
  t351 = extract<23:16>(v2054)
  t352 = extract<15:8>(v2054)
  t353 = extract<63:56>(v2051)
  t354 = extract<55:48>(v2051)
  t355 = extract<47:40>(v2051)
  t356 = extract<39:32>(v2051)
  t357 = extract<31:24>(v2051)
  t358 = extract<23:16>(v2051)
  t359 = extract<15:8>(v2051)
  t360 = extract<63:56>(v2247)
  t361 = extract<55:48>(v2247)
  t362 = extract<47:40>(v2247)
  t363 = extract<39:32>(v2247)
  t364 = extract<31:24>(v2247)
  t365 = extract<23:16>(v2247)
  t366 = extract<15:8>(v2247)
  t367 = extract<63:56>(v2058)
  t368 = extract<55:48>(v2058)
  t369 = extract<47:40>(v2058)
  t370 = extract<39:32>(v2058)
  t371 = extract<31:24>(v2058)
  t372 = extract<23:16>(v2058)
  t373 = extract<15:8>(v2058)
  t374 = extract<63:56>(v2053)
  t375 = extract<55:48>(v2053)
  t376 = extract<47:40>(v2053)
  t377 = extract<39:32>(v2053)
  t378 = extract<31:24>(v2053)
  t379 = extract<23:16>(v2053)
  t380 = extract<15:8>(v2053)
  t381 = extract<63:56>(v2057)
  t382 = extract<55:48>(v2057)
  t383 = extract<47:40>(v2057)
  t384 = extract<39:32>(v2057)
  t385 = extract<31:24>(v2057)
  t386 = extract<23:16>(v2057)
  t387 = extract<15:8>(v2057)
  t388 = extract<63:56>(v2792)
  t389 = extract<55:48>(v2792)
  t390 = extract<47:40>(v2792)
  t391 = extract<39:32>(v2792)
  t392 = extract<31:24>(v2792)
  t393 = extract<23:16>(v2792)
  t394 = extract<15:8>(v2792)
  t395 = extract<63:56>(v3067)
  t396 = extract<55:48>(v3067)
  t397 = extract<47:40>(v3067)
  t398 = extract<39:32>(v3067)
  t399 = extract<31:24>(v3067)
  t400 = extract<23:16>(v3067)
  t401 = extract<15:8>(v3067)
  t402 = (v3234 - v3241)
  t403 = (extract<31:0>(v3253) & extract<31:0>(v3181))
  t404 = extract<63:56>(v3256)
  t405 = extract<55:48>(v3256)
  t406 = extract<47:40>(v3256)
  t407 = extract<39:32>(v3256)
  t408 = extract<31:24>(v3255)
  t409 = extract<23:16>(v3255)
  t410 = extract<15:8>(v3255)
  t411 = extract<63:56>(v3280)
  t412 = extract<55:48>(v3280)
  t413 = extract<47:40>(v3280)
  t414 = extract<39:32>(v3280)
  t415 = extract<31:24>(v3280)
  t416 = extract<23:16>(v3280)
  t417 = extract<15:8>(v3280)
  t418 = extract<63:56>(v3312)
  t419 = extract<55:48>(v3312)
  t420 = extract<47:40>(v3312)
  t421 = extract<39:32>(v3312)
  t422 = extract<31:24>(v3312)
  t423 = extract<23:16>(v3312)
  t424 = extract<15:8>(v3312)
  t425 = extract<63:56>(v3325)
  t426 = extract<55:48>(v3325)
  t427 = extract<47:40>(v3325)
  t428 = extract<39:32>(v3325)
  t429 = extract<31:24>(v3325)
  t430 = extract<23:16>(v3325)
  t431 = extract<15:8>(v3325)
  t432 = extract<63:56>(v3338)
  t433 = extract<55:48>(v3338)
  t434 = extract<47:40>(v3338)
  t435 = extract<39:32>(v3338)
  t436 = extract<31:24>(v3338)
  t437 = extract<23:16>(v3338)
  t438 = extract<15:8>(v3338)
  t439 = extract<63:56>(v3351)
  t440 = extract<55:48>(v3351)
  t441 = extract<47:40>(v3351)
  t442 = extract<39:32>(v3351)
  t443 = extract<31:24>(v3351)
  t444 = extract<23:16>(v3351)
  t445 = extract<15:8>(v3351)
  t446 = extract<63:56>(v3364)
  t447 = extract<55:48>(v3364)
  t448 = extract<47:40>(v3364)
  t449 = extract<39:32>(v3364)
  t450 = extract<31:24>(v3364)
  t451 = extract<23:16>(v3364)
  t452 = extract<15:8>(v3364)
  t453 = extract<31:0>(v3459)
  t454 = (v3443 - v3424)
  t455 = (v3466 + zext<?>(v3505))
  t456 = -(v3683)
  t457 = (v3700 - v3683)
  t458 = ((extract<31:0>(v3740) + v3716) + zext<?>(v3744))
  t459 = extract<63:56>(v3766)
  t460 = extract<55:48>(v3766)
  t461 = extract<47:40>(v3766)
  t462 = extract<39:32>(v3766)
  t463 = extract<31:24>(v3766)
  t464 = extract<23:16>(v3766)
  t465 = extract<15:8>(v3766)
  t466 = extract<63:56>(v3794)
  t467 = extract<55:48>(v3794)
  t468 = extract<47:40>(v3794)
  t469 = extract<39:32>(v3794)
  t470 = extract<31:24>(v3794)
  t471 = extract<23:16>(v3794)
  t472 = extract<15:8>(v3794)
  t473 = extract<31:0>(v3550)
  t474 = extract<31:0>((v3550 + v3811))
  t475 = extract<31:0>((v3818 + v3818))
  t476 = extract<31:0>(v3828)
  t477 = (v3853 >> 0x2)
  t478 = extract<63:56>(v3828)
  t479 = extract<55:48>(v3828)
  t480 = extract<47:40>(v3828)
  t481 = extract<39:32>(v3828)
  t482 = extract<31:24>(v3828)
  t483 = extract<23:16>(v3828)
  t484 = extract<15:8>(v3828)
  t485 = (v3898 >> 0x3)
  t486 = extract<31:0>((v3891 + v3915))
  t487 = ((extract<7:0>(v3828) & 0x7) - (extract<7:0>((v3550 + v3811)) & 0x7))
  t488 = (((extract<7:0>((v3550 + v3811)) - extract<7:0>((v3818 + v3818))) & 0x7) - (extract<7:0>((v3550 + v3811)) & 0x7))
  t489 = extract<31:0>(v3959)
  t490 = extract<31:0>(v3978)
  t491 = extract<31:0>(v3996)
  t492 = extract<31:0>(v3901)
  t493 = ((extract<7:0>(v3914) & 0x7) - ((extract<7:0>((v3891 + v3915)) + (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) & 0x7))
  t494 = ((((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0) & 0x7)
  t495 = ((((extract<7:0>((v3891 + v3915)) + (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) - (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) & 0x7) - ((extract<7:0>((v3891 + v3915)) + (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) & 0x7))
  t496 = (-((((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) & 0x7)
  t497 = extract<31:24>((v3891 + v3915))
  t498 = extract<23:16>((v3891 + v3915))
  t499 = extract<15:8>((v3891 + v3915))
  t500 = extract<31:0>(v4547)
  t501 = extract<63:56>(v3441)
  t502 = extract<55:48>(v3441)
  t503 = extract<47:40>(v3441)
  t504 = extract<39:32>(v3441)
  t505 = extract<31:24>(v3441)
  t506 = extract<23:16>(v3441)
  t507 = extract<15:8>(v3441)
  t508 = ((v4901 == 1) ? 0x1 : 0x0)
  t509 = zext<?>(v4925)
  t510 = extract<63:56>(v5000)
  t511 = extract<55:48>(v5000)
  t512 = extract<47:40>(v5000)
  t513 = extract<39:32>(v5000)
  t514 = extract<31:24>(v5000)
  t515 = extract<23:16>(v5000)
  t516 = extract<15:8>(v5000)
  t517 = extract<63:56>(v5971)
  t518 = extract<55:48>(v5971)
  t519 = extract<47:40>(v5971)
  t520 = extract<39:32>(v5971)
  t521 = extract<31:24>(v5971)
  t522 = extract<23:16>(v5971)
  t523 = extract<15:8>(v5971)
  t524 = zext<?>(v4558)
  t525 = extract<31:0>(v6142)
  t526 = (v6144 >> 0x18)
  t527 = extract<63:56>(v6155)
  t528 = extract<55:48>(v6155)
  t529 = extract<47:40>(v6155)
  t530 = extract<39:32>(v6155)
  t531 = extract<31:24>(v6155)
  t532 = extract<23:16>(v6155)
  t533 = extract<15:8>(v6155)
  t534 = extract<63:56>(v6330)
  t535 = extract<55:48>(v6330)
  t536 = extract<47:40>(v6330)
  t537 = extract<39:32>(v6330)
  t538 = extract<31:24>(v6330)
  t539 = extract<23:16>(v6330)
  t540 = extract<15:8>(v6330)
  t541 = extract<63:56>(v6596)
  t542 = extract<55:48>(v6596)
  t543 = extract<47:40>(v6596)
  t544 = extract<39:32>(v6596)
  t545 = extract<31:24>(v6596)
  t546 = extract<23:16>(v6596)
  t547 = extract<15:8>(v6596)
  t548 = (extract<31:0>(v6652) & 0x1)
  t549 = extract<31:0>(v6692)
  t550 = extract<31:0>(v6688)
  t551 = (v6773 & 0xffffff)
  t552 = (v6744 & 0xffffff)
  t553 = extract<31:0>(v6910)
  t554 = extract<31:0>(v6950)
  t555 = extract<31:0>(v7026)
  t556 = (v7036 & 0x4fdd6c)
  t557 = (v7039 + v7039)
  t558 = extract<31:0>((v7034 + v7026))
  t559 = (v7056 & 0xffffff)
  t560 = -(v7047)
  t561 = extract<31:0>((v7068 + v7026))
  t562 = (v7076 + 0x4fdd6c)
  t563 = (v7079 & 0xffffff)
  t564 = (extract<31:0>(v7107) & 0xffdf37cc)
  t565 = (v7059 - 0x4fdd6c)
  t566 = (v7088 - v7059)
  t567 = ((((((extract<7:0>((v3891 + v3915)) + (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) - (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v3550 + v3811)) - extract<7:0>((v3818 + v3818))) & 0x7)) & 0x3f) | ((((extract<7:0>(v3901) >> 0x6) + ((((v4067 == 1) ? 0x1 : 0x0) & (((~(v3934) & ~(v3938)) == 1) ? 0x1 : 0x0)) | (((~(v4046) & ~(v4050)) == 1) ? 0x1 : 0x0))) - ((((v4116 == 1) ? 0x1 : 0x0) & (((~(v3951) & ~(v3955)) == 1) ? 0x1 : 0x0)) | (((~(v4087) & ~(v4091)) == 1) ? 0x1 : 0x0))) << 0x6))
  t568 = (extract<31:0>(v7098) + extract<31:0>(v7137))
  t569 = extract<31:0>((v7168 + v7176))
  t570 = (v7178 & 0xffffff)
  t571 = (v7178 - v7114)
  t572 = (v7191 - extract<31:0>(v7154))
  t573 = (0xffffff & v7200)
  t574 = (extract<31:0>(v7240) & 0x4c16)
  t575 = (v7167 & 0xffffff)
  t576 = (extract<31:0>(v7269) & extract<31:0>(v7137))
  t577 = (v7183 - 0x6f9be6)
  t578 = (extract<31:0>(v7294) | v7271)
  t579 = (v7114 | extract<31:0>(v7154))
  t580 = -(v7304)
  t581 = (v7312 & 0xffffff)
  t582 = (extract<31:0>(v7335) & extract<31:0>(v7154))
  t583 = (v7209 - v7183)
  t584 = extract<63:56>(v7364)
  t585 = extract<55:48>(v7364)
  t586 = extract<47:40>(v7364)
  t587 = extract<39:32>(v7364)
  t588 = extract<31:24>(v7364)
  t589 = extract<23:16>(v7364)
  t590 = extract<15:8>(v7364)
  t591 = extract<63:56>(v7390)
  t592 = extract<55:48>(v7390)
  t593 = extract<47:40>(v7390)
  t594 = extract<39:32>(v7390)
  t595 = extract<31:24>(v7390)
  t596 = extract<23:16>(v7390)
  t597 = extract<15:8>(v7390)
  t598 = extract<63:56>(v7403)
  t599 = extract<55:48>(v7403)
  t600 = extract<47:40>(v7403)
  t601 = extract<39:32>(v7403)
  t602 = extract<31:24>(v7403)
  t603 = extract<23:16>(v7403)
  t604 = extract<15:8>(v7403)
  t605 = extract<63:56>(v7416)
  t606 = extract<55:48>(v7416)
  t607 = extract<47:40>(v7416)
  t608 = extract<39:32>(v7416)
  t609 = extract<31:24>(v7416)
  t610 = extract<23:16>(v7416)
  t611 = extract<15:8>(v7416)
  t612 = extract<63:56>(v6680)
  t613 = extract<55:48>(v6680)
  t614 = extract<47:40>(v6680)
  t615 = extract<39:32>(v6680)
  t616 = extract<31:24>(v6680)
  t617 = extract<23:16>(v6680)
  t618 = extract<15:8>(v6680)
  t619 = (extract<31:0>(v7442) | v7337)
  t620 = (v7444 | v7247)
  t621 = (v7452 * 0x1dbaffff)
  t622 = (v7296 + extract<31:0>(v7233))
  t623 = extract<31:0>((v7461 + v7466))
  t624 = (v7474 + 0x260b)
  t625 = extract<63:56>(v7568)
  t626 = extract<55:48>(v7568)
  t627 = extract<47:40>(v7568)
  t628 = extract<39:32>(v7568)
  t629 = extract<31:24>(v7568)
  t630 = extract<23:16>(v7568)
  t631 = extract<15:8>(v7568)
  t632 = extract<7:0>(v7994)
  t633 = (0x2 * extract<7:0>(v7994))
  t634 = (0x3 * extract<7:0>(v7994))
  t635 = (0x4 * extract<7:0>(v7994))
  t636 = (0x5 * extract<7:0>(v7994))
  t637 = (0x6 * extract<7:0>(v7994))
  t638 = (0x7 * extract<7:0>(v7994))
  t639 = (0x8 * extract<7:0>(v7994))
  t640 = (0x9 * extract<7:0>(v7994))
  t641 = (0xa * extract<7:0>(v7994))
  t642 = (0xb * extract<7:0>(v7994))
  t643 = (0xc * extract<7:0>(v7994))
  t644 = (0xd * extract<7:0>(v7994))
  t645 = (0xe * extract<7:0>(v7994))
  t646 = (0xf * extract<7:0>(v7994))
  t647 = (0x10 * extract<7:0>(v7994))
  t648 = (0x11 * extract<7:0>(v7994))
  t649 = (0x12 * extract<7:0>(v7994))
  t650 = (0x13 * extract<7:0>(v7994))
  t651 = (0x14 * extract<7:0>(v7994))
  t652 = (0x15 * extract<7:0>(v7994))
  t653 = (0x16 * extract<7:0>(v7994))
  t654 = (0x17 * extract<7:0>(v7994))
  t655 = (0x18 * extract<7:0>(v7994))
  t656 = (0x19 * extract<7:0>(v7994))
  t657 = (0x1a * extract<7:0>(v7994))
  t658 = (0x1b * extract<7:0>(v7994))
  t659 = (0x1c * extract<7:0>(v7994))
  t660 = (0x1d * extract<7:0>(v7994))
  t661 = (0x1e * extract<7:0>(v7994))
  t662 = (0x1f * extract<7:0>(v7994))
  t663 = (0x20 * extract<7:0>(v7994))
  t664 = (0x21 * extract<7:0>(v7994))
  t665 = (0x22 * extract<7:0>(v7994))
  t666 = (0x23 * extract<7:0>(v7994))
  t667 = (0x24 * extract<7:0>(v7994))
  t668 = (0x25 * extract<7:0>(v7994))
  t669 = (0x26 * extract<7:0>(v7994))
  t670 = (0x27 * extract<7:0>(v7994))
  t671 = (0x28 * extract<7:0>(v7994))
  t672 = (0x29 * extract<7:0>(v7994))
  t673 = (0x2a * extract<7:0>(v7994))
  t674 = (0x2b * extract<7:0>(v7994))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800c9c35: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181010487: mov rbp, rsp
    rbp = v2770;

    // 0x181010491: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x181010496: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x18101049e: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1810104bd: mov rax, rbx
    rax = v2809;

    // 0x1810104e2: mov rdx, rcx
    rdx = v2854;

    // 0x181010518: mov rax, rcx
    rax = v2916;

    // 0x18101051b: or rax, rdx
    rax = v2929;

    // 0x18101051e: imul r9, rax
    r9 = v2829;

    // 0x18101052f: mov r10, r8
    r10 = v2792;

    // 0x181010532: xor r10, rdx
    r10 = t1;

    // 0x181010535: imul r10, rdx
    r10 = t2;

    // 0x181010539: mov rcx, r10
    rcx = v2961;

    // 0x18101053c: shr rcx, 0x3c
    rcx = t3;

    // 0x181010540: mov r11, r10
    r11 = v2961;

    // 0x181010543: shr r11, 0x20
    r11 = t4;

    // 0x181010547: shr r11, cl
    r11 = t5;

    // 0x18101054d: xor r11, r10
    r11 = t6;

    // 0x181010550: imul r11, rdx
    r11 = t7;

    // 0x18101055e: mov r9, r8
    r9 = v2792;

    // 0x181010561: xor r9, rdx
    r9 = t8;

    // 0x181010564: imul r9, rdx
    r9 = t9;

    // 0x181010568: mov rcx, r9
    rcx = v3020;

    // 0x18101056b: shr rcx, 0x3c
    rcx = t10;

    // 0x18101056f: mov r10, r9
    r10 = v3020;

    // 0x181010572: shr r10, 0x20
    r10 = t11;

    // 0x181010576: shr r10, cl
    r10 = t12;

    // 0x181010579: xor r10, r9
    r10 = t13;

    // 0x18101057c: imul r10, rdx
    r10 = t14;

    // 0x181010580: xor r10, r11
    r10 = t15;

    // 0x181010583: mov r14, r11
    r14 = v3005;

    // 0x181010590: xor rdx, r10
    rdx = t16;

    // 0x18101059d: mov r10, r8
    r10 = v2792;

    // 0x1810105a4: xor r10, r9
    r10 = t17;

    // 0x1810105a7: imul r10, r9
    r10 = t18;

    // 0x1810105ab: mov rcx, r10
    rcx = v3100;

    // 0x1810105ae: shr rcx, 0x3c
    rcx = t19;

    // 0x1810105b2: mov r11, r10
    r11 = v3100;

    // 0x1810105b5: shr r11, 0x20
    r11 = t20;

    // 0x1810105b9: shr r11, cl
    r11 = t21;

    // 0x1810105bc: xor r11, r10
    r11 = t22;

    // 0x1810105bf: imul r11, r9
    r11 = t23;

    // 0x1810105c3: xor r11, r14
    r11 = t24;

    // 0x1810105d4: xor rcx, r11
    rcx = t25;

    // 0x1810105da: or rcx, rdx
    rcx = t26;

    // 0x1810105dd: sete r9b
    r9 = t27;

    // 0x1810105eb: mov r10, r8
    r10 = v2792;

    // 0x1810105ee: xor r10, rdx
    r10 = t28;

    // 0x1810105f1: imul r10, rdx
    r10 = t29;

    // 0x1810105f5: mov rcx, r10
    rcx = v3194;

    // 0x1810105f8: shr rcx, 0x3c
    rcx = t30;

    // 0x1810105fc: mov r11, r10
    r11 = v3194;

    // 0x1810105ff: shr r11, 0x20
    r11 = t31;

    // 0x181010603: shr r11, cl
    r11 = t32;

    // 0x181010606: xor r11, r10
    r11 = t33;

    // 0x181010609: imul r11, rdx
    r11 = t34;

    // 0x18101060d: xor r11, r14
    r11 = t35;

    // 0x181010622: sete dl
    rdx = t36;

    // 0x181010625: and edx, r9d
    rdx = t37;

    // 0x181010636: imul rcx, rdx
    rcx = t38;

    // 0x18101063a: add rcx, qword ptr [r12 + 0x50]
    rcx = t39;

    // 0x181010646: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18101064e: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181010657: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x181010660: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18101066f: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18101067e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18101068d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1810106b5: imul r8, rdx
    r8 = t40;

    // 0x1810106c3: mov rdx, r8
    rdx = v3407;

    // 0x1810106c6: and rdx, rcx
    rdx = t41;

    // 0x1810106c9: lea r10, [r15 + r8]
    r10 = v3407;

    // 0x1810106cd: and r10, rcx
    r10 = t42;

    // 0x1810106d0: lea r14, [r15 + r8]
    r14 = v3407;

    // 0x1810106d4: add r14, 0x1c
    r14 = t43;

    // 0x1810106d8: mov r9, r8
    r9 = v3407;

    // 0x1810106db: and r14, rcx
    r14 = t44;

    // 0x1810106e2: mov rdi, r8
    rdi = v3407;

    // 0x1810106e5: shr rdi, 0x23
    rdi = t45;

    // 0x1810106e9: add r15d, edi
    r15 = t46;

    // 0x181010700: adc r12d, r15d
    r12 = t47;

    // 0x181010703: shl r12, 0x23
    r12 = t48;

    // 0x181010707: or r12, r14
    r12 = t49;

    // 0x181010711: mov rdx, r14
    rdx = v3534;

    // 0x181010714: sub rdx, r12
    rdx = t50;

    // 0x181010717: imul rdx, rax
    rdx = v3538;

    // 0x18101071b: mov r8b, byte ptr [rdx + r12]
    r8 = t51;

    // 0x181010755: sub rbx, r15
    rbx = v3603;

    // 0x181010768: add r10, r15
    r10 = v3629;

    // 0x181010770: add r10, rdx
    r10 = v3637;

    // 0x181010785: mov rdx, rbx
    rdx = v3659;

    // 0x18101078b: lea rsi, [rbx + r9]
    rsi = v3441;

    // 0x18101078f: and rsi, rcx
    rsi = t52;

    // 0x181010792: lea r10, [rbx + r9]
    r10 = v3441;

    // 0x181010796: add r10, 0x1c
    r10 = t53;

    // 0x18101079a: and r10, rcx
    r10 = t54;

    // 0x18101079d: mov rcx, rbx
    rcx = v3659;

    // 0x1810107a4: add ecx, edi
    rcx = t55;

    // 0x1810107ab: seta dil
    rdi = t56;

    // 0x1810107b2: adc edi, ecx
    rdi = t57;

    // 0x1810107b4: shl rdi, 0x23
    rdi = t58;

    // 0x1810107b8: or rdi, r10
    rdi = t59;

    // 0x1810107c2: mov rcx, r14
    rcx = v3534;

    // 0x1810107c5: sub rcx, rdi
    rcx = t60;

    // 0x1810107c8: imul rcx, rax
    rcx = v3786;

    // 0x1810107dd: imul rcx, r11
    rcx = t61;

    // 0x1810107e1: mov r14d, r8d
    r14 = t62;

    // 0x1810107e4: and r14b, cl
    r14 = t63;

    // 0x1810107e7: lea eax, [r8 + rcx]
    rax = t64;

    // 0x1810107eb: mov rsi, rcx
    rsi = v3811;

    // 0x1810107ee: mov ebx, eax
    rbx = t64;

    // 0x1810107f0: lea ecx, [r14 + r14]
    rcx = t65;

    // 0x1810107f4: sub al, cl
    rax = t66;

    // 0x1810107f6: mov edx, r8d
    rdx = t67;

    // 0x1810107f9: shr dl, 2
    rdx = t68;

    // 0x1810107fc: mov ecx, esi
    rcx = t69;

    // 0x1810107fe: shr ecx, 2
    rcx = t70;

    // 0x181010801: and cl, dl
    rcx = t71;

    // 0x181010803: mov edx, esi
    rdx = t72;

    // 0x181010805: and dl, 7
    rdx = t73;

    // 0x181010808: and bl, 7
    rbx = t74;

    // 0x18101080b: mov edi, r8d
    rdi = t75;

    // 0x18101080e: shr dil, 3
    rdi = t76;

    // 0x181010812: mov r10d, esi
    r10 = t77;

    // 0x181010815: mov r11, rsi
    r11 = v3828;

    // 0x18101081c: shr r10d, 3
    r10 = t78;

    // 0x181010820: lea r13d, [rdi + r10]
    r13 = t79;

    // 0x181010824: and r10b, 7
    r10 = t80;

    // 0x18101082a: seta r15b
    r15 = t81;

    // 0x18101082e: and al, 7
    rax = t82;

    // 0x181010832: seta sil
    rsi = t83;

    // 0x181010836: add r13b, r15b
    r13 = t84;

    // 0x181010839: mov edx, r13d
    rdx = t85;

    // 0x18101083c: sub r13b, cl
    r13 = t84;

    // 0x18101083f: sub r13b, sil
    r13 = t86;

    // 0x181010842: mov ebx, r13d
    rbx = t87;

    // 0x181010845: shl r13b, 3
    r13 = t88;

    // 0x181010849: or r13b, al
    r13 = t89;

    // 0x18101084c: mov r12d, r13d
    r12 = t90;

    // 0x18101084f: and dl, 7
    rdx = t91;

    // 0x181010852: and bl, 7
    rbx = t92;

    // 0x181010855: shr r8b, 6
    r8 = t51;

    // 0x181010859: mov r13d, r11d
    r13 = t93;

    // 0x18101085c: shr r13b, 6
    r13 = t94;

    // 0x181010860: shr r14b, 5
    r14 = t63;

    // 0x181010867: seta r10b
    r10 = t95;

    // 0x18101086b: add dil, r15b
    rdi = t96;

    // 0x181010872: sete al
    rax = t97;

    // 0x181010875: and al, r15b
    rax = t98;

    // 0x181010878: or al, r10b
    rax = t99;

    // 0x18101087d: seta dl
    rdx = t100;

    // 0x181010880: add cl, sil
    rcx = t101;

    // 0x181010883: neg cl
    rcx = t102;

    // 0x181010888: sete r15b
    r15 = t103;

    // 0x18101088c: and r15b, sil
    r15 = t104;

    // 0x18101088f: or r15b, dl
    r15 = t105;

    // 0x18101089c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2792;

    // 0x1810108a0: xor rsi, rdx
    rsi = t106;

    // 0x1810108a3: imul rsi, rdx
    rsi = t107;

    // 0x1810108a7: mov rcx, rsi
    rcx = v4145;

    // 0x1810108aa: shr rcx, 0x3c
    rcx = t108;

    // 0x1810108ae: mov rdi, rsi
    rdi = v4145;

    // 0x1810108b1: shr rdi, 0x20
    rdi = t109;

    // 0x1810108b5: shr rdi, cl
    rdi = t110;

    // 0x1810108b8: add r15b, r14b
    r15 = t105;

    // 0x1810108bb: add r13b, r8b
    r13 = t94;

    // 0x1810108be: xor rdi, rsi
    rdi = t111;

    // 0x1810108c1: imul rdi, rdx
    rdi = t112;

    // 0x1810108c5: xor rdi, qword ptr [rbp - 0x28]
    rdi = t113;

    // 0x1810108d3: add rsi, rdi
    rsi = t114;

    // 0x1810108e0: mov r11, qword ptr [rbp - 0x20]
    r11 = v3392;

    // 0x1810108e4: mov rdx, r11
    rdx = v4220;

    // 0x1810108e7: xor rdx, r8
    rdx = v4218;

    // 0x1810108ee: mov rcx, rdx
    rcx = v4231;

    // 0x1810108f5: mov rdi, rdx
    rdi = v4231;

    // 0x18101090c: mov r10, r11
    r10 = v4220;

    // 0x18101090f: mov rbx, r11
    rbx = v4220;

    // 0x181010912: xor r10, rcx
    r10 = v4267;

    // 0x181010919: mov r11, rcx
    r11 = v4267;

    // 0x18101091c: mov rcx, r10
    rcx = v4280;

    // 0x181010923: mov rdx, r10
    rdx = v4280;

    // 0x181010945: mov r10, rbx
    r10 = v4271;

    // 0x181010948: mov r14, rbx
    r14 = v4271;

    // 0x18101094b: xor r10, r8
    r10 = v4333;

    // 0x181010952: mov rcx, r10
    rcx = v4346;

    // 0x181010959: mov rbx, r10
    rbx = v4346;

    // 0x181010970: mov r11, rcx
    r11 = v4377;

    // 0x181010991: mov rbx, rcx
    rbx = v4417;

    // 0x1810109a5: mov r8, r14
    r8 = v4337;

    // 0x1810109a8: xor r8, rdi
    r8 = v4437;

    // 0x1810109af: mov rcx, r8
    rcx = v4448;

    // 0x1810109b6: mov r10, r8
    r10 = v4448;

    // 0x1810109de: add r13b, al
    r13 = t115;

    // 0x1810109e1: sub r13b, r15b
    r13 = t116;

    // 0x1810109e4: shl r13b, 6
    r13 = t117;

    // 0x1810109e8: mov eax, r12d
    rax = t90;

    // 0x1810109eb: and al, 0x3f
    rax = t118;

    // 0x1810109ed: or al, r13b
    rax = t119;

    // 0x1810109f3: imul rsi, qword ptr [rbp - 0x38]
    rsi = t120;

    // 0x1810109f8: mov rax, qword ptr [rbp - 0x18]
    rax = v2796;

    // 0x1810109fc: mov r15, qword ptr [rbp - 8]
    r15 = v2886;

    // 0x181010a11: sub rdx, rsi
    rdx = t121;

    // 0x181010a18: mov rax, rbx
    rax = v4424;

    // 0x181010a2e: mov r8, r9
    r8 = v3441;

    // 0x181010a31: xor r8, rdi
    r8 = t122;

    // 0x181010a34: imul r8, rdi
    r8 = t123;

    // 0x181010a38: mov rcx, r8
    rcx = v4630;

    // 0x181010a3b: shr rcx, 0x3c
    rcx = t124;

    // 0x181010a3f: mov rax, r8
    rax = v4630;

    // 0x181010a42: shr rax, 0x20
    rax = t125;

    // 0x181010a46: shr rax, cl
    rax = t126;

    // 0x181010a49: xor rax, r8
    rax = t127;

    // 0x181010a56: mov r14, r9
    r14 = v3441;

    // 0x181010a59: xor r14, r10
    r14 = t128;

    // 0x181010a5c: imul r14, r10
    r14 = t129;

    // 0x181010a60: mov rcx, r14
    rcx = v4677;

    // 0x181010a63: shr rcx, 0x3c
    rcx = t130;

    // 0x181010a67: mov r8, r14
    r8 = v4677;

    // 0x181010a6a: shr r8, 0x20
    r8 = t131;

    // 0x181010a6e: shr r8, cl
    r8 = t132;

    // 0x181010a71: imul rax, rdi
    rax = t133;

    // 0x181010a75: xor r8, r14
    r8 = t134;

    // 0x181010a78: imul r8, r10
    r8 = t135;

    // 0x181010a7c: xor r8, rax
    r8 = t136;

    // 0x181010a89: mov r10, r9
    r10 = v3441;

    // 0x181010a8c: xor r10, rdi
    r10 = t137;

    // 0x181010a8f: imul r10, rdi
    r10 = t138;

    // 0x181010a93: mov rcx, r10
    rcx = v4739;

    // 0x181010a96: shr rcx, 0x3c
    rcx = t139;

    // 0x181010a9a: mov r14, r10
    r14 = v4739;

    // 0x181010a9d: shr r14, 0x20
    r14 = t140;

    // 0x181010aa1: shr r14, cl
    r14 = t141;

    // 0x181010aae: xor rcx, r8
    rcx = t142;

    // 0x181010ab1: xor r14, r10
    r14 = t143;

    // 0x181010ab4: imul r14, rdi
    r14 = t144;

    // 0x181010ab8: xor r14, rax
    r14 = t145;

    // 0x181010ac5: xor rdi, r14
    rdi = t146;

    // 0x181010ac8: or rdi, rcx
    rdi = t147;

    // 0x181010ad5: mov r10, r9
    r10 = v3441;

    // 0x181010adf: xor r10, r8
    r10 = t148;

    // 0x181010ae2: imul r10, r8
    r10 = t149;

    // 0x181010ae6: mov rcx, r10
    rcx = v4833;

    // 0x181010ae9: shr rcx, 0x3c
    rcx = t150;

    // 0x181010aed: mov r14, r10
    r14 = v4833;

    // 0x181010af0: shr r14, 0x20
    r14 = t151;

    // 0x181010af4: shr r14, cl
    r14 = t152;

    // 0x181010af7: xor r14, r10
    r14 = t153;

    // 0x181010afa: imul r14, r8
    r14 = t154;

    // 0x181010afe: xor r14, rax
    r14 = t155;

    // 0x181010b0b: xor rcx, r14
    rcx = t156;

    // 0x181010b11: or rcx, rdi
    rcx = t157;

    // 0x181010b14: setne r8b
    r8 = t158;

    // 0x181010b1f: sete cl
    rcx = t159;

    // 0x181010b22: or cl, bl
    rcx = t159;

    // 0x181010b24: movzx ecx, cl
    rcx = t160;

    // 0x181010b2a: mov r11, rcx
    r11 = v4929;

    // 0x181010b3b: mov r8, r9
    r8 = v3441;

    // 0x181010b3e: xor r8, rdi
    r8 = t161;

    // 0x181010b41: imul r8, rdi
    r8 = t162;

    // 0x181010b45: mov rcx, r8
    rcx = v4960;

    // 0x181010b48: shr rcx, 0x3c
    rcx = t163;

    // 0x181010b4c: mov r10, r8
    r10 = v4960;

    // 0x181010b4f: shr r10, 0x20
    r10 = t164;

    // 0x181010b53: shr r10, cl
    r10 = t165;

    // 0x181010b56: xor r10, r8
    r10 = t166;

    // 0x181010b59: imul r10, rdi
    r10 = t167;

    // 0x181010b5d: xor r10, rax
    r10 = t168;

    // 0x181010b67: add rdx, rsi
    rdx = v4561;

    // 0x181010b6a: mov rax, r10
    rax = v5000;

    // 0x181010b6d: sub rax, rdx
    rax = t169;

    // 0x181010b7a: add r13, rax
    r13 = t170;

    // 0x181010b87: mov r10, qword ptr [rbp - 0x40]
    r10 = v3377;

    // 0x181010b8b: mov r8, r10
    r8 = v5048;

    // 0x181010b8e: xor r8, rsi
    r8 = v5046;

    // 0x181010b95: mov rcx, r8
    rcx = v5059;

    // 0x181010b9c: mov rax, r8
    rax = v5059;

    // 0x181010baa: add r13, rdx
    r13 = v5018;

    // 0x181010bbe: mov rsi, r10
    rsi = v5048;

    // 0x181010bc1: mov r11, r10
    r11 = v5048;

    // 0x181010bc4: xor rsi, rdx
    rsi = v5111;

    // 0x181010bcb: mov rcx, rsi
    rcx = v5124;

    // 0x181010bd2: mov r8, rsi
    r8 = v5124;

    // 0x181010bf0: mov rsi, r10
    rsi = v5048;

    // 0x181010bf3: xor rsi, rdx
    rsi = v5171;

    // 0x181010bfa: mov rcx, rsi
    rcx = v5182;

    // 0x181010c01: mov r10, rsi
    r10 = v5182;

    // 0x181010c08: shr r10, cl
    r10 = v5197;

    // 0x181010c2f: mov r14, qword ptr [rbp - 0x18]
    r14 = v2796;

    // 0x181010c36: mov r8, qword ptr [rbp - 0x10]
    r8 = v2854;

    // 0x181010c47: sub r12, r13
    r12 = t171;

    // 0x181010c68: mov r8, r11
    r8 = v5115;

    // 0x181010c6b: xor r8, rsi
    r8 = v5303;

    // 0x181010c72: mov rcx, r8
    rcx = v5314;

    // 0x181010c79: mov r10, r8
    r10 = v5314;

    // 0x181010ca8: mov r10, rsi
    r10 = v5377;

    // 0x181010cb9: mov rsi, r11
    rsi = v5115;

    // 0x181010cbc: xor rsi, rdx
    rsi = v5397;

    // 0x181010cc3: mov rcx, rsi
    rcx = v5408;

    // 0x181010cca: mov r8, rsi
    r8 = v5408;

    // 0x181010cde: sub r8, r13
    r8 = t172;

    // 0x181010ce1: sub r8, r12
    r8 = v5455;

    // 0x181010cee: add r9, r8
    r9 = t173;

    // 0x181010d02: mov rsi, r14
    rsi = v5247;

    // 0x181010d05: seta r8b
    r8 = t174;

    // 0x181010d13: mov r10, r11
    r10 = v5115;

    // 0x181010d16: xor r10, rax
    r10 = v5499;

    // 0x181010d1d: mov rcx, r10
    rcx = v5510;

    // 0x181010d24: mov rdx, r10
    rdx = v5510;

    // 0x181010d3f: mov rbx, r11
    rbx = v5115;

    // 0x181010d42: xor rbx, r10
    rbx = v5550;

    // 0x181010d49: mov rcx, rbx
    rcx = v5561;

    // 0x181010d50: mov rax, rbx
    rax = v5561;

    // 0x181010d7b: mov r10, r11
    r10 = v5115;

    // 0x181010d7e: mov r15, r11
    r15 = v5115;

    // 0x181010d81: xor r10, rdx
    r10 = v5617;

    // 0x181010d88: mov rcx, r10
    rcx = v5630;

    // 0x181010d8f: mov r14, r10
    r14 = v5630;

    // 0x181010dba: add rdi, r13
    rdi = v5092;

    // 0x181010dc7: sub rdx, rdi
    rdx = t175;

    // 0x181010dea: mov rbx, r15
    rbx = v5621;

    // 0x181010ded: mov rsi, r15
    rsi = v5621;

    // 0x181010df0: xor rbx, r10
    rbx = v5741;

    // 0x181010df7: mov rcx, rbx
    rcx = v5754;

    // 0x181010dfe: mov r15, rbx
    r15 = v5754;

    // 0x181010e29: mov rbx, r8
    rbx = v5825;

    // 0x181010e36: xor rsi, r8
    rsi = v5829;

    // 0x181010e3d: mov rcx, rsi
    rcx = v5838;

    // 0x181010e44: mov r15, rsi
    r15 = v5838;

    // 0x181010e5e: mov rax, r15
    rax = v5887;

    // 0x181010e61: sub rax, r13
    rax = t176;

    // 0x181010e64: sub rax, r12
    rax = v5896;

    // 0x181010e67: sub rax, r9
    rax = v5904;

    // 0x181010e6a: sub rax, rdx
    rax = v5912;

    // 0x181010e77: add rcx, rax
    rcx = t177;

    // 0x181010e7a: add rdi, qword ptr [rbp - 0x70]
    rdi = t178;

    // 0x181010e7e: add rdi, rdx
    rdi = v5938;

    // 0x181010e85: mov r9, rbx
    r9 = v5869;

    // 0x181010e8c: add rdi, rcx
    rdi = v5946;

    // 0x181010e96: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3392;

    // 0x181010ea1: movzx eax, byte ptr [rbp - 0x28]
    rax = t179;

    // 0x181010ea5: or rcx, rax
    rcx = v6000;

    // 0x181010ea8: mov rax, rcx
    rax = v6002;

    // 0x181010eb5: imul rcx, rax
    rcx = t180;

    // 0x181010eb9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3312;

    // 0x181010ebd: mov r8, qword ptr [rbp - 0x68]
    r8 = v3659;

    // 0x181010ec1: sub rdx, r8
    rdx = v6017;

    // 0x181010ec4: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4569;

    // 0x181010ec8: mov rax, rbx
    rax = v6029;

    // 0x181010ecb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3256;

    // 0x181010ecf: or rax, rsi
    rax = v6033;

    // 0x181010ed2: imul rax, rdx
    rax = t181;

    // 0x181010ed6: sub rdx, rax
    rdx = t182;

    // 0x181010ed9: add rax, r8
    rax = v6042;

    // 0x181010edc: sub rcx, rax
    rcx = t183;

    // 0x181010edf: mov r14, qword ptr [rbp - 0x58]
    r14 = v4929;

    // 0x181010ee7: add rax, rcx
    rax = v6054;

    // 0x181010eea: sub rdx, rcx
    rdx = v6046;

    // 0x181010eed: mov r8, r11
    r8 = v5715;

    // 0x181010ef0: or r8, qword ptr [rbp - 8]
    r8 = v5270;

    // 0x181010ef4: mov r11, r8
    r11 = v6094;

    // 0x181010ef7: or r11, r9
    r11 = v5958;

    // 0x181010efa: or r11, qword ptr [rbp - 0x10]
    r11 = v5377;

    // 0x181010f02: mov r9, rdx
    r9 = v6117;

    // 0x181010f05: mov r13, qword ptr [rbp - 0x18]
    r13 = v2796;

    // 0x181010f12: mov r12, qword ptr [rbp - 0x78]
    r12 = v3828;

    // 0x181010f16: mov edx, r12d
    rdx = t184;

    // 0x181010f19: shr edx, cl
    rdx = t185;

    // 0x181010f1b: add r9, rax
    r9 = v6076;

    // 0x181010f2c: imul rax, rdx
    rax = t186;

    // 0x181010f30: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3325;

    // 0x181010f34: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3364;

    // 0x181010f3b: sub rdx, r10
    rdx = t187;

    // 0x181010f3e: mov rcx, rsi
    rcx = v6033;

    // 0x181010f41: imul rcx, rdx
    rcx = t188;

    // 0x181010f45: mov rsi, rdx
    rsi = v6184;

    // 0x181010f48: add r10, rcx
    r10 = t189;

    // 0x181010f4b: sub rax, r10
    rax = t190;

    // 0x181010f52: sub r12, r10
    r12 = t191;

    // 0x181010f55: add r10, rax
    r10 = v6200;

    // 0x181010f58: mov rdi, r10
    rdi = v6228;

    // 0x181010f5b: sub r12, rax
    r12 = v6220;

    // 0x181010f5e: add rax, rcx
    rax = v6194;

    // 0x181010f61: sub rsi, rax
    rsi = t192;

    // 0x181010f68: add rdi, r12
    rdi = v6236;

    // 0x181010f6b: sub rsi, r12
    rsi = v6254;

    // 0x181010f6e: mov r9, qword ptr [rbp - 0x98]
    r9 = v3441;

    // 0x181010f75: mov rdx, r9
    rdx = v6282;

    // 0x181010f82: xor rdx, r10
    rdx = t193;

    // 0x181010f85: imul rdx, r10
    rdx = t194;

    // 0x181010f89: mov rcx, rdx
    rcx = v6295;

    // 0x181010f8c: shr rcx, 0x3c
    rcx = t195;

    // 0x181010f90: mov rax, rdx
    rax = v6295;

    // 0x181010f93: shr rax, 0x20
    rax = t196;

    // 0x181010f97: shr rax, cl
    rax = t197;

    // 0x181010f9a: mov rcx, rsi
    rcx = v6274;

    // 0x181010fa1: add rcx, rdi
    rcx = v6266;

    // 0x181010fa8: xor rax, rdx
    rax = t198;

    // 0x181010fab: imul rax, r10
    rax = t199;

    // 0x181010fb9: mov rdi, r9
    rdi = v6282;

    // 0x181010fbc: xor rdi, rdx
    rdi = t200;

    // 0x181010fbf: imul rdi, rdx
    rdi = t201;

    // 0x181010fc3: mov rcx, rdi
    rcx = v6371;

    // 0x181010fc6: shr rcx, 0x3c
    rcx = t202;

    // 0x181010fca: mov rsi, rdi
    rsi = v6371;

    // 0x181010fcd: shr rsi, 0x20
    rsi = t203;

    // 0x181010fd1: shr rsi, cl
    rsi = t204;

    // 0x181010fd4: xor rsi, rdi
    rsi = t205;

    // 0x181010fd7: imul rsi, rdx
    rsi = t206;

    // 0x181010fdb: xor rsi, rax
    rsi = t207;

    // 0x181010fe8: xor rax, rsi
    rax = t208;

    // 0x181010ff5: imul rdx, rax
    rdx = t209;

    // 0x181011010: mov rax, qword ptr [rbp - 0xd0]
    rax = v3338;

    // 0x181011017: imul rsi, rax
    rsi = t210;

    // 0x18101101b: sub rsi, rcx
    rsi = t211;

    // 0x18101101e: add rsi, rdx
    rsi = t212;

    // 0x181011021: sub rax, rcx
    rax = t213;

    // 0x18101102e: lea rdx, [rax + rdi]
    rdx = t214;

    // 0x181011032: imul rdx, qword ptr [rbp - 0x38]
    rdx = t215;

    // 0x181011037: sub rax, rdx
    rax = t216;

    // 0x181011044: add r9, rax
    r9 = t217;

    // 0x18101104b: sub rsi, rdx
    rsi = t218;

    // 0x18101104e: sub rsi, r9
    rsi = v6504;

    // 0x18101105b: add r10, rsi
    r10 = t219;

    // 0x181011062: sub rax, r9
    rax = v6482;

    // 0x181011065: sub rax, r10
    rax = v6534;

    // 0x181011068: add rax, rdi
    rax = t220;

    // 0x18101106b: add rdx, rcx
    rdx = t221;

    // 0x18101106e: add rdx, r9
    rdx = v6558;

    // 0x181011071: add rdx, r10
    rdx = v6566;

    // 0x18101107e: add rcx, rdx
    rcx = t222;

    // 0x181011085: add rcx, rax
    rcx = v6584;

    // 0x18101108c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4497;

    // 0x18101109a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3351;

    // 0x1810110a1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3659;

    // 0x1810110a5: sub rcx, rsi
    rcx = v6624;

    // 0x1810110b4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4903;

    // 0x1810110bb: and edx, eax
    rdx = t223;

    // 0x1810110bd: or r11, qword ptr [rbp - 0xf0]
    r11 = v2916;

    // 0x1810110c4: or r11, rdx
    r11 = t224;

    // 0x1810110c7: imul r11, rcx
    r11 = t225;

    // 0x1810110cb: add r11, rsi
    r11 = v6676;

    // 0x1810110ce: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2792;

    // 0x1810110d2: mov rax, rbx
    rax = v6688;

    // 0x1810110d5: shr rax, 0x18
    rax = t226;

    // 0x1810110d9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3377;

    // 0x1810110ed: mov r12, rdx
    r12 = v6699;

    // 0x1810110fe: lea esi, [rcx + rax]
    rsi = t227;

    // 0x181011103: mov r10d, esi
    r10 = t227;

    // 0x181011106: sub esi, ecx
    rsi = t227;

    // 0x181011108: mov ecx, esi
    rcx = t227;

    // 0x18101110a: shl rsi, 0x18
    rsi = t228;

    // 0x18101110e: mov edi, ebx
    rdi = t229;

    // 0x181011110: mov r14, rbx
    r14 = v6688;

    // 0x181011113: and edi, 0xffffff
    rdi = t230;

    // 0x181011119: or rdi, rsi
    rdi = t231;

    // 0x181011140: and r10d, ebx
    r10 = t232;

    // 0x181011143: and ecx, ebx
    rcx = t233;

    // 0x181011145: shr r14, 0x30
    r14 = t234;

    // 0x18101114f: mov rsi, r13
    rsi = v6123;

    // 0x18101115e: mov r12, rsi
    r12 = v6889;

    // 0x181011165: mov rsi, r14
    rsi = v6857;

    // 0x181011168: mov r9d, esi
    r9 = t235;

    // 0x18101117d: adc si, 0
    rsi = t236;

    // 0x181011181: add esi, eax
    rsi = t237;

    // 0x181011183: add esi, r9d
    rsi = t237;

    // 0x181011186: shl rsi, 0x30
    rsi = t238;

    // 0x181011194: and rdi, rax
    rdi = t239;

    // 0x181011197: or rdi, rsi
    rdi = t240;

    // 0x1810111a4: and rax, rdi
    rax = t241;

    // 0x1810111a7: shr rdi, 0x26
    rdi = t242;

    // 0x1810111b5: imul rcx, rdi
    rcx = t243;

    // 0x1810111c3: imul r13, rax
    r13 = t244;

    // 0x1810111c7: add r13, rcx
    r13 = t245;

    // 0x1810111cf: mov eax, r13d
    rax = t246;

    // 0x1810111d2: and eax, esi
    rax = t247;

    // 0x1810111d4: add eax, eax
    rax = t248;

    // 0x1810111d6: lea r10d, [rsi + r13]
    r10 = t249;

    // 0x1810111da: and r10d, ebx
    r10 = t250;

    // 0x1810111dd: neg eax
    rax = t251;

    // 0x1810111df: lea r12d, [rax + r13]
    r12 = t252;

    // 0x1810111e3: add r12d, 0x4fdd6c
    r12 = t253;

    // 0x1810111ea: and r12d, ebx
    r12 = t254;

    // 0x1810111ed: mov rcx, r13
    rcx = v7026;

    // 0x1810111f0: shr rcx, 0x18
    rcx = t255;

    // 0x1810111f4: mov rdi, r13
    rdi = v7026;

    // 0x1810111f7: shr rdi, 0x17
    rdi = t256;

    // 0x1810111fb: and edi, 0xffdf37cc
    rdi = t257;

    // 0x181011206: setb dl
    rdx = t258;

    // 0x18101120f: seta r9b
    r9 = t259;

    // 0x181011213: mov rax, qword ptr [rbp - 0xe8]
    rax = v3766;

    // 0x18101121a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3794;

    // 0x181011221: mov r10d, dword ptr [rbp - 0x28]
    r10 = t260;

    // 0x181011229: add ecx, edx
    rcx = t261;

    // 0x181011231: lea r10d, [rcx + r14]
    r10 = t262;

    // 0x181011235: mov esi, r10d
    rsi = t262;

    // 0x181011238: and esi, ebx
    rsi = t263;

    // 0x18101123a: sub r10d, edi
    r10 = t264;

    // 0x18101123d: sub r10d, r9d
    r10 = t265;

    // 0x181011240: and ebx, r10d
    rbx = t266;

    // 0x181011243: shl r10, 0x18
    r10 = t267;

    // 0x181011247: or r12, r10
    r12 = t268;

    // 0x18101124a: mov r10, r13
    r10 = v7026;

    // 0x18101124d: shr r10, 0x30
    r10 = t269;

    // 0x181011251: shr r13, 0x2f
    r13 = t270;

    // 0x181011255: and r13d, 0x4c16
    r13 = t271;

    // 0x181011264: sete al
    rax = t272;

    // 0x181011267: and eax, edx
    rax = t273;

    // 0x18101126e: setb cl
    rcx = t274;

    // 0x181011271: or ecx, eax
    rcx = t275;

    // 0x181011273: or edi, r9d
    rdi = t276;

    // 0x181011276: neg edi
    rdi = t277;

    // 0x181011280: sete al
    rax = t278;

    // 0x181011283: and eax, r9d
    rax = t279;

    // 0x181011294: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5971;

    // 0x18101129b: lea rsi, [rdi + rsi + 0x412f]
    rsi = t280;

    // 0x1810112a7: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2673;

    // 0x1810112b1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6155;

    // 0x1810112b9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6330;

    // 0x1810112c1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6596;

    // 0x1810112d3: mov r11, r9
    r11 = v7377;

    // 0x1810112d6: seta dl
    rdx = t281;

    // 0x1810112d9: or edx, eax
    rdx = t282;

    // 0x1810112db: or edx, r13d
    rdx = t283;

    // 0x1810112de: imul edx, dword ptr [rbp - 0x18]
    rdx = t284;

    // 0x1810112e2: add ecx, r10d
    rcx = t285;

    // 0x1810112e5: lea eax, [rdx + rcx]
    rax = t286;

    // 0x1810112e8: add eax, 0x260b
    rax = t287;

    // 0x1810112f7: and r12, rcx
    r12 = t288;

    // 0x1810112fa: shl rax, 0x30
    rax = t289;

    // 0x1810112fe: or r12, rax
    r12 = t290;

    // 0x181011301: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4569;

    // 0x181011305: or r8, rsi
    r8 = v7509;

    // 0x181011308: mov r13, qword ptr [rbp - 0x38]
    r13 = v3256;

    // 0x18101130c: or r8, r13
    r8 = v7518;

    // 0x18101130f: mov r14, qword ptr [rbp - 0x80]
    r14 = v5869;

    // 0x181011313: or r8, r14
    r8 = v7520;

    // 0x181011316: mov r10, qword ptr [rbp - 0x10]
    r10 = v5377;

    // 0x18101131a: or r8, r10
    r8 = v7529;

    // 0x18101131d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4929;

    // 0x181011321: or r8, rcx
    r8 = v7538;

    // 0x181011324: mov rax, qword ptr [rbp - 0x40]
    rax = v3377;

    // 0x181011328: sub rax, r12
    rax = t291;

    // 0x18101132b: imul rax, r8
    rax = t292;

    // 0x18101132f: add rax, r12
    rax = t293;

    // 0x181011343: add rax, qword ptr [rbp - 0xc0]
    rax = t294;

    // 0x18101134e: mov r8, rcx
    r8 = v7545;

    // 0x18101135b: sub rcx, rax
    rcx = v7603;

    // 0x18101135e: mov r9, qword ptr [rbp - 8]
    r9 = v5270;

    // 0x181011366: add rcx, rax
    rcx = v7597;

    // 0x181011373: sub rax, rcx
    rax = v7627;

    // 0x181011376: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5715;

    // 0x181011381: sub r15, rcx
    r15 = v5887;

    // 0x181011384: sub r15, rax
    r15 = v7643;

    // 0x181011394: add rcx, qword ptr [rbp - 0x70]
    rcx = v3299;

    // 0x181011398: add rcx, rax
    rcx = v7669;

    // 0x1810113ac: add rax, rdx
    rax = v7687;

    // 0x1810113c0: imul rax, r13
    rax = t295;

    // 0x1810113c4: add rdi, rax
    rdi = t296;

    // 0x1810113cb: sub rax, rdi
    rax = v7720;

    // 0x1810113d8: add rcx, rax
    rcx = t297;

    // 0x1810113df: sub rax, rcx
    rax = v7736;

    // 0x1810113ec: add rdx, rax
    rdx = t298;

    // 0x1810113f3: sub rax, rdx
    rax = v7758;

    // 0x181011400: add r8, rax
    r8 = t299;

    // 0x181011407: sub rax, r8
    rax = v7780;

    // 0x181011414: add r9, rax
    r9 = t300;

    // 0x18101141b: sub rax, r9
    rax = v7802;

    // 0x181011428: add r10, rax
    r10 = t301;

    // 0x18101142f: add rdi, qword ptr [rbp - 0x100]
    rdi = v3280;

    // 0x181011436: add rdi, rcx
    rdi = v7846;

    // 0x181011439: add rdi, rdx
    rdi = v7854;

    // 0x18101143c: add rdi, r8
    rdi = v7862;

    // 0x18101143f: add rdi, r9
    rdi = v7870;

    // 0x181011442: add rdi, r10
    rdi = v7878;

    // 0x18101144f: add rax, rdi
    rax = t302;

    // 0x181011452: add rax, qword ptr [rbp - 0x30]
    rax = t303;

    // 0x181011456: mov r12, r11
    r12 = v7440;

    // 0x181011460: pop rbp
    rbp = v2057;

    // 0x1803e1a4f: mov rsp, r12
    rsp = v7912;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7390;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7403;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7416;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6680;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7568;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e1a5f: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee7f = t311;
    *(uint8_t*)0x7fff001fee7e = t312;
    *(uint8_t*)0x7fff001fee7d = t313;
    *(uint8_t*)0x7fff001fee7c = t314;
    *(uint8_t*)0x7fff001fee7b = t315;
    *(uint8_t*)0x7fff001fee7a = t316;
    *(uint8_t*)0x7fff001fee79 = t317;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001feebf = t325;
    *(uint8_t*)0x7fff001feebe = t326;
    *(uint8_t*)0x7fff001feebd = t327;
    *(uint8_t*)0x7fff001feebc = t328;
    *(uint8_t*)0x7fff001feebb = t329;
    *(uint8_t*)0x7fff001feeba = t330;
    *(uint8_t*)0x7fff001feeb9 = t331;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t332;
    *(uint8_t*)0x7fff001feec6 = t333;
    *(uint8_t*)0x7fff001feec5 = t334;
    *(uint8_t*)0x7fff001feec4 = t335;
    *(uint8_t*)0x7fff001feec3 = t336;
    *(uint8_t*)0x7fff001feec2 = t337;
    *(uint8_t*)0x7fff001feec1 = t338;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t339;
    *(uint8_t*)0x7fff001feee6 = t340;
    *(uint8_t*)0x7fff001feee5 = t341;
    *(uint8_t*)0x7fff001feee4 = t342;
    *(uint8_t*)0x7fff001feee3 = t343;
    *(uint8_t*)0x7fff001feee2 = t344;
    *(uint8_t*)0x7fff001feee1 = t345;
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
    *(uint8_t*)0x7fff001feeff = t346;
    *(uint8_t*)0x7fff001feefe = t347;
    *(uint8_t*)0x7fff001feefd = t348;
    *(uint8_t*)0x7fff001feefc = t349;
    *(uint8_t*)0x7fff001feefb = t350;
    *(uint8_t*)0x7fff001feefa = t351;
    *(uint8_t*)0x7fff001feef9 = t352;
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
    *(uint8_t*)0x7fff001fef0f = t353;
    *(uint8_t*)0x7fff001fef0e = t354;
    *(uint8_t*)0x7fff001fef0d = t355;
    *(uint8_t*)0x7fff001fef0c = t356;
    *(uint8_t*)0x7fff001fef0b = t357;
    *(uint8_t*)0x7fff001fef0a = t358;
    *(uint8_t*)0x7fff001fef09 = t359;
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
    *(uint8_t*)0x7fff001fef37 = t360;
    *(uint8_t*)0x7fff001fef36 = t361;
    *(uint8_t*)0x7fff001fef35 = t362;
    *(uint8_t*)0x7fff001fef34 = t363;
    *(uint8_t*)0x7fff001fef33 = t364;
    *(uint8_t*)0x7fff001fef32 = t365;
    *(uint8_t*)0x7fff001fef31 = t366;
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
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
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
    *(uint8_t*)0x7fff001fef7f = t374;
    *(uint8_t*)0x7fff001fef7e = t375;
    *(uint8_t*)0x7fff001fef7d = t376;
    *(uint8_t*)0x7fff001fef7c = t377;
    *(uint8_t*)0x7fff001fef7b = t378;
    *(uint8_t*)0x7fff001fef7a = t379;
    *(uint8_t*)0x7fff001fef79 = t380;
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
    *(uint8_t*)0x7fff001fefbf = t381;
    *(uint8_t*)0x7fff001fefbe = t382;
    *(uint8_t*)0x7fff001fefbd = t383;
    *(uint8_t*)0x7fff001fefbc = t384;
    *(uint8_t*)0x7fff001fefbb = t385;
    *(uint8_t*)0x7fff001fefba = t386;
    *(uint8_t*)0x7fff001fefb9 = t387;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803abe75: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c9c46: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c9c57: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181010486: push rbp
    *(uint8_t*)0x7fff001fee37 = t381;
    *(uint8_t*)0x7fff001fee36 = t382;
    *(uint8_t*)0x7fff001fee35 = t383;
    *(uint8_t*)0x7fff001fee34 = t384;
    *(uint8_t*)0x7fff001fee33 = t385;
    *(uint8_t*)0x7fff001fee32 = t386;
    *(uint8_t*)0x7fff001fee31 = t387;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810104dc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7045a7143e1b78d4;

    // 0x1810104e5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x1810104f5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdf34757c0d06736a;

    // 0x1810104fb: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2886;

    // 0x18101050b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdf34757c0d067369;

    // 0x181010511: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2916;

    // 0x1810105a0: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t388;
    *(uint8_t*)0x7fff001fee06 = t389;
    *(uint8_t*)0x7fff001fee05 = t390;
    *(uint8_t*)0x7fff001fee04 = t391;
    *(uint8_t*)0x7fff001fee03 = t392;
    *(uint8_t*)0x7fff001fee02 = t393;
    *(uint8_t*)0x7fff001fee01 = t394;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1810105c6: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t395;
    *(uint8_t*)0x7fff001fee0e = t396;
    *(uint8_t*)0x7fff001fee0d = t397;
    *(uint8_t*)0x7fff001fee0c = t398;
    *(uint8_t*)0x7fff001fee0b = t399;
    *(uint8_t*)0x7fff001fee0a = t400;
    *(uint8_t*)0x7fff001fee09 = t401;
    *(uint64_t*)0x7fff001fee08 = v3067;

    // 0x18101061a: cmp r11, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x181010625: and edx, r9d
    *(bytes<0>*)<sym> = t403;

    // 0x181010628: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t404;
    *(uint8_t*)0x7fff001fedfe = t405;
    *(uint8_t*)0x7fff001fedfd = t406;
    *(uint8_t*)0x7fff001fedfc = t407;
    *(uint8_t*)0x7fff001fedfb = t408;
    *(uint8_t*)0x7fff001fedfa = t409;
    *(uint8_t*)0x7fff001fedf9 = t410;
    *(uint64_t*)0x7fff001fedf8 = v3256;

    // 0x18101063f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t411;
    *(uint8_t*)0x7fff001fed36 = t412;
    *(uint8_t*)0x7fff001fed35 = t413;
    *(uint8_t*)0x7fff001fed34 = t414;
    *(uint8_t*)0x7fff001fed33 = t415;
    *(uint8_t*)0x7fff001fed32 = t416;
    *(uint8_t*)0x7fff001fed31 = t417;
    *(uint64_t*)0x7fff001fed30 = v3280;

    // 0x18101064a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x2f;
    *(uint8_t*)0x7fff001fedc6 = 0x80;
    *(uint8_t*)0x7fff001fedc5 = 0x68;
    *(uint8_t*)0x7fff001fedc4 = 0x71;
    *(uint8_t*)0x7fff001fedc3 = 0x96;
    *(uint8_t*)0x7fff001fedc2 = 0xab;
    *(uint8_t*)0x7fff001fedc1 = 0xd4;
    *(uint64_t*)0x7fff001fedc0 = v3299;

    // 0x181010653: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t418;
    *(uint8_t*)0x7fff001fede6 = t419;
    *(uint8_t*)0x7fff001fede5 = t420;
    *(uint8_t*)0x7fff001fede4 = t421;
    *(uint8_t*)0x7fff001fede3 = t422;
    *(uint8_t*)0x7fff001fede2 = t423;
    *(uint8_t*)0x7fff001fede1 = t424;
    *(uint64_t*)0x7fff001fede0 = v3312;

    // 0x18101065c: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t425;
    *(uint8_t*)0x7fff001fedee = t426;
    *(uint8_t*)0x7fff001feded = t427;
    *(uint8_t*)0x7fff001fedec = t428;
    *(uint8_t*)0x7fff001fedeb = t429;
    *(uint8_t*)0x7fff001fedea = t430;
    *(uint8_t*)0x7fff001fede9 = t431;
    *(uint64_t*)0x7fff001fede8 = v3325;

    // 0x181010668: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t432;
    *(uint8_t*)0x7fff001fed66 = t433;
    *(uint8_t*)0x7fff001fed65 = t434;
    *(uint8_t*)0x7fff001fed64 = t435;
    *(uint8_t*)0x7fff001fed63 = t436;
    *(uint8_t*)0x7fff001fed62 = t437;
    *(uint8_t*)0x7fff001fed61 = t438;
    *(uint64_t*)0x7fff001fed60 = v3338;

    // 0x181010677: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t439;
    *(uint8_t*)0x7fff001fed5e = t440;
    *(uint8_t*)0x7fff001fed5d = t441;
    *(uint8_t*)0x7fff001fed5c = t442;
    *(uint8_t*)0x7fff001fed5b = t443;
    *(uint8_t*)0x7fff001fed5a = t444;
    *(uint8_t*)0x7fff001fed59 = t445;
    *(uint64_t*)0x7fff001fed58 = v3351;

    // 0x181010686: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t446;
    *(uint8_t*)0x7fff001fed6e = t447;
    *(uint8_t*)0x7fff001fed6d = t448;
    *(uint8_t*)0x7fff001fed6c = t449;
    *(uint8_t*)0x7fff001fed6b = t450;
    *(uint8_t*)0x7fff001fed6a = t451;
    *(uint8_t*)0x7fff001fed69 = t452;
    *(uint64_t*)0x7fff001fed68 = v3364;

    // 0x181010695: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3377;

    // 0x1810106a7: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3392;

    // 0x1810106e9: add r15d, edi
    *(bytes<0>*)<sym> = t453;

    // 0x1810106ec: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x1810106f6: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810106fd: cmp r14, r10
    *(bytes<0>*)<sym> = t454;

    // 0x181010700: adc r12d, r15d
    *(bytes<0>*)<sym> = t455;

    // 0x181010729: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x181010781: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3659;

    // 0x1810107a4: add ecx, edi
    *(bytes<0>*)<sym> = t453;

    // 0x1810107a8: cmp rdx, rsi
    *(bytes<0>*)<sym> = t456;

    // 0x1810107af: cmp r10, rsi
    *(bytes<0>*)<sym> = t457;

    // 0x1810107b2: adc edi, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x1810107bb: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t459;
    *(uint8_t*)0x7fff001fed4e = t460;
    *(uint8_t*)0x7fff001fed4d = t461;
    *(uint8_t*)0x7fff001fed4c = t462;
    *(uint8_t*)0x7fff001fed4b = t463;
    *(uint8_t*)0x7fff001fed4a = t464;
    *(uint8_t*)0x7fff001fed49 = t465;
    *(uint64_t*)0x7fff001fed48 = v3766;

    // 0x1810107cc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t466;
    *(uint8_t*)0x7fff001fed56 = t467;
    *(uint8_t*)0x7fff001fed55 = t468;
    *(uint8_t*)0x7fff001fed54 = t469;
    *(uint8_t*)0x7fff001fed53 = t470;
    *(uint8_t*)0x7fff001fed52 = t471;
    *(uint8_t*)0x7fff001fed51 = t472;
    *(uint64_t*)0x7fff001fed50 = v3794;

    // 0x1810107e1: mov r14d, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x1810107e7: lea eax, [r8 + rcx]
    *(bytes<0>*)<sym> = t474;

    // 0x1810107f0: lea ecx, [r14 + r14]
    *(bytes<0>*)<sym> = t475;

    // 0x1810107f6: mov edx, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x1810107fc: mov ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x1810107fe: shr ecx, 2
    *(bytes<0>*)<sym> = t477;

    // 0x181010803: mov edx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x18101080b: mov edi, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x181010812: mov r10d, esi
    *(bytes<0>*)<sym> = t476;

    // 0x181010818: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t478;
    *(uint8_t*)0x7fff001fedbe = t479;
    *(uint8_t*)0x7fff001fedbd = t480;
    *(uint8_t*)0x7fff001fedbc = t481;
    *(uint8_t*)0x7fff001fedbb = t482;
    *(uint8_t*)0x7fff001fedba = t483;
    *(uint8_t*)0x7fff001fedb9 = t484;
    *(uint64_t*)0x7fff001fedb8 = v3828;

    // 0x18101081c: shr r10d, 3
    *(bytes<0>*)<sym> = t485;

    // 0x181010820: lea r13d, [rdi + r10]
    *(bytes<0>*)<sym> = t486;

    // 0x181010828: cmp dl, bl
    *(bytes<0>*)<sym> = t487;

    // 0x181010830: cmp al, bl
    *(bytes<0>*)<sym> = t488;

    // 0x181010839: mov edx, r13d
    *(bytes<0>*)<sym> = t489;

    // 0x181010842: mov ebx, r13d
    *(bytes<0>*)<sym> = t490;

    // 0x18101084c: mov r12d, r13d
    *(bytes<0>*)<sym> = t491;

    // 0x181010859: mov r13d, r11d
    *(bytes<0>*)<sym> = t492;

    // 0x181010864: cmp r10b, dl
    *(bytes<0>*)<sym> = t493;

    // 0x18101086e: test dil, 7
    *(bytes<0>*)<sym> = t494;

    // 0x18101087b: cmp bl, dl
    *(bytes<0>*)<sym> = t495;

    // 0x181010885: test cl, 7
    *(bytes<0>*)<sym> = t496;

    // 0x181010973: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x6d;
    *(uint8_t*)0x7fff001fed7e = 0x51;
    *(uint8_t*)0x7fff001fed7d = 0x1e;
    *(uint8_t*)0x7fff001fed7c = 0x86;
    *(uint8_t*)0x7fff001fed7b = 0x30;
    *(uint8_t*)0x7fff001fed7a = 0x18;
    *(uint8_t*)0x7fff001fed79 = 0xfb;
    *(uint64_t*)0x7fff001fed78 = v4377;

    // 0x181010994: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7f;
    *(uint8_t*)0x7fff001fed86 = 0x75;
    *(uint8_t*)0x7fff001fed85 = 0x98;
    *(uint8_t*)0x7fff001fed84 = 0x74;
    *(uint8_t*)0x7fff001fed83 = 0xef;
    *(uint8_t*)0x7fff001fed82 = 0x3c;
    *(uint8_t*)0x7fff001fed81 = 0x1;
    *(uint64_t*)0x7fff001fed80 = v4417;

    // 0x1810109d7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xd6;
    *(uint8_t*)0x7fff001fed8e = 0xfd;
    *(uint8_t*)0x7fff001fed8d = 0xdc;
    *(uint8_t*)0x7fff001fed8c = 0x8c;
    *(uint8_t*)0x7fff001fed8b = 0xf4;
    *(uint8_t*)0x7fff001fed8a = 0x58;
    *(uint8_t*)0x7fff001fed89 = 0xa9;
    *(uint64_t*)0x7fff001fed88 = v4497;

    // 0x1810109f0: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t497;
    *(uint8_t*)0x7fff001fee0a = t498;
    *(uint8_t*)0x7fff001fee09 = t499;
    *(uint32_t*)0x7fff001fee08 = t500;

    // 0x181010a03: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4569;

    // 0x181010ad8: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t501;
    *(uint8_t*)0x7fff001fed9e = t502;
    *(uint8_t*)0x7fff001fed9d = t503;
    *(uint8_t*)0x7fff001fed9c = t504;
    *(uint8_t*)0x7fff001fed9b = t505;
    *(uint8_t*)0x7fff001fed9a = t506;
    *(uint8_t*)0x7fff001fed99 = t507;
    *(uint64_t*)0x7fff001fed98 = v3441;

    // 0x181010b18: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4903;

    // 0x181010b24: movzx ecx, cl
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x181010b2d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4929;

    // 0x181010b60: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t510;
    *(uint8_t*)0x7fff001fed76 = t511;
    *(uint8_t*)0x7fff001fed75 = t512;
    *(uint8_t*)0x7fff001fed74 = t513;
    *(uint8_t*)0x7fff001fed73 = t514;
    *(uint8_t*)0x7fff001fed72 = t515;
    *(uint8_t*)0x7fff001fed71 = t516;
    *(uint64_t*)0x7fff001fed70 = v5000;

    // 0x181010c4d: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5270;

    // 0x181010c97: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x30eecd2374e648b1;

    // 0x181010cab: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5377;

    // 0x181010cff: cmp r14, rax
    *(bytes<0>*)<sym> = 0x668127aec989e15c;

    // 0x181010dd2: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5715;

    // 0x181010e22: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc58bd0284dd9b3cd;

    // 0x181010e88: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5869;

    // 0x181010e8f: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t517;
    *(uint8_t*)0x7fff001fedae = t518;
    *(uint8_t*)0x7fff001fedad = t519;
    *(uint8_t*)0x7fff001fedac = t520;
    *(uint8_t*)0x7fff001fedab = t521;
    *(uint8_t*)0x7fff001fedaa = t522;
    *(uint8_t*)0x7fff001feda9 = t523;
    *(uint64_t*)0x7fff001feda8 = v5971;

    // 0x181010ea1: movzx eax, byte ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t524;

    // 0x181010f16: mov edx, r12d
    *(bytes<0>*)<sym> = t525;

    // 0x181010f19: shr edx, cl
    *(bytes<0>*)<sym> = t526;

    // 0x181010f1e: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t527;
    *(uint8_t*)0x7fff001fede6 = t528;
    *(uint8_t*)0x7fff001fede5 = t529;
    *(uint8_t*)0x7fff001fede4 = t530;
    *(uint8_t*)0x7fff001fede3 = t531;
    *(uint8_t*)0x7fff001fede2 = t532;
    *(uint8_t*)0x7fff001fede1 = t533;
    *(uint64_t*)0x7fff001fede0 = v6155;

    // 0x181010fa4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t534;
    *(uint8_t*)0x7fff001fedee = t535;
    *(uint8_t*)0x7fff001feded = t536;
    *(uint8_t*)0x7fff001fedec = t537;
    *(uint8_t*)0x7fff001fedeb = t538;
    *(uint8_t*)0x7fff001fedea = t539;
    *(uint8_t*)0x7fff001fede9 = t540;
    *(uint64_t*)0x7fff001fede8 = v6330;

    // 0x181011088: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t541;
    *(uint8_t*)0x7fff001fee16 = t542;
    *(uint8_t*)0x7fff001fee15 = t543;
    *(uint8_t*)0x7fff001fee14 = t544;
    *(uint8_t*)0x7fff001fee13 = t545;
    *(uint8_t*)0x7fff001fee12 = t546;
    *(uint8_t*)0x7fff001fee11 = t547;
    *(uint64_t*)0x7fff001fee10 = v6596;

    // 0x1810110bb: and edx, eax
    *(bytes<0>*)<sym> = t548;

    // 0x1810110fe: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t549;

    // 0x18101110e: mov edi, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x181011113: and edi, 0xffffff
    *(bytes<0>*)<sym> = t551;

    // 0x181011140: and r10d, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x181011143: and ecx, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x181011149: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181011161: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x1d;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v6889;

    // 0x181011168: mov r9d, esi
    *(bytes<0>*)<sym> = t553;

    // 0x18101116e: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18101117a: cmp r10d, edx
    *(bytes<0>*)<sym> = v6841;

    // 0x181011181: add esi, eax
    *(bytes<0>*)<sym> = t554;

    // 0x1810111cf: mov eax, r13d
    *(bytes<0>*)<sym> = t555;

    // 0x1810111d2: and eax, esi
    *(bytes<0>*)<sym> = t556;

    // 0x1810111d4: add eax, eax
    *(bytes<0>*)<sym> = t557;

    // 0x1810111d6: lea r10d, [rsi + r13]
    *(bytes<0>*)<sym> = t558;

    // 0x1810111da: and r10d, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x1810111dd: neg eax
    *(bytes<0>*)<sym> = t560;

    // 0x1810111df: lea r12d, [rax + r13]
    *(bytes<0>*)<sym> = t561;

    // 0x1810111e3: add r12d, 0x4fdd6c
    *(bytes<0>*)<sym> = t562;

    // 0x1810111ea: and r12d, ebx
    *(bytes<0>*)<sym> = t563;

    // 0x1810111fb: and edi, 0xffdf37cc
    *(bytes<0>*)<sym> = t564;

    // 0x181011203: cmp r10d, esi
    *(bytes<0>*)<sym> = t565;

    // 0x18101120c: cmp r12d, r10d
    *(bytes<0>*)<sym> = t566;

    // 0x181011221: mov r10d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t500;

    // 0x181011225: mov byte ptr [rsi + rax], r10b
    *(uint8_t*)0x7fff001fed28 = t567;
    *(uint8_t*)0x7fff001fed28 = t567;

    // 0x181011229: add ecx, edx
    *(bytes<0>*)<sym> = t568;

    // 0x181011231: lea r10d, [rcx + r14]
    *(bytes<0>*)<sym> = t569;

    // 0x181011238: and esi, ebx
    *(bytes<0>*)<sym> = t570;

    // 0x18101123a: sub r10d, edi
    *(bytes<0>*)<sym> = t571;

    // 0x18101123d: sub r10d, r9d
    *(bytes<0>*)<sym> = t572;

    // 0x181011240: and ebx, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x181011255: and r13d, 0x4c16
    *(bytes<0>*)<sym> = t574;

    // 0x18101125e: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t575;

    // 0x181011267: and eax, edx
    *(bytes<0>*)<sym> = t576;

    // 0x18101126b: cmp esi, r14d
    *(bytes<0>*)<sym> = t577;

    // 0x181011271: or ecx, eax
    *(bytes<0>*)<sym> = t578;

    // 0x181011273: or edi, r9d
    *(bytes<0>*)<sym> = t579;

    // 0x181011276: neg edi
    *(bytes<0>*)<sym> = t580;

    // 0x18101127a: test edi, 0xffffff
    *(bytes<0>*)<sym> = t581;

    // 0x181011283: and eax, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x181011288: cmp ebx, esi
    *(bytes<0>*)<sym> = t583;

    // 0x1810112a3: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t584;
    *(uint8_t*)0x7fff001fee06 = t585;
    *(uint8_t*)0x7fff001fee05 = t586;
    *(uint8_t*)0x7fff001fee04 = t587;
    *(uint8_t*)0x7fff001fee03 = t588;
    *(uint8_t*)0x7fff001fee02 = t589;
    *(uint8_t*)0x7fff001fee01 = t590;
    *(uint64_t*)0x7fff001fee00 = v7364;

    // 0x1810112ae: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = t584;
    *(uint8_t*)0x7fff001fee46 = t585;
    *(uint8_t*)0x7fff001fee45 = t586;
    *(uint8_t*)0x7fff001fee44 = t587;
    *(uint8_t*)0x7fff001fee43 = t588;
    *(uint8_t*)0x7fff001fee42 = t589;
    *(uint8_t*)0x7fff001fee41 = t590;
    *(uint64_t*)0x7fff001fee40 = v7364;

    // 0x1810112b5: mov qword ptr [r9 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t591;
    *(uint8_t*)0x7fff001fee7e = t592;
    *(uint8_t*)0x7fff001fee7d = t593;
    *(uint8_t*)0x7fff001fee7c = t594;
    *(uint8_t*)0x7fff001fee7b = t595;
    *(uint8_t*)0x7fff001fee7a = t596;
    *(uint8_t*)0x7fff001fee79 = t597;
    *(uint64_t*)0x7fff001fee78 = v7390;

    // 0x1810112bd: mov qword ptr [r9 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t598;
    *(uint8_t*)0x7fff001feebe = t599;
    *(uint8_t*)0x7fff001feebd = t600;
    *(uint8_t*)0x7fff001feebc = t601;
    *(uint8_t*)0x7fff001feebb = t602;
    *(uint8_t*)0x7fff001feeba = t603;
    *(uint8_t*)0x7fff001feeb9 = t604;
    *(uint64_t*)0x7fff001feeb8 = v7403;

    // 0x1810112c5: mov qword ptr [r9 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t605;
    *(uint8_t*)0x7fff001feec6 = t606;
    *(uint8_t*)0x7fff001feec5 = t607;
    *(uint8_t*)0x7fff001feec4 = t608;
    *(uint8_t*)0x7fff001feec3 = t609;
    *(uint8_t*)0x7fff001feec2 = t610;
    *(uint8_t*)0x7fff001feec1 = t611;
    *(uint64_t*)0x7fff001feec0 = v7416;

    // 0x1810112cc: mov qword ptr [r9 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t612;
    *(uint8_t*)0x7fff001fef0e = t613;
    *(uint8_t*)0x7fff001fef0d = t614;
    *(uint8_t*)0x7fff001fef0c = t615;
    *(uint8_t*)0x7fff001fef0b = t616;
    *(uint8_t*)0x7fff001fef0a = t617;
    *(uint8_t*)0x7fff001fef09 = t618;
    *(uint64_t*)0x7fff001fef08 = v6680;

    // 0x1810112d9: or edx, eax
    *(bytes<0>*)<sym> = t619;

    // 0x1810112db: or edx, r13d
    *(bytes<0>*)<sym> = t620;

    // 0x1810112de: imul edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t621;

    // 0x1810112e2: add ecx, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1810112e5: lea eax, [rdx + rcx]
    *(bytes<0>*)<sym> = t623;

    // 0x1810112e8: add eax, 0x260b
    *(bytes<0>*)<sym> = t624;

    // 0x181011332: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t625;
    *(uint8_t*)0x7fff001fefb6 = t626;
    *(uint8_t*)0x7fff001fefb5 = t627;
    *(uint8_t*)0x7fff001fefb4 = t628;
    *(uint8_t*)0x7fff001fefb3 = t629;
    *(uint8_t*)0x7fff001fefb2 = t630;
    *(uint8_t*)0x7fff001fefb1 = t631;
    *(uint64_t*)0x7fff001fefb0 = v7568;

    // 0x1810113af: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x8e;
    *(uint8_t*)0x7fff001fefde = 0x14;
    *(uint8_t*)0x7fff001fefdd = 0xf1;
    *(uint8_t*)0x7fff001fefdc = 0x33;
    *(uint8_t*)0x7fff001fefdb = 0xdd;
    *(uint8_t*)0x7fff001fefda = 0x3f;
    *(uint8_t*)0x7fff001fefd9 = 0xce;
    *(uint64_t*)0x7fff001fefd8 = v7699;

    // 0x1803e1a52: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x1803e1a57;

    // 0x1803e1a5f: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x1803e1a61;

    // 0x260b6f9be64fdd6c: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t632;
    *(uint8_t*)0x260b6f9be64fdd6c = t632;

    // 0x260b6f9be64fdd6e: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t633;
    *(uint8_t*)0x260b6f9be64fdd6c = t633;

    // 0x260b6f9be64fdd70: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t634;
    *(uint8_t*)0x260b6f9be64fdd6c = t634;

    // 0x260b6f9be64fdd72: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t635;
    *(uint8_t*)0x260b6f9be64fdd6c = t635;

    // 0x260b6f9be64fdd74: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t636;
    *(uint8_t*)0x260b6f9be64fdd6c = t636;

    // 0x260b6f9be64fdd76: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t637;
    *(uint8_t*)0x260b6f9be64fdd6c = t637;

    // 0x260b6f9be64fdd78: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t638;
    *(uint8_t*)0x260b6f9be64fdd6c = t638;

    // 0x260b6f9be64fdd7a: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t639;
    *(uint8_t*)0x260b6f9be64fdd6c = t639;

    // 0x260b6f9be64fdd7c: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t640;
    *(uint8_t*)0x260b6f9be64fdd6c = t640;

    // 0x260b6f9be64fdd7e: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t641;
    *(uint8_t*)0x260b6f9be64fdd6c = t641;

    // 0x260b6f9be64fdd80: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t642;
    *(uint8_t*)0x260b6f9be64fdd6c = t642;

    // 0x260b6f9be64fdd82: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t643;
    *(uint8_t*)0x260b6f9be64fdd6c = t643;

    // 0x260b6f9be64fdd84: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t644;
    *(uint8_t*)0x260b6f9be64fdd6c = t644;

    // 0x260b6f9be64fdd86: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t645;
    *(uint8_t*)0x260b6f9be64fdd6c = t645;

    // 0x260b6f9be64fdd88: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t646;
    *(uint8_t*)0x260b6f9be64fdd6c = t646;

    // 0x260b6f9be64fdd8a: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t647;
    *(uint8_t*)0x260b6f9be64fdd6c = t647;

    // 0x260b6f9be64fdd8c: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t648;
    *(uint8_t*)0x260b6f9be64fdd6c = t648;

    // 0x260b6f9be64fdd8e: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t649;
    *(uint8_t*)0x260b6f9be64fdd6c = t649;

    // 0x260b6f9be64fdd90: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t650;
    *(uint8_t*)0x260b6f9be64fdd6c = t650;

    // 0x260b6f9be64fdd92: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t651;
    *(uint8_t*)0x260b6f9be64fdd6c = t651;

    // 0x260b6f9be64fdd94: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t652;
    *(uint8_t*)0x260b6f9be64fdd6c = t652;

    // 0x260b6f9be64fdd96: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t653;
    *(uint8_t*)0x260b6f9be64fdd6c = t653;

    // 0x260b6f9be64fdd98: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t654;
    *(uint8_t*)0x260b6f9be64fdd6c = t654;

    // 0x260b6f9be64fdd9a: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t655;
    *(uint8_t*)0x260b6f9be64fdd6c = t655;

    // 0x260b6f9be64fdd9c: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t656;
    *(uint8_t*)0x260b6f9be64fdd6c = t656;

    // 0x260b6f9be64fdd9e: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t657;
    *(uint8_t*)0x260b6f9be64fdd6c = t657;

    // 0x260b6f9be64fdda0: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t658;
    *(uint8_t*)0x260b6f9be64fdd6c = t658;

    // 0x260b6f9be64fdda2: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t659;
    *(uint8_t*)0x260b6f9be64fdd6c = t659;

    // 0x260b6f9be64fdda4: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t660;
    *(uint8_t*)0x260b6f9be64fdd6c = t660;

    // 0x260b6f9be64fdda6: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t661;
    *(uint8_t*)0x260b6f9be64fdd6c = t661;

    // 0x260b6f9be64fdda8: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t662;
    *(uint8_t*)0x260b6f9be64fdd6c = t662;

    // 0x260b6f9be64fddaa: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t663;
    *(uint8_t*)0x260b6f9be64fdd6c = t663;

    // 0x260b6f9be64fddac: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t664;
    *(uint8_t*)0x260b6f9be64fdd6c = t664;

    // 0x260b6f9be64fddae: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t665;
    *(uint8_t*)0x260b6f9be64fdd6c = t665;

    // 0x260b6f9be64fddb0: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t666;
    *(uint8_t*)0x260b6f9be64fdd6c = t666;

    // 0x260b6f9be64fddb2: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t667;
    *(uint8_t*)0x260b6f9be64fdd6c = t667;

    // 0x260b6f9be64fddb4: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t668;
    *(uint8_t*)0x260b6f9be64fdd6c = t668;

    // 0x260b6f9be64fddb6: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t669;
    *(uint8_t*)0x260b6f9be64fdd6c = t669;

    // 0x260b6f9be64fddb8: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t670;
    *(uint8_t*)0x260b6f9be64fdd6c = t670;

    // 0x260b6f9be64fddba: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t671;
    *(uint8_t*)0x260b6f9be64fdd6c = t671;

    // 0x260b6f9be64fddbc: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t672;
    *(uint8_t*)0x260b6f9be64fdd6c = t672;

    // 0x260b6f9be64fddbe: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t673;
    *(uint8_t*)0x260b6f9be64fdd6c = t673;

    // 0x260b6f9be64fddc0: add byte ptr [rax], al
    *(uint8_t*)0x260b6f9be64fdd6c = t674;
    *(uint8_t*)0x260b6f9be64fdd6c = t674;
```
