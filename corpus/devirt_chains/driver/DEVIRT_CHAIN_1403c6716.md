# Devirtualized pseudocode — chain driver_1403c6716

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c6716` |
| seed | `0xf1438a794a3a8139` |
| insns_emulated | `3387` |
| expected_insns | `1033` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403a3d5f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2997 |
| raw mem_writes | 3339 |
| stmts after lifting | 6336 |
| constant-only writes before fold | 3638 |
| constant-only writes after fold  | 3638 |
| byte-stores coalesced | 329 |
| stmts killed by DCE | 2453 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff1c0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3392 * v3302)
    t2 = (v3398 >> 0x1b)
    t3 = zext<?>(v3407)
    t4 = zext<?>(v3416)
    t5 = concat(0x0, ((v3433 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3441)
    t7 = zext<?>(v3453)
    t8 = concat(0x0, ((v3459 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3463)
   t10 = zext<?>(v3482)
   t11 = zext<?>(v3500)
   t12 = concat(0x0, (((~(v3517) & ~(v3521)) == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3525)
   t14 = zext<?>(v3528)
   t15 = zext<?>(v3538)
   t16 = zext<?>(v3547)
   t17 = concat(extract<63:8>(v3417), (((~(v3557) & ~(v3561)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3565)
   t19 = concat(extract<63:8>(v3566), ((((~(v3517) & ~(v3521)) == 1) ? 0x1 : 0x0) | (((~(v3557) & ~(v3561)) == 1) ? 0x1 : 0x0)))
   t20 = zext<?>(v3586)
   t21 = zext<?>(v3589)
   t22 = zext<?>(v3605)
   t23 = concat(0x0, ((v3611 == 0) ? 0x1 : 0x0))
   t24 = zext<?>(v3615)
   t25 = zext<?>(v3624)
   t26 = zext<?>(v3647)
   t27 = concat(0x0, ((v3653 == 0) ? 0x1 : 0x0))
   t28 = concat(0x0, ((v3653 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3659)
   t30 = zext<?>(v3667)
   t31 = zext<?>(v3675)
   t32 = zext<?>(v3683)
   t33 = zext<?>(v3692)
   t34 = concat(0x0, (((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v3728)
   t36 = zext<?>(v3750)
   t37 = concat(extract<63:8>(v3548), (((~(v3760) & ~(v3764)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3768)
   t39 = zext<?>(v3777)
   t40 = zext<?>(v3786)
   t41 = concat(extract<63:8>(v3787), ((((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0) | (((~(v3760) & ~(v3764)) == 1) ? 0x1 : 0x0)))
   t42 = zext<?>(v3796)
   t43 = zext<?>(v3800)
   t44 = concat(0x0, (((~(v3812) & ~(v3816)) == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3820)
   t46 = zext<?>(v3829)
   t47 = zext<?>(v3838)
   t48 = concat(0x0, (((~(v3855) & ~(v3859)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3863)
   t50 = concat(0x0, ((v3878 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3882)
   t52 = zext<?>(v3890)
   t53 = zext<?>(v3899)
   t54 = zext<?>(v3903)
   t55 = zext<?>(v3906)
   t56 = zext<?>(v3928)
   t57 = zext<?>(v3931)
   t58 = zext<?>(v3940)
   t59 = (v3951 >> 0x36)
   t60 = zext<?>(v3960)
   t61 = zext<?>(v3982)
   t62 = zext<?>(v3990)
   t63 = (v3998 >> 0x3f)
   t64 = zext<?>(v4007)
   t65 = zext<?>(v4015)
   t66 = concat(extract<63:8>(v4000), (extract<7:0>(v4000) ^ extract<7:0>(v4015)))
   t67 = concat(extract<63:8>(v4030), (extract<7:0>(v4015) ^ extract<7:0>(v3990)))
   t68 = concat(extract<63:8>(v4030), ((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))))
   t69 = concat(extract<63:8>(v4030), (((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990)))
   t70 = (v3830 << 0x1b)
   t71 = (v3801 | v4053)
   t72 = (v4067 & v4060)
   t73 = (v3941 << 0x36)
   t74 = (v4069 | v4076)
   t75 = (v4092 ^ v4090)
   t76 = (v4094 * v4090)
   t77 = (v4105 >> 0x3c)
   t78 = (v4114 >> 0x20)
   t79 = (v4116 >> (zext<64>(extract<7:0>(v4107)) & 0x3f))
   t80 = (v4123 ^ v4101)
   t81 = (v4139 ^ v4137)
   t82 = (v4141 * v4137)
   t83 = (v4152 >> 0x3c)
   t84 = (v4161 >> 0x20)
   t85 = (v4163 >> (zext<64>(extract<7:0>(v4154)) & 0x3f))
   t86 = (v4130 * v4090)
   t87 = (v4170 ^ v4148)
   t88 = (v4181 * v4137)
   t89 = (v4177 ^ v4188)
   t90 = (v4201 ^ v4199)
   t91 = (v4203 * v4199)
   t92 = (v4214 >> 0x3c)
   t93 = (v4223 >> 0x20)
   t94 = (v4225 >> (zext<64>(extract<7:0>(v4216)) & 0x3f))
   t95 = (v4239 ^ v4192)
   t96 = (v4232 ^ v4210)
   t97 = (v4248 * v4199)
   t98 = (v4255 ^ v4188)
   t99 = (v4266 ^ v4259)
  t100 = (v4268 | v4241)
  t101 = (v4083 ^ v4282)
  t102 = (v4284 * v4282)
  t103 = (v4295 >> 0x3c)
  t104 = (v4304 >> 0x20)
  t105 = (v4306 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
  t106 = (v4313 ^ v4291)
  t107 = (v4320 * v4282)
  t108 = (v4327 ^ v4188)
  t109 = (v4338 ^ v4331)
  t110 = (v4340 | v4275)
  t111 = concat(extract<63:8>(v4030), ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990))))
  t112 = concat(extract<63:8>(v4347), ((v4352 == 0) ? 0x1 : 0x0))
  t113 = concat(extract<63:8>(v4347), (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990)))))
  t114 = (v4367 ^ v4365)
  t115 = (v4369 * v4365)
  t116 = (v4380 >> 0x3c)
  t117 = (v4389 >> 0x20)
  t118 = (v4391 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
  t119 = concat(extract<63:8>(v4016), (extract<7:0>(v4015) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990))))))
  t120 = concat(extract<63:8>(v4016), ((extract<7:0>(v4015) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990))))) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))))
  t121 = (v4398 ^ v4376)
  t122 = (v4419 * v4365)
  t123 = (v4432 ^ v4430)
  t124 = (v4434 * v4430)
  t125 = (v4445 >> 0x3c)
  t126 = (v4454 >> 0x20)
  t127 = (v4456 >> (zext<64>(extract<7:0>(v4447)) & 0x3f))
  t128 = (v4463 ^ v4441)
  t129 = (v4470 * v4430)
  t130 = (v4426 ^ v4477)
  t131 = (v4490 ^ v4488)
  t132 = (v4492 * v4488)
  t133 = (v4503 >> 0x3c)
  t134 = (v4512 >> 0x20)
  t135 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
  t136 = (v4528 ^ v4481)
  t137 = (v4521 ^ v4499)
  t138 = (v4550 * v4488)
  t139 = (v4557 ^ v4477)
  t140 = (v4581 ^ v4579)
  t141 = (v4583 * v4579)
  t142 = (v4594 >> 0x3c)
  t143 = (v4603 >> 0x20)
  t144 = (v4605 >> (zext<64>(extract<7:0>(v4596)) & 0x3f))
  t145 = (v4619 ^ v4561)
  t146 = (v4612 ^ v4590)
  t147 = (v4628 * v4579)
  t148 = concat(extract<63:8>(v4016), (((extract<7:0>(v4015) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990))))) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990))))))
  t149 = (v4635 ^ v4477)
  t150 = (v4653 ^ v4646)
  t151 = concat(0x0, ((v4667 == 1) ? 0x1 : 0x0))
  t152 = (v4709 ^ v4707)
  t153 = (v4713 * v4707)
  t154 = (v4724 >> 0x3c)
  t155 = (v4733 >> 0x20)
  t156 = (v4735 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
  t157 = (v4742 ^ v4720)
  t158 = (v4749 * v4707)
  t159 = (v4762 ^ v4760)
  t160 = (v4764 * v4760)
  t161 = (v4775 >> 0x3c)
  t162 = (v4784 >> 0x20)
  t163 = (v4786 >> (zext<64>(extract<7:0>(v4777)) & 0x3f))
  t164 = (v4793 ^ v4771)
  t165 = (v4800 * v4760)
  t166 = (v4807 ^ v4756)
  t167 = (v4820 ^ v4818)
  t168 = (v4835 * v4818)
  t169 = (v4846 >> 0x3c)
  t170 = (v4855 >> 0x20)
  t171 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
  t172 = (v4871 ^ v4811)
  t173 = (v4864 ^ v4842)
  t174 = (v4880 * v4818)
  t175 = (v4887 ^ v4756)
  t176 = (v4909 ^ v4891)
  t177 = (v4911 | v4873)
  t178 = (v4927 ^ v4925)
  t179 = (v4929 * v4925)
  t180 = (v4940 >> 0x3c)
  t181 = (v4949 >> 0x20)
  t182 = (v4951 >> (zext<64>(extract<7:0>(v4942)) & 0x3f))
  t183 = (v4958 ^ v4936)
  t184 = (v4965 * v4925)
  t185 = (v4972 ^ v4756)
  t186 = (v4983 ^ v4976)
  t187 = (v4985 | v4918)
  t188 = concat(0x0, ((v5015 == 1) ? 0x1 : 0x0))
  t189 = (v4662 | v4537)
  t190 = (v5092 | v4621)
  t191 = concat(0x0, ((v5104 == 0) ? 0x1 : 0x0))
  t192 = concat(0x0, (((v5104 == 0) ? 0x1 : 0x0) | 0x1))
  t193 = concat(0x0, ((((v5104 == 0) ? 0x1 : 0x0) | 0x1) & 0x51))
  t194 = zext<?>(v5122)
  t195 = concat(extract<63:8>(v5123), ~((((extract<7:0>(v4015) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990))))) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990)))))))
  t196 = concat(extract<63:8>(v5123), (~((((extract<7:0>(v4015) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990))))) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990)))))) | 0x1))
  t197 = concat(extract<63:8>(v5123), ((~((((extract<7:0>(v4015) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990))))) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990)))))) | 0x1) & ((((v5104 == 0) ? 0x1 : 0x0) | 0x1) & 0x51)))
  t198 = zext<?>(v5142)
  t199 = (v5152 * v5145)
  t200 = (v5158 + v5154)
  t201 = (v5168 * v2403)
  t202 = zext<?>(v5746)
  t203 = (v4621 | v4530)
  t204 = concat(0x25052bab0f65d3, ((v5822 == 1) ? 0x1 : 0x0))
  t205 = (v5857 ^ v5855)
  t206 = (v5859 * v5855)
  t207 = (v5870 >> 0x3c)
  t208 = (v5879 >> 0x20)
  t209 = (v5881 >> (zext<64>(extract<7:0>(v5872)) & 0x3f))
  t210 = (v5888 ^ v5866)
  t211 = (v5895 * v5855)
  t212 = (v5902 ^ v4477)
  t213 = (v5906 - v5737)
  t214 = (v5937 + v5929)
  t215 = (v5973 ^ v5971)
  t216 = (v5975 * v5971)
  t217 = (v5986 >> 0x3c)
  t218 = (v5995 >> 0x20)
  t219 = (v5997 >> (zext<64>(extract<7:0>(v5988)) & 0x3f))
  t220 = (v6004 ^ v5982)
  t221 = (v6011 * v5971)
  t222 = (v6018 ^ v4756)
  t223 = (v6022 - v5737)
  t224 = (v6086 + v6078)
  t225 = (v6153 << 0x1b)
  t226 = (v6162 | v6155)
  t227 = zext<?>(v6173)
  t228 = (v6182 & v6164)
  t229 = (v6174 << 0x36)
  t230 = (v6184 | v6191)
  t231 = (v6244 - v6235)
  t232 = (v6257 + v6276)
  t233 = (v6280 + v6242)
  t234 = (v6303 - v6295)
  t235 = (v6420 * v6205)
  t236 = (v6305 + v6276)
  t237 = (v6545 * v6547)
  t238 = (v6567 - v6563)
  t239 = (v6621 - v6623)
  t240 = (v6625 + v6466)
  t241 = (v6673 * v6422)
  t242 = (v6693 * v3302)
  t243 = (v6739 - v6280)
  t244 = (v6912 * v6914)
  t245 = (v6914 - v6922)
  t246 = (v6929 + v6937)
  t247 = (v6916 - v6949)
  t248 = (v6953 - v6922)
  t249 = (v6961 + v6937)
  t250 = (v6939 - v6949)
  t251 = (v6949 + v6922)
  t252 = (v7020 + v7012)
  t253 = (v7340 - v7344)
  t254 = (v7354 + v7346)
  t255 = (v7370 - v7344)
  t256 = (v7398 + v7390)
  t257 = (v7668 - v7670)
  t258 = (v7708 + v7710)
  t259 = (v7710 + v6257)
  t260 = (v7700 - v7728)
  t261 = (v7720 - v7728)
  t262 = (v7867 - v6348)
  t263 = (v7929 + v7927)
  t264 = (v9212 - v8175)
  t265 = (v9214 - v9154)
  t266 = (v9230 + v9222)
  t267 = (v10890 ^ v10886)
  t268 = (v10892 * v10886)
  t269 = (v10903 >> 0x3c)
  t270 = (v10912 >> 0x20)
  t271 = (v10914 >> (zext<64>(extract<7:0>(v10905)) & 0x3f))
  t272 = (v10921 ^ v10899)
  t273 = (v10936 * v10886)
  t274 = (v10949 ^ v10947)
  t275 = (v10951 * v10947)
  t276 = (v10962 >> 0x3c)
  t277 = (v10971 >> 0x20)
  t278 = (v10973 >> (zext<64>(extract<7:0>(v10964)) & 0x3f))
  t279 = (v10980 ^ v10958)
  t280 = (v10987 * v10947)
  t281 = (v10994 ^ v10943)
  t282 = (v11005 ^ v10998)
  t283 = (v11016 ^ v11014)
  t284 = (v11018 * v11014)
  t285 = (v11029 >> 0x3c)
  t286 = (v11038 >> 0x20)
  t287 = (v11040 >> (zext<64>(extract<7:0>(v11031)) & 0x3f))
  t288 = (v11047 ^ v11025)
  t289 = (v11054 * v11014)
  t290 = (v11061 ^ v10943)
  t291 = (v11074 ^ v11072)
  t292 = (v11078 * v11072)
  t293 = (v11089 >> 0x3c)
  t294 = (v11098 >> 0x20)
  t295 = (v11100 >> (zext<64>(extract<7:0>(v11091)) & 0x3f))
  t296 = (v11114 ^ v11065)
  t297 = (v11116 | v11007)
  t298 = (v11107 ^ v11085)
  t299 = (v11130 * v11072)
  t300 = (v11137 ^ v10943)
  t301 = (v11148 ^ v11141)
  t302 = (v11150 | v11123)
  t303 = concat(0x0, ((v11222 == 1) ? 0x1 : 0x0))
  t304 = (v11230 ^ v11228)
  t305 = (v11232 * v11228)
  t306 = (v11243 >> 0x3c)
  t307 = (v11252 >> 0x20)
  t308 = (v11254 >> (zext<64>(extract<7:0>(v11245)) & 0x3f))
  t309 = (v11261 ^ v11239)
  t310 = (v11288 * v11228)
  t311 = (v11295 ^ v10943)
  t312 = (v11377 + v11327)
  t313 = (v11872 * v8533)
  t314 = (v11883 | v11885)
  t315 = (v11879 + v11885)
  t316 = (v11894 - v11887)
  t317 = zext<?>(v11908)
  t318 = (v11909 + v11898)
  t319 = zext<?>(v11924)
  t320 = (v11922 - v11925)
  t321 = (v11942 * v11944)
  t322 = (v11952 * v11950)
  t323 = (v11960 & v11958)
  t324 = (v11896 & v11958)
  t325 = (v11906 & v11958)
  t326 = (v11932 & v11958)
  t327 = (v11885 >> 0x24)
  t328 = (v11879 >> 0x24)
  t329 = zext<?>(v12004)
  t330 = zext<?>(v12007)
  t331 = concat(0x0, (((~(v12024) & ~(v12028)) == 1) ? 0x1 : 0x0))
  t332 = concat(0x0, (((~(v12041) & ~(v12045)) == 1) ? 0x1 : 0x0))
  t333 = (v11934 & v11958)
  t334 = zext<?>(v12064)
  t335 = zext<?>(v12073)
  t336 = zext<?>(v12090)
  t337 = zext<?>(v12099)
  t338 = (v12100 << 0x24)
  t339 = (v12049 + v11954)
  t340 = (v12115 + v12108)
  t341 = (v12143 * v11944)
  t342 = zext<?>(v12200)
  t343 = zext<?>(v12203)
  t344 = zext<?>(v12213)
  t345 = zext<?>(v12216)
  t346 = zext<?>(v12224)
  t347 = zext<?>(v12233)
  t348 = zext<?>(v12242)
  t349 = zext<?>(v12250)
  t350 = zext<?>(v12259)
  t351 = zext<?>(v12262)
  t352 = zext<?>(v12271)
  t353 = (v12279 >> 0x15)
  t354 = zext<?>(v12288)
  t355 = zext<?>(v12291)
  t356 = (v12299 >> 0x14)
  t357 = zext<?>(v12310)
  t358 = concat(0x0, (((~(v12327) & ~(v12331)) == 1) ? 0x1 : 0x0))
  t359 = zext<?>(v12360)
  t360 = zext<?>(v12388)
  t361 = zext<?>(v12397)
  t362 = (v12398 << 0x15)
  t363 = (v12272 | v12408)
  t364 = zext<?>(v12424)
  t365 = (v12434 >> 0x2a)
  t366 = zext<?>(v12443)
  t367 = zext<?>(v12446)
  t368 = (v12432 >> 0x29)
  t369 = zext<?>(v12461)
  t370 = zext<?>(v12469)
  t371 = concat(0x0, (((~(v12486) & ~(v12490)) == 1) ? 0x1 : 0x0))
  t372 = zext<?>(v12494)
  t373 = zext<?>(v12502)
  t374 = concat(0x0, ((v12523 == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v12527)
  t376 = zext<?>(v12530)
  t377 = zext<?>(v12538)
  t378 = zext<?>(v12554)
  t379 = (v12578 & v12415)
  t380 = zext<?>(v12589)
  t381 = zext<?>(v12598)
  t382 = (v12599 << 0x2a)
  t383 = (v12580 | v12609)
  t384 = (v12625 >> 0x3e)
  t385 = (v12623 >> 0x3f)
  t386 = zext<?>(v12641)
  t387 = zext<?>(v12651)
  t388 = zext<?>(v12659)
  t389 = concat(0x1fff, (((~(v12669) & ~(v12673)) == 1) ? 0x1 : 0x0))
  t390 = concat(0x1fff, ((((~(v12669) & ~(v12673)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v12641)))
  t391 = concat(extract<63:8>(v12660), (((~(v12686) & ~(v12690)) == 1) ? 0x1 : 0x0))
  t392 = concat(0x0, (((v12523 == 1) ? 0x1 : 0x0) & (((~(v12327) & ~(v12331)) == 1) ? 0x1 : 0x0)))
  t393 = concat(0x0, ((((~(v12486) & ~(v12490)) == 1) ? 0x1 : 0x0) | (((v12523 == 1) ? 0x1 : 0x0) & (((~(v12327) & ~(v12331)) == 1) ? 0x1 : 0x0))))
  t394 = zext<?>(v12725)
  t395 = concat(0x0, ((v12731 == 1) ? 0x1 : 0x0))
  t396 = concat(0x0, (((v12731 == 1) ? 0x1 : 0x0) & ((((~(v12486) & ~(v12490)) == 1) ? 0x1 : 0x0) | (((v12523 == 1) ? 0x1 : 0x0) & (((~(v12327) & ~(v12331)) == 1) ? 0x1 : 0x0)))))
  t397 = concat(0x0, ((((v12731 == 1) ? 0x1 : 0x0) & ((((~(v12486) & ~(v12490)) == 1) ? 0x1 : 0x0) | (((v12523 == 1) ? 0x1 : 0x0) & (((~(v12327) & ~(v12331)) == 1) ? 0x1 : 0x0)))) | (((~(v12686) & ~(v12690)) == 1) ? 0x1 : 0x0)))
  t398 = concat(0x0, (((((v12731 == 1) ? 0x1 : 0x0) & ((((~(v12486) & ~(v12490)) == 1) ? 0x1 : 0x0) | (((v12523 == 1) ? 0x1 : 0x0) & (((~(v12327) & ~(v12331)) == 1) ? 0x1 : 0x0)))) | (((~(v12686) & ~(v12690)) == 1) ? 0x1 : 0x0)) ^ ((((~(v12669) & ~(v12673)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v12641))))
  t399 = zext<?>(v12865)
  t400 = (v12866 << 0x3f)
  t401 = ((extract<0:0>((v12616 >> 0x3f)) == 0) ? v12616 : (v12616 & (v12616 - 0x8000000000000000)))
  t402 = (v12876 + v12173)
  t403 = (v12878 + v12868)
  t404 = (v13087 - v13089)
  t405 = (v13091 - v13078)
  t406 = (v13107 + v13099)
  t407 = (v13173 + v13159)
  t408 = (v13604 - v13606)
  t409 = -(v13606)
  t410 = (v13648 + v13606)
  t411 = (v13795 - v13648)
  t412 = (v13608 - v13648)
  t413 = (v14111 - v14113)
  t414 = (v14123 + v14113)
  t415 = -(v14333)
  t416 = (v14377 + v14387)
  t417 = zext<?>(v14445)
  t418 = zext<?>(v14450)
  t419 = zext<?>(v14458)
  t420 = zext<?>(v14461)
  t421 = zext<?>(v14469)
  t422 = zext<?>(v14478)
  t423 = zext<?>(v14481)
  t424 = zext<?>(v14489)
  t425 = zext<?>(v14498)
  t426 = zext<?>(v14501)
  t427 = zext<?>(v14510)
  t428 = (v14518 >> 0x18)
  t429 = zext<?>(v14527)
  t430 = zext<?>(v14530)
  t431 = (v14540 >> 0x17)
  t432 = zext<?>(v14549)
  t433 = concat(0x0, (((~(v14566) & ~(v14570)) == 1) ? 0x1 : 0x0))
  t434 = zext<?>(v14582)
  t435 = zext<?>(v14593)
  t436 = zext<?>(v14602)
  t437 = (v14603 << 0x18)
  t438 = (v14511 | v14613)
  t439 = zext<?>(v14627)
  t440 = zext<?>(v14635)
  t441 = (v14645 >> 0x30)
  t442 = (v14643 >> 0x2f)
  t443 = zext<?>(v14661)
  t444 = concat(0x0, (((~(v14678) & ~(v14682)) == 1) ? 0x1 : 0x0))
  t445 = zext<?>(v14693)
  t446 = concat(0x0, ((v14700 == 1) ? 0x1 : 0x0))
  t447 = zext<?>(v14704)
  t448 = zext<?>(v14712)
  t449 = zext<?>(v14720)
  t450 = concat(extract<63:16>(v14647), (extract<15:0>(v14647) + zext<?>(v14730)))
  t451 = zext<?>(v14917)
  t452 = (v14620 & v14926)
  t453 = (v14928 + v14387)
  t454 = zext<?>(v14943)
  t455 = (v14944 << 0x30)
  t456 = (v14959 + v14952)
  t457 = (v15133 + v11299)
  t458 = (v15171 + v15163)
  t459 = zext<?>(v15651)
  t460 = zext<?>(v15862)
  t461 = zext<?>(v15923)
  t462 = zext<?>(v16254)
  t463 = zext<?>(v16345)
  t464 = -(v19417)
  t465 = (v19555 - v19649)
  t466 = (v19651 + v19642)
  t467 = (v19675 - v19684)
  t468 = (v19702 + v19692)
  t469 = (v19726 - v19700)
  t470 = (v19908 - v19901)
  t471 = (v19922 + v19901)
  t472 = (v19951 - v19922)
  t473 = (v19969 + v19961)
  t474 = (v20137 * v20139)
  t475 = (v20153 - v20155)
  t476 = (v20249 - v20253)
  t477 = (v20263 + v20253)
  t478 = (v20277 * v20275)
  t479 = -(v20251)
  t480 = (v20327 + v20317)
  t481 = (v20279 - v20251)
  t482 = (v20411 + v20403)
  t483 = extract<63:56>(v2048)
  t484 = extract<55:48>(v2048)
  t485 = extract<47:40>(v2048)
  t486 = extract<39:32>(v2048)
  t487 = extract<31:24>(v2048)
  t488 = extract<23:16>(v2048)
  t489 = extract<15:8>(v2048)
  t490 = extract<63:56>(v2050)
  t491 = extract<55:48>(v2050)
  t492 = extract<47:40>(v2050)
  t493 = extract<39:32>(v2050)
  t494 = extract<31:24>(v2050)
  t495 = extract<23:16>(v2050)
  t496 = extract<15:8>(v2050)
  t497 = extract<63:56>(v2054)
  t498 = extract<55:48>(v2054)
  t499 = extract<47:40>(v2054)
  t500 = extract<39:32>(v2054)
  t501 = extract<31:24>(v2054)
  t502 = extract<23:16>(v2054)
  t503 = extract<15:8>(v2054)
  t504 = extract<63:56>(v2058)
  t505 = extract<55:48>(v2058)
  t506 = extract<47:40>(v2058)
  t507 = extract<39:32>(v2058)
  t508 = extract<31:24>(v2058)
  t509 = extract<23:16>(v2058)
  t510 = extract<15:8>(v2058)
  t511 = extract<63:56>(v2056)
  t512 = extract<55:48>(v2056)
  t513 = extract<47:40>(v2056)
  t514 = extract<39:32>(v2056)
  t515 = extract<31:24>(v2056)
  t516 = extract<23:16>(v2056)
  t517 = extract<15:8>(v2056)
  t518 = extract<63:56>(v2051)
  t519 = extract<55:48>(v2051)
  t520 = extract<47:40>(v2051)
  t521 = extract<39:32>(v2051)
  t522 = extract<31:24>(v2051)
  t523 = extract<23:16>(v2051)
  t524 = extract<15:8>(v2051)
  t525 = extract<63:56>(v2053)
  t526 = extract<55:48>(v2053)
  t527 = extract<47:40>(v2053)
  t528 = extract<39:32>(v2053)
  t529 = extract<31:24>(v2053)
  t530 = extract<23:16>(v2053)
  t531 = extract<15:8>(v2053)
  t532 = extract<63:56>(v2055)
  t533 = extract<55:48>(v2055)
  t534 = extract<47:40>(v2055)
  t535 = extract<39:32>(v2055)
  t536 = extract<31:24>(v2055)
  t537 = extract<23:16>(v2055)
  t538 = extract<15:8>(v2055)
  t539 = extract<63:56>(v2057)
  t540 = extract<55:48>(v2057)
  t541 = extract<47:40>(v2057)
  t542 = extract<39:32>(v2057)
  t543 = extract<31:24>(v2057)
  t544 = extract<23:16>(v2057)
  t545 = extract<15:8>(v2057)
  t546 = extract<63:56>(v2403)
  t547 = extract<55:48>(v2403)
  t548 = extract<47:40>(v2403)
  t549 = extract<39:32>(v2403)
  t550 = extract<31:24>(v2403)
  t551 = extract<23:16>(v2403)
  t552 = extract<15:8>(v2403)
  t553 = extract<63:56>(v2059)
  t554 = extract<55:48>(v2059)
  t555 = extract<47:40>(v2059)
  t556 = extract<39:32>(v2059)
  t557 = extract<31:24>(v2059)
  t558 = extract<23:16>(v2059)
  t559 = extract<15:8>(v2059)
  t560 = extract<63:56>(v2049)
  t561 = extract<55:48>(v2049)
  t562 = extract<47:40>(v2049)
  t563 = extract<39:32>(v2049)
  t564 = extract<31:24>(v2049)
  t565 = extract<23:16>(v2049)
  t566 = extract<15:8>(v2049)
  t567 = extract<63:56>(v3302)
  t568 = extract<55:48>(v3302)
  t569 = extract<47:40>(v3302)
  t570 = extract<39:32>(v3302)
  t571 = extract<31:24>(v3302)
  t572 = extract<23:16>(v3302)
  t573 = extract<15:8>(v3302)
  t574 = extract<31:0>((0x3f + v3394))
  t575 = (v3407 & 0x7ffffff)
  t576 = (v3416 - 0x3f)
  t577 = extract<31:0>((v3439 + v3400))
  t578 = (v3441 & 0x7ffffff)
  t579 = (extract<31:0>(v3461) & extract<31:0>(v3439))
  t580 = extract<63:56>(v3464)
  t581 = extract<55:48>(v3464)
  t582 = extract<47:40>(v3464)
  t583 = extract<39:32>(v3464)
  t584 = extract<31:24>(v3463)
  t585 = extract<23:16>(v3463)
  t586 = extract<15:8>(v3463)
  t587 = extract<31:0>((v3410 + v3412))
  t588 = extract<63:56>(v3410)
  t589 = extract<55:48>(v3410)
  t590 = extract<47:40>(v3410)
  t591 = extract<39:32>(v3410)
  t592 = extract<31:24>(v3410)
  t593 = extract<23:16>(v3410)
  t594 = extract<15:8>(v3410)
  t595 = (v3482 & 0x7ffffff)
  t596 = (v3416 - v3500)
  t597 = extract<31:0>((v3523 + v3442))
  t598 = (v3525 - 0x1)
  t599 = (v3441 + extract<31:0>(v3523))
  t600 = (v3528 & 0x7ffffff)
  t601 = (v3453 - v3547)
  t602 = extract<31:0>(v3523)
  t603 = extract<31:0>(v3485)
  t604 = -(v3586)
  t605 = (v3589 & 0x7ffffff)
  t606 = (extract<31:0>(v3400) + extract<31:0>(v3613))
  t607 = -(v3615)
  t608 = (v3624 & 0x7ffffff)
  t609 = (extract<31:0>(v3657) & extract<31:0>(v3613))
  t610 = (v3659 | extract<31:0>(v3655))
  t611 = (v3407 | 0x7ffffc0)
  t612 = (v3482 - v3675)
  t613 = (v3683 & 0x7ffffff)
  t614 = extract<63:56>(v3693)
  t615 = extract<55:48>(v3693)
  t616 = extract<47:40>(v3693)
  t617 = extract<39:32>(v3693)
  t618 = extract<31:24>(v3692)
  t619 = extract<23:16>(v3692)
  t620 = extract<15:8>(v3692)
  t621 = (v3692 - v3500)
  t622 = (v3538 - extract<31:0>(v3726))
  t623 = extract<63:56>(v3729)
  t624 = extract<55:48>(v3729)
  t625 = extract<47:40>(v3729)
  t626 = extract<39:32>(v3729)
  t627 = extract<31:24>(v3728)
  t628 = extract<23:16>(v3728)
  t629 = extract<15:8>(v3728)
  t630 = (v3728 & 0x7ffffff)
  t631 = (v3750 - v3547)
  t632 = (extract<31:0>(v3439) + extract<31:0>(v3523))
  t633 = (v3768 - extract<31:0>(v3613))
  t634 = extract<31:0>(v3726)
  t635 = ~(v3675)
  t636 = extract<15:0>(v3796)
  t637 = zext<?>(v3799)
  t638 = (v3605 - v3800)
  t639 = (v3777 + extract<31:0>(v3818))
  t640 = (v3820 - extract<31:0>(v3726))
  t641 = (0x7ffffff & v3829)
  t642 = (v3647 - v3838)
  t643 = extract<31:0>((v3729 + v3818))
  t644 = (v3863 & 0x7ffffff)
  t645 = (extract<31:0>(v3880) & extract<31:0>(v3818))
  t646 = (v3882 | extract<31:0>(v3861))
  t647 = ((((~(v3517) & ~(v3521)) == 1) ? 0x1 : 0x0) | (((~(v3557) & ~(v3561)) == 1) ? 0x1 : 0x0))
  t648 = zext<?>(v3898)
  t649 = ((((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0) | (((~(v3760) & ~(v3764)) == 1) ? 0x1 : 0x0))
  t650 = zext<?>(v3902)
  t651 = (v3899 - v3903)
  t652 = extract<63:56>(v3907)
  t653 = extract<55:48>(v3907)
  t654 = extract<47:40>(v3907)
  t655 = extract<39:32>(v3907)
  t656 = extract<31:24>(v3906)
  t657 = extract<23:16>(v3906)
  t658 = extract<15:8>(v3906)
  t659 = extract<31:0>((v3907 + v3926))
  t660 = (v3928 - v3667)
  t661 = (v3931 + v3890)
  t662 = (extract<31:0>(v3953) + v3463)
  t663 = extract<63:56>(v3961)
  t664 = extract<55:48>(v3961)
  t665 = extract<47:40>(v3961)
  t666 = extract<39:32>(v3961)
  t667 = extract<31:24>(v3960)
  t668 = extract<23:16>(v3960)
  t669 = extract<15:8>(v3960)
  t670 = (v3940 >> 0x9)
  t671 = (v3982 & 0x1)
  t672 = (v3960 >> 0x9)
  t673 = (v4007 & 0x1)
  t674 = extract<63:56>(v4530)
  t675 = extract<55:48>(v4530)
  t676 = extract<47:40>(v4530)
  t677 = extract<39:32>(v4530)
  t678 = extract<31:24>(v4530)
  t679 = extract<23:16>(v4530)
  t680 = extract<15:8>(v4530)
  t681 = extract<63:56>(v4477)
  t682 = extract<55:48>(v4477)
  t683 = extract<47:40>(v4477)
  t684 = extract<39:32>(v4477)
  t685 = extract<31:24>(v4477)
  t686 = extract<23:16>(v4477)
  t687 = extract<15:8>(v4477)
  t688 = extract<63:56>(v4711)
  t689 = extract<55:48>(v4711)
  t690 = extract<47:40>(v4711)
  t691 = extract<39:32>(v4711)
  t692 = extract<31:24>(v4711)
  t693 = extract<23:16>(v4711)
  t694 = extract<15:8>(v4711)
  t695 = extract<63:56>(v4756)
  t696 = extract<55:48>(v4756)
  t697 = extract<47:40>(v4756)
  t698 = extract<39:32>(v4756)
  t699 = extract<31:24>(v4756)
  t700 = extract<23:16>(v4756)
  t701 = extract<15:8>(v4756)
  t702 = extract<31:0>(v4639)
  t703 = ((~((((extract<7:0>(v4015) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990))))) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990)))))) | 0x1) & ((((v5104 == 0) ? 0x1 : 0x0) | 0x1) & 0x51))
  t704 = zext<?>(v5141)
  t705 = extract<63:56>(v5377)
  t706 = extract<55:48>(v5377)
  t707 = extract<47:40>(v5377)
  t708 = extract<39:32>(v5377)
  t709 = extract<31:24>(v5377)
  t710 = extract<23:16>(v5377)
  t711 = extract<15:8>(v5377)
  t712 = extract<63:56>(v5554)
  t713 = extract<55:48>(v5554)
  t714 = extract<47:40>(v5554)
  t715 = extract<39:32>(v5554)
  t716 = extract<31:24>(v5554)
  t717 = extract<23:16>(v5554)
  t718 = extract<15:8>(v5554)
  t719 = extract<63:56>(v5567)
  t720 = extract<55:48>(v5567)
  t721 = extract<47:40>(v5567)
  t722 = extract<39:32>(v5567)
  t723 = extract<31:24>(v5567)
  t724 = extract<23:16>(v5567)
  t725 = extract<15:8>(v5567)
  t726 = extract<63:56>(v5580)
  t727 = extract<55:48>(v5580)
  t728 = extract<47:40>(v5580)
  t729 = extract<39:32>(v5580)
  t730 = extract<31:24>(v5580)
  t731 = extract<23:16>(v5580)
  t732 = extract<15:8>(v5580)
  t733 = extract<63:56>(v5619)
  t734 = extract<55:48>(v5619)
  t735 = extract<47:40>(v5619)
  t736 = extract<39:32>(v5619)
  t737 = extract<31:24>(v5619)
  t738 = extract<23:16>(v5619)
  t739 = extract<15:8>(v5619)
  t740 = (((extract<7:0>(v4015) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990))))) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ (((v4352 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4015) ^ extract<7:0>(v3990)) & (extract<7:0>(v4000) ^ extract<7:0>(v4015))) ^ extract<7:0>(v3990)))))
  t741 = zext<?>(v5745)
  t742 = extract<63:56>(v6022)
  t743 = extract<55:48>(v6022)
  t744 = extract<47:40>(v6022)
  t745 = extract<39:32>(v6022)
  t746 = extract<31:24>(v6022)
  t747 = extract<23:16>(v6022)
  t748 = extract<15:8>(v6022)
  t749 = (v3960 + v3906)
  t750 = extract<63:56>(v6257)
  t751 = extract<55:48>(v6257)
  t752 = extract<47:40>(v6257)
  t753 = extract<39:32>(v6257)
  t754 = extract<31:24>(v6257)
  t755 = extract<23:16>(v6257)
  t756 = extract<15:8>(v6257)
  t757 = extract<63:56>(v6280)
  t758 = extract<55:48>(v6280)
  t759 = extract<47:40>(v6280)
  t760 = extract<39:32>(v6280)
  t761 = extract<31:24>(v6280)
  t762 = extract<23:16>(v6280)
  t763 = extract<15:8>(v6280)
  t764 = extract<63:56>(v6305)
  t765 = extract<55:48>(v6305)
  t766 = extract<47:40>(v6305)
  t767 = extract<39:32>(v6305)
  t768 = extract<31:24>(v6305)
  t769 = extract<23:16>(v6305)
  t770 = extract<15:8>(v6305)
  t771 = extract<63:56>(v6205)
  t772 = extract<55:48>(v6205)
  t773 = extract<47:40>(v6205)
  t774 = extract<39:32>(v6205)
  t775 = extract<31:24>(v6205)
  t776 = extract<23:16>(v6205)
  t777 = extract<15:8>(v6205)
  t778 = extract<63:56>(v6633)
  t779 = extract<55:48>(v6633)
  t780 = extract<47:40>(v6633)
  t781 = extract<39:32>(v6633)
  t782 = extract<31:24>(v6633)
  t783 = extract<23:16>(v6633)
  t784 = extract<15:8>(v6633)
  t785 = extract<63:56>(v6878)
  t786 = extract<55:48>(v6878)
  t787 = extract<47:40>(v6878)
  t788 = extract<39:32>(v6878)
  t789 = extract<31:24>(v6878)
  t790 = extract<23:16>(v6878)
  t791 = extract<15:8>(v6878)
  t792 = extract<63:56>(v7034)
  t793 = extract<55:48>(v7034)
  t794 = extract<47:40>(v7034)
  t795 = extract<39:32>(v7034)
  t796 = extract<31:24>(v7034)
  t797 = extract<23:16>(v7034)
  t798 = extract<15:8>(v7034)
  t799 = extract<63:56>(v7120)
  t800 = extract<55:48>(v7120)
  t801 = extract<47:40>(v7120)
  t802 = extract<39:32>(v7120)
  t803 = extract<31:24>(v7120)
  t804 = extract<23:16>(v7120)
  t805 = extract<15:8>(v7120)
  t806 = extract<63:56>(v7317)
  t807 = extract<55:48>(v7317)
  t808 = extract<47:40>(v7317)
  t809 = extract<39:32>(v7317)
  t810 = extract<31:24>(v7317)
  t811 = extract<23:16>(v7317)
  t812 = extract<15:8>(v7317)
  t813 = extract<63:56>(v7412)
  t814 = extract<55:48>(v7412)
  t815 = extract<47:40>(v7412)
  t816 = extract<39:32>(v7412)
  t817 = extract<31:24>(v7412)
  t818 = extract<23:16>(v7412)
  t819 = extract<15:8>(v7412)
  t820 = extract<63:56>(v7642)
  t821 = extract<55:48>(v7642)
  t822 = extract<47:40>(v7642)
  t823 = extract<39:32>(v7642)
  t824 = extract<31:24>(v7642)
  t825 = extract<23:16>(v7642)
  t826 = extract<15:8>(v7642)
  t827 = extract<63:56>(v7655)
  t828 = extract<55:48>(v7655)
  t829 = extract<47:40>(v7655)
  t830 = extract<39:32>(v7655)
  t831 = extract<31:24>(v7655)
  t832 = extract<23:16>(v7655)
  t833 = extract<15:8>(v7655)
  t834 = extract<63:56>(v7848)
  t835 = extract<55:48>(v7848)
  t836 = extract<47:40>(v7848)
  t837 = extract<39:32>(v7848)
  t838 = extract<31:24>(v7848)
  t839 = extract<23:16>(v7848)
  t840 = extract<15:8>(v7848)
  t841 = extract<63:56>(v8148)
  t842 = extract<55:48>(v8148)
  t843 = extract<47:40>(v8148)
  t844 = extract<39:32>(v8148)
  t845 = extract<31:24>(v8148)
  t846 = extract<23:16>(v8148)
  t847 = extract<15:8>(v8148)
  t848 = extract<63:56>(v8375)
  t849 = extract<55:48>(v8375)
  t850 = extract<47:40>(v8375)
  t851 = extract<39:32>(v8375)
  t852 = extract<31:24>(v8375)
  t853 = extract<23:16>(v8375)
  t854 = extract<15:8>(v8375)
  t855 = extract<63:56>(v8388)
  t856 = extract<55:48>(v8388)
  t857 = extract<47:40>(v8388)
  t858 = extract<39:32>(v8388)
  t859 = extract<31:24>(v8388)
  t860 = extract<23:16>(v8388)
  t861 = extract<15:8>(v8388)
  t862 = extract<63:56>(v8416)
  t863 = extract<55:48>(v8416)
  t864 = extract<47:40>(v8416)
  t865 = extract<39:32>(v8416)
  t866 = extract<31:24>(v8416)
  t867 = extract<23:16>(v8416)
  t868 = extract<15:8>(v8416)
  t869 = extract<63:56>(v8442)
  t870 = extract<55:48>(v8442)
  t871 = extract<47:40>(v8442)
  t872 = extract<39:32>(v8442)
  t873 = extract<31:24>(v8442)
  t874 = extract<23:16>(v8442)
  t875 = extract<15:8>(v8442)
  t876 = extract<63:56>(v8468)
  t877 = extract<55:48>(v8468)
  t878 = extract<47:40>(v8468)
  t879 = extract<39:32>(v8468)
  t880 = extract<31:24>(v8468)
  t881 = extract<23:16>(v8468)
  t882 = extract<15:8>(v8468)
  t883 = extract<63:56>(v8481)
  t884 = extract<55:48>(v8481)
  t885 = extract<47:40>(v8481)
  t886 = extract<39:32>(v8481)
  t887 = extract<31:24>(v8481)
  t888 = extract<23:16>(v8481)
  t889 = extract<15:8>(v8481)
  t890 = extract<63:56>(v8494)
  t891 = extract<55:48>(v8494)
  t892 = extract<47:40>(v8494)
  t893 = extract<39:32>(v8494)
  t894 = extract<31:24>(v8494)
  t895 = extract<23:16>(v8494)
  t896 = extract<15:8>(v8494)
  t897 = extract<63:56>(v8507)
  t898 = extract<55:48>(v8507)
  t899 = extract<47:40>(v8507)
  t900 = extract<39:32>(v8507)
  t901 = extract<31:24>(v8507)
  t902 = extract<23:16>(v8507)
  t903 = extract<15:8>(v8507)
  t904 = extract<63:56>(v8520)
  t905 = extract<55:48>(v8520)
  t906 = extract<47:40>(v8520)
  t907 = extract<39:32>(v8520)
  t908 = extract<31:24>(v8520)
  t909 = extract<23:16>(v8520)
  t910 = extract<15:8>(v8520)
  t911 = extract<63:56>(v8533)
  t912 = extract<55:48>(v8533)
  t913 = extract<47:40>(v8533)
  t914 = extract<39:32>(v8533)
  t915 = extract<31:24>(v8533)
  t916 = extract<23:16>(v8533)
  t917 = extract<15:8>(v8533)
  t918 = extract<63:56>(v8414)
  t919 = extract<55:48>(v8414)
  t920 = extract<47:40>(v8414)
  t921 = extract<39:32>(v8414)
  t922 = extract<31:24>(v8414)
  t923 = extract<23:16>(v8414)
  t924 = extract<15:8>(v8414)
  t925 = extract<63:56>(v10362)
  t926 = extract<55:48>(v10362)
  t927 = extract<47:40>(v10362)
  t928 = extract<39:32>(v10362)
  t929 = extract<31:24>(v10362)
  t930 = extract<23:16>(v10362)
  t931 = extract<15:8>(v10362)
  t932 = extract<63:56>(v10711)
  t933 = extract<55:48>(v10711)
  t934 = extract<47:40>(v10711)
  t935 = extract<39:32>(v10711)
  t936 = extract<31:24>(v10711)
  t937 = extract<23:16>(v10711)
  t938 = extract<15:8>(v10711)
  t939 = extract<63:56>(v11299)
  t940 = extract<55:48>(v11299)
  t941 = extract<47:40>(v11299)
  t942 = extract<39:32>(v11299)
  t943 = extract<31:24>(v11299)
  t944 = extract<23:16>(v11299)
  t945 = extract<15:8>(v11299)
  t946 = extract<31:0>((0x1 + v11879))
  t947 = extract<63:56>(v11909)
  t948 = extract<55:48>(v11909)
  t949 = extract<47:40>(v11909)
  t950 = extract<39:32>(v11909)
  t951 = extract<31:24>((0x1 + v11879))
  t952 = extract<23:16>((0x1 + v11879))
  t953 = extract<15:8>((0x1 + v11879))
  t954 = (extract<31:0>(v11898) & v11908)
  t955 = extract<31:0>(v11997)
  t956 = (v12004 | extract<31:0>(v11990))
  t957 = (v11962 - v11969)
  t958 = (v11976 - v11969)
  t959 = (v11983 - v12049)
  t960 = ((extract<31:0>(v12047) + v12007) + zext<?>(v12058))
  t961 = (extract<31:0>(v11997) + extract<31:0>(v11990))
  t962 = (v11983 - v11976)
  t963 = ((v12073 + extract<31:0>(v12030)) + zext<?>(v12084))
  t964 = (v12090 - v12064)
  t965 = extract<63:56>(v12154)
  t966 = extract<55:48>(v12154)
  t967 = extract<47:40>(v12154)
  t968 = extract<39:32>(v12154)
  t969 = extract<31:24>(v12154)
  t970 = extract<23:16>(v12154)
  t971 = extract<15:8>(v12154)
  t972 = extract<31:0>(v12198)
  t973 = (v12200 & 0x1fffff)
  t974 = (v12213 & 0x4cc6c)
  t975 = (v12216 + v12216)
  t976 = (0x4cc6c + extract<31:0>(v12198))
  t977 = (v12233 & 0x1fffff)
  t978 = -(v12224)
  t979 = extract<31:0>((v12198 + v12251))
  t980 = (v12259 + 0x4cc6c)
  t981 = (v12262 & 0x1fffff)
  t982 = extract<31:0>(v12281)
  t983 = (v12288 & 0x1fffff)
  t984 = (extract<31:0>(v12303) & 0x902ea)
  t985 = (v12271 - v12242)
  t986 = extract<63:56>(v12337)
  t987 = extract<55:48>(v12337)
  t988 = extract<47:40>(v12337)
  t989 = extract<39:32>(v12337)
  t990 = extract<31:24>(v12337)
  t991 = extract<23:16>(v12337)
  t992 = extract<15:8>(v12337)
  t993 = (v12242 - v12203)
  t994 = ((extract<31:0>(v12281) + 0x48175) + zext<?>(v12354))
  t995 = (v12360 - v12310)
  t996 = (v12388 - extract<31:0>(v12333))
  t997 = (v12397 & 0x1fffff)
  t998 = extract<31:0>(v12436)
  t999 = (v12443 & 0x1fffff)
  t1000 = (extract<31:0>(v12454) & 0x3ef8)
  t1001 = (v12360 & 0x1fffff)
  t1002 = (v12424 - v12469)
  t1003 = (v12310 | extract<31:0>(v12333))
  t1004 = -(v12494)
  t1005 = (v12502 & 0x1fffff)
  t1006 = extract<31:0>(v12525)
  t1007 = (v12527 & extract<31:0>(v12333))
  t1008 = (v12530 | extract<31:0>(v12492))
  t1009 = (v12469 - v12291)
  t1010 = ((extract<31:0>(v12436) + 0x101f7c) + zext<?>(v12548))
  t1011 = (v12554 - v12461)
  t1012 = (v12589 - v12538)
  t1013 = (extract<31:0>(v12634) ^ extract<31:0>(v12627))
  t1014 = (v12598 & 0x1fffff)
  t1015 = (v12554 & 0x1fffff)
  t1016 = (v12446 - v12659)
  t1017 = (v12651 - v12659)
  t1018 = (v12538 | v12461)
  t1019 = (((((v12731 == 1) ? 0x1 : 0x0) & ((((~(v12486) & ~(v12490)) == 1) ? 0x1 : 0x0) | (((v12523 == 1) ? 0x1 : 0x0) & (((~(v12327) & ~(v12331)) == 1) ? 0x1 : 0x0)))) | (((~(v12686) & ~(v12690)) == 1) ? 0x1 : 0x0)) ^ ((((~(v12669) & ~(v12673)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v12641)))
  t1020 = zext<?>(v12864)
  t1021 = extract<63:56>(v13057)
  t1022 = extract<55:48>(v13057)
  t1023 = extract<47:40>(v13057)
  t1024 = extract<39:32>(v13057)
  t1025 = extract<31:24>(v13057)
  t1026 = extract<23:16>(v13057)
  t1027 = extract<15:8>(v13057)
  t1028 = extract<63:56>(v13181)
  t1029 = extract<55:48>(v13181)
  t1030 = extract<47:40>(v13181)
  t1031 = extract<39:32>(v13181)
  t1032 = extract<31:24>(v13181)
  t1033 = extract<23:16>(v13181)
  t1034 = extract<15:8>(v13181)
  t1035 = extract<63:56>(v14127)
  t1036 = extract<55:48>(v14127)
  t1037 = extract<47:40>(v14127)
  t1038 = extract<39:32>(v14127)
  t1039 = extract<31:24>(v14127)
  t1040 = extract<23:16>(v14127)
  t1041 = extract<15:8>(v14127)
  t1042 = extract<63:56>(v14387)
  t1043 = extract<55:48>(v14387)
  t1044 = extract<47:40>(v14387)
  t1045 = extract<39:32>(v14387)
  t1046 = extract<31:24>(v14387)
  t1047 = extract<23:16>(v14387)
  t1048 = extract<15:8>(v14387)
  t1049 = extract<31:0>(v14443)
  t1050 = (v14445 & 0xffffff)
  t1051 = (v14458 & 0x37d401)
  t1052 = (v14461 + v14461)
  t1053 = extract<31:0>((0xffffffffffb7d401 + v14443))
  t1054 = (v14478 & 0xffffff)
  t1055 = -(v14469)
  t1056 = extract<31:0>((v14443 + v14490))
  t1057 = (v14498 + 0xffb7d401)
  t1058 = (v14501 & 0xffffff)
  t1059 = extract<31:0>(v14520)
  t1060 = (v14527 & 0xffffff)
  t1061 = (extract<31:0>(v14542) & 0x1c24a1)
  t1062 = (v14510 - v14481)
  t1063 = (v14481 - v14450)
  t1064 = ((extract<31:0>(v14520) + 0xe1250) + zext<?>(v14576))
  t1065 = (v14582 - v14549)
  t1066 = (v14593 - extract<31:0>(v14572))
  t1067 = (v14602 & 0xffffff)
  t1068 = (v14582 & 0xffffff)
  t1069 = (extract<31:0>(v14654) & 0x1b308)
  t1070 = (v14627 - v14635)
  t1071 = (v14549 + extract<31:0>(v14572))
  t1072 = (extract<31:0>(v14702) & extract<31:0>(v14572))
  t1073 = (v14704 | extract<31:0>(v14684))
  t1074 = (v14712 | v14661)
  t1075 = (v14635 - v14530)
  t1076 = extract<63:56>(v14757)
  t1077 = extract<55:48>(v14757)
  t1078 = extract<47:40>(v14757)
  t1079 = extract<39:32>(v14757)
  t1080 = extract<31:24>(v14757)
  t1081 = extract<23:16>(v14757)
  t1082 = extract<15:8>(v14757)
  t1083 = extract<63:56>(v14770)
  t1084 = extract<55:48>(v14770)
  t1085 = extract<47:40>(v14770)
  t1086 = extract<39:32>(v14770)
  t1087 = extract<31:24>(v14770)
  t1088 = extract<23:16>(v14770)
  t1089 = extract<15:8>(v14770)
  t1090 = extract<63:56>(v13849)
  t1091 = extract<55:48>(v13849)
  t1092 = extract<47:40>(v13849)
  t1093 = extract<39:32>(v13849)
  t1094 = extract<31:24>(v13849)
  t1095 = extract<23:16>(v13849)
  t1096 = extract<15:8>(v13849)
  t1097 = extract<63:56>(v14857)
  t1098 = extract<55:48>(v14857)
  t1099 = extract<47:40>(v14857)
  t1100 = extract<39:32>(v14857)
  t1101 = extract<31:24>(v14857)
  t1102 = extract<23:16>(v14857)
  t1103 = extract<15:8>(v14857)
  t1104 = (extract<31:0>(v14909) - v14720)
  t1105 = (v14917 + 0xffffd984)
  t1106 = extract<63:56>(v15047)
  t1107 = extract<55:48>(v15047)
  t1108 = extract<47:40>(v15047)
  t1109 = extract<39:32>(v15047)
  t1110 = extract<31:24>(v15047)
  t1111 = extract<23:16>(v15047)
  t1112 = extract<15:8>(v15047)
  t1113 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v15056, v15057, v15058, v15059, v15060, v15061, v15062, v15063)
  t1114 = concat(v7543, v7544, v7545, v7546, v7547, v7548, v7549, v7550, v14860, v14861, v14862, v14863, v14864, v14865, v14866, v14867)
  t1115 = concat(v14823, v14824, v14825, v14826, v14827, v14828, v14829, v14830, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t1116 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v14773, v14774, v14775, v14776, v14777, v14778, v14779, v14780)
  t1117 = concat(v14760, v14761, v14762, v14763, v14764, v14765, v14766, v14767, v14747, v14748, v14749, v14750, v14751, v14752, v14753, v14754)
  t1118 = extract<63:56>(v15561)
  t1119 = extract<55:48>(v15561)
  t1120 = extract<47:40>(v15561)
  t1121 = extract<39:32>(v15561)
  t1122 = extract<31:24>(v15561)
  t1123 = extract<23:16>(v15561)
  t1124 = extract<15:8>(v15561)
  t1125 = extract<63:56>(v16997)
  t1126 = extract<55:48>(v16997)
  t1127 = extract<47:40>(v16997)
  t1128 = extract<39:32>(v16997)
  t1129 = extract<31:24>(v16997)
  t1130 = extract<23:16>(v16997)
  t1131 = extract<15:8>(v16997)
  t1132 = extract<63:56>(v17010)
  t1133 = extract<55:48>(v17010)
  t1134 = extract<47:40>(v17010)
  t1135 = extract<39:32>(v17010)
  t1136 = extract<31:24>(v17010)
  t1137 = extract<23:16>(v17010)
  t1138 = extract<15:8>(v17010)
  t1139 = extract<63:56>(v17036)
  t1140 = extract<55:48>(v17036)
  t1141 = extract<47:40>(v17036)
  t1142 = extract<39:32>(v17036)
  t1143 = extract<31:24>(v17036)
  t1144 = extract<23:16>(v17036)
  t1145 = extract<15:8>(v17036)
  t1146 = extract<63:56>(v17064)
  t1147 = extract<55:48>(v17064)
  t1148 = extract<47:40>(v17064)
  t1149 = extract<39:32>(v17064)
  t1150 = extract<31:24>(v17064)
  t1151 = extract<23:16>(v17064)
  t1152 = extract<15:8>(v17064)
  t1153 = extract<63:56>(v17105)
  t1154 = extract<55:48>(v17105)
  t1155 = extract<47:40>(v17105)
  t1156 = extract<39:32>(v17105)
  t1157 = extract<31:24>(v17105)
  t1158 = extract<23:16>(v17105)
  t1159 = extract<15:8>(v17105)
  t1160 = extract<63:56>(v19458)
  t1161 = extract<55:48>(v19458)
  t1162 = extract<47:40>(v19458)
  t1163 = extract<39:32>(v19458)
  t1164 = extract<31:24>(v19458)
  t1165 = extract<23:16>(v19458)
  t1166 = extract<15:8>(v19458)
  t1167 = extract<63:56>(v19786)
  t1168 = extract<55:48>(v19786)
  t1169 = extract<47:40>(v19786)
  t1170 = extract<39:32>(v19786)
  t1171 = extract<31:24>(v19786)
  t1172 = extract<23:16>(v19786)
  t1173 = extract<15:8>(v19786)
  t1174 = extract<63:56>(v19983)
  t1175 = extract<55:48>(v19983)
  t1176 = extract<47:40>(v19983)
  t1177 = extract<39:32>(v19983)
  t1178 = extract<31:24>(v19983)
  t1179 = extract<23:16>(v19983)
  t1180 = extract<15:8>(v19983)
  t1181 = extract<63:56>(v20425)
  t1182 = extract<55:48>(v20425)
  t1183 = extract<47:40>(v20425)
  t1184 = extract<39:32>(v20425)
  t1185 = extract<31:24>(v20425)
  t1186 = extract<23:16>(v20425)
  t1187 = extract<15:8>(v20425)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fecdc7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141308114: mov rbp, rsp
    rbp = v2809;

    // 0x14130811e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141308126: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14130812e: mov rbx, qword ptr [r12 + 0x1b0]
    rbx = v2770;

    // 0x141308167: mov r9, r14
    r9 = v2833;

    // 0x14130816a: xor r9, r8
    r9 = v2874;

    // 0x141308171: mov rcx, r9
    rcx = v2885;

    // 0x141308178: mov rdi, r9
    rdi = v2885;

    // 0x14130818f: mov r10, r14
    r10 = v2833;

    // 0x141308192: mov r15, r14
    r15 = v2833;

    // 0x141308195: xor r10, r9
    r10 = v2921;

    // 0x14130819c: mov rcx, r10
    rcx = v2934;

    // 0x1413081a3: mov r14, r10
    r14 = v2934;

    // 0x1413081c5: mov r9, r15
    r9 = v2925;

    // 0x1413081cf: xor r9, r8
    r9 = v2985;

    // 0x1413081d6: mov rcx, r9
    rcx = v3007;

    // 0x1413081dd: mov r10, r9
    r10 = v3007;

    // 0x1413081ff: mov rdi, r10
    rdi = v3052;

    // 0x141308218: or r8, rcx
    r8 = v3038;

    // 0x141308229: mov r9, r15
    r9 = v2925;

    // 0x14130822c: xor r9, r8
    r9 = v3112;

    // 0x141308233: mov rcx, r9
    rcx = v3123;

    // 0x14130823a: mov r10, r9
    r10 = v3123;

    // 0x141308269: imul rsi, rcx
    rsi = v2866;

    // 0x141308295: mov r8, rdi
    r8 = v3248;

    // 0x1413082a6: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1413082bb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1413082d4: add r11, rdx
    r11 = v3327;

    // 0x141308306: imul rax, rcx
    rax = t1;

    // 0x14130830a: mov rdi, rax
    rdi = v3394;

    // 0x14130830d: shr rdi, 0x1b
    rdi = t2;

    // 0x141308311: lea r8d, [rax + 0x3f]
    r8 = t3;

    // 0x141308315: mov r9, rax
    r9 = v3394;

    // 0x14130831d: mov eax, r8d
    rax = t3;

    // 0x141308320: and eax, esi
    rax = t4;

    // 0x141308327: setb dl
    rdx = t5;

    // 0x14130832a: lea ecx, [rdx + rdi]
    rcx = t6;

    // 0x141308330: mov r10d, ecx
    r10 = t6;

    // 0x141308333: and r10d, esi
    r10 = t7;

    // 0x141308336: sete r11b
    r11 = t8;

    // 0x14130833a: and r11d, edx
    r11 = t9;

    // 0x141308341: lea r11d, [r9 + rsi]
    r11 = t10;

    // 0x141308345: mov r15, r9
    r15 = v3410;

    // 0x14130834c: mov r13d, r11d
    r13 = t10;

    // 0x14130834f: and r13d, esi
    r13 = t11;

    // 0x141308358: seta r14b
    r14 = t12;

    // 0x14130835c: lea ebx, [r14 + rcx]
    rbx = t13;

    // 0x141308360: dec ebx
    rbx = t14;

    // 0x141308362: mov r9d, ecx
    r9 = t6;

    // 0x141308365: add r9d, r14d
    r9 = t15;

    // 0x141308368: and ebx, esi
    rbx = t16;

    // 0x14130836d: seta al
    rax = t17;

    // 0x141308370: mov r10d, r14d
    r10 = t18;

    // 0x141308373: or r10b, al
    r10 = t19;

    // 0x14130837d: mov r12d, r15d
    r12 = t20;

    // 0x141308380: neg r12d
    r12 = t21;

    // 0x141308385: and r12d, esi
    r12 = t22;

    // 0x141308388: setne cl
    rcx = t23;

    // 0x14130838b: add edi, ecx
    rdi = t24;

    // 0x14130838d: neg edi
    rdi = t25;

    // 0x141308394: and edi, esi
    rdi = t26;

    // 0x141308396: setne al
    rax = t27;

    // 0x141308399: sete r15b
    r15 = t28;

    // 0x14130839d: and r15d, ecx
    r15 = t29;

    // 0x1413083a0: or r15d, eax
    r15 = t30;

    // 0x1413083a3: or r8d, 0x7ffffc0
    r8 = t31;

    // 0x1413083aa: sub r11d, r8d
    r11 = t32;

    // 0x1413083ad: and r11d, esi
    r11 = t33;

    // 0x1413083b9: seta al
    rax = t34;

    // 0x1413083bc: sub r9d, eax
    r9 = t35;

    // 0x1413083bf: mov r13d, r9d
    r13 = t35;

    // 0x1413083c6: and r13d, esi
    r13 = t36;

    // 0x1413083cc: seta bl
    rbx = t37;

    // 0x1413083cf: add edx, r14d
    rdx = t38;

    // 0x1413083d2: sub edx, ecx
    rdx = t39;

    // 0x1413083d4: mov ecx, eax
    rcx = t40;

    // 0x1413083d6: or cl, bl
    rcx = t41;

    // 0x1413083d8: not r8d
    r8 = t42;

    // 0x1413083db: movzx r14d, r8w
    r14 = t43;

    // 0x1413083e5: seta r8b
    r8 = t44;

    // 0x1413083e9: add edx, r8d
    rdx = t45;

    // 0x1413083ec: sub edx, eax
    rdx = t46;

    // 0x1413083ee: and esi, edx
    rsi = t47;

    // 0x1413083f4: seta al
    rax = t48;

    // 0x1413083f7: lea esi, [r9 + r8]
    rsi = t49;

    // 0x141308403: sete dil
    rdi = t50;

    // 0x141308407: and edi, r8d
    rdi = t51;

    // 0x14130840a: or edi, eax
    rdi = t52;

    // 0x14130840c: movzx esi, r10b
    rsi = t53;

    // 0x141308410: movzx eax, cl
    rax = t54;

    // 0x141308413: sub esi, eax
    rsi = t55;

    // 0x141308419: mov rax, qword ptr [rbp - 8]
    rax = v3464;

    // 0x14130841d: lea ecx, [rsi + rax]
    rcx = t56;

    // 0x141308420: sub ecx, r15d
    rcx = t57;

    // 0x141308423: add ecx, edi
    rcx = t58;

    // 0x141308425: mov r11, qword ptr [rbp - 0x28]
    r11 = v3410;

    // 0x141308429: mov rsi, r11
    rsi = v3949;

    // 0x14130842c: shr rsi, 0x36
    rsi = t59;

    // 0x141308430: add esi, eax
    rsi = t60;

    // 0x141308436: mov eax, ecx
    rax = t58;

    // 0x141308438: shr eax, 9
    rax = t61;

    // 0x14130843b: and eax, 1
    rax = t62;

    // 0x14130843e: mov r8, r11
    r8 = v3949;

    // 0x141308441: shr r8, 0x3f
    r8 = t63;

    // 0x141308445: shr esi, 9
    rsi = t64;

    // 0x141308448: and esi, 1
    rsi = t65;

    // 0x14130844b: xor r8b, sil
    r8 = t66;

    // 0x14130844e: mov ebx, esi
    rbx = t65;

    // 0x141308450: xor bl, al
    rbx = t67;

    // 0x141308452: and bl, r8b
    rbx = t68;

    // 0x141308455: xor bl, al
    rbx = t69;

    // 0x141308457: shl rdx, 0x1b
    rdx = t70;

    // 0x14130845b: or r14, rdx
    r14 = t71;

    // 0x141308468: and rax, r14
    rax = t72;

    // 0x14130846b: shl rcx, 0x36
    rcx = t73;

    // 0x14130846f: or rax, rcx
    rax = t74;

    // 0x14130847c: mov r9, rax
    r9 = v4083;

    // 0x14130847f: xor r9, rdx
    r9 = t75;

    // 0x141308482: imul r9, rdx
    r9 = t76;

    // 0x141308486: mov rcx, r9
    rcx = v4101;

    // 0x141308489: shr rcx, 0x3c
    rcx = t77;

    // 0x14130848d: mov rdi, r9
    rdi = v4101;

    // 0x141308490: shr rdi, 0x20
    rdi = t78;

    // 0x141308494: shr rdi, cl
    rdi = t79;

    // 0x141308497: xor rdi, r9
    rdi = t80;

    // 0x1413084a4: mov r14, rax
    r14 = v4083;

    // 0x1413084a7: xor r14, r10
    r14 = t81;

    // 0x1413084aa: imul r14, r10
    r14 = t82;

    // 0x1413084ae: mov rcx, r14
    rcx = v4148;

    // 0x1413084b1: shr rcx, 0x3c
    rcx = t83;

    // 0x1413084b5: mov r9, r14
    r9 = v4148;

    // 0x1413084b8: shr r9, 0x20
    r9 = t84;

    // 0x1413084bc: shr r9, cl
    r9 = t85;

    // 0x1413084bf: imul rdi, rdx
    rdi = t86;

    // 0x1413084c3: xor r9, r14
    r9 = t87;

    // 0x1413084c6: imul r9, r10
    r9 = t88;

    // 0x1413084ca: xor rdi, r9
    rdi = t89;

    // 0x1413084d7: mov r10, rax
    r10 = v4083;

    // 0x1413084da: xor r10, rdx
    r10 = t90;

    // 0x1413084dd: imul r10, rdx
    r10 = t91;

    // 0x1413084e1: mov rcx, r10
    rcx = v4210;

    // 0x1413084e4: shr rcx, 0x3c
    rcx = t92;

    // 0x1413084e8: mov r14, r10
    r14 = v4210;

    // 0x1413084eb: shr r14, 0x20
    r14 = t93;

    // 0x1413084ef: shr r14, cl
    r14 = t94;

    // 0x1413084fc: xor rcx, rdi
    rcx = t95;

    // 0x1413084ff: xor r14, r10
    r14 = t96;

    // 0x141308502: imul r14, rdx
    r14 = t97;

    // 0x141308506: xor r14, r9
    r14 = t98;

    // 0x141308513: xor rdx, r14
    rdx = t99;

    // 0x141308516: or rdx, rcx
    rdx = t100;

    // 0x141308523: xor rax, rdi
    rax = t101;

    // 0x141308526: imul rax, rdi
    rax = t102;

    // 0x14130852a: mov rcx, rax
    rcx = v4291;

    // 0x14130852d: shr rcx, 0x3c
    rcx = t103;

    // 0x141308531: mov r10, rax
    r10 = v4291;

    // 0x141308534: shr r10, 0x20
    r10 = t104;

    // 0x141308538: shr r10, cl
    r10 = t105;

    // 0x14130853b: xor r10, rax
    r10 = t106;

    // 0x14130853e: imul r10, rdi
    r10 = t107;

    // 0x141308542: xor r10, r9
    r10 = t108;

    // 0x14130854f: xor rax, r10
    rax = t109;

    // 0x141308552: or rax, rdx
    rax = t110;

    // 0x141308555: not bl
    rbx = t111;

    // 0x141308557: setne al
    rax = t112;

    // 0x14130855a: and al, bl
    rax = t113;

    // 0x141308566: mov r9, r11
    r9 = v3949;

    // 0x141308569: xor r9, rdx
    r9 = t114;

    // 0x14130856c: imul r9, rdx
    r9 = t115;

    // 0x141308570: mov rcx, r9
    rcx = v4376;

    // 0x141308573: shr rcx, 0x3c
    rcx = t116;

    // 0x141308577: mov rdi, r9
    rdi = v4376;

    // 0x14130857a: shr rdi, 0x20
    rdi = t117;

    // 0x14130857e: shr rdi, cl
    rdi = t118;

    // 0x141308581: xor sil, al
    rsi = t119;

    // 0x141308584: and sil, r8b
    rsi = t120;

    // 0x141308587: xor rdi, r9
    rdi = t121;

    // 0x14130858a: imul rdi, rdx
    rdi = t122;

    // 0x141308598: mov r9, r11
    r9 = v3949;

    // 0x14130859b: xor r9, r8
    r9 = t123;

    // 0x14130859e: imul r9, r8
    r9 = t124;

    // 0x1413085a2: mov rcx, r9
    rcx = v4441;

    // 0x1413085a5: shr rcx, 0x3c
    rcx = t125;

    // 0x1413085a9: mov rdx, r9
    rdx = v4441;

    // 0x1413085ac: shr rdx, 0x20
    rdx = t126;

    // 0x1413085b0: shr rdx, cl
    rdx = t127;

    // 0x1413085b3: xor rdx, r9
    rdx = t128;

    // 0x1413085b6: imul rdx, r8
    rdx = t129;

    // 0x1413085ba: xor rdi, rdx
    rdi = t130;

    // 0x1413085c7: mov r10, r11
    r10 = v3949;

    // 0x1413085ca: xor r10, r9
    r10 = t131;

    // 0x1413085cd: imul r10, r9
    r10 = t132;

    // 0x1413085d1: mov rcx, r10
    rcx = v4499;

    // 0x1413085d4: shr rcx, 0x3c
    rcx = t133;

    // 0x1413085d8: mov r8, r10
    r8 = v4499;

    // 0x1413085db: shr r8, 0x20
    r8 = t134;

    // 0x1413085df: shr r8, cl
    r8 = t135;

    // 0x1413085ec: xor rcx, rdi
    rcx = t136;

    // 0x1413085ef: mov r13, rcx
    r13 = v4530;

    // 0x1413085f6: xor r8, r10
    r8 = t137;

    // 0x1413085f9: imul r8, r9
    r8 = t138;

    // 0x1413085fd: xor r8, rdx
    r8 = t139;

    // 0x14130860e: mov r9, r11
    r9 = v3949;

    // 0x141308611: xor r9, rdi
    r9 = t140;

    // 0x141308614: imul r9, rdi
    r9 = t141;

    // 0x141308618: mov rcx, r9
    rcx = v4590;

    // 0x14130861b: shr rcx, 0x3c
    rcx = t142;

    // 0x14130861f: mov r10, r9
    r10 = v4590;

    // 0x141308622: shr r10, 0x20
    r10 = t143;

    // 0x141308626: shr r10, cl
    r10 = t144;

    // 0x141308633: xor rbx, r8
    rbx = t145;

    // 0x141308636: xor r10, r9
    r10 = t146;

    // 0x141308639: imul r10, rdi
    r10 = t147;

    // 0x14130863d: xor sil, al
    rsi = t148;

    // 0x141308640: xor r10, rdx
    r10 = t149;

    // 0x14130864f: xor r9, r10
    r9 = t150;

    // 0x141308652: sete al
    rax = t151;

    // 0x141308666: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2835;

    // 0x141308671: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x141308678: mov rax, qword ptr [r15 + 0x30]
    rax = v2050;

    // 0x141308686: mov r8, rax
    r8 = v4705;

    // 0x141308689: mov r14, rax
    r14 = v4705;

    // 0x14130868c: xor r8, rdi
    r8 = t152;

    // 0x14130868f: imul r8, rdi
    r8 = t153;

    // 0x141308693: mov rcx, r8
    rcx = v4720;

    // 0x141308696: shr rcx, 0x3c
    rcx = t154;

    // 0x14130869a: mov rax, r8
    rax = v4720;

    // 0x14130869d: shr rax, 0x20
    rax = t155;

    // 0x1413086a1: shr rax, cl
    rax = t156;

    // 0x1413086a4: xor rax, r8
    rax = t157;

    // 0x1413086a7: imul rax, rdi
    rax = t158;

    // 0x1413086b5: mov r10, r14
    r10 = v4711;

    // 0x1413086b8: xor r10, r8
    r10 = t159;

    // 0x1413086bb: imul r10, r8
    r10 = t160;

    // 0x1413086bf: mov rcx, r10
    rcx = v4771;

    // 0x1413086c2: shr rcx, 0x3c
    rcx = t161;

    // 0x1413086c6: mov rdi, r10
    rdi = v4771;

    // 0x1413086c9: shr rdi, 0x20
    rdi = t162;

    // 0x1413086cd: shr rdi, cl
    rdi = t163;

    // 0x1413086d0: xor rdi, r10
    rdi = t164;

    // 0x1413086d3: imul rdi, r8
    rdi = t165;

    // 0x1413086d7: xor rdi, rax
    rdi = t166;

    // 0x1413086e4: mov r10, r14
    r10 = v4711;

    // 0x1413086e7: mov r12, r14
    r12 = v4711;

    // 0x1413086f1: xor r10, r8
    r10 = t167;

    // 0x1413086f4: imul r10, r8
    r10 = t168;

    // 0x1413086f8: mov rcx, r10
    rcx = v4842;

    // 0x1413086fb: shr rcx, 0x3c
    rcx = t169;

    // 0x1413086ff: mov r14, r10
    r14 = v4842;

    // 0x141308702: shr r14, 0x20
    r14 = t170;

    // 0x141308706: shr r14, cl
    r14 = t171;

    // 0x141308713: xor rcx, rdi
    rcx = t172;

    // 0x141308716: xor r14, r10
    r14 = t173;

    // 0x141308719: imul r14, r8
    r14 = t174;

    // 0x14130871d: xor r14, rax
    r14 = t175;

    // 0x141308731: xor rdi, r14
    rdi = t176;

    // 0x141308734: or rdi, rcx
    rdi = t177;

    // 0x141308741: mov r10, r12
    r10 = v4822;

    // 0x141308744: xor r10, r8
    r10 = t178;

    // 0x141308747: imul r10, r8
    r10 = t179;

    // 0x14130874b: mov rcx, r10
    rcx = v4936;

    // 0x14130874e: shr rcx, 0x3c
    rcx = t180;

    // 0x141308752: mov r14, r10
    r14 = v4936;

    // 0x141308755: shr r14, 0x20
    r14 = t181;

    // 0x141308759: shr r14, cl
    r14 = t182;

    // 0x14130875c: xor r14, r10
    r14 = t183;

    // 0x14130875f: imul r14, r8
    r14 = t184;

    // 0x141308763: xor r14, rax
    r14 = t185;

    // 0x141308770: xor rcx, r14
    rcx = t186;

    // 0x141308773: mov r14, rdx
    r14 = v4691;

    // 0x14130877f: or rcx, rdi
    rcx = t187;

    // 0x141308782: sete r10b
    r10 = t188;

    // 0x14130879b: mov rdi, r11
    rdi = v5019;

    // 0x14130879e: or rdi, rax
    rdi = v5037;

    // 0x1413087a1: mov r8, rdi
    r8 = v5052;

    // 0x1413087ae: mov r12, rdx
    r12 = v4691;

    // 0x1413087b9: or r9, r13
    r9 = t189;

    // 0x1413087bc: or r9, rbx
    r9 = t190;

    // 0x1413087bf: setne dil
    rdi = t191;

    // 0x1413087c3: or dil, al
    rdi = t192;

    // 0x1413087c6: and dil, cl
    rdi = t193;

    // 0x1413087c9: mov ecx, esi
    rcx = t194;

    // 0x1413087cb: not cl
    rcx = t195;

    // 0x1413087cd: or cl, al
    rcx = t196;

    // 0x1413087cf: and cl, dil
    rcx = t197;

    // 0x1413087d2: movzx ecx, cl
    rcx = t198;

    // 0x1413087d5: or rcx, r8
    rcx = v5143;

    // 0x1413087e2: imul rdi, rcx
    rdi = t199;

    // 0x1413087f0: add rcx, rdi
    rcx = t200;

    // 0x1413087f3: mov r11, rcx
    r11 = v5160;

    // 0x141308800: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2925;

    // 0x141308807: mov r8, r13
    r8 = v5172;

    // 0x14130880a: xor r8, rdi
    r8 = v5170;

    // 0x141308811: mov rcx, r8
    rcx = v5183;

    // 0x141308818: mov rax, r8
    rax = v5183;

    // 0x14130882f: mov r9, r13
    r9 = v5172;

    // 0x141308832: xor r9, r8
    r9 = v5219;

    // 0x141308839: mov rcx, r9
    rcx = v5230;

    // 0x141308840: mov r10, r9
    r10 = v5230;

    // 0x141308860: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3052;

    // 0x14130887e: mov r9, r13
    r9 = v5172;

    // 0x141308881: xor r9, r8
    r9 = v5310;

    // 0x141308888: mov rcx, r9
    rcx = v5321;

    // 0x14130888f: mov r10, r9
    r10 = v5321;

    // 0x1413088b0: imul r11, qword ptr [r15 + 0x150]
    r11 = t201;

    // 0x1413088cc: imul r9, qword ptr [rbp - 0x78]
    r9 = v5394;

    // 0x1413088e5: mov r10, r13
    r10 = v5172;

    // 0x1413088e8: xor r10, rdi
    r10 = v5422;

    // 0x1413088ef: mov rcx, r10
    rcx = v5433;

    // 0x1413088f6: mov r11, r10
    r11 = v5433;

    // 0x141308927: mov r11, r13
    r11 = v5172;

    // 0x14130892a: xor r11, r10
    r11 = v5499;

    // 0x141308931: mov rcx, r11
    rcx = v5510;

    // 0x141308938: mov r14, r11
    r14 = v5510;

    // 0x141308942: mov rcx, r15
    rcx = v4703;

    // 0x141308945: mov r13, qword ptr [r15]
    r13 = v2710;

    // 0x14130894f: mov rax, qword ptr [r15 + 8]
    rax = v2048;

    // 0x14130895a: mov rax, qword ptr [r15 + 0xf8]
    rax = v2053;

    // 0x141308968: mov r15, qword ptr [r15 + 0x100]
    r15 = v2055;

    // 0x141308992: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x14130899d: mov rax, qword ptr [rcx + 0x198]
    rax = v2729;

    // 0x1413089ab: mov r15, qword ptr [rcx + 0x1a0]
    r15 = v2742;

    // 0x1413089cd: mov rax, qword ptr [rbp - 0x10]
    rax = v3335;

    // 0x1413089d1: mov r15, qword ptr [rbp - 0x40]
    r15 = v3373;

    // 0x1413089e6: mov rcx, r14
    rcx = v5706;

    // 0x1413089fd: add r8, r9
    r8 = v5402;

    // 0x141308a00: movzx eax, sil
    rax = t202;

    // 0x141308a04: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3248;

    // 0x141308a20: lea rsi, [r8 + r10]
    rsi = v5737;

    // 0x141308a3e: or rbx, qword ptr [rbp - 0x80]
    rbx = t203;

    // 0x141308a42: sete cl
    rcx = t204;

    // 0x141308a4a: mov rax, qword ptr [rbp - 8]
    rax = v4669;

    // 0x141308a5e: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3410;

    // 0x141308a62: xor rbx, r11
    rbx = t205;

    // 0x141308a65: imul rbx, r11
    rbx = t206;

    // 0x141308a69: mov rcx, rbx
    rcx = v5866;

    // 0x141308a6c: shr rcx, 0x3c
    rcx = t207;

    // 0x141308a70: mov r15, rbx
    r15 = v5866;

    // 0x141308a73: shr r15, 0x20
    r15 = t208;

    // 0x141308a77: shr r15, cl
    r15 = t209;

    // 0x141308a7a: xor r15, rbx
    r15 = t210;

    // 0x141308a7d: imul r15, r11
    r15 = t211;

    // 0x141308a81: xor r15, qword ptr [rbp - 0x30]
    r15 = t212;

    // 0x141308a85: sub r15, r8
    r15 = t213;

    // 0x141308a88: sub r15, r10
    r15 = v5913;

    // 0x141308a8b: sub r15, r9
    r15 = v5921;

    // 0x141308a98: add rbx, r15
    rbx = t214;

    // 0x141308aad: sub r11, rdx
    r11 = v5953;

    // 0x141308abd: mov rax, qword ptr [rbp - 0xe0]
    rax = v4711;

    // 0x141308ac4: xor rax, r15
    rax = t215;

    // 0x141308ac7: imul rax, r15
    rax = t216;

    // 0x141308acb: mov rcx, rax
    rcx = v5982;

    // 0x141308ace: shr rcx, 0x3c
    rcx = t217;

    // 0x141308ad2: mov r12, rax
    r12 = v5982;

    // 0x141308ad5: shr r12, 0x20
    r12 = t218;

    // 0x141308ad9: shr r12, cl
    r12 = t219;

    // 0x141308adc: xor r12, rax
    r12 = t220;

    // 0x141308adf: imul r12, r15
    r12 = t221;

    // 0x141308ae3: xor r12, qword ptr [rbp - 0xa0]
    r12 = t222;

    // 0x141308af1: sub r12, r8
    r12 = t223;

    // 0x141308af4: sub r12, r10
    r12 = v6040;

    // 0x141308af7: sub r12, r9
    r12 = v6048;

    // 0x141308afa: sub r12, rbx
    r12 = v6056;

    // 0x141308afd: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5037;

    // 0x141308b08: sub r12, r11
    r12 = v6064;

    // 0x141308b15: add rcx, r12
    rcx = t224;

    // 0x141308b1b: add rsi, rdx
    rsi = v6096;

    // 0x141308b1e: add rsi, r11
    rsi = v6104;

    // 0x141308b36: add rax, rcx
    rax = v6122;

    // 0x141308b3d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3729;

    // 0x141308b41: shl rcx, 0x1b
    rcx = t225;

    // 0x141308b45: mov rax, qword ptr [rbp - 0x60]
    rax = v3693;

    // 0x141308b49: or rax, rcx
    rax = t226;

    // 0x141308b4c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3961;

    // 0x141308b50: add ecx, dword ptr [rbp - 0x50]
    rcx = t227;

    // 0x141308b5d: and rdx, rax
    rdx = t228;

    // 0x141308b60: shl rcx, 0x36
    rcx = t229;

    // 0x141308b64: or rdx, rcx
    rdx = t230;

    // 0x141308b67: mov r10, rdx
    r10 = v6198;

    // 0x141308b6a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3184;

    // 0x141308b6e: mov rax, rcx
    rax = v6207;

    // 0x141308b71: mov r9, rdi
    r9 = v5688;

    // 0x141308b74: or rax, rdi
    rax = v6209;

    // 0x141308b77: mov rdi, rax
    rdi = v6213;

    // 0x141308b8f: mov rsi, rax
    rsi = v6235;

    // 0x141308b92: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3302;

    // 0x141308b9d: sub rdx, rax
    rdx = t231;

    // 0x141308bae: lea rax, [rdx + r13]
    rax = t232;

    // 0x141308bb2: imul rax, rdi
    rax = v6278;

    // 0x141308bba: add rax, rsi
    rax = t233;

    // 0x141308bbd: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3410;

    // 0x141308bc1: sub rsi, rax
    rsi = t234;

    // 0x141308bc8: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5263;

    // 0x141308be3: add rdx, rdi
    rdx = v6324;

    // 0x141308be6: mov r11, rdx
    r11 = v6348;

    // 0x141308bed: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5751;

    // 0x141308bf1: mov r15, rdx
    r15 = v6369;

    // 0x141308bf4: or r15, r8
    r15 = v6072;

    // 0x141308bf7: or r15, r9
    r15 = v6211;

    // 0x141308c04: imul r12, rcx
    r12 = v6387;

    // 0x141308c19: mov r8, rdi
    r8 = v6403;

    // 0x141308c2d: mov rdi, r10
    rdi = v6205;

    // 0x141308c37: imul rbx, r10
    rbx = t235;

    // 0x141308c3b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5606;

    // 0x141308c42: sub rbx, r9
    rbx = v6435;

    // 0x141308c45: mov rax, rdx
    rax = v6369;

    // 0x141308c50: mov r14, r13
    r14 = v6276;

    // 0x141308c53: lea rdx, [rsi + r13]
    rdx = t236;

    // 0x141308c74: mov r13, rax
    r13 = v6449;

    // 0x141308c77: sub r12, r8
    r12 = v6389;

    // 0x141308c99: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5554;

    // 0x141308ca0: imul rax, rsi
    rax = t237;

    // 0x141308ca4: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2925;

    // 0x141308cab: sub rax, rbx
    rax = v6549;

    // 0x141308cae: imul rax, rcx
    rax = v6555;

    // 0x141308cb2: sub rsi, rbx
    rsi = v6547;

    // 0x141308cb5: sub rsi, rax
    rsi = t238;

    // 0x141308cb8: add rax, rbx
    rax = v6563;

    // 0x141308cdb: add r8, r10
    r8 = v6603;

    // 0x141308cde: mov r11, qword ptr [rbp - 0x90]
    r11 = v5795;

    // 0x141308ce9: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5567;

    // 0x141308cf0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6235;

    // 0x141308cf4: sub rcx, rdx
    rcx = t239;

    // 0x141308cf7: add rcx, r14
    rcx = t240;

    // 0x141308d01: mov rcx, r9
    rcx = v6439;

    // 0x141308d04: add rcx, qword ptr [rbp - 0x38]
    rcx = v6451;

    // 0x141308d19: imul r9, rdi
    r9 = t241;

    // 0x141308d1d: sub r9, rcx
    r9 = v6675;

    // 0x141308d20: mov rcx, r11
    rcx = v6615;

    // 0x141308d31: imul r11, qword ptr [rbp - 0xc8]
    r11 = t242;

    // 0x141308d39: sub r14, qword ptr [rbp - 0x40]
    r14 = v6466;

    // 0x141308d44: mov rdi, r14
    rdi = v6699;

    // 0x141308d51: add r11, rdi
    r11 = v6695;

    // 0x141308d54: sub r11, qword ptr [rbp - 0x60]
    r11 = t243;

    // 0x141308d5c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6495;

    // 0x141308d60: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6348;

    // 0x141308d64: add rdi, rdx
    rdi = v6761;

    // 0x141308d86: sub r12, qword ptr [rbp - 0x58]
    r12 = v6512;

    // 0x141308da2: mov r14, rcx
    r14 = v6687;

    // 0x141308da5: or r14, qword ptr [rbp - 8]
    r14 = v5837;

    // 0x141308da9: or r15, qword ptr [rbp - 0xc0]
    r15 = v5019;

    // 0x141308db0: or r15, r14
    r15 = v6842;

    // 0x141308dbe: add rsi, rax
    rsi = v6583;

    // 0x141308dc1: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x141308dc8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6134;

    // 0x141308ddd: mov rax, qword ptr [rbp - 0xe0]
    rax = v4711;

    // 0x141308de4: imul rdx, rax
    rdx = t244;

    // 0x141308df6: sub rax, rdi
    rax = t245;

    // 0x141308e03: add rax, rsi
    rax = t246;

    // 0x141308e06: mov rcx, rax
    rcx = v6939;

    // 0x141308e09: imul rcx, qword ptr [rbp - 0x118]
    rcx = v6947;

    // 0x141308e11: sub rdx, rcx
    rdx = t247;

    // 0x141308e14: sub rdx, rdi
    rdx = t248;

    // 0x141308e17: add rdx, rsi
    rdx = t249;

    // 0x141308e1a: or r14, qword ptr [rbp - 0x10]
    r14 = v5751;

    // 0x141308e22: sub rax, rcx
    rax = t250;

    // 0x141308e25: add rcx, rdi
    rcx = t251;

    // 0x141308e28: sub rax, r14
    rax = v6988;

    // 0x141308e2b: add rcx, r14
    rcx = v6996;

    // 0x141308e38: add rdx, rcx
    rdx = t252;

    // 0x141308e43: add rdx, rax
    rdx = v7022;

    // 0x141308e46: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2673;

    // 0x141308e5f: add rax, rbx
    rax = v6553;

    // 0x141308e70: sub r10, r8
    r10 = v6603;

    // 0x141308e73: add rcx, r10
    rcx = v7075;

    // 0x141308e76: sub r10, rbx
    r10 = v7075;

    // 0x141308e79: or r15, qword ptr [rbp - 0x78]
    r15 = v3184;

    // 0x141308e7d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5619;

    // 0x141308e81: sub rdx, rbx
    rdx = v7106;

    // 0x141308e84: imul rdx, r15
    rdx = v7108;

    // 0x141308e88: add rdx, rbx
    rdx = v7116;

    // 0x141308e8f: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5632;

    // 0x141308e99: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5658;

    // 0x141308eab: add rbx, rsi
    rbx = v7139;

    // 0x141308eca: add rsi, r10
    rsi = v7190;

    // 0x141308ecd: add rdi, r10
    rdi = v7196;

    // 0x141308ed0: add r8, rax
    r8 = v7061;

    // 0x141308ed8: sub rsi, rcx
    rsi = v7200;

    // 0x141308edb: sub rdi, rcx
    rdi = v7208;

    // 0x141308ede: add r8, rcx
    r8 = v7224;

    // 0x141308ee1: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5037;

    // 0x141308eec: sub rdi, rsi
    rdi = v7236;

    // 0x141308eef: add r8, rsi
    r8 = v7254;

    // 0x141308ef2: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5019;

    // 0x141308efd: add r8, rdi
    r8 = v7276;

    // 0x141308f00: mov r13, r14
    r13 = v7042;

    // 0x141308f0a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6633;

    // 0x141308f11: imul rcx, r15
    rcx = v7301;

    // 0x141308f23: add rcx, rax
    rcx = v7303;

    // 0x141308f37: mov r8, qword ptr [rbp - 0x150]
    r8 = v3273;

    // 0x141308f42: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5580;

    // 0x141308f49: sub rcx, rsi
    rcx = t253;

    // 0x141308f56: add rdx, rcx
    rdx = t254;

    // 0x141308f6b: sub rcx, rsi
    rcx = t255;

    // 0x141308f6e: add rsi, rdx
    rsi = v7344;

    // 0x141308f71: sub rcx, rdx
    rcx = v7374;

    // 0x141308f7e: add rdx, rcx
    rdx = t256;

    // 0x141308f85: add rdx, rsi
    rdx = v7382;

    // 0x141308f8f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5751;

    // 0x141308f93: mov r14, qword ptr [rbp - 0x138]
    r14 = v5593;

    // 0x141308fc8: add rcx, rsi
    rcx = v7447;

    // 0x141308fe1: add rdx, r14
    rdx = v7433;

    // 0x141308fe4: add rdx, rcx
    rdx = v7465;

    // 0x141308fe7: add rcx, r14
    rcx = v7433;

    // 0x141308fea: add rdi, rsi
    rdi = v7471;

    // 0x141308fed: sub rdi, rcx
    rdi = v7502;

    // 0x141308ffd: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5052;

    // 0x141309008: add rcx, rdx
    rcx = v7486;

    // 0x141309012: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6654;

    // 0x141309019: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6205;

    // 0x141309020: sub rdx, rcx
    rdx = v7555;

    // 0x141309023: add rcx, r9
    rcx = v6689;

    // 0x141309026: sub rdx, r9
    rdx = v7557;

    // 0x141309029: add r9, qword ptr [rbp - 0x38]
    r9 = v6451;

    // 0x14130902d: mov rsi, qword ptr [rbp - 8]
    rsi = v5837;

    // 0x141309035: add rcx, rdx
    rcx = v7591;

    // 0x141309038: add r9, rdx
    r9 = v7591;

    // 0x141309042: add r9, rcx
    r9 = v7595;

    // 0x14130904c: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5377;

    // 0x14130905a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7120;

    // 0x141309065: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3302;

    // 0x14130906c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5645;

    // 0x141309073: sub rcx, rdx
    rcx = t257;

    // 0x14130907b: add rcx, rdx
    rcx = v7670;

    // 0x14130907e: mov rdx, rcx
    rdx = v7684;

    // 0x14130908f: add rcx, qword ptr [rbp - 0x100]
    rcx = v7696;

    // 0x141309096: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6305;

    // 0x14130909a: mov r15, qword ptr [rbp - 0xf0]
    r15 = v6699;

    // 0x1413090a1: add rdx, r15
    rdx = t258;

    // 0x1413090a4: add r15, qword ptr [rbp - 0x80]
    r15 = t259;

    // 0x1413090a8: mov r9, qword ptr [rbp - 0x60]
    r9 = v6280;

    // 0x1413090ac: sub rcx, r9
    rcx = t260;

    // 0x1413090af: sub r15, r9
    r15 = t261;

    // 0x1413090b2: add r9, rax
    r9 = v7728;

    // 0x1413090b5: add r9, qword ptr [rbp - 0x40]
    r9 = v7746;

    // 0x1413090b9: sub rdx, r11
    rdx = v7712;

    // 0x1413090bc: sub rcx, r11
    rcx = v7730;

    // 0x1413090bf: sub r15, r11
    r15 = v7738;

    // 0x1413090c2: add r9, r11
    r9 = v7754;

    // 0x1413090c9: sub rcx, rdx
    rcx = v7770;

    // 0x1413090cc: sub r15, rdx
    r15 = v7778;

    // 0x1413090cf: add r9, rdx
    r9 = v7786;

    // 0x1413090d6: sub r15, rcx
    r15 = v7806;

    // 0x1413090d9: add r9, rcx
    r9 = v7814;

    // 0x1413090dc: mov rdx, r10
    rdx = v7274;

    // 0x1413090e3: add r9, r15
    r9 = v7834;

    // 0x1413090ed: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6022;

    // 0x1413090f4: sub rcx, qword ptr [rbp - 0x48]
    rcx = t262;

    // 0x1413090f8: sub rcx, qword ptr [rbp - 0x50]
    rcx = v7869;

    // 0x1413090fc: mov r10, qword ptr [rbp - 0x110]
    r10 = v6763;

    // 0x141309103: mov rax, qword ptr [rbp - 0x108]
    rax = v6792;

    // 0x14130910a: add r10, rax
    r10 = v7885;

    // 0x14130910d: sub rcx, rax
    rcx = v7877;

    // 0x141309121: sub rcx, rax
    rcx = v7897;

    // 0x141309124: mov rdi, rcx
    rdi = v7919;

    // 0x141309131: add rcx, rdi
    rcx = t263;

    // 0x14130913b: add r10, rax
    r10 = v7939;

    // 0x14130914f: mov rdi, rdx
    rdi = v7842;

    // 0x141309152: add rax, rcx
    rax = v7957;

    // 0x141309166: imul rax, qword ptr [rbp - 0x78]
    rax = v7990;

    // 0x14130916b: mov r10, qword ptr [rbp - 0x98]
    r10 = v6825;

    // 0x141309172: sub r12, r10
    r12 = v6807;

    // 0x141309186: sub r12, rcx
    r12 = v7998;

    // 0x14130919a: sub r12, rdx
    r12 = v8020;

    // 0x1413091b1: add rax, qword ptr [rbp - 0x88]
    rax = v8064;

    // 0x1413091b8: add rax, qword ptr [rbp - 0x58]
    rax = v8072;

    // 0x1413091bc: add rax, r10
    rax = v8080;

    // 0x1413091bf: add rax, rcx
    rax = v8088;

    // 0x1413091c2: add rax, rdx
    rax = v8096;

    // 0x1413091c5: add rax, rsi
    rax = v8104;

    // 0x1413091d9: mov r12, r13
    r12 = v7288;

    // 0x1413091e3: pop rbp
    rbp = v2057;

    // 0x140a3356d: mov rbp, rsp
    rbp = v8153;

    // 0x140a33577: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140a3357f: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7971;

    // 0x140a3359b: mov r11, r13
    r11 = v8188;

    // 0x140a335a1: mov rdx, r11
    rdx = v8192;

    // 0x140a335f9: mov r9, qword ptr [r12]
    r9 = v6888;

    // 0x140a33622: or r9, rcx
    r9 = v8335;

    // 0x140a33625: imul r8, r9
    r8 = v8212;

    // 0x140a3362f: mov rax, qword ptr [r12 + 8]
    rax = v6878;

    // 0x140a3363b: mov rax, qword ptr [r12 + 0x30]
    rax = v7034;

    // 0x140a3364d: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x140a33652: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x140a33661: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140a33670: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x140a3367c: mov rax, qword ptr [r12 + 0xf0]
    rax = v7280;

    // 0x140a33688: mov rax, qword ptr [r12 + 0xf8]
    rax = v7317;

    // 0x140a33697: mov r10, qword ptr [r12 + 0x100]
    r10 = v7412;

    // 0x140a336a6: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x140a336b2: mov r8, qword ptr [r12 + 0x150]
    r8 = v7642;

    // 0x140a336be: mov r8, qword ptr [r12 + 0x158]
    r8 = v7655;

    // 0x140a336ca: mov rdx, qword ptr [r12 + 0x170]
    rdx = v7848;

    // 0x140a336f1: mov r8, r11
    r8 = v8192;

    // 0x140a33704: imul r10, r9
    r10 = v8580;

    // 0x140a33730: mov r8, r11
    r8 = v8192;

    // 0x140a33743: imul r10, r9
    r10 = v8653;

    // 0x140a33768: mov r8, r11
    r8 = v8192;

    // 0x140a3377b: imul r10, r9
    r10 = v8715;

    // 0x140a337a0: mov r8, r11
    r8 = v8192;

    // 0x140a337b3: imul r10, r9
    r10 = v8777;

    // 0x140a337d8: mov r8, r11
    r8 = v8192;

    // 0x140a337eb: imul r10, r9
    r10 = v8839;

    // 0x140a33802: mov r8, r11
    r8 = v8192;

    // 0x140a33815: imul r10, r9
    r10 = v8888;

    // 0x140a33830: mov r8, r11
    r8 = v8192;

    // 0x140a33843: imul r10, r9
    r10 = v8948;

    // 0x140a33861: mov r10, r11
    r10 = v8192;

    // 0x140a33895: mov r10, rbx
    r10 = v8177;

    // 0x140a338bc: mov r15, qword ptr [rbp - 0x110]
    r15 = v8429;

    // 0x140a338d6: imul rcx, r9
    rcx = v9008;

    // 0x140a338e1: imul rax, r9
    rax = v9106;

    // 0x140a33923: mov r13, r10
    r13 = v9047;

    // 0x140a33929: mov r8, r14
    r8 = v8414;

    // 0x140a3392c: sub r8, rsi
    r8 = t264;

    // 0x140a3392f: sub r8, rax
    r8 = t265;

    // 0x140a3393c: add r10, r8
    r10 = t266;

    // 0x140a33943: add r10, rax
    r10 = v9154;

    // 0x140a33963: mov rdx, qword ptr [rbp - 8]
    rdx = v8297;

    // 0x140a3397b: sub rax, r8
    rax = v9294;

    // 0x140a3398e: add r10, r8
    r10 = v9320;

    // 0x140a33991: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8267;

    // 0x140a33999: add r10, r9
    r10 = v9328;

    // 0x140a339c3: mov r9, r14
    r9 = v9374;

    // 0x140a339e7: mov r10, r15
    r10 = v9086;

    // 0x140a339f0: sub r9, r8
    r9 = v9421;

    // 0x140a33a14: sub r9, r8
    r9 = v9456;

    // 0x140a33a17: sub r9, r15
    r9 = v9468;

    // 0x140a33a27: add r8, rax
    r8 = v9363;

    // 0x140a33a2a: add r8, r15
    r8 = v9494;

    // 0x140a33a3e: add rax, r10
    rax = v9520;

    // 0x140a33a52: mov rax, r11
    rax = v8192;

    // 0x140a33a6c: add rcx, r8
    rcx = v9576;

    // 0x140a33a83: mov rax, r11
    rax = v8192;

    // 0x140a33a9d: add rcx, r8
    rcx = v9636;

    // 0x140a33ab4: mov rax, r11
    rax = v8192;

    // 0x140a33ace: add rcx, r8
    rcx = v9696;

    // 0x140a33ae2: mov rax, r11
    rax = v8192;

    // 0x140a33afc: add rcx, r8
    rcx = v9756;

    // 0x140a33b10: mov rax, r11
    rax = v8192;

    // 0x140a33b2a: add rcx, r8
    rcx = v9816;

    // 0x140a33b41: mov rax, r11
    rax = v8192;

    // 0x140a33b5b: add rcx, r8
    rcx = v9876;

    // 0x140a33b72: mov rax, r11
    rax = v8192;

    // 0x140a33b89: mov rcx, rsi
    rcx = v8175;

    // 0x140a33b96: add r9, r8
    r9 = v9949;

    // 0x140a33bad: mov rdx, r13
    rdx = v9208;

    // 0x140a33bc7: add rsi, rax
    rsi = v10009;

    // 0x140a33bdb: mov rax, qword ptr [rbp - 0x50]
    rax = v8401;

    // 0x140a33bdf: mov r10, rax
    r10 = v10038;

    // 0x140a33be9: mov rcx, r10
    rcx = v10049;

    // 0x140a33bf0: mov r8, r10
    r8 = v10049;

    // 0x140a33c0b: mov r12, rax
    r12 = v10038;

    // 0x140a33c0e: mov rsi, rax
    rsi = v10038;

    // 0x140a33c18: mov rcx, r12
    rcx = v10102;

    // 0x140a33c1f: mov rax, r12
    rax = v10102;

    // 0x140a33c51: mov r10, rsi
    r10 = v10093;

    // 0x140a33c5b: mov rcx, r10
    rcx = v10181;

    // 0x140a33c62: mov r15, r10
    r15 = v10181;

    // 0x140a33c8d: mov r15, rsi
    r15 = v10093;

    // 0x140a33c97: mov rcx, r15
    rcx = v10248;

    // 0x140a33c9e: mov r12, r15
    r12 = v10248;

    // 0x140a33cd3: mov r15, rsi
    r15 = v10093;

    // 0x140a33cdd: mov rcx, r15
    rcx = v10331;

    // 0x140a33ce4: mov r12, r15
    r12 = v10331;

    // 0x140a33cf8: mov r13, qword ptr [rbp - 0x60]
    r13 = v8520;

    // 0x140a33d26: mov rsi, rax
    rsi = v10414;

    // 0x140a33d33: mov r8, r14
    r8 = v9374;

    // 0x140a33d36: xor r8, rax
    r8 = v10420;

    // 0x140a33d3d: mov rcx, r8
    rcx = v10431;

    // 0x140a33d44: mov rdi, r8
    rdi = v10431;

    // 0x140a33d5b: mov r10, r14
    r10 = v9374;

    // 0x140a33d5e: xor r10, r9
    r10 = v10467;

    // 0x140a33d65: mov rcx, r10
    rcx = v10478;

    // 0x140a33d6c: mov r8, r10
    r8 = v10478;

    // 0x140a33d8e: mov r9, r14
    r9 = v9374;

    // 0x140a33d91: xor r9, rax
    r9 = v10529;

    // 0x140a33d98: mov rcx, r9
    rcx = v10540;

    // 0x140a33d9f: mov r10, r9
    r10 = v10540;

    // 0x140a33dcd: mov r11, rdx
    r11 = v9985;

    // 0x140a33de4: sub rax, rsi
    rax = v10627;

    // 0x140a33e09: mov r10, r14
    r10 = v9374;

    // 0x140a33e0c: xor r10, r9
    r10 = v10669;

    // 0x140a33e13: mov rcx, r10
    rcx = v10680;

    // 0x140a33e1a: mov r15, r10
    r15 = v10680;

    // 0x140a33e2e: mov r12, qword ptr [rbp - 0x68]
    r12 = v8494;

    // 0x140a33e32: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8908;

    // 0x140a33e64: mov rdx, r8
    rdx = v10767;

    // 0x140a33e75: xor r14, r8
    r14 = v10787;

    // 0x140a33e7c: mov rcx, r14
    rcx = v10796;

    // 0x140a33e83: mov r9, r14
    r9 = v10796;

    // 0x140a33e9e: add rax, rsi
    rax = v10418;

    // 0x140a33ea1: mov rcx, r9
    rcx = v10836;

    // 0x140a33ea4: sub rcx, rax
    rcx = v10862;

    // 0x140a33ec2: mov r12, qword ptr [rbp - 0x38]
    r12 = v8388;

    // 0x140a33ec6: mov r8, r12
    r8 = v10888;

    // 0x140a33ec9: xor r8, rdi
    r8 = t267;

    // 0x140a33ecc: imul r8, rdi
    r8 = t268;

    // 0x140a33ed0: mov rcx, r8
    rcx = v10899;

    // 0x140a33ed3: shr rcx, 0x3c
    rcx = t269;

    // 0x140a33ed7: mov r9, r8
    r9 = v10899;

    // 0x140a33eda: shr r9, 0x20
    r9 = t270;

    // 0x140a33ede: shr r9, cl
    r9 = t271;

    // 0x140a33ee1: add rsi, rax
    rsi = v10854;

    // 0x140a33ee4: xor r9, r8
    r9 = t272;

    // 0x140a33ee7: imul r9, rdi
    r9 = t273;

    // 0x140a33ef5: mov rdi, r12
    rdi = v10888;

    // 0x140a33ef8: xor rdi, rax
    rdi = t274;

    // 0x140a33efb: imul rdi, rax
    rdi = t275;

    // 0x140a33eff: mov rcx, rdi
    rcx = v10958;

    // 0x140a33f02: shr rcx, 0x3c
    rcx = t276;

    // 0x140a33f06: mov r8, rdi
    r8 = v10958;

    // 0x140a33f09: shr r8, 0x20
    r8 = t277;

    // 0x140a33f0d: shr r8, cl
    r8 = t278;

    // 0x140a33f10: xor r8, rdi
    r8 = t279;

    // 0x140a33f13: imul r8, rax
    r8 = t280;

    // 0x140a33f17: xor r8, r9
    r8 = t281;

    // 0x140a33f24: xor rax, r8
    rax = t282;

    // 0x140a33f31: mov r10, r12
    r10 = v10888;

    // 0x140a33f34: xor r10, r8
    r10 = t283;

    // 0x140a33f37: imul r10, r8
    r10 = t284;

    // 0x140a33f3b: mov rcx, r10
    rcx = v11025;

    // 0x140a33f3e: shr rcx, 0x3c
    rcx = t285;

    // 0x140a33f42: mov rdi, r10
    rdi = v11025;

    // 0x140a33f45: shr rdi, 0x20
    rdi = t286;

    // 0x140a33f49: shr rdi, cl
    rdi = t287;

    // 0x140a33f4c: xor rdi, r10
    rdi = t288;

    // 0x140a33f4f: imul rdi, r8
    rdi = t289;

    // 0x140a33f53: xor rdi, r9
    rdi = t290;

    // 0x140a33f60: mov r10, r12
    r10 = v10888;

    // 0x140a33f63: mov r14, r12
    r14 = v10888;

    // 0x140a33f66: xor r10, r8
    r10 = t291;

    // 0x140a33f69: imul r10, r8
    r10 = t292;

    // 0x140a33f6d: mov rcx, r10
    rcx = v11085;

    // 0x140a33f70: shr rcx, 0x3c
    rcx = t293;

    // 0x140a33f74: mov rbx, r10
    rbx = v11085;

    // 0x140a33f77: shr rbx, 0x20
    rbx = t294;

    // 0x140a33f7b: shr rbx, cl
    rbx = t295;

    // 0x140a33f88: xor rcx, rdi
    rcx = t296;

    // 0x140a33f8b: or rcx, rax
    rcx = t297;

    // 0x140a33f8e: xor rbx, r10
    rbx = t298;

    // 0x140a33f91: imul rbx, r8
    rbx = t299;

    // 0x140a33f95: xor rbx, r9
    rbx = t300;

    // 0x140a33fa2: xor rax, rbx
    rax = t301;

    // 0x140a33fa5: mov r10, qword ptr [rbp - 8]
    r10 = v8297;

    // 0x140a33fac: mov rdx, r11
    rdx = v10605;

    // 0x140a33fc2: mov r12, rsi
    r12 = v10928;

    // 0x140a33fc5: sub r11, rsi
    r11 = v11181;

    // 0x140a33fd8: or rax, rcx
    rax = t302;

    // 0x140a33fdb: sete sil
    rsi = t303;

    // 0x140a33fdf: mov rbx, rsi
    rbx = v11224;

    // 0x140a33fec: mov r8, r14
    r8 = v11076;

    // 0x140a33fef: xor r8, rax
    r8 = t304;

    // 0x140a33ff2: imul r8, rax
    r8 = t305;

    // 0x140a33ff6: mov rcx, r8
    rcx = v11239;

    // 0x140a33ff9: shr rcx, 0x3c
    rcx = t306;

    // 0x140a33ffd: mov rsi, r8
    rsi = v11239;

    // 0x140a34000: shr rsi, 0x20
    rsi = t307;

    // 0x140a34004: shr rsi, cl
    rsi = t308;

    // 0x140a3400a: mov r14, rbx
    r14 = v11268;

    // 0x140a34014: xor rsi, r8
    rsi = t309;

    // 0x140a34017: imul rsi, rax
    rsi = t310;

    // 0x140a3401b: xor rsi, r9
    rsi = t311;

    // 0x140a34025: mov rax, rsi
    rax = v11299;

    // 0x140a34028: sub rax, r12
    rax = v11317;

    // 0x140a3402b: sub rax, r11
    rax = v11319;

    // 0x140a34038: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8455;

    // 0x140a3403c: mov r9, rsi
    r9 = v11337;

    // 0x140a3403f: xor r9, r8
    r9 = v11335;

    // 0x140a34046: mov rcx, r9
    rcx = v11348;

    // 0x140a3404d: mov r10, r9
    r10 = v11348;

    // 0x140a34061: add rdi, rax
    rdi = t312;

    // 0x140a34075: mov r8, rsi
    r8 = v11337;

    // 0x140a34078: xor r8, rax
    r8 = v11398;

    // 0x140a3407f: mov rcx, r8
    rcx = v11409;

    // 0x140a34086: mov r9, r8
    r9 = v11409;

    // 0x140a340b1: mov r10, rsi
    r10 = v11337;

    // 0x140a340b4: xor r10, rax
    r10 = v11465;

    // 0x140a340bb: mov rcx, r10
    rcx = v11476;

    // 0x140a340c2: mov rbx, r10
    rbx = v11476;

    // 0x140a340e7: mov r13, qword ptr [rbp - 0x10]
    r13 = v8267;

    // 0x140a340f5: add rax, r12
    rax = v11183;

    // 0x140a34102: sub rbx, rax
    rbx = v11557;

    // 0x140a34125: mov r14, rsi
    r14 = v11337;

    // 0x140a34128: xor r14, r10
    r14 = v11593;

    // 0x140a3412f: mov rcx, r14
    rcx = v11604;

    // 0x140a34136: mov r15, r14
    r15 = v11604;

    // 0x140a3415f: mov r15, rdx
    r15 = v11675;

    // 0x140a3416c: xor rsi, rdx
    rsi = v11679;

    // 0x140a34173: mov rcx, rsi
    rcx = v11688;

    // 0x140a3417a: mov r14, rsi
    r14 = v11688;

    // 0x140a341a3: mov rcx, r14
    rcx = v11748;

    // 0x140a341a6: sub rcx, r12
    rcx = v11766;

    // 0x140a341a9: sub rcx, r11
    rcx = v11768;

    // 0x140a341ac: sub rcx, rdi
    rcx = v11776;

    // 0x140a341af: sub rcx, rbx
    rcx = v11784;

    // 0x140a341bf: add rax, qword ptr [rbp - 0x120]
    rax = v8310;

    // 0x140a341c6: add rax, rbx
    rax = v11810;

    // 0x140a341da: add rcx, rdx
    rcx = v11828;

    // 0x140a341f5: imul rax, qword ptr [rbp - 0x28]
    rax = t313;

    // 0x140a341fa: mov rcx, rax
    rcx = v11879;

    // 0x140a341fd: mov r10, qword ptr [rbp - 0x38]
    r10 = v8388;

    // 0x140a34201: or rcx, r10
    rcx = t314;

    // 0x140a34204: lea r8, [rax + r10]
    r8 = t315;

    // 0x140a34208: mov rsi, r8
    rsi = v11894;

    // 0x140a3420b: sub r8, rcx
    r8 = t316;

    // 0x140a3420e: mov rdx, r8
    rdx = v11898;

    // 0x140a34211: lea edi, [rax + 1]
    rdi = t317;

    // 0x140a3421b: lea rcx, [rdi + r8]
    rcx = t318;

    // 0x140a3421f: and r8d, edi
    r8 = t319;

    // 0x140a34222: mov rdi, rcx
    rdi = v11922;

    // 0x140a34225: sub rcx, r8
    rcx = t320;

    // 0x140a34232: mov r15, qword ptr [rbp - 0x100]
    r15 = v8375;

    // 0x140a34239: imul r13, r15
    r13 = t321;

    // 0x140a34247: mov r11, r15
    r11 = v11944;

    // 0x140a3424a: imul r11, r12
    r11 = t322;

    // 0x140a34258: mov r9, r10
    r9 = v11885;

    // 0x140a3425b: and r9, r8
    r9 = t323;

    // 0x140a3425e: and rsi, r8
    rsi = t324;

    // 0x140a34261: and rdx, r8
    rdx = t325;

    // 0x140a34264: and rdi, r8
    rdi = t326;

    // 0x140a34267: shr r10, 0x24
    r10 = t327;

    // 0x140a3426b: shr rax, 0x24
    rax = t328;

    // 0x140a3426f: mov ebx, eax
    rbx = t329;

    // 0x140a34271: or ebx, r10d
    rbx = t330;

    // 0x140a3427a: seta r14b
    r14 = t331;

    // 0x140a34284: seta r9b
    r9 = t332;

    // 0x140a34288: and rcx, r8
    rcx = t333;

    // 0x140a3428e: adc r9d, ebx
    r9 = t334;

    // 0x140a34291: add eax, r10d
    rax = t335;

    // 0x140a34297: adc eax, r14d
    rax = t336;

    // 0x140a3429a: sub eax, r9d
    rax = t337;

    // 0x140a3429d: shl rax, 0x24
    rax = t338;

    // 0x140a342a1: add rcx, r11
    rcx = t339;

    // 0x140a342a4: add rcx, rax
    rcx = t340;

    // 0x140a342ac: add r13, rcx
    r13 = v11946;

    // 0x140a342b2: imul r12, r15
    r12 = t341;

    // 0x140a342b6: sub r12, rcx
    r12 = v12150;

    // 0x140a342bd: sub r11, rcx
    r11 = v11954;

    // 0x140a342d1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8533;

    // 0x140a342d5: mov ecx, edi
    rcx = t342;

    // 0x140a342d7: and ecx, edx
    rcx = t343;

    // 0x140a342de: mov eax, edi
    rax = t344;

    // 0x140a342e0: and eax, esi
    rax = t345;

    // 0x140a342e2: add eax, eax
    rax = t346;

    // 0x140a342e4: add esi, edi
    rsi = t347;

    // 0x140a342e6: and esi, edx
    rsi = t348;

    // 0x140a342e8: neg eax
    rax = t349;

    // 0x140a342ea: lea ebx, [rdi + rax]
    rbx = t350;

    // 0x140a342ed: add ebx, 0x4cc6c
    rbx = t351;

    // 0x140a342f3: and ebx, edx
    rbx = t352;

    // 0x140a342f5: mov rax, rdi
    rax = v12198;

    // 0x140a342f8: shr rax, 0x15
    rax = t353;

    // 0x140a342fc: mov r15d, eax
    r15 = t354;

    // 0x140a342ff: and r15d, edx
    r15 = t355;

    // 0x140a34302: mov rdx, rdi
    rdx = v12198;

    // 0x140a34305: mov r14, rdi
    r14 = v12198;

    // 0x140a34308: shr rdx, 0x14
    rdx = t356;

    // 0x140a3430c: and edx, 0x902ea
    rdx = t357;

    // 0x140a34317: seta r10b
    r10 = t358;

    // 0x140a34325: mov r9, qword ptr [rbp - 0x70]
    r9 = v8507;

    // 0x140a34329: mov r8, qword ptr [rbp - 0xb0]
    r8 = v8968;

    // 0x140a34336: adc eax, 0x48175
    rax = t359;

    // 0x140a3433b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v9026;

    // 0x140a34342: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9058;

    // 0x140a34349: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9114;

    // 0x140a34354: mov ecx, eax
    rcx = t359;

    // 0x140a34356: sub ecx, edx
    rcx = t360;

    // 0x140a34358: sub ecx, r10d
    rcx = t361;

    // 0x140a3435b: mov esi, ecx
    rsi = t361;

    // 0x140a3435d: shl rcx, 0x15
    rcx = t362;

    // 0x140a34361: or rbx, rcx
    rbx = t363;

    // 0x140a34369: and esi, edi
    rsi = t364;

    // 0x140a3436b: mov r9, r14
    r9 = v12301;

    // 0x140a3436e: mov rcx, r14
    rcx = v12301;

    // 0x140a34371: shr rcx, 0x2a
    rcx = t365;

    // 0x140a34375: mov r12d, ecx
    r12 = t366;

    // 0x140a34378: and r12d, edi
    r12 = t367;

    // 0x140a3437b: shr r9, 0x29
    r9 = t368;

    // 0x140a3437f: and r9d, 0x3ef8
    r9 = t369;

    // 0x140a34386: and eax, edi
    rax = t370;

    // 0x140a3438d: seta r14b
    r14 = t371;

    // 0x140a34391: or edx, r10d
    rdx = t372;

    // 0x140a34394: neg edx
    rdx = t373;

    // 0x140a3439e: sete dil
    rdi = t374;

    // 0x140a343a2: mov esi, edi
    rsi = t375;

    // 0x140a343a4: and esi, r10d
    rsi = t376;

    // 0x140a343a7: or esi, r14d
    rsi = t377;

    // 0x140a343ad: adc ecx, 0x101f7c
    rcx = t378;

    // 0x140a343bd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9133;

    // 0x140a343cf: and rdx, rbx
    rdx = t379;

    // 0x140a343d2: mov r8d, ecx
    r8 = t378;

    // 0x140a343d5: sub r8d, r9d
    r8 = t380;

    // 0x140a343d8: sub r8d, esi
    r8 = t381;

    // 0x140a343db: mov ebx, r8d
    rbx = t381;

    // 0x140a343de: shl r8, 0x2a
    r8 = t382;

    // 0x140a343e2: or rdx, r8
    rdx = t383;

    // 0x140a343e5: mov rax, qword ptr [rbp - 0x28]
    rax = v8533;

    // 0x140a343e9: mov r8, rax
    r8 = v12623;

    // 0x140a343ec: shr r8, 0x3e
    r8 = t384;

    // 0x140a343f0: shr rax, 0x3f
    rax = t385;

    // 0x140a343f4: xor eax, r8d
    rax = t386;

    // 0x140a343fd: and ebx, r8d
    rbx = t387;

    // 0x140a34400: and ecx, r8d
    rcx = t388;

    // 0x140a34406: seta r8b
    r8 = t389;

    // 0x140a3440a: xor r8b, al
    r8 = t390;

    // 0x140a3440f: seta cl
    rcx = t391;

    // 0x140a3441c: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v9342;

    // 0x140a34423: mov r15, qword ptr [rbp - 0x30]
    r15 = v9524;

    // 0x140a3442b: and dil, r10b
    rdi = t392;

    // 0x140a3442e: or r14b, dil
    r14 = t393;

    // 0x140a34431: or esi, r9d
    rsi = t394;

    // 0x140a3443e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9584;

    // 0x140a3445a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9644;

    // 0x140a34476: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9704;

    // 0x140a3448f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9764;

    // 0x140a344a5: mov rsi, qword ptr [rbp - 0x150]
    rsi = v9824;

    // 0x140a344ba: mov rsi, qword ptr [rbp - 0x148]
    rsi = v9884;

    // 0x140a344d6: mov rsi, qword ptr [rbp - 0x140]
    rsi = v9957;

    // 0x140a344e5: sete al
    rax = t395;

    // 0x140a344e8: and al, r14b
    rax = t396;

    // 0x140a344eb: or al, cl
    rax = t397;

    // 0x140a344ed: xor al, r8b
    rax = t398;

    // 0x140a344f0: movzx eax, al
    rax = t399;

    // 0x140a344f3: shl rax, 0x3f
    rax = t400;

    // 0x140a344f7: btr rdx, 0x3f
    rdx = t401;

    // 0x140a344fc: add rdx, r11
    rdx = t402;

    // 0x140a344ff: add rdx, rax
    rdx = t403;

    // 0x140a34502: mov r8, qword ptr [rbp - 0x128]
    r8 = v12181;

    // 0x140a34509: sub rdx, r8
    rdx = v12886;

    // 0x140a3450c: mov r10, qword ptr [rbp - 0xf0]
    r10 = v11193;

    // 0x140a3451b: add r13, rax
    r13 = v12135;

    // 0x140a3451e: mov rdi, qword ptr [rbp - 8]
    rdi = v12154;

    // 0x140a34522: sub rdi, rax
    rdi = v12920;

    // 0x140a34525: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v10605;

    // 0x140a34534: mov rax, qword ptr [rbp - 0x20]
    rax = v8455;

    // 0x140a34542: add r11, rax
    r11 = v12173;

    // 0x140a34545: sub r11, r8
    r11 = v12969;

    // 0x140a34548: sub r11, rdx
    r11 = v12977;

    // 0x140a3454b: mov rcx, rdi
    rcx = v12922;

    // 0x140a3454e: mov rax, rdi
    rax = v12922;

    // 0x140a34551: mov r14, qword ptr [rbp - 0xc8]
    r14 = v11268;

    // 0x140a3455c: add r13, rax
    r13 = v12912;

    // 0x140a3455f: sub r11, rax
    r11 = v12985;

    // 0x140a34562: sub rcx, rax
    rcx = v12993;

    // 0x140a34565: mov rax, rcx
    rax = v13019;

    // 0x140a34568: mov r15, qword ptr [rbp - 0xd0]
    r15 = v11567;

    // 0x140a34573: add r13, r11
    r13 = v13003;

    // 0x140a34576: sub rax, r11
    rax = v13027;

    // 0x140a34579: mov r11, qword ptr [rbp - 0xc0]
    r11 = v11719;

    // 0x140a34584: add rax, r13
    rax = v13035;

    // 0x140a34598: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8388;

    // 0x140a3459c: mov rcx, rdi
    rcx = v13085;

    // 0x140a3459f: mov rbx, qword ptr [rbp - 0x158]
    rbx = v8175;

    // 0x140a345a6: sub rcx, rbx
    rcx = t404;

    // 0x140a345a9: sub rcx, rax
    rcx = t405;

    // 0x140a345b6: add rdx, rcx
    rdx = t406;

    // 0x140a345bb: mov r13, rsi
    r13 = v12930;

    // 0x140a345ca: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8237;

    // 0x140a345d1: or rcx, rsi
    rcx = v13143;

    // 0x140a345d4: or rcx, r11
    rcx = v13145;

    // 0x140a345d7: imul rcx, rdx
    rcx = v13109;

    // 0x140a345eb: add rdx, rcx
    rdx = t407;

    // 0x140a345f5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8401;

    // 0x140a345f9: sub rcx, r9
    rcx = v13200;

    // 0x140a345fc: mov r12, qword ptr [rbp - 0x18]
    r12 = v10767;

    // 0x140a34600: mov r8, r12
    r8 = v13210;

    // 0x140a34603: or r8, qword ptr [rbp - 0x58]
    r8 = v10609;

    // 0x140a34607: mov rax, rcx
    rax = v13202;

    // 0x140a3460a: mov rsi, rcx
    rsi = v13202;

    // 0x140a34611: sub rdi, r9
    rdi = v13085;

    // 0x140a34618: sub rdi, rax
    rdi = v13229;

    // 0x140a3461b: sub rsi, rax
    rsi = v13223;

    // 0x140a34622: add rcx, rdi
    rcx = v13255;

    // 0x140a34625: mov rax, rsi
    rax = v13247;

    // 0x140a34628: sub rax, rdi
    rax = v13267;

    // 0x140a3462b: or r11, r15
    r11 = v13029;

    // 0x140a34635: or r11, r14
    r11 = v12997;

    // 0x140a3463c: mov rsi, r11
    rsi = v13295;

    // 0x140a3463f: add rax, rcx
    rax = v13259;

    // 0x140a34656: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8414;

    // 0x140a3465d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v12828;

    // 0x140a34661: sub rdx, rdi
    rdx = v13344;

    // 0x140a34664: mov rcx, rdx
    rcx = v13348;

    // 0x140a34667: mov r11, r8
    r11 = v13214;

    // 0x140a3466e: sub rax, rdi
    rax = v13336;

    // 0x140a34671: sub rax, rcx
    rax = v13364;

    // 0x140a34685: sub rdx, rcx
    rdx = v13348;

    // 0x140a3468c: add rax, r8
    rax = v13400;

    // 0x140a3468f: sub rdx, r8
    rdx = v13392;

    // 0x140a3469a: add rdx, rax
    rdx = v13404;

    // 0x140a346a1: mov rdx, qword ptr [rbp - 0x118]
    rdx = v8416;

    // 0x140a346a8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12788;

    // 0x140a346ac: sub rdx, rdi
    rdx = v13454;

    // 0x140a346af: mov rax, rdx
    rax = v13458;

    // 0x140a346b6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8533;

    // 0x140a346ba: sub rcx, rdi
    rcx = v13472;

    // 0x140a346bd: add rdi, rax
    rdi = v13468;

    // 0x140a346c0: sub rcx, rax
    rcx = v13474;

    // 0x140a346c3: sub rdx, rax
    rdx = v13458;

    // 0x140a346ca: add rdi, rcx
    rdi = v13506;

    // 0x140a346cd: sub rdx, rcx
    rdx = v13498;

    // 0x140a346d4: add rdx, rdi
    rdx = v13510;

    // 0x140a346db: mov r8, qword ptr [rbp - 0x20]
    r8 = v8455;

    // 0x140a346f1: mov rcx, r15
    rcx = v13571;

    // 0x140a34700: or rax, rcx
    rax = v13581;

    // 0x140a34703: mov r14, qword ptr [rbp - 0x48]
    r14 = v8442;

    // 0x140a34707: mov rdx, qword ptr [rbp - 0x130]
    rdx = v11909;

    // 0x140a3470e: sub r14, rdx
    r14 = t408;

    // 0x140a34711: mov r9, qword ptr [rbp - 0x180]
    r9 = v9178;

    // 0x140a34718: or r9, qword ptr [rbp - 0x40]
    r9 = v13616;

    // 0x140a3471c: or r9, r10
    r9 = v13618;

    // 0x140a3471f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11268;

    // 0x140a34726: or r9, rsi
    r9 = v13625;

    // 0x140a34729: or r9, r12
    r9 = v13634;

    // 0x140a3472c: imul r9, r14
    r9 = v13608;

    // 0x140a34789: sub rax, rdx
    rax = t409;

    // 0x140a3478c: add rax, r15
    rax = v13787;

    // 0x140a3478f: lea rcx, [r9 + rdx]
    rcx = t410;

    // 0x140a34793: sub rax, r9
    rax = t411;

    // 0x140a34796: sub r14, r9
    r14 = t412;

    // 0x140a34799: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11567;

    // 0x140a347a4: add rcx, rax
    rcx = v13803;

    // 0x140a347a7: sub r14, rax
    r14 = v13813;

    // 0x140a347aa: mov r15, qword ptr [rbp - 0xc0]
    r15 = v11719;

    // 0x140a347b5: add r14, rcx
    r14 = v13827;

    // 0x140a347b8: mov rax, r11
    rax = v13358;

    // 0x140a347db: mov rax, r8
    rax = v13549;

    // 0x140a347de: add rcx, r8
    rcx = v13549;

    // 0x140a347e1: mov r8, rcx
    r8 = v13877;

    // 0x140a347e4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9026;

    // 0x140a347eb: sub rcx, rax
    rcx = v13887;

    // 0x140a347ee: add rcx, rdi
    rcx = v13889;

    // 0x140a347f1: mov r9, rdi
    r9 = v13871;

    // 0x140a347f4: sub rdi, rax
    rdi = v13871;

    // 0x140a347f7: add rdi, qword ptr [rbp - 0x90]
    rdi = v12951;

    // 0x140a34802: add r8, rcx
    r8 = v13923;

    // 0x140a34805: sub r9, rcx
    r9 = v13905;

    // 0x140a34808: sub rdi, rcx
    rdi = v13915;

    // 0x140a3480b: mov rax, r9
    rax = v13935;

    // 0x140a34812: add r8, rax
    r8 = v13953;

    // 0x140a34815: sub rdi, rax
    rdi = v13943;

    // 0x140a34818: sub r9, rax
    r9 = v13935;

    // 0x140a3481f: add r8, rdi
    r8 = v13981;

    // 0x140a34822: sub r9, rdi
    r9 = v13973;

    // 0x140a34829: add r9, r8
    r9 = v13985;

    // 0x140a3482c: mov rax, qword ptr [rbp - 0xe0]
    rax = v8468;

    // 0x140a34833: mov rdx, qword ptr [rbp - 0x98]
    rdx = v12811;

    // 0x140a3483a: sub rax, rdx
    rax = v14013;

    // 0x140a3483d: mov rdi, r10
    rdi = v12904;

    // 0x140a34840: mov r12, r10
    r12 = v12904;

    // 0x140a34843: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10609;

    // 0x140a34847: or rdi, rbx
    rdi = v14029;

    // 0x140a3484a: or rdi, rsi
    rdi = v13632;

    // 0x140a3484d: mov r8, qword ptr [rbp - 0x88]
    r8 = v13277;

    // 0x140a34854: or rdi, r8
    rdi = v14045;

    // 0x140a34857: mov r10, qword ptr [rbp - 0x18]
    r10 = v10767;

    // 0x140a3485b: or rdi, r10
    rdi = v14054;

    // 0x140a34862: add rax, rdx
    rax = v14015;

    // 0x140a3486c: mov rax, qword ptr [rbp - 0xe8]
    rax = v8335;

    // 0x140a34873: or rax, qword ptr [rbp - 0x40]
    rax = v14086;

    // 0x140a34877: or rax, rsi
    rax = v14088;

    // 0x140a3487a: mov rdx, rsi
    rdx = v13632;

    // 0x140a3487d: or rax, r8
    rax = v14095;

    // 0x140a34880: mov rcx, qword ptr [rbp - 0x198]
    rcx = v8481;

    // 0x140a34887: mov r8, qword ptr [rbp - 0x100]
    r8 = v8375;

    // 0x140a3488e: sub rcx, r8
    rcx = t413;

    // 0x140a34891: imul rax, rcx
    rax = v14115;

    // 0x140a34895: add rax, r8
    rax = t414;

    // 0x140a3489f: mov rax, qword ptr [rbp - 0x68]
    rax = v8494;

    // 0x140a348a3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12754;

    // 0x140a348aa: sub rax, rcx
    rax = v14146;

    // 0x140a348b1: add rax, rcx
    rax = v14148;

    // 0x140a348b8: mov r8, qword ptr [rbp - 0x108]
    r8 = v8414;

    // 0x140a348bf: mov rax, qword ptr [rbp - 0xa8]
    rax = v12737;

    // 0x140a348c6: sub r8, rax
    r8 = v14181;

    // 0x140a348cd: add r8, rax
    r8 = v14183;

    // 0x140a348d0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8507;

    // 0x140a348d4: sub rcx, r8
    rcx = v14205;

    // 0x140a348d7: mov rax, rcx
    rax = v14207;

    // 0x140a348de: mov r10, qword ptr [rbp - 0x48]
    r10 = v8442;

    // 0x140a348e2: sub r10, r8
    r10 = v14221;

    // 0x140a348e5: add r8, rax
    r8 = v14217;

    // 0x140a348e8: sub r10, rax
    r10 = v14223;

    // 0x140a348eb: sub rcx, rax
    rcx = v14207;

    // 0x140a348f2: add r8, r10
    r8 = v14255;

    // 0x140a348f5: sub rcx, r10
    rcx = v14247;

    // 0x140a348fd: add rcx, r8
    rcx = v14259;

    // 0x140a34904: mov rax, qword ptr [rbp - 0x60]
    rax = v8520;

    // 0x140a34908: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12771;

    // 0x140a3490f: sub rax, rcx
    rax = v14298;

    // 0x140a34916: add rax, rcx
    rax = v14300;

    // 0x140a3491d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8533;

    // 0x140a34921: mov rsi, r11
    rsi = v13358;

    // 0x140a34928: mov rax, qword ptr [rbp - 0x10]
    rax = v11859;

    // 0x140a34930: mov rdi, rsi
    rdi = v14337;

    // 0x140a34963: mov rax, rsi
    rax = v14362;

    // 0x140a34966: sub rax, rcx
    rax = t415;

    // 0x140a3496d: add r8, rax
    r8 = t416;

    // 0x140a34974: sub rsi, r8
    rsi = v14362;

    // 0x140a34977: mov rax, rsi
    rax = v14418;

    // 0x140a34982: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8416;

    // 0x140a34989: mov eax, ecx
    rax = t417;

    // 0x140a34990: and eax, edx
    rax = t418;

    // 0x140a34992: mov edi, ecx
    rdi = t419;

    // 0x140a34994: and edi, 0x37d401
    rdi = t420;

    // 0x140a3499a: add edi, edi
    rdi = t421;

    // 0x140a3499c: lea r15d, [rcx - 0x482bff]
    r15 = t422;

    // 0x140a349a3: and r15d, edx
    r15 = t423;

    // 0x140a349a6: neg edi
    rdi = t424;

    // 0x140a349a8: lea r11d, [rcx + rdi]
    r11 = t425;

    // 0x140a349ac: add r11d, 0xffb7d401
    r11 = t426;

    // 0x140a349b3: and r11d, edx
    r11 = t427;

    // 0x140a349b6: mov rdi, rcx
    rdi = v14443;

    // 0x140a349b9: shr rdi, 0x18
    rdi = t428;

    // 0x140a349bd: mov ebx, edi
    rbx = t429;

    // 0x140a349bf: and ebx, edx
    rbx = t430;

    // 0x140a349c7: mov r12, rcx
    r12 = v14443;

    // 0x140a349ca: shr r12, 0x17
    r12 = t431;

    // 0x140a349ce: and r12d, 0x1c24a1
    r12 = t432;

    // 0x140a349db: seta r13b
    r13 = t433;

    // 0x140a349e2: adc edi, 0xe1250
    rdi = t434;

    // 0x140a349e8: mov eax, edi
    rax = t434;

    // 0x140a349ea: sub eax, r12d
    rax = t435;

    // 0x140a349ed: sub eax, r13d
    rax = t436;

    // 0x140a349f0: mov edx, eax
    rdx = t436;

    // 0x140a349f2: shl rax, 0x18
    rax = t437;

    // 0x140a349f6: or r11, rax
    r11 = t438;

    // 0x140a349f9: and edx, r10d
    rdx = t439;

    // 0x140a349fc: and edi, r10d
    rdi = t440;

    // 0x140a349ff: mov r10, rcx
    r10 = v14443;

    // 0x140a34a02: mov r15, rcx
    r15 = v14443;

    // 0x140a34a05: shr r15, 0x30
    r15 = t441;

    // 0x140a34a09: shr r10, 0x2f
    r10 = t442;

    // 0x140a34a0d: and r10d, 0x1b308
    r10 = t443;

    // 0x140a34a18: seta cl
    rcx = t444;

    // 0x140a34a1d: add r12d, r13d
    r12 = t445;

    // 0x140a34a20: sete al
    rax = t446;

    // 0x140a34a23: and eax, r13d
    rax = t447;

    // 0x140a34a26: or eax, ecx
    rax = t448;

    // 0x140a34a28: or eax, r10d
    rax = t449;

    // 0x140a34a37: mov rdx, qword ptr [rbp - 0x190]
    rdx = v10017;

    // 0x140a34a42: mov r12, qword ptr [rbp - 0x188]
    r12 = v8138;

    // 0x140a34a49: mov rbx, qword ptr [rbp - 0x138]
    rbx = v11840;

    // 0x140a34a54: mov rcx, qword ptr [rbp - 8]
    rcx = v13057;

    // 0x140a34a5d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v13181;

    // 0x140a34a69: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13308;

    // 0x140a34a72: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13435;

    // 0x140a34a7b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13530;

    // 0x140a34a97: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v14067;

    // 0x140a34aa6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v14127;

    // 0x140a34ab5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v14162;

    // 0x140a34ac1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v14279;

    // 0x140a34acd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v14314;

    // 0x140a34ad9: adc r15w, 0
    r15 = t450;

    // 0x140a34ade: sub r15d, eax
    r15 = t451;

    // 0x140a34aeb: and r11, rax
    r11 = t452;

    // 0x140a34aee: add r11, qword ptr [rbp - 0x48]
    r11 = t453;

    // 0x140a34af2: add r15d, 0xffffd984
    r15 = t454;

    // 0x140a34af9: shl r15, 0x30
    r15 = t455;

    // 0x140a34afd: sub r11, r8
    r11 = v14935;

    // 0x140a34b00: add r11, r15
    r11 = t456;

    // 0x140a34b03: mov rax, qword ptr [rbp - 0x10]
    rax = v14343;

    // 0x140a34b07: add rax, qword ptr [rbp - 0x28]
    rax = v8533;

    // 0x140a34b0b: add rax, r8
    rax = v14977;

    // 0x140a34b0e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14428;

    // 0x140a34b12: sub r11, rcx
    r11 = v14967;

    // 0x140a34b15: sub rsi, rcx
    rsi = v14418;

    // 0x140a34b18: add rax, rcx
    rax = v14985;

    // 0x140a34b1b: mov r14, qword ptr [rbp - 0xd0]
    r14 = v11567;

    // 0x140a34b26: sub rsi, r11
    rsi = v15003;

    // 0x140a34b29: add rax, r11
    rax = v15011;

    // 0x140a34b2c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v11719;

    // 0x140a34b37: add rax, rsi
    rax = v15033;

    // 0x140a34b4c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v10605;

    // 0x140a34b56: mov r9, qword ptr [rbp - 0x110]
    r9 = v8429;

    // 0x140a34b60: sub rcx, rdi
    rcx = v15079;

    // 0x140a34b70: mov r13, qword ptr [rbp - 0x58]
    r13 = v10609;

    // 0x140a34b78: add rax, rdi
    rax = v14740;

    // 0x140a34b8c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v8310;

    // 0x140a34b93: mov rdx, rdi
    rdx = v15129;

    // 0x140a34b96: sub rdx, rax
    rdx = v15131;

    // 0x140a34b9c: add rdx, qword ptr [rbp - 0x168]
    rdx = t457;

    // 0x140a34ba3: mov r15, qword ptr [rbp - 0x18]
    r15 = v10767;

    // 0x140a34bab: sub rdx, rcx
    rdx = v15149;

    // 0x140a34bb8: add rsi, rdx
    rsi = t458;

    // 0x140a34bbe: mov rdx, rdi
    rdx = v15181;

    // 0x140a34bc1: sub rdx, rax
    rdx = v15189;

    // 0x140a34bcb: add rax, rcx
    rax = v15159;

    // 0x140a34bce: sub rdx, rcx
    rdx = v15199;

    // 0x140a34bd1: mov r10, qword ptr [rbp - 0xc8]
    r10 = v11268;

    // 0x140a34bdc: add rax, rsi
    rax = v15225;

    // 0x140a34bdf: sub rdx, rsi
    rdx = v15215;

    // 0x140a34bf3: add rcx, rax
    rcx = v15229;

    // 0x140a34c15: mov rdx, rdi
    rdx = v15181;

    // 0x140a34c38: mov rdi, r13
    rdi = v15105;

    // 0x140a34c3f: add rdx, rsi
    rdx = v15319;

    // 0x140a34c4a: add rcx, qword ptr [rbp - 0x178]
    rcx = v15291;

    // 0x140a34c7f: add rcx, rdi
    rcx = v15383;

    // 0x140a34c86: sub rdi, rcx
    rdi = v15379;

    // 0x140a34c93: add rdx, rdi
    rdx = v15405;

    // 0x140a34c9e: sub rdi, rdx
    rdi = v15397;

    // 0x140a34cab: add rsi, rdi
    rsi = v15427;

    // 0x140a34cb2: sub rdi, rsi
    rdi = v15419;

    // 0x140a34cb5: mov r10, rdi
    r10 = v15441;

    // 0x140a34cc2: add rdi, r10
    rdi = v15451;

    // 0x140a34cc9: sub r10, rdi
    r10 = v15449;

    // 0x140a34cd6: add r8, r10
    r8 = v15473;

    // 0x140a34cdd: add rax, r9
    rax = v15077;

    // 0x140a34ce0: add rax, rcx
    rax = v15487;

    // 0x140a34ce3: add rax, rdx
    rax = v15495;

    // 0x140a34ce6: add rax, rsi
    rax = v15503;

    // 0x140a34ce9: add rax, rdi
    rax = v15511;

    // 0x140a34cec: add rax, r8
    rax = v15519;

    // 0x140a34d06: pop rbp
    rbp = v8148;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v15333;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v15352;

    // 0x14038d65a: mov rsp, r12
    rsp = v14742;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t459;
    zmm0 = t460;
    zmm0 = t461;
    zmm0 = t462;
    zmm0 = t463;

    // 0x14038d691: mov r12, rsp
    r12 = v16368;

    // 0x1410680d9: mov rbp, rsp
    rbp = v16486;

    // 0x1410680fb: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v16447;

    // 0x14106815a: mov rax, r10
    rax = v16622;

    // 0x141068160: mov rcx, rax
    rcx = v16626;

    // 0x141068173: imul rdx, rsi
    rdx = v16646;

    // 0x141068177: mov rbx, rsi
    rbx = v16620;

    // 0x1410681a1: imul rcx, rbx
    rcx = v16706;

    // 0x1410681bd: mov rdx, rcx
    rdx = v16751;

    // 0x1410681d1: mov rdi, r9
    rdi = v16534;

    // 0x141068200: add rax, rax
    rax = v16818;

    // 0x141068203: mov r15, rcx
    r15 = v16814;

    // 0x141068206: sub r15, rax
    r15 = v16833;

    // 0x14106821f: lea r8, [r15 + r14]
    r8 = v16864;

    // 0x141068234: mov rax, rcx
    rax = v16814;

    // 0x14106823b: mov rdi, r12
    rdi = v16377;

    // 0x14106823e: mov r12, rax
    r12 = v16888;

    // 0x141068250: add rax, r14
    rax = v16864;

    // 0x141068269: mov rax, qword ptr [rdi]
    rax = v16400;

    // 0x141068270: mov rax, qword ptr [rdi + 8]
    rax = v14757;

    // 0x14106827b: mov rax, qword ptr [rdi + 0x30]
    rax = v14770;

    // 0x14106828e: mov rax, qword ptr [rdi + 0xe8]
    rax = v13849;

    // 0x1410682b1: mov rax, qword ptr [rdi + 0x100]
    rax = v14857;

    // 0x1410682df: mov rax, qword ptr [rdi + 0x170]
    rax = v15047;

    // 0x1410682fb: mov rax, qword ptr [rdi + 0x1a0]
    rax = v16419;

    // 0x14106831c: mov rax, qword ptr [rax + r11]
    rax = v2267;

    // 0x141068324: mov rdi, rcx
    rdi = v16965;

    // 0x14106834a: mov rax, qword ptr [rax + rsi]
    rax = v2267;

    // 0x141068363: mov r11, qword ptr [rbp - 0x48]
    r11 = v16534;

    // 0x141068392: add rdx, r15
    rdx = v17276;

    // 0x141068395: mov rdi, rdx
    rdi = v17278;

    // 0x14106839b: mov r9, qword ptr [rbp - 0x38]
    r9 = v16751;

    // 0x1410683c5: or rax, rdx
    rax = v17328;

    // 0x1410683d6: mov r13, r11
    r13 = v17240;

    // 0x1410683dc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v16508;

    // 0x1410683f3: imul rax, qword ptr [rbp - 0x30]
    rax = v17407;

    // 0x141068418: mov rcx, rsi
    rcx = v17380;

    // 0x141068425: add rcx, rdx
    rcx = v17464;

    // 0x14106846b: add rcx, rdx
    rcx = v17541;

    // 0x14106847f: mov rdi, r12
    rdi = v17077;

    // 0x141068482: xor rdi, rsi
    rdi = v17572;

    // 0x141068489: mov rcx, rdi
    rcx = v17583;

    // 0x141068490: mov rax, rdi
    rax = v17583;

    // 0x1410684a4: mov r10, r12
    r10 = v17077;

    // 0x1410684a7: xor r10, r9
    r10 = v17612;

    // 0x1410684ae: mov rcx, r10
    rcx = v17623;

    // 0x1410684b5: mov rdx, r10
    rdx = v17623;

    // 0x1410684e7: mov rdi, r12
    rdi = v17077;

    // 0x1410684ea: xor rdi, rax
    rdi = v17691;

    // 0x1410684f1: mov rcx, rdi
    rcx = v17702;

    // 0x1410684f8: mov r9, rdi
    r9 = v17702;

    // 0x141068523: mov r9, r12
    r9 = v17077;

    // 0x14106852d: xor r9, rax
    r9 = v17758;

    // 0x141068534: mov rcx, r9
    rcx = v17780;

    // 0x14106853b: mov r10, r9
    r10 = v17780;

    // 0x14106856e: xor r12, rdi
    r12 = v17852;

    // 0x141068575: mov rcx, r12
    rcx = v17861;

    // 0x14106857c: mov r10, r12
    r10 = v17861;

    // 0x1410685b2: mov r8, qword ptr [rbp - 0x50]
    r8 = v17023;

    // 0x1410685b6: mov rdi, r8
    rdi = v17940;

    // 0x1410685b9: xor rdi, rsi
    rdi = v17938;

    // 0x1410685c0: mov rcx, rdi
    rcx = v17951;

    // 0x1410685c7: mov rax, rdi
    rax = v17951;

    // 0x1410685ce: shr rax, cl
    rax = v17966;

    // 0x1410685de: mov r10, r8
    r10 = v17940;

    // 0x1410685e1: xor r10, rdi
    r10 = v17987;

    // 0x1410685e8: mov rcx, r10
    rcx = v17998;

    // 0x1410685ef: mov r9, r10
    r9 = v17998;

    // 0x141068611: mov rdi, r8
    rdi = v17940;

    // 0x141068614: xor rdi, rsi
    rdi = v18049;

    // 0x14106861b: mov rcx, rdi
    rcx = v18060;

    // 0x141068622: mov r10, rdi
    r10 = v18060;

    // 0x141068629: shr r10, cl
    r10 = v18075;

    // 0x141068639: mov r15, rcx
    r15 = v18091;

    // 0x14106865a: mov r11, rax
    r11 = v18131;

    // 0x14106866e: mov rsi, r8
    rsi = v17940;

    // 0x141068671: mov r10, r8
    r10 = v17940;

    // 0x141068674: xor rsi, rax
    rsi = v18151;

    // 0x14106867b: mov rcx, rsi
    rcx = v18164;

    // 0x141068682: mov rdi, rsi
    rdi = v18164;

    // 0x1410686a3: mov rdi, rax
    rdi = v18213;

    // 0x1410686c3: sub rsi, rdx
    rsi = v18255;

    // 0x1410686d1: mov rax, r11
    rax = v18138;

    // 0x1410686df: mov r8, rcx
    r8 = v18300;

    // 0x1410686ec: mov rdi, r10
    rdi = v18155;

    // 0x1410686ef: xor rdi, rax
    rdi = v18304;

    // 0x1410686f6: mov rcx, rdi
    rcx = v18315;

    // 0x1410686fd: mov r15, rdi
    r15 = v18315;

    // 0x14106870a: mov r10, r8
    r10 = v18344;

    // 0x14106871b: add rsi, rdx
    rsi = v17934;

    // 0x14106871e: sub r15, rsi
    r15 = v18375;

    // 0x141068738: mov r9, r14
    r9 = v17062;

    // 0x14106873b: xor r9, rdi
    r9 = v18408;

    // 0x141068742: mov rcx, r9
    rcx = v18419;

    // 0x141068749: mov rax, r9
    rax = v18419;

    // 0x14106875d: mov r12, r14
    r12 = v17062;

    // 0x141068760: xor r12, r15
    r12 = v18448;

    // 0x141068767: mov rcx, r12
    rcx = v18459;

    // 0x14106876e: mov r13, r12
    r13 = v18459;

    // 0x1410687a0: mov r15, r14
    r15 = v17062;

    // 0x1410687a3: xor r15, rdi
    r15 = v18526;

    // 0x1410687aa: mov rcx, r15
    rcx = v18537;

    // 0x1410687b1: mov r12, r15
    r12 = v18537;

    // 0x1410687df: xor r14, r9
    r14 = v18600;

    // 0x1410687e6: mov rcx, r14
    rcx = v18609;

    // 0x1410687ed: mov r15, r14
    r15 = v18609;

    // 0x14106881d: add r8, rsi
    r8 = v18382;

    // 0x141068833: sub r11, r8
    r11 = v18708;

    // 0x14106885a: sub rdi, rax
    rdi = v18753;

    // 0x141068861: add rax, rdi
    rax = v18763;

    // 0x14106886e: sub r10, rax
    r10 = v18775;

    // 0x14106887b: mov r13, qword ptr [rbp - 0x58]
    r13 = v16888;

    // 0x14106887f: mov r12, r13
    r12 = v18787;

    // 0x141068882: xor r12, r9
    r12 = v18785;

    // 0x141068889: mov rcx, r12
    rcx = v18798;

    // 0x141068890: mov r15, r12
    r15 = v18798;

    // 0x1410688a4: mov rax, r13
    rax = v18787;

    // 0x1410688a7: xor rax, rsi
    rax = v18827;

    // 0x1410688ae: mov rcx, rax
    rcx = v18838;

    // 0x1410688b5: mov rdx, rax
    rdx = v18838;

    // 0x1410688bc: shr rdx, cl
    rdx = v18853;

    // 0x1410688e7: mov rsi, r13
    rsi = v18787;

    // 0x1410688ea: xor rsi, rax
    rsi = v18905;

    // 0x1410688f1: mov rcx, rsi
    rcx = v18916;

    // 0x1410688f8: mov r12, rsi
    r12 = v18916;

    // 0x141068923: mov rsi, r13
    rsi = v18787;

    // 0x141068926: xor rsi, rax
    rsi = v18972;

    // 0x14106892d: mov rcx, rsi
    rcx = v18983;

    // 0x141068934: mov r12, rsi
    r12 = v18983;

    // 0x141068962: mov r12, qword ptr [rbp - 0x38]
    r12 = v16751;

    // 0x141068969: mov r14, qword ptr [rbp - 0x48]
    r14 = v16534;

    // 0x14106898d: mov rsi, r13
    rsi = v18787;

    // 0x141068990: xor rsi, rax
    rsi = v19112;

    // 0x141068997: mov rcx, rsi
    rcx = v19123;

    // 0x14106899e: mov r9, rsi
    r9 = v19123;

    // 0x1410689b2: mov r15, qword ptr [rbp - 0x10]
    r15 = v17476;

    // 0x1410689b6: mov r13, qword ptr [rbp - 0xa0]
    r13 = v17553;

    // 0x1410689ce: mov rax, r9
    rax = v19187;

    // 0x1410689d1: sub rax, r8
    rax = v19194;

    // 0x1410689d4: sub rax, r11
    rax = v19196;

    // 0x1410689d7: sub rax, rdi
    rax = v19204;

    // 0x1410689da: sub rax, r10
    rax = v19212;

    // 0x1410689ea: add r8, qword ptr [rbp - 0x70]
    r8 = v16984;

    // 0x1410689ee: add r8, r11
    r8 = v19238;

    // 0x1410689f1: add r8, rdi
    r8 = v19246;

    // 0x1410689f4: add r8, r10
    r8 = v19254;

    // 0x141068a0c: add rax, rcx
    rax = v19272;

    // 0x141068a0f: mov r13, rax
    r13 = v19295;

    // 0x141068a16: mov rsi, qword ptr [rbp - 0x88]
    rsi = v18213;

    // 0x141068a24: mov rcx, r14
    rcx = v19070;

    // 0x141068a31: mov rdx, qword ptr [rbp - 0x68]
    rdx = v17155;

    // 0x141068a38: mov r8, qword ptr [rbp - 0xb0]
    r8 = v16997;

    // 0x141068a3f: sub r8, rdx
    r8 = v19355;

    // 0x141068a42: mov rcx, qword ptr [rbp - 0x18]
    rcx = v18690;

    // 0x141068a46: or rcx, qword ptr [rbp - 0x20]
    rcx = v18738;

    // 0x141068a66: or rsi, rcx
    rsi = v19406;

    // 0x141068a69: mov rcx, r8
    rcx = v19357;

    // 0x141068a6c: imul rcx, rsi
    rcx = v19415;

    // 0x141068a70: mov r14, qword ptr [rbp - 0xb8]
    r14 = v17079;

    // 0x141068a77: sub r14, rdx
    r14 = v19421;

    // 0x141068a7a: sub r14, rcx
    r14 = t464;

    // 0x141068a7d: or rbx, qword ptr [rbp - 0x28]
    rbx = v19079;

    // 0x141068a85: add r14, rcx
    r14 = v19417;

    // 0x141068a88: add r14, rdx
    r14 = v19450;

    // 0x141068a95: mov rdi, qword ptr [rbp - 0x58]
    rdi = v16888;

    // 0x141068a99: mov rax, rdi
    rax = v19468;

    // 0x141068a9f: add rax, rax
    rax = v19472;

    // 0x141068aa2: add r8, rdi
    r8 = v19466;

    // 0x141068aa5: mov r10, r8
    r10 = v19487;

    // 0x141068aa8: sub r8, rax
    r8 = v19487;

    // 0x141068aab: mov rax, qword ptr [rbp - 0x40]
    rax = v18344;

    // 0x141068aaf: or rax, qword ptr [rbp - 0x30]
    rax = v18237;

    // 0x141068abd: mov r15, rdi
    r15 = v19468;

    // 0x141068ac6: mov r11, rdi
    r11 = v19468;

    // 0x141068aea: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v16897;

    // 0x141068b0a: mov r14, qword ptr [rbp - 0xc8]
    r14 = v17010;

    // 0x141068b11: sub r8, r14
    r8 = t465;

    // 0x141068b14: add r8, r11
    r8 = t466;

    // 0x141068b25: mov rcx, qword ptr [rbp - 0x48]
    rcx = v16534;

    // 0x141068b2c: mov r11, r14
    r11 = v19649;

    // 0x141068b2f: add r11, r8
    r11 = v19682;

    // 0x141068b32: sub r10, r11
    r10 = t467;

    // 0x141068b35: mov r15, r11
    r15 = v19684;

    // 0x141068b42: add r11, r10
    r11 = t468;

    // 0x141068b45: mov r14, qword ptr [rbp - 0x18]
    r14 = v18690;

    // 0x141068b4d: add r8, r11
    r8 = v19714;

    // 0x141068b50: mov r10, qword ptr [rbp - 0x60]
    r10 = v17064;

    // 0x141068b54: sub r10, r15
    r10 = t469;

    // 0x141068b57: sub r10, r11
    r10 = v19728;

    // 0x141068b5a: add r11, r15
    r11 = v19700;

    // 0x141068b60: mov r13, qword ptr [rbp - 0x20]
    r13 = v18738;

    // 0x141068b68: sub r10, r8
    r10 = v19736;

    // 0x141068b6b: add r11, r8
    r11 = v19744;

    // 0x141068b72: add r11, r10
    r11 = v19774;

    // 0x141068b79: mov r8, qword ptr [rbp - 0x68]
    r8 = v17155;

    // 0x141068b7d: mov r10, r8
    r10 = v19805;

    // 0x141068b8f: mov r12, r8
    r12 = v19805;

    // 0x141068ba2: mov r10, r12
    r10 = v19827;

    // 0x141068bb6: or r8, r10
    r8 = v19863;

    // 0x141068bb9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v17036;

    // 0x141068bc0: sub rdx, r8
    rdx = t470;

    // 0x141068bc3: imul rdx, rsi
    rdx = v19910;

    // 0x141068bc7: mov r10, rdx
    r10 = v19918;

    // 0x141068bca: mov r11, qword ptr [rbp - 0xa8]
    r11 = v17077;

    // 0x141068bd1: add r11, qword ptr [rbp - 0x50]
    r11 = v17023;

    // 0x141068be2: add rdx, r11
    rdx = v19936;

    // 0x141068be8: lea rsi, [r10 + r8]
    rsi = t471;

    // 0x141068bec: sub rdx, r10
    rdx = t472;

    // 0x141068bf9: add r8, rdx
    r8 = t473;

    // 0x141068c00: add r8, rsi
    r8 = v19959;

    // 0x141068c03: mov r15, rdi
    r15 = v19594;

    // 0x141068c0d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v17049;

    // 0x141068c14: mov rdx, r8
    rdx = v20004;

    // 0x141068c17: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v17118;

    // 0x141068c1e: sub rdx, rcx
    rdx = v20006;

    // 0x141068c21: mov rdi, qword ptr [rbp - 0x80]
    rdi = v19048;

    // 0x141068c29: add rdx, rcx
    rdx = v20008;

    // 0x141068c3a: sub rsi, r8
    rsi = v20034;

    // 0x141068c4f: mov r10, qword ptr [rbp - 0xe0]
    r10 = v17194;

    // 0x141068c56: sub r10, r8
    r10 = v20056;

    // 0x141068c59: add r8, rsi
    r8 = v20046;

    // 0x141068c5c: sub rdx, rsi
    rdx = v20052;

    // 0x141068c5f: sub r10, rsi
    r10 = v20058;

    // 0x141068c62: mov r12, r13
    r12 = v19760;

    // 0x141068c69: add r8, rdx
    r8 = v20092;

    // 0x141068c6c: sub r10, rdx
    r10 = v20082;

    // 0x141068c73: add r10, r8
    r10 = v20096;

    // 0x141068c7d: mov r13, r15
    r13 = v19991;

    // 0x141068c8a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v17064;

    // 0x141068c8e: imul rdx, rsi
    rdx = t474;

    // 0x141068c92: sub rsi, rcx
    rsi = v20139;

    // 0x141068c95: mov r15, qword ptr [rbp - 0xf0]
    r15 = v17214;

    // 0x141068c9c: mov r10, qword ptr [rbp - 0xf8]
    r10 = v17105;

    // 0x141068ca3: sub r15, r10
    r15 = t475;

    // 0x141068caa: or rax, r14
    rax = v19712;

    // 0x141068cb1: sub rdx, rcx
    rdx = v20141;

    // 0x141068cb8: sub rdx, rax
    rdx = v20180;

    // 0x141068cbb: sub rsi, rax
    rsi = v20145;

    // 0x141068cc2: add r8, rdx
    r8 = v20206;

    // 0x141068cc5: sub rsi, rdx
    rsi = v20198;

    // 0x141068ccc: add rsi, r8
    rsi = v20210;

    // 0x141068cd6: mov rdx, r10
    rdx = v20155;

    // 0x141068cd9: lea rax, [r15 + r10]
    rax = v20155;

    // 0x141068cdd: mov rsi, qword ptr [rbp - 0x100]
    rsi = v17131;

    // 0x141068ce4: sub rdx, rsi
    rdx = t476;

    // 0x141068ce7: imul rdx, rdi
    rdx = v20255;

    // 0x141068ceb: add rdx, rsi
    rdx = t477;

    // 0x141068cee: mov rsi, rdx
    rsi = v20267;

    // 0x141068cfb: imul rdx, rsi
    rdx = t478;

    // 0x141068d09: mov rcx, qword ptr [rbp - 0x48]
    rcx = v16534;

    // 0x141068d2e: add r10, rsi
    r10 = v20287;

    // 0x141068d31: mov rsi, qword ptr [rbp - 0x108]
    rsi = v17092;

    // 0x141068d38: sub rsi, rax
    rsi = t479;

    // 0x141068d3b: add rsi, r10
    rsi = t480;

    // 0x141068d3e: sub rdx, rax
    rdx = t481;

    // 0x141068d45: add rax, rdx
    rax = v20251;

    // 0x141068d48: mov r8, r15
    r8 = v20165;

    // 0x141068d4b: add r8, rdx
    r8 = v20351;

    // 0x141068d4e: sub rsi, rdx
    rsi = v20335;

    // 0x141068d54: mov r10, r12
    r10 = v20090;

    // 0x141068d5b: add rax, r8
    rax = v20355;

    // 0x141068d5e: sub rsi, r8
    rsi = v20373;

    // 0x141068d6b: add rdx, rsi
    rdx = t482;

    // 0x141068d72: add rdx, rax
    rdx = v20395;

    // 0x141068d75: mov r12, r13
    r12 = v20135;

    // 0x141068d89: mov r8, r10
    r8 = v20389;

    // 0x141068d90: mov r10, qword ptr [rbp - 0x78]
    r10 = v16521;

    // 0x141068d94: add rax, r10
    rax = v20454;

    // 0x141068db5: add rax, qword ptr [rbp - 0x70]
    rax = v16984;

    // 0x141068dc6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v19169;

    // 0x141068dce: add rdx, rcx
    rdx = v20498;

    // 0x141068de2: mov r9, qword ptr [rbp - 0x30]
    r9 = v18237;

    // 0x141068e02: add rcx, r9
    rcx = v20545;

    // 0x141068e0a: sub r9, rcx
    r9 = v20541;

    // 0x141068e17: add rdx, r9
    rdx = v20567;

    // 0x141068e1e: sub r9, rdx
    r9 = v20559;

    // 0x141068e2b: add rsi, r9
    rsi = v20589;

    // 0x141068e32: sub r9, rsi
    r9 = v20581;

    // 0x141068e3f: add r8, r9
    r8 = v20611;

    // 0x141068e47: sub r9, r8
    r9 = v20603;

    // 0x141068e4a: mov r11, r9
    r11 = v20625;

    // 0x141068e57: add r9, r11
    r9 = v20635;

    // 0x141068e5e: add rax, r10
    rax = v20454;

    // 0x141068e61: add rax, rcx
    rax = v20649;

    // 0x141068e64: add rax, rdx
    rax = v20657;

    // 0x141068e67: add rax, rsi
    rax = v20665;

    // 0x141068e6a: add rax, r8
    rax = v20673;

    // 0x141068e6d: add rax, r9
    rax = v20681;

    // 0x141068e88: pop rbp
    rbp = v15561;

    // 0x1403a3d4f: mov rsp, r12
    rsp = v20433;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19458;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19786;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v19983;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v20116;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v20230;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v20425;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a3d5f: ret
    rsp = 0x7fff001ff1c0;

    // 0x1403c671e: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x1403c6723;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t483;
    *(uint8_t*)0x7fff001fee4e = t484;
    *(uint8_t*)0x7fff001fee4d = t485;
    *(uint8_t*)0x7fff001fee4c = t486;
    *(uint8_t*)0x7fff001fee4b = t487;
    *(uint8_t*)0x7fff001fee4a = t488;
    *(uint8_t*)0x7fff001fee49 = t489;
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
    *(uint8_t*)0x7fff001fee77 = t490;
    *(uint8_t*)0x7fff001fee76 = t491;
    *(uint8_t*)0x7fff001fee75 = t492;
    *(uint8_t*)0x7fff001fee74 = t493;
    *(uint8_t*)0x7fff001fee73 = t494;
    *(uint8_t*)0x7fff001fee72 = t495;
    *(uint8_t*)0x7fff001fee71 = t496;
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
    *(uint8_t*)0x7fff001fee97 = t497;
    *(uint8_t*)0x7fff001fee96 = t498;
    *(uint8_t*)0x7fff001fee95 = t499;
    *(uint8_t*)0x7fff001fee94 = t500;
    *(uint8_t*)0x7fff001fee93 = t501;
    *(uint8_t*)0x7fff001fee92 = t502;
    *(uint8_t*)0x7fff001fee91 = t503;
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
    *(uint8_t*)0x7fff001feecf = t504;
    *(uint8_t*)0x7fff001feece = t505;
    *(uint8_t*)0x7fff001feecd = t506;
    *(uint8_t*)0x7fff001feecc = t507;
    *(uint8_t*)0x7fff001feecb = t508;
    *(uint8_t*)0x7fff001feeca = t509;
    *(uint8_t*)0x7fff001feec9 = t510;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t511;
    *(uint8_t*)0x7fff001fee26 = t512;
    *(uint8_t*)0x7fff001fee25 = t513;
    *(uint8_t*)0x7fff001fee24 = t514;
    *(uint8_t*)0x7fff001fee23 = t515;
    *(uint8_t*)0x7fff001fee22 = t516;
    *(uint8_t*)0x7fff001fee21 = t517;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t518;
    *(uint8_t*)0x7fff001fef2e = t519;
    *(uint8_t*)0x7fff001fef2d = t520;
    *(uint8_t*)0x7fff001fef2c = t521;
    *(uint8_t*)0x7fff001fef2b = t522;
    *(uint8_t*)0x7fff001fef2a = t523;
    *(uint8_t*)0x7fff001fef29 = t524;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t525;
    *(uint8_t*)0x7fff001fef3e = t526;
    *(uint8_t*)0x7fff001fef3d = t527;
    *(uint8_t*)0x7fff001fef3c = t528;
    *(uint8_t*)0x7fff001fef3b = t529;
    *(uint8_t*)0x7fff001fef3a = t530;
    *(uint8_t*)0x7fff001fef39 = t531;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t532;
    *(uint8_t*)0x7fff001fef46 = t533;
    *(uint8_t*)0x7fff001fef45 = t534;
    *(uint8_t*)0x7fff001fef44 = t535;
    *(uint8_t*)0x7fff001fef43 = t536;
    *(uint8_t*)0x7fff001fef42 = t537;
    *(uint8_t*)0x7fff001fef41 = t538;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t539;
    *(uint8_t*)0x7fff001fef66 = t540;
    *(uint8_t*)0x7fff001fef65 = t541;
    *(uint8_t*)0x7fff001fef64 = t542;
    *(uint8_t*)0x7fff001fef63 = t543;
    *(uint8_t*)0x7fff001fef62 = t544;
    *(uint8_t*)0x7fff001fef61 = t545;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t546;
    *(uint8_t*)0x7fff001fef96 = t547;
    *(uint8_t*)0x7fff001fef95 = t548;
    *(uint8_t*)0x7fff001fef94 = t549;
    *(uint8_t*)0x7fff001fef93 = t550;
    *(uint8_t*)0x7fff001fef92 = t551;
    *(uint8_t*)0x7fff001fef91 = t552;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t553;
    *(uint8_t*)0x7fff001fef9e = t554;
    *(uint8_t*)0x7fff001fef9d = t555;
    *(uint8_t*)0x7fff001fef9c = t556;
    *(uint8_t*)0x7fff001fef9b = t557;
    *(uint8_t*)0x7fff001fef9a = t558;
    *(uint8_t*)0x7fff001fef99 = t559;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t560;
    *(uint8_t*)0x7fff001fefb6 = t561;
    *(uint8_t*)0x7fff001fefb5 = t562;
    *(uint8_t*)0x7fff001fefb4 = t563;
    *(uint8_t*)0x7fff001fefb3 = t564;
    *(uint8_t*)0x7fff001fefb2 = t565;
    *(uint8_t*)0x7fff001fefb1 = t566;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c672d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fecdd8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fecde6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140fecdf8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140fece0a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140fece1f: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141308113: push rbp
    *(uint8_t*)0x7fff001fee37 = t539;
    *(uint8_t*)0x7fff001fee36 = t540;
    *(uint8_t*)0x7fff001fee35 = t541;
    *(uint8_t*)0x7fff001fee34 = t542;
    *(uint8_t*)0x7fff001fee33 = t543;
    *(uint8_t*)0x7fff001fee32 = t544;
    *(uint8_t*)0x7fff001fee31 = t545;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413081c8: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v2925;

    // 0x1413081fb: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3052;

    // 0x141308205: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2974;

    // 0x141308258: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141308265: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3184;

    // 0x141308277: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa583c6f208e3888b;

    // 0x14130828a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa583c6f208e3888c;

    // 0x14130828d: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v2835;

    // 0x141308298: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3248;

    // 0x1413082ae: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v3273;

    // 0x1413082c3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t567;
    *(uint8_t*)0x7fff001fed6e = t568;
    *(uint8_t*)0x7fff001fed6d = t569;
    *(uint8_t*)0x7fff001fed6c = t570;
    *(uint8_t*)0x7fff001fed6b = t571;
    *(uint8_t*)0x7fff001fed6a = t572;
    *(uint8_t*)0x7fff001fed69 = t573;
    *(uint64_t*)0x7fff001fed68 = v3302;

    // 0x1413082d7: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3335;

    // 0x1413082f8: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3373;

    // 0x141308311: lea r8d, [rax + 0x3f]
    *(bytes<0>*)<sym> = t574;

    // 0x141308320: and eax, esi
    *(bytes<0>*)<sym> = t575;

    // 0x141308324: cmp eax, 0x3f
    *(bytes<0>*)<sym> = t576;

    // 0x14130832a: lea ecx, [rdx + rdi]
    *(bytes<0>*)<sym> = t577;

    // 0x141308333: and r10d, esi
    *(bytes<0>*)<sym> = t578;

    // 0x14130833a: and r11d, edx
    *(bytes<0>*)<sym> = t579;

    // 0x14130833d: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t580;
    *(uint8_t*)0x7fff001fee2e = t581;
    *(uint8_t*)0x7fff001fee2d = t582;
    *(uint8_t*)0x7fff001fee2c = t583;
    *(uint8_t*)0x7fff001fee2b = t584;
    *(uint8_t*)0x7fff001fee2a = t585;
    *(uint8_t*)0x7fff001fee29 = t586;
    *(uint64_t*)0x7fff001fee28 = v3464;

    // 0x141308341: lea r11d, [r9 + rsi]
    *(bytes<0>*)<sym> = t587;

    // 0x141308348: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t588;
    *(uint8_t*)0x7fff001fee0e = t589;
    *(uint8_t*)0x7fff001fee0d = t590;
    *(uint8_t*)0x7fff001fee0c = t591;
    *(uint8_t*)0x7fff001fee0b = t592;
    *(uint8_t*)0x7fff001fee0a = t593;
    *(uint8_t*)0x7fff001fee09 = t594;
    *(uint64_t*)0x7fff001fee08 = v3410;

    // 0x14130834f: and r13d, esi
    *(bytes<0>*)<sym> = t595;

    // 0x141308355: cmp eax, r13d
    *(bytes<0>*)<sym> = t596;

    // 0x14130835c: lea ebx, [r14 + rcx]
    *(bytes<0>*)<sym> = t597;

    // 0x141308360: dec ebx
    *(bytes<0>*)<sym> = t598;

    // 0x141308365: add r9d, r14d
    *(bytes<0>*)<sym> = t599;

    // 0x141308368: and ebx, esi
    *(bytes<0>*)<sym> = t600;

    // 0x14130836a: cmp r10d, ebx
    *(bytes<0>*)<sym> = t601;

    // 0x141308370: mov r10d, r14d
    *(bytes<0>*)<sym> = t602;

    // 0x141308376: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x14130837d: mov r12d, r15d
    *(bytes<0>*)<sym> = t603;

    // 0x141308380: neg r12d
    *(bytes<0>*)<sym> = t604;

    // 0x141308385: and r12d, esi
    *(bytes<0>*)<sym> = t605;

    // 0x14130838b: add edi, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x14130838d: neg edi
    *(bytes<0>*)<sym> = t607;

    // 0x141308394: and edi, esi
    *(bytes<0>*)<sym> = t608;

    // 0x14130839d: and r15d, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x1413083a0: or r15d, eax
    *(bytes<0>*)<sym> = t610;

    // 0x1413083a3: or r8d, 0x7ffffc0
    *(bytes<0>*)<sym> = t611;

    // 0x1413083aa: sub r11d, r8d
    *(bytes<0>*)<sym> = t612;

    // 0x1413083ad: and r11d, esi
    *(bytes<0>*)<sym> = t613;

    // 0x1413083b0: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t614;
    *(uint8_t*)0x7fff001fedd6 = t615;
    *(uint8_t*)0x7fff001fedd5 = t616;
    *(uint8_t*)0x7fff001fedd4 = t617;
    *(uint8_t*)0x7fff001fedd3 = t618;
    *(uint8_t*)0x7fff001fedd2 = t619;
    *(uint8_t*)0x7fff001fedd1 = t620;
    *(uint64_t*)0x7fff001fedd0 = v3693;

    // 0x1413083b6: cmp r11d, r13d
    *(bytes<0>*)<sym> = t621;

    // 0x1413083bc: sub r9d, eax
    *(bytes<0>*)<sym> = t622;

    // 0x1413083c2: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t623;
    *(uint8_t*)0x7fff001fedde = t624;
    *(uint8_t*)0x7fff001feddd = t625;
    *(uint8_t*)0x7fff001feddc = t626;
    *(uint8_t*)0x7fff001feddb = t627;
    *(uint8_t*)0x7fff001fedda = t628;
    *(uint8_t*)0x7fff001fedd9 = t629;
    *(uint64_t*)0x7fff001fedd8 = v3729;

    // 0x1413083c6: and r13d, esi
    *(bytes<0>*)<sym> = t630;

    // 0x1413083c9: cmp r13d, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x1413083cf: add edx, r14d
    *(bytes<0>*)<sym> = t632;

    // 0x1413083d2: sub edx, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x1413083d4: mov ecx, eax
    *(bytes<0>*)<sym> = t634;

    // 0x1413083d8: not r8d
    *(bytes<0>*)<sym> = t635;

    // 0x1413083db: movzx r14d, r8w
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x1413083e2: cmp r12d, r14d
    *(bytes<0>*)<sym> = t638;

    // 0x1413083e9: add edx, r8d
    *(bytes<0>*)<sym> = t639;

    // 0x1413083ec: sub edx, eax
    *(bytes<0>*)<sym> = t640;

    // 0x1413083ee: and esi, edx
    *(bytes<0>*)<sym> = t641;

    // 0x1413083f2: cmp edi, esi
    *(bytes<0>*)<sym> = t642;

    // 0x1413083f7: lea esi, [r9 + r8]
    *(bytes<0>*)<sym> = t643;

    // 0x1413083fd: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t644;

    // 0x141308407: and edi, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x14130840a: or edi, eax
    *(bytes<0>*)<sym> = t646;

    // 0x14130840c: movzx esi, r10b
    *(bytes<0>*)<sym> = t647;
    *(bytes<0>*)<sym> = t648;

    // 0x141308410: movzx eax, cl
    *(bytes<0>*)<sym> = t649;
    *(bytes<0>*)<sym> = t650;

    // 0x141308413: sub esi, eax
    *(bytes<0>*)<sym> = t651;

    // 0x141308415: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t652;
    *(uint8_t*)0x7fff001fede6 = t653;
    *(uint8_t*)0x7fff001fede5 = t654;
    *(uint8_t*)0x7fff001fede4 = t655;
    *(uint8_t*)0x7fff001fede3 = t656;
    *(uint8_t*)0x7fff001fede2 = t657;
    *(uint8_t*)0x7fff001fede1 = t658;
    *(uint64_t*)0x7fff001fede0 = v3907;

    // 0x14130841d: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t659;

    // 0x141308420: sub ecx, r15d
    *(bytes<0>*)<sym> = t660;

    // 0x141308423: add ecx, edi
    *(bytes<0>*)<sym> = t661;

    // 0x141308430: add esi, eax
    *(bytes<0>*)<sym> = t662;

    // 0x141308432: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t663;
    *(uint8_t*)0x7fff001fedee = t664;
    *(uint8_t*)0x7fff001feded = t665;
    *(uint8_t*)0x7fff001fedec = t666;
    *(uint8_t*)0x7fff001fedeb = t667;
    *(uint8_t*)0x7fff001fedea = t668;
    *(uint8_t*)0x7fff001fede9 = t669;
    *(uint64_t*)0x7fff001fede8 = v3961;

    // 0x141308438: shr eax, 9
    *(bytes<0>*)<sym> = t670;

    // 0x14130843b: and eax, 1
    *(bytes<0>*)<sym> = t671;

    // 0x141308445: shr esi, 9
    *(bytes<0>*)<sym> = t672;

    // 0x141308448: and esi, 1
    *(bytes<0>*)<sym> = t673;

    // 0x1413085f2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t674;
    *(uint8_t*)0x7fff001fedb6 = t675;
    *(uint8_t*)0x7fff001fedb5 = t676;
    *(uint8_t*)0x7fff001fedb4 = t677;
    *(uint8_t*)0x7fff001fedb3 = t678;
    *(uint8_t*)0x7fff001fedb2 = t679;
    *(uint8_t*)0x7fff001fedb1 = t680;
    *(uint64_t*)0x7fff001fedb0 = v4530;

    // 0x141308600: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t681;
    *(uint8_t*)0x7fff001fee06 = t682;
    *(uint8_t*)0x7fff001fee05 = t683;
    *(uint8_t*)0x7fff001fee04 = t684;
    *(uint8_t*)0x7fff001fee03 = t685;
    *(uint8_t*)0x7fff001fee02 = t686;
    *(uint8_t*)0x7fff001fee01 = t687;
    *(uint64_t*)0x7fff001fee00 = v4477;

    // 0x141308655: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4669;

    // 0x14130866a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x59d0bb5b34c4d0b8;

    // 0x1413086ea: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t688;
    *(uint8_t*)0x7fff001fed56 = t689;
    *(uint8_t*)0x7fff001fed55 = t690;
    *(uint8_t*)0x7fff001fed54 = t691;
    *(uint8_t*)0x7fff001fed53 = t692;
    *(uint8_t*)0x7fff001fed52 = t693;
    *(uint8_t*)0x7fff001fed51 = t694;
    *(uint64_t*)0x7fff001fed50 = v4711;

    // 0x141308720: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t695;
    *(uint8_t*)0x7fff001fed96 = t696;
    *(uint8_t*)0x7fff001fed95 = t697;
    *(uint8_t*)0x7fff001fed94 = t698;
    *(uint8_t*)0x7fff001fed93 = t699;
    *(uint8_t*)0x7fff001fed92 = t700;
    *(uint8_t*)0x7fff001fed91 = t701;
    *(uint64_t*)0x7fff001fed90 = v4756;

    // 0x141308789: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v5019;

    // 0x141308794: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5037;

    // 0x1413087a4: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v5052;

    // 0x1413087c9: mov ecx, esi
    *(bytes<0>*)<sym> = t702;

    // 0x1413087d2: movzx ecx, cl
    *(bytes<0>*)<sym> = t703;
    *(bytes<0>*)<sym> = t704;

    // 0x141308852: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5263;

    // 0x1413088b8: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t705;
    *(uint8_t*)0x7fff001fecee = t706;
    *(uint8_t*)0x7fff001feced = t707;
    *(uint8_t*)0x7fff001fecec = t708;
    *(uint8_t*)0x7fff001feceb = t709;
    *(uint8_t*)0x7fff001fecea = t710;
    *(uint8_t*)0x7fff001fece9 = t711;
    *(uint64_t*)0x7fff001fece8 = v5377;

    // 0x141308916: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x299ce1e0fb22a0f8;

    // 0x141308948: mov qword ptr [rbp - 0x120], r13
    *(uint64_t*)0x7fff001fed10 = v5541;

    // 0x141308953: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t712;
    *(uint8_t*)0x7fff001fed9e = t713;
    *(uint8_t*)0x7fff001fed9d = t714;
    *(uint8_t*)0x7fff001fed9c = t715;
    *(uint8_t*)0x7fff001fed9b = t716;
    *(uint8_t*)0x7fff001fed9a = t717;
    *(uint8_t*)0x7fff001fed99 = t718;
    *(uint64_t*)0x7fff001fed98 = v5554;

    // 0x141308961: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t719;
    *(uint8_t*)0x7fff001fed86 = t720;
    *(uint8_t*)0x7fff001fed85 = t721;
    *(uint8_t*)0x7fff001fed84 = t722;
    *(uint8_t*)0x7fff001fed83 = t723;
    *(uint8_t*)0x7fff001fed82 = t724;
    *(uint8_t*)0x7fff001fed81 = t725;
    *(uint64_t*)0x7fff001fed80 = v5567;

    // 0x14130896f: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = t726;
    *(uint8_t*)0x7fff001fed06 = t727;
    *(uint8_t*)0x7fff001fed05 = t728;
    *(uint8_t*)0x7fff001fed04 = t729;
    *(uint8_t*)0x7fff001fed03 = t730;
    *(uint8_t*)0x7fff001fed02 = t731;
    *(uint8_t*)0x7fff001fed01 = t732;
    *(uint64_t*)0x7fff001fed00 = v5580;

    // 0x14130897d: mov qword ptr [rbp - 0x138], r15
    *(uint64_t*)0x7fff001fecf8 = v5593;

    // 0x14130898b: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5606;

    // 0x141308999: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t733;
    *(uint8_t*)0x7fff001fee1e = t734;
    *(uint8_t*)0x7fff001fee1d = t735;
    *(uint8_t*)0x7fff001fee1c = t736;
    *(uint8_t*)0x7fff001fee1b = t737;
    *(uint8_t*)0x7fff001fee1a = t738;
    *(uint8_t*)0x7fff001fee19 = t739;
    *(uint64_t*)0x7fff001fee18 = v5619;

    // 0x1413089a4: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v5632;

    // 0x1413089b2: mov qword ptr [rbp - 0x140], r15
    *(uint64_t*)0x7fff001fecf0 = v5645;

    // 0x1413089bf: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5658;

    // 0x1413089d5: mov qword ptr [rcx + rax], r15
    *(uint64_t*)0x7fff001fecd8 = v5675;

    // 0x141308a00: movzx eax, sil
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x141308a0b: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5751;

    // 0x141308a33: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5795;

    // 0x141308a50: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5837;

    // 0x141308aea: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t742;
    *(uint8_t*)0x7fff001fed96 = t743;
    *(uint8_t*)0x7fff001fed95 = t744;
    *(uint8_t*)0x7fff001fed94 = t745;
    *(uint8_t*)0x7fff001fed93 = t746;
    *(uint8_t*)0x7fff001fed92 = t747;
    *(uint8_t*)0x7fff001fed91 = t748;
    *(uint64_t*)0x7fff001fed90 = v6022;

    // 0x141308b39: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6134;

    // 0x141308b50: add ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t749;

    // 0x141308b7a: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v6213;

    // 0x141308b99: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6235;

    // 0x141308ba0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t750;
    *(uint8_t*)0x7fff001fedb6 = t751;
    *(uint8_t*)0x7fff001fedb5 = t752;
    *(uint8_t*)0x7fff001fedb4 = t753;
    *(uint8_t*)0x7fff001fedb3 = t754;
    *(uint8_t*)0x7fff001fedb2 = t755;
    *(uint8_t*)0x7fff001fedb1 = t756;
    *(uint64_t*)0x7fff001fedb0 = v6257;

    // 0x141308bb6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t757;
    *(uint8_t*)0x7fff001fedd6 = t758;
    *(uint8_t*)0x7fff001fedd5 = t759;
    *(uint8_t*)0x7fff001fedd4 = t760;
    *(uint8_t*)0x7fff001fedd3 = t761;
    *(uint8_t*)0x7fff001fedd2 = t762;
    *(uint8_t*)0x7fff001fedd1 = t763;
    *(uint64_t*)0x7fff001fedd0 = v6280;

    // 0x141308bc4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t764;
    *(uint8_t*)0x7fff001fee0e = t765;
    *(uint8_t*)0x7fff001fee0d = t766;
    *(uint8_t*)0x7fff001fee0c = t767;
    *(uint8_t*)0x7fff001fee0b = t768;
    *(uint8_t*)0x7fff001fee0a = t769;
    *(uint8_t*)0x7fff001fee09 = t770;
    *(uint64_t*)0x7fff001fee08 = v6305;

    // 0x141308be9: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6348;

    // 0x141308c1c: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6403;

    // 0x141308c30: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t771;
    *(uint8_t*)0x7fff001fed3e = t772;
    *(uint8_t*)0x7fff001fed3d = t773;
    *(uint8_t*)0x7fff001fed3c = t774;
    *(uint8_t*)0x7fff001fed3b = t775;
    *(uint8_t*)0x7fff001fed3a = t776;
    *(uint8_t*)0x7fff001fed39 = t777;
    *(uint64_t*)0x7fff001fed38 = v6205;

    // 0x141308c4c: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v6451;

    // 0x141308c5b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6470;

    // 0x141308c70: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6495;

    // 0x141308c8b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6530;

    // 0x141308cfa: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t778;
    *(uint8_t*)0x7fff001fed86 = t779;
    *(uint8_t*)0x7fff001fed85 = t780;
    *(uint8_t*)0x7fff001fed84 = t781;
    *(uint8_t*)0x7fff001fed83 = t782;
    *(uint8_t*)0x7fff001fed82 = t783;
    *(uint8_t*)0x7fff001fed81 = t784;
    *(uint64_t*)0x7fff001fed80 = v6633;

    // 0x141308d08: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6654;

    // 0x141308d3d: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v6699;

    // 0x141308d4a: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v6720;

    // 0x141308d67: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v6763;

    // 0x141308d7f: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v6792;

    // 0x141308d9b: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v6825;

    // 0x141308db3: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v6842;

    // 0x141308dcc: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v6888;

    // 0x141308dcf: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t785;
    *(uint8_t*)0x7fff001fee4e = t786;
    *(uint8_t*)0x7fff001fee4d = t787;
    *(uint8_t*)0x7fff001fee4c = t788;
    *(uint8_t*)0x7fff001fee4b = t789;
    *(uint8_t*)0x7fff001fee4a = t790;
    *(uint8_t*)0x7fff001fee49 = t791;
    *(uint64_t*)0x7fff001fee48 = v6878;

    // 0x141308e4d: mov qword ptr [r14 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t792;
    *(uint8_t*)0x7fff001fee76 = t793;
    *(uint8_t*)0x7fff001fee75 = t794;
    *(uint8_t*)0x7fff001fee74 = t795;
    *(uint8_t*)0x7fff001fee73 = t796;
    *(uint8_t*)0x7fff001fee72 = t797;
    *(uint8_t*)0x7fff001fee71 = t798;
    *(uint64_t*)0x7fff001fee70 = v7034;

    // 0x141308e8b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t799;
    *(uint8_t*)0x7fff001fee1e = t800;
    *(uint8_t*)0x7fff001fee1d = t801;
    *(uint8_t*)0x7fff001fee1c = t802;
    *(uint8_t*)0x7fff001fee1b = t803;
    *(uint8_t*)0x7fff001fee1a = t804;
    *(uint8_t*)0x7fff001fee19 = t805;
    *(uint64_t*)0x7fff001fee18 = v7120;

    // 0x141308ea3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7158;

    // 0x141308f03: mov qword ptr [r14 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v7280;

    // 0x141308f26: mov qword ptr [r14 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t806;
    *(uint8_t*)0x7fff001fef3e = t807;
    *(uint8_t*)0x7fff001fef3d = t808;
    *(uint8_t*)0x7fff001fef3c = t809;
    *(uint8_t*)0x7fff001fef3b = t810;
    *(uint8_t*)0x7fff001fef3a = t811;
    *(uint8_t*)0x7fff001fef39 = t812;
    *(uint64_t*)0x7fff001fef38 = v7317;

    // 0x141308f88: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t813;
    *(uint8_t*)0x7fff001fef46 = t814;
    *(uint8_t*)0x7fff001fef45 = t815;
    *(uint8_t*)0x7fff001fef44 = t816;
    *(uint8_t*)0x7fff001fef43 = t817;
    *(uint8_t*)0x7fff001fef42 = t818;
    *(uint8_t*)0x7fff001fef41 = t819;
    *(uint64_t*)0x7fff001fef40 = v7412;

    // 0x14130900b: mov qword ptr [r13 + 0x108], rcx
    *(uint64_t*)0x7fff001fef48 = v7534;

    // 0x141309045: mov qword ptr [r13 + 0x128], r9
    *(uint64_t*)0x7fff001fef68 = v7623;

    // 0x141309053: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t820;
    *(uint8_t*)0x7fff001fef96 = t821;
    *(uint8_t*)0x7fff001fef95 = t822;
    *(uint8_t*)0x7fff001fef94 = t823;
    *(uint8_t*)0x7fff001fef93 = t824;
    *(uint8_t*)0x7fff001fef92 = t825;
    *(uint8_t*)0x7fff001fef91 = t826;
    *(uint64_t*)0x7fff001fef90 = v7642;

    // 0x14130905e: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t827;
    *(uint8_t*)0x7fff001fef9e = t828;
    *(uint8_t*)0x7fff001fef9d = t829;
    *(uint8_t*)0x7fff001fef9c = t830;
    *(uint8_t*)0x7fff001fef9b = t831;
    *(uint8_t*)0x7fff001fef9a = t832;
    *(uint8_t*)0x7fff001fef99 = t833;
    *(uint64_t*)0x7fff001fef98 = v7655;

    // 0x1413090e6: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t834;
    *(uint8_t*)0x7fff001fefb6 = t835;
    *(uint8_t*)0x7fff001fefb5 = t836;
    *(uint8_t*)0x7fff001fefb4 = t837;
    *(uint8_t*)0x7fff001fefb3 = t838;
    *(uint8_t*)0x7fff001fefb2 = t839;
    *(uint8_t*)0x7fff001fefb1 = t840;
    *(uint64_t*)0x7fff001fefb0 = v7848;

    // 0x141309155: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7971;

    // 0x140a3356c: push rbp
    *(uint8_t*)0x7fff001fee37 = t841;
    *(uint8_t*)0x7fff001fee36 = t842;
    *(uint8_t*)0x7fff001fee35 = t843;
    *(uint8_t*)0x7fff001fee34 = t844;
    *(uint8_t*)0x7fff001fee33 = t845;
    *(uint8_t*)0x7fff001fee32 = t846;
    *(uint8_t*)0x7fff001fee31 = t847;
    *(uint64_t*)0x7fff001fee30 = v8148;

    // 0x140a335c0: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x128eea5fbeb6cbcb;

    // 0x140a335c6: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v8237;

    // 0x140a335d9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x128eea5fbeb6cbcc;

    // 0x140a335df: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8267;

    // 0x140a335ef: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x56aace5989611c0e;

    // 0x140a335f5: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8297;

    // 0x140a335fd: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xc8;
    *(uint8_t*)0x7fff001fed16 = 0x21;
    *(uint8_t*)0x7fff001fed15 = 0x83;
    *(uint8_t*)0x7fff001fed14 = 0x3d;
    *(uint8_t*)0x7fff001fed13 = 0x88;
    *(uint8_t*)0x7fff001fed12 = 0xb4;
    *(uint8_t*)0x7fff001fed11 = 0x7c;
    *(uint64_t*)0x7fff001fed10 = v8310;

    // 0x140a3360e: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x56aace5989611c0d;

    // 0x140a3361b: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v8335;

    // 0x140a33634: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t848;
    *(uint8_t*)0x7fff001fed36 = t849;
    *(uint8_t*)0x7fff001fed35 = t850;
    *(uint8_t*)0x7fff001fed34 = t851;
    *(uint8_t*)0x7fff001fed33 = t852;
    *(uint8_t*)0x7fff001fed32 = t853;
    *(uint8_t*)0x7fff001fed31 = t854;
    *(uint64_t*)0x7fff001fed30 = v8375;

    // 0x140a33640: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t855;
    *(uint8_t*)0x7fff001fedfe = t856;
    *(uint8_t*)0x7fff001fedfd = t857;
    *(uint8_t*)0x7fff001fedfc = t858;
    *(uint8_t*)0x7fff001fedfb = t859;
    *(uint8_t*)0x7fff001fedfa = t860;
    *(uint8_t*)0x7fff001fedf9 = t861;
    *(uint64_t*)0x7fff001fedf8 = v8388;

    // 0x140a33649: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8401;

    // 0x140a3365a: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t862;
    *(uint8_t*)0x7fff001fed1e = t863;
    *(uint8_t*)0x7fff001fed1d = t864;
    *(uint8_t*)0x7fff001fed1c = t865;
    *(uint8_t*)0x7fff001fed1b = t866;
    *(uint8_t*)0x7fff001fed1a = t867;
    *(uint8_t*)0x7fff001fed19 = t868;
    *(uint64_t*)0x7fff001fed18 = v8416;

    // 0x140a33669: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v8429;

    // 0x140a33678: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t869;
    *(uint8_t*)0x7fff001fedee = t870;
    *(uint8_t*)0x7fff001feded = t871;
    *(uint8_t*)0x7fff001fedec = t872;
    *(uint8_t*)0x7fff001fedeb = t873;
    *(uint8_t*)0x7fff001fedea = t874;
    *(uint8_t*)0x7fff001fede9 = t875;
    *(uint64_t*)0x7fff001fede8 = v8442;

    // 0x140a33684: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8455;

    // 0x140a33690: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t876;
    *(uint8_t*)0x7fff001fed56 = t877;
    *(uint8_t*)0x7fff001fed55 = t878;
    *(uint8_t*)0x7fff001fed54 = t879;
    *(uint8_t*)0x7fff001fed53 = t880;
    *(uint8_t*)0x7fff001fed52 = t881;
    *(uint8_t*)0x7fff001fed51 = t882;
    *(uint64_t*)0x7fff001fed50 = v8468;

    // 0x140a3369f: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = t883;
    *(uint8_t*)0x7fff001fec9e = t884;
    *(uint8_t*)0x7fff001fec9d = t885;
    *(uint8_t*)0x7fff001fec9c = t886;
    *(uint8_t*)0x7fff001fec9b = t887;
    *(uint8_t*)0x7fff001fec9a = t888;
    *(uint8_t*)0x7fff001fec99 = t889;
    *(uint64_t*)0x7fff001fec98 = v8481;

    // 0x140a336ae: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t890;
    *(uint8_t*)0x7fff001fedce = t891;
    *(uint8_t*)0x7fff001fedcd = t892;
    *(uint8_t*)0x7fff001fedcc = t893;
    *(uint8_t*)0x7fff001fedcb = t894;
    *(uint8_t*)0x7fff001fedca = t895;
    *(uint8_t*)0x7fff001fedc9 = t896;
    *(uint64_t*)0x7fff001fedc8 = v8494;

    // 0x140a336ba: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t897;
    *(uint8_t*)0x7fff001fedc6 = t898;
    *(uint8_t*)0x7fff001fedc5 = t899;
    *(uint8_t*)0x7fff001fedc4 = t900;
    *(uint8_t*)0x7fff001fedc3 = t901;
    *(uint8_t*)0x7fff001fedc2 = t902;
    *(uint8_t*)0x7fff001fedc1 = t903;
    *(uint64_t*)0x7fff001fedc0 = v8507;

    // 0x140a336c6: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t904;
    *(uint8_t*)0x7fff001fedd6 = t905;
    *(uint8_t*)0x7fff001fedd5 = t906;
    *(uint8_t*)0x7fff001fedd4 = t907;
    *(uint8_t*)0x7fff001fedd3 = t908;
    *(uint8_t*)0x7fff001fedd2 = t909;
    *(uint8_t*)0x7fff001fedd1 = t910;
    *(uint64_t*)0x7fff001fedd0 = v8520;

    // 0x140a336d2: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t911;
    *(uint8_t*)0x7fff001fee0e = t912;
    *(uint8_t*)0x7fff001fee0d = t913;
    *(uint8_t*)0x7fff001fee0c = t914;
    *(uint8_t*)0x7fff001fee0b = t915;
    *(uint8_t*)0x7fff001fee0a = t916;
    *(uint8_t*)0x7fff001fee09 = t917;
    *(uint64_t*)0x7fff001fee08 = v8533;

    // 0x140a336e0: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x7fff001fec97 = t883;
    *(uint8_t*)0x7fff001fec96 = t884;
    *(uint8_t*)0x7fff001fec95 = t885;
    *(uint8_t*)0x7fff001fec94 = t886;
    *(uint8_t*)0x7fff001fec93 = t887;
    *(uint8_t*)0x7fff001fec92 = t888;
    *(uint8_t*)0x7fff001fec91 = t889;
    *(uint64_t*)0x7fff001fec90 = v8481;

    // 0x140a33718: mov qword ptr [r8 + rdi], r14
    *(uint8_t*)0x7fff001fec97 = t918;
    *(uint8_t*)0x7fff001fec96 = t919;
    *(uint8_t*)0x7fff001fec95 = t920;
    *(uint8_t*)0x7fff001fec94 = t921;
    *(uint8_t*)0x7fff001fec93 = t922;
    *(uint8_t*)0x7fff001fec92 = t923;
    *(uint8_t*)0x7fff001fec91 = t924;
    *(uint64_t*)0x7fff001fec90 = v8414;

    // 0x140a3371c: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t918;
    *(uint8_t*)0x7fff001fed2e = t919;
    *(uint8_t*)0x7fff001fed2d = t920;
    *(uint8_t*)0x7fff001fed2c = t921;
    *(uint8_t*)0x7fff001fed2b = t922;
    *(uint8_t*)0x7fff001fed2a = t923;
    *(uint8_t*)0x7fff001fed29 = t924;
    *(uint64_t*)0x7fff001fed28 = v8414;

    // 0x140a33757: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fec97 = t876;
    *(uint8_t*)0x7fff001fec96 = t877;
    *(uint8_t*)0x7fff001fec95 = t878;
    *(uint8_t*)0x7fff001fec94 = t879;
    *(uint8_t*)0x7fff001fec93 = t880;
    *(uint8_t*)0x7fff001fec92 = t881;
    *(uint8_t*)0x7fff001fec91 = t882;
    *(uint64_t*)0x7fff001fec90 = v8468;

    // 0x140a3378f: mov qword ptr [r8 + rdi], rcx
    *(uint64_t*)0x7fff001fec90 = v8401;

    // 0x140a337c7: mov qword ptr [r8 + rdi], r15
    *(uint8_t*)0x7fff001fec97 = t862;
    *(uint8_t*)0x7fff001fec96 = t863;
    *(uint8_t*)0x7fff001fec95 = t864;
    *(uint8_t*)0x7fff001fec94 = t865;
    *(uint8_t*)0x7fff001fec93 = t866;
    *(uint8_t*)0x7fff001fec92 = t867;
    *(uint8_t*)0x7fff001fec91 = t868;
    *(uint64_t*)0x7fff001fec90 = v8416;

    // 0x140a3381f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8908;

    // 0x140a3384d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v8968;

    // 0x140a33884: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xcf;
    *(uint8_t*)0x7fff001fed3e = 0xd2;
    *(uint8_t*)0x7fff001fed3d = 0x7d;
    *(uint8_t*)0x7fff001fed3c = 0x17;
    *(uint8_t*)0x7fff001fed3b = 0x91;
    *(uint8_t*)0x7fff001fed3a = 0x3e;
    *(uint8_t*)0x7fff001fed39 = 0x2e;
    *(uint64_t*)0x7fff001fed38 = v9026;

    // 0x140a338a8: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v9058;

    // 0x140a338da: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v9114;

    // 0x140a338e8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9133;

    // 0x140a33906: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xe08162f344ed54a5;

    // 0x140a3390d: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9178;

    // 0x140a33920: cmp r10, r8
    *(bytes<0>*)<sym> = 0xe08162f344ed54a6;

    // 0x140a3399c: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v9342;

    // 0x140a33a41: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9524;

    // 0x140a33a6f: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v9584;

    // 0x140a33aa0: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v9644;

    // 0x140a33ad1: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v9704;

    // 0x140a33aff: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v9764;

    // 0x140a33b2d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xce;
    *(uint8_t*)0x7fff001fece6 = 0x44;
    *(uint8_t*)0x7fff001fece5 = 0xcf;
    *(uint8_t*)0x7fff001fece4 = 0x52;
    *(uint8_t*)0x7fff001fece3 = 0x20;
    *(uint8_t*)0x7fff001fece2 = 0x21;
    *(uint8_t*)0x7fff001fece1 = 0x8a;
    *(uint64_t*)0x7fff001fece0 = v9824;

    // 0x140a33b5e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x6e;
    *(uint8_t*)0x7fff001fecee = 0x63;
    *(uint8_t*)0x7fff001feced = 0x98;
    *(uint8_t*)0x7fff001fecec = 0x6b;
    *(uint8_t*)0x7fff001feceb = 0xd5;
    *(uint8_t*)0x7fff001fecea = 0xfd;
    *(uint8_t*)0x7fff001fece9 = 0x40;
    *(uint64_t*)0x7fff001fece8 = v9884;

    // 0x140a33b8c: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v8175;

    // 0x140a33b99: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0xb1;
    *(uint8_t*)0x7fff001fecf6 = 0x8d;
    *(uint8_t*)0x7fff001fecf5 = 0xc4;
    *(uint8_t*)0x7fff001fecf4 = 0xaf;
    *(uint8_t*)0x7fff001fecf3 = 0x8e;
    *(uint8_t*)0x7fff001fecf2 = 0xb7;
    *(uint8_t*)0x7fff001fecf1 = 0x8b;
    *(uint64_t*)0x7fff001fecf0 = v9957;

    // 0x140a33bca: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x11;
    *(uint8_t*)0x7fff001feca6 = 0xd3;
    *(uint8_t*)0x7fff001feca5 = 0x7a;
    *(uint8_t*)0x7fff001feca4 = 0xe;
    *(uint8_t*)0x7fff001feca3 = 0xd0;
    *(uint8_t*)0x7fff001feca2 = 0xa0;
    *(uint8_t*)0x7fff001feca1 = 0x40;
    *(uint64_t*)0x7fff001feca0 = v10017;

    // 0x140a33c04: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v8138;

    // 0x140a33cfc: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001fec97 = t925;
    *(uint8_t*)0x7fff001fec96 = t926;
    *(uint8_t*)0x7fff001fec95 = t927;
    *(uint8_t*)0x7fff001fec94 = t928;
    *(uint8_t*)0x7fff001fec93 = t929;
    *(uint8_t*)0x7fff001fec92 = t930;
    *(uint8_t*)0x7fff001fec91 = t931;
    *(uint64_t*)0x7fff001fec90 = v10362;

    // 0x140a33d14: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdad0b29978125b3f;

    // 0x140a33dd6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10609;

    // 0x140a33de7: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10418;

    // 0x140a33e36: mov qword ptr [rcx + rdx], r12
    *(uint8_t*)0x7fff001fec97 = t932;
    *(uint8_t*)0x7fff001fec96 = t933;
    *(uint8_t*)0x7fff001fec95 = t934;
    *(uint8_t*)0x7fff001fec94 = t935;
    *(uint8_t*)0x7fff001fec93 = t936;
    *(uint8_t*)0x7fff001fec92 = t937;
    *(uint8_t*)0x7fff001fec91 = t938;
    *(uint64_t*)0x7fff001fec90 = v10711;

    // 0x140a33e51: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x689784f8fd87afa3;

    // 0x140a33e67: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10767;

    // 0x140a33e97: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x19;
    *(uint8_t*)0x7fff001fecc6 = 0x65;
    *(uint8_t*)0x7fff001fecc5 = 0xd4;
    *(uint8_t*)0x7fff001fecc4 = 0xbe;
    *(uint8_t*)0x7fff001fecc3 = 0xb5;
    *(uint8_t*)0x7fff001fecc2 = 0xb6;
    *(uint8_t*)0x7fff001fecc1 = 0x1e;
    *(uint64_t*)0x7fff001fecc0 = v10836;

    // 0x140a33faf: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xa;
    *(uint8_t*)0x7fff001fed5e = 0xad;
    *(uint8_t*)0x7fff001fed5d = 0x85;
    *(uint8_t*)0x7fff001fed5c = 0x9f;
    *(uint8_t*)0x7fff001fed5b = 0xe7;
    *(uint8_t*)0x7fff001fed5a = 0x47;
    *(uint8_t*)0x7fff001fed59 = 0x37;
    *(uint64_t*)0x7fff001fed58 = v10605;

    // 0x140a33fcb: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11193;

    // 0x140a3400d: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11268;

    // 0x140a3401e: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t939;
    *(uint8_t*)0x7fff001fecce = t940;
    *(uint8_t*)0x7fff001feccd = t941;
    *(uint8_t*)0x7fff001feccc = t942;
    *(uint8_t*)0x7fff001feccb = t943;
    *(uint8_t*)0x7fff001fecca = t944;
    *(uint8_t*)0x7fff001fecc9 = t945;
    *(uint64_t*)0x7fff001fecc8 = v11299;

    // 0x140a34109: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11567;

    // 0x140a34159: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x56a30fc54d118ac2;

    // 0x140a3418b: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11719;

    // 0x140a3419c: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x9e;
    *(uint8_t*)0x7fff001fecd6 = 0x9f;
    *(uint8_t*)0x7fff001fecd5 = 0xef;
    *(uint8_t*)0x7fff001fecd4 = 0xa;
    *(uint8_t*)0x7fff001fecd3 = 0x6c;
    *(uint8_t*)0x7fff001fecd2 = 0x30;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v11748;

    // 0x140a341dd: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xb0;
    *(uint8_t*)0x7fff001fecfe = 0xa1;
    *(uint8_t*)0x7fff001fecfd = 0xbc;
    *(uint8_t*)0x7fff001fecfc = 0x4e;
    *(uint8_t*)0x7fff001fecfb = 0xd9;
    *(uint8_t*)0x7fff001fecfa = 0x62;
    *(uint8_t*)0x7fff001fecf9 = 0x14;
    *(uint64_t*)0x7fff001fecf8 = v11840;

    // 0x140a341ee: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11859;

    // 0x140a34211: lea edi, [rax + 1]
    *(bytes<0>*)<sym> = t946;

    // 0x140a34214: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t947;
    *(uint8_t*)0x7fff001fed06 = t948;
    *(uint8_t*)0x7fff001fed05 = t949;
    *(uint8_t*)0x7fff001fed04 = t950;
    *(uint8_t*)0x7fff001fed03 = t951;
    *(uint8_t*)0x7fff001fed02 = t952;
    *(uint8_t*)0x7fff001fed01 = t953;
    *(uint64_t*)0x7fff001fed00 = v11909;

    // 0x140a3421f: and r8d, edi
    *(bytes<0>*)<sym> = t954;

    // 0x140a3426f: mov ebx, eax
    *(bytes<0>*)<sym> = t955;

    // 0x140a34271: or ebx, r10d
    *(bytes<0>*)<sym> = t956;

    // 0x140a34277: cmp r9, rsi
    *(bytes<0>*)<sym> = t957;

    // 0x140a34281: cmp rdx, rsi
    *(bytes<0>*)<sym> = t958;

    // 0x140a3428b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t959;

    // 0x140a3428e: adc r9d, ebx
    *(bytes<0>*)<sym> = t960;

    // 0x140a34291: add eax, r10d
    *(bytes<0>*)<sym> = t961;

    // 0x140a34294: cmp rdi, rdx
    *(bytes<0>*)<sym> = t962;

    // 0x140a34297: adc eax, r14d
    *(bytes<0>*)<sym> = t963;

    // 0x140a3429a: sub eax, r9d
    *(bytes<0>*)<sym> = t964;

    // 0x140a342b9: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t965;
    *(uint8_t*)0x7fff001fee2e = t966;
    *(uint8_t*)0x7fff001fee2d = t967;
    *(uint8_t*)0x7fff001fee2c = t968;
    *(uint8_t*)0x7fff001fee2b = t969;
    *(uint8_t*)0x7fff001fee2a = t970;
    *(uint8_t*)0x7fff001fee29 = t971;
    *(uint64_t*)0x7fff001fee28 = v12154;

    // 0x140a342c5: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12181;

    // 0x140a342d5: mov ecx, edi
    *(bytes<0>*)<sym> = t972;

    // 0x140a342d7: and ecx, edx
    *(bytes<0>*)<sym> = t973;

    // 0x140a342de: mov eax, edi
    *(bytes<0>*)<sym> = t972;

    // 0x140a342e0: and eax, esi
    *(bytes<0>*)<sym> = t974;

    // 0x140a342e2: add eax, eax
    *(bytes<0>*)<sym> = t975;

    // 0x140a342e4: add esi, edi
    *(bytes<0>*)<sym> = t976;

    // 0x140a342e6: and esi, edx
    *(bytes<0>*)<sym> = t977;

    // 0x140a342e8: neg eax
    *(bytes<0>*)<sym> = t978;

    // 0x140a342ea: lea ebx, [rdi + rax]
    *(bytes<0>*)<sym> = t979;

    // 0x140a342ed: add ebx, 0x4cc6c
    *(bytes<0>*)<sym> = t980;

    // 0x140a342f3: and ebx, edx
    *(bytes<0>*)<sym> = t981;

    // 0x140a342fc: mov r15d, eax
    *(bytes<0>*)<sym> = t982;

    // 0x140a342ff: and r15d, edx
    *(bytes<0>*)<sym> = t983;

    // 0x140a3430c: and edx, 0x902ea
    *(bytes<0>*)<sym> = t984;

    // 0x140a34315: cmp ebx, esi
    *(bytes<0>*)<sym> = t985;

    // 0x140a34330: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001fec97 = t986;
    *(uint8_t*)0x7fff001fec96 = t987;
    *(uint8_t*)0x7fff001fec95 = t988;
    *(uint8_t*)0x7fff001fec94 = t989;
    *(uint8_t*)0x7fff001fec93 = t990;
    *(uint8_t*)0x7fff001fec92 = t991;
    *(uint8_t*)0x7fff001fec91 = t992;
    *(uint64_t*)0x7fff001fec90 = v12337;

    // 0x140a34334: cmp esi, ecx
    *(bytes<0>*)<sym> = t993;

    // 0x140a34336: adc eax, 0x48175
    *(bytes<0>*)<sym> = t994;

    // 0x140a34350: mov qword ptr [rsi + r8], rcx
    *(uint64_t*)0x7fff001fec90 = v12371;

    // 0x140a34356: sub ecx, edx
    *(bytes<0>*)<sym> = t995;

    // 0x140a34358: sub ecx, r10d
    *(bytes<0>*)<sym> = t996;

    // 0x140a34369: and esi, edi
    *(bytes<0>*)<sym> = t997;

    // 0x140a34375: mov r12d, ecx
    *(bytes<0>*)<sym> = t998;

    // 0x140a34378: and r12d, edi
    *(bytes<0>*)<sym> = t999;

    // 0x140a3437f: and r9d, 0x3ef8
    *(bytes<0>*)<sym> = t1000;

    // 0x140a34386: and eax, edi
    *(bytes<0>*)<sym> = t1001;

    // 0x140a3438b: cmp esi, eax
    *(bytes<0>*)<sym> = t1002;

    // 0x140a34391: or edx, r10d
    *(bytes<0>*)<sym> = t1003;

    // 0x140a34394: neg edx
    *(bytes<0>*)<sym> = t1004;

    // 0x140a34398: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t1005;

    // 0x140a343a2: mov esi, edi
    *(bytes<0>*)<sym> = t1006;

    // 0x140a343a4: and esi, r10d
    *(bytes<0>*)<sym> = t1007;

    // 0x140a343a7: or esi, r14d
    *(bytes<0>*)<sym> = t1008;

    // 0x140a343aa: cmp eax, r15d
    *(bytes<0>*)<sym> = t1009;

    // 0x140a343ad: adc ecx, 0x101f7c
    *(bytes<0>*)<sym> = t1010;

    // 0x140a343c1: mov qword ptr [rax + rdx], r8
    *(uint8_t*)0x7fff001fec97 = 0xcf;
    *(uint8_t*)0x7fff001fec96 = 0xd2;
    *(uint8_t*)0x7fff001fec95 = 0x7d;
    *(uint8_t*)0x7fff001fec94 = 0x17;
    *(uint8_t*)0x7fff001fec93 = 0x91;
    *(uint8_t*)0x7fff001fec92 = 0x3e;
    *(uint8_t*)0x7fff001fec91 = 0x2e;
    *(uint64_t*)0x7fff001fec90 = v12369;

    // 0x140a343d5: sub r8d, r9d
    *(bytes<0>*)<sym> = t1011;

    // 0x140a343d8: sub r8d, esi
    *(bytes<0>*)<sym> = t1012;

    // 0x140a343f4: xor eax, r8d
    *(bytes<0>*)<sym> = t1013;

    // 0x140a343fd: and ebx, r8d
    *(bytes<0>*)<sym> = t1014;

    // 0x140a34400: and ecx, r8d
    *(bytes<0>*)<sym> = t1015;

    // 0x140a34403: cmp r12d, ecx
    *(bytes<0>*)<sym> = t1016;

    // 0x140a3440d: cmp ebx, ecx
    *(bytes<0>*)<sym> = t1017;

    // 0x140a34427: mov qword ptr [rax + rbx], r15
    *(uint64_t*)0x7fff001ff068 = v12698;

    // 0x140a34431: or esi, r9d
    *(bytes<0>*)<sym> = t1018;

    // 0x140a34449: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12737;

    // 0x140a34465: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12754;

    // 0x140a3447e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12771;

    // 0x140a34497: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12788;

    // 0x140a344c5: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12811;

    // 0x140a344e1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12828;

    // 0x140a344f0: movzx eax, al
    *(bytes<0>*)<sym> = t1019;
    *(bytes<0>*)<sym> = t1020;

    // 0x140a3453b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12951;

    // 0x140a34587: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t1021;
    *(uint8_t*)0x7fff001fee2e = t1022;
    *(uint8_t*)0x7fff001fee2d = t1023;
    *(uint8_t*)0x7fff001fee2c = t1024;
    *(uint8_t*)0x7fff001fee2b = t1025;
    *(uint8_t*)0x7fff001fee2a = t1026;
    *(uint8_t*)0x7fff001fee29 = t1027;
    *(uint64_t*)0x7fff001fee28 = v13057;

    // 0x140a345c6: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13125;

    // 0x140a345ee: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t1028;
    *(uint8_t*)0x7fff001fed7e = t1029;
    *(uint8_t*)0x7fff001fed7d = t1030;
    *(uint8_t*)0x7fff001fed7c = t1031;
    *(uint8_t*)0x7fff001fed7b = t1032;
    *(uint8_t*)0x7fff001fed7a = t1033;
    *(uint8_t*)0x7fff001fed79 = t1034;
    *(uint64_t*)0x7fff001fed78 = v13181;

    // 0x140a3462e: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13277;

    // 0x140a34642: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13308;

    // 0x140a34692: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13306;

    // 0x140a3469d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13435;

    // 0x140a346d7: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13530;

    // 0x140a34746: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x140a34757: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x140a3476e: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x7;

    // 0x140a34865: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14067;

    // 0x140a34898: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t1035;
    *(uint8_t*)0x7fff001fed4e = t1036;
    *(uint8_t*)0x7fff001fed4d = t1037;
    *(uint8_t*)0x7fff001fed4c = t1038;
    *(uint8_t*)0x7fff001fed4b = t1039;
    *(uint8_t*)0x7fff001fed4a = t1040;
    *(uint8_t*)0x7fff001fed49 = t1041;
    *(uint64_t*)0x7fff001fed48 = v14127;

    // 0x140a348b4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14162;

    // 0x140a34900: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14279;

    // 0x140a34919: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14314;

    // 0x140a34933: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14343;

    // 0x140a34969: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1042;
    *(uint8_t*)0x7fff001fedee = t1043;
    *(uint8_t*)0x7fff001feded = t1044;
    *(uint8_t*)0x7fff001fedec = t1045;
    *(uint8_t*)0x7fff001fedeb = t1046;
    *(uint8_t*)0x7fff001fedea = t1047;
    *(uint8_t*)0x7fff001fede9 = t1048;
    *(uint64_t*)0x7fff001fede8 = v14387;

    // 0x140a3497e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14428;

    // 0x140a34989: mov eax, ecx
    *(bytes<0>*)<sym> = t1049;

    // 0x140a34990: and eax, edx
    *(bytes<0>*)<sym> = t1050;

    // 0x140a34992: mov edi, ecx
    *(bytes<0>*)<sym> = t1049;

    // 0x140a34994: and edi, 0x37d401
    *(bytes<0>*)<sym> = t1051;

    // 0x140a3499a: add edi, edi
    *(bytes<0>*)<sym> = t1052;

    // 0x140a3499c: lea r15d, [rcx - 0x482bff]
    *(bytes<0>*)<sym> = t1053;

    // 0x140a349a3: and r15d, edx
    *(bytes<0>*)<sym> = t1054;

    // 0x140a349a6: neg edi
    *(bytes<0>*)<sym> = t1055;

    // 0x140a349a8: lea r11d, [rcx + rdi]
    *(bytes<0>*)<sym> = t1056;

    // 0x140a349ac: add r11d, 0xffb7d401
    *(bytes<0>*)<sym> = t1057;

    // 0x140a349b3: and r11d, edx
    *(bytes<0>*)<sym> = t1058;

    // 0x140a349bd: mov ebx, edi
    *(bytes<0>*)<sym> = t1059;

    // 0x140a349bf: and ebx, edx
    *(bytes<0>*)<sym> = t1060;

    // 0x140a349ce: and r12d, 0x1c24a1
    *(bytes<0>*)<sym> = t1061;

    // 0x140a349d8: cmp r11d, r15d
    *(bytes<0>*)<sym> = t1062;

    // 0x140a349df: cmp r15d, eax
    *(bytes<0>*)<sym> = t1063;

    // 0x140a349e2: adc edi, 0xe1250
    *(bytes<0>*)<sym> = t1064;

    // 0x140a349ea: sub eax, r12d
    *(bytes<0>*)<sym> = t1065;

    // 0x140a349ed: sub eax, r13d
    *(bytes<0>*)<sym> = t1066;

    // 0x140a349f9: and edx, r10d
    *(bytes<0>*)<sym> = t1067;

    // 0x140a349fc: and edi, r10d
    *(bytes<0>*)<sym> = t1068;

    // 0x140a34a0d: and r10d, 0x1b308
    *(bytes<0>*)<sym> = t1069;

    // 0x140a34a16: cmp edx, edi
    *(bytes<0>*)<sym> = t1070;

    // 0x140a34a1d: add r12d, r13d
    *(bytes<0>*)<sym> = t1071;

    // 0x140a34a23: and eax, r13d
    *(bytes<0>*)<sym> = t1072;

    // 0x140a34a26: or eax, ecx
    *(bytes<0>*)<sym> = t1073;

    // 0x140a34a28: or eax, r10d
    *(bytes<0>*)<sym> = t1074;

    // 0x140a34a2b: cmp edi, ebx
    *(bytes<0>*)<sym> = t1075;

    // 0x140a34a50: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0xb0;
    *(uint8_t*)0x7fff001fee46 = 0xa1;
    *(uint8_t*)0x7fff001fee45 = 0xbc;
    *(uint8_t*)0x7fff001fee44 = 0x4e;
    *(uint8_t*)0x7fff001fee43 = 0xd9;
    *(uint8_t*)0x7fff001fee42 = 0x62;
    *(uint8_t*)0x7fff001fee41 = 0x14;
    *(uint64_t*)0x7fff001fee40 = v14744;

    // 0x140a34a58: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1076;
    *(uint8_t*)0x7fff001fee4e = t1077;
    *(uint8_t*)0x7fff001fee4d = t1078;
    *(uint8_t*)0x7fff001fee4c = t1079;
    *(uint8_t*)0x7fff001fee4b = t1080;
    *(uint8_t*)0x7fff001fee4a = t1081;
    *(uint8_t*)0x7fff001fee49 = t1082;
    *(uint64_t*)0x7fff001fee48 = v14757;

    // 0x140a34a64: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1083;
    *(uint8_t*)0x7fff001fee76 = t1084;
    *(uint8_t*)0x7fff001fee75 = t1085;
    *(uint8_t*)0x7fff001fee74 = t1086;
    *(uint8_t*)0x7fff001fee73 = t1087;
    *(uint8_t*)0x7fff001fee72 = t1088;
    *(uint8_t*)0x7fff001fee71 = t1089;
    *(uint64_t*)0x7fff001fee70 = v14770;

    // 0x140a34a6d: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v14783;

    // 0x140a34a76: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v14796;

    // 0x140a34a7f: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v14809;

    // 0x140a34a87: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t1090;
    *(uint8_t*)0x7fff001fef2e = t1091;
    *(uint8_t*)0x7fff001fef2d = t1092;
    *(uint8_t*)0x7fff001fef2c = t1093;
    *(uint8_t*)0x7fff001fef2b = t1094;
    *(uint8_t*)0x7fff001fef2a = t1095;
    *(uint8_t*)0x7fff001fef29 = t1096;
    *(uint64_t*)0x7fff001fef28 = v13849;

    // 0x140a34a8f: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v14005;

    // 0x140a34a9e: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v14844;

    // 0x140a34aad: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t1097;
    *(uint8_t*)0x7fff001fef46 = t1098;
    *(uint8_t*)0x7fff001fef45 = t1099;
    *(uint8_t*)0x7fff001fef44 = t1100;
    *(uint8_t*)0x7fff001fef43 = t1101;
    *(uint8_t*)0x7fff001fef42 = t1102;
    *(uint8_t*)0x7fff001fef41 = t1103;
    *(uint64_t*)0x7fff001fef40 = v14857;

    // 0x140a34ab9: mov qword ptr [r12 + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v14870;

    // 0x140a34ac5: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef90 = v14883;

    // 0x140a34ad1: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v14896;

    // 0x140a34ade: sub r15d, eax
    *(bytes<0>*)<sym> = t1104;

    // 0x140a34af2: add r15d, 0xffffd984
    *(bytes<0>*)<sym> = t1105;

    // 0x140a34b3a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1106;
    *(uint8_t*)0x7fff001fefb6 = t1107;
    *(uint8_t*)0x7fff001fefb5 = t1108;
    *(uint8_t*)0x7fff001fefb4 = t1109;
    *(uint8_t*)0x7fff001fefb3 = t1110;
    *(uint8_t*)0x7fff001fefb2 = t1111;
    *(uint8_t*)0x7fff001fefb1 = t1112;
    *(uint64_t*)0x7fff001fefb0 = v15047;

    // 0x140a34bf6: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v15259;

    // 0x140a34c42: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v15333;

    // 0x140a34c51: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x49;
    *(uint8_t*)0x7fff001fefe9 = 0xbb;
    *(uint64_t*)0x7fff001fefe8 = v15352;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v15565;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1113;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff177 = v2644;
    *(uint8_t*)0x7fff001ff176 = v2645;
    *(uint8_t*)0x7fff001ff175 = v2646;
    *(uint8_t*)0x7fff001ff174 = v2647;
    *(uint8_t*)0x7fff001ff173 = v2648;
    *(uint8_t*)0x7fff001ff172 = v2649;
    *(uint8_t*)0x7fff001ff171 = v2650;
    *(uint8_t*)0x7fff001ff170 = v2651;
    *(uint8_t*)0x7fff001ff16f = v15056;
    *(uint8_t*)0x7fff001ff16e = v15057;
    *(uint8_t*)0x7fff001ff16d = v15058;
    *(uint8_t*)0x7fff001ff16c = v15059;
    *(uint8_t*)0x7fff001ff16b = v15060;
    *(uint8_t*)0x7fff001ff16a = v15061;
    *(uint8_t*)0x7fff001ff169 = v15062;
    *(uint128_t*)0x7fff001ff168 = v15651;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1114;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff107 = v7543;
    *(uint8_t*)0x7fff001ff106 = v7544;
    *(uint8_t*)0x7fff001ff105 = v7545;
    *(uint8_t*)0x7fff001ff104 = v7546;
    *(uint8_t*)0x7fff001ff103 = v7547;
    *(uint8_t*)0x7fff001ff102 = v7548;
    *(uint8_t*)0x7fff001ff101 = v7549;
    *(uint8_t*)0x7fff001ff100 = v7550;
    *(uint8_t*)0x7fff001ff0ff = v14860;
    *(uint8_t*)0x7fff001ff0fe = v14861;
    *(uint8_t*)0x7fff001ff0fd = v14862;
    *(uint8_t*)0x7fff001ff0fc = v14863;
    *(uint8_t*)0x7fff001ff0fb = v14864;
    *(uint8_t*)0x7fff001ff0fa = v14865;
    *(uint8_t*)0x7fff001ff0f9 = v14866;
    *(uint128_t*)0x7fff001ff0f8 = v15862;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1115;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v14823;
    *(uint8_t*)0x7fff001ff0e6 = v14824;
    *(uint8_t*)0x7fff001ff0e5 = v14825;
    *(uint8_t*)0x7fff001ff0e4 = v14826;
    *(uint8_t*)0x7fff001ff0e3 = v14827;
    *(uint8_t*)0x7fff001ff0e2 = v14828;
    *(uint8_t*)0x7fff001ff0e1 = v14829;
    *(uint8_t*)0x7fff001ff0df = v2431;
    *(uint8_t*)0x7fff001ff0de = v2432;
    *(uint8_t*)0x7fff001ff0dd = v2433;
    *(uint8_t*)0x7fff001ff0dc = v2434;
    *(uint8_t*)0x7fff001ff0db = v2435;
    *(uint8_t*)0x7fff001ff0da = v2436;
    *(uint8_t*)0x7fff001ff0d9 = v2437;
    *(uint128_t*)0x7fff001ff0d8 = v15923;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x1;
    *(uint8_t*)0x7fff001ff0bb = 0x40;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x3d;
    *(uint128_t*)0x7fff001ff0b8 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x7f;
    *(uint8_t*)0x7fff001ff0a4 = 0xff;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x1f;
    *(uint8_t*)0x7fff001ff0a1 = 0xf0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x2;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1116;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2143;
    *(uint8_t*)0x7fff001ff036 = v2144;
    *(uint8_t*)0x7fff001ff035 = v2145;
    *(uint8_t*)0x7fff001ff034 = v2146;
    *(uint8_t*)0x7fff001ff033 = v2147;
    *(uint8_t*)0x7fff001ff032 = v2148;
    *(uint8_t*)0x7fff001ff031 = v2149;
    *(uint8_t*)0x7fff001ff030 = v2150;
    *(uint8_t*)0x7fff001ff02f = v14773;
    *(uint8_t*)0x7fff001ff02e = v14774;
    *(uint8_t*)0x7fff001ff02d = v14775;
    *(uint8_t*)0x7fff001ff02c = v14776;
    *(uint8_t*)0x7fff001ff02b = v14777;
    *(uint8_t*)0x7fff001ff02a = v14778;
    *(uint8_t*)0x7fff001ff029 = v14779;
    *(uint128_t*)0x7fff001ff028 = v16254;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1117;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v14760;
    *(uint8_t*)0x7fff001ff006 = v14761;
    *(uint8_t*)0x7fff001ff005 = v14762;
    *(uint8_t*)0x7fff001ff004 = v14763;
    *(uint8_t*)0x7fff001ff003 = v14764;
    *(uint8_t*)0x7fff001ff002 = v14765;
    *(uint8_t*)0x7fff001ff001 = v14766;
    *(uint8_t*)0x7fff001fefff = v14747;
    *(uint8_t*)0x7fff001feffe = v14748;
    *(uint8_t*)0x7fff001feffd = v14749;
    *(uint8_t*)0x7fff001feffc = v14750;
    *(uint8_t*)0x7fff001feffb = v14751;
    *(uint8_t*)0x7fff001feffa = v14752;
    *(uint8_t*)0x7fff001feff9 = v14753;
    *(uint128_t*)0x7fff001feff8 = v16345;

    // 0x142b8d6f3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feff8 = v16400;

    // 0x142b8d701: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff19f = 0xf2;
    *(uint8_t*)0x7fff001ff19e = 0xd1;
    *(uint8_t*)0x7fff001ff19d = 0xb7;
    *(uint8_t*)0x7fff001ff19c = 0xf7;
    *(uint8_t*)0x7fff001ff19b = 0x2b;
    *(uint8_t*)0x7fff001ff19a = 0x46;
    *(uint8_t*)0x7fff001ff199 = 0xac;
    *(uint64_t*)0x7fff001ff198 = v16419;

    // 0x142b8d713: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff1a7 = 0xee;
    *(uint8_t*)0x7fff001ff1a6 = 0x78;
    *(uint8_t*)0x7fff001ff1a5 = 0x53;
    *(uint8_t*)0x7fff001ff1a4 = 0xa3;
    *(uint8_t*)0x7fff001ff1a3 = 0x4c;
    *(uint8_t*)0x7fff001ff1a2 = 0xb9;
    *(uint8_t*)0x7fff001ff1a1 = 0xf9;
    *(uint64_t*)0x7fff001ff1a0 = v16432;

    // 0x142b8d728: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001ff1af = 0x3a;
    *(uint8_t*)0x7fff001ff1ae = 0xb4;
    *(uint8_t*)0x7fff001ff1ad = 0x67;
    *(uint8_t*)0x7fff001ff1ac = 0xc6;
    *(uint8_t*)0x7fff001ff1ab = 0xd8;
    *(uint8_t*)0x7fff001ff1aa = 0xae;
    *(uint8_t*)0x7fff001ff1a9 = 0xd8;
    *(uint64_t*)0x7fff001ff1a8 = v16447;

    // 0x1410680d8: push rbp
    *(uint8_t*)0x7fff001fefe7 = t1118;
    *(uint8_t*)0x7fff001fefe6 = t1119;
    *(uint8_t*)0x7fff001fefe5 = t1120;
    *(uint8_t*)0x7fff001fefe4 = t1121;
    *(uint8_t*)0x7fff001fefe3 = t1122;
    *(uint8_t*)0x7fff001fefe2 = t1123;
    *(uint8_t*)0x7fff001fefe1 = t1124;
    *(uint64_t*)0x7fff001fefe0 = v15561;

    // 0x1410680eb: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fefc8 = v16508;

    // 0x1410680f7: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x3d;
    *(uint64_t*)0x7fff001fef68 = v16521;

    // 0x14106811c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe484f97d70798140;

    // 0x141068122: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fefb8 = 0x0;

    // 0x141068131: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf0edd87e07f14e04;

    // 0x141068138: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fefa0 = 0x0;

    // 0x141068145: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf0edd87e07f14e03;

    // 0x14106814b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fefdf = 0x1;

    // 0x14106817a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fefb0 = v16620;

    // 0x1410681b7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x729242892f81af7a;

    // 0x1410681c0: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fefa8 = v16751;

    // 0x1410681d4: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fef9f = 0x3a;
    *(uint8_t*)0x7fff001fef9e = 0xb4;
    *(uint8_t*)0x7fff001fef9d = 0x67;
    *(uint8_t*)0x7fff001fef9c = 0xc6;
    *(uint8_t*)0x7fff001fef9b = 0xd8;
    *(uint8_t*)0x7fff001fef9a = 0xae;
    *(uint8_t*)0x7fff001fef99 = 0xd8;
    *(uint64_t*)0x7fff001fef98 = v16534;

    // 0x141068223: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fefd0 = v16866;

    // 0x141068241: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v16888;

    // 0x141068256: cmp rax, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106825c: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141068262: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xef;
    *(uint64_t*)0x7fff001fef20 = v16897;

    // 0x14106826c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fef77 = 0xb1;
    *(uint8_t*)0x7fff001fef76 = 0x2f;
    *(uint8_t*)0x7fff001fef75 = 0xb;
    *(uint8_t*)0x7fff001fef74 = 0xe4;
    *(uint8_t*)0x7fff001fef73 = 0x52;
    *(uint8_t*)0x7fff001fef72 = 0x80;
    *(uint8_t*)0x7fff001fef71 = 0x9c;
    *(uint64_t*)0x7fff001fef70 = v16984;

    // 0x141068274: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fef37 = t1125;
    *(uint8_t*)0x7fff001fef36 = t1126;
    *(uint8_t*)0x7fff001fef35 = t1127;
    *(uint8_t*)0x7fff001fef34 = t1128;
    *(uint8_t*)0x7fff001fef33 = t1129;
    *(uint8_t*)0x7fff001fef32 = t1130;
    *(uint8_t*)0x7fff001fef31 = t1131;
    *(uint64_t*)0x7fff001fef30 = v16997;

    // 0x14106827f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fef1f = t1132;
    *(uint8_t*)0x7fff001fef1e = t1133;
    *(uint8_t*)0x7fff001fef1d = t1134;
    *(uint8_t*)0x7fff001fef1c = t1135;
    *(uint8_t*)0x7fff001fef1b = t1136;
    *(uint8_t*)0x7fff001fef1a = t1137;
    *(uint8_t*)0x7fff001fef19 = t1138;
    *(uint64_t*)0x7fff001fef18 = v17010;

    // 0x14106828a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v17023;

    // 0x141068295: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fef17 = t1139;
    *(uint8_t*)0x7fff001fef16 = t1140;
    *(uint8_t*)0x7fff001fef15 = t1141;
    *(uint8_t*)0x7fff001fef14 = t1142;
    *(uint8_t*)0x7fff001fef13 = t1143;
    *(uint8_t*)0x7fff001fef12 = t1144;
    *(uint8_t*)0x7fff001fef11 = t1145;
    *(uint64_t*)0x7fff001fef10 = v17036;

    // 0x1410682a3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v17049;

    // 0x1410682b8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fef87 = t1146;
    *(uint8_t*)0x7fff001fef86 = t1147;
    *(uint8_t*)0x7fff001fef85 = t1148;
    *(uint8_t*)0x7fff001fef84 = t1149;
    *(uint8_t*)0x7fff001fef83 = t1150;
    *(uint8_t*)0x7fff001fef82 = t1151;
    *(uint8_t*)0x7fff001fef81 = t1152;
    *(uint64_t*)0x7fff001fef80 = v17064;

    // 0x1410682ca: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v17079;

    // 0x1410682d8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v17092;

    // 0x1410682e6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001feeef = t1153;
    *(uint8_t*)0x7fff001feeee = t1154;
    *(uint8_t*)0x7fff001feeed = t1155;
    *(uint8_t*)0x7fff001feeec = t1156;
    *(uint8_t*)0x7fff001feeeb = t1157;
    *(uint8_t*)0x7fff001feeea = t1158;
    *(uint8_t*)0x7fff001feee9 = t1159;
    *(uint64_t*)0x7fff001feee8 = v17105;

    // 0x1410682f4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v17118;

    // 0x141068302: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001feee7 = 0xf2;
    *(uint8_t*)0x7fff001feee6 = 0xd1;
    *(uint8_t*)0x7fff001feee5 = 0xb7;
    *(uint8_t*)0x7fff001feee4 = 0xf7;
    *(uint8_t*)0x7fff001feee3 = 0x2b;
    *(uint8_t*)0x7fff001feee2 = 0x46;
    *(uint8_t*)0x7fff001feee1 = 0xac;
    *(uint64_t*)0x7fff001feee0 = v17131;

    // 0x14106830f: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fefc0 = 0x4cb9f94c;

    // 0x141068320: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v17155;

    // 0x141068339: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x69;
    *(uint64_t*)0x7fff001fef00 = v17194;

    // 0x14106834e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v17214;

    // 0x141068355: mov qword ptr [r9 + r10], rdi
    *(uint64_t*)0x7fff001feed0 = v17194;

    // 0x1410683b2: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x2000000001;

    // 0x1410683bb: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1410683c8: mov qword ptr [rcx + r10], rax
    *(uint64_t*)0x7fff001feed0 = v17358;

    // 0x141068428: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fefd0 = v17476;

    // 0x14106846e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fef47 = 0xa7;
    *(uint8_t*)0x7fff001fef46 = 0x43;
    *(uint8_t*)0x7fff001fef45 = 0x82;
    *(uint8_t*)0x7fff001fef44 = 0x8c;
    *(uint8_t*)0x7fff001fef43 = 0xb3;
    *(uint8_t*)0x7fff001fef42 = 0x77;
    *(uint8_t*)0x7fff001fef41 = 0xb6;
    *(uint64_t*)0x7fff001fef40 = v17553;

    // 0x141068526: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v17077;

    // 0x14106859c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe3f4ae435b39ec95;

    // 0x14106863c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fef57 = 0x79;
    *(uint8_t*)0x7fff001fef56 = 0xf;
    *(uint8_t*)0x7fff001fef55 = 0x49;
    *(uint8_t*)0x7fff001fef54 = 0x74;
    *(uint8_t*)0x7fff001fef53 = 0x5a;
    *(uint8_t*)0x7fff001fef52 = 0xae;
    *(uint8_t*)0x7fff001fef51 = 0x8b;
    *(uint64_t*)0x7fff001fef50 = v18091;

    // 0x14106865d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fef4f = 0xf;
    *(uint8_t*)0x7fff001fef4e = 0x14;
    *(uint8_t*)0x7fff001fef4d = 0xfe;
    *(uint8_t*)0x7fff001fef4c = 0x42;
    *(uint8_t*)0x7fff001fef4b = 0x2b;
    *(uint8_t*)0x7fff001fef4a = 0x68;
    *(uint8_t*)0x7fff001fef49 = 0x97;
    *(uint64_t*)0x7fff001fef48 = v18131;

    // 0x1410686a6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fef5f = 0xd6;
    *(uint8_t*)0x7fff001fef5e = 0x1c;
    *(uint8_t*)0x7fff001fef5d = 0x42;
    *(uint8_t*)0x7fff001fef5c = 0x75;
    *(uint8_t*)0x7fff001fef5b = 0x69;
    *(uint8_t*)0x7fff001fef5a = 0xd3;
    *(uint8_t*)0x7fff001fef59 = 0x39;
    *(uint64_t*)0x7fff001fef58 = v18213;

    // 0x1410686b5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18237;

    // 0x14106870d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v18344;

    // 0x141068825: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v18690;

    // 0x141068848: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v18738;

    // 0x14106895e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v19048;

    // 0x141068973: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v19079;

    // 0x1410689bd: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001feed7 = 0xa7;
    *(uint8_t*)0x7fff001feed6 = 0x43;
    *(uint8_t*)0x7fff001feed5 = 0x82;
    *(uint8_t*)0x7fff001feed4 = 0x8c;
    *(uint8_t*)0x7fff001feed3 = 0xb3;
    *(uint8_t*)0x7fff001feed2 = 0x77;
    *(uint8_t*)0x7fff001feed1 = 0xb6;
    *(uint64_t*)0x7fff001feed0 = v19156;

    // 0x141068a08: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v19169;

    // 0x141068a12: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fefaf = 0xed;
    *(uint8_t*)0x7fff001fefae = 0x37;
    *(uint8_t*)0x7fff001fefad = 0x82;
    *(uint8_t*)0x7fff001fefac = 0xda;
    *(uint8_t*)0x7fff001fefab = 0x6;
    *(uint8_t*)0x7fff001fefaa = 0x1a;
    *(uint8_t*)0x7fff001fefa9 = 0x91;
    *(uint64_t*)0x7fff001fefa8 = v19295;

    // 0x141068add: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141068ae7: cmp r10, r15
    *(bytes<0>*)<sym> = v19525;

    // 0x141068af1: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fefff = 0xed;
    *(uint8_t*)0x7fff001feffe = 0x37;
    *(uint8_t*)0x7fff001feffd = 0x82;
    *(uint8_t*)0x7fff001feffc = 0xda;
    *(uint8_t*)0x7fff001feffb = 0x6;
    *(uint8_t*)0x7fff001feffa = 0x1a;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = v19303;

    // 0x141068af8: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001ff007 = t1160;
    *(uint8_t*)0x7fff001ff006 = t1161;
    *(uint8_t*)0x7fff001ff005 = t1162;
    *(uint8_t*)0x7fff001ff004 = t1163;
    *(uint8_t*)0x7fff001ff003 = t1164;
    *(uint8_t*)0x7fff001ff002 = t1165;
    *(uint8_t*)0x7fff001ff001 = t1166;
    *(uint64_t*)0x7fff001ff000 = v19458;

    // 0x141068b75: mov qword ptr [rdi + 0x30], r11
    *(uint8_t*)0x7fff001ff02f = t1167;
    *(uint8_t*)0x7fff001ff02e = t1168;
    *(uint8_t*)0x7fff001ff02d = t1169;
    *(uint8_t*)0x7fff001ff02c = t1170;
    *(uint8_t*)0x7fff001ff02b = t1171;
    *(uint8_t*)0x7fff001ff02a = t1172;
    *(uint8_t*)0x7fff001ff029 = t1173;
    *(uint64_t*)0x7fff001ff028 = v19786;

    // 0x141068b98: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfffffc0000000002;

    // 0x141068ba8: cmp r15, r10
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141068c06: mov qword ptr [rdi + 0xe8], r8
    *(uint8_t*)0x7fff001ff0e7 = t1174;
    *(uint8_t*)0x7fff001ff0e6 = t1175;
    *(uint8_t*)0x7fff001ff0e5 = t1176;
    *(uint8_t*)0x7fff001ff0e4 = t1177;
    *(uint8_t*)0x7fff001ff0e3 = t1178;
    *(uint8_t*)0x7fff001ff0e2 = t1179;
    *(uint8_t*)0x7fff001ff0e1 = t1180;
    *(uint64_t*)0x7fff001ff0e0 = v19983;

    // 0x141068c76: mov qword ptr [r15 + 0xf0], r10
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v20116;

    // 0x141068ccf: mov qword ptr [r13 + 0x100], rsi
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v20230;

    // 0x141068d78: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001ff16f = t1181;
    *(uint8_t*)0x7fff001ff16e = t1182;
    *(uint8_t*)0x7fff001ff16d = t1183;
    *(uint8_t*)0x7fff001ff16c = t1184;
    *(uint8_t*)0x7fff001ff16b = t1185;
    *(uint8_t*)0x7fff001ff16a = t1186;
    *(uint8_t*)0x7fff001ff169 = t1187;
    *(uint64_t*)0x7fff001ff168 = v20425;

    // 0x141068dd1: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001ff197 = 0x4b;
    *(uint8_t*)0x7fff001ff196 = 0x22;
    *(uint8_t*)0x7fff001ff195 = 0x2a;
    *(uint8_t*)0x7fff001ff194 = 0x54;
    *(uint8_t*)0x7fff001ff193 = 0xa2;
    *(uint8_t*)0x7fff001ff192 = 0x7;
    *(uint8_t*)0x7fff001ff191 = 0x11;
    *(uint64_t*)0x7fff001ff190 = v20512;

    // 0x1403a3d52: call 0x14038d18e
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x1;
    *(uint8_t*)0x7fff001feff3 = 0x40;
    *(uint8_t*)0x7fff001feff2 = 0x3a;
    *(uint8_t*)0x7fff001feff1 = 0x3d;
    *(uint64_t*)0x7fff001feff0 = 0x1403a3d57;
```
