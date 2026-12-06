# Devirtualized pseudocode — chain driver_14042de4f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042de4f` |
| seed | `0xc3c8ca10332c9543` |
| insns_emulated | `4000` |
| expected_insns | `1567` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x600000001686` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1455 |
| raw mem_writes | 6174 |
| stmts after lifting | 2967 |
| constant-only writes before fold | 1524 |
| constant-only writes after fold  | 1524 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 858 |
| CSE duplicate RHS avoided | 90 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x10
   rdx = 0x7fff001ff050
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x600000001688
```

## CSE common sub-expressions

```
    t1 = (v2863 * v2794)
    t2 = zext<?>(v2871)
    t3 = zext<?>(v2874)
    t4 = zext<?>(v2882)
    t5 = zext<?>(v2889)
    t6 = zext<?>(v2899)
    t7 = zext<?>(v2908)
    t8 = (v2951 >> 0x1c)
    t9 = zext<?>(v2971)
   t10 = zext<?>(v2974)
   t11 = concat(0x0, (((~(v2991) & ~(v2995)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v2999)
   t13 = zext<?>(v3002)
   t14 = zext<?>(v3013)
   t15 = concat(0x0, ((v3030 == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3038)
   t17 = (v3047 << 0x1c)
   t18 = (v2909 | v3049)
   t19 = (v3081 >> 0x38)
   t20 = concat(extract<63:8>(v2975), (((~(v3100) & ~(v3104)) == 1) ? 0x1 : 0x0))
   t21 = concat(extract<63:8>(v3000), ((v3113 == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, ((((~(v2991) & ~(v2995)) == 1) ? 0x1 : 0x0) & ((v3113 == 1) ? 0x1 : 0x0)))
   t23 = concat(0x0, (((((~(v2991) & ~(v2995)) == 1) ? 0x1 : 0x0) & ((v3113 == 1) ? 0x1 : 0x0)) | (((~(v3100) & ~(v3104)) == 1) ? 0x1 : 0x0)))
   t24 = concat(extract<63:8>(v3039), ((v3136 == 1) ? 0x1 : 0x0))
   t25 = concat(0x0, (((v3030 == 1) ? 0x1 : 0x0) & ((v3136 == 1) ? 0x1 : 0x0)))
   t26 = concat(0x0, ((((v3030 == 1) ? 0x1 : 0x0) & ((v3136 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3090)))
   t27 = concat(0x0, (((((v3030 == 1) ? 0x1 : 0x0) & ((v3136 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3090)) + (((((~(v2991) & ~(v2995)) == 1) ? 0x1 : 0x0) & ((v3113 == 1) ? 0x1 : 0x0)) | (((~(v3100) & ~(v3104)) == 1) ? 0x1 : 0x0))))
   t28 = zext<?>(v3164)
   t29 = (v3165 << 0x38)
   t30 = (v3056 & v3174)
   t31 = (v3176 - v3183)
   t32 = (v3185 + v3167)
   t33 = (v3822 + v3865)
   t34 = (v4038 ^ v4034)
   t35 = (v4040 * v4034)
   t36 = (v4051 >> 0x3c)
   t37 = (v4060 >> 0x20)
   t38 = (v4062 >> (zext<64>(extract<7:0>(v4053)) & 0x3f))
   t39 = (v4069 ^ v4047)
   t40 = (v4084 * v4034)
   t41 = (v4097 ^ v4095)
   t42 = (v4099 * v4095)
   t43 = (v4110 >> 0x3c)
   t44 = (v4119 >> 0x20)
   t45 = (v4121 >> (zext<64>(extract<7:0>(v4112)) & 0x3f))
   t46 = (v4128 ^ v4106)
   t47 = (v4135 * v4095)
   t48 = (v4091 ^ v4142)
   t49 = (v4155 ^ v4146)
   t50 = (v4166 ^ v4164)
   t51 = (v4168 * v4164)
   t52 = (v4179 >> 0x3c)
   t53 = (v4188 >> 0x20)
   t54 = (v4190 >> (zext<64>(extract<7:0>(v4181)) & 0x3f))
   t55 = (v4197 ^ v4175)
   t56 = (v4204 * v4164)
   t57 = (v4211 ^ v4153)
   t58 = (v4233 ^ v4215)
   t59 = (v4235 | v4157)
   t60 = concat(0x0, ((v4254 == 1) ? 0x1 : 0x0))
   t61 = (v4260 ^ v4258)
   t62 = (v4262 * v4258)
   t63 = (v4273 >> 0x3c)
   t64 = (v4282 >> 0x20)
   t65 = (v4284 >> (zext<64>(extract<7:0>(v4275)) & 0x3f))
   t66 = (v4291 ^ v4269)
   t67 = (v4298 * v4258)
   t68 = (v4305 ^ v4153)
   t69 = concat(0x0, ((v4324 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4330)
   t71 = (v4353 ^ v4349)
   t72 = (v4355 * v4349)
   t73 = (v4366 >> 0x3c)
   t74 = (v4375 >> 0x20)
   t75 = (v4377 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t76 = (v4351 ^ v4391)
   t77 = (v4393 * v4391)
   t78 = (v4404 >> 0x3c)
   t79 = (v4413 >> 0x20)
   t80 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t81 = (v4384 ^ v4362)
   t82 = (v4429 * v4349)
   t83 = (v4422 ^ v4400)
   t84 = (v4440 * v4391)
   t85 = zext<?>(v4451)
   t86 = zext<?>(v4454)
   t87 = (v4447 ^ v4436)
   t88 = (v4469 ^ v4462)
   t89 = (v4478 + v4471)
   t90 = zext<?>(v4490)
   t91 = zext<?>(v4500)
   t92 = zext<?>(v4553)
   t93 = (v4076 * v4331)
   t94 = (v4610 + v3909)
   t95 = zext<?>(v4637)
   t96 = zext<?>(v4647)
   t97 = zext<?>(v4652)
   t98 = zext<?>(v4663)
   t99 = zext<?>(v4666)
  t100 = zext<?>(v4674)
  t101 = zext<?>(v4685)
  t102 = zext<?>(v4698)
  t103 = zext<?>(v4706)
  t104 = zext<?>(v4757)
  t105 = zext<?>(v4767)
  t106 = zext<?>(v4775)
  t107 = zext<?>(v4785)
  t108 = zext<?>(v4795)
  t109 = zext<?>(v4812)
  t110 = concat(0x0, (((~(v4852) & ~(v4856)) == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, (((~(v4878) & ~(v4882)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v4894)
  t113 = zext<?>(v4918)
  t114 = zext<?>(v4928)
  t115 = zext<?>(v4936)
  t116 = zext<?>(v4945)
  t117 = zext<?>(v4948)
  t118 = zext<?>(v4956)
  t119 = zext<?>(v4965)
  t120 = zext<?>(v4978)
  t121 = zext<?>(v4999)
  t122 = concat(0x0, (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5026)
  t124 = zext<?>(v5035)
  t125 = zext<?>(v5046)
  t126 = zext<?>(v5054)
  t127 = zext<?>(v5062)
  t128 = zext<?>(v5079)
  t129 = concat(extract<63:8>(v4776), (((~(v5101) & ~(v5105)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5109)
  t131 = concat(extract<63:8>(v5110), ((v5123 == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, ((((~(v4878) & ~(v4882)) == 1) ? 0x1 : 0x0) & ((v5123 == 1) ? 0x1 : 0x0)))
  t133 = concat(0x0, (((((~(v4878) & ~(v4882)) == 1) ? 0x1 : 0x0) & ((v5123 == 1) ? 0x1 : 0x0)) | (((~(v5101) & ~(v5105)) == 1) ? 0x1 : 0x0)))
  t134 = concat(extract<63:8>(v5110), (((~(v5143) & ~(v5147)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v5151)
  t136 = concat(extract<63:8>(v5152), ((v5159 == 1) ? 0x1 : 0x0))
  t137 = (v4480 >> 0x1c)
  t138 = concat(0x0, ((((~(v4852) & ~(v4856)) == 1) ? 0x1 : 0x0) & ((v5159 == 1) ? 0x1 : 0x0)))
  t139 = concat(0x0, (((((~(v4852) & ~(v4856)) == 1) ? 0x1 : 0x0) & ((v5159 == 1) ? 0x1 : 0x0)) | (((~(v5143) & ~(v5147)) == 1) ? 0x1 : 0x0)))
  t140 = concat(0x0, v5091)
  t141 = concat(0x0, (v5091 + (((((~(v4878) & ~(v4882)) == 1) ? 0x1 : 0x0) & ((v5123 == 1) ? 0x1 : 0x0)) | (((~(v5101) & ~(v5105)) == 1) ? 0x1 : 0x0))))
  t142 = zext<?>(v5345)
  t143 = zext<?>(v5353)
  t144 = concat(extract<63:8>(v5346), (extract<7:0>(v5345) | extract<7:0>((v5337 + v5337))))
  t145 = zext<?>(v5376)
  t146 = concat(extract<63:8>(v5346), ((extract<7:0>(v5345) | extract<7:0>((v5337 + v5337))) & extract<7:0>(v5376)))
  t147 = concat(0x0, (((~(v5393) & ~(v5397)) == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v5377), ((v5406 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, ((((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0) & ((v5406 == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, (((((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0) & ((v5406 == 1) ? 0x1 : 0x0)) | (((~(v5393) & ~(v5397)) == 1) ? 0x1 : 0x0)))
  t151 = concat(0x0, ((((((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0) & ((v5406 == 1) ? 0x1 : 0x0)) | (((~(v5393) & ~(v5397)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v5345) | extract<7:0>((v5337 + v5337))) & extract<7:0>(v5376))))
  t152 = concat(extract<63:8>(v5080), (extract<7:0>(v5079) + (v5091 + (((((~(v4878) & ~(v4882)) == 1) ? 0x1 : 0x0) & ((v5123 == 1) ? 0x1 : 0x0)) | (((~(v5101) & ~(v5105)) == 1) ? 0x1 : 0x0)))))
  t153 = concat(extract<63:8>(v5080), ((extract<7:0>(v5079) + (v5091 + (((((~(v4878) & ~(v4882)) == 1) ? 0x1 : 0x0) & ((v5123 == 1) ? 0x1 : 0x0)) | (((~(v5101) & ~(v5105)) == 1) ? 0x1 : 0x0)))) + (((((~(v4852) & ~(v4856)) == 1) ? 0x1 : 0x0) & ((v5159 == 1) ? 0x1 : 0x0)) | (((~(v5143) & ~(v5147)) == 1) ? 0x1 : 0x0))))
  t154 = concat(extract<63:8>(v5080), (((extract<7:0>(v5079) + (v5091 + (((((~(v4878) & ~(v4882)) == 1) ? 0x1 : 0x0) & ((v5123 == 1) ? 0x1 : 0x0)) | (((~(v5101) & ~(v5105)) == 1) ? 0x1 : 0x0)))) + (((((~(v4852) & ~(v4856)) == 1) ? 0x1 : 0x0) & ((v5159 == 1) ? 0x1 : 0x0)) | (((~(v5143) & ~(v5147)) == 1) ? 0x1 : 0x0))) - ((((((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0) & ((v5406 == 1) ? 0x1 : 0x0)) | (((~(v5393) & ~(v5397)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v5345) | extract<7:0>((v5337 + v5337))) & extract<7:0>(v5376)))))
  t155 = zext<?>(v5457)
  t156 = zext<?>(v5460)
  t157 = zext<?>(v5470)
  t158 = zext<?>(v5478)
  t159 = (v5605 * v4331)
  t160 = (v5613 + v3909)
  t161 = zext<?>(v5646)
  t162 = zext<?>(v5658)
  t163 = zext<?>(v5666)
  t164 = zext<?>(v5675)
  t165 = zext<?>(v5684)
  t166 = zext<?>(v5692)
  t167 = zext<?>(v5701)
  t168 = zext<?>(v5710)
  t169 = zext<?>(v5719)
  t170 = zext<?>(v5729)
  t171 = zext<?>(v5739)
  t172 = concat(extract<63:16>(v5730), (extract<15:0>(v5729) + zext<?>(v5749)))
  t173 = zext<?>(v5763)
  t174 = zext<?>(v5766)
  t175 = concat(extract<63:16>(v5730), ((extract<15:0>(v5729) + zext<?>(v5749)) - zext<?>(v5776)))
  t176 = zext<?>(v5790)
  t177 = zext<?>(v5798)
  t178 = zext<?>(v5806)
  t179 = zext<?>(v5814)
  t180 = concat(extract<63:8>(v5815), (extract<7:0>(v5814) + zext<?>(v5824)))
  t181 = concat(extract<63:8>(v5815), ((extract<7:0>(v5814) + zext<?>(v5824)) - zext<?>(v5840)))
  t182 = zext<?>(v5855)
  t183 = zext<?>(v5858)
  t184 = zext<?>(v5866)
  t185 = zext<?>(v5874)
  t186 = (v6725 * v4331)
  t187 = (v6757 - v6322)
  t188 = (v6865 >> 0x28)
  t189 = (v6908 & v6859)
  t190 = (v7908 ^ v7904)
  t191 = (v7910 * v7904)
  t192 = (v7921 >> 0x3c)
  t193 = (v7930 >> 0x20)
  t194 = (v7932 >> (zext<64>(extract<7:0>(v7923)) & 0x3f))
  t195 = (v7948 ^ v7946)
  t196 = (v7950 * v7946)
  t197 = (v7961 >> 0x3c)
  t198 = (v7970 >> 0x20)
  t199 = (v7972 >> (zext<64>(extract<7:0>(v7963)) & 0x3f))
  t200 = (v7939 ^ v7917)
  t201 = (v7986 * v7904)
  t202 = (v7979 ^ v7957)
  t203 = (v7997 * v7946)
  t204 = (v7993 ^ v8004)
  t205 = (v8015 ^ v8008)
  t206 = (v8026 ^ v8024)
  t207 = (v8028 * v8024)
  t208 = (v8039 >> 0x3c)
  t209 = (v8048 >> 0x20)
  t210 = (v8050 >> (zext<64>(extract<7:0>(v8041)) & 0x3f))
  t211 = (v8057 ^ v8035)
  t212 = (v8064 * v8024)
  t213 = (v8071 ^ v8004)
  t214 = (v8082 ^ v8075)
  t215 = (v8093 ^ v8091)
  t216 = (v8095 * v8091)
  t217 = (v8106 >> 0x3c)
  t218 = (v8115 >> 0x20)
  t219 = (v8117 >> (zext<64>(extract<7:0>(v8108)) & 0x3f))
  t220 = (v8084 | v8017)
  t221 = (v8124 ^ v8102)
  t222 = (v8138 * v8091)
  t223 = (v8145 ^ v8004)
  t224 = (v8156 ^ v8149)
  t225 = (v8158 | v8131)
  t226 = concat(0x0, ((v8208 == 1) ? 0x1 : 0x0))
  t227 = (v8216 ^ v8214)
  t228 = (v8218 * v8214)
  t229 = (v8229 >> 0x3c)
  t230 = (v8238 >> 0x20)
  t231 = (v8240 >> (zext<64>(extract<7:0>(v8231)) & 0x3f))
  t232 = zext<?>(v8267)
  t233 = (v8247 ^ v8225)
  t234 = (v8275 * v8214)
  t235 = (v8282 ^ v8004)
  t236 = (v8286 - v8293)
  t237 = (v8309 + v8301)
  t238 = (v8311 * v8268)
  t239 = (v8319 + v8293)
  t240 = (v8335 ^ v8333)
  t241 = (v8337 * v8333)
  t242 = (v8348 >> 0x3c)
  t243 = (v8357 >> 0x20)
  t244 = (v8359 >> (zext<64>(extract<7:0>(v8350)) & 0x3f))
  t245 = (v8366 ^ v8344)
  t246 = (v8382 ^ v8380)
  t247 = (v8384 * v8380)
  t248 = (v8395 >> 0x3c)
  t249 = (v8404 >> 0x20)
  t250 = (v8406 >> (zext<64>(extract<7:0>(v8397)) & 0x3f))
  t251 = (v8373 * v8333)
  t252 = (v8413 ^ v8391)
  t253 = (v8424 * v8380)
  t254 = (v8420 ^ v8431)
  t255 = (v8444 ^ v8442)
  t256 = (v8446 * v8442)
  t257 = (v8457 >> 0x3c)
  t258 = (v8466 >> 0x20)
  t259 = (v8468 >> (zext<64>(extract<7:0>(v8459)) & 0x3f))
  t260 = (v8482 ^ v8435)
  t261 = (v8475 ^ v8453)
  t262 = (v8491 * v8442)
  t263 = (v8498 ^ v8431)
  t264 = (v8509 ^ v8502)
  t265 = (v8511 | v8484)
  t266 = (v8527 ^ v8525)
  t267 = (v8529 * v8525)
  t268 = (v8540 >> 0x3c)
  t269 = (v8549 >> 0x20)
  t270 = (v8551 >> (zext<64>(extract<7:0>(v8542)) & 0x3f))
  t271 = (v8558 ^ v8536)
  t272 = (v8565 * v8525)
  t273 = (v8572 ^ v8431)
  t274 = (v8583 ^ v8576)
  t275 = (v8603 - v8325)
  t276 = (v8585 | v8518)
  t277 = concat(0x0, ((v8635 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v8641)
  t279 = (v8720 - v8325)
  t280 = (v8745 ^ v8743)
  t281 = (v8747 * v8743)
  t282 = (v8758 >> 0x3c)
  t283 = (v8767 >> 0x20)
  t284 = (v8769 >> (zext<64>(extract<7:0>(v8760)) & 0x3f))
  t285 = (v8783 + v8735)
  t286 = (v8776 ^ v8754)
  t287 = (v8793 * v8743)
  t288 = (v8800 ^ v4153)
  t289 = (v8804 - v8325)
  t290 = (v8878 - v8817)
  t291 = (v8913 + v8905)
  t292 = (v8817 + v3718)
  t293 = (v8951 & v7906)
  t294 = (v8953 + v8953)
  t295 = (v8968 + v7906)
  t296 = (v8970 - v8960)
  t297 = (v8990 & v8988)
  t298 = (v8978 & v8988)
  t299 = (v9006 >> 0x2a)
  t300 = (v9015 >> 0x29)
  t301 = zext<?>(v9024)
  t302 = zext<?>(v9040)
  t303 = (v8980 & v8988)
  t304 = zext<?>(v9064)
  t305 = zext<?>(v9090)
  t306 = (v9091 << 0x2a)
  t307 = (v9099 | v9049)
  t308 = (v9113 | v8190)
  t309 = (v9133 * v9135)
  t310 = (v9135 - v9106)
  t311 = (v9106 + v9151)
  t312 = (v9157 - v9164)
  t313 = (v9180 + v9172)
  t314 = (v9192 & v9190)
  t315 = (v9194 + v9194)
  t316 = (v9190 + v7906)
  t317 = (v9209 - v9201)
  t318 = (v9229 & v9227)
  t319 = (v9217 & v9227)
  t320 = (v9219 & v9227)
  t321 = (v9182 * v9115)
  t322 = (v9137 - v9164)
  t323 = (v9256 - v9252)
  t324 = (v9276 >> 0x25)
  t325 = (v9285 >> 0x24)
  t326 = zext<?>(v9294)
  t327 = concat(0x0, (((~(v9311) & ~(v9315)) == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v9319)
  t329 = zext<?>(v9335)
  t330 = zext<?>(v9344)
  t331 = zext<?>(v9353)
  t332 = (v9354 << 0x25)
  t333 = (v9245 - v9164)
  t334 = (v9369 + v9362)
  t335 = (v9151 + v9252)
  t336 = (v9141 - v9385)
  t337 = (v9377 - v9252)
  t338 = (v9445 - v9164)
  t339 = (v9452 - v9252)
  t340 = (v9492 + v9484)
  t341 = (v9252 + v9164)
  t342 = zext<?>(v9550)
  t343 = zext<?>(v9555)
  t344 = zext<?>(v9563)
  t345 = zext<?>(v9566)
  t346 = zext<?>(v9574)
  t347 = zext<?>(v9583)
  t348 = zext<?>(v9586)
  t349 = zext<?>(v9594)
  t350 = zext<?>(v9603)
  t351 = zext<?>(v9612)
  t352 = zext<?>(v9621)
  t353 = (v9629 >> 0x1c)
  t354 = zext<?>(v9638)
  t355 = zext<?>(v9641)
  t356 = (v9651 >> 0x1b)
  t357 = zext<?>(v9660)
  t358 = concat(0x0, (((~(v9677) & ~(v9681)) == 1) ? 0x1 : 0x0))
  t359 = zext<?>(v9693)
  t360 = zext<?>(v9704)
  t361 = zext<?>(v9713)
  t362 = (v9714 << 0x1c)
  t363 = (v9622 | v9724)
  t364 = zext<?>(v9738)
  t365 = zext<?>(v9746)
  t366 = (v9754 >> 0x38)
  t367 = (v9548 >> 0x37)
  t368 = concat(extract<63:8>(v9763), (extract<7:0>(v9763) & 0x7e))
  t369 = zext<?>(v9777)
  t370 = zext<?>(v9786)
  t371 = concat(extract<63:8>(v9787), ((v9800 == 1) ? 0x1 : 0x0))
  t372 = concat(0x0, ((((~(v9677) & ~(v9681)) == 1) ? 0x1 : 0x0) & ((v9800 == 1) ? 0x1 : 0x0)))
  t373 = concat(extract<63:8>(v9739), (((~(v9813) & ~(v9817)) == 1) ? 0x1 : 0x0))
  t374 = concat(extract<63:8>(v9739), ((((~(v9813) & ~(v9817)) == 1) ? 0x1 : 0x0) | ((((~(v9677) & ~(v9681)) == 1) ? 0x1 : 0x0) & ((v9800 == 1) ? 0x1 : 0x0))))
  t375 = concat(extract<63:8>(v9739), (((((~(v9813) & ~(v9817)) == 1) ? 0x1 : 0x0) | ((((~(v9677) & ~(v9681)) == 1) ? 0x1 : 0x0) & ((v9800 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9763) & 0x7e)))
  t376 = (0xc4c7 + (v9843 + v8943))
  t377 = concat(extract<63:8>(v9756), (extract<7:0>(v9756) + zext<?>(v9837)))
  t378 = (v9731 & v9890)
  t379 = concat(extract<63:8>(v9756), ((extract<7:0>(v9756) + zext<?>(v9837)) - (((((~(v9813) & ~(v9817)) == 1) ? 0x1 : 0x0) | ((((~(v9677) & ~(v9681)) == 1) ? 0x1 : 0x0) & ((v9800 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9763) & 0x7e))))
  t380 = concat(extract<63:8>(v9756), (((extract<7:0>(v9756) + zext<?>(v9837)) - (((((~(v9813) & ~(v9817)) == 1) ? 0x1 : 0x0) | ((((~(v9677) & ~(v9681)) == 1) ? 0x1 : 0x0) & ((v9800 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9763) & 0x7e))) + 0x3f))
  t381 = zext<?>(v9916)
  t382 = (v9917 << 0x38)
  t383 = (v9892 - v9926)
  t384 = (v9928 + v9919)
  t385 = (v9971 - v9978)
  t386 = (v9988 + v9980)
  t387 = (v10027 * v10035)
  t388 = -(v10037)
  t389 = -(v10061)
  t390 = zext<?>(v10097)
  t391 = zext<?>(v10105)
  t392 = zext<?>(v10116)
  t393 = zext<?>(v10124)
  t394 = zext<?>(v10127)
  t395 = zext<?>(v10135)
  t396 = (v10071 + v10087)
  t397 = (v10136 + v10087)
  t398 = (v10241 - v10234)
  t399 = (v10251 + v10243)
  t400 = (v10261 - v3850)
  t401 = (v10263 + v10271)
  t402 = (v10290 + v10277)
  t403 = (v10283 - v10292)
  t404 = (v10308 + v10300)
  t405 = (v10310 * v10035)
  t406 = (v10263 - v10277)
  t407 = (v10322 - v10318)
  t408 = (v10338 + v10330)
  t409 = (v10457 * v10035)
  t410 = (v10451 - v10467)
  t411 = (v10479 + v10471)
  t412 = (v10502 | v10449)
  t413 = (v10253 * v10535)
  t414 = (v10511 + v10542)
  t415 = (v10535 * v3884)
  t416 = (v10567 + v10575)
  t417 = (v10611 - v10318)
  t418 = (v10619 - v10277)
  t419 = (v10645 + v10637)
  t420 = (v10671 + v10663)
  t421 = (v10683 - v10318)
  t422 = (v10691 - v10277)
  t423 = (v10277 + v10575)
  t424 = (v10723 + v10318)
  t425 = (v10944 + v10936)
  t426 = (v10966 + v10958)
  t427 = (v10990 + v10980)
  t428 = (v11004 + v10467)
  t429 = (v11052 + v11044)
  t430 = (v11054 + v9845)
  t431 = extract<63:56>(v2048)
  t432 = extract<55:48>(v2048)
  t433 = extract<47:40>(v2048)
  t434 = extract<39:32>(v2048)
  t435 = extract<31:24>(v2048)
  t436 = extract<23:16>(v2048)
  t437 = extract<15:8>(v2048)
  t438 = extract<63:56>(v2050)
  t439 = extract<55:48>(v2050)
  t440 = extract<47:40>(v2050)
  t441 = extract<39:32>(v2050)
  t442 = extract<31:24>(v2050)
  t443 = extract<23:16>(v2050)
  t444 = extract<15:8>(v2050)
  t445 = extract<63:56>(v2054)
  t446 = extract<55:48>(v2054)
  t447 = extract<47:40>(v2054)
  t448 = extract<39:32>(v2054)
  t449 = extract<31:24>(v2054)
  t450 = extract<23:16>(v2054)
  t451 = extract<15:8>(v2054)
  t452 = extract<63:56>(v2058)
  t453 = extract<55:48>(v2058)
  t454 = extract<47:40>(v2058)
  t455 = extract<39:32>(v2058)
  t456 = extract<31:24>(v2058)
  t457 = extract<23:16>(v2058)
  t458 = extract<15:8>(v2058)
  t459 = extract<63:56>(v2056)
  t460 = extract<55:48>(v2056)
  t461 = extract<47:40>(v2056)
  t462 = extract<39:32>(v2056)
  t463 = extract<31:24>(v2056)
  t464 = extract<23:16>(v2056)
  t465 = extract<15:8>(v2056)
  t466 = extract<63:56>(v2051)
  t467 = extract<55:48>(v2051)
  t468 = extract<47:40>(v2051)
  t469 = extract<39:32>(v2051)
  t470 = extract<31:24>(v2051)
  t471 = extract<23:16>(v2051)
  t472 = extract<15:8>(v2051)
  t473 = extract<63:56>(v2053)
  t474 = extract<55:48>(v2053)
  t475 = extract<47:40>(v2053)
  t476 = extract<39:32>(v2053)
  t477 = extract<31:24>(v2053)
  t478 = extract<23:16>(v2053)
  t479 = extract<15:8>(v2053)
  t480 = extract<63:56>(v2055)
  t481 = extract<55:48>(v2055)
  t482 = extract<47:40>(v2055)
  t483 = extract<39:32>(v2055)
  t484 = extract<31:24>(v2055)
  t485 = extract<23:16>(v2055)
  t486 = extract<15:8>(v2055)
  t487 = extract<63:56>(v2057)
  t488 = extract<55:48>(v2057)
  t489 = extract<47:40>(v2057)
  t490 = extract<39:32>(v2057)
  t491 = extract<31:24>(v2057)
  t492 = extract<23:16>(v2057)
  t493 = extract<15:8>(v2057)
  t494 = extract<63:56>(v2403)
  t495 = extract<55:48>(v2403)
  t496 = extract<47:40>(v2403)
  t497 = extract<39:32>(v2403)
  t498 = extract<31:24>(v2403)
  t499 = extract<23:16>(v2403)
  t500 = extract<15:8>(v2403)
  t501 = extract<63:56>(v2059)
  t502 = extract<55:48>(v2059)
  t503 = extract<47:40>(v2059)
  t504 = extract<39:32>(v2059)
  t505 = extract<31:24>(v2059)
  t506 = extract<23:16>(v2059)
  t507 = extract<15:8>(v2059)
  t508 = extract<63:56>(v2049)
  t509 = extract<55:48>(v2049)
  t510 = extract<47:40>(v2049)
  t511 = extract<39:32>(v2049)
  t512 = extract<31:24>(v2049)
  t513 = extract<23:16>(v2049)
  t514 = extract<15:8>(v2049)
  t515 = extract<63:56>(v2794)
  t516 = extract<55:48>(v2794)
  t517 = extract<47:40>(v2794)
  t518 = extract<39:32>(v2794)
  t519 = extract<31:24>(v2794)
  t520 = extract<23:16>(v2794)
  t521 = extract<15:8>(v2794)
  t522 = extract<31:0>(v2865)
  t523 = (v2871 & 0xfffffff)
  t524 = extract<31:0>((v2865 + v2792))
  t525 = (v2882 & 0xfffffff)
  t526 = (v2882 + 0x180)
  t527 = (v2899 & 0xfffffff)
  t528 = extract<63:56>(v2885)
  t529 = extract<55:48>(v2885)
  t530 = extract<47:40>(v2885)
  t531 = extract<39:32>(v2885)
  t532 = extract<31:24>(v2885)
  t533 = extract<23:16>(v2885)
  t534 = extract<15:8>(v2885)
  t535 = extract<31:0>(v2964)
  t536 = (v2971 & 0xfffffff)
  t537 = (v2874 - v2889)
  t538 = extract<31:0>((v2997 + v2938))
  t539 = (extract<31:0>(v2964) + v2999)
  t540 = (v3002 & 0xfffffff)
  t541 = (v2908 - 0x180)
  t542 = (v3002 + extract<31:0>(v3036))
  t543 = (v2974 - v3013)
  t544 = (v2999 & 0xfffffff)
  t545 = (v3038 & 0xfffffff)
  t546 = (((((v3030 == 1) ? 0x1 : 0x0) & ((v3136 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3090)) + (((((~(v2991) & ~(v2995)) == 1) ? 0x1 : 0x0) & ((v3113 == 1) ? 0x1 : 0x0)) | (((~(v3100) & ~(v3104)) == 1) ? 0x1 : 0x0)))
  t547 = zext<?>(v3163)
  t548 = extract<63:56>(v3731)
  t549 = extract<55:48>(v3731)
  t550 = extract<47:40>(v3731)
  t551 = extract<39:32>(v3731)
  t552 = extract<31:24>(v3731)
  t553 = extract<23:16>(v3731)
  t554 = extract<15:8>(v3731)
  t555 = extract<63:56>(v3744)
  t556 = extract<55:48>(v3744)
  t557 = extract<47:40>(v3744)
  t558 = extract<39:32>(v3744)
  t559 = extract<31:24>(v3744)
  t560 = extract<23:16>(v3744)
  t561 = extract<15:8>(v3744)
  t562 = extract<63:56>(v3757)
  t563 = extract<55:48>(v3757)
  t564 = extract<47:40>(v3757)
  t565 = extract<39:32>(v3757)
  t566 = extract<31:24>(v3757)
  t567 = extract<23:16>(v3757)
  t568 = extract<15:8>(v3757)
  t569 = extract<63:56>(v3796)
  t570 = extract<55:48>(v3796)
  t571 = extract<47:40>(v3796)
  t572 = extract<39:32>(v3796)
  t573 = extract<31:24>(v3796)
  t574 = extract<23:16>(v3796)
  t575 = extract<15:8>(v3796)
  t576 = extract<63:56>(v3809)
  t577 = extract<55:48>(v3809)
  t578 = extract<47:40>(v3809)
  t579 = extract<39:32>(v3809)
  t580 = extract<31:24>(v3809)
  t581 = extract<23:16>(v3809)
  t582 = extract<15:8>(v3809)
  t583 = extract<63:56>(v3884)
  t584 = extract<55:48>(v3884)
  t585 = extract<47:40>(v3884)
  t586 = extract<39:32>(v3884)
  t587 = extract<31:24>(v3884)
  t588 = extract<23:16>(v3884)
  t589 = extract<15:8>(v3884)
  t590 = extract<63:56>(v4153)
  t591 = extract<55:48>(v4153)
  t592 = extract<47:40>(v4153)
  t593 = extract<39:32>(v4153)
  t594 = extract<31:24>(v4153)
  t595 = extract<23:16>(v4153)
  t596 = extract<15:8>(v4153)
  t597 = (v4309 - v4316)
  t598 = (extract<31:0>(v4328) & extract<31:0>(v4256))
  t599 = extract<63:56>(v4331)
  t600 = extract<55:48>(v4331)
  t601 = extract<47:40>(v4331)
  t602 = extract<39:32>(v4331)
  t603 = extract<31:24>(v4330)
  t604 = extract<23:16>(v4330)
  t605 = extract<15:8>(v4330)
  t606 = extract<31:0>(v4447)
  t607 = (v4451 ^ extract<31:0>(v4436))
  t608 = (0xfffc000 & extract<31:0>(v4480))
  t609 = (0x3fff & extract<31:0>(v4480))
  t610 = extract<31:24>(v4500)
  t611 = extract<23:16>(v4500)
  t612 = extract<15:8>(v4500)
  t613 = (v4490 >> 0xe)
  t614 = extract<31:24>(v4553)
  t615 = extract<23:16>(v4553)
  t616 = extract<15:8>(v4553)
  t617 = (v4454 ^ 0x6d832042)
  t618 = concat(v2376, v2377, v2378, v3827)
  t619 = (v4637 + 0x4b085a16)
  t620 = extract<31:0>((v4653 + v4648))
  t621 = (v4652 & v4647)
  t622 = (v4666 + v4666)
  t623 = (v4663 - v4674)
  t624 = (v4647 & 0xfff)
  t625 = extract<31:0>((0x4b085a16 + v4638))
  t626 = extract<31:24>((0x4b085a16 + v4638))
  t627 = extract<23:16>((0x4b085a16 + v4638))
  t628 = extract<15:8>((0x4b085a16 + v4638))
  t629 = (v4652 & 0xfff)
  t630 = (v4663 & 0xfff)
  t631 = (v4685 & 0xfff)
  t632 = (v4647 >> 0xc)
  t633 = (v4785 & 0xfff)
  t634 = extract<31:24>(v4795)
  t635 = extract<23:16>(v4795)
  t636 = extract<15:8>(v4795)
  t637 = extract<7:0>(v4795)
  t638 = (v4706 >> 0xc)
  t639 = (extract<15:0>(v4698) - extract<15:0>(v4767))
  t640 = extract<31:24>(v4757)
  t641 = extract<23:16>(v4757)
  t642 = extract<15:8>(v4757)
  t643 = extract<7:0>(v4757)
  t644 = -(extract<15:0>(v4757))
  t645 = (v4785 + v4812)
  t646 = extract<63:56>(v4648)
  t647 = extract<55:48>(v4648)
  t648 = extract<47:40>(v4648)
  t649 = extract<39:32>(v4648)
  t650 = (v4647 >> 0xb)
  t651 = (v4757 >> 0xb)
  t652 = (v4812 + extract<31:0>(v4884))
  t653 = extract<31:0>((v4929 + (v4937 * 0x2)))
  t654 = (v4945 & v4918)
  t655 = (v4894 + extract<31:0>(v4884))
  t656 = (v4956 + extract<31:0>(v4858))
  t657 = (v4965 & 0xfff)
  t658 = extract<63:56>(v4937)
  t659 = extract<55:48>(v4937)
  t660 = extract<47:40>(v4937)
  t661 = extract<39:32>(v4937)
  t662 = extract<31:24>(v4936)
  t663 = extract<23:16>(v4936)
  t664 = extract<15:8>(v4936)
  t665 = (v4936 & 0xfff)
  t666 = (extract<15:0>(v4775) - extract<15:0>(v4767))
  t667 = (v4948 + extract<31:0>(v5024))
  t668 = (v4965 - v5026)
  t669 = (v5035 << 0xc)
  t670 = (v5046 | v4775)
  t671 = (v5035 & 0xfff)
  t672 = extract<31:24>(v5062)
  t673 = extract<23:16>(v5062)
  t674 = extract<15:8>(v5062)
  t675 = extract<7:0>(v5062)
  t676 = (v4647 >> 0x18)
  t677 = extract<31:24>((v4706 >> 0x18))
  t678 = extract<23:16>((v4706 >> 0x18))
  t679 = extract<15:8>((v4706 >> 0x18))
  t680 = (v4706 >> 0x18)
  t681 = -(extract<15:0>(v4999))
  t682 = (v5109 & 0xfff)
  t683 = (extract<15:0>(v4795) - extract<15:0>(v4978))
  t684 = extract<31:0>((v4937 + v4858))
  t685 = (v5151 & 0xfff)
  t686 = (v4999 >> 0xb)
  t687 = extract<31:0>((v5337 + v5337))
  t688 = (v4647 >> 0x17)
  t689 = (extract<15:0>(v5062) - extract<15:0>(v4978))
  t690 = (v5026 & 0xfff)
  t691 = (((extract<7:0>(v5079) + (v5091 + (((((~(v4878) & ~(v4882)) == 1) ? 0x1 : 0x0) & ((v5123 == 1) ? 0x1 : 0x0)) | (((~(v5101) & ~(v5105)) == 1) ? 0x1 : 0x0)))) + (((((~(v4852) & ~(v4856)) == 1) ? 0x1 : 0x0) & ((v5159 == 1) ? 0x1 : 0x0)) | (((~(v5143) & ~(v5147)) == 1) ? 0x1 : 0x0))) - ((((((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0) & ((v5406 == 1) ? 0x1 : 0x0)) | (((~(v5393) & ~(v5397)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v5345) | extract<7:0>((v5337 + v5337))) & extract<7:0>(v5376))))
  t692 = zext<?>(v5456)
  t693 = (v5457 << 0x18)
  t694 = (v5054 & 0xffffff)
  t695 = (v5470 | v5460)
  t696 = extract<31:24>(v5478)
  t697 = extract<23:16>(v5478)
  t698 = extract<15:8>(v5478)
  t699 = extract<7:0>(v5478)
  t700 = (v5478 & 0xfff)
  t701 = (v5478 & 0x120)
  t702 = (v5658 + v5658)
  t703 = (0x120 + v5478)
  t704 = (v5675 & 0xfff)
  t705 = -(v5666)
  t706 = (v5692 + v5478)
  t707 = (v5701 + 0x120)
  t708 = (v5710 & 0xfff)
  t709 = (v5478 >> 0xc)
  t710 = (v5729 & 0xfff)
  t711 = (extract<15:0>(v5684) - extract<15:0>(v5646))
  t712 = extract<31:0>(v5755)
  t713 = (v5763 & 0xfff)
  t714 = (extract<15:0>(v5684) - extract<15:0>(v5719))
  t715 = (0xfff & extract<31:0>(v5782))
  t716 = (extract<31:0>(v5782) << 0xc)
  t717 = (v5798 | v5719)
  t718 = (v5478 >> 0x18)
  t719 = (extract<15:0>(v5766) - extract<15:0>(v5739))
  t720 = (extract<15:0>(v5766) - extract<15:0>(v5790))
  t721 = ((extract<7:0>(v5814) + zext<?>(v5824)) - zext<?>(v5840))
  t722 = zext<?>(v5854)
  t723 = (v5855 << 0x18)
  t724 = (v5806 & 0xffffff)
  t725 = (v5866 | v5858)
  t726 = extract<31:24>(v5874)
  t727 = extract<23:16>(v5874)
  t728 = extract<15:8>(v5874)
  t729 = extract<7:0>(v5874)
  t730 = (extract<31:0>(v8212) & 0x1)
  t731 = (extract<31:0>(v8639) | 0x1)
  t732 = (extract<31:0>(v9017) & 0x3548d5)
  t733 = (v8999 - v8992)
  t734 = (extract<31:0>(v9008) + zext<?>(v9034))
  t735 = (v8999 - v9049)
  t736 = (v9040 - (v9024 + zext<?>(v9058)))
  t737 = (v9064 + 0x3aa46a)
  t738 = extract<63:56>(v9115)
  t739 = extract<55:48>(v9115)
  t740 = extract<47:40>(v9115)
  t741 = extract<39:32>(v9115)
  t742 = extract<31:24>(v9115)
  t743 = extract<23:16>(v9115)
  t744 = extract<15:8>(v9115)
  t745 = (extract<31:0>(v9287) & 0x508e48c)
  t746 = (v9245 - v9238)
  t747 = (extract<31:0>(v9317) | v9294)
  t748 = (v9238 - v9231)
  t749 = (extract<31:0>(v9278) + zext<?>(v9329))
  t750 = (v9335 - v9319)
  t751 = (v9344 + 0x6847246)
  t752 = extract<31:0>(v9548)
  t753 = (v9550 & 0xfffffff)
  t754 = (v9563 & 0x29eb4e0)
  t755 = (v9566 + v9566)
  t756 = extract<31:0>((0xa9eb4e0 + v7906))
  t757 = (v9583 & 0xfffffff)
  t758 = -(v9574)
  t759 = (v9594 + extract<31:0>(v7906))
  t760 = (v9603 + 0xa9eb4e0)
  t761 = (v9612 & 0xfffffff)
  t762 = extract<31:0>(v9631)
  t763 = (v9638 & 0xfffffff)
  t764 = (extract<31:0>(v9653) & 0xbe7258b)
  t765 = (v9621 - v9586)
  t766 = (v9586 - v9555)
  t767 = ((extract<31:0>(v9631) + 0x5f392c5) + zext<?>(v9687))
  t768 = (v9693 - v9660)
  t769 = (v9704 - extract<31:0>(v9683))
  t770 = (v9713 & 0xfffffff)
  t771 = (v9693 & 0xfffffff)
  t772 = (v9660 + extract<31:0>(v9683))
  t773 = -(v9777)
  t774 = (v9786 & 0xfffffff)
  t775 = (v9738 - v9746)
  t776 = (v9746 - v9641)
  t777 = extract<63:56>(v9845)
  t778 = extract<55:48>(v9845)
  t779 = extract<47:40>(v9845)
  t780 = extract<39:32>(v9845)
  t781 = extract<31:24>(v9845)
  t782 = extract<23:16>(v9845)
  t783 = extract<15:8>(v9845)
  t784 = extract<63:56>(v9540)
  t785 = extract<55:48>(v9540)
  t786 = extract<47:40>(v9540)
  t787 = extract<39:32>(v9540)
  t788 = extract<31:24>(v9540)
  t789 = extract<23:16>(v9540)
  t790 = extract<15:8>(v9540)
  t791 = (((extract<7:0>(v9756) + zext<?>(v9837)) - (((((~(v9813) & ~(v9817)) == 1) ? 0x1 : 0x0) | ((((~(v9677) & ~(v9681)) == 1) ? 0x1 : 0x0) & ((v9800 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9763) & 0x7e))) + 0x3f)
  t792 = zext<?>(v9915)
  t793 = extract<63:56>(v9948)
  t794 = extract<55:48>(v9948)
  t795 = extract<47:40>(v9948)
  t796 = extract<39:32>(v9948)
  t797 = extract<31:24>(v9948)
  t798 = extract<23:16>(v9948)
  t799 = extract<15:8>(v9948)
  t800 = extract<63:56>(v10002)
  t801 = extract<55:48>(v10002)
  t802 = extract<47:40>(v10002)
  t803 = extract<39:32>(v10002)
  t804 = extract<31:24>(v10002)
  t805 = extract<23:16>(v10002)
  t806 = extract<15:8>(v10002)
  t807 = (v4936 << 0xc)
  t808 = (v10097 + v4757)
  t809 = (v10105 & 0xffffff)
  t810 = zext<?>(v5364)
  t811 = (v10124 << 0x18)
  t812 = (v10116 | v10127)
  t813 = extract<63:56>(v10211)
  t814 = extract<55:48>(v10211)
  t815 = extract<47:40>(v10211)
  t816 = extract<39:32>(v10211)
  t817 = extract<31:24>(v10211)
  t818 = extract<23:16>(v10211)
  t819 = extract<15:8>(v10211)
  t820 = extract<63:56>(v10546)
  t821 = extract<55:48>(v10546)
  t822 = extract<47:40>(v10546)
  t823 = extract<39:32>(v10546)
  t824 = extract<31:24>(v10546)
  t825 = extract<23:16>(v10546)
  t826 = extract<15:8>(v10546)
  t827 = extract<63:56>(v10583)
  t828 = extract<55:48>(v10583)
  t829 = extract<47:40>(v10583)
  t830 = extract<39:32>(v10583)
  t831 = extract<31:24>(v10583)
  t832 = extract<23:16>(v10583)
  t833 = extract<15:8>(v10583)
  t834 = extract<63:56>(v10775)
  t835 = extract<55:48>(v10775)
  t836 = extract<47:40>(v10775)
  t837 = extract<39:32>(v10775)
  t838 = extract<31:24>(v10775)
  t839 = extract<23:16>(v10775)
  t840 = extract<15:8>(v10775)
  t841 = (vip_ctx_200 + extract<7:0>(v11130))
  t842 = ((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t843 = (((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t844 = ((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t845 = (((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t846 = ((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t847 = (((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t848 = ((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t849 = (((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t850 = ((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t851 = (((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t852 = ((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t853 = (((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t854 = ((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t855 = (((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t856 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t857 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t858 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t859 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t860 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t861 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t862 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t863 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t864 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t865 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t866 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t867 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t868 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t869 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t870 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t871 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t872 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t873 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t874 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t875 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t876 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t877 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t878 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t879 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t880 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
  t881 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130)) + extract<7:0>(v11130))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400ddcf1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404fc5b9: mov rbp, rsp
    rbp = v2770;

    // 0x1404fc5c8: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1404fc5d7: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1404fc5fc: mov r10, rdx
    r10 = v2848;

    // 0x1404fc60d: imul rax, rcx
    rax = t1;

    // 0x1404fc617: mov edx, eax
    rdx = t2;

    // 0x1404fc619: and edx, r15d
    rdx = t3;

    // 0x1404fc61c: lea edi, [rax + rsi]
    rdi = t4;

    // 0x1404fc61f: mov r14, rax
    r14 = v2865;

    // 0x1404fc622: mov ebx, edi
    rbx = t4;

    // 0x1404fc624: and ebx, r15d
    rbx = t5;

    // 0x1404fc62d: add edi, r8d
    rdi = t6;

    // 0x1404fc630: and edi, r15d
    rdi = t7;

    // 0x1404fc633: mov rax, rsi
    rax = v2792;

    // 0x1404fc636: mov r11, rsi
    r11 = v2792;

    // 0x1404fc641: mov r9, rax
    r9 = v2931;

    // 0x1404fc648: mov rcx, r14
    rcx = v2885;

    // 0x1404fc64f: shr rcx, 0x1c
    rcx = t8;

    // 0x1404fc653: mov esi, ecx
    rsi = t9;

    // 0x1404fc655: and esi, r15d
    rsi = t10;

    // 0x1404fc65c: seta al
    rax = t11;

    // 0x1404fc65f: lea ebx, [rax + r9]
    rbx = t12;

    // 0x1404fc663: add ecx, ebx
    rcx = t13;

    // 0x1404fc665: mov r9d, ecx
    r9 = t13;

    // 0x1404fc668: and r9d, r15d
    r9 = t14;

    // 0x1404fc670: setb dl
    rdx = t15;

    // 0x1404fc673: add ecx, edx
    rcx = t16;

    // 0x1404fc675: mov r8, rcx
    r8 = v3039;

    // 0x1404fc678: shl r8, 0x1c
    r8 = t17;

    // 0x1404fc67c: or rdi, r8
    rdi = t18;

    // 0x1404fc687: mov r8, r14
    r8 = v2885;

    // 0x1404fc68a: shr r8, 0x38
    r8 = t19;

    // 0x1404fc68e: add r8b, r11b
    r8 = v3083;

    // 0x1404fc694: seta sil
    rsi = t20;

    // 0x1404fc69e: sete bl
    rbx = t21;

    // 0x1404fc6a1: and al, bl
    rax = t22;

    // 0x1404fc6a3: or al, sil
    rax = t23;

    // 0x1404fc6ac: sete cl
    rcx = t24;

    // 0x1404fc6af: and dl, cl
    rdx = t25;

    // 0x1404fc6b1: add dl, r8b
    rdx = t26;

    // 0x1404fc6b4: add dl, al
    rdx = t27;

    // 0x1404fc6b6: movzx eax, dl
    rax = t28;

    // 0x1404fc6b9: shl rax, 0x38
    rax = t29;

    // 0x1404fc6c7: and rdi, rcx
    rdi = t30;

    // 0x1404fc6ce: sub rdi, rcx
    rdi = t31;

    // 0x1404fc6d1: add rdi, rax
    rdi = t32;

    // 0x1404fc6d4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1404fc822: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2673;

    // 0x1404fc829: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x1404fc833: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x1404fc83e: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x1404fc849: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x1404fc854: mov rsi, qword ptr [r11 + 0xa8]
    rsi = v2315;

    // 0x1404fc85f: mov rcx, qword ptr [r11 + 0xc0]
    rcx = v2390;

    // 0x1404fc86d: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x1404fc87b: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x1404fc886: mov rdx, qword ptr [r11 + 0x150]
    rdx = v2403;

    // 0x1404fc8c9: add rdx, rax
    rdx = t33;

    // 0x1404fc8da: mov r15, rax
    r15 = v3903;

    // 0x1404fc8dd: mov rsi, rax
    rsi = v3903;

    // 0x1404fc8ea: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x1404fc903: mov rcx, qword ptr [rbp - 8]
    rcx = v2931;

    // 0x1404fc909: mov rdx, rcx
    rdx = v3960;

    // 0x1404fc942: mov r13, qword ptr [rbp - 0x68]
    r13 = v2885;

    // 0x1404fc946: mov rdi, r13
    rdi = v4036;

    // 0x1404fc949: xor rdi, rsi
    rdi = t34;

    // 0x1404fc94c: imul rdi, rsi
    rdi = t35;

    // 0x1404fc950: mov rcx, rdi
    rcx = v4047;

    // 0x1404fc953: shr rcx, 0x3c
    rcx = t36;

    // 0x1404fc957: mov rax, rdi
    rax = v4047;

    // 0x1404fc95a: shr rax, 0x20
    rax = t37;

    // 0x1404fc95e: shr rax, cl
    rax = t38;

    // 0x1404fc961: add r10, rdx
    r10 = v4026;

    // 0x1404fc964: xor rax, rdi
    rax = t39;

    // 0x1404fc967: imul rax, rsi
    rax = t40;

    // 0x1404fc975: mov rsi, r13
    rsi = v4036;

    // 0x1404fc978: xor rsi, rdx
    rsi = t41;

    // 0x1404fc97b: imul rsi, rdx
    rsi = t42;

    // 0x1404fc97f: mov rcx, rsi
    rcx = v4106;

    // 0x1404fc982: shr rcx, 0x3c
    rcx = t43;

    // 0x1404fc986: mov rdi, rsi
    rdi = v4106;

    // 0x1404fc989: shr rdi, 0x20
    rdi = t44;

    // 0x1404fc98d: shr rdi, cl
    rdi = t45;

    // 0x1404fc990: xor rdi, rsi
    rdi = t46;

    // 0x1404fc993: imul rdi, rdx
    rdi = t47;

    // 0x1404fc997: xor rax, rdi
    rax = t48;

    // 0x1404fc99a: mov r8, rdi
    r8 = v4142;

    // 0x1404fc9a7: xor rdx, rax
    rdx = t49;

    // 0x1404fc9b4: mov rsi, r13
    rsi = v4036;

    // 0x1404fc9b7: xor rsi, rax
    rsi = t50;

    // 0x1404fc9ba: imul rsi, rax
    rsi = t51;

    // 0x1404fc9be: mov rcx, rsi
    rcx = v4175;

    // 0x1404fc9c1: shr rcx, 0x3c
    rcx = t52;

    // 0x1404fc9c5: mov rdi, rsi
    rdi = v4175;

    // 0x1404fc9c8: shr rdi, 0x20
    rdi = t53;

    // 0x1404fc9cc: shr rdi, cl
    rdi = t54;

    // 0x1404fc9cf: xor rdi, rsi
    rdi = t55;

    // 0x1404fc9d2: imul rdi, rax
    rdi = t56;

    // 0x1404fc9d6: xor rdi, r8
    rdi = t57;

    // 0x1404fc9ea: xor rcx, rdi
    rcx = t58;

    // 0x1404fc9ef: or rcx, rdx
    rcx = t59;

    // 0x1404fc9f2: sete al
    rax = t60;

    // 0x1404fc9ff: mov rsi, r13
    rsi = v4036;

    // 0x1404fca02: xor rsi, rdx
    rsi = t61;

    // 0x1404fca05: imul rsi, rdx
    rsi = t62;

    // 0x1404fca09: mov rcx, rsi
    rcx = v4269;

    // 0x1404fca0c: shr rcx, 0x3c
    rcx = t63;

    // 0x1404fca10: mov rdi, rsi
    rdi = v4269;

    // 0x1404fca13: shr rdi, 0x20
    rdi = t64;

    // 0x1404fca17: shr rdi, cl
    rdi = t65;

    // 0x1404fca1a: xor rdi, rsi
    rdi = t66;

    // 0x1404fca1d: imul rdi, rdx
    rdi = t67;

    // 0x1404fca21: xor rdi, r8
    rdi = t68;

    // 0x1404fca36: sete bl
    rbx = t69;

    // 0x1404fca39: and ebx, eax
    rbx = t70;

    // 0x1404fca49: mov r8, r13
    r8 = v4036;

    // 0x1404fca4c: mov rsi, r13
    rsi = v4036;

    // 0x1404fca4f: xor rsi, rax
    rsi = t71;

    // 0x1404fca52: imul rsi, rax
    rsi = t72;

    // 0x1404fca56: mov rcx, rsi
    rcx = v4362;

    // 0x1404fca59: shr rcx, 0x3c
    rcx = t73;

    // 0x1404fca5d: mov rdx, rsi
    rdx = v4362;

    // 0x1404fca60: shr rdx, 0x20
    rdx = t74;

    // 0x1404fca64: shr rdx, cl
    rdx = t75;

    // 0x1404fca71: xor r8, rdi
    r8 = t76;

    // 0x1404fca74: imul r8, rdi
    r8 = t77;

    // 0x1404fca78: mov rcx, r8
    rcx = v4400;

    // 0x1404fca7b: shr rcx, 0x3c
    rcx = t78;

    // 0x1404fca7f: mov r9, r8
    r9 = v4400;

    // 0x1404fca82: shr r9, 0x20
    r9 = t79;

    // 0x1404fca86: shr r9, cl
    r9 = t80;

    // 0x1404fca89: xor rdx, rsi
    rdx = t81;

    // 0x1404fca8c: imul rdx, rax
    rdx = t82;

    // 0x1404fca90: xor r9, r8
    r9 = t83;

    // 0x1404fca93: imul r9, rdi
    r9 = t84;

    // 0x1404fca97: mov eax, r9d
    rax = t85;

    // 0x1404fca9a: xor eax, edx
    rax = t86;

    // 0x1404fca9c: xor r9, rdx
    r9 = t87;

    // 0x1404fcaa9: xor rcx, r9
    rcx = t88;

    // 0x1404fcab6: add r14, rcx
    r14 = t89;

    // 0x1404fcabe: and edx, r14d
    rdx = t90;

    // 0x1404fcac6: and ecx, r14d
    rcx = t91;

    // 0x1404fcacf: mov edi, ecx
    rdi = t91;

    // 0x1404fcaec: shr edx, 0xe
    rdx = t92;

    // 0x1404fcaf2: mov r8d, edx
    r8 = t92;

    // 0x1404fcb0c: mov r11, rdx
    r11 = v4600;

    // 0x1404fcb0f: imul r10, rbx
    r10 = t93;

    // 0x1404fcb13: add r10, r15
    r10 = t94;

    // 0x1404fcb22: xor eax, 0x6d832042
    rax = t95;

    // 0x1404fcb2b: mov r15d, dword ptr [r10 + rcx]
    r15 = t96;

    // 0x1404fcb2f: lea ecx, [rax + rdx]
    rcx = t95;

    // 0x1404fcb32: add ecx, 0x4b085a16
    rcx = t97;

    // 0x1404fcb38: mov edi, ecx
    rdi = t97;

    // 0x1404fcb3a: lea r8d, [rcx + r15]
    r8 = t98;

    // 0x1404fcb3e: and ecx, r15d
    rcx = t99;

    // 0x1404fcb41: add ecx, ecx
    rcx = t100;

    // 0x1404fcb43: mov r9d, r8d
    r9 = t98;

    // 0x1404fcb46: sub r8d, ecx
    r8 = t101;

    // 0x1404fcb49: mov ecx, r15d
    rcx = t96;

    // 0x1404fcb51: and ecx, edx
    rcx = t102;

    // 0x1404fcb53: lea ebx, [rax + 0x4b085a16]
    rbx = t103;

    // 0x1404fcb76: and edi, edx
    rdi = t104;

    // 0x1404fcb78: mov r12d, edi
    r12 = t104;

    // 0x1404fcb7b: and r9d, edx
    r9 = t105;

    // 0x1404fcb7e: and r8d, edx
    r8 = t106;

    // 0x1404fcb81: mov eax, r15d
    rax = t96;

    // 0x1404fcb84: shr eax, 0xc
    rax = t107;

    // 0x1404fcb87: mov edi, eax
    rdi = t107;

    // 0x1404fcb89: and edi, edx
    rdi = t108;

    // 0x1404fcb91: mov edi, ebx
    rdi = t103;

    // 0x1404fcb93: shr edi, 0xc
    rdi = t109;

    // 0x1404fcbac: seta r10b
    r10 = t110;

    // 0x1404fcbb2: mov edx, r12d
    rdx = t104;

    // 0x1404fcbbf: seta bl
    rbx = t111;

    // 0x1404fcbc2: add r11d, edi
    r11 = t109;

    // 0x1404fcbc5: add eax, r11d
    rax = t112;

    // 0x1404fcbc8: mov r12, r11
    r12 = v4886;

    // 0x1404fcbcb: mov ecx, r15d
    rcx = t96;

    // 0x1404fcbd5: shr ecx, 0xb
    rcx = t113;

    // 0x1404fcbd8: mov esi, edx
    rsi = t104;

    // 0x1404fcbda: shr esi, 0xb
    rsi = t114;

    // 0x1404fcbdd: add r12d, ebx
    r12 = t115;

    // 0x1404fcbe0: lea r13d, [rsi + r12*2]
    r13 = t116;

    // 0x1404fcbe4: and r13d, ecx
    r13 = t117;

    // 0x1404fcbe7: add eax, ebx
    rax = t118;

    // 0x1404fcbe9: add eax, r10d
    rax = t119;

    // 0x1404fcbec: mov r11d, eax
    r11 = t119;

    // 0x1404fcbf4: and r11d, esi
    r11 = t120;

    // 0x1404fcbf7: mov ecx, r12d
    rcx = t115;

    // 0x1404fcc01: and ecx, esi
    rcx = t121;

    // 0x1404fcc0e: seta sil
    rsi = t122;

    // 0x1404fcc12: add r13d, esi
    r13 = t123;

    // 0x1404fcc15: sub eax, r13d
    rax = t124;

    // 0x1404fcc18: mov r9d, eax
    r9 = t124;

    // 0x1404fcc1b: shl eax, 0xc
    rax = t125;

    // 0x1404fcc1e: or eax, r8d
    rax = t126;

    // 0x1404fcc21: and r9d, edx
    r9 = t127;

    // 0x1404fcc2b: mov edx, r15d
    rdx = t96;

    // 0x1404fcc2e: shr edx, 0x18
    rdx = t128;

    // 0x1404fcc3c: seta r8b
    r8 = t129;

    // 0x1404fcc40: add edi, ebx
    rdi = t130;

    // 0x1404fcc48: sete dil
    rdi = t131;

    // 0x1404fcc4c: and bl, dil
    rbx = t132;

    // 0x1404fcc4f: or bl, r8b
    rbx = t133;

    // 0x1404fcc5a: seta dil
    rdi = t134;

    // 0x1404fcc5e: lea r8d, [r12 + r10]
    r8 = t135;

    // 0x1404fcc69: sete r8b
    r8 = t136;

    // 0x1404fcc6d: shr r14, 0x1c
    r14 = t137;

    // 0x1404fcc76: mov r15d, dword ptr [rbp - 0x80]
    r15 = t92;

    // 0x1404fcc7f: mov r9d, dword ptr [rbp - 0x88]
    r9 = t91;

    // 0x1404fccb3: and r10b, r8b
    r10 = t138;

    // 0x1404fccb6: or r10b, dil
    r10 = t139;

    // 0x1404fccef: add r9b, byte ptr [rbp - 0x38]
    r9 = t140;

    // 0x1404fccf3: add r9b, bl
    r9 = t141;

    // 0x1404fccf6: shr ecx, 0xb
    rcx = t142;

    // 0x1404fccf9: lea edi, [r9 + r9]
    rdi = t143;

    // 0x1404fcd01: or cl, dil
    rcx = t144;

    // 0x1404fcd04: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4648;

    // 0x1404fcd0b: shr edi, 0x17
    rdi = t145;

    // 0x1404fcd0e: and cl, dil
    rcx = t146;

    // 0x1404fcd19: seta bl
    rbx = t147;

    // 0x1404fcd23: sete dil
    rdi = t148;

    // 0x1404fcd27: and sil, dil
    rsi = t149;

    // 0x1404fcd2a: or sil, bl
    rsi = t150;

    // 0x1404fcd2d: add sil, cl
    rsi = t151;

    // 0x1404fcd30: add dl, r9b
    rdx = t152;

    // 0x1404fcd33: add dl, r10b
    rdx = t153;

    // 0x1404fcd36: sub dl, sil
    rdx = t154;

    // 0x1404fcd39: movzx ecx, dl
    rcx = t155;

    // 0x1404fcd3c: shl ecx, 0x18
    rcx = t156;

    // 0x1404fcd44: and eax, ebx
    rax = t157;

    // 0x1404fcd46: or eax, ecx
    rax = t158;

    // 0x1404fcd4c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4622;

    // 0x1404fcd56: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x1404fcd6c: mov rdi, qword ptr [rbp - 8]
    rdi = v2931;

    // 0x1404fcd72: mov rcx, rdi
    rcx = v5529;

    // 0x1404fcda8: add rsi, rax
    rsi = v5597;

    // 0x1404fcdab: imul rsi, qword ptr [rbp - 0x30]
    rsi = t159;

    // 0x1404fcdb0: add rsi, qword ptr [rbp - 0xa8]
    rsi = t160;

    // 0x1404fcdc3: mov eax, dword ptr [rsi + rdx]
    rax = t158;

    // 0x1404fcdc6: mov edx, eax
    rdx = t158;

    // 0x1404fcdce: and edx, r9d
    rdx = t161;

    // 0x1404fcdd6: mov esi, eax
    rsi = t158;

    // 0x1404fcdd8: and esi, ecx
    rsi = t162;

    // 0x1404fcdda: add esi, esi
    rsi = t163;

    // 0x1404fcddc: add ecx, eax
    rcx = t164;

    // 0x1404fcdde: and ecx, r9d
    rcx = t165;

    // 0x1404fcde1: neg esi
    rsi = t166;

    // 0x1404fcde3: add esi, eax
    rsi = t167;

    // 0x1404fcde5: add esi, 0x120
    rsi = t168;

    // 0x1404fcdeb: and esi, r9d
    rsi = t169;

    // 0x1404fcdee: mov r8d, eax
    r8 = t158;

    // 0x1404fcdf1: shr r8d, 0xc
    r8 = t170;

    // 0x1404fcdf5: mov edi, r8d
    rdi = t170;

    // 0x1404fcdf8: and edi, r9d
    rdi = t171;

    // 0x1404fcdfe: adc r8w, 0
    r8 = t172;

    // 0x1404fce03: mov edx, r8d
    rdx = t173;

    // 0x1404fce06: and edx, r9d
    rdx = t174;

    // 0x1404fce0c: sbb r8w, 0
    r8 = t175;

    // 0x1404fce11: and r9d, r8d
    r9 = t176;

    // 0x1404fce14: shl r8d, 0xc
    r8 = t177;

    // 0x1404fce18: or r8d, esi
    r8 = t178;

    // 0x1404fce1b: shr eax, 0x18
    rax = t179;

    // 0x1404fce21: adc al, 0
    rax = t180;

    // 0x1404fce27: sbb al, 0
    rax = t181;

    // 0x1404fce29: movzx eax, al
    rax = t182;

    // 0x1404fce2c: shl eax, 0x18
    rax = t183;

    // 0x1404fce2f: and r8d, ebx
    r8 = t184;

    // 0x1404fce32: or r8d, eax
    r8 = t185;

    // 0x1404fce46: mov r9, qword ptr [rbp - 0x40]
    r9 = v2807;

    // 0x1404fce4d: mov rsi, r10
    rsi = v5595;

    // 0x1404fce50: mov rdx, r10
    rdx = v5595;

    // 0x1404fce53: mov r13, qword ptr [rbp - 0x50]
    r13 = v3770;

    // 0x1404fce5d: mov r12, qword ptr [rbp - 0x58]
    r12 = v3201;

    // 0x1404fce6f: mov r8, rax
    r8 = v5924;

    // 0x1404fce72: mov r10, rax
    r10 = v5924;

    // 0x1404fce75: xor r8, rdi
    r8 = v5926;

    // 0x1404fce7c: mov rcx, r8
    rcx = v5939;

    // 0x1404fce83: mov rax, r8
    rax = v5939;

    // 0x1404fceab: mov rdi, r10
    rdi = v5930;

    // 0x1404fceae: xor rdi, rsi
    rdi = v5989;

    // 0x1404fceb5: mov rcx, rdi
    rcx = v6000;

    // 0x1404fcebc: mov r8, rdi
    r8 = v6000;

    // 0x1404fcec3: shr r8, cl
    r8 = v6015;

    // 0x1404fced0: mov r14, r8
    r14 = v6036;

    // 0x1404fceea: mov rdi, r10
    rdi = v5930;

    // 0x1404fcef1: xor rdi, rax
    rdi = v6058;

    // 0x1404fcef8: mov rcx, rdi
    rcx = v6080;

    // 0x1404fceff: mov r8, rdi
    r8 = v6080;

    // 0x1404fcf26: or rcx, rsi
    rcx = v6051;

    // 0x1404fcf36: mov rdi, r10
    rdi = v5930;

    // 0x1404fcf39: xor rdi, rsi
    rdi = v6163;

    // 0x1404fcf40: mov rcx, rdi
    rcx = v6174;

    // 0x1404fcf47: mov r8, rdi
    r8 = v6174;

    // 0x1404fcf4e: shr r8, cl
    r8 = v6189;

    // 0x1404fcf79: imul r10, r11
    r10 = v5970;

    // 0x1404fcfb3: imul r14, rax
    r14 = v6314;

    // 0x1404fcfed: mov r9, rax
    r9 = v6381;

    // 0x1404fcff0: xor r9, r8
    r9 = v6383;

    // 0x1404fcff7: mov rcx, r9
    rcx = v6394;

    // 0x1404fcffe: mov rsi, r9
    rsi = v6394;

    // 0x1404fd026: mov r8, rax
    r8 = v6381;

    // 0x1404fd029: xor r8, rdi
    r8 = v6444;

    // 0x1404fd030: mov rcx, r8
    rcx = v6455;

    // 0x1404fd037: mov rdx, r8
    rdx = v6455;

    // 0x1404fd062: mov r8, rax
    r8 = v6381;

    // 0x1404fd06c: xor r8, rsi
    r8 = v6511;

    // 0x1404fd073: mov rcx, r8
    rcx = v6533;

    // 0x1404fd07a: mov r9, r8
    r9 = v6533;

    // 0x1404fd081: shr r9, cl
    r9 = v6548;

    // 0x1404fd0a4: or rcx, rdi
    rcx = v6504;

    // 0x1404fd0b5: xor rax, rdi
    rax = v6616;

    // 0x1404fd0bc: mov rcx, rax
    rcx = v6625;

    // 0x1404fd0c3: mov r9, rax
    r9 = v6625;

    // 0x1404fd0ff: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2807;

    // 0x1404fd116: imul r15, rax
    r15 = v6425;

    // 0x1404fd11d: add r15, r11
    r15 = v6733;

    // 0x1404fd120: imul rcx, qword ptr [rbp - 0x30]
    rcx = t186;

    // 0x1404fd125: add rcx, r11
    rcx = v6753;

    // 0x1404fd132: sub rcx, r14
    rcx = t187;

    // 0x1404fd13d: sub rcx, r15
    rcx = v6789;

    // 0x1404fd140: add rbx, r15
    rbx = v6797;

    // 0x1404fd148: add rbx, rcx
    rbx = v6817;

    // 0x1404fd152: mov rcx, r12
    rcx = v5922;

    // 0x1404fd155: mov rax, r12
    rax = v5922;

    // 0x1404fd15c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3809;

    // 0x1404fd164: mov r14, rdx
    r14 = v6859;

    // 0x1404fd167: shr r14, 0x28
    r14 = t188;

    // 0x1404fd16f: add r14, rax
    r14 = v6861;

    // 0x1404fd185: mov r11, qword ptr [rbp - 0x70]
    r11 = v2792;

    // 0x1404fd19c: and rax, rdx
    rax = t189;

    // 0x1404fd1a2: mov r15, r14
    r15 = v6878;

    // 0x1404fd1ad: add r14, rax
    r14 = v6924;

    // 0x1404fd1c4: mov rax, r11
    rax = v6897;

    // 0x1404fd1cb: mov rdx, r14
    rdx = v6945;

    // 0x1404fd1da: mov rsi, r11
    rsi = v6897;

    // 0x1404fd1e1: mov rdi, r14
    rdi = v6945;

    // 0x1404fd21e: mov r13, r14
    r13 = v6945;

    // 0x1404fd228: mov rcx, r11
    rcx = v6897;

    // 0x1404fd28e: or rdx, r13
    rdx = v7344;

    // 0x1404fd295: mov rax, qword ptr [rbp - 0x100]
    rax = v3783;

    // 0x1404fd2b0: imul rax, qword ptr [rbp - 0x18]
    rax = v7390;

    // 0x1404fd2bf: mov r14, qword ptr [rbp - 0x40]
    r14 = v2807;

    // 0x1404fd2ee: sub rdi, rsi
    rdi = v7448;

    // 0x1404fd301: add rax, rsi
    rax = v7478;

    // 0x1404fd311: mov r8, rcx
    r8 = v7496;

    // 0x1404fd323: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5930;

    // 0x1404fd327: xor rdi, rax
    rdi = v7510;

    // 0x1404fd32e: mov rcx, rdi
    rcx = v7521;

    // 0x1404fd335: mov rsi, rdi
    rsi = v7521;

    // 0x1404fd33f: add r8, rdx
    r8 = v7504;

    // 0x1404fd351: mov r10, rsi
    r10 = v7580;

    // 0x1404fd362: mov rax, qword ptr [rbp - 0x58]
    rax = v3201;

    // 0x1404fd366: mov rdi, rax
    rdi = v7602;

    // 0x1404fd369: xor rdi, rdx
    rdi = v7600;

    // 0x1404fd370: mov rcx, rdi
    rcx = v7613;

    // 0x1404fd377: mov rsi, rdi
    rsi = v7613;

    // 0x1404fd38b: mov r9, rax
    r9 = v7602;

    // 0x1404fd38e: mov rbx, rax
    rbx = v7602;

    // 0x1404fd391: xor r9, r8
    r9 = v7642;

    // 0x1404fd398: mov rcx, r9
    rcx = v7655;

    // 0x1404fd39f: mov rax, r9
    rax = v7655;

    // 0x1404fd3d1: mov rdi, rbx
    rdi = v7646;

    // 0x1404fd3d4: xor rdi, rsi
    rdi = v7722;

    // 0x1404fd3db: mov rcx, rdi
    rcx = v7733;

    // 0x1404fd3e2: mov r8, rdi
    r8 = v7733;

    // 0x1404fd40d: mov r8, rbx
    r8 = v7646;

    // 0x1404fd410: xor r8, rsi
    r8 = v7789;

    // 0x1404fd417: mov rcx, r8
    rcx = v7800;

    // 0x1404fd41e: mov r9, r8
    r9 = v7800;

    // 0x1404fd45d: mov r10, rax
    r10 = v7884;

    // 0x1404fd46e: mov r13, qword ptr [rbp - 0x110]
    r13 = v3757;

    // 0x1404fd475: mov rdi, r13
    rdi = v7906;

    // 0x1404fd478: xor rdi, rax
    rdi = t190;

    // 0x1404fd47b: imul rdi, rax
    rdi = t191;

    // 0x1404fd47f: mov rcx, rdi
    rcx = v7917;

    // 0x1404fd482: shr rcx, 0x3c
    rcx = t192;

    // 0x1404fd486: mov rdx, rdi
    rdx = v7917;

    // 0x1404fd489: shr rdx, 0x20
    rdx = t193;

    // 0x1404fd48d: shr rdx, cl
    rdx = t194;

    // 0x1404fd49a: mov r9, r13
    r9 = v7906;

    // 0x1404fd49d: xor r9, r8
    r9 = t195;

    // 0x1404fd4a0: imul r9, r8
    r9 = t196;

    // 0x1404fd4a4: mov rcx, r9
    rcx = v7957;

    // 0x1404fd4a7: shr rcx, 0x3c
    rcx = t197;

    // 0x1404fd4ab: mov r15, r9
    r15 = v7957;

    // 0x1404fd4ae: shr r15, 0x20
    r15 = t198;

    // 0x1404fd4b2: shr r15, cl
    r15 = t199;

    // 0x1404fd4b5: xor rdx, rdi
    rdx = t200;

    // 0x1404fd4b8: imul rdx, rax
    rdx = t201;

    // 0x1404fd4bc: xor r15, r9
    r15 = t202;

    // 0x1404fd4bf: imul r15, r8
    r15 = t203;

    // 0x1404fd4c3: xor rdx, r15
    rdx = t204;

    // 0x1404fd4d0: xor rax, rdx
    rax = t205;

    // 0x1404fd4dd: mov rdi, r13
    rdi = v7906;

    // 0x1404fd4e0: xor rdi, rdx
    rdi = t206;

    // 0x1404fd4e3: imul rdi, rdx
    rdi = t207;

    // 0x1404fd4e7: mov rcx, rdi
    rcx = v8035;

    // 0x1404fd4ea: shr rcx, 0x3c
    rcx = t208;

    // 0x1404fd4ee: mov r8, rdi
    r8 = v8035;

    // 0x1404fd4f1: shr r8, 0x20
    r8 = t209;

    // 0x1404fd4f5: shr r8, cl
    r8 = t210;

    // 0x1404fd4f8: xor r8, rdi
    r8 = t211;

    // 0x1404fd4fb: imul r8, rdx
    r8 = t212;

    // 0x1404fd4ff: xor r8, r15
    r8 = t213;

    // 0x1404fd50c: xor rdi, r8
    rdi = t214;

    // 0x1404fd519: mov r8, r13
    r8 = v7906;

    // 0x1404fd51c: xor r8, rdx
    r8 = t215;

    // 0x1404fd51f: imul r8, rdx
    r8 = t216;

    // 0x1404fd523: mov rcx, r8
    rcx = v8102;

    // 0x1404fd526: shr rcx, 0x3c
    rcx = t217;

    // 0x1404fd52a: mov r9, r8
    r9 = v8102;

    // 0x1404fd52d: shr r9, 0x20
    r9 = t218;

    // 0x1404fd531: shr r9, cl
    r9 = t219;

    // 0x1404fd534: or rdi, rax
    rdi = t220;

    // 0x1404fd537: xor r9, r8
    r9 = t221;

    // 0x1404fd53a: imul r9, rdx
    r9 = t222;

    // 0x1404fd53e: xor r9, r15
    r9 = t223;

    // 0x1404fd54b: xor rcx, r9
    rcx = t224;

    // 0x1404fd54e: imul r11, r10
    r11 = v7865;

    // 0x1404fd552: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6274;

    // 0x1404fd56b: imul rax, rdx
    rax = v8182;

    // 0x1404fd572: or rcx, rdi
    rcx = t225;

    // 0x1404fd575: sete r8b
    r8 = t226;

    // 0x1404fd579: mov rbx, r8
    rbx = v8210;

    // 0x1404fd586: mov r8, r13
    r8 = v7906;

    // 0x1404fd589: xor r8, rdi
    r8 = t227;

    // 0x1404fd58c: imul r8, rdi
    r8 = t228;

    // 0x1404fd590: mov rcx, r8
    rcx = v8225;

    // 0x1404fd593: shr rcx, 0x3c
    rcx = t229;

    // 0x1404fd597: mov r9, r8
    r9 = v8225;

    // 0x1404fd59a: shr r9, 0x20
    r9 = t230;

    // 0x1404fd59e: shr r9, cl
    r9 = t231;

    // 0x1404fd5a1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5625;

    // 0x1404fd5ac: mov r12d, dword ptr [rbp - 0xa8]
    r12 = t185;

    // 0x1404fd5b7: and ebx, esi
    rbx = t232;

    // 0x1404fd5b9: xor r9, r8
    r9 = t233;

    // 0x1404fd5bc: imul r9, rdi
    r9 = t234;

    // 0x1404fd5c0: xor r9, r15
    r9 = t235;

    // 0x1404fd5c6: sub r9, rax
    r9 = t236;

    // 0x1404fd5d3: add r12, r9
    r12 = t237;

    // 0x1404fd5d6: imul r12, rbx
    r12 = t238;

    // 0x1404fd5da: mov r15, rbx
    r15 = v8268;

    // 0x1404fd5dd: add r12, rax
    r12 = t239;

    // 0x1404fd5ea: mov rax, r13
    rax = v7906;

    // 0x1404fd5ed: xor rax, rdi
    rax = t240;

    // 0x1404fd5f0: imul rax, rdi
    rax = t241;

    // 0x1404fd5f4: mov rcx, rax
    rcx = v8344;

    // 0x1404fd5f7: shr rcx, 0x3c
    rcx = t242;

    // 0x1404fd5fb: mov rsi, rax
    rsi = v8344;

    // 0x1404fd5fe: shr rsi, 0x20
    rsi = t243;

    // 0x1404fd602: shr rsi, cl
    rsi = t244;

    // 0x1404fd605: xor rsi, rax
    rsi = t245;

    // 0x1404fd612: mov r9, r13
    r9 = v7906;

    // 0x1404fd615: xor r9, r8
    r9 = t246;

    // 0x1404fd618: imul r9, r8
    r9 = t247;

    // 0x1404fd61c: mov rcx, r9
    rcx = v8391;

    // 0x1404fd61f: shr rcx, 0x3c
    rcx = t248;

    // 0x1404fd623: mov rax, r9
    rax = v8391;

    // 0x1404fd626: shr rax, 0x20
    rax = t249;

    // 0x1404fd62a: shr rax, cl
    rax = t250;

    // 0x1404fd62d: imul rsi, rdi
    rsi = t251;

    // 0x1404fd631: xor rax, r9
    rax = t252;

    // 0x1404fd634: imul rax, r8
    rax = t253;

    // 0x1404fd638: xor rsi, rax
    rsi = t254;

    // 0x1404fd645: mov r8, r13
    r8 = v7906;

    // 0x1404fd648: xor r8, rdi
    r8 = t255;

    // 0x1404fd64b: imul r8, rdi
    r8 = t256;

    // 0x1404fd64f: mov rcx, r8
    rcx = v8453;

    // 0x1404fd652: shr rcx, 0x3c
    rcx = t257;

    // 0x1404fd656: mov r9, r8
    r9 = v8453;

    // 0x1404fd659: shr r9, 0x20
    r9 = t258;

    // 0x1404fd65d: shr r9, cl
    r9 = t259;

    // 0x1404fd66a: xor rcx, rsi
    rcx = t260;

    // 0x1404fd66d: xor r9, r8
    r9 = t261;

    // 0x1404fd670: imul r9, rdi
    r9 = t262;

    // 0x1404fd674: xor r9, rax
    r9 = t263;

    // 0x1404fd681: xor rsi, r9
    rsi = t264;

    // 0x1404fd684: or rsi, rcx
    rsi = t265;

    // 0x1404fd691: mov r8, r13
    r8 = v7906;

    // 0x1404fd694: xor r8, rdi
    r8 = t266;

    // 0x1404fd697: imul r8, rdi
    r8 = t267;

    // 0x1404fd69b: mov rcx, r8
    rcx = v8536;

    // 0x1404fd69e: shr rcx, 0x3c
    rcx = t268;

    // 0x1404fd6a2: mov r9, r8
    r9 = v8536;

    // 0x1404fd6a5: shr r9, 0x20
    r9 = t269;

    // 0x1404fd6a9: shr r9, cl
    r9 = t270;

    // 0x1404fd6ac: xor r9, r8
    r9 = t271;

    // 0x1404fd6af: imul r9, rdi
    r9 = t272;

    // 0x1404fd6b3: xor r9, rax
    r9 = t273;

    // 0x1404fd6c0: xor rcx, r9
    rcx = t274;

    // 0x1404fd6c3: mov rdi, qword ptr [rbp - 8]
    rdi = v6343;

    // 0x1404fd6d6: sub rax, r12
    rax = t275;

    // 0x1404fd6e5: or rcx, rsi
    rcx = t276;

    // 0x1404fd6ed: sete cl
    rcx = t277;

    // 0x1404fd6f0: or ecx, dword ptr [rbp - 0x88]
    rcx = t278;

    // 0x1404fd6f8: mov r10, rcx
    r10 = v8649;

    // 0x1404fd709: mov r8, qword ptr [rbp - 0x98]
    r8 = v6381;

    // 0x1404fd710: xor r8, rdi
    r8 = v8669;

    // 0x1404fd717: mov rcx, r8
    rcx = v8680;

    // 0x1404fd71e: mov rsi, r8
    rsi = v8680;

    // 0x1404fd736: sub rsi, r12
    rsi = t279;

    // 0x1404fd739: sub rsi, rax
    rsi = v8727;

    // 0x1404fd746: mov r9, qword ptr [rbp - 0x68]
    r9 = v2885;

    // 0x1404fd74a: xor r9, r8
    r9 = t280;

    // 0x1404fd74d: imul r9, r8
    r9 = t281;

    // 0x1404fd751: mov rcx, r9
    rcx = v8754;

    // 0x1404fd754: shr rcx, 0x3c
    rcx = t282;

    // 0x1404fd758: mov rdi, r9
    rdi = v8754;

    // 0x1404fd75b: shr rdi, 0x20
    rdi = t283;

    // 0x1404fd75f: shr rdi, cl
    rdi = t284;

    // 0x1404fd76c: add rcx, rsi
    rcx = t285;

    // 0x1404fd76f: xor rdi, r9
    rdi = t286;

    // 0x1404fd772: imul rdi, r8
    rdi = t287;

    // 0x1404fd776: xor rdi, qword ptr [rbp - 0xb8]
    rdi = t288;

    // 0x1404fd785: add r9, r12
    r9 = v8325;

    // 0x1404fd788: sub rdi, r12
    rdi = t289;

    // 0x1404fd78b: sub rdi, rax
    rdi = v8825;

    // 0x1404fd78e: sub rdi, rcx
    rdi = v8833;

    // 0x1404fd791: mov rax, qword ptr [rbp - 0x28]
    rax = v2848;

    // 0x1404fd795: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4331;

    // 0x1404fd7ac: sub rcx, r9
    rcx = t290;

    // 0x1404fd7ba: sub rdi, rcx
    rdi = v8841;

    // 0x1404fd7c7: add rax, rdi
    rax = t291;

    // 0x1404fd7ca: add r9, qword ptr [rbp - 0xf8]
    r9 = t292;

    // 0x1404fd7d1: add r9, rcx
    r9 = v8923;

    // 0x1404fd7d8: add r9, rax
    r9 = v8931;

    // 0x1404fd7e5: and rcx, r13
    rcx = t293;

    // 0x1404fd7e8: add rcx, rcx
    rcx = t294;

    // 0x1404fd7f5: add rax, r13
    rax = t295;

    // 0x1404fd7f8: mov rsi, rax
    rsi = v8970;

    // 0x1404fd7fb: sub rax, rcx
    rax = t296;

    // 0x1404fd808: mov r8, r13
    r8 = v7906;

    // 0x1404fd80b: and r8, rcx
    r8 = t297;

    // 0x1404fd80e: and rsi, rcx
    rsi = t298;

    // 0x1404fd811: mov rdi, r13
    rdi = v7906;

    // 0x1404fd814: shr rdi, 0x2a
    rdi = t299;

    // 0x1404fd818: mov r10, r13
    r10 = v7906;

    // 0x1404fd81b: shr r10, 0x29
    r10 = t300;

    // 0x1404fd81f: and r10d, 0x3548d5
    r10 = t301;

    // 0x1404fd829: adc edi, 0
    rdi = t302;

    // 0x1404fd82c: and rax, rcx
    rax = t303;

    // 0x1404fd832: sbb edi, r10d
    rdi = t304;

    // 0x1404fd83f: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6829;

    // 0x1404fd846: mov r8, qword ptr [rbp - 0x48]
    r8 = v7550;

    // 0x1404fd84e: add edi, 0x3aa46a
    rdi = t305;

    // 0x1404fd854: shl rdi, 0x2a
    rdi = t306;

    // 0x1404fd858: or rdi, rax
    rdi = t307;

    // 0x1404fd85b: mov r8, r15
    r8 = v8323;

    // 0x1404fd85e: or r8, rdx
    r8 = t308;

    // 0x1404fd872: mov r10, qword ptr [rbp - 0x120]
    r10 = v3731;

    // 0x1404fd879: imul rbx, r10
    rbx = t309;

    // 0x1404fd87d: sub r10, rdi
    r10 = t310;

    // 0x1404fd880: mov rax, qword ptr [rbp - 0x20]
    rax = v7884;

    // 0x1404fd884: imul rax, r10
    rax = v9141;

    // 0x1404fd895: add rdi, rax
    rdi = t311;

    // 0x1404fd898: sub rcx, rdi
    rcx = t312;

    // 0x1404fd8a5: add r11, rcx
    r11 = t313;

    // 0x1404fd8b2: mov rdx, r13
    rdx = v7906;

    // 0x1404fd8b5: and rdx, r15
    rdx = t314;

    // 0x1404fd8b8: add rdx, rdx
    rdx = t315;

    // 0x1404fd8bb: add r15, r13
    r15 = t316;

    // 0x1404fd8be: mov rcx, r15
    rcx = v9209;

    // 0x1404fd8c1: sub r15, rdx
    r15 = t317;

    // 0x1404fd8ce: mov rdx, r13
    rdx = v7906;

    // 0x1404fd8d1: and rdx, rsi
    rdx = t318;

    // 0x1404fd8d4: and rcx, rsi
    rcx = t319;

    // 0x1404fd8d7: and r15, rsi
    r15 = t320;

    // 0x1404fd8da: imul r11, r8
    r11 = t321;

    // 0x1404fd8de: sub rbx, rdi
    rbx = t322;

    // 0x1404fd8e1: sub rbx, r11
    rbx = t323;

    // 0x1404fd8e9: mov rsi, r13
    rsi = v7906;

    // 0x1404fd8ec: shr rsi, 0x25
    rsi = t324;

    // 0x1404fd8f0: mov r8, r13
    r8 = v7906;

    // 0x1404fd8f3: shr r8, 0x24
    r8 = t325;

    // 0x1404fd8f7: and r8d, 0x508e48c
    r8 = t326;

    // 0x1404fd904: seta r12b
    r12 = t327;

    // 0x1404fd908: or r12d, r8d
    r12 = t328;

    // 0x1404fd90e: adc esi, 0
    rsi = t329;

    // 0x1404fd911: sub esi, r12d
    rsi = t330;

    // 0x1404fd914: add esi, 0x6847246
    rsi = t331;

    // 0x1404fd91a: shl rsi, 0x25
    rsi = t332;

    // 0x1404fd91e: sub r15, rdi
    r15 = t333;

    // 0x1404fd921: add r15, rsi
    r15 = t334;

    // 0x1404fd924: add rax, r11
    rax = t335;

    // 0x1404fd927: sub r10, rax
    r10 = t336;

    // 0x1404fd92a: sub r15, r11
    r15 = t337;

    // 0x1404fd92d: sub r15, rbx
    r15 = v9401;

    // 0x1404fd935: sub r10, rbx
    r10 = v9393;

    // 0x1404fd938: sub r10, r15
    r10 = v9421;

    // 0x1404fd93b: mov r12, qword ptr [rbp - 0x28]
    r12 = v8888;

    // 0x1404fd950: sub rax, rdi
    rax = t338;

    // 0x1404fd953: sub rax, r11
    rax = t339;

    // 0x1404fd956: sub rax, rbx
    rax = v9460;

    // 0x1404fd959: sub rax, r15
    rax = v9468;

    // 0x1404fd95c: sub rax, r10
    rax = v9476;

    // 0x1404fd969: add rcx, rax
    rcx = t340;

    // 0x1404fd96c: add r11, rdi
    r11 = t341;

    // 0x1404fd96f: add r11, rbx
    r11 = v9502;

    // 0x1404fd972: add r11, r15
    r11 = v9510;

    // 0x1404fd975: add r11, r10
    r11 = v9518;

    // 0x1404fd978: mov r14, qword ptr [rbp - 0x30]
    r14 = v8853;

    // 0x1404fd980: add r11, rcx
    r11 = v9526;

    // 0x1404fd983: mov r10, r13
    r10 = v7906;

    // 0x1404fd986: mov ebx, r10d
    rbx = t342;

    // 0x1404fd98e: and ebx, esi
    rbx = t343;

    // 0x1404fd990: mov eax, r10d
    rax = t344;

    // 0x1404fd993: and eax, 0x29eb4e0
    rax = t345;

    // 0x1404fd998: add eax, eax
    rax = t346;

    // 0x1404fd99a: lea r8d, [r13 + 0xa9eb4e0]
    r8 = t347;

    // 0x1404fd9a1: and r8d, esi
    r8 = t348;

    // 0x1404fd9a4: neg eax
    rax = t349;

    // 0x1404fd9a6: add eax, r13d
    rax = t350;

    // 0x1404fd9a9: add eax, 0xa9eb4e0
    rax = t351;

    // 0x1404fd9ae: and eax, esi
    rax = t352;

    // 0x1404fd9b0: mov rcx, r13
    rcx = v7906;

    // 0x1404fd9b3: shr rcx, 0x1c
    rcx = t353;

    // 0x1404fd9b7: mov edx, ecx
    rdx = t354;

    // 0x1404fd9b9: and edx, esi
    rdx = t355;

    // 0x1404fd9c1: mov rdi, r13
    rdi = v7906;

    // 0x1404fd9c4: shr rdi, 0x1b
    rdi = t356;

    // 0x1404fd9c8: and edi, 0xbe7258b
    rdi = t357;

    // 0x1404fd9d3: seta sil
    rsi = t358;

    // 0x1404fd9da: adc ecx, 0x5f392c5
    rcx = t359;

    // 0x1404fd9e0: mov r8d, ecx
    r8 = t359;

    // 0x1404fd9e3: sub r8d, edi
    r8 = t360;

    // 0x1404fd9e6: sub r8d, esi
    r8 = t361;

    // 0x1404fd9e9: mov ebx, r8d
    rbx = t361;

    // 0x1404fd9ec: shl r8, 0x1c
    r8 = t362;

    // 0x1404fd9f0: or rax, r8
    rax = t363;

    // 0x1404fd9f3: and ebx, r15d
    rbx = t364;

    // 0x1404fd9f6: and ecx, r15d
    rcx = t365;

    // 0x1404fd9f9: mov r8, r13
    r8 = v7906;

    // 0x1404fd9fc: shr r8, 0x38
    r8 = t366;

    // 0x1404fda00: shr r10, 0x37
    r10 = t367;

    // 0x1404fda04: and r10b, 0x7e
    r10 = t368;

    // 0x1404fda08: add edi, esi
    rdi = t369;

    // 0x1404fda0a: neg edi
    rdi = t370;

    // 0x1404fda12: sete dil
    rdi = t371;

    // 0x1404fda16: and sil, dil
    rsi = t372;

    // 0x1404fda1b: seta bl
    rbx = t373;

    // 0x1404fda1e: or bl, sil
    rbx = t374;

    // 0x1404fda21: or bl, r10b
    rbx = t375;

    // 0x1404fda30: lea rdx, [rcx + r9 + 0xc4c7]
    rdx = t376;

    // 0x1404fda3c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2673;

    // 0x1404fda4a: adc r8b, 0
    r8 = t377;

    // 0x1404fda58: and rax, rcx
    rax = t378;

    // 0x1404fda5b: sub r8b, bl
    r8 = t379;

    // 0x1404fda5e: add r8b, 0x3f
    r8 = t380;

    // 0x1404fda62: movzx ecx, r8b
    rcx = t381;

    // 0x1404fda66: shl rcx, 0x38
    rcx = t382;

    // 0x1404fda6a: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3744;

    // 0x1404fda71: sub rax, rsi
    rax = t383;

    // 0x1404fda74: add rax, rcx
    rax = t384;

    // 0x1404fda7b: add rax, rsi
    rax = v9926;

    // 0x1404fda8c: mov r9, qword ptr [rbp - 0x40]
    r9 = v2807;

    // 0x1404fda93: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3796;

    // 0x1404fda9a: sub rax, rsi
    rax = t385;

    // 0x1404fdaa7: add rcx, rax
    rcx = t386;

    // 0x1404fdaae: add rcx, rsi
    rcx = v9978;

    // 0x1404fdab8: mov rbx, rdi
    rbx = v9858;

    // 0x1404fdabb: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3201;

    // 0x1404fdabf: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7358;

    // 0x1404fdac3: sub rdx, rdi
    rdx = v10025;

    // 0x1404fdac6: mov r11, qword ptr [rbp - 0xb8]
    r11 = v9115;

    // 0x1404fdacd: imul rdx, r11
    rdx = t387;

    // 0x1404fdadf: sub rax, rdx
    rax = t388;

    // 0x1404fdae2: mov r10, qword ptr [rbp - 0x18]
    r10 = v8613;

    // 0x1404fdaea: add rax, rdx
    rax = v10037;

    // 0x1404fdaff: lea rcx, [rax + rdi]
    rcx = v10061;

    // 0x1404fdb03: neg rax
    rax = t389;

    // 0x1404fdb06: mov rsi, rax
    rsi = v10077;

    // 0x1404fdb09: sub rax, rdi
    rax = v10077;

    // 0x1404fdb0c: mov r8, qword ptr [rbp - 0x118]
    r8 = v4937;

    // 0x1404fdb13: shl r8d, 0xc
    r8 = t390;

    // 0x1404fdb17: add r8d, dword ptr [rbp - 0xe8]
    r8 = t391;

    // 0x1404fdb23: and r8d, edi
    r8 = t392;

    // 0x1404fdb26: movzx edi, byte ptr [rbp - 0x38]
    rdi = t393;

    // 0x1404fdb2a: shl edi, 0x18
    rdi = t394;

    // 0x1404fdb2d: or r8d, edi
    r8 = t395;

    // 0x1404fdb30: add rdx, rax
    rdx = t396;

    // 0x1404fdb33: add r8, rax
    r8 = t397;

    // 0x1404fdb3b: add rcx, rsi
    rcx = v10075;

    // 0x1404fdb3e: sub rdx, rsi
    rdx = v10143;

    // 0x1404fdb41: sub r8, rsi
    r8 = v10151;

    // 0x1404fdb48: add rcx, rdx
    rcx = v10163;

    // 0x1404fdb4b: sub r8, rdx
    r8 = v10179;

    // 0x1404fdb52: add r8, rcx
    r8 = v10191;

    // 0x1404fdb66: mov rdx, r9
    rdx = v9969;

    // 0x1404fdb6c: mov rax, qword ptr [rbp - 0x60]
    rax = v3809;

    // 0x1404fdb70: sub rax, r12
    rax = t398;

    // 0x1404fdb7d: add rbx, rax
    rbx = t399;

    // 0x1404fdb80: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2794;

    // 0x1404fdb87: sub r9, qword ptr [rbp - 0xf0]
    r9 = t400;

    // 0x1404fdb98: lea rdi, [r9 + rcx]
    rdi = t401;

    // 0x1404fdb9c: mov r8, qword ptr [rbp - 0x20]
    r8 = v7884;

    // 0x1404fdba0: imul rdi, r8
    rdi = v10273;

    // 0x1404fdbb1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3832;

    // 0x1404fdbb8: add rdx, rdi
    rdx = t402;

    // 0x1404fdbbb: sub rax, rdx
    rax = t403;

    // 0x1404fdbc8: add r15, rax
    r15 = t404;

    // 0x1404fdbcb: imul r15, r11
    r15 = t405;

    // 0x1404fdbcf: sub r9, rdi
    r9 = t406;

    // 0x1404fdbd2: sub r9, r15
    r9 = t407;

    // 0x1404fdbd5: mov rax, rcx
    rax = v10271;

    // 0x1404fdbd8: add rax, r9
    rax = t408;

    // 0x1404fdbed: mov rax, r10
    rax = v10055;

    // 0x1404fdc50: mov rdx, r8
    rdx = v10275;

    // 0x1404fdc53: imul rsi, r8
    rsi = v10447;

    // 0x1404fdc64: mov rcx, r11
    rcx = v10035;

    // 0x1404fdc67: imul r13, r11
    r13 = t409;

    // 0x1404fdc6b: sub rsi, r13
    rsi = t410;

    // 0x1404fdc78: add r8, rsi
    r8 = t411;

    // 0x1404fdc7f: mov r11, qword ptr [rbp - 0x28]
    r11 = v8888;

    // 0x1404fdc83: or rax, r11
    rax = v10493;

    // 0x1404fdc86: or rax, rcx
    rax = v10465;

    // 0x1404fdc96: or rax, rdx
    rax = t412;

    // 0x1404fdc99: mov rdx, qword ptr [rbp - 8]
    rdx = v8649;

    // 0x1404fdc9d: or rax, rdx
    rax = v10519;

    // 0x1404fdca0: or rax, r14
    rax = v10528;

    // 0x1404fdca3: imul rbx, rax
    rbx = t413;

    // 0x1404fdca7: add rcx, rbx
    rcx = t414;

    // 0x1404fdcaa: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2673;

    // 0x1404fdcb8: imul rax, qword ptr [rbp - 0x140]
    rax = t415;

    // 0x1404fdcca: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3850;

    // 0x1404fdcd4: add rax, rcx
    rax = t416;

    // 0x1404fdcef: sub rax, r15
    rax = t417;

    // 0x1404fdcf2: sub rax, rdi
    rax = t418;

    // 0x1404fdcf5: mov r12, qword ptr [rbp - 0x58]
    r12 = v10348;

    // 0x1404fdcf9: sub rax, r12
    rax = v10627;

    // 0x1404fdd06: add rbx, rax
    rbx = t419;

    // 0x1404fdd11: mov rdx, r12
    rdx = v10635;

    // 0x1404fdd14: sub r9, rax
    r9 = v10330;

    // 0x1404fdd21: add r12, r9
    r12 = t420;

    // 0x1404fdd24: mov r9, qword ptr [rbp - 0x148]
    r9 = v3865;

    // 0x1404fdd2f: sub r9, r15
    r9 = t421;

    // 0x1404fdd32: sub r9, rdi
    r9 = t422;

    // 0x1404fdd35: sub r9, rdx
    r9 = v10699;

    // 0x1404fdd38: sub r9, rbx
    r9 = v10707;

    // 0x1404fdd3b: add rdi, rcx
    rdi = t423;

    // 0x1404fdd3e: add rdi, r15
    rdi = t424;

    // 0x1404fdd41: add rdi, rax
    rdi = v10731;

    // 0x1404fdd44: mov rdx, r11
    rdx = v10493;

    // 0x1404fdd4b: sub r9, r12
    r9 = v10715;

    // 0x1404fdd4e: add rdi, r12
    rdi = v10739;

    // 0x1404fdd51: mov r11, qword ptr [rbp - 0x30]
    r11 = v8853;

    // 0x1404fdd59: add rdi, r9
    rdi = v10761;

    // 0x1404fdd6d: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3718;

    // 0x1404fdd77: add rax, qword ptr [rbp - 0x38]
    rax = v10798;

    // 0x1404fdd85: add rcx, qword ptr [rbp - 0x60]
    rcx = v10814;

    // 0x1404fdd8d: mov r9, rdx
    r9 = v10747;

    // 0x1404fdd90: add rcx, rax
    rcx = v10816;

    // 0x1404fdda4: add rax, qword ptr [rbp - 0xc8]
    rax = v10849;

    // 0x1404fddbc: add rax, qword ptr [rbp - 0xc0]
    rax = v10870;

    // 0x1404fddca: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7580;

    // 0x1404fddde: add rax, r10
    rax = v10903;

    // 0x1404fddf2: imul rdx, qword ptr [rbp - 0x20]
    rdx = v10930;

    // 0x1404fddf7: sub rsi, r8
    rsi = v10471;

    // 0x1404fde04: add rax, rsi
    rax = t425;

    // 0x1404fde0c: sub rsi, rax
    rsi = v10936;

    // 0x1404fde19: add rcx, rsi
    rcx = t426;

    // 0x1404fde20: sub rsi, rcx
    rsi = v10958;

    // 0x1404fde23: mov rdi, rcx
    rdi = v10976;

    // 0x1404fde30: add rcx, rsi
    rcx = t427;

    // 0x1404fde3e: add rdx, r13
    rdx = t428;

    // 0x1404fde41: add rdx, r8
    rdx = v11012;

    // 0x1404fde44: add rdx, rax
    rdx = v11020;

    // 0x1404fde47: add rdx, rdi
    rdx = v11028;

    // 0x1404fde4a: add rdx, rcx
    rdx = v11036;

    // 0x1404fde57: add rax, rdx
    rax = t429;

    // 0x1404fde5a: add rax, qword ptr [rbp - 0x68]
    rax = t430;

    // 0x1404fde5e: mov r12, r14
    r12 = v10554;

    // 0x1404fde68: pop rbp
    rbp = v2057;

    // 0x1403fae9b: mov rsp, r12
    rsp = v11070;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9540;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9948;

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
    r9 = v10002;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10211;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10546;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10583;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10775;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403faeab: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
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
    *(uint8_t*)0x7fff001fee77 = t438;
    *(uint8_t*)0x7fff001fee76 = t439;
    *(uint8_t*)0x7fff001fee75 = t440;
    *(uint8_t*)0x7fff001fee74 = t441;
    *(uint8_t*)0x7fff001fee73 = t442;
    *(uint8_t*)0x7fff001fee72 = t443;
    *(uint8_t*)0x7fff001fee71 = t444;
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
    *(uint8_t*)0x7fff001fee97 = t445;
    *(uint8_t*)0x7fff001fee96 = t446;
    *(uint8_t*)0x7fff001fee95 = t447;
    *(uint8_t*)0x7fff001fee94 = t448;
    *(uint8_t*)0x7fff001fee93 = t449;
    *(uint8_t*)0x7fff001fee92 = t450;
    *(uint8_t*)0x7fff001fee91 = t451;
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
    *(uint8_t*)0x7fff001feecf = t452;
    *(uint8_t*)0x7fff001feece = t453;
    *(uint8_t*)0x7fff001feecd = t454;
    *(uint8_t*)0x7fff001feecc = t455;
    *(uint8_t*)0x7fff001feecb = t456;
    *(uint8_t*)0x7fff001feeca = t457;
    *(uint8_t*)0x7fff001feec9 = t458;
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
    *(uint8_t*)0x7fff001fee27 = t459;
    *(uint8_t*)0x7fff001fee26 = t460;
    *(uint8_t*)0x7fff001fee25 = t461;
    *(uint8_t*)0x7fff001fee24 = t462;
    *(uint8_t*)0x7fff001fee23 = t463;
    *(uint8_t*)0x7fff001fee22 = t464;
    *(uint8_t*)0x7fff001fee21 = t465;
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
    *(uint8_t*)0x7fff001fef2f = t466;
    *(uint8_t*)0x7fff001fef2e = t467;
    *(uint8_t*)0x7fff001fef2d = t468;
    *(uint8_t*)0x7fff001fef2c = t469;
    *(uint8_t*)0x7fff001fef2b = t470;
    *(uint8_t*)0x7fff001fef2a = t471;
    *(uint8_t*)0x7fff001fef29 = t472;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t473;
    *(uint8_t*)0x7fff001fef3e = t474;
    *(uint8_t*)0x7fff001fef3d = t475;
    *(uint8_t*)0x7fff001fef3c = t476;
    *(uint8_t*)0x7fff001fef3b = t477;
    *(uint8_t*)0x7fff001fef3a = t478;
    *(uint8_t*)0x7fff001fef39 = t479;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t480;
    *(uint8_t*)0x7fff001fef46 = t481;
    *(uint8_t*)0x7fff001fef45 = t482;
    *(uint8_t*)0x7fff001fef44 = t483;
    *(uint8_t*)0x7fff001fef43 = t484;
    *(uint8_t*)0x7fff001fef42 = t485;
    *(uint8_t*)0x7fff001fef41 = t486;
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
    *(uint8_t*)0x7fff001fef67 = t487;
    *(uint8_t*)0x7fff001fef66 = t488;
    *(uint8_t*)0x7fff001fef65 = t489;
    *(uint8_t*)0x7fff001fef64 = t490;
    *(uint8_t*)0x7fff001fef63 = t491;
    *(uint8_t*)0x7fff001fef62 = t492;
    *(uint8_t*)0x7fff001fef61 = t493;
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
    *(uint8_t*)0x7fff001fef97 = t494;
    *(uint8_t*)0x7fff001fef96 = t495;
    *(uint8_t*)0x7fff001fef95 = t496;
    *(uint8_t*)0x7fff001fef94 = t497;
    *(uint8_t*)0x7fff001fef93 = t498;
    *(uint8_t*)0x7fff001fef92 = t499;
    *(uint8_t*)0x7fff001fef91 = t500;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t501;
    *(uint8_t*)0x7fff001fef9e = t502;
    *(uint8_t*)0x7fff001fef9d = t503;
    *(uint8_t*)0x7fff001fef9c = t504;
    *(uint8_t*)0x7fff001fef9b = t505;
    *(uint8_t*)0x7fff001fef9a = t506;
    *(uint8_t*)0x7fff001fef99 = t507;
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
    *(uint8_t*)0x7fff001fefb7 = t508;
    *(uint8_t*)0x7fff001fefb6 = t509;
    *(uint8_t*)0x7fff001fefb5 = t510;
    *(uint8_t*)0x7fff001fefb4 = t511;
    *(uint8_t*)0x7fff001fefb3 = t512;
    *(uint8_t*)0x7fff001fefb2 = t513;
    *(uint8_t*)0x7fff001fefb1 = t514;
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

    // 0x14042de66: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400ddd02: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400ddd13: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404fc5b8: push rbp
    *(uint8_t*)0x7fff001fee37 = t487;
    *(uint8_t*)0x7fff001fee36 = t488;
    *(uint8_t*)0x7fff001fee35 = t489;
    *(uint8_t*)0x7fff001fee34 = t490;
    *(uint8_t*)0x7fff001fee33 = t491;
    *(uint8_t*)0x7fff001fee32 = t492;
    *(uint8_t*)0x7fff001fee31 = t493;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404fc5d0: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t515;
    *(uint8_t*)0x7fff001fed6e = t516;
    *(uint8_t*)0x7fff001fed6d = t517;
    *(uint8_t*)0x7fff001fed6c = t518;
    *(uint8_t*)0x7fff001fed6b = t519;
    *(uint8_t*)0x7fff001fed6a = t520;
    *(uint8_t*)0x7fff001fed69 = t521;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x1404fc5df: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1404fc5e6: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x70;
    *(uint8_t*)0x7fff001fedf6 = 0xd7;
    *(uint8_t*)0x7fff001fedf5 = 0xcb;
    *(uint8_t*)0x7fff001fedf4 = 0xdd;
    *(uint8_t*)0x7fff001fedf3 = 0x4a;
    *(uint8_t*)0x7fff001fedf2 = 0xc;
    *(uint8_t*)0x7fff001fedf1 = 0x3;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1404fc5f6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8b80f5d97980cdac;

    // 0x1404fc5ff: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2848;

    // 0x1404fc617: mov edx, eax
    *(bytes<0>*)<sym> = t522;

    // 0x1404fc619: and edx, r15d
    *(bytes<0>*)<sym> = t523;

    // 0x1404fc61c: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t524;

    // 0x1404fc624: and ebx, r15d
    *(bytes<0>*)<sym> = t525;

    // 0x1404fc62d: add edi, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x1404fc630: and edi, r15d
    *(bytes<0>*)<sym> = t527;

    // 0x1404fc639: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x1404fc644: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2931;

    // 0x1404fc64b: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t528;
    *(uint8_t*)0x7fff001fedce = t529;
    *(uint8_t*)0x7fff001fedcd = t530;
    *(uint8_t*)0x7fff001fedcc = t531;
    *(uint8_t*)0x7fff001fedcb = t532;
    *(uint8_t*)0x7fff001fedca = t533;
    *(uint8_t*)0x7fff001fedc9 = t534;
    *(uint64_t*)0x7fff001fedc8 = v2885;

    // 0x1404fc653: mov esi, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x1404fc655: and esi, r15d
    *(bytes<0>*)<sym> = t536;

    // 0x1404fc65a: cmp edx, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x1404fc65f: lea ebx, [rax + r9]
    *(bytes<0>*)<sym> = t538;

    // 0x1404fc663: add ecx, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x1404fc668: and r9d, r15d
    *(bytes<0>*)<sym> = t540;

    // 0x1404fc66d: cmp edi, r8d
    *(bytes<0>*)<sym> = t541;

    // 0x1404fc673: add ecx, edx
    *(bytes<0>*)<sym> = t542;

    // 0x1404fc683: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3063;

    // 0x1404fc691: cmp esi, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x1404fc698: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = t544;

    // 0x1404fc6a6: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t545;

    // 0x1404fc6b6: movzx eax, dl
    *(bytes<0>*)<sym> = t546;
    *(bytes<0>*)<sym> = t547;

    // 0x1404fc6dc: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3201;

    // 0x1404fc711: mov dword ptr [rbp - 0x30], r8d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1404fc722: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1404fc754: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fc762: test r15d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fc77f: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fc7a7: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1404fc7c2: cmp dword ptr [rbp - 0x30], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fc7ce: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fc7f7: cmp dl, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1404fc811: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x4e;
    *(uint8_t*)0x7fff001fecfa = 0xa;
    *(uint8_t*)0x7fff001fecf9 = 0xca;
    *(uint64_t*)0x7fff001fecf8 = v3675;

    // 0x1404fc82c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x26;
    *(uint8_t*)0x7fff001fed3e = 0x52;
    *(uint8_t*)0x7fff001fed3d = 0x62;
    *(uint8_t*)0x7fff001fed3c = 0xe7;
    *(uint8_t*)0x7fff001fed3b = 0x6c;
    *(uint8_t*)0x7fff001fed3a = 0xdf;
    *(uint8_t*)0x7fff001fed39 = 0x97;
    *(uint64_t*)0x7fff001fed38 = v3718;

    // 0x1404fc837: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t548;
    *(uint8_t*)0x7fff001fed16 = t549;
    *(uint8_t*)0x7fff001fed15 = t550;
    *(uint8_t*)0x7fff001fed14 = t551;
    *(uint8_t*)0x7fff001fed13 = t552;
    *(uint8_t*)0x7fff001fed12 = t553;
    *(uint8_t*)0x7fff001fed11 = t554;
    *(uint64_t*)0x7fff001fed10 = v3731;

    // 0x1404fc842: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t555;
    *(uint8_t*)0x7fff001fed0e = t556;
    *(uint8_t*)0x7fff001fed0d = t557;
    *(uint8_t*)0x7fff001fed0c = t558;
    *(uint8_t*)0x7fff001fed0b = t559;
    *(uint8_t*)0x7fff001fed0a = t560;
    *(uint8_t*)0x7fff001fed09 = t561;
    *(uint64_t*)0x7fff001fed08 = v3744;

    // 0x1404fc84d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t562;
    *(uint8_t*)0x7fff001fed26 = t563;
    *(uint8_t*)0x7fff001fed25 = t564;
    *(uint8_t*)0x7fff001fed24 = t565;
    *(uint8_t*)0x7fff001fed23 = t566;
    *(uint8_t*)0x7fff001fed22 = t567;
    *(uint8_t*)0x7fff001fed21 = t568;
    *(uint64_t*)0x7fff001fed20 = v3757;

    // 0x1404fc85b: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3770;

    // 0x1404fc866: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3783;

    // 0x1404fc874: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t569;
    *(uint8_t*)0x7fff001fed06 = t570;
    *(uint8_t*)0x7fff001fed05 = t571;
    *(uint8_t*)0x7fff001fed04 = t572;
    *(uint8_t*)0x7fff001fed03 = t573;
    *(uint8_t*)0x7fff001fed02 = t574;
    *(uint8_t*)0x7fff001fed01 = t575;
    *(uint64_t*)0x7fff001fed00 = v3796;

    // 0x1404fc882: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t576;
    *(uint8_t*)0x7fff001fedd6 = t577;
    *(uint8_t*)0x7fff001fedd5 = t578;
    *(uint8_t*)0x7fff001fedd4 = t579;
    *(uint8_t*)0x7fff001fedd3 = t580;
    *(uint8_t*)0x7fff001fedd2 = t581;
    *(uint8_t*)0x7fff001fedd1 = t582;
    *(uint64_t*)0x7fff001fedd0 = v3809;

    // 0x1404fc8a3: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3832;

    // 0x1404fc8ae: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xcf;
    *(uint8_t*)0x7fff001fed46 = 0xb9;
    *(uint8_t*)0x7fff001fed45 = 0x93;
    *(uint8_t*)0x7fff001fed44 = 0xe5;
    *(uint8_t*)0x7fff001fed43 = 0xcd;
    *(uint8_t*)0x7fff001fed42 = 0xf1;
    *(uint8_t*)0x7fff001fed41 = 0xd5;
    *(uint64_t*)0x7fff001fed40 = v3850;

    // 0x1404fc8c2: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x12;
    *(uint8_t*)0x7fff001fecee = 0xb7;
    *(uint8_t*)0x7fff001feced = 0xb4;
    *(uint8_t*)0x7fff001fecec = 0x65;
    *(uint8_t*)0x7fff001feceb = 0xa0;
    *(uint8_t*)0x7fff001fecea = 0xec;
    *(uint8_t*)0x7fff001fece9 = 0x3a;
    *(uint64_t*)0x7fff001fece8 = v3865;

    // 0x1404fc8cc: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t583;
    *(uint8_t*)0x7fff001fecf6 = t584;
    *(uint8_t*)0x7fff001fecf5 = t585;
    *(uint8_t*)0x7fff001fecf4 = t586;
    *(uint8_t*)0x7fff001fecf3 = t587;
    *(uint8_t*)0x7fff001fecf2 = t588;
    *(uint8_t*)0x7fff001fecf1 = t589;
    *(uint64_t*)0x7fff001fecf0 = v3884;

    // 0x1404fc8e3: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint64_t*)0x7fff001fed88 = v3909;

    // 0x1404fc8fc: cmp r10d, 0x1c
    *(bytes<0>*)<sym> = 0x400;

    // 0x1404fc913: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1404fc9d9: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t590;
    *(uint8_t*)0x7fff001fed7e = t591;
    *(uint8_t*)0x7fff001fed7d = t592;
    *(uint8_t*)0x7fff001fed7c = t593;
    *(uint8_t*)0x7fff001fed7b = t594;
    *(uint8_t*)0x7fff001fed7a = t595;
    *(uint8_t*)0x7fff001fed79 = t596;
    *(uint64_t*)0x7fff001fed78 = v4153;

    // 0x1404fca2e: cmp rdi, rcx
    *(bytes<0>*)<sym> = t597;

    // 0x1404fca39: and ebx, eax
    *(bytes<0>*)<sym> = t598;

    // 0x1404fca3b: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t599;
    *(uint8_t*)0x7fff001fee06 = t600;
    *(uint8_t*)0x7fff001fee05 = t601;
    *(uint8_t*)0x7fff001fee04 = t602;
    *(uint8_t*)0x7fff001fee03 = t603;
    *(uint8_t*)0x7fff001fee02 = t604;
    *(uint8_t*)0x7fff001fee01 = t605;
    *(uint64_t*)0x7fff001fee00 = v4331;

    // 0x1404fca97: mov eax, r9d
    *(bytes<0>*)<sym> = t606;

    // 0x1404fca9a: xor eax, edx
    *(bytes<0>*)<sym> = t607;

    // 0x1404fcabe: and edx, r14d
    *(bytes<0>*)<sym> = t608;

    // 0x1404fcac6: and ecx, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x1404fcac9: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = t610;
    *(uint8_t*)0x7fff001fedaa = t611;
    *(uint8_t*)0x7fff001feda9 = t612;
    *(uint32_t*)0x7fff001feda8 = v4500;

    // 0x1404fcad1: mov dword ptr [rbp - 0x78], r12d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1404fcad9: mov dword ptr [rbp - 0x98], edi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1404fcae3: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1404fcaec: shr edx, 0xe
    *(bytes<0>*)<sym> = t613;

    // 0x1404fcaef: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = t614;
    *(uint8_t*)0x7fff001fedb2 = t615;
    *(uint8_t*)0x7fff001fedb1 = t616;
    *(uint32_t*)0x7fff001fedb0 = v4553;

    // 0x1404fcaf9: mov dword ptr [rbp - 0x90], r8d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1404fcb1b: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4622;

    // 0x1404fcb22: xor eax, 0x6d832042
    *(bytes<0>*)<sym> = t617;

    // 0x1404fcb2b: mov r15d, dword ptr [r10 + rcx]
    *(bytes<0>*)<sym> = t618;

    // 0x1404fcb32: add ecx, 0x4b085a16
    *(bytes<0>*)<sym> = t619;

    // 0x1404fcb3a: lea r8d, [rcx + r15]
    *(bytes<0>*)<sym> = t620;

    // 0x1404fcb3e: and ecx, r15d
    *(bytes<0>*)<sym> = t621;

    // 0x1404fcb41: add ecx, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x1404fcb46: sub r8d, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x1404fcb51: and ecx, edx
    *(bytes<0>*)<sym> = t624;

    // 0x1404fcb53: lea ebx, [rax + 0x4b085a16]
    *(bytes<0>*)<sym> = t625;

    // 0x1404fcb59: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = t626;
    *(uint8_t*)0x7fff001fedfa = t627;
    *(uint8_t*)0x7fff001fedf9 = t628;
    *(uint32_t*)0x7fff001fedf8 = v4706;

    // 0x1404fcb63: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1404fcb6b: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x1404fcb76: and edi, edx
    *(bytes<0>*)<sym> = t629;

    // 0x1404fcb7b: and r9d, edx
    *(bytes<0>*)<sym> = t630;

    // 0x1404fcb7e: and r8d, edx
    *(bytes<0>*)<sym> = t631;

    // 0x1404fcb84: shr eax, 0xc
    *(bytes<0>*)<sym> = t632;

    // 0x1404fcb89: and edi, edx
    *(bytes<0>*)<sym> = t633;

    // 0x1404fcb8b: mov dword ptr [rbp - 0xd8], edi
    *(uint8_t*)0x7fff001fed5b = t634;
    *(uint8_t*)0x7fff001fed5a = t635;
    *(uint8_t*)0x7fff001fed59 = t636;
    *(uint8_t*)0x7fff001fed58 = t637;
    *(uint32_t*)0x7fff001fed58 = v4795;

    // 0x1404fcb93: shr edi, 0xc
    *(bytes<0>*)<sym> = t638;

    // 0x1404fcb9f: mov dword ptr [rbp - 0xd4], ebx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1404fcba8: cmp cx, r9w
    *(bytes<0>*)<sym> = t639;

    // 0x1404fcbb5: mov dword ptr [rbp - 0xe8], r12d
    *(uint8_t*)0x7fff001fed4b = t640;
    *(uint8_t*)0x7fff001fed4a = t641;
    *(uint8_t*)0x7fff001fed49 = t642;
    *(uint8_t*)0x7fff001fed48 = t643;
    *(uint32_t*)0x7fff001fed48 = v4757;

    // 0x1404fcbbc: cmp si, dx
    *(bytes<0>*)<sym> = t644;

    // 0x1404fcbc5: add eax, r11d
    *(bytes<0>*)<sym> = t645;

    // 0x1404fcbce: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t646;
    *(uint8_t*)0x7fff001fed2e = t647;
    *(uint8_t*)0x7fff001fed2d = t648;
    *(uint8_t*)0x7fff001fed2c = t649;
    *(uint8_t*)0x7fff001fed2b = v2376;
    *(uint8_t*)0x7fff001fed2a = v2377;
    *(uint8_t*)0x7fff001fed29 = v2378;
    *(uint64_t*)0x7fff001fed28 = v4648;

    // 0x1404fcbd5: shr ecx, 0xb
    *(bytes<0>*)<sym> = t650;

    // 0x1404fcbda: shr esi, 0xb
    *(bytes<0>*)<sym> = t651;

    // 0x1404fcbdd: add r12d, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x1404fcbe0: lea r13d, [rsi + r12*2]
    *(bytes<0>*)<sym> = t653;

    // 0x1404fcbe4: and r13d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x1404fcbe7: add eax, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x1404fcbe9: add eax, r10d
    *(bytes<0>*)<sym> = t656;

    // 0x1404fcbf4: and r11d, esi
    *(bytes<0>*)<sym> = t657;

    // 0x1404fcbfa: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t658;
    *(uint8_t*)0x7fff001fed1e = t659;
    *(uint8_t*)0x7fff001fed1d = t660;
    *(uint8_t*)0x7fff001fed1c = t661;
    *(uint8_t*)0x7fff001fed1b = t662;
    *(uint8_t*)0x7fff001fed1a = t663;
    *(uint8_t*)0x7fff001fed19 = t664;
    *(uint64_t*)0x7fff001fed18 = v4937;

    // 0x1404fcc01: and ecx, esi
    *(bytes<0>*)<sym> = t665;

    // 0x1404fcc0a: cmp r8w, r9w
    *(bytes<0>*)<sym> = t666;

    // 0x1404fcc12: add r13d, esi
    *(bytes<0>*)<sym> = t667;

    // 0x1404fcc15: sub eax, r13d
    *(bytes<0>*)<sym> = t668;

    // 0x1404fcc1b: shl eax, 0xc
    *(bytes<0>*)<sym> = t669;

    // 0x1404fcc1e: or eax, r8d
    *(bytes<0>*)<sym> = t670;

    // 0x1404fcc21: and r9d, edx
    *(bytes<0>*)<sym> = t671;

    // 0x1404fcc24: mov dword ptr [rbp - 0xdc], r9d
    *(uint8_t*)0x7fff001fed57 = t672;
    *(uint8_t*)0x7fff001fed56 = t673;
    *(uint8_t*)0x7fff001fed55 = t674;
    *(uint8_t*)0x7fff001fed54 = t675;
    *(uint32_t*)0x7fff001fed54 = v5062;

    // 0x1404fcc2e: shr edx, 0x18
    *(bytes<0>*)<sym> = t676;

    // 0x1404fcc31: shr dword ptr [rbp - 0x38], 0x18
    *(uint8_t*)0x7fff001fedfb = t677;
    *(uint8_t*)0x7fff001fedfa = t678;
    *(uint8_t*)0x7fff001fedf9 = t679;
    *(uint32_t*)0x7fff001fedf8 = t680;

    // 0x1404fcc35: cmp word ptr [rbp - 0xd4], cx
    *(bytes<0>*)<sym> = t681;

    // 0x1404fcc40: add edi, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x1404fcc42: test edi, 0xfff
    *(bytes<0>*)<sym> = t682;

    // 0x1404fcc52: cmp word ptr [rbp - 0xd8], r11w
    *(bytes<0>*)<sym> = t683;

    // 0x1404fcc5e: lea r8d, [r12 + r10]
    *(bytes<0>*)<sym> = t684;

    // 0x1404fcc62: test r8d, 0xfff
    *(bytes<0>*)<sym> = t685;

    // 0x1404fcccd: cmp dword ptr [rbp - 0x98], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fccde: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fccf6: shr ecx, 0xb
    *(bytes<0>*)<sym> = t686;

    // 0x1404fccf9: lea edi, [r9 + r9]
    *(bytes<0>*)<sym> = t687;

    // 0x1404fccfd: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5337;

    // 0x1404fcd0b: shr edi, 0x17
    *(bytes<0>*)<sym> = t688;

    // 0x1404fcd11: cmp word ptr [rbp - 0xdc], r11w
    *(bytes<0>*)<sym> = t689;

    // 0x1404fcd1c: test r13d, 0xfff
    *(bytes<0>*)<sym> = t690;

    // 0x1404fcd39: movzx ecx, dl
    *(bytes<0>*)<sym> = t691;
    *(bytes<0>*)<sym> = t692;

    // 0x1404fcd3c: shl ecx, 0x18
    *(bytes<0>*)<sym> = t693;

    // 0x1404fcd44: and eax, ebx
    *(bytes<0>*)<sym> = t694;

    // 0x1404fcd46: or eax, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x1404fcd53: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x7fff001fee27 = t696;
    *(uint8_t*)0x7fff001fee26 = t697;
    *(uint8_t*)0x7fff001fee25 = t698;
    *(uint8_t*)0x7fff001fee24 = t699;
    *(uint32_t*)0x7fff001fee24 = v5478;

    // 0x1404fcd66: cmp esi, 0x20
    *(bytes<0>*)<sym> = 0x400;

    // 0x1404fcd7c: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1404fcdbc: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5625;

    // 0x1404fcdce: and edx, r9d
    *(bytes<0>*)<sym> = t700;

    // 0x1404fcdd8: and esi, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x1404fcdda: add esi, esi
    *(bytes<0>*)<sym> = t702;

    // 0x1404fcddc: add ecx, eax
    *(bytes<0>*)<sym> = t703;

    // 0x1404fcdde: and ecx, r9d
    *(bytes<0>*)<sym> = t704;

    // 0x1404fcde1: neg esi
    *(bytes<0>*)<sym> = t705;

    // 0x1404fcde3: add esi, eax
    *(bytes<0>*)<sym> = t706;

    // 0x1404fcde5: add esi, 0x120
    *(bytes<0>*)<sym> = t707;

    // 0x1404fcdeb: and esi, r9d
    *(bytes<0>*)<sym> = t708;

    // 0x1404fcdf1: shr r8d, 0xc
    *(bytes<0>*)<sym> = t709;

    // 0x1404fcdf8: and edi, r9d
    *(bytes<0>*)<sym> = t710;

    // 0x1404fcdfb: cmp cx, dx
    *(bytes<0>*)<sym> = t711;

    // 0x1404fce03: mov edx, r8d
    *(bytes<0>*)<sym> = t712;

    // 0x1404fce06: and edx, r9d
    *(bytes<0>*)<sym> = t713;

    // 0x1404fce09: cmp cx, si
    *(bytes<0>*)<sym> = t714;

    // 0x1404fce11: and r9d, r8d
    *(bytes<0>*)<sym> = t715;

    // 0x1404fce14: shl r8d, 0xc
    *(bytes<0>*)<sym> = t716;

    // 0x1404fce18: or r8d, esi
    *(bytes<0>*)<sym> = t717;

    // 0x1404fce1b: shr eax, 0x18
    *(bytes<0>*)<sym> = t718;

    // 0x1404fce1e: cmp dx, di
    *(bytes<0>*)<sym> = t719;

    // 0x1404fce23: cmp dx, r9w
    *(bytes<0>*)<sym> = t720;

    // 0x1404fce29: movzx eax, al
    *(bytes<0>*)<sym> = t721;
    *(bytes<0>*)<sym> = t722;

    // 0x1404fce2c: shl eax, 0x18
    *(bytes<0>*)<sym> = t723;

    // 0x1404fce2f: and r8d, ebx
    *(bytes<0>*)<sym> = t724;

    // 0x1404fce32: or r8d, eax
    *(bytes<0>*)<sym> = t725;

    // 0x1404fce35: mov dword ptr [rbp - 0xa8], r8d
    *(uint8_t*)0x7fff001fed8b = t726;
    *(uint8_t*)0x7fff001fed8a = t727;
    *(uint8_t*)0x7fff001fed89 = t728;
    *(uint32_t*)0x7fff001fed88 = v5874;

    // 0x1404fceed: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5930;

    // 0x1404fcf10: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x58;
    *(uint8_t*)0x7fff001fedbd = 0x26;
    *(uint8_t*)0x7fff001fedbc = 0x4b;
    *(uint8_t*)0x7fff001fedbb = 0x23;
    *(uint8_t*)0x7fff001fedba = 0x9d;
    *(uint8_t*)0x7fff001fedb9 = 0x5;
    *(uint64_t*)0x7fff001fedb8 = v6047;

    // 0x1404fcf65: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fcf75: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6235;

    // 0x1404fcf89: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x22404d64de03312;

    // 0x1404fcf8f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6274;

    // 0x1404fcfc3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfc1e3851e7debea6;

    // 0x1404fcfc9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6343;

    // 0x1404fd065: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6381;

    // 0x1404fd08b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xe1;
    *(uint8_t*)0x7fff001feda6 = 0x2e;
    *(uint8_t*)0x7fff001feda5 = 0xad;
    *(uint8_t*)0x7fff001feda4 = 0x11;
    *(uint8_t*)0x7fff001feda3 = 0xd4;
    *(uint8_t*)0x7fff001feda2 = 0x85;
    *(uint8_t*)0x7fff001feda1 = 0xd9;
    *(uint64_t*)0x7fff001feda0 = v6491;

    // 0x1404fd0e1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fd0ee: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6686;

    // 0x1404fd14b: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xf6;
    *(uint8_t*)0x7fff001fed96 = 0xb2;
    *(uint8_t*)0x7fff001fed95 = 0xbe;
    *(uint8_t*)0x7fff001fed94 = 0x28;
    *(uint8_t*)0x7fff001fed93 = 0xb0;
    *(uint8_t*)0x7fff001fed92 = 0x62;
    *(uint8_t*)0x7fff001fed91 = 0x41;
    *(uint64_t*)0x7fff001fed90 = v6829;

    // 0x1404fd1f0: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fd1f9: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fd239: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fd244: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fd255: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fd263: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fd291: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v7358;

    // 0x1404fd342: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v7550;

    // 0x1404fd354: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xff;
    *(uint8_t*)0x7fff001fede6 = 0x3b;
    *(uint8_t*)0x7fff001fede5 = 0x18;
    *(uint8_t*)0x7fff001fede4 = 0xc5;
    *(uint8_t*)0x7fff001fede3 = 0x63;
    *(uint8_t*)0x7fff001fede2 = 0x8f;
    *(uint8_t*)0x7fff001fede1 = 0x1;
    *(uint64_t*)0x7fff001fede0 = v7580;

    // 0x1404fd460: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7884;

    // 0x1404fd5b3: mov dword ptr [rcx + r10], r12d
    *(uint8_t*)0x7fff001fee27 = t726;
    *(uint8_t*)0x7fff001fee26 = t727;
    *(uint8_t*)0x7fff001fee25 = t728;
    *(uint8_t*)0x7fff001fee24 = t729;
    *(uint32_t*)0x7fff001fee24 = v5874;

    // 0x1404fd5b7: and ebx, esi
    *(bytes<0>*)<sym> = t730;

    // 0x1404fd6dd: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8613;

    // 0x1404fd6f0: or ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t731;

    // 0x1404fd6fb: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8649;

    // 0x1404fd79b: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8853;

    // 0x1404fd7b2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8888;

    // 0x1404fd81f: and r10d, 0x3548d5
    *(bytes<0>*)<sym> = t732;

    // 0x1404fd826: cmp rsi, r8
    *(bytes<0>*)<sym> = t733;

    // 0x1404fd829: adc edi, 0
    *(bytes<0>*)<sym> = t734;

    // 0x1404fd82f: cmp rsi, rax
    *(bytes<0>*)<sym> = t735;

    // 0x1404fd832: sbb edi, r10d
    *(bytes<0>*)<sym> = t736;

    // 0x1404fd84a: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v9077;

    // 0x1404fd84e: add edi, 0x3aa46a
    *(bytes<0>*)<sym> = t737;

    // 0x1404fd861: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t738;
    *(uint8_t*)0x7fff001fed7e = t739;
    *(uint8_t*)0x7fff001fed7d = t740;
    *(uint8_t*)0x7fff001fed7c = t741;
    *(uint8_t*)0x7fff001fed7b = t742;
    *(uint8_t*)0x7fff001fed7a = t743;
    *(uint8_t*)0x7fff001fed79 = t744;
    *(uint64_t*)0x7fff001fed78 = v9115;

    // 0x1404fd8f7: and r8d, 0x508e48c
    *(bytes<0>*)<sym> = t745;

    // 0x1404fd901: cmp r15, rcx
    *(bytes<0>*)<sym> = t746;

    // 0x1404fd908: or r12d, r8d
    *(bytes<0>*)<sym> = t747;

    // 0x1404fd90b: cmp rcx, rdx
    *(bytes<0>*)<sym> = t748;

    // 0x1404fd90e: adc esi, 0
    *(bytes<0>*)<sym> = t749;

    // 0x1404fd911: sub esi, r12d
    *(bytes<0>*)<sym> = t750;

    // 0x1404fd914: add esi, 0x6847246
    *(bytes<0>*)<sym> = t751;

    // 0x1404fd986: mov ebx, r10d
    *(bytes<0>*)<sym> = t752;

    // 0x1404fd98e: and ebx, esi
    *(bytes<0>*)<sym> = t753;

    // 0x1404fd990: mov eax, r10d
    *(bytes<0>*)<sym> = t752;

    // 0x1404fd993: and eax, 0x29eb4e0
    *(bytes<0>*)<sym> = t754;

    // 0x1404fd998: add eax, eax
    *(bytes<0>*)<sym> = t755;

    // 0x1404fd99a: lea r8d, [r13 + 0xa9eb4e0]
    *(bytes<0>*)<sym> = t756;

    // 0x1404fd9a1: and r8d, esi
    *(bytes<0>*)<sym> = t757;

    // 0x1404fd9a4: neg eax
    *(bytes<0>*)<sym> = t758;

    // 0x1404fd9a6: add eax, r13d
    *(bytes<0>*)<sym> = t759;

    // 0x1404fd9a9: add eax, 0xa9eb4e0
    *(bytes<0>*)<sym> = t760;

    // 0x1404fd9ae: and eax, esi
    *(bytes<0>*)<sym> = t761;

    // 0x1404fd9b7: mov edx, ecx
    *(bytes<0>*)<sym> = t762;

    // 0x1404fd9b9: and edx, esi
    *(bytes<0>*)<sym> = t763;

    // 0x1404fd9c8: and edi, 0xbe7258b
    *(bytes<0>*)<sym> = t764;

    // 0x1404fd9d0: cmp eax, r8d
    *(bytes<0>*)<sym> = t765;

    // 0x1404fd9d7: cmp r8d, ebx
    *(bytes<0>*)<sym> = t766;

    // 0x1404fd9da: adc ecx, 0x5f392c5
    *(bytes<0>*)<sym> = t767;

    // 0x1404fd9e3: sub r8d, edi
    *(bytes<0>*)<sym> = t768;

    // 0x1404fd9e6: sub r8d, esi
    *(bytes<0>*)<sym> = t769;

    // 0x1404fd9f3: and ebx, r15d
    *(bytes<0>*)<sym> = t770;

    // 0x1404fd9f6: and ecx, r15d
    *(bytes<0>*)<sym> = t771;

    // 0x1404fda08: add edi, esi
    *(bytes<0>*)<sym> = t772;

    // 0x1404fda0a: neg edi
    *(bytes<0>*)<sym> = t773;

    // 0x1404fda0c: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t774;

    // 0x1404fda19: cmp ebx, ecx
    *(bytes<0>*)<sym> = t775;

    // 0x1404fda24: cmp ecx, edx
    *(bytes<0>*)<sym> = t776;

    // 0x1404fda38: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t777;
    *(uint8_t*)0x7fff001fedce = t778;
    *(uint8_t*)0x7fff001fedcd = t779;
    *(uint8_t*)0x7fff001fedcc = t780;
    *(uint8_t*)0x7fff001fedcb = t781;
    *(uint8_t*)0x7fff001fedca = t782;
    *(uint8_t*)0x7fff001fedc9 = t783;
    *(uint64_t*)0x7fff001fedc8 = v9845;

    // 0x1404fda43: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t777;
    *(uint8_t*)0x7fff001fee46 = t778;
    *(uint8_t*)0x7fff001fee45 = t779;
    *(uint8_t*)0x7fff001fee44 = t780;
    *(uint8_t*)0x7fff001fee43 = t781;
    *(uint8_t*)0x7fff001fee42 = t782;
    *(uint8_t*)0x7fff001fee41 = t783;
    *(uint64_t*)0x7fff001fee40 = v9845;

    // 0x1404fda46: mov qword ptr [rdi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t784;
    *(uint8_t*)0x7fff001fee4e = t785;
    *(uint8_t*)0x7fff001fee4d = t786;
    *(uint8_t*)0x7fff001fee4c = t787;
    *(uint8_t*)0x7fff001fee4b = t788;
    *(uint8_t*)0x7fff001fee4a = t789;
    *(uint8_t*)0x7fff001fee49 = t790;
    *(uint64_t*)0x7fff001fee48 = v9540;

    // 0x1404fda62: movzx ecx, r8b
    *(bytes<0>*)<sym> = t791;
    *(bytes<0>*)<sym> = t792;

    // 0x1404fda7e: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t793;
    *(uint8_t*)0x7fff001fee76 = t794;
    *(uint8_t*)0x7fff001fee75 = t795;
    *(uint8_t*)0x7fff001fee74 = t796;
    *(uint8_t*)0x7fff001fee73 = t797;
    *(uint8_t*)0x7fff001fee72 = t798;
    *(uint8_t*)0x7fff001fee71 = t799;
    *(uint64_t*)0x7fff001fee70 = v9948;

    // 0x1404fdab1: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t800;
    *(uint8_t*)0x7fff001fef2e = t801;
    *(uint8_t*)0x7fff001fef2d = t802;
    *(uint8_t*)0x7fff001fef2c = t803;
    *(uint8_t*)0x7fff001fef2b = t804;
    *(uint8_t*)0x7fff001fef2a = t805;
    *(uint8_t*)0x7fff001fef29 = t806;
    *(uint64_t*)0x7fff001fef28 = v10002;

    // 0x1404fdb13: shl r8d, 0xc
    *(bytes<0>*)<sym> = t807;

    // 0x1404fdb17: add r8d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t808;

    // 0x1404fdb23: and r8d, edi
    *(bytes<0>*)<sym> = t809;

    // 0x1404fdb26: movzx edi, byte ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t810;

    // 0x1404fdb2a: shl edi, 0x18
    *(bytes<0>*)<sym> = t811;

    // 0x1404fdb2d: or r8d, edi
    *(bytes<0>*)<sym> = t812;

    // 0x1404fdb55: mov qword ptr [rbx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t813;
    *(uint8_t*)0x7fff001fef36 = t814;
    *(uint8_t*)0x7fff001fef35 = t815;
    *(uint8_t*)0x7fff001fef34 = t816;
    *(uint8_t*)0x7fff001fef33 = t817;
    *(uint8_t*)0x7fff001fef32 = t818;
    *(uint8_t*)0x7fff001fef31 = t819;
    *(uint64_t*)0x7fff001fef30 = v10211;

    // 0x1404fdbdf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10348;

    // 0x1404fdbf4: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10367;

    // 0x1404fdc06: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10384;

    // 0x1404fdc18: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10401;

    // 0x1404fdc2d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10418;

    // 0x1404fdcb1: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t820;
    *(uint8_t*)0x7fff001fef66 = t821;
    *(uint8_t*)0x7fff001fef65 = t822;
    *(uint8_t*)0x7fff001fef64 = t823;
    *(uint8_t*)0x7fff001fef63 = t824;
    *(uint8_t*)0x7fff001fef62 = t825;
    *(uint8_t*)0x7fff001fef61 = t826;
    *(uint64_t*)0x7fff001fef60 = v10546;

    // 0x1404fdcd7: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t827;
    *(uint8_t*)0x7fff001fef96 = t828;
    *(uint8_t*)0x7fff001fef95 = t829;
    *(uint8_t*)0x7fff001fef94 = t830;
    *(uint8_t*)0x7fff001fef93 = t831;
    *(uint8_t*)0x7fff001fef92 = t832;
    *(uint8_t*)0x7fff001fef91 = t833;
    *(uint64_t*)0x7fff001fef90 = v10583;

    // 0x1404fdd5c: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t834;
    *(uint8_t*)0x7fff001fefb6 = t835;
    *(uint8_t*)0x7fff001fefb5 = t836;
    *(uint8_t*)0x7fff001fefb4 = t837;
    *(uint8_t*)0x7fff001fefb3 = t838;
    *(uint8_t*)0x7fff001fefb2 = t839;
    *(uint8_t*)0x7fff001fefb1 = t840;
    *(uint64_t*)0x7fff001fefb0 = v10775;

    // 0x1404fdd93: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x15;
    *(uint8_t*)0x7fff001fefde = 0x66;
    *(uint8_t*)0x7fff001fefdd = 0xae;
    *(uint8_t*)0x7fff001fefdc = 0x70;
    *(uint8_t*)0x7fff001fefdb = 0xeb;
    *(uint8_t*)0x7fff001fefda = 0x84;
    *(uint8_t*)0x7fff001fefd9 = 0x23;
    *(uint64_t*)0x7fff001fefd8 = v10830;

    // 0x1404fddab: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x6f;
    *(uint8_t*)0x7fff001fefe6 = 0xa0;
    *(uint8_t*)0x7fff001fefe5 = 0x92;
    *(uint8_t*)0x7fff001fefe4 = 0x86;
    *(uint8_t*)0x7fff001fefe3 = 0xec;
    *(uint8_t*)0x7fff001fefe2 = 0x71;
    *(uint8_t*)0x7fff001fefe1 = 0xc4;
    *(uint64_t*)0x7fff001fefe0 = v10851;

    // 0x1404fddc3: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x9c;
    *(uint8_t*)0x7fff001fefee = 0xe0;
    *(uint8_t*)0x7fff001fefed = 0x57;
    *(uint8_t*)0x7fff001fefec = 0xbd;
    *(uint8_t*)0x7fff001fefeb = 0x72;
    *(uint8_t*)0x7fff001fefea = 0x9d;
    *(uint8_t*)0x7fff001fefe9 = 0x89;
    *(uint64_t*)0x7fff001fefe8 = v10872;

    // 0x1404fdde1: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xe1;
    *(uint8_t*)0x7fff001feff6 = 0x7b;
    *(uint8_t*)0x7fff001feff5 = 0xf3;
    *(uint8_t*)0x7fff001feff4 = 0x5d;
    *(uint8_t*)0x7fff001feff3 = 0x87;
    *(uint8_t*)0x7fff001feff2 = 0xe3;
    *(uint8_t*)0x7fff001feff1 = 0x8e;
    *(uint64_t*)0x7fff001feff0 = v10911;

    // 0x1403fae9e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xae;
    *(uint64_t*)0x7fff001fee38 = 0x1403faea3;

    // 0x1403faeab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xae;
    *(uint64_t*)0x7fff001feff8 = 0x1403faeaf;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t841;
    *(uint8_t*)0x600000000400 = t841;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t842;
    *(uint8_t*)0x600000000400 = t842;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t843;
    *(uint8_t*)0x600000000400 = t843;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t844;
    *(uint8_t*)0x600000000400 = t844;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t845;
    *(uint8_t*)0x600000000400 = t845;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t846;
    *(uint8_t*)0x600000000400 = t846;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t847;
    *(uint8_t*)0x600000000400 = t847;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t848;
    *(uint8_t*)0x600000000400 = t848;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t849;
    *(uint8_t*)0x600000000400 = t849;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t850;
    *(uint8_t*)0x600000000400 = t850;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t851;
    *(uint8_t*)0x600000000400 = t851;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t852;
    *(uint8_t*)0x600000000400 = t852;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t853;
    *(uint8_t*)0x600000000400 = t853;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t854;
    *(uint8_t*)0x600000000400 = t854;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t855;
    *(uint8_t*)0x600000000400 = t855;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t856;
    *(uint8_t*)0x600000000400 = t856;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t857;
    *(uint8_t*)0x600000000400 = t857;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t858;
    *(uint8_t*)0x600000000400 = t858;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t859;
    *(uint8_t*)0x600000000400 = t859;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t860;
    *(uint8_t*)0x600000000400 = t860;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t861;
    *(uint8_t*)0x600000000400 = t861;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t862;
    *(uint8_t*)0x600000000400 = t862;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t863;
    *(uint8_t*)0x600000000400 = t863;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t864;
    *(uint8_t*)0x600000000400 = t864;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t865;
    *(uint8_t*)0x600000000400 = t865;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t866;
    *(uint8_t*)0x600000000400 = t866;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t867;
    *(uint8_t*)0x600000000400 = t867;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t868;
    *(uint8_t*)0x600000000400 = t868;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t869;
    *(uint8_t*)0x600000000400 = t869;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t870;
    *(uint8_t*)0x600000000400 = t870;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t871;
    *(uint8_t*)0x600000000400 = t871;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t872;
    *(uint8_t*)0x600000000400 = t872;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t873;
    *(uint8_t*)0x600000000400 = t873;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t874;
    *(uint8_t*)0x600000000400 = t874;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t875;
    *(uint8_t*)0x600000000400 = t875;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t876;
    *(uint8_t*)0x600000000400 = t876;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t877;
    *(uint8_t*)0x600000000400 = t877;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t878;
    *(uint8_t*)0x600000000400 = t878;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t879;
    *(uint8_t*)0x600000000400 = t879;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t880;
    *(uint8_t*)0x600000000400 = t880;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t881;
    *(uint8_t*)0x600000000400 = t881;
```
