# Devirtualized pseudocode — chain driver_1404033b5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404033b5` |
| seed | `0xf6ada7c05f5f2368` |
| insns_emulated | `3719` |
| expected_insns | `1071` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x80edf6ce1e3c2010` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1037 |
| raw mem_writes | 6399 |
| stmts after lifting | 2422 |
| constant-only writes before fold | 1114 |
| constant-only writes after fold  | 1114 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 507 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x8e070182b8ad19a6
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x80edf6ce1e3c2012
```

## CSE common sub-expressions

```
    t1 = (v3475 + v3104)
    t2 = (v3495 - v3130)
    t3 = (v3877 ^ v3873)
    t4 = (v3879 * v3873)
    t5 = (v3890 >> 0x3c)
    t6 = (v3899 >> 0x20)
    t7 = (v3901 >> (zext<64>(extract<7:0>(v3892)) & 0x3f))
    t8 = (v3908 ^ v3886)
    t9 = (v3924 ^ v3922)
   t10 = (v3926 * v3922)
   t11 = (v3937 >> 0x3c)
   t12 = (v3946 >> 0x20)
   t13 = (v3948 >> (zext<64>(extract<7:0>(v3939)) & 0x3f))
   t14 = (v3915 * v3873)
   t15 = (v3955 ^ v3933)
   t16 = (v3966 * v3922)
   t17 = (v3962 ^ v3973)
   t18 = (v3986 ^ v3984)
   t19 = (v3990 * v3984)
   t20 = (v4001 >> 0x3c)
   t21 = (v4010 >> 0x20)
   t22 = (v4012 >> (zext<64>(extract<7:0>(v4003)) & 0x3f))
   t23 = (v4026 + v3977)
   t24 = (v4019 ^ v3997)
   t25 = (v4036 * v3984)
   t26 = (v4043 ^ v3973)
   t27 = (v4054 ^ v4047)
   t28 = (v4065 ^ v4063)
   t29 = (v4067 * v4063)
   t30 = (v4078 >> 0x3c)
   t31 = (v4087 >> 0x20)
   t32 = (v4089 >> (zext<64>(extract<7:0>(v4080)) & 0x3f))
   t33 = (v4096 ^ v4074)
   t34 = (v4103 * v4063)
   t35 = (v4110 ^ v3973)
   t36 = (v4121 ^ v4114)
   t37 = (v4123 | v4056)
   t38 = concat(0x0, ((v4157 == 1) ? 0x1 : 0x0))
   t39 = (v4163 ^ v4161)
   t40 = (v4165 * v4161)
   t41 = (v4176 >> 0x3c)
   t42 = (v4185 >> 0x20)
   t43 = (v4187 >> (zext<64>(extract<7:0>(v4178)) & 0x3f))
   t44 = (v4194 ^ v4172)
   t45 = (v4201 * v4161)
   t46 = (v4208 ^ v3973)
   t47 = concat(0x0, ((v4227 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4233)
   t49 = (v4234 * v4028)
   t50 = (v4251 ^ v4247)
   t51 = (v4253 * v4247)
   t52 = (v4264 >> 0x3c)
   t53 = (v4273 >> 0x20)
   t54 = (v4275 >> (zext<64>(extract<7:0>(v4266)) & 0x3f))
   t55 = (v4282 ^ v4260)
   t56 = (v4298 ^ v4296)
   t57 = (v4302 * v4296)
   t58 = (v4313 >> 0x3c)
   t59 = (v4322 >> 0x20)
   t60 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
   t61 = (v4289 * v4247)
   t62 = (v4331 ^ v4309)
   t63 = (v4342 * v4296)
   t64 = (v4338 ^ v4349)
   t65 = (v4362 ^ v4360)
   t66 = (v4364 * v4360)
   t67 = (v4375 >> 0x3c)
   t68 = (v4384 >> 0x20)
   t69 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t70 = (v4400 ^ v4353)
   t71 = (v4393 ^ v4371)
   t72 = (v4409 * v4360)
   t73 = (v4416 ^ v4349)
   t74 = (v4427 ^ v4420)
   t75 = (v4429 | v4402)
   t76 = (v4445 ^ v4443)
   t77 = (v4447 * v4443)
   t78 = (v4458 >> 0x3c)
   t79 = (v4467 >> 0x20)
   t80 = (v4469 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
   t81 = (v4476 ^ v4454)
   t82 = (v4483 * v4443)
   t83 = (v4490 ^ v4349)
   t84 = (v4501 ^ v4494)
   t85 = (v4545 - v4245)
   t86 = (v4558 + 0x3f852)
   t87 = (v4503 | v4436)
   t88 = concat(0x0, ((v4594 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4604)
   t90 = (v4627 ^ v4625)
   t91 = (v4629 * v4625)
   t92 = (v4640 >> 0x3c)
   t93 = (v4649 >> 0x20)
   t94 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
   t95 = (v4658 ^ v4636)
   t96 = (v4665 * v4625)
   t97 = (v4672 ^ v4349)
   t98 = (v4574 + v4245)
   t99 = (v4702 - v4694)
  t100 = (v4712 + v4704)
  t101 = (v4726 ^ v4722)
  t102 = (v4728 * v4722)
  t103 = (v4739 >> 0x3c)
  t104 = (v4748 >> 0x20)
  t105 = (v4750 >> (zext<64>(extract<7:0>(v4741)) & 0x3f))
  t106 = (v4757 ^ v4735)
  t107 = (v4300 ^ v4771)
  t108 = (v4773 * v4771)
  t109 = (v4784 >> 0x3c)
  t110 = (v4793 >> 0x20)
  t111 = (v4795 >> (zext<64>(extract<7:0>(v4786)) & 0x3f))
  t112 = (v4764 * v4722)
  t113 = (v4802 ^ v4780)
  t114 = (v4813 * v4771)
  t115 = (v4809 ^ v4820)
  t116 = (v4833 ^ v4831)
  t117 = (v4835 * v4831)
  t118 = (v4846 >> 0x3c)
  t119 = (v4855 >> 0x20)
  t120 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
  t121 = (v4871 ^ v4824)
  t122 = (v4864 ^ v4842)
  t123 = (v4880 * v4831)
  t124 = (v4887 ^ v4820)
  t125 = (v4898 ^ v4891)
  t126 = (v4900 | v4873)
  t127 = (v4916 ^ v4914)
  t128 = (v4920 * v4914)
  t129 = (v4931 >> 0x3c)
  t130 = (v4940 >> 0x20)
  t131 = (v4942 >> (zext<64>(extract<7:0>(v4933)) & 0x3f))
  t132 = (v4949 ^ v4927)
  t133 = (v4956 * v4914)
  t134 = (v4963 ^ v4820)
  t135 = (v4974 ^ v4967)
  t136 = (v4714 * v4612)
  t137 = (v4694 + v4983)
  t138 = (v5030 - v5022)
  t139 = (v4976 | v4907)
  t140 = concat(0x0, ((v5069 == 1) ? 0x1 : 0x0))
  t141 = (v5075 ^ v5073)
  t142 = (v5077 * v5073)
  t143 = (v5088 >> 0x3c)
  t144 = (v5097 >> 0x20)
  t145 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
  t146 = (v5106 ^ v5084)
  t147 = (v5131 * v5073)
  t148 = (v5138 ^ v4820)
  t149 = (v5160 - v5022)
  t150 = (v5178 + v5170)
  t151 = (v5213 - v5205)
  t152 = (v5631 - v5022)
  t153 = (v5665 + v5657)
  t154 = (v5675 + v5677)
  t155 = (v5698 + v5679)
  t156 = (v5700 + v4983)
  t157 = (v5724 + v5764)
  t158 = (v5797 * v5856)
  t159 = zext<?>(v5890)
  t160 = zext<?>(v5893)
  t161 = zext<?>(v5903)
  t162 = zext<?>(v5906)
  t163 = zext<?>(v5914)
  t164 = zext<?>(v5923)
  t165 = zext<?>(v5932)
  t166 = zext<?>(v5940)
  t167 = zext<?>(v5949)
  t168 = zext<?>(v5952)
  t169 = zext<?>(v5961)
  t170 = (v5969 >> 0x17)
  t171 = zext<?>(v5978)
  t172 = zext<?>(v5981)
  t173 = (v5989 >> 0x16)
  t174 = zext<?>(v5998)
  t175 = concat(0x0, (((~(v6015) & ~(v6019)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v6031)
  t177 = zext<?>(v6042)
  t178 = zext<?>(v6051)
  t179 = (v6052 << 0x17)
  t180 = (v6062 | v5962)
  t181 = zext<?>(v6076)
  t182 = zext<?>(v6084)
  t183 = (v6092 >> 0x2e)
  t184 = (v6101 >> 0x2d)
  t185 = zext<?>(v6110)
  t186 = zext<?>(v6118)
  t187 = zext<?>(v6126)
  t188 = concat(0x0, ((v6147 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v6151)
  t190 = concat(0x0, (((~(v6168) & ~(v6172)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6176)
  t192 = zext<?>(v6184)
  t193 = zext<?>(v6200)
  t194 = zext<?>(v6226)
  t195 = (v6235 & v6069)
  t196 = zext<?>(v6244)
  t197 = (v6245 << 0x2e)
  t198 = (v6237 | v6253)
  t199 = (v6267 * v5793)
  t200 = (v6260 - v5878)
  t201 = (v6269 - v5878)
  t202 = (v6305 - v5878)
  t203 = (v6358 + v6350)
  t204 = (v6382 - v6374)
  t205 = zext<?>(v6417)
  t206 = zext<?>(v6420)
  t207 = zext<?>(v6428)
  t208 = zext<?>(v6437)
  t209 = zext<?>(v6442)
  t210 = zext<?>(v6450)
  t211 = zext<?>(v6459)
  t212 = zext<?>(v6462)
  t213 = zext<?>(v6471)
  t214 = (v6479 >> 0x1e)
  t215 = (v6488 >> 0x1d)
  t216 = zext<?>(v6497)
  t217 = concat(0x0, ((v6514 == 1) ? 0x1 : 0x0))
  t218 = concat(0x0, (((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v6539)
  t220 = zext<?>(v6550)
  t221 = zext<?>(v6555)
  t222 = zext<?>(v6564)
  t223 = (v6565 << 0x1e)
  t224 = (v6575 | v6472)
  t225 = zext<?>(v6589)
  t226 = zext<?>(v6597)
  t227 = (v6605 >> 0x3c)
  t228 = (v5888 >> 0x3b)
  t229 = concat(extract<63:8>(v6614), (extract<7:0>(v6614) & 0xe))
  t230 = concat(0x16d24c, ((v6630 == 1) ? 0x1 : 0x0))
  t231 = concat(extract<63:8>(v6540), ((v6643 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, (((v6514 == 1) ? 0x1 : 0x0) & ((v6643 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, ((((v6514 == 1) ? 0x1 : 0x0) & ((v6643 == 1) ? 0x1 : 0x0)) | ((v6630 == 1) ? 0x1 : 0x0)))
  t234 = concat(extract<63:8>(v6590), (((~(v6663) & ~(v6667)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v6671)
  t236 = zext<?>(v6679)
  t237 = concat(extract<63:8>(v6680), ((v6693 == 1) ? 0x1 : 0x0))
  t238 = concat(0x0, ((((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0) & ((v6693 == 1) ? 0x1 : 0x0)))
  t239 = concat(0x0, (((((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0) & ((v6693 == 1) ? 0x1 : 0x0)) | (((~(v6663) & ~(v6667)) == 1) ? 0x1 : 0x0)))
  t240 = concat(0x0, ((((((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0) & ((v6693 == 1) ? 0x1 : 0x0)) | (((~(v6663) & ~(v6667)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6614) & 0xe)))
  t241 = concat(0x0, (((((v6514 == 1) ? 0x1 : 0x0) & ((v6643 == 1) ? 0x1 : 0x0)) | ((v6630 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6607)))
  t242 = concat(0x0, ~(((((((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0) & ((v6693 == 1) ? 0x1 : 0x0)) | (((~(v6663) & ~(v6667)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6614) & 0xe))))
  t243 = concat(0x0, ((((((v6514 == 1) ? 0x1 : 0x0) & ((v6643 == 1) ? 0x1 : 0x0)) | ((v6630 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6607)) + ~(((((((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0) & ((v6693 == 1) ? 0x1 : 0x0)) | (((~(v6663) & ~(v6667)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6614) & 0xe)))))
  t244 = zext<?>(v6737)
  t245 = (v6738 << 0x3c)
  t246 = (v6582 & v6747)
  t247 = (v6749 | v6740)
  t248 = (v6803 * v6805)
  t249 = (v6805 - v6756)
  t250 = (v6811 * v6790)
  t251 = (v6819 + v6756)
  t252 = (v6807 - v6823)
  t253 = (v6855 - v6845)
  t254 = (v6870 + v6862)
  t255 = -(v6845)
  t256 = (v6902 + v6894)
  t257 = zext<?>(v6932)
  t258 = zext<?>(v6940)
  t259 = zext<?>(v7022)
  t260 = zext<?>(v7027)
  t261 = zext<?>(v7035)
  t262 = (v7061 >> 0x1e)
  t263 = zext<?>(v7070)
  t264 = zext<?>(v7073)
  t265 = zext<?>(v7083)
  t266 = zext<?>(v7086)
  t267 = concat(0x0, (((~(v7103) & ~(v7107)) == 1) ? 0x1 : 0x0))
  t268 = concat(0x0, (((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v7128)
  t270 = zext<?>(v7139)
  t271 = zext<?>(v7147)
  t272 = zext<?>(v7156)
  t273 = zext<?>(v7169)
  t274 = (v7157 << 0x1e)
  t275 = (v7198 >> 0x3c)
  t276 = concat(0x0, extract<7:0>(v7200))
  t277 = concat(extract<63:8>(v7074), (((~(v7218) & ~(v7222)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v7226)
  t279 = concat(extract<63:8>(v7227), ((v7240 == 1) ? 0x1 : 0x0))
  t280 = concat(0x0, ((((~(v7103) & ~(v7107)) == 1) ? 0x1 : 0x0) & ((v7240 == 1) ? 0x1 : 0x0)))
  t281 = concat(0x0, (((((~(v7103) & ~(v7107)) == 1) ? 0x1 : 0x0) & ((v7240 == 1) ? 0x1 : 0x0)) | (((~(v7218) & ~(v7222)) == 1) ? 0x1 : 0x0)))
  t282 = concat(extract<63:8>(v7140), (((~(v7260) & ~(v7264)) == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v7320)
  t284 = zext<?>(v7329)
  t285 = concat(extract<63:8>(v7330), ((v7343 == 1) ? 0x1 : 0x0))
  t286 = concat(0x0, (extract<7:0>(v7200) + (((((~(v7103) & ~(v7107)) == 1) ? 0x1 : 0x0) & ((v7240 == 1) ? 0x1 : 0x0)) | (((~(v7218) & ~(v7222)) == 1) ? 0x1 : 0x0))))
  t287 = concat(0x0, ((((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0) & ((v7343 == 1) ? 0x1 : 0x0)))
  t288 = concat(0x0, (((((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0) & ((v7343 == 1) ? 0x1 : 0x0)) | (((~(v7260) & ~(v7264)) == 1) ? 0x1 : 0x0)))
  t289 = concat(0x0, ((((((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0) & ((v7343 == 1) ? 0x1 : 0x0)) | (((~(v7260) & ~(v7264)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7200)))
  t290 = concat(0x0, ((extract<7:0>(v7200) + (((((~(v7103) & ~(v7107)) == 1) ? 0x1 : 0x0) & ((v7240 == 1) ? 0x1 : 0x0)) | (((~(v7218) & ~(v7222)) == 1) ? 0x1 : 0x0))) - ((((((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0) & ((v7343 == 1) ? 0x1 : 0x0)) | (((~(v7260) & ~(v7264)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7200))))
  t291 = (v7184 & v7393)
  t292 = zext<?>(v7403)
  t293 = (v7404 << 0x3c)
  t294 = (v7395 | v7406)
  t295 = (v7431 - v7413)
  t296 = (v7433 * v7424)
  t297 = (v7445 - v7413)
  t298 = (v7441 + v7413)
  t299 = (v7447 - v7441)
  t300 = concat(0x0, ((v4594 == 0) ? 0x1 : 0x0))
  t301 = zext<?>(v7567)
  t302 = (v7585 * v5856)
  t303 = (v7619 - v7597)
  t304 = (v7645 * v4605)
  t305 = (v7615 - v7653)
  t306 = (v7676 + v7668)
  t307 = (v7713 - v7715)
  t308 = (v7748 * v7750)
  t309 = (v7850 - v7597)
  t310 = (v7852 + v7841)
  t311 = (v7579 * v7868)
  t312 = (v7870 - v7597)
  t313 = (v7910 + v7902)
  t314 = (v7922 - v7597)
  t315 = (v7984 + v7982)
  t316 = (v8028 + v3065)
  t317 = (v8030 - v8021)
  t318 = (v8046 + v8038)
  t319 = (v8048 * v4605)
  t320 = (v8060 - v4245)
  t321 = (v8070 + v5142)
  t322 = (v8072 + v8062)
  t323 = (v8100 + v8092)
  t324 = (v8102 + v5613)
  t325 = (v8118 + v8126)
  t326 = (v8142 + v8134)
  t327 = (v8156 + v8126)
  t328 = (v8056 + v8021)
  t329 = (v8195 - v8187)
  t330 = (v8209 + v8187)
  t331 = (v8240 + v8238)
  t332 = (v8260 + v8258)
  t333 = (v8289 + v7653)
  t334 = (v8337 + v8329)
  t335 = (v8339 + v5774)
  t336 = (v8521 * v8519)
  t337 = (v8527 >> 0x20)
  t338 = (v8536 >> 0x3c)
  t339 = (v8529 >> (zext<64>(extract<7:0>(v8538)) & 0x3f))
  t340 = (v8545 ^ v8523)
  t341 = (v8554 * v8519)
  t342 = (v8561 ^ v8515)
  t343 = (v8517 << 0x30)
  t344 = (v8572 | v8411)
  t345 = (v8586 * v8565)
  t346 = -(v8588)
  t347 = (v8604 * v8565)
  t348 = (v8610 ^ v8515)
  t349 = (v8612 ^ v8606)
  t350 = (v8626 * v8565)
  t351 = (v8632 - v8628)
  t352 = extract<63:56>(v2048)
  t353 = extract<55:48>(v2048)
  t354 = extract<47:40>(v2048)
  t355 = extract<39:32>(v2048)
  t356 = extract<31:24>(v2048)
  t357 = extract<23:16>(v2048)
  t358 = extract<15:8>(v2048)
  t359 = extract<63:56>(v2050)
  t360 = extract<55:48>(v2050)
  t361 = extract<47:40>(v2050)
  t362 = extract<39:32>(v2050)
  t363 = extract<31:24>(v2050)
  t364 = extract<23:16>(v2050)
  t365 = extract<15:8>(v2050)
  t366 = extract<63:56>(v2054)
  t367 = extract<55:48>(v2054)
  t368 = extract<47:40>(v2054)
  t369 = extract<39:32>(v2054)
  t370 = extract<31:24>(v2054)
  t371 = extract<23:16>(v2054)
  t372 = extract<15:8>(v2054)
  t373 = extract<63:56>(v2058)
  t374 = extract<55:48>(v2058)
  t375 = extract<47:40>(v2058)
  t376 = extract<39:32>(v2058)
  t377 = extract<31:24>(v2058)
  t378 = extract<23:16>(v2058)
  t379 = extract<15:8>(v2058)
  t380 = extract<63:56>(v2056)
  t381 = extract<55:48>(v2056)
  t382 = extract<47:40>(v2056)
  t383 = extract<39:32>(v2056)
  t384 = extract<31:24>(v2056)
  t385 = extract<23:16>(v2056)
  t386 = extract<15:8>(v2056)
  t387 = extract<63:56>(v2051)
  t388 = extract<55:48>(v2051)
  t389 = extract<47:40>(v2051)
  t390 = extract<39:32>(v2051)
  t391 = extract<31:24>(v2051)
  t392 = extract<23:16>(v2051)
  t393 = extract<15:8>(v2051)
  t394 = extract<63:56>(v2053)
  t395 = extract<55:48>(v2053)
  t396 = extract<47:40>(v2053)
  t397 = extract<39:32>(v2053)
  t398 = extract<31:24>(v2053)
  t399 = extract<23:16>(v2053)
  t400 = extract<15:8>(v2053)
  t401 = extract<63:56>(v2055)
  t402 = extract<55:48>(v2055)
  t403 = extract<47:40>(v2055)
  t404 = extract<39:32>(v2055)
  t405 = extract<31:24>(v2055)
  t406 = extract<23:16>(v2055)
  t407 = extract<15:8>(v2055)
  t408 = extract<63:56>(v2057)
  t409 = extract<55:48>(v2057)
  t410 = extract<47:40>(v2057)
  t411 = extract<39:32>(v2057)
  t412 = extract<31:24>(v2057)
  t413 = extract<23:16>(v2057)
  t414 = extract<15:8>(v2057)
  t415 = extract<63:56>(v2403)
  t416 = extract<55:48>(v2403)
  t417 = extract<47:40>(v2403)
  t418 = extract<39:32>(v2403)
  t419 = extract<31:24>(v2403)
  t420 = extract<23:16>(v2403)
  t421 = extract<15:8>(v2403)
  t422 = extract<63:56>(v2059)
  t423 = extract<55:48>(v2059)
  t424 = extract<47:40>(v2059)
  t425 = extract<39:32>(v2059)
  t426 = extract<31:24>(v2059)
  t427 = extract<23:16>(v2059)
  t428 = extract<15:8>(v2059)
  t429 = extract<63:56>(v2049)
  t430 = extract<55:48>(v2049)
  t431 = extract<47:40>(v2049)
  t432 = extract<39:32>(v2049)
  t433 = extract<31:24>(v2049)
  t434 = extract<23:16>(v2049)
  t435 = extract<15:8>(v2049)
  t436 = extract<63:56>(v3078)
  t437 = extract<55:48>(v3078)
  t438 = extract<47:40>(v3078)
  t439 = extract<39:32>(v3078)
  t440 = extract<31:24>(v3078)
  t441 = extract<23:16>(v3078)
  t442 = extract<15:8>(v3078)
  t443 = extract<63:56>(v3091)
  t444 = extract<55:48>(v3091)
  t445 = extract<47:40>(v3091)
  t446 = extract<39:32>(v3091)
  t447 = extract<31:24>(v3091)
  t448 = extract<23:16>(v3091)
  t449 = extract<15:8>(v3091)
  t450 = extract<63:56>(v3104)
  t451 = extract<55:48>(v3104)
  t452 = extract<47:40>(v3104)
  t453 = extract<39:32>(v3104)
  t454 = extract<31:24>(v3104)
  t455 = extract<23:16>(v3104)
  t456 = extract<15:8>(v3104)
  t457 = extract<63:56>(v3117)
  t458 = extract<55:48>(v3117)
  t459 = extract<47:40>(v3117)
  t460 = extract<39:32>(v3117)
  t461 = extract<31:24>(v3117)
  t462 = extract<23:16>(v3117)
  t463 = extract<15:8>(v3117)
  t464 = extract<63:56>(v3132)
  t465 = extract<55:48>(v3132)
  t466 = extract<47:40>(v3132)
  t467 = extract<39:32>(v3132)
  t468 = extract<31:24>(v3132)
  t469 = extract<23:16>(v3132)
  t470 = extract<15:8>(v3132)
  t471 = extract<63:56>(v3158)
  t472 = extract<55:48>(v3158)
  t473 = extract<47:40>(v3158)
  t474 = extract<39:32>(v3158)
  t475 = extract<31:24>(v3158)
  t476 = extract<23:16>(v3158)
  t477 = extract<15:8>(v3158)
  t478 = extract<63:56>(v3171)
  t479 = extract<55:48>(v3171)
  t480 = extract<47:40>(v3171)
  t481 = extract<39:32>(v3171)
  t482 = extract<31:24>(v3171)
  t483 = extract<23:16>(v3171)
  t484 = extract<15:8>(v3171)
  t485 = extract<63:56>(v3184)
  t486 = extract<55:48>(v3184)
  t487 = extract<47:40>(v3184)
  t488 = extract<39:32>(v3184)
  t489 = extract<31:24>(v3184)
  t490 = extract<23:16>(v3184)
  t491 = extract<15:8>(v3184)
  t492 = extract<63:56>(v3197)
  t493 = extract<55:48>(v3197)
  t494 = extract<47:40>(v3197)
  t495 = extract<39:32>(v3197)
  t496 = extract<31:24>(v3197)
  t497 = extract<23:16>(v3197)
  t498 = extract<15:8>(v3197)
  t499 = (v4212 - v4219)
  t500 = (extract<31:0>(v4231) & extract<31:0>(v4159))
  t501 = extract<63:56>(v4245)
  t502 = extract<55:48>(v4245)
  t503 = extract<47:40>(v4245)
  t504 = extract<39:32>(v4245)
  t505 = extract<31:24>(v4245)
  t506 = extract<23:16>(v4245)
  t507 = extract<15:8>(v4245)
  t508 = extract<63:56>(v4574)
  t509 = extract<55:48>(v4574)
  t510 = extract<47:40>(v4574)
  t511 = extract<39:32>(v4574)
  t512 = extract<31:24>(v4574)
  t513 = extract<23:16>(v4574)
  t514 = extract<15:8>(v4574)
  t515 = ((v4594 == 0) ? 0x1 : 0x0)
  t516 = (extract<31:0>(v4598) & 0x1)
  t517 = extract<63:56>(v4605)
  t518 = extract<55:48>(v4605)
  t519 = extract<47:40>(v4605)
  t520 = extract<39:32>(v4605)
  t521 = extract<31:24>(v4604)
  t522 = extract<23:16>(v4604)
  t523 = extract<15:8>(v4604)
  t524 = extract<63:56>(v4676)
  t525 = extract<55:48>(v4676)
  t526 = extract<47:40>(v4676)
  t527 = extract<39:32>(v4676)
  t528 = extract<31:24>(v4676)
  t529 = extract<23:16>(v4676)
  t530 = extract<15:8>(v4676)
  t531 = extract<63:56>(v4983)
  t532 = extract<55:48>(v4983)
  t533 = extract<47:40>(v4983)
  t534 = extract<39:32>(v4983)
  t535 = extract<31:24>(v4983)
  t536 = extract<23:16>(v4983)
  t537 = extract<15:8>(v4983)
  t538 = extract<63:56>(v5142)
  t539 = extract<55:48>(v5142)
  t540 = extract<47:40>(v5142)
  t541 = extract<39:32>(v5142)
  t542 = extract<31:24>(v5142)
  t543 = extract<23:16>(v5142)
  t544 = extract<15:8>(v5142)
  t545 = extract<63:56>(v5679)
  t546 = extract<55:48>(v5679)
  t547 = extract<47:40>(v5679)
  t548 = extract<39:32>(v5679)
  t549 = extract<31:24>(v5679)
  t550 = extract<23:16>(v5679)
  t551 = extract<15:8>(v5679)
  t552 = extract<63:56>(v5774)
  t553 = extract<55:48>(v5774)
  t554 = extract<47:40>(v5774)
  t555 = extract<39:32>(v5774)
  t556 = extract<31:24>(v5774)
  t557 = extract<23:16>(v5774)
  t558 = extract<15:8>(v5774)
  t559 = extract<63:56>(v5856)
  t560 = extract<55:48>(v5856)
  t561 = extract<47:40>(v5856)
  t562 = extract<39:32>(v5856)
  t563 = extract<31:0>(v5888)
  t564 = (v5890 & 0x7fffff)
  t565 = (v5903 & 0x2afefc)
  t566 = (v5906 + v5906)
  t567 = (0x2afefc + extract<31:0>(v5888))
  t568 = (v5923 & 0x7fffff)
  t569 = -(v5914)
  t570 = extract<31:0>((v5888 + v5941))
  t571 = (v5949 + 0x2afefc)
  t572 = (v5952 & 0x7fffff)
  t573 = extract<31:0>(v5971)
  t574 = (v5978 & 0x7fffff)
  t575 = (extract<31:0>(v5991) & 0x66691e)
  t576 = (v5961 - v5932)
  t577 = (v5932 - v5893)
  t578 = ((extract<31:0>(v5971) + 0x33348f) + zext<?>(v6025))
  t579 = (v6031 - v5998)
  t580 = (v6042 - extract<31:0>(v6021))
  t581 = (v6051 & 0x7fffff)
  t582 = (v6031 & 0x7fffff)
  t583 = (extract<31:0>(v6103) & 0x3f790)
  t584 = (v5998 | extract<31:0>(v6021))
  t585 = -(v6118)
  t586 = (v6126 & 0x7fffff)
  t587 = (extract<31:0>(v6149) & extract<31:0>(v6021))
  t588 = (v6076 - v6084)
  t589 = (extract<31:0>(v6174) | v6151)
  t590 = (v6176 | v6110)
  t591 = (v6084 - v5981)
  t592 = (extract<31:0>(v6094) + zext<?>(v6194))
  t593 = (v6200 - v6184)
  t594 = (v6226 + 0x1fbc8)
  t595 = extract<63:56>(v6396)
  t596 = extract<55:48>(v6396)
  t597 = extract<47:40>(v6396)
  t598 = extract<39:32>(v6396)
  t599 = extract<31:24>(v6396)
  t600 = extract<23:16>(v6396)
  t601 = extract<15:8>(v6396)
  t602 = (v6417 & 0x11db07e5)
  t603 = (v6420 + v6420)
  t604 = extract<31:0>((v5888 + v6415))
  t605 = (v6437 & 0x3fffffff)
  t606 = -(v6428)
  t607 = extract<31:0>((v5888 + v6451))
  t608 = (v6459 + 0x11db07e5)
  t609 = (v6462 & 0x3fffffff)
  t610 = (extract<31:0>(v6490) & 0x2da499a2)
  t611 = (v6442 - 0x11db07e5)
  t612 = (v6471 - v6442)
  t613 = (extract<31:0>(v6481) + extract<31:0>(v6520))
  t614 = extract<31:0>((v6540 + v6548))
  t615 = (v6550 - v6497)
  t616 = (v6555 - extract<31:0>(v6537))
  t617 = (v6550 & 0x3fffffff)
  t618 = (v6564 & 0x3fffffff)
  t619 = (v6589 - 0x16d24cd1)
  t620 = (v6539 & 0x3fffffff)
  t621 = (v6597 - v6589)
  t622 = (v6497 | extract<31:0>(v6537))
  t623 = -(v6671)
  t624 = (v6679 & 0x3fffffff)
  t625 = ((((((v6514 == 1) ? 0x1 : 0x0) & ((v6643 == 1) ? 0x1 : 0x0)) | ((v6630 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6607)) + ~(((((((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0) & ((v6693 == 1) ? 0x1 : 0x0)) | (((~(v6663) & ~(v6667)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6614) & 0xe))))
  t626 = zext<?>(v6736)
  t627 = extract<63:56>(v6756)
  t628 = extract<55:48>(v6756)
  t629 = extract<47:40>(v6756)
  t630 = extract<39:32>(v6756)
  t631 = extract<31:24>(v6756)
  t632 = extract<23:16>(v6756)
  t633 = extract<15:8>(v6756)
  t634 = extract<63:56>(v6783)
  t635 = extract<55:48>(v6783)
  t636 = extract<47:40>(v6783)
  t637 = extract<39:32>(v6783)
  t638 = extract<31:0>(v6930)
  t639 = extract<31:0>(v6943)
  t640 = (v7022 & 0x3fffffff)
  t641 = (v6940 & 0x3fffffff)
  t642 = extract<31:0>(v7063)
  t643 = (v7070 & 0x3fffffff)
  t644 = (v7027 - v7035)
  t645 = -(v7035)
  t646 = (v7083 + extract<31:0>(v7109))
  t647 = (v7128 & 0x3fffffff)
  t648 = (v7128 - v7086)
  t649 = (v7147 - extract<31:0>(v7126))
  t650 = (v7156 & 0x3fffffff)
  t651 = (v7073 - v7139)
  t652 = extract<31:0>(v7109)
  t653 = (v7226 & 0x3fffffff)
  t654 = (v7169 - v7139)
  t655 = extract<63:56>(v7268)
  t656 = extract<55:48>(v7268)
  t657 = extract<47:40>(v7268)
  t658 = extract<39:32>(v7268)
  t659 = extract<31:24>(v7268)
  t660 = extract<23:16>(v7268)
  t661 = extract<15:8>(v7268)
  t662 = extract<63:56>(v7281)
  t663 = extract<55:48>(v7281)
  t664 = extract<47:40>(v7281)
  t665 = extract<39:32>(v7281)
  t666 = extract<31:24>(v7281)
  t667 = extract<23:16>(v7281)
  t668 = extract<15:8>(v7281)
  t669 = extract<63:56>(v6918)
  t670 = extract<55:48>(v6918)
  t671 = extract<47:40>(v6918)
  t672 = extract<39:32>(v6918)
  t673 = extract<31:24>(v6918)
  t674 = extract<23:16>(v6918)
  t675 = extract<15:8>(v6918)
  t676 = (v7086 + extract<31:0>(v7126))
  t677 = -(v7320)
  t678 = (v7329 & 0x3fffffff)
  t679 = ((extract<7:0>(v7200) + (((((~(v7103) & ~(v7107)) == 1) ? 0x1 : 0x0) & ((v7240 == 1) ? 0x1 : 0x0)) | (((~(v7218) & ~(v7222)) == 1) ? 0x1 : 0x0))) - ((((((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0) & ((v7343 == 1) ? 0x1 : 0x0)) | (((~(v7260) & ~(v7264)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7200)))
  t680 = zext<?>(v7402)
  t681 = extract<63:56>(v7480)
  t682 = extract<55:48>(v7480)
  t683 = extract<47:40>(v7480)
  t684 = extract<39:32>(v7480)
  t685 = extract<31:24>(v7480)
  t686 = extract<23:16>(v7480)
  t687 = extract<15:8>(v7480)
  t688 = zext<?>(v7566)
  t689 = extract<63:56>(v7653)
  t690 = extract<55:48>(v7653)
  t691 = extract<47:40>(v7653)
  t692 = extract<39:32>(v7653)
  t693 = extract<31:24>(v7653)
  t694 = extract<23:16>(v7653)
  t695 = extract<15:8>(v7653)
  t696 = extract<63:56>(v7729)
  t697 = extract<55:48>(v7729)
  t698 = extract<47:40>(v7729)
  t699 = extract<39:32>(v7729)
  t700 = extract<31:24>(v7729)
  t701 = extract<23:16>(v7729)
  t702 = extract<15:8>(v7729)
  t703 = extract<63:56>(v7760)
  t704 = extract<55:48>(v7760)
  t705 = extract<47:40>(v7760)
  t706 = extract<39:32>(v7760)
  t707 = extract<31:24>(v7760)
  t708 = extract<23:16>(v7760)
  t709 = extract<15:8>(v7760)
  t710 = extract<63:56>(v7818)
  t711 = extract<55:48>(v7818)
  t712 = extract<47:40>(v7818)
  t713 = extract<39:32>(v7818)
  t714 = extract<31:24>(v7818)
  t715 = extract<23:16>(v7818)
  t716 = extract<15:8>(v7818)
  t717 = extract<63:56>(v8000)
  t718 = extract<55:48>(v8000)
  t719 = extract<47:40>(v8000)
  t720 = extract<39:32>(v8000)
  t721 = extract<31:24>(v8000)
  t722 = extract<23:16>(v8000)
  t723 = extract<15:8>(v8000)
  t724 = extract<63:56>(v8219)
  t725 = extract<55:48>(v8219)
  t726 = extract<47:40>(v8219)
  t727 = extract<39:32>(v8219)
  t728 = extract<31:24>(v8219)
  t729 = extract<23:16>(v8219)
  t730 = extract<15:8>(v8219)
  t731 = extract<63:56>(v8270)
  t732 = extract<55:48>(v8270)
  t733 = extract<47:40>(v8270)
  t734 = extract<39:32>(v8270)
  t735 = extract<31:24>(v8270)
  t736 = extract<23:16>(v8270)
  t737 = extract<15:8>(v8270)
  t738 = extract<63:56>(v8393)
  t739 = extract<55:48>(v8393)
  t740 = extract<47:40>(v8393)
  t741 = extract<39:32>(v8393)
  t742 = extract<31:24>(v8393)
  t743 = extract<23:16>(v8393)
  t744 = extract<15:8>(v8393)
  t745 = extract<63:56>(v8401)
  t746 = extract<55:48>(v8401)
  t747 = extract<47:40>(v8401)
  t748 = extract<39:32>(v8401)
  t749 = extract<31:24>(v8401)
  t750 = extract<23:16>(v8401)
  t751 = extract<15:8>(v8401)
  t752 = extract<63:56>(v8433)
  t753 = extract<55:48>(v8433)
  t754 = extract<47:40>(v8433)
  t755 = extract<39:32>(v8433)
  t756 = extract<31:24>(v8433)
  t757 = extract<23:16>(v8433)
  t758 = extract<15:8>(v8433)
  t759 = extract<63:56>(v8431)
  t760 = extract<55:48>(v8431)
  t761 = extract<47:40>(v8431)
  t762 = extract<39:32>(v8431)
  t763 = extract<31:24>(v8431)
  t764 = extract<23:16>(v8431)
  t765 = extract<15:8>(v8431)
  t766 = extract<7:0>(v8579)
  t767 = (0x2 * extract<7:0>(v8579))
  t768 = (0x3 * extract<7:0>(v8579))
  t769 = (0x4 * extract<7:0>(v8579))
  t770 = (0x5 * extract<7:0>(v8579))
  t771 = (0x6 * extract<7:0>(v8579))
  t772 = (0x7 * extract<7:0>(v8579))
  t773 = (0x8 * extract<7:0>(v8579))
  t774 = (0x9 * extract<7:0>(v8579))
  t775 = (0xa * extract<7:0>(v8579))
  t776 = (0xb * extract<7:0>(v8579))
  t777 = (0xc * extract<7:0>(v8579))
  t778 = (0xd * extract<7:0>(v8579))
  t779 = (0xe * extract<7:0>(v8579))
  t780 = (0xf * extract<7:0>(v8579))
  t781 = (0x10 * extract<7:0>(v8579))
  t782 = (0x11 * extract<7:0>(v8579))
  t783 = (0x12 * extract<7:0>(v8579))
  t784 = (0x13 * extract<7:0>(v8579))
  t785 = (0x14 * extract<7:0>(v8579))
  t786 = (0x15 * extract<7:0>(v8579))
  t787 = (0x16 * extract<7:0>(v8579))
  t788 = (0x17 * extract<7:0>(v8579))
  t789 = (0x18 * extract<7:0>(v8579))
  t790 = (0x19 * extract<7:0>(v8579))
  t791 = (0x1a * extract<7:0>(v8579))
  t792 = (0x1b * extract<7:0>(v8579))
  t793 = (0x1c * extract<7:0>(v8579))
  t794 = (0x1d * extract<7:0>(v8579))
  t795 = (0x1e * extract<7:0>(v8579))
  t796 = (0x1f * extract<7:0>(v8579))
  t797 = (0x20 * extract<7:0>(v8579))
  t798 = (0x21 * extract<7:0>(v8579))
  t799 = (0x22 * extract<7:0>(v8579))
  t800 = (0x23 * extract<7:0>(v8579))
  t801 = (0x24 * extract<7:0>(v8579))
  t802 = (0x25 * extract<7:0>(v8579))
  t803 = (0x26 * extract<7:0>(v8579))
  t804 = (0x27 * extract<7:0>(v8579))
  t805 = (0x28 * extract<7:0>(v8579))
  t806 = (0x29 * extract<7:0>(v8579))
  t807 = (0x2a * extract<7:0>(v8579))
  t808 = (0x2b * extract<7:0>(v8579))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419d7047: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d7d05a: mov rbp, rsp
    rbp = v2770;

    // 0x141d7d064: mov r11, r12
    r11 = v2673;

    // 0x141d7d067: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x141d7d094: mov r13, qword ptr [r11 + 0xa8]
    r13 = v2315;

    // 0x141d7d0a2: mov r15, r13
    r15 = v2829;

    // 0x141d7d0ed: mov rbx, rax
    rbx = v2904;

    // 0x141d7d104: mov rax, rcx
    rax = v2831;

    // 0x141d7d15f: mov rcx, r11
    rcx = v2792;

    // 0x141d7d169: mov rdi, qword ptr [r11]
    rdi = v2710;

    // 0x141d7d173: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x141d7d17b: mov rax, qword ptr [r11 + 0x30]
    rax = v2050;

    // 0x141d7d186: mov rax, qword ptr [r11 + 0x50]
    rax = v2054;

    // 0x141d7d18e: mov rdi, qword ptr [r11 + 0x88]
    rdi = v2058;

    // 0x141d7d199: mov r14, qword ptr [r11 + 0xc0]
    r14 = v2390;

    // 0x141d7d1a0: mov r11, qword ptr [r11 + 0xe8]
    r11 = v2051;

    // 0x141d7d1ae: mov r11, qword ptr [rcx + 0xf0]
    r11 = v2406;

    // 0x141d7d1bc: mov r11, qword ptr [rcx + 0x100]
    r11 = v2055;

    // 0x141d7d1ca: mov r11, qword ptr [rcx + 0x120]
    r11 = v2057;

    // 0x141d7d1d8: mov r11, qword ptr [rcx + 0x158]
    r11 = v2059;

    // 0x141d7d1e6: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x141d7d21a: mov r8, r11
    r8 = v3240;

    // 0x141d7d21d: or r8, rdx
    r8 = v3020;

    // 0x141d7d220: mov rdi, rdx
    rdi = v3020;

    // 0x141d7d237: sub r11, r9
    r11 = v3277;

    // 0x141d7d24a: add rsi, r9
    rsi = v3303;

    // 0x141d7d251: add rsi, rbx
    rsi = v3311;

    // 0x141d7d2a2: mov rsi, rdx
    rsi = v3397;

    // 0x141d7d2a8: mov r11, rsi
    r11 = v3401;

    // 0x141d7d2c2: add r9, rbx
    r9 = v3433;

    // 0x141d7d2fb: add r11, rax
    r11 = t1;

    // 0x141d7d2fe: sub r11, r14
    r11 = t2;

    // 0x141d7d301: sub r11, rsi
    r11 = v3503;

    // 0x141d7d307: add r9, rsi
    r9 = v3519;

    // 0x141d7d30e: add r9, r11
    r9 = v3527;

    // 0x141d7d343: imul r8, qword ptr [rbp - 0x10]
    r8 = v3581;

    // 0x141d7d348: mov rax, rdx
    rax = v3397;

    // 0x141d7d386: add rax, r8
    rax = v3595;

    // 0x141d7d38d: sub rsi, r8
    rsi = v3647;

    // 0x141d7d3ce: mov rsi, r14
    rsi = v3130;

    // 0x141d7d3e2: add rsi, r9
    rsi = v3779;

    // 0x141d7d3e5: sub rsi, r8
    rsi = v3787;

    // 0x141d7d3f8: add rcx, r8
    rcx = v3813;

    // 0x141d7d410: add rsi, r9
    rsi = v3831;

    // 0x141d7d424: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3197;

    // 0x141d7d42b: mov rsi, r14
    rsi = v3875;

    // 0x141d7d42e: xor rsi, r8
    rsi = t3;

    // 0x141d7d431: imul rsi, r8
    rsi = t4;

    // 0x141d7d435: mov rcx, rsi
    rcx = v3886;

    // 0x141d7d438: shr rcx, 0x3c
    rcx = t5;

    // 0x141d7d43c: mov r9, rsi
    r9 = v3886;

    // 0x141d7d43f: shr r9, 0x20
    r9 = t6;

    // 0x141d7d443: shr r9, cl
    r9 = t7;

    // 0x141d7d446: xor r9, rsi
    r9 = t8;

    // 0x141d7d453: mov rbx, r14
    rbx = v3875;

    // 0x141d7d456: xor rbx, r11
    rbx = t9;

    // 0x141d7d459: imul rbx, r11
    rbx = t10;

    // 0x141d7d45d: mov rcx, rbx
    rcx = v3933;

    // 0x141d7d460: shr rcx, 0x3c
    rcx = t11;

    // 0x141d7d464: mov rsi, rbx
    rsi = v3933;

    // 0x141d7d467: shr rsi, 0x20
    rsi = t12;

    // 0x141d7d46b: shr rsi, cl
    rsi = t13;

    // 0x141d7d46e: imul r9, r8
    r9 = t14;

    // 0x141d7d472: xor rsi, rbx
    rsi = t15;

    // 0x141d7d475: imul rsi, r11
    rsi = t16;

    // 0x141d7d479: xor r9, rsi
    r9 = t17;

    // 0x141d7d486: mov rbx, r14
    rbx = v3875;

    // 0x141d7d489: mov r13, r14
    r13 = v3875;

    // 0x141d7d48c: xor rbx, r11
    rbx = t18;

    // 0x141d7d48f: imul rbx, r11
    rbx = t19;

    // 0x141d7d493: mov rcx, rbx
    rcx = v3997;

    // 0x141d7d496: shr rcx, 0x3c
    rcx = t20;

    // 0x141d7d49a: mov r14, rbx
    r14 = v3997;

    // 0x141d7d49d: shr r14, 0x20
    r14 = t21;

    // 0x141d7d4a1: shr r14, cl
    r14 = t22;

    // 0x141d7d4ae: add r8, r9
    r8 = t23;

    // 0x141d7d4b1: xor r14, rbx
    r14 = t24;

    // 0x141d7d4b4: imul r14, r11
    r14 = t25;

    // 0x141d7d4b8: xor r14, rsi
    r14 = t26;

    // 0x141d7d4c5: xor r9, r14
    r9 = t27;

    // 0x141d7d4d2: mov rbx, r13
    rbx = v3988;

    // 0x141d7d4d5: xor rbx, r11
    rbx = t28;

    // 0x141d7d4d8: imul rbx, r11
    rbx = t29;

    // 0x141d7d4dc: mov rcx, rbx
    rcx = v4074;

    // 0x141d7d4df: shr rcx, 0x3c
    rcx = t30;

    // 0x141d7d4e3: mov r14, rbx
    r14 = v4074;

    // 0x141d7d4e6: shr r14, 0x20
    r14 = t31;

    // 0x141d7d4ea: shr r14, cl
    r14 = t32;

    // 0x141d7d4ed: xor r14, rbx
    r14 = t33;

    // 0x141d7d4f0: imul r14, r11
    r14 = t34;

    // 0x141d7d4f4: xor r14, rsi
    r14 = t35;

    // 0x141d7d501: xor rcx, r14
    rcx = t36;

    // 0x141d7d511: or rcx, r9
    rcx = t37;

    // 0x141d7d514: sete bl
    rbx = t38;

    // 0x141d7d521: mov r11, r13
    r11 = v3988;

    // 0x141d7d524: xor r11, r9
    r11 = t39;

    // 0x141d7d527: imul r11, r9
    r11 = t40;

    // 0x141d7d52b: mov rcx, r11
    rcx = v4172;

    // 0x141d7d52e: shr rcx, 0x3c
    rcx = t41;

    // 0x141d7d532: mov r14, r11
    r14 = v4172;

    // 0x141d7d535: shr r14, 0x20
    r14 = t42;

    // 0x141d7d539: shr r14, cl
    r14 = t43;

    // 0x141d7d53c: xor r14, r11
    r14 = t44;

    // 0x141d7d53f: imul r14, r9
    r14 = t45;

    // 0x141d7d543: xor r14, rsi
    r14 = t46;

    // 0x141d7d558: sete cl
    rcx = t47;

    // 0x141d7d55b: and ecx, ebx
    rcx = t48;

    // 0x141d7d55d: imul rcx, r8
    rcx = t49;

    // 0x141d7d561: mov rdi, rcx
    rdi = v4241;

    // 0x141d7d56e: mov rax, qword ptr [rbp - 0x28]
    rax = v3117;

    // 0x141d7d572: mov rsi, rax
    rsi = v4249;

    // 0x141d7d575: xor rsi, r9
    rsi = t50;

    // 0x141d7d578: imul rsi, r9
    rsi = t51;

    // 0x141d7d57c: mov rcx, rsi
    rcx = v4260;

    // 0x141d7d57f: shr rcx, 0x3c
    rcx = t52;

    // 0x141d7d583: mov r8, rsi
    r8 = v4260;

    // 0x141d7d586: shr r8, 0x20
    r8 = t53;

    // 0x141d7d58a: shr r8, cl
    r8 = t54;

    // 0x141d7d58d: xor r8, rsi
    r8 = t55;

    // 0x141d7d59a: mov rbx, rax
    rbx = v4249;

    // 0x141d7d59d: mov r14, rax
    r14 = v4249;

    // 0x141d7d5a0: xor rbx, r11
    rbx = t56;

    // 0x141d7d5a3: imul rbx, r11
    rbx = t57;

    // 0x141d7d5a7: mov rcx, rbx
    rcx = v4309;

    // 0x141d7d5aa: shr rcx, 0x3c
    rcx = t58;

    // 0x141d7d5ae: mov rsi, rbx
    rsi = v4309;

    // 0x141d7d5b1: shr rsi, 0x20
    rsi = t59;

    // 0x141d7d5b5: shr rsi, cl
    rsi = t60;

    // 0x141d7d5b8: imul r8, r9
    r8 = t61;

    // 0x141d7d5bc: xor rsi, rbx
    rsi = t62;

    // 0x141d7d5bf: imul rsi, r11
    rsi = t63;

    // 0x141d7d5c3: xor r8, rsi
    r8 = t64;

    // 0x141d7d5d0: mov r11, rax
    r11 = v4249;

    // 0x141d7d5d3: xor r11, r9
    r11 = t65;

    // 0x141d7d5d6: imul r11, r9
    r11 = t66;

    // 0x141d7d5da: mov rcx, r11
    rcx = v4371;

    // 0x141d7d5dd: shr rcx, 0x3c
    rcx = t67;

    // 0x141d7d5e1: mov rbx, r11
    rbx = v4371;

    // 0x141d7d5e4: shr rbx, 0x20
    rbx = t68;

    // 0x141d7d5e8: shr rbx, cl
    rbx = t69;

    // 0x141d7d5f5: xor rcx, r8
    rcx = t70;

    // 0x141d7d5f8: xor rbx, r11
    rbx = t71;

    // 0x141d7d5fb: imul rbx, r9
    rbx = t72;

    // 0x141d7d5ff: xor rbx, rsi
    rbx = t73;

    // 0x141d7d60c: xor r8, rbx
    r8 = t74;

    // 0x141d7d60f: or r8, rcx
    r8 = t75;

    // 0x141d7d61c: mov r11, rax
    r11 = v4249;

    // 0x141d7d61f: xor r11, r9
    r11 = t76;

    // 0x141d7d622: imul r11, r9
    r11 = t77;

    // 0x141d7d626: mov rcx, r11
    rcx = v4454;

    // 0x141d7d629: shr rcx, 0x3c
    rcx = t78;

    // 0x141d7d62d: mov rbx, r11
    rbx = v4454;

    // 0x141d7d630: shr rbx, 0x20
    rbx = t79;

    // 0x141d7d634: shr rbx, cl
    rbx = t80;

    // 0x141d7d637: xor rbx, r11
    rbx = t81;

    // 0x141d7d63a: imul rbx, r9
    rbx = t82;

    // 0x141d7d63e: xor rbx, rsi
    rbx = t83;

    // 0x141d7d64b: xor rcx, rbx
    rcx = t84;

    // 0x141d7d659: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3039;

    // 0x141d7d677: sub r9, rdi
    r9 = t85;

    // 0x141d7d67a: add r9, 0x3f852
    r9 = t86;

    // 0x141d7d681: imul r9, rax
    r9 = v4566;

    // 0x141d7d689: or rcx, r8
    rcx = t87;

    // 0x141d7d691: sete al
    rax = t88;

    // 0x141d7d698: and eax, edx
    rax = t89;

    // 0x141d7d69a: mov r13, rax
    r13 = v4605;

    // 0x141d7d6ab: mov r8, r14
    r8 = v4300;

    // 0x141d7d6ae: xor r8, rax
    r8 = t90;

    // 0x141d7d6b1: imul r8, rax
    r8 = t91;

    // 0x141d7d6b5: mov rcx, r8
    rcx = v4636;

    // 0x141d7d6b8: shr rcx, 0x3c
    rcx = t92;

    // 0x141d7d6bc: mov rdx, r8
    rdx = v4636;

    // 0x141d7d6bf: shr rdx, 0x20
    rdx = t93;

    // 0x141d7d6c3: shr rdx, cl
    rdx = t94;

    // 0x141d7d6c6: xor rdx, r8
    rdx = t95;

    // 0x141d7d6c9: imul rdx, rax
    rdx = t96;

    // 0x141d7d6cd: xor rdx, rsi
    rdx = t97;

    // 0x141d7d6d7: add r9, rdi
    r9 = t98;

    // 0x141d7d6da: mov rax, rdx
    rax = v4676;

    // 0x141d7d6dd: sub rax, r9
    rax = t99;

    // 0x141d7d6ea: add rdi, rax
    rdi = t100;

    // 0x141d7d6f7: mov rdx, r14
    rdx = v4300;

    // 0x141d7d6fa: mov rax, r14
    rax = v4300;

    // 0x141d7d6fd: xor rax, r11
    rax = t101;

    // 0x141d7d700: imul rax, r11
    rax = t102;

    // 0x141d7d704: mov rcx, rax
    rcx = v4735;

    // 0x141d7d707: shr rcx, 0x3c
    rcx = t103;

    // 0x141d7d70b: mov rsi, rax
    rsi = v4735;

    // 0x141d7d70e: shr rsi, 0x20
    rsi = t104;

    // 0x141d7d712: shr rsi, cl
    rsi = t105;

    // 0x141d7d715: xor rsi, rax
    rsi = t106;

    // 0x141d7d722: xor r14, rbx
    r14 = t107;

    // 0x141d7d725: imul r14, rbx
    r14 = t108;

    // 0x141d7d729: mov rcx, r14
    rcx = v4780;

    // 0x141d7d72c: shr rcx, 0x3c
    rcx = t109;

    // 0x141d7d730: mov rax, r14
    rax = v4780;

    // 0x141d7d733: shr rax, 0x20
    rax = t110;

    // 0x141d7d737: shr rax, cl
    rax = t111;

    // 0x141d7d73a: imul rsi, r11
    rsi = t112;

    // 0x141d7d73e: xor rax, r14
    rax = t113;

    // 0x141d7d741: imul rax, rbx
    rax = t114;

    // 0x141d7d745: xor rsi, rax
    rsi = t115;

    // 0x141d7d752: mov rbx, rdx
    rbx = v4724;

    // 0x141d7d755: xor rbx, r11
    rbx = t116;

    // 0x141d7d758: imul rbx, r11
    rbx = t117;

    // 0x141d7d75c: mov rcx, rbx
    rcx = v4842;

    // 0x141d7d75f: shr rcx, 0x3c
    rcx = t118;

    // 0x141d7d763: mov r14, rbx
    r14 = v4842;

    // 0x141d7d766: shr r14, 0x20
    r14 = t119;

    // 0x141d7d76a: shr r14, cl
    r14 = t120;

    // 0x141d7d777: xor rcx, rsi
    rcx = t121;

    // 0x141d7d77a: xor r14, rbx
    r14 = t122;

    // 0x141d7d77d: imul r14, r11
    r14 = t123;

    // 0x141d7d781: xor r14, rax
    r14 = t124;

    // 0x141d7d78e: xor rsi, r14
    rsi = t125;

    // 0x141d7d791: or rsi, rcx
    rsi = t126;

    // 0x141d7d79e: mov rbx, rdx
    rbx = v4724;

    // 0x141d7d7a1: mov r15, rdx
    r15 = v4724;

    // 0x141d7d7a4: xor rbx, r11
    rbx = t127;

    // 0x141d7d7a7: imul rbx, r11
    rbx = t128;

    // 0x141d7d7ab: mov rcx, rbx
    rcx = v4927;

    // 0x141d7d7ae: shr rcx, 0x3c
    rcx = t129;

    // 0x141d7d7b2: mov r14, rbx
    r14 = v4927;

    // 0x141d7d7b5: shr r14, 0x20
    r14 = t130;

    // 0x141d7d7b9: shr r14, cl
    r14 = t131;

    // 0x141d7d7bc: xor r14, rbx
    r14 = t132;

    // 0x141d7d7bf: imul r14, r11
    r14 = t133;

    // 0x141d7d7c3: xor r14, rax
    r14 = t134;

    // 0x141d7d7d0: xor rcx, r14
    rcx = t135;

    // 0x141d7d7d3: imul rdi, r13
    rdi = t136;

    // 0x141d7d7db: mov r8, qword ptr [rbp - 0x18]
    r8 = v3262;

    // 0x141d7d7e2: mov r10, r12
    r10 = v2794;

    // 0x141d7d7ec: add r9, rdi
    r9 = t137;

    // 0x141d7d7f9: sub r13, r9
    r13 = t138;

    // 0x141d7d80c: or rcx, rsi
    rcx = t139;

    // 0x141d7d80f: sete dl
    rdx = t140;

    // 0x141d7d81c: mov r11, r15
    r11 = v4918;

    // 0x141d7d81f: xor r11, rsi
    r11 = t141;

    // 0x141d7d822: imul r11, rsi
    r11 = t142;

    // 0x141d7d826: mov rcx, r11
    rcx = v5084;

    // 0x141d7d829: shr rcx, 0x3c
    rcx = t143;

    // 0x141d7d82d: mov rdi, r11
    rdi = v5084;

    // 0x141d7d830: shr rdi, 0x20
    rdi = t144;

    // 0x141d7d834: shr rdi, cl
    rdi = t145;

    // 0x141d7d841: xor rdi, r11
    rdi = t146;

    // 0x141d7d844: imul rdi, rsi
    rdi = t147;

    // 0x141d7d848: xor rdi, rax
    rdi = t148;

    // 0x141d7d852: mov rax, rdi
    rax = v5142;

    // 0x141d7d855: sub rax, r9
    rax = t149;

    // 0x141d7d858: sub rax, r13
    rax = v5162;

    // 0x141d7d865: add rdi, rax
    rdi = t150;

    // 0x141d7d874: add rax, r9
    rax = v5022;

    // 0x141d7d881: sub r15, rax
    r15 = t151;

    // 0x141d7d88e: mov r8, qword ptr [rbp - 0x98]
    r8 = v3549;

    // 0x141d7d895: mov rbx, r8
    rbx = v5225;

    // 0x141d7d898: xor rbx, r11
    rbx = v5223;

    // 0x141d7d89f: mov rcx, rbx
    rcx = v5236;

    // 0x141d7d8a6: mov rdx, rbx
    rdx = v5236;

    // 0x141d7d8bd: mov r14, r8
    r14 = v5225;

    // 0x141d7d8c0: xor r14, rbx
    r14 = v5272;

    // 0x141d7d8c7: mov rcx, r14
    rcx = v5283;

    // 0x141d7d8ce: mov r12, r14
    r12 = v5283;

    // 0x141d7d8e3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2827;

    // 0x141d7d916: mov r14, r8
    r14 = v5225;

    // 0x141d7d919: xor r14, r11
    r14 = v5381;

    // 0x141d7d920: mov rcx, r14
    rcx = v5392;

    // 0x141d7d927: mov r12, r14
    r12 = v5392;

    // 0x141d7d95b: mov r14, r8
    r14 = v5225;

    // 0x141d7d95e: xor r14, r11
    r14 = v5465;

    // 0x141d7d965: mov rcx, r14
    rcx = v5476;

    // 0x141d7d96c: mov r12, r14
    r12 = v5476;

    // 0x141d7d99a: mov rsi, rax
    rsi = v5544;

    // 0x141d7d9ab: xor r8, r10
    r8 = v5564;

    // 0x141d7d9b2: mov rcx, r8
    rcx = v5573;

    // 0x141d7d9b9: mov rax, r8
    rax = v5573;

    // 0x141d7d9d4: mov rcx, rax
    rcx = v5613;

    // 0x141d7d9d7: sub rcx, r9
    rcx = t152;

    // 0x141d7d9da: sub rcx, r13
    rcx = v5633;

    // 0x141d7d9dd: sub rcx, rdi
    rcx = v5641;

    // 0x141d7d9e0: sub rcx, r15
    rcx = v5649;

    // 0x141d7d9ed: add rax, rcx
    rax = t153;

    // 0x141d7d9f0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3065;

    // 0x141d7d9f7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4245;

    // 0x141d7d9fe: add rcx, rdx
    rcx = t154;

    // 0x141d7da05: mov r9, qword ptr [rbp - 0x38]
    r9 = v4574;

    // 0x141d7da09: add r9, rcx
    r9 = t155;

    // 0x141d7da0c: add r9, qword ptr [rbp - 0x48]
    r9 = t156;

    // 0x141d7da10: add r9, qword ptr [rbp - 0x40]
    r9 = v5708;

    // 0x141d7da14: add r9, r15
    r9 = v5716;

    // 0x141d7da1b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2794;

    // 0x141d7da27: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3451;

    // 0x141d7da3b: add r9, rcx
    r9 = t157;

    // 0x141d7da3e: add r9, rax
    r9 = v5766;

    // 0x141d7da45: mov r15, qword ptr [rbp - 0x58]
    r15 = v3078;

    // 0x141d7da49: mov rax, r15
    rax = v5793;

    // 0x141d7da4c: sub rax, rdx
    rax = v5795;

    // 0x141d7da61: or rcx, qword ptr [rbp - 0xc8]
    rcx = v3240;

    // 0x141d7da6c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4605;

    // 0x141d7da70: or rsi, rcx
    rsi = v5854;

    // 0x141d7da77: imul rax, rsi
    rax = t158;

    // 0x141d7da7b: add rax, rdx
    rax = v5874;

    // 0x141d7da83: mov r12, qword ptr [rbp - 0x28]
    r12 = v3117;

    // 0x141d7da87: mov esi, r12d
    rsi = t159;

    // 0x141d7da8a: and esi, ebx
    rsi = t160;

    // 0x141d7da92: mov ecx, r12d
    rcx = t161;

    // 0x141d7da95: and ecx, r11d
    rcx = t162;

    // 0x141d7da98: add ecx, ecx
    rcx = t163;

    // 0x141d7da9a: add r11d, r12d
    r11 = t164;

    // 0x141d7da9d: and r11d, ebx
    r11 = t165;

    // 0x141d7daa0: neg ecx
    rcx = t166;

    // 0x141d7daa2: lea r10d, [r12 + rcx]
    r10 = t167;

    // 0x141d7daa6: add r10d, 0x2afefc
    r10 = t168;

    // 0x141d7daad: and r10d, ebx
    r10 = t169;

    // 0x141d7dab0: mov rcx, r12
    rcx = v5888;

    // 0x141d7dab3: shr rcx, 0x17
    rcx = t170;

    // 0x141d7dab7: mov edx, ecx
    rdx = t171;

    // 0x141d7dab9: and edx, ebx
    rdx = t172;

    // 0x141d7dabb: mov r8, r12
    r8 = v5888;

    // 0x141d7dabe: shr r8, 0x16
    r8 = t173;

    // 0x141d7dac2: and r8d, 0x66691e
    r8 = t174;

    // 0x141d7dacf: seta r9b
    r9 = t175;

    // 0x141d7dad6: adc ecx, 0x33348f
    rcx = t176;

    // 0x141d7dadc: mov esi, ecx
    rsi = t176;

    // 0x141d7dade: sub esi, r8d
    rsi = t177;

    // 0x141d7dae1: sub esi, r9d
    rsi = t178;

    // 0x141d7dae4: mov r11d, esi
    r11 = t178;

    // 0x141d7dae7: shl rsi, 0x17
    rsi = t179;

    // 0x141d7daeb: or rsi, r10
    rsi = t180;

    // 0x141d7daee: and r11d, ebx
    r11 = t181;

    // 0x141d7daf1: and ecx, ebx
    rcx = t182;

    // 0x141d7daf3: mov r10, r12
    r10 = v5888;

    // 0x141d7daf6: shr r10, 0x2e
    r10 = t183;

    // 0x141d7dafa: mov rbx, r12
    rbx = v5888;

    // 0x141d7dafd: shr rbx, 0x2d
    rbx = t184;

    // 0x141d7db01: and ebx, 0x3f790
    rbx = t185;

    // 0x141d7db07: or r8d, r9d
    r8 = t186;

    // 0x141d7db0a: neg r8d
    r8 = t187;

    // 0x141d7db17: sete r14b
    r14 = t188;

    // 0x141d7db1b: and r14d, r9d
    r14 = t189;

    // 0x141d7db24: seta r8b
    r8 = t190;

    // 0x141d7db28: or r8d, r14d
    r8 = t191;

    // 0x141d7db2b: or r8d, ebx
    r8 = t192;

    // 0x141d7db30: adc r10d, 0
    r10 = t193;

    // 0x141d7db34: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3670;

    // 0x141d7db38: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3854;

    // 0x141d7db3f: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4130;

    // 0x141d7db4a: sub r10d, r8d
    r10 = t194;

    // 0x141d7db57: and rcx, rsi
    rcx = t195;

    // 0x141d7db5a: add r10d, 0x1fbc8
    r10 = t196;

    // 0x141d7db61: shl r10, 0x2e
    r10 = t197;

    // 0x141d7db65: or rcx, r10
    rcx = t198;

    // 0x141d7db72: imul rdx, r15
    rdx = t199;

    // 0x141d7db76: sub rcx, rax
    rcx = t200;

    // 0x141d7db79: mov r11, qword ptr [rbp - 0x90]
    r11 = v5040;

    // 0x141d7db84: sub rdx, rax
    rdx = t201;

    // 0x141d7db87: sub rdx, rcx
    rdx = v6287;

    // 0x141d7db97: sub rsi, rax
    rsi = t202;

    // 0x141d7db9a: add rax, rcx
    rax = v5878;

    // 0x141d7db9d: sub rsi, rcx
    rsi = v6312;

    // 0x141d7dba0: mov r13, qword ptr [rbp - 0x88]
    r13 = v5113;

    // 0x141d7dbab: add rax, rdx
    rax = v6320;

    // 0x141d7dbae: sub rsi, rdx
    rsi = v6328;

    // 0x141d7dbbb: add rcx, rsi
    rcx = t203;

    // 0x141d7dbbe: mov r14, qword ptr [rbp - 0x78]
    r14 = v5338;

    // 0x141d7dbc6: add rcx, rax
    rcx = v6342;

    // 0x141d7dbd3: sub rax, rcx
    rax = t204;

    // 0x141d7dbdb: add rax, rcx
    rax = v6374;

    // 0x141d7dbe7: mov ecx, r12d
    rcx = t205;

    // 0x141d7dbea: and ecx, eax
    rcx = t206;

    // 0x141d7dbec: add ecx, ecx
    rcx = t207;

    // 0x141d7dbee: lea ebx, [r12 + rax]
    rbx = t208;

    // 0x141d7dbf7: and ebx, edi
    rbx = t209;

    // 0x141d7dbf9: neg ecx
    rcx = t210;

    // 0x141d7dbfb: lea r8d, [r12 + rcx]
    r8 = t211;

    // 0x141d7dbff: add r8d, 0x11db07e5
    r8 = t212;

    // 0x141d7dc06: and r8d, edi
    r8 = t213;

    // 0x141d7dc09: mov rsi, r12
    rsi = v5888;

    // 0x141d7dc0c: shr rsi, 0x1e
    rsi = t214;

    // 0x141d7dc10: mov rcx, r12
    rcx = v5888;

    // 0x141d7dc13: shr rcx, 0x1d
    rcx = t215;

    // 0x141d7dc17: and ecx, 0x2da499a2
    rcx = t216;

    // 0x141d7dc21: setb dl
    rdx = t217;

    // 0x141d7dc29: seta al
    rax = t218;

    // 0x141d7dc2c: add esi, edx
    rsi = t219;

    // 0x141d7dc34: lea r15d, [rsi + r9]
    r15 = t220;

    // 0x141d7dc38: mov ebx, r15d
    rbx = t220;

    // 0x141d7dc3b: sub r15d, ecx
    r15 = t221;

    // 0x141d7dc3e: sub r15d, eax
    r15 = t222;

    // 0x141d7dc41: mov r10d, r15d
    r10 = t222;

    // 0x141d7dc44: shl r15, 0x1e
    r15 = t223;

    // 0x141d7dc48: or r15, r8
    r15 = t224;

    // 0x141d7dc4b: and ebx, edi
    rbx = t225;

    // 0x141d7dc4d: and r10d, edi
    r10 = t226;

    // 0x141d7dc50: mov r8, r12
    r8 = v5888;

    // 0x141d7dc53: shr r8, 0x3c
    r8 = t227;

    // 0x141d7dc57: shr r12, 0x3b
    r12 = t228;

    // 0x141d7dc5b: and r12b, 0xe
    r12 = t229;

    // 0x141d7dc62: setb r9b
    r9 = t230;

    // 0x141d7dc6c: sete sil
    rsi = t231;

    // 0x141d7dc70: and dl, sil
    rdx = t232;

    // 0x141d7dc73: or dl, r9b
    rdx = t233;

    // 0x141d7dc79: seta bl
    rbx = t234;

    // 0x141d7dc7c: or ecx, eax
    rcx = t235;

    // 0x141d7dc7e: neg ecx
    rcx = t236;

    // 0x141d7dc86: sete cl
    rcx = t237;

    // 0x141d7dc89: and al, cl
    rax = t238;

    // 0x141d7dc8b: or al, bl
    rax = t239;

    // 0x141d7dc8d: or al, r12b
    rax = t240;

    // 0x141d7dc90: add dl, r8b
    rdx = t241;

    // 0x141d7dc93: not al
    rax = t242;

    // 0x141d7dc95: add dl, al
    rdx = t243;

    // 0x141d7dc97: movzx eax, dl
    rax = t244;

    // 0x141d7dc9a: shl rax, 0x3c
    rax = t245;

    // 0x141d7dca8: and r15, rcx
    r15 = t246;

    // 0x141d7dcab: or r15, rax
    r15 = t247;

    // 0x141d7dcb2: mov rax, qword ptr [rbp - 0x30]
    rax = v5836;

    // 0x141d7dcb6: or rax, r11
    rax = v6281;

    // 0x141d7dcb9: or rax, qword ptr [rbp - 0x10]
    rax = v4605;

    // 0x141d7dcbd: mov rdx, rax
    rdx = v6783;

    // 0x141d7dcce: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3091;

    // 0x141d7dcd5: imul rax, rcx
    rax = t248;

    // 0x141d7dcd9: sub rcx, r15
    rcx = t249;

    // 0x141d7dcdc: imul rcx, rdx
    rcx = t250;

    // 0x141d7dce0: add rcx, r15
    rcx = t251;

    // 0x141d7dce3: sub rax, rcx
    rax = t252;

    // 0x141d7dce6: mov rsi, r13
    rsi = v6336;

    // 0x141d7dced: add rax, rcx
    rax = v6823;

    // 0x141d7dcfe: sub rcx, rax
    rcx = t253;

    // 0x141d7dd0b: add rdx, rcx
    rdx = t254;

    // 0x141d7dd12: lea rcx, [rax + rdx]
    rcx = v6845;

    // 0x141d7dd16: neg rax
    rax = t255;

    // 0x141d7dd19: sub rax, rdx
    rax = v6886;

    // 0x141d7dd26: add r12, rax
    r12 = t256;

    // 0x141d7dd29: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5544;

    // 0x141d7dd31: add r12, rcx
    r12 = v6884;

    // 0x141d7dd34: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3451;

    // 0x141d7dd3e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3104;

    // 0x141d7dd42: or eax, ecx
    rax = t257;

    // 0x141d7dd44: lea r8d, [rcx + r13]
    r8 = t258;

    // 0x141d7dd48: mov rdi, rcx
    rdi = v6930;

    // 0x141d7dd4b: mov ebx, r8d
    rbx = t258;

    // 0x141d7dd51: mov rax, qword ptr [rbp - 0xe0]
    rax = v5805;

    // 0x141d7dd7b: mov rax, qword ptr [rbp - 0x80]
    rax = v2829;

    // 0x141d7dd87: add r15, rax
    r15 = v7004;

    // 0x141d7dd8a: mov ecx, edi
    rcx = t259;

    // 0x141d7dd91: and ecx, eax
    rcx = t260;

    // 0x141d7dd93: and ebx, eax
    rbx = t261;

    // 0x141d7dd9d: mov rsi, r13
    rsi = v6926;

    // 0x141d7dda4: mov rax, rdi
    rax = v6943;

    // 0x141d7dda7: shr rax, 0x1e
    rax = t262;

    // 0x141d7ddab: mov r11d, eax
    r11 = t263;

    // 0x141d7ddae: and r11d, edx
    r11 = t264;

    // 0x141d7ddb7: lea edi, [rsi + rax]
    rdi = t265;

    // 0x141d7ddba: or eax, esi
    rax = t266;

    // 0x141d7ddc0: seta dl
    rdx = t267;

    // 0x141d7ddc8: seta cl
    rcx = t268;

    // 0x141d7ddcb: add edi, edx
    rdi = t269;

    // 0x141d7ddcd: mov ebx, edi
    rbx = t269;

    // 0x141d7ddcf: and ebx, r9d
    rbx = t270;

    // 0x141d7ddd2: sub edi, eax
    rdi = t271;

    // 0x141d7ddd4: sub edi, ecx
    rdi = t272;

    // 0x141d7ddd6: mov r9d, edi
    r9 = t272;

    // 0x141d7dddf: and r9d, r10d
    r9 = t273;

    // 0x141d7dde2: shl rdi, 0x1e
    rdi = t274;

    // 0x141d7dde6: or rdi, r8
    rdi = v7177;

    // 0x141d7dded: mov r8, qword ptr [rbp - 0x20]
    r8 = v3104;

    // 0x141d7ddf1: shr r8, 0x3c
    r8 = t275;

    // 0x141d7ddf8: or r10b, r8b
    r10 = t276;

    // 0x141d7ddfe: seta r11b
    r11 = t277;

    // 0x141d7de02: add esi, edx
    rsi = t278;

    // 0x141d7de0a: sete sil
    rsi = t279;

    // 0x141d7de0e: and dl, sil
    rdx = t280;

    // 0x141d7de11: or dl, r11b
    rdx = t281;

    // 0x141d7de17: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2792;

    // 0x141d7de1e: mov r9, qword ptr [rbp - 0x38]
    r9 = v5774;

    // 0x141d7de25: mov r9, qword ptr [rbp - 0x58]
    r9 = v6396;

    // 0x141d7de38: mov r12, rsi
    r12 = v7266;

    // 0x141d7de3b: seta bl
    rbx = t282;

    // 0x141d7de3e: add eax, ecx
    rax = t283;

    // 0x141d7de40: neg eax
    rax = t284;

    // 0x141d7de47: sete al
    rax = t285;

    // 0x141d7de4a: add r13b, r8b
    r13 = t276;

    // 0x141d7de4d: add r13b, dl
    r13 = t286;

    // 0x141d7de50: and cl, al
    rcx = t287;

    // 0x141d7de52: or cl, bl
    rcx = t288;

    // 0x141d7de54: add cl, r10b
    rcx = t289;

    // 0x141d7de57: sub r13b, cl
    r13 = t290;

    // 0x141d7de64: and rdi, rax
    rdi = t291;

    // 0x141d7de67: movzx eax, r13b
    rax = t292;

    // 0x141d7de6b: shl rax, 0x3c
    rax = t293;

    // 0x141d7de6f: or rdi, rax
    rdi = t294;

    // 0x141d7de72: mov r13, qword ptr [rbp - 0x88]
    r13 = v5113;

    // 0x141d7de79: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6783;

    // 0x141d7de7d: or rcx, r13
    rcx = v7422;

    // 0x141d7de80: mov rax, qword ptr [rbp - 0x128]
    rax = v3132;

    // 0x141d7de87: sub rax, rdi
    rax = t295;

    // 0x141d7de8a: imul rax, rcx
    rax = t296;

    // 0x141d7de8e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3184;

    // 0x141d7de95: sub rcx, rdi
    rcx = t297;

    // 0x141d7de98: lea rdx, [rax + rdi]
    rdx = t298;

    // 0x141d7de9c: sub rcx, rax
    rcx = t299;

    // 0x141d7de9f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5544;

    // 0x141d7dea3: mov rax, rsi
    rax = v7465;

    // 0x141d7dea6: or rax, qword ptr [rbp - 0x78]
    rax = v5338;

    // 0x141d7deae: add rcx, rdx
    rcx = v7455;

    // 0x141d7deb9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3145;

    // 0x141d7ded8: or r14, rsi
    r14 = v6977;

    // 0x141d7dedb: imul r14, rdx
    r14 = v7519;

    // 0x141d7deee: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3240;

    // 0x141d7def5: or cl, byte ptr [rbp - 1]
    rcx = t300;

    // 0x141d7def8: movzx ecx, cl
    rcx = t301;

    // 0x141d7defb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5836;

    // 0x141d7df01: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3197;

    // 0x141d7df08: mov rdx, r11
    rdx = v7579;

    // 0x141d7df0b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3549;

    // 0x141d7df12: sub rdx, rcx
    rdx = v7581;

    // 0x141d7df15: imul rdx, qword ptr [rbp - 0x40]
    rdx = t302;

    // 0x141d7df1a: add rdx, rcx
    rdx = v7593;

    // 0x141d7df27: mov r15, qword ptr [rbp - 0x110]
    r15 = v4527;

    // 0x141d7df2e: imul rsi, r15
    rsi = v7605;

    // 0x141d7df3c: imul r15, rcx
    r15 = v7613;

    // 0x141d7df40: mov r10, qword ptr [rbp - 0x20]
    r10 = v3104;

    // 0x141d7df44: sub r10, rdx
    r10 = t303;

    // 0x141d7df47: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5040;

    // 0x141d7df66: imul rdi, qword ptr [rbp - 0x10]
    rdi = t304;

    // 0x141d7df6f: sub r15, rdi
    r15 = t305;

    // 0x141d7df7c: add r8, r15
    r8 = t306;

    // 0x141d7df83: mov r14, r13
    r14 = v7420;

    // 0x141d7df86: or rcx, r13
    rcx = v7420;

    // 0x141d7df89: or rcx, rbx
    rcx = v7572;

    // 0x141d7df8c: or rcx, rax
    rcx = v7469;

    // 0x141d7df8f: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3158;

    // 0x141d7df96: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6756;

    // 0x141d7df9a: sub rbx, rdi
    rbx = t307;

    // 0x141d7dfa1: add rbx, rdi
    rbx = v7715;

    // 0x141d7dfb6: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3171;

    // 0x141d7dfbd: imul rcx, rbx
    rcx = t308;

    // 0x141d7dfc6: add rcx, rbx
    rcx = v7750;

    // 0x141d7dfd1: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2990;

    // 0x141d7dfd8: or rcx, qword ptr [rbp - 0x48]
    rcx = v7779;

    // 0x141d7dfdc: or rcx, r13
    rcx = v7781;

    // 0x141d7dfdf: or rcx, rax
    rcx = v7788;

    // 0x141d7dfe8: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3184;

    // 0x141d7dfef: sub r9, rax
    r9 = v7804;

    // 0x141d7dff2: imul rcx, r9
    rcx = v7806;

    // 0x141d7dff6: add rcx, rax
    rcx = v7814;

    // 0x141d7e00b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2794;

    // 0x141d7e012: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2829;

    // 0x141d7e016: mov rcx, rdi
    rcx = v7848;

    // 0x141d7e019: sub rcx, rdx
    rcx = t309;

    // 0x141d7e01c: add rcx, rax
    rcx = t310;

    // 0x141d7e029: imul r11, rax
    r11 = t311;

    // 0x141d7e02d: sub r11, rdx
    r11 = t312;

    // 0x141d7e030: sub r11, r10
    r11 = v7874;

    // 0x141d7e037: sub rcx, r10
    rcx = v7860;

    // 0x141d7e03a: sub rcx, r11
    rcx = v7894;

    // 0x141d7e047: add r9, rcx
    r9 = t313;

    // 0x141d7e04a: mov rcx, rdi
    rcx = v7848;

    // 0x141d7e051: sub rcx, rdx
    rcx = t314;

    // 0x141d7e054: lea rax, [rdx + r10]
    rax = v7597;

    // 0x141d7e058: sub rcx, r10
    rcx = v7926;

    // 0x141d7e05b: add rax, r11
    rax = v7934;

    // 0x141d7e05e: sub rcx, r11
    rcx = v7936;

    // 0x141d7e061: mov r13, qword ptr [rbp - 0x78]
    r13 = v5338;

    // 0x141d7e069: add rax, r9
    rax = v7944;

    // 0x141d7e06c: sub rcx, r9
    rcx = v7952;

    // 0x141d7e06f: mov rdx, rcx
    rdx = v7974;

    // 0x141d7e07c: add rcx, rdx
    rcx = t315;

    // 0x141d7e07f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5544;

    // 0x141d7e087: add rcx, rax
    rcx = v7966;

    // 0x141d7e09f: mov rax, qword ptr [rbp - 0x118]
    rax = v4676;

    // 0x141d7e0a6: add rax, qword ptr [rbp - 0xd0]
    rax = t316;

    // 0x141d7e0ad: sub rax, r9
    rax = t317;

    // 0x141d7e0ba: add rcx, rax
    rcx = t318;

    // 0x141d7e0bd: imul rcx, qword ptr [rbp - 0x10]
    rcx = t319;

    // 0x141d7e0c2: mov rax, qword ptr [rbp - 0x140]
    rax = v3756;

    // 0x141d7e0c9: sub rax, qword ptr [rbp - 0xb0]
    rax = t320;

    // 0x141d7e0da: add rdx, qword ptr [rbp - 0x108]
    rdx = t321;

    // 0x141d7e0e1: add rdx, rax
    rdx = t322;

    // 0x141d7e0e8: sub rax, rdx
    rax = v8062;

    // 0x141d7e0f5: add r10, rax
    r10 = t323;

    // 0x141d7e0f8: add r10, qword ptr [rbp - 0x100]
    r10 = t324;

    // 0x141d7e0ff: sub r15, r8
    r15 = v7668;

    // 0x141d7e10c: lea rax, [r15 + rbx]
    rax = t325;

    // 0x141d7e114: sub r15, rax
    r15 = v8118;

    // 0x141d7e121: add r11, r15
    r11 = t326;

    // 0x141d7e128: sub r15, r11
    r15 = v8134;

    // 0x141d7e12b: add r15, rbx
    r15 = t327;

    // 0x141d7e136: or rdi, r14
    rdi = v7690;

    // 0x141d7e139: add rcx, r9
    rcx = t328;

    // 0x141d7e146: sub r9, rcx
    r9 = t329;

    // 0x141d7e157: add rbx, rcx
    rbx = t330;

    // 0x141d7e15a: add rbx, r9
    rbx = v8211;

    // 0x141d7e165: mov r9, qword ptr [rbp - 0x148]
    r9 = v3130;

    // 0x141d7e16c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5679;

    // 0x141d7e170: add rcx, r9
    rcx = t331;

    // 0x141d7e173: add rcx, rdx
    rcx = v8242;

    // 0x141d7e176: mov rdx, rcx
    rdx = v8250;

    // 0x141d7e183: add rcx, rdx
    rcx = t332;

    // 0x141d7e186: add rcx, r10
    rcx = v8262;

    // 0x141d7e194: add rsi, qword ptr [rbp - 0x20]
    rsi = t333;

    // 0x141d7e198: add rsi, r8
    rsi = v8297;

    // 0x141d7e19b: add rsi, rax
    rsi = v8305;

    // 0x141d7e19e: add rsi, r11
    rsi = v8313;

    // 0x141d7e1a1: add rsi, r15
    rsi = v8321;

    // 0x141d7e1ae: add rax, rsi
    rax = t334;

    // 0x141d7e1b1: add rax, qword ptr [rbp - 0x38]
    rax = t335;

    // 0x141d7e1bc: pop rbp
    rbp = v2057;

    // 0x1403ccd6f: mov rsp, r12
    rsp = v7316;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7281;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6918;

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
    r9 = v7480;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7538;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7729;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7760;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7818;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8000;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8387;

    // 0x14014ff7b: mov rax, rcx
    rax = v8381;

    // 0x14014ff88: mov r10, rsi
    r10 = v8515;

    // 0x14014ff8b: imul r10, r8
    r10 = t336;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8523;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t337;

    // 0x14014ff96: mov rcx, r10
    rcx = v8523;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t338;

    // 0x14014ff9d: shr rbx, cl
    rbx = t339;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8437;

    // 0x14014ffa3: xor rbx, r10
    rbx = t340;

    // 0x14014ffa6: imul rbx, r8
    rbx = t341;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t342;

    // 0x14014ffad: shl rax, 0x30
    rax = t343;

    // 0x14014ffb1: or rax, r9
    rax = t344;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t345;

    // 0x14014ffc9: neg rcx
    rcx = t346;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t347;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t348;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t349;

    // 0x14014fff8: imul rdx, rbx
    rdx = t350;

    // 0x140150003: sub r9, rdx
    r9 = t351;

    // 0x140150006: mov rdx, rax
    rdx = v8579;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t352;
    *(uint8_t*)0x7fff001fee4e = t353;
    *(uint8_t*)0x7fff001fee4d = t354;
    *(uint8_t*)0x7fff001fee4c = t355;
    *(uint8_t*)0x7fff001fee4b = t356;
    *(uint8_t*)0x7fff001fee4a = t357;
    *(uint8_t*)0x7fff001fee49 = t358;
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
    *(uint8_t*)0x7fff001fee77 = t359;
    *(uint8_t*)0x7fff001fee76 = t360;
    *(uint8_t*)0x7fff001fee75 = t361;
    *(uint8_t*)0x7fff001fee74 = t362;
    *(uint8_t*)0x7fff001fee73 = t363;
    *(uint8_t*)0x7fff001fee72 = t364;
    *(uint8_t*)0x7fff001fee71 = t365;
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
    *(uint8_t*)0x7fff001fee97 = t366;
    *(uint8_t*)0x7fff001fee96 = t367;
    *(uint8_t*)0x7fff001fee95 = t368;
    *(uint8_t*)0x7fff001fee94 = t369;
    *(uint8_t*)0x7fff001fee93 = t370;
    *(uint8_t*)0x7fff001fee92 = t371;
    *(uint8_t*)0x7fff001fee91 = t372;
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
    *(uint8_t*)0x7fff001feecf = t373;
    *(uint8_t*)0x7fff001feece = t374;
    *(uint8_t*)0x7fff001feecd = t375;
    *(uint8_t*)0x7fff001feecc = t376;
    *(uint8_t*)0x7fff001feecb = t377;
    *(uint8_t*)0x7fff001feeca = t378;
    *(uint8_t*)0x7fff001feec9 = t379;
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
    *(uint8_t*)0x7fff001fee27 = t380;
    *(uint8_t*)0x7fff001fee26 = t381;
    *(uint8_t*)0x7fff001fee25 = t382;
    *(uint8_t*)0x7fff001fee24 = t383;
    *(uint8_t*)0x7fff001fee23 = t384;
    *(uint8_t*)0x7fff001fee22 = t385;
    *(uint8_t*)0x7fff001fee21 = t386;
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
    *(uint8_t*)0x7fff001fef2f = t387;
    *(uint8_t*)0x7fff001fef2e = t388;
    *(uint8_t*)0x7fff001fef2d = t389;
    *(uint8_t*)0x7fff001fef2c = t390;
    *(uint8_t*)0x7fff001fef2b = t391;
    *(uint8_t*)0x7fff001fef2a = t392;
    *(uint8_t*)0x7fff001fef29 = t393;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t394;
    *(uint8_t*)0x7fff001fef3e = t395;
    *(uint8_t*)0x7fff001fef3d = t396;
    *(uint8_t*)0x7fff001fef3c = t397;
    *(uint8_t*)0x7fff001fef3b = t398;
    *(uint8_t*)0x7fff001fef3a = t399;
    *(uint8_t*)0x7fff001fef39 = t400;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t401;
    *(uint8_t*)0x7fff001fef46 = t402;
    *(uint8_t*)0x7fff001fef45 = t403;
    *(uint8_t*)0x7fff001fef44 = t404;
    *(uint8_t*)0x7fff001fef43 = t405;
    *(uint8_t*)0x7fff001fef42 = t406;
    *(uint8_t*)0x7fff001fef41 = t407;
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
    *(uint8_t*)0x7fff001fef67 = t408;
    *(uint8_t*)0x7fff001fef66 = t409;
    *(uint8_t*)0x7fff001fef65 = t410;
    *(uint8_t*)0x7fff001fef64 = t411;
    *(uint8_t*)0x7fff001fef63 = t412;
    *(uint8_t*)0x7fff001fef62 = t413;
    *(uint8_t*)0x7fff001fef61 = t414;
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
    *(uint8_t*)0x7fff001fef97 = t415;
    *(uint8_t*)0x7fff001fef96 = t416;
    *(uint8_t*)0x7fff001fef95 = t417;
    *(uint8_t*)0x7fff001fef94 = t418;
    *(uint8_t*)0x7fff001fef93 = t419;
    *(uint8_t*)0x7fff001fef92 = t420;
    *(uint8_t*)0x7fff001fef91 = t421;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t422;
    *(uint8_t*)0x7fff001fef9e = t423;
    *(uint8_t*)0x7fff001fef9d = t424;
    *(uint8_t*)0x7fff001fef9c = t425;
    *(uint8_t*)0x7fff001fef9b = t426;
    *(uint8_t*)0x7fff001fef9a = t427;
    *(uint8_t*)0x7fff001fef99 = t428;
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
    *(uint8_t*)0x7fff001fefb7 = t429;
    *(uint8_t*)0x7fff001fefb6 = t430;
    *(uint8_t*)0x7fff001fefb5 = t431;
    *(uint8_t*)0x7fff001fefb4 = t432;
    *(uint8_t*)0x7fff001fefb3 = t433;
    *(uint8_t*)0x7fff001fefb2 = t434;
    *(uint8_t*)0x7fff001fefb1 = t435;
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

    // 0x1404033cc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419d7058: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419d7069: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d7d059: push rbp
    *(uint8_t*)0x7fff001fee37 = t408;
    *(uint8_t*)0x7fff001fee36 = t409;
    *(uint8_t*)0x7fff001fee35 = t410;
    *(uint8_t*)0x7fff001fee34 = t411;
    *(uint8_t*)0x7fff001fee33 = t412;
    *(uint8_t*)0x7fff001fee32 = t413;
    *(uint8_t*)0x7fff001fee31 = t414;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d7d079: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc05f28b6cc44a7d5;

    // 0x141d7d08d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc05f28b6cc44a7d6;

    // 0x141d7d0d6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xb3;
    *(uint8_t*)0x7fff001fecfe = 0xf1;
    *(uint8_t*)0x7fff001fecfd = 0x10;
    *(uint8_t*)0x7fff001fecfc = 0xf3;
    *(uint8_t*)0x7fff001fecfb = 0xdc;
    *(uint8_t*)0x7fff001fecfa = 0x98;
    *(uint8_t*)0x7fff001fecf9 = 0x81;
    *(uint64_t*)0x7fff001fecf8 = v2876;

    // 0x141d7d0f0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xa5;
    *(uint8_t*)0x7fff001fed06 = 0x20;
    *(uint8_t*)0x7fff001fed05 = 0x52;
    *(uint8_t*)0x7fff001fed04 = 0x72;
    *(uint8_t*)0x7fff001fed03 = 0xb1;
    *(uint8_t*)0x7fff001fed02 = 0xe7;
    *(uint8_t*)0x7fff001fed01 = 0xad;
    *(uint64_t*)0x7fff001fed00 = v2904;

    // 0x141d7d10a: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2829;

    // 0x141d7d12a: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd7982c20763e2f7b;

    // 0x141d7d130: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2990;

    // 0x141d7d143: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd7982c20763e2f7c;

    // 0x141d7d155: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x287852255661f186;

    // 0x141d7d15b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3039;

    // 0x141d7d162: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141d7d16c: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xc5;
    *(uint8_t*)0x7fff001fed66 = 0xf9;
    *(uint8_t*)0x7fff001fed65 = 0x6;
    *(uint8_t*)0x7fff001fed64 = 0x17;
    *(uint8_t*)0x7fff001fed63 = 0x5c;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x57;
    *(uint64_t*)0x7fff001fed60 = v3065;

    // 0x141d7d177: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t436;
    *(uint8_t*)0x7fff001fedde = t437;
    *(uint8_t*)0x7fff001feddd = t438;
    *(uint8_t*)0x7fff001feddc = t439;
    *(uint8_t*)0x7fff001feddb = t440;
    *(uint8_t*)0x7fff001fedda = t441;
    *(uint8_t*)0x7fff001fedd9 = t442;
    *(uint64_t*)0x7fff001fedd8 = v3078;

    // 0x141d7d17f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t443;
    *(uint8_t*)0x7fff001fed16 = t444;
    *(uint8_t*)0x7fff001fed15 = t445;
    *(uint8_t*)0x7fff001fed14 = t446;
    *(uint8_t*)0x7fff001fed13 = t447;
    *(uint8_t*)0x7fff001fed12 = t448;
    *(uint8_t*)0x7fff001fed11 = t449;
    *(uint64_t*)0x7fff001fed10 = v3091;

    // 0x141d7d18a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t450;
    *(uint8_t*)0x7fff001fee16 = t451;
    *(uint8_t*)0x7fff001fee15 = t452;
    *(uint8_t*)0x7fff001fee14 = t453;
    *(uint8_t*)0x7fff001fee13 = t454;
    *(uint8_t*)0x7fff001fee12 = t455;
    *(uint8_t*)0x7fff001fee11 = t456;
    *(uint64_t*)0x7fff001fee10 = v3104;

    // 0x141d7d195: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t457;
    *(uint8_t*)0x7fff001fee0e = t458;
    *(uint8_t*)0x7fff001fee0d = t459;
    *(uint8_t*)0x7fff001fee0c = t460;
    *(uint8_t*)0x7fff001fee0b = t461;
    *(uint8_t*)0x7fff001fee0a = t462;
    *(uint8_t*)0x7fff001fee09 = t463;
    *(uint64_t*)0x7fff001fee08 = v3117;

    // 0x141d7d1a7: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t464;
    *(uint8_t*)0x7fff001fed0e = t465;
    *(uint8_t*)0x7fff001fed0d = t466;
    *(uint8_t*)0x7fff001fed0c = t467;
    *(uint8_t*)0x7fff001fed0b = t468;
    *(uint8_t*)0x7fff001fed0a = t469;
    *(uint8_t*)0x7fff001fed09 = t470;
    *(uint64_t*)0x7fff001fed08 = v3132;

    // 0x141d7d1b5: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3145;

    // 0x141d7d1c3: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t471;
    *(uint8_t*)0x7fff001fece6 = t472;
    *(uint8_t*)0x7fff001fece5 = t473;
    *(uint8_t*)0x7fff001fece4 = t474;
    *(uint8_t*)0x7fff001fece3 = t475;
    *(uint8_t*)0x7fff001fece2 = t476;
    *(uint8_t*)0x7fff001fece1 = t477;
    *(uint64_t*)0x7fff001fece0 = v3158;

    // 0x141d7d1d1: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t478;
    *(uint8_t*)0x7fff001fecde = t479;
    *(uint8_t*)0x7fff001fecdd = t480;
    *(uint8_t*)0x7fff001fecdc = t481;
    *(uint8_t*)0x7fff001fecdb = t482;
    *(uint8_t*)0x7fff001fecda = t483;
    *(uint8_t*)0x7fff001fecd9 = t484;
    *(uint64_t*)0x7fff001fecd8 = v3171;

    // 0x141d7d1df: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t485;
    *(uint8_t*)0x7fff001fed7e = t486;
    *(uint8_t*)0x7fff001fed7d = t487;
    *(uint8_t*)0x7fff001fed7c = t488;
    *(uint8_t*)0x7fff001fed7b = t489;
    *(uint8_t*)0x7fff001fed7a = t490;
    *(uint8_t*)0x7fff001fed79 = t491;
    *(uint64_t*)0x7fff001fed78 = v3184;

    // 0x141d7d1ed: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t492;
    *(uint8_t*)0x7fff001fed8e = t493;
    *(uint8_t*)0x7fff001fed8d = t494;
    *(uint8_t*)0x7fff001fed8c = t495;
    *(uint8_t*)0x7fff001fed8b = t496;
    *(uint8_t*)0x7fff001fed8a = t497;
    *(uint8_t*)0x7fff001fed89 = t498;
    *(uint64_t*)0x7fff001fed88 = v3197;

    // 0x141d7d1fb: mov qword ptr [r8 + rcx], rbx
    *(uint8_t*)0x7fff001fed5f = 0xa5;
    *(uint8_t*)0x7fff001fed5e = 0x20;
    *(uint8_t*)0x7fff001fed5d = 0x52;
    *(uint8_t*)0x7fff001fed5c = 0x72;
    *(uint8_t*)0x7fff001fed5b = 0xb1;
    *(uint8_t*)0x7fff001fed5a = 0xe7;
    *(uint8_t*)0x7fff001fed59 = 0xad;
    *(uint64_t*)0x7fff001fed58 = v2912;

    // 0x141d7d20c: cmp r12, r8
    *(bytes<0>*)<sym> = 0x287852255661f185;

    // 0x141d7d213: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3240;

    // 0x141d7d28a: mov dword ptr [r9 + rsi], ebx
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint32_t*)0x7fff001ff030 = 0x0;

    // 0x141d7d2d3: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3451;

    // 0x141d7d31f: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3549;

    // 0x141d7d37e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3262;

    // 0x141d7d389: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3670;

    // 0x141d7d3c7: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3130;

    // 0x141d7d3d4: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xff;
    *(uint8_t*)0x7fff001fecf6 = 0xff;
    *(uint8_t*)0x7fff001fecf5 = 0xff;
    *(uint8_t*)0x7fff001fecf4 = 0xfe;
    *(uint8_t*)0x7fff001fecf3 = 0xbf;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xc2;
    *(uint64_t*)0x7fff001fecf0 = v3756;

    // 0x141d7d408: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v2827;

    // 0x141d7d413: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v3854;

    // 0x141d7d508: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4130;

    // 0x141d7d550: cmp r14, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x141d7d55b: and ecx, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x141d7d65f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4527;

    // 0x141d7d670: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t501;
    *(uint8_t*)0x7fff001fed86 = t502;
    *(uint8_t*)0x7fff001fed85 = t503;
    *(uint8_t*)0x7fff001fed84 = t504;
    *(uint8_t*)0x7fff001fed83 = t505;
    *(uint8_t*)0x7fff001fed82 = t506;
    *(uint8_t*)0x7fff001fed81 = t507;
    *(uint64_t*)0x7fff001fed80 = v4245;

    // 0x141d7d685: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t508;
    *(uint8_t*)0x7fff001fedfe = t509;
    *(uint8_t*)0x7fff001fedfd = t510;
    *(uint8_t*)0x7fff001fedfc = t511;
    *(uint8_t*)0x7fff001fedfb = t512;
    *(uint8_t*)0x7fff001fedfa = t513;
    *(uint8_t*)0x7fff001fedf9 = t514;
    *(uint64_t*)0x7fff001fedf8 = v4574;

    // 0x141d7d694: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t515;
    *(uint8_t*)0x7fff001fee2f = t515;

    // 0x141d7d698: and eax, edx
    *(bytes<0>*)<sym> = t516;

    // 0x141d7d69d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t517;
    *(uint8_t*)0x7fff001fee26 = t518;
    *(uint8_t*)0x7fff001fee25 = t519;
    *(uint8_t*)0x7fff001fee24 = t520;
    *(uint8_t*)0x7fff001fee23 = t521;
    *(uint8_t*)0x7fff001fee22 = t522;
    *(uint8_t*)0x7fff001fee21 = t523;
    *(uint64_t*)0x7fff001fee20 = v4605;

    // 0x141d7d6d0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t524;
    *(uint8_t*)0x7fff001fed1e = t525;
    *(uint8_t*)0x7fff001fed1d = t526;
    *(uint8_t*)0x7fff001fed1c = t527;
    *(uint8_t*)0x7fff001fed1b = t528;
    *(uint8_t*)0x7fff001fed1a = t529;
    *(uint8_t*)0x7fff001fed19 = t530;
    *(uint64_t*)0x7fff001fed18 = v4676;

    // 0x141d7d7d7: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t531;
    *(uint8_t*)0x7fff001fedee = t532;
    *(uint8_t*)0x7fff001feded = t533;
    *(uint8_t*)0x7fff001fedec = t534;
    *(uint8_t*)0x7fff001fedeb = t535;
    *(uint8_t*)0x7fff001fedea = t536;
    *(uint8_t*)0x7fff001fede9 = t537;
    *(uint64_t*)0x7fff001fede8 = v4983;

    // 0x141d7d7e5: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x7b;
    *(uint8_t*)0x7fff001fedc6 = 0xb2;
    *(uint8_t*)0x7fff001fedc5 = 0x80;
    *(uint8_t*)0x7fff001fedc4 = 0x6b;
    *(uint8_t*)0x7fff001fedc3 = 0xc6;
    *(uint8_t*)0x7fff001fedc2 = 0x4d;
    *(uint8_t*)0x7fff001fedc1 = 0xea;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x141d7d7ff: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5040;

    // 0x141d7d83a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5113;

    // 0x141d7d84b: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t538;
    *(uint8_t*)0x7fff001fed2e = t539;
    *(uint8_t*)0x7fff001fed2d = t540;
    *(uint8_t*)0x7fff001fed2c = t541;
    *(uint8_t*)0x7fff001fed2b = t542;
    *(uint8_t*)0x7fff001fed2a = t543;
    *(uint8_t*)0x7fff001fed29 = t544;
    *(uint64_t*)0x7fff001fed28 = v5142;

    // 0x141d7d870: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5192;

    // 0x141d7d8ef: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5338;

    // 0x141d7d906: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5cb6d0ebb6260a2d;

    // 0x141d7d94a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5793371fad715492;

    // 0x141d7d98a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf0e6d1bd9b755c3d;

    // 0x141d7d99d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5544;

    // 0x141d7d9cd: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x46;
    *(uint8_t*)0x7fff001fed36 = 0xa6;
    *(uint8_t*)0x7fff001fed35 = 0xb5;
    *(uint8_t*)0x7fff001fed34 = 0x3d;
    *(uint8_t*)0x7fff001fed33 = 0xd5;
    *(uint8_t*)0x7fff001fed32 = 0x8d;
    *(uint8_t*)0x7fff001fed31 = 0x26;
    *(uint64_t*)0x7fff001fed30 = v5613;

    // 0x141d7da01: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t545;
    *(uint8_t*)0x7fff001fedd6 = t546;
    *(uint8_t*)0x7fff001fedd5 = t547;
    *(uint8_t*)0x7fff001fedd4 = t548;
    *(uint8_t*)0x7fff001fedd3 = t549;
    *(uint8_t*)0x7fff001fedd2 = t550;
    *(uint8_t*)0x7fff001fedd1 = t551;
    *(uint64_t*)0x7fff001fedd0 = v5679;

    // 0x141d7da41: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t552;
    *(uint8_t*)0x7fff001fedfe = t553;
    *(uint8_t*)0x7fff001fedfd = t554;
    *(uint8_t*)0x7fff001fedfc = t555;
    *(uint8_t*)0x7fff001fedfb = t556;
    *(uint8_t*)0x7fff001fedfa = t557;
    *(uint8_t*)0x7fff001fedf9 = t558;
    *(uint64_t*)0x7fff001fedf8 = v5774;

    // 0x141d7da53: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5805;

    // 0x141d7da5d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5818;

    // 0x141d7da68: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5836;

    // 0x141d7da73: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t559;
    *(uint8_t*)0x7fff001fedf6 = t560;
    *(uint8_t*)0x7fff001fedf5 = t561;
    *(uint8_t*)0x7fff001fedf4 = t562;
    *(uint8_t*)0x7fff001fedf3 = t521;
    *(uint8_t*)0x7fff001fedf2 = t522;
    *(uint8_t*)0x7fff001fedf1 = t523;
    *(uint64_t*)0x7fff001fedf0 = v5856;

    // 0x141d7da87: mov esi, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x141d7da8a: and esi, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x141d7da92: mov ecx, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x141d7da95: and ecx, r11d
    *(bytes<0>*)<sym> = t565;

    // 0x141d7da98: add ecx, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x141d7da9a: add r11d, r12d
    *(bytes<0>*)<sym> = t567;

    // 0x141d7da9d: and r11d, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x141d7daa0: neg ecx
    *(bytes<0>*)<sym> = t569;

    // 0x141d7daa2: lea r10d, [r12 + rcx]
    *(bytes<0>*)<sym> = t570;

    // 0x141d7daa6: add r10d, 0x2afefc
    *(bytes<0>*)<sym> = t571;

    // 0x141d7daad: and r10d, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x141d7dab7: mov edx, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x141d7dab9: and edx, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x141d7dac2: and r8d, 0x66691e
    *(bytes<0>*)<sym> = t575;

    // 0x141d7dacc: cmp r10d, r11d
    *(bytes<0>*)<sym> = t576;

    // 0x141d7dad3: cmp r11d, esi
    *(bytes<0>*)<sym> = t577;

    // 0x141d7dad6: adc ecx, 0x33348f
    *(bytes<0>*)<sym> = t578;

    // 0x141d7dade: sub esi, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x141d7dae1: sub esi, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x141d7daee: and r11d, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x141d7daf1: and ecx, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x141d7db01: and ebx, 0x3f790
    *(bytes<0>*)<sym> = t583;

    // 0x141d7db07: or r8d, r9d
    *(bytes<0>*)<sym> = t584;

    // 0x141d7db0a: neg r8d
    *(bytes<0>*)<sym> = t585;

    // 0x141d7db10: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t586;

    // 0x141d7db1b: and r14d, r9d
    *(bytes<0>*)<sym> = t587;

    // 0x141d7db21: cmp r11d, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x141d7db28: or r8d, r14d
    *(bytes<0>*)<sym> = t589;

    // 0x141d7db2b: or r8d, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x141d7db2e: cmp ecx, edx
    *(bytes<0>*)<sym> = t591;

    // 0x141d7db30: adc r10d, 0
    *(bytes<0>*)<sym> = t592;

    // 0x141d7db46: mov qword ptr [r9 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6211;

    // 0x141d7db4a: sub r10d, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x141d7db5a: add r10d, 0x1fbc8
    *(bytes<0>*)<sym> = t594;

    // 0x141d7dbde: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t595;
    *(uint8_t*)0x7fff001fedde = t596;
    *(uint8_t*)0x7fff001feddd = t597;
    *(uint8_t*)0x7fff001feddc = t598;
    *(uint8_t*)0x7fff001feddb = t599;
    *(uint8_t*)0x7fff001fedda = t600;
    *(uint8_t*)0x7fff001fedd9 = t601;
    *(uint64_t*)0x7fff001fedd8 = v6396;

    // 0x141d7dbe7: mov ecx, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x141d7dbea: and ecx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x141d7dbec: add ecx, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x141d7dbee: lea ebx, [r12 + rax]
    *(bytes<0>*)<sym> = t604;

    // 0x141d7dbf7: and ebx, edi
    *(bytes<0>*)<sym> = t605;

    // 0x141d7dbf9: neg ecx
    *(bytes<0>*)<sym> = t606;

    // 0x141d7dbfb: lea r8d, [r12 + rcx]
    *(bytes<0>*)<sym> = t607;

    // 0x141d7dbff: add r8d, 0x11db07e5
    *(bytes<0>*)<sym> = t608;

    // 0x141d7dc06: and r8d, edi
    *(bytes<0>*)<sym> = t609;

    // 0x141d7dc17: and ecx, 0x2da499a2
    *(bytes<0>*)<sym> = t610;

    // 0x141d7dc1f: cmp ebx, eax
    *(bytes<0>*)<sym> = t611;

    // 0x141d7dc26: cmp r8d, ebx
    *(bytes<0>*)<sym> = t612;

    // 0x141d7dc2c: add esi, edx
    *(bytes<0>*)<sym> = t613;

    // 0x141d7dc34: lea r15d, [rsi + r9]
    *(bytes<0>*)<sym> = t614;

    // 0x141d7dc3b: sub r15d, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x141d7dc3e: sub r15d, eax
    *(bytes<0>*)<sym> = t616;

    // 0x141d7dc4b: and ebx, edi
    *(bytes<0>*)<sym> = t617;

    // 0x141d7dc4d: and r10d, edi
    *(bytes<0>*)<sym> = t618;

    // 0x141d7dc5f: cmp ebx, r9d
    *(bytes<0>*)<sym> = t619;

    // 0x141d7dc66: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t620;

    // 0x141d7dc76: cmp r10d, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x141d7dc7c: or ecx, eax
    *(bytes<0>*)<sym> = t622;

    // 0x141d7dc7e: neg ecx
    *(bytes<0>*)<sym> = t623;

    // 0x141d7dc80: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t624;

    // 0x141d7dc97: movzx eax, dl
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x141d7dcae: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t627;
    *(uint8_t*)0x7fff001fee0e = t628;
    *(uint8_t*)0x7fff001fee0d = t629;
    *(uint8_t*)0x7fff001fee0c = t630;
    *(uint8_t*)0x7fff001fee0b = t631;
    *(uint8_t*)0x7fff001fee0a = t632;
    *(uint8_t*)0x7fff001fee09 = t633;
    *(uint64_t*)0x7fff001fee08 = v6756;

    // 0x141d7dcc0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t634;
    *(uint8_t*)0x7fff001fede6 = t635;
    *(uint8_t*)0x7fff001fede5 = t636;
    *(uint8_t*)0x7fff001fede4 = t637;
    *(uint8_t*)0x7fff001fede3 = t521;
    *(uint8_t*)0x7fff001fede2 = t522;
    *(uint8_t*)0x7fff001fede1 = t523;
    *(uint64_t*)0x7fff001fede0 = v6783;

    // 0x141d7dd42: or eax, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x141d7dd44: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t638;

    // 0x141d7dd6d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6984;

    // 0x141d7dd8a: mov ecx, edi
    *(bytes<0>*)<sym> = t639;

    // 0x141d7dd91: and ecx, eax
    *(bytes<0>*)<sym> = t640;

    // 0x141d7dd93: and ebx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x141d7ddab: mov r11d, eax
    *(bytes<0>*)<sym> = t642;

    // 0x141d7ddae: and r11d, edx
    *(bytes<0>*)<sym> = t643;

    // 0x141d7ddb7: lea edi, [rsi + rax]
    *(bytes<0>*)<sym> = t642;

    // 0x141d7ddba: or eax, esi
    *(bytes<0>*)<sym> = t642;

    // 0x141d7ddbe: cmp ecx, ebx
    *(bytes<0>*)<sym> = t644;

    // 0x141d7ddc5: cmp r8d, ebx
    *(bytes<0>*)<sym> = t645;

    // 0x141d7ddcb: add edi, edx
    *(bytes<0>*)<sym> = t646;

    // 0x141d7ddcf: and ebx, r9d
    *(bytes<0>*)<sym> = t647;

    // 0x141d7ddd2: sub edi, eax
    *(bytes<0>*)<sym> = t648;

    // 0x141d7ddd4: sub edi, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x141d7dddf: and r9d, r10d
    *(bytes<0>*)<sym> = t650;

    // 0x141d7ddfb: cmp r11d, ebx
    *(bytes<0>*)<sym> = t651;

    // 0x141d7de02: add esi, edx
    *(bytes<0>*)<sym> = t652;

    // 0x141d7de04: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t653;

    // 0x141d7de14: cmp r9d, ebx
    *(bytes<0>*)<sym> = t654;

    // 0x141d7de22: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fee47 = t655;
    *(uint8_t*)0x7fff001fee46 = t656;
    *(uint8_t*)0x7fff001fee45 = t657;
    *(uint8_t*)0x7fff001fee44 = t658;
    *(uint8_t*)0x7fff001fee43 = t659;
    *(uint8_t*)0x7fff001fee42 = t660;
    *(uint8_t*)0x7fff001fee41 = t661;
    *(uint64_t*)0x7fff001fee40 = v7268;

    // 0x141d7de29: mov qword ptr [rsi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t662;
    *(uint8_t*)0x7fff001fee4e = t663;
    *(uint8_t*)0x7fff001fee4d = t664;
    *(uint8_t*)0x7fff001fee4c = t665;
    *(uint8_t*)0x7fff001fee4b = t666;
    *(uint8_t*)0x7fff001fee4a = t667;
    *(uint8_t*)0x7fff001fee49 = t668;
    *(uint64_t*)0x7fff001fee48 = v7281;

    // 0x141d7de2d: mov qword ptr [rsi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t669;
    *(uint8_t*)0x7fff001fee76 = t670;
    *(uint8_t*)0x7fff001fee75 = t671;
    *(uint8_t*)0x7fff001fee74 = t672;
    *(uint8_t*)0x7fff001fee73 = t673;
    *(uint8_t*)0x7fff001fee72 = t674;
    *(uint8_t*)0x7fff001fee71 = t675;
    *(uint64_t*)0x7fff001fee70 = v6918;

    // 0x141d7de31: mov qword ptr [rsi + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7014;

    // 0x141d7de3e: add eax, ecx
    *(bytes<0>*)<sym> = t676;

    // 0x141d7de40: neg eax
    *(bytes<0>*)<sym> = t677;

    // 0x141d7de42: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t678;

    // 0x141d7de67: movzx eax, r13b
    *(bytes<0>*)<sym> = t679;
    *(bytes<0>*)<sym> = t680;

    // 0x141d7deb1: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t681;
    *(uint8_t*)0x7fff001fef2e = t682;
    *(uint8_t*)0x7fff001fef2d = t683;
    *(uint8_t*)0x7fff001fef2c = t684;
    *(uint8_t*)0x7fff001fef2b = t685;
    *(uint8_t*)0x7fff001fef2a = t686;
    *(uint8_t*)0x7fff001fef29 = t687;
    *(uint64_t*)0x7fff001fef28 = v7480;

    // 0x141d7dee6: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7538;

    // 0x141d7def8: movzx ecx, cl
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t688;

    // 0x141d7df6b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t689;
    *(uint8_t*)0x7fff001fee16 = t690;
    *(uint8_t*)0x7fff001fee15 = t691;
    *(uint8_t*)0x7fff001fee14 = t692;
    *(uint8_t*)0x7fff001fee13 = t693;
    *(uint8_t*)0x7fff001fee12 = t694;
    *(uint8_t*)0x7fff001fee11 = t695;
    *(uint64_t*)0x7fff001fee10 = v7653;

    // 0x141d7dfa4: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t696;
    *(uint8_t*)0x7fff001fef46 = t697;
    *(uint8_t*)0x7fff001fef45 = t698;
    *(uint8_t*)0x7fff001fef44 = t699;
    *(uint8_t*)0x7fff001fef43 = t700;
    *(uint8_t*)0x7fff001fef42 = t701;
    *(uint8_t*)0x7fff001fef41 = t702;
    *(uint64_t*)0x7fff001fef40 = v7729;

    // 0x141d7dfc9: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t703;
    *(uint8_t*)0x7fff001fef66 = t704;
    *(uint8_t*)0x7fff001fef65 = t705;
    *(uint8_t*)0x7fff001fef64 = t706;
    *(uint8_t*)0x7fff001fef63 = t707;
    *(uint8_t*)0x7fff001fef62 = t708;
    *(uint8_t*)0x7fff001fef61 = t709;
    *(uint64_t*)0x7fff001fef60 = v7760;

    // 0x141d7dff9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t710;
    *(uint8_t*)0x7fff001fef9e = t711;
    *(uint8_t*)0x7fff001fef9d = t712;
    *(uint8_t*)0x7fff001fef9c = t713;
    *(uint8_t*)0x7fff001fef9b = t714;
    *(uint8_t*)0x7fff001fef9a = t715;
    *(uint8_t*)0x7fff001fef99 = t716;
    *(uint64_t*)0x7fff001fef98 = v7818;

    // 0x141d7e08a: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t717;
    *(uint8_t*)0x7fff001fefb6 = t718;
    *(uint8_t*)0x7fff001fefb5 = t719;
    *(uint8_t*)0x7fff001fefb4 = t720;
    *(uint8_t*)0x7fff001fefb3 = t721;
    *(uint8_t*)0x7fff001fefb2 = t722;
    *(uint8_t*)0x7fff001fefb1 = t723;
    *(uint64_t*)0x7fff001fefb0 = v8000;

    // 0x141d7e15d: mov qword ptr [r12 + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = t724;
    *(uint8_t*)0x7fff001fefde = t725;
    *(uint8_t*)0x7fff001fefdd = t726;
    *(uint8_t*)0x7fff001fefdc = t727;
    *(uint8_t*)0x7fff001fefdb = t728;
    *(uint8_t*)0x7fff001fefda = t729;
    *(uint8_t*)0x7fff001fefd9 = t730;
    *(uint64_t*)0x7fff001fefd8 = v8219;

    // 0x141d7e189: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t731;
    *(uint8_t*)0x7fff001fefe6 = t732;
    *(uint8_t*)0x7fff001fefe5 = t733;
    *(uint8_t*)0x7fff001fefe4 = t734;
    *(uint8_t*)0x7fff001fefe3 = t735;
    *(uint8_t*)0x7fff001fefe2 = t736;
    *(uint8_t*)0x7fff001fefe1 = t737;
    *(uint64_t*)0x7fff001fefe0 = v8270;

    // 0x1403ccd72: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x1403ccd77;

    // 0x1403ccd7f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x1403ccd83;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t738;
    *(uint8_t*)0x7fff001feff6 = t739;
    *(uint8_t*)0x7fff001feff5 = t740;
    *(uint8_t*)0x7fff001feff4 = t741;
    *(uint8_t*)0x7fff001feff3 = t742;
    *(uint8_t*)0x7fff001feff2 = t743;
    *(uint8_t*)0x7fff001feff1 = t744;
    *(uint64_t*)0x7fff001feff0 = v8393;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t745;
    *(uint8_t*)0x7fff001fefee = t746;
    *(uint8_t*)0x7fff001fefed = t747;
    *(uint8_t*)0x7fff001fefec = t748;
    *(uint8_t*)0x7fff001fefeb = t749;
    *(uint8_t*)0x7fff001fefea = t750;
    *(uint8_t*)0x7fff001fefe9 = t751;
    *(uint64_t*)0x7fff001fefe8 = v8401;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t752;
    *(uint8_t*)0x7fff001fefe6 = t753;
    *(uint8_t*)0x7fff001fefe5 = t754;
    *(uint8_t*)0x7fff001fefe4 = t755;
    *(uint8_t*)0x7fff001fefe3 = t756;
    *(uint8_t*)0x7fff001fefe2 = t757;
    *(uint8_t*)0x7fff001fefe1 = t758;
    *(uint64_t*)0x7fff001fefe0 = v8433;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t759;
    *(uint8_t*)0x7fff001fefde = t760;
    *(uint8_t*)0x7fff001fefdd = t761;
    *(uint8_t*)0x7fff001fefdc = t762;
    *(uint8_t*)0x7fff001fefdb = t763;
    *(uint8_t*)0x7fff001fefda = t764;
    *(uint8_t*)0x7fff001fefd9 = t765;
    *(uint64_t*)0x7fff001fefd8 = v8431;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x80edf6ce1e3c0c26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x80edf6ce1e3c0c28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x80edf6ce1e3c0c2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x80edf6ce1e3c0c2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x80edf6ce1e3c0c2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x80edf6ce1e3c0c30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x80edf6ce1e3c0c32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x80edf6ce1e3c0c34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x80edf6ce1e3c0c36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x80edf6ce1e3c0c38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x80edf6ce1e3c0c3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x80edf6ce1e3c0c3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x80edf6ce1e3c0c3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x80edf6ce1e3c0c40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x80edf6ce1e3c0c42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x80edf6ce1e3c0c44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x80edf6ce1e3c0c46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x80edf6ce1e3c0c48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x80edf6ce1e3c0c4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x80edf6ce1e3c0c4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x80edf6ce1e3c0c4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x80edf6ce1e3c0c50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x80edf6ce1e3c0c52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x80edf6ce1e3c0c54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x80edf6ce1e3c0c56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x80edf6ce1e3c0c58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x80edf6ce1e3c0c5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x80edf6ce1e3c0c5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x80edf6ce1e3c0c5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x80edf6ce1e3c0c60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x80edf6ce1e3c0c62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x80edf6ce1e3c0c64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x80edf6ce1e3c0c66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x80edf6ce1e3c0c68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x80edf6ce1e3c0c6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x80edf6ce1e3c0c6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x80edf6ce1e3c0c6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x80edf6ce1e3c0c70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x80edf6ce1e3c0c72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x80edf6ce1e3c0c74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x80edf6ce1e3c0c76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x80edf6ce1e3c0c78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x80edf6ce1e3c0c7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;
```
