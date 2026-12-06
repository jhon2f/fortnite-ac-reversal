# Devirtualized pseudocode — chain driver_1404177d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404177d4` |
| seed | `0xfb316c3b06eaa59b` |
| insns_emulated | `4000` |
| expected_insns | `1380` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x815bcb6e7c3838a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1292 |
| raw mem_writes | 6413 |
| stmts after lifting | 2669 |
| constant-only writes before fold | 1262 |
| constant-only writes after fold  | 1262 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 708 |
| CSE duplicate RHS avoided | 98 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x815bcb6e7c3824a4
   rcx = 0x140334340
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x815bcb6e7c3838a2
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
  t173 = zext<?>(v6327)
  t174 = (v6339 ^ v6337)
  t175 = (v6341 * v6337)
  t176 = (v6352 >> 0x3c)
  t177 = (v6361 >> 0x20)
  t178 = (v6363 >> (zext<64>(extract<7:0>(v6354)) & 0x3f))
  t179 = (v6370 ^ v6348)
  t180 = (v6377 * v6337)
  t181 = (v6384 ^ v6104)
  t182 = (v6388 - v6038)
  t183 = (v6395 - v6312)
  t184 = (v6411 + v6403)
  t185 = (v6413 * v6335)
  t186 = (v6038 + v6312)
  t187 = (v6708 + v6693)
  t188 = (v6718 - v6710)
  t189 = (v6780 - v6772)
  t190 = (v6038 + v2792)
  t191 = (v6790 + v6312)
  t192 = (v6798 + v6693)
  t193 = (v6822 + v6814)
  t194 = (v6977 - v6938)
  t195 = (v6987 * v6989)
  t196 = (v6967 - v6991)
  t197 = (v7003 + v6995)
  t198 = (v6991 + v7015)
  t199 = (v6979 - v7019)
  t200 = (v7019 + v6938)
  t201 = (v6991 + v6938)
  t202 = (v7037 + v7015)
  t203 = (v7021 * v6691)
  t204 = (v7029 + v7053)
  t205 = (v7045 + v7053)
  t206 = concat(0x0, (((v4196 == 1) ? 0x1 : 0x0) & v4129))
  t207 = concat(extract<63:8>(v3566), (((v3783 == 1) ? 0x1 : 0x0) & v3889))
  t208 = concat(extract<63:8>(v3566), ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))
  t209 = zext<?>(v7139)
  t210 = concat(0x0, ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0))))
  t211 = concat(extract<63:8>(v7149), (extract<7:0>((v7132 + v7088)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))))
  t212 = (v7116 - v7078)
  t213 = -(v7078)
  t214 = concat(extract<63:8>(v3566), (((~(v7189) & ~(v7193)) == 1) ? 0x1 : 0x0))
  t215 = concat(extract<63:8>(v3566), ((((~(v7189) & ~(v7193)) == 1) ? 0x1 : 0x0) - zext<?>(v7199)))
  t216 = concat(extract<63:8>(v3566), (((((~(v7189) & ~(v7193)) == 1) ? 0x1 : 0x0) - zext<?>(v7199)) << 0x5))
  t217 = concat(extract<63:8>(v7149), ((extract<7:0>((v7132 + v7088)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))) & 0x1f))
  t218 = concat(extract<63:8>(v7149), (((extract<7:0>((v7132 + v7088)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v7189) & ~(v7193)) == 1) ? 0x1 : 0x0) - zext<?>(v7199)) << 0x5)))
  t219 = (v7236 & v7234)
  t220 = zext<?>(v7246)
  t221 = (v7247 | v7238)
  t222 = (v7256 * v7249)
  t223 = (v7262 + v7258)
  t224 = (v7303 - v7305)
  t225 = (v7315 * v7307)
  t226 = (v7305 + v7317)
  t227 = (v7323 - v7330)
  t228 = (v7346 + v7338)
  t229 = (v7317 + v7356)
  t230 = (v7307 - v7360)
  t231 = (v7356 + v7330)
  t232 = (v7386 * v7057)
  t233 = zext<?>(v7394)
  t234 = zext<?>(v7397)
  t235 = zext<?>(v7405)
  t236 = zext<?>(v7408)
  t237 = zext<?>(v7416)
  t238 = zext<?>(v7425)
  t239 = zext<?>(v7428)
  t240 = zext<?>(v7436)
  t241 = zext<?>(v7445)
  t242 = zext<?>(v7448)
  t243 = zext<?>(v7457)
  t244 = (v7465 >> 0x1c)
  t245 = zext<?>(v7474)
  t246 = zext<?>(v7477)
  t247 = (v7485 >> 0x1b)
  t248 = zext<?>(v7494)
  t249 = concat(0x0, (((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v7527)
  t251 = zext<?>(v7538)
  t252 = zext<?>(v7547)
  t253 = (v7548 << 0x1c)
  t254 = (v7458 | v7558)
  t255 = zext<?>(v7572)
  t256 = (v7580 >> 0x38)
  t257 = (v7301 >> 0x37)
  t258 = concat(extract<63:8>(v7589), (extract<7:0>(v7589) & 0xfe))
  t259 = zext<?>(v7603)
  t260 = zext<?>(v7611)
  t261 = zext<?>(v7620)
  t262 = concat(extract<63:8>(v7621), ((v7634 == 1) ? 0x1 : 0x0))
  t263 = concat(0x0, ((((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0) & ((v7634 == 1) ? 0x1 : 0x0)))
  t264 = concat(extract<63:8>(v7573), (((~(v7647) & ~(v7651)) == 1) ? 0x1 : 0x0))
  t265 = concat(extract<63:8>(v7573), ((((~(v7647) & ~(v7651)) == 1) ? 0x1 : 0x0) | ((((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0) & ((v7634 == 1) ? 0x1 : 0x0))))
  t266 = concat(extract<63:8>(v7573), (((((~(v7647) & ~(v7651)) == 1) ? 0x1 : 0x0) | ((((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0) & ((v7634 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7589) & 0xfe)))
  t267 = concat(extract<63:8>(v7582), (extract<7:0>(v7582) + zext<?>(v7671)))
  t268 = concat(extract<63:8>(v7582), ((extract<7:0>(v7582) + zext<?>(v7671)) - (((((~(v7647) & ~(v7651)) == 1) ? 0x1 : 0x0) | ((((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0) & ((v7634 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7589) & 0xfe))))
  t269 = concat(extract<63:8>(v7582), (((extract<7:0>(v7582) + zext<?>(v7671)) - (((((~(v7647) & ~(v7651)) == 1) ? 0x1 : 0x0) | ((((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0) & ((v7634 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7589) & 0xfe))) + 0x7f))
  t270 = zext<?>(v7702)
  t271 = (v7703 << 0x38)
  t272 = (v7565 & v7712)
  t273 = (v7714 | v7705)
  t274 = (v7739 - v7384)
  t275 = (v7741 - v7388)
  t276 = (v7368 - v7388)
  t277 = (v7384 + v7388)
  t278 = zext<?>(v7833)
  t279 = zext<?>(v7841)
  t280 = zext<?>(v7855)
  t281 = zext<?>(v7886)
  t282 = zext<?>(v7894)
  t283 = (v7920 >> 0x17)
  t284 = zext<?>(v7931)
  t285 = zext<?>(v7934)
  t286 = concat(0x0, (((~(v7951) & ~(v7955)) == 1) ? 0x1 : 0x0))
  t287 = concat(0x0, (((~(v7968) & ~(v7972)) == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v7976)
  t289 = zext<?>(v7987)
  t290 = zext<?>(v7995)
  t291 = zext<?>(v8004)
  t292 = zext<?>(v8013)
  t293 = (v8005 << 0x17)
  t294 = (v7895 | v8021)
  t295 = (v8035 >> 0x2e)
  t296 = zext<?>(v8057)
  t297 = concat(0x0, (((~(v8074) & ~(v8078)) == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v8082)
  t299 = concat(0x0, ((v8103 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v8107)
  t301 = zext<?>(v8115)
  t302 = concat(0x0, (((~(v8132) & ~(v8136)) == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v8140)
  t304 = zext<?>(v8149)
  t305 = concat(0x0, ((v8170 == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v8174)
  t307 = zext<?>(v8182)
  t308 = zext<?>(v8190)
  t309 = zext<?>(v8199)
  t310 = zext<?>(v8208)
  t311 = zext<?>(v8217)
  t312 = (v8226 & v8028)
  t313 = (v8218 << 0x2e)
  t314 = (v8228 | v8235)
  t315 = (v8280 | v5877)
  t316 = (v8287 | v8260)
  t317 = (v8037 - v8242)
  t318 = (v8294 * v8303)
  t319 = (v8319 - v8242)
  t320 = (v8326 - v8315)
  t321 = (v8342 + v8334)
  t322 = (v8303 - v8315)
  t323 = (v8315 + v8242)
  t324 = (v8403 - v8405)
  t325 = (v8442 + v8405)
  t326 = zext<?>(v8521)
  t327 = zext<?>(v8531)
  t328 = (v8557 >> 0x1e)
  t329 = zext<?>(v8566)
  t330 = zext<?>(v8569)
  t331 = concat(0x0, (((~(v8586) & ~(v8590)) == 1) ? 0x1 : 0x0))
  t332 = concat(0x0, (((~(v8605) & ~(v8609)) == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v8613)
  t334 = zext<?>(v8624)
  t335 = zext<?>(v8632)
  t336 = zext<?>(v8641)
  t337 = zext<?>(v8650)
  t338 = (v8642 << 0x1e)
  t339 = (v8532 | v8658)
  t340 = (v8681 >> 0x3c)
  t341 = concat(0x0, (0x2 | extract<7:0>(v8683)))
  t342 = concat(0x3b0a19, (((~(v8701) & ~(v8705)) == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v8709)
  t344 = concat(extract<63:8>(v8710), ((v8723 == 1) ? 0x1 : 0x0))
  t345 = concat(0x0, ((((~(v8586) & ~(v8590)) == 1) ? 0x1 : 0x0) & ((v8723 == 1) ? 0x1 : 0x0)))
  t346 = concat(0x0, (((((~(v8586) & ~(v8590)) == 1) ? 0x1 : 0x0) & ((v8723 == 1) ? 0x1 : 0x0)) | (((~(v8701) & ~(v8705)) == 1) ? 0x1 : 0x0)))
  t347 = concat(extract<63:8>(v8710), (((~(v8743) & ~(v8747)) == 1) ? 0x1 : 0x0))
  t348 = zext<?>(v8751)
  t349 = zext<?>(v8760)
  t350 = concat(extract<63:8>(v8625), ((v8774 == 1) ? 0x1 : 0x0))
  t351 = concat(0x0, (0x2 + extract<7:0>(v8683)))
  t352 = concat(0x0, ((0x2 + extract<7:0>(v8683)) + (((((~(v8586) & ~(v8590)) == 1) ? 0x1 : 0x0) & ((v8723 == 1) ? 0x1 : 0x0)) | (((~(v8701) & ~(v8705)) == 1) ? 0x1 : 0x0))))
  t353 = concat(0x0, ((((~(v8605) & ~(v8609)) == 1) ? 0x1 : 0x0) & ((v8774 == 1) ? 0x1 : 0x0)))
  t354 = concat(0x0, (((((~(v8605) & ~(v8609)) == 1) ? 0x1 : 0x0) & ((v8774 == 1) ? 0x1 : 0x0)) | (((~(v8743) & ~(v8747)) == 1) ? 0x1 : 0x0)))
  t355 = concat(0x0, ((((((~(v8605) & ~(v8609)) == 1) ? 0x1 : 0x0) & ((v8774 == 1) ? 0x1 : 0x0)) | (((~(v8743) & ~(v8747)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v8683))))
  t356 = concat(0x0, (((0x2 + extract<7:0>(v8683)) + (((((~(v8586) & ~(v8590)) == 1) ? 0x1 : 0x0) & ((v8723 == 1) ? 0x1 : 0x0)) | (((~(v8701) & ~(v8705)) == 1) ? 0x1 : 0x0))) - ((((((~(v8605) & ~(v8609)) == 1) ? 0x1 : 0x0) & ((v8774 == 1) ? 0x1 : 0x0)) | (((~(v8743) & ~(v8747)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v8683)))))
  t357 = (v8824 & v8665)
  t358 = zext<?>(v8834)
  t359 = (v8835 << 0x3c)
  t360 = (v8826 | v8837)
  t361 = (v8242 - v8844)
  t362 = (v8859 + v8844)
  t363 = (v8871 | v6299)
  t364 = (v8873 | v5877)
  t365 = (v8887 - v8863)
  t366 = (v8880 * v8889)
  t367 = (v9212 - v8863)
  t368 = (v8863 + v8897)
  t369 = (v9236 - v8897)
  t370 = (v9254 - v8897)
  t371 = (v9324 * v9313)
  t372 = (v9332 + v9322)
  t373 = (v9348 - v9336)
  t374 = (v9365 + v9355)
  t375 = concat(extract<63:8>(v9375), (v4090 & v3889))
  t376 = zext<?>(v9396)
  t377 = (v9397 | v9388)
  t378 = (v9406 * v9399)
  t379 = (v9408 - v9363)
  t380 = (v9465 - v9463)
  t381 = (v9477 + v9463)
  t382 = (v9500 - v9502)
  t383 = (v9512 + v9502)
  t384 = (v9463 - v9544)
  t385 = (v9554 * v9556)
  t386 = (v9562 - v9558)
  t387 = (v9578 + v9570)
  t388 = (v9590 + v9558)
  t389 = (v9602 - v9594)
  t390 = (v9612 * v9614)
  t391 = (v9594 + v9616)
  t392 = (v9604 - v9616)
  t393 = (v9636 + v9620)
  t394 = -(v9620)
  t395 = (v9701 - v9703)
  t396 = (v9703 + v2792)
  t397 = (v9723 + v9721)
  t398 = (v9787 * v9556)
  t399 = (v9781 - v9789)
  t400 = (v9801 + v9793)
  t401 = (v9793 - v9811)
  t402 = (v9823 + v9815)
  t403 = (v9825 * v9614)
  t404 = (v9815 - v9833)
  t405 = (v9845 + v9837)
  t406 = (v9859 + v9785)
  t407 = (v9879 + v9789)
  t408 = (v9887 + v9811)
  t409 = (v9895 + v9833)
  t410 = (v9927 + v9919)
  t411 = (v9929 + v6907)
  t412 = extract<63:56>(v2048)
  t413 = extract<55:48>(v2048)
  t414 = extract<47:40>(v2048)
  t415 = extract<39:32>(v2048)
  t416 = extract<31:24>(v2048)
  t417 = extract<23:16>(v2048)
  t418 = extract<15:8>(v2048)
  t419 = extract<63:56>(v2050)
  t420 = extract<55:48>(v2050)
  t421 = extract<47:40>(v2050)
  t422 = extract<39:32>(v2050)
  t423 = extract<31:24>(v2050)
  t424 = extract<23:16>(v2050)
  t425 = extract<15:8>(v2050)
  t426 = extract<63:56>(v2054)
  t427 = extract<55:48>(v2054)
  t428 = extract<47:40>(v2054)
  t429 = extract<39:32>(v2054)
  t430 = extract<31:24>(v2054)
  t431 = extract<23:16>(v2054)
  t432 = extract<15:8>(v2054)
  t433 = extract<63:56>(v2058)
  t434 = extract<55:48>(v2058)
  t435 = extract<47:40>(v2058)
  t436 = extract<39:32>(v2058)
  t437 = extract<31:24>(v2058)
  t438 = extract<23:16>(v2058)
  t439 = extract<15:8>(v2058)
  t440 = extract<63:56>(v2056)
  t441 = extract<55:48>(v2056)
  t442 = extract<47:40>(v2056)
  t443 = extract<39:32>(v2056)
  t444 = extract<31:24>(v2056)
  t445 = extract<23:16>(v2056)
  t446 = extract<15:8>(v2056)
  t447 = extract<63:56>(v2051)
  t448 = extract<55:48>(v2051)
  t449 = extract<47:40>(v2051)
  t450 = extract<39:32>(v2051)
  t451 = extract<31:24>(v2051)
  t452 = extract<23:16>(v2051)
  t453 = extract<15:8>(v2051)
  t454 = extract<63:56>(v2053)
  t455 = extract<55:48>(v2053)
  t456 = extract<47:40>(v2053)
  t457 = extract<39:32>(v2053)
  t458 = extract<31:24>(v2053)
  t459 = extract<23:16>(v2053)
  t460 = extract<15:8>(v2053)
  t461 = extract<63:56>(v2055)
  t462 = extract<55:48>(v2055)
  t463 = extract<47:40>(v2055)
  t464 = extract<39:32>(v2055)
  t465 = extract<31:24>(v2055)
  t466 = extract<23:16>(v2055)
  t467 = extract<15:8>(v2055)
  t468 = extract<63:56>(v2057)
  t469 = extract<55:48>(v2057)
  t470 = extract<47:40>(v2057)
  t471 = extract<39:32>(v2057)
  t472 = extract<31:24>(v2057)
  t473 = extract<23:16>(v2057)
  t474 = extract<15:8>(v2057)
  t475 = extract<63:56>(v2403)
  t476 = extract<55:48>(v2403)
  t477 = extract<47:40>(v2403)
  t478 = extract<39:32>(v2403)
  t479 = extract<31:24>(v2403)
  t480 = extract<23:16>(v2403)
  t481 = extract<15:8>(v2403)
  t482 = extract<63:56>(v2059)
  t483 = extract<55:48>(v2059)
  t484 = extract<47:40>(v2059)
  t485 = extract<39:32>(v2059)
  t486 = extract<31:24>(v2059)
  t487 = extract<23:16>(v2059)
  t488 = extract<15:8>(v2059)
  t489 = extract<63:56>(v2049)
  t490 = extract<55:48>(v2049)
  t491 = extract<47:40>(v2049)
  t492 = extract<39:32>(v2049)
  t493 = extract<31:24>(v2049)
  t494 = extract<23:16>(v2049)
  t495 = extract<15:8>(v2049)
  t496 = extract<63:56>(v2805)
  t497 = extract<55:48>(v2805)
  t498 = extract<47:40>(v2805)
  t499 = extract<39:32>(v2805)
  t500 = extract<31:24>(v2805)
  t501 = extract<23:16>(v2805)
  t502 = extract<15:8>(v2805)
  t503 = extract<63:56>(v2818)
  t504 = extract<55:48>(v2818)
  t505 = extract<47:40>(v2818)
  t506 = extract<39:32>(v2818)
  t507 = extract<31:24>(v2818)
  t508 = extract<23:16>(v2818)
  t509 = extract<15:8>(v2818)
  t510 = extract<63:56>(v2831)
  t511 = extract<55:48>(v2831)
  t512 = extract<47:40>(v2831)
  t513 = extract<39:32>(v2831)
  t514 = extract<31:24>(v2831)
  t515 = extract<23:16>(v2831)
  t516 = extract<15:8>(v2831)
  t517 = extract<63:56>(v2935)
  t518 = extract<55:48>(v2935)
  t519 = extract<47:40>(v2935)
  t520 = extract<39:32>(v2935)
  t521 = extract<31:24>(v2935)
  t522 = extract<23:16>(v2935)
  t523 = extract<15:8>(v2935)
  t524 = extract<63:56>(v2954)
  t525 = extract<55:48>(v2954)
  t526 = extract<47:40>(v2954)
  t527 = extract<39:32>(v2954)
  t528 = extract<31:24>(v2954)
  t529 = extract<23:16>(v2954)
  t530 = extract<15:8>(v2954)
  t531 = extract<63:56>(v2980)
  t532 = extract<55:48>(v2980)
  t533 = extract<47:40>(v2980)
  t534 = extract<39:32>(v2980)
  t535 = extract<31:24>(v2980)
  t536 = extract<23:16>(v2980)
  t537 = extract<15:8>(v2980)
  t538 = extract<63:56>(v2993)
  t539 = extract<55:48>(v2993)
  t540 = extract<47:40>(v2993)
  t541 = extract<39:32>(v2993)
  t542 = extract<31:24>(v2993)
  t543 = extract<23:16>(v2993)
  t544 = extract<15:8>(v2993)
  t545 = (v3681 - v3688)
  t546 = extract<63:56>(v3566)
  t547 = extract<55:48>(v3566)
  t548 = extract<47:40>(v3566)
  t549 = extract<39:32>(v3566)
  t550 = extract<31:24>(v3566)
  t551 = extract<23:16>(v3566)
  t552 = extract<15:8>(v3566)
  t553 = (v3768 - v3775)
  t554 = extract<31:0>(v3785)
  t555 = (v3849 - v3866)
  t556 = ((v3881 == 1) ? 0x1 : 0x0)
  t557 = extract<31:0>(v3883)
  t558 = (((v3783 == 1) ? 0x1 : 0x0) & ((v3696 == 1) ? 0x1 : 0x0))
  t559 = zext<?>(v4090)
  t560 = extract<31:24>(v4091)
  t561 = extract<23:16>(v4091)
  t562 = extract<15:8>(v4091)
  t563 = (v4091 & extract<31:0>(v3883))
  t564 = extract<31:0>(v4123)
  t565 = (v4181 - v4188)
  t566 = (v4213 & extract<31:0>(v4200))
  t567 = (v4216 | v4101)
  t568 = extract<63:56>(v4266)
  t569 = extract<55:48>(v4266)
  t570 = extract<47:40>(v4266)
  t571 = extract<39:32>(v4266)
  t572 = extract<31:24>(v4224)
  t573 = extract<23:16>(v4224)
  t574 = extract<15:8>(v4224)
  t575 = (extract<31:0>(v5874) & 0x1)
  t576 = extract<63:56>(v5877)
  t577 = extract<55:48>(v5877)
  t578 = extract<47:40>(v5877)
  t579 = extract<39:32>(v5877)
  t580 = extract<31:24>(v5876)
  t581 = extract<23:16>(v5876)
  t582 = extract<15:8>(v5876)
  t583 = extract<63:56>(v5948)
  t584 = extract<55:48>(v5948)
  t585 = extract<47:40>(v5948)
  t586 = extract<39:32>(v5948)
  t587 = extract<31:24>(v5948)
  t588 = extract<23:16>(v5948)
  t589 = extract<15:8>(v5948)
  t590 = (extract<31:0>(v6325) & 0x1)
  t591 = extract<63:56>(v6907)
  t592 = extract<55:48>(v6907)
  t593 = extract<47:40>(v6907)
  t594 = extract<39:32>(v6907)
  t595 = extract<31:24>(v6907)
  t596 = extract<23:16>(v6907)
  t597 = extract<15:8>(v6907)
  t598 = extract<63:56>(v6691)
  t599 = extract<55:48>(v6691)
  t600 = extract<47:40>(v6691)
  t601 = extract<39:32>(v6691)
  t602 = extract<31:24>(v6327)
  t603 = extract<23:16>(v6327)
  t604 = extract<15:8>(v6327)
  t605 = extract<31:0>((v7132 + v7088))
  t606 = (((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)) - extract<7:0>((v7132 + v7088)))
  t607 = (extract<7:0>((v7132 + v7088)) - (extract<7:0>((v7132 + v7088)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))))
  t608 = (((extract<7:0>((v7132 + v7088)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v7189) & ~(v7193)) == 1) ? 0x1 : 0x0) - zext<?>(v7199)) << 0x5))
  t609 = zext<?>(v7245)
  t610 = extract<63:56>(v7282)
  t611 = extract<55:48>(v7282)
  t612 = extract<47:40>(v7282)
  t613 = extract<39:32>(v7282)
  t614 = extract<31:24>(v7282)
  t615 = extract<23:16>(v7282)
  t616 = extract<15:8>(v7282)
  t617 = extract<31:0>(v7301)
  t618 = (v7394 & 0xfffffff)
  t619 = (v7405 & 0x2a35908)
  t620 = (v7408 + v7408)
  t621 = extract<31:0>((0xaa35908 + v7301))
  t622 = (v7425 & 0xfffffff)
  t623 = -(v7416)
  t624 = extract<31:0>((v7301 + v7437))
  t625 = (v7445 + 0xaa35908)
  t626 = (v7448 & 0xfffffff)
  t627 = extract<31:0>(v7467)
  t628 = (v7474 & 0xfffffff)
  t629 = (extract<31:0>(v7487) & 0x6801905)
  t630 = (v7457 - v7428)
  t631 = (v7428 - v7397)
  t632 = ((extract<31:0>(v7467) + 0x3400c82) + zext<?>(v7521))
  t633 = (v7527 - v7494)
  t634 = (v7538 - extract<31:0>(v7517))
  t635 = (v7547 & 0xfffffff)
  t636 = (v7527 & 0xfffffff)
  t637 = (v7494 + extract<31:0>(v7517))
  t638 = -(v7611)
  t639 = (v7620 & 0xfffffff)
  t640 = (v7572 - v7603)
  t641 = (v7603 - v7477)
  t642 = (((extract<7:0>(v7582) + zext<?>(v7671)) - (((((~(v7647) & ~(v7651)) == 1) ? 0x1 : 0x0) | ((((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0) & ((v7634 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7589) & 0xfe))) + 0x7f)
  t643 = zext<?>(v7701)
  t644 = extract<63:56>(v7721)
  t645 = extract<55:48>(v7721)
  t646 = extract<47:40>(v7721)
  t647 = extract<39:32>(v7721)
  t648 = extract<31:24>(v7721)
  t649 = extract<23:16>(v7721)
  t650 = extract<15:8>(v7721)
  t651 = extract<63:56>(v7808)
  t652 = extract<55:48>(v7808)
  t653 = extract<47:40>(v7808)
  t654 = extract<39:32>(v7808)
  t655 = extract<31:24>(v7808)
  t656 = extract<23:16>(v7808)
  t657 = extract<15:8>(v7808)
  t658 = (0xf327b09a | extract<31:0>(v7831))
  t659 = extract<31:0>((v7831 + v7827))
  t660 = extract<31:24>((v7831 + v7827))
  t661 = extract<23:16>((v7831 + v7827))
  t662 = extract<15:8>((v7831 + v7827))
  t663 = extract<7:0>((v7831 + v7827))
  t664 = (v7841 - v7833)
  t665 = extract<63:56>(v7856)
  t666 = extract<55:48>(v7856)
  t667 = extract<47:40>(v7856)
  t668 = extract<39:32>(v7856)
  t669 = extract<31:24>(v7855)
  t670 = extract<23:16>(v7855)
  t671 = extract<15:8>(v7855)
  t672 = (v7841 & 0x7fffff)
  t673 = (v7855 & 0x7fffff)
  t674 = extract<31:0>((v7904 + v7924))
  t675 = (0x850c8fe6 | extract<31:0>(v7924))
  t676 = (0x27b09a - v7886)
  t677 = (v7894 - v7886)
  t678 = (v7931 + extract<31:0>(v7957))
  t679 = (v7976 & 0x7fffff)
  t680 = (v7976 - v7934)
  t681 = (v7995 - extract<31:0>(v7974))
  t682 = (0x7fffff & v8004)
  t683 = (0xbb0a | extract<31:0>(v8039))
  t684 = (0xc8fe6 - v7987)
  t685 = (extract<31:0>(v7924) + extract<31:0>(v7957))
  t686 = (v8082 & 0x7fffff)
  t687 = (extract<31:0>(v8105) & extract<31:0>(v7957))
  t688 = (v8107 | extract<31:0>(v8080))
  t689 = (v8013 - v7987)
  t690 = (v7934 + extract<31:0>(v7974))
  t691 = -(v8140)
  t692 = (v8149 & 0x7fffff)
  t693 = (extract<31:0>(v8172) & extract<31:0>(v7974))
  t694 = (v8174 | extract<31:0>(v8138))
  t695 = (v8182 + v8057)
  t696 = (0xbb0a + extract<31:0>(v8039))
  t697 = (v8199 + v8115)
  t698 = (v8208 - v8190)
  t699 = extract<63:56>(v8260)
  t700 = extract<55:48>(v8260)
  t701 = extract<47:40>(v8260)
  t702 = extract<39:32>(v8260)
  t703 = extract<63:56>(v8446)
  t704 = extract<55:48>(v8446)
  t705 = extract<47:40>(v8446)
  t706 = extract<39:32>(v8446)
  t707 = extract<31:24>(v8446)
  t708 = extract<23:16>(v8446)
  t709 = extract<15:8>(v8446)
  t710 = (v7841 & 0x3fffffff)
  t711 = (v7855 & 0x3fffffff)
  t712 = extract<31:0>((v8541 + v8559))
  t713 = (0xbb0a191f | extract<31:0>(v8559))
  t714 = (0x3327b09a - v8521)
  t715 = (v8531 - v8521)
  t716 = (v8566 + extract<31:0>(v8594))
  t717 = (v8613 & 0x3fffffff)
  t718 = (v8613 - v8569)
  t719 = (v8632 - extract<31:0>(v8611))
  t720 = (0x3fffffff & v8641)
  t721 = (0x3b0a191f - v8624)
  t722 = (extract<31:0>(v8559) + extract<31:0>(v8594))
  t723 = (v8709 & 0x3fffffff)
  t724 = (v8650 - v8624)
  t725 = (v8569 + extract<31:0>(v8611))
  t726 = -(v8751)
  t727 = (v8760 & 0x3fffffff)
  t728 = (((0x2 + extract<7:0>(v8683)) + (((((~(v8586) & ~(v8590)) == 1) ? 0x1 : 0x0) & ((v8723 == 1) ? 0x1 : 0x0)) | (((~(v8701) & ~(v8705)) == 1) ? 0x1 : 0x0))) - ((((((~(v8605) & ~(v8609)) == 1) ? 0x1 : 0x0) & ((v8774 == 1) ? 0x1 : 0x0)) | (((~(v8743) & ~(v8747)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v8683))))
  t729 = zext<?>(v8833)
  t730 = extract<63:56>(v9083)
  t731 = extract<55:48>(v9083)
  t732 = extract<47:40>(v9083)
  t733 = extract<39:32>(v9083)
  t734 = extract<31:24>(v9083)
  t735 = extract<23:16>(v9083)
  t736 = extract<15:8>(v9083)
  t737 = extract<63:56>(v9096)
  t738 = extract<55:48>(v9096)
  t739 = extract<47:40>(v9096)
  t740 = extract<39:32>(v9096)
  t741 = extract<31:24>(v9096)
  t742 = extract<23:16>(v9096)
  t743 = extract<15:8>(v9096)
  t744 = extract<63:56>(v9109)
  t745 = extract<55:48>(v9109)
  t746 = extract<47:40>(v9109)
  t747 = extract<39:32>(v9109)
  t748 = extract<31:24>(v9109)
  t749 = extract<23:16>(v9109)
  t750 = extract<15:8>(v9109)
  t751 = extract<63:56>(v8388)
  t752 = extract<55:48>(v8388)
  t753 = extract<47:40>(v8388)
  t754 = extract<39:32>(v8388)
  t755 = extract<31:24>(v8388)
  t756 = extract<23:16>(v8388)
  t757 = extract<15:8>(v8388)
  t758 = extract<63:56>(v9133)
  t759 = extract<55:48>(v9133)
  t760 = extract<47:40>(v9133)
  t761 = extract<39:32>(v9133)
  t762 = extract<31:24>(v9133)
  t763 = extract<23:16>(v9133)
  t764 = extract<15:8>(v9133)
  t765 = extract<63:56>(v9292)
  t766 = extract<55:48>(v9292)
  t767 = extract<47:40>(v9292)
  t768 = extract<39:32>(v9292)
  t769 = extract<31:24>(v9292)
  t770 = extract<23:16>(v9292)
  t771 = extract<15:8>(v9292)
  t772 = (v4090 & v3889)
  t773 = zext<?>(v9395)
  t774 = extract<63:56>(v9444)
  t775 = extract<55:48>(v9444)
  t776 = extract<47:40>(v9444)
  t777 = extract<39:32>(v9444)
  t778 = extract<31:24>(v9444)
  t779 = extract<23:16>(v9444)
  t780 = extract<15:8>(v9444)
  t781 = extract<63:56>(v9481)
  t782 = extract<55:48>(v9481)
  t783 = extract<47:40>(v9481)
  t784 = extract<39:32>(v9481)
  t785 = extract<31:24>(v9481)
  t786 = extract<23:16>(v9481)
  t787 = extract<15:8>(v9481)
  t788 = extract<63:56>(v9516)
  t789 = extract<55:48>(v9516)
  t790 = extract<47:40>(v9516)
  t791 = extract<39:32>(v9516)
  t792 = extract<31:24>(v9516)
  t793 = extract<23:16>(v9516)
  t794 = extract<15:8>(v9516)
  t795 = extract<63:56>(v9682)
  t796 = extract<55:48>(v9682)
  t797 = extract<47:40>(v9682)
  t798 = extract<39:32>(v9682)
  t799 = extract<31:24>(v9682)
  t800 = extract<23:16>(v9682)
  t801 = extract<15:8>(v9682)
  t802 = extract<63:56>(v9737)
  t803 = extract<55:48>(v9737)
  t804 = extract<47:40>(v9737)
  t805 = extract<39:32>(v9737)
  t806 = extract<31:24>(v9737)
  t807 = extract<23:16>(v9737)
  t808 = extract<15:8>(v9737)
  t809 = extract<7:0>(v10003)
  t810 = (0x2 * extract<7:0>(v10003))
  t811 = (0x3 * extract<7:0>(v10003))
  t812 = (0x4 * extract<7:0>(v10003))
  t813 = (0x5 * extract<7:0>(v10003))
  t814 = (0x6 * extract<7:0>(v10003))
  t815 = (0x7 * extract<7:0>(v10003))
  t816 = (0x8 * extract<7:0>(v10003))
  t817 = (0x9 * extract<7:0>(v10003))
  t818 = (0xa * extract<7:0>(v10003))
  t819 = (0xb * extract<7:0>(v10003))
  t820 = (0xc * extract<7:0>(v10003))
  t821 = (0xd * extract<7:0>(v10003))
  t822 = (0xe * extract<7:0>(v10003))
  t823 = (0xf * extract<7:0>(v10003))
  t824 = (0x10 * extract<7:0>(v10003))
  t825 = (0x11 * extract<7:0>(v10003))
  t826 = (0x12 * extract<7:0>(v10003))
  t827 = (0x13 * extract<7:0>(v10003))
  t828 = (0x14 * extract<7:0>(v10003))
  t829 = (0x15 * extract<7:0>(v10003))
  t830 = (0x16 * extract<7:0>(v10003))
  t831 = (0x17 * extract<7:0>(v10003))
  t832 = (0x18 * extract<7:0>(v10003))
  t833 = (0x19 * extract<7:0>(v10003))
  t834 = (0x1a * extract<7:0>(v10003))
  t835 = (0x1b * extract<7:0>(v10003))
  t836 = (0x1c * extract<7:0>(v10003))
  t837 = (0x1d * extract<7:0>(v10003))
  t838 = (0x1e * extract<7:0>(v10003))
  t839 = (0x1f * extract<7:0>(v10003))
  t840 = (0x20 * extract<7:0>(v10003))
  t841 = (0x21 * extract<7:0>(v10003))
  t842 = (0x22 * extract<7:0>(v10003))
  t843 = (0x23 * extract<7:0>(v10003))
  t844 = (0x24 * extract<7:0>(v10003))
  t845 = (0x25 * extract<7:0>(v10003))
  t846 = (0x26 * extract<7:0>(v10003))
  t847 = (0x27 * extract<7:0>(v10003))
  t848 = (0x28 * extract<7:0>(v10003))
  t849 = (0x29 * extract<7:0>(v10003))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14261dc59: mov rax, qword ptr [r12]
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

    // 0x1414db9c7: imul r8, rdi
    r8 = v3503;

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

    // 0x1414dbc3d: imul rax, r8
    rax = v4379;

    // 0x1414dbc58: imul rdx, rdi
    rdx = t80;

    // 0x1414dbc5c: add rsi, rdx
    rsi = t81;

    // 0x1414dbc69: add rbx, rsi
    rbx = v4479;

    // 0x1414dbc96: imul rdx, r10
    rdx = v4527;

    // 0x1414dbcba: imul r12, r8
    r12 = v4566;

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

    // 0x1414dbe0b: mov r10, qword ptr [rax + rdi]
    r10 = v3206;

    // 0x1414dbe29: mov rcx, r9
    rcx = v5002;

    // 0x1414dbe47: mov rax, qword ptr [rbp - 0x60]
    rax = v2952;

    // 0x1414dbe68: mov r13, qword ptr [rbp - 0x98]
    r13 = v2846;

    // 0x1414dbe75: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5096;

    // 0x1414dbe9f: add rdi, rsi
    rdi = v5155;

    // 0x1414dbeac: mov r15, r10
    r15 = v4971;

    // 0x1414dbeaf: mov rdx, r10
    rdx = v4971;

    // 0x1414dbeb9: mov rcx, rdx
    rcx = v5188;

    // 0x1414dbec0: mov r11, rdx
    r11 = v5188;

    // 0x1414dbed4: mov r8, r10
    r8 = v4971;

    // 0x1414dbede: mov rcx, r8
    rcx = v5228;

    // 0x1414dbee5: mov r10, r8
    r10 = v5228;

    // 0x1414dbf17: mov rsi, r15
    rsi = v5177;

    // 0x1414dbf21: mov rcx, rsi
    rcx = v5307;

    // 0x1414dbf28: mov r8, rsi
    r8 = v5307;

    // 0x1414dbf53: mov r8, r15
    r8 = v5177;

    // 0x1414dbf5d: mov rcx, r8
    rcx = v5374;

    // 0x1414dbf64: mov r10, r8
    r10 = v5374;

    // 0x1414dbf99: mov rsi, r15
    rsi = v5177;

    // 0x1414dbfa3: mov rcx, rsi
    rcx = v5457;

    // 0x1414dbfaa: mov r8, rsi
    r8 = v5457;

    // 0x1414dbfd7: mov r11, qword ptr [rax + rbx]
    r11 = v3206;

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

    // 0x1414dc27c: imul rdx, r8
    rdx = v6291;

    // 0x1414dc280: or rcx, rax
    rcx = t171;

    // 0x1414dc288: sete al
    rax = t172;

    // 0x1414dc28b: and eax, r9d
    rax = t173;

    // 0x1414dc28e: mov r12, rax
    r12 = v6328;

    // 0x1414dc29b: mov r8, r14
    r8 = v5531;

    // 0x1414dc29e: xor r8, rax
    r8 = t174;

    // 0x1414dc2a1: imul r8, rax
    r8 = t175;

    // 0x1414dc2a5: mov rcx, r8
    rcx = v6348;

    // 0x1414dc2a8: shr rcx, 0x3c
    rcx = t176;

    // 0x1414dc2ac: mov r9, r8
    r9 = v6348;

    // 0x1414dc2af: shr r9, 0x20
    r9 = t177;

    // 0x1414dc2b3: shr r9, cl
    r9 = t178;

    // 0x1414dc2b6: xor r9, r8
    r9 = t179;

    // 0x1414dc2b9: imul r9, rax
    r9 = t180;

    // 0x1414dc2bd: xor r9, rdi
    r9 = t181;

    // 0x1414dc2c0: sub r9, rsi
    r9 = t182;

    // 0x1414dc2c3: sub r9, rdx
    r9 = t183;

    // 0x1414dc2d0: add rdi, r9
    rdi = t184;

    // 0x1414dc2dd: mov rbx, r11
    rbx = v5523;

    // 0x1414dc2e0: mov r9, r11
    r9 = v5523;

    // 0x1414dc2ea: mov rcx, r9
    rcx = v6434;

    // 0x1414dc2f1: mov r8, r9
    r8 = v6434;

    // 0x1414dc30f: mov rcx, r11
    rcx = v6479;

    // 0x1414dc316: mov r9, r11
    r9 = v6479;

    // 0x1414dc338: mov r10, rbx
    r10 = v6423;

    // 0x1414dc349: mov rcx, r10
    rcx = v6552;

    // 0x1414dc350: mov r11, r10
    r11 = v6552;

    // 0x1414dc38b: mov r10, rbx
    r10 = v6423;

    // 0x1414dc395: mov rcx, r10
    rcx = v6635;

    // 0x1414dc39c: mov r11, r10
    r11 = v6635;

    // 0x1414dc3bd: mov r11, r12
    r11 = v6335;

    // 0x1414dc3c0: imul rdi, r12
    rdi = t185;

    // 0x1414dc3c4: mov r10, qword ptr [rbp - 0x30]
    r10 = v2881;

    // 0x1414dc3ce: lea r9, [rsi + rdx]
    r9 = t186;

    // 0x1414dc3d2: add r9, rdi
    r9 = t187;

    // 0x1414dc3df: sub rcx, r9
    rcx = t188;

    // 0x1414dc3f8: or eax, dword ptr [rbp - 0x50]
    rax = t77;

    // 0x1414dc3fe: mov r10, rax
    r10 = v6763;

    // 0x1414dc401: add r9, rcx
    r9 = v6710;

    // 0x1414dc40e: sub rax, r9
    rax = t189;

    // 0x1414dc411: add rsi, qword ptr [rbp - 0xd0]
    rsi = t190;

    // 0x1414dc418: add rsi, rdx
    rsi = t191;

    // 0x1414dc41b: add rsi, rdi
    rsi = t192;

    // 0x1414dc41e: add rsi, rcx
    rsi = v6806;

    // 0x1414dc42b: add rcx, rsi
    rcx = t193;

    // 0x1414dc42e: mov rdi, rcx
    rdi = v6824;

    // 0x1414dc43a: mov rsi, r15
    rsi = v5177;

    // 0x1414dc443: mov r14, r13
    r14 = v5106;

    // 0x1414dc44c: mov rdx, r15
    rdx = v5177;

    // 0x1414dc44f: mov rbx, r15
    rbx = v5177;

    // 0x1414dc460: mov r13, r10
    r13 = v6770;

    // 0x1414dc463: add rdi, rax
    rdi = v6832;

    // 0x1414dc46d: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6926;

    // 0x1414dc482: mov r10, r14
    r10 = v6862;

    // 0x1414dc485: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2952;

    // 0x1414dc48f: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x1414dc493: mov rcx, r8
    rcx = v6975;

    // 0x1414dc496: sub rcx, rdx
    rcx = t194;

    // 0x1414dc499: mov r12, rcx
    r12 = v6979;

    // 0x1414dc49c: mov r9, qword ptr [rbp - 0x20]
    r9 = v5877;

    // 0x1414dc4a0: imul r12, r9
    r12 = t195;

    // 0x1414dc4a4: sub rsi, r12
    rsi = t196;

    // 0x1414dc4b1: add rdi, rsi
    rdi = t197;

    // 0x1414dc4b4: mov r14, qword ptr [rbp - 0x18]
    r14 = v6299;

    // 0x1414dc4b8: imul rdi, r14
    rdi = v7005;

    // 0x1414dc4bc: lea rax, [r12 + rdi]
    rax = t198;

    // 0x1414dc4c0: sub rcx, rax
    rcx = t199;

    // 0x1414dc4c3: add rax, rdx
    rax = t200;

    // 0x1414dc4c6: add r12, rdx
    r12 = t201;

    // 0x1414dc4c9: add r12, rdi
    r12 = t202;

    // 0x1414dc4cc: imul rcx, r11
    rcx = t203;

    // 0x1414dc4d0: mov r15, r11
    r15 = v6691;

    // 0x1414dc4d7: add rax, rcx
    rax = t204;

    // 0x1414dc4da: add r12, rcx
    r12 = t205;

    // 0x1414dc4dd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4200;

    // 0x1414dc4e1: and dil, byte ptr [rbp - 0x70]
    rdi = t206;

    // 0x1414dc4e5: mov r11, r10
    r11 = v6955;

    // 0x1414dc4f1: mov rdx, rbx
    rdx = v6881;

    // 0x1414dc4f7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3785;

    // 0x1414dc4fb: and sil, byte ptr [rbp - 0x44]
    rsi = t207;

    // 0x1414dc4ff: and sil, byte ptr [rbp - 0x80]
    rsi = t208;

    // 0x1414dc503: lea ecx, [rsi + rdi]
    rcx = t209;

    // 0x1414dc506: and dil, sil
    rdi = t210;

    // 0x1414dc509: mov ebx, ecx
    rbx = t209;

    // 0x1414dc50b: sub bl, dil
    rbx = t211;

    // 0x1414dc50e: sub rdx, r12
    rdx = t212;

    // 0x1414dc516: add rax, rdx
    rax = v7070;

    // 0x1414dc519: neg r12
    r12 = t213;

    // 0x1414dc51f: seta sil
    rsi = t214;

    // 0x1414dc525: sbb sil, 0
    rsi = t215;

    // 0x1414dc529: shl sil, 5
    rsi = t216;

    // 0x1414dc52d: and bl, 0x1f
    rbx = t217;

    // 0x1414dc530: or bl, sil
    rbx = t218;

    // 0x1414dc53a: mov rcx, r8
    rcx = v6975;

    // 0x1414dc53d: and rcx, rsi
    rcx = t219;

    // 0x1414dc540: movzx esi, bl
    rsi = t220;

    // 0x1414dc543: or rsi, rcx
    rsi = t221;

    // 0x1414dc550: imul rcx, rsi
    rcx = t222;

    // 0x1414dc554: sub r12, rdx
    r12 = v7179;

    // 0x1414dc557: add r12, rcx
    r12 = t223;

    // 0x1414dc55e: add r12, rax
    r12 = v7171;

    // 0x1414dc565: mov r10, qword ptr [rbp - 0x88]
    r10 = v2818;

    // 0x1414dc56c: mov rax, r10
    rax = v7301;

    // 0x1414dc56f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2993;

    // 0x1414dc576: sub rax, rsi
    rax = t224;

    // 0x1414dc579: mov rcx, r9
    rcx = v6989;

    // 0x1414dc57c: imul rcx, rax
    rcx = t225;

    // 0x1414dc58d: add rsi, rcx
    rsi = t226;

    // 0x1414dc590: sub rdx, rsi
    rdx = t227;

    // 0x1414dc59d: add rdi, rdx
    rdi = t228;

    // 0x1414dc5a0: imul rdi, r14
    rdi = v7348;

    // 0x1414dc5a4: add rcx, rdi
    rcx = t229;

    // 0x1414dc5a7: sub rax, rcx
    rax = t230;

    // 0x1414dc5aa: add rdi, rsi
    rdi = t231;

    // 0x1414dc5ad: mov r14, rdi
    r14 = v7376;

    // 0x1414dc5b0: mov rcx, rax
    rcx = v7368;

    // 0x1414dc5b3: imul rcx, r15
    rcx = t232;

    // 0x1414dc5bd: mov ebx, r10d
    rbx = t233;

    // 0x1414dc5c0: and ebx, r15d
    rbx = t234;

    // 0x1414dc5c3: mov edx, r10d
    rdx = t235;

    // 0x1414dc5c6: and edx, 0x2a35908
    rdx = t236;

    // 0x1414dc5cc: add edx, edx
    rdx = t237;

    // 0x1414dc5ce: lea r9d, [r10 + 0xaa35908]
    r9 = t238;

    // 0x1414dc5d5: and r9d, r15d
    r9 = t239;

    // 0x1414dc5d8: neg edx
    rdx = t240;

    // 0x1414dc5da: lea r11d, [r10 + rdx]
    r11 = t241;

    // 0x1414dc5de: add r11d, 0xaa35908
    r11 = t242;

    // 0x1414dc5e5: and r11d, r15d
    r11 = t243;

    // 0x1414dc5e8: mov rdx, r10
    rdx = v7301;

    // 0x1414dc5eb: shr rdx, 0x1c
    rdx = t244;

    // 0x1414dc5ef: mov esi, edx
    rsi = t245;

    // 0x1414dc5f1: and esi, r15d
    rsi = t246;

    // 0x1414dc5f4: mov r8, r10
    r8 = v7301;

    // 0x1414dc5f7: shr r8, 0x1b
    r8 = t247;

    // 0x1414dc5fb: and r8d, 0x6801905
    r8 = t248;

    // 0x1414dc607: seta dil
    rdi = t249;

    // 0x1414dc60e: adc edx, 0x3400c82
    rdx = t250;

    // 0x1414dc614: mov r9d, edx
    r9 = t250;

    // 0x1414dc617: sub r9d, r8d
    r9 = t251;

    // 0x1414dc61a: sub r9d, edi
    r9 = t252;

    // 0x1414dc61d: mov ebx, r9d
    rbx = t252;

    // 0x1414dc620: shl r9, 0x1c
    r9 = t253;

    // 0x1414dc624: or r11, r9
    r11 = t254;

    // 0x1414dc627: and ebx, r15d
    rbx = t255;

    // 0x1414dc62a: mov r9, r10
    r9 = v7301;

    // 0x1414dc62d: shr r9, 0x38
    r9 = t256;

    // 0x1414dc631: shr r10, 0x37
    r10 = t257;

    // 0x1414dc635: and r10b, 0xfe
    r10 = t258;

    // 0x1414dc639: and edx, r15d
    rdx = t259;

    // 0x1414dc63c: add r8d, edi
    r8 = t260;

    // 0x1414dc63f: neg r8d
    r8 = t261;

    // 0x1414dc649: sete r8b
    r8 = t262;

    // 0x1414dc64d: and dil, r8b
    rdi = t263;

    // 0x1414dc652: seta bl
    rbx = t264;

    // 0x1414dc655: or bl, dil
    rbx = t265;

    // 0x1414dc658: or bl, r10b
    rbx = t266;

    // 0x1414dc65d: adc r9b, 0
    r9 = t267;

    // 0x1414dc661: sub r9b, bl
    r9 = t268;

    // 0x1414dc664: add r9b, 0x7f
    r9 = t269;

    // 0x1414dc668: movzx edx, r9b
    rdx = t270;

    // 0x1414dc66c: shl rdx, 0x38
    rdx = t271;

    // 0x1414dc67a: and r11, rsi
    r11 = t272;

    // 0x1414dc67d: or r11, rdx
    r11 = t273;

    // 0x1414dc687: mov rdx, r11
    rdx = v7721;

    // 0x1414dc68a: sub rdx, r14
    rdx = t274;

    // 0x1414dc68d: sub rdx, rcx
    rdx = t275;

    // 0x1414dc690: sub rax, rcx
    rax = t276;

    // 0x1414dc693: add r14, rcx
    r14 = t277;

    // 0x1414dc69b: sub rax, rdx
    rax = v7757;

    // 0x1414dc69e: add r14, rdx
    r14 = v7765;

    // 0x1414dc6a9: add r14, rax
    r14 = v7785;

    // 0x1414dc6b0: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5177;

    // 0x1414dc6ba: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2831;

    // 0x1414dc6c1: or eax, ecx
    rax = t278;

    // 0x1414dc6c3: lea esi, [rcx + r13]
    rsi = t279;

    // 0x1414dc6cd: mov r8, rcx
    r8 = v7831;

    // 0x1414dc6d0: mov r10d, esi
    r10 = t279;

    // 0x1414dc6d3: sub r10d, eax
    r10 = t280;

    // 0x1414dc6e4: and esi, edx
    rsi = t281;

    // 0x1414dc6e6: and r10d, edx
    r10 = t282;

    // 0x1414dc6e9: mov rax, r13
    rax = v7827;

    // 0x1414dc6f6: mov r9, r8
    r9 = v7851;

    // 0x1414dc6f9: mov rbx, r8
    rbx = v7851;

    // 0x1414dc6fc: shr r9, 0x17
    r9 = t283;

    // 0x1414dc700: lea r8d, [rax + r9]
    r8 = t284;

    // 0x1414dc704: or eax, r9d
    rax = t285;

    // 0x1414dc70c: seta r15b
    r15 = t286;

    // 0x1414dc715: seta dil
    rdi = t287;

    // 0x1414dc719: add r8d, r15d
    r8 = t288;

    // 0x1414dc71c: mov ecx, r8d
    rcx = t288;

    // 0x1414dc71f: and ecx, edx
    rcx = t289;

    // 0x1414dc721: sub r8d, eax
    r8 = t290;

    // 0x1414dc724: sub r8d, edi
    r8 = t291;

    // 0x1414dc727: and edx, r8d
    rdx = t292;

    // 0x1414dc72a: shl r8, 0x17
    r8 = t293;

    // 0x1414dc72e: or r10, r8
    r10 = t294;

    // 0x1414dc731: mov rsi, rbx
    rsi = v7922;

    // 0x1414dc734: mov r12, rbx
    r12 = v7922;

    // 0x1414dc737: shr rsi, 0x2e
    rsi = t295;

    // 0x1414dc73b: mov r8, r13
    r8 = v7827;

    // 0x1414dc745: or ebx, esi
    rbx = t296;

    // 0x1414dc74d: seta r14b
    r14 = t297;

    // 0x1414dc751: add r9d, r15d
    r9 = t298;

    // 0x1414dc75e: sete r11b
    r11 = t299;

    // 0x1414dc762: and r11d, r15d
    r11 = t300;

    // 0x1414dc765: or r11d, r14d
    r11 = t301;

    // 0x1414dc76d: seta r9b
    r9 = t302;

    // 0x1414dc771: add eax, edi
    rax = t303;

    // 0x1414dc773: neg eax
    rax = t304;

    // 0x1414dc77c: sete cl
    rcx = t305;

    // 0x1414dc77f: and ecx, edi
    rcx = t306;

    // 0x1414dc781: or ecx, r9d
    rcx = t307;

    // 0x1414dc784: add ecx, ebx
    rcx = t308;

    // 0x1414dc786: add r8d, esi
    r8 = t309;

    // 0x1414dc789: add r8d, r11d
    r8 = t310;

    // 0x1414dc78c: sub r8d, ecx
    r8 = t311;

    // 0x1414dc799: and r14, r10
    r14 = t312;

    // 0x1414dc79c: shl r8, 0x2e
    r8 = t313;

    // 0x1414dc7a0: or r14, r8
    r14 = t314;

    // 0x1414dc7ac: or rdx, qword ptr [rbp - 0x38]
    rdx = v6691;

    // 0x1414dc7b4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3309;

    // 0x1414dc7bb: or rcx, qword ptr [rbp - 0x18]
    rcx = v6299;

    // 0x1414dc7bf: or rcx, qword ptr [rbp - 0x20]
    rcx = t315;

    // 0x1414dc7c3: or rcx, rdx
    rcx = t316;

    // 0x1414dc7c6: mov r11, r12
    r11 = v8037;

    // 0x1414dc7c9: sub r12, r14
    r12 = t317;

    // 0x1414dc7cc: imul rcx, r12
    rcx = t318;

    // 0x1414dc7d0: mov rsi, rcx
    rsi = v8311;

    // 0x1414dc7e4: sub rcx, r14
    rcx = t319;

    // 0x1414dc7e7: sub rcx, rsi
    rcx = t320;

    // 0x1414dc7f4: add rdx, rcx
    rdx = t321;

    // 0x1414dc7f7: sub r12, rsi
    r12 = t322;

    // 0x1414dc7fa: lea rcx, [rsi + r14]
    rcx = t323;

    // 0x1414dc803: add rcx, rdx
    rcx = v8360;

    // 0x1414dc806: sub r12, rdx
    r12 = v8352;

    // 0x1414dc809: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6905;

    // 0x1414dc811: add r12, rcx
    r12 = v8366;

    // 0x1414dc81a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2935;

    // 0x1414dc81e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2805;

    // 0x1414dc822: sub rcx, rdx
    rcx = t324;

    // 0x1414dc82b: or rax, rsi
    rax = v8417;

    // 0x1414dc835: imul rcx, rax
    rcx = v8407;

    // 0x1414dc839: add rcx, rdx
    rcx = t325;

    // 0x1414dc84a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2844;

    // 0x1414dc866: add rdx, rcx
    rdx = v8467;

    // 0x1414dc872: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5177;

    // 0x1414dc87e: mov edx, dword ptr [rbp - 0x9c]
    rdx = t279;

    // 0x1414dc884: and edx, edi
    rdx = t326;

    // 0x1414dc886: mov r13, qword ptr [rbp - 0x68]
    r13 = v7856;

    // 0x1414dc88a: and r13d, edi
    r13 = t327;

    // 0x1414dc88d: mov r15, r9
    r15 = v8508;

    // 0x1414dc89a: mov rcx, r11
    rcx = v8301;

    // 0x1414dc89d: shr rcx, 0x1e
    rcx = t328;

    // 0x1414dc8a1: lea r11d, [r15 + rcx]
    r11 = t329;

    // 0x1414dc8a5: or r15d, ecx
    r15 = t330;

    // 0x1414dc8ac: mov eax, edx
    rax = t326;

    // 0x1414dc8ae: seta sil
    rsi = t331;

    // 0x1414dc8b7: seta dl
    rdx = t332;

    // 0x1414dc8ba: add r11d, esi
    r11 = t333;

    // 0x1414dc8bd: mov ebx, r11d
    rbx = t333;

    // 0x1414dc8c0: and ebx, edi
    rbx = t334;

    // 0x1414dc8c2: sub r11d, r15d
    r11 = t335;

    // 0x1414dc8c5: sub r11d, edx
    r11 = t336;

    // 0x1414dc8c8: and edi, r11d
    rdi = t337;

    // 0x1414dc8cb: shl r11, 0x1e
    r11 = t338;

    // 0x1414dc8cf: or r13, r11
    r13 = t339;

    // 0x1414dc8d2: mov r11, r9
    r11 = v8508;

    // 0x1414dc8d9: mov rax, qword ptr [rbp - 0xc8]
    rax = v2831;

    // 0x1414dc8e0: shr rax, 0x3c
    rax = t340;

    // 0x1414dc8e7: or r8b, al
    r8 = t341;

    // 0x1414dc8ed: seta r10b
    r10 = t342;

    // 0x1414dc8f1: add ecx, esi
    rcx = t343;

    // 0x1414dc8f9: sete cl
    rcx = t344;

    // 0x1414dc8fc: and sil, cl
    rsi = t345;

    // 0x1414dc8ff: or sil, r10b
    rsi = t346;

    // 0x1414dc904: seta cl
    rcx = t347;

    // 0x1414dc907: add r15d, edx
    r15 = t348;

    // 0x1414dc90a: neg r15d
    r15 = t349;

    // 0x1414dc914: sete bl
    rbx = t350;

    // 0x1414dc917: add r11b, al
    r11 = t351;

    // 0x1414dc91a: add r11b, sil
    r11 = t352;

    // 0x1414dc91d: and dl, bl
    rdx = t353;

    // 0x1414dc91f: or dl, cl
    rdx = t354;

    // 0x1414dc921: add dl, r8b
    rdx = t355;

    // 0x1414dc924: sub r11b, dl
    r11 = t356;

    // 0x1414dc931: and rax, r13
    rax = t357;

    // 0x1414dc934: movzx ecx, r11b
    rcx = t358;

    // 0x1414dc938: shl rcx, 0x3c
    rcx = t359;

    // 0x1414dc93c: or rax, rcx
    rax = t360;

    // 0x1414dc93f: sub r14, rax
    r14 = t361;

    // 0x1414dc942: imul r14, qword ptr [rbp - 0x28]
    r14 = v8851;

    // 0x1414dc947: add r14, rax
    r14 = t362;

    // 0x1414dc94a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6691;

    // 0x1414dc94e: or rsi, qword ptr [rbp - 0x18]
    rsi = t363;

    // 0x1414dc952: or rsi, qword ptr [rbp - 0x20]
    rsi = t364;

    // 0x1414dc956: mov r15, qword ptr [rbp - 0x110]
    r15 = v2954;

    // 0x1414dc95d: sub r15, r14
    r15 = t365;

    // 0x1414dc960: imul rsi, r15
    rsi = t366;

    // 0x1414dc96e: mov r10, r9
    r10 = v8508;

    // 0x1414dc9d7: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2673;

    // 0x1414dc9de: mov r10, qword ptr [rbp - 0x30]
    r10 = v6907;

    // 0x1414dc9e5: mov r8, qword ptr [rbp - 0x80]
    r8 = v7282;

    // 0x1414dc9ed: mov r8, qword ptr [rbp - 0x78]
    r8 = v7808;

    // 0x1414dc9f9: mov r8, qword ptr [rbp - 0x58]
    r8 = v8446;

    // 0x1414dca04: mov r8, qword ptr [rbp - 0x40]
    r8 = v8487;

    // 0x1414dca0f: mov r12, rdi
    r12 = v9081;

    // 0x1414dca3b: sub r9, r14
    r9 = t367;

    // 0x1414dca3e: add r9, rax
    r9 = v9228;

    // 0x1414dca41: lea rax, [r14 + rsi]
    rax = t368;

    // 0x1414dca45: sub r9, rsi
    r9 = t369;

    // 0x1414dca48: mov rcx, r15
    rcx = v8889;

    // 0x1414dca4b: sub rcx, rsi
    rcx = t370;

    // 0x1414dca4e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6728;

    // 0x1414dca56: add rax, r9
    rax = v9244;

    // 0x1414dca59: sub rcx, r9
    rcx = v9256;

    // 0x1414dca5c: mov r14, qword ptr [rbp - 0x50]
    r14 = v6905;

    // 0x1414dca64: add rcx, rax
    rcx = v9270;

    // 0x1414dca6e: mov rax, qword ptr [rbp - 0x118]
    rax = v3411;

    // 0x1414dca75: or rax, qword ptr [rbp - 0x70]
    rax = v8260;

    // 0x1414dca79: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2967;

    // 0x1414dca80: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5050;

    // 0x1414dca8a: imul rcx, rax
    rcx = t371;

    // 0x1414dca8e: add rcx, rdx
    rcx = t372;

    // 0x1414dca9b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2846;

    // 0x1414dcaa5: sub rax, rcx
    rax = t373;

    // 0x1414dcaa8: mov rsi, rcx
    rsi = v9336;

    // 0x1414dcab5: add rcx, rax
    rcx = t374;

    // 0x1414dcab8: mov eax, dword ptr [rbp - 0xa0]
    rax = t62;

    // 0x1414dcabe: and al, byte ptr [rbp - 0x44]
    rax = t375;

    // 0x1414dcac1: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3183;

    // 0x1414dcad2: movzx eax, al
    rax = t376;

    // 0x1414dcad5: or rax, rdx
    rax = t377;

    // 0x1414dcae2: imul rdx, rax
    rdx = t378;

    // 0x1414dcaea: sub rdx, rsi
    rdx = t379;

    // 0x1414dcaed: add rsi, rcx
    rsi = v9363;

    // 0x1414dcaf0: sub rdx, rcx
    rdx = v9416;

    // 0x1414dcaf7: add rdx, rsi
    rdx = v9424;

    // 0x1414dcb02: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3566;

    // 0x1414dcb09: mov rax, qword ptr [rbp - 0x128]
    rax = v2980;

    // 0x1414dcb10: sub rax, rsi
    rax = t380;

    // 0x1414dcb13: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8424;

    // 0x1414dcb1a: imul rax, rdx
    rax = v9467;

    // 0x1414dcb1e: add rax, rsi
    rax = t381;

    // 0x1414dcb29: mov rax, qword ptr [rbp - 0xb8]
    rax = v2993;

    // 0x1414dcb30: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7721;

    // 0x1414dcb37: sub rax, rcx
    rax = t382;

    // 0x1414dcb3a: imul rax, rdx
    rax = v9504;

    // 0x1414dcb3e: add rax, rcx
    rax = t383;

    // 0x1414dcb56: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6423;

    // 0x1414dcb5d: sub rsi, rdi
    rsi = t384;

    // 0x1414dcb60: mov rcx, rsi
    rcx = v9546;

    // 0x1414dcb63: mov r8, qword ptr [rbp - 0x20]
    r8 = v5877;

    // 0x1414dcb67: imul rcx, r8
    rcx = t385;

    // 0x1414dcb6e: sub rax, rcx
    rax = t386;

    // 0x1414dcb7b: add rdx, rax
    rdx = t387;

    // 0x1414dcb7e: mov r10, qword ptr [rbp - 0x18]
    r10 = v6299;

    // 0x1414dcb82: imul rdx, r10
    rdx = v9580;

    // 0x1414dcb86: add rdx, rcx
    rdx = t388;

    // 0x1414dcb89: mov rcx, rsi
    rcx = v9546;

    // 0x1414dcb8c: sub rcx, rdx
    rcx = t389;

    // 0x1414dcb8f: mov rax, rcx
    rax = v9604;

    // 0x1414dcb92: mov r11, qword ptr [rbp - 0x38]
    r11 = v6691;

    // 0x1414dcb96: imul rax, r11
    rax = t390;

    // 0x1414dcb9a: add rdx, rax
    rdx = t391;

    // 0x1414dcb9d: sub rcx, rax
    rcx = t392;

    // 0x1414dcba0: mov rax, rdi
    rax = v9544;

    // 0x1414dcba3: add rax, rdx
    rax = t393;

    // 0x1414dcba6: neg rdx
    rdx = t394;

    // 0x1414dcbad: add rax, rdx
    rax = v9638;

    // 0x1414dcbb0: mov rsi, rax
    rsi = v9658;

    // 0x1414dcbb3: mov rax, rcx
    rax = v9628;

    // 0x1414dcbb6: sub rax, rdx
    rax = v9668;

    // 0x1414dcbbd: add rax, rsi
    rax = v9666;

    // 0x1414dcbd2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5948;

    // 0x1414dcbd9: sub rax, rcx
    rax = t395;

    // 0x1414dcbdc: add rcx, qword ptr [rbp - 0xd0]
    rcx = t396;

    // 0x1414dcbe3: mov rdx, rcx
    rdx = v9713;

    // 0x1414dcbf0: add rcx, rdx
    rcx = t397;

    // 0x1414dcbf7: add rcx, rax
    rcx = v9725;

    // 0x1414dcc02: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5584;

    // 0x1414dcc09: or rcx, qword ptr [rbp - 0x28]
    rcx = v5848;

    // 0x1414dcc17: imul rax, rcx
    rax = v9765;

    // 0x1414dcc2c: imul r9, rcx
    r9 = v9773;

    // 0x1414dcc3e: imul rcx, r8
    rcx = t398;

    // 0x1414dcc42: sub r9, rcx
    r9 = t399;

    // 0x1414dcc4f: add rdx, r9
    rdx = t400;

    // 0x1414dcc52: imul rdx, r10
    rdx = v9803;

    // 0x1414dcc56: sub r9, rdx
    r9 = t401;

    // 0x1414dcc63: add rdi, r9
    rdi = t402;

    // 0x1414dcc66: imul rdi, r11
    rdi = t403;

    // 0x1414dcc6a: sub r9, rdi
    r9 = t404;

    // 0x1414dcc77: add r8, r9
    r8 = t405;

    // 0x1414dcc7e: sub r9, r8
    r9 = v9837;

    // 0x1414dcc81: add r9, rsi
    r9 = t406;

    // 0x1414dcc8c: add rax, rcx
    rax = t407;

    // 0x1414dcc8f: add rax, rdx
    rax = t408;

    // 0x1414dcc92: add rax, rdi
    rax = t409;

    // 0x1414dcc95: add rax, r8
    rax = v9903;

    // 0x1414dcc98: add rax, r9
    rax = v9911;

    // 0x1414dcca5: add rcx, rax
    rcx = t410;

    // 0x1414dcca8: add rcx, qword ptr [rbp - 0x30]
    rcx = t411;

    // 0x1414dccb3: pop rbp
    rbp = v2057;

    // 0x1403d58aa: mov rsp, r12
    rsp = v9159;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9096;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9109;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8388;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9133;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9292;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9444;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9481;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9516;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9682;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d58ba: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t412;
    *(uint8_t*)0x7fff001fee4e = t413;
    *(uint8_t*)0x7fff001fee4d = t414;
    *(uint8_t*)0x7fff001fee4c = t415;
    *(uint8_t*)0x7fff001fee4b = t416;
    *(uint8_t*)0x7fff001fee4a = t417;
    *(uint8_t*)0x7fff001fee49 = t418;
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
    *(uint8_t*)0x7fff001fee77 = t419;
    *(uint8_t*)0x7fff001fee76 = t420;
    *(uint8_t*)0x7fff001fee75 = t421;
    *(uint8_t*)0x7fff001fee74 = t422;
    *(uint8_t*)0x7fff001fee73 = t423;
    *(uint8_t*)0x7fff001fee72 = t424;
    *(uint8_t*)0x7fff001fee71 = t425;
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
    *(uint8_t*)0x7fff001fee97 = t426;
    *(uint8_t*)0x7fff001fee96 = t427;
    *(uint8_t*)0x7fff001fee95 = t428;
    *(uint8_t*)0x7fff001fee94 = t429;
    *(uint8_t*)0x7fff001fee93 = t430;
    *(uint8_t*)0x7fff001fee92 = t431;
    *(uint8_t*)0x7fff001fee91 = t432;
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
    *(uint8_t*)0x7fff001feecf = t433;
    *(uint8_t*)0x7fff001feece = t434;
    *(uint8_t*)0x7fff001feecd = t435;
    *(uint8_t*)0x7fff001feecc = t436;
    *(uint8_t*)0x7fff001feecb = t437;
    *(uint8_t*)0x7fff001feeca = t438;
    *(uint8_t*)0x7fff001feec9 = t439;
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
    *(uint8_t*)0x7fff001fee27 = t440;
    *(uint8_t*)0x7fff001fee26 = t441;
    *(uint8_t*)0x7fff001fee25 = t442;
    *(uint8_t*)0x7fff001fee24 = t443;
    *(uint8_t*)0x7fff001fee23 = t444;
    *(uint8_t*)0x7fff001fee22 = t445;
    *(uint8_t*)0x7fff001fee21 = t446;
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
    *(uint8_t*)0x7fff001fef2f = t447;
    *(uint8_t*)0x7fff001fef2e = t448;
    *(uint8_t*)0x7fff001fef2d = t449;
    *(uint8_t*)0x7fff001fef2c = t450;
    *(uint8_t*)0x7fff001fef2b = t451;
    *(uint8_t*)0x7fff001fef2a = t452;
    *(uint8_t*)0x7fff001fef29 = t453;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t454;
    *(uint8_t*)0x7fff001fef3e = t455;
    *(uint8_t*)0x7fff001fef3d = t456;
    *(uint8_t*)0x7fff001fef3c = t457;
    *(uint8_t*)0x7fff001fef3b = t458;
    *(uint8_t*)0x7fff001fef3a = t459;
    *(uint8_t*)0x7fff001fef39 = t460;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t461;
    *(uint8_t*)0x7fff001fef46 = t462;
    *(uint8_t*)0x7fff001fef45 = t463;
    *(uint8_t*)0x7fff001fef44 = t464;
    *(uint8_t*)0x7fff001fef43 = t465;
    *(uint8_t*)0x7fff001fef42 = t466;
    *(uint8_t*)0x7fff001fef41 = t467;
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
    *(uint8_t*)0x7fff001fef67 = t468;
    *(uint8_t*)0x7fff001fef66 = t469;
    *(uint8_t*)0x7fff001fef65 = t470;
    *(uint8_t*)0x7fff001fef64 = t471;
    *(uint8_t*)0x7fff001fef63 = t472;
    *(uint8_t*)0x7fff001fef62 = t473;
    *(uint8_t*)0x7fff001fef61 = t474;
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
    *(uint8_t*)0x7fff001fef97 = t475;
    *(uint8_t*)0x7fff001fef96 = t476;
    *(uint8_t*)0x7fff001fef95 = t477;
    *(uint8_t*)0x7fff001fef94 = t478;
    *(uint8_t*)0x7fff001fef93 = t479;
    *(uint8_t*)0x7fff001fef92 = t480;
    *(uint8_t*)0x7fff001fef91 = t481;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t482;
    *(uint8_t*)0x7fff001fef9e = t483;
    *(uint8_t*)0x7fff001fef9d = t484;
    *(uint8_t*)0x7fff001fef9c = t485;
    *(uint8_t*)0x7fff001fef9b = t486;
    *(uint8_t*)0x7fff001fef9a = t487;
    *(uint8_t*)0x7fff001fef99 = t488;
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
    *(uint8_t*)0x7fff001fefb7 = t489;
    *(uint8_t*)0x7fff001fefb6 = t490;
    *(uint8_t*)0x7fff001fefb5 = t491;
    *(uint8_t*)0x7fff001fefb4 = t492;
    *(uint8_t*)0x7fff001fefb3 = t493;
    *(uint8_t*)0x7fff001fefb2 = t494;
    *(uint8_t*)0x7fff001fefb1 = t495;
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

    // 0x1404177eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14261dc6a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14261dc7b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414db699: push rbp
    *(uint8_t*)0x7fff001fee37 = t468;
    *(uint8_t*)0x7fff001fee36 = t469;
    *(uint8_t*)0x7fff001fee35 = t470;
    *(uint8_t*)0x7fff001fee34 = t471;
    *(uint8_t*)0x7fff001fee33 = t472;
    *(uint8_t*)0x7fff001fee32 = t473;
    *(uint8_t*)0x7fff001fee31 = t474;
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
    *(uint8_t*)0x7fff001fedf7 = t496;
    *(uint8_t*)0x7fff001fedf6 = t497;
    *(uint8_t*)0x7fff001fedf5 = t498;
    *(uint8_t*)0x7fff001fedf4 = t499;
    *(uint8_t*)0x7fff001fedf3 = t500;
    *(uint8_t*)0x7fff001fedf2 = t501;
    *(uint8_t*)0x7fff001fedf1 = t502;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1414db6bd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t503;
    *(uint8_t*)0x7fff001fedae = t504;
    *(uint8_t*)0x7fff001fedad = t505;
    *(uint8_t*)0x7fff001fedac = t506;
    *(uint8_t*)0x7fff001fedab = t507;
    *(uint8_t*)0x7fff001fedaa = t508;
    *(uint8_t*)0x7fff001feda9 = t509;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x1414db6c9: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t510;
    *(uint8_t*)0x7fff001fed6e = t511;
    *(uint8_t*)0x7fff001fed6d = t512;
    *(uint8_t*)0x7fff001fed6c = t513;
    *(uint8_t*)0x7fff001fed6b = t514;
    *(uint8_t*)0x7fff001fed6a = t515;
    *(uint8_t*)0x7fff001fed69 = t516;
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x1414db6ea: cmp r13, rax
    *(bytes<0>*)<sym> = 0xff11b20be16064a1;

    // 0x1414db700: cmp r13, rax
    *(bytes<0>*)<sym> = 0xff11b20be16064a2;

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
    *(uint8_t*)0x7fff001feddf = t517;
    *(uint8_t*)0x7fff001fedde = t518;
    *(uint8_t*)0x7fff001feddd = t519;
    *(uint8_t*)0x7fff001feddc = t520;
    *(uint8_t*)0x7fff001feddb = t521;
    *(uint8_t*)0x7fff001fedda = t522;
    *(uint8_t*)0x7fff001fedd9 = t523;
    *(uint64_t*)0x7fff001fedd8 = v2935;

    // 0x1414db75d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t524;
    *(uint8_t*)0x7fff001fed26 = t525;
    *(uint8_t*)0x7fff001fed25 = t526;
    *(uint8_t*)0x7fff001fed24 = t527;
    *(uint8_t*)0x7fff001fed23 = t528;
    *(uint8_t*)0x7fff001fed22 = t529;
    *(uint8_t*)0x7fff001fed21 = t530;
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
    *(uint8_t*)0x7fff001fed0f = t531;
    *(uint8_t*)0x7fff001fed0e = t532;
    *(uint8_t*)0x7fff001fed0d = t533;
    *(uint8_t*)0x7fff001fed0c = t534;
    *(uint8_t*)0x7fff001fed0b = t535;
    *(uint8_t*)0x7fff001fed0a = t536;
    *(uint8_t*)0x7fff001fed09 = t537;
    *(uint64_t*)0x7fff001fed08 = v2980;

    // 0x1414db78a: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t538;
    *(uint8_t*)0x7fff001fed7e = t539;
    *(uint8_t*)0x7fff001fed7d = t540;
    *(uint8_t*)0x7fff001fed7c = t541;
    *(uint8_t*)0x7fff001fed7b = t542;
    *(uint8_t*)0x7fff001fed7a = t543;
    *(uint8_t*)0x7fff001fed79 = t544;
    *(uint64_t*)0x7fff001fed78 = v2993;

    // 0x1414db799: mov qword ptr [rdx + r14], r9
    *(uint8_t*)0x7fff001fecff = t510;
    *(uint8_t*)0x7fff001fecfe = t511;
    *(uint8_t*)0x7fff001fecfd = t512;
    *(uint8_t*)0x7fff001fecfc = t513;
    *(uint8_t*)0x7fff001fecfb = t514;
    *(uint8_t*)0x7fff001fecfa = t515;
    *(uint8_t*)0x7fff001fecf9 = t516;
    *(uint64_t*)0x7fff001fecf8 = v2831;

    // 0x1414db7be: mov qword ptr [rdx + r14], r8
    *(uint8_t*)0x7fff001fecff = t517;
    *(uint8_t*)0x7fff001fecfe = t518;
    *(uint8_t*)0x7fff001fecfd = t519;
    *(uint8_t*)0x7fff001fecfc = t520;
    *(uint8_t*)0x7fff001fecfb = t521;
    *(uint8_t*)0x7fff001fecfa = t522;
    *(uint8_t*)0x7fff001fecf9 = t523;
    *(uint64_t*)0x7fff001fecf8 = v2935;

    // 0x1414db7e3: mov qword ptr [rdx + r14], r10
    *(uint8_t*)0x7fff001fecff = t538;
    *(uint8_t*)0x7fff001fecfe = t539;
    *(uint8_t*)0x7fff001fecfd = t540;
    *(uint8_t*)0x7fff001fecfc = t541;
    *(uint8_t*)0x7fff001fecfb = t542;
    *(uint8_t*)0x7fff001fecfa = t543;
    *(uint8_t*)0x7fff001fecf9 = t544;
    *(uint64_t*)0x7fff001fecf8 = v2993;

    // 0x1414db808: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2881;

    // 0x1414db80c: mov qword ptr [rax + r14], rdi
    *(uint8_t*)0x7fff001fecff = t531;
    *(uint8_t*)0x7fff001fecfe = t532;
    *(uint8_t*)0x7fff001fecfd = t533;
    *(uint8_t*)0x7fff001fecfc = t534;
    *(uint8_t*)0x7fff001fecfb = t535;
    *(uint8_t*)0x7fff001fecfa = t536;
    *(uint8_t*)0x7fff001fecf9 = t537;
    *(uint64_t*)0x7fff001fecf8 = v2980;

    // 0x1414db850: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x2e;
    *(uint8_t*)0x7fff001fed16 = 0xc2;
    *(uint8_t*)0x7fff001fed15 = 0x86;
    *(uint8_t*)0x7fff001fed14 = 0x47;
    *(uint8_t*)0x7fff001fed13 = 0xf3;
    *(uint8_t*)0x7fff001fed12 = 0x27;
    *(uint8_t*)0x7fff001fed11 = 0xb0;
    *(uint64_t*)0x7fff001fed10 = v3183;

    // 0x1414db85e: mov qword ptr [rax + r14], rcx
    *(uint64_t*)0x7fff001fecf8 = v3196;

    // 0x1414db8a3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x272a710bfef9ed29;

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
    *(bytes<0>*)<sym> = 0x272a710bfef9ed2a;

    // 0x1414db8c5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3339;

    // 0x1414db8c9: mov qword ptr [rdx + r14], rdi
    *(uint8_t*)0x7fff001fecff = 0x2e;
    *(uint8_t*)0x7fff001fecfe = 0xc2;
    *(uint8_t*)0x7fff001fecfd = 0x86;
    *(uint8_t*)0x7fff001fecfc = 0x47;
    *(uint8_t*)0x7fff001fecfb = 0xf3;
    *(uint8_t*)0x7fff001fecfa = 0x27;
    *(uint8_t*)0x7fff001fecf9 = 0xb0;
    *(uint64_t*)0x7fff001fecf8 = v3206;

    // 0x1414db8fa: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x12feb053dee71749;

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
    *(bytes<0>*)<sym> = 0x12feb053dee7174a;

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
    *(bytes<0>*)<sym> = t545;

    // 0x1414db9f4: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t546;
    *(uint8_t*)0x7fff001fed2e = t547;
    *(uint8_t*)0x7fff001fed2d = t548;
    *(uint8_t*)0x7fff001fed2c = t549;
    *(uint8_t*)0x7fff001fed2b = t550;
    *(uint8_t*)0x7fff001fed2a = t551;
    *(uint8_t*)0x7fff001fed29 = t552;
    *(uint64_t*)0x7fff001fed28 = v3566;

    // 0x1414dba2a: cmp rbx, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x1414dba31: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t546;
    *(uint8_t*)0x7fff001fedbe = t547;
    *(uint8_t*)0x7fff001fedbd = t548;
    *(uint8_t*)0x7fff001fedbc = t549;
    *(uint8_t*)0x7fff001fedbb = t550;
    *(uint8_t*)0x7fff001fedba = t551;
    *(uint8_t*)0x7fff001fedb9 = t552;
    *(uint64_t*)0x7fff001fedb8 = v3785;

    // 0x1414dba64: mov r15d, r9d
    *(bytes<0>*)<sym> = t554;

    // 0x1414dba77: cmp rbx, rax
    *(bytes<0>*)<sym> = t555;

    // 0x1414dba7e: mov dword ptr [rbp - 0x44], r9d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t556;
    *(uint32_t*)0x7fff001fedec = t557;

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
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x1414dbb35: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t560;
    *(uint8_t*)0x7fff001fed92 = t561;
    *(uint8_t*)0x7fff001fed91 = t562;
    *(uint8_t*)0x7fff001fed90 = v4090;
    *(uint32_t*)0x7fff001fed90 = v4091;

    // 0x1414dbb3b: and eax, r9d
    *(bytes<0>*)<sym> = t563;

    // 0x1414dbb47: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = t564;

    // 0x1414dbb80: cmp r15, rcx
    *(bytes<0>*)<sym> = t565;

    // 0x1414dbb8b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4200;

    // 0x1414dbb8f: mov edx, esi
    *(bytes<0>*)<sym> = t564;

    // 0x1414dbb91: and edx, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x1414dbb93: or edx, eax
    *(bytes<0>*)<sym> = t567;

    // 0x1414dbbcf: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4300;

    // 0x1414dbc54: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t568;
    *(uint8_t*)0x7fff001fede6 = t569;
    *(uint8_t*)0x7fff001fede5 = t570;
    *(uint8_t*)0x7fff001fede4 = t571;
    *(uint8_t*)0x7fff001fede3 = t572;
    *(uint8_t*)0x7fff001fede2 = t573;
    *(uint8_t*)0x7fff001fede1 = t574;
    *(uint64_t*)0x7fff001fede0 = v4266;

    // 0x1414dbd01: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0xa9;
    *(uint8_t*)0x7fff001fed9e = 0xad;
    *(uint8_t*)0x7fff001fed9d = 0x6;
    *(uint8_t*)0x7fff001fed9c = 0x60;
    *(uint8_t*)0x7fff001fed9b = 0x24;
    *(uint8_t*)0x7fff001fed9a = 0x70;
    *(uint8_t*)0x7fff001fed99 = 0x2c;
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
    *(bytes<0>*)<sym> = 0xb8e9456da718036d;

    // 0x1414dc014: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001ff00f = 0x81;
    *(uint8_t*)0x7fff001ff00e = 0x5b;
    *(uint8_t*)0x7fff001ff00d = 0xcb;
    *(uint8_t*)0x7fff001ff00c = 0x6e;
    *(uint8_t*)0x7fff001ff00b = 0x7c;
    *(uint8_t*)0x7fff001ff00a = 0x38;
    *(uint8_t*)0x7fff001ff009 = 0x24;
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
    *(bytes<0>*)<sym> = t575;

    // 0x1414dc11a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t576;
    *(uint8_t*)0x7fff001fee16 = t577;
    *(uint8_t*)0x7fff001fee15 = t578;
    *(uint8_t*)0x7fff001fee14 = t579;
    *(uint8_t*)0x7fff001fee13 = t580;
    *(uint8_t*)0x7fff001fee12 = t581;
    *(uint8_t*)0x7fff001fee11 = t582;
    *(uint64_t*)0x7fff001fee10 = v5877;

    // 0x1414dc14d: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t583;
    *(uint8_t*)0x7fff001fed56 = t584;
    *(uint8_t*)0x7fff001fed55 = t585;
    *(uint8_t*)0x7fff001fed54 = t586;
    *(uint8_t*)0x7fff001fed53 = t587;
    *(uint8_t*)0x7fff001fed52 = t588;
    *(uint8_t*)0x7fff001fed51 = t589;
    *(uint64_t*)0x7fff001fed50 = v5948;

    // 0x1414dc25a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xce;

    // 0x1414dc278: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6299;

    // 0x1414dc28b: and eax, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x1414dc33b: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x2e;
    *(uint8_t*)0x7fff001fed5e = 0xc2;
    *(uint8_t*)0x7fff001fed5d = 0x86;
    *(uint8_t*)0x7fff001fed5c = 0x47;
    *(uint8_t*)0x7fff001fed5b = 0xf3;
    *(uint8_t*)0x7fff001fed5a = 0x27;
    *(uint8_t*)0x7fff001fed59 = 0xb0;
    *(uint64_t*)0x7fff001fed58 = v6423;

    // 0x1414dc3e5: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6728;

    // 0x1414dc452: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x2e;
    *(uint8_t*)0x7fff001fed8e = 0xc2;
    *(uint8_t*)0x7fff001fed8d = 0x86;
    *(uint8_t*)0x7fff001fed8c = 0x47;
    *(uint8_t*)0x7fff001fed8b = 0xf3;
    *(uint8_t*)0x7fff001fed8a = 0x27;
    *(uint8_t*)0x7fff001fed89 = 0xb0;
    *(uint64_t*)0x7fff001fed88 = v5177;

    // 0x1414dc466: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t591;
    *(uint8_t*)0x7fff001fee06 = t592;
    *(uint8_t*)0x7fff001fee05 = t593;
    *(uint8_t*)0x7fff001fee04 = t594;
    *(uint8_t*)0x7fff001fee03 = t595;
    *(uint8_t*)0x7fff001fee02 = t596;
    *(uint8_t*)0x7fff001fee01 = t597;
    *(uint64_t*)0x7fff001fee00 = v6907;

    // 0x1414dc4d3: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t598;
    *(uint8_t*)0x7fff001fedfe = t599;
    *(uint8_t*)0x7fff001fedfd = t600;
    *(uint8_t*)0x7fff001fedfc = t601;
    *(uint8_t*)0x7fff001fedfb = t602;
    *(uint8_t*)0x7fff001fedfa = t603;
    *(uint8_t*)0x7fff001fedf9 = t604;
    *(uint64_t*)0x7fff001fedf8 = v6691;

    // 0x1414dc503: lea ecx, [rsi + rdi]
    *(bytes<0>*)<sym> = t605;

    // 0x1414dc51c: cmp sil, cl
    *(bytes<0>*)<sym> = t606;

    // 0x1414dc523: cmp cl, bl
    *(bytes<0>*)<sym> = t607;

    // 0x1414dc540: movzx esi, bl
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x1414dc561: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t610;
    *(uint8_t*)0x7fff001fedb6 = t611;
    *(uint8_t*)0x7fff001fedb5 = t612;
    *(uint8_t*)0x7fff001fedb4 = t613;
    *(uint8_t*)0x7fff001fedb3 = t614;
    *(uint8_t*)0x7fff001fedb2 = t615;
    *(uint8_t*)0x7fff001fedb1 = t616;
    *(uint64_t*)0x7fff001fedb0 = v7282;

    // 0x1414dc5bd: mov ebx, r10d
    *(bytes<0>*)<sym> = t617;

    // 0x1414dc5c0: and ebx, r15d
    *(bytes<0>*)<sym> = t618;

    // 0x1414dc5c3: mov edx, r10d
    *(bytes<0>*)<sym> = t617;

    // 0x1414dc5c6: and edx, 0x2a35908
    *(bytes<0>*)<sym> = t619;

    // 0x1414dc5cc: add edx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x1414dc5ce: lea r9d, [r10 + 0xaa35908]
    *(bytes<0>*)<sym> = t621;

    // 0x1414dc5d5: and r9d, r15d
    *(bytes<0>*)<sym> = t622;

    // 0x1414dc5d8: neg edx
    *(bytes<0>*)<sym> = t623;

    // 0x1414dc5da: lea r11d, [r10 + rdx]
    *(bytes<0>*)<sym> = t624;

    // 0x1414dc5de: add r11d, 0xaa35908
    *(bytes<0>*)<sym> = t625;

    // 0x1414dc5e5: and r11d, r15d
    *(bytes<0>*)<sym> = t626;

    // 0x1414dc5ef: mov esi, edx
    *(bytes<0>*)<sym> = t627;

    // 0x1414dc5f1: and esi, r15d
    *(bytes<0>*)<sym> = t628;

    // 0x1414dc5fb: and r8d, 0x6801905
    *(bytes<0>*)<sym> = t629;

    // 0x1414dc604: cmp r11d, r9d
    *(bytes<0>*)<sym> = t630;

    // 0x1414dc60b: cmp r9d, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x1414dc60e: adc edx, 0x3400c82
    *(bytes<0>*)<sym> = t632;

    // 0x1414dc617: sub r9d, r8d
    *(bytes<0>*)<sym> = t633;

    // 0x1414dc61a: sub r9d, edi
    *(bytes<0>*)<sym> = t634;

    // 0x1414dc627: and ebx, r15d
    *(bytes<0>*)<sym> = t635;

    // 0x1414dc639: and edx, r15d
    *(bytes<0>*)<sym> = t636;

    // 0x1414dc63c: add r8d, edi
    *(bytes<0>*)<sym> = t637;

    // 0x1414dc63f: neg r8d
    *(bytes<0>*)<sym> = t638;

    // 0x1414dc642: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t639;

    // 0x1414dc650: cmp ebx, edx
    *(bytes<0>*)<sym> = t640;

    // 0x1414dc65b: cmp edx, esi
    *(bytes<0>*)<sym> = t641;

    // 0x1414dc668: movzx edx, r9b
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x1414dc680: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t644;
    *(uint8_t*)0x7fff001fedae = t645;
    *(uint8_t*)0x7fff001fedad = t646;
    *(uint8_t*)0x7fff001fedac = t647;
    *(uint8_t*)0x7fff001fedab = t648;
    *(uint8_t*)0x7fff001fedaa = t649;
    *(uint8_t*)0x7fff001feda9 = t650;
    *(uint64_t*)0x7fff001feda8 = v7721;

    // 0x1414dc6a1: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6905;

    // 0x1414dc6ac: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t651;
    *(uint8_t*)0x7fff001fedbe = t652;
    *(uint8_t*)0x7fff001fedbd = t653;
    *(uint8_t*)0x7fff001fedbc = t654;
    *(uint8_t*)0x7fff001fedbb = t655;
    *(uint8_t*)0x7fff001fedba = t656;
    *(uint8_t*)0x7fff001fedb9 = t657;
    *(uint64_t*)0x7fff001fedb8 = v7808;

    // 0x1414dc6c1: or eax, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x1414dc6c3: lea esi, [rcx + r13]
    *(bytes<0>*)<sym> = t659;

    // 0x1414dc6c7: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = t660;
    *(uint8_t*)0x7fff001fed96 = t661;
    *(uint8_t*)0x7fff001fed95 = t662;
    *(uint8_t*)0x7fff001fed94 = t663;
    *(uint32_t*)0x7fff001fed94 = v7841;

    // 0x1414dc6d3: sub r10d, eax
    *(bytes<0>*)<sym> = t664;

    // 0x1414dc6d6: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t665;
    *(uint8_t*)0x7fff001fedce = t666;
    *(uint8_t*)0x7fff001fedcd = t667;
    *(uint8_t*)0x7fff001fedcc = t668;
    *(uint8_t*)0x7fff001fedcb = t669;
    *(uint8_t*)0x7fff001fedca = t670;
    *(uint8_t*)0x7fff001fedc9 = t671;
    *(uint64_t*)0x7fff001fedc8 = v7856;

    // 0x1414dc6e4: and esi, edx
    *(bytes<0>*)<sym> = t672;

    // 0x1414dc6e6: and r10d, edx
    *(bytes<0>*)<sym> = t673;

    // 0x1414dc700: lea r8d, [rax + r9]
    *(bytes<0>*)<sym> = t674;

    // 0x1414dc704: or eax, r9d
    *(bytes<0>*)<sym> = t675;

    // 0x1414dc70a: cmp ecx, esi
    *(bytes<0>*)<sym> = t676;

    // 0x1414dc712: cmp r10d, esi
    *(bytes<0>*)<sym> = t677;

    // 0x1414dc719: add r8d, r15d
    *(bytes<0>*)<sym> = t678;

    // 0x1414dc71f: and ecx, edx
    *(bytes<0>*)<sym> = t679;

    // 0x1414dc721: sub r8d, eax
    *(bytes<0>*)<sym> = t680;

    // 0x1414dc724: sub r8d, edi
    *(bytes<0>*)<sym> = t681;

    // 0x1414dc727: and edx, r8d
    *(bytes<0>*)<sym> = t682;

    // 0x1414dc745: or ebx, esi
    *(bytes<0>*)<sym> = t683;

    // 0x1414dc74a: cmp r11d, ecx
    *(bytes<0>*)<sym> = t684;

    // 0x1414dc751: add r9d, r15d
    *(bytes<0>*)<sym> = t685;

    // 0x1414dc757: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t686;

    // 0x1414dc762: and r11d, r15d
    *(bytes<0>*)<sym> = t687;

    // 0x1414dc765: or r11d, r14d
    *(bytes<0>*)<sym> = t688;

    // 0x1414dc76b: cmp edx, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x1414dc771: add eax, edi
    *(bytes<0>*)<sym> = t690;

    // 0x1414dc773: neg eax
    *(bytes<0>*)<sym> = t691;

    // 0x1414dc777: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t692;

    // 0x1414dc77f: and ecx, edi
    *(bytes<0>*)<sym> = t693;

    // 0x1414dc781: or ecx, r9d
    *(bytes<0>*)<sym> = t694;

    // 0x1414dc784: add ecx, ebx
    *(bytes<0>*)<sym> = t695;

    // 0x1414dc786: add r8d, esi
    *(bytes<0>*)<sym> = t696;

    // 0x1414dc789: add r8d, r11d
    *(bytes<0>*)<sym> = t697;

    // 0x1414dc78c: sub r8d, ecx
    *(bytes<0>*)<sym> = t698;

    // 0x1414dc7b0: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t699;
    *(uint8_t*)0x7fff001fedc6 = t700;
    *(uint8_t*)0x7fff001fedc5 = t701;
    *(uint8_t*)0x7fff001fedc4 = t702;
    *(uint8_t*)0x7fff001fedc3 = t602;
    *(uint8_t*)0x7fff001fedc2 = t603;
    *(uint8_t*)0x7fff001fedc1 = t604;
    *(uint64_t*)0x7fff001fedc0 = v8260;

    // 0x1414dc82e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8424;

    // 0x1414dc83c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t703;
    *(uint8_t*)0x7fff001fedde = t704;
    *(uint8_t*)0x7fff001feddd = t705;
    *(uint8_t*)0x7fff001feddc = t706;
    *(uint8_t*)0x7fff001feddb = t707;
    *(uint8_t*)0x7fff001fedda = t708;
    *(uint8_t*)0x7fff001fedd9 = t709;
    *(uint64_t*)0x7fff001fedd8 = v8446;

    // 0x1414dc869: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v8487;

    // 0x1414dc884: and edx, edi
    *(bytes<0>*)<sym> = t710;

    // 0x1414dc88a: and r13d, edi
    *(bytes<0>*)<sym> = t711;

    // 0x1414dc8a1: lea r11d, [r15 + rcx]
    *(bytes<0>*)<sym> = t712;

    // 0x1414dc8a5: or r15d, ecx
    *(bytes<0>*)<sym> = t713;

    // 0x1414dc8aa: cmp eax, edx
    *(bytes<0>*)<sym> = t714;

    // 0x1414dc8b4: cmp r13d, eax
    *(bytes<0>*)<sym> = t715;

    // 0x1414dc8ba: add r11d, esi
    *(bytes<0>*)<sym> = t716;

    // 0x1414dc8c0: and ebx, edi
    *(bytes<0>*)<sym> = t717;

    // 0x1414dc8c2: sub r11d, r15d
    *(bytes<0>*)<sym> = t718;

    // 0x1414dc8c5: sub r11d, edx
    *(bytes<0>*)<sym> = t719;

    // 0x1414dc8c8: and edi, r11d
    *(bytes<0>*)<sym> = t720;

    // 0x1414dc8ea: cmp r10d, ebx
    *(bytes<0>*)<sym> = t721;

    // 0x1414dc8f1: add ecx, esi
    *(bytes<0>*)<sym> = t722;

    // 0x1414dc8f3: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t723;

    // 0x1414dc902: cmp edi, ebx
    *(bytes<0>*)<sym> = t724;

    // 0x1414dc907: add r15d, edx
    *(bytes<0>*)<sym> = t725;

    // 0x1414dc90a: neg r15d
    *(bytes<0>*)<sym> = t726;

    // 0x1414dc90d: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t727;

    // 0x1414dc934: movzx ecx, r11b
    *(bytes<0>*)<sym> = t728;
    *(bytes<0>*)<sym> = t729;

    // 0x1414dc988: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0xf327b09a;

    // 0x1414dc996: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414dc9be: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0xc286480;

    // 0x1414dc9cc: cmp r11d, edx
    *(bytes<0>*)<sym> = 0xc286480;

    // 0x1414dc9d4: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xf3d00000;

    // 0x1414dc9e2: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = t730;
    *(uint8_t*)0x7fff001fee46 = t731;
    *(uint8_t*)0x7fff001fee45 = t732;
    *(uint8_t*)0x7fff001fee44 = t733;
    *(uint8_t*)0x7fff001fee43 = t734;
    *(uint8_t*)0x7fff001fee42 = t735;
    *(uint8_t*)0x7fff001fee41 = t736;
    *(uint64_t*)0x7fff001fee40 = v9083;

    // 0x1414dc9e9: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t737;
    *(uint8_t*)0x7fff001fee4e = t738;
    *(uint8_t*)0x7fff001fee4d = t739;
    *(uint8_t*)0x7fff001fee4c = t740;
    *(uint8_t*)0x7fff001fee4b = t741;
    *(uint8_t*)0x7fff001fee4a = t742;
    *(uint8_t*)0x7fff001fee49 = t743;
    *(uint64_t*)0x7fff001fee48 = v9096;

    // 0x1414dc9f1: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t744;
    *(uint8_t*)0x7fff001fee76 = t745;
    *(uint8_t*)0x7fff001fee75 = t746;
    *(uint8_t*)0x7fff001fee74 = t747;
    *(uint8_t*)0x7fff001fee73 = t748;
    *(uint8_t*)0x7fff001fee72 = t749;
    *(uint8_t*)0x7fff001fee71 = t750;
    *(uint64_t*)0x7fff001fee70 = v9109;

    // 0x1414dc9f5: mov qword ptr [rdi + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t751;
    *(uint8_t*)0x7fff001fee96 = t752;
    *(uint8_t*)0x7fff001fee95 = t753;
    *(uint8_t*)0x7fff001fee94 = t754;
    *(uint8_t*)0x7fff001fee93 = t755;
    *(uint8_t*)0x7fff001fee92 = t756;
    *(uint8_t*)0x7fff001fee91 = t757;
    *(uint64_t*)0x7fff001fee90 = v8388;

    // 0x1414dc9fd: mov qword ptr [rdi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t758;
    *(uint8_t*)0x7fff001feece = t759;
    *(uint8_t*)0x7fff001feecd = t760;
    *(uint8_t*)0x7fff001feecc = t761;
    *(uint8_t*)0x7fff001feecb = t762;
    *(uint8_t*)0x7fff001feeca = t763;
    *(uint8_t*)0x7fff001feec9 = t764;
    *(uint64_t*)0x7fff001feec8 = v9133;

    // 0x1414dca08: mov qword ptr [rdi + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9146;

    // 0x1414dca19: test eax, 0xff00001
    *(bytes<0>*)<sym> = 0x3d00000;

    // 0x1414dca67: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t765;
    *(uint8_t*)0x7fff001fef2e = t766;
    *(uint8_t*)0x7fff001fef2d = t767;
    *(uint8_t*)0x7fff001fef2c = t768;
    *(uint8_t*)0x7fff001fef2b = t769;
    *(uint8_t*)0x7fff001fef2a = t770;
    *(uint8_t*)0x7fff001fef29 = t771;
    *(uint64_t*)0x7fff001fef28 = v9292;

    // 0x1414dcad2: movzx eax, al
    *(bytes<0>*)<sym> = t772;
    *(bytes<0>*)<sym> = t773;

    // 0x1414dcafa: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t774;
    *(uint8_t*)0x7fff001fef36 = t775;
    *(uint8_t*)0x7fff001fef35 = t776;
    *(uint8_t*)0x7fff001fef34 = t777;
    *(uint8_t*)0x7fff001fef33 = t778;
    *(uint8_t*)0x7fff001fef32 = t779;
    *(uint8_t*)0x7fff001fef31 = t780;
    *(uint64_t*)0x7fff001fef30 = v9444;

    // 0x1414dcb21: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t781;
    *(uint8_t*)0x7fff001fef96 = t782;
    *(uint8_t*)0x7fff001fef95 = t783;
    *(uint8_t*)0x7fff001fef94 = t784;
    *(uint8_t*)0x7fff001fef93 = t785;
    *(uint8_t*)0x7fff001fef92 = t786;
    *(uint8_t*)0x7fff001fef91 = t787;
    *(uint64_t*)0x7fff001fef90 = v9481;

    // 0x1414dcb41: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t788;
    *(uint8_t*)0x7fff001fef9e = t789;
    *(uint8_t*)0x7fff001fef9d = t790;
    *(uint8_t*)0x7fff001fef9c = t791;
    *(uint8_t*)0x7fff001fef9b = t792;
    *(uint8_t*)0x7fff001fef9a = t793;
    *(uint8_t*)0x7fff001fef99 = t794;
    *(uint64_t*)0x7fff001fef98 = v9516;

    // 0x1414dcbc0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t795;
    *(uint8_t*)0x7fff001fefb6 = t796;
    *(uint8_t*)0x7fff001fefb5 = t797;
    *(uint8_t*)0x7fff001fefb4 = t798;
    *(uint8_t*)0x7fff001fefb3 = t799;
    *(uint8_t*)0x7fff001fefb2 = t800;
    *(uint8_t*)0x7fff001fefb1 = t801;
    *(uint64_t*)0x7fff001fefb0 = v9682;

    // 0x1414dcbfa: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t802;
    *(uint8_t*)0x7fff001fefde = t803;
    *(uint8_t*)0x7fff001fefdd = t804;
    *(uint8_t*)0x7fff001fefdc = t805;
    *(uint8_t*)0x7fff001fefdb = t806;
    *(uint8_t*)0x7fff001fefda = t807;
    *(uint8_t*)0x7fff001fefd9 = t808;
    *(uint64_t*)0x7fff001fefd8 = v9737;

    // 0x1403d58ad: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x1403d58b2;

    // 0x1403d58ba: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x58;
    *(uint64_t*)0x7fff001feff8 = 0x1403d58be;

    // 0x815bcb6e7c3824a4: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t809;
    *(uint8_t*)0x815bcb6e7c3824a4 = t809;

    // 0x815bcb6e7c3824a6: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t810;
    *(uint8_t*)0x815bcb6e7c3824a4 = t810;

    // 0x815bcb6e7c3824a8: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t811;
    *(uint8_t*)0x815bcb6e7c3824a4 = t811;

    // 0x815bcb6e7c3824aa: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t812;
    *(uint8_t*)0x815bcb6e7c3824a4 = t812;

    // 0x815bcb6e7c3824ac: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t813;
    *(uint8_t*)0x815bcb6e7c3824a4 = t813;

    // 0x815bcb6e7c3824ae: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t814;
    *(uint8_t*)0x815bcb6e7c3824a4 = t814;

    // 0x815bcb6e7c3824b0: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t815;
    *(uint8_t*)0x815bcb6e7c3824a4 = t815;

    // 0x815bcb6e7c3824b2: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t816;
    *(uint8_t*)0x815bcb6e7c3824a4 = t816;

    // 0x815bcb6e7c3824b4: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t817;
    *(uint8_t*)0x815bcb6e7c3824a4 = t817;

    // 0x815bcb6e7c3824b6: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t818;
    *(uint8_t*)0x815bcb6e7c3824a4 = t818;

    // 0x815bcb6e7c3824b8: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t819;
    *(uint8_t*)0x815bcb6e7c3824a4 = t819;

    // 0x815bcb6e7c3824ba: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t820;
    *(uint8_t*)0x815bcb6e7c3824a4 = t820;

    // 0x815bcb6e7c3824bc: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t821;
    *(uint8_t*)0x815bcb6e7c3824a4 = t821;

    // 0x815bcb6e7c3824be: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t822;
    *(uint8_t*)0x815bcb6e7c3824a4 = t822;

    // 0x815bcb6e7c3824c0: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t823;
    *(uint8_t*)0x815bcb6e7c3824a4 = t823;

    // 0x815bcb6e7c3824c2: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t824;
    *(uint8_t*)0x815bcb6e7c3824a4 = t824;

    // 0x815bcb6e7c3824c4: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t825;
    *(uint8_t*)0x815bcb6e7c3824a4 = t825;

    // 0x815bcb6e7c3824c6: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t826;
    *(uint8_t*)0x815bcb6e7c3824a4 = t826;

    // 0x815bcb6e7c3824c8: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t827;
    *(uint8_t*)0x815bcb6e7c3824a4 = t827;

    // 0x815bcb6e7c3824ca: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t828;
    *(uint8_t*)0x815bcb6e7c3824a4 = t828;

    // 0x815bcb6e7c3824cc: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t829;
    *(uint8_t*)0x815bcb6e7c3824a4 = t829;

    // 0x815bcb6e7c3824ce: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t830;
    *(uint8_t*)0x815bcb6e7c3824a4 = t830;

    // 0x815bcb6e7c3824d0: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t831;
    *(uint8_t*)0x815bcb6e7c3824a4 = t831;

    // 0x815bcb6e7c3824d2: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t832;
    *(uint8_t*)0x815bcb6e7c3824a4 = t832;

    // 0x815bcb6e7c3824d4: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t833;
    *(uint8_t*)0x815bcb6e7c3824a4 = t833;

    // 0x815bcb6e7c3824d6: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t834;
    *(uint8_t*)0x815bcb6e7c3824a4 = t834;

    // 0x815bcb6e7c3824d8: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t835;
    *(uint8_t*)0x815bcb6e7c3824a4 = t835;

    // 0x815bcb6e7c3824da: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t836;
    *(uint8_t*)0x815bcb6e7c3824a4 = t836;

    // 0x815bcb6e7c3824dc: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t837;
    *(uint8_t*)0x815bcb6e7c3824a4 = t837;

    // 0x815bcb6e7c3824de: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t838;
    *(uint8_t*)0x815bcb6e7c3824a4 = t838;

    // 0x815bcb6e7c3824e0: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t839;
    *(uint8_t*)0x815bcb6e7c3824a4 = t839;

    // 0x815bcb6e7c3824e2: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t840;
    *(uint8_t*)0x815bcb6e7c3824a4 = t840;

    // 0x815bcb6e7c3824e4: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t841;
    *(uint8_t*)0x815bcb6e7c3824a4 = t841;

    // 0x815bcb6e7c3824e6: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t842;
    *(uint8_t*)0x815bcb6e7c3824a4 = t842;

    // 0x815bcb6e7c3824e8: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t843;
    *(uint8_t*)0x815bcb6e7c3824a4 = t843;

    // 0x815bcb6e7c3824ea: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t844;
    *(uint8_t*)0x815bcb6e7c3824a4 = t844;

    // 0x815bcb6e7c3824ec: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t845;
    *(uint8_t*)0x815bcb6e7c3824a4 = t845;

    // 0x815bcb6e7c3824ee: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t846;
    *(uint8_t*)0x815bcb6e7c3824a4 = t846;

    // 0x815bcb6e7c3824f0: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t847;
    *(uint8_t*)0x815bcb6e7c3824a4 = t847;

    // 0x815bcb6e7c3824f2: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t848;
    *(uint8_t*)0x815bcb6e7c3824a4 = t848;

    // 0x815bcb6e7c3824f4: add byte ptr [rax], al
    *(uint8_t*)0x815bcb6e7c3824a4 = t849;
    *(uint8_t*)0x815bcb6e7c3824a4 = t849;
```
