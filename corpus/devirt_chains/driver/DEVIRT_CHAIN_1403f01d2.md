# Devirtualized pseudocode — chain driver_1403f01d2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f01d2` |
| seed | `0x1790fe43349e9c21` |
| insns_emulated | `4000` |
| expected_insns | `1165` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f327581` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1084 |
| raw mem_writes | 6862 |
| stmts after lifting | 7946 |
| constant-only writes before fold | 6733 |
| constant-only writes after fold  | 6733 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 6146 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0xeb4b40642f325fd7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f327583
```

## CSE common sub-expressions

```
    t1 = (v4228 ^ v4224)
    t2 = (v4230 * v4224)
    t3 = (v4241 >> 0x3c)
    t4 = (v4250 >> 0x20)
    t5 = (v4252 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
    t6 = (v4268 ^ v4266)
    t7 = (v4270 * v4266)
    t8 = (v4281 >> 0x3c)
    t9 = (v4290 >> 0x20)
   t10 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t11 = (v4259 ^ v4237)
   t12 = (v4306 * v4224)
   t13 = (v4299 ^ v4277)
   t14 = (v4317 * v4266)
   t15 = (v4330 ^ v4328)
   t16 = (v4332 * v4328)
   t17 = (v4343 >> 0x3c)
   t18 = (v4352 >> 0x20)
   t19 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
   t20 = (v4361 ^ v4339)
   t21 = (v4368 * v4328)
   t22 = (v4375 ^ v4313)
   t23 = (v4388 ^ v4386)
   t24 = (v4390 * v4386)
   t25 = (v4401 >> 0x3c)
   t26 = (v4410 >> 0x20)
   t27 = (v4412 >> (zext<64>(extract<7:0>(v4403)) & 0x3f))
   t28 = (v4426 ^ v4379)
   t29 = (v4419 ^ v4397)
   t30 = (v4435 * v4386)
   t31 = (v4442 ^ v4313)
   t32 = (v4453 ^ v4446)
   t33 = (v4324 ^ v4313)
   t34 = (v4480 + v4462)
   t35 = (v4455 | v4428)
   t36 = concat(0x0, ((v4502 == 1) ? 0x1 : 0x0))
   t37 = (v4508 ^ v4506)
   t38 = (v4510 * v4506)
   t39 = (v4521 >> 0x3c)
   t40 = (v4530 >> 0x20)
   t41 = (v4532 >> (zext<64>(extract<7:0>(v4523)) & 0x3f))
   t42 = (v4539 ^ v4517)
   t43 = (v4546 * v4506)
   t44 = (v4553 ^ v4313)
   t45 = concat(0x0, ((v4572 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4578)
   t47 = (v4482 * v4579)
   t48 = (v4882 - v4858)
   t49 = (v4892 + v4858)
   t50 = (v5004 - v4996)
   t51 = (v5014 + v5006)
   t52 = (v5028 ^ v5024)
   t53 = (v5030 * v5024)
   t54 = (v5041 >> 0x3c)
   t55 = (v5050 >> 0x20)
   t56 = (v5052 >> (zext<64>(extract<7:0>(v5043)) & 0x3f))
   t57 = (v5059 ^ v5037)
   t58 = (v5078 * v5024)
   t59 = (v5091 ^ v5089)
   t60 = (v5093 * v5089)
   t61 = (v5104 >> 0x3c)
   t62 = (v5113 >> 0x20)
   t63 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
   t64 = (v5122 ^ v5100)
   t65 = (v5129 * v5089)
   t66 = (v5136 ^ v5085)
   t67 = (v5149 ^ v5147)
   t68 = (v5151 * v5147)
   t69 = (v5162 >> 0x3c)
   t70 = (v5171 >> 0x20)
   t71 = (v5173 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
   t72 = (v5187 ^ v5140)
   t73 = (v5180 ^ v5158)
   t74 = (v5209 * v5147)
   t75 = (v5216 ^ v5085)
   t76 = (v5227 ^ v5220)
   t77 = (v5258 - v5070)
   t78 = (v5285 | v5229)
   t79 = concat(0x6c9e76723c5f0f, ((v5292 == 1) ? 0x1 : 0x0))
   t80 = (v5026 ^ v5303)
   t81 = (v5307 * v5303)
   t82 = (v5318 >> 0x3c)
   t83 = (v5327 >> 0x20)
   t84 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t85 = (v5336 ^ v5314)
   t86 = (v5343 * v5303)
   t87 = (v5350 ^ v5085)
   t88 = (v5361 ^ v5354)
   t89 = concat(0x0, ((v5375 == 1) ? 0x1 : 0x0))
   t90 = (v5392 ^ v5390)
   t91 = (v5394 * v5390)
   t92 = (v5405 >> 0x3c)
   t93 = (v5414 >> 0x20)
   t94 = (v5416 >> (zext<64>(extract<7:0>(v5407)) & 0x3f))
   t95 = (v5423 ^ v5401)
   t96 = (v5439 * v5390)
   t97 = (v5446 ^ v5085)
   t98 = (v5450 - v5070)
   t99 = (v5473 + v5465)
  t100 = (v5778 - v5770)
  t101 = (v5892 - v5070)
  t102 = (v5926 + v5918)
  t103 = (v5770 + v2805)
  t104 = (v5952 + v5944)
  t105 = (v6032 * v4579)
  t106 = (v6048 - v6038)
  t107 = (v6063 + v6055)
  t108 = (v6038 + v6075)
  t109 = (v6075 + v6034)
  t110 = (v6024 - v6087)
  t111 = -(v6109)
  t112 = (v6319 - v6109)
  t113 = (v6328 - v6109)
  t114 = zext<?>(v6440)
  t115 = zext<?>(v6443)
  t116 = zext<?>(v6451)
  t117 = zext<?>(v6462)
  t118 = zext<?>(v6467)
  t119 = zext<?>(v6475)
  t120 = zext<?>(v6484)
  t121 = zext<?>(v6487)
  t122 = zext<?>(v6496)
  t123 = (v6506 >> 0x1c)
  t124 = (v6515 >> 0x1b)
  t125 = zext<?>(v6524)
  t126 = concat(0x0, ((v6541 == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (((~(v6558) & ~(v6562)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v6566)
  t129 = zext<?>(v6577)
  t130 = zext<?>(v6582)
  t131 = zext<?>(v6591)
  t132 = (v6592 << 0x1c)
  t133 = (v6497 | v6602)
  t134 = zext<?>(v6616)
  t135 = zext<?>(v6624)
  t136 = (v6632 >> 0x38)
  t137 = (v6438 >> 0x37)
  t138 = concat(extract<63:8>(v6641), (extract<7:0>(v6641) & 0x47))
  t139 = concat(0x89830, ((v6657 == 1) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v6567), ((v6670 == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, (((v6541 == 1) ? 0x1 : 0x0) & ((v6670 == 1) ? 0x1 : 0x0)))
  t142 = concat(0x0, ((((v6541 == 1) ? 0x1 : 0x0) & ((v6670 == 1) ? 0x1 : 0x0)) | ((v6657 == 1) ? 0x1 : 0x0)))
  t143 = zext<?>(v6688)
  t144 = concat(extract<63:8>(v6689), ((v6695 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, ((((~(v6558) & ~(v6562)) == 1) ? 0x1 : 0x0) & ((v6695 == 1) ? 0x1 : 0x0)))
  t146 = concat(extract<63:8>(v6689), (((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v6689), ((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) | ((((~(v6558) & ~(v6562)) == 1) ? 0x1 : 0x0) & ((v6695 == 1) ? 0x1 : 0x0))))
  t148 = concat(extract<63:8>(v6689), (((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) | ((((~(v6558) & ~(v6562)) == 1) ? 0x1 : 0x0) & ((v6695 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6641) & 0x47)))
  t149 = concat(0x0, (((((v6541 == 1) ? 0x1 : 0x0) & ((v6670 == 1) ? 0x1 : 0x0)) | ((v6657 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6634)))
  t150 = concat(0x0, ((((((v6541 == 1) ? 0x1 : 0x0) & ((v6670 == 1) ? 0x1 : 0x0)) | ((v6657 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6634)) - (((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) | ((((~(v6558) & ~(v6562)) == 1) ? 0x1 : 0x0) & ((v6695 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6641) & 0x47))))
  t151 = concat(0x0, (((((((v6541 == 1) ? 0x1 : 0x0) & ((v6670 == 1) ? 0x1 : 0x0)) | ((v6657 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6634)) - (((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) | ((((~(v6558) & ~(v6562)) == 1) ? 0x1 : 0x0) & ((v6695 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6641) & 0x47))) + 0x23))
  t152 = zext<?>(v6756)
  t153 = (v6757 << 0x38)
  t154 = (v6609 & v6766)
  t155 = (v6768 | v6759)
  t156 = zext<?>(v6786)
  t157 = zext<?>(v6793)
  t158 = zext<?>(v6801)
  t159 = zext<?>(v6804)
  t160 = zext<?>(v6815)
  t161 = (v6881 - v6775)
  t162 = (v6902 + v6775)
  t163 = zext<?>(v6927)
  t164 = zext<?>(v6932)
  t165 = zext<?>(v6949)
  t166 = zext<?>(v6968)
  t167 = zext<?>(v6976)
  t168 = (v6995 >> 0x1c)
  t169 = zext<?>(v7004)
  t170 = zext<?>(v7020)
  t171 = concat(0x0, ((v7044 == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, (((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v7069)
  t174 = zext<?>(v7078)
  t175 = zext<?>(v7094)
  t176 = zext<?>(v7102)
  t177 = concat(0x0, (((~(v7119) & ~(v7123)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v7127)
  t179 = zext<?>(v7130)
  t180 = zext<?>(v7139)
  t181 = zext<?>(v7150)
  t182 = zext<?>(v7159)
  t183 = (v7160 << 0x1c)
  t184 = (v6977 | v7170)
  t185 = zext<?>(v7186)
  t186 = zext<?>(v7194)
  t187 = (v6925 >> 0x38)
  t188 = concat(extract<63:8>(v7070), ((v7221 == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0)))
  t190 = concat(0xfffff, ((v7240 == 0) ? 0x1 : 0x0))
  t191 = concat(0xfffff, (((v7240 == 0) ? 0x1 : 0x0) | (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0))))
  t192 = concat(0x0, (((~(v7253) & ~(v7257)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v7261)
  t194 = concat(extract<63:8>(v7262), ((v7275 == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, ((((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0) & ((v7275 == 1) ? 0x1 : 0x0)))
  t196 = concat(0x0, (((((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0) & ((v7275 == 1) ? 0x1 : 0x0)) | (((~(v7253) & ~(v7257)) == 1) ? 0x1 : 0x0)))
  t197 = concat(0xfffff, ((((v7240 == 0) ? 0x1 : 0x0) | (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7202)))
  t198 = concat(0xfffff, (((((v7240 == 0) ? 0x1 : 0x0) | (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7202)) - 0x1))
  t199 = zext<?>(v7321)
  t200 = concat(extract<63:8>(v7322), ((((((v7240 == 0) ? 0x1 : 0x0) | (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7202)) - 0x1) | 0xf5))
  t201 = concat(extract<63:8>(v7095), (((~(v7337) & ~(v7341)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v7345)
  t203 = zext<?>(v7354)
  t204 = concat(extract<63:8>(v7355), ((v7368 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, (0xf5 + (((((v7240 == 0) ? 0x1 : 0x0) | (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7202)) - 0x1)))
  t206 = concat(0x0, ((0xf5 + (((((v7240 == 0) ? 0x1 : 0x0) | (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7202)) - 0x1)) + (((((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0) & ((v7275 == 1) ? 0x1 : 0x0)) | (((~(v7253) & ~(v7257)) == 1) ? 0x1 : 0x0))))
  t207 = concat(0x0, ((((~(v7119) & ~(v7123)) == 1) ? 0x1 : 0x0) & ((v7368 == 1) ? 0x1 : 0x0)))
  t208 = concat(0x0, (((((~(v7119) & ~(v7123)) == 1) ? 0x1 : 0x0) & ((v7368 == 1) ? 0x1 : 0x0)) | (((~(v7337) & ~(v7341)) == 1) ? 0x1 : 0x0)))
  t209 = concat(0x0, ((((((~(v7119) & ~(v7123)) == 1) ? 0x1 : 0x0) & ((v7368 == 1) ? 0x1 : 0x0)) | (((~(v7337) & ~(v7341)) == 1) ? 0x1 : 0x0)) + ((((((v7240 == 0) ? 0x1 : 0x0) | (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7202)) - 0x1) | 0xf5)))
  t210 = concat(0x0, (((0xf5 + (((((v7240 == 0) ? 0x1 : 0x0) | (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7202)) - 0x1)) + (((((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0) & ((v7275 == 1) ? 0x1 : 0x0)) | (((~(v7253) & ~(v7257)) == 1) ? 0x1 : 0x0))) - ((((((~(v7119) & ~(v7123)) == 1) ? 0x1 : 0x0) & ((v7368 == 1) ? 0x1 : 0x0)) | (((~(v7337) & ~(v7341)) == 1) ? 0x1 : 0x0)) + ((((((v7240 == 0) ? 0x1 : 0x0) | (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7202)) - 0x1) | 0xf5))))
  t211 = zext<?>(v7419)
  t212 = (v7420 << 0x38)
  t213 = (v7177 & v7429)
  t214 = (v7431 | v7422)
  t215 = (v7445 - v7438)
  t216 = (v7455 + v7438)
  t217 = (v7478 | v5189)
  t218 = (v7480 | v5229)
  t219 = concat(extract<63:8>(v7500), ((v7505 == 0) ? 0x1 : 0x0))
  t220 = concat(extract<63:8>(v7500), (((v7505 == 0) ? 0x1 : 0x0) | 0x1))
  t221 = concat(extract<63:8>(v7500), ((((v7505 == 0) ? 0x1 : 0x0) | 0x1) & 0xd7))
  t222 = zext<?>(v7524)
  t223 = (v7545 * v7527)
  t224 = (v7551 + v7547)
  t225 = (v7553 * v2954)
  t226 = zext<?>(v7571)
  t227 = zext<?>(v7579)
  t228 = zext<?>(v7600)
  t229 = zext<?>(v7630)
  t230 = zext<?>(v7633)
  t231 = concat(0x0, (((~(v7650) & ~(v7654)) == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, (((~(v7667) & ~(v7671)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v7675)
  t234 = zext<?>(v7686)
  t235 = zext<?>(v7694)
  t236 = zext<?>(v7703)
  t237 = zext<?>(v7712)
  t238 = (v7704 << 0x1c)
  t239 = concat(0x0, extract<7:0>(v7301))
  t240 = concat(extract<63:8>(v7070), (((~(v7752) & ~(v7756)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v7777)
  t242 = concat(extract<63:8>(v7778), ((v7791 == 1) ? 0x1 : 0x0))
  t243 = concat(0x0, ((((~(v7650) & ~(v7654)) == 1) ? 0x1 : 0x0) & ((v7791 == 1) ? 0x1 : 0x0)))
  t244 = concat(0x0, (((((~(v7650) & ~(v7654)) == 1) ? 0x1 : 0x0) & ((v7791 == 1) ? 0x1 : 0x0)) | (((~(v7752) & ~(v7756)) == 1) ? 0x1 : 0x0)))
  t245 = concat(0x7fff001fee, (((~(v7811) & ~(v7815)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v7886)
  t247 = zext<?>(v7895)
  t248 = concat(extract<63:8>(v7858), ((v7909 == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, v7311)
  t250 = concat(0x0, (v7311 + (((((~(v7650) & ~(v7654)) == 1) ? 0x1 : 0x0) & ((v7791 == 1) ? 0x1 : 0x0)) | (((~(v7752) & ~(v7756)) == 1) ? 0x1 : 0x0))))
  t251 = concat(0x0, ((((~(v7667) & ~(v7671)) == 1) ? 0x1 : 0x0) & ((v7909 == 1) ? 0x1 : 0x0)))
  t252 = concat(0x0, (((((~(v7667) & ~(v7671)) == 1) ? 0x1 : 0x0) & ((v7909 == 1) ? 0x1 : 0x0)) | (((~(v7811) & ~(v7815)) == 1) ? 0x1 : 0x0)))
  t253 = concat(0x0, ((((((~(v7667) & ~(v7671)) == 1) ? 0x1 : 0x0) & ((v7909 == 1) ? 0x1 : 0x0)) | (((~(v7811) & ~(v7815)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7301)))
  t254 = concat(0x0, ((v7311 + (((((~(v7650) & ~(v7654)) == 1) ? 0x1 : 0x0) & ((v7791 == 1) ? 0x1 : 0x0)) | (((~(v7752) & ~(v7756)) == 1) ? 0x1 : 0x0))) - ((((((~(v7667) & ~(v7671)) == 1) ? 0x1 : 0x0) & ((v7909 == 1) ? 0x1 : 0x0)) | (((~(v7811) & ~(v7815)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7301))))
  t255 = zext<?>(v7960)
  t256 = (v7961 << 0x38)
  t257 = (v7727 & v7970)
  t258 = (v7972 | v7963)
  t259 = (v7986 - v7979)
  t260 = (v7996 + v7979)
  t261 = (v8088 * v8090)
  t262 = (v8096 + v8092)
  t263 = (v8106 | v8090)
  t264 = (v8134 * v8080)
  t265 = (v8153 - v8145)
  t266 = (v8080 - v8180)
  t267 = (v8090 * v8202)
  t268 = (v8092 - v8112)
  t269 = (v8202 + v8208)
  t270 = (v8236 + v8228)
  t271 = (v8260 + v8252)
  t272 = (v8443 << 0x1c)
  t273 = (v8452 | v8445)
  t274 = (v8454 & v8461)
  t275 = zext<?>(v8471)
  t276 = (v8472 << 0x38)
  t277 = (v8463 | v8474)
  t278 = (v8488 - v8481)
  t279 = (v8500 + v8481)
  t280 = (v8525 - v8527)
  t281 = (v8537 + v8527)
  t282 = (v8560 * v7527)
  t283 = (v8566 + v8562)
  t284 = (v8568 * v3021)
  t285 = (v8591 * v8593)
  t286 = (v8622 - v8145)
  t287 = (v8691 - v8689)
  t288 = (v8701 + v8693)
  t289 = (v8689 + v8715)
  t290 = (v8733 - v8725)
  t291 = (v8743 + v8725)
  t292 = (v8815 + v8807)
  t293 = (v8837 + v8829)
  t294 = (v8204 + v2887)
  t295 = (v8851 + v8108)
  t296 = (v8907 + v8899)
  t297 = (v8909 + v5966)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2058)
  t320 = extract<55:48>(v2058)
  t321 = extract<47:40>(v2058)
  t322 = extract<39:32>(v2058)
  t323 = extract<31:24>(v2058)
  t324 = extract<23:16>(v2058)
  t325 = extract<15:8>(v2058)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2403)
  t362 = extract<55:48>(v2403)
  t363 = extract<47:40>(v2403)
  t364 = extract<39:32>(v2403)
  t365 = extract<31:24>(v2403)
  t366 = extract<23:16>(v2403)
  t367 = extract<15:8>(v2403)
  t368 = extract<63:56>(v2059)
  t369 = extract<55:48>(v2059)
  t370 = extract<47:40>(v2059)
  t371 = extract<39:32>(v2059)
  t372 = extract<31:24>(v2059)
  t373 = extract<23:16>(v2059)
  t374 = extract<15:8>(v2059)
  t375 = extract<63:56>(v2049)
  t376 = extract<55:48>(v2049)
  t377 = extract<47:40>(v2049)
  t378 = extract<39:32>(v2049)
  t379 = extract<31:24>(v2049)
  t380 = extract<23:16>(v2049)
  t381 = extract<15:8>(v2049)
  t382 = extract<63:56>(v2818)
  t383 = extract<55:48>(v2818)
  t384 = extract<47:40>(v2818)
  t385 = extract<39:32>(v2818)
  t386 = extract<31:24>(v2818)
  t387 = extract<23:16>(v2818)
  t388 = extract<15:8>(v2818)
  t389 = extract<63:56>(v2831)
  t390 = extract<55:48>(v2831)
  t391 = extract<47:40>(v2831)
  t392 = extract<39:32>(v2831)
  t393 = extract<31:24>(v2831)
  t394 = extract<23:16>(v2831)
  t395 = extract<15:8>(v2831)
  t396 = extract<63:56>(v2921)
  t397 = extract<55:48>(v2921)
  t398 = extract<47:40>(v2921)
  t399 = extract<39:32>(v2921)
  t400 = extract<31:24>(v2921)
  t401 = extract<23:16>(v2921)
  t402 = extract<15:8>(v2921)
  t403 = extract<63:56>(v2954)
  t404 = extract<55:48>(v2954)
  t405 = extract<47:40>(v2954)
  t406 = extract<39:32>(v2954)
  t407 = extract<31:24>(v2954)
  t408 = extract<23:16>(v2954)
  t409 = extract<15:8>(v2954)
  t410 = extract<63:56>(v2969)
  t411 = extract<55:48>(v2969)
  t412 = extract<47:40>(v2969)
  t413 = extract<39:32>(v2969)
  t414 = extract<31:24>(v2969)
  t415 = extract<23:16>(v2969)
  t416 = extract<15:8>(v2969)
  t417 = extract<63:56>(v2995)
  t418 = extract<55:48>(v2995)
  t419 = extract<47:40>(v2995)
  t420 = extract<39:32>(v2995)
  t421 = extract<31:24>(v2995)
  t422 = extract<23:16>(v2995)
  t423 = extract<15:8>(v2995)
  t424 = extract<63:56>(v3008)
  t425 = extract<55:48>(v3008)
  t426 = extract<47:40>(v3008)
  t427 = extract<39:32>(v3008)
  t428 = extract<31:24>(v3008)
  t429 = extract<23:16>(v3008)
  t430 = extract<15:8>(v3008)
  t431 = extract<63:56>(v3021)
  t432 = extract<55:48>(v3021)
  t433 = extract<47:40>(v3021)
  t434 = extract<39:32>(v3021)
  t435 = extract<31:24>(v3021)
  t436 = extract<23:16>(v3021)
  t437 = extract<15:8>(v3021)
  t438 = extract<63:56>(v3034)
  t439 = extract<55:48>(v3034)
  t440 = extract<47:40>(v3034)
  t441 = extract<39:32>(v3034)
  t442 = extract<31:24>(v3034)
  t443 = extract<23:16>(v3034)
  t444 = extract<15:8>(v3034)
  t445 = extract<63:56>(v3047)
  t446 = extract<55:48>(v3047)
  t447 = extract<47:40>(v3047)
  t448 = extract<39:32>(v3047)
  t449 = extract<31:24>(v3047)
  t450 = extract<23:16>(v3047)
  t451 = extract<15:8>(v3047)
  t452 = extract<63:56>(v3060)
  t453 = extract<55:48>(v3060)
  t454 = extract<47:40>(v3060)
  t455 = extract<39:32>(v3060)
  t456 = extract<31:24>(v3060)
  t457 = extract<23:16>(v3060)
  t458 = extract<15:8>(v3060)
  t459 = extract<63:56>(v4462)
  t460 = extract<55:48>(v4462)
  t461 = extract<47:40>(v4462)
  t462 = extract<39:32>(v4462)
  t463 = extract<31:24>(v4462)
  t464 = extract<23:16>(v4462)
  t465 = extract<15:8>(v4462)
  t466 = (v4557 - v4564)
  t467 = (extract<31:0>(v4576) & extract<31:0>(v4504))
  t468 = extract<63:56>(v4579)
  t469 = extract<55:48>(v4579)
  t470 = extract<47:40>(v4579)
  t471 = extract<39:32>(v4579)
  t472 = extract<31:24>(v4578)
  t473 = extract<23:16>(v4578)
  t474 = extract<15:8>(v4578)
  t475 = extract<63:56>(v5189)
  t476 = extract<55:48>(v5189)
  t477 = extract<47:40>(v5189)
  t478 = extract<39:32>(v5189)
  t479 = extract<31:24>(v5189)
  t480 = extract<23:16>(v5189)
  t481 = extract<15:8>(v5189)
  t482 = extract<63:56>(v5229)
  t483 = extract<55:48>(v5229)
  t484 = extract<47:40>(v5229)
  t485 = extract<39:32>(v5229)
  t486 = extract<31:24>(v5229)
  t487 = extract<23:16>(v5229)
  t488 = extract<15:8>(v5229)
  t489 = extract<63:56>(v5370)
  t490 = extract<55:48>(v5370)
  t491 = extract<47:40>(v5370)
  t492 = extract<39:32>(v5370)
  t493 = extract<31:24>(v5370)
  t494 = extract<23:16>(v5370)
  t495 = extract<15:8>(v5370)
  t496 = extract<63:56>(v5966)
  t497 = extract<55:48>(v5966)
  t498 = extract<47:40>(v5966)
  t499 = extract<39:32>(v5966)
  t500 = extract<31:24>(v5966)
  t501 = extract<23:16>(v5966)
  t502 = extract<15:8>(v5966)
  t503 = extract<63:56>(v6419)
  t504 = extract<55:48>(v6419)
  t505 = extract<47:40>(v6419)
  t506 = extract<39:32>(v6419)
  t507 = extract<31:24>(v6419)
  t508 = extract<23:16>(v6419)
  t509 = extract<15:8>(v6419)
  t510 = extract<31:0>(v6438)
  t511 = (v6440 & 0x630c39f)
  t512 = (v6443 + v6443)
  t513 = extract<31:0>((v6438 + v6460))
  t514 = (v6462 & 0xfffffff)
  t515 = -(v6451)
  t516 = extract<31:0>((v6438 + v6476))
  t517 = (v6484 + 0xe30c39f)
  t518 = (v6487 & 0xfffffff)
  t519 = (extract<31:0>(v6517) & 0x130609f)
  t520 = (v6467 - 0xe30c39f)
  t521 = (v6496 - v6467)
  t522 = (extract<31:0>(v6508) + extract<31:0>(v6547))
  t523 = extract<31:0>((v6567 + v6575))
  t524 = (v6577 - v6524)
  t525 = (v6582 - extract<31:0>(v6564))
  t526 = (v6577 & 0xfffffff)
  t527 = (v6591 & 0xfffffff)
  t528 = (v6616 - 0x898304f)
  t529 = (v6566 & 0xfffffff)
  t530 = (v6524 + extract<31:0>(v6564))
  t531 = (v6624 - v6616)
  t532 = (((((((v6541 == 1) ? 0x1 : 0x0) & ((v6670 == 1) ? 0x1 : 0x0)) | ((v6657 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6634)) - (((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) | ((((~(v6558) & ~(v6562)) == 1) ? 0x1 : 0x0) & ((v6695 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6641) & 0x47))) + 0x23)
  t533 = zext<?>(v6755)
  t534 = extract<31:0>((v6784 + v6782))
  t535 = (0x258e23 | v6786)
  t536 = extract<31:0>((v6784 + v6789))
  t537 = (v6801 + 0xffff001)
  t538 = (v6804 - v6793)
  t539 = extract<63:56>(v6775)
  t540 = extract<55:48>(v6775)
  t541 = extract<47:40>(v6775)
  t542 = extract<39:32>(v6775)
  t543 = extract<31:24>(v6775)
  t544 = extract<23:16>(v6775)
  t545 = extract<15:8>(v6775)
  t546 = extract<63:56>(v6906)
  t547 = extract<55:48>(v6906)
  t548 = extract<47:40>(v6906)
  t549 = extract<39:32>(v6906)
  t550 = extract<31:24>(v6906)
  t551 = extract<23:16>(v6906)
  t552 = extract<15:8>(v6906)
  t553 = extract<31:0>(v6925)
  t554 = (v6927 & 0xfffffff)
  t555 = extract<31:24>(v6932)
  t556 = extract<23:16>(v6932)
  t557 = extract<15:8>(v6932)
  t558 = extract<7:0>(v6932)
  t559 = (v6786 & 0xfffffff)
  t560 = extract<63:56>(v6950)
  t561 = extract<55:48>(v6950)
  t562 = extract<47:40>(v6950)
  t563 = extract<39:32>(v6950)
  t564 = extract<31:24>(v6949)
  t565 = extract<23:16>(v6949)
  t566 = extract<15:8>(v6949)
  t567 = (v6804 & 0xfffffff)
  t568 = (v6815 & 0xfffffff)
  t569 = extract<31:0>(v6997)
  t570 = extract<63:56>(v6997)
  t571 = extract<55:48>(v6997)
  t572 = extract<47:40>(v6997)
  t573 = extract<39:32>(v6997)
  t574 = extract<31:24>(v6997)
  t575 = extract<23:16>(v6997)
  t576 = extract<15:8>(v6997)
  t577 = (v7004 & 0xfffffff)
  t578 = extract<31:24>(v7020)
  t579 = extract<23:16>(v7020)
  t580 = extract<15:8>(v7020)
  t581 = extract<7:0>(v7020)
  t582 = (v6949 - 0xffff001)
  t583 = (v6949 - v6968)
  t584 = (extract<31:0>(v7007) + extract<31:0>(v7050))
  t585 = extract<31:0>((v7070 + v6984))
  t586 = extract<63:56>(v7079)
  t587 = extract<55:48>(v7079)
  t588 = extract<47:40>(v7079)
  t589 = extract<39:32>(v7079)
  t590 = extract<31:24>((v7070 + v6984))
  t591 = extract<23:16>((v7070 + v6984))
  t592 = extract<15:8>((v7070 + v6984))
  t593 = (v7078 & 0xfffffff)
  t594 = (v7078 | 0x54eea9d0)
  t595 = (v6976 - v6968)
  t596 = extract<31:0>((v7067 + v6984))
  t597 = (v7127 + v7069)
  t598 = (v7130 + 0x54eea9d0)
  t599 = (v7139 - v7102)
  t600 = (v7150 - extract<31:0>(v7125))
  t601 = (v7139 & 0xfffffff)
  t602 = (v7159 & 0xfffffff)
  t603 = (v7069 & 0xfffffff)
  t604 = (v7094 - 0xfffffff)
  t605 = (v7094 - v7186)
  t606 = (0x54eea9d0 + extract<31:0>(v7067))
  t607 = (v7261 & 0xfffffff)
  t608 = extract<63:56>(v7202)
  t609 = extract<55:48>(v7202)
  t610 = extract<47:40>(v7202)
  t611 = extract<39:32>(v7202)
  t612 = extract<31:24>(v7202)
  t613 = extract<23:16>(v7202)
  t614 = extract<15:8>(v7202)
  t615 = extract<31:0>(v7314)
  t616 = (v7194 - v7186)
  t617 = (v7102 + extract<31:0>(v7125))
  t618 = -(v7345)
  t619 = (v7354 & 0xfffffff)
  t620 = (((0xf5 + (((((v7240 == 0) ? 0x1 : 0x0) | (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7202)) - 0x1)) + (((((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0) & ((v7275 == 1) ? 0x1 : 0x0)) | (((~(v7253) & ~(v7257)) == 1) ? 0x1 : 0x0))) - ((((((~(v7119) & ~(v7123)) == 1) ? 0x1 : 0x0) & ((v7368 == 1) ? 0x1 : 0x0)) | (((~(v7337) & ~(v7341)) == 1) ? 0x1 : 0x0)) + ((((((v7240 == 0) ? 0x1 : 0x0) | (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7202)) - 0x1) | 0xf5)))
  t621 = zext<?>(v7418)
  t622 = extract<63:56>(v7459)
  t623 = extract<55:48>(v7459)
  t624 = extract<47:40>(v7459)
  t625 = extract<39:32>(v7459)
  t626 = extract<31:24>(v7459)
  t627 = extract<23:16>(v7459)
  t628 = extract<15:8>(v7459)
  t629 = ((((v7505 == 0) ? 0x1 : 0x0) | 0x1) & 0xd7)
  t630 = zext<?>(v7523)
  t631 = extract<63:56>(v7527)
  t632 = extract<55:48>(v7527)
  t633 = extract<47:40>(v7527)
  t634 = extract<39:32>(v7527)
  t635 = extract<31:24>(v7524)
  t636 = extract<23:16>(v7524)
  t637 = extract<15:8>(v7524)
  t638 = extract<31:0>(v7569)
  t639 = (v7579 & 0xfffffff)
  t640 = extract<31:0>(v7628)
  t641 = (v6932 - v7600)
  t642 = -(v7600)
  t643 = (v7630 + extract<31:0>(v7656))
  t644 = (v7675 & 0xfffffff)
  t645 = (v7675 - v7633)
  t646 = (v7694 - extract<31:0>(v7673))
  t647 = (0xfffffff & v7703)
  t648 = (v7020 - v7686)
  t649 = extract<31:0>(v7656)
  t650 = (v7777 & 0xfffffff)
  t651 = (v7712 - v7686)
  t652 = extract<63:56>(v7819)
  t653 = extract<55:48>(v7819)
  t654 = extract<47:40>(v7819)
  t655 = extract<39:32>(v7819)
  t656 = extract<31:24>(v7819)
  t657 = extract<23:16>(v7819)
  t658 = extract<15:8>(v7819)
  t659 = extract<63:56>(v7832)
  t660 = extract<55:48>(v7832)
  t661 = extract<47:40>(v7832)
  t662 = extract<39:32>(v7832)
  t663 = extract<31:24>(v7832)
  t664 = extract<23:16>(v7832)
  t665 = extract<15:8>(v7832)
  t666 = extract<63:56>(v7845)
  t667 = extract<55:48>(v7845)
  t668 = extract<47:40>(v7845)
  t669 = extract<39:32>(v7845)
  t670 = extract<31:24>(v7845)
  t671 = extract<23:16>(v7845)
  t672 = extract<15:8>(v7845)
  t673 = extract<63:56>(v7858)
  t674 = extract<55:48>(v7858)
  t675 = extract<47:40>(v7858)
  t676 = extract<39:32>(v7858)
  t677 = extract<31:24>(v7858)
  t678 = extract<23:16>(v7858)
  t679 = extract<15:8>(v7858)
  t680 = extract<63:56>(v7561)
  t681 = extract<55:48>(v7561)
  t682 = extract<47:40>(v7561)
  t683 = extract<39:32>(v7561)
  t684 = extract<31:24>(v7561)
  t685 = extract<23:16>(v7561)
  t686 = extract<15:8>(v7561)
  t687 = (v7633 + extract<31:0>(v7673))
  t688 = -(v7886)
  t689 = (v7895 & 0xfffffff)
  t690 = ((v7311 + (((((~(v7650) & ~(v7654)) == 1) ? 0x1 : 0x0) & ((v7791 == 1) ? 0x1 : 0x0)) | (((~(v7752) & ~(v7756)) == 1) ? 0x1 : 0x0))) - ((((((~(v7667) & ~(v7671)) == 1) ? 0x1 : 0x0) & ((v7909 == 1) ? 0x1 : 0x0)) | (((~(v7811) & ~(v7815)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7301)))
  t691 = zext<?>(v7959)
  t692 = extract<63:56>(v8000)
  t693 = extract<55:48>(v8000)
  t694 = extract<47:40>(v8000)
  t695 = extract<39:32>(v8000)
  t696 = extract<31:24>(v8000)
  t697 = extract<23:16>(v8000)
  t698 = extract<15:8>(v8000)
  t699 = extract<63:56>(v8108)
  t700 = extract<55:48>(v8108)
  t701 = extract<47:40>(v8108)
  t702 = extract<39:32>(v8108)
  t703 = extract<31:24>(v8108)
  t704 = extract<23:16>(v8108)
  t705 = extract<15:8>(v8108)
  t706 = (((((v7240 == 0) ? 0x1 : 0x0) | (((v7044 == 1) ? 0x1 : 0x0) & ((v7221 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7202)) - 0x1)
  t707 = zext<?>(v8470)
  t708 = extract<63:56>(v8504)
  t709 = extract<55:48>(v8504)
  t710 = extract<47:40>(v8504)
  t711 = extract<39:32>(v8504)
  t712 = extract<31:24>(v8504)
  t713 = extract<23:16>(v8504)
  t714 = extract<15:8>(v8504)
  t715 = extract<63:56>(v8541)
  t716 = extract<55:48>(v8541)
  t717 = extract<47:40>(v8541)
  t718 = extract<39:32>(v8541)
  t719 = extract<31:24>(v8541)
  t720 = extract<23:16>(v8541)
  t721 = extract<15:8>(v8541)
  t722 = extract<63:56>(v8576)
  t723 = extract<55:48>(v8576)
  t724 = extract<47:40>(v8576)
  t725 = extract<39:32>(v8576)
  t726 = extract<31:24>(v8576)
  t727 = extract<23:16>(v8576)
  t728 = extract<15:8>(v8576)
  t729 = extract<63:56>(v8603)
  t730 = extract<55:48>(v8603)
  t731 = extract<47:40>(v8603)
  t732 = extract<39:32>(v8603)
  t733 = extract<31:24>(v8603)
  t734 = extract<23:16>(v8603)
  t735 = extract<15:8>(v8603)
  t736 = extract<63:56>(v8670)
  t737 = extract<55:48>(v8670)
  t738 = extract<47:40>(v8670)
  t739 = extract<39:32>(v8670)
  t740 = extract<31:24>(v8670)
  t741 = extract<23:16>(v8670)
  t742 = extract<15:8>(v8670)
  t743 = extract<63:56>(v8759)
  t744 = extract<55:48>(v8759)
  t745 = extract<47:40>(v8759)
  t746 = extract<39:32>(v8759)
  t747 = extract<31:24>(v8759)
  t748 = extract<23:16>(v8759)
  t749 = extract<15:8>(v8759)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a794b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426a72a8: mov rbp, rsp
    rbp = v2783;

    // 0x1426a72b2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1426a72bd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1426a72c6: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1426a72d8: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x1426a7301: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1426a7310: mov rdi, rcx
    rdi = v2889;

    // 0x1426a7316: mov rax, rdi
    rax = v2893;

    // 0x1426a7329: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1426a7332: imul rsi, r11
    rsi = v2913;

    // 0x1426a733c: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x1426a734b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1426a7353: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1426a7362: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1426a7371: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1426a7380: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1426a738f: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1426a739e: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1426a73ad: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1426a73bc: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1426a73cb: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1426a7409: imul rsi, r11
    rsi = v3120;

    // 0x1426a7443: mov rbx, rax
    rbx = v2967;

    // 0x1426a7494: sub r10, rdi
    r10 = v3288;

    // 0x1426a74aa: add rdx, rdi
    rdx = v3322;

    // 0x1426a74b1: add rdx, rbx
    rdx = v3330;

    // 0x1426a74d9: mov rdx, rax
    rdx = v2967;

    // 0x1426a7500: mov rbx, r12
    rbx = v3433;

    // 0x1426a750a: mov rbx, rax
    rbx = v2967;

    // 0x1426a7537: or r10, r14
    r10 = v3495;

    // 0x1426a753d: imul rcx, r11
    rcx = v3509;

    // 0x1426a756d: or r10, rcx
    r10 = v3605;

    // 0x1426a75a4: sub rdx, rcx
    rdx = v3667;

    // 0x1426a75c4: add r10, rcx
    r10 = v3612;

    // 0x1426a75c7: sub rdx, rcx
    rdx = v3702;

    // 0x1426a75ca: mov r12, qword ptr [rbp - 0x20]
    r12 = v3163;

    // 0x1426a75d2: add r10, rsi
    r10 = v3710;

    // 0x1426a75dc: sub rdx, rsi
    rdx = v3718;

    // 0x1426a75ec: mov r10, rax
    r10 = v3761;

    // 0x1426a75ef: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2982;

    // 0x1426a75f6: mov rsi, r8
    rsi = v3771;

    // 0x1426a7607: mov rax, rsi
    rax = v3775;

    // 0x1426a760d: mov rcx, rax
    rcx = v3786;

    // 0x1426a763d: mov rbx, r13
    rbx = v3261;

    // 0x1426a765c: add rax, rcx
    rax = v3791;

    // 0x1426a7675: mov rdi, rcx
    rdi = v3916;

    // 0x1426a7678: sub rcx, r10
    rcx = v3916;

    // 0x1426a767e: mov r8, rax
    r8 = v3883;

    // 0x1426a7692: mov r10, rax
    r10 = v3883;

    // 0x1426a76c9: mov rdx, r8
    rdx = v4053;

    // 0x1426a76d0: mov rax, qword ptr [rbp - 0xc8]
    rax = v2887;

    // 0x1426a76eb: imul rax, r11
    rax = v4087;

    // 0x1426a76f9: mov r13, r9
    r13 = v2857;

    // 0x1426a7726: sub rdx, rdi
    rdx = v4145;

    // 0x1426a7739: add rax, rdi
    rax = v4175;

    // 0x1426a774d: add rcx, rsi
    rcx = v4193;

    // 0x1426a7761: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3021;

    // 0x1426a7768: mov rsi, rbx
    rsi = v4226;

    // 0x1426a776b: xor rsi, rax
    rsi = t1;

    // 0x1426a776e: imul rsi, rax
    rsi = t2;

    // 0x1426a7772: mov rcx, rsi
    rcx = v4237;

    // 0x1426a7775: shr rcx, 0x3c
    rcx = t3;

    // 0x1426a7779: mov rdx, rsi
    rdx = v4237;

    // 0x1426a777c: shr rdx, 0x20
    rdx = t4;

    // 0x1426a7780: shr rdx, cl
    rdx = t5;

    // 0x1426a778d: mov r10, rbx
    r10 = v4226;

    // 0x1426a7790: xor r10, rdi
    r10 = t6;

    // 0x1426a7793: imul r10, rdi
    r10 = t7;

    // 0x1426a7797: mov rcx, r10
    rcx = v4277;

    // 0x1426a779a: shr rcx, 0x3c
    rcx = t8;

    // 0x1426a779e: mov r8, r10
    r8 = v4277;

    // 0x1426a77a1: shr r8, 0x20
    r8 = t9;

    // 0x1426a77a5: shr r8, cl
    r8 = t10;

    // 0x1426a77a8: xor rdx, rsi
    rdx = t11;

    // 0x1426a77ab: imul rdx, rax
    rdx = t12;

    // 0x1426a77af: xor r8, r10
    r8 = t13;

    // 0x1426a77b2: imul r8, rdi
    r8 = t14;

    // 0x1426a77c0: mov rdi, rbx
    rdi = v4226;

    // 0x1426a77c3: xor rdi, rsi
    rdi = t15;

    // 0x1426a77c6: imul rdi, rsi
    rdi = t16;

    // 0x1426a77ca: mov rcx, rdi
    rcx = v4339;

    // 0x1426a77cd: shr rcx, 0x3c
    rcx = t17;

    // 0x1426a77d1: mov rax, rdi
    rax = v4339;

    // 0x1426a77d4: shr rax, 0x20
    rax = t18;

    // 0x1426a77d8: shr rax, cl
    rax = t19;

    // 0x1426a77db: xor rax, rdi
    rax = t20;

    // 0x1426a77de: imul rax, rsi
    rax = t21;

    // 0x1426a77e2: xor rax, rdx
    rax = t22;

    // 0x1426a77ef: mov rdi, rbx
    rdi = v4226;

    // 0x1426a77f2: xor rdi, rsi
    rdi = t23;

    // 0x1426a77f5: imul rdi, rsi
    rdi = t24;

    // 0x1426a77f9: mov rcx, rdi
    rcx = v4397;

    // 0x1426a77fc: shr rcx, 0x3c
    rcx = t25;

    // 0x1426a7800: mov r10, rdi
    r10 = v4397;

    // 0x1426a7803: shr r10, 0x20
    r10 = t26;

    // 0x1426a7807: shr r10, cl
    r10 = t27;

    // 0x1426a7814: xor rcx, rax
    rcx = t28;

    // 0x1426a7817: xor r10, rdi
    r10 = t29;

    // 0x1426a781a: imul r10, rsi
    r10 = t30;

    // 0x1426a781e: xor r10, rdx
    r10 = t31;

    // 0x1426a782b: xor rdi, r10
    rdi = t32;

    // 0x1426a782e: xor r8, rdx
    r8 = t33;

    // 0x1426a7842: add rax, r8
    rax = t34;

    // 0x1426a7847: or rdi, rcx
    rdi = t35;

    // 0x1426a784a: sete sil
    rsi = t36;

    // 0x1426a7858: mov r10, rbx
    r10 = v4226;

    // 0x1426a785b: xor r10, rdi
    r10 = t37;

    // 0x1426a785e: imul r10, rdi
    r10 = t38;

    // 0x1426a7862: mov rcx, r10
    rcx = v4517;

    // 0x1426a7865: shr rcx, 0x3c
    rcx = t39;

    // 0x1426a7869: mov rbx, r10
    rbx = v4517;

    // 0x1426a786c: shr rbx, 0x20
    rbx = t40;

    // 0x1426a7870: shr rbx, cl
    rbx = t41;

    // 0x1426a7873: xor rbx, r10
    rbx = t42;

    // 0x1426a7876: imul rbx, rdi
    rbx = t43;

    // 0x1426a787a: xor rbx, rdx
    rbx = t44;

    // 0x1426a7890: sete r9b
    r9 = t45;

    // 0x1426a7894: and r9d, esi
    r9 = t46;

    // 0x1426a78a8: mov r15, qword ptr [rbp - 0x30]
    r15 = v2844;

    // 0x1426a78ac: mov rdi, r15
    rdi = v4599;

    // 0x1426a78b6: mov rcx, rdi
    rcx = v4610;

    // 0x1426a78bd: mov rdx, rdi
    rdx = v4610;

    // 0x1426a78d1: mov rbx, r15
    rbx = v4599;

    // 0x1426a78db: mov rcx, rbx
    rcx = v4650;

    // 0x1426a78e2: mov r14, rbx
    r14 = v4650;

    // 0x1426a7914: mov r10, r15
    r10 = v4599;

    // 0x1426a791e: mov rcx, r10
    rcx = v4728;

    // 0x1426a7925: mov rbx, r10
    rbx = v4728;

    // 0x1426a7950: mov rbx, r15
    rbx = v4599;

    // 0x1426a795a: mov rcx, rbx
    rcx = v4795;

    // 0x1426a7961: mov r14, rbx
    r14 = v4795;

    // 0x1426a7985: imul rax, r9
    rax = t47;

    // 0x1426a799d: sub rdi, rax
    rdi = t48;

    // 0x1426a79a0: imul rdi, rsi
    rdi = v4884;

    // 0x1426a79b2: mov r9, rcx
    r9 = v4907;

    // 0x1426a79c3: mov r10, r15
    r10 = v4599;

    // 0x1426a79cd: mov rcx, r10
    rcx = v4938;

    // 0x1426a79d4: mov r8, r10
    r8 = v4938;

    // 0x1426a79ef: add rdi, rax
    rdi = t49;

    // 0x1426a79f2: mov rcx, r8
    rcx = v4978;

    // 0x1426a79f5: sub rcx, rdi
    rcx = t50;

    // 0x1426a7a02: add rax, rcx
    rax = t51;

    // 0x1426a7a0f: mov r8, qword ptr [rbp - 0x88]
    r8 = v3060;

    // 0x1426a7a16: mov r10, r8
    r10 = v5026;

    // 0x1426a7a19: xor r10, rdx
    r10 = t52;

    // 0x1426a7a1c: imul r10, rdx
    r10 = t53;

    // 0x1426a7a20: mov rcx, r10
    rcx = v5037;

    // 0x1426a7a23: shr rcx, 0x3c
    rcx = t54;

    // 0x1426a7a27: mov rsi, r10
    rsi = v5037;

    // 0x1426a7a2a: shr rsi, 0x20
    rsi = t55;

    // 0x1426a7a2e: shr rsi, cl
    rsi = t56;

    // 0x1426a7a35: add rax, rdi
    rax = v4996;

    // 0x1426a7a38: xor rsi, r10
    rsi = t57;

    // 0x1426a7a3b: imul rsi, rdx
    rsi = t58;

    // 0x1426a7a49: mov r10, r8
    r10 = v5026;

    // 0x1426a7a4c: xor r10, rdi
    r10 = t59;

    // 0x1426a7a4f: imul r10, rdi
    r10 = t60;

    // 0x1426a7a53: mov rcx, r10
    rcx = v5100;

    // 0x1426a7a56: shr rcx, 0x3c
    rcx = t61;

    // 0x1426a7a5a: mov rdx, r10
    rdx = v5100;

    // 0x1426a7a5d: shr rdx, 0x20
    rdx = t62;

    // 0x1426a7a61: shr rdx, cl
    rdx = t63;

    // 0x1426a7a64: xor rdx, r10
    rdx = t64;

    // 0x1426a7a67: imul rdx, rdi
    rdx = t65;

    // 0x1426a7a6b: xor rdx, rsi
    rdx = t66;

    // 0x1426a7a78: mov r10, r8
    r10 = v5026;

    // 0x1426a7a7b: xor r10, rdi
    r10 = t67;

    // 0x1426a7a7e: imul r10, rdi
    r10 = t68;

    // 0x1426a7a82: mov rcx, r10
    rcx = v5158;

    // 0x1426a7a85: shr rcx, 0x3c
    rcx = t69;

    // 0x1426a7a89: mov r11, r10
    r11 = v5158;

    // 0x1426a7a8c: shr r11, 0x20
    r11 = t70;

    // 0x1426a7a90: shr r11, cl
    r11 = t71;

    // 0x1426a7a9d: xor rcx, rdx
    rcx = t72;

    // 0x1426a7aa0: mov r9, rcx
    r9 = v5189;

    // 0x1426a7aaa: xor r11, r10
    r11 = t73;

    // 0x1426a7aad: imul r11, rdi
    r11 = t74;

    // 0x1426a7ab1: xor r11, rsi
    r11 = t75;

    // 0x1426a7abe: xor r10, r11
    r10 = t76;

    // 0x1426a7acb: mov rdi, r12
    rdi = v3726;

    // 0x1426a7adb: sub rdx, rax
    rdx = t77;

    // 0x1426a7ae9: mov rcx, r9
    rcx = v5196;

    // 0x1426a7aec: or rcx, r10
    rcx = t78;

    // 0x1426a7aef: sete bl
    rbx = t79;

    // 0x1426a7aff: mov r9, r8
    r9 = v5026;

    // 0x1426a7b02: xor r8, rdi
    r8 = t80;

    // 0x1426a7b05: imul r8, rdi
    r8 = t81;

    // 0x1426a7b09: mov rcx, r8
    rcx = v5314;

    // 0x1426a7b0c: shr rcx, 0x3c
    rcx = t82;

    // 0x1426a7b10: mov r10, r8
    r10 = v5314;

    // 0x1426a7b13: shr r10, 0x20
    r10 = t83;

    // 0x1426a7b17: shr r10, cl
    r10 = t84;

    // 0x1426a7b1a: xor r10, r8
    r10 = t85;

    // 0x1426a7b1d: imul r10, rdi
    r10 = t86;

    // 0x1426a7b21: xor r10, rsi
    r10 = t87;

    // 0x1426a7b31: xor rdi, r10
    rdi = t88;

    // 0x1426a7b3b: sete r12b
    r12 = t89;

    // 0x1426a7b49: mov r8, r9
    r8 = v5305;

    // 0x1426a7b4c: xor r8, rdi
    r8 = t90;

    // 0x1426a7b4f: imul r8, rdi
    r8 = t91;

    // 0x1426a7b53: mov rcx, r8
    rcx = v5401;

    // 0x1426a7b56: shr rcx, 0x3c
    rcx = t92;

    // 0x1426a7b5a: mov r10, r8
    r10 = v5401;

    // 0x1426a7b5d: shr r10, 0x20
    r10 = t93;

    // 0x1426a7b61: shr r10, cl
    r10 = t94;

    // 0x1426a7b6a: xor r10, r8
    r10 = t95;

    // 0x1426a7b6d: imul r10, rdi
    r10 = t96;

    // 0x1426a7b71: xor r10, rsi
    r10 = t97;

    // 0x1426a7b74: sub r10, rax
    r10 = t98;

    // 0x1426a7b77: sub r10, rdx
    r10 = v5457;

    // 0x1426a7b84: add rsi, r10
    rsi = t99;

    // 0x1426a7b91: mov r10, r15
    r10 = v4599;

    // 0x1426a7b9b: mov rcx, r10
    rcx = v5494;

    // 0x1426a7ba2: mov r8, r10
    r8 = v5494;

    // 0x1426a7bb6: mov rbx, r15
    rbx = v4599;

    // 0x1426a7bc0: mov rcx, rbx
    rcx = v5534;

    // 0x1426a7bc7: mov r14, rbx
    r14 = v5534;

    // 0x1426a7bf9: mov r11, r15
    r11 = v4599;

    // 0x1426a7c03: mov rcx, r11
    rcx = v5612;

    // 0x1426a7c0a: mov rbx, r11
    rbx = v5612;

    // 0x1426a7c35: mov rbx, r15
    rbx = v4599;

    // 0x1426a7c3f: mov rcx, rbx
    rcx = v5679;

    // 0x1426a7c46: mov r14, rbx
    r14 = v5679;

    // 0x1426a7c72: mov r14, qword ptr [rbp - 0x28]
    r14 = v3261;

    // 0x1426a7c80: add rdi, rax
    rdi = v5070;

    // 0x1426a7c8d: sub r10, rdi
    r10 = t100;

    // 0x1426a7caa: mov r9, rcx
    r9 = v5816;

    // 0x1426a7cbe: mov rcx, r15
    rcx = v5834;

    // 0x1426a7cc5: mov r14, r15
    r14 = v5834;

    // 0x1426a7ce0: mov rcx, r14
    rcx = v5874;

    // 0x1426a7ce3: sub rcx, rax
    rcx = t101;

    // 0x1426a7ce6: sub rcx, rdx
    rcx = v5894;

    // 0x1426a7ce9: sub rcx, rsi
    rcx = v5902;

    // 0x1426a7cec: sub rcx, r10
    rcx = v5910;

    // 0x1426a7cf9: add rax, rcx
    rax = t102;

    // 0x1426a7cfc: add rdi, qword ptr [rbp - 0xd0]
    rdi = t103;

    // 0x1426a7d03: add rdi, r10
    rdi = v5936;

    // 0x1426a7d10: add rcx, rdi
    rcx = t104;

    // 0x1426a7d17: add rcx, rax
    rcx = v5954;

    // 0x1426a7d2b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3088;

    // 0x1426a7d35: mov r14, qword ptr [rbp - 8]
    r14 = v2818;

    // 0x1426a7d39: sub r14, rax
    r14 = v6022;

    // 0x1426a7d3c: mov rcx, r14
    rcx = v6024;

    // 0x1426a7d3f: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t105;

    // 0x1426a7d47: add rax, rcx
    rax = v6034;

    // 0x1426a7d57: sub rdx, rax
    rdx = t106;

    // 0x1426a7d64: add rsi, rdx
    rsi = t107;

    // 0x1426a7d67: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4864;

    // 0x1426a7d6b: imul rsi, rdx
    rsi = v6065;

    // 0x1426a7d6f: add rax, rsi
    rax = t108;

    // 0x1426a7d72: add rsi, rcx
    rsi = t109;

    // 0x1426a7d75: sub r14, rsi
    r14 = t110;

    // 0x1426a7d78: mov rdx, r14
    rdx = v6095;

    // 0x1426a7d80: add rax, rdx
    rax = v6079;

    // 0x1426a7d83: mov r11, qword ptr [rbp - 0x90]
    r11 = v3352;

    // 0x1426a7d8a: mov rcx, r11
    rcx = v6117;

    // 0x1426a7d8d: sub rcx, rax
    rcx = t111;

    // 0x1426a7d90: mov r13, qword ptr [rbp - 0x78]
    r13 = v5268;

    // 0x1426a7d98: add rdx, rcx
    rdx = v6131;

    // 0x1426a7d9b: sub r14, rdx
    r14 = v6095;

    // 0x1426a7da8: mov rsi, r11
    rsi = v6117;

    // 0x1426a7db7: add rdi, rdi
    rdi = v6164;

    // 0x1426a7dc7: add rdi, r11
    rdi = v6117;

    // 0x1426a7dd8: lea rdx, [rax + rcx]
    rdx = v6109;

    // 0x1426a7ddc: add rdx, r14
    rdx = v6223;

    // 0x1426a7ddf: mov r8, r11
    r8 = v6117;

    // 0x1426a7e22: sub r8, rax
    r8 = t112;

    // 0x1426a7e25: sub rsi, rax
    rsi = t113;

    // 0x1426a7e28: sub r8, rcx
    r8 = v6332;

    // 0x1426a7e2b: sub rsi, rcx
    rsi = v6340;

    // 0x1426a7e2e: sub r8, r14
    r8 = v6348;

    // 0x1426a7e31: sub rsi, r14
    rsi = v6356;

    // 0x1426a7e34: mov r11, qword ptr [rbp - 0x20]
    r11 = v5788;

    // 0x1426a7e3c: add rdx, r8
    rdx = v6225;

    // 0x1426a7e3f: sub rsi, r8
    rsi = v6372;

    // 0x1426a7e42: mov r14, r9
    r14 = v5823;

    // 0x1426a7e50: add rsi, rdx
    rsi = v6386;

    // 0x1426a7e5a: mov r10, qword ptr [rbp - 0x98]
    r10 = v2954;

    // 0x1426a7e61: mov eax, r10d
    rax = t114;

    // 0x1426a7e64: and eax, 0x630c39f
    rax = t115;

    // 0x1426a7e69: add eax, eax
    rax = t116;

    // 0x1426a7e70: lea edi, [r10 + rdx]
    rdi = t117;

    // 0x1426a7e79: and edi, ecx
    rdi = t118;

    // 0x1426a7e7b: neg eax
    rax = t119;

    // 0x1426a7e7d: lea r9d, [r10 + rax]
    r9 = t120;

    // 0x1426a7e81: add r9d, 0xe30c39f
    r9 = t121;

    // 0x1426a7e88: and r9d, ecx
    r9 = t122;

    // 0x1426a7e91: mov rsi, r10
    rsi = v6438;

    // 0x1426a7e94: shr rsi, 0x1c
    rsi = t123;

    // 0x1426a7e98: mov rcx, r10
    rcx = v6438;

    // 0x1426a7e9b: shr rcx, 0x1b
    rcx = t124;

    // 0x1426a7e9f: and ecx, 0x130609f
    rcx = t125;

    // 0x1426a7ea9: setb al
    rax = t126;

    // 0x1426a7eb1: seta dl
    rdx = t127;

    // 0x1426a7eb4: add esi, eax
    rsi = t128;

    // 0x1426a7ebc: lea r8d, [rsi + r15]
    r8 = t129;

    // 0x1426a7ec0: mov edi, r8d
    rdi = t129;

    // 0x1426a7ec3: sub r8d, ecx
    r8 = t130;

    // 0x1426a7ec6: sub r8d, edx
    r8 = t131;

    // 0x1426a7ec9: mov ebx, r8d
    rbx = t131;

    // 0x1426a7ecc: shl r8, 0x1c
    r8 = t132;

    // 0x1426a7ed0: or r9, r8
    r9 = t133;

    // 0x1426a7ed3: and edi, r12d
    rdi = t134;

    // 0x1426a7ed6: and ebx, r12d
    rbx = t135;

    // 0x1426a7ed9: mov r12, r10
    r12 = v6438;

    // 0x1426a7edc: shr r12, 0x38
    r12 = t136;

    // 0x1426a7ee0: shr r10, 0x37
    r10 = t137;

    // 0x1426a7ee4: and r10b, 0x47
    r10 = t138;

    // 0x1426a7eeb: setb r15b
    r15 = t139;

    // 0x1426a7ef5: sete sil
    rsi = t140;

    // 0x1426a7ef9: and al, sil
    rax = t141;

    // 0x1426a7efc: or al, r15b
    rax = t142;

    // 0x1426a7eff: add ecx, edx
    rcx = t143;

    // 0x1426a7f01: sete cl
    rcx = t144;

    // 0x1426a7f04: and dl, cl
    rdx = t145;

    // 0x1426a7f08: seta cl
    rcx = t146;

    // 0x1426a7f0b: or cl, dl
    rcx = t147;

    // 0x1426a7f0d: add cl, r10b
    rcx = t148;

    // 0x1426a7f10: add al, r12b
    rax = t149;

    // 0x1426a7f13: sub al, cl
    rax = t150;

    // 0x1426a7f15: add al, 0x23
    rax = t151;

    // 0x1426a7f17: movzx eax, al
    rax = t152;

    // 0x1426a7f1a: shl rax, 0x38
    rax = t153;

    // 0x1426a7f28: and r9, rcx
    r9 = t154;

    // 0x1426a7f2b: or r9, rax
    r9 = t155;

    // 0x1426a7f33: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3034;

    // 0x1426a7f3a: lea esi, [r15 + rax]
    rsi = t156;

    // 0x1426a7f3e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3073;

    // 0x1426a7f44: or edx, esi
    rdx = t157;

    // 0x1426a7f46: lea ecx, [r15 + rdi]
    rcx = t158;

    // 0x1426a7f4a: add ecx, 0xffff001
    rcx = t159;

    // 0x1426a7f50: mov r8d, ecx
    r8 = t159;

    // 0x1426a7f53: sub ecx, edx
    rcx = t160;

    // 0x1426a7f55: or r14, r11
    r14 = v6380;

    // 0x1426a7f5c: or r13, qword ptr [rbp - 0x48]
    r13 = v4864;

    // 0x1426a7f60: or r13, qword ptr [rbp - 0x58]
    r13 = v6842;

    // 0x1426a7f64: or r13, r14
    r13 = v6849;

    // 0x1426a7f67: or r13, qword ptr [rbp - 0x70]
    r13 = v6856;

    // 0x1426a7f6f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2831;

    // 0x1426a7f7a: sub rdx, r9
    rdx = t161;

    // 0x1426a7f7d: imul rdx, r13
    rdx = v6894;

    // 0x1426a7f81: add rdx, r9
    rdx = t162;

    // 0x1426a7f88: mov r14, r15
    r14 = v6784;

    // 0x1426a7f8b: mov ebx, r14d
    rbx = t163;

    // 0x1426a7f93: and ebx, edx
    rbx = t164;

    // 0x1426a7f98: mov r9, rsi
    r9 = v6787;

    // 0x1426a7f9b: and r9d, edx
    r9 = t165;

    // 0x1426a7fa5: and r8d, edx
    r8 = t166;

    // 0x1426a7fa8: and ecx, edx
    rcx = t167;

    // 0x1426a7fb0: mov rdx, rdi
    rdx = v6789;

    // 0x1426a7fb7: mov rsi, r15
    rsi = v6784;

    // 0x1426a7fba: shr rsi, 0x1c
    rsi = t168;

    // 0x1426a7fbe: mov ebx, esi
    rbx = t169;

    // 0x1426a7fc0: mov r10, rsi
    r10 = v6997;

    // 0x1426a7fca: and ebx, r11d
    rbx = t170;

    // 0x1426a7fd5: setb sil
    rsi = t171;

    // 0x1426a7fdf: seta r12b
    r12 = t172;

    // 0x1426a7fe3: add r10d, esi
    r10 = t173;

    // 0x1426a7fe6: lea eax, [r10 + r11]
    rax = t174;

    // 0x1426a7ff1: mov ebx, eax
    rbx = t174;

    // 0x1426a7ff3: and ebx, r11d
    rbx = t175;

    // 0x1426a7ff6: or eax, edx
    rax = t176;

    // 0x1426a7ffe: seta r13b
    r13 = t177;

    // 0x1426a8002: lea r9d, [r12 + r11]
    r9 = t178;

    // 0x1426a8006: add r9d, r10d
    r9 = t179;

    // 0x1426a8009: add r9d, edx
    r9 = t180;

    // 0x1426a800c: mov r8d, r9d
    r8 = t180;

    // 0x1426a800f: sub r9d, eax
    r9 = t181;

    // 0x1426a8012: sub r9d, r13d
    r9 = t182;

    // 0x1426a8015: mov r11d, r9d
    r11 = t182;

    // 0x1426a8018: shl r9, 0x1c
    r9 = t183;

    // 0x1426a801c: or rcx, r9
    rcx = t184;

    // 0x1426a8025: and r8d, r9d
    r8 = t185;

    // 0x1426a8028: and r11d, r9d
    r11 = t186;

    // 0x1426a802b: shr r14, 0x38
    r14 = t187;

    // 0x1426a803a: sete r10b
    r10 = t188;

    // 0x1426a803e: and sil, r10b
    rsi = t189;

    // 0x1426a804a: setne r9b
    r9 = t190;

    // 0x1426a804e: or r9b, sil
    r9 = t191;

    // 0x1426a8054: seta sil
    rsi = t192;

    // 0x1426a8058: add edx, r12d
    rdx = t193;

    // 0x1426a8061: sete dl
    rdx = t194;

    // 0x1426a8064: and r12b, dl
    r12 = t195;

    // 0x1426a8067: or r12b, sil
    r12 = t196;

    // 0x1426a806a: add r9b, r14b
    r9 = t197;

    // 0x1426a806d: mov r15, r14
    r15 = v7202;

    // 0x1426a8077: dec r9b
    r9 = t198;

    // 0x1426a807a: mov edx, r9d
    rdx = t199;

    // 0x1426a8081: or dl, dil
    rdx = t200;

    // 0x1426a8087: seta bl
    rbx = t201;

    // 0x1426a808a: add eax, r13d
    rax = t202;

    // 0x1426a808d: neg eax
    rax = t203;

    // 0x1426a8094: sete al
    rax = t204;

    // 0x1426a8097: add dil, r9b
    rdi = t205;

    // 0x1426a809a: add dil, r12b
    rdi = t206;

    // 0x1426a809d: and r13b, al
    r13 = t207;

    // 0x1426a80a0: or r13b, bl
    r13 = t208;

    // 0x1426a80a3: add r13b, dl
    r13 = t209;

    // 0x1426a80a6: sub dil, r13b
    rdi = t210;

    // 0x1426a80a9: movzx eax, dil
    rax = t211;

    // 0x1426a80ad: shl rax, 0x38
    rax = t212;

    // 0x1426a80bb: and rcx, rdx
    rcx = t213;

    // 0x1426a80be: or rcx, rax
    rcx = t214;

    // 0x1426a80c1: mov rax, qword ptr [rbp - 0x18]
    rax = v2921;

    // 0x1426a80c5: sub rax, rcx
    rax = t215;

    // 0x1426a80c8: imul rax, qword ptr [rbp - 8]
    rax = v7447;

    // 0x1426a80cd: add rax, rcx
    rax = t216;

    // 0x1426a80d4: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5370;

    // 0x1426a80db: or rcx, qword ptr [rbp - 0x118]
    rcx = t217;

    // 0x1426a80e2: mov rax, qword ptr [rbp - 0x50]
    rax = v4101;

    // 0x1426a80ed: or rcx, qword ptr [rbp - 0x120]
    rcx = t218;

    // 0x1426a80f4: setne cl
    rcx = t219;

    // 0x1426a80f7: or cl, dl
    rcx = t220;

    // 0x1426a80f9: and cl, al
    rcx = t221;

    // 0x1426a80fb: movzx ecx, cl
    rcx = t222;

    // 0x1426a80fe: or rcx, qword ptr [rbp - 0x80]
    rcx = v7525;

    // 0x1426a8110: imul rax, rcx
    rax = t223;

    // 0x1426a811e: add r12, rax
    r12 = t224;

    // 0x1426a8121: imul r12, qword ptr [rbp - 0x98]
    r12 = t225;

    // 0x1426a8129: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3088;

    // 0x1426a8132: mov rax, qword ptr [rbp - 0xa8]
    rax = v3034;

    // 0x1426a8139: or ecx, eax
    rcx = t226;

    // 0x1426a813b: add eax, edx
    rax = t227;

    // 0x1426a813d: mov edi, eax
    rdi = t227;

    // 0x1426a8146: and edi, ecx
    rdi = t228;

    // 0x1426a814f: mov rsi, rdx
    rsi = v7565;

    // 0x1426a8152: mov r13, rdx
    r13 = v7565;

    // 0x1426a8159: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6997;

    // 0x1426a8160: lea r8d, [rsi + r14]
    r8 = t229;

    // 0x1426a8164: or r14d, esi
    r14 = t230;

    // 0x1426a816c: seta cl
    rcx = t231;

    // 0x1426a8173: seta dl
    rdx = t232;

    // 0x1426a8176: add r8d, ecx
    r8 = t233;

    // 0x1426a8179: mov edi, r8d
    rdi = t233;

    // 0x1426a817c: and edi, ebx
    rdi = t234;

    // 0x1426a817e: sub r8d, r14d
    r8 = t235;

    // 0x1426a8181: sub r8d, edx
    r8 = t236;

    // 0x1426a8184: and ebx, r8d
    rbx = t237;

    // 0x1426a8187: shl r8, 0x1c
    r8 = t238;

    // 0x1426a818b: or rax, r8
    rax = v7720;

    // 0x1426a8195: or r8b, r15b
    r8 = t239;

    // 0x1426a819b: seta r10b
    r10 = t240;

    // 0x1426a819f: mov r11, qword ptr [rbp - 0x148]
    r11 = v3732;

    // 0x1426a81a6: mov r9, qword ptr [rbp - 0x140]
    r9 = v3859;

    // 0x1426a81ad: mov r15, qword ptr [rbp - 0x130]
    r15 = v4205;

    // 0x1426a81b8: add esi, ecx
    rsi = t241;

    // 0x1426a81c0: sete sil
    rsi = t242;

    // 0x1426a81c4: and cl, sil
    rcx = t243;

    // 0x1426a81c7: or cl, r10b
    rcx = t244;

    // 0x1426a81cc: mov rsi, qword ptr [rbp - 0x158]
    rsi = v2673;

    // 0x1426a81d3: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5966;

    // 0x1426a81da: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6419;

    // 0x1426a81e5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6906;

    // 0x1426a81ed: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7459;

    // 0x1426a81fc: mov r12, rsi
    r12 = v7817;

    // 0x1426a81ff: seta sil
    rsi = t245;

    // 0x1426a8203: add r14d, edx
    r14 = t246;

    // 0x1426a8206: neg r14d
    r14 = t247;

    // 0x1426a8210: sete dil
    rdi = t248;

    // 0x1426a8214: add r13b, byte ptr [rbp - 0xd8]
    r13 = t249;

    // 0x1426a821b: add r13b, cl
    r13 = t250;

    // 0x1426a821e: and dl, dil
    rdx = t251;

    // 0x1426a8221: or dl, sil
    rdx = t252;

    // 0x1426a8224: add dl, r8b
    rdx = t253;

    // 0x1426a8227: sub r13b, dl
    r13 = t254;

    // 0x1426a822a: movzx ecx, r13b
    rcx = t255;

    // 0x1426a822e: shl rcx, 0x38
    rcx = t256;

    // 0x1426a823c: and rax, rdx
    rax = t257;

    // 0x1426a823f: or rax, rcx
    rax = t258;

    // 0x1426a8242: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2969;

    // 0x1426a8249: sub rcx, rax
    rcx = t259;

    // 0x1426a824c: imul rcx, qword ptr [rbp - 8]
    rcx = v7988;

    // 0x1426a8251: add rcx, rax
    rcx = t260;

    // 0x1426a827b: mov rax, qword ptr [rbp - 0x60]
    rax = v4053;

    // 0x1426a8282: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4864;

    // 0x1426a8286: imul rax, rdx
    rax = v8051;

    // 0x1426a828e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3060;

    // 0x1426a8295: mov r13, qword ptr [rbp - 0x90]
    r13 = v3352;

    // 0x1426a829c: sub rbx, r13
    rbx = v8076;

    // 0x1426a82a9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4579;

    // 0x1426a82b0: imul r11, rsi
    r11 = t261;

    // 0x1426a82be: add rdi, r11
    rdi = t262;

    // 0x1426a82c1: mov rax, rdx
    rax = v8059;

    // 0x1426a82c4: imul rdi, rdx
    rdi = v8098;

    // 0x1426a82c8: mov r9, rdi
    r9 = v8108;

    // 0x1426a82cf: or rax, rsi
    rax = t263;

    // 0x1426a82d2: mov r10, qword ptr [rbp - 0x58]
    r10 = v4907;

    // 0x1426a82d6: or rax, r10
    rax = v8125;

    // 0x1426a82d9: imul rax, rbx
    rax = t264;

    // 0x1426a82dd: add r13, rax
    r13 = v8141;

    // 0x1426a82e0: mov r8, qword ptr [rbp - 0x30]
    r8 = v2844;

    // 0x1426a82e4: sub r8, r13
    r8 = t265;

    // 0x1426a82e7: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5268;

    // 0x1426a82f3: add rax, r8
    rax = v8141;

    // 0x1426a82f6: sub rbx, rax
    rbx = t266;

    // 0x1426a82f9: mov r8, qword ptr [rbp - 0x70]
    r8 = v5432;

    // 0x1426a830b: imul rsi, r14
    rsi = t267;

    // 0x1426a830f: sub r11, r9
    r11 = t268;

    // 0x1426a8312: add r14, r11
    r14 = t269;

    // 0x1426a8319: sub r11, r14
    r11 = v8208;

    // 0x1426a8326: add r15, r11
    r15 = t270;

    // 0x1426a832d: mov rax, rdi
    rax = v8163;

    // 0x1426a8330: sub r11, r15
    r11 = v8228;

    // 0x1426a833d: add rdx, r11
    rdx = t271;

    // 0x1426a8340: mov rdi, r8
    rdi = v8196;

    // 0x1426a8347: or rdi, rax
    rdi = v8250;

    // 0x1426a8354: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2982;

    // 0x1426a835f: add r9, rcx
    r9 = v8041;

    // 0x1426a8362: add r8, rcx
    r8 = v8041;

    // 0x1426a8365: mov rax, qword ptr [rbp - 0x60]
    rax = v8061;

    // 0x1426a8373: sub r8, r9
    r8 = v8321;

    // 0x1426a838f: sub rcx, r9
    rcx = v8358;

    // 0x1426a8392: sub rcx, r8
    rcx = v8366;

    // 0x1426a83a2: add rax, r9
    rax = v8350;

    // 0x1426a83a5: add rax, r8
    rax = v8392;

    // 0x1426a83b5: mov rax, qword ptr [rbp - 0x80]
    rax = v6824;

    // 0x1426a83bd: add rcx, rdi
    rcx = v8410;

    // 0x1426a83c8: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7079;

    // 0x1426a83cf: shl rcx, 0x1c
    rcx = t272;

    // 0x1426a83d3: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6950;

    // 0x1426a83da: or rdi, rcx
    rdi = t273;

    // 0x1426a83e7: and rdi, rcx
    rdi = t274;

    // 0x1426a83ea: movzx ecx, byte ptr [rbp - 0x38]
    rcx = t275;

    // 0x1426a83ee: shl rcx, 0x38
    rcx = t276;

    // 0x1426a83f2: or rdi, rcx
    rdi = t277;

    // 0x1426a83f5: mov rcx, qword ptr [rbp - 0x168]
    rcx = v2995;

    // 0x1426a83fc: sub rcx, rdi
    rcx = t278;

    // 0x1426a83ff: mov r9, qword ptr [rbp - 8]
    r9 = v6863;

    // 0x1426a8403: imul rcx, r9
    rcx = v8490;

    // 0x1426a8407: add rcx, rdi
    rcx = t279;

    // 0x1426a8412: mov r8, qword ptr [rbp - 0x170]
    r8 = v3008;

    // 0x1426a8419: mov rcx, r8
    rcx = v8523;

    // 0x1426a841c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6775;

    // 0x1426a8423: sub rcx, rdi
    rcx = t280;

    // 0x1426a8426: imul rcx, r9
    rcx = v8529;

    // 0x1426a842a: add rcx, rdi
    rcx = t281;

    // 0x1426a843f: imul rcx, qword ptr [rbp - 0x40]
    rcx = t282;

    // 0x1426a844e: add rdi, rcx
    rdi = t283;

    // 0x1426a8451: imul rdi, qword ptr [rbp - 0xb0]
    rdi = t284;

    // 0x1426a846b: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3047;

    // 0x1426a8472: imul rcx, rdi
    rcx = t285;

    // 0x1426a847a: add rcx, rdi
    rcx = v8593;

    // 0x1426a8485: mov rdi, r8
    rdi = v8523;

    // 0x1426a8488: sub rdi, r13
    rdi = t286;

    // 0x1426a848b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8165;

    // 0x1426a848f: sub rdi, rcx
    rdi = v8624;

    // 0x1426a8492: sub rdi, rbx
    rdi = v8634;

    // 0x1426a8499: add rcx, r13
    rcx = v8145;

    // 0x1426a849c: add rcx, rbx
    rcx = v8654;

    // 0x1426a849f: add rcx, rdi
    rcx = v8662;

    // 0x1426a84aa: mov rax, qword ptr [rbp - 0x150]
    rax = v4462;

    // 0x1426a84b1: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4978;

    // 0x1426a84b8: sub rdi, rax
    rdi = t287;

    // 0x1426a84c5: add rcx, rdi
    rcx = t288;

    // 0x1426a84cc: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2805;

    // 0x1426a84d3: add rax, r8
    rax = t289;

    // 0x1426a84d6: add rax, rcx
    rax = v8717;

    // 0x1426a84e3: sub rcx, rax
    rcx = t290;

    // 0x1426a84f0: add rdi, rax
    rdi = t291;

    // 0x1426a84f3: mov rax, qword ptr [rbp - 0x108]
    rax = v5823;

    // 0x1426a84fe: add rdi, rcx
    rdi = v8745;

    // 0x1426a8525: sub r11, rdx
    r11 = v8252;

    // 0x1426a8532: add rcx, r11
    rcx = t292;

    // 0x1426a853a: sub r11, rcx
    r11 = v8807;

    // 0x1426a8547: add rdi, r11
    rdi = t293;

    // 0x1426a854e: add rsi, qword ptr [rbp - 0xc8]
    rsi = t294;

    // 0x1426a8555: add rsi, qword ptr [rbp - 0x10]
    rsi = t295;

    // 0x1426a8559: add rsi, r14
    rsi = v8859;

    // 0x1426a855c: add rsi, r15
    rsi = v8867;

    // 0x1426a855f: add rsi, rdx
    rsi = v8875;

    // 0x1426a8562: add rsi, rcx
    rsi = v8883;

    // 0x1426a8565: add rsi, rdi
    rsi = v8891;

    // 0x1426a8572: add rax, rsi
    rax = t296;

    // 0x1426a8575: add rax, qword ptr [rbp - 0x28]
    rax = t297;

    // 0x1426a8580: pop rbp
    rbp = v2057;

    // 0x140449450: mov rsp, r12
    rsp = v7882;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7832;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7845;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7858;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7561;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8000;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8424;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8504;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8541;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8576;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8603;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8670;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140449460: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee77 = t305;
    *(uint8_t*)0x7fff001fee76 = t306;
    *(uint8_t*)0x7fff001fee75 = t307;
    *(uint8_t*)0x7fff001fee74 = t308;
    *(uint8_t*)0x7fff001fee73 = t309;
    *(uint8_t*)0x7fff001fee72 = t310;
    *(uint8_t*)0x7fff001fee71 = t311;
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
    *(uint8_t*)0x7fff001fee97 = t312;
    *(uint8_t*)0x7fff001fee96 = t313;
    *(uint8_t*)0x7fff001fee95 = t314;
    *(uint8_t*)0x7fff001fee94 = t315;
    *(uint8_t*)0x7fff001fee93 = t316;
    *(uint8_t*)0x7fff001fee92 = t317;
    *(uint8_t*)0x7fff001fee91 = t318;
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
    *(uint8_t*)0x7fff001feecf = t319;
    *(uint8_t*)0x7fff001feece = t320;
    *(uint8_t*)0x7fff001feecd = t321;
    *(uint8_t*)0x7fff001feecc = t322;
    *(uint8_t*)0x7fff001feecb = t323;
    *(uint8_t*)0x7fff001feeca = t324;
    *(uint8_t*)0x7fff001feec9 = t325;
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
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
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
    *(uint8_t*)0x7fff001fef2f = t333;
    *(uint8_t*)0x7fff001fef2e = t334;
    *(uint8_t*)0x7fff001fef2d = t335;
    *(uint8_t*)0x7fff001fef2c = t336;
    *(uint8_t*)0x7fff001fef2b = t337;
    *(uint8_t*)0x7fff001fef2a = t338;
    *(uint8_t*)0x7fff001fef29 = t339;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t340;
    *(uint8_t*)0x7fff001fef3e = t341;
    *(uint8_t*)0x7fff001fef3d = t342;
    *(uint8_t*)0x7fff001fef3c = t343;
    *(uint8_t*)0x7fff001fef3b = t344;
    *(uint8_t*)0x7fff001fef3a = t345;
    *(uint8_t*)0x7fff001fef39 = t346;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t347;
    *(uint8_t*)0x7fff001fef46 = t348;
    *(uint8_t*)0x7fff001fef45 = t349;
    *(uint8_t*)0x7fff001fef44 = t350;
    *(uint8_t*)0x7fff001fef43 = t351;
    *(uint8_t*)0x7fff001fef42 = t352;
    *(uint8_t*)0x7fff001fef41 = t353;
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
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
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
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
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
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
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

    // 0x1403f01e9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a795c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a796a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400a797f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1426a72a7: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426a72b6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xb3;
    *(uint8_t*)0x7fff001fed66 = 0xf2;
    *(uint8_t*)0x7fff001fed65 = 0x71;
    *(uint8_t*)0x7fff001fed64 = 0x7a;
    *(uint8_t*)0x7fff001fed63 = 0x53;
    *(uint8_t*)0x7fff001fed62 = 0xc2;
    *(uint8_t*)0x7fff001fed61 = 0x9e;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x1426a72c2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t382;
    *(uint8_t*)0x7fff001fee2e = t383;
    *(uint8_t*)0x7fff001fee2d = t384;
    *(uint8_t*)0x7fff001fee2c = t385;
    *(uint8_t*)0x7fff001fee2b = t386;
    *(uint8_t*)0x7fff001fee2a = t387;
    *(uint8_t*)0x7fff001fee29 = t388;
    *(uint64_t*)0x7fff001fee28 = v2818;

    // 0x1426a72cb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x1426a72d4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2844;

    // 0x1426a72fa: cmp r9, rax
    *(bytes<0>*)<sym> = 0x54fc65d05ab8180;

    // 0x1426a732e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t396;
    *(uint8_t*)0x7fff001fee1e = t397;
    *(uint8_t*)0x7fff001fee1d = t398;
    *(uint8_t*)0x7fff001fee1c = t399;
    *(uint8_t*)0x7fff001fee1b = t400;
    *(uint8_t*)0x7fff001fee1a = t401;
    *(uint8_t*)0x7fff001fee19 = t402;
    *(uint64_t*)0x7fff001fee18 = v2921;

    // 0x1426a7344: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t403;
    *(uint8_t*)0x7fff001fed9e = t404;
    *(uint8_t*)0x7fff001fed9d = t405;
    *(uint8_t*)0x7fff001fed9c = t406;
    *(uint8_t*)0x7fff001fed9b = t407;
    *(uint8_t*)0x7fff001fed9a = t408;
    *(uint8_t*)0x7fff001fed99 = t409;
    *(uint64_t*)0x7fff001fed98 = v2954;

    // 0x1426a735b: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t410;
    *(uint8_t*)0x7fff001fecd6 = t411;
    *(uint8_t*)0x7fff001fecd5 = t412;
    *(uint8_t*)0x7fff001fecd4 = t413;
    *(uint8_t*)0x7fff001fecd3 = t414;
    *(uint8_t*)0x7fff001fecd2 = t415;
    *(uint8_t*)0x7fff001fecd1 = t416;
    *(uint64_t*)0x7fff001fecd0 = v2969;

    // 0x1426a736a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2982;

    // 0x1426a7379: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t417;
    *(uint8_t*)0x7fff001fecce = t418;
    *(uint8_t*)0x7fff001feccd = t419;
    *(uint8_t*)0x7fff001feccc = t420;
    *(uint8_t*)0x7fff001feccb = t421;
    *(uint8_t*)0x7fff001fecca = t422;
    *(uint8_t*)0x7fff001fecc9 = t423;
    *(uint64_t*)0x7fff001fecc8 = v2995;

    // 0x1426a7388: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t424;
    *(uint8_t*)0x7fff001fecc6 = t425;
    *(uint8_t*)0x7fff001fecc5 = t426;
    *(uint8_t*)0x7fff001fecc4 = t427;
    *(uint8_t*)0x7fff001fecc3 = t428;
    *(uint8_t*)0x7fff001fecc2 = t429;
    *(uint8_t*)0x7fff001fecc1 = t430;
    *(uint64_t*)0x7fff001fecc0 = v3008;

    // 0x1426a7397: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t431;
    *(uint8_t*)0x7fff001fed86 = t432;
    *(uint8_t*)0x7fff001fed85 = t433;
    *(uint8_t*)0x7fff001fed84 = t434;
    *(uint8_t*)0x7fff001fed83 = t435;
    *(uint8_t*)0x7fff001fed82 = t436;
    *(uint8_t*)0x7fff001fed81 = t437;
    *(uint64_t*)0x7fff001fed80 = v3021;

    // 0x1426a73a6: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t438;
    *(uint8_t*)0x7fff001fed8e = t439;
    *(uint8_t*)0x7fff001fed8d = t440;
    *(uint8_t*)0x7fff001fed8c = t441;
    *(uint8_t*)0x7fff001fed8b = t442;
    *(uint8_t*)0x7fff001fed8a = t443;
    *(uint8_t*)0x7fff001fed89 = t444;
    *(uint64_t*)0x7fff001fed88 = v3034;

    // 0x1426a73b5: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t445;
    *(uint8_t*)0x7fff001fecbe = t446;
    *(uint8_t*)0x7fff001fecbd = t447;
    *(uint8_t*)0x7fff001fecbc = t448;
    *(uint8_t*)0x7fff001fecbb = t449;
    *(uint8_t*)0x7fff001fecba = t450;
    *(uint8_t*)0x7fff001fecb9 = t451;
    *(uint64_t*)0x7fff001fecb8 = v3047;

    // 0x1426a73c4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t452;
    *(uint8_t*)0x7fff001fedae = t453;
    *(uint8_t*)0x7fff001fedad = t454;
    *(uint8_t*)0x7fff001fedac = t455;
    *(uint8_t*)0x7fff001fedab = t456;
    *(uint8_t*)0x7fff001fedaa = t457;
    *(uint8_t*)0x7fff001feda9 = t458;
    *(uint64_t*)0x7fff001feda8 = v3060;

    // 0x1426a73d3: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xf5;
    *(uint8_t*)0x7fff001fedfe = 0x4e;
    *(uint8_t*)0x7fff001fedfd = 0xea;
    *(uint8_t*)0x7fff001fedfc = 0x9d;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x25;
    *(uint8_t*)0x7fff001fedf9 = 0x8e;
    *(uint64_t*)0x7fff001fedf8 = v3073;

    // 0x1426a73e5: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3088;

    // 0x1426a7417: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xeff8949388ca775f;

    // 0x1426a742b: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xeff8949388ca7760;

    // 0x1426a7432: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3163;

    // 0x1426a7449: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2887;

    // 0x1426a7477: cmp r9, r10
    *(bytes<0>*)<sym> = 0xbb43e3099f4de588;

    // 0x1426a74c2: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3352;

    // 0x1426a74ed: cmp r10d, 0x68
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1426a74f5: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x1426a7511: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x1426a7541: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001fecb7 = t403;
    *(uint8_t*)0x7fff001fecb6 = t404;
    *(uint8_t*)0x7fff001fecb5 = t405;
    *(uint8_t*)0x7fff001fecb4 = t406;
    *(uint8_t*)0x7fff001fecb3 = t407;
    *(uint8_t*)0x7fff001fecb2 = t408;
    *(uint8_t*)0x7fff001fecb1 = t409;
    *(uint64_t*)0x7fff001fecb0 = v2954;

    // 0x1426a754c: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1426a755e: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a75d5: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v3732;

    // 0x1426a7640: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3261;

    // 0x1426a7648: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3859;

    // 0x1426a76a9: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a76b1: cmp rdi, r10
    *(bytes<0>*)<sym> = v3962;

    // 0x1426a76cc: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4053;

    // 0x1426a7750: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xeb;
    *(uint8_t*)0x7fff001fed06 = 0x4b;
    *(uint8_t*)0x7fff001fed05 = 0x40;
    *(uint8_t*)0x7fff001fed04 = 0x64;
    *(uint8_t*)0x7fff001fed03 = 0x2f;
    *(uint8_t*)0x7fff001fed02 = 0x32;
    *(uint8_t*)0x7fff001fed01 = 0x5f;
    *(uint64_t*)0x7fff001fed00 = v4205;

    // 0x1426a7831: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t459;
    *(uint8_t*)0x7fff001fece6 = t460;
    *(uint8_t*)0x7fff001fece5 = t461;
    *(uint8_t*)0x7fff001fece4 = t462;
    *(uint8_t*)0x7fff001fece3 = t463;
    *(uint8_t*)0x7fff001fece2 = t464;
    *(uint8_t*)0x7fff001fece1 = t465;
    *(uint64_t*)0x7fff001fece0 = v4462;

    // 0x1426a7887: cmp rbx, rcx
    *(bytes<0>*)<sym> = t466;

    // 0x1426a7894: and r9d, esi
    *(bytes<0>*)<sym> = t467;

    // 0x1426a7897: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t468;
    *(uint8_t*)0x7fff001fed96 = t469;
    *(uint8_t*)0x7fff001fed95 = t470;
    *(uint8_t*)0x7fff001fed94 = t471;
    *(uint8_t*)0x7fff001fed93 = t472;
    *(uint8_t*)0x7fff001fed92 = t473;
    *(uint8_t*)0x7fff001fed91 = t474;
    *(uint64_t*)0x7fff001fed90 = v4579;

    // 0x1426a798f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4864;

    // 0x1426a79b5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4907;

    // 0x1426a79e8: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xc1;
    *(uint8_t*)0x7fff001fecfe = 0x90;
    *(uint8_t*)0x7fff001fecfd = 0xbd;
    *(uint8_t*)0x7fff001fecfc = 0xc7;
    *(uint8_t*)0x7fff001fecfb = 0x22;
    *(uint8_t*)0x7fff001fecfa = 0xf5;
    *(uint8_t*)0x7fff001fecf9 = 0x7;
    *(uint64_t*)0x7fff001fecf8 = v4978;

    // 0x1426a7aa3: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t475;
    *(uint8_t*)0x7fff001fed1e = t476;
    *(uint8_t*)0x7fff001fed1d = t477;
    *(uint8_t*)0x7fff001fed1c = t478;
    *(uint8_t*)0x7fff001fed1b = t479;
    *(uint8_t*)0x7fff001fed1a = t480;
    *(uint8_t*)0x7fff001fed19 = t481;
    *(uint64_t*)0x7fff001fed18 = v5189;

    // 0x1426a7ac1: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t482;
    *(uint8_t*)0x7fff001fed16 = t483;
    *(uint8_t*)0x7fff001fed15 = t484;
    *(uint8_t*)0x7fff001fed14 = t485;
    *(uint8_t*)0x7fff001fed13 = t486;
    *(uint8_t*)0x7fff001fed12 = t487;
    *(uint8_t*)0x7fff001fed11 = t488;
    *(uint64_t*)0x7fff001fed10 = v5229;

    // 0x1426a7ae1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5268;

    // 0x1426a7b34: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t489;
    *(uint8_t*)0x7fff001fed26 = t490;
    *(uint8_t*)0x7fff001fed25 = t491;
    *(uint8_t*)0x7fff001fed24 = t492;
    *(uint8_t*)0x7fff001fed23 = t493;
    *(uint8_t*)0x7fff001fed22 = t494;
    *(uint8_t*)0x7fff001fed21 = t495;
    *(uint64_t*)0x7fff001fed20 = v5370;

    // 0x1426a7c6a: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5432;

    // 0x1426a7c94: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5788;

    // 0x1426a7cd9: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0xb9;
    *(uint8_t*)0x7fff001fed0e = 0x9;
    *(uint8_t*)0x7fff001fed0d = 0xec;
    *(uint8_t*)0x7fff001fed0c = 0x2b;
    *(uint8_t*)0x7fff001fed0b = 0xcb;
    *(uint8_t*)0x7fff001fed0a = 0x7b;
    *(uint8_t*)0x7fff001fed09 = 0xeb;
    *(uint64_t*)0x7fff001fed08 = v5874;

    // 0x1426a7d1a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t496;
    *(uint8_t*)0x7fff001fee0e = t497;
    *(uint8_t*)0x7fff001fee0d = t498;
    *(uint8_t*)0x7fff001fee0c = t499;
    *(uint8_t*)0x7fff001fee0b = t500;
    *(uint8_t*)0x7fff001fee0a = t501;
    *(uint8_t*)0x7fff001fee09 = t502;
    *(uint64_t*)0x7fff001fee08 = v5966;

    // 0x1426a7d1e: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x91;
    *(uint8_t*)0x7fff001fede6 = 0xa6;
    *(uint8_t*)0x7fff001fede5 = 0xa1;
    *(uint8_t*)0x7fff001fede4 = 0x17;
    *(uint8_t*)0x7fff001fede3 = 0xd0;
    *(uint8_t*)0x7fff001fede2 = 0x1a;
    *(uint8_t*)0x7fff001fede1 = 0x14;
    *(uint64_t*)0x7fff001fede0 = v4101;

    // 0x1426a7df3: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426a7dfc: cmp r10, rsi
    *(bytes<0>*)<sym> = v6181;

    // 0x1426a7e45: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5823;

    // 0x1426a7e53: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t503;
    *(uint8_t*)0x7fff001fed4e = t504;
    *(uint8_t*)0x7fff001fed4d = t505;
    *(uint8_t*)0x7fff001fed4c = t506;
    *(uint8_t*)0x7fff001fed4b = t507;
    *(uint8_t*)0x7fff001fed4a = t508;
    *(uint8_t*)0x7fff001fed49 = t509;
    *(uint64_t*)0x7fff001fed48 = v6419;

    // 0x1426a7e61: mov eax, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x1426a7e64: and eax, 0x630c39f
    *(bytes<0>*)<sym> = t511;

    // 0x1426a7e69: add eax, eax
    *(bytes<0>*)<sym> = t512;

    // 0x1426a7e70: lea edi, [r10 + rdx]
    *(bytes<0>*)<sym> = t513;

    // 0x1426a7e79: and edi, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x1426a7e7b: neg eax
    *(bytes<0>*)<sym> = t515;

    // 0x1426a7e7d: lea r9d, [r10 + rax]
    *(bytes<0>*)<sym> = t516;

    // 0x1426a7e81: add r9d, 0xe30c39f
    *(bytes<0>*)<sym> = t517;

    // 0x1426a7e88: and r9d, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x1426a7e9f: and ecx, 0x130609f
    *(bytes<0>*)<sym> = t519;

    // 0x1426a7ea7: cmp edi, edx
    *(bytes<0>*)<sym> = t520;

    // 0x1426a7eae: cmp r9d, edi
    *(bytes<0>*)<sym> = t521;

    // 0x1426a7eb4: add esi, eax
    *(bytes<0>*)<sym> = t522;

    // 0x1426a7ebc: lea r8d, [rsi + r15]
    *(bytes<0>*)<sym> = t523;

    // 0x1426a7ec3: sub r8d, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x1426a7ec6: sub r8d, edx
    *(bytes<0>*)<sym> = t525;

    // 0x1426a7ed3: and edi, r12d
    *(bytes<0>*)<sym> = t526;

    // 0x1426a7ed6: and ebx, r12d
    *(bytes<0>*)<sym> = t527;

    // 0x1426a7ee8: cmp edi, r15d
    *(bytes<0>*)<sym> = t528;

    // 0x1426a7eef: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t529;

    // 0x1426a7eff: add ecx, edx
    *(bytes<0>*)<sym> = t530;

    // 0x1426a7f06: cmp ebx, edi
    *(bytes<0>*)<sym> = t531;

    // 0x1426a7f17: movzx eax, al
    *(bytes<0>*)<sym> = t532;
    *(bytes<0>*)<sym> = t533;

    // 0x1426a7f3a: lea esi, [r15 + rax]
    *(bytes<0>*)<sym> = t534;

    // 0x1426a7f44: or edx, esi
    *(bytes<0>*)<sym> = t535;

    // 0x1426a7f46: lea ecx, [r15 + rdi]
    *(bytes<0>*)<sym> = t536;

    // 0x1426a7f4a: add ecx, 0xffff001
    *(bytes<0>*)<sym> = t537;

    // 0x1426a7f53: sub ecx, edx
    *(bytes<0>*)<sym> = t538;

    // 0x1426a7f58: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6824;

    // 0x1426a7f6b: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6863;

    // 0x1426a7f73: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t539;
    *(uint8_t*)0x7fff001fed36 = t540;
    *(uint8_t*)0x7fff001fed35 = t541;
    *(uint8_t*)0x7fff001fed34 = t542;
    *(uint8_t*)0x7fff001fed33 = t543;
    *(uint8_t*)0x7fff001fed32 = t544;
    *(uint8_t*)0x7fff001fed31 = t545;
    *(uint64_t*)0x7fff001fed30 = v6775;

    // 0x1426a7f84: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t546;
    *(uint8_t*)0x7fff001fee26 = t547;
    *(uint8_t*)0x7fff001fee25 = t548;
    *(uint8_t*)0x7fff001fee24 = t549;
    *(uint8_t*)0x7fff001fee23 = t550;
    *(uint8_t*)0x7fff001fee22 = t551;
    *(uint8_t*)0x7fff001fee21 = t552;
    *(uint64_t*)0x7fff001fee20 = v6906;

    // 0x1426a7f8b: mov ebx, r14d
    *(bytes<0>*)<sym> = t553;

    // 0x1426a7f93: and ebx, edx
    *(bytes<0>*)<sym> = t554;

    // 0x1426a7f95: mov dword ptr [rbp - 0x64], ebx
    *(uint8_t*)0x7fff001fedcf = t555;
    *(uint8_t*)0x7fff001fedce = t556;
    *(uint8_t*)0x7fff001fedcd = t557;
    *(uint8_t*)0x7fff001fedcc = t558;
    *(uint32_t*)0x7fff001fedcc = v6932;

    // 0x1426a7f9b: and r9d, edx
    *(bytes<0>*)<sym> = t559;

    // 0x1426a7f9e: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t560;
    *(uint8_t*)0x7fff001fed3e = t561;
    *(uint8_t*)0x7fff001fed3d = t562;
    *(uint8_t*)0x7fff001fed3c = t563;
    *(uint8_t*)0x7fff001fed3b = t564;
    *(uint8_t*)0x7fff001fed3a = t565;
    *(uint8_t*)0x7fff001fed39 = t566;
    *(uint64_t*)0x7fff001fed38 = v6950;

    // 0x1426a7fa5: and r8d, edx
    *(bytes<0>*)<sym> = t567;

    // 0x1426a7fa8: and ecx, edx
    *(bytes<0>*)<sym> = t568;

    // 0x1426a7fbe: mov ebx, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1426a7fc3: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t570;
    *(uint8_t*)0x7fff001fed56 = t571;
    *(uint8_t*)0x7fff001fed55 = t572;
    *(uint8_t*)0x7fff001fed54 = t573;
    *(uint8_t*)0x7fff001fed53 = t574;
    *(uint8_t*)0x7fff001fed52 = t575;
    *(uint8_t*)0x7fff001fed51 = t576;
    *(uint64_t*)0x7fff001fed50 = v6997;

    // 0x1426a7fca: and ebx, r11d
    *(bytes<0>*)<sym> = t577;

    // 0x1426a7fcd: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = t578;
    *(uint8_t*)0x7fff001fedca = t579;
    *(uint8_t*)0x7fff001fedc9 = t580;
    *(uint8_t*)0x7fff001fedc8 = t581;
    *(uint32_t*)0x7fff001fedc8 = v7020;

    // 0x1426a7fd2: cmp r9d, eax
    *(bytes<0>*)<sym> = t582;

    // 0x1426a7fdc: cmp r9d, r8d
    *(bytes<0>*)<sym> = t583;

    // 0x1426a7fe3: add r10d, esi
    *(bytes<0>*)<sym> = t584;

    // 0x1426a7fe6: lea eax, [r10 + r11]
    *(bytes<0>*)<sym> = t585;

    // 0x1426a7fea: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t586;
    *(uint8_t*)0x7fff001fed46 = t587;
    *(uint8_t*)0x7fff001fed45 = t588;
    *(uint8_t*)0x7fff001fed44 = t589;
    *(uint8_t*)0x7fff001fed43 = t590;
    *(uint8_t*)0x7fff001fed42 = t591;
    *(uint8_t*)0x7fff001fed41 = t592;
    *(uint64_t*)0x7fff001fed40 = v7079;

    // 0x1426a7ff3: and ebx, r11d
    *(bytes<0>*)<sym> = t593;

    // 0x1426a7ff6: or eax, edx
    *(bytes<0>*)<sym> = t594;

    // 0x1426a7ffb: cmp ecx, r8d
    *(bytes<0>*)<sym> = t595;

    // 0x1426a8002: lea r9d, [r12 + r11]
    *(bytes<0>*)<sym> = t596;

    // 0x1426a8006: add r9d, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x1426a8009: add r9d, edx
    *(bytes<0>*)<sym> = t598;

    // 0x1426a800f: sub r9d, eax
    *(bytes<0>*)<sym> = t599;

    // 0x1426a8012: sub r9d, r13d
    *(bytes<0>*)<sym> = t600;

    // 0x1426a8025: and r8d, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x1426a8028: and r11d, r9d
    *(bytes<0>*)<sym> = t602;

    // 0x1426a8033: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t603;

    // 0x1426a8047: cmp ebx, r9d
    *(bytes<0>*)<sym> = t604;

    // 0x1426a8051: cmp ebx, r8d
    *(bytes<0>*)<sym> = t605;

    // 0x1426a8058: add edx, r12d
    *(bytes<0>*)<sym> = t606;

    // 0x1426a805b: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t607;

    // 0x1426a8070: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t608;
    *(uint8_t*)0x7fff001fed5e = t609;
    *(uint8_t*)0x7fff001fed5d = t610;
    *(uint8_t*)0x7fff001fed5c = t611;
    *(uint8_t*)0x7fff001fed5b = t612;
    *(uint8_t*)0x7fff001fed5a = t613;
    *(uint8_t*)0x7fff001fed59 = t614;
    *(uint64_t*)0x7fff001fed58 = v7202;

    // 0x1426a807a: mov edx, r9d
    *(bytes<0>*)<sym> = t615;

    // 0x1426a8084: cmp r11d, r8d
    *(bytes<0>*)<sym> = t616;

    // 0x1426a808a: add eax, r13d
    *(bytes<0>*)<sym> = t617;

    // 0x1426a808d: neg eax
    *(bytes<0>*)<sym> = t618;

    // 0x1426a808f: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t619;

    // 0x1426a80a9: movzx eax, dil
    *(bytes<0>*)<sym> = t620;
    *(bytes<0>*)<sym> = t621;

    // 0x1426a80d0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t622;
    *(uint8_t*)0x7fff001fee1e = t623;
    *(uint8_t*)0x7fff001fee1d = t624;
    *(uint8_t*)0x7fff001fee1c = t625;
    *(uint8_t*)0x7fff001fee1b = t626;
    *(uint8_t*)0x7fff001fee1a = t627;
    *(uint8_t*)0x7fff001fee19 = t628;
    *(uint64_t*)0x7fff001fee18 = v7459;

    // 0x1426a80fb: movzx ecx, cl
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x1426a8102: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t631;
    *(uint8_t*)0x7fff001fedf6 = t632;
    *(uint8_t*)0x7fff001fedf5 = t633;
    *(uint8_t*)0x7fff001fedf4 = t634;
    *(uint8_t*)0x7fff001fedf3 = t635;
    *(uint8_t*)0x7fff001fedf2 = t636;
    *(uint8_t*)0x7fff001fedf1 = t637;
    *(uint64_t*)0x7fff001fedf0 = v7527;

    // 0x1426a8139: or ecx, eax
    *(bytes<0>*)<sym> = t638;

    // 0x1426a813b: add eax, edx
    *(bytes<0>*)<sym> = t638;

    // 0x1426a8146: and edi, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x1426a8160: lea r8d, [rsi + r14]
    *(bytes<0>*)<sym> = t640;

    // 0x1426a8164: or r14d, esi
    *(bytes<0>*)<sym> = t640;

    // 0x1426a8169: cmp dword ptr [rbp - 0x64], edi
    *(bytes<0>*)<sym> = t641;

    // 0x1426a8171: cmp eax, edi
    *(bytes<0>*)<sym> = t642;

    // 0x1426a8176: add r8d, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x1426a817c: and edi, ebx
    *(bytes<0>*)<sym> = t644;

    // 0x1426a817e: sub r8d, r14d
    *(bytes<0>*)<sym> = t645;

    // 0x1426a8181: sub r8d, edx
    *(bytes<0>*)<sym> = t646;

    // 0x1426a8184: and ebx, r8d
    *(bytes<0>*)<sym> = t647;

    // 0x1426a8198: cmp dword ptr [rbp - 0x68], edi
    *(bytes<0>*)<sym> = t648;

    // 0x1426a81b4: mov qword ptr [r9 + r11], r15
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v7764;

    // 0x1426a81b8: add esi, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x1426a81ba: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t650;

    // 0x1426a81ca: cmp ebx, edi
    *(bytes<0>*)<sym> = t651;

    // 0x1426a81d7: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t652;
    *(uint8_t*)0x7fff001fee46 = t653;
    *(uint8_t*)0x7fff001fee45 = t654;
    *(uint8_t*)0x7fff001fee44 = t655;
    *(uint8_t*)0x7fff001fee43 = t656;
    *(uint8_t*)0x7fff001fee42 = t657;
    *(uint8_t*)0x7fff001fee41 = t658;
    *(uint64_t*)0x7fff001fee40 = v7819;

    // 0x1426a81e1: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t659;
    *(uint8_t*)0x7fff001fee4e = t660;
    *(uint8_t*)0x7fff001fee4d = t661;
    *(uint8_t*)0x7fff001fee4c = t662;
    *(uint8_t*)0x7fff001fee4b = t663;
    *(uint8_t*)0x7fff001fee4a = t664;
    *(uint8_t*)0x7fff001fee49 = t665;
    *(uint64_t*)0x7fff001fee48 = v7832;

    // 0x1426a81e9: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t666;
    *(uint8_t*)0x7fff001fee76 = t667;
    *(uint8_t*)0x7fff001fee75 = t668;
    *(uint8_t*)0x7fff001fee74 = t669;
    *(uint8_t*)0x7fff001fee73 = t670;
    *(uint8_t*)0x7fff001fee72 = t671;
    *(uint8_t*)0x7fff001fee71 = t672;
    *(uint64_t*)0x7fff001fee70 = v7845;

    // 0x1426a81f1: mov qword ptr [rsi + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t673;
    *(uint8_t*)0x7fff001fee96 = t674;
    *(uint8_t*)0x7fff001fee95 = t675;
    *(uint8_t*)0x7fff001fee94 = t676;
    *(uint8_t*)0x7fff001fee93 = t677;
    *(uint8_t*)0x7fff001fee92 = t678;
    *(uint8_t*)0x7fff001fee91 = t679;
    *(uint64_t*)0x7fff001fee90 = v7858;

    // 0x1426a81f5: mov qword ptr [rsi + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t680;
    *(uint8_t*)0x7fff001feece = t681;
    *(uint8_t*)0x7fff001feecd = t682;
    *(uint8_t*)0x7fff001feecc = t683;
    *(uint8_t*)0x7fff001feecb = t684;
    *(uint8_t*)0x7fff001feeca = t685;
    *(uint8_t*)0x7fff001feec9 = t686;
    *(uint64_t*)0x7fff001feec8 = v7561;

    // 0x1426a8203: add r14d, edx
    *(bytes<0>*)<sym> = t687;

    // 0x1426a8206: neg r14d
    *(bytes<0>*)<sym> = t688;

    // 0x1426a8209: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = t689;

    // 0x1426a822a: movzx ecx, r13b
    *(bytes<0>*)<sym> = t690;
    *(bytes<0>*)<sym> = t691;

    // 0x1426a8254: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t692;
    *(uint8_t*)0x7fff001fef2e = t693;
    *(uint8_t*)0x7fff001fef2d = t694;
    *(uint8_t*)0x7fff001fef2c = t695;
    *(uint8_t*)0x7fff001fef2b = t696;
    *(uint8_t*)0x7fff001fef2a = t697;
    *(uint8_t*)0x7fff001fef29 = t698;
    *(uint64_t*)0x7fff001fef28 = v8000;

    // 0x1426a826a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0xd1;
    *(uint8_t*)0x7fff001fee1e = 0x80;
    *(uint8_t*)0x7fff001fee1d = 0x90;
    *(uint8_t*)0x7fff001fee1c = 0x3c;
    *(uint8_t*)0x7fff001fee1b = 0xb5;
    *(uint8_t*)0x7fff001fee1a = 0x74;
    *(uint8_t*)0x7fff001fee19 = 0xba;
    *(uint64_t*)0x7fff001fee18 = v8021;

    // 0x1426a828a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xb8;
    *(uint8_t*)0x7fff001fedd6 = 0xf8;
    *(uint8_t*)0x7fff001fedd5 = 0x5b;
    *(uint8_t*)0x7fff001fedd4 = 0xee;
    *(uint8_t*)0x7fff001fedd3 = 0x4c;
    *(uint8_t*)0x7fff001fedd2 = 0x70;
    *(uint8_t*)0x7fff001fedd1 = 0xae;
    *(uint64_t*)0x7fff001fedd0 = v8061;

    // 0x1426a82cb: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t699;
    *(uint8_t*)0x7fff001fee26 = t700;
    *(uint8_t*)0x7fff001fee25 = t701;
    *(uint8_t*)0x7fff001fee24 = t702;
    *(uint8_t*)0x7fff001fee23 = t703;
    *(uint8_t*)0x7fff001fee22 = t704;
    *(uint8_t*)0x7fff001fee21 = t705;
    *(uint64_t*)0x7fff001fee20 = v8108;

    // 0x1426a82ef: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8165;

    // 0x1426a83c0: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xeb;
    *(uint8_t*)0x7fff001fef36 = 0x4b;
    *(uint8_t*)0x7fff001fef35 = 0x40;
    *(uint8_t*)0x7fff001fef34 = 0x64;
    *(uint8_t*)0x7fff001fef33 = 0x2f;
    *(uint8_t*)0x7fff001fef32 = 0x32;
    *(uint8_t*)0x7fff001fef31 = 0x5f;
    *(uint64_t*)0x7fff001fef30 = v8424;

    // 0x1426a83ea: movzx ecx, byte ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t706;
    *(bytes<0>*)<sym> = t707;

    // 0x1426a840a: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t708;
    *(uint8_t*)0x7fff001fef3e = t709;
    *(uint8_t*)0x7fff001fef3d = t710;
    *(uint8_t*)0x7fff001fef3c = t711;
    *(uint8_t*)0x7fff001fef3b = t712;
    *(uint8_t*)0x7fff001fef3a = t713;
    *(uint8_t*)0x7fff001fef39 = t714;
    *(uint64_t*)0x7fff001fef38 = v8504;

    // 0x1426a842d: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t715;
    *(uint8_t*)0x7fff001fef46 = t716;
    *(uint8_t*)0x7fff001fef45 = t717;
    *(uint8_t*)0x7fff001fef44 = t718;
    *(uint8_t*)0x7fff001fef43 = t719;
    *(uint8_t*)0x7fff001fef42 = t720;
    *(uint8_t*)0x7fff001fef41 = t721;
    *(uint64_t*)0x7fff001fef40 = v8541;

    // 0x1426a8459: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t722;
    *(uint8_t*)0x7fff001fef66 = t723;
    *(uint8_t*)0x7fff001fef65 = t724;
    *(uint8_t*)0x7fff001fef64 = t725;
    *(uint8_t*)0x7fff001fef63 = t726;
    *(uint8_t*)0x7fff001fef62 = t727;
    *(uint8_t*)0x7fff001fef61 = t728;
    *(uint64_t*)0x7fff001fef60 = v8576;

    // 0x1426a847d: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t729;
    *(uint8_t*)0x7fff001fef9e = t730;
    *(uint8_t*)0x7fff001fef9d = t731;
    *(uint8_t*)0x7fff001fef9c = t732;
    *(uint8_t*)0x7fff001fef9b = t733;
    *(uint8_t*)0x7fff001fef9a = t734;
    *(uint8_t*)0x7fff001fef99 = t735;
    *(uint64_t*)0x7fff001fef98 = v8603;

    // 0x1426a84a2: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t736;
    *(uint8_t*)0x7fff001fefb6 = t737;
    *(uint8_t*)0x7fff001fefb5 = t738;
    *(uint8_t*)0x7fff001fefb4 = t739;
    *(uint8_t*)0x7fff001fefb3 = t740;
    *(uint8_t*)0x7fff001fefb2 = t741;
    *(uint8_t*)0x7fff001fefb1 = t742;
    *(uint64_t*)0x7fff001fefb0 = v8670;

    // 0x1426a8501: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t743;
    *(uint8_t*)0x7fff001fefde = t744;
    *(uint8_t*)0x7fff001fefdd = t745;
    *(uint8_t*)0x7fff001fefdc = t746;
    *(uint8_t*)0x7fff001fefdb = t747;
    *(uint8_t*)0x7fff001fefda = t748;
    *(uint8_t*)0x7fff001fefd9 = t749;
    *(uint64_t*)0x7fff001fefd8 = v8759;

    // 0x1426a851d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x1d;
    *(uint8_t*)0x7fff001fefe6 = 0xa0;
    *(uint8_t*)0x7fff001fefe5 = 0xe2;
    *(uint8_t*)0x7fff001fefe4 = 0xeb;
    *(uint8_t*)0x7fff001fefe3 = 0xab;
    *(uint8_t*)0x7fff001fefe2 = 0xd3;
    *(uint8_t*)0x7fff001fefe1 = 0xc8;
    *(uint64_t*)0x7fff001fefe0 = v8788;

    // 0x140449453: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x140449458;

    // 0x140449460: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x140449464;

    // 0xeb4b40642f327581: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = 0xba;
```
