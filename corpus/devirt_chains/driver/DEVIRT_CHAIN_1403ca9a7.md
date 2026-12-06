# Devirtualized pseudocode — chain driver_1403ca9a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ca9a7` |
| seed | `0xf7628be4b6396dad` |
| insns_emulated | `4000` |
| expected_insns | `1479` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258fe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1392 |
| raw mem_writes | 6519 |
| stmts after lifting | 3146 |
| constant-only writes before fold | 1506 |
| constant-only writes after fold  | 1506 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 879 |
| CSE duplicate RHS avoided | 82 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25900
```

## CSE common sub-expressions

```
    t1 = (v3524 * v3483)
    t2 = (v3535 & v3511)
    t3 = (v3544 + 0x4)
    t4 = (v3546 & v3511)
    t5 = (v3568 >> 0x28)
    t6 = zext<?>(v3577)
    t7 = concat(0x0, (((~(v3595) & ~(v3599)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3611)
    t9 = (v3612 << 0x28)
   t10 = (v3620 | v3554)
   t11 = (v3634 - v3627)
   t12 = (v3674 - v3627)
   t13 = (v3646 + v3627)
   t14 = (v3682 - v3646)
   t15 = (v3700 + v3692)
   t16 = zext<?>(v3876)
   t17 = (v3909 & v3887)
   t18 = concat(0x0, (((~(v3927) & ~(v3931)) == 1) ? 0x1 : 0x0))
   t19 = (v3935 + 0x4)
   t20 = (v3937 & v3887)
   t21 = zext<?>(v3960)
   t22 = (v3961 << 0x28)
   t23 = (v3969 | v3945)
   t24 = (v3983 * v3379)
   t25 = zext<?>(v4006)
   t26 = concat(extract<63:8>(v4007), extract<7:0>(v3985))
   t27 = zext<?>(v4028)
   t28 = zext<?>(v4031)
   t29 = concat(extract<63:8>(v4032), 0x0)
   t30 = (v4046 - v3976)
   t31 = concat(extract<63:8>(v4009), (extract<7:0>(v3985) & 0x7))
   t32 = zext<?>(v4094)
   t33 = zext<?>(v4097)
   t34 = concat(0x0, extract<7:0>(v4097))
   t35 = concat(0x0, (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0))
   t36 = concat(extract<63:8>(v4007), (extract<7:0>(v3985) & 0x7))
   t37 = concat(extract<63:8>(v4009), 0x0)
   t38 = concat(0x0, (extract<7:0>(v4097) + (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)))
   t39 = zext<?>(v4159)
   t40 = zext<?>(v4178)
   t41 = concat(0x0, ((extract<7:0>(v4097) + (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) << 0x3))
   t42 = concat(0x0, (((extract<7:0>(v4097) + (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v3985) & 0x7)))
   t43 = concat(extract<63:8>(v4160), ((extract<7:0>(v4097) + (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) & 0x7))
   t44 = concat(extract<63:8>(v4179), ((extract<7:0>(v4097) + (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) & 0x7))
   t45 = zext<?>(v4249)
   t46 = concat(extract<63:8>(v4250), (extract<7:0>(v3985) >> 0x6))
   t47 = concat(0x0, (((~(v4268) & ~(v4272)) == 1) ? 0x1 : 0x0))
   t48 = concat(extract<63:8>(v4098), (extract<7:0>(v4097) + (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)))
   t49 = concat(extract<63:8>(v4098), ((v4289 == 1) ? 0x1 : 0x0))
   t50 = concat(extract<63:8>(v4098), (((v4289 == 1) ? 0x1 : 0x0) & (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)))
   t51 = concat(extract<63:8>(v4098), ((((v4289 == 1) ? 0x1 : 0x0) & (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) | (((~(v4268) & ~(v4272)) == 1) ? 0x1 : 0x0)))
   t52 = concat(extract<63:8>(v4179), 0x0)
   t53 = concat(extract<63:8>(v4032), 0x1)
   t54 = concat(extract<63:8>(v4250), ((extract<7:0>(v3985) >> 0x6) + ((((v4289 == 1) ? 0x1 : 0x0) & (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) | (((~(v4268) & ~(v4272)) == 1) ? 0x1 : 0x0))))
   t55 = concat(extract<63:8>(v4250), (((extract<7:0>(v3985) >> 0x6) + ((((v4289 == 1) ? 0x1 : 0x0) & (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) | (((~(v4268) & ~(v4272)) == 1) ? 0x1 : 0x0))) << 0x6))
   t56 = concat(0x0, ((((extract<7:0>(v4097) + (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v3985) & 0x7)) & 0x3f))
   t57 = concat(0x0, (((((extract<7:0>(v4097) + (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v3985) & 0x7)) & 0x3f) | (((extract<7:0>(v3985) >> 0x6) + ((((v4289 == 1) ? 0x1 : 0x0) & (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) | (((~(v4268) & ~(v4272)) == 1) ? 0x1 : 0x0))) << 0x6)))
   t58 = (v4493 ^ v4489)
   t59 = (v4495 * v4489)
   t60 = (v4506 >> 0x3c)
   t61 = (v4515 >> 0x20)
   t62 = (v4517 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
   t63 = (v4524 ^ v4502)
   t64 = (v4540 ^ v4538)
   t65 = (v4544 * v4538)
   t66 = (v4555 >> 0x3c)
   t67 = (v4564 >> 0x20)
   t68 = (v4566 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
   t69 = (v4531 * v4489)
   t70 = (v4573 ^ v4551)
   t71 = (v4584 * v4538)
   t72 = (v4580 ^ v4591)
   t73 = (v4602 ^ v4595)
   t74 = concat(0x0, ((v4616 == 0) ? 0x1 : 0x0))
   t75 = (v4633 ^ v4631)
   t76 = (v4635 * v4631)
   t77 = (v4646 >> 0x3c)
   t78 = (v4655 >> 0x20)
   t79 = (v4657 >> (zext<64>(extract<7:0>(v4648)) & 0x3f))
   t80 = (v4664 ^ v4642)
   t81 = (v4675 * v4631)
   t82 = (v4682 ^ v4591)
   t83 = (v4706 ^ v4686)
   t84 = concat(0x0, ((v4720 == 0) ? 0x1 : 0x0))
   t85 = (v4715 | v4611)
   t86 = concat(0x0, ((v4747 == 1) ? 0x1 : 0x0))
   t87 = (v4753 ^ v4751)
   t88 = (v4755 * v4751)
   t89 = (v4766 >> 0x3c)
   t90 = (v4775 >> 0x20)
   t91 = (v4777 >> (zext<64>(extract<7:0>(v4768)) & 0x3f))
   t92 = (v4784 ^ v4762)
   t93 = (v4791 * v4751)
   t94 = (v4798 ^ v4693)
   t95 = concat(0x0, ((v4824 == 0) ? 0x1 : 0x0))
   t96 = concat(0x0, ((v4824 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v4843)
   t98 = (v4481 * v4844)
   t99 = (v4867 - v4851)
  t100 = (v4851 + v4857)
  t101 = zext<?>(v4891)
  t102 = (v4938 * v4844)
  t103 = (v4950 - v4946)
  t104 = (v4946 + v4857)
  t105 = (v5038 * v4844)
  t106 = (v5050 - v5046)
  t107 = (v5046 + v4857)
  t108 = zext<?>(v5072)
  t109 = zext<?>(v5076)
  t110 = (v5109 * v4844)
  t111 = (v5161 - v5157)
  t112 = (v5157 + v4857)
  t113 = (v5138 * v4844)
  t114 = (v4859 - v5209)
  t115 = (v5209 + v4857)
  t116 = zext<?>(v5253)
  t117 = (v5677 ^ v5675)
  t118 = (v5679 * v5675)
  t119 = (v5690 >> 0x3c)
  t120 = (v5699 >> 0x20)
  t121 = (v5703 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
  t122 = (v5710 ^ v5701)
  t123 = (v5729 * v5675)
  t124 = (v5736 ^ v4591)
  t125 = zext<?>(v5751)
  t126 = zext<?>(v5759)
  t127 = zext<?>(v5788)
  t128 = zext<?>(v5797)
  t129 = zext<?>(v5810)
  t130 = zext<?>(v5818)
  t131 = zext<?>(v5826)
  t132 = (v6010 + v5740)
  t133 = (v6012 * v4844)
  t134 = zext<?>(v6058)
  t135 = zext<?>(v6068)
  t136 = zext<?>(v6078)
  t137 = concat(extract<63:16>(v6079), (extract<15:0>(v6078) + zext<?>(v6088)))
  t138 = concat(extract<63:16>(v6069), ((extract<15:0>(v6068) + extract<15:0>(v6058)) + zext<?>(v6104)))
  t139 = zext<?>(v6118)
  t140 = zext<?>(v6127)
  t141 = zext<?>(v6135)
  t142 = zext<?>(v6149)
  t143 = zext<?>(v6157)
  t144 = zext<?>(v6177)
  t145 = zext<?>(v6188)
  t146 = (v6197 << 0x20)
  t147 = (v6136 | v6199)
  t148 = concat(0x0, (((~(v6222) & ~(v6226)) == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (extract<15:0>(v6228) - zext<?>(v6232)))
  t150 = (v6246 & v6206)
  t151 = zext<?>(v6256)
  t152 = (v6257 << 0x35)
  t153 = (v6248 | v6259)
  t154 = (v6275 ^ v6273)
  t155 = (v6277 * v6273)
  t156 = (v6288 >> 0x3c)
  t157 = (v6297 >> 0x20)
  t158 = (v6299 >> (zext<64>(extract<7:0>(v6290)) & 0x3f))
  t159 = (v6306 ^ v6284)
  t160 = (v6322 ^ v6320)
  t161 = (v6324 * v6320)
  t162 = (v6335 >> 0x3c)
  t163 = (v6344 >> 0x20)
  t164 = (v6346 >> (zext<64>(extract<7:0>(v6337)) & 0x3f))
  t165 = (v6313 * v6273)
  t166 = (v6353 ^ v6331)
  t167 = (v6364 * v6320)
  t168 = (v6371 ^ v6360)
  t169 = (v6384 + v6020)
  t170 = (v6418 - v6033)
  t171 = (v6430 ^ v6428)
  t172 = (v6432 * v6428)
  t173 = (v6443 >> 0x3c)
  t174 = (v6452 >> 0x20)
  t175 = (v6454 >> (zext<64>(extract<7:0>(v6445)) & 0x3f))
  t176 = (v6468 + v6420)
  t177 = (v6461 ^ v6439)
  t178 = (v6478 * v6428)
  t179 = (v6485 ^ v6360)
  t180 = concat(0x0, ((v6518 == 0) ? 0x1 : 0x0))
  t181 = concat(0x0, ((v6518 == 1) ? 0x1 : 0x0))
  t182 = (v6537 ^ v6535)
  t183 = (v6539 * v6535)
  t184 = (v6550 >> 0x3c)
  t185 = (v6559 >> 0x20)
  t186 = (v6561 >> (zext<64>(extract<7:0>(v6552)) & 0x3f))
  t187 = (v6568 ^ v6546)
  t188 = (v6575 * v6535)
  t189 = zext<?>(v6586)
  t190 = (v6582 ^ v6360)
  t191 = concat(0x0, ((v6623 == 0) ? 0x1 : 0x0))
  t192 = concat(0x0, ((v6623 == 1) ? 0x1 : 0x0))
  t193 = (v6266 ^ v6640)
  t194 = (v6642 * v6640)
  t195 = (v6653 >> 0x3c)
  t196 = (v6662 >> 0x20)
  t197 = (v6664 >> (zext<64>(extract<7:0>(v6655)) & 0x3f))
  t198 = (v6671 ^ v6649)
  t199 = (v6687 * v6640)
  t200 = (v6694 ^ v6360)
  t201 = concat(0x0, ((v6720 == 0) ? 0x1 : 0x0))
  t202 = concat(0x0, ((v6720 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6739)
  t204 = zext<?>(v6747)
  t205 = (v6470 * v6755)
  t206 = (v6810 + v6033)
  t207 = -(v6906)
  t208 = (v7224 - v6814)
  t209 = (v7226 - v6916)
  t210 = (v7284 + v7234)
  t211 = (v7325 - v6814)
  t212 = (v7336 - v6916)
  t213 = (v7373 + v7365)
  t214 = (v6814 + v7383)
  t215 = (v7385 + v7387)
  t216 = (v7387 + v6814)
  t217 = (v7401 + v7397)
  t218 = (v7417 - v7409)
  t219 = (v7389 + v7397)
  t220 = (v7906 - v6814)
  t221 = (v7908 - v6916)
  t222 = (v7924 - v7397)
  t223 = (v7948 + v7940)
  t224 = (v7992 * v7994)
  t225 = (v8000 * v7996)
  t226 = (v8006 * v7996)
  t227 = (v8002 + v7994)
  t228 = (v8020 * v7994)
  t229 = (v8022 + v8008)
  t230 = (v8012 + v8034)
  t231 = (v8008 - v8034)
  t232 = (v8082 * v7994)
  t233 = (v8084 + v8046)
  t234 = (v8046 - v7994)
  t235 = (v8038 + v8132)
  t236 = (v8088 - v8132)
  t237 = zext<?>(v8212)
  t238 = zext<?>(v8215)
  t239 = (v8223 * v8216)
  t240 = (v8229 * v8216)
  t241 = (v8235 + v8231)
  t242 = (v8237 * v8245)
  t243 = (v8225 + v8247)
  t244 = (v8231 - v8247)
  t245 = (v8267 + v8267)
  t246 = (v8277 + v8279)
  t247 = (v8289 + v8291)
  t248 = (v8281 + v8293)
  t249 = (v8301 - v8269)
  t250 = (v8311 - v8269)
  t251 = (v8303 - v8323)
  t252 = (v8333 - v8323)
  t253 = (v8343 & v8315)
  t254 = (v8352 - v8345)
  t255 = (v8362 & v8364)
  t256 = concat(0x0, (((~(v8382) & ~(v8386)) == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, (((~(v8399) & ~(v8403)) == 1) ? 0x1 : 0x0))
  t258 = concat(0x0, (((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v8443)
  t260 = zext<?>(v8463)
  t261 = zext<?>(v8466)
  t262 = zext<?>(v8475)
  t263 = zext<?>(v8491)
  t264 = zext<?>(v8500)
  t265 = (v8354 & v8364)
  t266 = zext<?>(v8524)
  t267 = (v8525 << 0x28)
  t268 = (v8533 | v8509)
  t269 = (v8547 * v8540)
  t270 = (v8549 + v8259)
  t271 = (v8553 * v8561)
  t272 = (v8251 + v8563)
  t273 = (v8575 + v8259)
  t274 = (v8577 - v8563)
  t275 = (v8259 + v3457)
  t276 = (v8593 - v8563)
  t277 = (v8567 + v8613)
  t278 = (v8601 - v8613)
  t279 = (v8585 - v8613)
  t280 = (v8617 + v8641)
  t281 = (v8633 - v8641)
  t282 = (v8723 - v8721)
  t283 = (v8758 - v8756)
  t284 = zext<?>(v8805)
  t285 = (v8815 * v8808)
  t286 = (v8821 * v8808)
  t287 = zext<?>(v8831)
  t288 = zext<?>(v8839)
  t289 = (v8817 - v8854)
  t290 = (v8856 * v4844)
  t291 = (v8854 + v8864)
  t292 = (v8823 - v8868)
  t293 = (v8876 * v8561)
  t294 = (v8864 + v8895)
  t295 = -(v8899)
  t296 = (v8868 + v8895)
  t297 = (v8921 + v8917)
  t298 = zext<?>(v8950)
  t299 = zext<?>(v8958)
  t300 = (v8982 >> 0x1f)
  t301 = zext<?>(v8993)
  t302 = zext<?>(v8996)
  t303 = zext<?>(v9004)
  t304 = zext<?>(v9007)
  t305 = concat(0x0, (((~(v9024) & ~(v9028)) == 1) ? 0x1 : 0x0))
  t306 = concat(0x0, (((~(v9041) & ~(v9045)) == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v9049)
  t308 = zext<?>(v9060)
  t309 = zext<?>(v9068)
  t310 = zext<?>(v9077)
  t311 = zext<?>(v9086)
  t312 = (v9078 << 0x1f)
  t313 = (v9108 >> 0x3e)
  t314 = concat(0x0, extract<7:0>(v9110))
  t315 = concat(extract<63:8>(v8997), (((~(v9135) & ~(v9139)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v9143)
  t317 = concat(extract<63:8>(v9144), ((v9157 == 1) ? 0x1 : 0x0))
  t318 = concat(0x0, ((((~(v9024) & ~(v9028)) == 1) ? 0x1 : 0x0) & ((v9157 == 1) ? 0x1 : 0x0)))
  t319 = concat(0x0, (((((~(v9024) & ~(v9028)) == 1) ? 0x1 : 0x0) & ((v9157 == 1) ? 0x1 : 0x0)) | (((~(v9135) & ~(v9139)) == 1) ? 0x1 : 0x0)))
  t320 = concat(extract<63:8>(v9254), (((~(v9177) & ~(v9181)) == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v9282)
  t322 = zext<?>(v9291)
  t323 = concat(extract<63:8>(v9292), ((v9305 == 1) ? 0x1 : 0x0))
  t324 = concat(0x0, (extract<7:0>(v9110) + (((((~(v9024) & ~(v9028)) == 1) ? 0x1 : 0x0) & ((v9157 == 1) ? 0x1 : 0x0)) | (((~(v9135) & ~(v9139)) == 1) ? 0x1 : 0x0))))
  t325 = concat(0x0, ((((~(v9041) & ~(v9045)) == 1) ? 0x1 : 0x0) & ((v9305 == 1) ? 0x1 : 0x0)))
  t326 = concat(0x0, (((((~(v9041) & ~(v9045)) == 1) ? 0x1 : 0x0) & ((v9305 == 1) ? 0x1 : 0x0)) | (((~(v9177) & ~(v9181)) == 1) ? 0x1 : 0x0)))
  t327 = concat(0x0, ((((((~(v9041) & ~(v9045)) == 1) ? 0x1 : 0x0) & ((v9305 == 1) ? 0x1 : 0x0)) | (((~(v9177) & ~(v9181)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9110)))
  t328 = concat(0x0, ((extract<7:0>(v9110) + (((((~(v9024) & ~(v9028)) == 1) ? 0x1 : 0x0) & ((v9157 == 1) ? 0x1 : 0x0)) | (((~(v9135) & ~(v9139)) == 1) ? 0x1 : 0x0))) - ((((((~(v9041) & ~(v9045)) == 1) ? 0x1 : 0x0) & ((v9305 == 1) ? 0x1 : 0x0)) | (((~(v9177) & ~(v9181)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9110))))
  t329 = (v9355 & v9101)
  t330 = zext<?>(v9365)
  t331 = (v9366 << 0x3e)
  t332 = (v9357 | v9368)
  t333 = (v9382 - v8868)
  t334 = (v9384 - v8895)
  t335 = (v9392 - v8917)
  t336 = (v8907 - v8917)
  t337 = (v9422 + v9418)
  t338 = (v9408 - v9418)
  t339 = (v9523 | v6520)
  t340 = (v9542 | v9544)
  t341 = (v9546 | v9553)
  t342 = (v9555 | v9562)
  t343 = (v9564 | v9416)
  t344 = (v9571 | v9578)
  t345 = (v9580 | v9525)
  t346 = (v9657 | v9544)
  t347 = (v9671 | v9562)
  t348 = (v9673 | v9664)
  t349 = (v9680 | v9687)
  t350 = (v9705 | v9578)
  t351 = (v9712 | v9525)
  t352 = (v9763 - v9761)
  t353 = (v9375 - v9796)
  t354 = (v9810 - v9796)
  t355 = (v9796 + v9806)
  t356 = (v9812 - v9806)
  t357 = (v9861 & v9863)
  t358 = (v9872 << 0x28)
  t359 = (v9865 | v9874)
  t360 = (v9890 * v9888)
  t361 = (v9898 * v9896)
  t362 = (v9900 + v9904)
  t363 = (v9906 * v9914)
  t364 = (v9896 + v9916)
  t365 = (v9928 - v9920)
  t366 = (v9892 + v9930)
  t367 = (v9940 * v9948)
  t368 = (v9916 + v9950)
  t369 = (v9904 - v9954)
  t370 = (v9970 - v9950)
  t371 = (v9984 - v9980)
  t372 = (v9950 + v9938)
  t373 = (v9962 - v9980)
  t374 = (v10004 + v9980)
  t375 = (v10012 - v10000)
  t376 = (v10020 + v10000)
  t377 = (v10044 + v10036)
  t378 = (v10077 + v5740)
  t379 = (v10079 * v9914)
  t380 = (v10093 - v10087)
  t381 = (v10103 + v10095)
  t382 = (v10105 * v9948)
  t383 = (v10113 + v10087)
  t384 = (v10127 - v10119)
  t385 = (v10141 - v10119)
  t386 = (v10143 - v10137)
  t387 = (v10161 + v10159)
  t388 = (v10177 - v10119)
  t389 = (v10179 - v10137)
  t390 = (v10197 - v10195)
  t391 = (v10213 + v10205)
  t392 = (v10119 + v10195)
  t393 = (v10223 + v10137)
  t394 = (v10247 + v10239)
  t395 = (v10358 * v10091)
  t396 = (v10364 * v10091)
  t397 = (v10370 + v10366)
  t398 = (v10372 * v10117)
  t399 = (v10366 - v10380)
  t400 = (v10384 - v10394)
  t401 = (v10408 + v10398)
  t402 = (v10430 + v10422)
  t403 = (v10422 - v10440)
  t404 = (v10452 + v10444)
  t405 = (v10360 + v10317)
  t406 = (v10466 + v10380)
  t407 = (v10474 + v10406)
  t408 = (v10490 + v10440)
  t409 = (v10506 + v7973)
  t410 = (v10329 + v10514)
  t411 = (v10522 + 0x923a0)
  t412 = (v10706 * v10704)
  t413 = (v10712 >> 0x20)
  t414 = (v10721 >> 0x3c)
  t415 = (v10714 >> (zext<64>(extract<7:0>(v10723)) & 0x3f))
  t416 = (v10730 ^ v10708)
  t417 = (v10739 * v10704)
  t418 = (v10746 ^ v10700)
  t419 = (v10702 << 0x30)
  t420 = (v10757 | v10596)
  t421 = (v10771 * v10750)
  t422 = -(v10773)
  t423 = (v10789 * v10750)
  t424 = (v10795 ^ v10700)
  t425 = (v10797 ^ v10791)
  t426 = (v10811 * v10750)
  t427 = (v10817 - v10813)
  t428 = extract<63:56>(v2048)
  t429 = extract<55:48>(v2048)
  t430 = extract<47:40>(v2048)
  t431 = extract<39:32>(v2048)
  t432 = extract<31:24>(v2048)
  t433 = extract<23:16>(v2048)
  t434 = extract<15:8>(v2048)
  t435 = extract<63:56>(v2050)
  t436 = extract<55:48>(v2050)
  t437 = extract<47:40>(v2050)
  t438 = extract<39:32>(v2050)
  t439 = extract<31:24>(v2050)
  t440 = extract<23:16>(v2050)
  t441 = extract<15:8>(v2050)
  t442 = extract<63:56>(v2054)
  t443 = extract<55:48>(v2054)
  t444 = extract<47:40>(v2054)
  t445 = extract<39:32>(v2054)
  t446 = extract<31:24>(v2054)
  t447 = extract<23:16>(v2054)
  t448 = extract<15:8>(v2054)
  t449 = extract<63:56>(v2058)
  t450 = extract<55:48>(v2058)
  t451 = extract<47:40>(v2058)
  t452 = extract<39:32>(v2058)
  t453 = extract<31:24>(v2058)
  t454 = extract<23:16>(v2058)
  t455 = extract<15:8>(v2058)
  t456 = extract<63:56>(v2056)
  t457 = extract<55:48>(v2056)
  t458 = extract<47:40>(v2056)
  t459 = extract<39:32>(v2056)
  t460 = extract<31:24>(v2056)
  t461 = extract<23:16>(v2056)
  t462 = extract<15:8>(v2056)
  t463 = extract<63:56>(v2051)
  t464 = extract<55:48>(v2051)
  t465 = extract<47:40>(v2051)
  t466 = extract<39:32>(v2051)
  t467 = extract<31:24>(v2051)
  t468 = extract<23:16>(v2051)
  t469 = extract<15:8>(v2051)
  t470 = extract<63:56>(v2053)
  t471 = extract<55:48>(v2053)
  t472 = extract<47:40>(v2053)
  t473 = extract<39:32>(v2053)
  t474 = extract<31:24>(v2053)
  t475 = extract<23:16>(v2053)
  t476 = extract<15:8>(v2053)
  t477 = extract<63:56>(v2055)
  t478 = extract<55:48>(v2055)
  t479 = extract<47:40>(v2055)
  t480 = extract<39:32>(v2055)
  t481 = extract<31:24>(v2055)
  t482 = extract<23:16>(v2055)
  t483 = extract<15:8>(v2055)
  t484 = extract<63:56>(v2057)
  t485 = extract<55:48>(v2057)
  t486 = extract<47:40>(v2057)
  t487 = extract<39:32>(v2057)
  t488 = extract<31:24>(v2057)
  t489 = extract<23:16>(v2057)
  t490 = extract<15:8>(v2057)
  t491 = extract<63:56>(v2403)
  t492 = extract<55:48>(v2403)
  t493 = extract<47:40>(v2403)
  t494 = extract<39:32>(v2403)
  t495 = extract<31:24>(v2403)
  t496 = extract<23:16>(v2403)
  t497 = extract<15:8>(v2403)
  t498 = extract<63:56>(v2059)
  t499 = extract<55:48>(v2059)
  t500 = extract<47:40>(v2059)
  t501 = extract<39:32>(v2059)
  t502 = extract<31:24>(v2059)
  t503 = extract<23:16>(v2059)
  t504 = extract<15:8>(v2059)
  t505 = extract<63:56>(v2049)
  t506 = extract<55:48>(v2049)
  t507 = extract<47:40>(v2049)
  t508 = extract<39:32>(v2049)
  t509 = extract<31:24>(v2049)
  t510 = extract<23:16>(v2049)
  t511 = extract<15:8>(v2049)
  t512 = extract<63:56>(v3366)
  t513 = extract<55:48>(v3366)
  t514 = extract<47:40>(v3366)
  t515 = extract<39:32>(v3366)
  t516 = extract<31:24>(v3366)
  t517 = extract<23:16>(v3366)
  t518 = extract<15:8>(v3366)
  t519 = extract<63:56>(v3379)
  t520 = extract<55:48>(v3379)
  t521 = extract<47:40>(v3379)
  t522 = extract<39:32>(v3379)
  t523 = extract<31:24>(v3379)
  t524 = extract<23:16>(v3379)
  t525 = extract<15:8>(v3379)
  t526 = extract<63:56>(v3405)
  t527 = extract<55:48>(v3405)
  t528 = extract<47:40>(v3405)
  t529 = extract<39:32>(v3405)
  t530 = extract<31:24>(v3405)
  t531 = extract<23:16>(v3405)
  t532 = extract<15:8>(v3405)
  t533 = extract<63:56>(v3418)
  t534 = extract<55:48>(v3418)
  t535 = extract<47:40>(v3418)
  t536 = extract<39:32>(v3418)
  t537 = extract<31:24>(v3418)
  t538 = extract<23:16>(v3418)
  t539 = extract<15:8>(v3418)
  t540 = extract<63:56>(v3431)
  t541 = extract<55:48>(v3431)
  t542 = extract<47:40>(v3431)
  t543 = extract<39:32>(v3431)
  t544 = extract<31:24>(v3431)
  t545 = extract<23:16>(v3431)
  t546 = extract<15:8>(v3431)
  t547 = extract<63:56>(v3457)
  t548 = extract<55:48>(v3457)
  t549 = extract<47:40>(v3457)
  t550 = extract<39:32>(v3457)
  t551 = extract<31:24>(v3457)
  t552 = extract<23:16>(v3457)
  t553 = extract<15:8>(v3457)
  t554 = extract<63:56>(v3470)
  t555 = extract<55:48>(v3470)
  t556 = extract<47:40>(v3470)
  t557 = extract<39:32>(v3470)
  t558 = extract<31:24>(v3470)
  t559 = extract<23:16>(v3470)
  t560 = extract<15:8>(v3470)
  t561 = extract<63:56>(v3483)
  t562 = extract<55:48>(v3483)
  t563 = extract<47:40>(v3483)
  t564 = extract<39:32>(v3483)
  t565 = extract<31:24>(v3483)
  t566 = extract<23:16>(v3483)
  t567 = extract<15:8>(v3483)
  t568 = extract<31:0>(v3570)
  t569 = -(v3537)
  t570 = (v3554 - v3537)
  t571 = ((extract<31:0>(v3601) + v3577) + zext<?>(v3605))
  t572 = extract<63:56>(v3531)
  t573 = extract<55:48>(v3531)
  t574 = extract<47:40>(v3531)
  t575 = extract<39:32>(v3531)
  t576 = extract<31:24>(v3531)
  t577 = extract<23:16>(v3531)
  t578 = extract<15:8>(v3531)
  t579 = -(v3911)
  t580 = (v3945 - 0x4)
  t581 = ((extract<31:0>(v3933) + v3876) + zext<?>(v3954))
  t582 = extract<31:0>(v3985)
  t583 = (v4028 >> 0x2)
  t584 = (v4094 >> 0x3)
  t585 = -((extract<7:0>(v3985) & 0x7))
  t586 = extract<31:0>(v4140)
  t587 = extract<31:0>(v4170)
  t588 = extract<63:56>(v3985)
  t589 = extract<55:48>(v3985)
  t590 = extract<47:40>(v3985)
  t591 = extract<39:32>(v3985)
  t592 = extract<31:24>(v3985)
  t593 = extract<23:16>(v3985)
  t594 = extract<15:8>(v3985)
  t595 = -(((extract<7:0>(v4097) + (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) & 0x7))
  t596 = ((extract<7:0>(v4097) + (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) & 0x7)
  t597 = (((((extract<7:0>(v4097) + (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v3985) & 0x7)) & 0x3f) | (((extract<7:0>(v3985) >> 0x6) + ((((v4289 == 1) ? 0x1 : 0x0) & (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0)) | (((~(v4268) & ~(v4272)) == 1) ? 0x1 : 0x0))) << 0x6))
  t598 = extract<63:56>(v4591)
  t599 = extract<55:48>(v4591)
  t600 = extract<47:40>(v4591)
  t601 = extract<39:32>(v4591)
  t602 = extract<31:24>(v4591)
  t603 = extract<23:16>(v4591)
  t604 = extract<15:8>(v4591)
  t605 = (v4802 - v4809)
  t606 = (extract<31:0>(v4841) & extract<31:0>(v4749))
  t607 = concat(0x0, 0x0, 0x0, v4672)
  t608 = extract<63:56>(v4892)
  t609 = extract<55:48>(v4892)
  t610 = extract<47:40>(v4892)
  t611 = extract<39:32>(v4892)
  t612 = extract<63:56>(v4960)
  t613 = extract<55:48>(v4960)
  t614 = extract<47:40>(v4960)
  t615 = extract<39:32>(v4960)
  t616 = extract<31:24>(v4960)
  t617 = extract<23:16>(v4960)
  t618 = extract<15:8>(v4960)
  t619 = extract<63:56>(v4979)
  t620 = extract<55:48>(v4979)
  t621 = extract<47:40>(v4979)
  t622 = extract<39:32>(v4979)
  t623 = extract<31:24>(v4979)
  t624 = extract<23:16>(v4979)
  t625 = extract<15:8>(v4979)
  t626 = concat(0x0, v4672)
  t627 = zext<?>(v5075)
  t628 = extract<63:56>(v5077)
  t629 = extract<55:48>(v5077)
  t630 = extract<47:40>(v5077)
  t631 = extract<39:32>(v5077)
  t632 = extract<31:24>(v5076)
  t633 = extract<23:16>(v5076)
  t634 = extract<63:56>(v4844)
  t635 = extract<55:48>(v4844)
  t636 = extract<47:40>(v4844)
  t637 = extract<39:32>(v4844)
  t638 = extract<31:24>(v4843)
  t639 = extract<23:16>(v4843)
  t640 = extract<15:8>(v4843)
  t641 = extract<63:56>(v5171)
  t642 = extract<55:48>(v5171)
  t643 = extract<47:40>(v5171)
  t644 = extract<39:32>(v5171)
  t645 = extract<31:24>(v5171)
  t646 = extract<23:16>(v5171)
  t647 = extract<15:8>(v5171)
  t648 = extract<63:56>(v5192)
  t649 = extract<55:48>(v5192)
  t650 = extract<47:40>(v5192)
  t651 = extract<39:32>(v5192)
  t652 = extract<31:24>(v5192)
  t653 = extract<23:16>(v5192)
  t654 = extract<15:8>(v5192)
  t655 = zext<?>(v5252)
  t656 = extract<63:56>(v5254)
  t657 = extract<55:48>(v5254)
  t658 = extract<47:40>(v5254)
  t659 = extract<39:32>(v5254)
  t660 = extract<31:24>(v5253)
  t661 = extract<23:16>(v5253)
  t662 = (v5072 & v4891)
  t663 = extract<31:0>((v5073 + v5749))
  t664 = extract<63:56>(v5073)
  t665 = extract<55:48>(v5073)
  t666 = extract<47:40>(v5073)
  t667 = extract<39:32>(v5073)
  t668 = extract<63:56>(v5752)
  t669 = extract<55:48>(v5752)
  t670 = extract<47:40>(v5752)
  t671 = extract<39:32>(v5752)
  t672 = extract<31:24>(v5751)
  t673 = extract<23:16>(v5751)
  t674 = extract<15:8>(v5751)
  t675 = (v5759 - v5751)
  t676 = (v5788 - v5751)
  t677 = (v4891 & 0x1fffff)
  t678 = (v5759 & 0x1fffff)
  t679 = (v5797 & 0x1fffff)
  t680 = extract<63:56>(v5740)
  t681 = extract<55:48>(v5740)
  t682 = extract<47:40>(v5740)
  t683 = extract<39:32>(v5740)
  t684 = extract<31:24>(v5740)
  t685 = extract<23:16>(v5740)
  t686 = extract<15:8>(v5740)
  t687 = (v5072 >> 0x15)
  t688 = (v4891 >> 0x15)
  t689 = (v5751 >> 0x14)
  t690 = (v5818 - v5826)
  t691 = (v5818 - v5810)
  t692 = (extract<31:0>(v6110) - extract<31:0>(v6094))
  t693 = (v6118 << 0x15)
  t694 = (v6127 | v5826)
  t695 = (v5253 & v5076)
  t696 = (v6149 + v6149)
  t697 = extract<63:56>(v6158)
  t698 = extract<55:48>(v6158)
  t699 = extract<47:40>(v6158)
  t700 = extract<39:32>(v6158)
  t701 = extract<31:24>(v6157)
  t702 = extract<23:16>(v6157)
  t703 = extract<15:8>(v6157)
  t704 = (v5076 + v5253)
  t705 = (v6177 - v6157)
  t706 = (v5253 - v6177)
  t707 = (v6177 - v6188)
  t708 = (extract<15:0>(v6228) - zext<?>(v6232))
  t709 = zext<?>(v6255)
  t710 = extract<63:56>(v6399)
  t711 = extract<55:48>(v6399)
  t712 = extract<47:40>(v6399)
  t713 = extract<39:32>(v6399)
  t714 = extract<31:24>(v6399)
  t715 = extract<23:16>(v6399)
  t716 = extract<15:8>(v6399)
  t717 = (v6489 - v6496)
  t718 = (extract<31:0>(v6533) & v4843)
  t719 = (v6594 - v6601)
  t720 = (v6698 - v6705)
  t721 = (extract<31:0>(v6737) & extract<31:0>(v6638))
  t722 = (v6739 & v6586)
  t723 = extract<63:56>(v6748)
  t724 = extract<55:48>(v6748)
  t725 = extract<47:40>(v6748)
  t726 = extract<39:32>(v6748)
  t727 = extract<31:24>(v6747)
  t728 = extract<23:16>(v6747)
  t729 = extract<15:8>(v6747)
  t730 = extract<63:56>(v6916)
  t731 = extract<55:48>(v6916)
  t732 = extract<47:40>(v6916)
  t733 = extract<39:32>(v6916)
  t734 = extract<31:24>(v6916)
  t735 = extract<23:16>(v6916)
  t736 = extract<15:8>(v6916)
  t737 = extract<63:56>(v7973)
  t738 = extract<55:48>(v7973)
  t739 = extract<47:40>(v7973)
  t740 = extract<39:32>(v7973)
  t741 = extract<31:24>(v7973)
  t742 = extract<23:16>(v7973)
  t743 = extract<15:8>(v7973)
  t744 = extract<63:56>(v8174)
  t745 = extract<55:48>(v8174)
  t746 = extract<47:40>(v8174)
  t747 = extract<39:32>(v8174)
  t748 = extract<31:24>(v8174)
  t749 = extract<23:16>(v8174)
  t750 = extract<15:8>(v8174)
  t751 = extract<31:0>(v8210)
  t752 = (v8212 >> 0x1a)
  t753 = (v8291 - v8293)
  t754 = (v8279 - v8313)
  t755 = (v8335 - v8293)
  t756 = extract<63:56>(v8315)
  t757 = extract<55:48>(v8315)
  t758 = extract<47:40>(v8315)
  t759 = extract<39:32>(v8315)
  t760 = extract<31:24>(v8315)
  t761 = extract<23:16>(v8315)
  t762 = extract<15:8>(v8315)
  t763 = (v8313 - v8315)
  t764 = (extract<31:0>(v8405) - zext<?>(v8437))
  t765 = extract<63:56>(v8444)
  t766 = extract<55:48>(v8444)
  t767 = extract<47:40>(v8444)
  t768 = extract<39:32>(v8444)
  t769 = extract<31:24>(v8443)
  t770 = extract<23:16>(v8443)
  t771 = extract<15:8>(v8443)
  t772 = extract<31:0>(v8388)
  t773 = (v8463 - extract<31:0>(v8422))
  t774 = (v8466 & v8443)
  t775 = (v8325 - v8315)
  t776 = ((extract<31:0>(v8388) + v8443) + zext<?>(v8485))
  t777 = (v8491 - extract<31:0>(v8422))
  t778 = (v8366 - v8509)
  t779 = (v8500 - (v8475 + zext<?>(v8518)))
  t780 = extract<63:56>(v8667)
  t781 = extract<55:48>(v8667)
  t782 = extract<47:40>(v8667)
  t783 = extract<39:32>(v8667)
  t784 = extract<31:24>(v8667)
  t785 = extract<23:16>(v8667)
  t786 = extract<15:8>(v8667)
  t787 = extract<63:56>(v8737)
  t788 = extract<55:48>(v8737)
  t789 = extract<47:40>(v8737)
  t790 = extract<39:32>(v8737)
  t791 = extract<31:24>(v8737)
  t792 = extract<23:16>(v8737)
  t793 = extract<15:8>(v8737)
  t794 = extract<63:56>(v8772)
  t795 = extract<55:48>(v8772)
  t796 = extract<47:40>(v8772)
  t797 = extract<39:32>(v8772)
  t798 = extract<31:24>(v8772)
  t799 = extract<23:16>(v8772)
  t800 = extract<15:8>(v8772)
  t801 = zext<?>(v8804)
  t802 = extract<31:0>(v8829)
  t803 = extract<63:56>(v8868)
  t804 = extract<55:48>(v8868)
  t805 = extract<47:40>(v8868)
  t806 = extract<39:32>(v8868)
  t807 = extract<31:24>(v8868)
  t808 = extract<23:16>(v8868)
  t809 = extract<15:8>(v8868)
  t810 = extract<63:56>(v8929)
  t811 = extract<55:48>(v8929)
  t812 = extract<47:40>(v8929)
  t813 = extract<39:32>(v8929)
  t814 = extract<31:24>(v8929)
  t815 = extract<23:16>(v8929)
  t816 = extract<15:8>(v8929)
  t817 = (extract<31:0>(v8829) & 0x7fffffff)
  t818 = (v8839 & 0x7fffffff)
  t819 = extract<31:0>(v8986)
  t820 = (v8993 & 0x7fffffff)
  t821 = (v8950 - v8958)
  t822 = -(v8958)
  t823 = (v9004 + extract<31:0>(v9030))
  t824 = (v9049 & 0x7fffffff)
  t825 = (v9049 - v9007)
  t826 = (v9068 - extract<31:0>(v9047))
  t827 = (0x7fffffff & v9077)
  t828 = (v8996 - v9060)
  t829 = extract<31:0>(v9030)
  t830 = (v9143 & 0x7fffffff)
  t831 = (v9086 - v9060)
  t832 = extract<63:56>(v9202)
  t833 = extract<55:48>(v9202)
  t834 = extract<47:40>(v9202)
  t835 = extract<39:32>(v9202)
  t836 = extract<31:24>(v9202)
  t837 = extract<23:16>(v9202)
  t838 = extract<15:8>(v9202)
  t839 = extract<63:56>(v9215)
  t840 = extract<55:48>(v9215)
  t841 = extract<47:40>(v9215)
  t842 = extract<39:32>(v9215)
  t843 = extract<31:24>(v9215)
  t844 = extract<23:16>(v9215)
  t845 = extract<15:8>(v9215)
  t846 = extract<63:56>(v9228)
  t847 = extract<55:48>(v9228)
  t848 = extract<47:40>(v9228)
  t849 = extract<39:32>(v9228)
  t850 = extract<31:24>(v9228)
  t851 = extract<23:16>(v9228)
  t852 = extract<15:8>(v9228)
  t853 = extract<63:56>(v9254)
  t854 = extract<55:48>(v9254)
  t855 = extract<47:40>(v9254)
  t856 = extract<39:32>(v9254)
  t857 = extract<31:24>(v9254)
  t858 = extract<23:16>(v9254)
  t859 = extract<15:8>(v9254)
  t860 = extract<63:56>(v9269)
  t861 = extract<55:48>(v9269)
  t862 = extract<47:40>(v9269)
  t863 = extract<39:32>(v9269)
  t864 = extract<31:24>(v9269)
  t865 = extract<23:16>(v9269)
  t866 = extract<15:8>(v9269)
  t867 = (v9007 + extract<31:0>(v9047))
  t868 = -(v9282)
  t869 = (v9291 & 0x7fffffff)
  t870 = ((extract<7:0>(v9110) + (((((~(v9024) & ~(v9028)) == 1) ? 0x1 : 0x0) & ((v9157 == 1) ? 0x1 : 0x0)) | (((~(v9135) & ~(v9139)) == 1) ? 0x1 : 0x0))) - ((((((~(v9041) & ~(v9045)) == 1) ? 0x1 : 0x0) & ((v9305 == 1) ? 0x1 : 0x0)) | (((~(v9177) & ~(v9181)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9110)))
  t871 = zext<?>(v9364)
  t872 = extract<63:56>(v9446)
  t873 = extract<55:48>(v9446)
  t874 = extract<47:40>(v9446)
  t875 = extract<39:32>(v9446)
  t876 = extract<31:24>(v9446)
  t877 = extract<23:16>(v9446)
  t878 = extract<15:8>(v9446)
  t879 = extract<63:56>(v9777)
  t880 = extract<55:48>(v9777)
  t881 = extract<47:40>(v9777)
  t882 = extract<39:32>(v9777)
  t883 = extract<31:24>(v9777)
  t884 = extract<23:16>(v9777)
  t885 = extract<15:8>(v9777)
  t886 = extract<63:56>(v9840)
  t887 = extract<55:48>(v9840)
  t888 = extract<47:40>(v9840)
  t889 = extract<39:32>(v9840)
  t890 = extract<31:24>(v9840)
  t891 = extract<23:16>(v9840)
  t892 = extract<15:8>(v9840)
  t893 = extract<63:56>(v10058)
  t894 = extract<55:48>(v10058)
  t895 = extract<47:40>(v10058)
  t896 = extract<39:32>(v10058)
  t897 = extract<31:24>(v10058)
  t898 = extract<23:16>(v10058)
  t899 = extract<15:8>(v10058)
  t900 = extract<63:56>(v10261)
  t901 = extract<55:48>(v10261)
  t902 = extract<47:40>(v10261)
  t903 = extract<39:32>(v10261)
  t904 = extract<31:24>(v10261)
  t905 = extract<23:16>(v10261)
  t906 = extract<15:8>(v10261)
  t907 = extract<63:56>(v10578)
  t908 = extract<55:48>(v10578)
  t909 = extract<47:40>(v10578)
  t910 = extract<39:32>(v10578)
  t911 = extract<31:24>(v10578)
  t912 = extract<23:16>(v10578)
  t913 = extract<15:8>(v10578)
  t914 = extract<63:56>(v10586)
  t915 = extract<55:48>(v10586)
  t916 = extract<47:40>(v10586)
  t917 = extract<39:32>(v10586)
  t918 = extract<31:24>(v10586)
  t919 = extract<23:16>(v10586)
  t920 = extract<15:8>(v10586)
  t921 = extract<63:56>(v10618)
  t922 = extract<55:48>(v10618)
  t923 = extract<47:40>(v10618)
  t924 = extract<39:32>(v10618)
  t925 = extract<31:24>(v10618)
  t926 = extract<23:16>(v10618)
  t927 = extract<15:8>(v10618)
  t928 = extract<63:56>(v10616)
  t929 = extract<55:48>(v10616)
  t930 = extract<47:40>(v10616)
  t931 = extract<39:32>(v10616)
  t932 = extract<31:24>(v10616)
  t933 = extract<23:16>(v10616)
  t934 = extract<15:8>(v10616)
  t935 = extract<7:0>(v10764)
  t936 = (0x2 * extract<7:0>(v10764))
  t937 = (0x3 * extract<7:0>(v10764))
  t938 = (0x4 * extract<7:0>(v10764))
  t939 = (0x5 * extract<7:0>(v10764))
  t940 = (0x6 * extract<7:0>(v10764))
  t941 = (0x7 * extract<7:0>(v10764))
  t942 = (0x8 * extract<7:0>(v10764))
  t943 = (0x9 * extract<7:0>(v10764))
  t944 = (0xa * extract<7:0>(v10764))
  t945 = (0xb * extract<7:0>(v10764))
  t946 = (0xc * extract<7:0>(v10764))
  t947 = (0xd * extract<7:0>(v10764))
  t948 = (0xe * extract<7:0>(v10764))
  t949 = (0xf * extract<7:0>(v10764))
  t950 = (0x10 * extract<7:0>(v10764))
  t951 = (0x11 * extract<7:0>(v10764))
  t952 = (0x12 * extract<7:0>(v10764))
  t953 = (0x13 * extract<7:0>(v10764))
  t954 = (0x14 * extract<7:0>(v10764))
  t955 = (0x15 * extract<7:0>(v10764))
  t956 = (0x16 * extract<7:0>(v10764))
  t957 = (0x17 * extract<7:0>(v10764))
  t958 = (0x18 * extract<7:0>(v10764))
  t959 = (0x19 * extract<7:0>(v10764))
  t960 = (0x1a * extract<7:0>(v10764))
  t961 = (0x1b * extract<7:0>(v10764))
  t962 = (0x1c * extract<7:0>(v10764))
  t963 = (0x1d * extract<7:0>(v10764))
  t964 = (0x1e * extract<7:0>(v10764))
  t965 = (0x1f * extract<7:0>(v10764))
  t966 = (0x20 * extract<7:0>(v10764))
  t967 = (0x21 * extract<7:0>(v10764))
  t968 = (0x22 * extract<7:0>(v10764))
  t969 = (0x23 * extract<7:0>(v10764))
  t970 = (0x24 * extract<7:0>(v10764))
  t971 = (0x25 * extract<7:0>(v10764))
  t972 = (0x26 * extract<7:0>(v10764))
  t973 = (0x27 * extract<7:0>(v10764))
  t974 = (0x28 * extract<7:0>(v10764))
  t975 = (0x29 * extract<7:0>(v10764))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400c426b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420fea9f: mov rbp, rsp
    rbp = v2770;

    // 0x1420feaa9: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1420feab8: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1420feae0: mov r15, rsi
    r15 = v2833;

    // 0x1420feae7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1420feb21: mov r11, rax
    r11 = v2899;

    // 0x1420feb24: mov rsi, rax
    rsi = v2899;

    // 0x1420feb27: xor r11, r10
    r11 = v2901;

    // 0x1420feb2e: mov rcx, r11
    rcx = v2914;

    // 0x1420feb35: mov rax, r11
    rax = v2914;

    // 0x1420feb5d: mov r10, rsi
    r10 = v2905;

    // 0x1420feb60: xor r10, r8
    r10 = v2964;

    // 0x1420feb67: mov rcx, r10
    rcx = v2975;

    // 0x1420feb6e: mov r11, r10
    r11 = v2975;

    // 0x1420feb82: mov rbx, r11
    rbx = v3011;

    // 0x1420feb8f: mov r10, rsi
    r10 = v2905;

    // 0x1420feb99: xor r10, r8
    r10 = v3024;

    // 0x1420feba0: mov rcx, r10
    rcx = v3046;

    // 0x1420feba7: mov r11, r10
    r11 = v3046;

    // 0x1420febc5: mov rax, rbx
    rax = v3022;

    // 0x1420febdf: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1420febe7: mov r8, r14
    r8 = v2861;

    // 0x1420febef: or r10, rcx
    r10 = v3077;

    // 0x1420febff: mov r11, rsi
    r11 = v2905;

    // 0x1420fec02: xor r11, r10
    r11 = v3152;

    // 0x1420fec09: mov rcx, r11
    rcx = v3163;

    // 0x1420fec10: mov r14, r11
    r14 = v3163;

    // 0x1420fec3f: imul r9, rax
    r9 = v2945;

    // 0x1420fec56: imul r9, r15
    r9 = v3264;

    // 0x1420fec69: mov rcx, r13
    rcx = v2805;

    // 0x1420fec6f: mov r13, rax
    r13 = v3295;

    // 0x1420fec89: add rdi, r10
    rdi = v3333;

    // 0x1420fec8c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1420fec97: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1420feca3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1420fecbb: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1420fecc7: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1420fecd6: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1420fecf4: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1420fed03: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1420fed12: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1420fed40: mov r10, r14
    r10 = v3498;

    // 0x1420fed53: imul rdi, rax
    rdi = t1;

    // 0x1420fed57: lea r11, [r14 + rdi]
    r11 = v3531;

    // 0x1420fed5b: and r11, r9
    r11 = t2;

    // 0x1420fed5e: lea rbx, [r14 + rdi]
    rbx = v3531;

    // 0x1420fed62: add rbx, 4
    rbx = t3;

    // 0x1420fed66: and rbx, r9
    rbx = t4;

    // 0x1420fed6d: mov r9, rdi
    r9 = v3531;

    // 0x1420fed70: shr r9, 0x28
    r9 = t5;

    // 0x1420fed74: add r14d, r9d
    r14 = t6;

    // 0x1420fed7d: seta r15b
    r15 = t7;

    // 0x1420fed84: adc r15d, r14d
    r15 = t8;

    // 0x1420fed87: shl r15, 0x28
    r15 = t9;

    // 0x1420fed8b: or r15, rbx
    r15 = t10;

    // 0x1420fed92: sub r10, r15
    r10 = t11;

    // 0x1420fed95: mov r14, qword ptr [rbp - 0x48]
    r14 = v2833;

    // 0x1420fed99: imul r10, r14
    r10 = v3636;

    // 0x1420feda7: mov rbx, rcx
    rbx = v3293;

    // 0x1420fedad: mov rcx, rdx
    rcx = v3124;

    // 0x1420fedb7: sub r11, r15
    r11 = t12;

    // 0x1420fedba: lea rdx, [r10 + r15]
    rdx = t13;

    // 0x1420fedbe: sub r11, r10
    r11 = t14;

    // 0x1420fedcb: add r10, r11
    r10 = t15;

    // 0x1420fee0d: imul rdx, qword ptr [rbp - 0x38]
    rdx = v3757;

    // 0x1420fee28: imul r8, r14
    r8 = v3796;

    // 0x1420fee39: add r10, r11
    r10 = v3832;

    // 0x1420fee51: mov rcx, rax
    rcx = v3854;

    // 0x1420fee58: add ecx, r9d
    rcx = t16;

    // 0x1420fee5b: mov r8, rax
    r8 = v3854;

    // 0x1420fee6b: mov rdx, rdi
    rdx = v3531;

    // 0x1420fee72: lea r9, [rax + rdi]
    r9 = v3531;

    // 0x1420fee76: and r9, r13
    r9 = t17;

    // 0x1420fee7e: seta dil
    rdi = t18;

    // 0x1420fee82: lea r8, [rax + rdx]
    r8 = v3896;

    // 0x1420fee86: add r8, 4
    r8 = t19;

    // 0x1420fee8a: and r8, r13
    r8 = t20;

    // 0x1420fee91: adc edi, ecx
    rdi = t21;

    // 0x1420fee93: shl rdi, 0x28
    rdi = t22;

    // 0x1420fee97: or rdi, r8
    rdi = t23;

    // 0x1420feea4: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t24;

    // 0x1420feeb3: lea ebx, [r15 + rdx]
    rbx = t25;

    // 0x1420feeb7: mov r8d, ebx
    r8 = t25;

    // 0x1420feeba: sub bl, cl
    rbx = t26;

    // 0x1420feec3: mov ecx, edx
    rcx = t27;

    // 0x1420feec5: shr ecx, 2
    rcx = t28;

    // 0x1420feec8: and cl, r9b
    rcx = t29;

    // 0x1420feecf: sub r9, rdi
    r9 = t30;

    // 0x1420feed2: imul r9, r14
    r9 = v4048;

    // 0x1420feedd: and r8b, 7
    r8 = t31;

    // 0x1420feeef: mov r10d, edx
    r10 = t32;

    // 0x1420feef2: shr r10d, 3
    r10 = t33;

    // 0x1420feef6: add sil, r10b
    rsi = t34;

    // 0x1420feefc: seta r11b
    r11 = t35;

    // 0x1420fef00: and bl, 7
    rbx = t36;

    // 0x1420fef06: seta r8b
    r8 = t37;

    // 0x1420fef0a: add sil, r11b
    rsi = t38;

    // 0x1420fef14: mov r12d, esi
    r12 = t39;

    // 0x1420fef17: sub sil, cl
    rsi = t38;

    // 0x1420fef1a: sub sil, r8b
    rsi = t38;

    // 0x1420fef1d: mov eax, esi
    rax = t40;

    // 0x1420fef1f: shl sil, 3
    rsi = t41;

    // 0x1420fef23: or sil, bl
    rsi = t42;

    // 0x1420fef26: and r12b, 7
    r12 = t43;

    // 0x1420fef2a: and al, 7
    rax = t44;

    // 0x1420fef2c: mov rbx, r15
    rbx = v3725;

    // 0x1420fef47: mov ebx, edx
    rbx = t45;

    // 0x1420fef49: shr bl, 6
    rbx = t46;

    // 0x1420fef53: seta r14b
    r14 = t47;

    // 0x1420fef57: add r10b, r11b
    r10 = t48;

    // 0x1420fef5e: sete r10b
    r10 = t49;

    // 0x1420fef62: and r10b, r11b
    r10 = t50;

    // 0x1420fef65: or r10b, r14b
    r10 = t51;

    // 0x1420fef6b: seta al
    rax = t52;

    // 0x1420fef6e: add cl, r8b
    rcx = t29;

    // 0x1420fef71: neg cl
    rcx = t29;

    // 0x1420fef76: sete cl
    rcx = t53;

    // 0x1420fef79: and cl, r8b
    rcx = t29;

    // 0x1420fef7c: or cl, al
    rcx = t29;

    // 0x1420fef7e: add cl, r13b
    rcx = t29;

    // 0x1420fef81: add bl, r15b
    rbx = t46;

    // 0x1420fef84: add bl, r10b
    rbx = t54;

    // 0x1420fef87: sub bl, cl
    rbx = t54;

    // 0x1420fef89: shl bl, 6
    rbx = t55;

    // 0x1420fef8c: and sil, 0x3f
    rsi = t56;

    // 0x1420fef90: or sil, bl
    rsi = t57;

    // 0x1420fef97: mov rax, qword ptr [rbp - 0x108]
    rax = v2848;

    // 0x1420fef9e: mov r10, rax
    r10 = v4413;

    // 0x1420fefb5: mov r8, rax
    r8 = v4413;

    // 0x1420fefb8: mov r13, rax
    r13 = v4413;

    // 0x1420fefd6: add r14, rax
    r14 = v4473;

    // 0x1420fefe3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3531;

    // 0x1420fefe7: mov rax, rdx
    rax = v4491;

    // 0x1420fefea: xor rax, rbx
    rax = t58;

    // 0x1420fefed: imul rax, rbx
    rax = t59;

    // 0x1420feff1: mov rcx, rax
    rcx = v4502;

    // 0x1420feff4: shr rcx, 0x3c
    rcx = t60;

    // 0x1420feff8: mov r11, rax
    r11 = v4502;

    // 0x1420feffb: shr r11, 0x20
    r11 = t61;

    // 0x1420fefff: shr r11, cl
    r11 = t62;

    // 0x1420ff002: xor r11, rax
    r11 = t63;

    // 0x1420ff00f: mov r12, rdx
    r12 = v4491;

    // 0x1420ff012: mov r15, rdx
    r15 = v4491;

    // 0x1420ff015: xor r12, rax
    r12 = t64;

    // 0x1420ff018: imul r12, rax
    r12 = t65;

    // 0x1420ff01c: mov rcx, r12
    rcx = v4551;

    // 0x1420ff01f: shr rcx, 0x3c
    rcx = t66;

    // 0x1420ff023: mov rdx, r12
    rdx = v4551;

    // 0x1420ff026: shr rdx, 0x20
    rdx = t67;

    // 0x1420ff02a: shr rdx, cl
    rdx = t68;

    // 0x1420ff02d: imul r11, rbx
    r11 = t69;

    // 0x1420ff031: xor rdx, r12
    rdx = t70;

    // 0x1420ff034: imul rdx, rax
    rdx = t71;

    // 0x1420ff038: xor r11, rdx
    r11 = t72;

    // 0x1420ff047: xor rbx, r11
    rbx = t73;

    // 0x1420ff04a: setne al
    rax = t74;

    // 0x1420ff05e: mov r11, r15
    r11 = v4542;

    // 0x1420ff061: xor r11, rax
    r11 = t75;

    // 0x1420ff064: imul r11, rax
    r11 = t76;

    // 0x1420ff068: mov rcx, r11
    rcx = v4642;

    // 0x1420ff06b: shr rcx, 0x3c
    rcx = t77;

    // 0x1420ff06f: mov r12, r11
    r12 = v4642;

    // 0x1420ff072: shr r12, 0x20
    r12 = t78;

    // 0x1420ff076: shr r12, cl
    r12 = t79;

    // 0x1420ff07d: xor r12, r11
    r12 = t80;

    // 0x1420ff080: imul r12, rax
    r12 = t81;

    // 0x1420ff084: xor r12, rdx
    r12 = t82;

    // 0x1420ff087: mov rsi, rdx
    rsi = v4591;

    // 0x1420ff09d: xor rax, r12
    rax = t83;

    // 0x1420ff0a0: setne cl
    rcx = t84;

    // 0x1420ff0ac: or rax, rbx
    rax = t85;

    // 0x1420ff0af: sete dl
    rdx = t86;

    // 0x1420ff0bc: mov r9, r15
    r9 = v4542;

    // 0x1420ff0bf: xor r9, rax
    r9 = t87;

    // 0x1420ff0c2: imul r9, rax
    r9 = t88;

    // 0x1420ff0c6: mov rcx, r9
    rcx = v4762;

    // 0x1420ff0c9: shr rcx, 0x3c
    rcx = t89;

    // 0x1420ff0cd: mov r11, r9
    r11 = v4762;

    // 0x1420ff0d0: shr r11, 0x20
    r11 = t90;

    // 0x1420ff0d4: shr r11, cl
    r11 = t91;

    // 0x1420ff0d7: xor r11, r9
    r11 = t92;

    // 0x1420ff0da: imul r11, rax
    r11 = t93;

    // 0x1420ff0de: xor r11, rsi
    r11 = t94;

    // 0x1420ff0f0: setne cl
    rcx = t95;

    // 0x1420ff100: sete r15b
    r15 = t96;

    // 0x1420ff104: and r15d, edx
    r15 = t97;

    // 0x1420ff107: imul r14, r15
    r14 = t98;

    // 0x1420ff119: mov rax, r11
    rax = v4859;

    // 0x1420ff11c: sub rax, r14
    rax = t99;

    // 0x1420ff11f: add r14, r9
    r14 = t100;

    // 0x1420ff122: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2833;

    // 0x1420ff126: imul rax, rsi
    rax = v4869;

    // 0x1420ff12a: mov eax, dword ptr [rax + r14]
    rax = t101;

    // 0x1420ff135: mov r12, qword ptr [rbp - 0x10]
    r12 = v3124;

    // 0x1420ff139: mov rdi, r12
    rdi = v4905;

    // 0x1420ff149: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3652;

    // 0x1420ff163: imul rbx, r15
    rbx = t102;

    // 0x1420ff167: mov rcx, r11
    rcx = v4859;

    // 0x1420ff16a: sub rcx, rbx
    rcx = t103;

    // 0x1420ff16d: add rbx, r9
    rbx = t104;

    // 0x1420ff177: imul rcx, rsi
    rcx = v4952;

    // 0x1420ff182: mov r14, rsi
    r14 = v4885;

    // 0x1420ff1a4: add rax, r8
    rax = v5030;

    // 0x1420ff1a7: imul rax, r15
    rax = t105;

    // 0x1420ff1ab: mov r8, r11
    r8 = v4859;

    // 0x1420ff1ae: sub r8, rax
    r8 = t106;

    // 0x1420ff1b1: add rax, r9
    rax = t107;

    // 0x1420ff1b4: imul r8, r14
    r8 = v5052;

    // 0x1420ff1b8: mov ebx, dword ptr [rcx + rbx]
    rbx = t108;

    // 0x1420ff1bb: movzx eax, word ptr [r8 + rax]
    rax = t109;

    // 0x1420ff1f1: mov r8, rdx
    r8 = v4919;

    // 0x1420ff208: imul rsi, r15
    rsi = t110;

    // 0x1420ff20c: mov r13, r11
    r13 = v4859;

    // 0x1420ff20f: sub r13, rsi
    r13 = t111;

    // 0x1420ff212: add rsi, r9
    rsi = t112;

    // 0x1420ff21c: mov rax, r14
    rax = v4994;

    // 0x1420ff21f: imul r13, r14
    r13 = v5163;

    // 0x1420ff223: mov r14, r13
    r14 = v5192;

    // 0x1420ff22a: imul r10, r15
    r10 = t113;

    // 0x1420ff22e: sub r11, r10
    r11 = t114;

    // 0x1420ff231: add r10, r9
    r10 = t115;

    // 0x1420ff234: imul r11, rax
    r11 = v5213;

    // 0x1420ff238: mov r13, rax
    r13 = v5190;

    // 0x1420ff242: movzx ecx, word ptr [r14 + rsi]
    rcx = t116;

    // 0x1420ff259: mov r14, rdx
    r14 = v4919;

    // 0x1420ff276: imul rdx, qword ptr [rbp - 0x38]
    rdx = v5292;

    // 0x1420ff27e: imul rdx, r13
    rdx = v5314;

    // 0x1420ff2f0: add rcx, r11
    rcx = v5437;

    // 0x1420ff3b9: mov r8, qword ptr [rbp - 0x58]
    r8 = v3531;

    // 0x1420ff3bd: xor r8, rsi
    r8 = t117;

    // 0x1420ff3c0: imul r8, rsi
    r8 = t118;

    // 0x1420ff3c4: mov rcx, r8
    rcx = v5686;

    // 0x1420ff3c7: shr rcx, 0x3c
    rcx = t119;

    // 0x1420ff3cb: mov r10, r8
    r10 = v5686;

    // 0x1420ff3ce: mov r9, r8
    r9 = v5686;

    // 0x1420ff3d1: shr r10, 0x20
    r10 = t120;

    // 0x1420ff3d5: shr r10, cl
    r10 = t121;

    // 0x1420ff3e5: mov r8, rcx
    r8 = v5719;

    // 0x1420ff3e8: xor r10, r9
    r10 = t122;

    // 0x1420ff3eb: imul r10, rsi
    r10 = t123;

    // 0x1420ff3ef: xor r10, qword ptr [rbp - 0xd8]
    r10 = t124;

    // 0x1420ff3f6: mov r9d, ebx
    r9 = t108;

    // 0x1420ff3f9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4892;

    // 0x1420ff400: and r9d, edx
    r9 = t125;

    // 0x1420ff403: lea ecx, [rbx + rdx]
    rcx = t126;

    // 0x1420ff406: mov r11, rbx
    r11 = v5073;

    // 0x1420ff410: mov ebx, ecx
    rbx = t126;

    // 0x1420ff419: sub ecx, r9d
    rcx = t127;

    // 0x1420ff41c: sub ecx, r9d
    rcx = t128;

    // 0x1420ff424: mov r12d, edx
    r12 = t101;

    // 0x1420ff427: and r12d, eax
    r12 = t129;

    // 0x1420ff42a: and ebx, eax
    rbx = t130;

    // 0x1420ff42c: and ecx, eax
    rcx = t131;

    // 0x1420ff42e: mov rax, r14
    rax = v5273;

    // 0x1420ff445: mov rsi, r14
    rsi = v5273;

    // 0x1420ff45e: mov rax, qword ptr [rbp - 0x28]
    rax = v3297;

    // 0x1420ff462: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5372;

    // 0x1420ff46e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5487;

    // 0x1420ff47a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5525;

    // 0x1420ff486: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5563;

    // 0x1420ff492: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5601;

    // 0x1420ff49e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5639;

    // 0x1420ff4bf: add r14, r10
    r14 = t132;

    // 0x1420ff4c2: mov r8, r10
    r8 = v5740;

    // 0x1420ff4cc: imul r14, qword ptr [rbp - 0x30]
    r14 = t133;

    // 0x1420ff4d3: mov r10, rsi
    r10 = v5855;

    // 0x1420ff4df: mov esi, r11d
    rsi = t108;

    // 0x1420ff4e2: shr esi, 0x15
    rsi = t134;

    // 0x1420ff4e5: mov r11d, edx
    r11 = t101;

    // 0x1420ff4e8: shr r11d, 0x15
    r11 = t135;

    // 0x1420ff4ec: mov eax, r9d
    rax = t125;

    // 0x1420ff4ef: shr eax, 0x14
    rax = t136;

    // 0x1420ff4f4: adc ax, 0
    rax = t137;

    // 0x1420ff4fb: adc r11w, si
    r11 = t138;

    // 0x1420ff4ff: sub r11d, eax
    r11 = t139;

    // 0x1420ff502: shl r11d, 0x15
    r11 = t140;

    // 0x1420ff506: or r11d, ecx
    r11 = t141;

    // 0x1420ff509: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5254;

    // 0x1420ff50d: mov esi, edx
    rsi = t116;

    // 0x1420ff50f: mov rax, qword ptr [rbp - 0x88]
    rax = v5077;

    // 0x1420ff516: and esi, eax
    rsi = t142;

    // 0x1420ff518: add esi, esi
    rsi = t143;

    // 0x1420ff521: add eax, edx
    rax = t144;

    // 0x1420ff523: mov ecx, eax
    rcx = t144;

    // 0x1420ff525: sub ecx, esi
    rcx = t145;

    // 0x1420ff527: mov rsi, rcx
    rsi = v6189;

    // 0x1420ff52a: shl rsi, 0x20
    rsi = t146;

    // 0x1420ff52e: or r11, rsi
    r11 = t147;

    // 0x1420ff535: seta sil
    rsi = t148;

    // 0x1420ff53b: sbb si, 0
    rsi = t149;

    // 0x1420ff549: and rdx, r11
    rdx = t150;

    // 0x1420ff54c: movzx eax, si
    rax = t151;

    // 0x1420ff54f: shl rax, 0x35
    rax = t152;

    // 0x1420ff553: or rdx, rax
    rdx = t153;

    // 0x1420ff560: mov rax, rdx
    rax = v6266;

    // 0x1420ff563: xor rax, rbx
    rax = t154;

    // 0x1420ff566: imul rax, rbx
    rax = t155;

    // 0x1420ff56a: mov rcx, rax
    rcx = v6284;

    // 0x1420ff56d: shr rcx, 0x3c
    rcx = t156;

    // 0x1420ff571: mov r11, rax
    r11 = v6284;

    // 0x1420ff574: shr r11, 0x20
    r11 = t157;

    // 0x1420ff578: shr r11, cl
    r11 = t158;

    // 0x1420ff57b: xor r11, rax
    r11 = t159;

    // 0x1420ff588: mov r12, rdx
    r12 = v6266;

    // 0x1420ff58b: xor r12, rax
    r12 = t160;

    // 0x1420ff58e: imul r12, rax
    r12 = t161;

    // 0x1420ff592: mov rcx, r12
    rcx = v6331;

    // 0x1420ff595: shr rcx, 0x3c
    rcx = t162;

    // 0x1420ff599: mov rsi, r12
    rsi = v6331;

    // 0x1420ff59c: shr rsi, 0x20
    rsi = t163;

    // 0x1420ff5a0: shr rsi, cl
    rsi = t164;

    // 0x1420ff5a3: imul r11, rbx
    r11 = t165;

    // 0x1420ff5a7: xor rsi, r12
    rsi = t166;

    // 0x1420ff5aa: imul rsi, rax
    rsi = t167;

    // 0x1420ff5ae: xor rsi, r11
    rsi = t168;

    // 0x1420ff5b6: mov rax, qword ptr [rbp - 0xe0]
    rax = v4979;

    // 0x1420ff5bd: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4960;

    // 0x1420ff5c8: add rsi, r8
    rsi = t169;

    // 0x1420ff5d2: mov rax, rsi
    rax = v6399;

    // 0x1420ff5d5: sub rax, r14
    rax = t170;

    // 0x1420ff5e2: mov rsi, rdx
    rsi = v6266;

    // 0x1420ff5e5: xor rsi, rdi
    rsi = t171;

    // 0x1420ff5e8: imul rsi, rdi
    rsi = t172;

    // 0x1420ff5ec: mov rcx, rsi
    rcx = v6439;

    // 0x1420ff5ef: shr rcx, 0x3c
    rcx = t173;

    // 0x1420ff5f3: mov rbx, rsi
    rbx = v6439;

    // 0x1420ff5f6: shr rbx, 0x20
    rbx = t174;

    // 0x1420ff5fa: shr rbx, cl
    rbx = t175;

    // 0x1420ff607: add r12, rax
    r12 = t176;

    // 0x1420ff60a: xor rbx, rsi
    rbx = t177;

    // 0x1420ff60d: imul rbx, rdi
    rbx = t178;

    // 0x1420ff611: xor rbx, r11
    rbx = t179;

    // 0x1420ff625: setne sil
    rsi = t180;

    // 0x1420ff630: sete al
    rax = t181;

    // 0x1420ff63d: mov rsi, rdx
    rsi = v6266;

    // 0x1420ff640: xor rsi, rdi
    rsi = t182;

    // 0x1420ff643: imul rsi, rdi
    rsi = t183;

    // 0x1420ff647: mov rcx, rsi
    rcx = v6546;

    // 0x1420ff64a: shr rcx, 0x3c
    rcx = t184;

    // 0x1420ff64e: mov rbx, rsi
    rbx = v6546;

    // 0x1420ff651: shr rbx, 0x20
    rbx = t185;

    // 0x1420ff655: shr rbx, cl
    rbx = t186;

    // 0x1420ff658: xor rbx, rsi
    rbx = t187;

    // 0x1420ff65b: imul rbx, rdi
    rbx = t188;

    // 0x1420ff65f: and eax, dword ptr [rbp - 0x30]
    rax = t189;

    // 0x1420ff662: xor rbx, r11
    rbx = t190;

    // 0x1420ff676: setne sil
    rsi = t191;

    // 0x1420ff681: sete dil
    rdi = t192;

    // 0x1420ff68f: xor rdx, rsi
    rdx = t193;

    // 0x1420ff692: imul rdx, rsi
    rdx = t194;

    // 0x1420ff696: mov rcx, rdx
    rcx = v6649;

    // 0x1420ff699: shr rcx, 0x3c
    rcx = t195;

    // 0x1420ff69d: mov rbx, rdx
    rbx = v6649;

    // 0x1420ff6a0: shr rbx, 0x20
    rbx = t196;

    // 0x1420ff6a4: shr rbx, cl
    rbx = t197;

    // 0x1420ff6a7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5192;

    // 0x1420ff6ab: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5171;

    // 0x1420ff6b7: xor rbx, rdx
    rbx = t198;

    // 0x1420ff6ba: imul rbx, rsi
    rbx = t199;

    // 0x1420ff6be: xor rbx, r11
    rbx = t200;

    // 0x1420ff6d0: setne dl
    rdx = t201;

    // 0x1420ff6df: sete cl
    rcx = t202;

    // 0x1420ff6e2: and ecx, edi
    rcx = t203;

    // 0x1420ff6e4: and ecx, eax
    rcx = t204;

    // 0x1420ff6e6: mov rsi, rcx
    rsi = v6748;

    // 0x1420ff6f7: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3854;

    // 0x1420ff6fe: mov rdx, r11
    rdx = v6770;

    // 0x1420ff701: xor rdx, rax
    rdx = v6768;

    // 0x1420ff708: mov rcx, rdx
    rcx = v6781;

    // 0x1420ff70f: mov r8, rdx
    r8 = v6781;

    // 0x1420ff719: imul r12, rsi
    r12 = t205;

    // 0x1420ff71d: add r12, r14
    r12 = t206;

    // 0x1420ff731: mov rsi, r11
    rsi = v6770;

    // 0x1420ff734: xor rsi, rdx
    rsi = v6833;

    // 0x1420ff73b: mov rcx, rsi
    rcx = v6844;

    // 0x1420ff742: mov rax, rsi
    rax = v6844;

    // 0x1420ff753: mov rcx, r10
    rcx = v6039;

    // 0x1420ff756: mov r14, qword ptr [rbp - 0x48]
    r14 = v2833;

    // 0x1420ff761: mov rdx, r12
    rdx = v6814;

    // 0x1420ff764: neg rdx
    rdx = t207;

    // 0x1420ff767: imul rdx, rcx
    rdx = v6908;

    // 0x1420ff78b: mov r8, r11
    r8 = v6770;

    // 0x1420ff78e: mov r10, r11
    r10 = v6770;

    // 0x1420ff791: xor r8, rsi
    r8 = v6946;

    // 0x1420ff798: mov rcx, r8
    rcx = v6959;

    // 0x1420ff79f: mov r11, r8
    r11 = v6959;

    // 0x1420ff7d2: mov r8, r10
    r8 = v6950;

    // 0x1420ff7d5: mov r15, r10
    r15 = v6950;

    // 0x1420ff7d8: xor r8, rsi
    r8 = v7032;

    // 0x1420ff7df: mov rcx, r8
    rcx = v7045;

    // 0x1420ff7e6: mov r11, r8
    r11 = v7045;

    // 0x1420ff7f4: mov r10, qword ptr [rbp - 0x50]
    r10 = v5895;

    // 0x1420ff7f8: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5449;

    // 0x1420ff82b: mov r8, r15
    r8 = v7036;

    // 0x1420ff82e: xor r8, rsi
    r8 = v7128;

    // 0x1420ff835: mov rcx, r8
    rcx = v7139;

    // 0x1420ff83c: mov r11, r8
    r11 = v7139;

    // 0x1420ff84c: mov rbx, r10
    rbx = v7175;

    // 0x1420ff864: mov rax, r11
    rax = v7206;

    // 0x1420ff867: sub rax, r12
    rax = t208;

    // 0x1420ff86a: sub rax, rdx
    rax = t209;

    // 0x1420ff877: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2905;

    // 0x1420ff87e: xor rsi, rdi
    rsi = v7242;

    // 0x1420ff885: mov rcx, rsi
    rcx = v7253;

    // 0x1420ff88c: mov r8, rsi
    r8 = v7253;

    // 0x1420ff88f: mov r11, rsi
    r11 = v7253;

    // 0x1420ff8a3: add rsi, rax
    rsi = t210;

    // 0x1420ff8a6: mov r10, qword ptr [rbp - 0x38]
    r10 = v3224;

    // 0x1420ff8c3: sub r8, r12
    r8 = t211;

    // 0x1420ff8c6: mov rax, rdx
    rax = v6916;

    // 0x1420ff8d0: sub r8, rdx
    r8 = t212;

    // 0x1420ff8d3: sub r8, rsi
    r8 = v7357;

    // 0x1420ff8e0: add rdx, r8
    rdx = t213;

    // 0x1420ff8e3: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3353;

    // 0x1420ff8ea: lea r13, [r12 + rcx]
    r13 = t214;

    // 0x1420ff8ee: lea rcx, [rax + rsi]
    rcx = v7344;

    // 0x1420ff8f2: add r13, rcx
    r13 = t215;

    // 0x1420ff8f5: imul rdx, r10
    rdx = v7375;

    // 0x1420ff8f9: add rcx, r12
    rcx = t216;

    // 0x1420ff8fc: add rcx, rdx
    rcx = t217;

    // 0x1420ff909: sub r8, rcx
    r8 = t218;

    // 0x1420ff910: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5912;

    // 0x1420ff91f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5929;

    // 0x1420ff92e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5946;

    // 0x1420ff93a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5963;

    // 0x1420ff946: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5980;

    // 0x1420ff958: mov rbx, r9
    rbx = v7491;

    // 0x1420ff962: mov rcx, rbx
    rcx = v7504;

    // 0x1420ff969: mov rdi, rbx
    rdi = v7504;

    // 0x1420ff97d: mov r15, r9
    r15 = v7491;

    // 0x1420ff987: mov rcx, r15
    rcx = v7544;

    // 0x1420ff98e: mov r10, r15
    r10 = v7544;

    // 0x1420ff9c0: mov rbx, r9
    rbx = v7491;

    // 0x1420ff9ca: mov rcx, rbx
    rcx = v7622;

    // 0x1420ff9d1: mov r14, rbx
    r14 = v7622;

    // 0x1420ff9f2: add r13, rdx
    r13 = t219;

    // 0x1420ff9f5: mov rax, qword ptr [rbp - 0xa0]
    rax = v3652;

    // 0x1420ff9fe: mov r15, qword ptr [rbp - 0x28]
    r15 = v3297;

    // 0x1420ffa10: add r13, r8
    r13 = v7678;

    // 0x1420ffa27: mov r11, r9
    r11 = v7491;

    // 0x1420ffa31: mov rcx, r11
    rcx = v7755;

    // 0x1420ffa38: mov r14, r11
    r14 = v7755;

    // 0x1420ffa62: mov r14, rdi
    r14 = v7826;

    // 0x1420ffa76: mov rcx, r9
    rcx = v7839;

    // 0x1420ffa7d: mov r15, r9
    r15 = v7839;

    // 0x1420ffa9e: mov rcx, r15
    rcx = v7888;

    // 0x1420ffaa1: sub rcx, r12
    rcx = t220;

    // 0x1420ffaa4: sub rcx, qword ptr [rbp - 0x138]
    rcx = t221;

    // 0x1420ffaab: sub rcx, rsi
    rcx = v7916;

    // 0x1420ffaae: sub rcx, rdx
    rcx = t222;

    // 0x1420ffab1: sub rcx, r8
    rcx = v7932;

    // 0x1420ffabe: add rax, rcx
    rax = t223;

    // 0x1420ffac9: add rax, r13
    rax = v7716;

    // 0x1420ffad0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6748;

    // 0x1420ffad4: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3366;

    // 0x1420ffadb: imul rcx, rdi
    rcx = t224;

    // 0x1420ffae9: imul rax, rcx
    rax = t225;

    // 0x1420ffaf7: imul rdx, rcx
    rdx = t226;

    // 0x1420ffafb: add rax, rdi
    rax = t227;

    // 0x1420ffb08: imul rcx, rdi
    rcx = t228;

    // 0x1420ffb0c: add rcx, rdx
    rcx = t229;

    // 0x1420ffb0f: imul rcx, qword ptr [rbp - 0x78]
    rcx = v8026;

    // 0x1420ffb14: add rax, rcx
    rax = t230;

    // 0x1420ffb17: sub rdx, rcx
    rdx = t231;

    // 0x1420ffb1a: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3652;

    // 0x1420ffb2a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3498;

    // 0x1420ffb3e: imul r9, rdi
    r9 = t232;

    // 0x1420ffb42: add r9, rdx
    r9 = t233;

    // 0x1420ffb45: sub rdx, rdi
    rdx = t234;

    // 0x1420ffb48: add rdx, rsi
    rdx = v8096;

    // 0x1420ffb4b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7175;

    // 0x1420ffb4f: or rcx, qword ptr [rbp - 0x38]
    rcx = v7296;

    // 0x1420ffb57: imul rdx, rcx
    rdx = v8104;

    // 0x1420ffb5b: add rax, rdx
    rax = t235;

    // 0x1420ffb5e: sub r9, rdx
    r9 = t236;

    // 0x1420ffb61: or r14, qword ptr [rbp - 0x48]
    r14 = v7699;

    // 0x1420ffb6d: add r9, rax
    r9 = v8136;

    // 0x1420ffb80: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3985;

    // 0x1420ffb87: mov edx, esi
    rdx = t237;

    // 0x1420ffb89: shr edx, cl
    rdx = t238;

    // 0x1420ffb95: imul r14, rdx
    r14 = t239;

    // 0x1420ffba3: imul rcx, rdx
    rcx = t240;

    // 0x1420ffba7: mov rdx, rsi
    rdx = v8210;

    // 0x1420ffbaa: add rdx, rcx
    rdx = t241;

    // 0x1420ffbad: mov r15, qword ptr [rbp - 0x30]
    r15 = v4844;

    // 0x1420ffbb1: imul rdx, r15
    rdx = t242;

    // 0x1420ffbb5: add r14, rdx
    r14 = t243;

    // 0x1420ffbb8: sub rcx, rdx
    rcx = t244;

    // 0x1420ffbbb: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5752;

    // 0x1420ffbc2: add rdi, rdi
    rdi = t245;

    // 0x1420ffbc5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4892;

    // 0x1420ffbcc: mov r15, qword ptr [rbp - 0x150]
    r15 = v5073;

    // 0x1420ffbd3: add rsi, r15
    rsi = t246;

    // 0x1420ffbd6: mov r11, qword ptr [rbp - 0x80]
    r11 = v5254;

    // 0x1420ffbda: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5077;

    // 0x1420ffbe1: add r11, rbx
    r11 = t247;

    // 0x1420ffbe4: lea rdx, [rsi + r11]
    rdx = t248;

    // 0x1420ffbe8: sub rdx, rdi
    rdx = t249;

    // 0x1420ffbeb: mov r13, rsi
    r13 = v8281;

    // 0x1420ffbee: mov r12, rsi
    r12 = v8281;

    // 0x1420ffbf1: sub r13, rdi
    r13 = t250;

    // 0x1420ffbf4: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6158;

    // 0x1420ffbfb: sub rdx, rsi
    rdx = t251;

    // 0x1420ffbfe: mov r9, r11
    r9 = v8293;

    // 0x1420ffc01: sub r9, rsi
    r9 = t252;

    // 0x1420ffc04: mov rdi, r9
    rdi = v8335;

    // 0x1420ffc07: and rdi, r13
    rdi = t253;

    // 0x1420ffc0a: mov rsi, rdx
    rsi = v8325;

    // 0x1420ffc0d: sub rsi, rdi
    rsi = t254;

    // 0x1420ffc10: mov r8, rdx
    r8 = v8325;

    // 0x1420ffc1d: and r8, r10
    r8 = t255;

    // 0x1420ffc25: seta dil
    rdi = t256;

    // 0x1420ffc2e: seta al
    rax = t257;

    // 0x1420ffc36: seta bl
    rbx = t258;

    // 0x1420ffc43: sbb eax, 0
    rax = t259;

    // 0x1420ffc4d: mov r9d, edi
    r9 = t260;

    // 0x1420ffc50: sub r9d, ebx
    r9 = t261;

    // 0x1420ffc53: and r9d, eax
    r9 = t262;

    // 0x1420ffc59: adc edi, eax
    rdi = t263;

    // 0x1420ffc5b: sub edi, ebx
    rdi = t264;

    // 0x1420ffc5d: and rsi, r10
    rsi = t265;

    // 0x1420ffc63: sbb edi, r9d
    rdi = t266;

    // 0x1420ffc66: shl rdi, 0x28
    rdi = t267;

    // 0x1420ffc6a: or rdi, rsi
    rdi = t268;

    // 0x1420ffc77: imul rdx, rdi
    rdx = t269;

    // 0x1420ffc7b: add rdx, rcx
    rdx = t270;

    // 0x1420ffc7e: mov r10, qword ptr [rbp - 0x58]
    r10 = v6748;

    // 0x1420ffc82: imul rdx, r10
    rdx = t271;

    // 0x1420ffc86: add r14, rdx
    r14 = t272;

    // 0x1420ffc89: mov rax, qword ptr [rbp - 0xa8]
    rax = v3379;

    // 0x1420ffc90: add rax, rcx
    rax = t273;

    // 0x1420ffc93: sub rax, rdx
    rax = t274;

    // 0x1420ffc96: add rcx, qword ptr [rbp - 0x118]
    rcx = t275;

    // 0x1420ffc9d: sub rcx, rdx
    rcx = t276;

    // 0x1420ffca0: mov rdx, rax
    rdx = v8585;

    // 0x1420ffca3: mov r8, qword ptr [rbp - 0x78]
    r8 = v6888;

    // 0x1420ffca7: imul rdx, r8
    rdx = v8609;

    // 0x1420ffcab: add r14, rdx
    r14 = t277;

    // 0x1420ffcae: sub rcx, rdx
    rcx = t278;

    // 0x1420ffcb1: sub rax, rdx
    rax = t279;

    // 0x1420ffcb4: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8625;

    // 0x1420ffcb9: add r14, rcx
    r14 = t280;

    // 0x1420ffcbc: sub rax, rcx
    rax = t281;

    // 0x1420ffcbf: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8152;

    // 0x1420ffcc7: add rax, r14
    rax = v8645;

    // 0x1420ffcd1: mov rax, qword ptr [rbp - 0x178]
    rax = v3392;

    // 0x1420ffcd8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7476;

    // 0x1420ffce3: add rcx, rax
    rcx = v8686;

    // 0x1420ffcea: mov rax, qword ptr [rbp - 0x180]
    rax = v3405;

    // 0x1420ffcf1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7491;

    // 0x1420ffcf5: sub rcx, rax
    rcx = t282;

    // 0x1420ffcfc: add rcx, rax
    rcx = v8721;

    // 0x1420ffd03: mov rax, qword ptr [rbp - 0x188]
    rax = v3418;

    // 0x1420ffd0a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7461;

    // 0x1420ffd0e: sub rcx, rax
    rcx = t283;

    // 0x1420ffd15: add rcx, rax
    rcx = v8756;

    // 0x1420ffd23: mov r14, qword ptr [rbp - 0x98]
    r14 = v3498;

    // 0x1420ffd2a: mov rax, r14
    rax = v8793;

    // 0x1420ffd30: movzx ecx, byte ptr [rbp - 1]
    rcx = t284;

    // 0x1420ffd34: or rcx, rax
    rcx = v8806;

    // 0x1420ffd41: imul r13, rcx
    r13 = t285;

    // 0x1420ffd4f: imul r11, rcx
    r11 = t286;

    // 0x1420ffd56: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3470;

    // 0x1420ffd5d: or eax, ecx
    rax = t287;

    // 0x1420ffd5f: lea r9d, [r14 + rcx]
    r9 = t288;

    // 0x1420ffd63: mov rsi, rcx
    rsi = v8829;

    // 0x1420ffd66: mov edi, r9d
    rdi = t288;

    // 0x1420ffd6c: mov rax, qword ptr [rbp - 0xf0]
    rax = v3431;

    // 0x1420ffd73: sub r13, rax
    r13 = t289;

    // 0x1420ffd76: imul r13, qword ptr [rbp - 0x30]
    r13 = t290;

    // 0x1420ffd7b: add rax, r13
    rax = t291;

    // 0x1420ffd7e: sub r11, rax
    r11 = t292;

    // 0x1420ffd88: imul r11, r10
    r11 = t293;

    // 0x1420ffd8c: add r13, r11
    r13 = t294;

    // 0x1420ffd8f: neg r13
    r13 = t295;

    // 0x1420ffd92: mov r12, r13
    r12 = v8907;

    // 0x1420ffd95: imul r12, r8
    r12 = v8915;

    // 0x1420ffd99: add rax, r11
    rax = t296;

    // 0x1420ffd9c: add rax, r12
    rax = t297;

    // 0x1420ffda9: and ecx, r15d
    rcx = t298;

    // 0x1420ffdac: and edi, r15d
    rdi = t299;

    // 0x1420ffdb2: mov rdx, r14
    rdx = v8793;

    // 0x1420ffdb9: mov rax, rsi
    rax = v8842;

    // 0x1420ffdbc: mov r10, rsi
    r10 = v8842;

    // 0x1420ffdbf: shr rax, 0x1f
    rax = t300;

    // 0x1420ffdc3: mov ebx, eax
    rbx = t301;

    // 0x1420ffdc5: and ebx, r15d
    rbx = t302;

    // 0x1420ffdc8: lea r8d, [rdx + rax]
    r8 = t303;

    // 0x1420ffdcc: or eax, edx
    rax = t304;

    // 0x1420ffdd2: seta sil
    rsi = t305;

    // 0x1420ffddb: seta cl
    rcx = t306;

    // 0x1420ffdde: add r8d, esi
    r8 = t307;

    // 0x1420ffde1: mov edi, r8d
    rdi = t307;

    // 0x1420ffde4: and edi, r15d
    rdi = t308;

    // 0x1420ffde7: sub r8d, eax
    r8 = t309;

    // 0x1420ffdea: sub r8d, ecx
    r8 = t310;

    // 0x1420ffded: and r15d, r8d
    r15 = t311;

    // 0x1420ffdf0: shl r8, 0x1f
    r8 = t312;

    // 0x1420ffdf4: or r9, r8
    r9 = v9094;

    // 0x1420ffdf7: mov r8, r10
    r8 = v8984;

    // 0x1420ffdfa: shr r8, 0x3e
    r8 = t313;

    // 0x1420ffe05: or r10b, r8b
    r10 = t314;

    // 0x1420ffe0a: seta bl
    rbx = t315;

    // 0x1420ffe0d: add edx, esi
    rdx = t316;

    // 0x1420ffe15: sete dl
    rdx = t317;

    // 0x1420ffe18: and sil, dl
    rsi = t318;

    // 0x1420ffe1b: or sil, bl
    rsi = t319;

    // 0x1420ffe21: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5995;

    // 0x1420ffe37: mov r15, qword ptr [rbp - 0x100]
    r15 = v2673;

    // 0x1420ffe3e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7973;

    // 0x1420ffe45: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8174;

    // 0x1420ffe50: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8667;

    // 0x1420ffe5b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8702;

    // 0x1420ffe63: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8737;

    // 0x1420ffe6b: seta dl
    rdx = t320;

    // 0x1420ffe6e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8772;

    // 0x1420ffe79: add eax, ecx
    rax = t321;

    // 0x1420ffe7b: neg eax
    rax = t322;

    // 0x1420ffe82: sete al
    rax = t323;

    // 0x1420ffe85: add r14b, r8b
    r14 = t314;

    // 0x1420ffe88: add r14b, sil
    r14 = t324;

    // 0x1420ffe8b: and cl, al
    rcx = t325;

    // 0x1420ffe8d: or cl, dl
    rcx = t326;

    // 0x1420ffe8f: add cl, r10b
    rcx = t327;

    // 0x1420ffe92: sub r14b, cl
    r14 = t328;

    // 0x1420ffe9f: and rcx, r9
    rcx = t329;

    // 0x1420ffea2: movzx eax, r14b
    rax = t330;

    // 0x1420ffea6: shl rax, 0x3e
    rax = t331;

    // 0x1420ffeaa: or rcx, rax
    rcx = t332;

    // 0x1420ffead: mov rax, rcx
    rax = v9375;

    // 0x1420ffeb0: sub rax, qword ptr [rbp - 0xf0]
    rax = t333;

    // 0x1420ffeb7: sub rax, r11
    rax = t334;

    // 0x1420ffeba: sub rax, r12
    rax = t335;

    // 0x1420ffebd: sub r13, r12
    r13 = t336;

    // 0x1420ffec0: mov r14, qword ptr [rbp - 0x28]
    r14 = v8114;

    // 0x1420ffec4: imul rax, r14
    rax = v9400;

    // 0x1420ffec8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8929;

    // 0x1420ffecc: add rdx, rax
    rdx = t337;

    // 0x1420ffecf: sub r13, rax
    r13 = t338;

    // 0x1420ffed2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8152;

    // 0x1420ffeda: add r13, rdx
    r13 = v9424;

    // 0x1420ffeee: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3652;

    // 0x1420ffefe: mov r8, qword ptr [rbp - 0x108]
    r8 = v2848;

    // 0x1420fff12: or rdx, rax
    rdx = v9495;

    // 0x1420fff31: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6722;

    // 0x1420fff38: or r12, qword ptr [rbp - 0xc0]
    r12 = t339;

    // 0x1420fff3f: add r8, rdi
    r8 = v9519;

    // 0x1420fff42: mov r13, qword ptr [rbp - 0x78]
    r13 = v6888;

    // 0x1420fff46: mov rdx, r13
    rdx = v9540;

    // 0x1420fff49: mov r10, qword ptr [rbp - 0x198]
    r10 = v4722;

    // 0x1420fff50: or rdx, r10
    rdx = t340;

    // 0x1420fff53: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v4618;

    // 0x1420fff5a: or rdx, r9
    rdx = t341;

    // 0x1420fff5d: mov r11, qword ptr [rbp - 0x190]
    r11 = v4826;

    // 0x1420fff64: or rdx, r11
    rdx = t342;

    // 0x1420fff67: or rdx, r14
    rdx = t343;

    // 0x1420fff6a: mov r14, qword ptr [rbp - 0x168]
    r14 = v6625;

    // 0x1420fff71: or rdx, r14
    rdx = t344;

    // 0x1420fff74: or rdx, r12
    rdx = t345;

    // 0x1420fff7b: add rax, qword ptr [rbp - 0x1a8]
    rax = v3725;

    // 0x1420fff82: add rax, rdi
    rax = v9519;

    // 0x1420fff85: add rsi, rdx
    rsi = v9594;

    // 0x1420fff88: sub rax, rdx
    rax = v9606;

    // 0x1420fff8f: add rax, rsi
    rax = v9614;

    // 0x1420fff92: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2673;

    // 0x1420fffa0: mov rax, qword ptr [rbp - 0x48]
    rax = v7699;

    // 0x1420fffa4: or rax, r13
    rax = v9540;

    // 0x1420fffa7: or rax, r10
    rax = t346;

    // 0x1420fffaa: mov rsi, r9
    rsi = v9553;

    // 0x1420fffad: or rsi, r11
    rsi = t347;

    // 0x1420fffb0: or rsi, rax
    rsi = t348;

    // 0x1420fffb3: mov r8, qword ptr [rbp - 0x38]
    r8 = v7296;

    // 0x1420fffb7: or rsi, r8
    rsi = t349;

    // 0x1420fffba: or rsi, qword ptr [rbp - 0x60]
    rsi = v9689;

    // 0x1420fffbe: mov rax, qword ptr [rbp - 0x50]
    rax = v7175;

    // 0x1420fffc2: or rsi, rax
    rsi = v9696;

    // 0x1420fffc5: or rsi, r14
    rsi = t350;

    // 0x1420fffc8: or rsi, r12
    rsi = t351;

    // 0x1420fffcb: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3444;

    // 0x1420fffd2: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3854;

    // 0x1420fffd9: sub rdx, r11
    rdx = v9726;

    // 0x1420fffe0: add rsi, r11
    rsi = v9728;

    // 0x1420fffea: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3457;

    // 0x1420ffff1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7431;

    // 0x1420ffff8: sub rsi, rdx
    rsi = t352;

    // 0x1420fffff: add rsi, rdx
    rsi = v9761;

    // 0x142100009: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3470;

    // 0x142100010: sub rcx, rdx
    rcx = t353;

    // 0x142100013: imul rcx, r8
    rcx = v9798;

    // 0x142100017: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7446;

    // 0x14210001e: sub rsi, rdx
    rsi = t354;

    // 0x142100021: add rdx, rcx
    rdx = t355;

    // 0x142100024: sub rsi, rcx
    rsi = t356;

    // 0x14210002b: add rsi, rdx
    rsi = v9820;

    // 0x142100035: mov r9, rdi
    r9 = v9642;

    // 0x142100038: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8315;

    // 0x142100049: and rcx, rdx
    rcx = t357;

    // 0x14210004c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8444;

    // 0x142100053: shl rdx, 0x28
    rdx = t358;

    // 0x142100057: or rcx, rdx
    rcx = t359;

    // 0x14210005a: mov rdx, rcx
    rdx = v9881;

    // 0x142100067: imul rcx, rdx
    rcx = t360;

    // 0x14210006b: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3483;

    // 0x14210007c: imul r10, rdi
    r10 = t361;

    // 0x14210008a: add r10, rdx
    r10 = t362;

    // 0x14210008d: mov r14, qword ptr [rbp - 0x30]
    r14 = v4844;

    // 0x142100091: imul r10, r14
    r10 = t363;

    // 0x142100095: add rdi, r10
    rdi = t364;

    // 0x142100098: mov rsi, rdx
    rsi = v9904;

    // 0x14210009b: sub rsi, rdi
    rsi = t365;

    // 0x14210009e: mov r8, rdi
    r8 = v9920;

    // 0x1421000a1: add rcx, rsi
    rcx = t366;

    // 0x1421000a4: mov r12, qword ptr [rbp - 0x58]
    r12 = v6748;

    // 0x1421000a8: imul rcx, r12
    rcx = t367;

    // 0x1421000ac: add r10, rcx
    r10 = t368;

    // 0x1421000af: sub rdx, r10
    rdx = t369;

    // 0x1421000b2: add rsi, r11
    rsi = v9930;

    // 0x1421000b5: mov rdi, rdx
    rdi = v9962;

    // 0x1421000b8: imul rdi, r13
    rdi = v9978;

    // 0x1421000bc: sub rsi, rcx
    rsi = t370;

    // 0x1421000bf: sub rsi, rdi
    rsi = t371;

    // 0x1421000c2: imul rsi, qword ptr [rbp - 0x28]
    rsi = v9992;

    // 0x1421000c7: add rcx, r8
    rcx = t372;

    // 0x1421000ca: sub rdx, rdi
    rdx = t373;

    // 0x1421000cd: add rcx, rdi
    rcx = t374;

    // 0x1421000d0: sub rdx, rsi
    rdx = t375;

    // 0x1421000d3: add rcx, rsi
    rcx = t376;

    // 0x1421000e0: add rsi, rcx
    rsi = t377;

    // 0x1421000e7: add rsi, rdx
    rsi = v10046;

    // 0x1421000fb: add rcx, qword ptr [rbp - 0xd8]
    rcx = t378;

    // 0x142100102: imul rcx, r14
    rcx = t379;

    // 0x142100106: mov r11, r14
    r11 = v9914;

    // 0x142100109: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6399;

    // 0x142100110: sub rsi, rcx
    rsi = t380;

    // 0x14210011d: add rdx, rsi
    rdx = t381;

    // 0x142100120: imul rdx, r12
    rdx = t382;

    // 0x142100124: mov r14, r12
    r14 = v9948;

    // 0x142100127: add rdx, rcx
    rdx = t383;

    // 0x142100134: sub rcx, rdx
    rcx = t384;

    // 0x142100137: imul rcx, r13
    rcx = v10129;

    // 0x14210013b: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7206;

    // 0x142100142: sub rsi, rdx
    rsi = t385;

    // 0x142100145: sub rsi, rcx
    rsi = t386;

    // 0x142100148: mov rdi, rsi
    rdi = v10151;

    // 0x142100155: add rsi, rdi
    rsi = t387;

    // 0x142100158: mov r12, rax
    r12 = v9703;

    // 0x14210015f: mov rax, qword ptr [rbp - 0x98]
    rax = v9187;

    // 0x142100166: sub rax, rdx
    rax = t388;

    // 0x142100169: sub rax, rcx
    rax = t389;

    // 0x14210016c: mov r8, qword ptr [rbp - 0x120]
    r8 = v3353;

    // 0x142100173: sub rax, rsi
    rax = v10187;

    // 0x142100176: sub rax, r8
    rax = t390;

    // 0x142100183: add rdi, rax
    rdi = t391;

    // 0x142100186: add rdx, r8
    rdx = t392;

    // 0x142100189: add rdx, rcx
    rdx = t393;

    // 0x14210018c: add rdx, rsi
    rdx = v10231;

    // 0x142100199: add rcx, rdx
    rcx = t394;

    // 0x1421001a0: add rcx, rdi
    rcx = v10249;

    // 0x1421001be: mov r15, r9
    r15 = v9859;

    // 0x1421001d7: mov r10, qword ptr [rbp - 0x128]
    r10 = v2792;

    // 0x1421001de: mov rdx, r8
    rdx = v10195;

    // 0x1421001f1: add rdx, rcx
    rdx = v10331;

    // 0x142100205: imul rcx, r11
    rcx = t395;

    // 0x142100213: imul rsi, r11
    rsi = t396;

    // 0x142100221: add rdx, rsi
    rdx = t397;

    // 0x142100224: imul rdx, r14
    rdx = t398;

    // 0x142100228: sub rsi, rdx
    rsi = t399;

    // 0x14210022b: mov rdi, r13
    rdi = v9540;

    // 0x14210022e: imul rdi, rsi
    rdi = v10384;

    // 0x142100232: sub rsi, rdi
    rsi = t400;

    // 0x142100235: mov r11, rdi
    r11 = v10394;

    // 0x142100242: add rdi, rsi
    rdi = t401;

    // 0x142100249: sub rsi, rdi
    rsi = v10398;

    // 0x142100256: add r8, rsi
    r8 = t402;

    // 0x142100259: imul r8, qword ptr [rbp - 0x38]
    r8 = v10432;

    // 0x14210025e: sub rsi, r8
    rsi = t403;

    // 0x14210026b: add r9, rsi
    r9 = t404;

    // 0x142100272: add rcx, r10
    rcx = t405;

    // 0x142100275: add rcx, rdx
    rcx = t406;

    // 0x142100278: add rcx, r11
    rcx = t407;

    // 0x14210027b: add rcx, rdi
    rcx = v10482;

    // 0x14210027e: add rcx, r8
    rcx = t408;

    // 0x142100281: add rcx, r9
    rcx = v10498;

    // 0x142100284: add rcx, qword ptr [rbp - 0x68]
    rcx = t409;

    // 0x142100288: add rax, rcx
    rax = t410;

    // 0x14210028b: add rax, 0x923a0
    rax = t411;

    // 0x142100291: mov r12, r15
    r12 = v10301;

    // 0x14210029b: pop rbp
    rbp = v2057;

    // 0x140411057: mov rsp, r12
    rsp = v10538;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9215;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9228;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9241;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9254;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9269;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9446;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9634;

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
    r10 = v9742;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9777;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9840;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10058;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10572;

    // 0x14014ff7b: mov rax, rcx
    rax = v10566;

    // 0x14014ff88: mov r10, rsi
    r10 = v10700;

    // 0x14014ff8b: imul r10, r8
    r10 = t412;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10708;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t413;

    // 0x14014ff96: mov rcx, r10
    rcx = v10708;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t414;

    // 0x14014ff9d: shr rbx, cl
    rbx = t415;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10622;

    // 0x14014ffa3: xor rbx, r10
    rbx = t416;

    // 0x14014ffa6: imul rbx, r8
    rbx = t417;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t418;

    // 0x14014ffad: shl rax, 0x30
    rax = t419;

    // 0x14014ffb1: or rax, r9
    rax = t420;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t421;

    // 0x14014ffc9: neg rcx
    rcx = t422;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t423;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t424;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t425;

    // 0x14014fff8: imul rdx, rbx
    rdx = t426;

    // 0x140150003: sub r9, rdx
    r9 = t427;

    // 0x140150006: mov rdx, rax
    rdx = v10764;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t428;
    *(uint8_t*)0x7fff001fee4e = t429;
    *(uint8_t*)0x7fff001fee4d = t430;
    *(uint8_t*)0x7fff001fee4c = t431;
    *(uint8_t*)0x7fff001fee4b = t432;
    *(uint8_t*)0x7fff001fee4a = t433;
    *(uint8_t*)0x7fff001fee49 = t434;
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
    *(uint8_t*)0x7fff001fee77 = t435;
    *(uint8_t*)0x7fff001fee76 = t436;
    *(uint8_t*)0x7fff001fee75 = t437;
    *(uint8_t*)0x7fff001fee74 = t438;
    *(uint8_t*)0x7fff001fee73 = t439;
    *(uint8_t*)0x7fff001fee72 = t440;
    *(uint8_t*)0x7fff001fee71 = t441;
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
    *(uint8_t*)0x7fff001fee97 = t442;
    *(uint8_t*)0x7fff001fee96 = t443;
    *(uint8_t*)0x7fff001fee95 = t444;
    *(uint8_t*)0x7fff001fee94 = t445;
    *(uint8_t*)0x7fff001fee93 = t446;
    *(uint8_t*)0x7fff001fee92 = t447;
    *(uint8_t*)0x7fff001fee91 = t448;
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
    *(uint8_t*)0x7fff001feecf = t449;
    *(uint8_t*)0x7fff001feece = t450;
    *(uint8_t*)0x7fff001feecd = t451;
    *(uint8_t*)0x7fff001feecc = t452;
    *(uint8_t*)0x7fff001feecb = t453;
    *(uint8_t*)0x7fff001feeca = t454;
    *(uint8_t*)0x7fff001feec9 = t455;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t456;
    *(uint8_t*)0x7fff001fee26 = t457;
    *(uint8_t*)0x7fff001fee25 = t458;
    *(uint8_t*)0x7fff001fee24 = t459;
    *(uint8_t*)0x7fff001fee23 = t460;
    *(uint8_t*)0x7fff001fee22 = t461;
    *(uint8_t*)0x7fff001fee21 = t462;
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
    *(uint8_t*)0x7fff001fef2f = t463;
    *(uint8_t*)0x7fff001fef2e = t464;
    *(uint8_t*)0x7fff001fef2d = t465;
    *(uint8_t*)0x7fff001fef2c = t466;
    *(uint8_t*)0x7fff001fef2b = t467;
    *(uint8_t*)0x7fff001fef2a = t468;
    *(uint8_t*)0x7fff001fef29 = t469;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t470;
    *(uint8_t*)0x7fff001fef3e = t471;
    *(uint8_t*)0x7fff001fef3d = t472;
    *(uint8_t*)0x7fff001fef3c = t473;
    *(uint8_t*)0x7fff001fef3b = t474;
    *(uint8_t*)0x7fff001fef3a = t475;
    *(uint8_t*)0x7fff001fef39 = t476;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t477;
    *(uint8_t*)0x7fff001fef46 = t478;
    *(uint8_t*)0x7fff001fef45 = t479;
    *(uint8_t*)0x7fff001fef44 = t480;
    *(uint8_t*)0x7fff001fef43 = t481;
    *(uint8_t*)0x7fff001fef42 = t482;
    *(uint8_t*)0x7fff001fef41 = t483;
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
    *(uint8_t*)0x7fff001fef67 = t484;
    *(uint8_t*)0x7fff001fef66 = t485;
    *(uint8_t*)0x7fff001fef65 = t486;
    *(uint8_t*)0x7fff001fef64 = t487;
    *(uint8_t*)0x7fff001fef63 = t488;
    *(uint8_t*)0x7fff001fef62 = t489;
    *(uint8_t*)0x7fff001fef61 = t490;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t491;
    *(uint8_t*)0x7fff001fef96 = t492;
    *(uint8_t*)0x7fff001fef95 = t493;
    *(uint8_t*)0x7fff001fef94 = t494;
    *(uint8_t*)0x7fff001fef93 = t495;
    *(uint8_t*)0x7fff001fef92 = t496;
    *(uint8_t*)0x7fff001fef91 = t497;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t498;
    *(uint8_t*)0x7fff001fef9e = t499;
    *(uint8_t*)0x7fff001fef9d = t500;
    *(uint8_t*)0x7fff001fef9c = t501;
    *(uint8_t*)0x7fff001fef9b = t502;
    *(uint8_t*)0x7fff001fef9a = t503;
    *(uint8_t*)0x7fff001fef99 = t504;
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
    *(uint8_t*)0x7fff001fefb7 = t505;
    *(uint8_t*)0x7fff001fefb6 = t506;
    *(uint8_t*)0x7fff001fefb5 = t507;
    *(uint8_t*)0x7fff001fefb4 = t508;
    *(uint8_t*)0x7fff001fefb3 = t509;
    *(uint8_t*)0x7fff001fefb2 = t510;
    *(uint8_t*)0x7fff001fefb1 = t511;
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

    // 0x1403ca9be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400c427c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400c428d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420fea9e: push rbp
    *(uint8_t*)0x7fff001fee37 = t484;
    *(uint8_t*)0x7fff001fee36 = t485;
    *(uint8_t*)0x7fff001fee35 = t486;
    *(uint8_t*)0x7fff001fee34 = t487;
    *(uint8_t*)0x7fff001fee33 = t488;
    *(uint8_t*)0x7fff001fee32 = t489;
    *(uint8_t*)0x7fff001fee31 = t490;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420feab1: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x1420fead9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa08b1d579e6ffc28;

    // 0x1420feae3: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x1420feaef: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2848;

    // 0x1420feb0d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2872;

    // 0x1420feb92: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v2905;

    // 0x1420febc8: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v3022;

    // 0x1420fec2e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420fec3b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3224;

    // 0x1420fec66: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xee2a0d79dc3ad45a;

    // 0x1420fec90: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xad;
    *(uint8_t*)0x7fff001fed16 = 0xeb;
    *(uint8_t*)0x7fff001fed15 = 0x96;
    *(uint8_t*)0x7fff001fed14 = 0x7a;
    *(uint8_t*)0x7fff001fed13 = 0xde;
    *(uint8_t*)0x7fff001fed12 = 0xda;
    *(uint8_t*)0x7fff001fed11 = 0xe0;
    *(uint64_t*)0x7fff001fed10 = v3353;

    // 0x1420fec9c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t512;
    *(uint8_t*)0x7fff001fed4e = t513;
    *(uint8_t*)0x7fff001fed4d = t514;
    *(uint8_t*)0x7fff001fed4c = t515;
    *(uint8_t*)0x7fff001fed4b = t516;
    *(uint8_t*)0x7fff001fed4a = t517;
    *(uint8_t*)0x7fff001fed49 = t518;
    *(uint64_t*)0x7fff001fed48 = v3366;

    // 0x1420feca8: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t519;
    *(uint8_t*)0x7fff001fed8e = t520;
    *(uint8_t*)0x7fff001fed8d = t521;
    *(uint8_t*)0x7fff001fed8c = t522;
    *(uint8_t*)0x7fff001fed8b = t523;
    *(uint8_t*)0x7fff001fed8a = t524;
    *(uint8_t*)0x7fff001fed89 = t525;
    *(uint64_t*)0x7fff001fed88 = v3379;

    // 0x1420fecb4: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v3392;

    // 0x1420fecc0: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t526;
    *(uint8_t*)0x7fff001fecb6 = t527;
    *(uint8_t*)0x7fff001fecb5 = t528;
    *(uint8_t*)0x7fff001fecb4 = t529;
    *(uint8_t*)0x7fff001fecb3 = t530;
    *(uint8_t*)0x7fff001fecb2 = t531;
    *(uint8_t*)0x7fff001fecb1 = t532;
    *(uint64_t*)0x7fff001fecb0 = v3405;

    // 0x1420feccf: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t533;
    *(uint8_t*)0x7fff001fecae = t534;
    *(uint8_t*)0x7fff001fecad = t535;
    *(uint8_t*)0x7fff001fecac = t536;
    *(uint8_t*)0x7fff001fecab = t537;
    *(uint8_t*)0x7fff001fecaa = t538;
    *(uint8_t*)0x7fff001feca9 = t539;
    *(uint64_t*)0x7fff001feca8 = v3418;

    // 0x1420fecde: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t540;
    *(uint8_t*)0x7fff001fed46 = t541;
    *(uint8_t*)0x7fff001fed45 = t542;
    *(uint8_t*)0x7fff001fed44 = t543;
    *(uint8_t*)0x7fff001fed43 = t544;
    *(uint8_t*)0x7fff001fed42 = t545;
    *(uint8_t*)0x7fff001fed41 = t546;
    *(uint64_t*)0x7fff001fed40 = v3431;

    // 0x1420feced: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3444;

    // 0x1420fecfc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t547;
    *(uint8_t*)0x7fff001fed1e = t548;
    *(uint8_t*)0x7fff001fed1d = t549;
    *(uint8_t*)0x7fff001fed1c = t550;
    *(uint8_t*)0x7fff001fed1b = t551;
    *(uint8_t*)0x7fff001fed1a = t552;
    *(uint8_t*)0x7fff001fed19 = t553;
    *(uint64_t*)0x7fff001fed18 = v3457;

    // 0x1420fed0b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t554;
    *(uint8_t*)0x7fff001fed26 = t555;
    *(uint8_t*)0x7fff001fed25 = t556;
    *(uint8_t*)0x7fff001fed24 = t557;
    *(uint8_t*)0x7fff001fed23 = t558;
    *(uint8_t*)0x7fff001fed22 = t559;
    *(uint8_t*)0x7fff001fed21 = t560;
    *(uint64_t*)0x7fff001fed20 = v3470;

    // 0x1420fed1a: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t561;
    *(uint8_t*)0x7fff001fec7e = t562;
    *(uint8_t*)0x7fff001fec7d = t563;
    *(uint8_t*)0x7fff001fec7c = t564;
    *(uint8_t*)0x7fff001fec7b = t565;
    *(uint8_t*)0x7fff001fec7a = t566;
    *(uint8_t*)0x7fff001fec79 = t567;
    *(uint64_t*)0x7fff001fec78 = v3483;

    // 0x1420fed2f: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3498;

    // 0x1420fed74: add r14d, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x1420fed7a: cmp r10, r11
    *(bytes<0>*)<sym> = t569;

    // 0x1420fed81: cmp rbx, r11
    *(bytes<0>*)<sym> = t570;

    // 0x1420fed84: adc r15d, r14d
    *(bytes<0>*)<sym> = t571;

    // 0x1420fedb0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3124;

    // 0x1420fedce: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3297;

    // 0x1420fede5: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xd1;
    *(uint8_t*)0x7fff001fed96 = 0x68;
    *(uint8_t*)0x7fff001fed95 = 0x62;
    *(uint8_t*)0x7fff001fed94 = 0x6;
    *(uint8_t*)0x7fff001fed93 = 0xc2;
    *(uint8_t*)0x7fff001fed92 = 0xba;
    *(uint8_t*)0x7fff001fed91 = 0xf8;
    *(uint64_t*)0x7fff001fed90 = v3652;

    // 0x1420fee4a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3854;

    // 0x1420fee58: add ecx, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x1420fee6e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t572;
    *(uint8_t*)0x7fff001fedde = t573;
    *(uint8_t*)0x7fff001feddd = t574;
    *(uint8_t*)0x7fff001feddc = t575;
    *(uint8_t*)0x7fff001feddb = t576;
    *(uint8_t*)0x7fff001fedda = t577;
    *(uint8_t*)0x7fff001fedd9 = t578;
    *(uint64_t*)0x7fff001fedd8 = v3531;

    // 0x1420fee7b: cmp r8, r9
    *(bytes<0>*)<sym> = t579;

    // 0x1420fee8d: cmp r8, 4
    *(bytes<0>*)<sym> = t580;

    // 0x1420fee91: adc edi, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x1420feeb3: lea ebx, [r15 + rdx]
    *(bytes<0>*)<sym> = t582;

    // 0x1420feec3: mov ecx, edx
    *(bytes<0>*)<sym> = t582;

    // 0x1420feec5: shr ecx, 2
    *(bytes<0>*)<sym> = t583;

    // 0x1420feeef: mov r10d, edx
    *(bytes<0>*)<sym> = t582;

    // 0x1420feef2: shr r10d, 3
    *(bytes<0>*)<sym> = t584;

    // 0x1420feef9: cmp r11b, r8b
    *(bytes<0>*)<sym> = t585;

    // 0x1420fef03: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420fef0d: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1420fef14: mov r12d, esi
    *(bytes<0>*)<sym> = t586;

    // 0x1420fef1d: mov eax, esi
    *(bytes<0>*)<sym> = t587;

    // 0x1420fef2f: mov qword ptr [rbp - 0x1a8], r15
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3725;

    // 0x1420fef3d: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t588;
    *(uint8_t*)0x7fff001fecc6 = t589;
    *(uint8_t*)0x7fff001fecc5 = t590;
    *(uint8_t*)0x7fff001fecc4 = t591;
    *(uint8_t*)0x7fff001fecc3 = t592;
    *(uint8_t*)0x7fff001fecc2 = t593;
    *(uint8_t*)0x7fff001fecc1 = t594;
    *(uint64_t*)0x7fff001fecc0 = v3985;

    // 0x1420fef47: mov ebx, edx
    *(bytes<0>*)<sym> = t582;

    // 0x1420fef50: cmp r14b, r12b
    *(bytes<0>*)<sym> = t595;

    // 0x1420fef5a: test r10b, 7
    *(bytes<0>*)<sym> = t596;

    // 0x1420fef68: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420fef73: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420fef93: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t597;
    *(uint8_t*)0x7fff001fee2f = t597;

    // 0x1420fefbf: cmp r14, r10
    *(bytes<0>*)<sym> = v4428;

    // 0x1420ff04d: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4618;

    // 0x1420ff079: mov byte ptr [r9 + rdi], sil
    *(uint8_t*)0x7fff001fedf0 = t597;
    *(uint8_t*)0x7fff001fedf0 = t597;

    // 0x1420ff08a: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t598;
    *(uint8_t*)0x7fff001fed5e = t599;
    *(uint8_t*)0x7fff001fed5d = t600;
    *(uint8_t*)0x7fff001fed5c = t601;
    *(uint8_t*)0x7fff001fed5b = t602;
    *(uint8_t*)0x7fff001fed5a = t603;
    *(uint8_t*)0x7fff001fed59 = t604;
    *(uint64_t*)0x7fff001fed58 = v4591;

    // 0x1420ff0a3: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4722;

    // 0x1420ff0ed: cmp r11, rax
    *(bytes<0>*)<sym> = t605;

    // 0x1420ff0f3: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4826;

    // 0x1420ff104: and r15d, edx
    *(bytes<0>*)<sym> = t606;

    // 0x1420ff12a: mov eax, dword ptr [rax + r14]
    *(bytes<0>*)<sym> = t607;

    // 0x1420ff12e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t608;
    *(uint8_t*)0x7fff001feda6 = t609;
    *(uint8_t*)0x7fff001feda5 = t610;
    *(uint8_t*)0x7fff001feda4 = t611;
    *(uint64_t*)0x7fff001feda0 = v4892;

    // 0x1420ff170: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t612;
    *(uint8_t*)0x7fff001fed76 = t613;
    *(uint8_t*)0x7fff001fed75 = t614;
    *(uint8_t*)0x7fff001fed74 = t615;
    *(uint8_t*)0x7fff001fed73 = t616;
    *(uint8_t*)0x7fff001fed72 = t617;
    *(uint8_t*)0x7fff001fed71 = t618;
    *(uint64_t*)0x7fff001fed70 = v4960;

    // 0x1420ff17b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t619;
    *(uint8_t*)0x7fff001fed56 = t620;
    *(uint8_t*)0x7fff001fed55 = t621;
    *(uint8_t*)0x7fff001fed54 = t622;
    *(uint8_t*)0x7fff001fed53 = t623;
    *(uint8_t*)0x7fff001fed52 = t624;
    *(uint8_t*)0x7fff001fed51 = t625;
    *(uint64_t*)0x7fff001fed50 = v4979;

    // 0x1420ff196: cmp rax, r10
    *(bytes<0>*)<sym> = v5000;

    // 0x1420ff1b8: mov ebx, dword ptr [rcx + rbx]
    *(bytes<0>*)<sym> = t607;

    // 0x1420ff1bb: movzx eax, word ptr [r8 + rax]
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x1420ff1c0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t628;
    *(uint8_t*)0x7fff001fedae = t629;
    *(uint8_t*)0x7fff001fedad = t630;
    *(uint8_t*)0x7fff001fedac = t631;
    *(uint8_t*)0x7fff001fedab = t632;
    *(uint8_t*)0x7fff001fedaa = t633;
    *(uint64_t*)0x7fff001feda8 = v5077;

    // 0x1420ff204: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t634;
    *(uint8_t*)0x7fff001fee06 = t635;
    *(uint8_t*)0x7fff001fee05 = t636;
    *(uint8_t*)0x7fff001fee04 = t637;
    *(uint8_t*)0x7fff001fee03 = t638;
    *(uint8_t*)0x7fff001fee02 = t639;
    *(uint8_t*)0x7fff001fee01 = t640;
    *(uint64_t*)0x7fff001fee00 = v4844;

    // 0x1420ff215: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t641;
    *(uint8_t*)0x7fff001fed7e = t642;
    *(uint8_t*)0x7fff001fed7d = t643;
    *(uint8_t*)0x7fff001fed7c = t644;
    *(uint8_t*)0x7fff001fed7b = t645;
    *(uint8_t*)0x7fff001fed7a = t646;
    *(uint8_t*)0x7fff001fed79 = t647;
    *(uint64_t*)0x7fff001fed78 = v5171;

    // 0x1420ff226: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t648;
    *(uint8_t*)0x7fff001fedbe = t649;
    *(uint8_t*)0x7fff001fedbd = t650;
    *(uint8_t*)0x7fff001fedbc = t651;
    *(uint8_t*)0x7fff001fedbb = t652;
    *(uint8_t*)0x7fff001fedba = t653;
    *(uint8_t*)0x7fff001fedb9 = t654;
    *(uint64_t*)0x7fff001fedb8 = v5192;

    // 0x1420ff242: movzx ecx, word ptr [r14 + rsi]
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t655;

    // 0x1420ff247: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t656;
    *(uint8_t*)0x7fff001fedb6 = t657;
    *(uint8_t*)0x7fff001fedb5 = t658;
    *(uint8_t*)0x7fff001fedb4 = t659;
    *(uint8_t*)0x7fff001fedb3 = t660;
    *(uint8_t*)0x7fff001fedb2 = t661;
    *(uint64_t*)0x7fff001fedb0 = v5254;

    // 0x1420ff282: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5322;

    // 0x1420ff2a9: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5372;

    // 0x1420ff2f3: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5449;

    // 0x1420ff317: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5487;

    // 0x1420ff338: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5525;

    // 0x1420ff359: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5563;

    // 0x1420ff37a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5601;

    // 0x1420ff39b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5639;

    // 0x1420ff400: and r9d, edx
    *(bytes<0>*)<sym> = t662;

    // 0x1420ff403: lea ecx, [rbx + rdx]
    *(bytes<0>*)<sym> = t663;

    // 0x1420ff409: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t664;
    *(uint8_t*)0x7fff001fece6 = t665;
    *(uint8_t*)0x7fff001fece5 = t666;
    *(uint8_t*)0x7fff001fece4 = t667;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5073;

    // 0x1420ff412: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t668;
    *(uint8_t*)0x7fff001fecee = t669;
    *(uint8_t*)0x7fff001feced = t670;
    *(uint8_t*)0x7fff001fecec = t671;
    *(uint8_t*)0x7fff001feceb = t672;
    *(uint8_t*)0x7fff001fecea = t673;
    *(uint8_t*)0x7fff001fece9 = t674;
    *(uint64_t*)0x7fff001fece8 = v5752;

    // 0x1420ff419: sub ecx, r9d
    *(bytes<0>*)<sym> = t675;

    // 0x1420ff41c: sub ecx, r9d
    *(bytes<0>*)<sym> = t676;

    // 0x1420ff427: and r12d, eax
    *(bytes<0>*)<sym> = t677;

    // 0x1420ff42a: and ebx, eax
    *(bytes<0>*)<sym> = t678;

    // 0x1420ff42c: and ecx, eax
    *(bytes<0>*)<sym> = t679;

    // 0x1420ff46a: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5895;

    // 0x1420ff476: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5912;

    // 0x1420ff482: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5929;

    // 0x1420ff48e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5946;

    // 0x1420ff49a: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5963;

    // 0x1420ff4a6: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5980;

    // 0x1420ff4ae: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5995;

    // 0x1420ff4c5: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t680;
    *(uint8_t*)0x7fff001fed5e = t681;
    *(uint8_t*)0x7fff001fed5d = t682;
    *(uint8_t*)0x7fff001fed5c = t683;
    *(uint8_t*)0x7fff001fed5b = t684;
    *(uint8_t*)0x7fff001fed5a = t685;
    *(uint8_t*)0x7fff001fed59 = t686;
    *(uint64_t*)0x7fff001fed58 = v5740;

    // 0x1420ff4e2: shr esi, 0x15
    *(bytes<0>*)<sym> = t687;

    // 0x1420ff4e8: shr r11d, 0x15
    *(bytes<0>*)<sym> = t688;

    // 0x1420ff4ef: shr eax, 0x14
    *(bytes<0>*)<sym> = t689;

    // 0x1420ff4f2: cmp ebx, ecx
    *(bytes<0>*)<sym> = t690;

    // 0x1420ff4f8: cmp ebx, r12d
    *(bytes<0>*)<sym> = t691;

    // 0x1420ff4ff: sub r11d, eax
    *(bytes<0>*)<sym> = t692;

    // 0x1420ff502: shl r11d, 0x15
    *(bytes<0>*)<sym> = t693;

    // 0x1420ff506: or r11d, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x1420ff516: and esi, eax
    *(bytes<0>*)<sym> = t695;

    // 0x1420ff518: add esi, esi
    *(bytes<0>*)<sym> = t696;

    // 0x1420ff51a: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t697;
    *(uint8_t*)0x7fff001fecf6 = t698;
    *(uint8_t*)0x7fff001fecf5 = t699;
    *(uint8_t*)0x7fff001fecf4 = t700;
    *(uint8_t*)0x7fff001fecf3 = t701;
    *(uint8_t*)0x7fff001fecf2 = t702;
    *(uint8_t*)0x7fff001fecf1 = t703;
    *(uint64_t*)0x7fff001fecf0 = v6158;

    // 0x1420ff521: add eax, edx
    *(bytes<0>*)<sym> = t704;

    // 0x1420ff525: sub ecx, esi
    *(bytes<0>*)<sym> = t705;

    // 0x1420ff533: cmp edx, eax
    *(bytes<0>*)<sym> = t706;

    // 0x1420ff539: cmp eax, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x1420ff54c: movzx eax, si
    *(bytes<0>*)<sym> = t708;
    *(bytes<0>*)<sym> = t709;

    // 0x1420ff5c4: mov dword ptr [rax + rcx], r15d
    *(uint8_t*)0x7fff001fedf3 = 0xc1;
    *(uint8_t*)0x7fff001fedf2 = 0x2a;
    *(uint32_t*)0x7fff001fedf0 = 0xc12a05fa;

    // 0x1420ff5cb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t710;
    *(uint8_t*)0x7fff001fed56 = t711;
    *(uint8_t*)0x7fff001fed55 = t712;
    *(uint8_t*)0x7fff001fed54 = t713;
    *(uint8_t*)0x7fff001fed53 = t714;
    *(uint8_t*)0x7fff001fed52 = t715;
    *(uint8_t*)0x7fff001fed51 = t716;
    *(uint64_t*)0x7fff001fed50 = v6399;

    // 0x1420ff622: cmp rbx, rcx
    *(bytes<0>*)<sym> = t717;

    // 0x1420ff629: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6520;

    // 0x1420ff65f: and eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t718;

    // 0x1420ff673: cmp rbx, rcx
    *(bytes<0>*)<sym> = t719;

    // 0x1420ff67a: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6625;

    // 0x1420ff6b2: mov word ptr [rcx + r8], r13w
    *(uint8_t*)0x7fff001fedf1 = 0x2a;
    *(uint8_t*)0x7fff001fedf0 = 0x2;
    *(uint16_t*)0x7fff001fedf0 = 0x2a02;

    // 0x1420ff6cd: cmp rbx, rcx
    *(bytes<0>*)<sym> = t720;

    // 0x1420ff6d3: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6722;

    // 0x1420ff6e2: and ecx, edi
    *(bytes<0>*)<sym> = t721;

    // 0x1420ff6e4: and ecx, eax
    *(bytes<0>*)<sym> = t722;

    // 0x1420ff6e9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t723;
    *(uint8_t*)0x7fff001fedde = t724;
    *(uint8_t*)0x7fff001feddd = t725;
    *(uint8_t*)0x7fff001feddc = t726;
    *(uint8_t*)0x7fff001feddb = t727;
    *(uint8_t*)0x7fff001fedda = t728;
    *(uint8_t*)0x7fff001fedd9 = t729;
    *(uint64_t*)0x7fff001fedd8 = v6748;

    // 0x1420ff75d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6888;

    // 0x1420ff77a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4df3c937dc853607;

    // 0x1420ff7c2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x966e4ced79b76908;

    // 0x1420ff7ff: mov qword ptr [r10 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7078;

    // 0x1420ff81a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb4939be4732556c3;

    // 0x1420ff84f: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7175;

    // 0x1420ff85d: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x9e;
    *(uint8_t*)0x7fff001fed86 = 0x15;
    *(uint8_t*)0x7fff001fed85 = 0xa5;
    *(uint8_t*)0x7fff001fed84 = 0x18;
    *(uint8_t*)0x7fff001fed83 = 0xd5;
    *(uint8_t*)0x7fff001fed82 = 0x36;
    *(uint8_t*)0x7fff001fed81 = 0x66;
    *(uint64_t*)0x7fff001fed80 = v7206;

    // 0x1420ff8ad: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7296;

    // 0x1420ff8c9: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t730;
    *(uint8_t*)0x7fff001fecfe = t731;
    *(uint8_t*)0x7fff001fecfd = t732;
    *(uint8_t*)0x7fff001fecfc = t733;
    *(uint8_t*)0x7fff001fecfb = t734;
    *(uint8_t*)0x7fff001fecfa = t735;
    *(uint8_t*)0x7fff001fecf9 = t736;
    *(uint64_t*)0x7fff001fecf8 = v6916;

    // 0x1420ff918: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0xc1;
    *(uint8_t*)0x7fff001fed6a = 0x2a;
    *(uint8_t*)0x7fff001fed69 = 0x2a;
    *(uint64_t*)0x7fff001fed68 = v7431;

    // 0x1420ff927: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xc1;
    *(uint8_t*)0x7fff001fed62 = 0x2a;
    *(uint8_t*)0x7fff001fed61 = 0x2a;
    *(uint64_t*)0x7fff001fed60 = v7446;

    // 0x1420ff936: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7461;

    // 0x1420ff942: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7476;

    // 0x1420ffa08: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7699;

    // 0x1420ffa23: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v7491;

    // 0x1420ffa5b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb7772fe194b5e14f;

    // 0x1420ffa97: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0xb1;
    *(uint8_t*)0x7fff001fecde = 0xfe;
    *(uint8_t*)0x7fff001fecdd = 0x65;
    *(uint8_t*)0x7fff001fecdc = 0xb1;
    *(uint8_t*)0x7fff001fecdb = 0x16;
    *(uint8_t*)0x7fff001fecda = 0xed;
    *(uint8_t*)0x7fff001fecd9 = 0x45;
    *(uint64_t*)0x7fff001fecd8 = v7888;

    // 0x1420ffac5: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7870;

    // 0x1420ffacc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t737;
    *(uint8_t*)0x7fff001fedce = t738;
    *(uint8_t*)0x7fff001fedcd = t739;
    *(uint8_t*)0x7fff001fedcc = t740;
    *(uint8_t*)0x7fff001fedcb = t741;
    *(uint8_t*)0x7fff001fedca = t742;
    *(uint8_t*)0x7fff001fedc9 = t743;
    *(uint64_t*)0x7fff001fedc8 = v7973;

    // 0x1420ffb53: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8114;

    // 0x1420ffb65: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8152;

    // 0x1420ffb70: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t744;
    *(uint8_t*)0x7fff001fed4e = t745;
    *(uint8_t*)0x7fff001fed4d = t746;
    *(uint8_t*)0x7fff001fed4c = t747;
    *(uint8_t*)0x7fff001fed4b = t748;
    *(uint8_t*)0x7fff001fed4a = t749;
    *(uint8_t*)0x7fff001fed49 = t750;
    *(uint64_t*)0x7fff001fed48 = v8174;

    // 0x1420ffb87: mov edx, esi
    *(bytes<0>*)<sym> = t751;

    // 0x1420ffb89: shr edx, cl
    *(bytes<0>*)<sym> = t752;

    // 0x1420ffc22: cmp rbx, r11
    *(bytes<0>*)<sym> = t753;

    // 0x1420ffc2b: cmp r15, r12
    *(bytes<0>*)<sym> = t754;

    // 0x1420ffc33: cmp r9, r11
    *(bytes<0>*)<sym> = t755;

    // 0x1420ffc39: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t756;
    *(uint8_t*)0x7fff001feda6 = t757;
    *(uint8_t*)0x7fff001feda5 = t758;
    *(uint8_t*)0x7fff001feda4 = t759;
    *(uint8_t*)0x7fff001feda3 = t760;
    *(uint8_t*)0x7fff001feda2 = t761;
    *(uint8_t*)0x7fff001feda1 = t762;
    *(uint64_t*)0x7fff001feda0 = v8315;

    // 0x1420ffc40: cmp r12, r13
    *(bytes<0>*)<sym> = t763;

    // 0x1420ffc43: sbb eax, 0
    *(bytes<0>*)<sym> = t764;

    // 0x1420ffc46: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t765;
    *(uint8_t*)0x7fff001fedae = t766;
    *(uint8_t*)0x7fff001fedad = t767;
    *(uint8_t*)0x7fff001fedac = t768;
    *(uint8_t*)0x7fff001fedab = t769;
    *(uint8_t*)0x7fff001fedaa = t770;
    *(uint8_t*)0x7fff001feda9 = t771;
    *(uint64_t*)0x7fff001feda8 = v8444;

    // 0x1420ffc4d: mov r9d, edi
    *(bytes<0>*)<sym> = t772;

    // 0x1420ffc50: sub r9d, ebx
    *(bytes<0>*)<sym> = t773;

    // 0x1420ffc53: and r9d, eax
    *(bytes<0>*)<sym> = t774;

    // 0x1420ffc56: cmp rdx, r13
    *(bytes<0>*)<sym> = t775;

    // 0x1420ffc59: adc edi, eax
    *(bytes<0>*)<sym> = t776;

    // 0x1420ffc5b: sub edi, ebx
    *(bytes<0>*)<sym> = t777;

    // 0x1420ffc60: cmp r8, rsi
    *(bytes<0>*)<sym> = t778;

    // 0x1420ffc63: sbb edi, r9d
    *(bytes<0>*)<sym> = t779;

    // 0x1420ffcca: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t780;
    *(uint8_t*)0x7fff001fed8e = t781;
    *(uint8_t*)0x7fff001fed8d = t782;
    *(uint8_t*)0x7fff001fed8c = t783;
    *(uint8_t*)0x7fff001fed8b = t784;
    *(uint8_t*)0x7fff001fed8a = t785;
    *(uint8_t*)0x7fff001fed89 = t786;
    *(uint64_t*)0x7fff001fed88 = v8667;

    // 0x1420ffce6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v8702;

    // 0x1420ffcff: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t787;
    *(uint8_t*)0x7fff001fee1e = t788;
    *(uint8_t*)0x7fff001fee1d = t789;
    *(uint8_t*)0x7fff001fee1c = t790;
    *(uint8_t*)0x7fff001fee1b = t791;
    *(uint8_t*)0x7fff001fee1a = t792;
    *(uint8_t*)0x7fff001fee19 = t793;
    *(uint64_t*)0x7fff001fee18 = v8737;

    // 0x1420ffd18: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t794;
    *(uint8_t*)0x7fff001fee26 = t795;
    *(uint8_t*)0x7fff001fee25 = t796;
    *(uint8_t*)0x7fff001fee24 = t797;
    *(uint8_t*)0x7fff001fee23 = t798;
    *(uint8_t*)0x7fff001fee22 = t799;
    *(uint8_t*)0x7fff001fee21 = t800;
    *(uint64_t*)0x7fff001fee20 = v8772;

    // 0x1420ffd30: movzx ecx, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t801;

    // 0x1420ffd5d: or eax, ecx
    *(bytes<0>*)<sym> = t802;

    // 0x1420ffd5f: lea r9d, [r14 + rcx]
    *(bytes<0>*)<sym> = t802;

    // 0x1420ffd81: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t803;
    *(uint8_t*)0x7fff001fed46 = t804;
    *(uint8_t*)0x7fff001fed45 = t805;
    *(uint8_t*)0x7fff001fed44 = t806;
    *(uint8_t*)0x7fff001fed43 = t807;
    *(uint8_t*)0x7fff001fed42 = t808;
    *(uint8_t*)0x7fff001fed41 = t809;
    *(uint64_t*)0x7fff001fed40 = v8868;

    // 0x1420ffd9f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t810;
    *(uint8_t*)0x7fff001fedb6 = t811;
    *(uint8_t*)0x7fff001fedb5 = t812;
    *(uint8_t*)0x7fff001fedb4 = t813;
    *(uint8_t*)0x7fff001fedb3 = t814;
    *(uint8_t*)0x7fff001fedb2 = t815;
    *(uint8_t*)0x7fff001fedb1 = t816;
    *(uint64_t*)0x7fff001fedb0 = v8929;

    // 0x1420ffda9: and ecx, r15d
    *(bytes<0>*)<sym> = t817;

    // 0x1420ffdac: and edi, r15d
    *(bytes<0>*)<sym> = t818;

    // 0x1420ffdc3: mov ebx, eax
    *(bytes<0>*)<sym> = t819;

    // 0x1420ffdc5: and ebx, r15d
    *(bytes<0>*)<sym> = t820;

    // 0x1420ffdc8: lea r8d, [rdx + rax]
    *(bytes<0>*)<sym> = t819;

    // 0x1420ffdcc: or eax, edx
    *(bytes<0>*)<sym> = t819;

    // 0x1420ffdd0: cmp ecx, edi
    *(bytes<0>*)<sym> = t821;

    // 0x1420ffdd8: cmp r9d, edi
    *(bytes<0>*)<sym> = t822;

    // 0x1420ffdde: add r8d, esi
    *(bytes<0>*)<sym> = t823;

    // 0x1420ffde4: and edi, r15d
    *(bytes<0>*)<sym> = t824;

    // 0x1420ffde7: sub r8d, eax
    *(bytes<0>*)<sym> = t825;

    // 0x1420ffdea: sub r8d, ecx
    *(bytes<0>*)<sym> = t826;

    // 0x1420ffded: and r15d, r8d
    *(bytes<0>*)<sym> = t827;

    // 0x1420ffe08: cmp ebx, edi
    *(bytes<0>*)<sym> = t828;

    // 0x1420ffe0d: add edx, esi
    *(bytes<0>*)<sym> = t829;

    // 0x1420ffe0f: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t830;

    // 0x1420ffe1e: cmp r15d, edi
    *(bytes<0>*)<sym> = t831;

    // 0x1420ffe30: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0xc1;
    *(uint8_t*)0x7fff001fed9a = 0x2a;
    *(uint8_t*)0x7fff001fed99 = 0x2a;
    *(uint64_t*)0x7fff001fed98 = v9187;

    // 0x1420ffe42: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = t832;
    *(uint8_t*)0x7fff001fee46 = t833;
    *(uint8_t*)0x7fff001fee45 = t834;
    *(uint8_t*)0x7fff001fee44 = t835;
    *(uint8_t*)0x7fff001fee43 = t836;
    *(uint8_t*)0x7fff001fee42 = t837;
    *(uint8_t*)0x7fff001fee41 = t838;
    *(uint64_t*)0x7fff001fee40 = v9202;

    // 0x1420ffe4c: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t839;
    *(uint8_t*)0x7fff001fee4e = t840;
    *(uint8_t*)0x7fff001fee4d = t841;
    *(uint8_t*)0x7fff001fee4c = t842;
    *(uint8_t*)0x7fff001fee4b = t843;
    *(uint8_t*)0x7fff001fee4a = t844;
    *(uint8_t*)0x7fff001fee49 = t845;
    *(uint64_t*)0x7fff001fee48 = v9215;

    // 0x1420ffe57: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t846;
    *(uint8_t*)0x7fff001fee76 = t847;
    *(uint8_t*)0x7fff001fee75 = t848;
    *(uint8_t*)0x7fff001fee74 = t849;
    *(uint8_t*)0x7fff001fee73 = t850;
    *(uint8_t*)0x7fff001fee72 = t851;
    *(uint8_t*)0x7fff001fee71 = t852;
    *(uint64_t*)0x7fff001fee70 = v9228;

    // 0x1420ffe5f: mov qword ptr [r15 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9241;

    // 0x1420ffe67: mov qword ptr [r15 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t853;
    *(uint8_t*)0x7fff001fee96 = t854;
    *(uint8_t*)0x7fff001fee95 = t855;
    *(uint8_t*)0x7fff001fee94 = t856;
    *(uint8_t*)0x7fff001fee93 = t857;
    *(uint8_t*)0x7fff001fee92 = t858;
    *(uint8_t*)0x7fff001fee91 = t859;
    *(uint64_t*)0x7fff001fee90 = v9254;

    // 0x1420ffe72: mov qword ptr [r15 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t860;
    *(uint8_t*)0x7fff001feece = t861;
    *(uint8_t*)0x7fff001feecd = t862;
    *(uint8_t*)0x7fff001feecc = t863;
    *(uint8_t*)0x7fff001feecb = t864;
    *(uint8_t*)0x7fff001feeca = t865;
    *(uint8_t*)0x7fff001feec9 = t866;
    *(uint64_t*)0x7fff001feec8 = v9269;

    // 0x1420ffe79: add eax, ecx
    *(bytes<0>*)<sym> = t867;

    // 0x1420ffe7b: neg eax
    *(bytes<0>*)<sym> = t868;

    // 0x1420ffe7d: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t869;

    // 0x1420ffea2: movzx eax, r14b
    *(bytes<0>*)<sym> = t870;
    *(bytes<0>*)<sym> = t871;

    // 0x1420ffedd: mov qword ptr [r15 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t872;
    *(uint8_t*)0x7fff001fef2e = t873;
    *(uint8_t*)0x7fff001fef2d = t874;
    *(uint8_t*)0x7fff001fef2c = t875;
    *(uint8_t*)0x7fff001fef2b = t876;
    *(uint8_t*)0x7fff001fef2a = t877;
    *(uint8_t*)0x7fff001fef29 = t878;
    *(uint64_t*)0x7fff001fef28 = v9446;

    // 0x1420fff99: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9634;

    // 0x1420fffe3: mov qword ptr [rdi + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9742;

    // 0x142100002: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t879;
    *(uint8_t*)0x7fff001fef96 = t880;
    *(uint8_t*)0x7fff001fef95 = t881;
    *(uint8_t*)0x7fff001fef94 = t882;
    *(uint8_t*)0x7fff001fef93 = t883;
    *(uint8_t*)0x7fff001fef92 = t884;
    *(uint8_t*)0x7fff001fef91 = t885;
    *(uint64_t*)0x7fff001fef90 = v9777;

    // 0x14210002e: mov qword ptr [rdi + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t886;
    *(uint8_t*)0x7fff001fef9e = t887;
    *(uint8_t*)0x7fff001fef9d = t888;
    *(uint8_t*)0x7fff001fef9c = t889;
    *(uint8_t*)0x7fff001fef9b = t890;
    *(uint8_t*)0x7fff001fef9a = t891;
    *(uint8_t*)0x7fff001fef99 = t892;
    *(uint64_t*)0x7fff001fef98 = v9840;

    // 0x1421000ea: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t893;
    *(uint8_t*)0x7fff001fefb6 = t894;
    *(uint8_t*)0x7fff001fefb5 = t895;
    *(uint8_t*)0x7fff001fefb4 = t896;
    *(uint8_t*)0x7fff001fefb3 = t897;
    *(uint8_t*)0x7fff001fefb2 = t898;
    *(uint8_t*)0x7fff001fefb1 = t899;
    *(uint64_t*)0x7fff001fefb0 = v10058;

    // 0x1421001a3: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t900;
    *(uint8_t*)0x7fff001fefde = t901;
    *(uint8_t*)0x7fff001fefdd = t902;
    *(uint8_t*)0x7fff001fefdc = t903;
    *(uint8_t*)0x7fff001fefdb = t904;
    *(uint8_t*)0x7fff001fefda = t905;
    *(uint8_t*)0x7fff001fefd9 = t906;
    *(uint64_t*)0x7fff001fefd8 = v10261;

    // 0x1421001b7: mov qword ptr [r9 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10282;

    // 0x1421001f4: mov qword ptr [r9 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10339;

    // 0x14041105a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x14041105f;

    // 0x140411067: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x14041106b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t907;
    *(uint8_t*)0x7fff001feff6 = t908;
    *(uint8_t*)0x7fff001feff5 = t909;
    *(uint8_t*)0x7fff001feff4 = t910;
    *(uint8_t*)0x7fff001feff3 = t911;
    *(uint8_t*)0x7fff001feff2 = t912;
    *(uint8_t*)0x7fff001feff1 = t913;
    *(uint64_t*)0x7fff001feff0 = v10578;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t914;
    *(uint8_t*)0x7fff001fefee = t915;
    *(uint8_t*)0x7fff001fefed = t916;
    *(uint8_t*)0x7fff001fefec = t917;
    *(uint8_t*)0x7fff001fefeb = t918;
    *(uint8_t*)0x7fff001fefea = t919;
    *(uint8_t*)0x7fff001fefe9 = t920;
    *(uint64_t*)0x7fff001fefe8 = v10586;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t921;
    *(uint8_t*)0x7fff001fefe6 = t922;
    *(uint8_t*)0x7fff001fefe5 = t923;
    *(uint8_t*)0x7fff001fefe4 = t924;
    *(uint8_t*)0x7fff001fefe3 = t925;
    *(uint8_t*)0x7fff001fefe2 = t926;
    *(uint8_t*)0x7fff001fefe1 = t927;
    *(uint64_t*)0x7fff001fefe0 = v10618;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t928;
    *(uint8_t*)0x7fff001fefde = t929;
    *(uint8_t*)0x7fff001fefdd = t930;
    *(uint8_t*)0x7fff001fefdc = t931;
    *(uint8_t*)0x7fff001fefdb = t932;
    *(uint8_t*)0x7fff001fefda = t933;
    *(uint8_t*)0x7fff001fefd9 = t934;
    *(uint64_t*)0x7fff001fefd8 = v10616;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;
```
