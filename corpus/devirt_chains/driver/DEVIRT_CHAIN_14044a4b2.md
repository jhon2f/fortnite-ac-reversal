# Devirtualized pseudocode — chain driver_14044a4b2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044a4b2` |
| seed | `0x984b509b5df40762` |
| insns_emulated | `4000` |
| expected_insns | `1229` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe588459fae124362` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1180 |
| raw mem_writes | 6778 |
| stmts after lifting | 7956 |
| constant-only writes before fold | 6712 |
| constant-only writes after fold  | 6712 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 6062 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0xa9e7feb8f7faacba
   rcx = 0x6aa9a20323bdbbc3
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xe588459fae124364
```

## CSE common sub-expressions

```
    t1 = (v3362 ^ v3360)
    t2 = (v3364 * v3360)
    t3 = (v3375 >> 0x3c)
    t4 = (v3384 >> 0x20)
    t5 = (v3386 >> (zext<64>(extract<7:0>(v3377)) & 0x3f))
    t6 = (v3402 ^ v3400)
    t7 = (v3404 * v3400)
    t8 = (v3415 >> 0x3c)
    t9 = (v3424 >> 0x20)
   t10 = (v3426 >> (zext<64>(extract<7:0>(v3417)) & 0x3f))
   t11 = (v3393 ^ v3371)
   t12 = (v3440 * v3360)
   t13 = (v3433 ^ v3411)
   t14 = (v3451 * v3400)
   t15 = (v3458 ^ v3447)
   t16 = (v3469 ^ v3462)
   t17 = (v3480 ^ v3478)
   t18 = (v3482 * v3478)
   t19 = (v3493 >> 0x3c)
   t20 = (v3502 >> 0x20)
   t21 = (v3504 >> (zext<64>(extract<7:0>(v3495)) & 0x3f))
   t22 = (v3511 ^ v3489)
   t23 = (v3518 * v3478)
   t24 = (v3525 ^ v3447)
   t25 = (v3547 ^ v3529)
   t26 = (v3556 - v3569)
   t27 = (v3549 | v3471)
   t28 = concat(0x0, ((v3614 == 1) ? 0x1 : 0x0))
   t29 = (v3620 ^ v3618)
   t30 = (v3622 * v3618)
   t31 = (v3633 >> 0x3c)
   t32 = (v3642 >> 0x20)
   t33 = (v3644 >> (zext<64>(extract<7:0>(v3635)) & 0x3f))
   t34 = (v3651 ^ v3629)
   t35 = (v3658 * v3618)
   t36 = (v3665 ^ v3447)
   t37 = concat(0x0, ((v3691 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3783)
   t39 = (v4163 * v4139)
   t40 = (v4180 * v4165)
   t41 = (v4197 - v4139)
   t42 = (v4199 + v2055)
   t43 = (v4237 * v3784)
   t44 = (v4254 * v4239)
   t45 = (v4256 - v3862)
   t46 = (v4279 + v4260)
   t47 = zext<?>(v4313)
   t48 = zext<?>(v4316)
   t49 = zext<?>(v4331)
   t50 = zext<?>(v4334)
   t51 = zext<?>(v4342)
   t52 = zext<?>(v4353)
   t53 = zext<?>(v4356)
   t54 = zext<?>(v4364)
   t55 = zext<?>(v4373)
   t56 = zext<?>(v4376)
   t57 = zext<?>(v4385)
   t58 = (v4393 >> 0x1d)
   t59 = zext<?>(v4402)
   t60 = zext<?>(v4418)
   t61 = (v4433 >> 0x1c)
   t62 = zext<?>(v4453)
   t63 = zext<?>(v4456)
   t64 = concat(0x0, ((v4473 == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, (((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4498)
   t67 = zext<?>(v4503)
   t68 = zext<?>(v4508)
   t69 = zext<?>(v4517)
   t70 = (v4518 << 0x1d)
   t71 = (v4386 | v4528)
   t72 = zext<?>(v4544)
   t73 = zext<?>(v4552)
   t74 = (v4560 >> 0x3a)
   t75 = (v4580 >> 0x39)
   t76 = zext<?>(v4611)
   t77 = concat(extract<63:8>(v4612), (extract<7:0>(v4593) & 0x29))
   t78 = concat(extract<63:8>(v4593), ((v4626 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, (((v4473 == 1) ? 0x1 : 0x0) & ((v4626 == 1) ? 0x1 : 0x0)))
   t80 = concat(0x1c70b0, ((v4641 == 1) ? 0x1 : 0x0))
   t81 = concat(0x1c70b0, (((v4641 == 1) ? 0x1 : 0x0) | (((v4473 == 1) ? 0x1 : 0x0) & ((v4626 == 1) ? 0x1 : 0x0))))
   t82 = zext<?>(v4656)
   t83 = zext<?>(v4665)
   t84 = concat(extract<63:8>(v4499), ((v4679 == 1) ? 0x1 : 0x0))
   t85 = concat(0x0, ((((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0) & ((v4679 == 1) ? 0x1 : 0x0)))
   t86 = concat(0x0, (((~(v4692) & ~(v4696)) == 1) ? 0x1 : 0x0))
   t87 = concat(0x0, ((((~(v4692) & ~(v4696)) == 1) ? 0x1 : 0x0) | ((((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0) & ((v4679 == 1) ? 0x1 : 0x0))))
   t88 = concat(0x0, (((((~(v4692) & ~(v4696)) == 1) ? 0x1 : 0x0) | ((((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0) & ((v4679 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v4593) & 0x29)))
   t89 = concat(0x1c70b0, ((((v4641 == 1) ? 0x1 : 0x0) | (((v4473 == 1) ? 0x1 : 0x0) & ((v4626 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4562)))
   t90 = concat(0x1c70b0, (((((v4641 == 1) ? 0x1 : 0x0) | (((v4473 == 1) ? 0x1 : 0x0) & ((v4626 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4562)) - (((((~(v4692) & ~(v4696)) == 1) ? 0x1 : 0x0) | ((((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0) & ((v4679 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v4593) & 0x29))))
   t91 = concat(0x1c70b0, ((((((v4641 == 1) ? 0x1 : 0x0) | (((v4473 == 1) ? 0x1 : 0x0) & ((v4626 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4562)) - (((((~(v4692) & ~(v4696)) == 1) ? 0x1 : 0x0) | ((((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0) & ((v4679 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v4593) & 0x29))) + 0x34))
   t92 = zext<?>(v4874)
   t93 = (v4875 << 0x3a)
   t94 = (v4535 & v4884)
   t95 = (v4886 | v4877)
   t96 = (v4893 - v4302)
   t97 = (v4919 + v4911)
   t98 = (v4311 ^ v5193)
   t99 = (v5195 * v5193)
  t100 = (v5206 >> 0x3c)
  t101 = (v5215 >> 0x20)
  t102 = (v5217 >> (zext<64>(extract<7:0>(v5208)) & 0x3f))
  t103 = (v5224 ^ v5202)
  t104 = (v5231 * v5193)
  t105 = (v5238 ^ v3447)
  t106 = (v5318 + v5242)
  t107 = (v5320 * v3784)
  t108 = (v5341 - v5328)
  t109 = (v5311 - v5368)
  t110 = (v5384 + v5376)
  t111 = (v5800 - v5807)
  t112 = (v5823 + v5815)
  t113 = (v5886 - v5837)
  t114 = -(v5913)
  t115 = (v5856 * v5923)
  t116 = (v5929 >> 0x3c)
  t117 = (v5947 >> 0x1e)
  t118 = zext<?>(v5956)
  t119 = zext<?>(v5976)
  t120 = concat(0x0, (((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v6001)
  t122 = zext<?>(v6012)
  t123 = concat(extract<63:8>(v6013), (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, ((v6035 == 1) ? 0x1 : 0x0))
  t125 = concat(0x0, ((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)))
  t126 = concat(0x0, (((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)))
  t127 = concat(0x0, ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931)))
  t128 = concat(0x0, ((v6073 == 0) ? 0x1 : 0x0))
  t129 = zext<?>(v6077)
  t130 = concat(0x0, ((v6085 == 1) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v6013), ((v6085 == 0) ? 0x1 : 0x0))
  t132 = (v6100 + v5923)
  t133 = (v6102 + v6093)
  t134 = (v6010 << 0x1e)
  t135 = (v5977 | v6118)
  t136 = (v6132 & v6125)
  t137 = concat(0x0, (((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)))
  t138 = concat(0x0, ((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)))
  t139 = concat(0x0, (((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))))
  t140 = zext<?>(v6164)
  t141 = (v6165 << 0x3c)
  t142 = (v6134 | v6167)
  t143 = concat(0x0, ((((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))) - 0x1))
  t144 = concat(0x0, (((((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))) - 0x1) & 0x8))
  t145 = concat(0x0, ((((((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))) - 0x1) & 0x8) >> 0x3))
  t146 = (v6110 >> 0x3f)
  t147 = zext<?>(v6209)
  t148 = concat(extract<63:8>(v6210), (extract<7:0>(v6202) & ((((((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))) - 0x1) & 0x8) >> 0x3)))
  t149 = (v6221 ^ v6219)
  t150 = (v6223 * v6219)
  t151 = (v6234 >> 0x3c)
  t152 = (v6243 >> 0x20)
  t153 = (v6245 >> (zext<64>(extract<7:0>(v6236)) & 0x3f))
  t154 = concat(extract<63:8>(v6210), ((extract<7:0>(v6202) & ((((((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))) - 0x1) & 0x8) >> 0x3)) ^ ((((((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))) - 0x1) & 0x8) >> 0x3)))
  t155 = (v6252 ^ v6230)
  t156 = (v6266 * v6219)
  t157 = (v6279 ^ v6277)
  t158 = (v6281 * v6277)
  t159 = (v6292 >> 0x3c)
  t160 = (v6301 >> 0x20)
  t161 = (v6303 >> (zext<64>(extract<7:0>(v6294)) & 0x3f))
  t162 = (v6310 ^ v6288)
  t163 = (v6317 * v6277)
  t164 = (v6273 ^ v6324)
  t165 = (v6335 ^ v6328)
  t166 = (v6346 ^ v6344)
  t167 = (v6348 * v6344)
  t168 = (v6359 >> 0x3c)
  t169 = (v6368 >> 0x20)
  t170 = (v6370 >> (zext<64>(extract<7:0>(v6361)) & 0x3f))
  t171 = (v6377 ^ v6355)
  t172 = (v6384 * v6344)
  t173 = (v6391 ^ v6324)
  t174 = (v6402 ^ v6395)
  t175 = (v6174 ^ v6411)
  t176 = (v6413 * v6411)
  t177 = (v6424 >> 0x3c)
  t178 = (v6433 >> 0x20)
  t179 = (v6435 >> (zext<64>(extract<7:0>(v6426)) & 0x3f))
  t180 = (v6404 | v6337)
  t181 = (v6442 ^ v6420)
  t182 = (v6456 * v6411)
  t183 = (v6463 ^ v6324)
  t184 = (v6474 ^ v6467)
  t185 = (v6476 | v6449)
  t186 = concat(extract<63:8>(v6483), ((v6488 == 0) ? 0x1 : 0x0))
  t187 = concat(extract<63:8>(v6210), ~(((extract<7:0>(v6202) & ((((((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))) - 0x1) & 0x8) >> 0x3)) ^ ((((((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))) - 0x1) & 0x8) >> 0x3))))
  t188 = concat(extract<63:8>(v6483), (((v6488 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6202) & ((((((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))) - 0x1) & 0x8) >> 0x3)) ^ ((((((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))) - 0x1) & 0x8) >> 0x3)))))
  t189 = concat(extract<63:8>(v6202), (extract<7:0>(v6202) & (((v6488 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6202) & ((((((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))) - 0x1) & 0x8) >> 0x3)) ^ ((((((((v6073 == 0) ? 0x1 : 0x0) & ((v6085 == 1) ? 0x1 : 0x0)) | ((v6085 == 0) ? 0x1 : 0x0)) + ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))) - 0x1) & 0x8) >> 0x3))))))
  t190 = (v6700 + v5915)
  t191 = (v6702 + 0xf81)
  t192 = zext<?>(v6719)
  t193 = (v6920 - v5837)
  t194 = (v6946 + v6938)
  t195 = (v5837 + v4698)
  t196 = (v6980 + v6972)
  t197 = (v7098 - v7060)
  t198 = (v7218 - v7220)
  t199 = (v7024 - v7220)
  t200 = (v7360 * v7216)
  t201 = (v7326 + v7216)
  t202 = (v7352 * v3784)
  t203 = (v7371 - v7340)
  t204 = (v7398 - v7373)
  t205 = (v7367 + v7326)
  t206 = (v7418 - v7340)
  t207 = (v7426 - v7373)
  t208 = (v7373 + v3725)
  t209 = zext<?>(v7515)
  t210 = zext<?>(v7518)
  t211 = zext<?>(v7526)
  t212 = zext<?>(v7535)
  t213 = zext<?>(v7546)
  t214 = zext<?>(v7554)
  t215 = zext<?>(v7563)
  t216 = zext<?>(v7566)
  t217 = zext<?>(v7575)
  t218 = zext<?>(v7585)
  t219 = concat(0x0, (((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v7620)
  t221 = zext<?>(v7633)
  t222 = zext<?>(v7642)
  t223 = (v7643 << 0x1d)
  t224 = (v7576 | v7653)
  t225 = zext<?>(v7667)
  t226 = zext<?>(v7675)
  t227 = concat(extract<63:8>(v7683), (extract<7:0>(v7683) & 0x12))
  t228 = concat(extract<63:8>(v7653), (((~(v7694) & ~(v7698)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7721)
  t230 = zext<?>(v7729)
  t231 = concat(extract<63:8>(v7730), ((v7743 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, ((((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0) & ((v7743 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, (((((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0) & ((v7743 == 1) ? 0x1 : 0x0)) | (((~(v7694) & ~(v7698)) == 1) ? 0x1 : 0x0)))
  t234 = concat(0x0, ((((((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0) & ((v7743 == 1) ? 0x1 : 0x0)) | (((~(v7694) & ~(v7698)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7683) & 0x12)))
  t235 = concat(extract<63:8>(v7776), (extract<7:0>(v7776) + zext<?>(v7770)))
  t236 = concat(extract<63:8>(v7776), ((extract<7:0>(v7776) + zext<?>(v7770)) - ((((((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0) & ((v7743 == 1) ? 0x1 : 0x0)) | (((~(v7694) & ~(v7698)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7683) & 0x12))))
  t237 = (v7660 & v7811)
  t238 = concat(extract<63:8>(v7776), (((extract<7:0>(v7776) + zext<?>(v7770)) - ((((((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0) & ((v7743 == 1) ? 0x1 : 0x0)) | (((~(v7694) & ~(v7698)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7683) & 0x12))) + 0x9))
  t239 = zext<?>(v7829)
  t240 = (v7830 << 0x3a)
  t241 = (v7813 | v7832)
  t242 = (v7513 - v7839)
  t243 = (v7963 - v7965)
  t244 = (v7937 + v7967)
  t245 = (v7985 * v7983)
  t246 = (v7987 + v7965)
  t247 = (v8035 * v8033)
  t248 = (v8037 + v7955)
  t249 = (v8033 + v8057)
  t250 = (v8065 + 0x1)
  t251 = (v8080 * v7983)
  t252 = (v8082 + v7955)
  t253 = (v8132 + v7983)
  t254 = (v8140 + 0x1)
  t255 = (v8194 * v3784)
  t256 = (v8200 * v8196)
  t257 = (v8206 * v8196)
  t258 = (v8202 + v8192)
  t259 = (v8208 - v8192)
  t260 = (v8228 + v8220)
  t261 = (v8248 + v8220)
  t262 = (v8271 + v8263)
  t263 = (v8478 + v7839)
  t264 = (v8691 * v4239)
  t265 = (v8693 + v3862)
  t266 = (v7839 + v8715)
  t267 = (v8755 * v8757)
  t268 = (v8763 * v8757)
  t269 = (v8759 + v8715)
  t270 = (v8765 + v8715)
  t271 = (v8896 - v8898)
  t272 = (v8920 - v8912)
  t273 = (v8934 - v8912)
  t274 = (v8954 + v8952)
  t275 = (v8912 + v4698)
  t276 = (v8984 + v8976)
  t277 = (v9013 * v9017)
  t278 = (v9019 + v9023)
  t279 = (v9039 + v9031)
  t280 = (v9023 + v9053)
  t281 = (v9081 + v9073)
  t282 = (v9015 * v9095)
  t283 = (v9101 + v9095)
  t284 = (v9097 + v4750)
  t285 = (v9169 + v9161)
  t286 = (v9171 + v6994)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2054)
  t302 = extract<55:48>(v2054)
  t303 = extract<47:40>(v2054)
  t304 = extract<39:32>(v2054)
  t305 = extract<31:24>(v2054)
  t306 = extract<23:16>(v2054)
  t307 = extract<15:8>(v2054)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2053)
  t330 = extract<55:48>(v2053)
  t331 = extract<47:40>(v2053)
  t332 = extract<39:32>(v2053)
  t333 = extract<31:24>(v2053)
  t334 = extract<23:16>(v2053)
  t335 = extract<15:8>(v2053)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2403)
  t351 = extract<55:48>(v2403)
  t352 = extract<47:40>(v2403)
  t353 = extract<39:32>(v2403)
  t354 = extract<31:24>(v2403)
  t355 = extract<23:16>(v2403)
  t356 = extract<15:8>(v2403)
  t357 = extract<63:56>(v2059)
  t358 = extract<55:48>(v2059)
  t359 = extract<47:40>(v2059)
  t360 = extract<39:32>(v2059)
  t361 = extract<31:24>(v2059)
  t362 = extract<23:16>(v2059)
  t363 = extract<15:8>(v2059)
  t364 = extract<63:56>(v2049)
  t365 = extract<55:48>(v2049)
  t366 = extract<47:40>(v2049)
  t367 = extract<39:32>(v2049)
  t368 = extract<31:24>(v2049)
  t369 = extract<23:16>(v2049)
  t370 = extract<15:8>(v2049)
  t371 = extract<63:56>(v3447)
  t372 = extract<55:48>(v3447)
  t373 = extract<47:40>(v3447)
  t374 = extract<39:32>(v3447)
  t375 = extract<31:24>(v3447)
  t376 = extract<23:16>(v3447)
  t377 = extract<15:8>(v3447)
  t378 = extract<63:56>(v3556)
  t379 = extract<55:48>(v3556)
  t380 = extract<47:40>(v3556)
  t381 = extract<39:32>(v3556)
  t382 = extract<31:24>(v3556)
  t383 = extract<23:16>(v3556)
  t384 = extract<15:8>(v3556)
  t385 = (v3669 - v3676)
  t386 = (extract<31:0>(v3693) & extract<31:0>(v3616))
  t387 = extract<63:56>(v4139)
  t388 = extract<55:48>(v4139)
  t389 = extract<47:40>(v4139)
  t390 = extract<39:32>(v4139)
  t391 = extract<31:24>(v4139)
  t392 = extract<23:16>(v4139)
  t393 = extract<15:8>(v4139)
  t394 = extract<63:56>(v3784)
  t395 = extract<55:48>(v3784)
  t396 = extract<47:40>(v3784)
  t397 = extract<39:32>(v3784)
  t398 = extract<31:24>(v3783)
  t399 = extract<23:16>(v3783)
  t400 = extract<15:8>(v3783)
  t401 = extract<63:56>(v4165)
  t402 = extract<55:48>(v4165)
  t403 = extract<47:40>(v4165)
  t404 = extract<39:32>(v4165)
  t405 = extract<31:24>(v4165)
  t406 = extract<23:16>(v4165)
  t407 = extract<15:8>(v4165)
  t408 = extract<63:56>(v4182)
  t409 = extract<55:48>(v4182)
  t410 = extract<47:40>(v4182)
  t411 = extract<39:32>(v4182)
  t412 = extract<31:24>(v4182)
  t413 = extract<23:16>(v4182)
  t414 = extract<15:8>(v4182)
  t415 = extract<63:56>(v4207)
  t416 = extract<55:48>(v4207)
  t417 = extract<47:40>(v4207)
  t418 = extract<39:32>(v4207)
  t419 = extract<31:24>(v4207)
  t420 = extract<23:16>(v4207)
  t421 = extract<15:8>(v4207)
  t422 = extract<63:56>(v4239)
  t423 = extract<55:48>(v4239)
  t424 = extract<47:40>(v4239)
  t425 = extract<39:32>(v4239)
  t426 = extract<31:24>(v4239)
  t427 = extract<23:16>(v4239)
  t428 = extract<15:8>(v4239)
  t429 = extract<63:56>(v4260)
  t430 = extract<55:48>(v4260)
  t431 = extract<47:40>(v4260)
  t432 = extract<39:32>(v4260)
  t433 = extract<31:24>(v4260)
  t434 = extract<23:16>(v4260)
  t435 = extract<15:8>(v4260)
  t436 = extract<63:56>(v4281)
  t437 = extract<55:48>(v4281)
  t438 = extract<47:40>(v4281)
  t439 = extract<39:32>(v4281)
  t440 = extract<31:24>(v4281)
  t441 = extract<23:16>(v4281)
  t442 = extract<15:8>(v4281)
  t443 = extract<31:0>(v4311)
  t444 = (v4313 & 0x1fffffff)
  t445 = extract<31:24>(v4316)
  t446 = extract<23:16>(v4316)
  t447 = extract<15:8>(v4316)
  t448 = extract<7:0>(v4316)
  t449 = (v4331 & 0x7597c51)
  t450 = (v4334 + v4334)
  t451 = extract<31:0>((v4351 + v3358))
  t452 = (v4353 & 0x1fffffff)
  t453 = -(v4342)
  t454 = extract<31:0>((v4365 + v3358))
  t455 = (v4373 + 0x17597c51)
  t456 = (v4376 & 0x1fffffff)
  t457 = extract<31:0>(v4395)
  t458 = extract<63:56>(v4395)
  t459 = extract<55:48>(v4395)
  t460 = extract<47:40>(v4395)
  t461 = extract<39:32>(v4395)
  t462 = extract<31:24>(v4395)
  t463 = extract<23:16>(v4395)
  t464 = extract<15:8>(v4395)
  t465 = (v4402 & 0x1fffffff)
  t466 = extract<31:24>(v4418)
  t467 = extract<23:16>(v4418)
  t468 = extract<15:8>(v4418)
  t469 = extract<7:0>(v4418)
  t470 = extract<63:56>(v4435)
  t471 = extract<55:48>(v4435)
  t472 = extract<47:40>(v4435)
  t473 = extract<39:32>(v4435)
  t474 = extract<31:24>(v4435)
  t475 = extract<23:16>(v4435)
  t476 = extract<15:8>(v4435)
  t477 = extract<31:0>(v4435)
  t478 = (v4453 & 0x18e1606f)
  t479 = (v4356 - 0x17597c51)
  t480 = (v4385 - v4356)
  t481 = extract<31:0>((v4479 + v4405))
  t482 = extract<31:0>((v4499 + v4501))
  t483 = (v4503 - v4456)
  t484 = (v4508 - extract<31:0>(v4496))
  t485 = (v4503 & 0x1fffffff)
  t486 = (v4517 & 0x1fffffff)
  t487 = extract<63:56>(v4562)
  t488 = extract<55:48>(v4562)
  t489 = extract<47:40>(v4562)
  t490 = extract<39:32>(v4562)
  t491 = extract<31:24>(v4562)
  t492 = extract<23:16>(v4562)
  t493 = extract<15:8>(v4562)
  t494 = extract<63:56>(v4311)
  t495 = extract<55:48>(v4311)
  t496 = extract<47:40>(v4311)
  t497 = extract<39:32>(v4311)
  t498 = extract<31:24>(v4311)
  t499 = extract<23:16>(v4311)
  t500 = extract<15:8>(v4311)
  t501 = extract<63:56>(v4593)
  t502 = extract<55:48>(v4593)
  t503 = extract<47:40>(v4593)
  t504 = extract<39:32>(v4593)
  t505 = extract<31:24>(v4593)
  t506 = extract<23:16>(v4593)
  t507 = extract<15:8>(v4593)
  t508 = extract<31:0>(v4593)
  t509 = (v4498 & 0x1fffffff)
  t510 = (v4544 - 0x1c70b037)
  t511 = (v4456 + extract<31:0>(v4496))
  t512 = -(v4656)
  t513 = (v4665 & 0x1fffffff)
  t514 = (v4552 - v4544)
  t515 = extract<63:56>(v4711)
  t516 = extract<55:48>(v4711)
  t517 = extract<47:40>(v4711)
  t518 = extract<39:32>(v4711)
  t519 = extract<31:24>(v4711)
  t520 = extract<23:16>(v4711)
  t521 = extract<15:8>(v4711)
  t522 = extract<63:56>(v4737)
  t523 = extract<55:48>(v4737)
  t524 = extract<47:40>(v4737)
  t525 = extract<39:32>(v4737)
  t526 = extract<31:24>(v4737)
  t527 = extract<23:16>(v4737)
  t528 = extract<15:8>(v4737)
  t529 = extract<63:56>(v4789)
  t530 = extract<55:48>(v4789)
  t531 = extract<47:40>(v4789)
  t532 = extract<39:32>(v4789)
  t533 = extract<31:24>(v4789)
  t534 = extract<23:16>(v4789)
  t535 = extract<15:8>(v4789)
  t536 = extract<63:56>(v4802)
  t537 = extract<55:48>(v4802)
  t538 = extract<47:40>(v4802)
  t539 = extract<39:32>(v4802)
  t540 = extract<31:24>(v4802)
  t541 = extract<23:16>(v4802)
  t542 = extract<15:8>(v4802)
  t543 = ((((((v4641 == 1) ? 0x1 : 0x0) | (((v4473 == 1) ? 0x1 : 0x0) & ((v4626 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4562)) - (((((~(v4692) & ~(v4696)) == 1) ? 0x1 : 0x0) | ((((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0) & ((v4679 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v4593) & 0x29))) + 0x34)
  t544 = zext<?>(v4873)
  t545 = extract<63:56>(v4893)
  t546 = extract<55:48>(v4893)
  t547 = extract<47:40>(v4893)
  t548 = extract<39:32>(v4893)
  t549 = extract<31:24>(v4893)
  t550 = extract<23:16>(v4893)
  t551 = extract<15:8>(v4893)
  t552 = extract<63:56>(v5242)
  t553 = extract<55:48>(v5242)
  t554 = extract<47:40>(v5242)
  t555 = extract<39:32>(v5242)
  t556 = extract<31:24>(v5242)
  t557 = extract<23:16>(v5242)
  t558 = extract<15:8>(v5242)
  t559 = extract<31:0>(v5925)
  t560 = (v5956 & 0x3fffffff)
  t561 = -(v5976)
  t562 = (extract<31:0>(v5949) + extract<31:0>(v5999))
  t563 = (0x3fffffff & v6001)
  t564 = -(v6012)
  t565 = (v6001 & 0x3fffffff)
  t566 = extract<31:0>((v6075 + v6010))
  t567 = (v6077 & 0x3fffffff)
  t568 = ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)) | (((~(v6022) & ~(v6026)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5931))
  t569 = zext<?>(v6163)
  t570 = extract<31:0>(v6202)
  t571 = zext<?>(v6718)
  t572 = extract<63:56>(v6994)
  t573 = extract<55:48>(v6994)
  t574 = extract<47:40>(v6994)
  t575 = extract<39:32>(v6994)
  t576 = extract<31:24>(v6994)
  t577 = extract<23:16>(v6994)
  t578 = extract<15:8>(v6994)
  t579 = extract<63:56>(v7492)
  t580 = extract<55:48>(v7492)
  t581 = extract<47:40>(v7492)
  t582 = extract<39:32>(v7492)
  t583 = extract<31:24>(v7492)
  t584 = extract<23:16>(v7492)
  t585 = extract<15:8>(v7492)
  t586 = extract<31:0>(v7513)
  t587 = (v7515 & 0x740a150)
  t588 = (v7518 + v7518)
  t589 = (0x740a150 + extract<31:0>(v7513))
  t590 = (v7535 & 0x1fffffff)
  t591 = -(v7526)
  t592 = extract<31:0>((v7513 + v7555))
  t593 = (v7563 + 0x740a150)
  t594 = (v7566 & 0x1fffffff)
  t595 = (extract<31:0>(v7583) & 0x125d0932)
  t596 = (v7575 - v7546)
  t597 = (v7546 - v4316)
  t598 = ((extract<31:0>(v7618) + 0x92e8499) + zext<?>(v7612))
  t599 = (v7620 - v7585)
  t600 = (v7633 - extract<31:0>(v7608))
  t601 = (v7642 & 0x1fffffff)
  t602 = (v7620 & 0x1fffffff)
  t603 = (v7667 - v7675)
  t604 = (v7585 | extract<31:0>(v7608))
  t605 = -(v7721)
  t606 = (v7729 & 0x1fffffff)
  t607 = (v7675 - v4418)
  t608 = (((extract<7:0>(v7776) + zext<?>(v7770)) - ((((((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0) & ((v7743 == 1) ? 0x1 : 0x0)) | (((~(v7694) & ~(v7698)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7683) & 0x12))) + 0x9)
  t609 = zext<?>(v7828)
  t610 = extract<63:56>(v7911)
  t611 = extract<55:48>(v7911)
  t612 = extract<47:40>(v7911)
  t613 = extract<39:32>(v7911)
  t614 = extract<31:24>(v7911)
  t615 = extract<23:16>(v7911)
  t616 = extract<15:8>(v7911)
  t617 = extract<63:56>(v8173)
  t618 = extract<55:48>(v8173)
  t619 = extract<47:40>(v8173)
  t620 = extract<39:32>(v8173)
  t621 = extract<31:24>(v8173)
  t622 = extract<23:16>(v8173)
  t623 = extract<15:8>(v8173)
  t624 = extract<63:56>(v8536)
  t625 = extract<55:48>(v8536)
  t626 = extract<47:40>(v8536)
  t627 = extract<39:32>(v8536)
  t628 = extract<31:24>(v8536)
  t629 = extract<23:16>(v8536)
  t630 = extract<15:8>(v8536)
  t631 = extract<63:56>(v7314)
  t632 = extract<55:48>(v7314)
  t633 = extract<47:40>(v7314)
  t634 = extract<39:32>(v7314)
  t635 = extract<31:24>(v7314)
  t636 = extract<23:16>(v7314)
  t637 = extract<15:8>(v7314)
  t638 = extract<63:56>(v8573)
  t639 = extract<55:48>(v8573)
  t640 = extract<47:40>(v8573)
  t641 = extract<39:32>(v8573)
  t642 = extract<31:24>(v8573)
  t643 = extract<23:16>(v8573)
  t644 = extract<15:8>(v8573)
  t645 = extract<63:56>(v8480)
  t646 = extract<55:48>(v8480)
  t647 = extract<47:40>(v8480)
  t648 = extract<39:32>(v8480)
  t649 = extract<31:24>(v8480)
  t650 = extract<23:16>(v8480)
  t651 = extract<15:8>(v8480)
  t652 = extract<63:56>(v8597)
  t653 = extract<55:48>(v8597)
  t654 = extract<47:40>(v8597)
  t655 = extract<39:32>(v8597)
  t656 = extract<31:24>(v8597)
  t657 = extract<23:16>(v8597)
  t658 = extract<15:8>(v8597)
  t659 = extract<63:56>(v8419)
  t660 = extract<55:48>(v8419)
  t661 = extract<47:40>(v8419)
  t662 = extract<39:32>(v8419)
  t663 = extract<31:24>(v8419)
  t664 = extract<23:16>(v8419)
  t665 = extract<15:8>(v8419)
  t666 = extract<63:56>(v8672)
  t667 = extract<55:48>(v8672)
  t668 = extract<47:40>(v8672)
  t669 = extract<39:32>(v8672)
  t670 = extract<31:24>(v8672)
  t671 = extract<23:16>(v8672)
  t672 = extract<15:8>(v8672)
  t673 = extract<63:56>(v8877)
  t674 = extract<55:48>(v8877)
  t675 = extract<47:40>(v8877)
  t676 = extract<39:32>(v8877)
  t677 = extract<31:24>(v8877)
  t678 = extract<23:16>(v8877)
  t679 = extract<15:8>(v8877)
  t680 = extract<63:56>(v8994)
  t681 = extract<55:48>(v8994)
  t682 = extract<47:40>(v8994)
  t683 = extract<39:32>(v8994)
  t684 = extract<31:24>(v8994)
  t685 = extract<23:16>(v8994)
  t686 = extract<15:8>(v8994)
  t687 = extract<63:56>(v9233)
  t688 = extract<55:48>(v9233)
  t689 = extract<47:40>(v9233)
  t690 = extract<39:32>(v9233)
  t691 = extract<31:24>(v9233)
  t692 = extract<23:16>(v9233)
  t693 = extract<15:8>(v9233)
  t694 = extract<63:56>(v9265)
  t695 = extract<55:48>(v9265)
  t696 = extract<47:40>(v9265)
  t697 = extract<39:32>(v9265)
  t698 = extract<31:24>(v9265)
  t699 = extract<23:16>(v9265)
  t700 = extract<15:8>(v9265)
  t701 = extract<63:56>(v9263)
  t702 = extract<55:48>(v9263)
  t703 = extract<47:40>(v9263)
  t704 = extract<39:32>(v9263)
  t705 = extract<31:24>(v9263)
  t706 = extract<23:16>(v9263)
  t707 = extract<15:8>(v9263)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b86711: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14156843d: mov rbp, rsp
    rbp = v2770;

    // 0x141568447: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14156844f: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141568457: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14156848a: mov r15, rcx
    r15 = v2845;

    // 0x1415684a8: mov rcx, rax
    rcx = v2871;

    // 0x1415684c5: mov rdi, r9
    rdi = v2794;

    // 0x1415684c8: xor rdi, rdx
    rdi = v2899;

    // 0x1415684cf: mov rcx, rdi
    rcx = v2910;

    // 0x1415684d6: mov r8, rdi
    r8 = v2910;

    // 0x1415684e3: mov rbx, r8
    rbx = v2939;

    // 0x1415684f0: mov r8, r9
    r8 = v2794;

    // 0x1415684f3: mov r11, r9
    r11 = v2794;

    // 0x1415684f6: xor r8, rdi
    r8 = v2948;

    // 0x1415684fd: mov rcx, r8
    rcx = v2961;

    // 0x141568504: mov r9, r8
    r9 = v2961;

    // 0x14156853f: mov r8, r11
    r8 = v2952;

    // 0x141568549: xor r8, rdx
    r8 = v3041;

    // 0x141568550: mov rcx, r8
    rcx = v3063;

    // 0x141568557: mov r9, r8
    r9 = v3063;

    // 0x14156858a: or rcx, rdi
    rcx = v3021;

    // 0x14156859a: mov r8, r11
    r8 = v2952;

    // 0x14156859d: xor r8, rdi
    r8 = v3166;

    // 0x1415685a4: mov rcx, r8
    rcx = v3177;

    // 0x1415685ab: mov r9, r8
    r9 = v3177;

    // 0x1415685e3: mov rdx, rcx
    rdx = v3258;

    // 0x1415685f1: mov rcx, r13
    rcx = v2792;

    // 0x1415685f4: mov rbx, r13
    rbx = v2792;

    // 0x14156860e: imul r10, rdx
    r10 = v2891;

    // 0x14156862b: mov rdi, rdx
    rdi = v3354;

    // 0x14156862e: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x141568640: mov rsi, r13
    rsi = v3358;

    // 0x141568643: xor rsi, rdx
    rsi = t1;

    // 0x141568646: imul rsi, rdx
    rsi = t2;

    // 0x14156864a: mov rcx, rsi
    rcx = v3371;

    // 0x14156864d: shr rcx, 0x3c
    rcx = t3;

    // 0x141568651: mov r15, rsi
    r15 = v3371;

    // 0x141568654: shr r15, 0x20
    r15 = t4;

    // 0x141568658: shr r15, cl
    r15 = t5;

    // 0x141568665: mov r10, r13
    r10 = v3358;

    // 0x141568668: xor r10, r9
    r10 = t6;

    // 0x14156866b: imul r10, r9
    r10 = t7;

    // 0x14156866f: mov rcx, r10
    rcx = v3411;

    // 0x141568672: shr rcx, 0x3c
    rcx = t8;

    // 0x141568676: mov r11, r10
    r11 = v3411;

    // 0x141568679: shr r11, 0x20
    r11 = t9;

    // 0x14156867d: shr r11, cl
    r11 = t10;

    // 0x141568680: xor r15, rsi
    r15 = t11;

    // 0x141568683: imul r15, rdx
    r15 = t12;

    // 0x141568687: xor r11, r10
    r11 = t13;

    // 0x14156868a: imul r11, r9
    r11 = t14;

    // 0x14156868e: xor r11, r15
    r11 = t15;

    // 0x14156869b: xor rdx, r11
    rdx = t16;

    // 0x1415686a8: mov r9, r13
    r9 = v3358;

    // 0x1415686ab: xor r9, rsi
    r9 = t17;

    // 0x1415686ae: imul r9, rsi
    r9 = t18;

    // 0x1415686b2: mov rcx, r9
    rcx = v3489;

    // 0x1415686b5: shr rcx, 0x3c
    rcx = t19;

    // 0x1415686b9: mov r10, r9
    r10 = v3489;

    // 0x1415686bc: shr r10, 0x20
    r10 = t20;

    // 0x1415686c0: shr r10, cl
    r10 = t21;

    // 0x1415686c3: xor r10, r9
    r10 = t22;

    // 0x1415686c6: imul r10, rsi
    r10 = t23;

    // 0x1415686ca: xor r10, r15
    r10 = t24;

    // 0x1415686db: xor rcx, r10
    rcx = t25;

    // 0x1415686de: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x1415686f1: sub r11, rsi
    r11 = t26;

    // 0x1415686f4: sub r11, r8
    r11 = v3571;

    // 0x141568702: or rcx, rdx
    rcx = t27;

    // 0x141568705: sete r9b
    r9 = t28;

    // 0x141568713: mov rsi, r13
    rsi = v3358;

    // 0x141568716: xor rsi, rdx
    rsi = t29;

    // 0x141568719: imul rsi, rdx
    rsi = t30;

    // 0x14156871d: mov rcx, rsi
    rcx = v3629;

    // 0x141568720: shr rcx, 0x3c
    rcx = t31;

    // 0x141568724: mov r10, rsi
    r10 = v3629;

    // 0x141568727: shr r10, 0x20
    r10 = t32;

    // 0x14156872b: shr r10, cl
    r10 = t33;

    // 0x14156872e: xor r10, rsi
    r10 = t34;

    // 0x141568731: imul r10, rdx
    r10 = t35;

    // 0x141568735: xor r10, r15
    r10 = t36;

    // 0x141568748: sete r15b
    r15 = t37;

    // 0x141568770: mov rdx, rcx
    rdx = v3725;

    // 0x141568782: mov r10, rdx
    r10 = v3763;

    // 0x14156878c: and r15d, r9d
    r15 = t38;

    // 0x1415687d0: mov r9, rsi
    r9 = v3855;

    // 0x1415687da: lea rcx, [r8 + r11]
    rcx = v3864;

    // 0x141568800: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3258;

    // 0x141568804: imul rdx, rbx
    rdx = v3898;

    // 0x141568808: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2815;

    // 0x141568813: or rsi, rdi
    rsi = v3906;

    // 0x141568816: mov r8, qword ptr [rbp - 0x10]
    r8 = v2792;

    // 0x141568827: imul rcx, rsi
    rcx = v3955;

    // 0x141568872: imul rdx, rbx
    rdx = v4021;

    // 0x14156887e: mov rcx, r11
    rcx = v3928;

    // 0x141568884: sub rcx, rax
    rcx = v4074;

    // 0x141568897: add rsi, rax
    rsi = v4100;

    // 0x14156889e: add rsi, rdx
    rsi = v4108;

    // 0x1415688a8: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1415688b8: mov rax, r15
    rax = v3784;

    // 0x1415688bb: imul rax, rcx
    rax = t39;

    // 0x1415688d0: imul rdx, rax
    rdx = t40;

    // 0x1415688db: mov rax, rdx
    rax = v4182;

    // 0x1415688de: sub rax, rcx
    rax = t41;

    // 0x1415688e1: add rax, qword ptr [r12 + 0x100]
    rax = t42;

    // 0x1415688f7: mov rax, r9
    rax = v3862;

    // 0x1415688fa: imul rax, r15
    rax = t43;

    // 0x14156890f: imul rcx, rax
    rcx = t44;

    // 0x141568913: sub rcx, r9
    rcx = t45;

    // 0x14156891d: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141568925: add rax, rcx
    rax = t46;

    // 0x141568941: mov r11, r13
    r11 = v3358;

    // 0x141568944: mov eax, r11d
    rax = t47;

    // 0x141568947: and eax, esi
    rax = t48;

    // 0x14156894f: mov eax, r11d
    rax = t49;

    // 0x141568952: and eax, 0x7597c51
    rax = t50;

    // 0x141568957: add eax, eax
    rax = t51;

    // 0x14156895e: lea edx, [rcx + r13]
    rdx = t52;

    // 0x141568962: and edx, esi
    rdx = t53;

    // 0x141568964: neg eax
    rax = t54;

    // 0x141568966: lea edi, [rax + r13]
    rdi = t55;

    // 0x14156896a: add edi, 0x17597c51
    rdi = t56;

    // 0x141568970: and edi, esi
    rdi = t57;

    // 0x141568972: mov r8, r13
    r8 = v3358;

    // 0x141568975: shr r8, 0x1d
    r8 = t58;

    // 0x141568979: mov eax, r8d
    rax = t59;

    // 0x14156897c: mov r9, r8
    r9 = v4395;

    // 0x141568986: and eax, esi
    rax = t60;

    // 0x14156898e: mov rax, r13
    rax = v3358;

    // 0x141568991: shr rax, 0x1c
    rax = t61;

    // 0x14156899c: mov r8d, eax
    r8 = t62;

    // 0x14156899f: and r8d, 0x18e1606f
    r8 = t63;

    // 0x1415689ab: setb r13b
    r13 = t64;

    // 0x1415689b3: seta cl
    rcx = t65;

    // 0x1415689b6: lea esi, [r13 + r9]
    rsi = t66;

    // 0x1415689c0: lea edx, [rsi + rax]
    rdx = t67;

    // 0x1415689c3: mov r9d, edx
    r9 = t67;

    // 0x1415689c6: sub edx, r8d
    rdx = t68;

    // 0x1415689c9: sub edx, ecx
    rdx = t69;

    // 0x1415689cb: mov r10d, edx
    r10 = t69;

    // 0x1415689ce: shl rdx, 0x1d
    rdx = t70;

    // 0x1415689d2: or rdi, rdx
    rdi = t71;

    // 0x1415689da: and r9d, edx
    r9 = t72;

    // 0x1415689dd: and r10d, edx
    r10 = t73;

    // 0x1415689e0: mov rbx, r11
    rbx = v4311;

    // 0x1415689e3: shr rbx, 0x3a
    rbx = t74;

    // 0x1415689ee: mov rax, r11
    rax = v4311;

    // 0x1415689f8: shr rax, 0x39
    rax = t75;

    // 0x141568a03: mov edx, eax
    rdx = t76;

    // 0x141568a05: and dl, 0x29
    rdx = t77;

    // 0x141568a0e: sete al
    rax = t78;

    // 0x141568a11: and r13b, al
    r13 = t79;

    // 0x141568a1c: setb al
    rax = t80;

    // 0x141568a1f: or al, r13b
    rax = t81;

    // 0x141568a22: add r8d, ecx
    r8 = t82;

    // 0x141568a25: neg r8d
    r8 = t83;

    // 0x141568a2f: sete sil
    rsi = t84;

    // 0x141568a33: and cl, sil
    rcx = t85;

    // 0x141568a39: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141568a44: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141568a56: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141568a62: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141568a8f: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141568a9e: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141568ab4: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3587;

    // 0x141568ab8: mov r9, qword ptr [rbp - 0x60]
    r9 = v3866;

    // 0x141568ac0: seta sil
    rsi = t86;

    // 0x141568ac4: or sil, cl
    rsi = t87;

    // 0x141568ac7: add sil, dl
    rsi = t88;

    // 0x141568aca: add al, bl
    rax = t89;

    // 0x141568acc: sub al, sil
    rax = t90;

    // 0x141568acf: add al, 0x34
    rax = t91;

    // 0x141568ad1: movzx eax, al
    rax = t92;

    // 0x141568ad4: shl rax, 0x3a
    rax = t93;

    // 0x141568ae2: and rdi, rcx
    rdi = t94;

    // 0x141568ae5: or rdi, rax
    rdi = t95;

    // 0x141568aec: sub rdi, r15
    rdi = t96;

    // 0x141568af9: add rcx, rdi
    rcx = t97;

    // 0x141568b09: mov rbx, qword ptr [rbp - 8]
    rbx = v2845;

    // 0x141568b11: add rax, rcx
    rax = v4941;

    // 0x141568b49: mov rax, qword ptr [rbp - 0x58]
    rax = v3928;

    // 0x141568b50: sub rax, rcx
    rax = v5006;

    // 0x141568b53: mov rsi, rax
    rsi = v5014;

    // 0x141568b67: add rdx, rcx
    rdx = v5034;

    // 0x141568b6a: mov r15, qword ptr [rbp - 0x18]
    r15 = v3356;

    // 0x141568b72: add rdx, rax
    rdx = v5042;

    // 0x141568bc3: mov r13, qword ptr [rbp - 0x30]
    r13 = v3258;

    // 0x141568bc7: imul rdx, r13
    rdx = v5103;

    // 0x141568be2: add rax, rsi
    rax = v5162;

    // 0x141568bf6: xor r11, rax
    r11 = t98;

    // 0x141568bf9: imul r11, rax
    r11 = t99;

    // 0x141568bfd: mov rcx, r11
    rcx = v5202;

    // 0x141568c00: shr rcx, 0x3c
    rcx = t100;

    // 0x141568c04: mov rsi, r11
    rsi = v5202;

    // 0x141568c07: shr rsi, 0x20
    rsi = t101;

    // 0x141568c0b: shr rsi, cl
    rsi = t102;

    // 0x141568c0e: xor rsi, r11
    rsi = t103;

    // 0x141568c11: imul rsi, rax
    rsi = t104;

    // 0x141568c15: xor rsi, qword ptr [rbp - 0x20]
    rsi = t105;

    // 0x141568c27: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2952;

    // 0x141568c2e: xor rdx, rax
    rdx = v5260;

    // 0x141568c35: mov rcx, rdx
    rcx = v5271;

    // 0x141568c3c: mov rdi, rdx
    rdi = v5271;

    // 0x141568c5b: add rax, rsi
    rax = t106;

    // 0x141568c5e: imul rax, qword ptr [rbp - 0x48]
    rax = t107;

    // 0x141568c72: sub rsi, rax
    rsi = t108;

    // 0x141568c80: add rsi, rax
    rsi = v5328;

    // 0x141568c83: sub rdi, rsi
    rdi = t109;

    // 0x141568c90: add rdx, rdi
    rdx = t110;

    // 0x141568c9d: mov rdi, r12
    rdi = v4830;

    // 0x141568ca0: xor rdi, r9
    rdi = v5394;

    // 0x141568ca7: mov rcx, rdi
    rcx = v5405;

    // 0x141568cae: mov rax, rdi
    rax = v5405;

    // 0x141568cc5: mov r11, r12
    r11 = v4830;

    // 0x141568cc8: xor r11, r10
    r11 = v5441;

    // 0x141568ccf: mov rcx, r11
    rcx = v5452;

    // 0x141568cd6: mov rdi, r11
    rdi = v5452;

    // 0x141568cf8: mov r10, r12
    r10 = v4830;

    // 0x141568cfb: xor r10, r9
    r10 = v5503;

    // 0x141568d02: mov rcx, r10
    rcx = v5514;

    // 0x141568d09: mov r11, r10
    r11 = v5514;

    // 0x141568d20: mov r8, rcx
    r8 = v5545;

    // 0x141568d45: mov rax, r13
    rax = v5138;

    // 0x141568d52: mov rax, r8
    rax = v5552;

    // 0x141568d65: mov r10, r12
    r10 = v4830;

    // 0x141568d68: xor r10, r9
    r10 = v5638;

    // 0x141568d6f: mov rcx, r10
    rcx = v5649;

    // 0x141568d76: mov r11, r10
    r11 = v5649;

    // 0x141568dad: mov r8, rcx
    r8 = v5729;

    // 0x141568dbe: mov r9, r12
    r9 = v4830;

    // 0x141568dc1: xor r9, rax
    r9 = v5749;

    // 0x141568dc8: mov rcx, r9
    rcx = v5760;

    // 0x141568dcf: mov r10, r9
    r10 = v5760;

    // 0x141568de3: add rdx, rsi
    rdx = v5368;

    // 0x141568de6: sub r10, rdx
    r10 = t111;

    // 0x141568df3: add rdi, r10
    rdi = t112;

    // 0x141568dfa: add rdi, rdx
    rdi = v5807;

    // 0x141568e1d: mov r11, r14
    r11 = v2796;

    // 0x141568e2e: sub r9, rdi
    r9 = t113;

    // 0x141568e3c: lea r15, [rdi + r9]
    r15 = v5837;

    // 0x141568e40: neg r15
    r15 = t114;

    // 0x141568e43: mov r8, qword ptr [rbp - 0x40]
    r8 = v4139;

    // 0x141568e47: imul rcx, r8
    rcx = t115;

    // 0x141568e4b: mov rax, rcx
    rax = v5925;

    // 0x141568e4e: shr rax, 0x3c
    rax = t116;

    // 0x141568e58: mov r10, rcx
    r10 = v5925;

    // 0x141568e5b: shr r10, 0x1e
    r10 = t117;

    // 0x141568e5f: add ecx, r12d
    rcx = t118;

    // 0x141568e6c: and ecx, ebx
    rcx = t119;

    // 0x141568e73: seta r14b
    r14 = t120;

    // 0x141568e77: add r10d, r14d
    r10 = t121;

    // 0x141568e7a: lea edx, [r10 + rsi]
    rdx = t121;

    // 0x141568e7e: and ebx, edx
    rbx = t122;

    // 0x141568e82: seta bl
    rbx = t123;

    // 0x141568e8c: sete sil
    rsi = t124;

    // 0x141568e90: and r14b, sil
    r14 = t125;

    // 0x141568e93: or r14b, bl
    r14 = t126;

    // 0x141568e96: add r14b, al
    r14 = t127;

    // 0x141568e9d: setne al
    rax = t128;

    // 0x141568ea0: lea esi, [rax + rdx]
    rsi = t129;

    // 0x141568ea9: sete r13b
    r13 = t130;

    // 0x141568ead: setne bl
    rbx = t131;

    // 0x141568ec7: add rsi, r8
    rsi = t132;

    // 0x141568eca: add rsi, r10
    rsi = t133;

    // 0x141568ecd: shl rdx, 0x1e
    rdx = t134;

    // 0x141568ed1: or rcx, rdx
    rcx = t135;

    // 0x141568ede: and rdx, rcx
    rdx = t136;

    // 0x141568ee1: and al, r13b
    rax = t137;

    // 0x141568ee4: or al, bl
    rax = t138;

    // 0x141568ee6: add al, r14b
    rax = t139;

    // 0x141568ee9: movzx ecx, r14b
    rcx = t140;

    // 0x141568eed: shl rcx, 0x3c
    rcx = t141;

    // 0x141568ef1: or rdx, rcx
    rdx = t142;

    // 0x141568ef4: dec al
    rax = t143;

    // 0x141568ef6: and al, 8
    rax = t144;

    // 0x141568ef8: shr al, 3
    rax = t145;

    // 0x141568efb: shr rsi, 0x3f
    rsi = t146;

    // 0x141568eff: mov r14d, esi
    r14 = t147;

    // 0x141568f02: and r14b, al
    r14 = t148;

    // 0x141568f0f: mov rbx, rdx
    rbx = v6174;

    // 0x141568f12: xor rbx, r11
    rbx = t149;

    // 0x141568f15: imul rbx, r11
    rbx = t150;

    // 0x141568f19: mov rcx, rbx
    rcx = v6230;

    // 0x141568f1c: shr rcx, 0x3c
    rcx = t151;

    // 0x141568f20: mov r10, rbx
    r10 = v6230;

    // 0x141568f23: shr r10, 0x20
    r10 = t152;

    // 0x141568f27: shr r10, cl
    r10 = t153;

    // 0x141568f2a: xor r14b, al
    r14 = t154;

    // 0x141568f2d: xor r10, rbx
    r10 = t155;

    // 0x141568f30: imul r10, r11
    r10 = t156;

    // 0x141568f3e: mov rbx, rdx
    rbx = v6174;

    // 0x141568f41: xor rbx, r11
    rbx = t157;

    // 0x141568f44: imul rbx, r11
    rbx = t158;

    // 0x141568f48: mov rcx, rbx
    rcx = v6288;

    // 0x141568f4b: shr rcx, 0x3c
    rcx = t159;

    // 0x141568f4f: mov rax, rbx
    rax = v6288;

    // 0x141568f52: shr rax, 0x20
    rax = t160;

    // 0x141568f56: shr rax, cl
    rax = t161;

    // 0x141568f59: xor rax, rbx
    rax = t162;

    // 0x141568f5c: imul rax, r11
    rax = t163;

    // 0x141568f60: xor r10, rax
    r10 = t164;

    // 0x141568f6d: xor rbx, r10
    rbx = t165;

    // 0x141568f7a: mov r11, rdx
    r11 = v6174;

    // 0x141568f7d: xor r11, r10
    r11 = t166;

    // 0x141568f80: imul r11, r10
    r11 = t167;

    // 0x141568f84: mov rcx, r11
    rcx = v6355;

    // 0x141568f87: shr rcx, 0x3c
    rcx = t168;

    // 0x141568f8b: mov r13, r11
    r13 = v6355;

    // 0x141568f8e: shr r13, 0x20
    r13 = t169;

    // 0x141568f92: shr r13, cl
    r13 = t170;

    // 0x141568f95: xor r13, r11
    r13 = t171;

    // 0x141568f98: imul r13, r10
    r13 = t172;

    // 0x141568f9c: xor r13, rax
    r13 = t173;

    // 0x141568fa9: xor r10, r13
    r10 = t174;

    // 0x141568fb6: xor rdx, r11
    rdx = t175;

    // 0x141568fb9: imul rdx, r11
    rdx = t176;

    // 0x141568fbd: mov rcx, rdx
    rcx = v6420;

    // 0x141568fc0: shr rcx, 0x3c
    rcx = t177;

    // 0x141568fc4: mov r13, rdx
    r13 = v6420;

    // 0x141568fc7: shr r13, 0x20
    r13 = t178;

    // 0x141568fcb: shr r13, cl
    r13 = t179;

    // 0x141568fce: or r10, rbx
    r10 = t180;

    // 0x141568fd1: xor r13, rdx
    r13 = t181;

    // 0x141568fd4: imul r13, r11
    r13 = t182;

    // 0x141568fd8: xor r13, rax
    r13 = t183;

    // 0x141568fe5: xor rax, r13
    rax = t184;

    // 0x141568fe8: or rax, r10
    rax = t185;

    // 0x141568feb: setne al
    rax = t186;

    // 0x141568ff8: mov rbx, r12
    rbx = v4830;

    // 0x141568ffb: xor rbx, r10
    rbx = v6492;

    // 0x141569002: mov rcx, rbx
    rcx = v6503;

    // 0x141569009: mov rdx, rbx
    rdx = v6503;

    // 0x14156901d: mov r8, r12
    r8 = v4830;

    // 0x141569020: xor r8, r11
    r8 = v6532;

    // 0x141569027: mov rcx, r8
    rcx = v6543;

    // 0x14156902e: mov r13, r8
    r13 = v6543;

    // 0x141569060: mov r11, r12
    r11 = v4830;

    // 0x141569063: xor r11, r8
    r11 = v6610;

    // 0x14156906a: mov rcx, r11
    rcx = v6621;

    // 0x141569071: mov rbx, r11
    rbx = v6621;

    // 0x141569092: not r14b
    r14 = t187;

    // 0x141569095: and al, r14b
    rax = t188;

    // 0x141569098: and sil, al
    rsi = t189;

    // 0x1415690a8: add rax, r15
    rax = t190;

    // 0x1415690ab: add rax, 0xf81
    rax = t191;

    // 0x1415690b1: movzx esi, sil
    rsi = t192;

    // 0x1415690b5: mov r11, qword ptr [rbp - 0x18]
    r11 = v3356;

    // 0x1415690c0: mov r15, rsi
    r15 = v6724;

    // 0x1415690d3: mov r8, r12
    r8 = v4830;

    // 0x1415690d6: xor r8, rsi
    r8 = v6746;

    // 0x1415690dd: mov rcx, r8
    rcx = v6757;

    // 0x1415690e4: mov r10, r8
    r10 = v6757;

    // 0x1415690f8: mov r14, qword ptr [rbp - 0x38]
    r14 = v3983;

    // 0x1415690fc: mov r13, qword ptr [rbp - 0x88]
    r13 = v2952;

    // 0x14156913b: mov r8, r12
    r8 = v4830;

    // 0x14156913e: xor r8, rsi
    r8 = v6851;

    // 0x141569145: mov rcx, r8
    rcx = v6862;

    // 0x14156914c: mov r11, r8
    r11 = v6862;

    // 0x141569167: mov rcx, r11
    rcx = v6902;

    // 0x14156916a: sub rcx, rdi
    rcx = t193;

    // 0x14156916d: sub rcx, r9
    rcx = v6922;

    // 0x141569170: sub rcx, rax
    rcx = v6930;

    // 0x14156917d: add rdx, rcx
    rdx = t194;

    // 0x141569180: add rdi, qword ptr [rbp - 0xa8]
    rdi = t195;

    // 0x141569187: add rdi, r9
    rdi = v6956;

    // 0x14156918a: add rdi, rax
    rdi = v6964;

    // 0x141569197: add rax, rdi
    rax = t196;

    // 0x14156919e: add rax, rdx
    rax = v6982;

    // 0x1415691c0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4724;

    // 0x1415691c7: mov r14, qword ptr [rbp - 0x28]
    r14 = v5351;

    // 0x1415691cb: mov rcx, r14
    rcx = v7042;

    // 0x1415691d2: mov rdx, rax
    rdx = v7024;

    // 0x1415691d8: add rsi, rcx
    rsi = v7032;

    // 0x1415691db: sub rdx, rcx
    rdx = v7052;

    // 0x1415691de: mov r9, qword ptr [rbp - 0x30]
    r9 = v5605;

    // 0x1415691e6: add rcx, rdx
    rcx = v7078;

    // 0x1415691e9: sub r12, rcx
    r12 = v7034;

    // 0x1415691ec: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4711;

    // 0x1415691f0: sub rdi, rsi
    rdi = t197;

    // 0x1415691f3: lea rcx, [rsi + rdx]
    rcx = v7060;

    // 0x1415691f7: sub rdi, rdx
    rdi = v7100;

    // 0x1415691fa: mov rsi, qword ptr [rbp - 8]
    rsi = v5729;

    // 0x141569202: add rcx, r12
    rcx = v7108;

    // 0x141569205: sub rdi, r12
    rdi = v7110;

    // 0x141569208: mov rbx, r13
    rbx = v6844;

    // 0x14156920f: mov r11, qword ptr [rbp - 0x20]
    r11 = v5896;

    // 0x141569213: or rbx, r11
    rbx = v7153;

    // 0x14156921d: mov r10, r15
    r10 = v6735;

    // 0x141569220: or r10, rbx
    r10 = v7155;

    // 0x14156922b: add rdi, rcx
    rdi = v7124;

    // 0x141569232: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4737;

    // 0x141569239: mov rbx, rdi
    rbx = v7216;

    // 0x14156923c: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3556;

    // 0x141569243: sub rbx, rdx
    rbx = t198;

    // 0x141569246: mov rcx, r14
    rcx = v7042;

    // 0x14156924d: sub rax, rdx
    rax = t199;

    // 0x141569250: sub rax, rcx
    rax = v7236;

    // 0x141569257: add rax, rcx
    rax = v7232;

    // 0x14156925a: add rdx, rax
    rdx = v7220;

    // 0x14156925d: sub rbx, rax
    rbx = v7222;

    // 0x141569264: mov r12, rsi
    r12 = v7118;

    // 0x141569267: add rdx, rbx
    rdx = v7264;

    // 0x14156926a: add rbx, rax
    rbx = v7256;

    // 0x141569274: add rbx, rdx
    rbx = v7286;

    // 0x141569281: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2792;

    // 0x141569296: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3697;

    // 0x1415692b0: imul rax, rdi
    rax = t200;

    // 0x1415692b4: lea rsi, [rcx + rdi]
    rsi = t201;

    // 0x1415692b8: imul r10, qword ptr [rbp - 0x48]
    r10 = t202;

    // 0x1415692bd: or r11, r14
    r11 = v7042;

    // 0x1415692c0: or r11, r9
    r11 = v7076;

    // 0x1415692c3: or r11, r12
    r11 = v7284;

    // 0x1415692c6: sub rsi, rdx
    rsi = t203;

    // 0x1415692c9: sub rsi, r10
    rsi = t204;

    // 0x1415692d0: add rax, rcx
    rax = t205;

    // 0x1415692d3: sub rax, rdx
    rax = t206;

    // 0x1415692d6: sub rax, r10
    rax = t207;

    // 0x1415692d9: add r10, qword ptr [rbp - 0x68]
    r10 = t208;

    // 0x1415692dd: sub rax, rsi
    rax = v7434;

    // 0x1415692e0: add r10, rsi
    r10 = v7442;

    // 0x1415692e3: mov rcx, r15
    rcx = v6735;

    // 0x1415692e6: mov r12, r15
    r12 = v6735;

    // 0x1415692e9: or rcx, r13
    rcx = v6844;

    // 0x1415692f4: add r10, rax
    r10 = v7458;

    // 0x141569300: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4311;

    // 0x141569307: mov ecx, edx
    rcx = t209;

    // 0x141569309: and ecx, eax
    rcx = t210;

    // 0x14156930b: add ecx, ecx
    rcx = t211;

    // 0x14156930d: add eax, edx
    rax = t212;

    // 0x141569314: and eax, esi
    rax = t213;

    // 0x141569316: neg ecx
    rcx = t214;

    // 0x141569318: lea r10d, [rdx + rcx]
    r10 = t215;

    // 0x14156931c: add r10d, 0x740a150
    r10 = t216;

    // 0x141569323: and r10d, esi
    r10 = t217;

    // 0x141569326: mov r9, qword ptr [rbp - 0x120]
    r9 = v4435;

    // 0x14156932d: and r9d, 0x125d0932
    r9 = t218;

    // 0x14156933a: seta r8b
    r8 = t219;

    // 0x141569344: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4395;

    // 0x14156934b: adc ecx, 0x92e8499
    rcx = t220;

    // 0x141569351: mov eax, ecx
    rax = t220;

    // 0x141569353: mov rdi, rcx
    rdi = v7621;

    // 0x141569356: sub eax, r9d
    rax = t221;

    // 0x141569359: sub eax, r8d
    rax = t222;

    // 0x14156935c: mov ecx, eax
    rcx = t222;

    // 0x14156935e: shl rax, 0x1d
    rax = t223;

    // 0x141569362: or r10, rax
    r10 = t224;

    // 0x141569365: and ecx, esi
    rcx = t225;

    // 0x141569367: and edi, esi
    rdi = t226;

    // 0x141569369: mov r11, qword ptr [rbp - 0x110]
    r11 = v4593;

    // 0x141569370: and r11b, 0x12
    r11 = t227;

    // 0x141569376: seta al
    rax = t228;

    // 0x141569383: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4120;

    // 0x14156938a: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4945;

    // 0x141569395: mov rcx, r9
    rcx = v7586;

    // 0x141569398: or ecx, r8d
    rcx = t229;

    // 0x14156939b: neg ecx
    rcx = t230;

    // 0x1415693a3: sete cl
    rcx = t231;

    // 0x1415693a6: and r8b, cl
    r8 = t232;

    // 0x1415693a9: or r8b, al
    r8 = t233;

    // 0x1415693ac: or r8b, r11b
    r8 = t234;

    // 0x1415693b5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4562;

    // 0x1415693bc: adc cl, 0
    rcx = t235;

    // 0x1415693c9: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5056;

    // 0x1415693d0: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5174;

    // 0x1415693db: sub cl, r8b
    rcx = t236;

    // 0x1415693e8: and r10, rax
    r10 = t237;

    // 0x1415693eb: add cl, 9
    rcx = t238;

    // 0x1415693ee: movzx eax, cl
    rax = t239;

    // 0x1415693f1: shl rax, 0x3a
    rax = t240;

    // 0x1415693f5: or r10, rax
    r10 = t241;

    // 0x1415693f8: mov rax, qword ptr [rbp - 0x98]
    rax = v3241;

    // 0x1415693ff: or rax, qword ptr [rbp - 0x90]
    rax = v2815;

    // 0x141569406: or rax, qword ptr [rbp - 0x1b0]
    rax = v7848;

    // 0x14156940d: or rax, qword ptr [rbp - 0x1b8]
    rax = v7855;

    // 0x141569414: mov r11, qword ptr [rbp - 8]
    r11 = v5729;

    // 0x141569418: or rax, r11
    rax = v7862;

    // 0x14156941b: or rax, qword ptr [rbp - 0xb8]
    rax = v7871;

    // 0x141569422: sub rdx, r10
    rdx = t242;

    // 0x14156942c: or rax, r12
    rax = v7878;

    // 0x14156942f: imul rax, rdx
    rax = v7885;

    // 0x141569455: mov rax, r14
    rax = v7042;

    // 0x141569458: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4207;

    // 0x141569463: mov r9, qword ptr [rbp - 0x148]
    r9 = v4182;

    // 0x14156946a: sub r9, rax
    r9 = v7953;

    // 0x14156946d: mov rcx, r9
    rcx = v7955;

    // 0x141569470: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4139;

    // 0x141569474: sub rcx, rsi
    rcx = t243;

    // 0x141569477: add r8, rcx
    r8 = t244;

    // 0x141569484: mov r14, qword ptr [rbp - 0x150]
    r14 = v4165;

    // 0x14156948b: imul r14, r13
    r14 = t245;

    // 0x14156948f: add r14, rsi
    r14 = t246;

    // 0x141569492: mov r15, qword ptr [rbp - 0x30]
    r15 = v5605;

    // 0x14156949a: add rax, r8
    rax = v8001;

    // 0x14156949d: add r14, rax
    r14 = v7991;

    // 0x1415694a0: sub rdi, rax
    rdi = v7947;

    // 0x1415694b1: mov rcx, rsi
    rcx = v7965;

    // 0x1415694b4: imul rcx, rax
    rcx = t247;

    // 0x1415694b8: add rcx, r9
    rcx = t248;

    // 0x1415694bb: sub rcx, r8
    rcx = v8041;

    // 0x1415694be: sub rcx, rdi
    rcx = v8049;

    // 0x1415694c1: add rax, rcx
    rax = t249;

    // 0x1415694c4: inc rax
    rax = t250;

    // 0x1415694c7: mov rcx, rsi
    rcx = v7965;

    // 0x1415694ca: imul rcx, r13
    rcx = t251;

    // 0x1415694ce: add rcx, r9
    rcx = t252;

    // 0x1415694d1: sub rcx, r8
    rcx = v8086;

    // 0x1415694d4: add r14, rdi
    r14 = v8013;

    // 0x1415694d7: sub rcx, rdi
    rcx = v8094;

    // 0x1415694da: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5896;

    // 0x1415694e2: add r14, rax
    r14 = v8102;

    // 0x1415694e5: sub rcx, rax
    rcx = v8110;

    // 0x1415694e8: lea rax, [rcx + r13]
    rax = t253;

    // 0x1415694ec: inc rax
    rax = t254;

    // 0x1415694f3: add r14, rax
    r14 = v8124;

    // 0x1415694f6: sub rcx, rax
    rcx = v8132;

    // 0x1415694fe: add rcx, r14
    rcx = v8153;

    // 0x141569505: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3763;

    // 0x14156950c: mov rax, rcx
    rax = v8192;

    // 0x14156950f: imul rax, qword ptr [rbp - 0x48]
    rax = t255;

    // 0x14156951e: imul r8, rax
    r8 = t256;

    // 0x14156952c: imul r13, rax
    r13 = t257;

    // 0x141569530: add r8, rcx
    r8 = t258;

    // 0x141569533: sub r13, rcx
    r13 = t259;

    // 0x141569536: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4893;

    // 0x14156953a: add rdx, r13
    rdx = t260;

    // 0x14156953d: mov r9, rdx
    r9 = v8230;

    // 0x14156954f: mov r12, qword ptr [rbp - 0x78]
    r12 = v2796;

    // 0x141569556: add rax, r13
    rax = t261;

    // 0x141569559: sub rax, r9
    rax = v8255;

    // 0x141569566: add rcx, rax
    rcx = t262;

    // 0x141569571: add r8, rax
    r8 = v8212;

    // 0x141569574: sub rdx, rax
    rdx = v8230;

    // 0x141569581: mov r11, qword ptr [rbp - 0x88]
    r11 = v2952;

    // 0x14156958c: add rax, r13
    rax = v8220;

    // 0x14156959d: add r14, r13
    r14 = v8220;

    // 0x1415695a0: sub rax, r9
    rax = v8311;

    // 0x1415695a3: sub r14, r9
    r14 = v8325;

    // 0x1415695a6: sub rax, rcx
    rax = v8333;

    // 0x1415695a9: sub r14, rcx
    r14 = v8341;

    // 0x1415695ac: mov rcx, rdx
    rcx = v8295;

    // 0x1415695b4: add r8, rcx
    r8 = v8287;

    // 0x1415695b7: sub rax, rcx
    rax = v8349;

    // 0x1415695ba: sub r14, rcx
    r14 = v8357;

    // 0x1415695c1: add r8, rax
    r8 = v8371;

    // 0x1415695c4: sub r14, rax
    r14 = v8387;

    // 0x1415695cc: add r14, r8
    r14 = v8399;

    // 0x1415695d9: mov rax, qword ptr [rbp - 0x158]
    rax = v4763;

    // 0x1415695e4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7175;

    // 0x1415695ec: add r8, rax
    r8 = v8429;

    // 0x1415695f9: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4776;

    // 0x141569608: add rax, rcx
    rax = v8451;

    // 0x14156960b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5705;

    // 0x141569619: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7911;

    // 0x141569620: add rsi, r10
    rsi = t263;

    // 0x141569623: mov r13, qword ptr [rbp - 0x168]
    r13 = v4789;

    // 0x14156962a: sub r13, r11
    r13 = v8488;

    // 0x14156962d: mov rcx, r12
    rcx = v8246;

    // 0x141569632: mov r9, qword ptr [rbp - 0x90]
    r9 = v2815;

    // 0x141569649: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x141569650: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6994;

    // 0x141569658: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7197;

    // 0x141569666: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7492;

    // 0x141569677: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8173;

    // 0x1415696a6: or rax, rdi
    rax = v8654;

    // 0x1415696a9: imul rax, r13
    rax = v8490;

    // 0x1415696ad: add rax, r11
    rax = v8668;

    // 0x1415696c2: imul rcx, qword ptr [rbp - 0x198]
    rcx = t264;

    // 0x1415696ca: add rcx, qword ptr [rbp - 0x1a0]
    rcx = t265;

    // 0x1415696d1: mov r8, qword ptr [rbp - 0x190]
    r8 = v4281;

    // 0x1415696d8: mov rdx, r8
    rdx = v8705;

    // 0x1415696db: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5351;

    // 0x1415696e3: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v4260;

    // 0x1415696ea: add r10, r9
    r10 = t266;

    // 0x1415696ed: sub r10, rdx
    r10 = v8717;

    // 0x1415696f8: add rcx, rax
    rcx = v8697;

    // 0x1415696fb: sub r8, rax
    r8 = v8705;

    // 0x141569708: mov r11, qword ptr [rbp - 0x178]
    r11 = v4802;

    // 0x14156970f: imul rax, r11
    rax = t267;

    // 0x14156971d: imul rdi, r11
    rdi = t268;

    // 0x141569721: add rax, r9
    rax = t269;

    // 0x141569724: add rdi, r9
    rdi = t270;

    // 0x141569727: sub rax, rdx
    rax = v8769;

    // 0x14156972a: sub rdi, rdx
    rdi = v8777;

    // 0x14156972d: sub rax, r10
    rax = v8785;

    // 0x141569730: sub rdi, r10
    rdi = v8793;

    // 0x141569733: mov rdx, r8
    rdx = v8747;

    // 0x141569736: mov r10, qword ptr [rbp - 8]
    r10 = v5729;

    // 0x14156973e: add rcx, rdx
    rcx = v8739;

    // 0x141569741: sub rax, rdx
    rax = v8801;

    // 0x141569744: sub rdi, rdx
    rdi = v8809;

    // 0x141569747: mov r8, qword ptr [rbp - 0x20]
    r8 = v5896;

    // 0x14156974f: add rcx, rax
    rcx = v8825;

    // 0x141569752: sub rdi, rax
    rdi = v8841;

    // 0x141569755: mov r11, qword ptr [rbp - 0x10]
    r11 = v7470;

    // 0x14156975d: add rdi, rcx
    rdi = v8855;

    // 0x141569772: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5242;

    // 0x141569776: sub rax, rcx
    rax = t271;

    // 0x14156977d: add rax, rcx
    rax = v8898;

    // 0x14156978a: sub rcx, rax
    rcx = t272;

    // 0x141569795: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6902;

    // 0x14156979c: sub rdx, rax
    rdx = t273;

    // 0x14156979f: sub rdx, rcx
    rdx = v8936;

    // 0x1415697a2: mov rsi, rdx
    rsi = v8944;

    // 0x1415697af: add rdx, rsi
    rdx = t274;

    // 0x1415697b7: add rax, qword ptr [rbp - 0xa8]
    rax = t275;

    // 0x1415697be: add rax, rcx
    rax = v8968;

    // 0x1415697cb: add rcx, rax
    rcx = t276;

    // 0x1415697ce: add rcx, rdx
    rcx = v8986;

    // 0x1415697d9: mov r9, qword ptr [rbp - 0x48]
    r9 = v3784;

    // 0x1415697dd: mov rax, r9
    rax = v9013;

    // 0x1415697ea: imul r9, rcx
    r9 = t277;

    // 0x1415697f8: lea rdx, [r9 + rcx]
    rdx = t278;

    // 0x141569800: sub r9, rdx
    r9 = v9019;

    // 0x14156980d: add rsi, r9
    rsi = t279;

    // 0x141569814: sub r9, rsi
    r9 = v9031;

    // 0x141569817: add rcx, r9
    rcx = t280;

    // 0x14156981e: sub r9, rcx
    r9 = v9053;

    // 0x14156982b: add rdi, r9
    rdi = t281;

    // 0x14156983c: imul rax, r8
    rax = t282;

    // 0x141569840: sub r9, rdi
    r9 = v9073;

    // 0x141569843: add r9, r8
    r9 = t283;

    // 0x14156984a: add rax, qword ptr [rbp - 0x180]
    rax = t284;

    // 0x141569851: add rax, rdx
    rax = v9121;

    // 0x141569854: add rax, rsi
    rax = v9129;

    // 0x141569857: add rax, rcx
    rax = v9137;

    // 0x14156985a: add rax, rdi
    rax = v9145;

    // 0x14156985d: add rax, r9
    rax = v9153;

    // 0x14156986a: add rcx, rax
    rcx = t285;

    // 0x14156986d: add rcx, qword ptr [rbp - 0x18]
    rcx = t286;

    // 0x141569878: pop rbp
    rbp = v2057;

    // 0x1403a5a1f: mov rsp, r12
    rsp = v8534;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8549;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7314;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8573;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8480;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8597;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8419;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8441;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8461;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8672;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8877;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9269;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9213;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9213;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9343;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9343;

    // 0x1401b08b4: xor rbx, rdi
    rbx = 0x31d37f35acaf3399;

    // 0x1401b08d2: xor rcx, rax
    rcx = 0x6aa9a20323bdbbc3;

    // 0x1401b08ed: xor r8, rax
    r8 = 0x453db8ec7158ddc6;

    // 0x1401b08fa: imul rax, rbx
    rax = 0xa9e7feb8f7faacba;

    // 0x1401b0905: sub r9, rax
    r9 = 0xe588459fae122e78;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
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
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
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
    *(uint8_t*)0x7fff001fee97 = t301;
    *(uint8_t*)0x7fff001fee96 = t302;
    *(uint8_t*)0x7fff001fee95 = t303;
    *(uint8_t*)0x7fff001fee94 = t304;
    *(uint8_t*)0x7fff001fee93 = t305;
    *(uint8_t*)0x7fff001fee92 = t306;
    *(uint8_t*)0x7fff001fee91 = t307;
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
    *(uint8_t*)0x7fff001feecf = t308;
    *(uint8_t*)0x7fff001feece = t309;
    *(uint8_t*)0x7fff001feecd = t310;
    *(uint8_t*)0x7fff001feecc = t311;
    *(uint8_t*)0x7fff001feecb = t312;
    *(uint8_t*)0x7fff001feeca = t313;
    *(uint8_t*)0x7fff001feec9 = t314;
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
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001fef2f = t322;
    *(uint8_t*)0x7fff001fef2e = t323;
    *(uint8_t*)0x7fff001fef2d = t324;
    *(uint8_t*)0x7fff001fef2c = t325;
    *(uint8_t*)0x7fff001fef2b = t326;
    *(uint8_t*)0x7fff001fef2a = t327;
    *(uint8_t*)0x7fff001fef29 = t328;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t329;
    *(uint8_t*)0x7fff001fef3e = t330;
    *(uint8_t*)0x7fff001fef3d = t331;
    *(uint8_t*)0x7fff001fef3c = t332;
    *(uint8_t*)0x7fff001fef3b = t333;
    *(uint8_t*)0x7fff001fef3a = t334;
    *(uint8_t*)0x7fff001fef39 = t335;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t336;
    *(uint8_t*)0x7fff001fef46 = t337;
    *(uint8_t*)0x7fff001fef45 = t338;
    *(uint8_t*)0x7fff001fef44 = t339;
    *(uint8_t*)0x7fff001fef43 = t340;
    *(uint8_t*)0x7fff001fef42 = t341;
    *(uint8_t*)0x7fff001fef41 = t342;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t343;
    *(uint8_t*)0x7fff001fef66 = t344;
    *(uint8_t*)0x7fff001fef65 = t345;
    *(uint8_t*)0x7fff001fef64 = t346;
    *(uint8_t*)0x7fff001fef63 = t347;
    *(uint8_t*)0x7fff001fef62 = t348;
    *(uint8_t*)0x7fff001fef61 = t349;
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
    *(uint8_t*)0x7fff001fef97 = t350;
    *(uint8_t*)0x7fff001fef96 = t351;
    *(uint8_t*)0x7fff001fef95 = t352;
    *(uint8_t*)0x7fff001fef94 = t353;
    *(uint8_t*)0x7fff001fef93 = t354;
    *(uint8_t*)0x7fff001fef92 = t355;
    *(uint8_t*)0x7fff001fef91 = t356;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t357;
    *(uint8_t*)0x7fff001fef9e = t358;
    *(uint8_t*)0x7fff001fef9d = t359;
    *(uint8_t*)0x7fff001fef9c = t360;
    *(uint8_t*)0x7fff001fef9b = t361;
    *(uint8_t*)0x7fff001fef9a = t362;
    *(uint8_t*)0x7fff001fef99 = t363;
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
    *(uint8_t*)0x7fff001fefb7 = t364;
    *(uint8_t*)0x7fff001fefb6 = t365;
    *(uint8_t*)0x7fff001fefb5 = t366;
    *(uint8_t*)0x7fff001fefb4 = t367;
    *(uint8_t*)0x7fff001fefb3 = t368;
    *(uint8_t*)0x7fff001fefb2 = t369;
    *(uint8_t*)0x7fff001fefb1 = t370;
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

    // 0x14044a4c9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b86722: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b86733: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14156843c: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14156846b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe04a37fbb2c152ef;

    // 0x141568471: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2815;

    // 0x141568484: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe04a37fbb2c152f0;

    // 0x14156848d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2845;

    // 0x14156852e: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3028;

    // 0x141568542: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2952;

    // 0x14156856b: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2990;

    // 0x141568581: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3137;

    // 0x1415685cb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415685d2: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3241;

    // 0x1415685e6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3258;

    // 0x1415685f7: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x141568625: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x802e8c4090bd12de;

    // 0x1415686cd: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t371;
    *(uint8_t*)0x7fff001fee16 = t372;
    *(uint8_t*)0x7fff001fee15 = t373;
    *(uint8_t*)0x7fff001fee14 = t374;
    *(uint8_t*)0x7fff001fee13 = t375;
    *(uint8_t*)0x7fff001fee12 = t376;
    *(uint8_t*)0x7fff001fee11 = t377;
    *(uint64_t*)0x7fff001fee10 = v3447;

    // 0x1415686e3: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t378;
    *(uint8_t*)0x7fff001fed06 = t379;
    *(uint8_t*)0x7fff001fed05 = t380;
    *(uint8_t*)0x7fff001fed04 = t381;
    *(uint8_t*)0x7fff001fed03 = t382;
    *(uint8_t*)0x7fff001fed02 = t383;
    *(uint8_t*)0x7fff001fed01 = t384;
    *(uint64_t*)0x7fff001fed00 = v3556;

    // 0x1415686fb: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3587;

    // 0x141568745: cmp r10, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x141568759: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x63;
    *(uint8_t*)0x7fff001fecfe = 0x4f;
    *(uint8_t*)0x7fff001fecfd = 0xe9;
    *(uint8_t*)0x7fff001fecfc = 0xf6;
    *(uint8_t*)0x7fff001fecfb = 0x8d;
    *(uint8_t*)0x7fff001fecfa = 0x48;
    *(uint8_t*)0x7fff001fecf9 = 0x61;
    *(uint64_t*)0x7fff001fecf8 = v3697;

    // 0x141568773: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3725;

    // 0x141568785: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint64_t*)0x7fff001feca8 = v3763;

    // 0x14156878c: and r15d, r9d
    *(bytes<0>*)<sym> = t386;

    // 0x1415687de: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3866;

    // 0x14156880f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3356;

    // 0x141568820: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3928;

    // 0x141568834: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3983;

    // 0x1415688a1: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xc3;
    *(uint8_t*)0x7fff001fed0e = 0x50;
    *(uint8_t*)0x7fff001fed0d = 0x13;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xdb;
    *(uint8_t*)0x7fff001fed0a = 0xc0;
    *(uint8_t*)0x7fff001fed09 = 0x8b;
    *(uint64_t*)0x7fff001fed08 = v4120;

    // 0x1415688b0: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t387;
    *(uint8_t*)0x7fff001fedf6 = t388;
    *(uint8_t*)0x7fff001fedf5 = t389;
    *(uint8_t*)0x7fff001fedf4 = t390;
    *(uint8_t*)0x7fff001fedf3 = t391;
    *(uint8_t*)0x7fff001fedf2 = t392;
    *(uint8_t*)0x7fff001fedf1 = t393;
    *(uint64_t*)0x7fff001fedf0 = v4139;

    // 0x1415688b4: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t394;
    *(uint8_t*)0x7fff001fedee = t395;
    *(uint8_t*)0x7fff001feded = t396;
    *(uint8_t*)0x7fff001fedec = t397;
    *(uint8_t*)0x7fff001fedeb = t398;
    *(uint8_t*)0x7fff001fedea = t399;
    *(uint8_t*)0x7fff001fede9 = t400;
    *(uint64_t*)0x7fff001fede8 = v3784;

    // 0x1415688bf: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t401;
    *(uint8_t*)0x7fff001fece6 = t402;
    *(uint8_t*)0x7fff001fece5 = t403;
    *(uint8_t*)0x7fff001fece4 = t404;
    *(uint8_t*)0x7fff001fece3 = t405;
    *(uint8_t*)0x7fff001fece2 = t406;
    *(uint8_t*)0x7fff001fece1 = t407;
    *(uint64_t*)0x7fff001fece0 = v4165;

    // 0x1415688d4: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t408;
    *(uint8_t*)0x7fff001fecee = t409;
    *(uint8_t*)0x7fff001feced = t410;
    *(uint8_t*)0x7fff001fecec = t411;
    *(uint8_t*)0x7fff001feceb = t412;
    *(uint8_t*)0x7fff001fecea = t413;
    *(uint8_t*)0x7fff001fece9 = t414;
    *(uint64_t*)0x7fff001fece8 = v4182;

    // 0x1415688e9: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t415;
    *(uint8_t*)0x7fff001fecf6 = t416;
    *(uint8_t*)0x7fff001fecf5 = t417;
    *(uint8_t*)0x7fff001fecf4 = t418;
    *(uint8_t*)0x7fff001fecf3 = t419;
    *(uint8_t*)0x7fff001fecf2 = t420;
    *(uint8_t*)0x7fff001fecf1 = t421;
    *(uint64_t*)0x7fff001fecf0 = v4207;

    // 0x1415688f0: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0xa6;
    *(uint64_t*)0x7fff001fec90 = v3862;

    // 0x1415688fe: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t422;
    *(uint8_t*)0x7fff001fec9e = t423;
    *(uint8_t*)0x7fff001fec9d = t424;
    *(uint8_t*)0x7fff001fec9c = t425;
    *(uint8_t*)0x7fff001fec9b = t426;
    *(uint8_t*)0x7fff001fec9a = t427;
    *(uint8_t*)0x7fff001fec99 = t428;
    *(uint64_t*)0x7fff001fec98 = v4239;

    // 0x141568916: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t429;
    *(uint8_t*)0x7fff001fec8e = t430;
    *(uint8_t*)0x7fff001fec8d = t431;
    *(uint8_t*)0x7fff001fec8c = t432;
    *(uint8_t*)0x7fff001fec8b = t433;
    *(uint8_t*)0x7fff001fec8a = t434;
    *(uint8_t*)0x7fff001fec89 = t435;
    *(uint64_t*)0x7fff001fec88 = v4260;

    // 0x141568928: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t436;
    *(uint8_t*)0x7fff001feca6 = t437;
    *(uint8_t*)0x7fff001feca5 = t438;
    *(uint8_t*)0x7fff001feca4 = t439;
    *(uint8_t*)0x7fff001feca3 = t440;
    *(uint8_t*)0x7fff001feca2 = t441;
    *(uint8_t*)0x7fff001feca1 = t442;
    *(uint64_t*)0x7fff001feca0 = v4281;

    // 0x141568944: mov eax, r11d
    *(bytes<0>*)<sym> = t443;

    // 0x141568947: and eax, esi
    *(bytes<0>*)<sym> = t444;

    // 0x141568949: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = t445;
    *(uint8_t*)0x7fff001fed96 = t446;
    *(uint8_t*)0x7fff001fed95 = t447;
    *(uint8_t*)0x7fff001fed94 = t448;
    *(uint32_t*)0x7fff001fed94 = v4316;

    // 0x14156894f: mov eax, r11d
    *(bytes<0>*)<sym> = t443;

    // 0x141568952: and eax, 0x7597c51
    *(bytes<0>*)<sym> = t449;

    // 0x141568957: add eax, eax
    *(bytes<0>*)<sym> = t450;

    // 0x14156895e: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t451;

    // 0x141568962: and edx, esi
    *(bytes<0>*)<sym> = t452;

    // 0x141568964: neg eax
    *(bytes<0>*)<sym> = t453;

    // 0x141568966: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t454;

    // 0x14156896a: add edi, 0x17597c51
    *(bytes<0>*)<sym> = t455;

    // 0x141568970: and edi, esi
    *(bytes<0>*)<sym> = t456;

    // 0x141568979: mov eax, r8d
    *(bytes<0>*)<sym> = t457;

    // 0x14156897f: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t458;
    *(uint8_t*)0x7fff001fed1e = t459;
    *(uint8_t*)0x7fff001fed1d = t460;
    *(uint8_t*)0x7fff001fed1c = t461;
    *(uint8_t*)0x7fff001fed1b = t462;
    *(uint8_t*)0x7fff001fed1a = t463;
    *(uint8_t*)0x7fff001fed19 = t464;
    *(uint64_t*)0x7fff001fed18 = v4395;

    // 0x141568986: and eax, esi
    *(bytes<0>*)<sym> = t465;

    // 0x141568988: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t466;
    *(uint8_t*)0x7fff001fed92 = t467;
    *(uint8_t*)0x7fff001fed91 = t468;
    *(uint8_t*)0x7fff001fed90 = t469;
    *(uint32_t*)0x7fff001fed90 = v4418;

    // 0x141568995: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t470;
    *(uint8_t*)0x7fff001fed16 = t471;
    *(uint8_t*)0x7fff001fed15 = t472;
    *(uint8_t*)0x7fff001fed14 = t473;
    *(uint8_t*)0x7fff001fed13 = t474;
    *(uint8_t*)0x7fff001fed12 = t475;
    *(uint8_t*)0x7fff001fed11 = t476;
    *(uint64_t*)0x7fff001fed10 = v4435;

    // 0x14156899c: mov r8d, eax
    *(bytes<0>*)<sym> = t477;

    // 0x14156899f: and r8d, 0x18e1606f
    *(bytes<0>*)<sym> = t478;

    // 0x1415689a9: cmp edx, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x1415689b1: cmp edi, edx
    *(bytes<0>*)<sym> = t480;

    // 0x1415689b6: lea esi, [r13 + r9]
    *(bytes<0>*)<sym> = t481;

    // 0x1415689c0: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t482;

    // 0x1415689c6: sub edx, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x1415689c9: sub edx, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x1415689da: and r9d, edx
    *(bytes<0>*)<sym> = t485;

    // 0x1415689dd: and r10d, edx
    *(bytes<0>*)<sym> = t486;

    // 0x1415689e7: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t487;
    *(uint8_t*)0x7fff001fed2e = t488;
    *(uint8_t*)0x7fff001fed2d = t489;
    *(uint8_t*)0x7fff001fed2c = t490;
    *(uint8_t*)0x7fff001fed2b = t491;
    *(uint8_t*)0x7fff001fed2a = t492;
    *(uint8_t*)0x7fff001fed29 = t493;
    *(uint64_t*)0x7fff001fed28 = v4562;

    // 0x1415689f1: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t494;
    *(uint8_t*)0x7fff001fed66 = t495;
    *(uint8_t*)0x7fff001fed65 = t496;
    *(uint8_t*)0x7fff001fed64 = t497;
    *(uint8_t*)0x7fff001fed63 = t498;
    *(uint8_t*)0x7fff001fed62 = t499;
    *(uint8_t*)0x7fff001fed61 = t500;
    *(uint64_t*)0x7fff001fed60 = v4311;

    // 0x1415689fc: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t501;
    *(uint8_t*)0x7fff001fed26 = t502;
    *(uint8_t*)0x7fff001fed25 = t503;
    *(uint8_t*)0x7fff001fed24 = t504;
    *(uint8_t*)0x7fff001fed23 = t505;
    *(uint8_t*)0x7fff001fed22 = t506;
    *(uint8_t*)0x7fff001fed21 = t507;
    *(uint64_t*)0x7fff001fed20 = v4593;

    // 0x141568a03: mov edx, eax
    *(bytes<0>*)<sym> = t508;

    // 0x141568a08: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t509;

    // 0x141568a19: cmp r9d, eax
    *(bytes<0>*)<sym> = t510;

    // 0x141568a22: add r8d, ecx
    *(bytes<0>*)<sym> = t511;

    // 0x141568a25: neg r8d
    *(bytes<0>*)<sym> = t512;

    // 0x141568a28: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t513;

    // 0x141568a36: cmp r10d, r9d
    *(bytes<0>*)<sym> = t514;

    // 0x141568a3d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x84;
    *(uint8_t*)0x7fff001fed8e = 0x78;
    *(uint8_t*)0x7fff001fed8d = 0x7b;
    *(uint8_t*)0x7fff001fed8c = 0xac;
    *(uint8_t*)0x7fff001fed8b = 0xa2;
    *(uint8_t*)0x7fff001fed8a = 0x8b;
    *(uint8_t*)0x7fff001fed89 = 0xd0;
    *(uint64_t*)0x7fff001fed88 = v4698;

    // 0x141568a49: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t515;
    *(uint8_t*)0x7fff001fedb6 = t516;
    *(uint8_t*)0x7fff001fedb5 = t517;
    *(uint8_t*)0x7fff001fedb4 = t518;
    *(uint8_t*)0x7fff001fedb3 = t519;
    *(uint8_t*)0x7fff001fedb2 = t520;
    *(uint8_t*)0x7fff001fedb1 = t521;
    *(uint64_t*)0x7fff001fedb0 = v4711;

    // 0x141568a52: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4724;

    // 0x141568a5b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t522;
    *(uint8_t*)0x7fff001fed5e = t523;
    *(uint8_t*)0x7fff001fed5d = t524;
    *(uint8_t*)0x7fff001fed5c = t525;
    *(uint8_t*)0x7fff001fed5b = t526;
    *(uint8_t*)0x7fff001fed5a = t527;
    *(uint8_t*)0x7fff001fed59 = t528;
    *(uint64_t*)0x7fff001fed58 = v4737;

    // 0x141568a6a: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v4750;

    // 0x141568a79: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4763;

    // 0x141568a88: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4776;

    // 0x141568a97: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t529;
    *(uint8_t*)0x7fff001fecce = t530;
    *(uint8_t*)0x7fff001feccd = t531;
    *(uint8_t*)0x7fff001feccc = t532;
    *(uint8_t*)0x7fff001feccb = t533;
    *(uint8_t*)0x7fff001fecca = t534;
    *(uint8_t*)0x7fff001fecc9 = t535;
    *(uint64_t*)0x7fff001fecc8 = v4789;

    // 0x141568aa6: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t536;
    *(uint8_t*)0x7fff001fecbe = t537;
    *(uint8_t*)0x7fff001fecbd = t538;
    *(uint8_t*)0x7fff001fecbc = t539;
    *(uint8_t*)0x7fff001fecbb = t540;
    *(uint8_t*)0x7fff001fecba = t541;
    *(uint8_t*)0x7fff001fecb9 = t542;
    *(uint64_t*)0x7fff001fecb8 = v4802;

    // 0x141568aad: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x141568ad1: movzx eax, al
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x141568ae8: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t545;
    *(uint8_t*)0x7fff001fedd6 = t546;
    *(uint8_t*)0x7fff001fedd5 = t547;
    *(uint8_t*)0x7fff001fedd4 = t548;
    *(uint8_t*)0x7fff001fedd3 = t549;
    *(uint8_t*)0x7fff001fedd2 = t550;
    *(uint8_t*)0x7fff001fedd1 = t551;
    *(uint64_t*)0x7fff001fedd0 = v4893;

    // 0x141568b14: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4945;

    // 0x141568b75: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xfa;
    *(uint8_t*)0x7fff001fed4e = 0x7a;
    *(uint8_t*)0x7fff001fed4d = 0x3f;
    *(uint8_t*)0x7fff001fed4c = 0xd;
    *(uint8_t*)0x7fff001fed4b = 0x21;
    *(uint8_t*)0x7fff001fed4a = 0x1a;
    *(uint8_t*)0x7fff001fed49 = 0xa0;
    *(uint64_t*)0x7fff001fed48 = v5056;

    // 0x141568be5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0x8;
    *(uint64_t*)0x7fff001fed50 = v5174;

    // 0x141568c19: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t552;
    *(uint8_t*)0x7fff001fedc6 = t553;
    *(uint8_t*)0x7fff001fedc5 = t554;
    *(uint8_t*)0x7fff001fedc4 = t555;
    *(uint8_t*)0x7fff001fedc3 = t556;
    *(uint8_t*)0x7fff001fedc2 = t557;
    *(uint8_t*)0x7fff001fedc1 = t558;
    *(uint64_t*)0x7fff001fedc0 = v5242;

    // 0x141568c78: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5351;

    // 0x141568d23: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xc8;
    *(uint8_t*)0x7fff001fed36 = 0xda;
    *(uint8_t*)0x7fff001fed35 = 0x17;
    *(uint8_t*)0x7fff001fed34 = 0x11;
    *(uint8_t*)0x7fff001fed33 = 0x43;
    *(uint8_t*)0x7fff001fed32 = 0x61;
    *(uint8_t*)0x7fff001fed31 = 0xe7;
    *(uint64_t*)0x7fff001fed30 = v5545;

    // 0x141568d41: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x2e;
    *(uint8_t*)0x7fff001fedde = 0xdb;
    *(uint8_t*)0x7fff001feddd = 0x9;
    *(uint8_t*)0x7fff001feddc = 0xdf;
    *(uint8_t*)0x7fff001feddb = 0xe8;
    *(uint8_t*)0x7fff001fedda = 0x30;
    *(uint8_t*)0x7fff001fedd9 = 0x8c;
    *(uint64_t*)0x7fff001fedd8 = v5585;

    // 0x141568d4a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5605;

    // 0x141568d99: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xc7;
    *(uint8_t*)0x7fff001fed3e = 0x65;
    *(uint8_t*)0x7fff001fed3d = 0x53;
    *(uint8_t*)0x7fff001fed3c = 0xac;
    *(uint8_t*)0x7fff001fed3b = 0x13;
    *(uint8_t*)0x7fff001fed3a = 0x59;
    *(uint8_t*)0x7fff001fed39 = 0x87;
    *(uint64_t*)0x7fff001fed38 = v5705;

    // 0x141568db0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5729;

    // 0x141568e20: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x6e;
    *(uint8_t*)0x7fff001fedbe = 0x85;
    *(uint8_t*)0x7fff001fedbd = 0xb4;
    *(uint8_t*)0x7fff001fedbc = 0xab;
    *(uint8_t*)0x7fff001fedbb = 0xe0;
    *(uint8_t*)0x7fff001fedba = 0x76;
    *(uint8_t*)0x7fff001fedb9 = 0xe8;
    *(uint64_t*)0x7fff001fedb8 = v2796;

    // 0x141568e34: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5896;

    // 0x141568e5f: add ecx, r12d
    *(bytes<0>*)<sym> = t559;

    // 0x141568e6c: and ecx, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x141568e71: cmp edx, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x141568e77: add r10d, r14d
    *(bytes<0>*)<sym> = t562;

    // 0x141568e7e: and ebx, edx
    *(bytes<0>*)<sym> = t563;

    // 0x141568e80: cmp esi, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x141568e85: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t565;

    // 0x141568e9b: test ecx, ecx
    *(bytes<0>*)<sym> = v5976;

    // 0x141568ea0: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t566;

    // 0x141568ea3: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t567;

    // 0x141568ee9: movzx ecx, r14b
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x141568eff: mov r14d, esi
    *(bytes<0>*)<sym> = t570;

    // 0x1415690b1: movzx esi, sil
    *(bytes<0>*)<sym> = t571;

    // 0x141569103: mov qword ptr [rcx + r14], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6790;

    // 0x14156911e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf10678e35e18536e;

    // 0x141569160: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xd8;
    *(uint8_t*)0x7fff001fed6e = 0x95;
    *(uint8_t*)0x7fff001fed6d = 0x36;
    *(uint8_t*)0x7fff001fed6c = 0x41;
    *(uint8_t*)0x7fff001fed6b = 0xe9;
    *(uint8_t*)0x7fff001fed6a = 0xe3;
    *(uint8_t*)0x7fff001fed69 = 0x4b;
    *(uint64_t*)0x7fff001fed68 = v6902;

    // 0x1415691a1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t572;
    *(uint8_t*)0x7fff001fee1e = t573;
    *(uint8_t*)0x7fff001fee1d = t574;
    *(uint8_t*)0x7fff001fee1c = t575;
    *(uint8_t*)0x7fff001fee1b = t576;
    *(uint8_t*)0x7fff001fee1a = t577;
    *(uint8_t*)0x7fff001fee19 = t578;
    *(uint64_t*)0x7fff001fee18 = v6994;

    // 0x14156920b: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6844;

    // 0x141569216: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7155;

    // 0x141569227: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7175;

    // 0x14156922e: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v7197;

    // 0x1415692ec: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7470;

    // 0x1415692f7: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t579;
    *(uint8_t*)0x7fff001fedce = t580;
    *(uint8_t*)0x7fff001fedcd = t581;
    *(uint8_t*)0x7fff001fedcc = t582;
    *(uint8_t*)0x7fff001fedcb = t583;
    *(uint8_t*)0x7fff001fedca = t584;
    *(uint8_t*)0x7fff001fedc9 = t585;
    *(uint64_t*)0x7fff001fedc8 = v7492;

    // 0x141569307: mov ecx, edx
    *(bytes<0>*)<sym> = t586;

    // 0x141569309: and ecx, eax
    *(bytes<0>*)<sym> = t587;

    // 0x14156930b: add ecx, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x14156930d: add eax, edx
    *(bytes<0>*)<sym> = t589;

    // 0x141569314: and eax, esi
    *(bytes<0>*)<sym> = t590;

    // 0x141569316: neg ecx
    *(bytes<0>*)<sym> = t591;

    // 0x141569318: lea r10d, [rdx + rcx]
    *(bytes<0>*)<sym> = t592;

    // 0x14156931c: add r10d, 0x740a150
    *(bytes<0>*)<sym> = t593;

    // 0x141569323: and r10d, esi
    *(bytes<0>*)<sym> = t594;

    // 0x14156932d: and r9d, 0x125d0932
    *(bytes<0>*)<sym> = t595;

    // 0x141569337: cmp r10d, eax
    *(bytes<0>*)<sym> = t596;

    // 0x14156933e: cmp eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t597;

    // 0x14156934b: adc ecx, 0x92e8499
    *(bytes<0>*)<sym> = t598;

    // 0x141569356: sub eax, r9d
    *(bytes<0>*)<sym> = t599;

    // 0x141569359: sub eax, r8d
    *(bytes<0>*)<sym> = t600;

    // 0x141569365: and ecx, esi
    *(bytes<0>*)<sym> = t601;

    // 0x141569367: and edi, esi
    *(bytes<0>*)<sym> = t602;

    // 0x141569374: cmp ecx, edi
    *(bytes<0>*)<sym> = t603;

    // 0x141569391: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v7706;

    // 0x141569398: or ecx, r8d
    *(bytes<0>*)<sym> = t604;

    // 0x14156939b: neg ecx
    *(bytes<0>*)<sym> = t605;

    // 0x14156939d: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t606;

    // 0x1415693af: cmp edi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t607;

    // 0x1415693d7: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v7790;

    // 0x1415693ee: movzx eax, cl
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x141569425: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7468;

    // 0x141569433: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t610;
    *(uint8_t*)0x7fff001fed9e = t611;
    *(uint8_t*)0x7fff001fed9d = t612;
    *(uint8_t*)0x7fff001fed9c = t613;
    *(uint8_t*)0x7fff001fed9b = t614;
    *(uint8_t*)0x7fff001fed9a = t615;
    *(uint8_t*)0x7fff001fed99 = t616;
    *(uint64_t*)0x7fff001fed98 = v7911;

    // 0x141569501: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t617;
    *(uint8_t*)0x7fff001fedf6 = t618;
    *(uint8_t*)0x7fff001fedf5 = t619;
    *(uint8_t*)0x7fff001fedf4 = t620;
    *(uint8_t*)0x7fff001fedf3 = t621;
    *(uint8_t*)0x7fff001fedf2 = t622;
    *(uint8_t*)0x7fff001fedf1 = t623;
    *(uint64_t*)0x7fff001fedf0 = v8173;

    // 0x141569654: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t624;
    *(uint8_t*)0x7fff001fee46 = t625;
    *(uint8_t*)0x7fff001fee45 = t626;
    *(uint8_t*)0x7fff001fee44 = t627;
    *(uint8_t*)0x7fff001fee43 = t628;
    *(uint8_t*)0x7fff001fee42 = t629;
    *(uint8_t*)0x7fff001fee41 = t630;
    *(uint64_t*)0x7fff001fee40 = v8536;

    // 0x14156965c: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v8549;

    // 0x141569661: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t631;
    *(uint8_t*)0x7fff001fee76 = t632;
    *(uint8_t*)0x7fff001fee75 = t633;
    *(uint8_t*)0x7fff001fee74 = t634;
    *(uint8_t*)0x7fff001fee73 = t635;
    *(uint8_t*)0x7fff001fee72 = t636;
    *(uint8_t*)0x7fff001fee71 = t637;
    *(uint64_t*)0x7fff001fee70 = v7314;

    // 0x14156966a: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t638;
    *(uint8_t*)0x7fff001fee96 = t639;
    *(uint8_t*)0x7fff001fee95 = t640;
    *(uint8_t*)0x7fff001fee94 = t641;
    *(uint8_t*)0x7fff001fee93 = t642;
    *(uint8_t*)0x7fff001fee92 = t643;
    *(uint8_t*)0x7fff001fee91 = t644;
    *(uint64_t*)0x7fff001fee90 = v8573;

    // 0x14156966f: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t645;
    *(uint8_t*)0x7fff001feece = t646;
    *(uint8_t*)0x7fff001feecd = t647;
    *(uint8_t*)0x7fff001feecc = t648;
    *(uint8_t*)0x7fff001feecb = t649;
    *(uint8_t*)0x7fff001feeca = t650;
    *(uint8_t*)0x7fff001feec9 = t651;
    *(uint64_t*)0x7fff001feec8 = v8480;

    // 0x14156967b: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t652;
    *(uint8_t*)0x7fff001fef2e = t653;
    *(uint8_t*)0x7fff001fef2d = t654;
    *(uint8_t*)0x7fff001fef2c = t655;
    *(uint8_t*)0x7fff001fef2b = t656;
    *(uint8_t*)0x7fff001fef2a = t657;
    *(uint8_t*)0x7fff001fef29 = t658;
    *(uint64_t*)0x7fff001fef28 = v8597;

    // 0x141569683: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t659;
    *(uint8_t*)0x7fff001fef36 = t660;
    *(uint8_t*)0x7fff001fef35 = t661;
    *(uint8_t*)0x7fff001fef34 = t662;
    *(uint8_t*)0x7fff001fef33 = t663;
    *(uint8_t*)0x7fff001fef32 = t664;
    *(uint8_t*)0x7fff001fef31 = t665;
    *(uint64_t*)0x7fff001fef30 = v8419;

    // 0x14156968b: mov qword ptr [r12 + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8441;

    // 0x141569693: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8461;

    // 0x1415696b0: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t666;
    *(uint8_t*)0x7fff001fef9e = t667;
    *(uint8_t*)0x7fff001fef9d = t668;
    *(uint8_t*)0x7fff001fef9c = t669;
    *(uint8_t*)0x7fff001fef9b = t670;
    *(uint8_t*)0x7fff001fef9a = t671;
    *(uint8_t*)0x7fff001fef99 = t672;
    *(uint64_t*)0x7fff001fef98 = v8672;

    // 0x141569760: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t673;
    *(uint8_t*)0x7fff001fefb6 = t674;
    *(uint8_t*)0x7fff001fefb5 = t675;
    *(uint8_t*)0x7fff001fefb4 = t676;
    *(uint8_t*)0x7fff001fefb3 = t677;
    *(uint8_t*)0x7fff001fefb2 = t678;
    *(uint8_t*)0x7fff001fefb1 = t679;
    *(uint64_t*)0x7fff001fefb0 = v8877;

    // 0x1415697d1: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t680;
    *(uint8_t*)0x7fff001fefde = t681;
    *(uint8_t*)0x7fff001fefdd = t682;
    *(uint8_t*)0x7fff001fefdc = t683;
    *(uint8_t*)0x7fff001fefdb = t684;
    *(uint8_t*)0x7fff001fefda = t685;
    *(uint8_t*)0x7fff001fefd9 = t686;
    *(uint64_t*)0x7fff001fefd8 = v8994;

    // 0x1403a5a22: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x1403a5a27;

    // 0x1403a5a2f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x5a;
    *(uint64_t*)0x7fff001feff8 = 0x1403a5a33;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t687;
    *(uint8_t*)0x7fff001feff6 = t688;
    *(uint8_t*)0x7fff001feff5 = t689;
    *(uint8_t*)0x7fff001feff4 = t690;
    *(uint8_t*)0x7fff001feff3 = t691;
    *(uint8_t*)0x7fff001feff2 = t692;
    *(uint8_t*)0x7fff001feff1 = t693;
    *(uint64_t*)0x7fff001feff0 = v9233;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t694;
    *(uint8_t*)0x7fff001fefee = t695;
    *(uint8_t*)0x7fff001fefed = t696;
    *(uint8_t*)0x7fff001fefec = t697;
    *(uint8_t*)0x7fff001fefeb = t698;
    *(uint8_t*)0x7fff001fefea = t699;
    *(uint8_t*)0x7fff001fefe9 = t700;
    *(uint64_t*)0x7fff001fefe8 = v9265;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t701;
    *(uint8_t*)0x7fff001fefe6 = t702;
    *(uint8_t*)0x7fff001fefe5 = t703;
    *(uint8_t*)0x7fff001fefe4 = t704;
    *(uint8_t*)0x7fff001fefe3 = t705;
    *(uint8_t*)0x7fff001fefe2 = t706;
    *(uint8_t*)0x7fff001fefe1 = t707;
    *(uint64_t*)0x7fff001fefe0 = v9263;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0xe588459fae124362: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = 0xbc;
```
