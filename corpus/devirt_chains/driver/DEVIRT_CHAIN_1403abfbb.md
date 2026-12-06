# Devirtualized pseudocode — chain driver_1403abfbb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403abfbb` |
| seed | `0x77e16e57f5af7fee` |
| insns_emulated | `3577` |
| expected_insns | `1071` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x573d6e20204f832e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1027 |
| raw mem_writes | 6121 |
| stmts after lifting | 2398 |
| constant-only writes before fold | 1066 |
| constant-only writes after fold  | 1066 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 486 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.96 |

## Final register state (meta.final_regs)

```
   rax = 0xc28ea48139768d25
   rcx = 0x9d614aff8feea977
   rdx = 0x573d6e20204f704c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x573d6e20204f8330
```

## CSE common sub-expressions

```
    t1 = (v3475 + v3104)
    t2 = (v3495 - v3130)
    t3 = (v3503 - v3491)
    t4 = (v3877 ^ v3873)
    t5 = (v3879 * v3873)
    t6 = (v3890 >> 0x3c)
    t7 = (v3899 >> 0x20)
    t8 = (v3901 >> (zext<64>(extract<7:0>(v3892)) & 0x3f))
    t9 = (v3908 ^ v3886)
   t10 = (v3924 ^ v3922)
   t11 = (v3926 * v3922)
   t12 = (v3937 >> 0x3c)
   t13 = (v3946 >> 0x20)
   t14 = (v3948 >> (zext<64>(extract<7:0>(v3939)) & 0x3f))
   t15 = (v3915 * v3873)
   t16 = (v3955 ^ v3933)
   t17 = (v3966 * v3922)
   t18 = (v3962 ^ v3973)
   t19 = (v3986 ^ v3984)
   t20 = (v3990 * v3984)
   t21 = (v4001 >> 0x3c)
   t22 = (v4010 >> 0x20)
   t23 = (v4012 >> (zext<64>(extract<7:0>(v4003)) & 0x3f))
   t24 = (v4026 + v3977)
   t25 = (v4019 ^ v3997)
   t26 = (v4036 * v3984)
   t27 = (v4043 ^ v3973)
   t28 = (v4054 ^ v4047)
   t29 = (v4065 ^ v4063)
   t30 = (v4067 * v4063)
   t31 = (v4078 >> 0x3c)
   t32 = (v4087 >> 0x20)
   t33 = (v4089 >> (zext<64>(extract<7:0>(v4080)) & 0x3f))
   t34 = (v4096 ^ v4074)
   t35 = (v4103 * v4063)
   t36 = (v4110 ^ v3973)
   t37 = (v4121 ^ v4114)
   t38 = (v4123 | v4056)
   t39 = concat(0x0, ((v4157 == 1) ? 0x1 : 0x0))
   t40 = (v4163 ^ v4161)
   t41 = (v4165 * v4161)
   t42 = (v4176 >> 0x3c)
   t43 = (v4185 >> 0x20)
   t44 = (v4187 >> (zext<64>(extract<7:0>(v4178)) & 0x3f))
   t45 = (v4194 ^ v4172)
   t46 = (v4201 * v4161)
   t47 = (v4208 ^ v3973)
   t48 = concat(0x0, ((v4227 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4233)
   t50 = (v4234 * v4028)
   t51 = (v4251 ^ v4247)
   t52 = (v4253 * v4247)
   t53 = (v4264 >> 0x3c)
   t54 = (v4273 >> 0x20)
   t55 = (v4275 >> (zext<64>(extract<7:0>(v4266)) & 0x3f))
   t56 = (v4282 ^ v4260)
   t57 = (v4298 ^ v4296)
   t58 = (v4302 * v4296)
   t59 = (v4313 >> 0x3c)
   t60 = (v4322 >> 0x20)
   t61 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
   t62 = (v4289 * v4247)
   t63 = (v4331 ^ v4309)
   t64 = (v4342 * v4296)
   t65 = (v4338 ^ v4349)
   t66 = (v4362 ^ v4360)
   t67 = (v4364 * v4360)
   t68 = (v4375 >> 0x3c)
   t69 = (v4384 >> 0x20)
   t70 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t71 = (v4400 ^ v4353)
   t72 = (v4393 ^ v4371)
   t73 = (v4409 * v4360)
   t74 = (v4416 ^ v4349)
   t75 = (v4427 ^ v4420)
   t76 = (v4429 | v4402)
   t77 = (v4445 ^ v4443)
   t78 = (v4447 * v4443)
   t79 = (v4458 >> 0x3c)
   t80 = (v4467 >> 0x20)
   t81 = (v4469 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
   t82 = (v4476 ^ v4454)
   t83 = (v4483 * v4443)
   t84 = (v4490 ^ v4349)
   t85 = (v4501 ^ v4494)
   t86 = (v4545 - v4245)
   t87 = (v4558 + 0x3f852)
   t88 = (v4503 | v4436)
   t89 = concat(0x0, ((v4594 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4604)
   t91 = (v4627 ^ v4625)
   t92 = (v4629 * v4625)
   t93 = (v4640 >> 0x3c)
   t94 = (v4649 >> 0x20)
   t95 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
   t96 = (v4658 ^ v4636)
   t97 = (v4665 * v4625)
   t98 = (v4672 ^ v4349)
   t99 = (v4574 + v4245)
  t100 = (v4702 - v4694)
  t101 = (v4712 + v4704)
  t102 = (v4726 ^ v4722)
  t103 = (v4728 * v4722)
  t104 = (v4739 >> 0x3c)
  t105 = (v4748 >> 0x20)
  t106 = (v4750 >> (zext<64>(extract<7:0>(v4741)) & 0x3f))
  t107 = (v4757 ^ v4735)
  t108 = (v4300 ^ v4771)
  t109 = (v4773 * v4771)
  t110 = (v4784 >> 0x3c)
  t111 = (v4793 >> 0x20)
  t112 = (v4795 >> (zext<64>(extract<7:0>(v4786)) & 0x3f))
  t113 = (v4764 * v4722)
  t114 = (v4802 ^ v4780)
  t115 = (v4813 * v4771)
  t116 = (v4809 ^ v4820)
  t117 = (v4833 ^ v4831)
  t118 = (v4835 * v4831)
  t119 = (v4846 >> 0x3c)
  t120 = (v4855 >> 0x20)
  t121 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
  t122 = (v4871 ^ v4824)
  t123 = (v4864 ^ v4842)
  t124 = (v4880 * v4831)
  t125 = (v4887 ^ v4820)
  t126 = (v4898 ^ v4891)
  t127 = (v4900 | v4873)
  t128 = (v4916 ^ v4914)
  t129 = (v4920 * v4914)
  t130 = (v4931 >> 0x3c)
  t131 = (v4940 >> 0x20)
  t132 = (v4942 >> (zext<64>(extract<7:0>(v4933)) & 0x3f))
  t133 = (v4949 ^ v4927)
  t134 = (v4956 * v4914)
  t135 = (v4963 ^ v4820)
  t136 = (v4974 ^ v4967)
  t137 = (v4714 * v4612)
  t138 = (v4694 + v4983)
  t139 = (v5030 - v5022)
  t140 = (v4976 | v4907)
  t141 = concat(0x0, ((v5069 == 1) ? 0x1 : 0x0))
  t142 = (v5075 ^ v5073)
  t143 = (v5077 * v5073)
  t144 = (v5088 >> 0x3c)
  t145 = (v5097 >> 0x20)
  t146 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
  t147 = zext<?>(v5113)
  t148 = (v5106 ^ v5084)
  t149 = (v5132 * v5073)
  t150 = (v5139 ^ v4820)
  t151 = (v5161 - v5022)
  t152 = (v5163 - v5053)
  t153 = (v5179 + v5171)
  t154 = (v5181 * v5114)
  t155 = (v5189 + v5053)
  t156 = (v5193 + v5022)
  t157 = (v5214 - v5206)
  t158 = (v5632 - v5022)
  t159 = (v5634 - v5053)
  t160 = (v5642 - v5189)
  t161 = (v5666 + v5658)
  t162 = (v5676 + v5678)
  t163 = (v5699 + v5680)
  t164 = (v5701 + v4983)
  t165 = (v5709 + v5193)
  t166 = (v5725 + v5765)
  t167 = (v5796 - v5758)
  t168 = (v5798 * v5857)
  t169 = (v5875 + v5758)
  t170 = zext<?>(v5891)
  t171 = zext<?>(v5894)
  t172 = zext<?>(v5904)
  t173 = zext<?>(v5907)
  t174 = zext<?>(v5915)
  t175 = zext<?>(v5924)
  t176 = zext<?>(v5933)
  t177 = zext<?>(v5941)
  t178 = zext<?>(v5950)
  t179 = zext<?>(v5953)
  t180 = zext<?>(v5962)
  t181 = (v5970 >> 0x17)
  t182 = zext<?>(v5979)
  t183 = zext<?>(v5982)
  t184 = (v5990 >> 0x16)
  t185 = zext<?>(v5999)
  t186 = concat(0x0, (((~(v6016) & ~(v6020)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v6032)
  t188 = zext<?>(v6043)
  t189 = zext<?>(v6052)
  t190 = (v6053 << 0x17)
  t191 = (v6063 | v5963)
  t192 = zext<?>(v6077)
  t193 = zext<?>(v6085)
  t194 = (v6093 >> 0x2e)
  t195 = (v6102 >> 0x2d)
  t196 = zext<?>(v6111)
  t197 = zext<?>(v6119)
  t198 = zext<?>(v6127)
  t199 = concat(0x0, ((v6148 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v6152)
  t201 = concat(0x0, (((~(v6169) & ~(v6173)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v6177)
  t203 = zext<?>(v6185)
  t204 = zext<?>(v6201)
  t205 = zext<?>(v6227)
  t206 = (v6236 & v6070)
  t207 = zext<?>(v6245)
  t208 = (v6246 << 0x2e)
  t209 = (v6238 | v6254)
  t210 = (v6268 * v5794)
  t211 = (v6261 - v5879)
  t212 = (v6270 - v5879)
  t213 = (v6288 - v6284)
  t214 = (v6306 - v5879)
  t215 = (v5879 + v6284)
  t216 = (v6313 - v6284)
  t217 = (v6296 * v6337)
  t218 = (v6321 + v6339)
  t219 = (v6329 - v6339)
  t220 = (v6359 + v6351)
  t221 = (v6383 - v6375)
  t222 = zext<?>(v6418)
  t223 = zext<?>(v6421)
  t224 = zext<?>(v6429)
  t225 = zext<?>(v6438)
  t226 = zext<?>(v6443)
  t227 = zext<?>(v6451)
  t228 = zext<?>(v6460)
  t229 = zext<?>(v6463)
  t230 = zext<?>(v6472)
  t231 = (v6480 >> 0x1e)
  t232 = (v6489 >> 0x1d)
  t233 = zext<?>(v6498)
  t234 = concat(0x0, ((v6515 == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v6540)
  t237 = zext<?>(v6551)
  t238 = zext<?>(v6556)
  t239 = zext<?>(v6565)
  t240 = (v6566 << 0x1e)
  t241 = (v6576 | v6473)
  t242 = zext<?>(v6590)
  t243 = zext<?>(v6598)
  t244 = (v6606 >> 0x3c)
  t245 = (v5889 >> 0x3b)
  t246 = concat(extract<63:8>(v6615), (extract<7:0>(v6615) & 0xe))
  t247 = concat(0x16d24c, ((v6631 == 1) ? 0x1 : 0x0))
  t248 = concat(extract<63:8>(v6541), ((v6644 == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, (((v6515 == 1) ? 0x1 : 0x0) & ((v6644 == 1) ? 0x1 : 0x0)))
  t250 = concat(0x0, ((((v6515 == 1) ? 0x1 : 0x0) & ((v6644 == 1) ? 0x1 : 0x0)) | ((v6631 == 1) ? 0x1 : 0x0)))
  t251 = concat(extract<63:8>(v6591), (((~(v6664) & ~(v6668)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v6672)
  t253 = zext<?>(v6680)
  t254 = concat(extract<63:8>(v6681), ((v6694 == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, ((((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)))
  t256 = concat(0x0, (((((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6664) & ~(v6668)) == 1) ? 0x1 : 0x0)))
  t257 = concat(0x0, ((((((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6664) & ~(v6668)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6615) & 0xe)))
  t258 = concat(0x0, (((((v6515 == 1) ? 0x1 : 0x0) & ((v6644 == 1) ? 0x1 : 0x0)) | ((v6631 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6608)))
  t259 = concat(0x0, ~(((((((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6664) & ~(v6668)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6615) & 0xe))))
  t260 = concat(0x0, ((((((v6515 == 1) ? 0x1 : 0x0) & ((v6644 == 1) ? 0x1 : 0x0)) | ((v6631 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6608)) + ~(((((((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6664) & ~(v6668)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6615) & 0xe)))))
  t261 = zext<?>(v6738)
  t262 = (v6739 << 0x3c)
  t263 = (v6583 & v6748)
  t264 = (v6750 | v6741)
  t265 = (v6777 | v4605)
  t266 = (v6804 * v6806)
  t267 = (v6806 - v6757)
  t268 = (v6812 * v6791)
  t269 = (v6820 + v6757)
  t270 = (v6808 - v6824)
  t271 = (v6832 * v6337)
  t272 = (v6842 + v6824)
  t273 = (v6856 - v6846)
  t274 = (v6871 + v6863)
  t275 = -(v6846)
  t276 = (v6903 + v6895)
  t277 = zext<?>(v6933)
  t278 = zext<?>(v6941)
  t279 = zext<?>(v6948)
  t280 = zext<?>(v6970)
  t281 = (v7009 * v6987)
  t282 = (v7013 + v7007)
  t283 = zext<?>(v7025)
  t284 = zext<?>(v7030)
  t285 = zext<?>(v7038)
  t286 = zext<?>(v7046)
  t287 = (v7065 >> 0x1e)
  t288 = zext<?>(v7074)
  t289 = zext<?>(v7077)
  t290 = zext<?>(v7087)
  t291 = zext<?>(v7090)
  t292 = concat(0x0, (((~(v7107) & ~(v7111)) == 1) ? 0x1 : 0x0))
  t293 = concat(0x0, (((~(v7124) & ~(v7128)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v7132)
  t295 = zext<?>(v7143)
  t296 = zext<?>(v7151)
  t297 = zext<?>(v7160)
  t298 = zext<?>(v7173)
  t299 = (v7161 << 0x1e)
  t300 = (v7181 | v7047)
  t301 = (v7202 >> 0x3c)
  t302 = concat(0x0, (0x6 | extract<7:0>(v7204)))
  t303 = concat(extract<63:8>(v7078), (((~(v7222) & ~(v7226)) == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v7230)
  t305 = concat(extract<63:8>(v7231), ((v7244 == 1) ? 0x1 : 0x0))
  t306 = concat(0x0, ((((~(v7107) & ~(v7111)) == 1) ? 0x1 : 0x0) & ((v7244 == 1) ? 0x1 : 0x0)))
  t307 = concat(0x0, (((((~(v7107) & ~(v7111)) == 1) ? 0x1 : 0x0) & ((v7244 == 1) ? 0x1 : 0x0)) | (((~(v7222) & ~(v7226)) == 1) ? 0x1 : 0x0)))
  t308 = concat(extract<63:8>(v7144), (((~(v7264) & ~(v7268)) == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v7324)
  t310 = zext<?>(v7333)
  t311 = concat(extract<63:8>(v7334), ((v7347 == 1) ? 0x1 : 0x0))
  t312 = concat(0x0, (0x6 + extract<7:0>(v7204)))
  t313 = concat(0x0, ((0x6 + extract<7:0>(v7204)) + (((((~(v7107) & ~(v7111)) == 1) ? 0x1 : 0x0) & ((v7244 == 1) ? 0x1 : 0x0)) | (((~(v7222) & ~(v7226)) == 1) ? 0x1 : 0x0))))
  t314 = concat(0x0, ((((~(v7124) & ~(v7128)) == 1) ? 0x1 : 0x0) & ((v7347 == 1) ? 0x1 : 0x0)))
  t315 = concat(0x0, (((((~(v7124) & ~(v7128)) == 1) ? 0x1 : 0x0) & ((v7347 == 1) ? 0x1 : 0x0)) | (((~(v7264) & ~(v7268)) == 1) ? 0x1 : 0x0)))
  t316 = concat(0x0, ((((((~(v7124) & ~(v7128)) == 1) ? 0x1 : 0x0) & ((v7347 == 1) ? 0x1 : 0x0)) | (((~(v7264) & ~(v7268)) == 1) ? 0x1 : 0x0)) + (0x6 | extract<7:0>(v7204))))
  t317 = concat(0x0, (((0x6 + extract<7:0>(v7204)) + (((((~(v7107) & ~(v7111)) == 1) ? 0x1 : 0x0) & ((v7244 == 1) ? 0x1 : 0x0)) | (((~(v7222) & ~(v7226)) == 1) ? 0x1 : 0x0))) - ((((((~(v7124) & ~(v7128)) == 1) ? 0x1 : 0x0) & ((v7347 == 1) ? 0x1 : 0x0)) | (((~(v7264) & ~(v7268)) == 1) ? 0x1 : 0x0)) + (0x6 | extract<7:0>(v7204)))))
  t318 = (v7188 & v7397)
  t319 = zext<?>(v7407)
  t320 = (v7408 << 0x3c)
  t321 = (v7399 | v7410)
  t322 = (v7426 | v7424)
  t323 = (v7435 - v7417)
  t324 = (v7437 * v7428)
  t325 = (v7449 - v7417)
  t326 = (v7445 + v7417)
  t327 = (v7451 - v7445)
  t328 = concat(0x0, ((v4594 == 0) ? 0x1 : 0x0))
  t329 = zext<?>(v7571)
  t330 = (v7585 - v7587)
  t331 = (v7589 * v5857)
  t332 = (v7597 + v7587)
  t333 = (v7623 - v7601)
  t334 = (v7649 * v4605)
  t335 = (v7619 - v7657)
  t336 = (v7680 + v7672)
  t337 = (v7633 | v7424)
  t338 = (v7717 - v7719)
  t339 = (v7721 * v7710)
  t340 = (v7729 + v7719)
  t341 = (v7752 * v7754)
  t342 = (v7756 * v6987)
  t343 = (v7760 + v7754)
  t344 = (v7799 * v7810)
  t345 = (v7854 - v7601)
  t346 = (v7856 + v7845)
  t347 = (v7583 * v7872)
  t348 = (v7874 - v7601)
  t349 = (v7878 - v7635)
  t350 = (v7886 * v7424)
  t351 = (v7864 - v7635)
  t352 = (v7898 - v7894)
  t353 = (v7914 + v7906)
  t354 = (v7926 - v7601)
  t355 = (v7601 + v7635)
  t356 = (v7930 - v7635)
  t357 = (v7938 + v7894)
  t358 = (v7940 - v7894)
  t359 = (v7988 + v7986)
  t360 = (v8032 + v3065)
  t361 = (v8034 - v8025)
  t362 = (v8050 + v8042)
  t363 = (v8052 * v4605)
  t364 = (v8064 - v4245)
  t365 = (v8074 + v5143)
  t366 = (v8076 + v8066)
  t367 = (v8084 * v7694)
  t368 = (v8066 - v8092)
  t369 = (v8104 + v8096)
  t370 = (v8106 + v5614)
  t371 = (v7672 - v7690)
  t372 = (v8122 + v8130)
  t373 = (v8132 * v7694)
  t374 = (v8122 - v8134)
  t375 = (v8146 + v8138)
  t376 = (v8160 + v8130)
  t377 = (v8060 + v8025)
  t378 = (v8199 - v8191)
  t379 = (v8201 * v8184)
  t380 = (v8213 + v8191)
  t381 = (v8215 + v8209)
  t382 = (v8244 + v8242)
  t383 = (v8246 + v8092)
  t384 = (v8264 + v8262)
  t385 = (v8293 + v7657)
  t386 = (v8301 + v7690)
  t387 = (v8309 + v8134)
  t388 = (v8341 + v8333)
  t389 = (v8343 + v5775)
  t390 = (v8499 * v8497)
  t391 = (v8505 >> 0x20)
  t392 = (v8514 >> 0x3c)
  t393 = (v8507 >> (zext<64>(extract<7:0>(v8516)) & 0x3f))
  t394 = (v8523 ^ v8501)
  t395 = (v8530 * v8497)
  t396 = (v8537 ^ v8495)
  t397 = concat(extract<63:8>(v8435), 0x0)
  t398 = (v8552 * v8541)
  t399 = (v8558 ^ v8495)
  t400 = (v8560 ^ v8554)
  t401 = (v8574 * v8541)
  t402 = (v8580 - v8576)
  t403 = extract<63:56>(v2048)
  t404 = extract<55:48>(v2048)
  t405 = extract<47:40>(v2048)
  t406 = extract<39:32>(v2048)
  t407 = extract<31:24>(v2048)
  t408 = extract<23:16>(v2048)
  t409 = extract<15:8>(v2048)
  t410 = extract<63:56>(v2050)
  t411 = extract<55:48>(v2050)
  t412 = extract<47:40>(v2050)
  t413 = extract<39:32>(v2050)
  t414 = extract<31:24>(v2050)
  t415 = extract<23:16>(v2050)
  t416 = extract<15:8>(v2050)
  t417 = extract<63:56>(v2054)
  t418 = extract<55:48>(v2054)
  t419 = extract<47:40>(v2054)
  t420 = extract<39:32>(v2054)
  t421 = extract<31:24>(v2054)
  t422 = extract<23:16>(v2054)
  t423 = extract<15:8>(v2054)
  t424 = extract<63:56>(v2058)
  t425 = extract<55:48>(v2058)
  t426 = extract<47:40>(v2058)
  t427 = extract<39:32>(v2058)
  t428 = extract<31:24>(v2058)
  t429 = extract<23:16>(v2058)
  t430 = extract<15:8>(v2058)
  t431 = extract<63:56>(v2056)
  t432 = extract<55:48>(v2056)
  t433 = extract<47:40>(v2056)
  t434 = extract<39:32>(v2056)
  t435 = extract<31:24>(v2056)
  t436 = extract<23:16>(v2056)
  t437 = extract<15:8>(v2056)
  t438 = extract<63:56>(v2051)
  t439 = extract<55:48>(v2051)
  t440 = extract<47:40>(v2051)
  t441 = extract<39:32>(v2051)
  t442 = extract<31:24>(v2051)
  t443 = extract<23:16>(v2051)
  t444 = extract<15:8>(v2051)
  t445 = extract<63:56>(v2053)
  t446 = extract<55:48>(v2053)
  t447 = extract<47:40>(v2053)
  t448 = extract<39:32>(v2053)
  t449 = extract<31:24>(v2053)
  t450 = extract<23:16>(v2053)
  t451 = extract<15:8>(v2053)
  t452 = extract<63:56>(v2055)
  t453 = extract<55:48>(v2055)
  t454 = extract<47:40>(v2055)
  t455 = extract<39:32>(v2055)
  t456 = extract<31:24>(v2055)
  t457 = extract<23:16>(v2055)
  t458 = extract<15:8>(v2055)
  t459 = extract<63:56>(v2057)
  t460 = extract<55:48>(v2057)
  t461 = extract<47:40>(v2057)
  t462 = extract<39:32>(v2057)
  t463 = extract<31:24>(v2057)
  t464 = extract<23:16>(v2057)
  t465 = extract<15:8>(v2057)
  t466 = extract<63:56>(v2403)
  t467 = extract<55:48>(v2403)
  t468 = extract<47:40>(v2403)
  t469 = extract<39:32>(v2403)
  t470 = extract<31:24>(v2403)
  t471 = extract<23:16>(v2403)
  t472 = extract<15:8>(v2403)
  t473 = extract<63:56>(v2059)
  t474 = extract<55:48>(v2059)
  t475 = extract<47:40>(v2059)
  t476 = extract<39:32>(v2059)
  t477 = extract<31:24>(v2059)
  t478 = extract<23:16>(v2059)
  t479 = extract<15:8>(v2059)
  t480 = extract<63:56>(v2049)
  t481 = extract<55:48>(v2049)
  t482 = extract<47:40>(v2049)
  t483 = extract<39:32>(v2049)
  t484 = extract<31:24>(v2049)
  t485 = extract<23:16>(v2049)
  t486 = extract<15:8>(v2049)
  t487 = extract<63:56>(v3078)
  t488 = extract<55:48>(v3078)
  t489 = extract<47:40>(v3078)
  t490 = extract<39:32>(v3078)
  t491 = extract<31:24>(v3078)
  t492 = extract<23:16>(v3078)
  t493 = extract<15:8>(v3078)
  t494 = extract<63:56>(v3091)
  t495 = extract<55:48>(v3091)
  t496 = extract<47:40>(v3091)
  t497 = extract<39:32>(v3091)
  t498 = extract<31:24>(v3091)
  t499 = extract<23:16>(v3091)
  t500 = extract<15:8>(v3091)
  t501 = extract<63:56>(v3104)
  t502 = extract<55:48>(v3104)
  t503 = extract<47:40>(v3104)
  t504 = extract<39:32>(v3104)
  t505 = extract<31:24>(v3104)
  t506 = extract<23:16>(v3104)
  t507 = extract<15:8>(v3104)
  t508 = extract<63:56>(v3117)
  t509 = extract<55:48>(v3117)
  t510 = extract<47:40>(v3117)
  t511 = extract<39:32>(v3117)
  t512 = extract<31:24>(v3117)
  t513 = extract<23:16>(v3117)
  t514 = extract<15:8>(v3117)
  t515 = extract<63:56>(v3132)
  t516 = extract<55:48>(v3132)
  t517 = extract<47:40>(v3132)
  t518 = extract<39:32>(v3132)
  t519 = extract<31:24>(v3132)
  t520 = extract<23:16>(v3132)
  t521 = extract<15:8>(v3132)
  t522 = extract<63:56>(v3158)
  t523 = extract<55:48>(v3158)
  t524 = extract<47:40>(v3158)
  t525 = extract<39:32>(v3158)
  t526 = extract<31:24>(v3158)
  t527 = extract<23:16>(v3158)
  t528 = extract<15:8>(v3158)
  t529 = extract<63:56>(v3171)
  t530 = extract<55:48>(v3171)
  t531 = extract<47:40>(v3171)
  t532 = extract<39:32>(v3171)
  t533 = extract<31:24>(v3171)
  t534 = extract<23:16>(v3171)
  t535 = extract<15:8>(v3171)
  t536 = extract<63:56>(v3184)
  t537 = extract<55:48>(v3184)
  t538 = extract<47:40>(v3184)
  t539 = extract<39:32>(v3184)
  t540 = extract<31:24>(v3184)
  t541 = extract<23:16>(v3184)
  t542 = extract<15:8>(v3184)
  t543 = extract<63:56>(v3197)
  t544 = extract<55:48>(v3197)
  t545 = extract<47:40>(v3197)
  t546 = extract<39:32>(v3197)
  t547 = extract<31:24>(v3197)
  t548 = extract<23:16>(v3197)
  t549 = extract<15:8>(v3197)
  t550 = (v4212 - v4219)
  t551 = (extract<31:0>(v4231) & extract<31:0>(v4159))
  t552 = extract<63:56>(v4245)
  t553 = extract<55:48>(v4245)
  t554 = extract<47:40>(v4245)
  t555 = extract<39:32>(v4245)
  t556 = extract<31:24>(v4245)
  t557 = extract<23:16>(v4245)
  t558 = extract<15:8>(v4245)
  t559 = extract<63:56>(v4574)
  t560 = extract<55:48>(v4574)
  t561 = extract<47:40>(v4574)
  t562 = extract<39:32>(v4574)
  t563 = extract<31:24>(v4574)
  t564 = extract<23:16>(v4574)
  t565 = extract<15:8>(v4574)
  t566 = ((v4594 == 0) ? 0x1 : 0x0)
  t567 = (extract<31:0>(v4598) & 0x1)
  t568 = extract<63:56>(v4605)
  t569 = extract<55:48>(v4605)
  t570 = extract<47:40>(v4605)
  t571 = extract<39:32>(v4605)
  t572 = extract<31:24>(v4604)
  t573 = extract<23:16>(v4604)
  t574 = extract<15:8>(v4604)
  t575 = extract<63:56>(v4676)
  t576 = extract<55:48>(v4676)
  t577 = extract<47:40>(v4676)
  t578 = extract<39:32>(v4676)
  t579 = extract<31:24>(v4676)
  t580 = extract<23:16>(v4676)
  t581 = extract<15:8>(v4676)
  t582 = extract<63:56>(v4983)
  t583 = extract<55:48>(v4983)
  t584 = extract<47:40>(v4983)
  t585 = extract<39:32>(v4983)
  t586 = extract<31:24>(v4983)
  t587 = extract<23:16>(v4983)
  t588 = extract<15:8>(v4983)
  t589 = (extract<31:0>(v5071) & 0x1)
  t590 = extract<63:56>(v5114)
  t591 = extract<55:48>(v5114)
  t592 = extract<47:40>(v5114)
  t593 = extract<39:32>(v5114)
  t594 = extract<31:24>(v5113)
  t595 = extract<23:16>(v5113)
  t596 = extract<15:8>(v5113)
  t597 = extract<63:56>(v5143)
  t598 = extract<55:48>(v5143)
  t599 = extract<47:40>(v5143)
  t600 = extract<39:32>(v5143)
  t601 = extract<31:24>(v5143)
  t602 = extract<23:16>(v5143)
  t603 = extract<15:8>(v5143)
  t604 = extract<63:56>(v5193)
  t605 = extract<55:48>(v5193)
  t606 = extract<47:40>(v5193)
  t607 = extract<39:32>(v5193)
  t608 = extract<31:24>(v5193)
  t609 = extract<23:16>(v5193)
  t610 = extract<15:8>(v5193)
  t611 = extract<63:56>(v5680)
  t612 = extract<55:48>(v5680)
  t613 = extract<47:40>(v5680)
  t614 = extract<39:32>(v5680)
  t615 = extract<31:24>(v5680)
  t616 = extract<23:16>(v5680)
  t617 = extract<15:8>(v5680)
  t618 = extract<63:56>(v5775)
  t619 = extract<55:48>(v5775)
  t620 = extract<47:40>(v5775)
  t621 = extract<39:32>(v5775)
  t622 = extract<31:24>(v5775)
  t623 = extract<23:16>(v5775)
  t624 = extract<15:8>(v5775)
  t625 = extract<63:56>(v5857)
  t626 = extract<55:48>(v5857)
  t627 = extract<47:40>(v5857)
  t628 = extract<39:32>(v5857)
  t629 = extract<31:0>(v5889)
  t630 = (v5891 & 0x7fffff)
  t631 = (v5904 & 0x2afefc)
  t632 = (v5907 + v5907)
  t633 = (0x2afefc + extract<31:0>(v5889))
  t634 = (v5924 & 0x7fffff)
  t635 = -(v5915)
  t636 = extract<31:0>((v5889 + v5942))
  t637 = (v5950 + 0x2afefc)
  t638 = (v5953 & 0x7fffff)
  t639 = extract<31:0>(v5972)
  t640 = (v5979 & 0x7fffff)
  t641 = (extract<31:0>(v5992) & 0x66691e)
  t642 = (v5962 - v5933)
  t643 = (v5933 - v5894)
  t644 = ((extract<31:0>(v5972) + 0x33348f) + zext<?>(v6026))
  t645 = (v6032 - v5999)
  t646 = (v6043 - extract<31:0>(v6022))
  t647 = (v6052 & 0x7fffff)
  t648 = (v6032 & 0x7fffff)
  t649 = (extract<31:0>(v6104) & 0x3f790)
  t650 = (v5999 | extract<31:0>(v6022))
  t651 = -(v6119)
  t652 = (v6127 & 0x7fffff)
  t653 = (extract<31:0>(v6150) & extract<31:0>(v6022))
  t654 = (v6077 - v6085)
  t655 = (extract<31:0>(v6175) | v6152)
  t656 = (v6177 | v6111)
  t657 = (v6085 - v5982)
  t658 = (extract<31:0>(v6095) + zext<?>(v6195))
  t659 = (v6201 - v6185)
  t660 = (v6227 + 0x1fbc8)
  t661 = extract<63:56>(v6397)
  t662 = extract<55:48>(v6397)
  t663 = extract<47:40>(v6397)
  t664 = extract<39:32>(v6397)
  t665 = extract<31:24>(v6397)
  t666 = extract<23:16>(v6397)
  t667 = extract<15:8>(v6397)
  t668 = (v6418 & 0x11db07e5)
  t669 = (v6421 + v6421)
  t670 = extract<31:0>((v5889 + v6416))
  t671 = (v6438 & 0x3fffffff)
  t672 = -(v6429)
  t673 = extract<31:0>((v5889 + v6452))
  t674 = (v6460 + 0x11db07e5)
  t675 = (v6463 & 0x3fffffff)
  t676 = (extract<31:0>(v6491) & 0x2da499a2)
  t677 = (v6443 - 0x11db07e5)
  t678 = (v6472 - v6443)
  t679 = (extract<31:0>(v6482) + extract<31:0>(v6521))
  t680 = extract<31:0>((v6541 + v6549))
  t681 = (v6551 - v6498)
  t682 = (v6556 - extract<31:0>(v6538))
  t683 = (v6551 & 0x3fffffff)
  t684 = (v6565 & 0x3fffffff)
  t685 = (v6590 - 0x16d24cd1)
  t686 = (v6540 & 0x3fffffff)
  t687 = (v6598 - v6590)
  t688 = (v6498 | extract<31:0>(v6538))
  t689 = -(v6672)
  t690 = (v6680 & 0x3fffffff)
  t691 = ((((((v6515 == 1) ? 0x1 : 0x0) & ((v6644 == 1) ? 0x1 : 0x0)) | ((v6631 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6608)) + ~(((((((~(v6532) & ~(v6536)) == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)) | (((~(v6664) & ~(v6668)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6615) & 0xe))))
  t692 = zext<?>(v6737)
  t693 = extract<63:56>(v6757)
  t694 = extract<55:48>(v6757)
  t695 = extract<47:40>(v6757)
  t696 = extract<39:32>(v6757)
  t697 = extract<31:24>(v6757)
  t698 = extract<23:16>(v6757)
  t699 = extract<15:8>(v6757)
  t700 = extract<63:56>(v6784)
  t701 = extract<55:48>(v6784)
  t702 = extract<47:40>(v6784)
  t703 = extract<39:32>(v6784)
  t704 = extract<31:24>(v6784)
  t705 = extract<23:16>(v6784)
  t706 = extract<15:8>(v6784)
  t707 = (0xbb04b9d8 | extract<31:0>(v6931))
  t708 = extract<31:0>((v6931 + v6927))
  t709 = (v6941 - v6933)
  t710 = (v5113 & 0x35)
  t711 = extract<63:56>(v6987)
  t712 = extract<55:48>(v6987)
  t713 = extract<47:40>(v6987)
  t714 = extract<39:32>(v6987)
  t715 = extract<31:24>(v6970)
  t716 = extract<23:16>(v6970)
  t717 = extract<15:8>(v6970)
  t718 = extract<31:0>(v6944)
  t719 = (v7025 & 0x3fffffff)
  t720 = (v6941 & 0x3fffffff)
  t721 = (v6948 & 0x3fffffff)
  t722 = extract<31:0>(v7067)
  t723 = (v7074 & 0x3fffffff)
  t724 = extract<31:0>((v7058 + v7067))
  t725 = (extract<31:0>(v7067) | 0xaa178046)
  t726 = (v7030 - v7038)
  t727 = (v7046 - v7038)
  t728 = (v7087 + extract<31:0>(v7113))
  t729 = (v7132 & 0x3fffffff)
  t730 = (v7132 - v7090)
  t731 = (v7151 - extract<31:0>(v7130))
  t732 = (v7160 & 0x3fffffff)
  t733 = (v7077 - v7143)
  t734 = (0xaa178046 + extract<31:0>(v7113))
  t735 = (v7230 & 0x3fffffff)
  t736 = (v7173 - v7143)
  t737 = extract<63:56>(v7272)
  t738 = extract<55:48>(v7272)
  t739 = extract<47:40>(v7272)
  t740 = extract<39:32>(v7272)
  t741 = extract<31:24>(v7272)
  t742 = extract<23:16>(v7272)
  t743 = extract<15:8>(v7272)
  t744 = extract<63:56>(v7285)
  t745 = extract<55:48>(v7285)
  t746 = extract<47:40>(v7285)
  t747 = extract<39:32>(v7285)
  t748 = extract<31:24>(v7285)
  t749 = extract<23:16>(v7285)
  t750 = extract<15:8>(v7285)
  t751 = extract<63:56>(v6919)
  t752 = extract<55:48>(v6919)
  t753 = extract<47:40>(v6919)
  t754 = extract<39:32>(v6919)
  t755 = extract<31:24>(v6919)
  t756 = extract<23:16>(v6919)
  t757 = extract<15:8>(v6919)
  t758 = extract<63:56>(v7017)
  t759 = extract<55:48>(v7017)
  t760 = extract<47:40>(v7017)
  t761 = extract<39:32>(v7017)
  t762 = extract<31:24>(v7017)
  t763 = extract<23:16>(v7017)
  t764 = extract<15:8>(v7017)
  t765 = (v7090 + extract<31:0>(v7130))
  t766 = -(v7324)
  t767 = (v7333 & 0x3fffffff)
  t768 = (((0x6 + extract<7:0>(v7204)) + (((((~(v7107) & ~(v7111)) == 1) ? 0x1 : 0x0) & ((v7244 == 1) ? 0x1 : 0x0)) | (((~(v7222) & ~(v7226)) == 1) ? 0x1 : 0x0))) - ((((((~(v7124) & ~(v7128)) == 1) ? 0x1 : 0x0) & ((v7347 == 1) ? 0x1 : 0x0)) | (((~(v7264) & ~(v7268)) == 1) ? 0x1 : 0x0)) + (0x6 | extract<7:0>(v7204))))
  t769 = zext<?>(v7406)
  t770 = extract<63:56>(v7484)
  t771 = extract<55:48>(v7484)
  t772 = extract<47:40>(v7484)
  t773 = extract<39:32>(v7484)
  t774 = extract<31:24>(v7484)
  t775 = extract<23:16>(v7484)
  t776 = extract<15:8>(v7484)
  t777 = zext<?>(v7570)
  t778 = extract<63:56>(v7657)
  t779 = extract<55:48>(v7657)
  t780 = extract<47:40>(v7657)
  t781 = extract<39:32>(v7657)
  t782 = extract<31:24>(v7657)
  t783 = extract<23:16>(v7657)
  t784 = extract<15:8>(v7657)
  t785 = extract<63:56>(v7733)
  t786 = extract<55:48>(v7733)
  t787 = extract<47:40>(v7733)
  t788 = extract<39:32>(v7733)
  t789 = extract<31:24>(v7733)
  t790 = extract<23:16>(v7733)
  t791 = extract<15:8>(v7733)
  t792 = extract<63:56>(v7764)
  t793 = extract<55:48>(v7764)
  t794 = extract<47:40>(v7764)
  t795 = extract<39:32>(v7764)
  t796 = extract<31:24>(v7764)
  t797 = extract<23:16>(v7764)
  t798 = extract<15:8>(v7764)
  t799 = extract<63:56>(v7822)
  t800 = extract<55:48>(v7822)
  t801 = extract<47:40>(v7822)
  t802 = extract<39:32>(v7822)
  t803 = extract<31:24>(v7822)
  t804 = extract<23:16>(v7822)
  t805 = extract<15:8>(v7822)
  t806 = extract<63:56>(v8004)
  t807 = extract<55:48>(v8004)
  t808 = extract<47:40>(v8004)
  t809 = extract<39:32>(v8004)
  t810 = extract<31:24>(v8004)
  t811 = extract<23:16>(v8004)
  t812 = extract<15:8>(v8004)
  t813 = extract<63:56>(v8223)
  t814 = extract<55:48>(v8223)
  t815 = extract<47:40>(v8223)
  t816 = extract<39:32>(v8223)
  t817 = extract<31:24>(v8223)
  t818 = extract<23:16>(v8223)
  t819 = extract<15:8>(v8223)
  t820 = extract<63:56>(v8274)
  t821 = extract<55:48>(v8274)
  t822 = extract<47:40>(v8274)
  t823 = extract<39:32>(v8274)
  t824 = extract<31:24>(v8274)
  t825 = extract<23:16>(v8274)
  t826 = extract<15:8>(v8274)
  t827 = extract<63:56>(v8405)
  t828 = extract<55:48>(v8405)
  t829 = extract<47:40>(v8405)
  t830 = extract<39:32>(v8405)
  t831 = extract<31:24>(v8405)
  t832 = extract<23:16>(v8405)
  t833 = extract<15:8>(v8405)
  t834 = extract<63:56>(v8435)
  t835 = extract<55:48>(v8435)
  t836 = extract<47:40>(v8435)
  t837 = extract<39:32>(v8435)
  t838 = extract<31:24>(v8435)
  t839 = extract<23:16>(v8435)
  t840 = extract<15:8>(v8435)
  t841 = extract<7:0>(v8576)
  t842 = (0x2 * extract<7:0>(v8576))
  t843 = (0x3 * extract<7:0>(v8576))
  t844 = (0x4 * extract<7:0>(v8576))
  t845 = (0x5 * extract<7:0>(v8576))
  t846 = (0x6 * extract<7:0>(v8576))
  t847 = (0x7 * extract<7:0>(v8576))
  t848 = (0x8 * extract<7:0>(v8576))
  t849 = (0x9 * extract<7:0>(v8576))
  t850 = (0xa * extract<7:0>(v8576))
  t851 = (0xb * extract<7:0>(v8576))
  t852 = (0xc * extract<7:0>(v8576))
  t853 = (0xd * extract<7:0>(v8576))
  t854 = (0xe * extract<7:0>(v8576))
  t855 = (0xf * extract<7:0>(v8576))
  t856 = (0x10 * extract<7:0>(v8576))
  t857 = (0x11 * extract<7:0>(v8576))
  t858 = (0x12 * extract<7:0>(v8576))
  t859 = (0x13 * extract<7:0>(v8576))
  t860 = (0x14 * extract<7:0>(v8576))
  t861 = (0x15 * extract<7:0>(v8576))
  t862 = (0x16 * extract<7:0>(v8576))
  t863 = (0x17 * extract<7:0>(v8576))
  t864 = (0x18 * extract<7:0>(v8576))
  t865 = (0x19 * extract<7:0>(v8576))
  t866 = (0x1a * extract<7:0>(v8576))
  t867 = (0x1b * extract<7:0>(v8576))
  t868 = (0x1c * extract<7:0>(v8576))
  t869 = (0x1d * extract<7:0>(v8576))
  t870 = (0x1e * extract<7:0>(v8576))
  t871 = (0x1f * extract<7:0>(v8576))
  t872 = (0x20 * extract<7:0>(v8576))
  t873 = (0x21 * extract<7:0>(v8576))
  t874 = (0x22 * extract<7:0>(v8576))
  t875 = (0x23 * extract<7:0>(v8576))
  t876 = (0x24 * extract<7:0>(v8576))
  t877 = (0x25 * extract<7:0>(v8576))
  t878 = (0x26 * extract<7:0>(v8576))
  t879 = (0x27 * extract<7:0>(v8576))
  t880 = (0x28 * extract<7:0>(v8576))
  t881 = (0x29 * extract<7:0>(v8576))
  t882 = (0x2a * extract<7:0>(v8576))
  t883 = (0x2b * extract<7:0>(v8576))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418abb9e: mov rax, qword ptr [r12]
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

    // 0x141d7d223: imul r9, r8
    r9 = v2965;

    // 0x141d7d251: add rsi, rbx
    rsi = v3311;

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

    // 0x141d7d30e: add r9, r11
    r9 = v3527;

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

    // 0x141d7d410: add rsi, r9
    rsi = v3831;

    // 0x141d7d424: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3197;

    // 0x141d7d42b: mov rsi, r14
    rsi = v3875;

    // 0x141d7d42e: xor rsi, r8
    rsi = t4;

    // 0x141d7d431: imul rsi, r8
    rsi = t5;

    // 0x141d7d435: mov rcx, rsi
    rcx = v3886;

    // 0x141d7d438: shr rcx, 0x3c
    rcx = t6;

    // 0x141d7d43c: mov r9, rsi
    r9 = v3886;

    // 0x141d7d43f: shr r9, 0x20
    r9 = t7;

    // 0x141d7d443: shr r9, cl
    r9 = t8;

    // 0x141d7d446: xor r9, rsi
    r9 = t9;

    // 0x141d7d453: mov rbx, r14
    rbx = v3875;

    // 0x141d7d456: xor rbx, r11
    rbx = t10;

    // 0x141d7d459: imul rbx, r11
    rbx = t11;

    // 0x141d7d45d: mov rcx, rbx
    rcx = v3933;

    // 0x141d7d460: shr rcx, 0x3c
    rcx = t12;

    // 0x141d7d464: mov rsi, rbx
    rsi = v3933;

    // 0x141d7d467: shr rsi, 0x20
    rsi = t13;

    // 0x141d7d46b: shr rsi, cl
    rsi = t14;

    // 0x141d7d46e: imul r9, r8
    r9 = t15;

    // 0x141d7d472: xor rsi, rbx
    rsi = t16;

    // 0x141d7d475: imul rsi, r11
    rsi = t17;

    // 0x141d7d479: xor r9, rsi
    r9 = t18;

    // 0x141d7d486: mov rbx, r14
    rbx = v3875;

    // 0x141d7d489: mov r13, r14
    r13 = v3875;

    // 0x141d7d48c: xor rbx, r11
    rbx = t19;

    // 0x141d7d48f: imul rbx, r11
    rbx = t20;

    // 0x141d7d493: mov rcx, rbx
    rcx = v3997;

    // 0x141d7d496: shr rcx, 0x3c
    rcx = t21;

    // 0x141d7d49a: mov r14, rbx
    r14 = v3997;

    // 0x141d7d49d: shr r14, 0x20
    r14 = t22;

    // 0x141d7d4a1: shr r14, cl
    r14 = t23;

    // 0x141d7d4ae: add r8, r9
    r8 = t24;

    // 0x141d7d4b1: xor r14, rbx
    r14 = t25;

    // 0x141d7d4b4: imul r14, r11
    r14 = t26;

    // 0x141d7d4b8: xor r14, rsi
    r14 = t27;

    // 0x141d7d4c5: xor r9, r14
    r9 = t28;

    // 0x141d7d4d2: mov rbx, r13
    rbx = v3988;

    // 0x141d7d4d5: xor rbx, r11
    rbx = t29;

    // 0x141d7d4d8: imul rbx, r11
    rbx = t30;

    // 0x141d7d4dc: mov rcx, rbx
    rcx = v4074;

    // 0x141d7d4df: shr rcx, 0x3c
    rcx = t31;

    // 0x141d7d4e3: mov r14, rbx
    r14 = v4074;

    // 0x141d7d4e6: shr r14, 0x20
    r14 = t32;

    // 0x141d7d4ea: shr r14, cl
    r14 = t33;

    // 0x141d7d4ed: xor r14, rbx
    r14 = t34;

    // 0x141d7d4f0: imul r14, r11
    r14 = t35;

    // 0x141d7d4f4: xor r14, rsi
    r14 = t36;

    // 0x141d7d501: xor rcx, r14
    rcx = t37;

    // 0x141d7d511: or rcx, r9
    rcx = t38;

    // 0x141d7d514: sete bl
    rbx = t39;

    // 0x141d7d521: mov r11, r13
    r11 = v3988;

    // 0x141d7d524: xor r11, r9
    r11 = t40;

    // 0x141d7d527: imul r11, r9
    r11 = t41;

    // 0x141d7d52b: mov rcx, r11
    rcx = v4172;

    // 0x141d7d52e: shr rcx, 0x3c
    rcx = t42;

    // 0x141d7d532: mov r14, r11
    r14 = v4172;

    // 0x141d7d535: shr r14, 0x20
    r14 = t43;

    // 0x141d7d539: shr r14, cl
    r14 = t44;

    // 0x141d7d53c: xor r14, r11
    r14 = t45;

    // 0x141d7d53f: imul r14, r9
    r14 = t46;

    // 0x141d7d543: xor r14, rsi
    r14 = t47;

    // 0x141d7d558: sete cl
    rcx = t48;

    // 0x141d7d55b: and ecx, ebx
    rcx = t49;

    // 0x141d7d55d: imul rcx, r8
    rcx = t50;

    // 0x141d7d561: mov rdi, rcx
    rdi = v4241;

    // 0x141d7d56e: mov rax, qword ptr [rbp - 0x28]
    rax = v3117;

    // 0x141d7d572: mov rsi, rax
    rsi = v4249;

    // 0x141d7d575: xor rsi, r9
    rsi = t51;

    // 0x141d7d578: imul rsi, r9
    rsi = t52;

    // 0x141d7d57c: mov rcx, rsi
    rcx = v4260;

    // 0x141d7d57f: shr rcx, 0x3c
    rcx = t53;

    // 0x141d7d583: mov r8, rsi
    r8 = v4260;

    // 0x141d7d586: shr r8, 0x20
    r8 = t54;

    // 0x141d7d58a: shr r8, cl
    r8 = t55;

    // 0x141d7d58d: xor r8, rsi
    r8 = t56;

    // 0x141d7d59a: mov rbx, rax
    rbx = v4249;

    // 0x141d7d59d: mov r14, rax
    r14 = v4249;

    // 0x141d7d5a0: xor rbx, r11
    rbx = t57;

    // 0x141d7d5a3: imul rbx, r11
    rbx = t58;

    // 0x141d7d5a7: mov rcx, rbx
    rcx = v4309;

    // 0x141d7d5aa: shr rcx, 0x3c
    rcx = t59;

    // 0x141d7d5ae: mov rsi, rbx
    rsi = v4309;

    // 0x141d7d5b1: shr rsi, 0x20
    rsi = t60;

    // 0x141d7d5b5: shr rsi, cl
    rsi = t61;

    // 0x141d7d5b8: imul r8, r9
    r8 = t62;

    // 0x141d7d5bc: xor rsi, rbx
    rsi = t63;

    // 0x141d7d5bf: imul rsi, r11
    rsi = t64;

    // 0x141d7d5c3: xor r8, rsi
    r8 = t65;

    // 0x141d7d5d0: mov r11, rax
    r11 = v4249;

    // 0x141d7d5d3: xor r11, r9
    r11 = t66;

    // 0x141d7d5d6: imul r11, r9
    r11 = t67;

    // 0x141d7d5da: mov rcx, r11
    rcx = v4371;

    // 0x141d7d5dd: shr rcx, 0x3c
    rcx = t68;

    // 0x141d7d5e1: mov rbx, r11
    rbx = v4371;

    // 0x141d7d5e4: shr rbx, 0x20
    rbx = t69;

    // 0x141d7d5e8: shr rbx, cl
    rbx = t70;

    // 0x141d7d5f5: xor rcx, r8
    rcx = t71;

    // 0x141d7d5f8: xor rbx, r11
    rbx = t72;

    // 0x141d7d5fb: imul rbx, r9
    rbx = t73;

    // 0x141d7d5ff: xor rbx, rsi
    rbx = t74;

    // 0x141d7d60c: xor r8, rbx
    r8 = t75;

    // 0x141d7d60f: or r8, rcx
    r8 = t76;

    // 0x141d7d61c: mov r11, rax
    r11 = v4249;

    // 0x141d7d61f: xor r11, r9
    r11 = t77;

    // 0x141d7d622: imul r11, r9
    r11 = t78;

    // 0x141d7d626: mov rcx, r11
    rcx = v4454;

    // 0x141d7d629: shr rcx, 0x3c
    rcx = t79;

    // 0x141d7d62d: mov rbx, r11
    rbx = v4454;

    // 0x141d7d630: shr rbx, 0x20
    rbx = t80;

    // 0x141d7d634: shr rbx, cl
    rbx = t81;

    // 0x141d7d637: xor rbx, r11
    rbx = t82;

    // 0x141d7d63a: imul rbx, r9
    rbx = t83;

    // 0x141d7d63e: xor rbx, rsi
    rbx = t84;

    // 0x141d7d64b: xor rcx, rbx
    rcx = t85;

    // 0x141d7d659: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3039;

    // 0x141d7d677: sub r9, rdi
    r9 = t86;

    // 0x141d7d67a: add r9, 0x3f852
    r9 = t87;

    // 0x141d7d681: imul r9, rax
    r9 = v4566;

    // 0x141d7d689: or rcx, r8
    rcx = t88;

    // 0x141d7d691: sete al
    rax = t89;

    // 0x141d7d698: and eax, edx
    rax = t90;

    // 0x141d7d69a: mov r13, rax
    r13 = v4605;

    // 0x141d7d6ab: mov r8, r14
    r8 = v4300;

    // 0x141d7d6ae: xor r8, rax
    r8 = t91;

    // 0x141d7d6b1: imul r8, rax
    r8 = t92;

    // 0x141d7d6b5: mov rcx, r8
    rcx = v4636;

    // 0x141d7d6b8: shr rcx, 0x3c
    rcx = t93;

    // 0x141d7d6bc: mov rdx, r8
    rdx = v4636;

    // 0x141d7d6bf: shr rdx, 0x20
    rdx = t94;

    // 0x141d7d6c3: shr rdx, cl
    rdx = t95;

    // 0x141d7d6c6: xor rdx, r8
    rdx = t96;

    // 0x141d7d6c9: imul rdx, rax
    rdx = t97;

    // 0x141d7d6cd: xor rdx, rsi
    rdx = t98;

    // 0x141d7d6d7: add r9, rdi
    r9 = t99;

    // 0x141d7d6da: mov rax, rdx
    rax = v4676;

    // 0x141d7d6dd: sub rax, r9
    rax = t100;

    // 0x141d7d6ea: add rdi, rax
    rdi = t101;

    // 0x141d7d6f7: mov rdx, r14
    rdx = v4300;

    // 0x141d7d6fa: mov rax, r14
    rax = v4300;

    // 0x141d7d6fd: xor rax, r11
    rax = t102;

    // 0x141d7d700: imul rax, r11
    rax = t103;

    // 0x141d7d704: mov rcx, rax
    rcx = v4735;

    // 0x141d7d707: shr rcx, 0x3c
    rcx = t104;

    // 0x141d7d70b: mov rsi, rax
    rsi = v4735;

    // 0x141d7d70e: shr rsi, 0x20
    rsi = t105;

    // 0x141d7d712: shr rsi, cl
    rsi = t106;

    // 0x141d7d715: xor rsi, rax
    rsi = t107;

    // 0x141d7d722: xor r14, rbx
    r14 = t108;

    // 0x141d7d725: imul r14, rbx
    r14 = t109;

    // 0x141d7d729: mov rcx, r14
    rcx = v4780;

    // 0x141d7d72c: shr rcx, 0x3c
    rcx = t110;

    // 0x141d7d730: mov rax, r14
    rax = v4780;

    // 0x141d7d733: shr rax, 0x20
    rax = t111;

    // 0x141d7d737: shr rax, cl
    rax = t112;

    // 0x141d7d73a: imul rsi, r11
    rsi = t113;

    // 0x141d7d73e: xor rax, r14
    rax = t114;

    // 0x141d7d741: imul rax, rbx
    rax = t115;

    // 0x141d7d745: xor rsi, rax
    rsi = t116;

    // 0x141d7d752: mov rbx, rdx
    rbx = v4724;

    // 0x141d7d755: xor rbx, r11
    rbx = t117;

    // 0x141d7d758: imul rbx, r11
    rbx = t118;

    // 0x141d7d75c: mov rcx, rbx
    rcx = v4842;

    // 0x141d7d75f: shr rcx, 0x3c
    rcx = t119;

    // 0x141d7d763: mov r14, rbx
    r14 = v4842;

    // 0x141d7d766: shr r14, 0x20
    r14 = t120;

    // 0x141d7d76a: shr r14, cl
    r14 = t121;

    // 0x141d7d777: xor rcx, rsi
    rcx = t122;

    // 0x141d7d77a: xor r14, rbx
    r14 = t123;

    // 0x141d7d77d: imul r14, r11
    r14 = t124;

    // 0x141d7d781: xor r14, rax
    r14 = t125;

    // 0x141d7d78e: xor rsi, r14
    rsi = t126;

    // 0x141d7d791: or rsi, rcx
    rsi = t127;

    // 0x141d7d79e: mov rbx, rdx
    rbx = v4724;

    // 0x141d7d7a1: mov r15, rdx
    r15 = v4724;

    // 0x141d7d7a4: xor rbx, r11
    rbx = t128;

    // 0x141d7d7a7: imul rbx, r11
    rbx = t129;

    // 0x141d7d7ab: mov rcx, rbx
    rcx = v4927;

    // 0x141d7d7ae: shr rcx, 0x3c
    rcx = t130;

    // 0x141d7d7b2: mov r14, rbx
    r14 = v4927;

    // 0x141d7d7b5: shr r14, 0x20
    r14 = t131;

    // 0x141d7d7b9: shr r14, cl
    r14 = t132;

    // 0x141d7d7bc: xor r14, rbx
    r14 = t133;

    // 0x141d7d7bf: imul r14, r11
    r14 = t134;

    // 0x141d7d7c3: xor r14, rax
    r14 = t135;

    // 0x141d7d7d0: xor rcx, r14
    rcx = t136;

    // 0x141d7d7d3: imul rdi, r13
    rdi = t137;

    // 0x141d7d7db: mov r8, qword ptr [rbp - 0x18]
    r8 = v3262;

    // 0x141d7d7e2: mov r10, r12
    r10 = v2794;

    // 0x141d7d7ec: add r9, rdi
    r9 = t138;

    // 0x141d7d7f9: sub r13, r9
    r13 = t139;

    // 0x141d7d806: imul r13, rdx
    r13 = v5032;

    // 0x141d7d80c: or rcx, rsi
    rcx = t140;

    // 0x141d7d80f: sete dl
    rdx = t141;

    // 0x141d7d81c: mov r11, r15
    r11 = v4918;

    // 0x141d7d81f: xor r11, rsi
    r11 = t142;

    // 0x141d7d822: imul r11, rsi
    r11 = t143;

    // 0x141d7d826: mov rcx, r11
    rcx = v5084;

    // 0x141d7d829: shr rcx, 0x3c
    rcx = t144;

    // 0x141d7d82d: mov rdi, r11
    rdi = v5084;

    // 0x141d7d830: shr rdi, 0x20
    rdi = t145;

    // 0x141d7d834: shr rdi, cl
    rdi = t146;

    // 0x141d7d837: and edx, r8d
    rdx = t147;

    // 0x141d7d841: xor rdi, r11
    rdi = t148;

    // 0x141d7d844: imul rdi, rsi
    rdi = t149;

    // 0x141d7d848: xor rdi, rax
    rdi = t150;

    // 0x141d7d852: mov rax, rdi
    rax = v5143;

    // 0x141d7d855: sub rax, r9
    rax = t151;

    // 0x141d7d858: sub rax, r13
    rax = t152;

    // 0x141d7d865: add rdi, rax
    rdi = t153;

    // 0x141d7d868: imul rdi, rdx
    rdi = t154;

    // 0x141d7d86c: lea rax, [rdi + r13]
    rax = t155;

    // 0x141d7d874: add rax, r9
    rax = t156;

    // 0x141d7d881: sub r15, rax
    r15 = t157;

    // 0x141d7d88e: mov r8, qword ptr [rbp - 0x98]
    r8 = v3549;

    // 0x141d7d895: mov rbx, r8
    rbx = v5226;

    // 0x141d7d89f: mov rcx, rbx
    rcx = v5237;

    // 0x141d7d8a6: mov rdx, rbx
    rdx = v5237;

    // 0x141d7d8bd: mov r14, r8
    r14 = v5226;

    // 0x141d7d8c7: mov rcx, r14
    rcx = v5284;

    // 0x141d7d8ce: mov r12, r14
    r12 = v5284;

    // 0x141d7d8e3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2827;

    // 0x141d7d916: mov r14, r8
    r14 = v5226;

    // 0x141d7d920: mov rcx, r14
    rcx = v5393;

    // 0x141d7d927: mov r12, r14
    r12 = v5393;

    // 0x141d7d95b: mov r14, r8
    r14 = v5226;

    // 0x141d7d965: mov rcx, r14
    rcx = v5477;

    // 0x141d7d96c: mov r12, r14
    r12 = v5477;

    // 0x141d7d99a: mov rsi, rax
    rsi = v5545;

    // 0x141d7d9b2: mov rcx, r8
    rcx = v5574;

    // 0x141d7d9b9: mov rax, r8
    rax = v5574;

    // 0x141d7d9d4: mov rcx, rax
    rcx = v5614;

    // 0x141d7d9d7: sub rcx, r9
    rcx = t158;

    // 0x141d7d9da: sub rcx, r13
    rcx = t159;

    // 0x141d7d9dd: sub rcx, rdi
    rcx = t160;

    // 0x141d7d9e0: sub rcx, r15
    rcx = v5650;

    // 0x141d7d9ed: add rax, rcx
    rax = t161;

    // 0x141d7d9f0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3065;

    // 0x141d7d9f7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4245;

    // 0x141d7d9fe: add rcx, rdx
    rcx = t162;

    // 0x141d7da05: mov r9, qword ptr [rbp - 0x38]
    r9 = v4574;

    // 0x141d7da09: add r9, rcx
    r9 = t163;

    // 0x141d7da0c: add r9, qword ptr [rbp - 0x48]
    r9 = t164;

    // 0x141d7da10: add r9, qword ptr [rbp - 0x40]
    r9 = t165;

    // 0x141d7da14: add r9, r15
    r9 = v5717;

    // 0x141d7da1b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2794;

    // 0x141d7da27: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3451;

    // 0x141d7da3b: add r9, rcx
    r9 = t166;

    // 0x141d7da3e: add r9, rax
    r9 = v5767;

    // 0x141d7da45: mov r15, qword ptr [rbp - 0x58]
    r15 = v3078;

    // 0x141d7da49: mov rax, r15
    rax = v5794;

    // 0x141d7da4c: sub rax, rdx
    rax = t167;

    // 0x141d7da61: or rcx, qword ptr [rbp - 0xc8]
    rcx = v3240;

    // 0x141d7da6c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4605;

    // 0x141d7da70: or rsi, rcx
    rsi = v5855;

    // 0x141d7da77: imul rax, rsi
    rax = t168;

    // 0x141d7da7b: add rax, rdx
    rax = t169;

    // 0x141d7da83: mov r12, qword ptr [rbp - 0x28]
    r12 = v3117;

    // 0x141d7da87: mov esi, r12d
    rsi = t170;

    // 0x141d7da8a: and esi, ebx
    rsi = t171;

    // 0x141d7da92: mov ecx, r12d
    rcx = t172;

    // 0x141d7da95: and ecx, r11d
    rcx = t173;

    // 0x141d7da98: add ecx, ecx
    rcx = t174;

    // 0x141d7da9a: add r11d, r12d
    r11 = t175;

    // 0x141d7da9d: and r11d, ebx
    r11 = t176;

    // 0x141d7daa0: neg ecx
    rcx = t177;

    // 0x141d7daa2: lea r10d, [r12 + rcx]
    r10 = t178;

    // 0x141d7daa6: add r10d, 0x2afefc
    r10 = t179;

    // 0x141d7daad: and r10d, ebx
    r10 = t180;

    // 0x141d7dab0: mov rcx, r12
    rcx = v5889;

    // 0x141d7dab3: shr rcx, 0x17
    rcx = t181;

    // 0x141d7dab7: mov edx, ecx
    rdx = t182;

    // 0x141d7dab9: and edx, ebx
    rdx = t183;

    // 0x141d7dabb: mov r8, r12
    r8 = v5889;

    // 0x141d7dabe: shr r8, 0x16
    r8 = t184;

    // 0x141d7dac2: and r8d, 0x66691e
    r8 = t185;

    // 0x141d7dacf: seta r9b
    r9 = t186;

    // 0x141d7dad6: adc ecx, 0x33348f
    rcx = t187;

    // 0x141d7dadc: mov esi, ecx
    rsi = t187;

    // 0x141d7dade: sub esi, r8d
    rsi = t188;

    // 0x141d7dae1: sub esi, r9d
    rsi = t189;

    // 0x141d7dae4: mov r11d, esi
    r11 = t189;

    // 0x141d7dae7: shl rsi, 0x17
    rsi = t190;

    // 0x141d7daeb: or rsi, r10
    rsi = t191;

    // 0x141d7daee: and r11d, ebx
    r11 = t192;

    // 0x141d7daf1: and ecx, ebx
    rcx = t193;

    // 0x141d7daf3: mov r10, r12
    r10 = v5889;

    // 0x141d7daf6: shr r10, 0x2e
    r10 = t194;

    // 0x141d7dafa: mov rbx, r12
    rbx = v5889;

    // 0x141d7dafd: shr rbx, 0x2d
    rbx = t195;

    // 0x141d7db01: and ebx, 0x3f790
    rbx = t196;

    // 0x141d7db07: or r8d, r9d
    r8 = t197;

    // 0x141d7db0a: neg r8d
    r8 = t198;

    // 0x141d7db17: sete r14b
    r14 = t199;

    // 0x141d7db1b: and r14d, r9d
    r14 = t200;

    // 0x141d7db24: seta r8b
    r8 = t201;

    // 0x141d7db28: or r8d, r14d
    r8 = t202;

    // 0x141d7db2b: or r8d, ebx
    r8 = t203;

    // 0x141d7db30: adc r10d, 0
    r10 = t204;

    // 0x141d7db34: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3670;

    // 0x141d7db38: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3854;

    // 0x141d7db3f: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4130;

    // 0x141d7db4a: sub r10d, r8d
    r10 = t205;

    // 0x141d7db57: and rcx, rsi
    rcx = t206;

    // 0x141d7db5a: add r10d, 0x1fbc8
    r10 = t207;

    // 0x141d7db61: shl r10, 0x2e
    r10 = t208;

    // 0x141d7db65: or rcx, r10
    rcx = t209;

    // 0x141d7db72: imul rdx, r15
    rdx = t210;

    // 0x141d7db76: sub rcx, rax
    rcx = t211;

    // 0x141d7db79: mov r11, qword ptr [rbp - 0x90]
    r11 = v5040;

    // 0x141d7db80: imul rcx, r11
    rcx = v6274;

    // 0x141d7db84: sub rdx, rax
    rdx = t212;

    // 0x141d7db87: sub rdx, rcx
    rdx = t213;

    // 0x141d7db97: sub rsi, rax
    rsi = t214;

    // 0x141d7db9a: add rax, rcx
    rax = t215;

    // 0x141d7db9d: sub rsi, rcx
    rsi = t216;

    // 0x141d7dba0: mov r13, qword ptr [rbp - 0x88]
    r13 = v5114;

    // 0x141d7dba7: imul rdx, r13
    rdx = t217;

    // 0x141d7dbab: add rax, rdx
    rax = t218;

    // 0x141d7dbae: sub rsi, rdx
    rsi = t219;

    // 0x141d7dbbb: add rcx, rsi
    rcx = t220;

    // 0x141d7dbbe: mov r14, qword ptr [rbp - 0x78]
    r14 = v5339;

    // 0x141d7dbc6: add rcx, rax
    rcx = v6343;

    // 0x141d7dbd3: sub rax, rcx
    rax = t221;

    // 0x141d7dbdb: add rax, rcx
    rax = v6375;

    // 0x141d7dbe7: mov ecx, r12d
    rcx = t222;

    // 0x141d7dbea: and ecx, eax
    rcx = t223;

    // 0x141d7dbec: add ecx, ecx
    rcx = t224;

    // 0x141d7dbee: lea ebx, [r12 + rax]
    rbx = t225;

    // 0x141d7dbf7: and ebx, edi
    rbx = t226;

    // 0x141d7dbf9: neg ecx
    rcx = t227;

    // 0x141d7dbfb: lea r8d, [r12 + rcx]
    r8 = t228;

    // 0x141d7dbff: add r8d, 0x11db07e5
    r8 = t229;

    // 0x141d7dc06: and r8d, edi
    r8 = t230;

    // 0x141d7dc09: mov rsi, r12
    rsi = v5889;

    // 0x141d7dc0c: shr rsi, 0x1e
    rsi = t231;

    // 0x141d7dc10: mov rcx, r12
    rcx = v5889;

    // 0x141d7dc13: shr rcx, 0x1d
    rcx = t232;

    // 0x141d7dc17: and ecx, 0x2da499a2
    rcx = t233;

    // 0x141d7dc21: setb dl
    rdx = t234;

    // 0x141d7dc29: seta al
    rax = t235;

    // 0x141d7dc2c: add esi, edx
    rsi = t236;

    // 0x141d7dc34: lea r15d, [rsi + r9]
    r15 = t237;

    // 0x141d7dc38: mov ebx, r15d
    rbx = t237;

    // 0x141d7dc3b: sub r15d, ecx
    r15 = t238;

    // 0x141d7dc3e: sub r15d, eax
    r15 = t239;

    // 0x141d7dc41: mov r10d, r15d
    r10 = t239;

    // 0x141d7dc44: shl r15, 0x1e
    r15 = t240;

    // 0x141d7dc48: or r15, r8
    r15 = t241;

    // 0x141d7dc4b: and ebx, edi
    rbx = t242;

    // 0x141d7dc4d: and r10d, edi
    r10 = t243;

    // 0x141d7dc50: mov r8, r12
    r8 = v5889;

    // 0x141d7dc53: shr r8, 0x3c
    r8 = t244;

    // 0x141d7dc57: shr r12, 0x3b
    r12 = t245;

    // 0x141d7dc5b: and r12b, 0xe
    r12 = t246;

    // 0x141d7dc62: setb r9b
    r9 = t247;

    // 0x141d7dc6c: sete sil
    rsi = t248;

    // 0x141d7dc70: and dl, sil
    rdx = t249;

    // 0x141d7dc73: or dl, r9b
    rdx = t250;

    // 0x141d7dc79: seta bl
    rbx = t251;

    // 0x141d7dc7c: or ecx, eax
    rcx = t252;

    // 0x141d7dc7e: neg ecx
    rcx = t253;

    // 0x141d7dc86: sete cl
    rcx = t254;

    // 0x141d7dc89: and al, cl
    rax = t255;

    // 0x141d7dc8b: or al, bl
    rax = t256;

    // 0x141d7dc8d: or al, r12b
    rax = t257;

    // 0x141d7dc90: add dl, r8b
    rdx = t258;

    // 0x141d7dc93: not al
    rax = t259;

    // 0x141d7dc95: add dl, al
    rdx = t260;

    // 0x141d7dc97: movzx eax, dl
    rax = t261;

    // 0x141d7dc9a: shl rax, 0x3c
    rax = t262;

    // 0x141d7dca8: and r15, rcx
    r15 = t263;

    // 0x141d7dcab: or r15, rax
    r15 = t264;

    // 0x141d7dcb2: mov rax, qword ptr [rbp - 0x30]
    rax = v5837;

    // 0x141d7dcb6: or rax, r11
    rax = v6282;

    // 0x141d7dcb9: or rax, qword ptr [rbp - 0x10]
    rax = t265;

    // 0x141d7dcbd: mov rdx, rax
    rdx = v6784;

    // 0x141d7dcce: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3091;

    // 0x141d7dcd5: imul rax, rcx
    rax = t266;

    // 0x141d7dcd9: sub rcx, r15
    rcx = t267;

    // 0x141d7dcdc: imul rcx, rdx
    rcx = t268;

    // 0x141d7dce0: add rcx, r15
    rcx = t269;

    // 0x141d7dce3: sub rax, rcx
    rax = t270;

    // 0x141d7dce6: mov rsi, r13
    rsi = v6337;

    // 0x141d7dce9: imul rax, r13
    rax = t271;

    // 0x141d7dced: add rax, rcx
    rax = t272;

    // 0x141d7dcfe: sub rcx, rax
    rcx = t273;

    // 0x141d7dd0b: add rdx, rcx
    rdx = t274;

    // 0x141d7dd12: lea rcx, [rax + rdx]
    rcx = v6846;

    // 0x141d7dd16: neg rax
    rax = t275;

    // 0x141d7dd19: sub rax, rdx
    rax = v6887;

    // 0x141d7dd26: add r12, rax
    r12 = t276;

    // 0x141d7dd29: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5545;

    // 0x141d7dd31: add r12, rcx
    r12 = v6885;

    // 0x141d7dd34: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3451;

    // 0x141d7dd3e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3104;

    // 0x141d7dd42: or eax, ecx
    rax = t277;

    // 0x141d7dd44: lea r8d, [rcx + r13]
    r8 = t278;

    // 0x141d7dd48: mov rdi, rcx
    rdi = v6931;

    // 0x141d7dd4b: mov ebx, r8d
    rbx = t278;

    // 0x141d7dd4e: sub r8d, eax
    r8 = t279;

    // 0x141d7dd51: mov rax, qword ptr [rbp - 0xe0]
    rax = v5806;

    // 0x141d7dd5f: mov ecx, esi
    rcx = t147;

    // 0x141d7dd61: and ecx, r11d
    rcx = t280;

    // 0x141d7dd6b: or ecx, edx
    rcx = t280;

    // 0x141d7dd7b: mov rax, qword ptr [rbp - 0x80]
    rax = v2829;

    // 0x141d7dd83: imul r15, rcx
    r15 = t281;

    // 0x141d7dd87: add r15, rax
    r15 = t282;

    // 0x141d7dd8a: mov ecx, edi
    rcx = t283;

    // 0x141d7dd91: and ecx, eax
    rcx = t284;

    // 0x141d7dd93: and ebx, eax
    rbx = t285;

    // 0x141d7dd95: and r8d, eax
    r8 = t286;

    // 0x141d7dd9d: mov rsi, r13
    rsi = v6927;

    // 0x141d7dda4: mov rax, rdi
    rax = v6944;

    // 0x141d7dda7: shr rax, 0x1e
    rax = t287;

    // 0x141d7ddab: mov r11d, eax
    r11 = t288;

    // 0x141d7ddae: and r11d, edx
    r11 = t289;

    // 0x141d7ddb7: lea edi, [rsi + rax]
    rdi = t290;

    // 0x141d7ddba: or eax, esi
    rax = t291;

    // 0x141d7ddc0: seta dl
    rdx = t292;

    // 0x141d7ddc8: seta cl
    rcx = t293;

    // 0x141d7ddcb: add edi, edx
    rdi = t294;

    // 0x141d7ddcd: mov ebx, edi
    rbx = t294;

    // 0x141d7ddcf: and ebx, r9d
    rbx = t295;

    // 0x141d7ddd2: sub edi, eax
    rdi = t296;

    // 0x141d7ddd4: sub edi, ecx
    rdi = t297;

    // 0x141d7ddd6: mov r9d, edi
    r9 = t297;

    // 0x141d7dddf: and r9d, r10d
    r9 = t298;

    // 0x141d7dde2: shl rdi, 0x1e
    rdi = t299;

    // 0x141d7dde6: or rdi, r8
    rdi = t300;

    // 0x141d7dded: mov r8, qword ptr [rbp - 0x20]
    r8 = v3104;

    // 0x141d7ddf1: shr r8, 0x3c
    r8 = t301;

    // 0x141d7ddf8: or r10b, r8b
    r10 = t302;

    // 0x141d7ddfe: seta r11b
    r11 = t303;

    // 0x141d7de02: add esi, edx
    rsi = t304;

    // 0x141d7de0a: sete sil
    rsi = t305;

    // 0x141d7de0e: and dl, sil
    rdx = t306;

    // 0x141d7de11: or dl, r11b
    rdx = t307;

    // 0x141d7de17: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2792;

    // 0x141d7de1e: mov r9, qword ptr [rbp - 0x38]
    r9 = v5775;

    // 0x141d7de25: mov r9, qword ptr [rbp - 0x58]
    r9 = v6397;

    // 0x141d7de38: mov r12, rsi
    r12 = v7270;

    // 0x141d7de3b: seta bl
    rbx = t308;

    // 0x141d7de3e: add eax, ecx
    rax = t309;

    // 0x141d7de40: neg eax
    rax = t310;

    // 0x141d7de47: sete al
    rax = t311;

    // 0x141d7de4a: add r13b, r8b
    r13 = t312;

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
    rax = v7469;

    // 0x141d7dea6: or rax, qword ptr [rbp - 0x78]
    rax = v5339;

    // 0x141d7deae: add rcx, rdx
    rcx = v7459;

    // 0x141d7deb9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3145;

    // 0x141d7ded8: or r14, rsi
    r14 = v6980;

    // 0x141d7dedb: imul r14, rdx
    r14 = v7523;

    // 0x141d7deee: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3240;

    // 0x141d7def5: or cl, byte ptr [rbp - 1]
    rcx = t328;

    // 0x141d7def8: movzx ecx, cl
    rcx = t329;

    // 0x141d7defb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5837;

    // 0x141d7df01: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3197;

    // 0x141d7df08: mov rdx, r11
    rdx = v7583;

    // 0x141d7df0b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3549;

    // 0x141d7df12: sub rdx, rcx
    rdx = t330;

    // 0x141d7df15: imul rdx, qword ptr [rbp - 0x40]
    rdx = t331;

    // 0x141d7df1a: add rdx, rcx
    rdx = t332;

    // 0x141d7df27: mov r15, qword ptr [rbp - 0x110]
    r15 = v4527;

    // 0x141d7df2e: imul rsi, r15
    rsi = v7609;

    // 0x141d7df3c: imul r15, rcx
    r15 = v7617;

    // 0x141d7df40: mov r10, qword ptr [rbp - 0x20]
    r10 = v3104;

    // 0x141d7df44: sub r10, rdx
    r10 = t333;

    // 0x141d7df47: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5040;

    // 0x141d7df4e: imul r10, rcx
    r10 = v7625;

    // 0x141d7df66: imul rdi, qword ptr [rbp - 0x10]
    rdi = t334;

    // 0x141d7df6f: sub r15, rdi
    r15 = t335;

    // 0x141d7df7c: add r8, r15
    r8 = t336;

    // 0x141d7df7f: imul r8, rcx
    r8 = v7682;

    // 0x141d7df83: mov r14, r13
    r14 = v7424;

    // 0x141d7df86: or rcx, r13
    rcx = t337;

    // 0x141d7df89: or rcx, rbx
    rcx = v7696;

    // 0x141d7df8c: or rcx, rax
    rcx = v7703;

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
    rcx = v7424;

    // 0x141d7dfdf: or rcx, rax
    rcx = v7792;

    // 0x141d7dfe8: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3184;

    // 0x141d7dfef: sub r9, rax
    r9 = v7808;

    // 0x141d7dff2: imul rcx, r9
    rcx = t344;

    // 0x141d7dff6: add rcx, rax
    rcx = v7818;

    // 0x141d7e00b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2794;

    // 0x141d7e012: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2829;

    // 0x141d7e016: mov rcx, rdi
    rcx = v7852;

    // 0x141d7e019: sub rcx, rdx
    rcx = t345;

    // 0x141d7e01c: add rcx, rax
    rcx = t346;

    // 0x141d7e029: imul r11, rax
    r11 = t347;

    // 0x141d7e02d: sub r11, rdx
    r11 = t348;

    // 0x141d7e030: sub r11, r10
    r11 = t349;

    // 0x141d7e033: imul r11, r13
    r11 = t350;

    // 0x141d7e037: sub rcx, r10
    rcx = t351;

    // 0x141d7e03a: sub rcx, r11
    rcx = t352;

    // 0x141d7e047: add r9, rcx
    r9 = t353;

    // 0x141d7e04a: mov rcx, rdi
    rcx = v7852;

    // 0x141d7e051: sub rcx, rdx
    rcx = t354;

    // 0x141d7e054: lea rax, [rdx + r10]
    rax = t355;

    // 0x141d7e058: sub rcx, r10
    rcx = t356;

    // 0x141d7e05b: add rax, r11
    rax = t357;

    // 0x141d7e05e: sub rcx, r11
    rcx = t358;

    // 0x141d7e061: mov r13, qword ptr [rbp - 0x78]
    r13 = v5339;

    // 0x141d7e069: add rax, r9
    rax = v7948;

    // 0x141d7e06c: sub rcx, r9
    rcx = v7956;

    // 0x141d7e06f: mov rdx, rcx
    rdx = v7978;

    // 0x141d7e07c: add rcx, rdx
    rcx = t359;

    // 0x141d7e07f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5545;

    // 0x141d7e087: add rcx, rax
    rcx = v7970;

    // 0x141d7e09f: mov rax, qword ptr [rbp - 0x118]
    rax = v4676;

    // 0x141d7e0a6: add rax, qword ptr [rbp - 0xd0]
    rax = t360;

    // 0x141d7e0ad: sub rax, r9
    rax = t361;

    // 0x141d7e0ba: add rcx, rax
    rcx = t362;

    // 0x141d7e0bd: imul rcx, qword ptr [rbp - 0x10]
    rcx = t363;

    // 0x141d7e0c2: mov rax, qword ptr [rbp - 0x140]
    rax = v3756;

    // 0x141d7e0c9: sub rax, qword ptr [rbp - 0xb0]
    rax = t364;

    // 0x141d7e0da: add rdx, qword ptr [rbp - 0x108]
    rdx = t365;

    // 0x141d7e0e1: add rdx, rax
    rdx = t366;

    // 0x141d7e0e4: imul rdx, r14
    rdx = t367;

    // 0x141d7e0e8: sub rax, rdx
    rax = t368;

    // 0x141d7e0f5: add r10, rax
    r10 = t369;

    // 0x141d7e0f8: add r10, qword ptr [rbp - 0x100]
    r10 = t370;

    // 0x141d7e0ff: sub r15, r8
    r15 = t371;

    // 0x141d7e10c: lea rax, [r15 + rbx]
    rax = t372;

    // 0x141d7e110: imul rax, r14
    rax = t373;

    // 0x141d7e114: sub r15, rax
    r15 = t374;

    // 0x141d7e121: add r11, r15
    r11 = t375;

    // 0x141d7e128: sub r15, r11
    r15 = v8138;

    // 0x141d7e12b: add r15, rbx
    r15 = t376;

    // 0x141d7e136: or rdi, r14
    rdi = v7694;

    // 0x141d7e139: add rcx, r9
    rcx = t377;

    // 0x141d7e146: sub r9, rcx
    r9 = t378;

    // 0x141d7e149: imul r9, rdi
    r9 = t379;

    // 0x141d7e157: add rbx, rcx
    rbx = t380;

    // 0x141d7e15a: add rbx, r9
    rbx = t381;

    // 0x141d7e165: mov r9, qword ptr [rbp - 0x148]
    r9 = v3130;

    // 0x141d7e16c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5680;

    // 0x141d7e170: add rcx, r9
    rcx = t382;

    // 0x141d7e173: add rcx, rdx
    rcx = t383;

    // 0x141d7e176: mov rdx, rcx
    rdx = v8254;

    // 0x141d7e183: add rcx, rdx
    rcx = t384;

    // 0x141d7e186: add rcx, r10
    rcx = v8266;

    // 0x141d7e194: add rsi, qword ptr [rbp - 0x20]
    rsi = t385;

    // 0x141d7e198: add rsi, r8
    rsi = t386;

    // 0x141d7e19b: add rsi, rax
    rsi = t387;

    // 0x141d7e19e: add rsi, r11
    rsi = v8317;

    // 0x141d7e1a1: add rsi, r15
    rsi = v8325;

    // 0x141d7e1ae: add rax, rsi
    rax = t388;

    // 0x141d7e1b1: add rax, qword ptr [rbp - 0x38]
    rax = t389;

    // 0x141d7e1bc: pop rbp
    rbp = v2057;

    // 0x14048f1b5: mov rsp, r12
    rsp = v7320;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7285;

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
    r9 = v7484;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7542;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7733;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7764;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7822;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8004;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000f31a: mov rax, rcx
    rax = v8385;

    // 0x14000f31d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000f327: mov r9, rcx
    r9 = v8385;

    // 0x14000f32a: imul r9, r8
    r9 = t390;

    // 0x14000f32e: mov r10, r9
    r10 = v8501;

    // 0x14000f331: shr r10, 0x20
    r10 = t391;

    // 0x14000f335: mov rcx, r9
    rcx = v8501;

    // 0x14000f338: shr rcx, 0x3c
    rcx = t392;

    // 0x14000f33c: shr r10, cl
    r10 = t393;

    // 0x14000f33f: xor r10, r9
    r10 = t394;

    // 0x14000f342: imul r10, r8
    r10 = t395;

    // 0x14000f346: xor r10, rax
    r10 = t396;

    // 0x14000f349: mov bl, byte ptr [rdx + 8]
    rbx = t397;

    // 0x14000f34c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000f35f: imul rdx, r10
    rdx = t398;

    // 0x14000f36d: xor rcx, rax
    rcx = t399;

    // 0x14000f370: xor rcx, rdx
    rcx = t400;

    // 0x14000f37d: imul rax, r10
    rax = t401;

    // 0x14000f388: sub rdx, rax
    rdx = t402;

    // 0x14000f38b: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t403;
    *(uint8_t*)0x7fff001fee4e = t404;
    *(uint8_t*)0x7fff001fee4d = t405;
    *(uint8_t*)0x7fff001fee4c = t406;
    *(uint8_t*)0x7fff001fee4b = t407;
    *(uint8_t*)0x7fff001fee4a = t408;
    *(uint8_t*)0x7fff001fee49 = t409;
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
    *(uint8_t*)0x7fff001fee77 = t410;
    *(uint8_t*)0x7fff001fee76 = t411;
    *(uint8_t*)0x7fff001fee75 = t412;
    *(uint8_t*)0x7fff001fee74 = t413;
    *(uint8_t*)0x7fff001fee73 = t414;
    *(uint8_t*)0x7fff001fee72 = t415;
    *(uint8_t*)0x7fff001fee71 = t416;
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
    *(uint8_t*)0x7fff001fee97 = t417;
    *(uint8_t*)0x7fff001fee96 = t418;
    *(uint8_t*)0x7fff001fee95 = t419;
    *(uint8_t*)0x7fff001fee94 = t420;
    *(uint8_t*)0x7fff001fee93 = t421;
    *(uint8_t*)0x7fff001fee92 = t422;
    *(uint8_t*)0x7fff001fee91 = t423;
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
    *(uint8_t*)0x7fff001feecf = t424;
    *(uint8_t*)0x7fff001feece = t425;
    *(uint8_t*)0x7fff001feecd = t426;
    *(uint8_t*)0x7fff001feecc = t427;
    *(uint8_t*)0x7fff001feecb = t428;
    *(uint8_t*)0x7fff001feeca = t429;
    *(uint8_t*)0x7fff001feec9 = t430;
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
    *(uint8_t*)0x7fff001fee27 = t431;
    *(uint8_t*)0x7fff001fee26 = t432;
    *(uint8_t*)0x7fff001fee25 = t433;
    *(uint8_t*)0x7fff001fee24 = t434;
    *(uint8_t*)0x7fff001fee23 = t435;
    *(uint8_t*)0x7fff001fee22 = t436;
    *(uint8_t*)0x7fff001fee21 = t437;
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
    *(uint8_t*)0x7fff001fef2f = t438;
    *(uint8_t*)0x7fff001fef2e = t439;
    *(uint8_t*)0x7fff001fef2d = t440;
    *(uint8_t*)0x7fff001fef2c = t441;
    *(uint8_t*)0x7fff001fef2b = t442;
    *(uint8_t*)0x7fff001fef2a = t443;
    *(uint8_t*)0x7fff001fef29 = t444;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t445;
    *(uint8_t*)0x7fff001fef3e = t446;
    *(uint8_t*)0x7fff001fef3d = t447;
    *(uint8_t*)0x7fff001fef3c = t448;
    *(uint8_t*)0x7fff001fef3b = t449;
    *(uint8_t*)0x7fff001fef3a = t450;
    *(uint8_t*)0x7fff001fef39 = t451;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t452;
    *(uint8_t*)0x7fff001fef46 = t453;
    *(uint8_t*)0x7fff001fef45 = t454;
    *(uint8_t*)0x7fff001fef44 = t455;
    *(uint8_t*)0x7fff001fef43 = t456;
    *(uint8_t*)0x7fff001fef42 = t457;
    *(uint8_t*)0x7fff001fef41 = t458;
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
    *(uint8_t*)0x7fff001fef67 = t459;
    *(uint8_t*)0x7fff001fef66 = t460;
    *(uint8_t*)0x7fff001fef65 = t461;
    *(uint8_t*)0x7fff001fef64 = t462;
    *(uint8_t*)0x7fff001fef63 = t463;
    *(uint8_t*)0x7fff001fef62 = t464;
    *(uint8_t*)0x7fff001fef61 = t465;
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
    *(uint8_t*)0x7fff001fef97 = t466;
    *(uint8_t*)0x7fff001fef96 = t467;
    *(uint8_t*)0x7fff001fef95 = t468;
    *(uint8_t*)0x7fff001fef94 = t469;
    *(uint8_t*)0x7fff001fef93 = t470;
    *(uint8_t*)0x7fff001fef92 = t471;
    *(uint8_t*)0x7fff001fef91 = t472;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t473;
    *(uint8_t*)0x7fff001fef9e = t474;
    *(uint8_t*)0x7fff001fef9d = t475;
    *(uint8_t*)0x7fff001fef9c = t476;
    *(uint8_t*)0x7fff001fef9b = t477;
    *(uint8_t*)0x7fff001fef9a = t478;
    *(uint8_t*)0x7fff001fef99 = t479;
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
    *(uint8_t*)0x7fff001fefb7 = t480;
    *(uint8_t*)0x7fff001fefb6 = t481;
    *(uint8_t*)0x7fff001fefb5 = t482;
    *(uint8_t*)0x7fff001fefb4 = t483;
    *(uint8_t*)0x7fff001fefb3 = t484;
    *(uint8_t*)0x7fff001fefb2 = t485;
    *(uint8_t*)0x7fff001fefb1 = t486;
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

    // 0x1403abfd2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418abbaf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418abbc0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d7d059: push rbp
    *(uint8_t*)0x7fff001fee37 = t459;
    *(uint8_t*)0x7fff001fee36 = t460;
    *(uint8_t*)0x7fff001fee35 = t461;
    *(uint8_t*)0x7fff001fee34 = t462;
    *(uint8_t*)0x7fff001fee33 = t463;
    *(uint8_t*)0x7fff001fee32 = t464;
    *(uint8_t*)0x7fff001fee31 = t465;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d7d079: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf5c1b6558947cded;

    // 0x141d7d08d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf5c1b6558947cdee;

    // 0x141d7d0d6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x79;
    *(uint8_t*)0x7fff001fecfe = 0x56;
    *(uint8_t*)0x7fff001fecfd = 0x9e;
    *(uint8_t*)0x7fff001fecfc = 0x92;
    *(uint8_t*)0x7fff001fecfb = 0x99;
    *(uint8_t*)0x7fff001fecfa = 0x84;
    *(uint8_t*)0x7fff001fecf9 = 0x7b;
    *(uint64_t*)0x7fff001fecf8 = v2876;

    // 0x141d7d0f0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x6a;
    *(uint8_t*)0x7fff001fed06 = 0x85;
    *(uint8_t*)0x7fff001fed05 = 0xe0;
    *(uint8_t*)0x7fff001fed04 = 0x11;
    *(uint8_t*)0x7fff001fed03 = 0x6e;
    *(uint8_t*)0x7fff001fed02 = 0xd3;
    *(uint8_t*)0x7fff001fed01 = 0xa7;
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
    *(bytes<0>*)<sym> = 0xcfab9bf33415593;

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
    *(bytes<0>*)<sym> = 0xcfab9bf33415594;

    // 0x141d7d155: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x5ddadfc41365179e;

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
    *(uint8_t*)0x7fff001feddf = t487;
    *(uint8_t*)0x7fff001fedde = t488;
    *(uint8_t*)0x7fff001feddd = t489;
    *(uint8_t*)0x7fff001feddc = t490;
    *(uint8_t*)0x7fff001feddb = t491;
    *(uint8_t*)0x7fff001fedda = t492;
    *(uint8_t*)0x7fff001fedd9 = t493;
    *(uint64_t*)0x7fff001fedd8 = v3078;

    // 0x141d7d17f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t494;
    *(uint8_t*)0x7fff001fed16 = t495;
    *(uint8_t*)0x7fff001fed15 = t496;
    *(uint8_t*)0x7fff001fed14 = t497;
    *(uint8_t*)0x7fff001fed13 = t498;
    *(uint8_t*)0x7fff001fed12 = t499;
    *(uint8_t*)0x7fff001fed11 = t500;
    *(uint64_t*)0x7fff001fed10 = v3091;

    // 0x141d7d18a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t501;
    *(uint8_t*)0x7fff001fee16 = t502;
    *(uint8_t*)0x7fff001fee15 = t503;
    *(uint8_t*)0x7fff001fee14 = t504;
    *(uint8_t*)0x7fff001fee13 = t505;
    *(uint8_t*)0x7fff001fee12 = t506;
    *(uint8_t*)0x7fff001fee11 = t507;
    *(uint64_t*)0x7fff001fee10 = v3104;

    // 0x141d7d195: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t508;
    *(uint8_t*)0x7fff001fee0e = t509;
    *(uint8_t*)0x7fff001fee0d = t510;
    *(uint8_t*)0x7fff001fee0c = t511;
    *(uint8_t*)0x7fff001fee0b = t512;
    *(uint8_t*)0x7fff001fee0a = t513;
    *(uint8_t*)0x7fff001fee09 = t514;
    *(uint64_t*)0x7fff001fee08 = v3117;

    // 0x141d7d1a7: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t515;
    *(uint8_t*)0x7fff001fed0e = t516;
    *(uint8_t*)0x7fff001fed0d = t517;
    *(uint8_t*)0x7fff001fed0c = t518;
    *(uint8_t*)0x7fff001fed0b = t519;
    *(uint8_t*)0x7fff001fed0a = t520;
    *(uint8_t*)0x7fff001fed09 = t521;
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
    *(uint8_t*)0x7fff001fece7 = t522;
    *(uint8_t*)0x7fff001fece6 = t523;
    *(uint8_t*)0x7fff001fece5 = t524;
    *(uint8_t*)0x7fff001fece4 = t525;
    *(uint8_t*)0x7fff001fece3 = t526;
    *(uint8_t*)0x7fff001fece2 = t527;
    *(uint8_t*)0x7fff001fece1 = t528;
    *(uint64_t*)0x7fff001fece0 = v3158;

    // 0x141d7d1d1: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t529;
    *(uint8_t*)0x7fff001fecde = t530;
    *(uint8_t*)0x7fff001fecdd = t531;
    *(uint8_t*)0x7fff001fecdc = t532;
    *(uint8_t*)0x7fff001fecdb = t533;
    *(uint8_t*)0x7fff001fecda = t534;
    *(uint8_t*)0x7fff001fecd9 = t535;
    *(uint64_t*)0x7fff001fecd8 = v3171;

    // 0x141d7d1df: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t536;
    *(uint8_t*)0x7fff001fed7e = t537;
    *(uint8_t*)0x7fff001fed7d = t538;
    *(uint8_t*)0x7fff001fed7c = t539;
    *(uint8_t*)0x7fff001fed7b = t540;
    *(uint8_t*)0x7fff001fed7a = t541;
    *(uint8_t*)0x7fff001fed79 = t542;
    *(uint64_t*)0x7fff001fed78 = v3184;

    // 0x141d7d1ed: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t543;
    *(uint8_t*)0x7fff001fed8e = t544;
    *(uint8_t*)0x7fff001fed8d = t545;
    *(uint8_t*)0x7fff001fed8c = t546;
    *(uint8_t*)0x7fff001fed8b = t547;
    *(uint8_t*)0x7fff001fed8a = t548;
    *(uint8_t*)0x7fff001fed89 = t549;
    *(uint64_t*)0x7fff001fed88 = v3197;

    // 0x141d7d1fb: mov qword ptr [r8 + rcx], rbx
    *(uint8_t*)0x7fff001fed5f = 0x6a;
    *(uint8_t*)0x7fff001fed5e = 0x85;
    *(uint8_t*)0x7fff001fed5d = 0xe0;
    *(uint8_t*)0x7fff001fed5c = 0x11;
    *(uint64_t*)0x7fff001fed58 = v2912;

    // 0x141d7d20c: cmp r12, r8
    *(bytes<0>*)<sym> = 0x5ddadfc41365179d;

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
    *(uint8_t*)0x7fff001fed5b = 0xbb;
    *(uint8_t*)0x7fff001fed5a = 0x4;
    *(uint8_t*)0x7fff001fed59 = 0xb9;
    *(uint32_t*)0x7fff001fed58 = 0xbb04b9d8;

    // 0x141d7d2d3: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x6a;
    *(uint8_t*)0x7fff001fed96 = 0x85;
    *(uint8_t*)0x7fff001fed95 = 0xe0;
    *(uint8_t*)0x7fff001fed94 = 0x11;
    *(uint8_t*)0x7fff001fed93 = 0xbb;
    *(uint8_t*)0x7fff001fed92 = 0x4;
    *(uint8_t*)0x7fff001fed91 = 0xb9;
    *(uint64_t*)0x7fff001fed90 = v3451;

    // 0x141d7d31f: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x6a;
    *(uint8_t*)0x7fff001fed9e = 0x85;
    *(uint8_t*)0x7fff001fed9d = 0xe0;
    *(uint8_t*)0x7fff001fed9c = 0x11;
    *(uint8_t*)0x7fff001fed9b = 0xbb;
    *(uint8_t*)0x7fff001fed9a = 0x4;
    *(uint8_t*)0x7fff001fed99 = 0xb9;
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
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0xf3;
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
    *(bytes<0>*)<sym> = t550;

    // 0x141d7d55b: and ecx, ebx
    *(bytes<0>*)<sym> = t551;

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
    *(uint8_t*)0x7fff001fed87 = t552;
    *(uint8_t*)0x7fff001fed86 = t553;
    *(uint8_t*)0x7fff001fed85 = t554;
    *(uint8_t*)0x7fff001fed84 = t555;
    *(uint8_t*)0x7fff001fed83 = t556;
    *(uint8_t*)0x7fff001fed82 = t557;
    *(uint8_t*)0x7fff001fed81 = t558;
    *(uint64_t*)0x7fff001fed80 = v4245;

    // 0x141d7d685: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t559;
    *(uint8_t*)0x7fff001fedfe = t560;
    *(uint8_t*)0x7fff001fedfd = t561;
    *(uint8_t*)0x7fff001fedfc = t562;
    *(uint8_t*)0x7fff001fedfb = t563;
    *(uint8_t*)0x7fff001fedfa = t564;
    *(uint8_t*)0x7fff001fedf9 = t565;
    *(uint64_t*)0x7fff001fedf8 = v4574;

    // 0x141d7d694: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t566;
    *(uint8_t*)0x7fff001fee2f = t566;

    // 0x141d7d698: and eax, edx
    *(bytes<0>*)<sym> = t567;

    // 0x141d7d69d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t568;
    *(uint8_t*)0x7fff001fee26 = t569;
    *(uint8_t*)0x7fff001fee25 = t570;
    *(uint8_t*)0x7fff001fee24 = t571;
    *(uint8_t*)0x7fff001fee23 = t572;
    *(uint8_t*)0x7fff001fee22 = t573;
    *(uint8_t*)0x7fff001fee21 = t574;
    *(uint64_t*)0x7fff001fee20 = v4605;

    // 0x141d7d6d0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t575;
    *(uint8_t*)0x7fff001fed1e = t576;
    *(uint8_t*)0x7fff001fed1d = t577;
    *(uint8_t*)0x7fff001fed1c = t578;
    *(uint8_t*)0x7fff001fed1b = t579;
    *(uint8_t*)0x7fff001fed1a = t580;
    *(uint8_t*)0x7fff001fed19 = t581;
    *(uint64_t*)0x7fff001fed18 = v4676;

    // 0x141d7d7d7: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t582;
    *(uint8_t*)0x7fff001fedee = t583;
    *(uint8_t*)0x7fff001feded = t584;
    *(uint8_t*)0x7fff001fedec = t585;
    *(uint8_t*)0x7fff001fedeb = t586;
    *(uint8_t*)0x7fff001fedea = t587;
    *(uint8_t*)0x7fff001fede9 = t588;
    *(uint64_t*)0x7fff001fede8 = v4983;

    // 0x141d7d7e5: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0xb1;
    *(uint8_t*)0x7fff001fedc6 = 0x15;
    *(uint8_t*)0x7fff001fedc5 = 0xe;
    *(uint8_t*)0x7fff001fedc4 = 0xa;
    *(uint8_t*)0x7fff001fedc3 = 0x83;
    *(uint8_t*)0x7fff001fedc2 = 0x51;
    *(uint8_t*)0x7fff001fedc1 = 0x10;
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
    *(bytes<0>*)<sym> = t589;

    // 0x141d7d83a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t590;
    *(uint8_t*)0x7fff001fedae = t591;
    *(uint8_t*)0x7fff001fedad = t592;
    *(uint8_t*)0x7fff001fedac = t593;
    *(uint8_t*)0x7fff001fedab = t594;
    *(uint8_t*)0x7fff001fedaa = t595;
    *(uint8_t*)0x7fff001feda9 = t596;
    *(uint64_t*)0x7fff001feda8 = v5114;

    // 0x141d7d84b: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t597;
    *(uint8_t*)0x7fff001fed2e = t598;
    *(uint8_t*)0x7fff001fed2d = t599;
    *(uint8_t*)0x7fff001fed2c = t600;
    *(uint8_t*)0x7fff001fed2b = t601;
    *(uint8_t*)0x7fff001fed2a = t602;
    *(uint8_t*)0x7fff001fed29 = t603;
    *(uint64_t*)0x7fff001fed28 = v5143;

    // 0x141d7d870: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t604;
    *(uint8_t*)0x7fff001fedf6 = t605;
    *(uint8_t*)0x7fff001fedf5 = t606;
    *(uint8_t*)0x7fff001fedf4 = t607;
    *(uint8_t*)0x7fff001fedf3 = t608;
    *(uint8_t*)0x7fff001fedf2 = t609;
    *(uint8_t*)0x7fff001fedf1 = t610;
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
    *(bytes<0>*)<sym> = 0x2e8fc6cd8893e136;

    // 0x141d7d94a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5fb385fbbd24b331;

    // 0x141d7d98a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x550de55826019ccd;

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
    *(uint8_t*)0x7fff001fed37 = 0xd4;
    *(uint8_t*)0x7fff001fed36 = 0xf0;
    *(uint8_t*)0x7fff001fed35 = 0x32;
    *(uint8_t*)0x7fff001fed34 = 0x6e;
    *(uint8_t*)0x7fff001fed33 = 0x9;
    *(uint8_t*)0x7fff001fed32 = 0xf4;
    *(uint8_t*)0x7fff001fed31 = 0x83;
    *(uint64_t*)0x7fff001fed30 = v5614;

    // 0x141d7da01: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t611;
    *(uint8_t*)0x7fff001fedd6 = t612;
    *(uint8_t*)0x7fff001fedd5 = t613;
    *(uint8_t*)0x7fff001fedd4 = t614;
    *(uint8_t*)0x7fff001fedd3 = t615;
    *(uint8_t*)0x7fff001fedd2 = t616;
    *(uint8_t*)0x7fff001fedd1 = t617;
    *(uint64_t*)0x7fff001fedd0 = v5680;

    // 0x141d7da41: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t618;
    *(uint8_t*)0x7fff001fedfe = t619;
    *(uint8_t*)0x7fff001fedfd = t620;
    *(uint8_t*)0x7fff001fedfc = t621;
    *(uint8_t*)0x7fff001fedfb = t622;
    *(uint8_t*)0x7fff001fedfa = t623;
    *(uint8_t*)0x7fff001fedf9 = t624;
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
    *(uint8_t*)0x7fff001fedf7 = t625;
    *(uint8_t*)0x7fff001fedf6 = t626;
    *(uint8_t*)0x7fff001fedf5 = t627;
    *(uint8_t*)0x7fff001fedf4 = t628;
    *(uint8_t*)0x7fff001fedf3 = t572;
    *(uint8_t*)0x7fff001fedf2 = t573;
    *(uint8_t*)0x7fff001fedf1 = t574;
    *(uint64_t*)0x7fff001fedf0 = v5857;

    // 0x141d7da87: mov esi, r12d
    *(bytes<0>*)<sym> = t629;

    // 0x141d7da8a: and esi, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x141d7da92: mov ecx, r12d
    *(bytes<0>*)<sym> = t629;

    // 0x141d7da95: and ecx, r11d
    *(bytes<0>*)<sym> = t631;

    // 0x141d7da98: add ecx, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x141d7da9a: add r11d, r12d
    *(bytes<0>*)<sym> = t633;

    // 0x141d7da9d: and r11d, ebx
    *(bytes<0>*)<sym> = t634;

    // 0x141d7daa0: neg ecx
    *(bytes<0>*)<sym> = t635;

    // 0x141d7daa2: lea r10d, [r12 + rcx]
    *(bytes<0>*)<sym> = t636;

    // 0x141d7daa6: add r10d, 0x2afefc
    *(bytes<0>*)<sym> = t637;

    // 0x141d7daad: and r10d, ebx
    *(bytes<0>*)<sym> = t638;

    // 0x141d7dab7: mov edx, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x141d7dab9: and edx, ebx
    *(bytes<0>*)<sym> = t640;

    // 0x141d7dac2: and r8d, 0x66691e
    *(bytes<0>*)<sym> = t641;

    // 0x141d7dacc: cmp r10d, r11d
    *(bytes<0>*)<sym> = t642;

    // 0x141d7dad3: cmp r11d, esi
    *(bytes<0>*)<sym> = t643;

    // 0x141d7dad6: adc ecx, 0x33348f
    *(bytes<0>*)<sym> = t644;

    // 0x141d7dade: sub esi, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x141d7dae1: sub esi, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x141d7daee: and r11d, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x141d7daf1: and ecx, ebx
    *(bytes<0>*)<sym> = t648;

    // 0x141d7db01: and ebx, 0x3f790
    *(bytes<0>*)<sym> = t649;

    // 0x141d7db07: or r8d, r9d
    *(bytes<0>*)<sym> = t650;

    // 0x141d7db0a: neg r8d
    *(bytes<0>*)<sym> = t651;

    // 0x141d7db10: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t652;

    // 0x141d7db1b: and r14d, r9d
    *(bytes<0>*)<sym> = t653;

    // 0x141d7db21: cmp r11d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x141d7db28: or r8d, r14d
    *(bytes<0>*)<sym> = t655;

    // 0x141d7db2b: or r8d, ebx
    *(bytes<0>*)<sym> = t656;

    // 0x141d7db2e: cmp ecx, edx
    *(bytes<0>*)<sym> = t657;

    // 0x141d7db30: adc r10d, 0
    *(bytes<0>*)<sym> = t658;

    // 0x141d7db46: mov qword ptr [r9 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xf3;
    *(uint64_t*)0x7fff001ff008 = v6212;

    // 0x141d7db4a: sub r10d, r8d
    *(bytes<0>*)<sym> = t659;

    // 0x141d7db5a: add r10d, 0x1fbc8
    *(bytes<0>*)<sym> = t660;

    // 0x141d7dbde: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t661;
    *(uint8_t*)0x7fff001fedde = t662;
    *(uint8_t*)0x7fff001feddd = t663;
    *(uint8_t*)0x7fff001feddc = t664;
    *(uint8_t*)0x7fff001feddb = t665;
    *(uint8_t*)0x7fff001fedda = t666;
    *(uint8_t*)0x7fff001fedd9 = t667;
    *(uint64_t*)0x7fff001fedd8 = v6397;

    // 0x141d7dbe7: mov ecx, r12d
    *(bytes<0>*)<sym> = t629;

    // 0x141d7dbea: and ecx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x141d7dbec: add ecx, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x141d7dbee: lea ebx, [r12 + rax]
    *(bytes<0>*)<sym> = t670;

    // 0x141d7dbf7: and ebx, edi
    *(bytes<0>*)<sym> = t671;

    // 0x141d7dbf9: neg ecx
    *(bytes<0>*)<sym> = t672;

    // 0x141d7dbfb: lea r8d, [r12 + rcx]
    *(bytes<0>*)<sym> = t673;

    // 0x141d7dbff: add r8d, 0x11db07e5
    *(bytes<0>*)<sym> = t674;

    // 0x141d7dc06: and r8d, edi
    *(bytes<0>*)<sym> = t675;

    // 0x141d7dc17: and ecx, 0x2da499a2
    *(bytes<0>*)<sym> = t676;

    // 0x141d7dc1f: cmp ebx, eax
    *(bytes<0>*)<sym> = t677;

    // 0x141d7dc26: cmp r8d, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x141d7dc2c: add esi, edx
    *(bytes<0>*)<sym> = t679;

    // 0x141d7dc34: lea r15d, [rsi + r9]
    *(bytes<0>*)<sym> = t680;

    // 0x141d7dc3b: sub r15d, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x141d7dc3e: sub r15d, eax
    *(bytes<0>*)<sym> = t682;

    // 0x141d7dc4b: and ebx, edi
    *(bytes<0>*)<sym> = t683;

    // 0x141d7dc4d: and r10d, edi
    *(bytes<0>*)<sym> = t684;

    // 0x141d7dc5f: cmp ebx, r9d
    *(bytes<0>*)<sym> = t685;

    // 0x141d7dc66: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t686;

    // 0x141d7dc76: cmp r10d, ebx
    *(bytes<0>*)<sym> = t687;

    // 0x141d7dc7c: or ecx, eax
    *(bytes<0>*)<sym> = t688;

    // 0x141d7dc7e: neg ecx
    *(bytes<0>*)<sym> = t689;

    // 0x141d7dc80: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t690;

    // 0x141d7dc97: movzx eax, dl
    *(bytes<0>*)<sym> = t691;
    *(bytes<0>*)<sym> = t692;

    // 0x141d7dcae: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t693;
    *(uint8_t*)0x7fff001fee0e = t694;
    *(uint8_t*)0x7fff001fee0d = t695;
    *(uint8_t*)0x7fff001fee0c = t696;
    *(uint8_t*)0x7fff001fee0b = t697;
    *(uint8_t*)0x7fff001fee0a = t698;
    *(uint8_t*)0x7fff001fee09 = t699;
    *(uint64_t*)0x7fff001fee08 = v6757;

    // 0x141d7dcc0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t700;
    *(uint8_t*)0x7fff001fede6 = t701;
    *(uint8_t*)0x7fff001fede5 = t702;
    *(uint8_t*)0x7fff001fede4 = t703;
    *(uint8_t*)0x7fff001fede3 = t704;
    *(uint8_t*)0x7fff001fede2 = t705;
    *(uint8_t*)0x7fff001fede1 = t706;
    *(uint64_t*)0x7fff001fede0 = v6784;

    // 0x141d7dd42: or eax, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x141d7dd44: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t708;

    // 0x141d7dd4e: sub r8d, eax
    *(bytes<0>*)<sym> = t709;

    // 0x141d7dd61: and ecx, r11d
    *(bytes<0>*)<sym> = t710;

    // 0x141d7dd6d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t711;
    *(uint8_t*)0x7fff001fedce = t712;
    *(uint8_t*)0x7fff001fedcd = t713;
    *(uint8_t*)0x7fff001fedcc = t714;
    *(uint8_t*)0x7fff001fedcb = t715;
    *(uint8_t*)0x7fff001fedca = t716;
    *(uint8_t*)0x7fff001fedc9 = t717;
    *(uint64_t*)0x7fff001fedc8 = v6987;

    // 0x141d7dd8a: mov ecx, edi
    *(bytes<0>*)<sym> = t718;

    // 0x141d7dd91: and ecx, eax
    *(bytes<0>*)<sym> = t719;

    // 0x141d7dd93: and ebx, eax
    *(bytes<0>*)<sym> = t720;

    // 0x141d7dd95: and r8d, eax
    *(bytes<0>*)<sym> = t721;

    // 0x141d7ddab: mov r11d, eax
    *(bytes<0>*)<sym> = t722;

    // 0x141d7ddae: and r11d, edx
    *(bytes<0>*)<sym> = t723;

    // 0x141d7ddb7: lea edi, [rsi + rax]
    *(bytes<0>*)<sym> = t724;

    // 0x141d7ddba: or eax, esi
    *(bytes<0>*)<sym> = t725;

    // 0x141d7ddbe: cmp ecx, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x141d7ddc5: cmp r8d, ebx
    *(bytes<0>*)<sym> = t727;

    // 0x141d7ddcb: add edi, edx
    *(bytes<0>*)<sym> = t728;

    // 0x141d7ddcf: and ebx, r9d
    *(bytes<0>*)<sym> = t729;

    // 0x141d7ddd2: sub edi, eax
    *(bytes<0>*)<sym> = t730;

    // 0x141d7ddd4: sub edi, ecx
    *(bytes<0>*)<sym> = t731;

    // 0x141d7dddf: and r9d, r10d
    *(bytes<0>*)<sym> = t732;

    // 0x141d7ddfb: cmp r11d, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x141d7de02: add esi, edx
    *(bytes<0>*)<sym> = t734;

    // 0x141d7de04: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t735;

    // 0x141d7de14: cmp r9d, ebx
    *(bytes<0>*)<sym> = t736;

    // 0x141d7de22: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fee47 = t737;
    *(uint8_t*)0x7fff001fee46 = t738;
    *(uint8_t*)0x7fff001fee45 = t739;
    *(uint8_t*)0x7fff001fee44 = t740;
    *(uint8_t*)0x7fff001fee43 = t741;
    *(uint8_t*)0x7fff001fee42 = t742;
    *(uint8_t*)0x7fff001fee41 = t743;
    *(uint64_t*)0x7fff001fee40 = v7272;

    // 0x141d7de29: mov qword ptr [rsi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t744;
    *(uint8_t*)0x7fff001fee4e = t745;
    *(uint8_t*)0x7fff001fee4d = t746;
    *(uint8_t*)0x7fff001fee4c = t747;
    *(uint8_t*)0x7fff001fee4b = t748;
    *(uint8_t*)0x7fff001fee4a = t749;
    *(uint8_t*)0x7fff001fee49 = t750;
    *(uint64_t*)0x7fff001fee48 = v7285;

    // 0x141d7de2d: mov qword ptr [rsi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t751;
    *(uint8_t*)0x7fff001fee76 = t752;
    *(uint8_t*)0x7fff001fee75 = t753;
    *(uint8_t*)0x7fff001fee74 = t754;
    *(uint8_t*)0x7fff001fee73 = t755;
    *(uint8_t*)0x7fff001fee72 = t756;
    *(uint8_t*)0x7fff001fee71 = t757;
    *(uint64_t*)0x7fff001fee70 = v6919;

    // 0x141d7de31: mov qword ptr [rsi + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t758;
    *(uint8_t*)0x7fff001feeee = t759;
    *(uint8_t*)0x7fff001feeed = t760;
    *(uint8_t*)0x7fff001feeec = t761;
    *(uint8_t*)0x7fff001feeeb = t762;
    *(uint8_t*)0x7fff001feeea = t763;
    *(uint8_t*)0x7fff001feee9 = t764;
    *(uint64_t*)0x7fff001feee8 = v7017;

    // 0x141d7de3e: add eax, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x141d7de40: neg eax
    *(bytes<0>*)<sym> = t766;

    // 0x141d7de42: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t767;

    // 0x141d7de67: movzx eax, r13b
    *(bytes<0>*)<sym> = t768;
    *(bytes<0>*)<sym> = t769;

    // 0x141d7deb1: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t770;
    *(uint8_t*)0x7fff001fef2e = t771;
    *(uint8_t*)0x7fff001fef2d = t772;
    *(uint8_t*)0x7fff001fef2c = t773;
    *(uint8_t*)0x7fff001fef2b = t774;
    *(uint8_t*)0x7fff001fef2a = t775;
    *(uint8_t*)0x7fff001fef29 = t776;
    *(uint64_t*)0x7fff001fef28 = v7484;

    // 0x141d7dee6: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7542;

    // 0x141d7def8: movzx ecx, cl
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t777;

    // 0x141d7df6b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t778;
    *(uint8_t*)0x7fff001fee16 = t779;
    *(uint8_t*)0x7fff001fee15 = t780;
    *(uint8_t*)0x7fff001fee14 = t781;
    *(uint8_t*)0x7fff001fee13 = t782;
    *(uint8_t*)0x7fff001fee12 = t783;
    *(uint8_t*)0x7fff001fee11 = t784;
    *(uint64_t*)0x7fff001fee10 = v7657;

    // 0x141d7dfa4: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t785;
    *(uint8_t*)0x7fff001fef46 = t786;
    *(uint8_t*)0x7fff001fef45 = t787;
    *(uint8_t*)0x7fff001fef44 = t788;
    *(uint8_t*)0x7fff001fef43 = t789;
    *(uint8_t*)0x7fff001fef42 = t790;
    *(uint8_t*)0x7fff001fef41 = t791;
    *(uint64_t*)0x7fff001fef40 = v7733;

    // 0x141d7dfc9: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t792;
    *(uint8_t*)0x7fff001fef66 = t793;
    *(uint8_t*)0x7fff001fef65 = t794;
    *(uint8_t*)0x7fff001fef64 = t795;
    *(uint8_t*)0x7fff001fef63 = t796;
    *(uint8_t*)0x7fff001fef62 = t797;
    *(uint8_t*)0x7fff001fef61 = t798;
    *(uint64_t*)0x7fff001fef60 = v7764;

    // 0x141d7dff9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t799;
    *(uint8_t*)0x7fff001fef9e = t800;
    *(uint8_t*)0x7fff001fef9d = t801;
    *(uint8_t*)0x7fff001fef9c = t802;
    *(uint8_t*)0x7fff001fef9b = t803;
    *(uint8_t*)0x7fff001fef9a = t804;
    *(uint8_t*)0x7fff001fef99 = t805;
    *(uint64_t*)0x7fff001fef98 = v7822;

    // 0x141d7e08a: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t806;
    *(uint8_t*)0x7fff001fefb6 = t807;
    *(uint8_t*)0x7fff001fefb5 = t808;
    *(uint8_t*)0x7fff001fefb4 = t809;
    *(uint8_t*)0x7fff001fefb3 = t810;
    *(uint8_t*)0x7fff001fefb2 = t811;
    *(uint8_t*)0x7fff001fefb1 = t812;
    *(uint64_t*)0x7fff001fefb0 = v8004;

    // 0x141d7e15d: mov qword ptr [r12 + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = t813;
    *(uint8_t*)0x7fff001fefde = t814;
    *(uint8_t*)0x7fff001fefdd = t815;
    *(uint8_t*)0x7fff001fefdc = t816;
    *(uint8_t*)0x7fff001fefdb = t817;
    *(uint8_t*)0x7fff001fefda = t818;
    *(uint8_t*)0x7fff001fefd9 = t819;
    *(uint64_t*)0x7fff001fefd8 = v8223;

    // 0x141d7e189: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t820;
    *(uint8_t*)0x7fff001fefe6 = t821;
    *(uint8_t*)0x7fff001fefe5 = t822;
    *(uint8_t*)0x7fff001fefe4 = t823;
    *(uint8_t*)0x7fff001fefe3 = t824;
    *(uint8_t*)0x7fff001fefe2 = t825;
    *(uint8_t*)0x7fff001fefe1 = t826;
    *(uint64_t*)0x7fff001fefe0 = v8274;

    // 0x14048f1b8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x14048f1bd;

    // 0x14048f1c5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x14048f1c9;

    // 0x14000f314: push rsi
    *(uint8_t*)0x7fff001feff7 = t827;
    *(uint8_t*)0x7fff001feff6 = t828;
    *(uint8_t*)0x7fff001feff5 = t829;
    *(uint8_t*)0x7fff001feff4 = t830;
    *(uint8_t*)0x7fff001feff3 = t831;
    *(uint8_t*)0x7fff001feff2 = t832;
    *(uint8_t*)0x7fff001feff1 = t833;
    *(uint64_t*)0x7fff001feff0 = v8405;

    // 0x14000f315: push rbx
    *(uint8_t*)0x7fff001fefef = t834;
    *(uint8_t*)0x7fff001fefee = t835;
    *(uint8_t*)0x7fff001fefed = t836;
    *(uint8_t*)0x7fff001fefec = t837;
    *(uint8_t*)0x7fff001fefeb = t838;
    *(uint8_t*)0x7fff001fefea = t839;
    *(uint8_t*)0x7fff001fefe9 = t840;
    *(uint64_t*)0x7fff001fefe8 = v8435;

    // 0x14000f38b: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xf3;
    *(uint64_t*)0x7fff001fefb8 = 0x14000f38d;

    // 0x573d6e20204f704c: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t841;
    *(uint8_t*)0xc28ea48139768d25 = t841;

    // 0x573d6e20204f704e: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t842;
    *(uint8_t*)0xc28ea48139768d25 = t842;

    // 0x573d6e20204f7050: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t843;
    *(uint8_t*)0xc28ea48139768d25 = t843;

    // 0x573d6e20204f7052: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t844;
    *(uint8_t*)0xc28ea48139768d25 = t844;

    // 0x573d6e20204f7054: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t845;
    *(uint8_t*)0xc28ea48139768d25 = t845;

    // 0x573d6e20204f7056: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t846;
    *(uint8_t*)0xc28ea48139768d25 = t846;

    // 0x573d6e20204f7058: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t847;
    *(uint8_t*)0xc28ea48139768d25 = t847;

    // 0x573d6e20204f705a: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t848;
    *(uint8_t*)0xc28ea48139768d25 = t848;

    // 0x573d6e20204f705c: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t849;
    *(uint8_t*)0xc28ea48139768d25 = t849;

    // 0x573d6e20204f705e: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t850;
    *(uint8_t*)0xc28ea48139768d25 = t850;

    // 0x573d6e20204f7060: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t851;
    *(uint8_t*)0xc28ea48139768d25 = t851;

    // 0x573d6e20204f7062: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t852;
    *(uint8_t*)0xc28ea48139768d25 = t852;

    // 0x573d6e20204f7064: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t853;
    *(uint8_t*)0xc28ea48139768d25 = t853;

    // 0x573d6e20204f7066: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t854;
    *(uint8_t*)0xc28ea48139768d25 = t854;

    // 0x573d6e20204f7068: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t855;
    *(uint8_t*)0xc28ea48139768d25 = t855;

    // 0x573d6e20204f706a: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t856;
    *(uint8_t*)0xc28ea48139768d25 = t856;

    // 0x573d6e20204f706c: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t857;
    *(uint8_t*)0xc28ea48139768d25 = t857;

    // 0x573d6e20204f706e: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t858;
    *(uint8_t*)0xc28ea48139768d25 = t858;

    // 0x573d6e20204f7070: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t859;
    *(uint8_t*)0xc28ea48139768d25 = t859;

    // 0x573d6e20204f7072: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t860;
    *(uint8_t*)0xc28ea48139768d25 = t860;

    // 0x573d6e20204f7074: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t861;
    *(uint8_t*)0xc28ea48139768d25 = t861;

    // 0x573d6e20204f7076: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t862;
    *(uint8_t*)0xc28ea48139768d25 = t862;

    // 0x573d6e20204f7078: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t863;
    *(uint8_t*)0xc28ea48139768d25 = t863;

    // 0x573d6e20204f707a: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t864;
    *(uint8_t*)0xc28ea48139768d25 = t864;

    // 0x573d6e20204f707c: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t865;
    *(uint8_t*)0xc28ea48139768d25 = t865;

    // 0x573d6e20204f707e: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t866;
    *(uint8_t*)0xc28ea48139768d25 = t866;

    // 0x573d6e20204f7080: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t867;
    *(uint8_t*)0xc28ea48139768d25 = t867;

    // 0x573d6e20204f7082: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t868;
    *(uint8_t*)0xc28ea48139768d25 = t868;

    // 0x573d6e20204f7084: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t869;
    *(uint8_t*)0xc28ea48139768d25 = t869;

    // 0x573d6e20204f7086: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t870;
    *(uint8_t*)0xc28ea48139768d25 = t870;

    // 0x573d6e20204f7088: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t871;
    *(uint8_t*)0xc28ea48139768d25 = t871;

    // 0x573d6e20204f708a: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t872;
    *(uint8_t*)0xc28ea48139768d25 = t872;

    // 0x573d6e20204f708c: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t873;
    *(uint8_t*)0xc28ea48139768d25 = t873;

    // 0x573d6e20204f708e: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t874;
    *(uint8_t*)0xc28ea48139768d25 = t874;

    // 0x573d6e20204f7090: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t875;
    *(uint8_t*)0xc28ea48139768d25 = t875;

    // 0x573d6e20204f7092: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t876;
    *(uint8_t*)0xc28ea48139768d25 = t876;

    // 0x573d6e20204f7094: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t877;
    *(uint8_t*)0xc28ea48139768d25 = t877;

    // 0x573d6e20204f7096: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t878;
    *(uint8_t*)0xc28ea48139768d25 = t878;

    // 0x573d6e20204f7098: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t879;
    *(uint8_t*)0xc28ea48139768d25 = t879;

    // 0x573d6e20204f709a: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t880;
    *(uint8_t*)0xc28ea48139768d25 = t880;

    // 0x573d6e20204f709c: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t881;
    *(uint8_t*)0xc28ea48139768d25 = t881;

    // 0x573d6e20204f709e: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t882;
    *(uint8_t*)0xc28ea48139768d25 = t882;

    // 0x573d6e20204f70a0: add byte ptr [rax], al
    *(uint8_t*)0xc28ea48139768d25 = t883;
    *(uint8_t*)0xc28ea48139768d25 = t883;
```
