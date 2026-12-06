# Devirtualized pseudocode — chain bdll_1803f05d9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f05d9` |
| seed | `0xe4374aacf10b0682` |
| insns_emulated | `4000` |
| expected_insns | `4143` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1811cd3a7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3573 |
| raw mem_writes | 3020 |
| stmts after lifting | 6589 |
| constant-only writes before fold | 4411 |
| constant-only writes after fold  | 4411 |
| byte-stores coalesced | 318 |
| stmts killed by DCE | 3342 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xe02b3a
   rdx = 0x0
   r12 = 0xffffffffffffff40
   r13 = 0x7fff001fec70
   rsp = 0x7fff001febb0
   rip = 0x1811cd3aa
```

## CSE common sub-expressions

```
    t1 = (v4305 * v4281)
    t2 = (v4311 >> 0x1e)
    t3 = zext<?>(v4320)
    t4 = zext<?>(v4329)
    t5 = concat(0x0, ((v4346 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v4354)
    t7 = zext<?>(v4359)
    t8 = concat(0xedddf908bd37ca, ((v4365 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v4369)
   t10 = concat(extract<63:8>(v4370), (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0)))
   t11 = zext<?>(v4390)
   t12 = zext<?>(v4408)
   t13 = concat(0x0, (((~(v4425) & ~(v4429)) == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v4433)
   t15 = zext<?>(v4436)
   t16 = zext<?>(v4446)
   t17 = zext<?>(v4455)
   t18 = concat(extract<63:8>(v4330), (((~(v4465) & ~(v4469)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4473)
   t20 = concat(extract<63:8>(v4474), ((((~(v4425) & ~(v4429)) == 1) ? 0x1 : 0x0) | (((~(v4465) & ~(v4469)) == 1) ? 0x1 : 0x0)))
   t21 = zext<?>(v4483)
   t22 = zext<?>(v4486)
   t23 = zext<?>(v4502)
   t24 = concat(0x0, ((v4508 == 0) ? 0x1 : 0x0))
   t25 = zext<?>(v4512)
   t26 = zext<?>(v4521)
   t27 = zext<?>(v4530)
   t28 = concat(extract<63:8>(v4393), ((v4536 == 0) ? 0x1 : 0x0))
   t29 = concat(extract<63:8>(v2053), ((v4536 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v4542)
   t31 = concat(extract<63:8>(v4543), (((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)))
   t32 = concat(extract<63:8>(v4543), ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0)))
   t33 = zext<?>(v4559)
   t34 = zext<?>(v4567)
   t35 = zext<?>(v4576)
   t36 = concat(0x0, (((~(v4604) & ~(v4608)) == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4612)
   t38 = zext<?>(v4634)
   t39 = concat(extract<63:8>(v4456), (((~(v4644) & ~(v4648)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4652)
   t41 = concat(extract<63:8>(v4653), ((((~(v4604) & ~(v4608)) == 1) ? 0x1 : 0x0) | (((~(v4644) & ~(v4648)) == 1) ? 0x1 : 0x0)))
   t42 = zext<?>(v4662)
   t43 = zext<?>(v4666)
   t44 = concat(0x0, (((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4686)
   t46 = zext<?>(v4689)
   t47 = zext<?>(v4698)
   t48 = zext<?>(v4707)
   t49 = zext<?>(v4716)
   t50 = zext<?>(v4725)
   t51 = concat(extract<63:8>(v4690), (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4743)
   t53 = concat(extract<63:8>(v4744), ((v4751 == 1) ? 0x1 : 0x0))
   t54 = concat(0x0, ((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)))
   t55 = concat(0x0, (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0)))
   t56 = concat(extract<63:8>(v4474), (((((~(v4425) & ~(v4429)) == 1) ? 0x1 : 0x0) | (((~(v4465) & ~(v4469)) == 1) ? 0x1 : 0x0)) - ((((~(v4604) & ~(v4608)) == 1) ? 0x1 : 0x0) | (((~(v4644) & ~(v4648)) == 1) ? 0x1 : 0x0))))
   t57 = zext<?>(v4790)
   t58 = concat(extract<63:8>(v4791), (extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))))
   t59 = concat(extract<63:8>(v4791), ((extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))) + (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))))
   t60 = (v4811 >> 0x3c)
   t61 = concat(extract<63:8>(v4813), (extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))))
   t62 = (v4717 << 0x1e)
   t63 = (v4667 | v4841)
   t64 = (v4855 & v4848)
   t65 = zext<?>(v4865)
   t66 = (v4866 << 0x3c)
   t67 = (v4857 | v4868)
   t68 = (v4884 ^ v4882)
   t69 = (v4886 * v4882)
   t70 = (v4897 >> 0x3c)
   t71 = (v4906 >> 0x20)
   t72 = (v4908 >> (zext<64>(extract<7:0>(v4899)) & 0x3f))
   t73 = (v4924 ^ v4922)
   t74 = (v4926 * v4922)
   t75 = (v4937 >> 0x3c)
   t76 = (v4946 >> 0x20)
   t77 = (v4948 >> (zext<64>(extract<7:0>(v4939)) & 0x3f))
   t78 = (v4915 ^ v4893)
   t79 = (v4962 * v4882)
   t80 = (v4955 ^ v4933)
   t81 = (v4973 * v4922)
   t82 = (v4980 ^ v4969)
   t83 = (v4991 ^ v4984)
   t84 = (v5002 ^ v5000)
   t85 = (v5004 * v5000)
   t86 = (v5015 >> 0x3c)
   t87 = (v5024 >> 0x20)
   t88 = (v5026 >> (zext<64>(extract<7:0>(v5017)) & 0x3f))
   t89 = (v5033 ^ v5011)
   t90 = (v5040 * v5000)
   t91 = (v5047 ^ v4969)
   t92 = (v5058 ^ v5051)
   t93 = (v5060 | v4993)
   t94 = (v4875 ^ v5074)
   t95 = (v5076 * v5074)
   t96 = (v5087 >> 0x3c)
   t97 = (v5096 >> 0x20)
   t98 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
   t99 = (v5105 ^ v5083)
  t100 = (v5112 * v5074)
  t101 = (v5119 ^ v4969)
  t102 = (v5130 ^ v5123)
  t103 = zext<?>(v5139)
  t104 = concat(extract<63:8>(v5140), (((extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))) + (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))) & 0x8))
  t105 = concat(extract<63:8>(v5140), ((((extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))) + (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))
  t106 = (v5156 >> 0x3f)
  t107 = zext<?>(v5165)
  t108 = concat(extract<63:8>(v5166), ((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) & 0x8))
  t109 = concat(extract<63:8>(v5166), (((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))
  t110 = concat(extract<63:8>(v5158), (extract<7:0>(v5158) ^ (((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)))
  t111 = zext<?>(v5189)
  t112 = concat(extract<63:8>(v5190), ((((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))) + (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)))
  t113 = concat(extract<63:8>(v5190), (((((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))) + (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)) & (extract<7:0>(v5158) ^ (((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))))
  t114 = concat(extract<63:8>(v5190), ((((((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))) + (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)) & (extract<7:0>(v5158) ^ (((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))) ^ ((((extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))) + (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)))
  t115 = (v5132 | v5067)
  t116 = concat(extract<63:8>(v5190), ~(((((((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))) + (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)) & (extract<7:0>(v5158) ^ (((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))) ^ ((((extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))) + (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))))
  t117 = concat(extract<63:8>(v4848), ((v5218 == 0) ? 0x1 : 0x0))
  t118 = concat(extract<63:8>(v4848), (((v5218 == 0) ? 0x1 : 0x0) & ~(((((((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))) + (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)) & (extract<7:0>(v5158) ^ (((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))) ^ ((((extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))) + (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)))))
  t119 = zext<?>(v5442)
  t120 = (v5965 * v5963)
  t121 = (v5983 - v5987)
  t122 = (v6048 - v6041)
  t123 = (v6064 + v6056)
  t124 = (v6120 + v6137)
  t125 = (v5985 - v5987)
  t126 = (v6169 - v6162)
  t127 = (v6185 + v6177)
  t128 = (v6209 + v6195)
  t129 = (v6247 ^ v2055)
  t130 = (v6328 * v6330)
  t131 = (v6332 - v6255)
  t132 = (v6356 * v6330)
  t133 = (v6330 - v6348)
  t134 = (v6381 - v6348)
  t135 = (v6358 - v6348)
  t136 = (v6348 + v6377)
  t137 = (v6383 - v6377)
  t138 = (v6391 - v6377)
  t139 = (v6543 << 0x1e)
  t140 = (v6552 | v6545)
  t141 = concat(extract<63:8>(v4813), ((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) + v4785))
  t142 = (v6571 & v6554)
  t143 = zext<?>(v6581)
  t144 = (v6582 << 0x3c)
  t145 = (v6573 | v6584)
  t146 = (v6598 * v6591)
  t147 = (v6604 * v6591)
  t148 = concat(extract<63:8>(v6619), (v5441 ^ 0x1))
  t149 = zext<?>(v6629)
  t150 = (v6630 | v6612)
  t151 = (v6606 + v2051)
  t152 = (v6632 * v6639)
  t153 = (v6647 + v6600)
  t154 = (v6672 * v6674)
  t155 = (v6688 * v6684)
  t156 = (v6690 + v6676)
  t157 = (v6702 * v6674)
  t158 = (v6684 * v6670)
  t159 = (v6708 + v6704)
  t160 = (v7702 + v7655)
  t161 = (v7236 - v7709)
  t162 = (v7725 + v7717)
  t163 = (v7792 + v7709)
  t164 = (v9836 + v9851)
  t165 = (v9853 & v9840)
  t166 = (v9851 >> 0x27)
  t167 = zext<?>(v9884)
  t168 = (v9885 << 0x27)
  t169 = (v9893 | v9855)
  t170 = (v9909 ^ v9907)
  t171 = (v9911 * v9907)
  t172 = (v9922 >> 0x3c)
  t173 = (v9931 >> 0x20)
  t174 = (v9933 >> (zext<64>(extract<7:0>(v9924)) & 0x3f))
  t175 = (v9940 ^ v9918)
  t176 = (v9947 * v9907)
  t177 = (v9960 ^ v9958)
  t178 = (v9962 * v9958)
  t179 = (v9973 >> 0x3c)
  t180 = (v9982 >> 0x20)
  t181 = (v9984 >> (zext<64>(extract<7:0>(v9975)) & 0x3f))
  t182 = (v9991 ^ v9969)
  t183 = (v9998 * v9958)
  t184 = (v10005 ^ v9954)
  t185 = (v10016 ^ v10009)
  t186 = (v10027 ^ v10025)
  t187 = (v10029 * v10025)
  t188 = (v10040 >> 0x3c)
  t189 = (v10049 >> 0x20)
  t190 = (v10051 >> (zext<64>(extract<7:0>(v10042)) & 0x3f))
  t191 = (v10058 ^ v10036)
  t192 = (v10065 * v10025)
  t193 = (v10072 ^ v9954)
  t194 = (v10083 ^ v10076)
  t195 = (v10085 | v10018)
  t196 = concat(extract<63:8>(v10018), ((v10097 == 1) ? 0x1 : 0x0))
  t197 = (v10103 ^ v10101)
  t198 = (v10116 * v10101)
  t199 = (v10127 >> 0x3c)
  t200 = (v10136 >> 0x20)
  t201 = (v10138 >> (zext<64>(extract<7:0>(v10129)) & 0x3f))
  t202 = (v10145 ^ v10123)
  t203 = (v10169 * v10101)
  t204 = concat(extract<63:8>(v10018), 0x0)
  t205 = (v10176 ^ v9954)
  t206 = concat(0x0, ((v10202 == 1) ? 0x1 : 0x0))
  t207 = (v9900 ^ v10219)
  t208 = (v10221 * v10219)
  t209 = (v10232 >> 0x3c)
  t210 = (v10241 >> 0x20)
  t211 = (v10243 >> (zext<64>(extract<7:0>(v10234)) & 0x3f))
  t212 = (v10250 ^ v10228)
  t213 = (v10257 * v10219)
  t214 = (v10264 ^ v9954)
  t215 = (v10286 - v10288)
  t216 = (v10290 - v10298)
  t217 = (v10332 + v10324)
  t218 = zext<?>(v10413)
  t219 = (v10421 - v10414)
  t220 = (v10511 + v10414)
  t221 = (v10536 ^ v10575)
  t222 = (v10584 - v10577)
  t223 = (v10575 ^ v7616)
  t224 = (v10577 + v10663)
  t225 = (v10667 - v10674)
  t226 = (v10727 - v10577)
  t227 = (v10737 - v10690)
  t228 = (v10926 * v10922)
  t229 = (v10719 + v10928)
  t230 = (v10940 + v10928)
  t231 = (v10956 * v10924)
  t232 = (v10963 - v10952)
  t233 = (v10952 + v10981)
  t234 = (v10928 - v10985)
  t235 = (v10845 + v10987)
  t236 = (v10969 - v10981)
  t237 = (v11023 * v10967)
  t238 = (v11025 + v10952)
  t239 = (v10932 - v10952)
  t240 = (v11045 * v10967)
  t241 = (v11047 - v10985)
  t242 = (v11059 - v10981)
  t243 = (v10981 + v11029)
  t244 = (v11214 * v11216)
  t245 = (v11230 * v11228)
  t246 = (v11236 * v11216)
  t247 = (v11228 * v11216)
  t248 = (v11246 * v11216)
  t249 = (v11216 >> 0x2f)
  t250 = (v11238 + v11252)
  t251 = (v11271 - v11259)
  t252 = (v11176 - v11259)
  t253 = (v11366 - v11368)
  t254 = (v11385 + v11368)
  t255 = (v11232 + v11218)
  t256 = (v11224 * v11416)
  t257 = (v11263 + v11418)
  t258 = (v11242 + v11444)
  t259 = (v11248 + v11444)
  t260 = (v11610 ^ v11606)
  t261 = (v11612 * v11606)
  t262 = (v11623 >> 0x3c)
  t263 = (v11632 >> 0x20)
  t264 = (v11634 >> (zext<64>(extract<7:0>(v11625)) & 0x3f))
  t265 = (v11641 ^ v11619)
  t266 = (v11648 * v11606)
  t267 = (v11661 ^ v11659)
  t268 = (v11663 * v11659)
  t269 = (v11674 >> 0x3c)
  t270 = (v11670 >> 0x20)
  t271 = (v11685 >> (zext<64>(extract<7:0>(v11678)) & 0x3f))
  t272 = (v11692 ^ v11676)
  t273 = (v11699 * v11659)
  t274 = (v11706 ^ v11655)
  t275 = (v11717 ^ v11710)
  t276 = (v11726 + v11719)
  t277 = (v11736 & v11738)
  t278 = (v11728 + v11747)
  t279 = (v11749 & v11738)
  t280 = (v11728 >> 0x27)
  t281 = zext<?>(v11810)
  t282 = (v11811 << 0x27)
  t283 = (v11819 | v11751)
  t284 = (v11833 * v11826)
  t285 = (v12013 - v12005)
  t286 = (v12037 + v12029)
  t287 = (v12713 + v13287)
  t288 = (v19907 - v19909)
  t289 = (v19919 + v19911)
  t290 = (v20176 ^ v20203)
  t291 = (v20205 >> 0x30)
  t292 = (v20219 - v20212)
  t293 = (v20291 - v20212)
  t294 = (v20212 + v20287)
  t295 = (v20293 - v20287)
  t296 = (v20221 - v20287)
  t297 = (v20301 + v20327)
  t298 = (v20339 - v20327)
  t299 = (v20382 + v20331)
  t300 = zext<?>(v20443)
  t301 = (v20444 ^ v20435)
  t302 = (v20446 & v20416)
  t303 = (v20460 - v20453)
  t304 = -(v20453)
  t305 = (v20476 - v20470)
  t306 = (v20492 + v20470)
  t307 = (v20453 + v20498)
  t308 = (v20462 - v20498)
  t309 = (v20761 - v20539)
  t310 = (v20784 + v20539)
  t311 = (v20809 - v20839)
  t312 = (v20839 + v20857)
  t313 = (v20869 - v20861)
  t314 = (v20879 + v20871)
  t315 = (v20847 - v20857)
  t316 = zext<?>(v20920)
  t317 = zext<?>(v20928)
  t318 = zext<?>(v20937)
  t319 = zext<?>(v20944)
  t320 = (v20953 >> 0x18)
  t321 = zext<?>(v20973)
  t322 = (v20889 - v20981)
  t323 = zext<?>(v21019)
  t324 = zext<?>(v21027)
  t325 = (v21037 >> 0x19)
  t326 = zext<?>(v21066)
  t327 = concat(0x0, (((~(v21084) & ~(v21088)) == 1) ? 0x1 : 0x0))
  t328 = concat(0x0, (((~(v21101) & ~(v21105)) == 1) ? 0x1 : 0x0))
  t329 = zext<?>(v21109)
  t330 = zext<?>(v21120)
  t331 = zext<?>(v21128)
  t332 = zext<?>(v21137)
  t333 = zext<?>(v21146)
  t334 = (v21138 << 0x19)
  t335 = (v21028 | v21154)
  t336 = (v21039 >> 0x31)
  t337 = zext<?>(v21186)
  t338 = (v21194 >> 0x32)
  t339 = concat(0x0, (((~(v21219) & ~(v21223)) == 1) ? 0x1 : 0x0))
  t340 = zext<?>(v21227)
  t341 = concat(0x0, ((v21248 == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v21252)
  t343 = zext<?>(v21260)
  t344 = concat(0x0, (((~(v21277) & ~(v21281)) == 1) ? 0x1 : 0x0))
  t345 = zext<?>(v21285)
  t346 = zext<?>(v21294)
  t347 = concat(0x0, ((v21315 == 1) ? 0x1 : 0x0))
  t348 = zext<?>(v21319)
  t349 = zext<?>(v21327)
  t350 = zext<?>(v21335)
  t351 = zext<?>(v21344)
  t352 = zext<?>(v21353)
  t353 = zext<?>(v21362)
  t354 = (v21161 & v21371)
  t355 = (v20981 + v20861)
  t356 = (v21373 - v21388)
  t357 = (v21396 + v21404)
  t358 = (v21363 << 0x32)
  t359 = (v21406 + v21414)
  t360 = (v21429 + v21388)
  t361 = (v21431 + v21441)
  t362 = (v21475 ^ v12607)
  t363 = (v21490 - v21483)
  t364 = (v21515 - v21483)
  t365 = (v21509 + v21483)
  t366 = (v21525 + v21483)
  t367 = extract<63:56>(v2059)
  t368 = extract<55:48>(v2059)
  t369 = extract<47:40>(v2059)
  t370 = extract<39:32>(v2059)
  t371 = extract<31:24>(v2059)
  t372 = extract<23:16>(v2059)
  t373 = extract<15:8>(v2059)
  t374 = extract<63:56>(v2050)
  t375 = extract<55:48>(v2050)
  t376 = extract<47:40>(v2050)
  t377 = extract<39:32>(v2050)
  t378 = extract<31:24>(v2050)
  t379 = extract<23:16>(v2050)
  t380 = extract<15:8>(v2050)
  t381 = extract<63:56>(v2056)
  t382 = extract<55:48>(v2056)
  t383 = extract<47:40>(v2056)
  t384 = extract<39:32>(v2056)
  t385 = extract<31:24>(v2056)
  t386 = extract<23:16>(v2056)
  t387 = extract<15:8>(v2056)
  t388 = extract<63:56>(v2048)
  t389 = extract<55:48>(v2048)
  t390 = extract<47:40>(v2048)
  t391 = extract<39:32>(v2048)
  t392 = extract<31:24>(v2048)
  t393 = extract<23:16>(v2048)
  t394 = extract<15:8>(v2048)
  t395 = extract<63:56>(v2049)
  t396 = extract<55:48>(v2049)
  t397 = extract<47:40>(v2049)
  t398 = extract<39:32>(v2049)
  t399 = extract<31:24>(v2049)
  t400 = extract<23:16>(v2049)
  t401 = extract<15:8>(v2049)
  t402 = extract<63:56>(v2055)
  t403 = extract<55:48>(v2055)
  t404 = extract<47:40>(v2055)
  t405 = extract<39:32>(v2055)
  t406 = extract<31:24>(v2055)
  t407 = extract<23:16>(v2055)
  t408 = extract<15:8>(v2055)
  t409 = extract<63:56>(v2054)
  t410 = extract<55:48>(v2054)
  t411 = extract<47:40>(v2054)
  t412 = extract<39:32>(v2054)
  t413 = extract<31:24>(v2054)
  t414 = extract<23:16>(v2054)
  t415 = extract<15:8>(v2054)
  t416 = extract<63:56>(v2051)
  t417 = extract<55:48>(v2051)
  t418 = extract<47:40>(v2051)
  t419 = extract<39:32>(v2051)
  t420 = extract<31:24>(v2051)
  t421 = extract<23:16>(v2051)
  t422 = extract<15:8>(v2051)
  t423 = extract<63:56>(v2247)
  t424 = extract<55:48>(v2247)
  t425 = extract<47:40>(v2247)
  t426 = extract<39:32>(v2247)
  t427 = extract<31:24>(v2247)
  t428 = extract<23:16>(v2247)
  t429 = extract<15:8>(v2247)
  t430 = extract<63:56>(v2058)
  t431 = extract<55:48>(v2058)
  t432 = extract<47:40>(v2058)
  t433 = extract<39:32>(v2058)
  t434 = extract<31:24>(v2058)
  t435 = extract<23:16>(v2058)
  t436 = extract<15:8>(v2058)
  t437 = extract<63:56>(v2053)
  t438 = extract<55:48>(v2053)
  t439 = extract<47:40>(v2053)
  t440 = extract<39:32>(v2053)
  t441 = extract<31:24>(v2053)
  t442 = extract<23:16>(v2053)
  t443 = extract<15:8>(v2053)
  t444 = extract<63:56>(v2057)
  t445 = extract<55:48>(v2057)
  t446 = extract<47:40>(v2057)
  t447 = extract<39:32>(v2057)
  t448 = extract<31:24>(v2057)
  t449 = extract<23:16>(v2057)
  t450 = extract<15:8>(v2057)
  t451 = extract<63:56>(v4281)
  t452 = extract<55:48>(v4281)
  t453 = extract<47:40>(v4281)
  t454 = extract<39:32>(v4281)
  t455 = extract<31:24>(v4281)
  t456 = extract<23:16>(v4281)
  t457 = extract<15:8>(v4281)
  t458 = extract<31:0>((0x3f + v4307))
  t459 = (v4320 & 0x3fffffff)
  t460 = (v4329 - 0x3f)
  t461 = extract<31:0>((v4352 + v4313))
  t462 = (v4354 & 0x3fffffff)
  t463 = extract<31:0>(v4352)
  t464 = extract<63:56>(v4370)
  t465 = extract<55:48>(v4370)
  t466 = extract<47:40>(v4370)
  t467 = extract<39:32>(v4370)
  t468 = extract<31:0>((v4323 + v4325))
  t469 = extract<63:56>(v4323)
  t470 = extract<55:48>(v4323)
  t471 = extract<47:40>(v4323)
  t472 = extract<39:32>(v4323)
  t473 = extract<31:24>(v4323)
  t474 = extract<23:16>(v4323)
  t475 = extract<15:8>(v4323)
  t476 = (v4390 & 0x3fffffff)
  t477 = (v4329 - v4408)
  t478 = extract<31:0>((v4355 + v4431))
  t479 = (v4433 - 0x1)
  t480 = (v4354 + extract<31:0>(v4431))
  t481 = (v4436 & 0x3fffffff)
  t482 = (v4359 - v4455)
  t483 = extract<31:0>(v4431)
  t484 = extract<31:0>(v4393)
  t485 = -(v4483)
  t486 = (v4486 & 0x3fffffff)
  t487 = (extract<31:0>(v4313) + extract<31:0>(v4510))
  t488 = -(v4512)
  t489 = (v4521 & 0x3fffffff)
  t490 = extract<31:0>(v4510)
  t491 = (v4320 | 0x3fffffc0)
  t492 = (v4390 - v4559)
  t493 = (v4567 & 0x3fffffff)
  t494 = extract<63:56>(v4577)
  t495 = extract<55:48>(v4577)
  t496 = extract<47:40>(v4577)
  t497 = extract<39:32>(v4577)
  t498 = extract<31:24>(v4576)
  t499 = extract<23:16>(v4576)
  t500 = extract<15:8>(v4576)
  t501 = (v4576 - v4408)
  t502 = (v4446 - extract<31:0>(v4610))
  t503 = extract<63:56>(v4613)
  t504 = extract<55:48>(v4613)
  t505 = extract<47:40>(v4613)
  t506 = extract<39:32>(v4613)
  t507 = extract<31:24>(v4612)
  t508 = extract<23:16>(v4612)
  t509 = extract<15:8>(v4612)
  t510 = (v4612 & 0x3fffffff)
  t511 = (v4634 - v4455)
  t512 = extract<31:0>(v4610)
  t513 = ~(v4559)
  t514 = extract<15:0>(v4662)
  t515 = zext<?>(v4665)
  t516 = (v4502 - v4666)
  t517 = extract<31:0>(v4684)
  t518 = (v4686 - extract<31:0>(v4610))
  t519 = (extract<31:0>(v4352) + extract<31:0>(v4431))
  t520 = (v4698 + v4689)
  t521 = (v4707 - extract<31:0>(v4510))
  t522 = (0x3fffffff & v4716)
  t523 = (v4530 - v4725)
  t524 = extract<31:0>((v4613 + v4684))
  t525 = (v4743 & 0x3fffffff)
  t526 = extract<63:56>(v4474)
  t527 = extract<55:48>(v4474)
  t528 = extract<47:40>(v4474)
  t529 = extract<39:32>(v4474)
  t530 = extract<31:0>((v4769 + v4788))
  t531 = extract<63:56>(v4813)
  t532 = extract<55:48>(v4813)
  t533 = extract<47:40>(v4813)
  t534 = extract<39:32>(v4813)
  t535 = extract<31:24>(v4813)
  t536 = extract<23:16>(v4813)
  t537 = extract<15:8>(v4813)
  t538 = ((extract<7:0>((v4769 + v4788)) - ((((v4508 == 0) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | ((v4536 == 0) ? 0x1 : 0x0))) + (((((~(v4678) & ~(v4682)) == 1) ? 0x1 : 0x0) & ((v4751 == 1) ? 0x1 : 0x0)) | (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0)))
  t539 = zext<?>(v4864)
  t540 = extract<31:0>(v4801)
  t541 = extract<31:0>(v4828)
  t542 = extract<31:0>(v5175)
  t543 = zext<?>(v5441)
  t544 = extract<31:24>(v5442)
  t545 = extract<23:16>(v5442)
  t546 = extract<15:8>(v5442)
  t547 = extract<63:56>(v5989)
  t548 = extract<55:48>(v5989)
  t549 = extract<47:40>(v5989)
  t550 = extract<39:32>(v5989)
  t551 = extract<31:24>(v5989)
  t552 = extract<23:16>(v5989)
  t553 = extract<15:8>(v5989)
  t554 = extract<63:56>(v5975)
  t555 = extract<55:48>(v5975)
  t556 = extract<47:40>(v5975)
  t557 = extract<39:32>(v5975)
  t558 = extract<31:24>(v5975)
  t559 = extract<23:16>(v5975)
  t560 = extract<15:8>(v5975)
  t561 = extract<63:56>(v6141)
  t562 = extract<55:48>(v6141)
  t563 = extract<47:40>(v6141)
  t564 = extract<39:32>(v6141)
  t565 = extract<31:24>(v6141)
  t566 = extract<23:16>(v6141)
  t567 = extract<15:8>(v6141)
  t568 = extract<63:56>(v6217)
  t569 = extract<55:48>(v6217)
  t570 = extract<47:40>(v6217)
  t571 = extract<39:32>(v6217)
  t572 = extract<31:24>(v6217)
  t573 = extract<23:16>(v6217)
  t574 = extract<15:8>(v6217)
  t575 = extract<63:56>(v6481)
  t576 = extract<55:48>(v6481)
  t577 = extract<47:40>(v6481)
  t578 = extract<39:32>(v6481)
  t579 = extract<31:24>(v6481)
  t580 = extract<23:16>(v6481)
  t581 = extract<15:8>(v6481)
  t582 = ((extract<7:0>(v4813) + (((v4346 == 1) ? 0x1 : 0x0) & ((v4365 == 1) ? 0x1 : 0x0))) + v4785)
  t583 = zext<?>(v6580)
  t584 = (v5441 ^ 0x1)
  t585 = zext<?>(v6628)
  t586 = extract<63:56>(v6651)
  t587 = extract<55:48>(v6651)
  t588 = extract<47:40>(v6651)
  t589 = extract<39:32>(v6651)
  t590 = extract<31:24>(v6651)
  t591 = extract<23:16>(v6651)
  t592 = extract<15:8>(v6651)
  t593 = extract<63:56>(v6726)
  t594 = extract<55:48>(v6726)
  t595 = extract<47:40>(v6726)
  t596 = extract<39:32>(v6726)
  t597 = extract<31:24>(v6726)
  t598 = extract<23:16>(v6726)
  t599 = extract<15:8>(v6726)
  t600 = extract<63:56>(v7196)
  t601 = extract<55:48>(v7196)
  t602 = extract<47:40>(v7196)
  t603 = extract<39:32>(v7196)
  t604 = extract<31:24>(v7196)
  t605 = extract<23:16>(v7196)
  t606 = extract<15:8>(v7196)
  t607 = extract<63:56>(v7538)
  t608 = extract<55:48>(v7538)
  t609 = extract<47:40>(v7538)
  t610 = extract<39:32>(v7538)
  t611 = extract<31:24>(v7538)
  t612 = extract<23:16>(v7538)
  t613 = extract<15:8>(v7538)
  t614 = extract<63:56>(v7551)
  t615 = extract<55:48>(v7551)
  t616 = extract<47:40>(v7551)
  t617 = extract<39:32>(v7551)
  t618 = extract<31:24>(v7551)
  t619 = extract<23:16>(v7551)
  t620 = extract<15:8>(v7551)
  t621 = extract<63:56>(v7577)
  t622 = extract<55:48>(v7577)
  t623 = extract<47:40>(v7577)
  t624 = extract<39:32>(v7577)
  t625 = extract<31:24>(v7577)
  t626 = extract<23:16>(v7577)
  t627 = extract<15:8>(v7577)
  t628 = extract<63:56>(v7590)
  t629 = extract<55:48>(v7590)
  t630 = extract<47:40>(v7590)
  t631 = extract<39:32>(v7590)
  t632 = extract<31:24>(v7590)
  t633 = extract<23:16>(v7590)
  t634 = extract<15:8>(v7590)
  t635 = extract<63:56>(v7603)
  t636 = extract<55:48>(v7603)
  t637 = extract<47:40>(v7603)
  t638 = extract<39:32>(v7603)
  t639 = extract<31:24>(v7603)
  t640 = extract<23:16>(v7603)
  t641 = extract<15:8>(v7603)
  t642 = extract<63:56>(v7616)
  t643 = extract<55:48>(v7616)
  t644 = extract<47:40>(v7616)
  t645 = extract<39:32>(v7616)
  t646 = extract<31:24>(v7616)
  t647 = extract<23:16>(v7616)
  t648 = extract<15:8>(v7616)
  t649 = extract<63:56>(v7629)
  t650 = extract<55:48>(v7629)
  t651 = extract<47:40>(v7629)
  t652 = extract<39:32>(v7629)
  t653 = extract<31:24>(v7629)
  t654 = extract<23:16>(v7629)
  t655 = extract<15:8>(v7629)
  t656 = extract<63:56>(v7642)
  t657 = extract<55:48>(v7642)
  t658 = extract<47:40>(v7642)
  t659 = extract<39:32>(v7642)
  t660 = extract<31:24>(v7642)
  t661 = extract<23:16>(v7642)
  t662 = extract<15:8>(v7642)
  t663 = extract<63:56>(v7655)
  t664 = extract<55:48>(v7655)
  t665 = extract<47:40>(v7655)
  t666 = extract<39:32>(v7655)
  t667 = extract<31:24>(v7655)
  t668 = extract<23:16>(v7655)
  t669 = extract<15:8>(v7655)
  t670 = extract<63:56>(v7796)
  t671 = extract<55:48>(v7796)
  t672 = extract<47:40>(v7796)
  t673 = extract<39:32>(v7796)
  t674 = extract<31:24>(v7796)
  t675 = extract<23:16>(v7796)
  t676 = extract<15:8>(v7796)
  t677 = (v9855 - v9844)
  t678 = ((0x1c54230 + extract<31:0>(v9862)) + zext<?>(v9878))
  t679 = extract<63:56>(v9900)
  t680 = extract<55:48>(v9900)
  t681 = extract<47:40>(v9900)
  t682 = extract<39:32>(v9900)
  t683 = extract<31:24>(v9900)
  t684 = extract<23:16>(v9900)
  t685 = extract<15:8>(v9900)
  t686 = extract<63:56>(v10154)
  t687 = extract<55:48>(v10154)
  t688 = extract<47:40>(v10154)
  t689 = extract<39:32>(v10154)
  t690 = extract<31:24>(v10154)
  t691 = extract<23:16>(v10154)
  t692 = extract<15:8>(v10154)
  t693 = (v10187 - v10194)
  t694 = extract<63:56>(v10268)
  t695 = extract<55:48>(v10268)
  t696 = extract<47:40>(v10268)
  t697 = extract<39:32>(v10268)
  t698 = extract<31:24>(v10268)
  t699 = extract<23:16>(v10268)
  t700 = extract<15:8>(v10268)
  t701 = (0x297c8c19 & extract<31:0>(v7655))
  t702 = extract<63:56>(v10515)
  t703 = extract<55:48>(v10515)
  t704 = extract<47:40>(v10515)
  t705 = extract<39:32>(v10515)
  t706 = extract<31:24>(v10515)
  t707 = extract<23:16>(v10515)
  t708 = extract<15:8>(v10515)
  t709 = extract<63:56>(v10815)
  t710 = extract<55:48>(v10815)
  t711 = extract<47:40>(v10815)
  t712 = extract<39:32>(v10815)
  t713 = extract<31:24>(v10815)
  t714 = extract<23:16>(v10815)
  t715 = extract<15:8>(v10815)
  t716 = extract<63:56>(v11151)
  t717 = extract<55:48>(v11151)
  t718 = extract<47:40>(v11151)
  t719 = extract<39:32>(v11151)
  t720 = extract<31:24>(v11151)
  t721 = extract<23:16>(v11151)
  t722 = extract<15:8>(v11151)
  t723 = extract<63:56>(v11338)
  t724 = extract<55:48>(v11338)
  t725 = extract<47:40>(v11338)
  t726 = extract<39:32>(v11338)
  t727 = extract<31:24>(v11338)
  t728 = extract<23:16>(v11338)
  t729 = extract<15:8>(v11338)
  t730 = extract<63:56>(v11389)
  t731 = extract<55:48>(v11389)
  t732 = extract<47:40>(v11389)
  t733 = extract<39:32>(v11389)
  t734 = extract<31:24>(v11389)
  t735 = extract<23:16>(v11389)
  t736 = extract<15:8>(v11389)
  t737 = extract<63:56>(v11492)
  t738 = extract<55:48>(v11492)
  t739 = extract<47:40>(v11492)
  t740 = extract<39:32>(v11492)
  t741 = extract<31:24>(v11492)
  t742 = extract<23:16>(v11492)
  t743 = extract<15:8>(v11492)
  t744 = (v11751 - v11740)
  t745 = ((extract<31:0>(v11795) + 0xff) + zext<?>(v11804))
  t746 = extract<63:56>(v12389)
  t747 = extract<55:48>(v12389)
  t748 = extract<47:40>(v12389)
  t749 = extract<39:32>(v12389)
  t750 = extract<31:24>(v12389)
  t751 = extract<23:16>(v12389)
  t752 = extract<15:8>(v12389)
  t753 = extract<63:56>(v12429)
  t754 = extract<55:48>(v12429)
  t755 = extract<47:40>(v12429)
  t756 = extract<39:32>(v12429)
  t757 = extract<31:24>(v12429)
  t758 = extract<23:16>(v12429)
  t759 = extract<15:8>(v12429)
  t760 = extract<63:56>(v12442)
  t761 = extract<55:48>(v12442)
  t762 = extract<47:40>(v12442)
  t763 = extract<39:32>(v12442)
  t764 = extract<31:24>(v12442)
  t765 = extract<23:16>(v12442)
  t766 = extract<15:8>(v12442)
  t767 = extract<63:56>(v12582)
  t768 = extract<55:48>(v12582)
  t769 = extract<47:40>(v12582)
  t770 = extract<39:32>(v12582)
  t771 = extract<31:24>(v12582)
  t772 = extract<23:16>(v12582)
  t773 = extract<15:8>(v12582)
  t774 = extract<63:56>(v12607)
  t775 = extract<55:48>(v12607)
  t776 = extract<47:40>(v12607)
  t777 = extract<39:32>(v12607)
  t778 = extract<31:24>(v12607)
  t779 = extract<23:16>(v12607)
  t780 = extract<15:8>(v12607)
  t781 = extract<63:56>(v12620)
  t782 = extract<55:48>(v12620)
  t783 = extract<47:40>(v12620)
  t784 = extract<39:32>(v12620)
  t785 = extract<31:24>(v12620)
  t786 = extract<23:16>(v12620)
  t787 = extract<15:8>(v12620)
  t788 = extract<63:56>(v12635)
  t789 = extract<55:48>(v12635)
  t790 = extract<47:40>(v12635)
  t791 = extract<39:32>(v12635)
  t792 = extract<31:24>(v12635)
  t793 = extract<23:16>(v12635)
  t794 = extract<15:8>(v12635)
  t795 = extract<63:56>(v13289)
  t796 = extract<55:48>(v13289)
  t797 = extract<47:40>(v13289)
  t798 = extract<39:32>(v13289)
  t799 = extract<31:24>(v13289)
  t800 = extract<23:16>(v13289)
  t801 = extract<15:8>(v13289)
  t802 = extract<63:56>(v20386)
  t803 = extract<55:48>(v20386)
  t804 = extract<47:40>(v20386)
  t805 = extract<39:32>(v20386)
  t806 = extract<31:24>(v20386)
  t807 = extract<23:16>(v20386)
  t808 = extract<15:8>(v20386)
  t809 = extract<31:0>(v20203)
  t810 = extract<63:56>(v20788)
  t811 = extract<55:48>(v20788)
  t812 = extract<47:40>(v20788)
  t813 = extract<39:32>(v20788)
  t814 = extract<31:24>(v20788)
  t815 = extract<23:16>(v20788)
  t816 = extract<15:8>(v20788)
  t817 = (0x7498c514 & extract<31:0>(v20918))
  t818 = (v20920 + v20920)
  t819 = extract<31:0>((v20908 + v20918))
  t820 = (v20937 - v20928)
  t821 = (extract<31:0>(v20957) & 0x27b7d074)
  t822 = (v20937 & 0x1ffffff)
  t823 = (v20944 & 0x1ffffff)
  t824 = (0x93dbe83a + extract<31:0>(v21041))
  t825 = (0x98c514 - v21019)
  t826 = (v21027 - v21019)
  t827 = (v21066 + extract<31:0>(v21090))
  t828 = (v21109 & 0x1ffffff)
  t829 = (v21109 - v20973)
  t830 = (v21128 - extract<31:0>(v21107))
  t831 = (0x1ffffff & v21137)
  t832 = (extract<31:0>(v21170) & 0x2793)
  t833 = (0x1dbe83a - v21120)
  t834 = (extract<31:0>(v21041) + extract<31:0>(v21090))
  t835 = (v21227 & 0x1ffffff)
  t836 = (extract<31:0>(v21250) & extract<31:0>(v21090))
  t837 = (v21252 | extract<31:0>(v21225))
  t838 = (v21146 - v21120)
  t839 = (v20973 + extract<31:0>(v21107))
  t840 = -(v21285)
  t841 = (v21294 & 0x1ffffff)
  t842 = (extract<31:0>(v21317) & extract<31:0>(v21107))
  t843 = (v21319 | extract<31:0>(v21283))
  t844 = (v21327 + v21186)
  t845 = (0x13c9 + extract<31:0>(v21196))
  t846 = (v21344 + v21260)
  t847 = (v21353 - v21335)
  t848 = extract<63:56>(v21445)
  t849 = extract<55:48>(v21445)
  t850 = extract<47:40>(v21445)
  t851 = extract<39:32>(v21445)
  t852 = extract<31:24>(v21445)
  t853 = extract<23:16>(v21445)
  t854 = extract<15:8>(v21445)
  t855 = extract<63:56>(v21529)
  t856 = extract<55:48>(v21529)
  t857 = extract<47:40>(v21529)
  t858 = extract<39:32>(v21529)
  t859 = extract<31:24>(v21529)
  t860 = extract<23:16>(v21529)
  t861 = extract<15:8>(v21529)
  t862 = extract<63:56>(v21548)
  t863 = extract<55:48>(v21548)
  t864 = extract<47:40>(v21548)
  t865 = extract<39:32>(v21548)
  t866 = extract<31:24>(v21548)
  t867 = extract<23:16>(v21548)
  t868 = extract<15:8>(v21548)
  t869 = extract<63:56>(v23746)
  t870 = extract<55:48>(v23746)
  t871 = extract<47:40>(v23746)
  t872 = extract<39:32>(v23746)
  t873 = extract<31:24>(v23746)
  t874 = extract<23:16>(v23746)
  t875 = extract<15:8>(v23746)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ebf367: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1817415bc: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1817415ce: mov rdx, rcx
    rdx = v2790;

    // 0x1817415d1: mov rbx, rcx
    rbx = v2790;

    // 0x1817415d4: xor rdx, rax
    rdx = v2792;

    // 0x1817415db: mov rcx, rdx
    rcx = v2805;

    // 0x1817415e2: mov rsi, rdx
    rsi = v2805;

    // 0x1817415fd: mov rax, rbx
    rax = v2796;

    // 0x181741600: xor rax, rdx
    rax = v2845;

    // 0x181741607: mov rcx, rax
    rcx = v2856;

    // 0x18174160e: mov rdi, rax
    rdi = v2856;

    // 0x181741622: mov r10, rdi
    r10 = v2896;

    // 0x181741641: mov r8, rbx
    r8 = v2796;

    // 0x181741644: xor r8, rdi
    r8 = v2918;

    // 0x18174164b: mov rcx, r8
    rcx = v2929;

    // 0x181741652: mov r9, r8
    r9 = v2929;

    // 0x18174168a: mov r9, rbx
    r9 = v2796;

    // 0x18174168d: xor r9, rdi
    r9 = v3013;

    // 0x181741694: mov rcx, r9
    rcx = v3024;

    // 0x18174169b: mov r10, r9
    r10 = v3024;

    // 0x1817416da: mov r9, rbx
    r9 = v2796;

    // 0x1817416dd: xor r9, r8
    r9 = v3116;

    // 0x1817416e4: mov rcx, r9
    rcx = v3127;

    // 0x1817416eb: mov r10, r9
    r10 = v3127;

    // 0x181741721: mov rdi, rcx
    rdi = v3208;

    // 0x181741739: mov r10, rsi
    r10 = v3228;

    // 0x18174173c: xor r10, r9
    r10 = v3230;

    // 0x181741743: mov rcx, r10
    rcx = v3241;

    // 0x18174174a: mov r8, r10
    r8 = v3241;

    // 0x181741758: mov r11, rsi
    r11 = v3228;

    // 0x18174175b: xor r11, rdx
    r11 = v2845;

    // 0x181741762: mov rcx, r11
    rcx = v3283;

    // 0x181741769: mov rdi, r11
    rdi = v3283;

    // 0x18174179b: mov r8, rsi
    r8 = v3228;

    // 0x18174179e: xor r8, rdx
    r8 = v3350;

    // 0x1817417a5: mov rcx, r8
    rcx = v3361;

    // 0x1817417ac: mov r10, r8
    r10 = v3361;

    // 0x1817417cf: or rcx, r9
    rcx = v3343;

    // 0x1817417df: mov r9, rsi
    r9 = v3228;

    // 0x1817417e2: xor r9, r8
    r9 = v3433;

    // 0x1817417e9: mov rcx, r9
    rcx = v3444;

    // 0x1817417f0: mov r10, r9
    r10 = v3444;

    // 0x1817417f7: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x181741823: mov r9, rcx
    r9 = v3507;

    // 0x181741835: xor rsi, rdx
    rsi = v3527;

    // 0x18174183c: mov rcx, rsi
    rcx = v3536;

    // 0x181741843: mov r8, rsi
    r8 = v3536;

    // 0x18174185f: mov rcx, r8
    rcx = v3576;

    // 0x181741862: sub rcx, rax
    rcx = v3594;

    // 0x181741872: imul rdx, r9
    rdx = v3606;

    // 0x181741876: mov r10, rdx
    r10 = v3614;

    // 0x181741895: mov r8, rbx
    r8 = v2796;

    // 0x181741898: xor r8, rdi
    r8 = v3639;

    // 0x18174189f: mov rcx, r8
    rcx = v3650;

    // 0x1817418a6: mov rsi, r8
    rsi = v3650;

    // 0x1817418b0: add r10, rax
    r10 = v3618;

    // 0x1817418c4: mov rdi, rbx
    rdi = v2796;

    // 0x1817418c7: xor rdi, rax
    rdi = v3698;

    // 0x1817418ce: mov rcx, rdi
    rcx = v3709;

    // 0x1817418d5: mov r8, rdi
    r8 = v3709;

    // 0x181741900: mov r8, rbx
    r8 = v2796;

    // 0x181741903: xor r8, rdi
    r8 = v3765;

    // 0x18174190a: mov rcx, r8
    rcx = v3776;

    // 0x181741911: mov r9, r8
    r9 = v3776;

    // 0x18174194d: mov r14, r8
    r14 = v3862;

    // 0x181741960: mov r8, rbx
    r8 = v2796;

    // 0x18174196b: xor r8, rdi
    r8 = v3877;

    // 0x181741972: mov rcx, r8
    rcx = v3899;

    // 0x181741979: mov r9, r8
    r9 = v3899;

    // 0x1817419a1: mov r9, rcx
    r9 = v3970;

    // 0x1817419ae: mov rdi, rbx
    rdi = v2796;

    // 0x1817419b1: xor rdi, rax
    rdi = v3974;

    // 0x1817419b8: mov rcx, rdi
    rcx = v3985;

    // 0x1817419bf: mov r8, rdi
    r8 = v3985;

    // 0x1817419ee: sub r8, r14
    r8 = v4063;

    // 0x181741a02: mov rdx, rax
    rdx = v4100;

    // 0x181741a50: add rcx, r10
    rcx = v3679;

    // 0x181741a71: add rcx, rdx
    rcx = v4206;

    // 0x181741a85: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181741aa7: imul rax, rcx
    rax = t1;

    // 0x181741aab: mov r11, rax
    r11 = v4307;

    // 0x181741aae: shr r11, 0x1e
    r11 = t2;

    // 0x181741ab2: lea r14d, [rax + 0x3f]
    r14 = t3;

    // 0x181741ab6: mov rdi, rax
    rdi = v4307;

    // 0x181741abe: mov eax, r14d
    rax = t3;

    // 0x181741ac1: and eax, ebx
    rax = t4;

    // 0x181741ac8: setb cl
    rcx = t5;

    // 0x181741acb: lea edx, [rcx + r11]
    rdx = t6;

    // 0x181741acf: mov r8d, edx
    r8 = t6;

    // 0x181741ad2: and r8d, ebx
    r8 = t7;

    // 0x181741ad5: sete sil
    rsi = t8;

    // 0x181741ad9: mov r9d, ecx
    r9 = t9;

    // 0x181741adc: and r9b, sil
    r9 = t10;

    // 0x181741ae4: lea r12d, [rdi + rbx]
    r12 = t11;

    // 0x181741ae8: mov r9, rdi
    r9 = v4323;

    // 0x181741af0: mov edi, r12d
    rdi = t11;

    // 0x181741af3: and edi, ebx
    rdi = t12;

    // 0x181741af9: seta bpl
    rbp = t13;

    // 0x181741afd: lea esi, [rdx + rbp]
    rsi = t14;

    // 0x181741b00: dec esi
    rsi = t15;

    // 0x181741b02: mov r10d, edx
    r10 = t6;

    // 0x181741b05: add r10d, ebp
    r10 = t16;

    // 0x181741b08: and esi, ebx
    rsi = t17;

    // 0x181741b0d: seta al
    rax = t18;

    // 0x181741b10: mov r15d, ebp
    r15 = t19;

    // 0x181741b13: or r15b, al
    r15 = t20;

    // 0x181741b16: mov eax, r9d
    rax = t21;

    // 0x181741b19: neg eax
    rax = t22;

    // 0x181741b1d: and eax, ebx
    rax = t23;

    // 0x181741b1f: setne dl
    rdx = t24;

    // 0x181741b22: add r11d, edx
    r11 = t25;

    // 0x181741b25: neg r11d
    r11 = t26;

    // 0x181741b28: and r11d, ebx
    r11 = t27;

    // 0x181741b2b: setne r9b
    r9 = t28;

    // 0x181741b2f: sete r13b
    r13 = t29;

    // 0x181741b33: mov r8d, edx
    r8 = t30;

    // 0x181741b36: and r8b, r13b
    r8 = t31;

    // 0x181741b39: or r8b, r9b
    r8 = t32;

    // 0x181741b3c: or r14d, 0x3fffffc0
    r14 = t33;

    // 0x181741b43: sub r12d, r14d
    r12 = t34;

    // 0x181741b46: and r12d, ebx
    r12 = t35;

    // 0x181741b57: seta r9b
    r9 = t36;

    // 0x181741b5b: sub r10d, r9d
    r10 = t37;

    // 0x181741b5e: mov edi, r10d
    rdi = t37;

    // 0x181741b69: and edi, ebx
    rdi = t38;

    // 0x181741b6d: seta sil
    rsi = t39;

    // 0x181741b71: mov edi, r9d
    rdi = t40;

    // 0x181741b74: or dil, sil
    rdi = t41;

    // 0x181741b77: not r14d
    r14 = t42;

    // 0x181741b7a: movzx r14d, r14w
    r14 = t43;

    // 0x181741b83: seta sil
    rsi = t44;

    // 0x181741b87: mov eax, esi
    rax = t45;

    // 0x181741b89: sub eax, r9d
    rax = t46;

    // 0x181741b8c: add ecx, ebp
    rcx = t47;

    // 0x181741b8e: add ecx, eax
    rcx = t48;

    // 0x181741b90: sub ecx, edx
    rcx = t49;

    // 0x181741b92: and ebx, ecx
    rbx = t50;

    // 0x181741b97: seta al
    rax = t51;

    // 0x181741b9a: lea edx, [r10 + rsi]
    rdx = t52;

    // 0x181741ba4: sete dl
    rdx = t53;

    // 0x181741ba7: and sil, dl
    rsi = t54;

    // 0x181741baa: or sil, al
    rsi = t55;

    // 0x181741bad: sub r15b, dil
    r15 = t56;

    // 0x181741bb8: mov rdx, qword ptr [rsp + 0x38]
    rdx = v4372;

    // 0x181741bbd: lea ebx, [r15 + rdx]
    rbx = t57;

    // 0x181741bc1: sub bl, r8b
    rbx = t58;

    // 0x181741bc4: add bl, sil
    rbx = t59;

    // 0x181741bc7: mov r10, qword ptr [rsp + 0x68]
    r10 = v4323;

    // 0x181741bcc: mov rax, r10
    rax = v4809;

    // 0x181741bcf: shr rax, 0x3c
    rax = t60;

    // 0x181741bd3: add al, dl
    rax = t61;

    // 0x181741bd5: mov r15, rax
    r15 = v4820;

    // 0x181741bdd: shl rcx, 0x1e
    rcx = t62;

    // 0x181741be1: or r14, rcx
    r14 = t63;

    // 0x181741bee: and r8, r14
    r8 = t64;

    // 0x181741bf1: movzx eax, bl
    rax = t65;

    // 0x181741bf4: shl rax, 0x3c
    rax = t66;

    // 0x181741bf8: or r8, rax
    r8 = t67;

    // 0x181741c05: mov rdx, r8
    rdx = v4875;

    // 0x181741c08: xor rdx, rax
    rdx = t68;

    // 0x181741c0b: imul rdx, rax
    rdx = t69;

    // 0x181741c0f: mov rcx, rdx
    rcx = v4893;

    // 0x181741c12: shr rcx, 0x3c
    rcx = t70;

    // 0x181741c16: mov r11, rdx
    r11 = v4893;

    // 0x181741c19: shr r11, 0x20
    r11 = t71;

    // 0x181741c1d: shr r11, cl
    r11 = t72;

    // 0x181741c2a: mov rdi, r8
    rdi = v4875;

    // 0x181741c2d: xor rdi, rsi
    rdi = t73;

    // 0x181741c30: imul rdi, rsi
    rdi = t74;

    // 0x181741c34: mov rcx, rdi
    rcx = v4933;

    // 0x181741c37: shr rcx, 0x3c
    rcx = t75;

    // 0x181741c3b: mov r9, rdi
    r9 = v4933;

    // 0x181741c3e: shr r9, 0x20
    r9 = t76;

    // 0x181741c42: shr r9, cl
    r9 = t77;

    // 0x181741c45: xor r11, rdx
    r11 = t78;

    // 0x181741c48: imul r11, rax
    r11 = t79;

    // 0x181741c4c: xor r9, rdi
    r9 = t80;

    // 0x181741c4f: imul r9, rsi
    r9 = t81;

    // 0x181741c53: xor r9, r11
    r9 = t82;

    // 0x181741c60: xor rax, r9
    rax = t83;

    // 0x181741c6d: mov rsi, r8
    rsi = v4875;

    // 0x181741c70: xor rsi, rdx
    rsi = t84;

    // 0x181741c73: imul rsi, rdx
    rsi = t85;

    // 0x181741c77: mov rcx, rsi
    rcx = v5011;

    // 0x181741c7a: shr rcx, 0x3c
    rcx = t86;

    // 0x181741c7e: mov rdi, rsi
    rdi = v5011;

    // 0x181741c81: shr rdi, 0x20
    rdi = t87;

    // 0x181741c85: shr rdi, cl
    rdi = t88;

    // 0x181741c88: xor rdi, rsi
    rdi = t89;

    // 0x181741c8b: imul rdi, rdx
    rdi = t90;

    // 0x181741c8f: xor rdi, r11
    rdi = t91;

    // 0x181741c9c: xor rdx, rdi
    rdx = t92;

    // 0x181741c9f: or rdx, rax
    rdx = t93;

    // 0x181741cac: xor r8, rax
    r8 = t94;

    // 0x181741caf: imul r8, rax
    r8 = t95;

    // 0x181741cb3: mov rcx, r8
    rcx = v5083;

    // 0x181741cb6: shr rcx, 0x3c
    rcx = t96;

    // 0x181741cba: mov rsi, r8
    rsi = v5083;

    // 0x181741cbd: shr rsi, 0x20
    rsi = t97;

    // 0x181741cc1: shr rsi, cl
    rsi = t98;

    // 0x181741cc4: xor rsi, r8
    rsi = t99;

    // 0x181741cc7: imul rsi, rax
    rsi = t100;

    // 0x181741ccb: xor rsi, r11
    rsi = t101;

    // 0x181741cd8: xor rcx, rsi
    rcx = t102;

    // 0x181741cdb: mov esi, ebx
    rsi = t103;

    // 0x181741cdd: and sil, 8
    rsi = t104;

    // 0x181741ce1: shr sil, 3
    rsi = t105;

    // 0x181741ce5: mov rax, r10
    rax = v4809;

    // 0x181741ce8: shr rax, 0x3f
    rax = t106;

    // 0x181741cec: mov ebx, r15d
    rbx = t107;

    // 0x181741cef: and bl, 8
    rbx = t108;

    // 0x181741cf2: shr bl, 3
    rbx = t109;

    // 0x181741cf5: xor al, bl
    rax = t110;

    // 0x181741cf7: mov edi, ebx
    rdi = t111;

    // 0x181741cf9: xor dil, sil
    rdi = t112;

    // 0x181741cfc: and dil, al
    rdi = t113;

    // 0x181741cff: xor dil, sil
    rdi = t114;

    // 0x181741d02: or rcx, rdx
    rcx = t115;

    // 0x181741d05: not dil
    rdi = t116;

    // 0x181741d08: setne r14b
    r14 = t117;

    // 0x181741d0c: and r14b, dil
    r14 = t118;

    // 0x181741d12: mov r12, qword ptr [rsp + 0x90]
    r12 = v2673;

    // 0x181741d2c: mov rsi, r9
    rsi = v5240;

    // 0x181741d2f: xor rsi, rdx
    rsi = v5242;

    // 0x181741d36: mov rcx, rsi
    rcx = v5253;

    // 0x181741d3d: mov r11, rsi
    r11 = v5253;

    // 0x181741d5a: mov rdx, r9
    rdx = v5240;

    // 0x181741d5d: xor rdx, rax
    rdx = v5300;

    // 0x181741d64: mov rcx, rdx
    rcx = v5311;

    // 0x181741d6b: mov rsi, rdx
    rsi = v5311;

    // 0x181741d96: mov rsi, r9
    rsi = v5240;

    // 0x181741d99: xor rsi, rdx
    rsi = v5367;

    // 0x181741da0: mov rcx, rsi
    rcx = v5378;

    // 0x181741da7: mov rdi, rsi
    rdi = v5378;

    // 0x181741dcb: movzx edx, bl
    rdx = t119;

    // 0x181741dd8: mov r8, qword ptr [rsp]
    r8 = v4262;

    // 0x181741de0: mov r10, rdx
    r10 = v5454;

    // 0x181741df3: mov rsi, r9
    rsi = v5240;

    // 0x181741df6: xor rsi, rdx
    rsi = v5478;

    // 0x181741dfd: mov rcx, rsi
    rcx = v5489;

    // 0x181741e04: mov rdi, rsi
    rdi = v5489;

    // 0x181741e2c: mov rdi, rcx
    rdi = v5560;

    // 0x181741e39: mov rdx, r9
    rdx = v5240;

    // 0x181741e3c: xor rdx, rax
    rdx = v5564;

    // 0x181741e43: mov rcx, rdx
    rcx = v5575;

    // 0x181741e4a: mov rsi, rdx
    rsi = v5575;

    // 0x181741e59: mov r13, rdi
    r13 = v5606;

    // 0x181741e66: mov rcx, qword ptr [rsp + 0x18]
    rcx = v3679;

    // 0x181741e6e: sub rsi, qword ptr [rsp + 0x20]
    rsi = v5635;

    // 0x181741e73: sub rsi, qword ptr [rsp + 0x30]
    rsi = v5643;

    // 0x181741e78: mov rdi, qword ptr [rsp + 0x10]
    rdi = v4237;

    // 0x181741e7d: sub rsi, rdi
    rsi = v5651;

    // 0x181741e80: sub rsi, r8
    rsi = v5661;

    // 0x181741e90: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x181741e9c: add rcx, qword ptr [rsp + 0x28]
    rcx = v5700;

    // 0x181741ea1: add rcx, rdi
    rcx = v5708;

    // 0x181741ea4: add rcx, r8
    rcx = v5716;

    // 0x181741eb8: add rdx, rax
    rdx = v5734;

    // 0x181741ebb: mov rdi, rdx
    rdi = v5746;

    // 0x181741ec3: mov rax, qword ptr [rsp + 0x48]
    rax = v3000;

    // 0x181741ecd: mov rcx, qword ptr [rsp + 0x50]
    rcx = v3191;

    // 0x181741ed5: mov r15, qword ptr [rsp + 0x80]
    r15 = v4016;

    // 0x181741edd: or r15, qword ptr [rsp + 0x58]
    r15 = v3834;

    // 0x181741ee2: mov rbp, qword ptr [rsp + 0x78]
    rbp = v3507;

    // 0x181741eea: or rcx, r15
    rcx = v5796;

    // 0x181741ef2: mov rax, rcx
    rax = v5803;

    // 0x181741f26: add rcx, rax
    rcx = v5840;

    // 0x181741f37: add r9, rax
    r9 = v5840;

    // 0x181741f3a: mov r8, r10
    r8 = v5467;

    // 0x181741f3d: mov r14, r10
    r14 = v5467;

    // 0x181741f44: or r14, r13
    r14 = v5613;

    // 0x181741f47: mov rbx, qword ptr [rsp + 0x70]
    rbx = v4224;

    // 0x181741f55: sub r9, rcx
    r9 = v5886;

    // 0x181741f5c: or r14, rbx
    r14 = v5916;

    // 0x181741f64: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181741f73: imul rcx, rax
    rcx = t120;

    // 0x181741f7b: add rcx, rax
    rcx = v5963;

    // 0x181741f7e: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x181741f83: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x181741f88: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181741f90: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x181741fbd: mov r11, qword ptr [rsp + 0x98]
    r11 = v3466;

    // 0x181741fc8: sub rdx, rax
    rdx = t121;

    // 0x181741fcb: sub rdx, rcx
    rdx = t122;

    // 0x181741fd8: add rdi, rdx
    rdi = t123;

    // 0x181741fdb: mov rdx, rbx
    rdx = v5916;

    // 0x181741fde: or rdx, r13
    rdx = v5613;

    // 0x181741fe1: or rdx, r15
    rdx = v5787;

    // 0x181741fe4: mov r13, qword ptr [rsp + 0x88]
    r13 = v3208;

    // 0x181741fec: mov r10, r13
    r10 = v6090;

    // 0x181741fef: or r10, rbp
    r10 = v5794;

    // 0x181741ff2: mov r14, rbp
    r14 = v5794;

    // 0x181741ff5: or r10, rdx
    r10 = v6094;

    // 0x181742008: or r10, r8
    r10 = v6103;

    // 0x18174200b: mov rbp, r8
    rbp = v5894;

    // 0x18174200e: imul rdi, r10
    rdi = v6066;

    // 0x181742012: add rdx, rdi
    rdx = t124;

    // 0x181742027: sub rsi, rax
    rsi = t125;

    // 0x18174202a: sub rsi, rcx
    rsi = t126;

    // 0x181742037: add rdx, rsi
    rdx = t127;

    // 0x18174203a: imul rdx, r10
    rdx = v6187;

    // 0x18174204e: add rax, rdx
    rax = t128;

    // 0x181742070: xor rdi, qword ptr [r12 + 0xa0]
    rdi = t129;

    // 0x181742082: mov rcx, r13
    rcx = v6090;

    // 0x181742093: add rbx, rax
    rbx = v6270;

    // 0x181742096: imul rbx, r14
    rbx = v6272;

    // 0x1817420b0: sub rax, r11
    rax = v6284;

    // 0x1817420d3: mov r13, qword ptr [rsp + 0xb8]
    r13 = v4281;

    // 0x1817420db: imul r10, r13
    r10 = t130;

    // 0x1817420df: sub r10, rdi
    r10 = t131;

    // 0x1817420e6: add r10, rdi
    r10 = v6255;

    // 0x1817420f3: imul rdi, r13
    rdi = t132;

    // 0x1817420f7: sub r13, r10
    r13 = t133;

    // 0x1817420fa: or r15, r14
    r15 = v6101;

    // 0x1817420fd: imul r15, r13
    r15 = v6362;

    // 0x181742101: mov r13, qword ptr [rsp + 0x68]
    r13 = v4323;

    // 0x181742106: sub r13, r10
    r13 = t134;

    // 0x181742109: sub rdi, r10
    rdi = t135;

    // 0x18174210c: add r10, r15
    r10 = t136;

    // 0x18174210f: sub r13, r15
    r13 = t137;

    // 0x181742112: sub rdi, r15
    rdi = t138;

    // 0x181742115: mov r15, r13
    r15 = v6407;

    // 0x181742118: mov r14, qword ptr [rsp + 0x70]
    r14 = v4224;

    // 0x181742121: add r10, r15
    r10 = v6399;

    // 0x181742124: sub rdi, r15
    rdi = v6415;

    // 0x181742127: sub r13, r15
    r13 = v6407;

    // 0x18174212e: add r10, rdi
    r10 = v6431;

    // 0x181742131: sub r13, rdi
    r13 = v6447;

    // 0x181742134: mov r15, qword ptr [rsp]
    r15 = v5613;

    // 0x18174213c: add r13, r10
    r13 = v6459;

    // 0x181742147: mov rcx, qword ptr [rsp + 0x20]
    rcx = v5823;

    // 0x18174215a: add rcx, qword ptr [rsp + 0x18]
    rcx = v5851;

    // 0x18174215f: add rcx, qword ptr [rsp + 8]
    rcx = v5918;

    // 0x181742164: add r9, rcx
    r9 = v6516;

    // 0x18174216f: mov rdi, qword ptr [rsp + 0xa8]
    rdi = v4613;

    // 0x181742177: shl rdi, 0x1e
    rdi = t139;

    // 0x18174217b: mov rcx, qword ptr [rsp + 0xb0]
    rcx = v4577;

    // 0x181742183: or rcx, rdi
    rcx = t140;

    // 0x181742186: mov r8, qword ptr [rsp + 0x38]
    r8 = v4820;

    // 0x18174218b: add r8b, byte ptr [rsp + 0xa0]
    r8 = t141;

    // 0x18174219d: and rdi, rcx
    rdi = t142;

    // 0x1817421a0: movzx r8d, r8b
    r8 = t143;

    // 0x1817421a4: shl r8, 0x3c
    r8 = t144;

    // 0x1817421a8: or rdi, r8
    rdi = t145;

    // 0x1817421b5: imul r8, rdi
    r8 = t146;

    // 0x1817421c3: imul r9, rdi
    r9 = t147;

    // 0x1817421c7: mov r10, qword ptr [rsp + 0xc0]
    r10 = v4145;

    // 0x1817421cf: or r10, r15
    r10 = v6610;

    // 0x1817421d2: mov ecx, dword ptr [rsp + 0x64]
    rcx = t119;

    // 0x1817421d6: xor cl, 1
    rcx = t148;

    // 0x1817421d9: movzx edi, cl
    rdi = t149;

    // 0x1817421dc: or rdi, r10
    rdi = t150;

    // 0x1817421df: add r9, qword ptr [r12 + 0xc8]
    r9 = t151;

    // 0x1817421e7: imul rdi, r9
    rdi = t152;

    // 0x1817421eb: add rdi, r8
    rdi = t153;

    // 0x181742204: mov rdx, qword ptr [rsp + 0x10]
    rdx = v5989;

    // 0x181742209: imul r8, rdx
    r8 = t154;

    // 0x18174220d: mov rcx, qword ptr [rsp + 0x50]
    rcx = v5803;

    // 0x181742212: mov r9, rcx
    r9 = v6680;

    // 0x181742215: imul r9, rdx
    r9 = v6674;

    // 0x181742223: imul r10, r9
    r10 = t155;

    // 0x181742227: add r10, r8
    r10 = t156;

    // 0x181742234: imul r8, rdx
    r8 = t157;

    // 0x181742238: imul r9, rdi
    r9 = t158;

    // 0x18174223c: add r9, r8
    r9 = t159;

    // 0x18174223f: mov rdx, qword ptr [rsp + 0x40]
    rdx = v5945;

    // 0x181742248: add r9, r10
    r9 = v6694;

    // 0x181742261: mov r10, qword ptr [rsp + 0xc8]
    r10 = v2796;

    // 0x18174227f: add r9, r8
    r9 = v6751;

    // 0x181742294: add rdi, rcx
    rdi = v6773;

    // 0x18174229b: add r9, rdi
    r9 = v6791;

    // 0x18174229e: sub rcx, rdi
    rcx = v6773;

    // 0x1817422bd: add rdi, rcx
    rdi = v6803;

    // 0x1817422c0: add r8, rcx
    r8 = v6803;

    // 0x1817422c7: add r9, rdi
    r9 = v6839;

    // 0x1817422ca: sub r8, rdi
    r8 = v6831;

    // 0x1817422d1: add r8, r9
    r8 = v6843;

    // 0x1817422e6: mov r8, qword ptr [rsp + 0x48]
    r8 = v6002;

    // 0x1817422f3: add rdi, r8
    rdi = v6884;

    // 0x1817422fe: mov r8, qword ptr [rsp + 0xd8]
    r8 = v2896;

    // 0x181742306: mov r9, qword ptr [rsp + 0xd0]
    r9 = v3576;

    // 0x18174231e: imul rdi, qword ptr [rsp + 0x78]
    rdi = v6927;

    // 0x18174233a: add r8, rdi
    r8 = v6939;

    // 0x18174234e: add rdi, r8
    rdi = v6961;

    // 0x181742374: add r9, r8
    r9 = v7011;

    // 0x181742392: sub rax, rsi
    rax = v6306;

    // 0x1817423a6: sub rax, r8
    rax = v7048;

    // 0x1817423ba: sub rax, r9
    rax = v7070;

    // 0x1817423ce: add rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1817423d6: add rdi, r11
    rdi = v7122;

    // 0x1817423d9: add rdi, rsi
    rdi = v7130;

    // 0x1817423dc: add rdi, r8
    rdi = v7138;

    // 0x1817423df: add rdi, r9
    rdi = v7146;

    // 0x1817423e2: add rdi, r10
    rdi = v7154;

    // 0x1817423fe: pop rbp
    rbp = v2057;

    // 0x180ab3823: mov rbp, rsp
    rbp = v7201;

    // 0x180ab382d: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180ab3835: mov r9, qword ptr [r12 + 0x198]
    r9 = v7023;

    // 0x180ab3851: mov rsi, rbx
    rsi = v7236;

    // 0x180ab3857: mov rdx, rsi
    rdx = v7240;

    // 0x180ab3897: mov r11, rcx
    r11 = v7315;

    // 0x180ab38b9: mov rcx, r9
    rcx = v7225;

    // 0x180ab38c9: or rdi, r11
    rdi = v7317;

    // 0x180ab38cc: mov r15, r11
    r15 = v7317;

    // 0x180ab38ee: mov r11, r8
    r11 = v7410;

    // 0x180ab3922: imul r9, rdx
    r9 = v7459;

    // 0x180ab393f: mov rsi, qword ptr [r12]
    rsi = v5754;

    // 0x180ab394e: add r8, rax
    r8 = v7505;

    // 0x180ab3951: mov rax, qword ptr [r12 + 8]
    rax = v5975;

    // 0x180ab395a: mov rax, qword ptr [r12 + 0x38]
    rax = v6141;

    // 0x180ab3963: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180ab396f: mov rax, qword ptr [r12 + 0x78]
    rax = v6217;

    // 0x180ab3978: mov rax, qword ptr [r12 + 0x80]
    rax = v6481;

    // 0x180ab3987: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180ab3993: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180ab399f: mov rax, qword ptr [r12 + 0xc8]
    rax = v6651;

    // 0x180ab39ae: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180ab39bd: mov rax, qword ptr [r12 + 0x120]
    rax = v6726;

    // 0x180ab39cc: mov rsi, qword ptr [r12 + 0x170]
    rsi = v6863;

    // 0x180ab39f4: mov r8, rcx
    r8 = v7348;

    // 0x180ab39fe: add rsi, rax
    rsi = t160;

    // 0x180ab3a01: sub rbx, rsi
    rbx = t161;

    // 0x180ab3a0e: add rdi, rbx
    rdi = t162;

    // 0x180ab3a45: imul rax, rdi
    rax = v7727;

    // 0x180ab3a49: add rax, rsi
    rax = t163;

    // 0x180ab3a5a: mov r9, r13
    r9 = v7685;

    // 0x180ab3a5d: xor r9, rsi
    r9 = v7815;

    // 0x180ab3a64: mov rcx, r9
    rcx = v7826;

    // 0x180ab3a6b: mov r8, r9
    r8 = v7826;

    // 0x180ab3a72: shr r8, cl
    r8 = v7841;

    // 0x180ab3a7f: mov r11, r13
    r11 = v7685;

    // 0x180ab3a82: xor r11, r10
    r11 = v7855;

    // 0x180ab3a89: mov rcx, r11
    rcx = v7866;

    // 0x180ab3a90: mov rdi, r11
    rdi = v7866;

    // 0x180ab3ac2: mov r9, r13
    r9 = v7685;

    // 0x180ab3ac5: xor r9, r8
    r9 = v7934;

    // 0x180ab3acc: mov rcx, r9
    rcx = v7945;

    // 0x180ab3ad3: mov r10, r9
    r10 = v7945;

    // 0x180ab3afe: mov r10, r13
    r10 = v7685;

    // 0x180ab3b01: xor r10, r9
    r10 = v8001;

    // 0x180ab3b08: mov rcx, r10
    rcx = v8012;

    // 0x180ab3b0f: mov r11, r10
    r11 = v8012;

    // 0x180ab3b42: mov r9, r13
    r9 = v7685;

    // 0x180ab3b45: xor r9, r8
    r9 = v8084;

    // 0x180ab3b4c: mov rcx, r9
    rcx = v8095;

    // 0x180ab3b53: mov r10, r9
    r10 = v8095;

    // 0x180ab3b7a: mov r10, rdi
    r10 = v8159;

    // 0x180ab3b87: mov r9, r15
    r9 = v7681;

    // 0x180ab3b8a: xor r9, r8
    r9 = v8163;

    // 0x180ab3b91: mov rcx, r9
    rcx = v8174;

    // 0x180ab3b98: mov rdi, r9
    rdi = v8174;

    // 0x180ab3ba5: mov r11, r10
    r11 = v8203;

    // 0x180ab3bc0: mov r9, r15
    r9 = v7681;

    // 0x180ab3bc3: xor r9, r8
    r9 = v8234;

    // 0x180ab3bca: mov rcx, r9
    rcx = v8245;

    // 0x180ab3bd1: mov r10, r9
    r10 = v8245;

    // 0x180ab3c03: mov r9, r15
    r9 = v7681;

    // 0x180ab3c06: xor r9, r8
    r9 = v8312;

    // 0x180ab3c0d: mov rcx, r9
    rcx = v8323;

    // 0x180ab3c14: mov r10, r9
    r10 = v8323;

    // 0x180ab3c4f: mov r10, r15
    r10 = v7681;

    // 0x180ab3c52: xor r10, r9
    r10 = v8403;

    // 0x180ab3c59: mov rcx, r10
    rcx = v8414;

    // 0x180ab3c60: mov r11, r10
    r11 = v8414;

    // 0x180ab3ca6: sub rcx, rsi
    rcx = v8517;

    // 0x180ab3ca9: imul rcx, rax
    rcx = v8519;

    // 0x180ab3cad: add rcx, rsi
    rcx = v8527;

    // 0x180ab3cb0: mov rbx, rcx
    rbx = v8531;

    // 0x180ab3cb9: mov rax, r15
    rax = v7681;

    // 0x180ab3ccd: mov r11, rax
    r11 = v8543;

    // 0x180ab3ce1: mov rdi, r13
    rdi = v7685;

    // 0x180ab3d1f: or rcx, r11
    rcx = v8705;

    // 0x180ab3d28: mov r15, r13
    r15 = v7685;

    // 0x180ab3d81: or rsi, r8
    rsi = v8862;

    // 0x180ab3d8e: mov r9, rsi
    r9 = v8869;

    // 0x180ab3d91: xor r9, r8
    r9 = v8876;

    // 0x180ab3d98: mov rcx, r9
    rcx = v8887;

    // 0x180ab3d9f: mov r15, r9
    r15 = v8887;

    // 0x180ab3db3: mov r11, rsi
    r11 = v8869;

    // 0x180ab3db6: xor r11, r10
    r11 = v8916;

    // 0x180ab3dbd: mov rcx, r11
    rcx = v8927;

    // 0x180ab3dc4: mov rdi, r11
    rdi = v8927;

    // 0x180ab3de6: mov r10, r15
    r10 = v8978;

    // 0x180ab3dec: mov r12, rbx
    r12 = v8539;

    // 0x180ab3df9: mov r15, rsi
    r15 = v8869;

    // 0x180ab3dfc: xor r15, r11
    r15 = v9008;

    // 0x180ab3e03: mov rcx, r15
    rcx = v9019;

    // 0x180ab3e0a: mov r9, r15
    r9 = v9019;

    // 0x180ab3e35: mov r11, rsi
    r11 = v8869;

    // 0x180ab3e38: xor r11, r10
    r11 = v9076;

    // 0x180ab3e3f: mov rcx, r11
    rcx = v9087;

    // 0x180ab3e46: mov r15, r11
    r15 = v9087;

    // 0x180ab3e74: or r9, rcx
    r9 = v9118;

    // 0x180ab3e85: xor rsi, r10
    rsi = v9161;

    // 0x180ab3e8c: mov rcx, rsi
    rcx = v9170;

    // 0x180ab3e93: mov r11, rsi
    r11 = v9170;

    // 0x180ab3ec5: mov rax, rsi
    rax = v9240;

    // 0x180ab3ed6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7668;

    // 0x180ab3eda: mov r9, rdx
    r9 = v9262;

    // 0x180ab3edd: xor r9, rsi
    r9 = v9260;

    // 0x180ab3ee4: mov rcx, r9
    rcx = v9273;

    // 0x180ab3eeb: mov rdi, r9
    rdi = v9273;

    // 0x180ab3eff: mov r11, rdx
    r11 = v9262;

    // 0x180ab3f02: mov rbx, rdx
    rbx = v9262;

    // 0x180ab3f05: xor r11, r10
    r11 = v9302;

    // 0x180ab3f0c: mov rcx, r11
    rcx = v9315;

    // 0x180ab3f13: mov rdx, r11
    rdx = v9315;

    // 0x180ab3f45: mov r9, rbx
    r9 = v9306;

    // 0x180ab3f48: mov r15, rbx
    r15 = v9306;

    // 0x180ab3f4b: xor r9, rdi
    r9 = v9382;

    // 0x180ab3f52: mov rcx, r9
    rcx = v9395;

    // 0x180ab3f59: mov r10, r9
    r10 = v9395;

    // 0x180ab3f7a: imul r8, rax
    r8 = v9050;

    // 0x180ab3f7e: mov r14, qword ptr [rbp - 0x60]
    r14 = v7348;

    // 0x180ab3f85: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7317;

    // 0x180ab3f97: mov r13, r8
    r13 = v9451;

    // 0x180ab3fcd: mov r11, r15
    r11 = v9386;

    // 0x180ab3fd0: mov r8, r15
    r8 = v9386;

    // 0x180ab3fd3: xor r11, r10
    r11 = v9544;

    // 0x180ab3fda: mov rcx, r11
    rcx = v9557;

    // 0x180ab3fe1: mov r15, r11
    r15 = v9557;

    // 0x180ab3ff2: mov r10, rbx
    r10 = v9459;

    // 0x180ab4024: mov r10, r8
    r10 = v9548;

    // 0x180ab4027: xor r10, rsi
    r10 = v9647;

    // 0x180ab402e: mov rcx, r10
    rcx = v9658;

    // 0x180ab4035: mov r11, r10
    r11 = v9658;

    // 0x180ab4050: mov rcx, r11
    rcx = v9698;

    // 0x180ab4059: sub rcx, rdi
    rcx = v9726;

    // 0x180ab4078: sub r9, rax
    r9 = v9515;

    // 0x180ab4092: mov r12, r14
    r12 = v9455;

    // 0x180ab40ca: mov rcx, rdx
    rcx = v9836;

    // 0x180ab40d0: mov r11, qword ptr [rbp - 0x70]
    r11 = v7616;

    // 0x180ab40d4: lea r9, [rdx + r11]
    r9 = t164;

    // 0x180ab40d8: and r9, rax
    r9 = t165;

    // 0x180ab40db: shr r11, 0x27
    r11 = t166;

    // 0x180ab40e6: adc edx, r11d
    rdx = t167;

    // 0x180ab40e9: shl rdx, 0x27
    rdx = t168;

    // 0x180ab40ed: or rdx, r9
    rdx = t169;

    // 0x180ab40fa: mov r11, rdx
    r11 = v9900;

    // 0x180ab40fd: xor r11, r9
    r11 = t170;

    // 0x180ab4100: imul r11, r9
    r11 = t171;

    // 0x180ab4104: mov rcx, r11
    rcx = v9918;

    // 0x180ab4107: shr rcx, 0x3c
    rcx = t172;

    // 0x180ab410b: mov r13, r11
    r13 = v9918;

    // 0x180ab410e: shr r13, 0x20
    r13 = t173;

    // 0x180ab4112: shr r13, cl
    r13 = t174;

    // 0x180ab4115: xor r13, r11
    r13 = t175;

    // 0x180ab4118: imul r13, r9
    r13 = t176;

    // 0x180ab4126: mov r11, rdx
    r11 = v9900;

    // 0x180ab4129: xor r11, r9
    r11 = t177;

    // 0x180ab412c: imul r11, r9
    r11 = t178;

    // 0x180ab4130: mov rcx, r11
    rcx = v9969;

    // 0x180ab4133: shr rcx, 0x3c
    rcx = t179;

    // 0x180ab4137: mov r14, r11
    r14 = v9969;

    // 0x180ab413a: shr r14, 0x20
    r14 = t180;

    // 0x180ab413e: shr r14, cl
    r14 = t181;

    // 0x180ab4141: xor r14, r11
    r14 = t182;

    // 0x180ab4144: imul r14, r9
    r14 = t183;

    // 0x180ab4148: xor r14, r13
    r14 = t184;

    // 0x180ab4155: xor r9, r14
    r9 = t185;

    // 0x180ab4162: mov r14, rdx
    r14 = v9900;

    // 0x180ab4165: xor r14, r11
    r14 = t186;

    // 0x180ab4168: imul r14, r11
    r14 = t187;

    // 0x180ab416c: mov rcx, r14
    rcx = v10036;

    // 0x180ab416f: shr rcx, 0x3c
    rcx = t188;

    // 0x180ab4173: mov r15, r14
    r15 = v10036;

    // 0x180ab4176: shr r15, 0x20
    r15 = t189;

    // 0x180ab417a: shr r15, cl
    r15 = t190;

    // 0x180ab417d: xor r15, r14
    r15 = t191;

    // 0x180ab4180: imul r15, r11
    r15 = t192;

    // 0x180ab4184: xor r15, r13
    r15 = t193;

    // 0x180ab4191: xor rcx, r15
    rcx = t194;

    // 0x180ab4194: or rcx, r9
    rcx = t195;

    // 0x180ab4197: sete r9b
    r9 = t196;

    // 0x180ab41a5: mov r14, rdx
    r14 = v9900;

    // 0x180ab41af: xor r14, r11
    r14 = t197;

    // 0x180ab41b2: imul r14, r11
    r14 = t198;

    // 0x180ab41b6: mov rcx, r14
    rcx = v10123;

    // 0x180ab41b9: shr rcx, 0x3c
    rcx = t199;

    // 0x180ab41bd: mov r15, r14
    r15 = v10123;

    // 0x180ab41c0: shr r15, 0x20
    r15 = t200;

    // 0x180ab41c4: shr r15, cl
    r15 = t201;

    // 0x180ab41d1: mov rax, qword ptr [rbp - 8]
    rax = v7538;

    // 0x180ab41d5: mov r10, qword ptr [rbp - 0x20]
    r10 = v7796;

    // 0x180ab41dd: xor r15, r14
    r15 = t202;

    // 0x180ab41e0: imul r15, r11
    r15 = t203;

    // 0x180ab41e4: and r9b, bl
    r9 = t204;

    // 0x180ab41e7: xor r15, r13
    r15 = t205;

    // 0x180ab41fc: sete al
    rax = t206;

    // 0x180ab4205: mov r10, rax
    r10 = v10210;

    // 0x180ab4212: xor rdx, r9
    rdx = t207;

    // 0x180ab4215: imul rdx, r9
    rdx = t208;

    // 0x180ab4219: mov rcx, rdx
    rcx = v10228;

    // 0x180ab421c: shr rcx, 0x3c
    rcx = t209;

    // 0x180ab4220: mov rax, rdx
    rax = v10228;

    // 0x180ab4223: shr rax, 0x20
    rax = t210;

    // 0x180ab4227: shr rax, cl
    rax = t211;

    // 0x180ab422a: xor rax, rdx
    rax = t212;

    // 0x180ab422d: imul rax, r9
    rax = t213;

    // 0x180ab4231: xor rax, r13
    rax = t214;

    // 0x180ab4238: mov rcx, rax
    rcx = v10268;

    // 0x180ab423b: mov rax, qword ptr [rbp - 0x68]
    rax = v9006;

    // 0x180ab423f: sub rcx, rax
    rcx = t215;

    // 0x180ab4242: mov r9, qword ptr [rbp - 0xb0]
    r9 = v9451;

    // 0x180ab4249: sub rcx, r9
    rcx = t216;

    // 0x180ab424c: sub rcx, rdi
    rcx = v10300;

    // 0x180ab424f: sub rcx, rsi
    rcx = v10308;

    // 0x180ab4252: sub rcx, r8
    rcx = v10316;

    // 0x180ab425f: add rdx, rcx
    rdx = t217;

    // 0x180ab426c: add rax, qword ptr [rbp - 0xb8]
    rax = v10350;

    // 0x180ab4273: add rax, r8
    rax = v10358;

    // 0x180ab4276: mov r9, r10
    r9 = v10217;

    // 0x180ab427d: add rax, rdx
    rax = v10366;

    // 0x180ab4280: mov rdi, rax
    rdi = v10380;

    // 0x180ab428b: mov r8, r12
    r8 = v9789;

    // 0x180ab429a: and edx, dword ptr [rbp - 0x90]
    rdx = t218;

    // 0x180ab42a0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7551;

    // 0x180ab42a4: sub rsi, rdx
    rsi = t219;

    // 0x180ab42b3: mov r12, qword ptr [rbp - 0x48]
    r12 = v9629;

    // 0x180ab42b7: mov rcx, r12
    rcx = v10451;

    // 0x180ab42ba: mov r10, qword ptr [rbp - 0x10]
    r10 = v9819;

    // 0x180ab42be: or rcx, r10
    rcx = v10455;

    // 0x180ab42c5: mov rax, qword ptr [rbp - 0xe0]
    rax = v7285;

    // 0x180ab42cc: or rax, r11
    rax = v10475;

    // 0x180ab42cf: or rax, rcx
    rax = v10477;

    // 0x180ab42d2: or rax, r9
    rax = v10484;

    // 0x180ab42d5: mov rbx, r9
    rbx = v10374;

    // 0x180ab42dc: imul rax, rsi
    rax = v10423;

    // 0x180ab42e0: add rax, rdx
    rax = t220;

    // 0x180ab42f0: mov r11, r8
    r11 = v10396;

    // 0x180ab431c: mov r8, qword ptr [rbp - 0x30]
    r8 = v7603;

    // 0x180ab4320: xor rdx, r8
    rdx = t221;

    // 0x180ab4323: mov r9, qword ptr [rbp - 0x38]
    r9 = v7577;

    // 0x180ab4327: sub r9, rdx
    r9 = t222;

    // 0x180ab432c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8463;

    // 0x180ab433a: mov r15, qword ptr [rbp - 0x88]
    r15 = v5238;

    // 0x180ab434c: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8390;

    // 0x180ab4355: or rdi, qword ptr [rbp - 0x40]
    rdi = v7352;

    // 0x180ab4359: mov r13, qword ptr [rbp - 0x80]
    r13 = v9240;

    // 0x180ab435d: or rdi, r13
    rdi = v10652;

    // 0x180ab4360: mov rax, r9
    rax = v10586;

    // 0x180ab4363: imul rdi, r9
    rdi = v10586;

    // 0x180ab4367: xor r8, qword ptr [rbp - 0x70]
    r8 = t223;

    // 0x180ab436b: lea rsi, [rdx + rdi]
    rsi = t224;

    // 0x180ab436f: sub r8, rsi
    r8 = t225;

    // 0x180ab4372: mov r14, qword ptr [rbp - 0x50]
    r14 = v9461;

    // 0x180ab437a: mov r9, rdi
    r9 = v10663;

    // 0x180ab4380: sub rax, r8
    rax = v10692;

    // 0x180ab439d: mov rdi, rcx
    rdi = v10719;

    // 0x180ab43a0: sub rdi, rdx
    rdi = t226;

    // 0x180ab43a3: sub rdi, r8
    rdi = v10729;

    // 0x180ab43a6: sub rdi, r9
    rdi = t227;

    // 0x180ab43a9: add r8, rsi
    r8 = v10674;

    // 0x180ab43ac: mov rdx, rax
    rdx = v10700;

    // 0x180ab43b3: sub rdi, rdx
    rdi = v10745;

    // 0x180ab43b6: sub rax, rdx
    rax = v10700;

    // 0x180ab43b9: add r8, rdx
    r8 = v10753;

    // 0x180ab43c0: sub rax, rdi
    rax = v10775;

    // 0x180ab43c3: add r8, rdi
    r8 = v10783;

    // 0x180ab43ca: add r8, rax
    r8 = v10803;

    // 0x180ab43eb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8203;

    // 0x180ab43f2: mov r12, qword ptr [rbp - 0x58]
    r12 = v7668;

    // 0x180ab441e: add rax, r12
    rax = v10874;

    // 0x180ab4425: add r12, rcx
    r12 = v10719;

    // 0x180ab4432: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7590;

    // 0x180ab4439: mov rsi, rdx
    rsi = v10924;

    // 0x180ab443c: imul rsi, rax
    rsi = t228;

    // 0x180ab4440: add rcx, rsi
    rcx = t229;

    // 0x180ab4443: mov r9, qword ptr [rbp - 0x108]
    r9 = v7410;

    // 0x180ab444a: add r9, rsi
    r9 = t230;

    // 0x180ab444d: mov r11, qword ptr [rbp - 0x78]
    r11 = v8499;

    // 0x180ab4451: imul r9, r11
    r9 = v10942;

    // 0x180ab4458: imul rax, rdx
    rax = t231;

    // 0x180ab445c: mov r10, rdx
    r10 = v10924;

    // 0x180ab445f: sub rax, r9
    rax = t232;

    // 0x180ab4462: mov r8, r13
    r8 = v10652;

    // 0x180ab4465: mov rdx, r13
    rdx = v10652;

    // 0x180ab4468: imul rdx, rax
    rdx = v10969;

    // 0x180ab446c: lea rdi, [r9 + rdx]
    rdi = t233;

    // 0x180ab4470: sub rsi, rdi
    rsi = t234;

    // 0x180ab4473: add rbx, rsi
    rbx = t235;

    // 0x180ab447a: sub rax, rdx
    rax = t236;

    // 0x180ab447d: sub rax, rbx
    rax = v11007;

    // 0x180ab448a: imul rsi, r10
    rsi = t237;

    // 0x180ab448e: add rsi, r9
    rsi = t238;

    // 0x180ab4491: sub rcx, r9
    rcx = t239;

    // 0x180ab449e: imul r13, r10
    r13 = t240;

    // 0x180ab44a2: sub r13, rdi
    r13 = t241;

    // 0x180ab44a5: sub rcx, rbx
    rcx = v11037;

    // 0x180ab44a8: sub rcx, rdx
    rcx = t242;

    // 0x180ab44ab: add rdx, rsi
    rdx = t243;

    // 0x180ab44ae: sub r13, rbx
    r13 = v11051;

    // 0x180ab44b1: add rdx, rbx
    rdx = v11075;

    // 0x180ab44b9: sub rcx, rax
    rcx = v11067;

    // 0x180ab44bc: sub r13, rax
    r13 = v11083;

    // 0x180ab44bf: add rdx, rax
    rdx = v11091;

    // 0x180ab44c7: sub r13, rcx
    r13 = v11111;

    // 0x180ab44ca: add rdx, rcx
    rdx = v11119;

    // 0x180ab44d2: add rdx, r13
    rdx = v11139;

    // 0x180ab44d5: mov r10, r15
    r10 = v10610;

    // 0x180ab44df: mov r9, qword ptr [rbp - 0x118]
    r9 = v7629;

    // 0x180ab44e6: mov r14, qword ptr [rbp - 0xf0]
    r14 = v7685;

    // 0x180ab44ed: sub r9, r14
    r9 = v11172;

    // 0x180ab44f0: mov rbx, r8
    rbx = v10977;

    // 0x180ab44f6: mov rax, qword ptr [rbp - 0x60]
    rax = v7348;

    // 0x180ab4510: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7655;

    // 0x180ab4517: imul r15, rsi
    r15 = t244;

    // 0x180ab451b: mov r8, rbx
    r8 = v11186;

    // 0x180ab451e: imul rbx, rsi
    rbx = v11216;

    // 0x180ab452c: mov r13, rbx
    r13 = v11224;

    // 0x180ab452f: imul r13, rdi
    r13 = t245;

    // 0x180ab4537: imul rdx, rsi
    rdx = t246;

    // 0x180ab453b: imul rdi, rsi
    rdi = t247;

    // 0x180ab4549: imul rax, rsi
    rax = t248;

    // 0x180ab454d: shr rsi, cl
    rsi = t249;

    // 0x180ab4550: imul r8, r9
    r8 = v11176;

    // 0x180ab4554: add rdx, rsi
    rdx = t250;

    // 0x180ab4557: sub rsi, r14
    rsi = v11252;

    // 0x180ab455a: lea rcx, [r8 + r14]
    rcx = v11259;

    // 0x180ab455e: sub rsi, r8
    rsi = t251;

    // 0x180ab4561: sub r9, r8
    r9 = t252;

    // 0x180ab4564: mov r11, qword ptr [rbp - 0x50]
    r11 = v9461;

    // 0x180ab456c: add rcx, rsi
    rcx = v11279;

    // 0x180ab456f: mov r8, r9
    r8 = v11289;

    // 0x180ab4572: sub r8, rsi
    r8 = v11311;

    // 0x180ab4575: mov r9, qword ptr [rbp - 8]
    r9 = v10374;

    // 0x180ab4579: mov rsi, r9
    rsi = v11321;

    // 0x180ab457c: mov r14, qword ptr [rbp - 0x18]
    r14 = v10457;

    // 0x180ab4580: or rsi, r14
    rsi = v11325;

    // 0x180ab4587: add r8, rcx
    r8 = v11303;

    // 0x180ab4591: mov rsi, qword ptr [rbp - 0x120]
    rsi = v7752;

    // 0x180ab4598: or rsi, qword ptr [rbp - 0x28]
    rsi = v11357;

    // 0x180ab459c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7642;

    // 0x180ab45a3: mov r8, qword ptr [rbp - 0x70]
    r8 = v7616;

    // 0x180ab45a7: sub rcx, r8
    rcx = t253;

    // 0x180ab45aa: or rsi, r9
    rsi = v11359;

    // 0x180ab45ad: imul rsi, rcx
    rsi = v11370;

    // 0x180ab45b1: add rsi, r8
    rsi = t254;

    // 0x180ab45bb: add r13, r15
    r13 = t255;

    // 0x180ab45c8: imul rbx, rsi
    rbx = t256;

    // 0x180ab45cc: add rdx, rbx
    rdx = t257;

    // 0x180ab45d3: mov rsi, r11
    rsi = v11297;

    // 0x180ab45d6: add r13, rdx
    r13 = v11408;

    // 0x180ab45d9: sub rbx, rdx
    rbx = v11418;

    // 0x180ab45dc: add rdi, rbx
    rdi = t258;

    // 0x180ab45e3: add rax, rbx
    rax = t259;

    // 0x180ab45e6: add r13, rdi
    r13 = v11436;

    // 0x180ab45e9: sub rax, rdi
    rax = v11464;

    // 0x180ab45f0: add rax, r13
    rax = v11472;

    // 0x180ab4613: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7668;

    // 0x180ab462c: mov rcx, rax
    rcx = v11534;

    // 0x180ab462f: mov r9, qword ptr [rbp - 0xf8]
    r9 = v8543;

    // 0x180ab4636: mov rax, qword ptr [rbp - 0x38]
    rax = v10895;

    // 0x180ab463a: add r9, rax
    r9 = v11542;

    // 0x180ab4642: mov r14, qword ptr [rbp - 0x40]
    r14 = v10880;

    // 0x180ab4646: add r12, r14
    r12 = v10914;

    // 0x180ab4649: sub r14, r9
    r14 = v11556;

    // 0x180ab464c: add r14, rcx
    r14 = v11538;

    // 0x180ab464f: mov r15, qword ptr [rbp - 0x48]
    r15 = v9629;

    // 0x180ab4653: mov rdx, r15
    rdx = v11582;

    // 0x180ab4656: or rdx, rsi
    rdx = v11434;

    // 0x180ab4659: mov r13, qword ptr [rbp - 0x80]
    r13 = v9240;

    // 0x180ab465d: or rdx, r13
    rdx = v11593;

    // 0x180ab466e: mov r10, qword ptr [rbp - 0xc0]
    r10 = v9900;

    // 0x180ab4675: mov rdi, r10
    rdi = v11608;

    // 0x180ab4678: xor rdi, rsi
    rdi = t260;

    // 0x180ab467b: imul rdi, rsi
    rdi = t261;

    // 0x180ab467f: mov rcx, rdi
    rcx = v11619;

    // 0x180ab4682: shr rcx, 0x3c
    rcx = t262;

    // 0x180ab4686: mov r8, rdi
    r8 = v11619;

    // 0x180ab4689: shr r8, 0x20
    r8 = t263;

    // 0x180ab468d: shr r8, cl
    r8 = t264;

    // 0x180ab4690: xor r8, rdi
    r8 = t265;

    // 0x180ab4693: imul r8, rsi
    r8 = t266;

    // 0x180ab46a1: mov rdi, r10
    rdi = v11608;

    // 0x180ab46a4: xor rdi, rsi
    rdi = t267;

    // 0x180ab46a7: imul rdi, rsi
    rdi = t268;

    // 0x180ab46ab: mov rcx, rdi
    rcx = v11670;

    // 0x180ab46ae: mov r10, rdi
    r10 = v11670;

    // 0x180ab46b1: shr rcx, 0x3c
    rcx = t269;

    // 0x180ab46b5: shr rdi, 0x20
    rdi = t270;

    // 0x180ab46b9: shr rdi, cl
    rdi = t271;

    // 0x180ab46bc: xor rdi, r10
    rdi = t272;

    // 0x180ab46bf: imul rdi, rsi
    rdi = t273;

    // 0x180ab46c3: xor rdi, r8
    rdi = t274;

    // 0x180ab46d0: xor rcx, rdi
    rcx = t275;

    // 0x180ab46dd: add rsi, rcx
    rsi = t276;

    // 0x180ab46e0: mov rcx, rsi
    rcx = v11728;

    // 0x180ab46ed: and rcx, r10
    rcx = t277;

    // 0x180ab46f0: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7223;

    // 0x180ab46f7: lea rdi, [rsi + r8]
    rdi = t278;

    // 0x180ab46fb: and rdi, r10
    rdi = t279;

    // 0x180ab46fe: sub r12, r9
    r12 = v11558;

    // 0x180ab4701: sub r12, rdx
    r12 = v11758;

    // 0x180ab4704: mov r10, qword ptr [rbp - 0x10]
    r10 = v9819;

    // 0x180ab470c: sub rax, r9
    rax = v11542;

    // 0x180ab4713: shr rsi, 0x27
    rsi = t280;

    // 0x180ab471a: adc esi, r8d
    rsi = t281;

    // 0x180ab471d: shl rsi, 0x27
    rsi = t282;

    // 0x180ab4721: or rsi, rdi
    rsi = t283;

    // 0x180ab472e: imul rcx, rsi
    rcx = t284;

    // 0x180ab4732: add rcx, rax
    rcx = v11835;

    // 0x180ab4735: add rbx, r11
    rbx = v11521;

    // 0x180ab4738: add rbx, r9
    rbx = v11552;

    // 0x180ab473b: sub rcx, rdx
    rcx = v11839;

    // 0x180ab473e: add rbx, rdx
    rbx = v11602;

    // 0x180ab4741: sub rcx, r12
    rcx = v11863;

    // 0x180ab4744: add rbx, r12
    rbx = v11776;

    // 0x180ab4747: mov r11, qword ptr [rbp - 8]
    r11 = v10374;

    // 0x180ab474f: add rbx, rcx
    rbx = v11897;

    // 0x180ab4752: mov r12, qword ptr [rbp - 0x88]
    r12 = v5238;

    // 0x180ab4780: mov r14, r13
    r14 = v11593;

    // 0x180ab4783: imul rax, r13
    rax = v11924;

    // 0x180ab4787: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7513;

    // 0x180ab4792: mov r9, qword ptr [rbp - 0x130]
    r9 = v7564;

    // 0x180ab4799: mov rsi, r9
    rsi = v11951;

    // 0x180ab47b3: mov r13, r15
    r13 = v11582;

    // 0x180ab47b6: sub rsi, rcx
    rsi = v11963;

    // 0x180ab47c6: add rax, rcx
    rax = v11943;

    // 0x180ab47c9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10268;

    // 0x180ab47cd: sub rsi, rax
    rsi = t285;

    // 0x180ab47d4: mov rbx, r10
    rbx = v11774;

    // 0x180ab47d7: sub rsi, rdi
    rsi = v12015;

    // 0x180ab47e4: add rax, rsi
    rax = t286;

    // 0x180ab47e7: add rcx, rdx
    rcx = v11949;

    // 0x180ab47ea: add rcx, rdi
    rcx = v12047;

    // 0x180ab47fe: mov r15, r11
    r15 = v11895;

    // 0x180ab4801: add rdx, rax
    rdx = v12065;

    // 0x180ab480c: mov rcx, r9
    rcx = v11951;

    // 0x180ab480f: mov rax, qword ptr [rbp - 0x68]
    rax = v10556;

    // 0x180ab481c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9698;

    // 0x180ab4847: add rcx, rdx
    rcx = v12148;

    // 0x180ab4852: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8203;

    // 0x180ab4871: add rcx, r10
    rcx = v12187;

    // 0x180ab4874: imul rcx, qword ptr [rbp - 0x78]
    rcx = v12189;

    // 0x180ab4889: imul rdx, r14
    rdx = v12211;

    // 0x180ab48a6: sub r10, rsi
    r10 = v12229;

    // 0x180ab48ba: sub r10, r8
    r10 = v12249;

    // 0x180ab48ce: sub r10, r9
    r10 = v12271;

    // 0x180ab48e2: add rcx, rdi
    rcx = v12197;

    // 0x180ab48e8: add rcx, rsi
    rcx = v12323;

    // 0x180ab48eb: add rcx, r8
    rcx = v12331;

    // 0x180ab48ee: add rcx, r9
    rcx = v12339;

    // 0x180ab48f1: add rcx, r10
    rcx = v12347;

    // 0x180ab490b: pop rbp
    rbp = v7196;

    // 0x1811cb16b: mov rbp, rsp
    rbp = v12394;

    // 0x1811cb16e: sub rsp, 0x280
    rsp = 0x7fff001febb0;

    // 0x1811cb175: mov rax, qword ptr [r12]
    rax = v10548;

    // 0x1811cb180: mov rax, qword ptr [r12 + 8]
    rax = v5975;

    // 0x1811cb18c: mov rax, qword ptr [r12 + 0x38]
    rax = v10515;

    // 0x1811cb198: mov r14, qword ptr [r12 + 0x198]
    r14 = v12079;

    // 0x1811cb1f3: mov r9, rdx
    r9 = v12532;

    // 0x1811cb1f6: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1811cb216: mov rcx, rdx
    rcx = v12558;

    // 0x1811cb219: mov r11, rdx
    r11 = v12558;

    // 0x1811cb22c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v10815;

    // 0x1811cb238: imul rdx, r9
    rdx = v12574;

    // 0x1811cb23f: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1811cb24e: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1811cb25d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1811cb265: mov rax, qword ptr [r12 + 0xc8]
    rax = v11338;

    // 0x1811cb280: mov rax, qword ptr [r12 + 0x170]
    rax = v11901;

    // 0x1811cb2aa: mov rax, qword ptr [r12 + 0x190]
    rax = v6894;

    // 0x1811cb2b9: mov r13, qword ptr [r12 + 0x80]
    r13 = v11151;

    // 0x1811cb2db: mov rcx, r11
    rcx = v12562;

    // 0x1811cb2ee: imul rdx, r9
    rdx = v12740;

    // 0x1811cb310: mov rcx, r11
    rcx = v12562;

    // 0x1811cb323: imul rbx, r9
    rbx = v12785;

    // 0x1811cb33b: mov rcx, r11
    rcx = v12562;

    // 0x1811cb34e: imul rbx, r9
    rbx = v12837;

    // 0x1811cb369: mov rcx, r11
    rcx = v12562;

    // 0x1811cb37c: imul rbx, r9
    rbx = v12889;

    // 0x1811cb397: mov rcx, r11
    rcx = v12562;

    // 0x1811cb3aa: imul rbx, r9
    rbx = v12941;

    // 0x1811cb3c8: mov rcx, r11
    rcx = v12981;

    // 0x1811cb3db: mov r15, rbx
    r15 = v13001;

    // 0x1811cb421: mov rax, r11
    rax = v12981;

    // 0x1811cb434: imul rcx, r9
    rcx = v13102;

    // 0x1811cb450: mov rbx, r14
    rbx = v12455;

    // 0x1811cb45a: mov rax, r11
    rax = v12981;

    // 0x1811cb46d: imul rcx, r9
    rcx = v13186;

    // 0x1811cb492: mov rdx, rdi
    rdx = v12717;

    // 0x1811cb4ae: add r13, rax
    r13 = t287;

    // 0x1811cb4b5: imul r15, r9
    r15 = v13009;

    // 0x1811cb5cb: mov rax, qword ptr [rbp - 0xe8]
    rax = v12762;

    // 0x1811cb5e0: mov r11, qword ptr [rbp - 0xe0]
    r11 = v13258;

    // 0x1811cb659: mov rax, qword ptr [rbp - 0x28]
    rax = v12797;

    // 0x1811cb66b: mov rax, qword ptr [rbp - 0xc8]
    rax = v12849;

    // 0x1811cb683: mov rax, qword ptr [rbp - 0xd8]
    rax = v12901;

    // 0x1811cb69e: mov rax, qword ptr [rbp - 0x110]
    rax = v12953;

    // 0x1811cb6b0: mov r15, qword ptr [rbp - 0x60]
    r15 = v13021;

    // 0x1811cb6b4: mov rax, qword ptr [rbp - 0x68]
    rax = v13051;

    // 0x1811cb6b8: mov r13, qword ptr [rbp - 0x58]
    r13 = v13308;

    // 0x1811cb721: mov rdx, qword ptr [rbp - 0x50]
    rdx = v12455;

    // 0x1811cb728: mov rax, qword ptr [rbp - 0x18]
    rax = v12981;

    // 0x1811cb73c: imul rcx, qword ptr [rbp - 0x40]
    rcx = v14162;

    // 0x1811cb766: mov rax, r15
    rax = v13965;

    // 0x1811cb773: mov rcx, rax
    rcx = v14231;

    // 0x1811cb778: mov r12, r9
    r12 = v13910;

    // 0x1811cb782: mov r15, rax
    r15 = v14231;

    // 0x1811cb852: mov rax, r12
    rax = v14239;

    // 0x1811cb863: mov r12, qword ptr [rbp - 0xd8]
    r12 = v14231;

    // 0x1811cb910: mov r9, qword ptr [rbp - 0x30]
    r9 = v13133;

    // 0x1811cb949: mov rsi, qword ptr [rbp - 0x98]
    rsi = v13217;

    // 0x1811cb975: mov rcx, qword ptr [rbp - 0x68]
    rcx = v14182;

    // 0x1811cb98a: mov rax, qword ptr [rbp - 0x18]
    rax = v12981;

    // 0x1811cb99e: imul rcx, qword ptr [rbp - 0x40]
    rcx = v15006;

    // 0x1811cb9ae: mov rax, qword ptr [rbp - 0xc8]
    rax = v13933;

    // 0x1811cb9b7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v13916;

    // 0x1811cb9c0: mov r8, rax
    r8 = v15045;

    // 0x1811cb9cc: mov r15, rdi
    r15 = v15049;

    // 0x1811cba4c: mov rbx, r11
    rbx = v15271;

    // 0x1811cbabb: mov rax, qword ptr [rbp - 0x48]
    rax = v13916;

    // 0x1811cbac4: mov r12, qword ptr [rbp - 0xc8]
    r12 = v13933;

    // 0x1811cbb3b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v15271;

    // 0x1811cbba8: mov rcx, qword ptr [rbp - 8]
    rcx = v15026;

    // 0x1811cbbb9: mov r13, qword ptr [rbp - 0x50]
    r13 = v12455;

    // 0x1811cbbc0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12981;

    // 0x1811cbbd4: imul rcx, qword ptr [rbp - 0x40]
    rcx = v15856;

    // 0x1811cbbd9: mov r12, qword ptr [rbp - 0x20]
    r12 = v12633;

    // 0x1811cbbe8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13950;

    // 0x1811cbc14: mov r14, rdi
    r14 = v15888;

    // 0x1811cbcc7: mov rax, r12
    rax = v15868;

    // 0x1811cbcde: mov r9, r13
    r9 = v15835;

    // 0x1811cbd30: mov r8, rax
    r8 = v16330;

    // 0x1811cbd43: mov rdx, qword ptr [rbp - 0x170]
    rdx = v12502;

    // 0x1811cbd4a: imul rcx, rdx
    rcx = v16284;

    // 0x1811cbd52: imul rsi, rdx
    rsi = v16311;

    // 0x1811cbd5a: mov rsi, r8
    rsi = v16375;

    // 0x1811cbd73: mov r14, rsi
    r14 = v16383;

    // 0x1811cbd81: mov r10, rcx
    r10 = v16381;

    // 0x1811cbdaf: or rax, r8
    rax = v16511;

    // 0x1811cbdb5: mov r8, rsi
    r8 = v16383;

    // 0x1811cbe18: or rax, r12
    rax = v16681;

    // 0x1811cbe25: mov r11, rax
    r11 = v16697;

    // 0x1811cbe28: xor r11, r8
    r11 = v16704;

    // 0x1811cbe2f: mov rcx, r11
    rcx = v16715;

    // 0x1811cbe36: mov rsi, r11
    rsi = v16715;

    // 0x1811cbe4d: mov r14, rax
    r14 = v16697;

    // 0x1811cbe50: xor r14, r11
    r14 = v16751;

    // 0x1811cbe57: mov rcx, r14
    rcx = v16762;

    // 0x1811cbe5e: mov r15, r14
    r15 = v16762;

    // 0x1811cbe76: mov r10, rsi
    r10 = v16791;

    // 0x1811cbe9c: mov r11, rax
    r11 = v16697;

    // 0x1811cbea6: xor r11, r8
    r11 = v16841;

    // 0x1811cbead: mov rcx, r11
    rcx = v16863;

    // 0x1811cbeb4: mov r14, r11
    r14 = v16863;

    // 0x1811cbee3: mov r15, r8
    r15 = v16938;

    // 0x1811cbef7: xor rax, r8
    rax = v16953;

    // 0x1811cbefe: mov rcx, rax
    rcx = v16962;

    // 0x1811cbf05: mov r14, rax
    r14 = v16962;

    // 0x1811cbf0c: shr r14, cl
    r14 = v16977;

    // 0x1811cbf38: mov r15, qword ptr [rbp - 0x30]
    r15 = v16244;

    // 0x1811cbf51: imul rbx, rcx
    rbx = v16361;

    // 0x1811cbf55: mov rsi, rcx
    rsi = v17066;

    // 0x1811cbf5b: mov r14, rax
    r14 = v17079;

    // 0x1811cbf6b: mov r13, qword ptr [rbp - 8]
    r13 = v16330;

    // 0x1811cbf6f: mov rdi, r13
    rdi = v17098;

    // 0x1811cbf8c: mov r10, qword ptr [rbp - 0x20]
    r10 = v12633;

    // 0x1811cbf9d: imul r8, rsi
    r8 = v17112;

    // 0x1811cbfa1: mov rbx, rsi
    rbx = v17077;

    // 0x1811cbfb1: imul r14, rdx
    r14 = v17087;

    // 0x1811cbfbc: imul rax, rdx
    rax = v17167;

    // 0x1811cbfd1: mov r12, r9
    r12 = v16254;

    // 0x1811cc006: mov rdx, r13
    rdx = v17098;

    // 0x1811cc009: mov rdi, r13
    rdi = v17098;

    // 0x1811cc02c: imul r8, rbx
    r8 = v17297;

    // 0x1811cc040: mov rcx, r13
    rcx = v17098;

    // 0x1811cc05d: mov rcx, rax
    rcx = v17364;

    // 0x1811cc070: imul rdi, rbx
    rdi = v17356;

    // 0x1811cc07b: mov r13, rsi
    r13 = v17418;

    // 0x1811cc08b: mov rdi, rdx
    rdi = v17283;

    // 0x1811cc0ae: imul r8, rbx
    r8 = v17449;

    // 0x1811cc0b5: mov rsi, rax
    rsi = v17479;

    // 0x1811cc0b8: mov rax, r10
    rax = v17122;

    // 0x1811cc0ec: mov rax, qword ptr [rbp - 0x70]
    rax = v12661;

    // 0x1811cc0f0: mov r11, rax
    r11 = v17530;

    // 0x1811cc0f3: xor r11, r8
    r11 = v17528;

    // 0x1811cc0fa: mov rcx, r11
    rcx = v17541;

    // 0x1811cc101: mov rdi, r11
    rdi = v17541;

    // 0x1811cc115: mov r15, rax
    r15 = v17530;

    // 0x1811cc118: mov r10, rax
    r10 = v17530;

    // 0x1811cc11b: xor r15, r14
    r15 = v17570;

    // 0x1811cc122: mov rcx, r15
    rcx = v17583;

    // 0x1811cc129: mov rax, r15
    rax = v17583;

    // 0x1811cc130: shr rax, cl
    rax = v17598;

    // 0x1811cc151: mov rbx, rcx
    rbx = v17643;

    // 0x1811cc165: mov r15, r10
    r15 = v17574;

    // 0x1811cc168: mov r8, r10
    r8 = v17574;

    // 0x1811cc16b: xor r8, rdi
    r8 = v17663;

    // 0x1811cc172: mov rcx, r8
    rcx = v17676;

    // 0x1811cc179: mov r11, r8
    r11 = v17676;

    // 0x1811cc19a: mov r11, rcx
    r11 = v17725;

    // 0x1811cc1a4: mov rcx, qword ptr [rbp - 0x170]
    rcx = v12502;

    // 0x1811cc1ab: imul r9, rcx
    r9 = v17327;

    // 0x1811cc1db: imul r13, rcx
    r13 = v17426;

    // 0x1811cc1f5: imul rsi, rcx
    rsi = v17487;

    // 0x1811cc200: mov rdi, rcx
    rdi = v17745;

    // 0x1811cc210: mov r10, r12
    r10 = v17207;

    // 0x1811cc216: mov rcx, r11
    rcx = v17732;

    // 0x1811cc219: or rcx, rbx
    rcx = v17650;

    // 0x1811cc22a: mov r14, r15
    r14 = v17665;

    // 0x1811cc22d: mov rbx, r15
    rbx = v17665;

    // 0x1811cc230: xor r14, r11
    r14 = v17885;

    // 0x1811cc237: mov rcx, r14
    rcx = v17898;

    // 0x1811cc23e: mov r15, r14
    r15 = v17898;

    // 0x1811cc270: mov r9, qword ptr [rbp - 8]
    r9 = v16330;

    // 0x1811cc274: mov r8, r9
    r8 = v17981;

    // 0x1811cc287: imul rdx, r13
    rdx = v17520;

    // 0x1811cc2ab: mov r12, qword ptr [rbp - 0x40]
    r12 = v12534;

    // 0x1811cc2af: imul rcx, r12
    rcx = v18007;

    // 0x1811cc2c6: imul r8, qword ptr [rbp - 0x18]
    r8 = v18034;

    // 0x1811cc2d5: imul r9, rdi
    r9 = v18078;

    // 0x1811cc2f0: mov rdx, rbx
    rdx = v17889;

    // 0x1811cc303: imul r8, r12
    r8 = v18146;

    // 0x1811cc337: imul r9, rdi
    r9 = v17854;

    // 0x1811cc33b: add rcx, r9
    rcx = v18211;

    // 0x1811cc34f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13950;

    // 0x1811cc353: mov r9, rdx
    r9 = v18236;

    // 0x1811cc356: xor r9, r8
    r9 = v18234;

    // 0x1811cc35d: mov rcx, r9
    rcx = v18247;

    // 0x1811cc364: mov rsi, r9
    rsi = v18247;

    // 0x1811cc378: mov r14, rdx
    r14 = v18236;

    // 0x1811cc37b: mov rbx, rdx
    rbx = v18236;

    // 0x1811cc37e: xor r14, r11
    r14 = v18276;

    // 0x1811cc385: mov rcx, r14
    rcx = v18289;

    // 0x1811cc38c: mov rdx, r14
    rdx = v18289;

    // 0x1811cc3ae: mov r11, rbx
    r11 = v18280;

    // 0x1811cc3b1: xor r11, r9
    r11 = v18340;

    // 0x1811cc3b8: mov rcx, r11
    rcx = v18351;

    // 0x1811cc3bf: mov r8, r11
    r8 = v18351;

    // 0x1811cc3dd: mov r11, rbx
    r11 = v18280;

    // 0x1811cc3e0: xor r11, r9
    r11 = v18398;

    // 0x1811cc3e7: mov rcx, r11
    rcx = v18409;

    // 0x1811cc3ee: mov r14, r11
    r14 = v18409;

    // 0x1811cc447: mov r14, rbx
    r14 = v18280;

    // 0x1811cc44a: xor r14, r8
    r14 = v18518;

    // 0x1811cc451: mov rcx, r14
    rcx = v18529;

    // 0x1811cc458: mov r15, r14
    r15 = v18529;

    // 0x1811cc489: mov r15, qword ptr [rbp - 0x70]
    r15 = v12661;

    // 0x1811cc48d: mov r8, r15
    r8 = v18597;

    // 0x1811cc490: xor r8, rdx
    r8 = v18595;

    // 0x1811cc497: mov rcx, r8
    rcx = v18608;

    // 0x1811cc49e: mov r14, r8
    r14 = v18608;

    // 0x1811cc4bc: mov rcx, r14
    rcx = v18666;

    // 0x1811cc4cd: mov rdx, r10
    rdx = v17865;

    // 0x1811cc4e1: sub rsi, r9
    rsi = v18712;

    // 0x1811cc4e4: imul rsi, rax
    rsi = v18714;

    // 0x1811cc4e8: add rsi, r9
    rsi = v18722;

    // 0x1811cc4fb: mov rbx, rax
    rbx = v18744;

    // 0x1811cc508: mov r10, r15
    r10 = v18597;

    // 0x1811cc50b: mov r9, r15
    r9 = v18597;

    // 0x1811cc50e: xor r9, r11
    r9 = v18754;

    // 0x1811cc515: mov rcx, r9
    rcx = v18767;

    // 0x1811cc51c: mov r8, r9
    r8 = v18767;

    // 0x1811cc533: xor r15, r14
    r15 = v18803;

    // 0x1811cc53a: mov rcx, r15
    rcx = v18812;

    // 0x1811cc541: mov r9, r15
    r9 = v18812;

    // 0x1811cc563: mov r14, r10
    r14 = v18756;

    // 0x1811cc566: xor r14, r11
    r14 = v18863;

    // 0x1811cc56d: mov rcx, r14
    rcx = v18874;

    // 0x1811cc574: mov r15, r14
    r15 = v18874;

    // 0x1811cc5ac: imul rbx, r13
    rbx = v18752;

    // 0x1811cc5c1: mov r14, r10
    r14 = v18756;

    // 0x1811cc5c4: xor r14, r11
    r14 = v18970;

    // 0x1811cc5cb: mov rcx, r14
    rcx = v18981;

    // 0x1811cc5d2: mov r15, r14
    r15 = v18981;

    // 0x1811cc5e3: mov rax, r12
    rax = v18042;

    // 0x1811cc600: mov r12, r8
    r12 = v19054;

    // 0x1811cc611: mov r14, r10
    r14 = v18756;

    // 0x1811cc614: xor r14, r11
    r14 = v19060;

    // 0x1811cc61b: mov rcx, r14
    rcx = v19071;

    // 0x1811cc622: mov r15, r14
    r15 = v19071;

    // 0x1811cc64a: mov r10, rbx
    r10 = v18957;

    // 0x1811cc66e: mov rbx, qword ptr [rbp - 0x1c8]
    rbx = v16383;

    // 0x1811cc675: mov r15, rbx
    r15 = v19188;

    // 0x1811cc678: xor r15, r11
    r15 = v19186;

    // 0x1811cc67f: mov rcx, r15
    rcx = v19199;

    // 0x1811cc686: mov r8, r15
    r8 = v19199;

    // 0x1811cc68d: shr r8, cl
    r8 = v19214;

    // 0x1811cc69a: mov r14, rbx
    r14 = v19188;

    // 0x1811cc69d: xor r14, r13
    r14 = v19228;

    // 0x1811cc6a4: mov rcx, r14
    rcx = v19239;

    // 0x1811cc6ab: mov rax, r14
    rax = v19239;

    // 0x1811cc6d1: mov r12, rdi
    r12 = v17854;

    // 0x1811cc6d7: lea r15, [r10 + r9]
    r15 = v19155;

    // 0x1811cc6f2: imul r10, rcx
    r10 = v19330;

    // 0x1811cc71d: mov r14, rbx
    r14 = v19188;

    // 0x1811cc720: xor r14, r8
    r14 = v19392;

    // 0x1811cc727: mov rcx, r14
    rcx = v19403;

    // 0x1811cc72e: mov r13, r14
    r13 = v19403;

    // 0x1811cc767: mov r13, rbx
    r13 = v19188;

    // 0x1811cc76a: xor r13, rdx
    r13 = v19476;

    // 0x1811cc771: mov rcx, r13
    rcx = v19487;

    // 0x1811cc778: mov r14, r13
    r14 = v19487;

    // 0x1811cc7a5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v12648;

    // 0x1811cc7b0: mov rdi, qword ptr [rbp - 0x168]
    rdi = v17175;

    // 0x1811cc7c0: movsd xmm1, qword ptr [rbp - 0x60]
    zmm1 = 0x0;

    // 0x1811cc7c5: movlhps xmm0, xmm1
    zmm0 = 0x0;

    // 0x1811cc7dd: xor rbx, r8
    rbx = v19599;

    // 0x1811cc7e4: mov rcx, rbx
    rcx = v19608;

    // 0x1811cc7eb: mov rdi, rbx
    rdi = v19608;

    // 0x1811cc7f5: mov rcx, rsi
    rcx = v19569;

    // 0x1811cc7f8: mov rdx, qword ptr [rbp - 0x100]
    rdx = v17190;

    // 0x1811cc803: mov rdx, qword ptr [rbp - 0x78]
    rdx = v17784;

    // 0x1811cc807: mov rsi, qword ptr [rbp - 0x138]
    rsi = v17747;

    // 0x1811cc823: mov rcx, rdi
    rcx = v19686;

    // 0x1811cc834: sub rcx, r9
    rcx = v19714;

    // 0x1811cc851: mov rbx, qword ptr [rbp - 0x150]
    rbx = v16697;

    // 0x1811cc858: mov rsi, rbx
    rsi = v19750;

    // 0x1811cc85b: xor rsi, rdx
    rsi = v19748;

    // 0x1811cc862: mov rcx, rsi
    rcx = v19761;

    // 0x1811cc869: mov r8, rsi
    r8 = v19761;

    // 0x1811cc88f: mov rdi, rcx
    rdi = v19818;

    // 0x1811cc892: add r10, rax
    r10 = v19808;

    // 0x1811cc8a5: mov r14, qword ptr [rbp - 0x18]
    r14 = v17155;

    // 0x1811cc8ac: imul rax, r14
    rax = v19849;

    // 0x1811cc8ce: mov rax, qword ptr [rbp - 0xa8]
    rax = v12429;

    // 0x1811cc8d5: mov r11, qword ptr [rbp - 0xd0]
    r11 = v17764;

    // 0x1811cc8dc: sub rax, r11
    rax = t288;

    // 0x1811cc8e9: add r9, rax
    r9 = t289;

    // 0x1811cc8f6: mov rdx, rbx
    rdx = v19750;

    // 0x1811cc8f9: xor rdx, rax
    rdx = v19929;

    // 0x1811cc900: mov rcx, rdx
    rcx = v19940;

    // 0x1811cc907: mov r8, rdx
    r8 = v19940;

    // 0x1811cc91e: mov rdx, rbx
    rdx = v19750;

    // 0x1811cc921: xor rdx, rsi
    rdx = v19976;

    // 0x1811cc928: mov rcx, rdx
    rcx = v19987;

    // 0x1811cc92b: mov r10, rdx
    r10 = v19987;

    // 0x1811cc936: shr rdx, cl
    rdx = v20002;

    // 0x1811cc961: mov r10, rdi
    r10 = v19829;

    // 0x1811cc964: or rax, rdi
    rax = v19829;

    // 0x1811cc97f: mov rcx, r11
    rcx = v19909;

    // 0x1811cc982: add rcx, r9
    rcx = v20102;

    // 0x1811cc995: imul rcx, r14
    rcx = v20122;

    // 0x1811cc999: mov rbx, qword ptr [rbp - 0x78]
    rbx = v17784;

    // 0x1811cc99d: add r9, rbx
    r9 = v20134;

    // 0x1811cc9a0: add r9, rcx
    r9 = v20130;

    // 0x1811cc9b4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12455;

    // 0x1811cc9ca: mov r15, rsi
    r15 = v20165;

    // 0x1811cc9d3: mov r9, qword ptr [rbp - 0x118]
    r9 = v12607;

    // 0x1811cc9da: xor rax, r9
    rax = t290;

    // 0x1811cc9dd: shr rax, cl
    rax = t291;

    // 0x1811cc9e0: mov r8, qword ptr [rbp - 0x178]
    r8 = v12442;

    // 0x1811cc9e7: sub r8, rax
    r8 = t292;

    // 0x1811cca00: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v18939;

    // 0x1811cca07: or rsi, qword ptr [rbp - 0x90]
    rsi = v20258;

    // 0x1811cca12: or rcx, rsi
    rcx = v20260;

    // 0x1811cca15: mov rsi, rcx
    rsi = v20278;

    // 0x1811cca18: imul rsi, r8
    rsi = v20221;

    // 0x1811cca1c: mov r11, qword ptr [rbp - 0x130]
    r11 = v17132;

    // 0x1811cca23: sub r11, rax
    r11 = t293;

    // 0x1811cca26: add rax, rsi
    rax = t294;

    // 0x1811cca29: sub r11, rsi
    r11 = t295;

    // 0x1811cca2c: sub r8, rsi
    r8 = t296;

    // 0x1811cca2f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v19338;

    // 0x1811cca33: imul r11, rdi
    r11 = v20309;

    // 0x1811cca37: add rax, r11
    rax = t297;

    // 0x1811cca3a: mov rsi, r8
    rsi = v20317;

    // 0x1811cca3d: sub rsi, r11
    rsi = t298;

    // 0x1811cca40: mov r8, r14
    r8 = v19859;

    // 0x1811cca47: or r8, r10
    r8 = v20349;

    // 0x1811cca51: mov r11, r10
    r11 = v20069;

    // 0x1811cca54: imul rsi, r8
    rsi = v20341;

    // 0x1811cca58: add rsi, rax
    rsi = t299;

    // 0x1811cca96: mov eax, r9d
    rax = t300;

    // 0x1811cca99: xor rax, r8
    rax = t301;

    // 0x1811cca9c: and rax, rsi
    rax = t302;

    // 0x1811cca9f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v12582;

    // 0x1811ccaa6: sub r10, rax
    r10 = t303;

    // 0x1811ccaa9: imul rcx, r10
    rcx = v20462;

    // 0x1811ccaad: mov rsi, rbx
    rsi = v20134;

    // 0x1811ccab0: sub rsi, rax
    rsi = t304;

    // 0x1811ccab3: sub rsi, rcx
    rsi = t305;

    // 0x1811ccab6: imul rsi, rdi
    rsi = v20484;

    // 0x1811ccaba: mov r15, rdi
    r15 = v20325;

    // 0x1811ccabd: add rsi, rcx
    rsi = t306;

    // 0x1811ccac0: add rax, rsi
    rax = t307;

    // 0x1811ccac3: sub r10, rsi
    r10 = t308;

    // 0x1811ccaca: mov r13, r11
    r13 = v20380;

    // 0x1811ccad4: add r10, rax
    r10 = v20506;

    // 0x1811ccaf1: mov rax, qword ptr [rbp - 0x20]
    rax = v12633;

    // 0x1811ccb05: mov r8, rax
    r8 = v20566;

    // 0x1811ccb08: mov r11, rax
    r11 = v20566;

    // 0x1811ccb1a: mov rsi, rcx
    rsi = v20558;

    // 0x1811ccb73: sub r12, r10
    r12 = t309;

    // 0x1811ccb76: add r12, rdi
    r12 = v20768;

    // 0x1811ccb79: imul r12, r14
    r12 = v20776;

    // 0x1811ccb7d: add r12, r10
    r12 = t310;

    // 0x1811ccb87: mov rax, qword ptr [rbp - 0x98]
    rax = v18637;

    // 0x1811ccb8e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13289;

    // 0x1811ccb96: mov rsi, qword ptr [rbp - 0x70]
    rsi = v12661;

    // 0x1811ccb9a: sub rsi, rax
    rsi = v20815;

    // 0x1811ccba7: add rsi, rdi
    rsi = v20825;

    // 0x1811ccbaa: imul rsi, qword ptr [rbp - 0x30]
    rsi = v20827;

    // 0x1811ccbaf: add rsi, rax
    rsi = v20835;

    // 0x1811ccbb2: sub rcx, rsi
    rcx = t311;

    // 0x1811ccbb5: mov rax, rcx
    rax = v20847;

    // 0x1811ccbb8: imul rax, qword ptr [rbp - 8]
    rax = v20855;

    // 0x1811ccbbd: add rsi, rax
    rsi = t312;

    // 0x1811ccbc0: mov rdi, qword ptr [rbp - 0x140]
    rdi = v17364;

    // 0x1811ccbc7: sub rdi, rsi
    rdi = t313;

    // 0x1811ccbd4: add r12, rdi
    r12 = t314;

    // 0x1811ccbd7: sub rcx, rax
    rcx = t315;

    // 0x1811ccbf6: mov rax, qword ptr [rbp - 0x118]
    rax = v12607;

    // 0x1811ccbfd: and ebx, eax
    rbx = t316;

    // 0x1811ccbff: add ebx, ebx
    rbx = t317;

    // 0x1811ccc01: lea edx, [rdi + rax]
    rdx = t318;

    // 0x1811ccc04: mov r8, rax
    r8 = v20918;

    // 0x1811ccc07: mov eax, edx
    rax = t318;

    // 0x1811ccc09: sub edx, ebx
    rdx = t319;

    // 0x1811ccc0b: mov r9, r8
    r9 = v20940;

    // 0x1811ccc0e: mov r10, r8
    r10 = v20940;

    // 0x1811ccc11: shr r9, 0x18
    r9 = t320;

    // 0x1811ccc15: mov r8, rdi
    r8 = v20908;

    // 0x1811ccc1c: and r9d, r8d
    r9 = t321;

    // 0x1811ccc1f: imul r12, r15
    r12 = v20881;

    // 0x1811ccc23: sub rcx, r12
    rcx = t322;

    // 0x1811ccc37: and eax, ecx
    rax = t323;

    // 0x1811ccc39: and edx, ecx
    rdx = t324;

    // 0x1811ccc41: mov r11, r10
    r11 = v20955;

    // 0x1811ccc44: mov rcx, r10
    rcx = v20955;

    // 0x1811ccc47: shr r11, 0x19
    r11 = t325;

    // 0x1811ccc4b: mov r10, rdi
    r10 = v20908;

    // 0x1811ccc58: add r10d, r11d
    r10 = t326;

    // 0x1811ccc60: seta r14b
    r14 = t327;

    // 0x1811ccc68: seta bl
    rbx = t328;

    // 0x1811ccc6b: add r10d, r14d
    r10 = t329;

    // 0x1811ccc6e: mov r13d, r10d
    r13 = t329;

    // 0x1811ccc71: and r13d, r15d
    r13 = t330;

    // 0x1811ccc74: sub r10d, r9d
    r10 = t331;

    // 0x1811ccc77: sub r10d, ebx
    r10 = t332;

    // 0x1811ccc7a: and r15d, r10d
    r15 = t333;

    // 0x1811ccc7d: shl r10, 0x19
    r10 = t334;

    // 0x1811ccc81: or rdx, r10
    rdx = t335;

    // 0x1811ccc84: mov rax, rcx
    rax = v21039;

    // 0x1811ccc87: shr rcx, 0x31
    rcx = t336;

    // 0x1811ccc8b: mov r10, rdi
    r10 = v20908;

    // 0x1811ccc92: and ecx, edi
    rcx = t337;

    // 0x1811ccc94: mov rdi, rax
    rdi = v21168;

    // 0x1811ccc97: shr rdi, 0x32
    rdi = t338;

    // 0x1811ccca4: seta al
    rax = t339;

    // 0x1811ccca7: add r11d, r14d
    r11 = t340;

    // 0x1811cccb4: sete r8b
    r8 = t341;

    // 0x1811cccb8: and r8d, r14d
    r8 = t342;

    // 0x1811cccbb: or r8d, eax
    r8 = t343;

    // 0x1811cccc3: seta al
    rax = t344;

    // 0x1811cccc6: add r9d, ebx
    r9 = t345;

    // 0x1811cccc9: neg r9d
    r9 = t346;

    // 0x1811cccd6: sete r11b
    r11 = t347;

    // 0x1811cccda: and r11d, ebx
    r11 = t348;

    // 0x1811cccdd: or r11d, eax
    r11 = t349;

    // 0x1811ccce0: add r11d, ecx
    r11 = t350;

    // 0x1811ccce3: add r10d, edi
    r10 = t351;

    // 0x1811ccce6: add r10d, r8d
    r10 = t352;

    // 0x1811ccce9: sub r10d, r11d
    r10 = t353;

    // 0x1811cccf6: and rdx, rax
    rdx = t354;

    // 0x1811cccf9: add r12, rsi
    r12 = t355;

    // 0x1811cccfc: add r12, qword ptr [rbp - 0x38]
    r12 = v21380;

    // 0x1811ccd00: sub rdx, r12
    rdx = t356;

    // 0x1811ccd0d: add rdx, rax
    rdx = t357;

    // 0x1811ccd10: shl r10, 0x32
    r10 = t358;

    // 0x1811ccd14: add rdx, r10
    rdx = t359;

    // 0x1811ccd21: add rax, r12
    rax = t360;

    // 0x1811ccd24: mov rsi, qword ptr [rbp - 0x18]
    rsi = v19859;

    // 0x1811ccd28: imul rdx, rsi
    rdx = v21421;

    // 0x1811ccd2c: add rax, rdx
    rax = t361;

    // 0x1811ccd51: xor rcx, qword ptr [rbp - 0x118]
    rcx = t362;

    // 0x1811ccd58: mov rax, qword ptr [rbp - 0x180]
    rax = v12620;

    // 0x1811ccd5f: sub rax, rcx
    rax = t363;

    // 0x1811ccd62: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v20071;

    // 0x1811ccd69: or rdx, rsi
    rdx = v21439;

    // 0x1811ccd6c: imul rax, rdx
    rax = v21492;

    // 0x1811ccd70: mov rsi, rdx
    rsi = v21502;

    // 0x1811ccd73: mov rdx, qword ptr [rbp - 0x188]
    rdx = v12635;

    // 0x1811ccd7a: sub rdx, rcx
    rdx = t364;

    // 0x1811ccd7d: imul rdx, rsi
    rdx = v21517;

    // 0x1811ccd81: add rax, rcx
    rax = t365;

    // 0x1811ccd8b: add rdx, rcx
    rdx = t366;

    // 0x1811ccd95: mov rax, qword ptr [rbp - 0x148]
    rax = v17954;

    // 0x1811ccd9c: or rax, qword ptr [rbp - 0x158]
    rax = v17725;

    // 0x1811ccda3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v12648;

    // 0x1811ccda7: sub rcx, qword ptr [rbp - 0x70]
    rcx = v21576;

    // 0x1811ccdab: or rax, qword ptr [rbp - 0x160]
    rax = v17643;

    // 0x1811ccdbb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v20238;

    // 0x1811ccdc7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v19338;

    // 0x1811ccdcb: or rdx, qword ptr [rbp - 0x90]
    rdx = v21613;

    // 0x1811ccdd2: or rdx, rax
    rdx = v21615;

    // 0x1811ccddc: imul rdx, rcx
    rdx = v21578;

    // 0x1811ccde4: mov r11, qword ptr [rbp - 0x28]
    r11 = v13950;

    // 0x1811ccdeb: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v13258;

    // 0x1811ccdf6: mov r10, qword ptr [rbp - 0x48]
    r10 = v13916;

    // 0x1811cce0f: mov rax, qword ptr [rbp - 0x108]
    rax = v14239;

    // 0x1811cce3e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v13933;

    // 0x1811cce6b: mov r14, qword ptr [rbp - 0xe8]
    r14 = v12762;

    // 0x1811cce86: mov r8, qword ptr [rbp - 0xd8]
    r8 = v14231;

    // 0x1811ccec1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21636;

    // 0x1811ccec5: add rcx, qword ptr [rbp - 0x70]
    rcx = v22001;

    // 0x1811ccedd: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v13258;

    // 0x1811ccf1c: mov r13, qword ptr [rbp - 0x38]
    r13 = v21787;

    // 0x1811ccf84: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13950;

    // 0x1811ccf9d: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v22095;

    // 0x1811ccfbc: mov rax, qword ptr [rbp - 0x1d8]
    rax = v13795;

    // 0x1811ccfc3: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v13775;

    // 0x1811ccfd5: mov rax, qword ptr [rbp - 0x110]
    rax = v14624;

    // 0x1811ccfde: mov r12, qword ptr [rbp - 0x240]
    r12 = v15489;

    // 0x1811ccff0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v16075;

    // 0x1811ccffd: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v14642;

    // 0x1811cd00f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v22124;

    // 0x1811cd03f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v13916;

    // 0x1811cd046: and r15d, edx
    r15 = 0x0;

    // 0x1811cd0a3: mov rdx, qword ptr [rbp - 0x108]
    rdx = v14239;

    // 0x1811cd0e6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v22154;

    // 0x1811cd0fd: mov r10, qword ptr [rbp - 0x28]
    r10 = v22345;

    // 0x1811cd112: mov ebx, dword ptr [rbp - 0x190]
    rbx = 0x0;

    // 0x1811cd12d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v12762;

    // 0x1811cd142: mov r8, qword ptr [rbp - 0x80]
    r8 = v22230;

    // 0x1811cd17b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v22186;

    // 0x1811cd199: mov r11d, dword ptr [rbp - 0x78]
    r11 = 0x0;

    // 0x1811cd1ad: mov r12, qword ptr [rbp - 0xc8]
    r12 = v13933;

    // 0x1811cd1b8: and r14d, r12d
    r14 = 0x0;

    // 0x1811cd1c9: mov r12, qword ptr [rbp - 0x200]
    r12 = v17803;

    // 0x1811cd1d4: lea r13, [rbp - 0x1c0]
    r13 = 0x7fff001fec70;

    // 0x1811cd200: mov rax, qword ptr [rbp - 0x80]
    rax = v22230;

    // 0x1811cd20a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v14231;

    // 0x1811cd230: mov rdx, qword ptr [rbp - 0x128]
    rdx = v22276;

    // 0x1811cd241: mov rsi, rdx
    rsi = v23363;

    // 0x1811cd251: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12661;

    // 0x1811cd265: or rsi, rax
    rsi = v23417;

    // 0x1811cd284: add rdx, rdi
    rdx = v23439;

    // 0x1811cd287: add rdi, qword ptr [rbp - 0x1c8]
    rdi = v23439;

    // 0x1811cd28e: mov rsi, qword ptr [rbp - 8]
    rsi = v20260;

    // 0x1811cd296: or rsi, qword ptr [rbp - 0x98]
    rsi = v23461;

    // 0x1811cd2a1: mov rcx, rdx
    rcx = v23443;

    // 0x1811cd2a4: imul rcx, rsi
    rcx = v23486;

    // 0x1811cd2b1: mov rcx, rdi
    rcx = v23500;

    // 0x1811cd2b9: add rax, rcx
    rax = v23518;

    // 0x1811cd2bc: sub rdx, rcx
    rdx = v23508;

    // 0x1811cd2bf: sub rdi, rcx
    rdi = v23500;

    // 0x1811cd2c2: mov rcx, rdx
    rcx = v23530;

    // 0x1811cd2cd: add rax, rcx
    rax = v23548;

    // 0x1811cd2d0: sub rdi, rcx
    rdi = v23538;

    // 0x1811cd2d8: add rdi, rax
    rdi = v23552;

    // 0x1811cd2db: mov rdx, qword ptr [rbp - 0x250]
    rdx = v12687;

    // 0x1811cd2f3: mov r8, qword ptr [rbp - 0x258]
    r8 = v12674;

    // 0x1811cd30d: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v19379;

    // 0x1811cd31a: mov rax, qword ptr [rbp - 0x170]
    rax = v12502;

    // 0x1811cd32b: or rdx, qword ptr [rbp - 0x138]
    rdx = v20051;

    // 0x1811cd332: mov rsi, rdx
    rsi = v23647;

    // 0x1811cd33d: mov rax, qword ptr [rbp - 0x238]
    rax = v16938;

    // 0x1811cd34c: or rax, rsi
    rax = v23674;

    // 0x1811cd356: or rdx, r8
    rdx = v23688;

    // 0x1811cd359: add rax, qword ptr [rbp - 0x68]
    rax = v17236;

    // 0x1811cd369: mov rcx, qword ptr [rbp - 0x220]
    rcx = v17839;

    // 0x1811cd370: lea rsi, [rbp - 0x1c0]
    rsi = 0x7fff001fec70;

    // 0x1811cd377: mov r8, qword ptr [rbp - 0x118]
    r8 = v12607;

    // 0x1811cd382: mov ecx, 0xe02b3a
    rcx = 0xe02b3a;

    // 0x1811cd387: mov r9, qword ptr [rbp - 0x248]
    r9 = v13279;

    // 0x1811cd397: add r10d, ecx
    r10 = 0xe02b3a;

    // 0x1811cd39a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v22953;

    // 0x1811cd3a1: and edx, dword ptr [rbp - 0xe0]
    rdx = 0x0;

    // 0x1811cd3a7: add r8d, r8d
    r8 = 0x0;

    // 0x1803f05e1: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x1803f05e6;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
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
    *(uint8_t*)0x7fff001fee7f = t374;
    *(uint8_t*)0x7fff001fee7e = t375;
    *(uint8_t*)0x7fff001fee7d = t376;
    *(uint8_t*)0x7fff001fee7c = t377;
    *(uint8_t*)0x7fff001fee7b = t378;
    *(uint8_t*)0x7fff001fee7a = t379;
    *(uint8_t*)0x7fff001fee79 = t380;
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
    *(uint8_t*)0x7fff001fee27 = t381;
    *(uint8_t*)0x7fff001fee26 = t382;
    *(uint8_t*)0x7fff001fee25 = t383;
    *(uint8_t*)0x7fff001fee24 = t384;
    *(uint8_t*)0x7fff001fee23 = t385;
    *(uint8_t*)0x7fff001fee22 = t386;
    *(uint8_t*)0x7fff001fee21 = t387;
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
    *(uint8_t*)0x7fff001feebf = t388;
    *(uint8_t*)0x7fff001feebe = t389;
    *(uint8_t*)0x7fff001feebd = t390;
    *(uint8_t*)0x7fff001feebc = t391;
    *(uint8_t*)0x7fff001feebb = t392;
    *(uint8_t*)0x7fff001feeba = t393;
    *(uint8_t*)0x7fff001feeb9 = t394;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t395;
    *(uint8_t*)0x7fff001feec6 = t396;
    *(uint8_t*)0x7fff001feec5 = t397;
    *(uint8_t*)0x7fff001feec4 = t398;
    *(uint8_t*)0x7fff001feec3 = t399;
    *(uint8_t*)0x7fff001feec2 = t400;
    *(uint8_t*)0x7fff001feec1 = t401;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t402;
    *(uint8_t*)0x7fff001feee6 = t403;
    *(uint8_t*)0x7fff001feee5 = t404;
    *(uint8_t*)0x7fff001feee4 = t405;
    *(uint8_t*)0x7fff001feee3 = t406;
    *(uint8_t*)0x7fff001feee2 = t407;
    *(uint8_t*)0x7fff001feee1 = t408;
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
    *(uint8_t*)0x7fff001feeff = t409;
    *(uint8_t*)0x7fff001feefe = t410;
    *(uint8_t*)0x7fff001feefd = t411;
    *(uint8_t*)0x7fff001feefc = t412;
    *(uint8_t*)0x7fff001feefb = t413;
    *(uint8_t*)0x7fff001feefa = t414;
    *(uint8_t*)0x7fff001feef9 = t415;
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
    *(uint8_t*)0x7fff001fef0f = t416;
    *(uint8_t*)0x7fff001fef0e = t417;
    *(uint8_t*)0x7fff001fef0d = t418;
    *(uint8_t*)0x7fff001fef0c = t419;
    *(uint8_t*)0x7fff001fef0b = t420;
    *(uint8_t*)0x7fff001fef0a = t421;
    *(uint8_t*)0x7fff001fef09 = t422;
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
    *(uint8_t*)0x7fff001fef37 = t423;
    *(uint8_t*)0x7fff001fef36 = t424;
    *(uint8_t*)0x7fff001fef35 = t425;
    *(uint8_t*)0x7fff001fef34 = t426;
    *(uint8_t*)0x7fff001fef33 = t427;
    *(uint8_t*)0x7fff001fef32 = t428;
    *(uint8_t*)0x7fff001fef31 = t429;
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
    *(uint8_t*)0x7fff001fef67 = t430;
    *(uint8_t*)0x7fff001fef66 = t431;
    *(uint8_t*)0x7fff001fef65 = t432;
    *(uint8_t*)0x7fff001fef64 = t433;
    *(uint8_t*)0x7fff001fef63 = t434;
    *(uint8_t*)0x7fff001fef62 = t435;
    *(uint8_t*)0x7fff001fef61 = t436;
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
    *(uint8_t*)0x7fff001fef7f = t437;
    *(uint8_t*)0x7fff001fef7e = t438;
    *(uint8_t*)0x7fff001fef7d = t439;
    *(uint8_t*)0x7fff001fef7c = t440;
    *(uint8_t*)0x7fff001fef7b = t441;
    *(uint8_t*)0x7fff001fef7a = t442;
    *(uint8_t*)0x7fff001fef79 = t443;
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
    *(uint8_t*)0x7fff001fefbf = t444;
    *(uint8_t*)0x7fff001fefbe = t445;
    *(uint8_t*)0x7fff001fefbd = t446;
    *(uint8_t*)0x7fff001fefbc = t447;
    *(uint8_t*)0x7fff001fefbb = t448;
    *(uint8_t*)0x7fff001fefba = t449;
    *(uint8_t*)0x7fff001fefb9 = t450;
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

    // 0x1803f05f0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ebf378: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ebf389: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1817415b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t444;
    *(uint8_t*)0x7fff001fee36 = t445;
    *(uint8_t*)0x7fff001fee35 = t446;
    *(uint8_t*)0x7fff001fee34 = t447;
    *(uint8_t*)0x7fff001fee33 = t448;
    *(uint8_t*)0x7fff001fee32 = t449;
    *(uint8_t*)0x7fff001fee31 = t450;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181741625: mov qword ptr [rsp + 0xd8], rdi
    *(uint64_t*)0x7fff001fee28 = v2896;

    // 0x18174167b: mov qword ptr [rsp + 0x48], rcx
    *(uint64_t*)0x7fff001fed98 = v3000;

    // 0x1817416c2: mov qword ptr [rsp + 0x40], rdi
    *(uint64_t*)0x7fff001fed90 = v3087;

    // 0x18174170b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x162c420e1b031473;

    // 0x181741712: mov qword ptr [rsp + 0x50], rsi
    *(uint64_t*)0x7fff001feda0 = v3191;

    // 0x181741724: mov qword ptr [rsp + 0x88], rcx
    *(uint64_t*)0x7fff001fedd8 = v3208;

    // 0x181741816: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181741826: mov qword ptr [rsp + 0x78], rcx
    *(uint64_t*)0x7fff001fedc8 = v3507;

    // 0x181741857: mov qword ptr [rsp + 0xd0], r8
    *(uint64_t*)0x7fff001fee20 = v3576;

    // 0x181741885: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdc5f3e9b8c9c484c;

    // 0x181741937: mov qword ptr [rsp + 0x58], rdi
    *(uint64_t*)0x7fff001feda8 = v3834;

    // 0x181741963: mov qword ptr [rsp + 0xc8], rbx
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x18174199b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xce2714857050ca3c;

    // 0x1817419cf: mov qword ptr [rsp + 0x80], r9
    *(uint64_t*)0x7fff001fedd0 = v4016;

    // 0x1817419e1: mov qword ptr [rsp + 0x18], r10
    *(uint64_t*)0x7fff001fed68 = v3679;

    // 0x1817419e9: mov qword ptr [rsp + 0x20], r14
    *(uint64_t*)0x7fff001fed70 = v3866;

    // 0x181741a05: mov qword ptr [rsp + 0x30], rax
    *(uint64_t*)0x7fff001fed80 = v4100;

    // 0x181741a16: mov qword ptr [rsp + 0x98], r11
    *(uint64_t*)0x7fff001fede8 = v3466;

    // 0x181741a1e: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcdbaa9075d875fa9;

    // 0x181741a24: mov qword ptr [rsp + 0xc0], rcx
    *(uint64_t*)0x7fff001fee10 = v4145;

    // 0x181741a38: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcdbaa9075d875faa;

    // 0x181741a3e: mov dword ptr [rsp + 8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x181741a4b: mov qword ptr [rsp + 0x28], rcx
    *(uint64_t*)0x7fff001fed78 = v4193;

    // 0x181741a63: mov qword ptr [rsp + 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4224;

    // 0x181741a6c: mov qword ptr [rsp + 0x10], rdx
    *(uint64_t*)0x7fff001fed60 = v4237;

    // 0x181741a81: mov qword ptr [rsp], rax
    *(uint64_t*)0x7fff001fed50 = v4262;

    // 0x181741a8d: mov qword ptr [rsp + 0xb8], rcx
    *(uint8_t*)0x7fff001fee0f = t451;
    *(uint8_t*)0x7fff001fee0e = t452;
    *(uint8_t*)0x7fff001fee0d = t453;
    *(uint8_t*)0x7fff001fee0c = t454;
    *(uint8_t*)0x7fff001fee0b = t455;
    *(uint8_t*)0x7fff001fee0a = t456;
    *(uint8_t*)0x7fff001fee09 = t457;
    *(uint64_t*)0x7fff001fee08 = v4281;

    // 0x181741a95: mov qword ptr [rsp + 0x90], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x181741ab2: lea r14d, [rax + 0x3f]
    *(bytes<0>*)<sym> = t458;

    // 0x181741ac1: and eax, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x181741ac5: cmp eax, 0x3f
    *(bytes<0>*)<sym> = t460;

    // 0x181741acb: lea edx, [rcx + r11]
    *(bytes<0>*)<sym> = t461;

    // 0x181741ad2: and r8d, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x181741ad9: mov r9d, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x181741adf: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fed8f = t464;
    *(uint8_t*)0x7fff001fed8e = t465;
    *(uint8_t*)0x7fff001fed8d = t466;
    *(uint8_t*)0x7fff001fed8c = t467;
    *(uint64_t*)0x7fff001fed88 = v4372;

    // 0x181741ae4: lea r12d, [rdi + rbx]
    *(bytes<0>*)<sym> = t468;

    // 0x181741aeb: mov qword ptr [rsp + 0x68], rdi
    *(uint8_t*)0x7fff001fedbf = t469;
    *(uint8_t*)0x7fff001fedbe = t470;
    *(uint8_t*)0x7fff001fedbd = t471;
    *(uint8_t*)0x7fff001fedbc = t472;
    *(uint8_t*)0x7fff001fedbb = t473;
    *(uint8_t*)0x7fff001fedba = t474;
    *(uint8_t*)0x7fff001fedb9 = t475;
    *(uint64_t*)0x7fff001fedb8 = v4323;

    // 0x181741af3: and edi, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x181741af7: cmp eax, edi
    *(bytes<0>*)<sym> = t477;

    // 0x181741afd: lea esi, [rdx + rbp]
    *(bytes<0>*)<sym> = t478;

    // 0x181741b00: dec esi
    *(bytes<0>*)<sym> = t479;

    // 0x181741b05: add r10d, ebp
    *(bytes<0>*)<sym> = t480;

    // 0x181741b08: and esi, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x181741b0a: cmp r8d, esi
    *(bytes<0>*)<sym> = t482;

    // 0x181741b10: mov r15d, ebp
    *(bytes<0>*)<sym> = t483;

    // 0x181741b16: mov eax, r9d
    *(bytes<0>*)<sym> = t484;

    // 0x181741b19: neg eax
    *(bytes<0>*)<sym> = t485;

    // 0x181741b1d: and eax, ebx
    *(bytes<0>*)<sym> = t486;

    // 0x181741b22: add r11d, edx
    *(bytes<0>*)<sym> = t487;

    // 0x181741b25: neg r11d
    *(bytes<0>*)<sym> = t488;

    // 0x181741b28: and r11d, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x181741b33: mov r8d, edx
    *(bytes<0>*)<sym> = t490;

    // 0x181741b3c: or r14d, 0x3fffffc0
    *(bytes<0>*)<sym> = t491;

    // 0x181741b43: sub r12d, r14d
    *(bytes<0>*)<sym> = t492;

    // 0x181741b46: and r12d, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x181741b49: mov qword ptr [rsp + 0xb0], r12
    *(uint8_t*)0x7fff001fee07 = t494;
    *(uint8_t*)0x7fff001fee06 = t495;
    *(uint8_t*)0x7fff001fee05 = t496;
    *(uint8_t*)0x7fff001fee04 = t497;
    *(uint8_t*)0x7fff001fee03 = t498;
    *(uint8_t*)0x7fff001fee02 = t499;
    *(uint8_t*)0x7fff001fee01 = t500;
    *(uint64_t*)0x7fff001fee00 = v4577;

    // 0x181741b54: cmp r12d, edi
    *(bytes<0>*)<sym> = t501;

    // 0x181741b5b: sub r10d, r9d
    *(bytes<0>*)<sym> = t502;

    // 0x181741b61: mov qword ptr [rsp + 0xa8], r10
    *(uint8_t*)0x7fff001fedff = t503;
    *(uint8_t*)0x7fff001fedfe = t504;
    *(uint8_t*)0x7fff001fedfd = t505;
    *(uint8_t*)0x7fff001fedfc = t506;
    *(uint8_t*)0x7fff001fedfb = t507;
    *(uint8_t*)0x7fff001fedfa = t508;
    *(uint8_t*)0x7fff001fedf9 = t509;
    *(uint64_t*)0x7fff001fedf8 = v4613;

    // 0x181741b69: and edi, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x181741b6b: cmp edi, esi
    *(bytes<0>*)<sym> = t511;

    // 0x181741b71: mov edi, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x181741b77: not r14d
    *(bytes<0>*)<sym> = t513;

    // 0x181741b7a: movzx r14d, r14w
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x181741b80: cmp eax, r14d
    *(bytes<0>*)<sym> = t516;

    // 0x181741b87: mov eax, esi
    *(bytes<0>*)<sym> = t517;

    // 0x181741b89: sub eax, r9d
    *(bytes<0>*)<sym> = t518;

    // 0x181741b8c: add ecx, ebp
    *(bytes<0>*)<sym> = t519;

    // 0x181741b8e: add ecx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x181741b90: sub ecx, edx
    *(bytes<0>*)<sym> = t521;

    // 0x181741b92: and ebx, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x181741b94: cmp r11d, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x181741b9a: lea edx, [r10 + rsi]
    *(bytes<0>*)<sym> = t524;

    // 0x181741b9e: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t525;

    // 0x181741bb0: mov qword ptr [rsp + 0xa0], r15
    *(uint8_t*)0x7fff001fedf7 = t526;
    *(uint8_t*)0x7fff001fedf6 = t527;
    *(uint8_t*)0x7fff001fedf5 = t528;
    *(uint8_t*)0x7fff001fedf4 = t529;
    *(uint64_t*)0x7fff001fedf0 = v4769;

    // 0x181741bbd: lea ebx, [r15 + rdx]
    *(bytes<0>*)<sym> = t530;

    // 0x181741bd8: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fed8f = t531;
    *(uint8_t*)0x7fff001fed8e = t532;
    *(uint8_t*)0x7fff001fed8d = t533;
    *(uint8_t*)0x7fff001fed8c = t534;
    *(uint8_t*)0x7fff001fed8b = t535;
    *(uint8_t*)0x7fff001fed8a = t536;
    *(uint8_t*)0x7fff001fed89 = t537;
    *(uint64_t*)0x7fff001fed88 = v4820;

    // 0x181741bf1: movzx eax, bl
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x181741cdb: mov esi, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x181741cec: mov ebx, r15d
    *(bytes<0>*)<sym> = t541;

    // 0x181741cf7: mov edi, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x181741dcb: movzx edx, bl
    *(bytes<0>*)<sym> = t543;

    // 0x181741dce: mov dword ptr [rsp + 0x64], edx
    *(uint8_t*)0x7fff001fedb7 = t544;
    *(uint8_t*)0x7fff001fedb6 = t545;
    *(uint8_t*)0x7fff001fedb5 = t546;
    *(uint8_t*)0x7fff001fedb4 = v5441;
    *(uint32_t*)0x7fff001fedb4 = v5442;

    // 0x181741e26: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x645851b4ae202fc8;

    // 0x181741e94: mov qword ptr [rsp + 0x30], rdx
    *(uint64_t*)0x7fff001fed80 = v5687;

    // 0x181741ebe: mov qword ptr [rsp + 0x28], rdx
    *(uint64_t*)0x7fff001fed78 = v5746;

    // 0x181741eed: mov qword ptr [rsp + 0x50], rcx
    *(uint64_t*)0x7fff001feda0 = v5803;

    // 0x181741f03: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fed70 = v5823;

    // 0x181741f13: mov qword ptr [rsp + 0x18], rcx
    *(uint64_t*)0x7fff001fed68 = v5851;

    // 0x181741f40: mov qword ptr [rsp], r13
    *(uint64_t*)0x7fff001fed50 = v5613;

    // 0x181741f50: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed58 = v5918;

    // 0x181741f5f: mov qword ptr [rsp + 0x40], r14
    *(uint64_t*)0x7fff001fed90 = v5945;

    // 0x181741f98: mov qword ptr [rsp + 0x10], r10
    *(uint8_t*)0x7fff001fed67 = t547;
    *(uint8_t*)0x7fff001fed66 = t548;
    *(uint8_t*)0x7fff001fed65 = t549;
    *(uint8_t*)0x7fff001fed64 = t550;
    *(uint8_t*)0x7fff001fed63 = t551;
    *(uint8_t*)0x7fff001fed62 = t552;
    *(uint8_t*)0x7fff001fed61 = t553;
    *(uint64_t*)0x7fff001fed60 = v5989;

    // 0x181741fa5: mov qword ptr [rsp + 0x48], r10
    *(uint64_t*)0x7fff001fed98 = v6002;

    // 0x181741faa: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v5754;

    // 0x181741fae: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t554;
    *(uint8_t*)0x7fff001fee4e = t555;
    *(uint8_t*)0x7fff001fee4d = t556;
    *(uint8_t*)0x7fff001fee4c = t557;
    *(uint8_t*)0x7fff001fee4b = t558;
    *(uint8_t*)0x7fff001fee4a = t559;
    *(uint8_t*)0x7fff001fee49 = t560;
    *(uint64_t*)0x7fff001fee48 = v5975;

    // 0x181742015: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t561;
    *(uint8_t*)0x7fff001fee7e = t562;
    *(uint8_t*)0x7fff001fee7d = t563;
    *(uint8_t*)0x7fff001fee7c = t564;
    *(uint8_t*)0x7fff001fee7b = t565;
    *(uint8_t*)0x7fff001fee7a = t566;
    *(uint8_t*)0x7fff001fee79 = t567;
    *(uint64_t*)0x7fff001fee78 = v6141;

    // 0x181742051: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t568;
    *(uint8_t*)0x7fff001feebe = t569;
    *(uint8_t*)0x7fff001feebd = t570;
    *(uint8_t*)0x7fff001feebc = t571;
    *(uint8_t*)0x7fff001feebb = t572;
    *(uint8_t*)0x7fff001feeba = t573;
    *(uint8_t*)0x7fff001feeb9 = t574;
    *(uint64_t*)0x7fff001feeb8 = v6217;

    // 0x18174213f: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t575;
    *(uint8_t*)0x7fff001feec6 = t576;
    *(uint8_t*)0x7fff001feec5 = t577;
    *(uint8_t*)0x7fff001feec4 = t578;
    *(uint8_t*)0x7fff001feec3 = t579;
    *(uint8_t*)0x7fff001feec2 = t580;
    *(uint8_t*)0x7fff001feec1 = t581;
    *(uint64_t*)0x7fff001feec0 = v6481;

    // 0x181742167: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6524;

    // 0x1817421a0: movzx r8d, r8b
    *(bytes<0>*)<sym> = t582;
    *(bytes<0>*)<sym> = t583;

    // 0x1817421d9: movzx edi, cl
    *(bytes<0>*)<sym> = t584;
    *(bytes<0>*)<sym> = t585;

    // 0x1817421ee: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t586;
    *(uint8_t*)0x7fff001fef0e = t587;
    *(uint8_t*)0x7fff001fef0d = t588;
    *(uint8_t*)0x7fff001fef0c = t589;
    *(uint8_t*)0x7fff001fef0b = t590;
    *(uint8_t*)0x7fff001fef0a = t591;
    *(uint8_t*)0x7fff001fef09 = t592;
    *(uint64_t*)0x7fff001fef08 = v6651;

    // 0x18174224b: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t593;
    *(uint8_t*)0x7fff001fef66 = t594;
    *(uint8_t*)0x7fff001fef65 = t595;
    *(uint8_t*)0x7fff001fef64 = t596;
    *(uint8_t*)0x7fff001fef63 = t597;
    *(uint8_t*)0x7fff001fef62 = t598;
    *(uint8_t*)0x7fff001fef61 = t599;
    *(uint64_t*)0x7fff001fef60 = v6726;

    // 0x1817422d4: mov qword ptr [r12 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v6863;

    // 0x1817422f6: mov qword ptr [r12 + 0x190], rdi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6894;

    // 0x181742377: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v7023;

    // 0x180ab3822: push rbp
    *(uint8_t*)0x7fff001fee37 = t600;
    *(uint8_t*)0x7fff001fee36 = t601;
    *(uint8_t*)0x7fff001fee35 = t602;
    *(uint8_t*)0x7fff001fee34 = t603;
    *(uint8_t*)0x7fff001fee33 = t604;
    *(uint8_t*)0x7fff001fee32 = t605;
    *(uint8_t*)0x7fff001fee31 = t606;
    *(uint64_t*)0x7fff001fee30 = v7196;

    // 0x180ab3877: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xb483a19550ef26df;

    // 0x180ab387e: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v7285;

    // 0x180ab3891: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xb483a19550ef26e0;

    // 0x180ab38a6: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x12884e0549f6f274;

    // 0x180ab38b6: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x12884e0549f6f273;

    // 0x180ab38c5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v7352;

    // 0x180ab38cf: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v7317;

    // 0x180ab38e1: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v7223;

    // 0x180ab38f1: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v7410;

    // 0x180ab3943: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v7513;

    // 0x180ab3956: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t607;
    *(uint8_t*)0x7fff001fee2e = t608;
    *(uint8_t*)0x7fff001fee2d = t609;
    *(uint8_t*)0x7fff001fee2c = t610;
    *(uint8_t*)0x7fff001fee2b = t611;
    *(uint8_t*)0x7fff001fee2a = t612;
    *(uint8_t*)0x7fff001fee29 = t613;
    *(uint64_t*)0x7fff001fee28 = v7538;

    // 0x180ab395f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t614;
    *(uint8_t*)0x7fff001fee0e = t615;
    *(uint8_t*)0x7fff001fee0d = t616;
    *(uint8_t*)0x7fff001fee0c = t617;
    *(uint8_t*)0x7fff001fee0b = t618;
    *(uint8_t*)0x7fff001fee0a = t619;
    *(uint8_t*)0x7fff001fee09 = t620;
    *(uint64_t*)0x7fff001fee08 = v7551;

    // 0x180ab3968: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v7564;

    // 0x180ab3974: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t621;
    *(uint8_t*)0x7fff001fedfe = t622;
    *(uint8_t*)0x7fff001fedfd = t623;
    *(uint8_t*)0x7fff001fedfc = t624;
    *(uint8_t*)0x7fff001fedfb = t625;
    *(uint8_t*)0x7fff001fedfa = t626;
    *(uint8_t*)0x7fff001fedf9 = t627;
    *(uint64_t*)0x7fff001fedf8 = v7577;

    // 0x180ab3980: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t628;
    *(uint8_t*)0x7fff001fed26 = t629;
    *(uint8_t*)0x7fff001fed25 = t630;
    *(uint8_t*)0x7fff001fed24 = t631;
    *(uint8_t*)0x7fff001fed23 = t632;
    *(uint8_t*)0x7fff001fed22 = t633;
    *(uint8_t*)0x7fff001fed21 = t634;
    *(uint64_t*)0x7fff001fed20 = v7590;

    // 0x180ab398f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t635;
    *(uint8_t*)0x7fff001fee06 = t636;
    *(uint8_t*)0x7fff001fee05 = t637;
    *(uint8_t*)0x7fff001fee04 = t638;
    *(uint8_t*)0x7fff001fee03 = t639;
    *(uint8_t*)0x7fff001fee02 = t640;
    *(uint8_t*)0x7fff001fee01 = t641;
    *(uint64_t*)0x7fff001fee00 = v7603;

    // 0x180ab399b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t642;
    *(uint8_t*)0x7fff001fedc6 = t643;
    *(uint8_t*)0x7fff001fedc5 = t644;
    *(uint8_t*)0x7fff001fedc4 = t645;
    *(uint8_t*)0x7fff001fedc3 = t646;
    *(uint8_t*)0x7fff001fedc2 = t647;
    *(uint8_t*)0x7fff001fedc1 = t648;
    *(uint64_t*)0x7fff001fedc0 = v7616;

    // 0x180ab39a7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t649;
    *(uint8_t*)0x7fff001fed1e = t650;
    *(uint8_t*)0x7fff001fed1d = t651;
    *(uint8_t*)0x7fff001fed1c = t652;
    *(uint8_t*)0x7fff001fed1b = t653;
    *(uint8_t*)0x7fff001fed1a = t654;
    *(uint8_t*)0x7fff001fed19 = t655;
    *(uint64_t*)0x7fff001fed18 = v7629;

    // 0x180ab39b6: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t656;
    *(uint8_t*)0x7fff001fed0e = t657;
    *(uint8_t*)0x7fff001fed0d = t658;
    *(uint8_t*)0x7fff001fed0c = t659;
    *(uint8_t*)0x7fff001fed0b = t660;
    *(uint8_t*)0x7fff001fed0a = t661;
    *(uint8_t*)0x7fff001fed09 = t662;
    *(uint64_t*)0x7fff001fed08 = v7642;

    // 0x180ab39c5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t663;
    *(uint8_t*)0x7fff001feda6 = t664;
    *(uint8_t*)0x7fff001feda5 = t665;
    *(uint8_t*)0x7fff001feda4 = t666;
    *(uint8_t*)0x7fff001feda3 = t667;
    *(uint8_t*)0x7fff001feda2 = t668;
    *(uint8_t*)0x7fff001feda1 = t669;
    *(uint64_t*)0x7fff001feda0 = v7655;

    // 0x180ab39d4: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v7668;

    // 0x180ab39f7: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7348;

    // 0x180ab3a1d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa95d461ca30a27f9;

    // 0x180ab3a23: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v7752;

    // 0x180ab3a34: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa95d461ca30a27fa;

    // 0x180ab3a4c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t670;
    *(uint8_t*)0x7fff001fee16 = t671;
    *(uint8_t*)0x7fff001fee15 = t672;
    *(uint8_t*)0x7fff001fee14 = t673;
    *(uint8_t*)0x7fff001fee13 = t674;
    *(uint8_t*)0x7fff001fee12 = t675;
    *(uint8_t*)0x7fff001fee11 = t676;
    *(uint64_t*)0x7fff001fee10 = v7796;

    // 0x180ab3b73: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x65e879f483e43ccb;

    // 0x180ab3ba8: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v8203;

    // 0x180ab3bf2: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v8294;

    // 0x180ab3c3e: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v8390;

    // 0x180ab3c81: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v8463;

    // 0x180ab3c98: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8499;

    // 0x180ab3cd0: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v8543;

    // 0x180ab3ce4: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v7685;

    // 0x180ab3cf1: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab3cff: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab3d08: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v5238;

    // 0x180ab3d32: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab3d3c: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab3d53: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab3ddf: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v8978;

    // 0x180ab3eb4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab3ec8: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v9240;

    // 0x180ab3f8b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9461;

    // 0x180ab3f8f: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v9006;

    // 0x180ab3f9a: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v9451;

    // 0x180ab4005: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x67b6877b04fcd7ff;

    // 0x180ab4016: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9629;

    // 0x180ab4049: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v9698;

    // 0x180ab4071: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v9756;

    // 0x180ab40b0: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9819;

    // 0x180ab40e3: cmp r9, rcx
    *(bytes<0>*)<sym> = t677;

    // 0x180ab40e6: adc edx, r11d
    *(bytes<0>*)<sym> = t678;

    // 0x180ab41a8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t679;
    *(uint8_t*)0x7fff001fed76 = t680;
    *(uint8_t*)0x7fff001fed75 = t681;
    *(uint8_t*)0x7fff001fed74 = t682;
    *(uint8_t*)0x7fff001fed73 = t683;
    *(uint8_t*)0x7fff001fed72 = t684;
    *(uint8_t*)0x7fff001fed71 = t685;
    *(uint64_t*)0x7fff001fed70 = v9900;

    // 0x180ab41d9: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001fecff = t686;
    *(uint8_t*)0x7fff001fecfe = t687;
    *(uint8_t*)0x7fff001fecfd = t688;
    *(uint8_t*)0x7fff001fecfc = t689;
    *(uint8_t*)0x7fff001fecfb = t690;
    *(uint8_t*)0x7fff001fecfa = t691;
    *(uint8_t*)0x7fff001fecf9 = t692;
    *(uint64_t*)0x7fff001fecf8 = v10154;

    // 0x180ab41f4: cmp r15, rcx
    *(bytes<0>*)<sym> = t693;

    // 0x180ab4234: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t694;
    *(uint8_t*)0x7fff001fee16 = t695;
    *(uint8_t*)0x7fff001fee15 = t696;
    *(uint8_t*)0x7fff001fee14 = t697;
    *(uint8_t*)0x7fff001fee13 = t698;
    *(uint8_t*)0x7fff001fee12 = t699;
    *(uint8_t*)0x7fff001fee11 = t700;
    *(uint64_t*)0x7fff001fee10 = v10268;

    // 0x180ab429a: and edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t701;

    // 0x180ab42af: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v10433;

    // 0x180ab42c1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10457;

    // 0x180ab42d8: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v10374;

    // 0x180ab4318: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v10556;

    // 0x180ab4341: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = 0x89;
    *(uint8_t*)0x7fff001fee46 = 0xb8;
    *(uint8_t*)0x7fff001fee45 = 0xb7;
    *(uint8_t*)0x7fff001fee44 = 0xf;
    *(uint8_t*)0x7fff001fee43 = 0x93;
    *(uint8_t*)0x7fff001fee42 = 0xf7;
    *(uint8_t*)0x7fff001fee41 = 0x35;
    *(uint64_t*)0x7fff001fee40 = v10548;

    // 0x180ab4344: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t702;
    *(uint8_t*)0x7fff001fee7e = t703;
    *(uint8_t*)0x7fff001fee7d = t704;
    *(uint8_t*)0x7fff001fee7c = t705;
    *(uint8_t*)0x7fff001fee7b = t706;
    *(uint8_t*)0x7fff001fee7a = t707;
    *(uint8_t*)0x7fff001fee79 = t708;
    *(uint64_t*)0x7fff001fee78 = v10515;

    // 0x180ab43cd: mov qword ptr [r15 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t709;
    *(uint8_t*)0x7fff001feebe = t710;
    *(uint8_t*)0x7fff001feebd = t711;
    *(uint8_t*)0x7fff001feebc = t712;
    *(uint8_t*)0x7fff001feebb = t713;
    *(uint8_t*)0x7fff001feeba = t714;
    *(uint8_t*)0x7fff001feeb9 = t715;
    *(uint64_t*)0x7fff001feeb8 = v10815;

    // 0x180ab43fa: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10857;

    // 0x180ab441a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10880;

    // 0x180ab4421: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10895;

    // 0x180ab44d8: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t716;
    *(uint8_t*)0x7fff001feec6 = t717;
    *(uint8_t*)0x7fff001feec5 = t718;
    *(uint8_t*)0x7fff001feec4 = t719;
    *(uint8_t*)0x7fff001feec3 = t720;
    *(uint8_t*)0x7fff001feec2 = t721;
    *(uint8_t*)0x7fff001feec1 = t722;
    *(uint64_t*)0x7fff001feec0 = v11151;

    // 0x180ab458a: mov qword ptr [r10 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t723;
    *(uint8_t*)0x7fff001fef0e = t724;
    *(uint8_t*)0x7fff001fef0d = t725;
    *(uint8_t*)0x7fff001fef0c = t726;
    *(uint8_t*)0x7fff001fef0b = t727;
    *(uint8_t*)0x7fff001fef0a = t728;
    *(uint8_t*)0x7fff001fef09 = t729;
    *(uint64_t*)0x7fff001fef08 = v11338;

    // 0x180ab45b4: mov qword ptr [r10 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t730;
    *(uint8_t*)0x7fff001fef36 = t731;
    *(uint8_t*)0x7fff001fef35 = t732;
    *(uint8_t*)0x7fff001fef34 = t733;
    *(uint8_t*)0x7fff001fef33 = t734;
    *(uint8_t*)0x7fff001fef32 = t735;
    *(uint8_t*)0x7fff001fef31 = t736;
    *(uint64_t*)0x7fff001fef30 = v11389;

    // 0x180ab45f3: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t737;
    *(uint8_t*)0x7fff001fef66 = t738;
    *(uint8_t*)0x7fff001fef65 = t739;
    *(uint8_t*)0x7fff001fef64 = t740;
    *(uint8_t*)0x7fff001fef63 = t741;
    *(uint8_t*)0x7fff001fef62 = t742;
    *(uint8_t*)0x7fff001fef61 = t743;
    *(uint64_t*)0x7fff001fef60 = v11492;

    // 0x180ab4717: cmp rdi, rcx
    *(bytes<0>*)<sym> = t744;

    // 0x180ab471a: adc esi, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x180ab4759: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11901;

    // 0x180ab4804: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe4;
    *(uint8_t*)0x7fff001fefde = 0xe8;
    *(uint8_t*)0x7fff001fefdd = 0x6c;
    *(uint8_t*)0x7fff001fefdc = 0xb;
    *(uint8_t*)0x7fff001fefdb = 0x52;
    *(uint8_t*)0x7fff001fefda = 0x36;
    *(uint8_t*)0x7fff001fefd9 = 0xc3;
    *(uint64_t*)0x7fff001fefd8 = v12079;

    // 0x180ab484a: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xda;
    *(uint8_t*)0x7fff001fefe6 = 0x82;
    *(uint8_t*)0x7fff001fefe5 = 0xa8;
    *(uint8_t*)0x7fff001fefe4 = 0xe4;
    *(uint8_t*)0x7fff001fefe3 = 0xd6;
    *(uint8_t*)0x7fff001fefe2 = 0xcf;
    *(uint8_t*)0x7fff001fefe1 = 0x8e;
    *(uint64_t*)0x7fff001fefe0 = v12160;

    // 0x1811cb16a: push rbp
    *(uint8_t*)0x7fff001fee37 = t746;
    *(uint8_t*)0x7fff001fee36 = t747;
    *(uint8_t*)0x7fff001fee35 = t748;
    *(uint8_t*)0x7fff001fee34 = t749;
    *(uint8_t*)0x7fff001fee33 = t750;
    *(uint8_t*)0x7fff001fee32 = t751;
    *(uint8_t*)0x7fff001fee31 = t752;
    *(uint64_t*)0x7fff001fee30 = v12389;

    // 0x1811cb179: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x89;
    *(uint8_t*)0x7fff001fec4e = 0xb8;
    *(uint8_t*)0x7fff001fec4d = 0xb7;
    *(uint8_t*)0x7fff001fec4c = 0xf;
    *(uint8_t*)0x7fff001fec4b = 0x93;
    *(uint8_t*)0x7fff001fec4a = 0xf7;
    *(uint8_t*)0x7fff001fec49 = 0x35;
    *(uint64_t*)0x7fff001fec48 = v12416;

    // 0x1811cb185: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t753;
    *(uint8_t*)0x7fff001fed8e = t754;
    *(uint8_t*)0x7fff001fed8d = t755;
    *(uint8_t*)0x7fff001fed8c = t756;
    *(uint8_t*)0x7fff001fed8b = t757;
    *(uint8_t*)0x7fff001fed8a = t758;
    *(uint8_t*)0x7fff001fed89 = t759;
    *(uint64_t*)0x7fff001fed88 = v12429;

    // 0x1811cb191: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t760;
    *(uint8_t*)0x7fff001fecbe = t761;
    *(uint8_t*)0x7fff001fecbd = t762;
    *(uint8_t*)0x7fff001fecbc = t763;
    *(uint8_t*)0x7fff001fecbb = t764;
    *(uint8_t*)0x7fff001fecba = t765;
    *(uint8_t*)0x7fff001fecb9 = t766;
    *(uint64_t*)0x7fff001fecb8 = v12442;

    // 0x1811cb1aa: cmp r14, rax
    *(bytes<0>*)<sym> = 0x51104affbff29a87;

    // 0x1811cb1be: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe739ee7f6ade96d;

    // 0x1811cb1d4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe739ee7f6ade96e;

    // 0x1811cb1da: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v12502;

    // 0x1811cb1ed: cmp r14, rax
    *(bytes<0>*)<sym> = 0x51104affbff29a88;

    // 0x1811cb1fb: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x1;
    *(uint8_t*)0x7fff001febcb = 0x7f;
    *(uint8_t*)0x7fff001febca = 0xff;
    *(uint8_t*)0x7fff001febc9 = 0xb6;
    *(uint64_t*)0x7fff001febc8 = v12536;

    // 0x1811cb231: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t767;
    *(uint8_t*)0x7fff001fed3e = t768;
    *(uint8_t*)0x7fff001fed3d = t769;
    *(uint8_t*)0x7fff001fed3c = t770;
    *(uint8_t*)0x7fff001fed3b = t771;
    *(uint8_t*)0x7fff001fed3a = t772;
    *(uint8_t*)0x7fff001fed39 = t773;
    *(uint64_t*)0x7fff001fed38 = v12582;

    // 0x1811cb247: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t774;
    *(uint8_t*)0x7fff001fed1e = t775;
    *(uint8_t*)0x7fff001fed1d = t776;
    *(uint8_t*)0x7fff001fed1c = t777;
    *(uint8_t*)0x7fff001fed1b = t778;
    *(uint8_t*)0x7fff001fed1a = t779;
    *(uint8_t*)0x7fff001fed19 = t780;
    *(uint64_t*)0x7fff001fed18 = v12607;

    // 0x1811cb256: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t781;
    *(uint8_t*)0x7fff001fecb6 = t782;
    *(uint8_t*)0x7fff001fecb5 = t783;
    *(uint8_t*)0x7fff001fecb4 = t784;
    *(uint8_t*)0x7fff001fecb3 = t785;
    *(uint8_t*)0x7fff001fecb2 = t786;
    *(uint8_t*)0x7fff001fecb1 = t787;
    *(uint64_t*)0x7fff001fecb0 = v12620;

    // 0x1811cb26d: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t788;
    *(uint8_t*)0x7fff001fecae = t789;
    *(uint8_t*)0x7fff001fecad = t790;
    *(uint8_t*)0x7fff001fecac = t791;
    *(uint8_t*)0x7fff001fecab = t792;
    *(uint8_t*)0x7fff001fecaa = t793;
    *(uint8_t*)0x7fff001feca9 = t794;
    *(uint64_t*)0x7fff001feca8 = v12635;

    // 0x1811cb27c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v12648;

    // 0x1811cb288: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v12661;

    // 0x1811cb294: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v12674;

    // 0x1811cb2a3: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v12687;

    // 0x1811cb2b2: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v12700;

    // 0x1811cb32a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v12797;

    // 0x1811cb355: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v12849;

    // 0x1811cb383: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v12901;

    // 0x1811cb3b1: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v12953;

    // 0x1811cb3ee: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v13021;

    // 0x1811cb40c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v13051;

    // 0x1811cb41d: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v12981;

    // 0x1811cb438: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v12633;

    // 0x1811cb442: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v13133;

    // 0x1811cb453: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0xe4;
    *(uint8_t*)0x7fff001fede6 = 0xe8;
    *(uint8_t*)0x7fff001fede5 = 0x6c;
    *(uint8_t*)0x7fff001fede4 = 0xb;
    *(uint64_t*)0x7fff001fede0 = v12455;

    // 0x1811cb471: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v12534;

    // 0x1811cb47b: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v13217;

    // 0x1811cb48b: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v12762;

    // 0x1811cb4b1: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t795;
    *(uint8_t*)0x7fff001fedfe = t796;
    *(uint8_t*)0x7fff001fedfd = t797;
    *(uint8_t*)0x7fff001fedfc = t798;
    *(uint8_t*)0x7fff001fedfb = t799;
    *(uint8_t*)0x7fff001fedfa = t800;
    *(uint8_t*)0x7fff001fedf9 = t801;
    *(uint64_t*)0x7fff001fedf8 = v13289;

    // 0x1811cb4b9: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v13308;

    // 0x1811cb4cf: mov qword ptr [rbp - 0x1e0], r12
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xee;
    *(uint64_t*)0x7fff001fec50 = v11909;

    // 0x1811cb4de: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v13258;

    // 0x1811cb4fc: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v13279;

    // 0x1811cb549: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb560: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb569: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb57c: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v13609;

    // 0x1811cb597: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb5c4: mov dword ptr [rbp - 0xb8], r11d
    *(uint32_t*)0x7fff001fed78 = 0x380;

    // 0x1811cb5f5: mov qword ptr [rbp - 0x1d0], r15
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v13775;

    // 0x1811cb603: mov qword ptr [rbp - 0x1d8], r11
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v13795;

    // 0x1811cb610: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb61a: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb630: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb637: test dword ptr [rbp - 0x108], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb64b: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb675: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13916;

    // 0x1811cb68d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13933;

    // 0x1811cb6a8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v13950;

    // 0x1811cb6bc: mov qword ptr [r13 + r15], rax
    *(uint8_t*)0x7fff001fec77 = 0x8;
    *(uint8_t*)0x7fff001fec76 = 0xd8;
    *(uint8_t*)0x7fff001fec75 = 0xe0;
    *(uint8_t*)0x7fff001fec74 = 0xec;
    *(uint64_t*)0x7fff001fec70 = v13967;

    // 0x1811cb6c5: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb6df: cmp word ptr [rbp - 0xb8], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb714: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0xe02b3a;

    // 0x1811cb748: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v14182;

    // 0x1811cb785: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xc9;
    *(uint8_t*)0x7fff001fed5e = 0xe5;
    *(uint8_t*)0x7fff001fed5d = 0x79;
    *(uint8_t*)0x7fff001fed5c = 0x68;
    *(uint8_t*)0x7fff001fed5b = 0xd5;
    *(uint8_t*)0x7fff001fed5a = 0x59;
    *(uint8_t*)0x7fff001fed59 = 0x15;
    *(uint64_t*)0x7fff001fed58 = v14231;

    // 0x1811cb7e8: cmp di, dx
    *(bytes<0>*)<sym> = 0xea2b;

    // 0x1811cb7f1: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb811: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x1564;

    // 0x1811cb814: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xefda;

    // 0x1811cb831: cmp si, ax
    *(bytes<0>*)<sym> = 0x3460;

    // 0x1811cb847: mov dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = 0x36c5a;

    // 0x1811cb855: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v14239;

    // 0x1811cb878: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v14624;

    // 0x1811cb883: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x19;
    *(uint64_t*)0x7fff001fed40 = v14642;

    // 0x1811cb8ae: cmp r13w, ax
    *(bytes<0>*)<sym> = 0xea9c;

    // 0x1811cb8b9: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x1564;

    // 0x1811cb8d0: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb8dc: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb8fe: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x1db7;

    // 0x1811cb924: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x1db7;

    // 0x1811cb938: cmp r14w, r15w
    *(bytes<0>*)<sym> = 0xf93f;

    // 0x1811cb9aa: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v15026;

    // 0x1811cba2d: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cba3d: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1811cba45: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cba4f: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v15271;

    // 0x1811cba59: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cba66: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1811cba73: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v15334;

    // 0x1811cba84: mov dword ptr [rbp - 0x58], r9d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1811cba91: cmp r13w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbab5: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = 0x3730;

    // 0x1811cbad5: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v15489;

    // 0x1811cbaed: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbaf8: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb09: cmp word ptr [rbp - 0x58], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb15: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb31: test dword ptr [rbp - 0x60], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb49: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb6b: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb77: cmp word ptr [rbp - 0x90], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc22: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc2b: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc64: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v16075;

    // 0x1811cbc6b: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc79: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc83: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc8f: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbcc4: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001fec73 = 0xf5;
    *(uint8_t*)0x7fff001fec72 = 0x2a;
    *(uint8_t*)0x7fff001fec71 = 0x6;
    *(uint32_t*)0x7fff001fec70 = 0xf52a0684;

    // 0x1811cbce7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v16244;

    // 0x1811cbd2c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v16330;

    // 0x1811cbd76: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v16383;

    // 0x1811cbd8b: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbd95: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbdcc: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbdd6: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbded: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbe85: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbe8c: mov dword ptr [rbp - 0x1ac], esi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint32_t*)0x7fff001fec84 = 0x1;

    // 0x1811cbe9f: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v16697;

    // 0x1811cbec8: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v16813;

    // 0x1811cbedc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbee6: mov qword ptr [rbp - 0x238], r8
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v16938;

    // 0x1811cbf2b: cmp r14, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbf32: mov dword ptr [rbp - 0x1a8], esi
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x1;
    *(uint32_t*)0x7fff001fec88 = 0x1;

    // 0x1811cbf96: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v17132;

    // 0x1811cbfb5: mov qword ptr [rbp - 0x168], r14
    *(uint64_t*)0x7fff001fecc8 = v17175;

    // 0x1811cbfc0: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v17190;

    // 0x1811cbfd7: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0xb3;
    *(uint8_t*)0x7fff001fec06 = 0xdb;
    *(uint8_t*)0x7fff001fec05 = 0xd4;
    *(uint8_t*)0x7fff001fec04 = 0xfb;
    *(uint8_t*)0x7fff001fec03 = 0xf2;
    *(uint8_t*)0x7fff001fec02 = 0x95;
    *(uint8_t*)0x7fff001fec01 = 0x1b;
    *(uint64_t*)0x7fff001fec00 = v17209;

    // 0x1811cbfed: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17236;

    // 0x1811cbff5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17255;

    // 0x1811cc056: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v17364;

    // 0x1811cc074: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v17155;

    // 0x1811cc154: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v17643;

    // 0x1811cc19d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17725;

    // 0x1811cc1af: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v17747;

    // 0x1811cc1c3: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v17764;

    // 0x1811cc1d7: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17784;

    // 0x1811cc1df: mov qword ptr [rbp - 0x200], r13
    *(uint8_t*)0x7fff001fec37 = 0xff;
    *(uint8_t*)0x7fff001fec36 = 0xff;
    *(uint8_t*)0x7fff001fec35 = 0xff;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0xff;
    *(uint8_t*)0x7fff001fec32 = 0xff;
    *(uint8_t*)0x7fff001fec31 = 0xff;
    *(uint64_t*)0x7fff001fec30 = v17803;

    // 0x1811cc1f1: mov byte ptr [rbp - 9], dil
    *(uint8_t*)0x7fff001fee27 = 0x2;

    // 0x1811cc1f9: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0xff;
    *(uint8_t*)0x7fff001fec16 = 0xff;
    *(uint8_t*)0x7fff001fec15 = 0xff;
    *(uint8_t*)0x7fff001fec14 = 0xff;
    *(uint8_t*)0x7fff001fec13 = 0xff;
    *(uint8_t*)0x7fff001fec12 = 0xff;
    *(uint8_t*)0x7fff001fec11 = 0xff;
    *(uint64_t*)0x7fff001fec10 = v17839;

    // 0x1811cc262: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v17954;

    // 0x1811cc2dc: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0xbf;
    *(uint8_t*)0x7fff001fec1e = 0x32;
    *(uint8_t*)0x7fff001fec1d = 0x97;
    *(uint8_t*)0x7fff001fec1c = 0xa2;
    *(uint8_t*)0x7fff001fec1b = 0x2a;
    *(uint8_t*)0x7fff001fec1a = 0x8;
    *(uint8_t*)0x7fff001fec19 = 0xa7;
    *(uint64_t*)0x7fff001fec18 = v18106;

    // 0x1811cc33e: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v18215;

    // 0x1811cc41f: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x54;
    *(uint8_t*)0x7fff001fec0e = 0x68;
    *(uint8_t*)0x7fff001fec0d = 0x1b;
    *(uint8_t*)0x7fff001fec0c = 0xc;
    *(uint8_t*)0x7fff001fec0b = 0x43;
    *(uint8_t*)0x7fff001fec0a = 0xf2;
    *(uint8_t*)0x7fff001fec09 = 0x8f;
    *(uint64_t*)0x7fff001fec08 = v18474;

    // 0x1811cc478: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf84453028ad82a4c;

    // 0x1811cc4ab: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v18637;

    // 0x1811cc4bf: mov qword ptr [rbp - 0x208], r14
    *(uint8_t*)0x7fff001fec2f = 0x96;
    *(uint8_t*)0x7fff001fec2e = 0x76;
    *(uint8_t*)0x7fff001fec2d = 0x1e;
    *(uint8_t*)0x7fff001fec2c = 0x91;
    *(uint8_t*)0x7fff001fec2b = 0xe3;
    *(uint8_t*)0x7fff001fec2a = 0xfb;
    *(uint8_t*)0x7fff001fec29 = 0x12;
    *(uint64_t*)0x7fff001fec28 = v18666;

    // 0x1811cc4d3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18694;

    // 0x1811cc5a5: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v18939;

    // 0x1811cc5f9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaab1b5b11feaafaf;

    // 0x1811cc62f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19100;

    // 0x1811cc640: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xe5;
    *(uint8_t*)0x7fff001fed16 = 0x4b;
    *(uint8_t*)0x7fff001fed15 = 0x6a;
    *(uint8_t*)0x7fff001fed14 = 0x1e;
    *(uint64_t*)0x7fff001fed10 = v18726;

    // 0x1811cc64d: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fed08 = v18957;

    // 0x1811cc6ee: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19338;

    // 0x1811cc705: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa89fa36fef334238;

    // 0x1811cc70c: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v19379;

    // 0x1811cc74f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x90a08f9cf7a24184;

    // 0x1811cc756: mov dword ptr [rbp - 0x1a4], r8d
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x1811cc7a2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaffda53924782341;

    // 0x1811cc7b7: mov qword ptr [rdi + rsi], rcx
    *(uint64_t*)0x7fff001febb0 = v19567;

    // 0x1811cc7cc: mov dword ptr [rbp - 0x1a0], r11d
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1811cc7ff: movups xmmword ptr [rdx + rsi], xmm0
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint128_t*)0x7fff001febb0 = 0x0;

    // 0x1811cc80e: mov qword ptr [rsi + rcx], rdx
    *(uint64_t*)0x7fff001febb0 = v19660;

    // 0x1811cc81c: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0xf7;
    *(uint8_t*)0x7fff001fecce = 0x47;
    *(uint8_t*)0x7fff001feccd = 0x4f;
    *(uint8_t*)0x7fff001feccc = 0x1c;
    *(uint8_t*)0x7fff001feccb = 0x61;
    *(uint8_t*)0x7fff001fecca = 0xd5;
    *(uint8_t*)0x7fff001fecc9 = 0xac;
    *(uint64_t*)0x7fff001fecc8 = v19686;

    // 0x1811cc8c7: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x91;
    *(uint8_t*)0x7fff001fed7e = 0x2e;
    *(uint8_t*)0x7fff001fed7d = 0xd7;
    *(uint8_t*)0x7fff001fed7c = 0x50;
    *(uint8_t*)0x7fff001fed7b = 0x48;
    *(uint8_t*)0x7fff001fed7a = 0x43;
    *(uint8_t*)0x7fff001fed79 = 0xe7;
    *(uint64_t*)0x7fff001fed78 = v19888;

    // 0x1811cc95a: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20051;

    // 0x1811cc967: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v20071;

    // 0x1811cc9a3: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xd7;
    *(uint8_t*)0x7fff001fece6 = 0x1b;
    *(uint8_t*)0x7fff001fece5 = 0xc5;
    *(uint8_t*)0x7fff001fece4 = 0x6c;
    *(uint8_t*)0x7fff001fece3 = 0x77;
    *(uint8_t*)0x7fff001fece2 = 0x94;
    *(uint8_t*)0x7fff001fece1 = 0x14;
    *(uint64_t*)0x7fff001fece0 = v20144;

    // 0x1811cc9f6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v20238;

    // 0x1811cca0e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v20260;

    // 0x1811cca43: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19859;

    // 0x1811cca4a: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v20362;

    // 0x1811cca5b: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t802;
    *(uint8_t*)0x7fff001fecbe = t803;
    *(uint8_t*)0x7fff001fecbd = t804;
    *(uint8_t*)0x7fff001fecbc = t805;
    *(uint8_t*)0x7fff001fecbb = t806;
    *(uint8_t*)0x7fff001fecba = t807;
    *(uint8_t*)0x7fff001fecb9 = t808;
    *(uint64_t*)0x7fff001fecb8 = v20386;

    // 0x1811cca96: mov eax, r9d
    *(bytes<0>*)<sym> = t809;

    // 0x1811ccacd: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v20380;

    // 0x1811ccb23: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xffffff70;

    // 0x1811ccb49: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccb51: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccb80: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t810;
    *(uint8_t*)0x7fff001fed06 = t811;
    *(uint8_t*)0x7fff001fed05 = t812;
    *(uint8_t*)0x7fff001fed04 = t813;
    *(uint8_t*)0x7fff001fed03 = t814;
    *(uint8_t*)0x7fff001fed02 = t815;
    *(uint8_t*)0x7fff001fed01 = t816;
    *(uint64_t*)0x7fff001fed00 = v20788;

    // 0x1811ccbfd: and ebx, eax
    *(bytes<0>*)<sym> = t817;

    // 0x1811ccbff: add ebx, ebx
    *(bytes<0>*)<sym> = t818;

    // 0x1811ccc01: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t819;

    // 0x1811ccc09: sub edx, ebx
    *(bytes<0>*)<sym> = t820;

    // 0x1811ccc1c: and r9d, r8d
    *(bytes<0>*)<sym> = t821;

    // 0x1811ccc2a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v20993;

    // 0x1811ccc37: and eax, ecx
    *(bytes<0>*)<sym> = t822;

    // 0x1811ccc39: and edx, ecx
    *(bytes<0>*)<sym> = t823;

    // 0x1811ccc58: add r10d, r11d
    *(bytes<0>*)<sym> = t824;

    // 0x1811ccc5e: cmp ebx, eax
    *(bytes<0>*)<sym> = t825;

    // 0x1811ccc66: cmp edx, eax
    *(bytes<0>*)<sym> = t826;

    // 0x1811ccc6b: add r10d, r14d
    *(bytes<0>*)<sym> = t827;

    // 0x1811ccc71: and r13d, r15d
    *(bytes<0>*)<sym> = t828;

    // 0x1811ccc74: sub r10d, r9d
    *(bytes<0>*)<sym> = t829;

    // 0x1811ccc77: sub r10d, ebx
    *(bytes<0>*)<sym> = t830;

    // 0x1811ccc7a: and r15d, r10d
    *(bytes<0>*)<sym> = t831;

    // 0x1811ccc92: and ecx, edi
    *(bytes<0>*)<sym> = t832;

    // 0x1811ccca1: cmp r8d, r13d
    *(bytes<0>*)<sym> = t833;

    // 0x1811ccca7: add r11d, r14d
    *(bytes<0>*)<sym> = t834;

    // 0x1811cccad: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = t835;

    // 0x1811cccb8: and r8d, r14d
    *(bytes<0>*)<sym> = t836;

    // 0x1811cccbb: or r8d, eax
    *(bytes<0>*)<sym> = t837;

    // 0x1811cccc0: cmp r15d, r13d
    *(bytes<0>*)<sym> = t838;

    // 0x1811cccc6: add r9d, ebx
    *(bytes<0>*)<sym> = t839;

    // 0x1811cccc9: neg r9d
    *(bytes<0>*)<sym> = t840;

    // 0x1811ccccf: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t841;

    // 0x1811cccda: and r11d, ebx
    *(bytes<0>*)<sym> = t842;

    // 0x1811cccdd: or r11d, eax
    *(bytes<0>*)<sym> = t843;

    // 0x1811ccce0: add r11d, ecx
    *(bytes<0>*)<sym> = t844;

    // 0x1811ccce3: add r10d, edi
    *(bytes<0>*)<sym> = t845;

    // 0x1811ccce6: add r10d, r8d
    *(bytes<0>*)<sym> = t846;

    // 0x1811ccce9: sub r10d, r11d
    *(bytes<0>*)<sym> = t847;

    // 0x1811ccd2f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t848;
    *(uint8_t*)0x7fff001fecf6 = t849;
    *(uint8_t*)0x7fff001fecf5 = t850;
    *(uint8_t*)0x7fff001fecf4 = t851;
    *(uint8_t*)0x7fff001fecf3 = t852;
    *(uint8_t*)0x7fff001fecf2 = t853;
    *(uint8_t*)0x7fff001fecf1 = t854;
    *(uint64_t*)0x7fff001fecf0 = v21445;

    // 0x1811ccd84: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t855;
    *(uint8_t*)0x7fff001fecb6 = t856;
    *(uint8_t*)0x7fff001fecb5 = t857;
    *(uint8_t*)0x7fff001fecb4 = t858;
    *(uint8_t*)0x7fff001fecb3 = t859;
    *(uint8_t*)0x7fff001fecb2 = t860;
    *(uint8_t*)0x7fff001fecb1 = t861;
    *(uint64_t*)0x7fff001fecb0 = v21529;

    // 0x1811ccd8e: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t862;
    *(uint8_t*)0x7fff001fecae = t863;
    *(uint8_t*)0x7fff001fecad = t864;
    *(uint8_t*)0x7fff001fecac = t865;
    *(uint8_t*)0x7fff001fecab = t866;
    *(uint8_t*)0x7fff001fecaa = t867;
    *(uint8_t*)0x7fff001feca9 = t868;
    *(uint64_t*)0x7fff001feca8 = v21548;

    // 0x1811ccde0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v21636;

    // 0x1811cce03: mov dword ptr [rbp - 0x88], esi
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1811cce34: mov dword ptr [rbp - 0x80], r8d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1811cce4f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v21787;

    // 0x1811ccec9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v22003;

    // 0x1811cced7: mov dword ptr [rbp - 0x198], ecx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1811ccee8: mov dword ptr [rbp - 0x160], ecx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1811cceee: and dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1811ccefa: mov dword ptr [rbp - 0x120], r14d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1811ccf0e: mov qword ptr [rbp - 0x1f0], r13
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v22095;

    // 0x1811ccf23: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22124;

    // 0x1811ccf2d: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22154;

    // 0x1811ccf37: mov dword ptr [rbp - 0x194], r10d
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1811ccf41: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v22186;

    // 0x1811ccf4a: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001fed63 = 0x5;
    *(uint8_t*)0x7fff001fed62 = 0x59;
    *(uint8_t*)0x7fff001fed61 = 0x15;
    *(uint32_t*)0x7fff001fed60 = 0x55915d5;

    // 0x1811ccf50: and dword ptr [rbp - 0x50], ebx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1811ccf55: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v22230;

    // 0x1811ccf5c: mov dword ptr [rbp - 0x148], r8d
    *(uint8_t*)0x7fff001feceb = 0x5;
    *(uint8_t*)0x7fff001fecea = 0x59;
    *(uint8_t*)0x7fff001fece9 = 0x15;
    *(uint32_t*)0x7fff001fece8 = 0x55915d5;

    // 0x1811ccf65: mov dword ptr [rbp - 0x158], edx
    *(uint8_t*)0x7fff001fecdb = 0x2;
    *(uint8_t*)0x7fff001fecda = 0xb0;
    *(uint8_t*)0x7fff001fecd9 = 0xfb;
    *(uint32_t*)0x7fff001fecd8 = 0x2b0fb32;

    // 0x1811ccf6e: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0xe;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v22276;

    // 0x1811ccf77: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccf7e: mov dword ptr [rbp - 0x19c], esi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1811ccf8e: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22327;

    // 0x1811ccf97: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v22345;

    // 0x1811ccfa4: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccfac: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1811ccfb5: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccfce: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22412;

    // 0x1811cd013: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd019: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1811cd024: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd049: mov dword ptr [rbp - 0x190], r11d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1811cd05f: cmp dword ptr [rbp - 0x198], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd069: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1811cd074: cmp dword ptr [rbp - 0xb0], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd092: mov dword ptr [rbp - 0x18c], r13d
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x1811cd0b0: mov dword ptr [rbp - 0x78], r14d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1811cd0bd: cmp dword ptr [rbp - 0x120], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd0cb: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1811cd0d2: cmp dword ptr [rbp - 0xf8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd0dc: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1811cd137: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v22953;

    // 0x1811cd14d: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x55915d5;

    // 0x1811cd155: cmp r8d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd1c3: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd22b: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfd57e55d;

    // 0x1811cd237: cmp esi, edx
    *(bytes<0>*)<sym> = 0x2a20aaa;

    // 0x1811cd29d: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23468;

    // 0x1811cd35d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v23704;

    // 0x1811cd365: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23723;

    // 0x1811cd37e: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001febb7 = t869;
    *(uint8_t*)0x7fff001febb6 = t870;
    *(uint8_t*)0x7fff001febb5 = t871;
    *(uint8_t*)0x7fff001febb4 = t872;
    *(uint8_t*)0x7fff001febb3 = t873;
    *(uint8_t*)0x7fff001febb2 = t874;
    *(uint8_t*)0x7fff001febb1 = t875;
    *(uint64_t*)0x7fff001febb0 = v23746;
```
