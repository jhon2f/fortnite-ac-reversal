# Devirtualized pseudocode — chain driver_140414796

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140414796` |
| seed | `0x5aaa9a275c6d193d` |
| insns_emulated | `1715` |
| expected_insns | `1551` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1545 |
| raw mem_writes | 1528 |
| stmts after lifting | 3064 |
| constant-only writes before fold | 1679 |
| constant-only writes after fold  | 1679 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 1108 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3326)
    t2 = zext<?>(v3329)
    t3 = concat(0x0, extract<7:0>(v3329))
    t4 = concat(0x5645, (0x2b * zext<16>(extract<7:0>(v3329))))
    t5 = concat(extract<63:8>(v3380), (extract<7:0>((0x2b * zext<16>(extract<7:0>(v3329)))) + extract<7:0>(v3329)))
    t6 = zext<?>(v3415)
    t7 = zext<?>(v3422)
    t8 = zext<?>(v3430)
    t9 = zext<?>(v3433)
   t10 = zext<?>(v3470)
   t11 = zext<?>(v3486)
   t12 = concat(0x0, (((~(v3503) & ~(v3507)) == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3513)
   t14 = zext<?>(v3516)
   t15 = zext<?>(v3547)
   t16 = concat(extract<63:8>(v2053), ((v3555 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3577)
   t18 = zext<?>(v3617)
   t19 = zext<?>(v3626)
   t20 = concat(extract<63:8>(v3627), ((((~(v3503) & ~(v3507)) == 1) ? 0x1 : 0x0) & ((v3555 == 1) ? 0x1 : 0x0)))
   t21 = concat(extract<63:8>(v3627), (((((~(v3503) & ~(v3507)) == 1) ? 0x1 : 0x0) & ((v3555 == 1) ? 0x1 : 0x0)) | (((~(v3526) & ~(v3530)) == 1) ? 0x1 : 0x0)))
   t22 = concat(0x0, (((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3725)
   t24 = zext<?>(v3747)
   t25 = zext<?>(v3755)
   t26 = zext<?>(v3764)
   t27 = concat(extract<63:8>(v3748), 0x0)
   t28 = concat(extract<63:8>(v3748), (((~(v3810) & ~(v3814)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3818)
   t30 = zext<?>(v3827)
   t31 = concat(0x0, ((v3841 == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, ((((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0) & ((v3841 == 1) ? 0x1 : 0x0)))
   t33 = concat(0x0, (((((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0) & ((v3841 == 1) ? 0x1 : 0x0)) | (((~(v3810) & ~(v3814)) == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, (zext<16>((((((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0) & ((v3841 == 1) ? 0x1 : 0x0)) | (((~(v3810) & ~(v3814)) == 1) ? 0x1 : 0x0))) * 0x2b))
   t35 = zext<?>(v3875)
   t36 = zext<?>(v3885)
   t37 = zext<?>(v3893)
   t38 = zext<?>(v3901)
   t39 = zext<?>(v3928)
   t40 = zext<?>(v3937)
   t41 = concat(extract<63:8>(v3886), (((~(v3947) & ~(v3951)) == 1) ? 0x1 : 0x0))
   t42 = concat(extract<63:8>(v3926), ((v3960 == 1) ? 0x1 : 0x0))
   t43 = concat(extract<63:8>(v3627), ((((((~(v3503) & ~(v3507)) == 1) ? 0x1 : 0x0) & ((v3555 == 1) ? 0x1 : 0x0)) | (((~(v3526) & ~(v3530)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((0x2b * zext<16>(extract<7:0>(v3329)))) + extract<7:0>(v3329))))
   t44 = concat(extract<63:8>(v3627), (((((((~(v3503) & ~(v3507)) == 1) ? 0x1 : 0x0) & ((v3555 == 1) ? 0x1 : 0x0)) | (((~(v3526) & ~(v3530)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((0x2b * zext<16>(extract<7:0>(v3329)))) + extract<7:0>(v3329))) + extract<7:0>((zext<16>((((((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0) & ((v3841 == 1) ? 0x1 : 0x0)) | (((~(v3810) & ~(v3814)) == 1) ? 0x1 : 0x0))) * 0x2b))))
   t45 = concat(0x0, (((~(v3947) & ~(v3951)) == 1) ? 0x1 : 0x0))
   t46 = concat(extract<63:8>(v3423), (extract<7:0>(v3422) + (((((((~(v3503) & ~(v3507)) == 1) ? 0x1 : 0x0) & ((v3555 == 1) ? 0x1 : 0x0)) | (((~(v3526) & ~(v3530)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((0x2b * zext<16>(extract<7:0>(v3329)))) + extract<7:0>(v3329))) + extract<7:0>((zext<16>((((((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0) & ((v3841 == 1) ? 0x1 : 0x0)) | (((~(v3810) & ~(v3814)) == 1) ? 0x1 : 0x0))) * 0x2b)))))
   t47 = concat(extract<63:8>(v3423), ((extract<7:0>(v3422) + (((((((~(v3503) & ~(v3507)) == 1) ? 0x1 : 0x0) & ((v3555 == 1) ? 0x1 : 0x0)) | (((~(v3526) & ~(v3530)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((0x2b * zext<16>(extract<7:0>(v3329)))) + extract<7:0>(v3329))) + extract<7:0>((zext<16>((((((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0) & ((v3841 == 1) ? 0x1 : 0x0)) | (((~(v3810) & ~(v3814)) == 1) ? 0x1 : 0x0))) * 0x2b)))) + (((~(v3947) & ~(v3951)) == 1) ? 0x1 : 0x0)))
   t48 = zext<?>(v4023)
   t49 = concat(extract<63:8>(v3423), (((extract<7:0>(v3422) + (((((((~(v3503) & ~(v3507)) == 1) ? 0x1 : 0x0) & ((v3555 == 1) ? 0x1 : 0x0)) | (((~(v3526) & ~(v3530)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((0x2b * zext<16>(extract<7:0>(v3329)))) + extract<7:0>(v3329))) + extract<7:0>((zext<16>((((((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0) & ((v3841 == 1) ? 0x1 : 0x0)) | (((~(v3810) & ~(v3814)) == 1) ? 0x1 : 0x0))) * 0x2b)))) + (((~(v3947) & ~(v3951)) == 1) ? 0x1 : 0x0)) >> 0x7))
   t50 = zext<?>(v4035)
   t51 = zext<?>(v4038)
   t52 = concat(extract<63:8>(v3627), ((((((((~(v3503) & ~(v3507)) == 1) ? 0x1 : 0x0) & ((v3555 == 1) ? 0x1 : 0x0)) | (((~(v3526) & ~(v3530)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((0x2b * zext<16>(extract<7:0>(v3329)))) + extract<7:0>(v3329))) + extract<7:0>((zext<16>((((((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0) & ((v3841 == 1) ? 0x1 : 0x0)) | (((~(v3810) & ~(v3814)) == 1) ? 0x1 : 0x0))) * 0x2b))) >> 0x7))
   t53 = concat(extract<63:8>(v4039), (extract<7:0>(v4038) ^ ((((((((~(v3503) & ~(v3507)) == 1) ? 0x1 : 0x0) & ((v3555 == 1) ? 0x1 : 0x0)) | (((~(v3526) & ~(v3530)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((0x2b * zext<16>(extract<7:0>(v3329)))) + extract<7:0>(v3329))) + extract<7:0>((zext<16>((((((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0) & ((v3841 == 1) ? 0x1 : 0x0)) | (((~(v3810) & ~(v3814)) == 1) ? 0x1 : 0x0))) * 0x2b))) >> 0x7)))
   t54 = zext<?>(v4060)
   t55 = zext<?>(v4084)
   t56 = zext<?>(v4092)
   t57 = zext<?>(v4100)
   t58 = zext<?>(v4110)
   t59 = zext<?>(v4118)
   t60 = (v4128 ^ v4126)
   t61 = (v4130 * v4126)
   t62 = (v4141 >> 0x3c)
   t63 = (v4150 >> 0x20)
   t64 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t65 = (v4159 ^ v4137)
   t66 = (v4175 ^ v4173)
   t67 = (v4177 * v4173)
   t68 = (v4188 >> 0x3c)
   t69 = (v4197 >> 0x20)
   t70 = (v4199 >> (zext<64>(extract<7:0>(v4190)) & 0x3f))
   t71 = (v4166 * v4126)
   t72 = (v4206 ^ v4184)
   t73 = (v4217 * v4173)
   t74 = (v4224 ^ v4213)
   t75 = (v4237 ^ v4235)
   t76 = (v4239 * v4235)
   t77 = (v4250 >> 0x3c)
   t78 = (v4259 >> 0x20)
   t79 = (v4261 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
   t80 = (v4275 ^ v4228)
   t81 = (v4268 ^ v4246)
   t82 = (v4284 * v4235)
   t83 = (v4291 ^ v4213)
   t84 = (v4302 ^ v4295)
   t85 = (v4304 | v4277)
   t86 = (v4119 ^ v4318)
   t87 = (v4320 * v4318)
   t88 = (v4331 >> 0x3c)
   t89 = (v4340 >> 0x20)
   t90 = (v4342 >> (zext<64>(extract<7:0>(v4333)) & 0x3f))
   t91 = (v4349 ^ v4327)
   t92 = (v4356 * v4318)
   t93 = (v4363 ^ v4213)
   t94 = (v4374 ^ v4367)
   t95 = (v4376 | v4311)
   t96 = concat(extract<63:8>(v4327), ((v4388 == 0) ? 0x1 : 0x0))
   t97 = (v4421 ^ v4419)
   t98 = (v4423 * v4419)
   t99 = (v4434 >> 0x3c)
  t100 = (v4443 >> 0x20)
  t101 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
  t102 = (v4452 ^ v4430)
  t103 = (v4468 ^ v4466)
  t104 = (v4470 * v4466)
  t105 = (v4481 >> 0x3c)
  t106 = (v4490 >> 0x20)
  t107 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
  t108 = (v4459 * v4419)
  t109 = (v4499 ^ v4477)
  t110 = (v4510 * v4466)
  t111 = zext<?>(v4529)
  t112 = (v4517 ^ v4506)
  t113 = (v4565 ^ v4558)
  t114 = concat(0x0, ((v4579 == 0) ? 0x1 : 0x0))
  t115 = (v4596 ^ v4594)
  t116 = (v4598 * v4594)
  t117 = (v4609 >> 0x3c)
  t118 = (v4618 >> 0x20)
  t119 = (v4620 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
  t120 = (v4627 ^ v4605)
  t121 = (v4634 * v4594)
  t122 = (v4641 ^ v4506)
  t123 = (v4652 ^ v4645)
  t124 = concat(0x0, ((v4666 == 0) ? 0x1 : 0x0))
  t125 = (v4661 | v4574)
  t126 = concat(extract<63:8>(v4574), ((v4686 == 1) ? 0x1 : 0x0))
  t127 = (v4692 ^ v4690)
  t128 = (v4694 * v4690)
  t129 = (v4705 >> 0x3c)
  t130 = (v4714 >> 0x20)
  t131 = (v4716 >> (zext<64>(extract<7:0>(v4707)) & 0x3f))
  t132 = (v4723 ^ v4701)
  t133 = (v4730 * v4690)
  t134 = (v4737 ^ v4506)
  t135 = concat(0x0, ((v4779 == 0) ? 0x1 : 0x0))
  t136 = concat(0x0, ((v4779 == 1) ? 0x1 : 0x0))
  t137 = (v4417 ^ v4798)
  t138 = (v4800 * v4798)
  t139 = (v4811 >> 0x3c)
  t140 = (v4820 >> 0x20)
  t141 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
  t142 = (v4829 ^ v4807)
  t143 = (v4856 * v4798)
  t144 = (v4863 ^ v4506)
  t145 = (v4894 + v4886)
  t146 = (v4947 ^ v4945)
  t147 = (v4949 * v4945)
  t148 = (v4960 >> 0x3c)
  t149 = (v4969 >> 0x20)
  t150 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
  t151 = (v4978 ^ v4956)
  t152 = (v4985 * v4945)
  t153 = (v4998 ^ v4996)
  t154 = (v5000 * v4996)
  t155 = (v5011 >> 0x3c)
  t156 = (v5020 >> 0x20)
  t157 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
  t158 = (v5029 ^ v5007)
  t159 = (v5036 * v4996)
  t160 = (v5043 ^ v4992)
  t161 = (v5056 ^ v5054)
  t162 = (v5058 * v5054)
  t163 = (v5069 >> 0x3c)
  t164 = (v5078 >> 0x20)
  t165 = (v5080 >> (zext<64>(extract<7:0>(v5071)) & 0x3f))
  t166 = (v5094 ^ v5047)
  t167 = (v5087 ^ v5065)
  t168 = (v5103 * v5054)
  t169 = (v5110 ^ v4992)
  t170 = (v5121 ^ v5114)
  t171 = (v5123 | v5096)
  t172 = concat(extract<63:8>(v5176), ((v5181 == 1) ? 0x1 : 0x0))
  t173 = (v5187 ^ v5185)
  t174 = (v5189 * v5185)
  t175 = (v5200 >> 0x3c)
  t176 = (v5209 >> 0x20)
  t177 = (v5211 >> (zext<64>(extract<7:0>(v5202)) & 0x3f))
  t178 = (v5218 ^ v5196)
  t179 = (v5225 * v5185)
  t180 = concat(extract<63:8>(v5176), 0x0)
  t181 = (v5232 ^ v4992)
  t182 = concat(0x0, ((v5265 == 1) ? 0x1 : 0x0))
  t183 = (v4943 ^ v5269)
  t184 = (v5271 * v5269)
  t185 = (v5282 >> 0x3c)
  t186 = (v5291 >> 0x20)
  t187 = (v5293 >> (zext<64>(extract<7:0>(v5284)) & 0x3f))
  t188 = (v5300 ^ v5278)
  t189 = (v5307 * v5269)
  t190 = (v5314 ^ v4992)
  t191 = (v5359 + v5351)
  t192 = (v5439 | v5448)
  t193 = (v5450 | v5457)
  t194 = (v5459 | v5466)
  t195 = (v5482 * v5475)
  t196 = (v5488 + v5484)
  t197 = (v5490 * v3413)
  t198 = (v5441 | v5448)
  t199 = (v5502 | v5457)
  t200 = (v5509 | v5466)
  t201 = (v5530 * v5523)
  t202 = (v5538 * v5536)
  t203 = extract<127:64>((zext<?>(v5538) * 0x2a839efe89a94dfc))
  t204 = (v5541 + v5532)
  t205 = (v5540 + v5553)
  t206 = ((v5563 + v5545) + zext<?>(v5557))
  t207 = zext<?>(v5752)
  t208 = zext<?>(v5770)
  t209 = zext<?>(v5779)
  t210 = zext<?>(v5782)
  t211 = zext<?>(v5790)
  t212 = (v5798 * v5791)
  t213 = (v5806 * v5804)
  t214 = (v5941 * v5475)
  t215 = (v5947 + v5943)
  t216 = (v5972 * v5523)
  t217 = (v5980 * v5978)
  t218 = extract<127:64>((zext<?>(v5980) * 0x391cf9093912238c))
  t219 = (v5983 + v5974)
  t220 = (v5982 + v5995)
  t221 = ((v6005 + v5987) + zext<?>(v5999))
  t222 = (v6138 + v6130)
  t223 = (v6212 + v6204)
  t224 = (v6623 + v6615)
  t225 = (v6673 + v6615)
  t226 = (v6705 + v6615)
  t227 = (v8063 ^ v8061)
  t228 = (v8065 * v8061)
  t229 = (v8076 >> 0x3c)
  t230 = (v8085 >> 0x20)
  t231 = (v8087 >> (zext<64>(extract<7:0>(v8078)) & 0x3f))
  t232 = (v8094 ^ v8072)
  t233 = (v8121 * v8061)
  t234 = (v8134 ^ v8132)
  t235 = (v8136 * v8132)
  t236 = (v8147 >> 0x3c)
  t237 = (v8156 >> 0x20)
  t238 = (v8158 >> (zext<64>(extract<7:0>(v8149)) & 0x3f))
  t239 = (v8165 ^ v8143)
  t240 = (v8172 * v8132)
  t241 = (v8179 ^ v8128)
  t242 = (v8190 ^ v8183)
  t243 = (v8201 ^ v8199)
  t244 = (v8203 * v8199)
  t245 = (v8214 >> 0x3c)
  t246 = (v8223 >> 0x20)
  t247 = (v8225 >> (zext<64>(extract<7:0>(v8216)) & 0x3f))
  t248 = (v8232 ^ v8210)
  t249 = (v8239 * v8199)
  t250 = (v8246 ^ v8128)
  t251 = (v8257 ^ v8250)
  t252 = (v8259 | v8192)
  t253 = concat(extract<63:8>(v8310), ((v8315 == 1) ? 0x1 : 0x0))
  t254 = concat(extract<63:8>(v8310), (((v8315 == 1) ? 0x1 : 0x0) & 0x1))
  t255 = (v8328 ^ v8326)
  t256 = (v8330 * v8326)
  t257 = (v8341 >> 0x3c)
  t258 = (v8350 >> 0x20)
  t259 = (v8352 >> (zext<64>(extract<7:0>(v8343)) & 0x3f))
  t260 = (v8359 ^ v8337)
  t261 = (v8366 * v8326)
  t262 = (v8373 ^ v8128)
  t263 = concat(0x0, ((v8392 == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v8399)
  t265 = zext<?>(v8402)
  t266 = (v8005 ^ v8412)
  t267 = (v8414 * v8412)
  t268 = (v8425 >> 0x3c)
  t269 = (v8434 >> 0x20)
  t270 = (v8436 >> (zext<64>(extract<7:0>(v8427)) & 0x3f))
  t271 = (v8443 ^ v8421)
  t272 = (v8450 * v8412)
  t273 = (v8457 ^ v8128)
  t274 = (v8487 - v8479)
  t275 = (v8497 + v8489)
  t276 = (v8499 * v8410)
  t277 = (v8526 ^ v8524)
  t278 = (v8528 * v8524)
  t279 = (v8539 >> 0x3c)
  t280 = (v8548 >> 0x20)
  t281 = (v8550 >> (zext<64>(extract<7:0>(v8541)) & 0x3f))
  t282 = (v8507 + v8479)
  t283 = (v8557 ^ v8535)
  t284 = (v8572 * v8524)
  t285 = (v8585 ^ v8583)
  t286 = (v8587 * v8583)
  t287 = (v8598 >> 0x3c)
  t288 = (v8607 >> 0x20)
  t289 = (v8609 >> (zext<64>(extract<7:0>(v8600)) & 0x3f))
  t290 = (v8616 ^ v8594)
  t291 = (v8623 * v8583)
  t292 = (v8579 ^ v8630)
  t293 = (v8641 ^ v8634)
  t294 = (v8652 ^ v8650)
  t295 = (v8654 * v8650)
  t296 = (v8665 >> 0x3c)
  t297 = (v8674 >> 0x20)
  t298 = (v8676 >> (zext<64>(extract<7:0>(v8667)) & 0x3f))
  t299 = (v8683 ^ v8661)
  t300 = (v8690 * v8650)
  t301 = (v8697 ^ v8630)
  t302 = (v8710 ^ v8708)
  t303 = (v8712 * v8708)
  t304 = (v8723 >> 0x3c)
  t305 = (v8732 >> 0x20)
  t306 = (v8734 >> (zext<64>(extract<7:0>(v8725)) & 0x3f))
  t307 = (v8748 ^ v8701)
  t308 = (v8750 | v8643)
  t309 = (v8741 ^ v8719)
  t310 = (v8764 * v8708)
  t311 = (v8771 ^ v8630)
  t312 = (v8782 ^ v8775)
  t313 = (v8804 - v8564)
  t314 = (v8784 | v8757)
  t315 = concat(0x0, ((v8843 == 1) ? 0x1 : 0x0))
  t316 = (v8851 ^ v8849)
  t317 = (v8853 * v8849)
  t318 = (v8864 >> 0x3c)
  t319 = (v8873 >> 0x20)
  t320 = (v8875 >> (zext<64>(extract<7:0>(v8866)) & 0x3f))
  t321 = (v8882 ^ v8860)
  t322 = (v8907 * v8849)
  t323 = (v8914 ^ v8630)
  t324 = (v8936 - v8564)
  t325 = (v8954 + v8946)
  t326 = (v8991 ^ v8989)
  t327 = (v8993 * v8989)
  t328 = (v9004 >> 0x3c)
  t329 = (v9013 >> 0x20)
  t330 = (v9015 >> (zext<64>(extract<7:0>(v9006)) & 0x3f))
  t331 = (v9022 ^ v9000)
  t332 = (v9038 ^ v9036)
  t333 = (v9040 * v9036)
  t334 = (v9051 >> 0x3c)
  t335 = (v9060 >> 0x20)
  t336 = (v9062 >> (zext<64>(extract<7:0>(v9053)) & 0x3f))
  t337 = (v9029 * v8989)
  t338 = (v9069 ^ v9047)
  t339 = (v9080 * v9036)
  t340 = (v9076 ^ v9087)
  t341 = (v9100 ^ v9098)
  t342 = (v9102 * v9098)
  t343 = (v9113 >> 0x3c)
  t344 = (v9122 >> 0x20)
  t345 = (v9124 >> (zext<64>(extract<7:0>(v9115)) & 0x3f))
  t346 = (v9138 ^ v9091)
  t347 = (v9131 ^ v9109)
  t348 = (v9147 * v9098)
  t349 = (v9154 ^ v9087)
  t350 = (v9165 ^ v9158)
  t351 = (v9167 | v9140)
  t352 = (v9183 ^ v9181)
  t353 = (v9185 * v9181)
  t354 = (v9196 >> 0x3c)
  t355 = (v9205 >> 0x20)
  t356 = (v9207 >> (zext<64>(extract<7:0>(v9198)) & 0x3f))
  t357 = (v9214 ^ v9192)
  t358 = (v9221 * v9181)
  t359 = (v9228 ^ v9087)
  t360 = (v9239 ^ v9232)
  t361 = (v9267 - v9259)
  t362 = (v9241 | v9174)
  t363 = concat(0x0, ((v9306 == 1) ? 0x1 : 0x0))
  t364 = (v7990 ^ v9310)
  t365 = (v9312 * v9310)
  t366 = (v9323 >> 0x3c)
  t367 = (v9332 >> 0x20)
  t368 = (v9334 >> (zext<64>(extract<7:0>(v9325)) & 0x3f))
  t369 = (v9341 ^ v9319)
  t370 = (v9374 * v9310)
  t371 = (v9381 ^ v9087)
  t372 = (v9385 - v8564)
  t373 = (v9435 + v9427)
  t374 = (v9259 + v7964)
  t375 = (v9461 + v9453)
  t376 = (v9494 | v8293)
  t377 = (v9992 - v9994)
  t378 = (v10004 * v9503)
  t379 = (v10012 + v9994)
  t380 = (v10026 - v10024)
  t381 = (v10036 + v10028)
  t382 = (v10038 * v10046)
  t383 = (v10048 + v10024)
  t384 = (v10060 - v10052)
  t385 = (v10132 * v10046)
  t386 = (v10122 - v10140)
  t387 = (v10163 + v10155)
  t388 = (v10195 * v10197)
  t389 = (v10197 - v10016)
  t390 = (v10199 - v10016)
  t391 = (v10286 - v10052)
  t392 = (v10304 + v10296)
  t393 = (v10326 + v10318)
  t394 = (v10340 | v10347)
  t395 = (v10373 * v10356)
  t396 = (v10375 + v10365)
  t397 = (v10356 * v6686)
  t398 = (v10398 + v10365)
  t399 = (v10442 * v10450)
  t400 = (v10458 - v10452)
  t401 = (v10485 + v10430)
  t402 = (v10514 * v10450)
  t403 = (v10526 - v10522)
  t404 = (v10522 + v10365)
  t405 = (v10573 - v10052)
  t406 = (v10589 - v10052)
  t407 = (v10629 + v10621)
  t408 = (v10052 + v7964)
  t409 = (v10663 + v10655)
  t410 = (v10712 + v10704)
  t411 = (v10734 + v10726)
  t412 = (v10756 + v10140)
  t413 = (v10804 + v10796)
  t414 = (v10806 + v9475)
  t415 = (v10998 * v10996)
  t416 = (v11004 >> 0x20)
  t417 = (v11013 >> 0x3c)
  t418 = (v11022 >> (zext<64>(extract<7:0>(v11015)) & 0x3f))
  t419 = (v11024 ^ v11000)
  t420 = (v11039 * v10996)
  t421 = (v11046 ^ v10994)
  t422 = (v11006 >> (zext<64>(extract<7:0>(v11015)) & 0x3f))
  t423 = (v11057 ^ v11000)
  t424 = (v11064 * v10996)
  t425 = (v11071 ^ v10994)
  t426 = (v11082 * v11075)
  t427 = (v11088 ^ v11084)
  t428 = (v11114 * v11050)
  t429 = -(v11116)
  t430 = (v11147 * v11075)
  t431 = (v11153 ^ v11149)
  t432 = (v11162 * v11050)
  t433 = -(v11164)
  t434 = (v11090 + v10904)
  t435 = (v11199 * v11075)
  t436 = (v11205 ^ v11201)
  t437 = concat(extract<63:8>(v11214), 0x0)
  t438 = concat(extract<63:8>(v11214), 0x8)
  t439 = extract<63:56>(v2048)
  t440 = extract<55:48>(v2048)
  t441 = extract<47:40>(v2048)
  t442 = extract<39:32>(v2048)
  t443 = extract<31:24>(v2048)
  t444 = extract<23:16>(v2048)
  t445 = extract<15:8>(v2048)
  t446 = extract<63:56>(v2050)
  t447 = extract<55:48>(v2050)
  t448 = extract<47:40>(v2050)
  t449 = extract<39:32>(v2050)
  t450 = extract<31:24>(v2050)
  t451 = extract<23:16>(v2050)
  t452 = extract<15:8>(v2050)
  t453 = extract<63:56>(v2054)
  t454 = extract<55:48>(v2054)
  t455 = extract<47:40>(v2054)
  t456 = extract<39:32>(v2054)
  t457 = extract<31:24>(v2054)
  t458 = extract<23:16>(v2054)
  t459 = extract<15:8>(v2054)
  t460 = extract<63:56>(v2058)
  t461 = extract<55:48>(v2058)
  t462 = extract<47:40>(v2058)
  t463 = extract<39:32>(v2058)
  t464 = extract<31:24>(v2058)
  t465 = extract<23:16>(v2058)
  t466 = extract<15:8>(v2058)
  t467 = extract<63:56>(v2056)
  t468 = extract<55:48>(v2056)
  t469 = extract<47:40>(v2056)
  t470 = extract<39:32>(v2056)
  t471 = extract<31:24>(v2056)
  t472 = extract<23:16>(v2056)
  t473 = extract<15:8>(v2056)
  t474 = extract<63:56>(v2051)
  t475 = extract<55:48>(v2051)
  t476 = extract<47:40>(v2051)
  t477 = extract<39:32>(v2051)
  t478 = extract<31:24>(v2051)
  t479 = extract<23:16>(v2051)
  t480 = extract<15:8>(v2051)
  t481 = extract<63:56>(v2053)
  t482 = extract<55:48>(v2053)
  t483 = extract<47:40>(v2053)
  t484 = extract<39:32>(v2053)
  t485 = extract<31:24>(v2053)
  t486 = extract<23:16>(v2053)
  t487 = extract<15:8>(v2053)
  t488 = extract<63:56>(v2055)
  t489 = extract<55:48>(v2055)
  t490 = extract<47:40>(v2055)
  t491 = extract<39:32>(v2055)
  t492 = extract<31:24>(v2055)
  t493 = extract<23:16>(v2055)
  t494 = extract<15:8>(v2055)
  t495 = extract<63:56>(v2057)
  t496 = extract<55:48>(v2057)
  t497 = extract<47:40>(v2057)
  t498 = extract<39:32>(v2057)
  t499 = extract<31:24>(v2057)
  t500 = extract<23:16>(v2057)
  t501 = extract<15:8>(v2057)
  t502 = extract<63:56>(v2403)
  t503 = extract<55:48>(v2403)
  t504 = extract<47:40>(v2403)
  t505 = extract<39:32>(v2403)
  t506 = extract<31:24>(v2403)
  t507 = extract<23:16>(v2403)
  t508 = extract<15:8>(v2403)
  t509 = extract<63:56>(v2059)
  t510 = extract<55:48>(v2059)
  t511 = extract<47:40>(v2059)
  t512 = extract<39:32>(v2059)
  t513 = extract<31:24>(v2059)
  t514 = extract<23:16>(v2059)
  t515 = extract<15:8>(v2059)
  t516 = extract<63:56>(v2049)
  t517 = extract<55:48>(v2049)
  t518 = extract<47:40>(v2049)
  t519 = extract<39:32>(v2049)
  t520 = extract<31:24>(v2049)
  t521 = extract<23:16>(v2049)
  t522 = extract<15:8>(v2049)
  t523 = extract<31:0>(v2790)
  t524 = (v3326 >> 0x18)
  t525 = (extract<7:0>((0x2b * zext<16>(extract<7:0>(v3329)))) + extract<7:0>(v3329))
  t526 = (0xc0fec30b * extract<31:0>(v3413))
  t527 = (v3415 >> 0x18)
  t528 = extract<31:0>(v3413)
  t529 = (v3430 >> 0xc)
  t530 = extract<63:56>(v3413)
  t531 = extract<55:48>(v3413)
  t532 = extract<47:40>(v3413)
  t533 = extract<39:32>(v3413)
  t534 = extract<31:24>(v3413)
  t535 = extract<23:16>(v3413)
  t536 = extract<15:8>(v3413)
  t537 = (v3470 & 0xfff)
  t538 = -(extract<15:0>(v3486))
  t539 = extract<31:0>((v3509 + v3511))
  t540 = (v3513 & 0xfff)
  t541 = -(extract<15:0>(v3516))
  t542 = (((~(v3526) & ~(v3530)) == 1) ? 0x1 : 0x0)
  t543 = extract<31:0>((v3509 + v3434))
  t544 = (v3547 & 0xfff)
  t545 = extract<31:0>(v3509)
  t546 = (v3617 - extract<31:0>(v3723))
  t547 = extract<63:56>(v3726)
  t548 = extract<55:48>(v3726)
  t549 = extract<47:40>(v3726)
  t550 = extract<39:32>(v3726)
  t551 = extract<31:24>(v3725)
  t552 = extract<23:16>(v3725)
  t553 = extract<15:8>(v3725)
  t554 = (v3725 & 0xfff)
  t555 = (v3755 & 0xfff)
  t556 = (extract<15:0>(v3764) - extract<15:0>(v3516))
  t557 = (v3433 + extract<31:0>(v3723))
  t558 = -(v3818)
  t559 = (v3827 & 0xfff)
  t560 = (v3415 >> 0xc)
  t561 = (v3875 & 0xfff)
  t562 = (v3415 & 0xfff)
  t563 = (v3875 + v3725)
  t564 = (0xfff & v3928)
  t565 = (extract<15:0>(v3885) - extract<15:0>(v3937))
  t566 = (((((((~(v3503) & ~(v3507)) == 1) ? 0x1 : 0x0) & ((v3555 == 1) ? 0x1 : 0x0)) | (((~(v3526) & ~(v3530)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((0x2b * zext<16>(extract<7:0>(v3329)))) + extract<7:0>(v3329))) + extract<7:0>((zext<16>((((((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0) & ((v3841 == 1) ? 0x1 : 0x0)) | (((~(v3810) & ~(v3814)) == 1) ? 0x1 : 0x0))) * 0x2b)))
  t567 = ((extract<7:0>(v3422) + (((((((~(v3503) & ~(v3507)) == 1) ? 0x1 : 0x0) & ((v3555 == 1) ? 0x1 : 0x0)) | (((~(v3526) & ~(v3530)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((0x2b * zext<16>(extract<7:0>(v3329)))) + extract<7:0>(v3329))) + extract<7:0>((zext<16>((((((~(v3717) & ~(v3721)) == 1) ? 0x1 : 0x0) & ((v3841 == 1) ? 0x1 : 0x0)) | (((~(v3810) & ~(v3814)) == 1) ? 0x1 : 0x0))) * 0x2b)))) + (((~(v3947) & ~(v3951)) == 1) ? 0x1 : 0x0))
  t568 = zext<?>(v4022)
  t569 = extract<31:0>(v4033)
  t570 = (v4035 >> 0x1f)
  t571 = extract<31:0>(v4046)
  t572 = (v3928 << 0xc)
  t573 = (v4084 | v3901)
  t574 = (v4023 << 0x18)
  t575 = (v4092 & 0xffffff)
  t576 = (v4110 | v4100)
  t577 = zext<?>(v4528)
  t578 = (v4750 - v4757)
  t579 = (v5243 - v5250)
  t580 = extract<63:56>(v5498)
  t581 = extract<55:48>(v5498)
  t582 = extract<47:40>(v5498)
  t583 = extract<39:32>(v5498)
  t584 = extract<31:24>(v5498)
  t585 = extract<23:16>(v5498)
  t586 = extract<15:8>(v5498)
  t587 = extract<63:56>(v5735)
  t588 = extract<55:48>(v5735)
  t589 = extract<47:40>(v5735)
  t590 = extract<39:32>(v5735)
  t591 = extract<31:24>(v5735)
  t592 = extract<23:16>(v5735)
  t593 = extract<15:8>(v5735)
  t594 = (v3725 << 0xc)
  t595 = (v5752 & 0xffffff)
  t596 = zext<?>(v5778)
  t597 = (v5779 << 0x18)
  t598 = (v5770 | v5782)
  t599 = extract<63:56>(v6457)
  t600 = extract<55:48>(v6457)
  t601 = extract<47:40>(v6457)
  t602 = extract<39:32>(v6457)
  t603 = extract<31:24>(v6457)
  t604 = extract<23:16>(v6457)
  t605 = extract<15:8>(v6457)
  t606 = extract<63:56>(v6625)
  t607 = extract<55:48>(v6625)
  t608 = extract<47:40>(v6625)
  t609 = extract<39:32>(v6625)
  t610 = extract<31:24>(v6625)
  t611 = extract<23:16>(v6625)
  t612 = extract<15:8>(v6625)
  t613 = extract<63:56>(v6686)
  t614 = extract<55:48>(v6686)
  t615 = extract<47:40>(v6686)
  t616 = extract<39:32>(v6686)
  t617 = extract<31:24>(v6686)
  t618 = extract<23:16>(v6686)
  t619 = extract<15:8>(v6686)
  t620 = extract<63:56>(v6707)
  t621 = extract<55:48>(v6707)
  t622 = extract<47:40>(v6707)
  t623 = extract<39:32>(v6707)
  t624 = extract<31:24>(v6707)
  t625 = extract<23:16>(v6707)
  t626 = extract<15:8>(v6707)
  t627 = extract<63:56>(v7977)
  t628 = extract<55:48>(v7977)
  t629 = extract<47:40>(v7977)
  t630 = extract<39:32>(v7977)
  t631 = extract<31:24>(v7977)
  t632 = extract<23:16>(v7977)
  t633 = extract<15:8>(v7977)
  t634 = extract<63:56>(v7992)
  t635 = extract<55:48>(v7992)
  t636 = extract<47:40>(v7992)
  t637 = extract<39:32>(v7992)
  t638 = extract<31:24>(v7992)
  t639 = extract<23:16>(v7992)
  t640 = extract<15:8>(v7992)
  t641 = extract<63:56>(v8007)
  t642 = extract<55:48>(v8007)
  t643 = extract<47:40>(v8007)
  t644 = extract<39:32>(v8007)
  t645 = extract<31:24>(v8007)
  t646 = extract<23:16>(v8007)
  t647 = extract<15:8>(v8007)
  t648 = (v8377 - v8384)
  t649 = (((v8315 == 1) ? 0x1 : 0x0) & 0x1)
  t650 = zext<?>(v8398)
  t651 = (extract<31:0>(v8396) & v8399)
  t652 = extract<63:56>(v8461)
  t653 = extract<55:48>(v8461)
  t654 = extract<47:40>(v8461)
  t655 = extract<39:32>(v8461)
  t656 = extract<31:24>(v8461)
  t657 = extract<23:16>(v8461)
  t658 = extract<15:8>(v8461)
  t659 = extract<63:56>(v8410)
  t660 = extract<55:48>(v8410)
  t661 = extract<47:40>(v8410)
  t662 = extract<39:32>(v8410)
  t663 = extract<31:24>(v8402)
  t664 = extract<23:16>(v8402)
  t665 = extract<15:8>(v8402)
  t666 = extract<63:56>(v8918)
  t667 = extract<55:48>(v8918)
  t668 = extract<47:40>(v8918)
  t669 = extract<39:32>(v8918)
  t670 = extract<31:24>(v8918)
  t671 = extract<23:16>(v8918)
  t672 = extract<15:8>(v8918)
  t673 = extract<63:56>(v9385)
  t674 = extract<55:48>(v9385)
  t675 = extract<47:40>(v9385)
  t676 = extract<39:32>(v9385)
  t677 = extract<31:24>(v9385)
  t678 = extract<23:16>(v9385)
  t679 = extract<15:8>(v9385)
  t680 = extract<63:56>(v9475)
  t681 = extract<55:48>(v9475)
  t682 = extract<47:40>(v9475)
  t683 = extract<39:32>(v9475)
  t684 = extract<31:24>(v9475)
  t685 = extract<23:16>(v9475)
  t686 = extract<15:8>(v9475)
  t687 = extract<63:56>(v9496)
  t688 = extract<55:48>(v9496)
  t689 = extract<47:40>(v9496)
  t690 = extract<39:32>(v9496)
  t691 = extract<31:24>(v9496)
  t692 = extract<23:16>(v9496)
  t693 = extract<15:8>(v9496)
  t694 = extract<63:56>(v10140)
  t695 = extract<55:48>(v10140)
  t696 = extract<47:40>(v10140)
  t697 = extract<39:32>(v10140)
  t698 = extract<31:24>(v10140)
  t699 = extract<23:16>(v10140)
  t700 = extract<15:8>(v10140)
  t701 = extract<63:56>(v10255)
  t702 = extract<55:48>(v10255)
  t703 = extract<47:40>(v10255)
  t704 = extract<39:32>(v10255)
  t705 = extract<31:24>(v10255)
  t706 = extract<23:16>(v10255)
  t707 = extract<15:8>(v10255)
  t708 = extract<63:56>(v10245)
  t709 = extract<55:48>(v10245)
  t710 = extract<47:40>(v10245)
  t711 = extract<39:32>(v10245)
  t712 = extract<31:24>(v10245)
  t713 = extract<23:16>(v10245)
  t714 = extract<15:8>(v10245)
  t715 = extract<63:56>(v10379)
  t716 = extract<55:48>(v10379)
  t717 = extract<47:40>(v10379)
  t718 = extract<39:32>(v10379)
  t719 = extract<31:24>(v10379)
  t720 = extract<23:16>(v10379)
  t721 = extract<15:8>(v10379)
  t722 = extract<63:56>(v10402)
  t723 = extract<55:48>(v10402)
  t724 = extract<47:40>(v10402)
  t725 = extract<39:32>(v10402)
  t726 = extract<31:24>(v10402)
  t727 = extract<23:16>(v10402)
  t728 = extract<15:8>(v10402)
  t729 = extract<63:56>(v10493)
  t730 = extract<55:48>(v10493)
  t731 = extract<47:40>(v10493)
  t732 = extract<39:32>(v10493)
  t733 = extract<31:24>(v10493)
  t734 = extract<23:16>(v10493)
  t735 = extract<15:8>(v10493)
  t736 = extract<63:56>(v10548)
  t737 = extract<55:48>(v10548)
  t738 = extract<47:40>(v10548)
  t739 = extract<39:32>(v10548)
  t740 = extract<31:24>(v10548)
  t741 = extract<23:16>(v10548)
  t742 = extract<15:8>(v10548)
  t743 = extract<63:56>(v10679)
  t744 = extract<55:48>(v10679)
  t745 = extract<47:40>(v10679)
  t746 = extract<39:32>(v10679)
  t747 = extract<31:24>(v10679)
  t748 = extract<23:16>(v10679)
  t749 = extract<15:8>(v10679)
  t750 = extract<63:56>(v10884)
  t751 = extract<55:48>(v10884)
  t752 = extract<47:40>(v10884)
  t753 = extract<39:32>(v10884)
  t754 = extract<31:24>(v10884)
  t755 = extract<23:16>(v10884)
  t756 = extract<15:8>(v10884)
  t757 = extract<63:56>(v10860)
  t758 = extract<55:48>(v10860)
  t759 = extract<47:40>(v10860)
  t760 = extract<39:32>(v10860)
  t761 = extract<31:24>(v10860)
  t762 = extract<23:16>(v10860)
  t763 = extract<15:8>(v10860)
  t764 = extract<63:56>(v10868)
  t765 = extract<55:48>(v10868)
  t766 = extract<47:40>(v10868)
  t767 = extract<39:32>(v10868)
  t768 = extract<31:24>(v10868)
  t769 = extract<23:16>(v10868)
  t770 = extract<15:8>(v10868)
  t771 = extract<63:56>(v10900)
  t772 = extract<55:48>(v10900)
  t773 = extract<47:40>(v10900)
  t774 = extract<39:32>(v10900)
  t775 = extract<31:24>(v10900)
  t776 = extract<23:16>(v10900)
  t777 = extract<15:8>(v10900)
  t778 = extract<63:56>(v10898)
  t779 = extract<55:48>(v10898)
  t780 = extract<47:40>(v10898)
  t781 = extract<39:32>(v10898)
  t782 = extract<31:24>(v10898)
  t783 = extract<23:16>(v10898)
  t784 = extract<15:8>(v10898)
  t785 = extract<63:56>(-(v11155))
  t786 = extract<55:48>(-(v11155))
  t787 = extract<47:40>(-(v11155))
  t788 = extract<39:32>(-(v11155))
  t789 = extract<31:24>(-(v11155))
  t790 = extract<23:16>(-(v11155))
  t791 = extract<15:8>(-(v11155))
  t792 = -(v11155)
  t793 = (v11214 - 0x40)
  t794 = (v11214 - 0x320)
  t795 = extract<63:56>(v11195)
  t796 = extract<55:48>(v11195)
  t797 = extract<47:40>(v11195)
  t798 = extract<39:32>(v11195)
  t799 = extract<31:24>(v11195)
  t800 = extract<23:16>(v11195)
  t801 = extract<15:8>(v11195)
  t802 = extract<63:56>(v11214)
  t803 = extract<55:48>(v11214)
  t804 = extract<47:40>(v11214)
  t805 = extract<39:32>(v11214)
  t806 = extract<31:24>(v11214)
  t807 = extract<23:16>(v11214)
  t808 = extract<15:8>(v11214)
  t809 = extract<63:56>(v11222)
  t810 = extract<55:48>(v11222)
  t811 = extract<47:40>(v11222)
  t812 = extract<39:32>(v11222)
  t813 = extract<31:24>(v11222)
  t814 = extract<23:16>(v11222)
  t815 = extract<15:8>(v11222)
  t816 = extract<63:56>(v11243)
  t817 = extract<55:48>(v11243)
  t818 = extract<47:40>(v11243)
  t819 = extract<39:32>(v11243)
  t820 = extract<31:24>(v11243)
  t821 = extract<23:16>(v11243)
  t822 = extract<15:8>(v11243)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141730f43: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d22ade: mov r15, qword ptr [r12 + 8]
    r15 = v2048;

    // 0x141d22af2: mov rdi, rax
    rdi = v2792;

    // 0x141d22afc: mov rcx, rdi
    rcx = v2805;

    // 0x141d22b03: mov rsi, rdi
    rsi = v2805;

    // 0x141d22b0d: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x141d22b2b: mov rdi, rax
    rdi = v2792;

    // 0x141d22b35: mov rcx, rdi
    rcx = v2869;

    // 0x141d22b3c: mov r8, rdi
    r8 = v2869;

    // 0x141d22b6f: mov r8, rax
    r8 = v2792;

    // 0x141d22b79: mov rcx, r8
    rcx = v2948;

    // 0x141d22b80: mov r9, r8
    r9 = v2948;

    // 0x141d22ba8: mov r10, rax
    r10 = v2792;

    // 0x141d22bb2: mov rcx, r10
    rcx = v3008;

    // 0x141d22bb9: mov r11, r10
    r11 = v3008;

    // 0x141d22bf7: mov rcx, rax
    rcx = v3096;

    // 0x141d22bfe: mov r9, rax
    r9 = v3096;

    // 0x141d22c32: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141d22c6b: mov rsi, rcx
    rsi = v3179;

    // 0x141d22c87: sub rcx, rdx
    rcx = v3272;

    // 0x141d22c8e: add rcx, rdx
    rcx = v3175;

    // 0x141d22ca0: sub rax, rcx
    rax = v3305;

    // 0x141d22ca8: mov eax, r15d
    rax = t1;

    // 0x141d22cab: shr eax, 0x18
    rax = t2;

    // 0x141d22cbb: lea edx, [rcx + rax]
    rdx = t2;

    // 0x141d22cbe: or cl, al
    rcx = t3;

    // 0x141d22cca: mul cl
    rax = t4;

    // 0x141d22ccc: add al, dl
    rax = t5;

    // 0x141d22ce3: mov rbx, r15
    rbx = v2790;

    // 0x141d22ce6: imul r9d, ebx
    r9 = t6;

    // 0x141d22cea: mov edi, r9d
    rdi = t6;

    // 0x141d22ced: shr edi, 0x18
    rdi = t7;

    // 0x141d22cf0: mov r10d, ebx
    r10 = t8;

    // 0x141d22cf3: shr r10d, 0xc
    r10 = t9;

    // 0x141d22d10: lea ecx, [r14 + rbx]
    rcx = t10;

    // 0x141d22d19: mov edx, ecx
    rdx = t10;

    // 0x141d22d1b: and edx, r8d
    rdx = t11;

    // 0x141d22d23: seta al
    rax = t12;

    // 0x141d22d26: lea ebp, [r11 + r10]
    rbp = t9;

    // 0x141d22d2a: lea esi, [rax + rbp]
    rsi = t13;

    // 0x141d22d2d: and esi, r8d
    rsi = t14;

    // 0x141d22d3e: lea r15d, [rax + r10]
    r15 = t15;

    // 0x141d22d49: sete r13b
    r13 = t16;

    // 0x141d22d4d: or r11d, r10d
    r11 = t9;

    // 0x141d22d5a: or r14d, ebx
    r14 = t17;

    // 0x141d22d5d: add r10d, ecx
    r10 = t10;

    // 0x141d22d69: add ebp, eax
    rbp = t18;

    // 0x141d22d6b: mov r12d, eax
    r12 = t19;

    // 0x141d22d6e: and r12b, r13b
    r12 = t20;

    // 0x141d22d71: or r12b, byte ptr [rsp + 4]
    r12 = t21;

    // 0x141d22d7d: add r13d, ebp
    r13 = t18;

    // 0x141d22d97: add r13d, r14d
    r13 = t18;

    // 0x141d22d9f: seta al
    rax = t22;

    // 0x141d22da2: sub r13d, eax
    r13 = t23;

    // 0x141d22da5: mov ecx, r13d
    rcx = t23;

    // 0x141d22dad: and ecx, r8d
    rcx = t24;

    // 0x141d22db0: sub ebp, eax
    rbp = t25;

    // 0x141d22db2: and ebp, r8d
    rbp = t26;

    // 0x141d22db8: seta cl
    rcx = t27;

    // 0x141d22dce: seta cl
    rcx = t28;

    // 0x141d22dd1: add r11d, eax
    r11 = t29;

    // 0x141d22dd4: neg r11d
    r11 = t30;

    // 0x141d22dde: sete dl
    rdx = t31;

    // 0x141d22de1: and al, dl
    rax = t32;

    // 0x141d22de3: or al, cl
    rax = t33;

    // 0x141d22de5: mul byte ptr [rsp + 0x20]
    rax = t34;

    // 0x141d22de9: add r10d, r9d
    r10 = t6;

    // 0x141d22dec: mov esi, r9d
    rsi = t6;

    // 0x141d22def: mov edx, r9d
    rdx = t6;

    // 0x141d22df2: shr edx, 0xc
    rdx = t35;

    // 0x141d22df5: mov ebx, edx
    rbx = t35;

    // 0x141d22df7: and ebx, r8d
    rbx = t36;

    // 0x141d22dfa: and esi, r8d
    rsi = t37;

    // 0x141d22dfd: and r10d, r8d
    r10 = t38;

    // 0x141d22e09: lea esi, [rcx + r13]
    rsi = t23;

    // 0x141d22e0d: add edx, esi
    rdx = t39;

    // 0x141d22e0f: and r8d, edx
    r8 = t40;

    // 0x141d22e16: seta bl
    rbx = t41;

    // 0x141d22e1f: sete sil
    rsi = t42;

    // 0x141d22e23: add r12b, byte ptr [rsp + 2]
    r12 = t43;

    // 0x141d22e28: add r12b, al
    r12 = t44;

    // 0x141d22e2b: add r12b, r14b
    r12 = t44;

    // 0x141d22e31: or cl, bl
    rcx = t45;

    // 0x141d22e33: add dil, r12b
    rdi = t46;

    // 0x141d22e3b: add dil, cl
    rdi = t47;

    // 0x141d22e3e: movzx ecx, dil
    rcx = t48;

    // 0x141d22e42: shr dil, 7
    rdi = t49;

    // 0x141d22e46: mov rax, qword ptr [rsp + 8]
    rax = v3413;

    // 0x141d22e4b: mov r8d, eax
    r8 = t50;

    // 0x141d22e4e: shr r8d, 0x1f
    r8 = t51;

    // 0x141d22e52: shr r12b, 7
    r12 = t52;

    // 0x141d22e56: xor r8b, r12b
    r8 = t53;

    // 0x141d22e59: mov r9d, r12d
    r9 = t54;

    // 0x141d22e65: shl edx, 0xc
    rdx = t55;

    // 0x141d22e68: or edx, r10d
    rdx = t56;

    // 0x141d22e6b: shl ecx, 0x18
    rcx = t57;

    // 0x141d22e73: and edx, esi
    rdx = t58;

    // 0x141d22e75: or edx, ecx
    rdx = t59;

    // 0x141d22e81: mov r10, rdx
    r10 = v4119;

    // 0x141d22e84: xor r10, rsi
    r10 = t60;

    // 0x141d22e87: imul r10, rsi
    r10 = t61;

    // 0x141d22e8b: mov rcx, r10
    rcx = v4137;

    // 0x141d22e8e: shr rcx, 0x3c
    rcx = t62;

    // 0x141d22e92: mov rdi, r10
    rdi = v4137;

    // 0x141d22e95: shr rdi, 0x20
    rdi = t63;

    // 0x141d22e99: shr rdi, cl
    rdi = t64;

    // 0x141d22e9c: xor rdi, r10
    rdi = t65;

    // 0x141d22ea9: mov r11, rdx
    r11 = v4119;

    // 0x141d22eac: xor r11, r10
    r11 = t66;

    // 0x141d22eaf: imul r11, r10
    r11 = t67;

    // 0x141d22eb3: mov rcx, r11
    rcx = v4184;

    // 0x141d22eb6: shr rcx, 0x3c
    rcx = t68;

    // 0x141d22eba: mov rbx, r11
    rbx = v4184;

    // 0x141d22ebd: shr rbx, 0x20
    rbx = t69;

    // 0x141d22ec1: shr rbx, cl
    rbx = t70;

    // 0x141d22ec4: imul rdi, rsi
    rdi = t71;

    // 0x141d22ec8: xor rbx, r11
    rbx = t72;

    // 0x141d22ecb: imul rbx, r10
    rbx = t73;

    // 0x141d22ecf: xor rbx, rdi
    rbx = t74;

    // 0x141d22edc: mov r10, rdx
    r10 = v4119;

    // 0x141d22edf: xor r10, rsi
    r10 = t75;

    // 0x141d22ee2: imul r10, rsi
    r10 = t76;

    // 0x141d22ee6: mov rcx, r10
    rcx = v4246;

    // 0x141d22ee9: shr rcx, 0x3c
    rcx = t77;

    // 0x141d22eed: mov r11, r10
    r11 = v4246;

    // 0x141d22ef0: shr r11, 0x20
    r11 = t78;

    // 0x141d22ef4: shr r11, cl
    r11 = t79;

    // 0x141d22f01: xor rcx, rbx
    rcx = t80;

    // 0x141d22f04: xor r11, r10
    r11 = t81;

    // 0x141d22f07: imul r11, rsi
    r11 = t82;

    // 0x141d22f0b: xor r11, rdi
    r11 = t83;

    // 0x141d22f18: xor rsi, r11
    rsi = t84;

    // 0x141d22f1b: or rsi, rcx
    rsi = t85;

    // 0x141d22f28: xor rdx, r10
    rdx = t86;

    // 0x141d22f2b: imul rdx, r10
    rdx = t87;

    // 0x141d22f2f: mov rcx, rdx
    rcx = v4327;

    // 0x141d22f32: shr rcx, 0x3c
    rcx = t88;

    // 0x141d22f36: mov r11, rdx
    r11 = v4327;

    // 0x141d22f39: shr r11, 0x20
    r11 = t89;

    // 0x141d22f3d: shr r11, cl
    r11 = t90;

    // 0x141d22f40: xor r11, rdx
    r11 = t91;

    // 0x141d22f43: imul r11, r10
    r11 = t92;

    // 0x141d22f47: xor r11, rdi
    r11 = t93;

    // 0x141d22f54: xor rcx, r11
    rcx = t94;

    // 0x141d22f57: or rcx, rsi
    rcx = t95;

    // 0x141d22f5d: setne dl
    rdx = t96;

    // 0x141d22f69: mov rbx, qword ptr [rsp + 0x38]
    rbx = v2673;

    // 0x141d22f6e: mov rdi, qword ptr [rbx + 0xf8]
    rdi = v2053;

    // 0x141d22f7f: mov r9, rdi
    r9 = v4417;

    // 0x141d22f82: xor r9, rsi
    r9 = t97;

    // 0x141d22f85: imul r9, rsi
    r9 = t98;

    // 0x141d22f89: mov rcx, r9
    rcx = v4430;

    // 0x141d22f8c: shr rcx, 0x3c
    rcx = t99;

    // 0x141d22f90: mov r8, r9
    r8 = v4430;

    // 0x141d22f93: shr r8, 0x20
    r8 = t100;

    // 0x141d22f97: shr r8, cl
    r8 = t101;

    // 0x141d22f9a: xor r8, r9
    r8 = t102;

    // 0x141d22fa7: mov r10, rdi
    r10 = v4417;

    // 0x141d22faa: xor r10, r9
    r10 = t103;

    // 0x141d22fad: imul r10, r9
    r10 = t104;

    // 0x141d22fb1: mov rcx, r10
    rcx = v4477;

    // 0x141d22fb4: shr rcx, 0x3c
    rcx = t105;

    // 0x141d22fb8: mov r11, r10
    r11 = v4477;

    // 0x141d22fbb: shr r11, 0x20
    r11 = t106;

    // 0x141d22fbf: shr r11, cl
    r11 = t107;

    // 0x141d22fc2: imul r8, rsi
    r8 = t108;

    // 0x141d22fc6: xor r11, r10
    r11 = t109;

    // 0x141d22fc9: imul r11, r9
    r11 = t110;

    // 0x141d22fd0: movzx eax, r12b
    rax = t111;

    // 0x141d22fe1: mov rbp, qword ptr [rsp + 0x10]
    rbp = v3307;

    // 0x141d22fea: xor r11, r8
    r11 = t112;

    // 0x141d22ff9: xor rax, r11
    rax = t113;

    // 0x141d22ffc: setne cl
    rcx = t114;

    // 0x141d2300e: mov rsi, rdi
    rsi = v4417;

    // 0x141d23011: xor rsi, rdx
    rsi = t115;

    // 0x141d23014: imul rsi, rdx
    rsi = t116;

    // 0x141d23018: mov rcx, rsi
    rcx = v4605;

    // 0x141d2301b: shr rcx, 0x3c
    rcx = t117;

    // 0x141d2301f: mov r9, rsi
    r9 = v4605;

    // 0x141d23022: shr r9, 0x20
    r9 = t118;

    // 0x141d23026: shr r9, cl
    r9 = t119;

    // 0x141d23029: xor r9, rsi
    r9 = t120;

    // 0x141d2302c: imul r9, rdx
    r9 = t121;

    // 0x141d23030: xor r9, r8
    r9 = t122;

    // 0x141d2303f: xor rcx, r9
    rcx = t123;

    // 0x141d23042: setne dl
    rdx = t124;

    // 0x141d2304a: or rcx, rax
    rcx = t125;

    // 0x141d2304d: sete al
    rax = t126;

    // 0x141d2305a: mov rsi, rdi
    rsi = v4417;

    // 0x141d2305d: xor rsi, rdx
    rsi = t127;

    // 0x141d23060: imul rsi, rdx
    rsi = t128;

    // 0x141d23064: mov rcx, rsi
    rcx = v4701;

    // 0x141d23067: shr rcx, 0x3c
    rcx = t129;

    // 0x141d2306b: mov r9, rsi
    r9 = v4701;

    // 0x141d2306e: shr r9, 0x20
    r9 = t130;

    // 0x141d23072: shr r9, cl
    r9 = t131;

    // 0x141d23075: xor r9, rsi
    r9 = t132;

    // 0x141d23078: imul r9, rdx
    r9 = t133;

    // 0x141d23082: xor r9, r8
    r9 = t134;

    // 0x141d23096: setne dl
    rdx = t135;

    // 0x141d2309e: sete cl
    rcx = t136;

    // 0x141d230a1: mov rdx, rcx
    rdx = v4794;

    // 0x141d230ae: xor rdi, rax
    rdi = t137;

    // 0x141d230b1: imul rdi, rax
    rdi = t138;

    // 0x141d230b5: mov rcx, rdi
    rcx = v4807;

    // 0x141d230b8: shr rcx, 0x3c
    rcx = t139;

    // 0x141d230bc: mov r10, rdi
    r10 = v4807;

    // 0x141d230bf: shr r10, 0x20
    r10 = t140;

    // 0x141d230c3: shr r10, cl
    r10 = t141;

    // 0x141d230d1: xor r10, rdi
    r10 = t142;

    // 0x141d230d4: imul r10, rax
    r10 = t143;

    // 0x141d230d8: xor r10, r8
    r10 = t144;

    // 0x141d230db: mov rax, r10
    rax = v4867;

    // 0x141d230de: mov r12, qword ptr [rsp + 0x28]
    r12 = v3286;

    // 0x141d230e3: sub rax, r12
    rax = v4874;

    // 0x141d230e6: sub rax, rbp
    rax = v4878;

    // 0x141d230f3: add r9, rax
    r9 = t145;

    // 0x141d23104: mov r14, qword ptr [rsp + 0x40]
    r14 = v3179;

    // 0x141d23125: mov r11, qword ptr [rbx + 0x88]
    r11 = v2058;

    // 0x141d23136: mov rsi, r11
    rsi = v4943;

    // 0x141d23139: xor rsi, rdx
    rsi = t146;

    // 0x141d2313c: imul rsi, rdx
    rsi = t147;

    // 0x141d23140: mov rcx, rsi
    rcx = v4956;

    // 0x141d23143: shr rcx, 0x3c
    rcx = t148;

    // 0x141d23147: mov rax, rsi
    rax = v4956;

    // 0x141d2314a: shr rax, 0x20
    rax = t149;

    // 0x141d2314e: shr rax, cl
    rax = t150;

    // 0x141d23151: xor rax, rsi
    rax = t151;

    // 0x141d23154: imul rax, rdx
    rax = t152;

    // 0x141d23162: mov rsi, r11
    rsi = v4943;

    // 0x141d23165: xor rsi, rdx
    rsi = t153;

    // 0x141d23168: imul rsi, rdx
    rsi = t154;

    // 0x141d2316c: mov rcx, rsi
    rcx = v5007;

    // 0x141d2316f: shr rcx, 0x3c
    rcx = t155;

    // 0x141d23173: mov rdi, rsi
    rdi = v5007;

    // 0x141d23176: shr rdi, 0x20
    rdi = t156;

    // 0x141d2317a: shr rdi, cl
    rdi = t157;

    // 0x141d2317d: xor rdi, rsi
    rdi = t158;

    // 0x141d23180: imul rdi, rdx
    rdi = t159;

    // 0x141d23184: xor rdi, rax
    rdi = t160;

    // 0x141d23191: mov rsi, r11
    rsi = v4943;

    // 0x141d23194: xor rsi, rdx
    rsi = t161;

    // 0x141d23197: imul rsi, rdx
    rsi = t162;

    // 0x141d2319b: mov rcx, rsi
    rcx = v5065;

    // 0x141d2319e: shr rcx, 0x3c
    rcx = t163;

    // 0x141d231a2: mov rbx, rsi
    rbx = v5065;

    // 0x141d231a5: shr rbx, 0x20
    rbx = t164;

    // 0x141d231a9: shr rbx, cl
    rbx = t165;

    // 0x141d231b6: xor rcx, rdi
    rcx = t166;

    // 0x141d231b9: xor rbx, rsi
    rbx = t167;

    // 0x141d231bc: imul rbx, rdx
    rbx = t168;

    // 0x141d231c0: xor rbx, rax
    rbx = t169;

    // 0x141d231cd: xor rdx, rbx
    rdx = t170;

    // 0x141d231da: add rdi, r12
    rdi = v4876;

    // 0x141d231e7: sub rbx, rdi
    rbx = v5149;

    // 0x141d231f7: or rdx, rcx
    rdx = t171;

    // 0x141d231fa: sete dl
    rdx = t172;

    // 0x141d23207: mov r15, r11
    r15 = v4943;

    // 0x141d2320a: xor r15, rsi
    r15 = t173;

    // 0x141d2320d: imul r15, rsi
    r15 = t174;

    // 0x141d23211: mov rcx, r15
    rcx = v5196;

    // 0x141d23214: shr rcx, 0x3c
    rcx = t175;

    // 0x141d23218: mov r13, r15
    r13 = v5196;

    // 0x141d2321b: shr r13, 0x20
    r13 = t176;

    // 0x141d2321f: shr r13, cl
    r13 = t177;

    // 0x141d23222: xor r13, r15
    r13 = t178;

    // 0x141d23225: imul r13, rsi
    r13 = t179;

    // 0x141d23229: and dl, r8b
    rdx = t180;

    // 0x141d2322c: xor r13, rax
    r13 = t181;

    // 0x141d2323f: sete r15b
    r15 = t182;

    // 0x141d2324d: xor r11, r13
    r11 = t183;

    // 0x141d23250: imul r11, r13
    r11 = t184;

    // 0x141d23254: mov rcx, r11
    rcx = v5278;

    // 0x141d23257: shr rcx, 0x3c
    rcx = t185;

    // 0x141d2325b: mov rsi, r11
    rsi = v5278;

    // 0x141d2325e: shr rsi, 0x20
    rsi = t186;

    // 0x141d23262: shr rsi, cl
    rsi = t187;

    // 0x141d23265: xor rsi, r11
    rsi = t188;

    // 0x141d23268: imul rsi, r13
    rsi = t189;

    // 0x141d2326c: xor rsi, rax
    rsi = t190;

    // 0x141d2326f: mov rax, rsi
    rax = v5318;

    // 0x141d23272: sub rax, r12
    rax = v5325;

    // 0x141d23275: sub rax, rbp
    rax = v5327;

    // 0x141d23278: sub rax, r9
    rax = v5335;

    // 0x141d2327b: sub rax, rbx
    rax = v5343;

    // 0x141d23288: add rcx, rax
    rcx = t191;

    // 0x141d23291: mov r13, qword ptr [rsp + 0x38]
    r13 = v2673;

    // 0x141d23296: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x141d2329f: add rdi, rax
    rdi = v5380;

    // 0x141d232a2: add rdi, rbx
    rdi = v5393;

    // 0x141d232a9: add rdi, rcx
    rdi = v5401;

    // 0x141d232ac: mov r11, r15
    r11 = v5371;

    // 0x141d232af: or r11, r14
    r11 = v5159;

    // 0x141d232b2: mov r12, qword ptr [rsp + 0x40]
    r12 = v3179;

    // 0x141d232ba: mov rcx, qword ptr [rsp + 0x30]
    rcx = v3198;

    // 0x141d232bf: or r8, rcx
    r8 = v5439;

    // 0x141d232c2: mov r14, qword ptr [rsp + 0x48]
    r14 = v4781;

    // 0x141d232c7: or rcx, r14
    rcx = t192;

    // 0x141d232ca: mov rbx, qword ptr [rsp + 0x58]
    rbx = v4668;

    // 0x141d232cf: or rcx, rbx
    rcx = t193;

    // 0x141d232d2: mov rdx, qword ptr [rsp + 0x10]
    rdx = v4581;

    // 0x141d232d7: or rcx, rdx
    rcx = t194;

    // 0x141d232da: or rcx, r11
    rcx = v5468;

    // 0x141d232e7: imul rax, rcx
    rax = t195;

    // 0x141d232f5: add r9, rax
    r9 = t196;

    // 0x141d232f8: imul r9, qword ptr [rsp + 8]
    r9 = t197;

    // 0x141d232fe: or r8, r14
    r8 = t198;

    // 0x141d23301: or r8, rbx
    r8 = t199;

    // 0x141d23304: or r8, rdx
    r8 = t200;

    // 0x141d23307: or r8, r15
    r8 = v5516;

    // 0x141d23314: imul rbx, r8
    rbx = t201;

    // 0x141d23322: mov rax, r8
    rax = v5523;

    // 0x141d23325: mul rdx
    rax = t202;
    rdx = t203;

    // 0x141d23328: add rdx, rbx
    rdx = t204;

    // 0x141d23335: add rax, rbx
    rax = t205;

    // 0x141d23342: adc rbx, rdx
    rbx = t206;

    // 0x141d23385: add rdx, rbx
    rdx = v5639;

    // 0x141d23388: add rdx, r9
    rdx = v5645;

    // 0x141d23393: mov rax, r12
    rax = v5430;

    // 0x141d233a2: or rax, r15
    rax = v5705;

    // 0x141d233af: imul rdx, rax
    rdx = v5719;

    // 0x141d233c0: imul rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x141d233cf: mov rdx, qword ptr [rsp + 0x60]
    rdx = v3726;

    // 0x141d233d4: shl edx, 0xc
    rdx = t207;

    // 0x141d233d7: add edx, dword ptr [rsp + 4]
    rdx = t207;

    // 0x141d233e0: and edx, eax
    rdx = t208;

    // 0x141d233e2: movzx eax, byte ptr [rsp + 2]
    rax = t209;

    // 0x141d233e7: shl eax, 0x18
    rax = t210;

    // 0x141d233ea: or edx, eax
    rdx = t211;

    // 0x141d233f6: imul rax, rdx
    rax = t212;

    // 0x141d233fa: mov r9, rdx
    r9 = v5791;

    // 0x141d23407: imul rdx, r9
    rdx = t213;

    // 0x141d2340b: mov rbx, qword ptr [rsp + 0x68]
    rbx = v2834;

    // 0x141d23410: sub rax, rbx
    rax = v5800;

    // 0x141d23413: mov r12, qword ptr [rsp + 0x70]
    r12 = v3259;

    // 0x141d2341c: sub rdx, rbx
    rdx = v5808;

    // 0x141d2342d: add rbx, rax
    rbx = v5824;

    // 0x141d23430: sub rdx, rax
    rdx = v5828;

    // 0x141d23433: mov rbp, qword ptr [rsp + 0x20]
    rbp = v4534;

    // 0x141d2343c: add rax, rdx
    rax = v5860;

    // 0x141d2343f: sub r9, rax
    r9 = v5838;

    // 0x141d23442: mov rdi, qword ptr [rsp + 0x18]
    rdi = v4838;

    // 0x141d2344b: add rax, r9
    rax = v5882;

    // 0x141d23455: add rdx, rbx
    rdx = v5842;

    // 0x141d23458: add rdx, r9
    rdx = v5882;

    // 0x141d2345b: add rdx, rax
    rdx = v5902;

    // 0x141d2346f: imul rax, rcx
    rax = t214;

    // 0x141d2347d: add rcx, rax
    rcx = t215;

    // 0x141d23499: imul rcx, r8
    rcx = t216;

    // 0x141d234a7: mov rax, r8
    rax = v5523;

    // 0x141d234aa: mul rdx
    rax = t217;
    rdx = t218;

    // 0x141d234ad: add rdx, rcx
    rdx = t219;

    // 0x141d234ba: add rax, rcx
    rax = t220;

    // 0x141d234c7: adc rcx, rdx
    rcx = t221;

    // 0x141d234ca: mov rdx, qword ptr [rsp + 0x30]
    rdx = v5604;

    // 0x141d234e1: add rdx, rcx
    rdx = v6017;

    // 0x141d234e4: add rdx, r8
    rdx = v6023;

    // 0x141d23507: mov r8, qword ptr [rsp + 0x78]
    r8 = v3157;

    // 0x141d2351a: sub rcx, rax
    rcx = v6086;

    // 0x141d23521: add rcx, rax
    rcx = v6082;

    // 0x141d2352e: sub rax, rcx
    rax = v6108;

    // 0x141d23535: sub r10, rcx
    r10 = v4867;

    // 0x141d23538: sub r10, rax
    r10 = v6122;

    // 0x141d23545: add rdx, r10
    rdx = t222;

    // 0x141d23548: mov r9, rdi
    r9 = v5880;

    // 0x141d23553: add rdi, rcx
    rdi = v6100;

    // 0x141d23556: sub rsi, rcx
    rsi = v5318;

    // 0x141d23559: sub rsi, rax
    rsi = v6164;

    // 0x141d23566: sub rax, rdi
    rax = v6180;

    // 0x141d23569: mov r10, qword ptr [rsp + 0x50]
    r10 = v5159;

    // 0x141d23572: sub rsi, rdx
    rsi = v6172;

    // 0x141d23575: sub rsi, rax
    rsi = v6196;

    // 0x141d23582: add rcx, rsi
    rcx = t223;

    // 0x141d23585: add rdi, qword ptr [rsp + 0x28]
    rdi = v5380;

    // 0x141d2358a: add rdi, rax
    rdi = v6222;

    // 0x141d2359e: add rax, rcx
    rax = v6240;

    // 0x141d235c0: add rcx, rax
    rcx = v6277;

    // 0x141d235c7: sub rax, rcx
    rax = v6273;

    // 0x141d235ca: add r14, rax
    r14 = v5573;

    // 0x141d235d1: sub rax, r14
    rax = v6291;

    // 0x141d235de: add rdx, rax
    rdx = v6319;

    // 0x141d235e5: sub rax, rdx
    rax = v6311;

    // 0x141d235f2: add rsi, rax
    rsi = v6341;

    // 0x141d23607: sub rax, rsi
    rax = v6333;

    // 0x141d2360a: add rax, rdi
    rax = v6355;

    // 0x141d23611: add r8, qword ptr [r13 + 0xc0]
    r8 = v2390;

    // 0x141d23618: add r8, rcx
    r8 = v6381;

    // 0x141d2361b: add r8, r14
    r8 = v6389;

    // 0x141d2361e: add r8, rdx
    r8 = v6397;

    // 0x141d23621: add r8, rsi
    r8 = v6405;

    // 0x141d23624: add r8, rax
    r8 = v6413;

    // 0x141d23639: mov r12, r13
    r12 = v5378;

    // 0x141d23643: pop rbp
    rbp = v2057;

    // 0x142796e82: mov rbp, rsp
    rbp = v6462;

    // 0x142796e8c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142796e94: mov rdi, qword ptr [r12 + 0x198]
    rdi = v6252;

    // 0x142796ec8: mov rax, rdi
    rax = v6486;

    // 0x142796ed8: mov rdi, rsi
    rdi = v6532;

    // 0x142796eeb: imul r8, rdx
    r8 = v6552;

    // 0x142796eef: mov r10, rdx
    r10 = v6528;

    // 0x142796f1d: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x142796f22: add rdi, r9
    rdi = t224;

    // 0x142796f39: mov rdi, rsi
    rdi = v6532;

    // 0x142796f4c: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v5735;

    // 0x142796f5b: add rdi, r9
    rdi = t225;

    // 0x142796f65: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142796f6d: add rdi, r9
    rdi = t226;

    // 0x142796f9c: add rdx, rdi
    rdx = v6769;

    // 0x142796fd1: imul r8, r10
    r8 = v6835;

    // 0x142796ff2: add rdx, rdi
    rdx = v6881;

    // 0x142796ff9: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v5922;

    // 0x142797006: mov r9, rdx
    r9 = v6912;

    // 0x14279700c: mov r11, rdx
    r11 = v6912;

    // 0x142797028: mov r12, r10
    r12 = v6952;

    // 0x142797036: add r12, r15
    r12 = v6976;

    // 0x142797040: mov rdi, r14
    rdi = v6988;

    // 0x142797047: add rdi, r12
    rdi = v6980;

    // 0x1427970b6: mov r14, rsi
    r14 = v7018;

    // 0x14279718c: mov r12, qword ptr [rbp - 0x50]
    r12 = v6447;

    // 0x142797190: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1427971bb: mov rdi, rcx
    rdi = v7590;

    // 0x1427971be: mov r8, rcx
    r8 = v7590;

    // 0x1427971c8: mov rcx, rdi
    rcx = v7605;

    // 0x1427971cf: mov r9, rdi
    r9 = v7605;

    // 0x1427971d6: shr r9, cl
    r9 = v7620;

    // 0x1427971ed: mov r14, r9
    r14 = v7651;

    // 0x1427971fa: mov rdi, r8
    rdi = v7596;

    // 0x142797204: mov rcx, rdi
    rcx = v7668;

    // 0x14279720b: mov r9, rdi
    r9 = v7668;

    // 0x14279721f: mov r11, r8
    r11 = v7596;

    // 0x142797229: mov rcx, r8
    rcx = v7708;

    // 0x142797230: mov r10, r8
    r10 = v7708;

    // 0x142797262: mov rsi, r11
    rsi = v7699;

    // 0x142797265: mov r10, r11
    r10 = v7699;

    // 0x142797276: mov rcx, rsi
    rcx = v7799;

    // 0x14279727d: mov r8, rsi
    r8 = v7799;

    // 0x14279729e: mov r15, qword ptr [rbp - 8]
    r15 = v6528;

    // 0x1427972a2: imul rbx, r15
    rbx = v7636;

    // 0x1427972dd: mov rcx, r10
    rcx = v7933;

    // 0x1427972e4: mov r11, r10
    r11 = v7933;

    // 0x1427972ee: mov rcx, r12
    rcx = v7548;

    // 0x1427972f1: mov rdx, qword ptr [r12]
    rdx = v5583;

    // 0x1427972f9: mov rdx, qword ptr [r12 + 8]
    rdx = v5498;

    // 0x142797305: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x14279730a: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x142797315: mov r8, qword ptr [rcx + 0x120]
    r8 = v2057;

    // 0x14279731c: mov rcx, qword ptr [rcx + 0x158]
    rcx = v2059;

    // 0x14279734d: mov r10, rcx
    r10 = v8057;

    // 0x14279735a: mov r9, r8
    r9 = v8005;

    // 0x14279735d: xor r9, rax
    r9 = t227;

    // 0x142797360: imul r9, rax
    r9 = t228;

    // 0x142797364: mov rcx, r9
    rcx = v8072;

    // 0x142797367: shr rcx, 0x3c
    rcx = t229;

    // 0x14279736b: mov rdx, r9
    rdx = v8072;

    // 0x14279736e: shr rdx, 0x20
    rdx = t230;

    // 0x142797372: shr rdx, cl
    rdx = t231;

    // 0x142797378: mov rbx, r10
    rbx = v8101;

    // 0x14279737f: xor rdx, r9
    rdx = t232;

    // 0x142797382: imul rdx, rax
    rdx = t233;

    // 0x142797390: mov r9, r8
    r9 = v8005;

    // 0x142797393: xor r9, rax
    r9 = t234;

    // 0x142797396: imul r9, rax
    r9 = t235;

    // 0x14279739a: mov rcx, r9
    rcx = v8143;

    // 0x14279739d: shr rcx, 0x3c
    rcx = t236;

    // 0x1427973a1: mov r11, r9
    r11 = v8143;

    // 0x1427973a4: shr r11, 0x20
    r11 = t237;

    // 0x1427973a8: shr r11, cl
    r11 = t238;

    // 0x1427973ab: xor r11, r9
    r11 = t239;

    // 0x1427973ae: imul r11, rax
    r11 = t240;

    // 0x1427973b2: xor r11, rdx
    r11 = t241;

    // 0x1427973bf: xor r10, r11
    r10 = t242;

    // 0x1427973cc: mov r9, r8
    r9 = v8005;

    // 0x1427973cf: xor r9, rax
    r9 = t243;

    // 0x1427973d2: imul r9, rax
    r9 = t244;

    // 0x1427973d6: mov rcx, r9
    rcx = v8210;

    // 0x1427973d9: shr rcx, 0x3c
    rcx = t245;

    // 0x1427973dd: mov r11, r9
    r11 = v8210;

    // 0x1427973e0: shr r11, 0x20
    r11 = t246;

    // 0x1427973e4: shr r11, cl
    r11 = t247;

    // 0x1427973e7: xor r11, r9
    r11 = t248;

    // 0x1427973ea: imul r11, rax
    r11 = t249;

    // 0x1427973ee: xor r11, rdx
    r11 = t250;

    // 0x1427973fb: xor rax, r11
    rax = t251;

    // 0x142797402: mov r11, r15
    r11 = v7855;

    // 0x142797408: mov r15, qword ptr [rbp - 0x38]
    r15 = v6526;

    // 0x142797419: sub r9, rsi
    r9 = v8283;

    // 0x142797423: imul r9, rcx
    r9 = v8285;

    // 0x142797427: or rax, r10
    rax = t252;

    // 0x14279742a: sete al
    rax = t253;

    // 0x14279742d: and al, r11b
    rax = t254;

    // 0x14279743a: mov r11, r8
    r11 = v8005;

    // 0x14279743d: xor r11, r10
    r11 = t255;

    // 0x142797440: imul r11, r10
    r11 = t256;

    // 0x142797444: mov rcx, r11
    rcx = v8337;

    // 0x142797447: shr rcx, 0x3c
    rcx = t257;

    // 0x14279744b: mov rbx, r11
    rbx = v8337;

    // 0x14279744e: shr rbx, 0x20
    rbx = t258;

    // 0x142797452: shr rbx, cl
    rbx = t259;

    // 0x142797455: xor rbx, r11
    rbx = t260;

    // 0x142797458: imul rbx, r10
    rbx = t261;

    // 0x14279745c: xor rbx, rdx
    rbx = t262;

    // 0x142797471: sete cl
    rcx = t263;

    // 0x142797474: movzx eax, al
    rax = t264;

    // 0x142797477: and ecx, eax
    rcx = t265;

    // 0x142797479: mov r10, rcx
    r10 = v8403;

    // 0x142797486: xor r8, rax
    r8 = t266;

    // 0x142797489: imul r8, rax
    r8 = t267;

    // 0x14279748d: mov rcx, r8
    rcx = v8421;

    // 0x142797490: shr rcx, 0x3c
    rcx = t268;

    // 0x142797494: mov r11, r8
    r11 = v8421;

    // 0x142797497: shr r11, 0x20
    r11 = t269;

    // 0x14279749b: shr r11, cl
    r11 = t270;

    // 0x14279749e: xor r11, r8
    r11 = t271;

    // 0x1427974a1: imul r11, rax
    r11 = t272;

    // 0x1427974a5: xor r11, rdx
    r11 = t273;

    // 0x1427974af: add r9, rsi
    r9 = v8306;

    // 0x1427974b2: mov rax, r11
    rax = v8461;

    // 0x1427974b5: sub rax, r9
    rax = t274;

    // 0x1427974c2: add r14, rax
    r14 = t275;

    // 0x1427974c5: imul r14, r10
    r14 = t276;

    // 0x1427974c9: mov r13, r10
    r13 = v8410;

    // 0x1427974da: mov rsi, r12
    rsi = v7990;

    // 0x1427974dd: xor rsi, rax
    rsi = t277;

    // 0x1427974e0: imul rsi, rax
    rsi = t278;

    // 0x1427974e4: mov rcx, rsi
    rcx = v8535;

    // 0x1427974e7: shr rcx, 0x3c
    rcx = t279;

    // 0x1427974eb: mov r8, rsi
    r8 = v8535;

    // 0x1427974ee: shr r8, 0x20
    r8 = t280;

    // 0x1427974f2: shr r8, cl
    r8 = t281;

    // 0x1427974f5: add r14, r9
    r14 = t282;

    // 0x1427974f8: xor r8, rsi
    r8 = t283;

    // 0x1427974fb: imul r8, rax
    r8 = t284;

    // 0x142797509: mov r9, r12
    r9 = v7990;

    // 0x14279750c: xor r9, rsi
    r9 = t285;

    // 0x14279750f: imul r9, rsi
    r9 = t286;

    // 0x142797513: mov rcx, r9
    rcx = v8594;

    // 0x142797516: shr rcx, 0x3c
    rcx = t287;

    // 0x14279751a: mov rax, r9
    rax = v8594;

    // 0x14279751d: shr rax, 0x20
    rax = t288;

    // 0x142797521: shr rax, cl
    rax = t289;

    // 0x142797524: xor rax, r9
    rax = t290;

    // 0x142797527: imul rax, rsi
    rax = t291;

    // 0x14279752b: xor r8, rax
    r8 = t292;

    // 0x142797538: xor rsi, r8
    rsi = t293;

    // 0x142797545: mov r10, r12
    r10 = v7990;

    // 0x142797548: xor r10, r9
    r10 = t294;

    // 0x14279754b: imul r10, r9
    r10 = t295;

    // 0x14279754f: mov rcx, r10
    rcx = v8661;

    // 0x142797552: shr rcx, 0x3c
    rcx = t296;

    // 0x142797556: mov r8, r10
    r8 = v8661;

    // 0x142797559: shr r8, 0x20
    r8 = t297;

    // 0x14279755d: shr r8, cl
    r8 = t298;

    // 0x142797560: xor r8, r10
    r8 = t299;

    // 0x142797563: imul r8, r9
    r8 = t300;

    // 0x142797567: xor r8, rax
    r8 = t301;

    // 0x142797574: mov r10, r12
    r10 = v7990;

    // 0x142797577: xor r10, r9
    r10 = t302;

    // 0x14279757a: imul r10, r9
    r10 = t303;

    // 0x14279757e: mov rcx, r10
    rcx = v8719;

    // 0x142797581: shr rcx, 0x3c
    rcx = t304;

    // 0x142797585: mov r11, r10
    r11 = v8719;

    // 0x142797588: shr r11, 0x20
    r11 = t305;

    // 0x14279758c: shr r11, cl
    r11 = t306;

    // 0x142797599: xor rcx, r8
    rcx = t307;

    // 0x14279759c: or rcx, rsi
    rcx = t308;

    // 0x14279759f: xor r11, r10
    r11 = t309;

    // 0x1427975a2: imul r11, r9
    r11 = t310;

    // 0x1427975a6: xor r11, rax
    r11 = t311;

    // 0x1427975b3: xor r8, r11
    r8 = t312;

    // 0x1427975b6: mov r10, r15
    r10 = v8274;

    // 0x1427975bc: mov r11, qword ptr [rbp - 0x18]
    r11 = v6743;

    // 0x1427975cd: sub rsi, r14
    rsi = t313;

    // 0x1427975df: or r8, rcx
    r8 = t314;

    // 0x1427975e2: sete r9b
    r9 = t315;

    // 0x1427975e6: mov rbx, r9
    rbx = v8845;

    // 0x1427975f3: mov r9, r12
    r9 = v7990;

    // 0x1427975f6: xor r9, r8
    r9 = t316;

    // 0x1427975f9: imul r9, r8
    r9 = t317;

    // 0x1427975fd: mov rcx, r9
    rcx = v8860;

    // 0x142797600: shr rcx, 0x3c
    rcx = t318;

    // 0x142797604: mov r15, r9
    r15 = v8860;

    // 0x142797607: shr r15, 0x20
    r15 = t319;

    // 0x14279760b: shr r15, cl
    r15 = t320;

    // 0x142797615: xor r15, r9
    r15 = t321;

    // 0x142797618: imul r15, r8
    r15 = t322;

    // 0x14279761c: xor r15, rax
    r15 = t323;

    // 0x142797626: mov rcx, r15
    rcx = v8918;

    // 0x142797629: sub rcx, r14
    rcx = t324;

    // 0x14279762c: sub rcx, rsi
    rcx = v8938;

    // 0x142797639: add rdx, rcx
    rdx = t325;

    // 0x14279764f: mov rbx, r10
    rbx = v8791;

    // 0x14279765f: mov r10, r12
    r10 = v7990;

    // 0x142797662: xor r10, r9
    r10 = t326;

    // 0x142797665: imul r10, r9
    r10 = t327;

    // 0x142797669: mov rcx, r10
    rcx = v9000;

    // 0x14279766c: shr rcx, 0x3c
    rcx = t328;

    // 0x142797670: mov r8, r10
    r8 = v9000;

    // 0x142797673: shr r8, 0x20
    r8 = t329;

    // 0x142797677: shr r8, cl
    r8 = t330;

    // 0x14279767a: xor r8, r10
    r8 = t331;

    // 0x142797687: mov r11, r12
    r11 = v7990;

    // 0x14279768a: xor r11, r10
    r11 = t332;

    // 0x14279768d: imul r11, r10
    r11 = t333;

    // 0x142797691: mov rcx, r11
    rcx = v9047;

    // 0x142797694: shr rcx, 0x3c
    rcx = t334;

    // 0x142797698: mov r15, r11
    r15 = v9047;

    // 0x14279769b: shr r15, 0x20
    r15 = t335;

    // 0x14279769f: shr r15, cl
    r15 = t336;

    // 0x1427976a2: imul r8, r9
    r8 = t337;

    // 0x1427976a6: xor r15, r11
    r15 = t338;

    // 0x1427976a9: imul r15, r10
    r15 = t339;

    // 0x1427976ad: xor r8, r15
    r8 = t340;

    // 0x1427976ba: mov r10, r12
    r10 = v7990;

    // 0x1427976bd: xor r10, r9
    r10 = t341;

    // 0x1427976c0: imul r10, r9
    r10 = t342;

    // 0x1427976c4: mov rcx, r10
    rcx = v9109;

    // 0x1427976c7: shr rcx, 0x3c
    rcx = t343;

    // 0x1427976cb: mov r11, r10
    r11 = v9109;

    // 0x1427976ce: shr r11, 0x20
    r11 = t344;

    // 0x1427976d2: shr r11, cl
    r11 = t345;

    // 0x1427976df: xor rcx, r8
    rcx = t346;

    // 0x1427976e2: xor r11, r10
    r11 = t347;

    // 0x1427976e5: imul r11, r9
    r11 = t348;

    // 0x1427976e9: xor r11, r15
    r11 = t349;

    // 0x1427976f6: xor r8, r11
    r8 = t350;

    // 0x1427976f9: or r8, rcx
    r8 = t351;

    // 0x142797706: mov r10, r12
    r10 = v7990;

    // 0x142797709: xor r10, r9
    r10 = t352;

    // 0x14279770c: imul r10, r9
    r10 = t353;

    // 0x142797710: mov rcx, r10
    rcx = v9192;

    // 0x142797713: shr rcx, 0x3c
    rcx = t354;

    // 0x142797717: mov r11, r10
    r11 = v9192;

    // 0x14279771a: shr r11, 0x20
    r11 = t355;

    // 0x14279771e: shr r11, cl
    r11 = t356;

    // 0x142797721: xor r11, r10
    r11 = t357;

    // 0x142797724: imul r11, r9
    r11 = t358;

    // 0x142797728: xor r11, r15
    r11 = t359;

    // 0x142797735: xor rcx, r11
    rcx = t360;

    // 0x142797742: add rbx, r14
    rbx = v8564;

    // 0x14279774f: sub r9, rbx
    r9 = t361;

    // 0x142797761: or rcx, r8
    rcx = t362;

    // 0x142797764: sete r10b
    r10 = t363;

    // 0x142797772: xor r12, r11
    r12 = t364;

    // 0x142797775: imul r12, r11
    r12 = t365;

    // 0x142797779: mov rcx, r12
    rcx = v9319;

    // 0x14279777c: shr rcx, 0x3c
    rcx = t366;

    // 0x142797780: mov rdi, r12
    rdi = v9319;

    // 0x142797783: shr rdi, 0x20
    rdi = t367;

    // 0x142797787: shr rdi, cl
    rdi = t368;

    // 0x142797794: mov r8, qword ptr [rbp - 0x10]
    r8 = v6777;

    // 0x14279779f: mov r10, rax
    r10 = v9354;

    // 0x1427977a6: xor rdi, r12
    rdi = t369;

    // 0x1427977a9: imul rdi, r11
    rdi = t370;

    // 0x1427977ad: xor rdi, r15
    rdi = t371;

    // 0x1427977b4: sub rdi, r14
    rdi = t372;

    // 0x1427977b7: sub rdi, rsi
    rdi = v9403;

    // 0x1427977ba: sub rdi, rdx
    rdi = v9411;

    // 0x1427977bd: sub rdi, r9
    rdi = v9419;

    // 0x1427977ca: add rax, rdi
    rax = t373;

    // 0x1427977cd: add rbx, qword ptr [rbp - 0x58]
    rbx = t374;

    // 0x1427977d1: add rbx, r9
    rbx = v9445;

    // 0x1427977de: add rcx, rbx
    rcx = t375;

    // 0x1427977e5: add rcx, rax
    rcx = v9463;

    // 0x1427977ec: mov rax, r13
    rax = v8511;

    // 0x1427977ef: or rax, qword ptr [rbp - 0x40]
    rax = t376;

    // 0x1427977f3: mov r12, rax
    r12 = v9496;

    // 0x142797828: mov rsi, r8
    rsi = v9352;

    // 0x142797835: mov rax, r8
    rax = v9352;

    // 0x142797866: mov rdi, r8
    rdi = v9352;

    // 0x142797873: mov r13, r8
    r13 = v9352;

    // 0x1427978e5: mov r14, qword ptr [rbp - 0x30]
    r14 = v6893;

    // 0x1427978e9: mov r15, qword ptr [rbp - 0x20]
    r15 = v7861;

    // 0x142797919: btr rsi, 0x3f
    rsi = v9851;

    // 0x14279791e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7992;

    // 0x142797922: sub rsi, rcx
    rsi = t377;

    // 0x142797925: add rsi, rax
    rsi = v9996;

    // 0x142797928: imul rsi, r12
    rsi = t378;

    // 0x14279792c: add rsi, rcx
    rsi = t379;

    // 0x14279792f: mov rax, qword ptr [rbp - 0x98]
    rax = v7880;

    // 0x142797936: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8461;

    // 0x14279793d: sub rcx, rax
    rcx = t380;

    // 0x14279794a: add rdi, rcx
    rdi = t381;

    // 0x14279794d: mov r15, qword ptr [rbp - 0x68]
    r15 = v8410;

    // 0x142797951: imul rdi, r15
    rdi = t382;

    // 0x142797955: add rdi, rax
    rdi = t383;

    // 0x142797962: sub rax, rdi
    rax = t384;

    // 0x142797965: mov r11, qword ptr [rbp - 0x78]
    r11 = v8814;

    // 0x14279796d: mov rdx, rax
    rdx = v10072;

    // 0x14279798d: add r8, r14
    r8 = v10095;

    // 0x142797990: mov rax, qword ptr [rbp - 0x40]
    rax = v8293;

    // 0x142797994: imul r8, rax
    r8 = v10097;

    // 0x1427979ac: imul r8, r15
    r8 = t385;

    // 0x1427979b4: sub r14, r8
    r14 = t386;

    // 0x1427979c1: add r10, r14
    r10 = t387;

    // 0x1427979c8: or r11, qword ptr [rbp - 0x18]
    r11 = v9277;

    // 0x1427979cc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8889;

    // 0x1427979d0: mov r8, rcx
    r8 = v10184;

    // 0x1427979d3: or r8, r11
    r8 = v10177;

    // 0x1427979e0: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7977;

    // 0x1427979e7: imul r9, rbx
    r9 = t388;

    // 0x1427979eb: sub rbx, rsi
    rbx = t389;

    // 0x1427979f2: sub r9, rsi
    r9 = t390;

    // 0x1427979f5: sub r9, rbx
    r9 = v10215;

    // 0x1427979f8: add rbx, rsi
    rbx = v10016;

    // 0x1427979fb: mov r13, qword ptr [rbp - 8]
    r13 = v9354;

    // 0x142797a03: add rbx, r9
    rbx = v10231;

    // 0x142797a06: mov r12, qword ptr [rbp - 0x50]
    r12 = v6447;

    // 0x142797a0a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9475;

    // 0x142797a17: or r11, rax
    r11 = v10105;

    // 0x142797a1a: mov rax, qword ptr [rbp - 0x88]
    rax = v8918;

    // 0x142797a21: sub rax, rdi
    rax = t391;

    // 0x142797a24: sub rax, rdx
    rax = v10288;

    // 0x142797a31: add r9, rax
    r9 = t392;

    // 0x142797a38: sub r14, r10
    r14 = v10155;

    // 0x142797a45: add rsi, r14
    rsi = t393;

    // 0x142797a4c: or rcx, r15
    rcx = v10046;

    // 0x142797a4f: or r11, r13
    r11 = v10279;

    // 0x142797a52: mov rdx, r13
    rdx = v10239;

    // 0x142797a55: or rcx, r11
    rcx = t394;

    // 0x142797a69: mov r15, qword ptr [rbp - 0xd8]
    r15 = v6625;

    // 0x142797a70: imul r15, rcx
    r15 = t395;

    // 0x142797a74: add r15, r11
    r15 = t396;

    // 0x142797a7c: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t397;

    // 0x142797a84: add rcx, r11
    rcx = t398;

    // 0x142797a9d: mov rax, qword ptr [rbp - 0xa8]
    rax = v7532;

    // 0x142797ab4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9496;

    // 0x142797ab8: imul r15, rcx
    r15 = t399;

    // 0x142797abc: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6912;

    // 0x142797ac6: sub r13, r15
    r13 = t400;

    // 0x142797ac9: or r8, rdx
    r8 = v10354;

    // 0x142797ad0: add r13, r15
    r13 = v10452;

    // 0x142797ad3: add r13, rax
    r13 = t401;

    // 0x142797ade: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v6615;

    // 0x142797aec: imul rbx, rcx
    rbx = t402;

    // 0x142797af0: mov r15, qword ptr [rbp - 0xe0]
    r15 = v6707;

    // 0x142797af7: sub r15, rbx
    r15 = t403;

    // 0x142797afe: add rbx, r11
    rbx = t404;

    // 0x142797b01: add rbx, r15
    rbx = v10540;

    // 0x142797b0c: mov rax, qword ptr [rbp - 0x20]
    rax = v10072;

    // 0x142797b1e: sub rbx, r8
    rbx = v10571;

    // 0x142797b21: sub rbx, rdi
    rbx = t405;

    // 0x142797b24: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9385;

    // 0x142797b28: sub rcx, rdi
    rcx = t406;

    // 0x142797b2b: sub rcx, rax
    rcx = v10591;

    // 0x142797b2e: sub rcx, r9
    rcx = v10599;

    // 0x142797b31: mov rax, qword ptr [rbp - 0x18]
    rax = v9277;

    // 0x142797b39: sub rcx, rbx
    rcx = v10607;

    // 0x142797b46: add rdx, rcx
    rdx = t407;

    // 0x142797b49: add rdi, qword ptr [rbp - 0x58]
    rdi = t408;

    // 0x142797b4d: add rdi, r8
    rdi = v10639;

    // 0x142797b50: add rdi, rbx
    rdi = v10647;

    // 0x142797b5d: add r8, rdi
    r8 = t409;

    // 0x142797b60: mov rcx, qword ptr [rbp - 8]
    rcx = v9354;

    // 0x142797b68: add r8, rdx
    r8 = v10665;

    // 0x142797b82: sub r14, rsi
    r14 = v10318;

    // 0x142797b8f: add rdi, r14
    rdi = t410;

    // 0x142797b96: sub r14, rdi
    r14 = v10704;

    // 0x142797ba3: add r8, r14
    r8 = t411;

    // 0x142797baa: add rdx, qword ptr [rbp - 0xb8]
    rdx = v7550;

    // 0x142797bb5: add rdx, qword ptr [rbp - 0x28]
    rdx = t412;

    // 0x142797bb9: add rdx, r10
    rdx = v10764;

    // 0x142797bbc: add rdx, rsi
    rdx = v10772;

    // 0x142797bbf: add rdx, rdi
    rdx = v10780;

    // 0x142797bc2: add rdx, r8
    rdx = v10788;

    // 0x142797bcf: add rax, rdx
    rax = t413;

    // 0x142797bd2: add rax, qword ptr [rbp - 0x10]
    rax = t414;

    // 0x142797bdd: pop rbp
    rbp = v6457;

    // 0x14041a69c: mov rsp, r12
    rsp = v10253;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10245;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10379;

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
    r9 = v10402;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10493;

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
    r10 = v5957;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10548;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v10848;

    // 0x1401b0df3: mov r8, rcx
    r8 = v10848;

    // 0x1401b0df6: imul r8, rax
    r8 = t415;

    // 0x1401b0dfa: mov r14, r8
    r14 = v11000;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t416;

    // 0x1401b0e01: mov rcx, r8
    rcx = v11000;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t417;

    // 0x1401b0e08: mov r15, r14
    r15 = v11006;

    // 0x1401b0e0b: shr r15, cl
    r15 = t418;

    // 0x1401b0e17: xor r15, r8
    r15 = t419;

    // 0x1401b0e1a: imul r15, rax
    r15 = t420;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t421;

    // 0x1401b0e21: shr r14, cl
    r14 = t422;

    // 0x1401b0e24: xor r14, r8
    r14 = t423;

    // 0x1401b0e27: imul r14, rax
    r14 = t424;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t425;

    // 0x1401b0e38: imul rcx, r14
    rcx = t426;

    // 0x1401b0e46: xor rax, rcx
    rax = t427;

    // 0x1401b0e51: sub r8, rcx
    r8 = v11099;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t428;

    // 0x1401b0e69: neg rcx
    rcx = t429;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t430;

    // 0x1401b0e89: xor r8, rcx
    r8 = t431;

    // 0x1401b0e96: imul rcx, r15
    rcx = t432;

    // 0x1401b0ea1: neg rcx
    rcx = t433;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t434;

    // 0x1401b0eba: imul rcx, r14
    rcx = t435;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t436;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v11207;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v11195;

    // 0x14027c200: mov rax, rcx
    rax = v11222;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t437;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t438;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t439;
    *(uint8_t*)0x7fff001fee4e = t440;
    *(uint8_t*)0x7fff001fee4d = t441;
    *(uint8_t*)0x7fff001fee4c = t442;
    *(uint8_t*)0x7fff001fee4b = t443;
    *(uint8_t*)0x7fff001fee4a = t444;
    *(uint8_t*)0x7fff001fee49 = t445;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t446;
    *(uint8_t*)0x7fff001fee76 = t447;
    *(uint8_t*)0x7fff001fee75 = t448;
    *(uint8_t*)0x7fff001fee74 = t449;
    *(uint8_t*)0x7fff001fee73 = t450;
    *(uint8_t*)0x7fff001fee72 = t451;
    *(uint8_t*)0x7fff001fee71 = t452;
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
    *(uint8_t*)0x7fff001fee97 = t453;
    *(uint8_t*)0x7fff001fee96 = t454;
    *(uint8_t*)0x7fff001fee95 = t455;
    *(uint8_t*)0x7fff001fee94 = t456;
    *(uint8_t*)0x7fff001fee93 = t457;
    *(uint8_t*)0x7fff001fee92 = t458;
    *(uint8_t*)0x7fff001fee91 = t459;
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
    *(uint8_t*)0x7fff001feecf = t460;
    *(uint8_t*)0x7fff001feece = t461;
    *(uint8_t*)0x7fff001feecd = t462;
    *(uint8_t*)0x7fff001feecc = t463;
    *(uint8_t*)0x7fff001feecb = t464;
    *(uint8_t*)0x7fff001feeca = t465;
    *(uint8_t*)0x7fff001feec9 = t466;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t474;
    *(uint8_t*)0x7fff001fef2e = t475;
    *(uint8_t*)0x7fff001fef2d = t476;
    *(uint8_t*)0x7fff001fef2c = t477;
    *(uint8_t*)0x7fff001fef2b = t478;
    *(uint8_t*)0x7fff001fef2a = t479;
    *(uint8_t*)0x7fff001fef29 = t480;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t481;
    *(uint8_t*)0x7fff001fef3e = t482;
    *(uint8_t*)0x7fff001fef3d = t483;
    *(uint8_t*)0x7fff001fef3c = t484;
    *(uint8_t*)0x7fff001fef3b = t485;
    *(uint8_t*)0x7fff001fef3a = t486;
    *(uint8_t*)0x7fff001fef39 = t487;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t488;
    *(uint8_t*)0x7fff001fef46 = t489;
    *(uint8_t*)0x7fff001fef45 = t490;
    *(uint8_t*)0x7fff001fef44 = t491;
    *(uint8_t*)0x7fff001fef43 = t492;
    *(uint8_t*)0x7fff001fef42 = t493;
    *(uint8_t*)0x7fff001fef41 = t494;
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
    *(uint8_t*)0x7fff001fef67 = t495;
    *(uint8_t*)0x7fff001fef66 = t496;
    *(uint8_t*)0x7fff001fef65 = t497;
    *(uint8_t*)0x7fff001fef64 = t498;
    *(uint8_t*)0x7fff001fef63 = t499;
    *(uint8_t*)0x7fff001fef62 = t500;
    *(uint8_t*)0x7fff001fef61 = t501;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t502;
    *(uint8_t*)0x7fff001fef96 = t503;
    *(uint8_t*)0x7fff001fef95 = t504;
    *(uint8_t*)0x7fff001fef94 = t505;
    *(uint8_t*)0x7fff001fef93 = t506;
    *(uint8_t*)0x7fff001fef92 = t507;
    *(uint8_t*)0x7fff001fef91 = t508;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t509;
    *(uint8_t*)0x7fff001fef9e = t510;
    *(uint8_t*)0x7fff001fef9d = t511;
    *(uint8_t*)0x7fff001fef9c = t512;
    *(uint8_t*)0x7fff001fef9b = t513;
    *(uint8_t*)0x7fff001fef9a = t514;
    *(uint8_t*)0x7fff001fef99 = t515;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t516;
    *(uint8_t*)0x7fff001fefb6 = t517;
    *(uint8_t*)0x7fff001fefb5 = t518;
    *(uint8_t*)0x7fff001fefb4 = t519;
    *(uint8_t*)0x7fff001fefb3 = t520;
    *(uint8_t*)0x7fff001fefb2 = t521;
    *(uint8_t*)0x7fff001fefb1 = t522;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404147ad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141730f54: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141730f65: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d22ad6: push rbp
    *(uint8_t*)0x7fff001fee37 = t495;
    *(uint8_t*)0x7fff001fee36 = t496;
    *(uint8_t*)0x7fff001fee35 = t497;
    *(uint8_t*)0x7fff001fee34 = t498;
    *(uint8_t*)0x7fff001fee33 = t499;
    *(uint8_t*)0x7fff001fee32 = t500;
    *(uint8_t*)0x7fff001fee31 = t501;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d22b15: mov qword ptr [rsp + 0x68], rbx
    *(uint64_t*)0x7fff001fee10 = v2834;

    // 0x141d22b50: mov qword ptr [rsp + 0x80], r8
    *(uint64_t*)0x7fff001fee28 = v2909;

    // 0x141d22c1c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd92d2c1f1c9a019e;

    // 0x141d22c29: mov qword ptr [rsp + 0x78], rax
    *(uint64_t*)0x7fff001fee20 = v3157;

    // 0x141d22c46: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xc00be1f346d88f4b;

    // 0x141d22c4d: mov qword ptr [rsp + 0x30], rsi
    *(uint64_t*)0x7fff001fedd8 = v3198;

    // 0x141d22c5e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xc00be1f346d88f4c;

    // 0x141d22c65: mov dword ptr [rsp + 0x18], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141d22c6e: mov qword ptr [rsp + 0x40], rcx
    *(uint64_t*)0x7fff001fede8 = v3179;

    // 0x141d22c78: mov qword ptr [rsp + 0x70], rax
    *(uint64_t*)0x7fff001fee18 = v3259;

    // 0x141d22c91: mov qword ptr [rsp + 0x28], rcx
    *(uint64_t*)0x7fff001fedd0 = v3286;

    // 0x141d22ca3: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fedb8 = v3307;

    // 0x141d22ca8: mov eax, r15d
    *(bytes<0>*)<sym> = t523;

    // 0x141d22cab: shr eax, 0x18
    *(bytes<0>*)<sym> = t524;

    // 0x141d22cce: mov byte ptr [rsp + 2], al
    *(uint8_t*)0x7fff001fedaa = t525;
    *(uint8_t*)0x7fff001fedaa = t525;

    // 0x141d22ce6: imul r9d, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x141d22ced: shr edi, 0x18
    *(bytes<0>*)<sym> = t527;

    // 0x141d22cf0: mov r10d, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x141d22cf3: shr r10d, 0xc
    *(bytes<0>*)<sym> = t529;

    // 0x141d22d10: lea ecx, [r14 + rbx]
    *(bytes<0>*)<sym> = t528;

    // 0x141d22d14: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001fedb7 = t530;
    *(uint8_t*)0x7fff001fedb6 = t531;
    *(uint8_t*)0x7fff001fedb5 = t532;
    *(uint8_t*)0x7fff001fedb4 = t533;
    *(uint8_t*)0x7fff001fedb3 = t534;
    *(uint8_t*)0x7fff001fedb2 = t535;
    *(uint8_t*)0x7fff001fedb1 = t536;
    *(uint64_t*)0x7fff001fedb0 = v3413;

    // 0x141d22d1b: and edx, r8d
    *(bytes<0>*)<sym> = t537;

    // 0x141d22d20: cmp si, dx
    *(bytes<0>*)<sym> = t538;

    // 0x141d22d2a: lea esi, [rax + rbp]
    *(bytes<0>*)<sym> = t539;

    // 0x141d22d2d: and esi, r8d
    *(bytes<0>*)<sym> = t540;

    // 0x141d22d30: cmp r15w, si
    *(bytes<0>*)<sym> = t541;

    // 0x141d22d34: mov qword ptr [rsp + 0x38], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x141d22d39: seta byte ptr [rsp + 4]
    *(uint8_t*)0x7fff001fedac = t542;
    *(uint8_t*)0x7fff001fedac = t542;

    // 0x141d22d3e: lea r15d, [rax + r10]
    *(bytes<0>*)<sym> = t543;

    // 0x141d22d42: test r15d, 0xfff
    *(bytes<0>*)<sym> = t544;

    // 0x141d22d5a: or r14d, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x141d22d69: add ebp, eax
    *(bytes<0>*)<sym> = t545;

    // 0x141d22d6b: mov r12d, eax
    *(bytes<0>*)<sym> = t545;

    // 0x141d22d86: mov dword ptr [rsp + 4], eax
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x141d22d90: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d22d9c: cmp cx, dx
    *(bytes<0>*)<sym> = t538;

    // 0x141d22da2: sub r13d, eax
    *(bytes<0>*)<sym> = t546;

    // 0x141d22da8: mov qword ptr [rsp + 0x60], r13
    *(uint8_t*)0x7fff001fee0f = t547;
    *(uint8_t*)0x7fff001fee0e = t548;
    *(uint8_t*)0x7fff001fee0d = t549;
    *(uint8_t*)0x7fff001fee0c = t550;
    *(uint8_t*)0x7fff001fee0b = t551;
    *(uint8_t*)0x7fff001fee0a = t552;
    *(uint8_t*)0x7fff001fee09 = t553;
    *(uint64_t*)0x7fff001fee08 = v3726;

    // 0x141d22dad: and ecx, r8d
    *(bytes<0>*)<sym> = t554;

    // 0x141d22db0: sub ebp, eax
    *(bytes<0>*)<sym> = t546;

    // 0x141d22db2: and ebp, r8d
    *(bytes<0>*)<sym> = t555;

    // 0x141d22db5: cmp bp, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d22dcb: cmp bp, si
    *(bytes<0>*)<sym> = t556;

    // 0x141d22dd1: add r11d, eax
    *(bytes<0>*)<sym> = t557;

    // 0x141d22dd4: neg r11d
    *(bytes<0>*)<sym> = t558;

    // 0x141d22dd7: test r11d, 0xfff
    *(bytes<0>*)<sym> = t559;

    // 0x141d22df2: shr edx, 0xc
    *(bytes<0>*)<sym> = t560;

    // 0x141d22df7: and ebx, r8d
    *(bytes<0>*)<sym> = t561;

    // 0x141d22dfa: and esi, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x141d22dfd: and r10d, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x141d22e02: cmp si, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d22e0d: add edx, esi
    *(bytes<0>*)<sym> = t563;

    // 0x141d22e0f: and r8d, edx
    *(bytes<0>*)<sym> = t564;

    // 0x141d22e12: cmp bx, r8w
    *(bytes<0>*)<sym> = t565;

    // 0x141d22e19: test esi, 0xfff
    *(bytes<0>*)<sym> = t554;

    // 0x141d22e36: mov byte ptr [rsp + 2], r12b
    *(uint8_t*)0x7fff001fedaa = t566;
    *(uint8_t*)0x7fff001fedaa = t566;

    // 0x141d22e3e: movzx ecx, dil
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x141d22e4b: mov r8d, eax
    *(bytes<0>*)<sym> = t569;

    // 0x141d22e4e: shr r8d, 0x1f
    *(bytes<0>*)<sym> = t570;

    // 0x141d22e59: mov r9d, r12d
    *(bytes<0>*)<sym> = t571;

    // 0x141d22e65: shl edx, 0xc
    *(bytes<0>*)<sym> = t572;

    // 0x141d22e68: or edx, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x141d22e6b: shl ecx, 0x18
    *(bytes<0>*)<sym> = t574;

    // 0x141d22e73: and edx, esi
    *(bytes<0>*)<sym> = t575;

    // 0x141d22e75: or edx, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x141d22fd0: movzx eax, r12b
    *(bytes<0>*)<sym> = t577;

    // 0x141d22fdc: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fedc8 = v4534;

    // 0x141d22fff: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fedb8 = v4581;

    // 0x141d23045: mov qword ptr [rsp + 0x58], rdx
    *(uint64_t*)0x7fff001fee00 = v4668;

    // 0x141d23093: cmp r9, rax
    *(bytes<0>*)<sym> = t578;

    // 0x141d23099: mov qword ptr [rsp + 0x48], rdx
    *(uint64_t*)0x7fff001fedf0 = v4781;

    // 0x141d230cc: mov qword ptr [rsp + 0x18], rdx
    *(uint64_t*)0x7fff001fedc0 = v4838;

    // 0x141d23109: cmp r14, rax
    *(bytes<0>*)<sym> = 0x81128156614d2361;

    // 0x141d2311e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x81128156614d2362;

    // 0x141d231f2: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fedf8 = v5159;

    // 0x141d2323c: cmp r13, rcx
    *(bytes<0>*)<sym> = t579;

    // 0x141d2329a: mov qword ptr [rsp + 0x28], rax
    *(uint64_t*)0x7fff001fedd0 = v5380;

    // 0x141d23359: mov qword ptr [rsp + 8], rdi
    *(uint64_t*)0x7fff001fedb0 = v5583;

    // 0x141d23369: mov qword ptr [rsp + 0x30], rbp
    *(uint64_t*)0x7fff001fedd8 = v5604;

    // 0x141d2336e: mov qword ptr [r13], rdi
    *(uint64_t*)0x7fff001fee40 = v5583;

    // 0x141d23372: mov qword ptr [r13 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v5498;

    // 0x141d2338b: mov qword ptr [r13 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v5649;

    // 0x141d2338f: mov qword ptr [r13 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v5662;

    // 0x141d233c8: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t587;
    *(uint8_t*)0x7fff001fef2e = t588;
    *(uint8_t*)0x7fff001fef2d = t589;
    *(uint8_t*)0x7fff001fef2c = t590;
    *(uint8_t*)0x7fff001fef2b = t591;
    *(uint8_t*)0x7fff001fef2a = t592;
    *(uint8_t*)0x7fff001fef29 = t593;
    *(uint64_t*)0x7fff001fef28 = v5735;

    // 0x141d233d4: shl edx, 0xc
    *(bytes<0>*)<sym> = t594;

    // 0x141d233e0: and edx, eax
    *(bytes<0>*)<sym> = t595;

    // 0x141d233e2: movzx eax, byte ptr [rsp + 2]
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t596;

    // 0x141d233e7: shl eax, 0x18
    *(bytes<0>*)<sym> = t597;

    // 0x141d233ea: or edx, eax
    *(bytes<0>*)<sym> = t598;

    // 0x141d2345e: mov qword ptr [r13 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v5922;

    // 0x141d23488: mov qword ptr [r13 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v5957;

    // 0x141d234e7: mov qword ptr [r13 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v6027;

    // 0x141d234ee: mov qword ptr [r13 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v6040;

    // 0x141d235a1: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6252;

    // 0x142796e81: push rbp
    *(uint8_t*)0x7fff001fee37 = t599;
    *(uint8_t*)0x7fff001fee36 = t600;
    *(uint8_t*)0x7fff001fee35 = t601;
    *(uint8_t*)0x7fff001fee34 = t602;
    *(uint8_t*)0x7fff001fee33 = t603;
    *(uint8_t*)0x7fff001fee32 = t604;
    *(uint8_t*)0x7fff001fee31 = t605;
    *(uint64_t*)0x7fff001fee30 = v6457;

    // 0x142796eb3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa704ee35c64461f;

    // 0x142796ec5: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xa704ee35c644620;

    // 0x142796ef2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6528;

    // 0x142796f09: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x2d;
    *(uint8_t*)0x7fff001fed4e = 0xd5;
    *(uint8_t*)0x7fff001fed4d = 0x86;
    *(uint8_t*)0x7fff001fed4c = 0x4a;
    *(uint8_t*)0x7fff001fed4b = 0x6f;
    *(uint8_t*)0x7fff001fed4a = 0x37;
    *(uint8_t*)0x7fff001fed49 = 0x67;
    *(uint64_t*)0x7fff001fed48 = v6595;

    // 0x142796f25: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t606;
    *(uint8_t*)0x7fff001fed5e = t607;
    *(uint8_t*)0x7fff001fed5d = t608;
    *(uint8_t*)0x7fff001fed5c = t609;
    *(uint8_t*)0x7fff001fed5b = t610;
    *(uint8_t*)0x7fff001fed5a = t611;
    *(uint8_t*)0x7fff001fed59 = t612;
    *(uint64_t*)0x7fff001fed58 = v6625;

    // 0x142796f54: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xc;
    *(uint8_t*)0x7fff001fed66 = 0xe0;
    *(uint8_t*)0x7fff001fed65 = 0x70;
    *(uint8_t*)0x7fff001fed64 = 0x15;
    *(uint8_t*)0x7fff001fed63 = 0x22;
    *(uint8_t*)0x7fff001fed62 = 0x84;
    *(uint8_t*)0x7fff001fed61 = 0x37;
    *(uint64_t*)0x7fff001fed60 = v6615;

    // 0x142796f5e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t613;
    *(uint8_t*)0x7fff001fed6e = t614;
    *(uint8_t*)0x7fff001fed6d = t615;
    *(uint8_t*)0x7fff001fed6c = t616;
    *(uint8_t*)0x7fff001fed6b = t617;
    *(uint8_t*)0x7fff001fed6a = t618;
    *(uint8_t*)0x7fff001fed69 = t619;
    *(uint64_t*)0x7fff001fed68 = v6686;

    // 0x142796f70: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t620;
    *(uint8_t*)0x7fff001fed56 = t621;
    *(uint8_t*)0x7fff001fed55 = t622;
    *(uint8_t*)0x7fff001fed54 = t623;
    *(uint8_t*)0x7fff001fed53 = t624;
    *(uint8_t*)0x7fff001fed52 = t625;
    *(uint8_t*)0x7fff001fed51 = t626;
    *(uint64_t*)0x7fff001fed50 = v6707;

    // 0x142796f84: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xd39654355b78516a;

    // 0x142796f8e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6743;

    // 0x142796f9f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6777;

    // 0x142796fad: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x7d;
    *(uint8_t*)0x7fff001fedfe = 0xd4;
    *(uint8_t*)0x7fff001fedfd = 0xc4;
    *(uint8_t*)0x7fff001fedfc = 0x23;
    *(uint8_t*)0x7fff001fedfb = 0xdb;
    *(uint8_t*)0x7fff001fedfa = 0xa0;
    *(uint8_t*)0x7fff001fedf9 = 0x95;
    *(uint64_t*)0x7fff001fedf8 = v6526;

    // 0x142796ff5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6893;

    // 0x14279700f: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6912;

    // 0x142797024: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v6447;

    // 0x14279707d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797085: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427970c0: cmp r15, r12
    *(bytes<0>*)<sym> = v6976;

    // 0x1427970c7: cmp rsi, r12
    *(bytes<0>*)<sym> = v7018;

    // 0x142797121: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797138: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797144: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797152: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797198: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v7550;

    // 0x1427971a5: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x13;
    *(uint8_t*)0x7fff001fed8e = 0xd7;
    *(uint8_t*)0x7fff001fed8d = 0x55;
    *(uint8_t*)0x7fff001fed8c = 0x1e;
    *(uint8_t*)0x7fff001fed8b = 0x38;
    *(uint8_t*)0x7fff001fed8a = 0xd2;
    *(uint8_t*)0x7fff001fed89 = 0x42;
    *(uint64_t*)0x7fff001fed88 = v7532;

    // 0x142797268: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v7699;

    // 0x1427972a9: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7861;

    // 0x1427972b0: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x86;
    *(uint8_t*)0x7fff001fed9e = 0xf9;
    *(uint8_t*)0x7fff001fed9d = 0x35;
    *(uint8_t*)0x7fff001fed9c = 0xe6;
    *(uint8_t*)0x7fff001fed9b = 0x67;
    *(uint8_t*)0x7fff001fed9a = 0xe1;
    *(uint8_t*)0x7fff001fed99 = 0xe3;
    *(uint64_t*)0x7fff001fed98 = v7880;

    // 0x1427972f5: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x8;
    *(uint8_t*)0x7fff001fedde = 0x51;
    *(uint8_t*)0x7fff001feddd = 0xd;
    *(uint8_t*)0x7fff001feddc = 0x2b;
    *(uint8_t*)0x7fff001feddb = 0xb8;
    *(uint8_t*)0x7fff001fedda = 0xef;
    *(uint8_t*)0x7fff001fedd9 = 0xb4;
    *(uint64_t*)0x7fff001fedd8 = v7964;

    // 0x1427972fe: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t627;
    *(uint8_t*)0x7fff001fed96 = t628;
    *(uint8_t*)0x7fff001fed95 = t629;
    *(uint8_t*)0x7fff001fed94 = t630;
    *(uint8_t*)0x7fff001fed93 = t631;
    *(uint8_t*)0x7fff001fed92 = t632;
    *(uint8_t*)0x7fff001fed91 = t633;
    *(uint64_t*)0x7fff001fed90 = v7977;

    // 0x142797311: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t634;
    *(uint8_t*)0x7fff001fee0e = t635;
    *(uint8_t*)0x7fff001fee0d = t636;
    *(uint8_t*)0x7fff001fee0c = t637;
    *(uint8_t*)0x7fff001fee0b = t638;
    *(uint8_t*)0x7fff001fee0a = t639;
    *(uint8_t*)0x7fff001fee09 = t640;
    *(uint64_t*)0x7fff001fee08 = v7992;

    // 0x14279732d: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001fed47 = t641;
    *(uint8_t*)0x7fff001fed46 = t642;
    *(uint8_t*)0x7fff001fed45 = t643;
    *(uint8_t*)0x7fff001fed44 = t644;
    *(uint8_t*)0x7fff001fed43 = t645;
    *(uint8_t*)0x7fff001fed42 = t646;
    *(uint8_t*)0x7fff001fed41 = t647;
    *(uint64_t*)0x7fff001fed40 = v8007;

    // 0x142797347: cmp r11, rax
    *(bytes<0>*)<sym> = 0x735690c938243d5e;

    // 0x14279737b: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8101;

    // 0x14279741f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8293;

    // 0x142797469: cmp rbx, rcx
    *(bytes<0>*)<sym> = t648;

    // 0x142797474: movzx eax, al
    *(bytes<0>*)<sym> = t649;
    *(bytes<0>*)<sym> = t650;

    // 0x142797477: and ecx, eax
    *(bytes<0>*)<sym> = t651;

    // 0x1427974a8: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t652;
    *(uint8_t*)0x7fff001feda6 = t653;
    *(uint8_t*)0x7fff001feda5 = t654;
    *(uint8_t*)0x7fff001feda4 = t655;
    *(uint8_t*)0x7fff001feda3 = t656;
    *(uint8_t*)0x7fff001feda2 = t657;
    *(uint8_t*)0x7fff001feda1 = t658;
    *(uint64_t*)0x7fff001feda0 = v8461;

    // 0x1427974cc: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t659;
    *(uint8_t*)0x7fff001fedce = t660;
    *(uint8_t*)0x7fff001fedcd = t661;
    *(uint8_t*)0x7fff001fedcc = t662;
    *(uint8_t*)0x7fff001fedcb = t663;
    *(uint8_t*)0x7fff001fedca = t664;
    *(uint8_t*)0x7fff001fedc9 = t665;
    *(uint64_t*)0x7fff001fedc8 = v8410;

    // 0x1427975d4: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8814;

    // 0x142797611: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8889;

    // 0x14279761f: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t666;
    *(uint8_t*)0x7fff001fedae = t667;
    *(uint8_t*)0x7fff001fedad = t668;
    *(uint8_t*)0x7fff001fedac = t669;
    *(uint8_t*)0x7fff001fedab = t670;
    *(uint8_t*)0x7fff001fedaa = t671;
    *(uint8_t*)0x7fff001feda9 = t672;
    *(uint64_t*)0x7fff001feda8 = v8918;

    // 0x14279764c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8c04f4c9f6ad233a;

    // 0x142797756: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9277;

    // 0x1427977a2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9354;

    // 0x1427977b0: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t673;
    *(uint8_t*)0x7fff001fedc6 = t674;
    *(uint8_t*)0x7fff001fedc5 = t675;
    *(uint8_t*)0x7fff001fedc4 = t676;
    *(uint8_t*)0x7fff001fedc3 = t677;
    *(uint8_t*)0x7fff001fedc2 = t678;
    *(uint8_t*)0x7fff001fedc1 = t679;
    *(uint64_t*)0x7fff001fedc0 = v9385;

    // 0x1427977e8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t680;
    *(uint8_t*)0x7fff001fee26 = t681;
    *(uint8_t*)0x7fff001fee25 = t682;
    *(uint8_t*)0x7fff001fee24 = t683;
    *(uint8_t*)0x7fff001fee23 = t684;
    *(uint8_t*)0x7fff001fee22 = t685;
    *(uint8_t*)0x7fff001fee21 = t686;
    *(uint64_t*)0x7fff001fee20 = v9475;

    // 0x1427977f6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t687;
    *(uint8_t*)0x7fff001fedd6 = t688;
    *(uint8_t*)0x7fff001fedd5 = t689;
    *(uint8_t*)0x7fff001fedd4 = t690;
    *(uint8_t*)0x7fff001fedd3 = t691;
    *(uint8_t*)0x7fff001fedd2 = t692;
    *(uint8_t*)0x7fff001fedd1 = t693;
    *(uint64_t*)0x7fff001fedd0 = v9496;

    // 0x142797844: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14279784b: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x84a13;

    // 0x14279788b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14279789a: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427978a1: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x8b527;

    // 0x1427978d4: cmp r11d, edi
    *(bytes<0>*)<sym> = 0xfff237fb;

    // 0x1427978ed: mov qword ptr [r11 + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v9893;

    // 0x1427978fe: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797908: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797970: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10072;

    // 0x142797998: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xf5;
    *(uint8_t*)0x7fff001fee06 = 0x7c;
    *(uint8_t*)0x7fff001fee05 = 0x73;
    *(uint8_t*)0x7fff001fee04 = 0x14;
    *(uint8_t*)0x7fff001fee03 = 0x79;
    *(uint8_t*)0x7fff001fee02 = 0xce;
    *(uint8_t*)0x7fff001fee01 = 0xcb;
    *(uint64_t*)0x7fff001fee00 = v10107;

    // 0x1427979b0: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t694;
    *(uint8_t*)0x7fff001fee0e = t695;
    *(uint8_t*)0x7fff001fee0d = t696;
    *(uint8_t*)0x7fff001fee0c = t697;
    *(uint8_t*)0x7fff001fee0b = t698;
    *(uint8_t*)0x7fff001fee0a = t699;
    *(uint8_t*)0x7fff001fee09 = t700;
    *(uint64_t*)0x7fff001fee08 = v10140;

    // 0x142797a0e: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t701;
    *(uint8_t*)0x7fff001fee46 = t702;
    *(uint8_t*)0x7fff001fee45 = t703;
    *(uint8_t*)0x7fff001fee44 = t704;
    *(uint8_t*)0x7fff001fee43 = t705;
    *(uint8_t*)0x7fff001fee42 = t706;
    *(uint8_t*)0x7fff001fee41 = t707;
    *(uint64_t*)0x7fff001fee40 = v10255;

    // 0x142797a12: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t708;
    *(uint8_t*)0x7fff001fee4e = t709;
    *(uint8_t*)0x7fff001fee4d = t710;
    *(uint8_t*)0x7fff001fee4c = t711;
    *(uint8_t*)0x7fff001fee4b = t712;
    *(uint8_t*)0x7fff001fee4a = t713;
    *(uint8_t*)0x7fff001fee49 = t714;
    *(uint64_t*)0x7fff001fee48 = v10245;

    // 0x142797a77: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t715;
    *(uint8_t*)0x7fff001fee76 = t716;
    *(uint8_t*)0x7fff001fee75 = t717;
    *(uint8_t*)0x7fff001fee74 = t718;
    *(uint8_t*)0x7fff001fee73 = t719;
    *(uint8_t*)0x7fff001fee72 = t720;
    *(uint8_t*)0x7fff001fee71 = t721;
    *(uint64_t*)0x7fff001fee70 = v10379;

    // 0x142797a87: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t722;
    *(uint8_t*)0x7fff001fef2e = t723;
    *(uint8_t*)0x7fff001fef2d = t724;
    *(uint8_t*)0x7fff001fef2c = t725;
    *(uint8_t*)0x7fff001fef2b = t726;
    *(uint8_t*)0x7fff001fef2a = t727;
    *(uint8_t*)0x7fff001fef29 = t728;
    *(uint64_t*)0x7fff001fef28 = v10402;

    // 0x142797ad6: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t729;
    *(uint8_t*)0x7fff001fef36 = t730;
    *(uint8_t*)0x7fff001fef35 = t731;
    *(uint8_t*)0x7fff001fef34 = t732;
    *(uint8_t*)0x7fff001fef33 = t733;
    *(uint8_t*)0x7fff001fef32 = t734;
    *(uint8_t*)0x7fff001fef31 = t735;
    *(uint64_t*)0x7fff001fef30 = v10493;

    // 0x142797b04: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t736;
    *(uint8_t*)0x7fff001fefb6 = t737;
    *(uint8_t*)0x7fff001fefb5 = t738;
    *(uint8_t*)0x7fff001fefb4 = t739;
    *(uint8_t*)0x7fff001fefb3 = t740;
    *(uint8_t*)0x7fff001fefb2 = t741;
    *(uint8_t*)0x7fff001fefb1 = t742;
    *(uint64_t*)0x7fff001fefb0 = v10548;

    // 0x142797b6b: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t743;
    *(uint8_t*)0x7fff001fefde = t744;
    *(uint8_t*)0x7fff001fefdd = t745;
    *(uint8_t*)0x7fff001fefdc = t746;
    *(uint8_t*)0x7fff001fefdb = t747;
    *(uint8_t*)0x7fff001fefda = t748;
    *(uint8_t*)0x7fff001fefd9 = t749;
    *(uint64_t*)0x7fff001fefd8 = v10679;

    // 0x14041a69f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x14041a6a4;

    // 0x14041a6ac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x14041a6b0;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t750;
    *(uint8_t*)0x7fff001feff6 = t751;
    *(uint8_t*)0x7fff001feff5 = t752;
    *(uint8_t*)0x7fff001feff4 = t753;
    *(uint8_t*)0x7fff001feff3 = t754;
    *(uint8_t*)0x7fff001feff2 = t755;
    *(uint8_t*)0x7fff001feff1 = t756;
    *(uint64_t*)0x7fff001feff0 = v10884;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t757;
    *(uint8_t*)0x7fff001fefee = t758;
    *(uint8_t*)0x7fff001fefed = t759;
    *(uint8_t*)0x7fff001fefec = t760;
    *(uint8_t*)0x7fff001fefeb = t761;
    *(uint8_t*)0x7fff001fefea = t762;
    *(uint8_t*)0x7fff001fefe9 = t763;
    *(uint64_t*)0x7fff001fefe8 = v10860;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t764;
    *(uint8_t*)0x7fff001fefe6 = t765;
    *(uint8_t*)0x7fff001fefe5 = t766;
    *(uint8_t*)0x7fff001fefe4 = t767;
    *(uint8_t*)0x7fff001fefe3 = t768;
    *(uint8_t*)0x7fff001fefe2 = t769;
    *(uint8_t*)0x7fff001fefe1 = t770;
    *(uint64_t*)0x7fff001fefe0 = v10868;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t771;
    *(uint8_t*)0x7fff001fefde = t772;
    *(uint8_t*)0x7fff001fefdd = t773;
    *(uint8_t*)0x7fff001fefdc = t774;
    *(uint8_t*)0x7fff001fefdb = t775;
    *(uint8_t*)0x7fff001fefda = t776;
    *(uint8_t*)0x7fff001fefd9 = t777;
    *(uint64_t*)0x7fff001fefd8 = v10900;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t778;
    *(uint8_t*)0x7fff001fefd6 = t779;
    *(uint8_t*)0x7fff001fefd5 = t780;
    *(uint8_t*)0x7fff001fefd4 = t781;
    *(uint8_t*)0x7fff001fefd3 = t782;
    *(uint8_t*)0x7fff001fefd2 = t783;
    *(uint8_t*)0x7fff001fefd1 = t784;
    *(uint64_t*)0x7fff001fefd0 = v10898;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v10904;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x5b85093ea595e459 = 0x0;
    *(uint8_t*)0x5b85093ea595e458 = 0x0;
    *(uint8_t*)0x5b85093ea595e457 = 0x0;
    *(uint8_t*)0x5b85093ea595e456 = 0x0;
    *(uint8_t*)0x5b85093ea595e455 = 0x0;
    *(uint8_t*)0x5b85093ea595e454 = 0x0;
    *(uint8_t*)0x5b85093ea595e453 = 0x0;
    *(uint64_t*)0x5b85093ea595e452 = v11106;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0x559704b36d836d61 = t785;
    *(uint8_t*)0x559704b36d836d60 = t786;
    *(uint8_t*)0x559704b36d836d5f = t787;
    *(uint8_t*)0x559704b36d836d5e = t788;
    *(uint8_t*)0x559704b36d836d5d = t789;
    *(uint8_t*)0x559704b36d836d5c = t790;
    *(uint8_t*)0x559704b36d836d5b = t791;
    *(uint64_t*)0x559704b36d836d5a = t792;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t793;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t794;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t795;
    *(uint8_t*)0x7fff001fefa6 = t796;
    *(uint8_t*)0x7fff001fefa5 = t797;
    *(uint8_t*)0x7fff001fefa4 = t798;
    *(uint8_t*)0x7fff001fefa3 = t799;
    *(uint8_t*)0x7fff001fefa2 = t800;
    *(uint8_t*)0x7fff001fefa1 = t801;
    *(uint64_t*)0x7fff001fefa0 = v11195;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v11247;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t802;
    *(uint8_t*)0x7fff001fef8e = t803;
    *(uint8_t*)0x7fff001fef8d = t804;
    *(uint8_t*)0x7fff001fef8c = t805;
    *(uint8_t*)0x7fff001fef8b = t806;
    *(uint8_t*)0x7fff001fef8a = t807;
    *(uint8_t*)0x7fff001fef89 = t808;
    *(uint64_t*)0x7fff001fef88 = v11214;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v11249;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t809;
    *(uint8_t*)0x7fff001fef7e = t810;
    *(uint8_t*)0x7fff001fef7d = t811;
    *(uint8_t*)0x7fff001fef7c = t812;
    *(uint8_t*)0x7fff001fef7b = t813;
    *(uint8_t*)0x7fff001fef7a = t814;
    *(uint8_t*)0x7fff001fef79 = t815;
    *(uint64_t*)0x7fff001fef78 = v11222;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t816;
    *(uint8_t*)0x7fff001fef76 = t817;
    *(uint8_t*)0x7fff001fef75 = t818;
    *(uint8_t*)0x7fff001fef74 = t819;
    *(uint8_t*)0x7fff001fef73 = t820;
    *(uint8_t*)0x7fff001fef72 = t821;
    *(uint8_t*)0x7fff001fef71 = t822;
    *(uint64_t*)0x7fff001fef70 = v11243;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11197;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
