# Devirtualized pseudocode — chain driver_1403c3e1c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c3e1c` |
| seed | `0xa720b0f279f66a78` |
| insns_emulated | `4000` |
| expected_insns | `1071` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1666` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1000 |
| raw mem_writes | 6992 |
| stmts after lifting | 7992 |
| constant-only writes before fold | 6770 |
| constant-only writes after fold  | 6770 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 6187 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff034
   rcx = 0xde
   rdx = 0x7fff001ff030
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1668
```

## CSE common sub-expressions

```
    t1 = (v3475 + v3104)
    t2 = (v3495 - v3130)
    t3 = (v3503 - v3491)
    t4 = (v3527 + v3535)
    t5 = (v3877 ^ v3873)
    t6 = (v3879 * v3873)
    t7 = (v3890 >> 0x3c)
    t8 = (v3899 >> 0x20)
    t9 = (v3901 >> (zext<64>(extract<7:0>(v3892)) & 0x3f))
   t10 = (v3908 ^ v3886)
   t11 = (v3924 ^ v3922)
   t12 = (v3926 * v3922)
   t13 = (v3937 >> 0x3c)
   t14 = (v3946 >> 0x20)
   t15 = (v3948 >> (zext<64>(extract<7:0>(v3939)) & 0x3f))
   t16 = (v3915 * v3873)
   t17 = (v3955 ^ v3933)
   t18 = (v3966 * v3922)
   t19 = (v3962 ^ v3973)
   t20 = (v3986 ^ v3984)
   t21 = (v3990 * v3984)
   t22 = (v4001 >> 0x3c)
   t23 = (v4010 >> 0x20)
   t24 = (v4012 >> (zext<64>(extract<7:0>(v4003)) & 0x3f))
   t25 = (v4026 + v3977)
   t26 = (v4019 ^ v3997)
   t27 = (v4036 * v3984)
   t28 = (v4043 ^ v3973)
   t29 = (v4054 ^ v4047)
   t30 = (v4065 ^ v4063)
   t31 = (v4067 * v4063)
   t32 = (v4078 >> 0x3c)
   t33 = (v4087 >> 0x20)
   t34 = (v4089 >> (zext<64>(extract<7:0>(v4080)) & 0x3f))
   t35 = (v4096 ^ v4074)
   t36 = (v4103 * v4063)
   t37 = (v4110 ^ v3973)
   t38 = (v4121 ^ v4114)
   t39 = (v4123 | v4056)
   t40 = concat(0x0, ((v4157 == 1) ? 0x1 : 0x0))
   t41 = (v4163 ^ v4161)
   t42 = (v4165 * v4161)
   t43 = (v4176 >> 0x3c)
   t44 = (v4185 >> 0x20)
   t45 = (v4187 >> (zext<64>(extract<7:0>(v4178)) & 0x3f))
   t46 = (v4194 ^ v4172)
   t47 = (v4201 * v4161)
   t48 = (v4208 ^ v3973)
   t49 = concat(0x0, ((v4227 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4233)
   t51 = (v4234 * v4028)
   t52 = (v4251 ^ v4247)
   t53 = (v4253 * v4247)
   t54 = (v4264 >> 0x3c)
   t55 = (v4273 >> 0x20)
   t56 = (v4275 >> (zext<64>(extract<7:0>(v4266)) & 0x3f))
   t57 = (v4282 ^ v4260)
   t58 = (v4298 ^ v4296)
   t59 = (v4302 * v4296)
   t60 = (v4313 >> 0x3c)
   t61 = (v4322 >> 0x20)
   t62 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
   t63 = (v4289 * v4247)
   t64 = (v4331 ^ v4309)
   t65 = (v4342 * v4296)
   t66 = (v4338 ^ v4349)
   t67 = (v4362 ^ v4360)
   t68 = (v4364 * v4360)
   t69 = (v4375 >> 0x3c)
   t70 = (v4384 >> 0x20)
   t71 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t72 = (v4400 ^ v4353)
   t73 = (v4393 ^ v4371)
   t74 = (v4409 * v4360)
   t75 = (v4416 ^ v4349)
   t76 = (v4427 ^ v4420)
   t77 = (v4429 | v4402)
   t78 = (v4445 ^ v4443)
   t79 = (v4447 * v4443)
   t80 = (v4458 >> 0x3c)
   t81 = (v4467 >> 0x20)
   t82 = (v4469 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
   t83 = (v4476 ^ v4454)
   t84 = (v4483 * v4443)
   t85 = (v4490 ^ v4349)
   t86 = (v4501 ^ v4494)
   t87 = (v4545 - v4245)
   t88 = (v4558 + 0x3f852)
   t89 = (v4503 | v4436)
   t90 = concat(0x0, ((v4594 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4604)
   t92 = (v4627 ^ v4625)
   t93 = (v4629 * v4625)
   t94 = (v4640 >> 0x3c)
   t95 = (v4649 >> 0x20)
   t96 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
   t97 = (v4658 ^ v4636)
   t98 = (v4665 * v4625)
   t99 = (v4672 ^ v4349)
  t100 = (v4574 + v4245)
  t101 = (v4702 - v4694)
  t102 = (v4712 + v4704)
  t103 = (v4726 ^ v4722)
  t104 = (v4728 * v4722)
  t105 = (v4739 >> 0x3c)
  t106 = (v4748 >> 0x20)
  t107 = (v4750 >> (zext<64>(extract<7:0>(v4741)) & 0x3f))
  t108 = (v4757 ^ v4735)
  t109 = (v4300 ^ v4771)
  t110 = (v4773 * v4771)
  t111 = (v4784 >> 0x3c)
  t112 = (v4793 >> 0x20)
  t113 = (v4795 >> (zext<64>(extract<7:0>(v4786)) & 0x3f))
  t114 = (v4764 * v4722)
  t115 = (v4802 ^ v4780)
  t116 = (v4813 * v4771)
  t117 = (v4809 ^ v4820)
  t118 = (v4833 ^ v4831)
  t119 = (v4835 * v4831)
  t120 = (v4846 >> 0x3c)
  t121 = (v4855 >> 0x20)
  t122 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
  t123 = (v4871 ^ v4824)
  t124 = (v4864 ^ v4842)
  t125 = (v4880 * v4831)
  t126 = (v4887 ^ v4820)
  t127 = (v4898 ^ v4891)
  t128 = (v4900 | v4873)
  t129 = (v4916 ^ v4914)
  t130 = (v4920 * v4914)
  t131 = (v4931 >> 0x3c)
  t132 = (v4940 >> 0x20)
  t133 = (v4942 >> (zext<64>(extract<7:0>(v4933)) & 0x3f))
  t134 = (v4949 ^ v4927)
  t135 = (v4956 * v4914)
  t136 = (v4963 ^ v4820)
  t137 = (v4974 ^ v4967)
  t138 = (v4714 * v4612)
  t139 = (v4694 + v4983)
  t140 = (v5030 - v5022)
  t141 = (v4976 | v4907)
  t142 = concat(0x0, ((v5069 == 1) ? 0x1 : 0x0))
  t143 = (v5075 ^ v5073)
  t144 = (v5077 * v5073)
  t145 = (v5088 >> 0x3c)
  t146 = (v5097 >> 0x20)
  t147 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
  t148 = zext<?>(v5113)
  t149 = (v5106 ^ v5084)
  t150 = (v5132 * v5073)
  t151 = (v5139 ^ v4820)
  t152 = (v5161 - v5022)
  t153 = (v5163 - v5053)
  t154 = (v5179 + v5171)
  t155 = (v5181 * v5114)
  t156 = (v5189 + v5053)
  t157 = (v5193 + v5022)
  t158 = (v5214 - v5206)
  t159 = (v5632 - v5022)
  t160 = (v5634 - v5053)
  t161 = (v5642 - v5189)
  t162 = (v5650 - v5352)
  t163 = (v5666 + v5658)
  t164 = (v5676 + v5678)
  t165 = (v5699 + v5680)
  t166 = (v5701 + v4983)
  t167 = (v5709 + v5193)
  t168 = (v5717 + v5352)
  t169 = (v5725 + v5765)
  t170 = (v5798 * v5857)
  t171 = zext<?>(v5891)
  t172 = zext<?>(v5894)
  t173 = zext<?>(v5904)
  t174 = zext<?>(v5907)
  t175 = zext<?>(v5915)
  t176 = zext<?>(v5924)
  t177 = zext<?>(v5933)
  t178 = zext<?>(v5941)
  t179 = zext<?>(v5950)
  t180 = zext<?>(v5953)
  t181 = zext<?>(v5962)
  t182 = (v5970 >> 0x17)
  t183 = zext<?>(v5979)
  t184 = zext<?>(v5982)
  t185 = (v5990 >> 0x16)
  t186 = zext<?>(v5999)
  t187 = concat(0x0, (((~(v6016) & ~(v6020)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v6032)
  t189 = zext<?>(v6043)
  t190 = zext<?>(v6052)
  t191 = (v6053 << 0x17)
  t192 = (v6063 | v5963)
  t193 = zext<?>(v6077)
  t194 = zext<?>(v6085)
  t195 = (v6093 >> 0x2e)
  t196 = (v6102 >> 0x2d)
  t197 = zext<?>(v6111)
  t198 = zext<?>(v6119)
  t199 = zext<?>(v6127)
  t200 = concat(0x0, ((v6148 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6152)
  t202 = concat(0x0, (((~(v6169) & ~(v6173)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6177)
  t204 = zext<?>(v6185)
  t205 = zext<?>(v6201)
  t206 = zext<?>(v6227)
  t207 = (v6236 & v6070)
  t208 = zext<?>(v6245)
  t209 = (v6246 << 0x2e)
  t210 = (v6238 | v6254)
  t211 = (v6268 * v5794)
  t212 = (v6261 - v5879)
  t213 = (v6270 - v5879)
  t214 = (v6288 - v6284)
  t215 = (v6306 - v5879)
  t216 = (v5879 + v6284)
  t217 = (v6313 - v6284)
  t218 = (v6296 * v6337)
  t219 = (v6321 + v6339)
  t220 = (v6329 - v6339)
  t221 = (v6359 + v6351)
  t222 = (v6371 + v6343)
  t223 = (v6383 - v6375)
  t224 = zext<?>(v6418)
  t225 = zext<?>(v6421)
  t226 = zext<?>(v6429)
  t227 = zext<?>(v6438)
  t228 = zext<?>(v6443)
  t229 = zext<?>(v6451)
  t230 = zext<?>(v6460)
  t231 = zext<?>(v6463)
  t232 = zext<?>(v6472)
  t233 = (v6480 >> 0x1e)
  t234 = (v6489 >> 0x1d)
  t235 = zext<?>(v6498)
  t236 = concat(0x0, ((v6515 == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, (((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v6540)
  t239 = zext<?>(v6551)
  t240 = zext<?>(v6556)
  t241 = zext<?>(v6565)
  t242 = (v6566 << 0x1e)
  t243 = (v6576 | v6473)
  t244 = zext<?>(v6590)
  t245 = zext<?>(v6598)
  t246 = (v6606 >> 0x3c)
  t247 = (v5889 >> 0x3b)
  t248 = concat(extract<63:8>(v6615), (extract<7:0>(v6615) & 0xe))
  t249 = concat(0x16d24c, ((v6631 == 1) ? 0x1 : 0x0))
  t250 = concat(extract<63:8>(v6541), ((v6644 == 1) ? 0x1 : 0x0))
  t251 = concat(0x0, (((v6515 == 1) ? 0x1 : 0x0) & ((v6644 == 1) ? 0x1 : 0x0)))
  t252 = concat(0x0, ((((v6515 == 1) ? 0x1 : 0x0) & ((v6644 == 1) ? 0x1 : 0x0)) | ((v6631 == 1) ? 0x1 : 0x0)))
  t253 = concat(extract<63:8>(v6591), (((~(v6664) & ~(v6668)) == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v6672)
  t255 = zext<?>(v6680)
  t256 = concat(extract<63:8>(v6681), ((v6694 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, ((((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)))
  t258 = concat(0x0, (((((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6664) & ~(v6668)) == 1) ? 0x1 : 0x0)))
  t259 = concat(0x0, ((((((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6664) & ~(v6668)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6615) & 0xe)))
  t260 = concat(0x0, (((((v6515 == 1) ? 0x1 : 0x0) & ((v6644 == 1) ? 0x1 : 0x0)) | ((v6631 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6608)))
  t261 = concat(0x0, ~(((((((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6664) & ~(v6668)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6615) & 0xe))))
  t262 = concat(0x0, ((((((v6515 == 1) ? 0x1 : 0x0) & ((v6644 == 1) ? 0x1 : 0x0)) | ((v6631 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6608)) + ~(((((((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6664) & ~(v6668)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6615) & 0xe)))))
  t263 = zext<?>(v6738)
  t264 = (v6739 << 0x3c)
  t265 = (v6583 & v6748)
  t266 = (v6750 | v6741)
  t267 = (v6777 | v4605)
  t268 = (v6804 * v6806)
  t269 = (v6806 - v6757)
  t270 = (v6812 * v6791)
  t271 = (v6820 + v6757)
  t272 = (v6808 - v6824)
  t273 = (v6832 * v6337)
  t274 = (v6842 + v6824)
  t275 = (v6856 - v6846)
  t276 = (v6871 + v6863)
  t277 = (v6846 + v6881)
  t278 = -(v6846)
  t279 = (v6887 - v6881)
  t280 = (v6903 + v6895)
  t281 = zext<?>(v6933)
  t282 = zext<?>(v6941)
  t283 = zext<?>(v6969)
  t284 = (v7008 * v6986)
  t285 = (v7012 + v7006)
  t286 = zext<?>(v7024)
  t287 = zext<?>(v7029)
  t288 = zext<?>(v7037)
  t289 = (v7063 >> 0x1e)
  t290 = zext<?>(v7072)
  t291 = zext<?>(v7075)
  t292 = zext<?>(v7085)
  t293 = zext<?>(v7088)
  t294 = concat(0x0, (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0))
  t295 = concat(0x0, (((~(v7122) & ~(v7126)) == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v7130)
  t297 = zext<?>(v7141)
  t298 = zext<?>(v7149)
  t299 = zext<?>(v7158)
  t300 = zext<?>(v7171)
  t301 = (v7159 << 0x1e)
  t302 = (v7200 >> 0x3c)
  t303 = concat(0x0, extract<7:0>(v7202))
  t304 = concat(extract<63:8>(v7076), (((~(v7220) & ~(v7224)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v7228)
  t306 = concat(extract<63:8>(v7229), ((v7242 == 1) ? 0x1 : 0x0))
  t307 = concat(0x0, ((((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0) & ((v7242 == 1) ? 0x1 : 0x0)))
  t308 = concat(0x0, (((((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0) & ((v7242 == 1) ? 0x1 : 0x0)) | (((~(v7220) & ~(v7224)) == 1) ? 0x1 : 0x0)))
  t309 = concat(extract<63:8>(v7142), (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v7322)
  t311 = zext<?>(v7331)
  t312 = concat(extract<63:8>(v7332), ((v7345 == 1) ? 0x1 : 0x0))
  t313 = concat(0x0, (extract<7:0>(v7202) + (((((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0) & ((v7242 == 1) ? 0x1 : 0x0)) | (((~(v7220) & ~(v7224)) == 1) ? 0x1 : 0x0))))
  t314 = concat(0x0, ((((~(v7122) & ~(v7126)) == 1) ? 0x1 : 0x0) & ((v7345 == 1) ? 0x1 : 0x0)))
  t315 = concat(0x0, (((((~(v7122) & ~(v7126)) == 1) ? 0x1 : 0x0) & ((v7345 == 1) ? 0x1 : 0x0)) | (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0)))
  t316 = concat(0x0, ((((((~(v7122) & ~(v7126)) == 1) ? 0x1 : 0x0) & ((v7345 == 1) ? 0x1 : 0x0)) | (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7202)))
  t317 = concat(0x0, ((extract<7:0>(v7202) + (((((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0) & ((v7242 == 1) ? 0x1 : 0x0)) | (((~(v7220) & ~(v7224)) == 1) ? 0x1 : 0x0))) - ((((((~(v7122) & ~(v7126)) == 1) ? 0x1 : 0x0) & ((v7345 == 1) ? 0x1 : 0x0)) | (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7202))))
  t318 = (v7186 & v7395)
  t319 = zext<?>(v7405)
  t320 = (v7406 << 0x3c)
  t321 = (v7397 | v7408)
  t322 = (v7424 | v7422)
  t323 = (v7433 - v7415)
  t324 = (v7435 * v7426)
  t325 = (v7447 - v7415)
  t326 = (v7443 + v7415)
  t327 = (v7449 - v7443)
  t328 = (v7478 + v7457)
  t329 = concat(0x0, ((v4594 == 0) ? 0x1 : 0x0))
  t330 = zext<?>(v7569)
  t331 = (v7587 * v5857)
  t332 = (v7621 - v7599)
  t333 = (v7647 * v4605)
  t334 = (v7617 - v7655)
  t335 = (v7678 + v7670)
  t336 = (v7631 | v7422)
  t337 = (v7701 | v7471)
  t338 = (v7715 - v7717)
  t339 = (v7719 * v7708)
  t340 = (v7727 + v7717)
  t341 = (v7750 * v7752)
  t342 = (v7754 * v6986)
  t343 = (v7758 + v7752)
  t344 = (v7790 | v7471)
  t345 = (v7797 * v7808)
  t346 = (v7852 - v7599)
  t347 = (v7854 + v7843)
  t348 = (v7581 * v7870)
  t349 = (v7872 - v7599)
  t350 = (v7876 - v7633)
  t351 = (v7884 * v7422)
  t352 = (v7862 - v7633)
  t353 = (v7896 - v7892)
  t354 = (v7912 + v7904)
  t355 = (v7924 - v7599)
  t356 = (v7599 + v7633)
  t357 = (v7928 - v7633)
  t358 = (v7936 + v7892)
  t359 = (v7938 - v7892)
  t360 = (v7946 + v7964)
  t361 = (v7954 - v7964)
  t362 = (v7986 + v7984)
  t363 = (v8030 + v3065)
  t364 = (v8032 - v8023)
  t365 = (v8048 + v8040)
  t366 = (v8050 * v4605)
  t367 = (v8062 - v4245)
  t368 = (v8072 + v5143)
  t369 = (v8074 + v8064)
  t370 = (v8082 * v7692)
  t371 = (v8064 - v8090)
  t372 = (v8102 + v8094)
  t373 = (v8104 + v5614)
  t374 = (v7670 - v7688)
  t375 = (v8120 + v8128)
  t376 = (v8130 * v7692)
  t377 = (v8120 - v8132)
  t378 = (v8144 + v8136)
  t379 = (v8136 - v8154)
  t380 = (v8158 + v8128)
  t381 = (v8058 + v8023)
  t382 = (v8197 - v8189)
  t383 = (v8199 * v8182)
  t384 = (v8211 + v8189)
  t385 = (v8213 + v8207)
  t386 = (v8242 + v8240)
  t387 = (v8244 + v8090)
  t388 = (v8262 + v8260)
  t389 = (v8291 + v7655)
  t390 = (v8299 + v7688)
  t391 = (v8307 + v8132)
  t392 = (v8315 + v8154)
  t393 = (v8339 + v8331)
  t394 = (v8341 + v5775)
  t395 = extract<63:56>(v2048)
  t396 = extract<55:48>(v2048)
  t397 = extract<47:40>(v2048)
  t398 = extract<39:32>(v2048)
  t399 = extract<31:24>(v2048)
  t400 = extract<23:16>(v2048)
  t401 = extract<15:8>(v2048)
  t402 = extract<63:56>(v2050)
  t403 = extract<55:48>(v2050)
  t404 = extract<47:40>(v2050)
  t405 = extract<39:32>(v2050)
  t406 = extract<31:24>(v2050)
  t407 = extract<23:16>(v2050)
  t408 = extract<15:8>(v2050)
  t409 = extract<63:56>(v2054)
  t410 = extract<55:48>(v2054)
  t411 = extract<47:40>(v2054)
  t412 = extract<39:32>(v2054)
  t413 = extract<31:24>(v2054)
  t414 = extract<23:16>(v2054)
  t415 = extract<15:8>(v2054)
  t416 = extract<63:56>(v2058)
  t417 = extract<55:48>(v2058)
  t418 = extract<47:40>(v2058)
  t419 = extract<39:32>(v2058)
  t420 = extract<31:24>(v2058)
  t421 = extract<23:16>(v2058)
  t422 = extract<15:8>(v2058)
  t423 = extract<63:56>(v2056)
  t424 = extract<55:48>(v2056)
  t425 = extract<47:40>(v2056)
  t426 = extract<39:32>(v2056)
  t427 = extract<31:24>(v2056)
  t428 = extract<23:16>(v2056)
  t429 = extract<15:8>(v2056)
  t430 = extract<63:56>(v2051)
  t431 = extract<55:48>(v2051)
  t432 = extract<47:40>(v2051)
  t433 = extract<39:32>(v2051)
  t434 = extract<31:24>(v2051)
  t435 = extract<23:16>(v2051)
  t436 = extract<15:8>(v2051)
  t437 = extract<63:56>(v2053)
  t438 = extract<55:48>(v2053)
  t439 = extract<47:40>(v2053)
  t440 = extract<39:32>(v2053)
  t441 = extract<31:24>(v2053)
  t442 = extract<23:16>(v2053)
  t443 = extract<15:8>(v2053)
  t444 = extract<63:56>(v2055)
  t445 = extract<55:48>(v2055)
  t446 = extract<47:40>(v2055)
  t447 = extract<39:32>(v2055)
  t448 = extract<31:24>(v2055)
  t449 = extract<23:16>(v2055)
  t450 = extract<15:8>(v2055)
  t451 = extract<63:56>(v2057)
  t452 = extract<55:48>(v2057)
  t453 = extract<47:40>(v2057)
  t454 = extract<39:32>(v2057)
  t455 = extract<31:24>(v2057)
  t456 = extract<23:16>(v2057)
  t457 = extract<15:8>(v2057)
  t458 = extract<63:56>(v2403)
  t459 = extract<55:48>(v2403)
  t460 = extract<47:40>(v2403)
  t461 = extract<39:32>(v2403)
  t462 = extract<31:24>(v2403)
  t463 = extract<23:16>(v2403)
  t464 = extract<15:8>(v2403)
  t465 = extract<63:56>(v2059)
  t466 = extract<55:48>(v2059)
  t467 = extract<47:40>(v2059)
  t468 = extract<39:32>(v2059)
  t469 = extract<31:24>(v2059)
  t470 = extract<23:16>(v2059)
  t471 = extract<15:8>(v2059)
  t472 = extract<63:56>(v2049)
  t473 = extract<55:48>(v2049)
  t474 = extract<47:40>(v2049)
  t475 = extract<39:32>(v2049)
  t476 = extract<31:24>(v2049)
  t477 = extract<23:16>(v2049)
  t478 = extract<15:8>(v2049)
  t479 = extract<63:56>(v3078)
  t480 = extract<55:48>(v3078)
  t481 = extract<47:40>(v3078)
  t482 = extract<39:32>(v3078)
  t483 = extract<31:24>(v3078)
  t484 = extract<23:16>(v3078)
  t485 = extract<15:8>(v3078)
  t486 = extract<63:56>(v3091)
  t487 = extract<55:48>(v3091)
  t488 = extract<47:40>(v3091)
  t489 = extract<39:32>(v3091)
  t490 = extract<31:24>(v3091)
  t491 = extract<23:16>(v3091)
  t492 = extract<15:8>(v3091)
  t493 = extract<63:56>(v3104)
  t494 = extract<55:48>(v3104)
  t495 = extract<47:40>(v3104)
  t496 = extract<39:32>(v3104)
  t497 = extract<31:24>(v3104)
  t498 = extract<23:16>(v3104)
  t499 = extract<15:8>(v3104)
  t500 = extract<63:56>(v3117)
  t501 = extract<55:48>(v3117)
  t502 = extract<47:40>(v3117)
  t503 = extract<39:32>(v3117)
  t504 = extract<31:24>(v3117)
  t505 = extract<23:16>(v3117)
  t506 = extract<15:8>(v3117)
  t507 = extract<63:56>(v3132)
  t508 = extract<55:48>(v3132)
  t509 = extract<47:40>(v3132)
  t510 = extract<39:32>(v3132)
  t511 = extract<31:24>(v3132)
  t512 = extract<23:16>(v3132)
  t513 = extract<15:8>(v3132)
  t514 = extract<63:56>(v3158)
  t515 = extract<55:48>(v3158)
  t516 = extract<47:40>(v3158)
  t517 = extract<39:32>(v3158)
  t518 = extract<31:24>(v3158)
  t519 = extract<23:16>(v3158)
  t520 = extract<15:8>(v3158)
  t521 = extract<63:56>(v3171)
  t522 = extract<55:48>(v3171)
  t523 = extract<47:40>(v3171)
  t524 = extract<39:32>(v3171)
  t525 = extract<31:24>(v3171)
  t526 = extract<23:16>(v3171)
  t527 = extract<15:8>(v3171)
  t528 = extract<63:56>(v3184)
  t529 = extract<55:48>(v3184)
  t530 = extract<47:40>(v3184)
  t531 = extract<39:32>(v3184)
  t532 = extract<31:24>(v3184)
  t533 = extract<23:16>(v3184)
  t534 = extract<15:8>(v3184)
  t535 = extract<63:56>(v3197)
  t536 = extract<55:48>(v3197)
  t537 = extract<47:40>(v3197)
  t538 = extract<39:32>(v3197)
  t539 = extract<31:24>(v3197)
  t540 = extract<23:16>(v3197)
  t541 = extract<15:8>(v3197)
  t542 = (v4212 - v4219)
  t543 = (extract<31:0>(v4231) & extract<31:0>(v4159))
  t544 = extract<63:56>(v4245)
  t545 = extract<55:48>(v4245)
  t546 = extract<47:40>(v4245)
  t547 = extract<39:32>(v4245)
  t548 = extract<31:24>(v4245)
  t549 = extract<23:16>(v4245)
  t550 = extract<15:8>(v4245)
  t551 = extract<63:56>(v4574)
  t552 = extract<55:48>(v4574)
  t553 = extract<47:40>(v4574)
  t554 = extract<39:32>(v4574)
  t555 = extract<31:24>(v4574)
  t556 = extract<23:16>(v4574)
  t557 = extract<15:8>(v4574)
  t558 = ((v4594 == 0) ? 0x1 : 0x0)
  t559 = (extract<31:0>(v4598) & 0x1)
  t560 = extract<63:56>(v4605)
  t561 = extract<55:48>(v4605)
  t562 = extract<47:40>(v4605)
  t563 = extract<39:32>(v4605)
  t564 = extract<31:24>(v4604)
  t565 = extract<23:16>(v4604)
  t566 = extract<15:8>(v4604)
  t567 = extract<63:56>(v4676)
  t568 = extract<55:48>(v4676)
  t569 = extract<47:40>(v4676)
  t570 = extract<39:32>(v4676)
  t571 = extract<31:24>(v4676)
  t572 = extract<23:16>(v4676)
  t573 = extract<15:8>(v4676)
  t574 = extract<63:56>(v4983)
  t575 = extract<55:48>(v4983)
  t576 = extract<47:40>(v4983)
  t577 = extract<39:32>(v4983)
  t578 = extract<31:24>(v4983)
  t579 = extract<23:16>(v4983)
  t580 = extract<15:8>(v4983)
  t581 = (extract<31:0>(v5071) & 0x1)
  t582 = extract<63:56>(v5114)
  t583 = extract<55:48>(v5114)
  t584 = extract<47:40>(v5114)
  t585 = extract<39:32>(v5114)
  t586 = extract<31:24>(v5113)
  t587 = extract<23:16>(v5113)
  t588 = extract<15:8>(v5113)
  t589 = extract<63:56>(v5143)
  t590 = extract<55:48>(v5143)
  t591 = extract<47:40>(v5143)
  t592 = extract<39:32>(v5143)
  t593 = extract<31:24>(v5143)
  t594 = extract<23:16>(v5143)
  t595 = extract<15:8>(v5143)
  t596 = extract<63:56>(v5193)
  t597 = extract<55:48>(v5193)
  t598 = extract<47:40>(v5193)
  t599 = extract<39:32>(v5193)
  t600 = extract<31:24>(v5193)
  t601 = extract<23:16>(v5193)
  t602 = extract<15:8>(v5193)
  t603 = extract<63:56>(v5680)
  t604 = extract<55:48>(v5680)
  t605 = extract<47:40>(v5680)
  t606 = extract<39:32>(v5680)
  t607 = extract<31:24>(v5680)
  t608 = extract<23:16>(v5680)
  t609 = extract<15:8>(v5680)
  t610 = extract<63:56>(v5775)
  t611 = extract<55:48>(v5775)
  t612 = extract<47:40>(v5775)
  t613 = extract<39:32>(v5775)
  t614 = extract<31:24>(v5775)
  t615 = extract<23:16>(v5775)
  t616 = extract<15:8>(v5775)
  t617 = extract<63:56>(v5857)
  t618 = extract<55:48>(v5857)
  t619 = extract<47:40>(v5857)
  t620 = extract<39:32>(v5857)
  t621 = extract<31:0>(v5889)
  t622 = (v5891 & 0x7fffff)
  t623 = (v5904 & 0x2afefc)
  t624 = (v5907 + v5907)
  t625 = (0x2afefc + extract<31:0>(v5889))
  t626 = (v5924 & 0x7fffff)
  t627 = -(v5915)
  t628 = extract<31:0>((v5889 + v5942))
  t629 = (v5950 + 0x2afefc)
  t630 = (v5953 & 0x7fffff)
  t631 = extract<31:0>(v5972)
  t632 = (v5979 & 0x7fffff)
  t633 = (extract<31:0>(v5992) & 0x66691e)
  t634 = (v5962 - v5933)
  t635 = (v5933 - v5894)
  t636 = ((extract<31:0>(v5972) + 0x33348f) + zext<?>(v6026))
  t637 = (v6032 - v5999)
  t638 = (v6043 - extract<31:0>(v6022))
  t639 = (v6052 & 0x7fffff)
  t640 = (v6032 & 0x7fffff)
  t641 = (extract<31:0>(v6104) & 0x3f790)
  t642 = (v5999 | extract<31:0>(v6022))
  t643 = -(v6119)
  t644 = (v6127 & 0x7fffff)
  t645 = (extract<31:0>(v6150) & extract<31:0>(v6022))
  t646 = (v6077 - v6085)
  t647 = (extract<31:0>(v6175) | v6152)
  t648 = (v6177 | v6111)
  t649 = (v6085 - v5982)
  t650 = (extract<31:0>(v6095) + zext<?>(v6195))
  t651 = (v6201 - v6185)
  t652 = (v6227 + 0x1fbc8)
  t653 = extract<63:56>(v6397)
  t654 = extract<55:48>(v6397)
  t655 = extract<47:40>(v6397)
  t656 = extract<39:32>(v6397)
  t657 = extract<31:24>(v6397)
  t658 = extract<23:16>(v6397)
  t659 = extract<15:8>(v6397)
  t660 = (v6418 & 0x11db07e5)
  t661 = (v6421 + v6421)
  t662 = extract<31:0>((v5889 + v6416))
  t663 = (v6438 & 0x3fffffff)
  t664 = -(v6429)
  t665 = extract<31:0>((v5889 + v6452))
  t666 = (v6460 + 0x11db07e5)
  t667 = (v6463 & 0x3fffffff)
  t668 = (extract<31:0>(v6491) & 0x2da499a2)
  t669 = (v6443 - 0x11db07e5)
  t670 = (v6472 - v6443)
  t671 = (extract<31:0>(v6482) + extract<31:0>(v6521))
  t672 = extract<31:0>((v6541 + v6549))
  t673 = (v6551 - v6498)
  t674 = (v6556 - extract<31:0>(v6538))
  t675 = (v6551 & 0x3fffffff)
  t676 = (v6565 & 0x3fffffff)
  t677 = (v6590 - 0x16d24cd1)
  t678 = (v6540 & 0x3fffffff)
  t679 = (v6598 - v6590)
  t680 = (v6498 | extract<31:0>(v6538))
  t681 = -(v6672)
  t682 = (v6680 & 0x3fffffff)
  t683 = ((((((v6515 == 1) ? 0x1 : 0x0) & ((v6644 == 1) ? 0x1 : 0x0)) | ((v6631 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6608)) + ~(((((((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6664) & ~(v6668)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6615) & 0xe))))
  t684 = zext<?>(v6737)
  t685 = extract<63:56>(v6757)
  t686 = extract<55:48>(v6757)
  t687 = extract<47:40>(v6757)
  t688 = extract<39:32>(v6757)
  t689 = extract<31:24>(v6757)
  t690 = extract<23:16>(v6757)
  t691 = extract<15:8>(v6757)
  t692 = extract<63:56>(v6784)
  t693 = extract<55:48>(v6784)
  t694 = extract<47:40>(v6784)
  t695 = extract<39:32>(v6784)
  t696 = extract<31:24>(v6784)
  t697 = extract<23:16>(v6784)
  t698 = extract<15:8>(v6784)
  t699 = extract<31:0>(v6931)
  t700 = (v5113 & 0x20)
  t701 = extract<63:56>(v6986)
  t702 = extract<55:48>(v6986)
  t703 = extract<47:40>(v6986)
  t704 = extract<39:32>(v6986)
  t705 = extract<31:24>(v6969)
  t706 = extract<23:16>(v6969)
  t707 = extract<15:8>(v6969)
  t708 = extract<31:0>(v6944)
  t709 = (v7024 & 0x3fffffff)
  t710 = (v6941 & 0x3fffffff)
  t711 = extract<31:0>(v7065)
  t712 = (v7072 & 0x3fffffff)
  t713 = (v7029 - v7037)
  t714 = -(v7037)
  t715 = (v7085 + extract<31:0>(v7111))
  t716 = (v7130 & 0x3fffffff)
  t717 = (v7130 - v7088)
  t718 = (v7149 - extract<31:0>(v7128))
  t719 = (v7158 & 0x3fffffff)
  t720 = (v7075 - v7141)
  t721 = extract<31:0>(v7111)
  t722 = (v7228 & 0x3fffffff)
  t723 = (v7171 - v7141)
  t724 = extract<63:56>(v7270)
  t725 = extract<55:48>(v7270)
  t726 = extract<47:40>(v7270)
  t727 = extract<39:32>(v7270)
  t728 = extract<31:24>(v7270)
  t729 = extract<23:16>(v7270)
  t730 = extract<15:8>(v7270)
  t731 = extract<63:56>(v7283)
  t732 = extract<55:48>(v7283)
  t733 = extract<47:40>(v7283)
  t734 = extract<39:32>(v7283)
  t735 = extract<31:24>(v7283)
  t736 = extract<23:16>(v7283)
  t737 = extract<15:8>(v7283)
  t738 = extract<63:56>(v6919)
  t739 = extract<55:48>(v6919)
  t740 = extract<47:40>(v6919)
  t741 = extract<39:32>(v6919)
  t742 = extract<31:24>(v6919)
  t743 = extract<23:16>(v6919)
  t744 = extract<15:8>(v6919)
  t745 = extract<63:56>(v7016)
  t746 = extract<55:48>(v7016)
  t747 = extract<47:40>(v7016)
  t748 = extract<39:32>(v7016)
  t749 = extract<31:24>(v7016)
  t750 = extract<23:16>(v7016)
  t751 = extract<15:8>(v7016)
  t752 = (v7088 + extract<31:0>(v7128))
  t753 = -(v7322)
  t754 = (v7331 & 0x3fffffff)
  t755 = ((extract<7:0>(v7202) + (((((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0) & ((v7242 == 1) ? 0x1 : 0x0)) | (((~(v7220) & ~(v7224)) == 1) ? 0x1 : 0x0))) - ((((((~(v7122) & ~(v7126)) == 1) ? 0x1 : 0x0) & ((v7345 == 1) ? 0x1 : 0x0)) | (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7202)))
  t756 = zext<?>(v7404)
  t757 = extract<63:56>(v7482)
  t758 = extract<55:48>(v7482)
  t759 = extract<47:40>(v7482)
  t760 = extract<39:32>(v7482)
  t761 = extract<31:24>(v7482)
  t762 = extract<23:16>(v7482)
  t763 = extract<15:8>(v7482)
  t764 = zext<?>(v7568)
  t765 = extract<63:56>(v7655)
  t766 = extract<55:48>(v7655)
  t767 = extract<47:40>(v7655)
  t768 = extract<39:32>(v7655)
  t769 = extract<31:24>(v7655)
  t770 = extract<23:16>(v7655)
  t771 = extract<15:8>(v7655)
  t772 = extract<63:56>(v7731)
  t773 = extract<55:48>(v7731)
  t774 = extract<47:40>(v7731)
  t775 = extract<39:32>(v7731)
  t776 = extract<31:24>(v7731)
  t777 = extract<23:16>(v7731)
  t778 = extract<15:8>(v7731)
  t779 = extract<63:56>(v7762)
  t780 = extract<55:48>(v7762)
  t781 = extract<47:40>(v7762)
  t782 = extract<39:32>(v7762)
  t783 = extract<31:24>(v7762)
  t784 = extract<23:16>(v7762)
  t785 = extract<15:8>(v7762)
  t786 = extract<63:56>(v7820)
  t787 = extract<55:48>(v7820)
  t788 = extract<47:40>(v7820)
  t789 = extract<39:32>(v7820)
  t790 = extract<31:24>(v7820)
  t791 = extract<23:16>(v7820)
  t792 = extract<15:8>(v7820)
  t793 = extract<63:56>(v8002)
  t794 = extract<55:48>(v8002)
  t795 = extract<47:40>(v8002)
  t796 = extract<39:32>(v8002)
  t797 = extract<31:24>(v8002)
  t798 = extract<23:16>(v8002)
  t799 = extract<15:8>(v8002)
  t800 = extract<63:56>(v8221)
  t801 = extract<55:48>(v8221)
  t802 = extract<47:40>(v8221)
  t803 = extract<39:32>(v8221)
  t804 = extract<31:24>(v8221)
  t805 = extract<23:16>(v8221)
  t806 = extract<15:8>(v8221)
  t807 = extract<63:56>(v8272)
  t808 = extract<55:48>(v8272)
  t809 = extract<47:40>(v8272)
  t810 = extract<39:32>(v8272)
  t811 = extract<31:24>(v8272)
  t812 = extract<23:16>(v8272)
  t813 = extract<15:8>(v8272)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141708622: mov rax, qword ptr [r12]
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

    // 0x141d7d0c5: imul r8, r10
    r8 = v2862;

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

    // 0x141d7d223: imul r9, r8
    r9 = v2965;

    // 0x141d7d24d: imul rbx, r10
    rbx = v3295;

    // 0x141d7d2a2: mov rsi, rdx
    rsi = v3397;

    // 0x141d7d2a8: mov r11, rsi
    r11 = v3401;

    // 0x141d7d2bb: imul rbx, r8
    rbx = v3421;

    // 0x141d7d2f7: imul rsi, r8
    rsi = v3483;

    // 0x141d7d2fb: add r11, rax
    r11 = t1;

    // 0x141d7d2fe: sub r11, r14
    r11 = t2;

    // 0x141d7d301: sub r11, rsi
    r11 = t3;

    // 0x141d7d30a: imul r11, r10
    r11 = v3511;

    // 0x141d7d30e: add r9, r11
    r9 = t4;

    // 0x141d7d343: imul r8, qword ptr [rbp - 0x10]
    r8 = v3581;

    // 0x141d7d348: mov rax, rdx
    rax = v3397;

    // 0x141d7d382: imul r8, rdi
    r8 = v3630;

    // 0x141d7d3ce: mov rsi, r14
    rsi = v3130;

    // 0x141d7d3db: imul r8, rdi
    r8 = v3735;

    // 0x141d7d3e2: add rsi, r9
    rsi = v3779;

    // 0x141d7d40c: imul r9, r10
    r9 = v3805;

    // 0x141d7d424: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3197;

    // 0x141d7d42b: mov rsi, r14
    rsi = v3875;

    // 0x141d7d42e: xor rsi, r8
    rsi = t5;

    // 0x141d7d431: imul rsi, r8
    rsi = t6;

    // 0x141d7d435: mov rcx, rsi
    rcx = v3886;

    // 0x141d7d438: shr rcx, 0x3c
    rcx = t7;

    // 0x141d7d43c: mov r9, rsi
    r9 = v3886;

    // 0x141d7d43f: shr r9, 0x20
    r9 = t8;

    // 0x141d7d443: shr r9, cl
    r9 = t9;

    // 0x141d7d446: xor r9, rsi
    r9 = t10;

    // 0x141d7d453: mov rbx, r14
    rbx = v3875;

    // 0x141d7d456: xor rbx, r11
    rbx = t11;

    // 0x141d7d459: imul rbx, r11
    rbx = t12;

    // 0x141d7d45d: mov rcx, rbx
    rcx = v3933;

    // 0x141d7d460: shr rcx, 0x3c
    rcx = t13;

    // 0x141d7d464: mov rsi, rbx
    rsi = v3933;

    // 0x141d7d467: shr rsi, 0x20
    rsi = t14;

    // 0x141d7d46b: shr rsi, cl
    rsi = t15;

    // 0x141d7d46e: imul r9, r8
    r9 = t16;

    // 0x141d7d472: xor rsi, rbx
    rsi = t17;

    // 0x141d7d475: imul rsi, r11
    rsi = t18;

    // 0x141d7d479: xor r9, rsi
    r9 = t19;

    // 0x141d7d486: mov rbx, r14
    rbx = v3875;

    // 0x141d7d489: mov r13, r14
    r13 = v3875;

    // 0x141d7d48c: xor rbx, r11
    rbx = t20;

    // 0x141d7d48f: imul rbx, r11
    rbx = t21;

    // 0x141d7d493: mov rcx, rbx
    rcx = v3997;

    // 0x141d7d496: shr rcx, 0x3c
    rcx = t22;

    // 0x141d7d49a: mov r14, rbx
    r14 = v3997;

    // 0x141d7d49d: shr r14, 0x20
    r14 = t23;

    // 0x141d7d4a1: shr r14, cl
    r14 = t24;

    // 0x141d7d4ae: add r8, r9
    r8 = t25;

    // 0x141d7d4b1: xor r14, rbx
    r14 = t26;

    // 0x141d7d4b4: imul r14, r11
    r14 = t27;

    // 0x141d7d4b8: xor r14, rsi
    r14 = t28;

    // 0x141d7d4c5: xor r9, r14
    r9 = t29;

    // 0x141d7d4d2: mov rbx, r13
    rbx = v3988;

    // 0x141d7d4d5: xor rbx, r11
    rbx = t30;

    // 0x141d7d4d8: imul rbx, r11
    rbx = t31;

    // 0x141d7d4dc: mov rcx, rbx
    rcx = v4074;

    // 0x141d7d4df: shr rcx, 0x3c
    rcx = t32;

    // 0x141d7d4e3: mov r14, rbx
    r14 = v4074;

    // 0x141d7d4e6: shr r14, 0x20
    r14 = t33;

    // 0x141d7d4ea: shr r14, cl
    r14 = t34;

    // 0x141d7d4ed: xor r14, rbx
    r14 = t35;

    // 0x141d7d4f0: imul r14, r11
    r14 = t36;

    // 0x141d7d4f4: xor r14, rsi
    r14 = t37;

    // 0x141d7d501: xor rcx, r14
    rcx = t38;

    // 0x141d7d504: imul rax, r10
    rax = v3699;

    // 0x141d7d511: or rcx, r9
    rcx = t39;

    // 0x141d7d514: sete bl
    rbx = t40;

    // 0x141d7d521: mov r11, r13
    r11 = v3988;

    // 0x141d7d524: xor r11, r9
    r11 = t41;

    // 0x141d7d527: imul r11, r9
    r11 = t42;

    // 0x141d7d52b: mov rcx, r11
    rcx = v4172;

    // 0x141d7d52e: shr rcx, 0x3c
    rcx = t43;

    // 0x141d7d532: mov r14, r11
    r14 = v4172;

    // 0x141d7d535: shr r14, 0x20
    r14 = t44;

    // 0x141d7d539: shr r14, cl
    r14 = t45;

    // 0x141d7d53c: xor r14, r11
    r14 = t46;

    // 0x141d7d53f: imul r14, r9
    r14 = t47;

    // 0x141d7d543: xor r14, rsi
    r14 = t48;

    // 0x141d7d558: sete cl
    rcx = t49;

    // 0x141d7d55b: and ecx, ebx
    rcx = t50;

    // 0x141d7d55d: imul rcx, r8
    rcx = t51;

    // 0x141d7d561: mov rdi, rcx
    rdi = v4241;

    // 0x141d7d56e: mov rax, qword ptr [rbp - 0x28]
    rax = v3117;

    // 0x141d7d572: mov rsi, rax
    rsi = v4249;

    // 0x141d7d575: xor rsi, r9
    rsi = t52;

    // 0x141d7d578: imul rsi, r9
    rsi = t53;

    // 0x141d7d57c: mov rcx, rsi
    rcx = v4260;

    // 0x141d7d57f: shr rcx, 0x3c
    rcx = t54;

    // 0x141d7d583: mov r8, rsi
    r8 = v4260;

    // 0x141d7d586: shr r8, 0x20
    r8 = t55;

    // 0x141d7d58a: shr r8, cl
    r8 = t56;

    // 0x141d7d58d: xor r8, rsi
    r8 = t57;

    // 0x141d7d59a: mov rbx, rax
    rbx = v4249;

    // 0x141d7d59d: mov r14, rax
    r14 = v4249;

    // 0x141d7d5a0: xor rbx, r11
    rbx = t58;

    // 0x141d7d5a3: imul rbx, r11
    rbx = t59;

    // 0x141d7d5a7: mov rcx, rbx
    rcx = v4309;

    // 0x141d7d5aa: shr rcx, 0x3c
    rcx = t60;

    // 0x141d7d5ae: mov rsi, rbx
    rsi = v4309;

    // 0x141d7d5b1: shr rsi, 0x20
    rsi = t61;

    // 0x141d7d5b5: shr rsi, cl
    rsi = t62;

    // 0x141d7d5b8: imul r8, r9
    r8 = t63;

    // 0x141d7d5bc: xor rsi, rbx
    rsi = t64;

    // 0x141d7d5bf: imul rsi, r11
    rsi = t65;

    // 0x141d7d5c3: xor r8, rsi
    r8 = t66;

    // 0x141d7d5d0: mov r11, rax
    r11 = v4249;

    // 0x141d7d5d3: xor r11, r9
    r11 = t67;

    // 0x141d7d5d6: imul r11, r9
    r11 = t68;

    // 0x141d7d5da: mov rcx, r11
    rcx = v4371;

    // 0x141d7d5dd: shr rcx, 0x3c
    rcx = t69;

    // 0x141d7d5e1: mov rbx, r11
    rbx = v4371;

    // 0x141d7d5e4: shr rbx, 0x20
    rbx = t70;

    // 0x141d7d5e8: shr rbx, cl
    rbx = t71;

    // 0x141d7d5f5: xor rcx, r8
    rcx = t72;

    // 0x141d7d5f8: xor rbx, r11
    rbx = t73;

    // 0x141d7d5fb: imul rbx, r9
    rbx = t74;

    // 0x141d7d5ff: xor rbx, rsi
    rbx = t75;

    // 0x141d7d60c: xor r8, rbx
    r8 = t76;

    // 0x141d7d60f: or r8, rcx
    r8 = t77;

    // 0x141d7d61c: mov r11, rax
    r11 = v4249;

    // 0x141d7d61f: xor r11, r9
    r11 = t78;

    // 0x141d7d622: imul r11, r9
    r11 = t79;

    // 0x141d7d626: mov rcx, r11
    rcx = v4454;

    // 0x141d7d629: shr rcx, 0x3c
    rcx = t80;

    // 0x141d7d62d: mov rbx, r11
    rbx = v4454;

    // 0x141d7d630: shr rbx, 0x20
    rbx = t81;

    // 0x141d7d634: shr rbx, cl
    rbx = t82;

    // 0x141d7d637: xor rbx, r11
    rbx = t83;

    // 0x141d7d63a: imul rbx, r9
    rbx = t84;

    // 0x141d7d63e: xor rbx, rsi
    rbx = t85;

    // 0x141d7d64b: xor rcx, rbx
    rcx = t86;

    // 0x141d7d659: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3039;

    // 0x141d7d677: sub r9, rdi
    r9 = t87;

    // 0x141d7d67a: add r9, 0x3f852
    r9 = t88;

    // 0x141d7d681: imul r9, rax
    r9 = v4566;

    // 0x141d7d689: or rcx, r8
    rcx = t89;

    // 0x141d7d691: sete al
    rax = t90;

    // 0x141d7d698: and eax, edx
    rax = t91;

    // 0x141d7d69a: mov r13, rax
    r13 = v4605;

    // 0x141d7d6ab: mov r8, r14
    r8 = v4300;

    // 0x141d7d6ae: xor r8, rax
    r8 = t92;

    // 0x141d7d6b1: imul r8, rax
    r8 = t93;

    // 0x141d7d6b5: mov rcx, r8
    rcx = v4636;

    // 0x141d7d6b8: shr rcx, 0x3c
    rcx = t94;

    // 0x141d7d6bc: mov rdx, r8
    rdx = v4636;

    // 0x141d7d6bf: shr rdx, 0x20
    rdx = t95;

    // 0x141d7d6c3: shr rdx, cl
    rdx = t96;

    // 0x141d7d6c6: xor rdx, r8
    rdx = t97;

    // 0x141d7d6c9: imul rdx, rax
    rdx = t98;

    // 0x141d7d6cd: xor rdx, rsi
    rdx = t99;

    // 0x141d7d6d7: add r9, rdi
    r9 = t100;

    // 0x141d7d6da: mov rax, rdx
    rax = v4676;

    // 0x141d7d6dd: sub rax, r9
    rax = t101;

    // 0x141d7d6ea: add rdi, rax
    rdi = t102;

    // 0x141d7d6f7: mov rdx, r14
    rdx = v4300;

    // 0x141d7d6fa: mov rax, r14
    rax = v4300;

    // 0x141d7d6fd: xor rax, r11
    rax = t103;

    // 0x141d7d700: imul rax, r11
    rax = t104;

    // 0x141d7d704: mov rcx, rax
    rcx = v4735;

    // 0x141d7d707: shr rcx, 0x3c
    rcx = t105;

    // 0x141d7d70b: mov rsi, rax
    rsi = v4735;

    // 0x141d7d70e: shr rsi, 0x20
    rsi = t106;

    // 0x141d7d712: shr rsi, cl
    rsi = t107;

    // 0x141d7d715: xor rsi, rax
    rsi = t108;

    // 0x141d7d722: xor r14, rbx
    r14 = t109;

    // 0x141d7d725: imul r14, rbx
    r14 = t110;

    // 0x141d7d729: mov rcx, r14
    rcx = v4780;

    // 0x141d7d72c: shr rcx, 0x3c
    rcx = t111;

    // 0x141d7d730: mov rax, r14
    rax = v4780;

    // 0x141d7d733: shr rax, 0x20
    rax = t112;

    // 0x141d7d737: shr rax, cl
    rax = t113;

    // 0x141d7d73a: imul rsi, r11
    rsi = t114;

    // 0x141d7d73e: xor rax, r14
    rax = t115;

    // 0x141d7d741: imul rax, rbx
    rax = t116;

    // 0x141d7d745: xor rsi, rax
    rsi = t117;

    // 0x141d7d752: mov rbx, rdx
    rbx = v4724;

    // 0x141d7d755: xor rbx, r11
    rbx = t118;

    // 0x141d7d758: imul rbx, r11
    rbx = t119;

    // 0x141d7d75c: mov rcx, rbx
    rcx = v4842;

    // 0x141d7d75f: shr rcx, 0x3c
    rcx = t120;

    // 0x141d7d763: mov r14, rbx
    r14 = v4842;

    // 0x141d7d766: shr r14, 0x20
    r14 = t121;

    // 0x141d7d76a: shr r14, cl
    r14 = t122;

    // 0x141d7d777: xor rcx, rsi
    rcx = t123;

    // 0x141d7d77a: xor r14, rbx
    r14 = t124;

    // 0x141d7d77d: imul r14, r11
    r14 = t125;

    // 0x141d7d781: xor r14, rax
    r14 = t126;

    // 0x141d7d78e: xor rsi, r14
    rsi = t127;

    // 0x141d7d791: or rsi, rcx
    rsi = t128;

    // 0x141d7d79e: mov rbx, rdx
    rbx = v4724;

    // 0x141d7d7a1: mov r15, rdx
    r15 = v4724;

    // 0x141d7d7a4: xor rbx, r11
    rbx = t129;

    // 0x141d7d7a7: imul rbx, r11
    rbx = t130;

    // 0x141d7d7ab: mov rcx, rbx
    rcx = v4927;

    // 0x141d7d7ae: shr rcx, 0x3c
    rcx = t131;

    // 0x141d7d7b2: mov r14, rbx
    r14 = v4927;

    // 0x141d7d7b5: shr r14, 0x20
    r14 = t132;

    // 0x141d7d7b9: shr r14, cl
    r14 = t133;

    // 0x141d7d7bc: xor r14, rbx
    r14 = t134;

    // 0x141d7d7bf: imul r14, r11
    r14 = t135;

    // 0x141d7d7c3: xor r14, rax
    r14 = t136;

    // 0x141d7d7d0: xor rcx, r14
    rcx = t137;

    // 0x141d7d7d3: imul rdi, r13
    rdi = t138;

    // 0x141d7d7db: mov r8, qword ptr [rbp - 0x18]
    r8 = v3262;

    // 0x141d7d7e2: mov r10, r12
    r10 = v2794;

    // 0x141d7d7ec: add r9, rdi
    r9 = t139;

    // 0x141d7d7f9: sub r13, r9
    r13 = t140;

    // 0x141d7d806: imul r13, rdx
    r13 = v5032;

    // 0x141d7d80c: or rcx, rsi
    rcx = t141;

    // 0x141d7d80f: sete dl
    rdx = t142;

    // 0x141d7d81c: mov r11, r15
    r11 = v4918;

    // 0x141d7d81f: xor r11, rsi
    r11 = t143;

    // 0x141d7d822: imul r11, rsi
    r11 = t144;

    // 0x141d7d826: mov rcx, r11
    rcx = v5084;

    // 0x141d7d829: shr rcx, 0x3c
    rcx = t145;

    // 0x141d7d82d: mov rdi, r11
    rdi = v5084;

    // 0x141d7d830: shr rdi, 0x20
    rdi = t146;

    // 0x141d7d834: shr rdi, cl
    rdi = t147;

    // 0x141d7d837: and edx, r8d
    rdx = t148;

    // 0x141d7d841: xor rdi, r11
    rdi = t149;

    // 0x141d7d844: imul rdi, rsi
    rdi = t150;

    // 0x141d7d848: xor rdi, rax
    rdi = t151;

    // 0x141d7d852: mov rax, rdi
    rax = v5143;

    // 0x141d7d855: sub rax, r9
    rax = t152;

    // 0x141d7d858: sub rax, r13
    rax = t153;

    // 0x141d7d865: add rdi, rax
    rdi = t154;

    // 0x141d7d868: imul rdi, rdx
    rdi = t155;

    // 0x141d7d86c: lea rax, [rdi + r13]
    rax = t156;

    // 0x141d7d874: add rax, r9
    rax = t157;

    // 0x141d7d881: sub r15, rax
    r15 = t158;

    // 0x141d7d88e: mov r8, qword ptr [rbp - 0x98]
    r8 = v3549;

    // 0x141d7d895: mov rbx, r8
    rbx = v5226;

    // 0x141d7d898: xor rbx, r11
    rbx = v5224;

    // 0x141d7d89f: mov rcx, rbx
    rcx = v5237;

    // 0x141d7d8a6: mov rdx, rbx
    rdx = v5237;

    // 0x141d7d8bd: mov r14, r8
    r14 = v5226;

    // 0x141d7d8c0: xor r14, rbx
    r14 = v5273;

    // 0x141d7d8c7: mov rcx, r14
    rcx = v5284;

    // 0x141d7d8ce: mov r12, r14
    r12 = v5284;

    // 0x141d7d8e3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2827;

    // 0x141d7d8f3: imul r15, rax
    r15 = v5216;

    // 0x141d7d916: mov r14, r8
    r14 = v5226;

    // 0x141d7d919: xor r14, r11
    r14 = v5382;

    // 0x141d7d920: mov rcx, r14
    rcx = v5393;

    // 0x141d7d927: mov r12, r14
    r12 = v5393;

    // 0x141d7d95b: mov r14, r8
    r14 = v5226;

    // 0x141d7d95e: xor r14, r11
    r14 = v5466;

    // 0x141d7d965: mov rcx, r14
    rcx = v5477;

    // 0x141d7d96c: mov r12, r14
    r12 = v5477;

    // 0x141d7d99a: mov rsi, rax
    rsi = v5545;

    // 0x141d7d9ab: xor r8, r10
    r8 = v5565;

    // 0x141d7d9b2: mov rcx, r8
    rcx = v5574;

    // 0x141d7d9b9: mov rax, r8
    rax = v5574;

    // 0x141d7d9d4: mov rcx, rax
    rcx = v5614;

    // 0x141d7d9d7: sub rcx, r9
    rcx = t159;

    // 0x141d7d9da: sub rcx, r13
    rcx = t160;

    // 0x141d7d9dd: sub rcx, rdi
    rcx = t161;

    // 0x141d7d9e0: sub rcx, r15
    rcx = t162;

    // 0x141d7d9ed: add rax, rcx
    rax = t163;

    // 0x141d7d9f0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3065;

    // 0x141d7d9f7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4245;

    // 0x141d7d9fe: add rcx, rdx
    rcx = t164;

    // 0x141d7da05: mov r9, qword ptr [rbp - 0x38]
    r9 = v4574;

    // 0x141d7da09: add r9, rcx
    r9 = t165;

    // 0x141d7da0c: add r9, qword ptr [rbp - 0x48]
    r9 = t166;

    // 0x141d7da10: add r9, qword ptr [rbp - 0x40]
    r9 = t167;

    // 0x141d7da14: add r9, r15
    r9 = t168;

    // 0x141d7da1b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2794;

    // 0x141d7da27: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3451;

    // 0x141d7da3b: add r9, rcx
    r9 = t169;

    // 0x141d7da3e: add r9, rax
    r9 = v5767;

    // 0x141d7da45: mov r15, qword ptr [rbp - 0x58]
    r15 = v3078;

    // 0x141d7da49: mov rax, r15
    rax = v5794;

    // 0x141d7da4c: sub rax, rdx
    rax = v5796;

    // 0x141d7da61: or rcx, qword ptr [rbp - 0xc8]
    rcx = v3240;

    // 0x141d7da6c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4605;

    // 0x141d7da70: or rsi, rcx
    rsi = v5855;

    // 0x141d7da77: imul rax, rsi
    rax = t170;

    // 0x141d7da7b: add rax, rdx
    rax = v5875;

    // 0x141d7da83: mov r12, qword ptr [rbp - 0x28]
    r12 = v3117;

    // 0x141d7da87: mov esi, r12d
    rsi = t171;

    // 0x141d7da8a: and esi, ebx
    rsi = t172;

    // 0x141d7da92: mov ecx, r12d
    rcx = t173;

    // 0x141d7da95: and ecx, r11d
    rcx = t174;

    // 0x141d7da98: add ecx, ecx
    rcx = t175;

    // 0x141d7da9a: add r11d, r12d
    r11 = t176;

    // 0x141d7da9d: and r11d, ebx
    r11 = t177;

    // 0x141d7daa0: neg ecx
    rcx = t178;

    // 0x141d7daa2: lea r10d, [r12 + rcx]
    r10 = t179;

    // 0x141d7daa6: add r10d, 0x2afefc
    r10 = t180;

    // 0x141d7daad: and r10d, ebx
    r10 = t181;

    // 0x141d7dab0: mov rcx, r12
    rcx = v5889;

    // 0x141d7dab3: shr rcx, 0x17
    rcx = t182;

    // 0x141d7dab7: mov edx, ecx
    rdx = t183;

    // 0x141d7dab9: and edx, ebx
    rdx = t184;

    // 0x141d7dabb: mov r8, r12
    r8 = v5889;

    // 0x141d7dabe: shr r8, 0x16
    r8 = t185;

    // 0x141d7dac2: and r8d, 0x66691e
    r8 = t186;

    // 0x141d7dacf: seta r9b
    r9 = t187;

    // 0x141d7dad6: adc ecx, 0x33348f
    rcx = t188;

    // 0x141d7dadc: mov esi, ecx
    rsi = t188;

    // 0x141d7dade: sub esi, r8d
    rsi = t189;

    // 0x141d7dae1: sub esi, r9d
    rsi = t190;

    // 0x141d7dae4: mov r11d, esi
    r11 = t190;

    // 0x141d7dae7: shl rsi, 0x17
    rsi = t191;

    // 0x141d7daeb: or rsi, r10
    rsi = t192;

    // 0x141d7daee: and r11d, ebx
    r11 = t193;

    // 0x141d7daf1: and ecx, ebx
    rcx = t194;

    // 0x141d7daf3: mov r10, r12
    r10 = v5889;

    // 0x141d7daf6: shr r10, 0x2e
    r10 = t195;

    // 0x141d7dafa: mov rbx, r12
    rbx = v5889;

    // 0x141d7dafd: shr rbx, 0x2d
    rbx = t196;

    // 0x141d7db01: and ebx, 0x3f790
    rbx = t197;

    // 0x141d7db07: or r8d, r9d
    r8 = t198;

    // 0x141d7db0a: neg r8d
    r8 = t199;

    // 0x141d7db17: sete r14b
    r14 = t200;

    // 0x141d7db1b: and r14d, r9d
    r14 = t201;

    // 0x141d7db24: seta r8b
    r8 = t202;

    // 0x141d7db28: or r8d, r14d
    r8 = t203;

    // 0x141d7db2b: or r8d, ebx
    r8 = t204;

    // 0x141d7db30: adc r10d, 0
    r10 = t205;

    // 0x141d7db34: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3670;

    // 0x141d7db38: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3854;

    // 0x141d7db3f: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4130;

    // 0x141d7db4a: sub r10d, r8d
    r10 = t206;

    // 0x141d7db57: and rcx, rsi
    rcx = t207;

    // 0x141d7db5a: add r10d, 0x1fbc8
    r10 = t208;

    // 0x141d7db61: shl r10, 0x2e
    r10 = t209;

    // 0x141d7db65: or rcx, r10
    rcx = t210;

    // 0x141d7db72: imul rdx, r15
    rdx = t211;

    // 0x141d7db76: sub rcx, rax
    rcx = t212;

    // 0x141d7db79: mov r11, qword ptr [rbp - 0x90]
    r11 = v5040;

    // 0x141d7db80: imul rcx, r11
    rcx = v6274;

    // 0x141d7db84: sub rdx, rax
    rdx = t213;

    // 0x141d7db87: sub rdx, rcx
    rdx = t214;

    // 0x141d7db97: sub rsi, rax
    rsi = t215;

    // 0x141d7db9a: add rax, rcx
    rax = t216;

    // 0x141d7db9d: sub rsi, rcx
    rsi = t217;

    // 0x141d7dba0: mov r13, qword ptr [rbp - 0x88]
    r13 = v5114;

    // 0x141d7dba7: imul rdx, r13
    rdx = t218;

    // 0x141d7dbab: add rax, rdx
    rax = t219;

    // 0x141d7dbae: sub rsi, rdx
    rsi = t220;

    // 0x141d7dbbb: add rcx, rsi
    rcx = t221;

    // 0x141d7dbbe: mov r14, qword ptr [rbp - 0x78]
    r14 = v5339;

    // 0x141d7dbc2: imul rcx, r14
    rcx = v6361;

    // 0x141d7dbc6: add rcx, rax
    rcx = t222;

    // 0x141d7dbd3: sub rax, rcx
    rax = t223;

    // 0x141d7dbdb: add rax, rcx
    rax = v6375;

    // 0x141d7dbe7: mov ecx, r12d
    rcx = t224;

    // 0x141d7dbea: and ecx, eax
    rcx = t225;

    // 0x141d7dbec: add ecx, ecx
    rcx = t226;

    // 0x141d7dbee: lea ebx, [r12 + rax]
    rbx = t227;

    // 0x141d7dbf7: and ebx, edi
    rbx = t228;

    // 0x141d7dbf9: neg ecx
    rcx = t229;

    // 0x141d7dbfb: lea r8d, [r12 + rcx]
    r8 = t230;

    // 0x141d7dbff: add r8d, 0x11db07e5
    r8 = t231;

    // 0x141d7dc06: and r8d, edi
    r8 = t232;

    // 0x141d7dc09: mov rsi, r12
    rsi = v5889;

    // 0x141d7dc0c: shr rsi, 0x1e
    rsi = t233;

    // 0x141d7dc10: mov rcx, r12
    rcx = v5889;

    // 0x141d7dc13: shr rcx, 0x1d
    rcx = t234;

    // 0x141d7dc17: and ecx, 0x2da499a2
    rcx = t235;

    // 0x141d7dc21: setb dl
    rdx = t236;

    // 0x141d7dc29: seta al
    rax = t237;

    // 0x141d7dc2c: add esi, edx
    rsi = t238;

    // 0x141d7dc34: lea r15d, [rsi + r9]
    r15 = t239;

    // 0x141d7dc38: mov ebx, r15d
    rbx = t239;

    // 0x141d7dc3b: sub r15d, ecx
    r15 = t240;

    // 0x141d7dc3e: sub r15d, eax
    r15 = t241;

    // 0x141d7dc41: mov r10d, r15d
    r10 = t241;

    // 0x141d7dc44: shl r15, 0x1e
    r15 = t242;

    // 0x141d7dc48: or r15, r8
    r15 = t243;

    // 0x141d7dc4b: and ebx, edi
    rbx = t244;

    // 0x141d7dc4d: and r10d, edi
    r10 = t245;

    // 0x141d7dc50: mov r8, r12
    r8 = v5889;

    // 0x141d7dc53: shr r8, 0x3c
    r8 = t246;

    // 0x141d7dc57: shr r12, 0x3b
    r12 = t247;

    // 0x141d7dc5b: and r12b, 0xe
    r12 = t248;

    // 0x141d7dc62: setb r9b
    r9 = t249;

    // 0x141d7dc6c: sete sil
    rsi = t250;

    // 0x141d7dc70: and dl, sil
    rdx = t251;

    // 0x141d7dc73: or dl, r9b
    rdx = t252;

    // 0x141d7dc79: seta bl
    rbx = t253;

    // 0x141d7dc7c: or ecx, eax
    rcx = t254;

    // 0x141d7dc7e: neg ecx
    rcx = t255;

    // 0x141d7dc86: sete cl
    rcx = t256;

    // 0x141d7dc89: and al, cl
    rax = t257;

    // 0x141d7dc8b: or al, bl
    rax = t258;

    // 0x141d7dc8d: or al, r12b
    rax = t259;

    // 0x141d7dc90: add dl, r8b
    rdx = t260;

    // 0x141d7dc93: not al
    rax = t261;

    // 0x141d7dc95: add dl, al
    rdx = t262;

    // 0x141d7dc97: movzx eax, dl
    rax = t263;

    // 0x141d7dc9a: shl rax, 0x3c
    rax = t264;

    // 0x141d7dca8: and r15, rcx
    r15 = t265;

    // 0x141d7dcab: or r15, rax
    r15 = t266;

    // 0x141d7dcb2: mov rax, qword ptr [rbp - 0x30]
    rax = v5837;

    // 0x141d7dcb6: or rax, r11
    rax = v6282;

    // 0x141d7dcb9: or rax, qword ptr [rbp - 0x10]
    rax = t267;

    // 0x141d7dcbd: mov rdx, rax
    rdx = v6784;

    // 0x141d7dcce: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3091;

    // 0x141d7dcd5: imul rax, rcx
    rax = t268;

    // 0x141d7dcd9: sub rcx, r15
    rcx = t269;

    // 0x141d7dcdc: imul rcx, rdx
    rcx = t270;

    // 0x141d7dce0: add rcx, r15
    rcx = t271;

    // 0x141d7dce3: sub rax, rcx
    rax = t272;

    // 0x141d7dce6: mov rsi, r13
    rsi = v6337;

    // 0x141d7dce9: imul rax, r13
    rax = t273;

    // 0x141d7dced: add rax, rcx
    rax = t274;

    // 0x141d7dcfe: sub rcx, rax
    rcx = t275;

    // 0x141d7dd0b: add rdx, rcx
    rdx = t276;

    // 0x141d7dd0e: imul rdx, r14
    rdx = v6873;

    // 0x141d7dd12: lea rcx, [rax + rdx]
    rcx = t277;

    // 0x141d7dd16: neg rax
    rax = t278;

    // 0x141d7dd19: sub rax, rdx
    rax = t279;

    // 0x141d7dd26: add r12, rax
    r12 = t280;

    // 0x141d7dd29: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5545;

    // 0x141d7dd31: add r12, rcx
    r12 = v6885;

    // 0x141d7dd34: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3451;

    // 0x141d7dd3e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3104;

    // 0x141d7dd42: or eax, ecx
    rax = t281;

    // 0x141d7dd44: lea r8d, [rcx + r13]
    r8 = t282;

    // 0x141d7dd48: mov rdi, rcx
    rdi = v6931;

    // 0x141d7dd4b: mov ebx, r8d
    rbx = t282;

    // 0x141d7dd51: mov rax, qword ptr [rbp - 0xe0]
    rax = v5806;

    // 0x141d7dd5f: mov ecx, esi
    rcx = t148;

    // 0x141d7dd61: and ecx, r11d
    rcx = t283;

    // 0x141d7dd6b: or ecx, edx
    rcx = t283;

    // 0x141d7dd7b: mov rax, qword ptr [rbp - 0x80]
    rax = v2829;

    // 0x141d7dd83: imul r15, rcx
    r15 = t284;

    // 0x141d7dd87: add r15, rax
    r15 = t285;

    // 0x141d7dd8a: mov ecx, edi
    rcx = t286;

    // 0x141d7dd91: and ecx, eax
    rcx = t287;

    // 0x141d7dd93: and ebx, eax
    rbx = t288;

    // 0x141d7dd9d: mov rsi, r13
    rsi = v6927;

    // 0x141d7dda4: mov rax, rdi
    rax = v6944;

    // 0x141d7dda7: shr rax, 0x1e
    rax = t289;

    // 0x141d7ddab: mov r11d, eax
    r11 = t290;

    // 0x141d7ddae: and r11d, edx
    r11 = t291;

    // 0x141d7ddb7: lea edi, [rsi + rax]
    rdi = t292;

    // 0x141d7ddba: or eax, esi
    rax = t293;

    // 0x141d7ddc0: seta dl
    rdx = t294;

    // 0x141d7ddc8: seta cl
    rcx = t295;

    // 0x141d7ddcb: add edi, edx
    rdi = t296;

    // 0x141d7ddcd: mov ebx, edi
    rbx = t296;

    // 0x141d7ddcf: and ebx, r9d
    rbx = t297;

    // 0x141d7ddd2: sub edi, eax
    rdi = t298;

    // 0x141d7ddd4: sub edi, ecx
    rdi = t299;

    // 0x141d7ddd6: mov r9d, edi
    r9 = t299;

    // 0x141d7dddf: and r9d, r10d
    r9 = t300;

    // 0x141d7dde2: shl rdi, 0x1e
    rdi = t301;

    // 0x141d7dde6: or rdi, r8
    rdi = v7179;

    // 0x141d7dded: mov r8, qword ptr [rbp - 0x20]
    r8 = v3104;

    // 0x141d7ddf1: shr r8, 0x3c
    r8 = t302;

    // 0x141d7ddf8: or r10b, r8b
    r10 = t303;

    // 0x141d7ddfe: seta r11b
    r11 = t304;

    // 0x141d7de02: add esi, edx
    rsi = t305;

    // 0x141d7de0a: sete sil
    rsi = t306;

    // 0x141d7de0e: and dl, sil
    rdx = t307;

    // 0x141d7de11: or dl, r11b
    rdx = t308;

    // 0x141d7de17: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2792;

    // 0x141d7de1e: mov r9, qword ptr [rbp - 0x38]
    r9 = v5775;

    // 0x141d7de25: mov r9, qword ptr [rbp - 0x58]
    r9 = v6397;

    // 0x141d7de38: mov r12, rsi
    r12 = v7268;

    // 0x141d7de3b: seta bl
    rbx = t309;

    // 0x141d7de3e: add eax, ecx
    rax = t310;

    // 0x141d7de40: neg eax
    rax = t311;

    // 0x141d7de47: sete al
    rax = t312;

    // 0x141d7de4a: add r13b, r8b
    r13 = t303;

    // 0x141d7de4d: add r13b, dl
    r13 = t313;

    // 0x141d7de50: and cl, al
    rcx = t314;

    // 0x141d7de52: or cl, bl
    rcx = t315;

    // 0x141d7de54: add cl, r10b
    rcx = t316;

    // 0x141d7de57: sub r13b, cl
    r13 = t317;

    // 0x141d7de64: and rdi, rax
    rdi = t318;

    // 0x141d7de67: movzx eax, r13b
    rax = t319;

    // 0x141d7de6b: shl rax, 0x3c
    rax = t320;

    // 0x141d7de6f: or rdi, rax
    rdi = t321;

    // 0x141d7de72: mov r13, qword ptr [rbp - 0x88]
    r13 = v5114;

    // 0x141d7de79: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6784;

    // 0x141d7de7d: or rcx, r13
    rcx = t322;

    // 0x141d7de80: mov rax, qword ptr [rbp - 0x128]
    rax = v3132;

    // 0x141d7de87: sub rax, rdi
    rax = t323;

    // 0x141d7de8a: imul rax, rcx
    rax = t324;

    // 0x141d7de8e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3184;

    // 0x141d7de95: sub rcx, rdi
    rcx = t325;

    // 0x141d7de98: lea rdx, [rax + rdi]
    rdx = t326;

    // 0x141d7de9c: sub rcx, rax
    rcx = t327;

    // 0x141d7de9f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5545;

    // 0x141d7dea3: mov rax, rsi
    rax = v7467;

    // 0x141d7dea6: or rax, qword ptr [rbp - 0x78]
    rax = v5339;

    // 0x141d7deaa: imul rcx, rax
    rcx = v7459;

    // 0x141d7deae: add rcx, rdx
    rcx = t328;

    // 0x141d7deb9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3145;

    // 0x141d7ded8: or r14, rsi
    r14 = v7467;

    // 0x141d7dedf: add r14, qword ptr [rbp - 0x130]
    r14 = v2904;

    // 0x141d7deee: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3240;

    // 0x141d7def5: or cl, byte ptr [rbp - 1]
    rcx = t329;

    // 0x141d7def8: movzx ecx, cl
    rcx = t330;

    // 0x141d7defb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5837;

    // 0x141d7df01: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3197;

    // 0x141d7df08: mov rdx, r11
    rdx = v7581;

    // 0x141d7df0b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3549;

    // 0x141d7df12: sub rdx, rcx
    rdx = v7583;

    // 0x141d7df15: imul rdx, qword ptr [rbp - 0x40]
    rdx = t331;

    // 0x141d7df1a: add rdx, rcx
    rdx = v7595;

    // 0x141d7df27: mov r15, qword ptr [rbp - 0x110]
    r15 = v4527;

    // 0x141d7df2e: imul rsi, r15
    rsi = v7607;

    // 0x141d7df3c: imul r15, rcx
    r15 = v7615;

    // 0x141d7df40: mov r10, qword ptr [rbp - 0x20]
    r10 = v3104;

    // 0x141d7df44: sub r10, rdx
    r10 = t332;

    // 0x141d7df47: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5040;

    // 0x141d7df4e: imul r10, rcx
    r10 = v7623;

    // 0x141d7df66: imul rdi, qword ptr [rbp - 0x10]
    rdi = t333;

    // 0x141d7df6f: sub r15, rdi
    r15 = t334;

    // 0x141d7df7c: add r8, r15
    r8 = t335;

    // 0x141d7df7f: imul r8, rcx
    r8 = v7680;

    // 0x141d7df83: mov r14, r13
    r14 = v7422;

    // 0x141d7df86: or rcx, r13
    rcx = t336;

    // 0x141d7df89: or rcx, rbx
    rcx = v7694;

    // 0x141d7df8c: or rcx, rax
    rcx = t337;

    // 0x141d7df8f: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3158;

    // 0x141d7df96: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6757;

    // 0x141d7df9a: sub rbx, rdi
    rbx = t338;

    // 0x141d7df9d: imul rbx, rcx
    rbx = t339;

    // 0x141d7dfa1: add rbx, rdi
    rbx = t340;

    // 0x141d7dfb6: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3171;

    // 0x141d7dfbd: imul rcx, rbx
    rcx = t341;

    // 0x141d7dfc1: imul rcx, qword ptr [rbp - 0x68]
    rcx = t342;

    // 0x141d7dfc6: add rcx, rbx
    rcx = t343;

    // 0x141d7dfd1: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2990;

    // 0x141d7dfd8: or rcx, qword ptr [rbp - 0x48]
    rcx = v5819;

    // 0x141d7dfdc: or rcx, r13
    rcx = v7422;

    // 0x141d7dfdf: or rcx, rax
    rcx = t344;

    // 0x141d7dfe8: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3184;

    // 0x141d7dfef: sub r9, rax
    r9 = v7806;

    // 0x141d7dff2: imul rcx, r9
    rcx = t345;

    // 0x141d7dff6: add rcx, rax
    rcx = v7816;

    // 0x141d7e00b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2794;

    // 0x141d7e012: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2829;

    // 0x141d7e016: mov rcx, rdi
    rcx = v7850;

    // 0x141d7e019: sub rcx, rdx
    rcx = t346;

    // 0x141d7e01c: add rcx, rax
    rcx = t347;

    // 0x141d7e029: imul r11, rax
    r11 = t348;

    // 0x141d7e02d: sub r11, rdx
    r11 = t349;

    // 0x141d7e030: sub r11, r10
    r11 = t350;

    // 0x141d7e033: imul r11, r13
    r11 = t351;

    // 0x141d7e037: sub rcx, r10
    rcx = t352;

    // 0x141d7e03a: sub rcx, r11
    rcx = t353;

    // 0x141d7e047: add r9, rcx
    r9 = t354;

    // 0x141d7e04a: mov rcx, rdi
    rcx = v7850;

    // 0x141d7e051: sub rcx, rdx
    rcx = t355;

    // 0x141d7e054: lea rax, [rdx + r10]
    rax = t356;

    // 0x141d7e058: sub rcx, r10
    rcx = t357;

    // 0x141d7e05b: add rax, r11
    rax = t358;

    // 0x141d7e05e: sub rcx, r11
    rcx = t359;

    // 0x141d7e061: mov r13, qword ptr [rbp - 0x78]
    r13 = v5339;

    // 0x141d7e065: imul r9, r13
    r9 = v7914;

    // 0x141d7e069: add rax, r9
    rax = t360;

    // 0x141d7e06c: sub rcx, r9
    rcx = t361;

    // 0x141d7e06f: mov rdx, rcx
    rdx = v7976;

    // 0x141d7e07c: add rcx, rdx
    rcx = t362;

    // 0x141d7e07f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5545;

    // 0x141d7e087: add rcx, rax
    rcx = v7968;

    // 0x141d7e09f: mov rax, qword ptr [rbp - 0x118]
    rax = v4676;

    // 0x141d7e0a6: add rax, qword ptr [rbp - 0xd0]
    rax = t363;

    // 0x141d7e0ad: sub rax, r9
    rax = t364;

    // 0x141d7e0ba: add rcx, rax
    rcx = t365;

    // 0x141d7e0bd: imul rcx, qword ptr [rbp - 0x10]
    rcx = t366;

    // 0x141d7e0c2: mov rax, qword ptr [rbp - 0x140]
    rax = v3756;

    // 0x141d7e0c9: sub rax, qword ptr [rbp - 0xb0]
    rax = t367;

    // 0x141d7e0da: add rdx, qword ptr [rbp - 0x108]
    rdx = t368;

    // 0x141d7e0e1: add rdx, rax
    rdx = t369;

    // 0x141d7e0e4: imul rdx, r14
    rdx = t370;

    // 0x141d7e0e8: sub rax, rdx
    rax = t371;

    // 0x141d7e0f5: add r10, rax
    r10 = t372;

    // 0x141d7e0f8: add r10, qword ptr [rbp - 0x100]
    r10 = t373;

    // 0x141d7e0ff: sub r15, r8
    r15 = t374;

    // 0x141d7e10c: lea rax, [r15 + rbx]
    rax = t375;

    // 0x141d7e110: imul rax, r14
    rax = t376;

    // 0x141d7e114: sub r15, rax
    r15 = t377;

    // 0x141d7e121: add r11, r15
    r11 = t378;

    // 0x141d7e124: imul r11, r13
    r11 = v8146;

    // 0x141d7e128: sub r15, r11
    r15 = t379;

    // 0x141d7e12b: add r15, rbx
    r15 = t380;

    // 0x141d7e136: or rdi, r14
    rdi = v7692;

    // 0x141d7e139: add rcx, r9
    rcx = t381;

    // 0x141d7e146: sub r9, rcx
    r9 = t382;

    // 0x141d7e149: imul r9, rdi
    r9 = t383;

    // 0x141d7e157: add rbx, rcx
    rbx = t384;

    // 0x141d7e15a: add rbx, r9
    rbx = t385;

    // 0x141d7e165: mov r9, qword ptr [rbp - 0x148]
    r9 = v3130;

    // 0x141d7e16c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5680;

    // 0x141d7e170: add rcx, r9
    rcx = t386;

    // 0x141d7e173: add rcx, rdx
    rcx = t387;

    // 0x141d7e176: mov rdx, rcx
    rdx = v8252;

    // 0x141d7e183: add rcx, rdx
    rcx = t388;

    // 0x141d7e186: add rcx, r10
    rcx = v8264;

    // 0x141d7e194: add rsi, qword ptr [rbp - 0x20]
    rsi = t389;

    // 0x141d7e198: add rsi, r8
    rsi = t390;

    // 0x141d7e19b: add rsi, rax
    rsi = t391;

    // 0x141d7e19e: add rsi, r11
    rsi = t392;

    // 0x141d7e1a1: add rsi, r15
    rsi = v8323;

    // 0x141d7e1ae: add rax, rsi
    rax = t393;

    // 0x141d7e1b1: add rax, qword ptr [rbp - 0x38]
    rax = t394;

    // 0x141d7e1bc: pop rbp
    rbp = v2057;

    // 0x1403abfa7: mov rsp, r12
    rsp = v7318;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7283;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6919;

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
    r9 = v7482;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7540;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7731;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7762;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7820;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8002;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403abfb7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t395;
    *(uint8_t*)0x7fff001fee4e = t396;
    *(uint8_t*)0x7fff001fee4d = t397;
    *(uint8_t*)0x7fff001fee4c = t398;
    *(uint8_t*)0x7fff001fee4b = t399;
    *(uint8_t*)0x7fff001fee4a = t400;
    *(uint8_t*)0x7fff001fee49 = t401;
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
    *(uint8_t*)0x7fff001fee77 = t402;
    *(uint8_t*)0x7fff001fee76 = t403;
    *(uint8_t*)0x7fff001fee75 = t404;
    *(uint8_t*)0x7fff001fee74 = t405;
    *(uint8_t*)0x7fff001fee73 = t406;
    *(uint8_t*)0x7fff001fee72 = t407;
    *(uint8_t*)0x7fff001fee71 = t408;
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
    *(uint8_t*)0x7fff001fee97 = t409;
    *(uint8_t*)0x7fff001fee96 = t410;
    *(uint8_t*)0x7fff001fee95 = t411;
    *(uint8_t*)0x7fff001fee94 = t412;
    *(uint8_t*)0x7fff001fee93 = t413;
    *(uint8_t*)0x7fff001fee92 = t414;
    *(uint8_t*)0x7fff001fee91 = t415;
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
    *(uint8_t*)0x7fff001feecf = t416;
    *(uint8_t*)0x7fff001feece = t417;
    *(uint8_t*)0x7fff001feecd = t418;
    *(uint8_t*)0x7fff001feecc = t419;
    *(uint8_t*)0x7fff001feecb = t420;
    *(uint8_t*)0x7fff001feeca = t421;
    *(uint8_t*)0x7fff001feec9 = t422;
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
    *(uint8_t*)0x7fff001fee27 = t423;
    *(uint8_t*)0x7fff001fee26 = t424;
    *(uint8_t*)0x7fff001fee25 = t425;
    *(uint8_t*)0x7fff001fee24 = t426;
    *(uint8_t*)0x7fff001fee23 = t427;
    *(uint8_t*)0x7fff001fee22 = t428;
    *(uint8_t*)0x7fff001fee21 = t429;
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
    *(uint8_t*)0x7fff001fef2f = t430;
    *(uint8_t*)0x7fff001fef2e = t431;
    *(uint8_t*)0x7fff001fef2d = t432;
    *(uint8_t*)0x7fff001fef2c = t433;
    *(uint8_t*)0x7fff001fef2b = t434;
    *(uint8_t*)0x7fff001fef2a = t435;
    *(uint8_t*)0x7fff001fef29 = t436;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t437;
    *(uint8_t*)0x7fff001fef3e = t438;
    *(uint8_t*)0x7fff001fef3d = t439;
    *(uint8_t*)0x7fff001fef3c = t440;
    *(uint8_t*)0x7fff001fef3b = t441;
    *(uint8_t*)0x7fff001fef3a = t442;
    *(uint8_t*)0x7fff001fef39 = t443;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t444;
    *(uint8_t*)0x7fff001fef46 = t445;
    *(uint8_t*)0x7fff001fef45 = t446;
    *(uint8_t*)0x7fff001fef44 = t447;
    *(uint8_t*)0x7fff001fef43 = t448;
    *(uint8_t*)0x7fff001fef42 = t449;
    *(uint8_t*)0x7fff001fef41 = t450;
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
    *(uint8_t*)0x7fff001fef67 = t451;
    *(uint8_t*)0x7fff001fef66 = t452;
    *(uint8_t*)0x7fff001fef65 = t453;
    *(uint8_t*)0x7fff001fef64 = t454;
    *(uint8_t*)0x7fff001fef63 = t455;
    *(uint8_t*)0x7fff001fef62 = t456;
    *(uint8_t*)0x7fff001fef61 = t457;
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
    *(uint8_t*)0x7fff001fef97 = t458;
    *(uint8_t*)0x7fff001fef96 = t459;
    *(uint8_t*)0x7fff001fef95 = t460;
    *(uint8_t*)0x7fff001fef94 = t461;
    *(uint8_t*)0x7fff001fef93 = t462;
    *(uint8_t*)0x7fff001fef92 = t463;
    *(uint8_t*)0x7fff001fef91 = t464;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t465;
    *(uint8_t*)0x7fff001fef9e = t466;
    *(uint8_t*)0x7fff001fef9d = t467;
    *(uint8_t*)0x7fff001fef9c = t468;
    *(uint8_t*)0x7fff001fef9b = t469;
    *(uint8_t*)0x7fff001fef9a = t470;
    *(uint8_t*)0x7fff001fef99 = t471;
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
    *(uint8_t*)0x7fff001fefb7 = t472;
    *(uint8_t*)0x7fff001fefb6 = t473;
    *(uint8_t*)0x7fff001fefb5 = t474;
    *(uint8_t*)0x7fff001fefb4 = t475;
    *(uint8_t*)0x7fff001fefb3 = t476;
    *(uint8_t*)0x7fff001fefb2 = t477;
    *(uint8_t*)0x7fff001fefb1 = t478;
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

    // 0x1403c3e33: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141708633: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141708644: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d7d059: push rbp
    *(uint8_t*)0x7fff001fee37 = t451;
    *(uint8_t*)0x7fff001fee36 = t452;
    *(uint8_t*)0x7fff001fee35 = t453;
    *(uint8_t*)0x7fff001fee34 = t454;
    *(uint8_t*)0x7fff001fee33 = t455;
    *(uint8_t*)0x7fff001fee32 = t456;
    *(uint8_t*)0x7fff001fee31 = t457;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d7d079: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb3f566335fc6cd9;

    // 0x141d7d08d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb3f566335fc6cda;

    // 0x141d7d0d6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xe;
    *(uint8_t*)0x7fff001fecfe = 0xd1;
    *(uint8_t*)0x7fff001fecfd = 0x3e;
    *(uint8_t*)0x7fff001fecfc = 0x80;
    *(uint8_t*)0x7fff001fecfb = 0x2a;
    *(uint8_t*)0x7fff001fecfa = 0xd0;
    *(uint8_t*)0x7fff001fecf9 = 0xc4;
    *(uint64_t*)0x7fff001fecf8 = v2876;

    // 0x141d7d0f0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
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
    *(bytes<0>*)<sym> = 0x227859ccdff5f47f;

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
    *(bytes<0>*)<sym> = 0x227859ccdff5f480;

    // 0x141d7d155: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x73587fd1c019b68a;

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
    *(uint8_t*)0x7fff001feddf = t479;
    *(uint8_t*)0x7fff001fedde = t480;
    *(uint8_t*)0x7fff001feddd = t481;
    *(uint8_t*)0x7fff001feddc = t482;
    *(uint8_t*)0x7fff001feddb = t483;
    *(uint8_t*)0x7fff001fedda = t484;
    *(uint8_t*)0x7fff001fedd9 = t485;
    *(uint64_t*)0x7fff001fedd8 = v3078;

    // 0x141d7d17f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t486;
    *(uint8_t*)0x7fff001fed16 = t487;
    *(uint8_t*)0x7fff001fed15 = t488;
    *(uint8_t*)0x7fff001fed14 = t489;
    *(uint8_t*)0x7fff001fed13 = t490;
    *(uint8_t*)0x7fff001fed12 = t491;
    *(uint8_t*)0x7fff001fed11 = t492;
    *(uint64_t*)0x7fff001fed10 = v3091;

    // 0x141d7d18a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t493;
    *(uint8_t*)0x7fff001fee16 = t494;
    *(uint8_t*)0x7fff001fee15 = t495;
    *(uint8_t*)0x7fff001fee14 = t496;
    *(uint8_t*)0x7fff001fee13 = t497;
    *(uint8_t*)0x7fff001fee12 = t498;
    *(uint8_t*)0x7fff001fee11 = t499;
    *(uint64_t*)0x7fff001fee10 = v3104;

    // 0x141d7d195: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t500;
    *(uint8_t*)0x7fff001fee0e = t501;
    *(uint8_t*)0x7fff001fee0d = t502;
    *(uint8_t*)0x7fff001fee0c = t503;
    *(uint8_t*)0x7fff001fee0b = t504;
    *(uint8_t*)0x7fff001fee0a = t505;
    *(uint8_t*)0x7fff001fee09 = t506;
    *(uint64_t*)0x7fff001fee08 = v3117;

    // 0x141d7d1a7: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t507;
    *(uint8_t*)0x7fff001fed0e = t508;
    *(uint8_t*)0x7fff001fed0d = t509;
    *(uint8_t*)0x7fff001fed0c = t510;
    *(uint8_t*)0x7fff001fed0b = t511;
    *(uint8_t*)0x7fff001fed0a = t512;
    *(uint8_t*)0x7fff001fed09 = t513;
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
    *(uint8_t*)0x7fff001fece7 = t514;
    *(uint8_t*)0x7fff001fece6 = t515;
    *(uint8_t*)0x7fff001fece5 = t516;
    *(uint8_t*)0x7fff001fece4 = t517;
    *(uint8_t*)0x7fff001fece3 = t518;
    *(uint8_t*)0x7fff001fece2 = t519;
    *(uint8_t*)0x7fff001fece1 = t520;
    *(uint64_t*)0x7fff001fece0 = v3158;

    // 0x141d7d1d1: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t521;
    *(uint8_t*)0x7fff001fecde = t522;
    *(uint8_t*)0x7fff001fecdd = t523;
    *(uint8_t*)0x7fff001fecdc = t524;
    *(uint8_t*)0x7fff001fecdb = t525;
    *(uint8_t*)0x7fff001fecda = t526;
    *(uint8_t*)0x7fff001fecd9 = t527;
    *(uint64_t*)0x7fff001fecd8 = v3171;

    // 0x141d7d1df: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t528;
    *(uint8_t*)0x7fff001fed7e = t529;
    *(uint8_t*)0x7fff001fed7d = t530;
    *(uint8_t*)0x7fff001fed7c = t531;
    *(uint8_t*)0x7fff001fed7b = t532;
    *(uint8_t*)0x7fff001fed7a = t533;
    *(uint8_t*)0x7fff001fed79 = t534;
    *(uint64_t*)0x7fff001fed78 = v3184;

    // 0x141d7d1ed: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t535;
    *(uint8_t*)0x7fff001fed8e = t536;
    *(uint8_t*)0x7fff001fed8d = t537;
    *(uint8_t*)0x7fff001fed8c = t538;
    *(uint8_t*)0x7fff001fed8b = t539;
    *(uint8_t*)0x7fff001fed8a = t540;
    *(uint8_t*)0x7fff001fed89 = t541;
    *(uint64_t*)0x7fff001fed88 = v3197;

    // 0x141d7d1fb: mov qword ptr [r8 + rcx], rbx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf0;
    *(uint64_t*)0x7fff001ff028 = v2912;

    // 0x141d7d20c: cmp r12, r8
    *(bytes<0>*)<sym> = 0x73587fd1c019b689;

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
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x2;
    *(uint8_t*)0x7fff001ff020 = 0x44;
    *(uint32_t*)0x7fff001ff020 = 0x244;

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
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3854;

    // 0x141d7d508: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xaa;
    *(uint8_t*)0x7fff001fed46 = 0x83;
    *(uint8_t*)0x7fff001fed45 = 0x9f;
    *(uint8_t*)0x7fff001fed44 = 0xf1;
    *(uint8_t*)0x7fff001fed43 = 0x8f;
    *(uint8_t*)0x7fff001fed42 = 0x34;
    *(uint8_t*)0x7fff001fed41 = 0x73;
    *(uint64_t*)0x7fff001fed40 = v4130;

    // 0x141d7d550: cmp r14, rcx
    *(bytes<0>*)<sym> = t542;

    // 0x141d7d55b: and ecx, ebx
    *(bytes<0>*)<sym> = t543;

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
    *(uint8_t*)0x7fff001fed87 = t544;
    *(uint8_t*)0x7fff001fed86 = t545;
    *(uint8_t*)0x7fff001fed85 = t546;
    *(uint8_t*)0x7fff001fed84 = t547;
    *(uint8_t*)0x7fff001fed83 = t548;
    *(uint8_t*)0x7fff001fed82 = t549;
    *(uint8_t*)0x7fff001fed81 = t550;
    *(uint64_t*)0x7fff001fed80 = v4245;

    // 0x141d7d685: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t551;
    *(uint8_t*)0x7fff001fedfe = t552;
    *(uint8_t*)0x7fff001fedfd = t553;
    *(uint8_t*)0x7fff001fedfc = t554;
    *(uint8_t*)0x7fff001fedfb = t555;
    *(uint8_t*)0x7fff001fedfa = t556;
    *(uint8_t*)0x7fff001fedf9 = t557;
    *(uint64_t*)0x7fff001fedf8 = v4574;

    // 0x141d7d694: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t558;
    *(uint8_t*)0x7fff001fee2f = t558;

    // 0x141d7d698: and eax, edx
    *(bytes<0>*)<sym> = t559;

    // 0x141d7d69d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t560;
    *(uint8_t*)0x7fff001fee26 = t561;
    *(uint8_t*)0x7fff001fee25 = t562;
    *(uint8_t*)0x7fff001fee24 = t563;
    *(uint8_t*)0x7fff001fee23 = t564;
    *(uint8_t*)0x7fff001fee22 = t565;
    *(uint8_t*)0x7fff001fee21 = t566;
    *(uint64_t*)0x7fff001fee20 = v4605;

    // 0x141d7d6d0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t567;
    *(uint8_t*)0x7fff001fed1e = t568;
    *(uint8_t*)0x7fff001fed1d = t569;
    *(uint8_t*)0x7fff001fed1c = t570;
    *(uint8_t*)0x7fff001fed1b = t571;
    *(uint8_t*)0x7fff001fed1a = t572;
    *(uint8_t*)0x7fff001fed19 = t573;
    *(uint64_t*)0x7fff001fed18 = v4676;

    // 0x141d7d7d7: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t574;
    *(uint8_t*)0x7fff001fedee = t575;
    *(uint8_t*)0x7fff001feded = t576;
    *(uint8_t*)0x7fff001fedec = t577;
    *(uint8_t*)0x7fff001fedeb = t578;
    *(uint8_t*)0x7fff001fedea = t579;
    *(uint8_t*)0x7fff001fede9 = t580;
    *(uint64_t*)0x7fff001fede8 = v4983;

    // 0x141d7d7e5: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0xc6;
    *(uint8_t*)0x7fff001fedc6 = 0x92;
    *(uint8_t*)0x7fff001fedc5 = 0xae;
    *(uint8_t*)0x7fff001fedc4 = 0x18;
    *(uint8_t*)0x7fff001fedc3 = 0x30;
    *(uint8_t*)0x7fff001fedc2 = 0x5;
    *(uint8_t*)0x7fff001fedc1 = 0xaf;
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

    // 0x141d7d837: and edx, r8d
    *(bytes<0>*)<sym> = t581;

    // 0x141d7d83a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t582;
    *(uint8_t*)0x7fff001fedae = t583;
    *(uint8_t*)0x7fff001fedad = t584;
    *(uint8_t*)0x7fff001fedac = t585;
    *(uint8_t*)0x7fff001fedab = t586;
    *(uint8_t*)0x7fff001fedaa = t587;
    *(uint8_t*)0x7fff001feda9 = t588;
    *(uint64_t*)0x7fff001feda8 = v5114;

    // 0x141d7d84b: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t589;
    *(uint8_t*)0x7fff001fed2e = t590;
    *(uint8_t*)0x7fff001fed2d = t591;
    *(uint8_t*)0x7fff001fed2c = t592;
    *(uint8_t*)0x7fff001fed2b = t593;
    *(uint8_t*)0x7fff001fed2a = t594;
    *(uint8_t*)0x7fff001fed29 = t595;
    *(uint64_t*)0x7fff001fed28 = v5143;

    // 0x141d7d870: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t596;
    *(uint8_t*)0x7fff001fedf6 = t597;
    *(uint8_t*)0x7fff001fedf5 = t598;
    *(uint8_t*)0x7fff001fedf4 = t599;
    *(uint8_t*)0x7fff001fedf3 = t600;
    *(uint8_t*)0x7fff001fedf2 = t601;
    *(uint8_t*)0x7fff001fedf1 = t602;
    *(uint64_t*)0x7fff001fedf0 = v5193;

    // 0x141d7d8ef: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5339;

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
    *(uint64_t*)0x7fff001fee18 = v5545;

    // 0x141d7d9cd: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x46;
    *(uint8_t*)0x7fff001fed36 = 0xa6;
    *(uint8_t*)0x7fff001fed35 = 0xb5;
    *(uint8_t*)0x7fff001fed34 = 0x3d;
    *(uint8_t*)0x7fff001fed33 = 0xd5;
    *(uint8_t*)0x7fff001fed32 = 0x8d;
    *(uint8_t*)0x7fff001fed31 = 0x26;
    *(uint64_t*)0x7fff001fed30 = v5614;

    // 0x141d7da01: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t603;
    *(uint8_t*)0x7fff001fedd6 = t604;
    *(uint8_t*)0x7fff001fedd5 = t605;
    *(uint8_t*)0x7fff001fedd4 = t606;
    *(uint8_t*)0x7fff001fedd3 = t607;
    *(uint8_t*)0x7fff001fedd2 = t608;
    *(uint8_t*)0x7fff001fedd1 = t609;
    *(uint64_t*)0x7fff001fedd0 = v5680;

    // 0x141d7da41: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t610;
    *(uint8_t*)0x7fff001fedfe = t611;
    *(uint8_t*)0x7fff001fedfd = t612;
    *(uint8_t*)0x7fff001fedfc = t613;
    *(uint8_t*)0x7fff001fedfb = t614;
    *(uint8_t*)0x7fff001fedfa = t615;
    *(uint8_t*)0x7fff001fedf9 = t616;
    *(uint64_t*)0x7fff001fedf8 = v5775;

    // 0x141d7da53: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5806;

    // 0x141d7da5d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5819;

    // 0x141d7da68: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5837;

    // 0x141d7da73: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t617;
    *(uint8_t*)0x7fff001fedf6 = t618;
    *(uint8_t*)0x7fff001fedf5 = t619;
    *(uint8_t*)0x7fff001fedf4 = t620;
    *(uint8_t*)0x7fff001fedf3 = t564;
    *(uint8_t*)0x7fff001fedf2 = t565;
    *(uint8_t*)0x7fff001fedf1 = t566;
    *(uint64_t*)0x7fff001fedf0 = v5857;

    // 0x141d7da87: mov esi, r12d
    *(bytes<0>*)<sym> = t621;

    // 0x141d7da8a: and esi, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x141d7da92: mov ecx, r12d
    *(bytes<0>*)<sym> = t621;

    // 0x141d7da95: and ecx, r11d
    *(bytes<0>*)<sym> = t623;

    // 0x141d7da98: add ecx, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x141d7da9a: add r11d, r12d
    *(bytes<0>*)<sym> = t625;

    // 0x141d7da9d: and r11d, ebx
    *(bytes<0>*)<sym> = t626;

    // 0x141d7daa0: neg ecx
    *(bytes<0>*)<sym> = t627;

    // 0x141d7daa2: lea r10d, [r12 + rcx]
    *(bytes<0>*)<sym> = t628;

    // 0x141d7daa6: add r10d, 0x2afefc
    *(bytes<0>*)<sym> = t629;

    // 0x141d7daad: and r10d, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x141d7dab7: mov edx, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x141d7dab9: and edx, ebx
    *(bytes<0>*)<sym> = t632;

    // 0x141d7dac2: and r8d, 0x66691e
    *(bytes<0>*)<sym> = t633;

    // 0x141d7dacc: cmp r10d, r11d
    *(bytes<0>*)<sym> = t634;

    // 0x141d7dad3: cmp r11d, esi
    *(bytes<0>*)<sym> = t635;

    // 0x141d7dad6: adc ecx, 0x33348f
    *(bytes<0>*)<sym> = t636;

    // 0x141d7dade: sub esi, r8d
    *(bytes<0>*)<sym> = t637;

    // 0x141d7dae1: sub esi, r9d
    *(bytes<0>*)<sym> = t638;

    // 0x141d7daee: and r11d, ebx
    *(bytes<0>*)<sym> = t639;

    // 0x141d7daf1: and ecx, ebx
    *(bytes<0>*)<sym> = t640;

    // 0x141d7db01: and ebx, 0x3f790
    *(bytes<0>*)<sym> = t641;

    // 0x141d7db07: or r8d, r9d
    *(bytes<0>*)<sym> = t642;

    // 0x141d7db0a: neg r8d
    *(bytes<0>*)<sym> = t643;

    // 0x141d7db10: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t644;

    // 0x141d7db1b: and r14d, r9d
    *(bytes<0>*)<sym> = t645;

    // 0x141d7db21: cmp r11d, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x141d7db28: or r8d, r14d
    *(bytes<0>*)<sym> = t647;

    // 0x141d7db2b: or r8d, ebx
    *(bytes<0>*)<sym> = t648;

    // 0x141d7db2e: cmp ecx, edx
    *(bytes<0>*)<sym> = t649;

    // 0x141d7db30: adc r10d, 0
    *(bytes<0>*)<sym> = t650;

    // 0x141d7db46: mov qword ptr [r9 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6212;

    // 0x141d7db4a: sub r10d, r8d
    *(bytes<0>*)<sym> = t651;

    // 0x141d7db5a: add r10d, 0x1fbc8
    *(bytes<0>*)<sym> = t652;

    // 0x141d7dbde: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t653;
    *(uint8_t*)0x7fff001fedde = t654;
    *(uint8_t*)0x7fff001feddd = t655;
    *(uint8_t*)0x7fff001feddc = t656;
    *(uint8_t*)0x7fff001feddb = t657;
    *(uint8_t*)0x7fff001fedda = t658;
    *(uint8_t*)0x7fff001fedd9 = t659;
    *(uint64_t*)0x7fff001fedd8 = v6397;

    // 0x141d7dbe7: mov ecx, r12d
    *(bytes<0>*)<sym> = t621;

    // 0x141d7dbea: and ecx, eax
    *(bytes<0>*)<sym> = t660;

    // 0x141d7dbec: add ecx, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x141d7dbee: lea ebx, [r12 + rax]
    *(bytes<0>*)<sym> = t662;

    // 0x141d7dbf7: and ebx, edi
    *(bytes<0>*)<sym> = t663;

    // 0x141d7dbf9: neg ecx
    *(bytes<0>*)<sym> = t664;

    // 0x141d7dbfb: lea r8d, [r12 + rcx]
    *(bytes<0>*)<sym> = t665;

    // 0x141d7dbff: add r8d, 0x11db07e5
    *(bytes<0>*)<sym> = t666;

    // 0x141d7dc06: and r8d, edi
    *(bytes<0>*)<sym> = t667;

    // 0x141d7dc17: and ecx, 0x2da499a2
    *(bytes<0>*)<sym> = t668;

    // 0x141d7dc1f: cmp ebx, eax
    *(bytes<0>*)<sym> = t669;

    // 0x141d7dc26: cmp r8d, ebx
    *(bytes<0>*)<sym> = t670;

    // 0x141d7dc2c: add esi, edx
    *(bytes<0>*)<sym> = t671;

    // 0x141d7dc34: lea r15d, [rsi + r9]
    *(bytes<0>*)<sym> = t672;

    // 0x141d7dc3b: sub r15d, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x141d7dc3e: sub r15d, eax
    *(bytes<0>*)<sym> = t674;

    // 0x141d7dc4b: and ebx, edi
    *(bytes<0>*)<sym> = t675;

    // 0x141d7dc4d: and r10d, edi
    *(bytes<0>*)<sym> = t676;

    // 0x141d7dc5f: cmp ebx, r9d
    *(bytes<0>*)<sym> = t677;

    // 0x141d7dc66: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t678;

    // 0x141d7dc76: cmp r10d, ebx
    *(bytes<0>*)<sym> = t679;

    // 0x141d7dc7c: or ecx, eax
    *(bytes<0>*)<sym> = t680;

    // 0x141d7dc7e: neg ecx
    *(bytes<0>*)<sym> = t681;

    // 0x141d7dc80: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t682;

    // 0x141d7dc97: movzx eax, dl
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x141d7dcae: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t685;
    *(uint8_t*)0x7fff001fee0e = t686;
    *(uint8_t*)0x7fff001fee0d = t687;
    *(uint8_t*)0x7fff001fee0c = t688;
    *(uint8_t*)0x7fff001fee0b = t689;
    *(uint8_t*)0x7fff001fee0a = t690;
    *(uint8_t*)0x7fff001fee09 = t691;
    *(uint64_t*)0x7fff001fee08 = v6757;

    // 0x141d7dcc0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t692;
    *(uint8_t*)0x7fff001fede6 = t693;
    *(uint8_t*)0x7fff001fede5 = t694;
    *(uint8_t*)0x7fff001fede4 = t695;
    *(uint8_t*)0x7fff001fede3 = t696;
    *(uint8_t*)0x7fff001fede2 = t697;
    *(uint8_t*)0x7fff001fede1 = t698;
    *(uint64_t*)0x7fff001fede0 = v6784;

    // 0x141d7dd42: or eax, ecx
    *(bytes<0>*)<sym> = t699;

    // 0x141d7dd44: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t699;

    // 0x141d7dd61: and ecx, r11d
    *(bytes<0>*)<sym> = t700;

    // 0x141d7dd6d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t701;
    *(uint8_t*)0x7fff001fedce = t702;
    *(uint8_t*)0x7fff001fedcd = t703;
    *(uint8_t*)0x7fff001fedcc = t704;
    *(uint8_t*)0x7fff001fedcb = t705;
    *(uint8_t*)0x7fff001fedca = t706;
    *(uint8_t*)0x7fff001fedc9 = t707;
    *(uint64_t*)0x7fff001fedc8 = v6986;

    // 0x141d7dd8a: mov ecx, edi
    *(bytes<0>*)<sym> = t708;

    // 0x141d7dd91: and ecx, eax
    *(bytes<0>*)<sym> = t709;

    // 0x141d7dd93: and ebx, eax
    *(bytes<0>*)<sym> = t710;

    // 0x141d7ddab: mov r11d, eax
    *(bytes<0>*)<sym> = t711;

    // 0x141d7ddae: and r11d, edx
    *(bytes<0>*)<sym> = t712;

    // 0x141d7ddb7: lea edi, [rsi + rax]
    *(bytes<0>*)<sym> = t711;

    // 0x141d7ddba: or eax, esi
    *(bytes<0>*)<sym> = t711;

    // 0x141d7ddbe: cmp ecx, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x141d7ddc5: cmp r8d, ebx
    *(bytes<0>*)<sym> = t714;

    // 0x141d7ddcb: add edi, edx
    *(bytes<0>*)<sym> = t715;

    // 0x141d7ddcf: and ebx, r9d
    *(bytes<0>*)<sym> = t716;

    // 0x141d7ddd2: sub edi, eax
    *(bytes<0>*)<sym> = t717;

    // 0x141d7ddd4: sub edi, ecx
    *(bytes<0>*)<sym> = t718;

    // 0x141d7dddf: and r9d, r10d
    *(bytes<0>*)<sym> = t719;

    // 0x141d7ddfb: cmp r11d, ebx
    *(bytes<0>*)<sym> = t720;

    // 0x141d7de02: add esi, edx
    *(bytes<0>*)<sym> = t721;

    // 0x141d7de04: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t722;

    // 0x141d7de14: cmp r9d, ebx
    *(bytes<0>*)<sym> = t723;

    // 0x141d7de22: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fee47 = t724;
    *(uint8_t*)0x7fff001fee46 = t725;
    *(uint8_t*)0x7fff001fee45 = t726;
    *(uint8_t*)0x7fff001fee44 = t727;
    *(uint8_t*)0x7fff001fee43 = t728;
    *(uint8_t*)0x7fff001fee42 = t729;
    *(uint8_t*)0x7fff001fee41 = t730;
    *(uint64_t*)0x7fff001fee40 = v7270;

    // 0x141d7de29: mov qword ptr [rsi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t731;
    *(uint8_t*)0x7fff001fee4e = t732;
    *(uint8_t*)0x7fff001fee4d = t733;
    *(uint8_t*)0x7fff001fee4c = t734;
    *(uint8_t*)0x7fff001fee4b = t735;
    *(uint8_t*)0x7fff001fee4a = t736;
    *(uint8_t*)0x7fff001fee49 = t737;
    *(uint64_t*)0x7fff001fee48 = v7283;

    // 0x141d7de2d: mov qword ptr [rsi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t738;
    *(uint8_t*)0x7fff001fee76 = t739;
    *(uint8_t*)0x7fff001fee75 = t740;
    *(uint8_t*)0x7fff001fee74 = t741;
    *(uint8_t*)0x7fff001fee73 = t742;
    *(uint8_t*)0x7fff001fee72 = t743;
    *(uint8_t*)0x7fff001fee71 = t744;
    *(uint64_t*)0x7fff001fee70 = v6919;

    // 0x141d7de31: mov qword ptr [rsi + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t745;
    *(uint8_t*)0x7fff001feeee = t746;
    *(uint8_t*)0x7fff001feeed = t747;
    *(uint8_t*)0x7fff001feeec = t748;
    *(uint8_t*)0x7fff001feeeb = t749;
    *(uint8_t*)0x7fff001feeea = t750;
    *(uint8_t*)0x7fff001feee9 = t751;
    *(uint64_t*)0x7fff001feee8 = v7016;

    // 0x141d7de3e: add eax, ecx
    *(bytes<0>*)<sym> = t752;

    // 0x141d7de40: neg eax
    *(bytes<0>*)<sym> = t753;

    // 0x141d7de42: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t754;

    // 0x141d7de67: movzx eax, r13b
    *(bytes<0>*)<sym> = t755;
    *(bytes<0>*)<sym> = t756;

    // 0x141d7deb1: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t757;
    *(uint8_t*)0x7fff001fef2e = t758;
    *(uint8_t*)0x7fff001fef2d = t759;
    *(uint8_t*)0x7fff001fef2c = t760;
    *(uint8_t*)0x7fff001fef2b = t761;
    *(uint8_t*)0x7fff001fef2a = t762;
    *(uint8_t*)0x7fff001fef29 = t763;
    *(uint64_t*)0x7fff001fef28 = v7482;

    // 0x141d7dee6: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v7540;

    // 0x141d7def8: movzx ecx, cl
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t764;

    // 0x141d7df6b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t765;
    *(uint8_t*)0x7fff001fee16 = t766;
    *(uint8_t*)0x7fff001fee15 = t767;
    *(uint8_t*)0x7fff001fee14 = t768;
    *(uint8_t*)0x7fff001fee13 = t769;
    *(uint8_t*)0x7fff001fee12 = t770;
    *(uint8_t*)0x7fff001fee11 = t771;
    *(uint64_t*)0x7fff001fee10 = v7655;

    // 0x141d7dfa4: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t772;
    *(uint8_t*)0x7fff001fef46 = t773;
    *(uint8_t*)0x7fff001fef45 = t774;
    *(uint8_t*)0x7fff001fef44 = t775;
    *(uint8_t*)0x7fff001fef43 = t776;
    *(uint8_t*)0x7fff001fef42 = t777;
    *(uint8_t*)0x7fff001fef41 = t778;
    *(uint64_t*)0x7fff001fef40 = v7731;

    // 0x141d7dfc9: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t779;
    *(uint8_t*)0x7fff001fef66 = t780;
    *(uint8_t*)0x7fff001fef65 = t781;
    *(uint8_t*)0x7fff001fef64 = t782;
    *(uint8_t*)0x7fff001fef63 = t783;
    *(uint8_t*)0x7fff001fef62 = t784;
    *(uint8_t*)0x7fff001fef61 = t785;
    *(uint64_t*)0x7fff001fef60 = v7762;

    // 0x141d7dff9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t786;
    *(uint8_t*)0x7fff001fef9e = t787;
    *(uint8_t*)0x7fff001fef9d = t788;
    *(uint8_t*)0x7fff001fef9c = t789;
    *(uint8_t*)0x7fff001fef9b = t790;
    *(uint8_t*)0x7fff001fef9a = t791;
    *(uint8_t*)0x7fff001fef99 = t792;
    *(uint64_t*)0x7fff001fef98 = v7820;

    // 0x141d7e08a: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t793;
    *(uint8_t*)0x7fff001fefb6 = t794;
    *(uint8_t*)0x7fff001fefb5 = t795;
    *(uint8_t*)0x7fff001fefb4 = t796;
    *(uint8_t*)0x7fff001fefb3 = t797;
    *(uint8_t*)0x7fff001fefb2 = t798;
    *(uint8_t*)0x7fff001fefb1 = t799;
    *(uint64_t*)0x7fff001fefb0 = v8002;

    // 0x141d7e15d: mov qword ptr [r12 + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = t800;
    *(uint8_t*)0x7fff001fefde = t801;
    *(uint8_t*)0x7fff001fefdd = t802;
    *(uint8_t*)0x7fff001fefdc = t803;
    *(uint8_t*)0x7fff001fefdb = t804;
    *(uint8_t*)0x7fff001fefda = t805;
    *(uint8_t*)0x7fff001fefd9 = t806;
    *(uint64_t*)0x7fff001fefd8 = v8221;

    // 0x141d7e189: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t807;
    *(uint8_t*)0x7fff001fefe6 = t808;
    *(uint8_t*)0x7fff001fefe5 = t809;
    *(uint8_t*)0x7fff001fefe4 = t810;
    *(uint8_t*)0x7fff001fefe3 = t811;
    *(uint8_t*)0x7fff001fefe2 = t812;
    *(uint8_t*)0x7fff001fefe1 = t813;
    *(uint64_t*)0x7fff001fefe0 = v8272;

    // 0x1403abfaa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x1403abfaf;

    // 0x1403abfb7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x1403abfbb;

    // 0x1666: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff034 = 0x90;
```
