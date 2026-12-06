# Devirtualized pseudocode — chain bdll_180396749

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180396749` |
| seed | `0x5d5bd2b626d8f0cc` |
| insns_emulated | `3506` |
| expected_insns | `1084` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x87496a4140747926` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1036 |
| raw mem_writes | 6092 |
| stmts after lifting | 2570 |
| constant-only writes before fold | 1294 |
| constant-only writes after fold  | 1294 |
| byte-stores coalesced | 157 |
| stmts killed by DCE | 642 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0xfcaa8950e7330db2
   rcx = 0x0
   rdx = 0x7fff001feeb0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fede8
   rip = 0x87496a4140747928
```

## CSE common sub-expressions

```
    t1 = (v3132 ^ v3130)
    t2 = (v3136 * v3130)
    t3 = (v3147 >> 0x3c)
    t4 = (v3175 >> 0x26)
    t5 = zext<?>(v3186)
    t6 = (v3179 >> (zext<64>(extract<7:0>(v3149)) & 0x3f))
    t7 = (v3189 ^ v3143)
    t8 = (v3196 * v3130)
    t9 = (v3211 ^ v3209)
   t10 = (v3215 * v3209)
   t11 = (v3226 >> 0x3c)
   t12 = (v3235 >> 0x26)
   t13 = zext<?>(v3246)
   t14 = (v3239 >> (zext<64>(extract<7:0>(v3228)) & 0x3f))
   t15 = (v3249 ^ v3222)
   t16 = (v3134 ^ v3263)
   t17 = (v3276 * v3263)
   t18 = (v3287 >> 0x3c)
   t19 = (v3296 >> 0x26)
   t20 = zext<?>(v3311)
   t21 = (v3304 >> (zext<64>(extract<7:0>(v3289)) & 0x3f))
   t22 = (v3256 * v3209)
   t23 = (v3327 ^ v3325)
   t24 = (v3329 * v3325)
   t25 = (v3340 >> 0x3c)
   t26 = (v3349 >> 0x26)
   t27 = zext<?>(v3360)
   t28 = (v3353 >> (zext<64>(extract<7:0>(v3342)) & 0x3f))
   t29 = (v3314 ^ v3283)
   t30 = (v3370 * v3263)
   t31 = (v3363 ^ v3336)
   t32 = (v3381 * v3325)
   t33 = (v3321 ^ v3207)
   t34 = (v3377 ^ v3207)
   t35 = (v3388 ^ v3207)
   t36 = concat(0x0, ((v3446 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v3446 == 0) ? 0x1 : 0x0))
   t38 = concat(0x0, ((v3492 == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3492 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v3542 == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, ((v3542 == 0) ? 0x1 : 0x0))
   t42 = (v3570 ^ v3568)
   t43 = (v3574 * v3568)
   t44 = (v3585 >> 0x3c)
   t45 = (v3624 >> 0x20)
   t46 = zext<?>(v3635)
   t47 = (v3628 >> (zext<64>(extract<7:0>(v3587)) & 0x3f))
   t48 = (v3647 ^ v3645)
   t49 = (v3649 * v3645)
   t50 = (v3660 >> 0x3c)
   t51 = (v3669 >> 0x20)
   t52 = zext<?>(v3680)
   t53 = (v3673 >> (zext<64>(extract<7:0>(v3662)) & 0x3f))
   t54 = (v3638 ^ v3581)
   t55 = (v3690 * v3568)
   t56 = (v3683 ^ v3656)
   t57 = (v3701 * v3645)
   t58 = (v3708 ^ v3697)
   t59 = concat(0x0, ((v3734 == 1) ? 0x1 : 0x0))
   t60 = (v3766 ^ v3751)
   t61 = (v3768 * v3751)
   t62 = (v3779 >> 0x3c)
   t63 = (v3788 >> 0x20)
   t64 = zext<?>(v3803)
   t65 = (v3796 >> (zext<64>(extract<7:0>(v3781)) & 0x3f))
   t66 = (v3806 ^ v3775)
   t67 = (v3813 * v3751)
   t68 = (v3820 ^ v3697)
   t69 = concat(extract<63:8>(v3572), ((v3839 == 1) ? 0x1 : 0x0))
   t70 = (v3849 ^ v3847)
   t71 = (v3851 * v3847)
   t72 = (v3862 >> 0x3c)
   t73 = (v3871 >> 0x20)
   t74 = zext<?>(v3882)
   t75 = (v3875 >> (zext<64>(extract<7:0>(v3864)) & 0x3f))
   t76 = (v3885 ^ v3858)
   t77 = (v3892 * v3847)
   t78 = zext<?>(v3903)
   t79 = concat(extract<63:8>(v3904), (((v3734 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)))
   t80 = concat(extract<63:8>(v3904), ((((v3734 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)) & 0x1))
   t81 = (v3899 ^ v3697)
   t82 = concat(0x0, ((v3944 == 1) ? 0x1 : 0x0))
   t83 = (v4412 | v4405)
   t84 = (v4421 | v4414)
   t85 = (v4430 | v4423)
   t86 = zext<?>(v4498)
   t87 = zext<?>(v4501)
   t88 = (v4520 | v4502)
   t89 = (v4534 * v4527)
   t90 = (v4527 * v4540)
   t91 = extract<127:64>((zext<?>(v4527) * 0x8da20a22632d6734))
   t92 = (v4543 + v4536)
   t93 = (v4390 ^ v2247)
   t94 = (v4542 + v4575)
   t95 = ((v4598 + v4547) + zext<?>(v4579))
   t96 = (v5093 ^ v5091)
   t97 = (v5095 * v5091)
   t98 = (v5106 >> 0x3c)
   t99 = (v5132 >> 0x8)
  t100 = zext<?>(v5143)
  t101 = (v5136 >> (zext<64>(extract<7:0>(v5108)) & 0x3f))
  t102 = (v5146 ^ v5102)
  t103 = (v5162 ^ v5160)
  t104 = (v5164 * v5160)
  t105 = (v5175 >> 0x3c)
  t106 = (v5184 >> 0x8)
  t107 = zext<?>(v5195)
  t108 = (v5188 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
  t109 = (v5153 * v5091)
  t110 = (v5198 ^ v5171)
  t111 = (v5209 * v5160)
  t112 = (v5205 ^ v5216)
  t113 = (v5229 ^ v5227)
  t114 = (v5231 * v5227)
  t115 = (v5242 >> 0x3c)
  t116 = (v5251 >> 0x8)
  t117 = zext<?>(v5262)
  t118 = (v5255 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
  t119 = (v5272 + v5220)
  t120 = (v5265 ^ v5238)
  t121 = (v5282 * v5227)
  t122 = (v5289 ^ v5216)
  t123 = (v5302 ^ v5300)
  t124 = (v5315 * v5300)
  t125 = (v5326 >> 0x3c)
  t126 = (v5335 >> 0x8)
  t127 = zext<?>(v5346)
  t128 = (v5339 >> (zext<64>(extract<7:0>(v5328)) & 0x3f))
  t129 = (v5356 ^ v5293)
  t130 = (v5349 ^ v5322)
  t131 = (v5365 * v5300)
  t132 = (v5372 ^ v5216)
  t133 = (v5383 ^ v5376)
  t134 = (v5385 | v5358)
  t135 = concat(0x0, ((v5404 == 1) ? 0x1 : 0x0))
  t136 = (v5410 ^ v5408)
  t137 = (v5412 * v5408)
  t138 = (v5423 >> 0x3c)
  t139 = (v5432 >> 0x8)
  t140 = zext<?>(v5443)
  t141 = (v5436 >> (zext<64>(extract<7:0>(v5425)) & 0x3f))
  t142 = (v5446 ^ v5419)
  t143 = (v5453 * v5408)
  t144 = (v5460 ^ v5216)
  t145 = concat(0x0, ((v5479 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5500)
  t147 = (v5523 ^ v5521)
  t148 = (v5525 * v5521)
  t149 = (v5536 >> 0x3c)
  t150 = concat(extract<63:8>(v5532), 0xa6)
  t151 = (v5545 >> 0x26)
  t152 = zext<?>(v5558)
  t153 = (v5551 >> (zext<64>(extract<7:0>(v5538)) & 0x3f))
  t154 = (v5561 ^ v5547)
  t155 = (v5568 * v5521)
  t156 = (v5575 ^ v3207)
  t157 = (v5274 * v5508)
  t158 = (v5625 - v5599)
  t159 = (v5635 + v5599)
  t160 = (v5586 - v5639)
  t161 = (v5655 + v5647)
  t162 = concat(0x0, (((v3492 == 1) ? 0x1 : 0x0) & 0x1))
  t163 = concat(0x0, ((((v3492 == 1) ? 0x1 : 0x0) & 0x1) & v3550))
  t164 = zext<?>(v5682)
  t165 = zext<?>(v5694)
  t166 = (v5657 * v5695)
  t167 = (v5708 ^ v5706)
  t168 = (v5710 * v5706)
  t169 = (v5721 >> 0x3c)
  t170 = (v5730 >> 0x20)
  t171 = zext<?>(v5741)
  t172 = (v5734 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
  t173 = (v5702 + v5639)
  t174 = (v5744 ^ v5717)
  t175 = (v5759 * v5706)
  t176 = (v5766 ^ v3697)
  t177 = (v5799 - v5751)
  t178 = (v5777 - v5751)
  t179 = (v5826 - v5822)
  t180 = concat(extract<63:8>(v5742), 0x70)
  t181 = (v5888 + v5834)
  t182 = (v5890 * v5927)
  t183 = (v5822 + v5929)
  t184 = (v5933 + v5751)
  t185 = (v5943 - v5751)
  t186 = (v5945 - v5822)
  t187 = (v5953 - v5929)
  t188 = (v5982 - v5935)
  t189 = (v6019 + v6011)
  t190 = (v5935 + v4619)
  t191 = (v6045 + v6037)
  t192 = (v6217 * v6197)
  t193 = (v6320 - v6322)
  t194 = (v6334 | v6336)
  t195 = (v6338 * v6324)
  t196 = (v6349 - v6322)
  t197 = (v6351 - v6345)
  t198 = (v6369 + v6345)
  t199 = (v6322 + v6373)
  t200 = -(v6373)
  t201 = (v6398 * v6391)
  t202 = (v6406 + v6381)
  t203 = (v6431 - v6429)
  t204 = (v6433 * v6197)
  t205 = (v6441 + v6429)
  t206 = (v6464 * v6429)
  t207 = (v6470 * v6466)
  t208 = (v6466 * v6476)
  t209 = (v6472 - v6429)
  t210 = (v6497 + v6505)
  t211 = (v6530 + v6505)
  t212 = (v6560 + v6552)
  t213 = (v6478 + v6429)
  t214 = (v6624 - v6634)
  t215 = (v6630 - v6634)
  t216 = (v6650 - v6644)
  t217 = (v6658 * v6332)
  t218 = (v6666 + v6644)
  t219 = (v6634 + v6670)
  t220 = (v6391 | v6367)
  t221 = -(v6670)
  t222 = (v6695 * v6686)
  t223 = (v6703 + v6678)
  t224 = (v6318 - v6726)
  t225 = concat(0x0, (((v3492 == 0) ? 0x1 : 0x0) | v3467))
  t226 = concat(0x0, (((v3542 == 0) ? 0x1 : 0x0) | (((v3492 == 0) ? 0x1 : 0x0) | v3467)))
  t227 = concat(0x0, ((((v3542 == 0) ? 0x1 : 0x0) | (((v3492 == 0) ? 0x1 : 0x0) | v3467)) & 0x6a))
  t228 = (v6885 * v5501)
  t229 = (v6891 + v6887)
  t230 = (v6887 - v6901)
  t231 = (v6924 + v6916)
  t232 = (v6926 * v6332)
  t233 = (v6951 * v6953)
  t234 = (v6953 - v6959)
  t235 = (v6916 - v6934)
  t236 = (v6983 + v6975)
  t237 = concat(0x0, (0x1 | ((((v3542 == 0) ? 0x1 : 0x0) | (((v3492 == 0) ? 0x1 : 0x0) | v3467)) & 0x6a)))
  t238 = zext<?>(v7028)
  t239 = (v6955 - v6959)
  t240 = (v7144 - v6971)
  t241 = (v7152 * v7089)
  t242 = (v6949 * v6959)
  t243 = (v6971 + v6959)
  t244 = (v6971 + v7160)
  t245 = (v7164 - v7170)
  t246 = (v7160 + v7168)
  t247 = -(v7198)
  t248 = zext<?>(v7300)
  t249 = zext<?>(v7303)
  t250 = concat(extract<63:8>(v7311), (((v3446 == 1) ? 0x1 : 0x0) & v5689))
  t251 = zext<?>(v7383)
  t252 = concat(extract<63:16>(v7384), (zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc))
  t253 = zext<?>(v7390)
  t254 = zext<?>(v7397)
  t255 = concat(extract<63:8>(v7398), (((v3944 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)))
  t256 = concat(extract<63:8>(v7398), ((((v3944 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)) & v3125))
  t257 = (v7423 + v5770)
  t258 = zext<?>(v7439)
  t259 = concat(extract<63:8>(v7440), (((((v3944 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)) & v3125) & ((v3734 == 1) ? 0x1 : 0x0)))
  t260 = concat(extract<63:8>(v7089), 0x48)
  t261 = concat(extract<63:8>(v7089), 0xb9)
  t262 = zext<?>(v7461)
  t263 = concat(extract<63:8>(v7462), (extract<7:0>((v7453 + v7431)) - extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc))))
  t264 = concat(extract<63:16>(v7462), (zext<16>((extract<7:0>((v7453 + v7431)) - extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc)))) * zext<16>((((((v3944 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)) & v3125) & ((v3734 == 1) ? 0x1 : 0x0)))))
  t265 = zext<?>(v7536)
  t266 = zext<?>(v7539)
  t267 = zext<?>(v7547)
  t268 = (v7548 * v7565)
  t269 = zext<?>(v7577)
  t270 = zext<?>(v7580)
  t271 = (v7431 >> 0x8)
  t272 = (v7555 + v7573)
  t273 = (v7588 - v7595)
  t274 = (v7597 * v7581)
  t275 = zext<?>(v7621)
  t276 = (v7631 - v7573)
  t277 = (v7639 - v7605)
  t278 = zext<?>(v7706)
  t279 = (v7709 - v7595)
  t280 = (v7595 + v7605)
  t281 = (v7716 - v7605)
  t282 = concat(extract<63:8>(v7740), extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc)))
  t283 = concat(extract<63:8>(v7622), (extract<7:0>((v7611 + v7453)) - extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc))))
  t284 = concat(extract<63:8>(v7605), extract<7:0>((zext<16>((extract<7:0>((v7453 + v7431)) - extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc)))) * zext<16>((((((v3944 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)) & v3125) & ((v3734 == 1) ? 0x1 : 0x0))))))
  t285 = concat(extract<63:8>(v7622), ((extract<7:0>((v7611 + v7453)) - extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc))) - extract<7:0>((zext<16>((extract<7:0>((v7453 + v7431)) - extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc)))) * zext<16>((((((v3944 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)) & v3125) & ((v3734 == 1) ? 0x1 : 0x0)))))))
  t286 = concat(extract<63:16>(v7622), 0x0)
  t287 = zext<?>(v7792)
  t288 = concat(extract<63:8>(v7707), (extract<7:0>((v7490 + v7453)) - extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc))))
  t289 = concat(extract<63:8>(v7707), ((extract<7:0>((v7490 + v7453)) - extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc))) - extract<7:0>((zext<16>((extract<7:0>((v7453 + v7431)) - extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc)))) * zext<16>((((((v3944 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)) & v3125) & ((v3734 == 1) ? 0x1 : 0x0)))))))
  t290 = zext<?>(v7819)
  t291 = concat(extract<63:16>(v7820), 0x0)
  t292 = concat(0xfda500, (0x8f + extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc))))
  t293 = concat(0xfda500, ((0x8f + extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc))) + extract<7:0>((zext<16>((extract<7:0>((v7453 + v7431)) - extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc)))) * zext<16>((((((v3944 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)) & v3125) & ((v3734 == 1) ? 0x1 : 0x0)))))))
  t294 = concat(0xfda500, ((extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc)) + extract<7:0>((zext<16>((extract<7:0>((v7453 + v7431)) - extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc)))) * zext<16>((((((v3944 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)) & v3125) & ((v3734 == 1) ? 0x1 : 0x0)))))) + 0x47))
  t295 = (v7872 >> 0x30)
  t296 = (v7760 >> 0x20)
  t297 = concat(extract<63:8>(v7707), 0x42)
  t298 = concat(extract<63:8>(v7707), 0x89)
  t299 = concat(extract<63:8>(v7874), (((v3446 == 1) ? 0x1 : 0x0) & v5689))
  t300 = concat(extract<63:16>(v7874), (zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0x89))
  t301 = concat(extract<63:8>(v7923), (extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0x89)) + 0xb9))
  t302 = (v7937 + v5579)
  t303 = (v7984 * v5501)
  t304 = (v6975 - v7990)
  t305 = (v8000 + v7992)
  t306 = (v8002 * v6183)
  t307 = (v7992 - v8010)
  t308 = (v8022 + v8014)
  t309 = (v7986 + v2796)
  t310 = (v8036 + v6901)
  t311 = (v8044 + v6934)
  t312 = (v8052 + v7990)
  t313 = (v8060 + v8010)
  t314 = (v8084 + v8076)
  t315 = (v8086 + v6097)
  t316 = (v8318 * v8316)
  t317 = (v8324 >> 0x20)
  t318 = (v8333 >> 0x3c)
  t319 = (v8326 >> (zext<64>(extract<7:0>(v8335)) & 0x3f))
  t320 = (v8342 ^ v8320)
  t321 = (v8349 * v8316)
  t322 = (v8356 ^ v8314)
  t323 = (v8367 * v8360)
  t324 = (v8373 ^ v8314)
  t325 = (v8375 ^ v8369)
  t326 = (v8389 * v8360)
  t327 = (v8395 ^ v8391)
  t328 = (v8404 * v8360)
  t329 = (v8410 - v8406)
  t330 = extract<63:56>(v2059)
  t331 = extract<55:48>(v2059)
  t332 = extract<47:40>(v2059)
  t333 = extract<39:32>(v2059)
  t334 = extract<31:24>(v2059)
  t335 = extract<23:16>(v2059)
  t336 = extract<15:8>(v2059)
  t337 = extract<63:56>(v2050)
  t338 = extract<55:48>(v2050)
  t339 = extract<47:40>(v2050)
  t340 = extract<39:32>(v2050)
  t341 = extract<31:24>(v2050)
  t342 = extract<23:16>(v2050)
  t343 = extract<15:8>(v2050)
  t344 = extract<63:56>(v2056)
  t345 = extract<55:48>(v2056)
  t346 = extract<47:40>(v2056)
  t347 = extract<39:32>(v2056)
  t348 = extract<31:24>(v2056)
  t349 = extract<23:16>(v2056)
  t350 = extract<15:8>(v2056)
  t351 = extract<63:56>(v2048)
  t352 = extract<55:48>(v2048)
  t353 = extract<47:40>(v2048)
  t354 = extract<39:32>(v2048)
  t355 = extract<31:24>(v2048)
  t356 = extract<23:16>(v2048)
  t357 = extract<15:8>(v2048)
  t358 = extract<63:56>(v2049)
  t359 = extract<55:48>(v2049)
  t360 = extract<47:40>(v2049)
  t361 = extract<39:32>(v2049)
  t362 = extract<31:24>(v2049)
  t363 = extract<23:16>(v2049)
  t364 = extract<15:8>(v2049)
  t365 = extract<63:56>(v2055)
  t366 = extract<55:48>(v2055)
  t367 = extract<47:40>(v2055)
  t368 = extract<39:32>(v2055)
  t369 = extract<31:24>(v2055)
  t370 = extract<23:16>(v2055)
  t371 = extract<15:8>(v2055)
  t372 = extract<63:56>(v2054)
  t373 = extract<55:48>(v2054)
  t374 = extract<47:40>(v2054)
  t375 = extract<39:32>(v2054)
  t376 = extract<31:24>(v2054)
  t377 = extract<23:16>(v2054)
  t378 = extract<15:8>(v2054)
  t379 = extract<63:56>(v2051)
  t380 = extract<55:48>(v2051)
  t381 = extract<47:40>(v2051)
  t382 = extract<39:32>(v2051)
  t383 = extract<31:24>(v2051)
  t384 = extract<23:16>(v2051)
  t385 = extract<15:8>(v2051)
  t386 = extract<63:56>(v2247)
  t387 = extract<55:48>(v2247)
  t388 = extract<47:40>(v2247)
  t389 = extract<39:32>(v2247)
  t390 = extract<31:24>(v2247)
  t391 = extract<23:16>(v2247)
  t392 = extract<15:8>(v2247)
  t393 = extract<63:56>(v2058)
  t394 = extract<55:48>(v2058)
  t395 = extract<47:40>(v2058)
  t396 = extract<39:32>(v2058)
  t397 = extract<31:24>(v2058)
  t398 = extract<23:16>(v2058)
  t399 = extract<15:8>(v2058)
  t400 = extract<63:56>(v2053)
  t401 = extract<55:48>(v2053)
  t402 = extract<47:40>(v2053)
  t403 = extract<39:32>(v2053)
  t404 = extract<31:24>(v2053)
  t405 = extract<23:16>(v2053)
  t406 = extract<15:8>(v2053)
  t407 = extract<63:56>(v2057)
  t408 = extract<55:48>(v2057)
  t409 = extract<47:40>(v2057)
  t410 = extract<39:32>(v2057)
  t411 = extract<31:24>(v2057)
  t412 = extract<23:16>(v2057)
  t413 = extract<15:8>(v2057)
  t414 = extract<31:0>(v3149)
  t415 = extract<31:0>(v3228)
  t416 = extract<63:56>(v3134)
  t417 = extract<55:48>(v3134)
  t418 = extract<47:40>(v3134)
  t419 = extract<39:32>(v3134)
  t420 = extract<31:24>(v3134)
  t421 = extract<23:16>(v3134)
  t422 = extract<15:8>(v3134)
  t423 = extract<31:0>(v3289)
  t424 = extract<31:0>(v3342)
  t425 = extract<63:56>(v3207)
  t426 = extract<55:48>(v3207)
  t427 = extract<47:40>(v3207)
  t428 = extract<39:32>(v3207)
  t429 = extract<31:24>(v3207)
  t430 = extract<23:16>(v3207)
  t431 = extract<15:8>(v3207)
  t432 = (v3417 - v3424)
  t433 = ((v3446 == 1) ? 0x1 : 0x0)
  t434 = extract<31:0>(v3448)
  t435 = (v3410 - v3470)
  t436 = (v3403 - v3520)
  t437 = ((v3542 == 1) ? 0x1 : 0x0)
  t438 = extract<31:0>(v3544)
  t439 = extract<31:0>(v3587)
  t440 = extract<31:0>(v3662)
  t441 = (v3712 - v3719)
  t442 = extract<63:56>(v3572)
  t443 = extract<55:48>(v3572)
  t444 = extract<47:40>(v3572)
  t445 = extract<39:32>(v3572)
  t446 = extract<31:24>(v3572)
  t447 = extract<23:16>(v3572)
  t448 = extract<15:8>(v3572)
  t449 = extract<31:0>(v3781)
  t450 = (v3824 - v3831)
  t451 = ((v3839 == 1) ? 0x1 : 0x0)
  t452 = extract<31:0>(v3864)
  t453 = extract<31:0>(v3738)
  t454 = (v3922 - v3929)
  t455 = extract<31:0>(v3946)
  t456 = ((((v3734 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)) & 0x1)
  t457 = zext<?>(v4497)
  t458 = (v4498 & extract<31:0>(v3946))
  t459 = extract<63:56>(v4502)
  t460 = extract<55:48>(v4502)
  t461 = extract<47:40>(v4502)
  t462 = extract<39:32>(v4502)
  t463 = extract<31:24>(v4501)
  t464 = extract<23:16>(v4501)
  t465 = extract<15:8>(v4501)
  t466 = extract<63:56>(v4557)
  t467 = extract<55:48>(v4557)
  t468 = extract<47:40>(v4557)
  t469 = extract<39:32>(v4557)
  t470 = extract<31:24>(v4557)
  t471 = extract<23:16>(v4557)
  t472 = extract<15:8>(v4557)
  t473 = extract<63:56>(v4577)
  t474 = extract<55:48>(v4577)
  t475 = extract<47:40>(v4577)
  t476 = extract<39:32>(v4577)
  t477 = extract<31:24>(v4577)
  t478 = extract<23:16>(v4577)
  t479 = extract<15:8>(v4577)
  t480 = extract<63:56>(v4600)
  t481 = extract<55:48>(v4600)
  t482 = extract<47:40>(v4600)
  t483 = extract<39:32>(v4600)
  t484 = extract<31:24>(v4600)
  t485 = extract<23:16>(v4600)
  t486 = extract<15:8>(v4600)
  t487 = extract<63:56>(v4632)
  t488 = extract<55:48>(v4632)
  t489 = extract<47:40>(v4632)
  t490 = extract<39:32>(v4632)
  t491 = extract<31:24>(v4632)
  t492 = extract<23:16>(v4632)
  t493 = extract<15:8>(v4632)
  t494 = extract<63:56>(v4673)
  t495 = extract<55:48>(v4673)
  t496 = extract<47:40>(v4673)
  t497 = extract<39:32>(v4673)
  t498 = extract<31:24>(v4673)
  t499 = extract<23:16>(v4673)
  t500 = extract<15:8>(v4673)
  t501 = extract<63:56>(v4686)
  t502 = extract<55:48>(v4686)
  t503 = extract<47:40>(v4686)
  t504 = extract<39:32>(v4686)
  t505 = extract<31:24>(v4686)
  t506 = extract<23:16>(v4686)
  t507 = extract<15:8>(v4686)
  t508 = extract<63:56>(v4699)
  t509 = extract<55:48>(v4699)
  t510 = extract<47:40>(v4699)
  t511 = extract<39:32>(v4699)
  t512 = extract<31:24>(v4699)
  t513 = extract<23:16>(v4699)
  t514 = extract<15:8>(v4699)
  t515 = extract<63:56>(v4738)
  t516 = extract<55:48>(v4738)
  t517 = extract<47:40>(v4738)
  t518 = extract<39:32>(v4738)
  t519 = extract<31:24>(v4738)
  t520 = extract<23:16>(v4738)
  t521 = extract<15:8>(v4738)
  t522 = extract<31:0>(v5108)
  t523 = extract<31:0>(v5177)
  t524 = extract<31:0>(v5244)
  t525 = extract<63:56>(v4671)
  t526 = extract<55:48>(v4671)
  t527 = extract<47:40>(v4671)
  t528 = extract<39:32>(v4671)
  t529 = extract<31:24>(v4671)
  t530 = extract<23:16>(v4671)
  t531 = extract<15:8>(v4671)
  t532 = extract<31:0>(v5328)
  t533 = extract<31:0>(v5425)
  t534 = (v5464 - v5471)
  t535 = (extract<31:0>(v5498) & extract<31:0>(v5406))
  t536 = extract<63:56>(v5501)
  t537 = extract<55:48>(v5501)
  t538 = extract<47:40>(v5501)
  t539 = extract<39:32>(v5501)
  t540 = extract<31:24>(v5500)
  t541 = extract<23:16>(v5500)
  t542 = extract<15:8>(v5500)
  t543 = extract<31:0>(v5538)
  t544 = extract<63:56>(v5579)
  t545 = extract<55:48>(v5579)
  t546 = extract<47:40>(v5579)
  t547 = extract<39:32>(v5579)
  t548 = extract<31:24>(v5579)
  t549 = extract<23:16>(v5579)
  t550 = extract<15:8>(v5579)
  t551 = ((((v3492 == 1) ? 0x1 : 0x0) & 0x1) & v3550)
  t552 = zext<?>(v5681)
  t553 = extract<31:24>(v5682)
  t554 = extract<23:16>(v5682)
  t555 = extract<15:8>(v5682)
  t556 = (v5682 & extract<31:0>(v3448))
  t557 = extract<31:0>(v5723)
  t558 = extract<63:56>(v5770)
  t559 = extract<55:48>(v5770)
  t560 = extract<47:40>(v5770)
  t561 = extract<39:32>(v5770)
  t562 = extract<31:24>(v5770)
  t563 = extract<23:16>(v5770)
  t564 = extract<15:8>(v5770)
  t565 = extract<63:56>(v6097)
  t566 = extract<55:48>(v6097)
  t567 = extract<47:40>(v6097)
  t568 = extract<39:32>(v6097)
  t569 = extract<31:24>(v6097)
  t570 = extract<23:16>(v6097)
  t571 = extract<15:8>(v6097)
  t572 = extract<63:56>(v6183)
  t573 = extract<55:48>(v6183)
  t574 = extract<47:40>(v6183)
  t575 = extract<39:32>(v6183)
  t576 = extract<63:56>(v6223)
  t577 = extract<55:48>(v6223)
  t578 = extract<47:40>(v6223)
  t579 = extract<39:32>(v6223)
  t580 = extract<31:24>(v6223)
  t581 = extract<23:16>(v6223)
  t582 = extract<15:8>(v6223)
  t583 = extract<63:56>(v6410)
  t584 = extract<55:48>(v6410)
  t585 = extract<47:40>(v6410)
  t586 = extract<39:32>(v6410)
  t587 = extract<31:24>(v6410)
  t588 = extract<23:16>(v6410)
  t589 = extract<15:8>(v6410)
  t590 = extract<63:56>(v6445)
  t591 = extract<55:48>(v6445)
  t592 = extract<47:40>(v6445)
  t593 = extract<39:32>(v6445)
  t594 = extract<31:24>(v6445)
  t595 = extract<23:16>(v6445)
  t596 = extract<15:8>(v6445)
  t597 = extract<63:56>(v6601)
  t598 = extract<55:48>(v6601)
  t599 = extract<47:40>(v6601)
  t600 = extract<39:32>(v6601)
  t601 = extract<31:24>(v6601)
  t602 = extract<23:16>(v6601)
  t603 = extract<15:8>(v6601)
  t604 = extract<63:56>(v6707)
  t605 = extract<55:48>(v6707)
  t606 = extract<47:40>(v6707)
  t607 = extract<39:32>(v6707)
  t608 = extract<31:24>(v6707)
  t609 = extract<23:16>(v6707)
  t610 = extract<15:8>(v6707)
  t611 = extract<63:56>(v6747)
  t612 = extract<55:48>(v6747)
  t613 = extract<47:40>(v6747)
  t614 = extract<39:32>(v6747)
  t615 = extract<31:24>(v6747)
  t616 = extract<23:16>(v6747)
  t617 = extract<15:8>(v6747)
  t618 = extract<63:56>(v6901)
  t619 = extract<55:48>(v6901)
  t620 = extract<47:40>(v6901)
  t621 = extract<39:32>(v6901)
  t622 = extract<31:24>(v6901)
  t623 = extract<23:16>(v6901)
  t624 = extract<15:8>(v6901)
  t625 = extract<63:56>(v6934)
  t626 = extract<55:48>(v6934)
  t627 = extract<47:40>(v6934)
  t628 = extract<39:32>(v6934)
  t629 = extract<31:24>(v6934)
  t630 = extract<23:16>(v6934)
  t631 = extract<15:8>(v6934)
  t632 = extract<63:56>(v6993)
  t633 = extract<55:48>(v6993)
  t634 = extract<47:40>(v6993)
  t635 = extract<39:32>(v6993)
  t636 = extract<31:24>(v6993)
  t637 = extract<23:16>(v6993)
  t638 = extract<15:8>(v6993)
  t639 = (0x1 | ((((v3542 == 0) ? 0x1 : 0x0) | (((v3492 == 0) ? 0x1 : 0x0) | v3467)) & 0x6a))
  t640 = zext<?>(v7027)
  t641 = extract<63:56>(v7226)
  t642 = extract<55:48>(v7226)
  t643 = extract<47:40>(v7226)
  t644 = extract<39:32>(v7226)
  t645 = extract<31:24>(v7226)
  t646 = extract<23:16>(v7226)
  t647 = extract<15:8>(v7226)
  t648 = (extract<31:0>(v7298) & v7300)
  t649 = extract<31:0>(v7313)
  t650 = extract<31:0>(v7386)
  t651 = extract<7:0>((zext<16>((((v3446 == 1) ? 0x1 : 0x0) & v5689)) * 0xdc))
  t652 = extract<31:0>(v7407)
  t653 = extract<31:0>((v7453 + v7431))
  t654 = (v7536 & 0x1)
  t655 = (v7303 & v7539)
  t656 = zext<?>(v7418)
  t657 = (extract<31:0>(v7442) & v7577)
  t658 = extract<31:0>((v7611 + v7453))
  t659 = extract<31:0>((v7490 + v7453))
  t660 = extract<31:0>(v7788)
  t661 = extract<31:0>(v7811)
  t662 = extract<7:0>(v7874)
  t663 = extract<31:24>(v7760)
  t664 = extract<23:16>(v7760)
  t665 = extract<15:8>(v7760)
  t666 = extract<31:0>(v7760)
  t667 = extract<15:8>(v7892)
  t668 = extract<7:0>(v7892)
  t669 = extract<15:0>(v7892)
  t670 = extract<63:56>(v7945)
  t671 = extract<55:48>(v7945)
  t672 = extract<47:40>(v7945)
  t673 = extract<39:32>(v7945)
  t674 = extract<31:24>(v7945)
  t675 = extract<23:16>(v7945)
  t676 = extract<15:8>(v7945)
  t677 = extract<63:56>(v8150)
  t678 = extract<55:48>(v8150)
  t679 = extract<47:40>(v8150)
  t680 = extract<39:32>(v8150)
  t681 = extract<31:24>(v8150)
  t682 = extract<23:16>(v8150)
  t683 = extract<15:8>(v8150)
  t684 = extract<63:56>(v8154)
  t685 = extract<55:48>(v8154)
  t686 = extract<47:40>(v8154)
  t687 = extract<39:32>(v8154)
  t688 = extract<31:24>(v8154)
  t689 = extract<23:16>(v8154)
  t690 = extract<15:8>(v8154)
  t691 = extract<63:56>(v8174)
  t692 = extract<55:48>(v8174)
  t693 = extract<47:40>(v8174)
  t694 = extract<39:32>(v8174)
  t695 = extract<31:24>(v8174)
  t696 = extract<23:16>(v8174)
  t697 = extract<15:8>(v8174)
  t698 = extract<63:56>(v8170)
  t699 = extract<55:48>(v8170)
  t700 = extract<47:40>(v8170)
  t701 = extract<39:32>(v8170)
  t702 = extract<31:24>(v8170)
  t703 = extract<23:16>(v8170)
  t704 = extract<15:8>(v8170)
  t705 = extract<63:56>(v8128)
  t706 = extract<55:48>(v8128)
  t707 = extract<47:40>(v8128)
  t708 = extract<39:32>(v8128)
  t709 = extract<31:24>(v8128)
  t710 = extract<23:16>(v8128)
  t711 = extract<15:8>(v8128)
  t712 = extract<63:56>(v8184)
  t713 = extract<55:48>(v8184)
  t714 = extract<47:40>(v8184)
  t715 = extract<39:32>(v8184)
  t716 = extract<31:24>(v8184)
  t717 = extract<23:16>(v8184)
  t718 = extract<15:8>(v8184)
  t719 = extract<63:56>(v8162)
  t720 = extract<55:48>(v8162)
  t721 = extract<47:40>(v8162)
  t722 = extract<39:32>(v8162)
  t723 = extract<31:24>(v8162)
  t724 = extract<23:16>(v8162)
  t725 = extract<15:8>(v8162)
  t726 = extract<7:0>(v8406)
  t727 = (0x2 * extract<7:0>(v8406))
  t728 = (0x3 * extract<7:0>(v8406))
  t729 = (0x4 * extract<7:0>(v8406))
  t730 = (0x5 * extract<7:0>(v8406))
  t731 = (0x6 * extract<7:0>(v8406))
  t732 = (0x7 * extract<7:0>(v8406))
  t733 = (0x8 * extract<7:0>(v8406))
  t734 = (0x9 * extract<7:0>(v8406))
  t735 = (0xa * extract<7:0>(v8406))
  t736 = (0xb * extract<7:0>(v8406))
  t737 = (0xc * extract<7:0>(v8406))
  t738 = (0xd * extract<7:0>(v8406))
  t739 = (0xe * extract<7:0>(v8406))
  t740 = (0xf * extract<7:0>(v8406))
  t741 = (0x10 * extract<7:0>(v8406))
  t742 = (0x11 * extract<7:0>(v8406))
  t743 = (0x12 * extract<7:0>(v8406))
  t744 = (0x13 * extract<7:0>(v8406))
  t745 = (0x14 * extract<7:0>(v8406))
  t746 = (0x15 * extract<7:0>(v8406))
  t747 = (0x16 * extract<7:0>(v8406))
  t748 = (0x17 * extract<7:0>(v8406))
  t749 = (0x18 * extract<7:0>(v8406))
  t750 = (0x19 * extract<7:0>(v8406))
  t751 = (0x1a * extract<7:0>(v8406))
  t752 = (0x1b * extract<7:0>(v8406))
  t753 = (0x1c * extract<7:0>(v8406))
  t754 = (0x1d * extract<7:0>(v8406))
  t755 = (0x1e * extract<7:0>(v8406))
  t756 = (0x1f * extract<7:0>(v8406))
  t757 = (0x20 * extract<7:0>(v8406))
  t758 = (0x21 * extract<7:0>(v8406))
  t759 = (0x22 * extract<7:0>(v8406))
  t760 = (0x23 * extract<7:0>(v8406))
  t761 = (0x24 * extract<7:0>(v8406))
  t762 = (0x25 * extract<7:0>(v8406))
  t763 = (0x26 * extract<7:0>(v8406))
  t764 = (0x27 * extract<7:0>(v8406))
  t765 = (0x28 * extract<7:0>(v8406))
  t766 = (0x29 * extract<7:0>(v8406))
  t767 = (0x2a * extract<7:0>(v8406))
  t768 = (0x2b * extract<7:0>(v8406))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a4159d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18132873f: mov rbp, rsp
    rbp = v2774;

    // 0x181328749: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x181328755: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x181328761: mov r9, qword ptr [r12 + 0x199]
    r9 = v2735;

    // 0x1813287c2: imul r8, rdx
    r8 = v2913;

    // 0x1813287d8: mov rsi, rdx
    rsi = v2942;

    // 0x1813287e8: mov rdx, rdi
    rdx = v2809;

    // 0x18132880f: add r8, rcx
    r8 = v3006;

    // 0x181328854: add rcx, rdx
    rcx = v3075;

    // 0x181328873: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181328882: mov rsi, rax
    rsi = v3128;

    // 0x181328885: mov r11, rax
    r11 = v3128;

    // 0x181328888: xor rsi, rdx
    rsi = t1;

    // 0x18132888b: imul rsi, rdx
    rsi = t2;

    // 0x18132888f: mov rax, rsi
    rax = v3143;

    // 0x181328892: shr rax, 0x3c
    rax = t3;

    // 0x181328899: mov rdi, r9
    rdi = v2822;

    // 0x1813288a4: mov r9, rsi
    r9 = v3143;

    // 0x1813288aa: shr r9, cl
    r9 = t4;

    // 0x1813288ad: mov ecx, eax
    rcx = t5;

    // 0x1813288af: shr r9, cl
    r9 = t6;

    // 0x1813288b2: xor r9, rsi
    r9 = t7;

    // 0x1813288b5: imul r9, rdx
    r9 = t8;

    // 0x1813288b9: mov rbx, r9
    rbx = v3203;

    // 0x1813288c6: mov rsi, r11
    rsi = v3134;

    // 0x1813288c9: mov r15, r11
    r15 = v3134;

    // 0x1813288cc: xor rsi, r10
    rsi = t9;

    // 0x1813288cf: imul rsi, r10
    rsi = t10;

    // 0x1813288d3: mov rax, rsi
    rax = v3222;

    // 0x1813288d6: shr rax, 0x3c
    rax = t11;

    // 0x1813288da: mov rdx, rsi
    rdx = v3222;

    // 0x1813288e0: shr rdx, cl
    rdx = t12;

    // 0x1813288e3: mov ecx, eax
    rcx = t13;

    // 0x1813288e5: shr rdx, cl
    rdx = t14;

    // 0x1813288e8: xor rdx, rsi
    rdx = t15;

    // 0x1813288f9: xor r11, r9
    r11 = t16;

    // 0x1813288fc: imul r11, r9
    r11 = t17;

    // 0x181328900: mov rax, r11
    rax = v3283;

    // 0x181328903: shr rax, 0x3c
    rax = t18;

    // 0x181328907: mov rsi, r11
    rsi = v3283;

    // 0x181328911: shr rsi, cl
    rsi = t19;

    // 0x181328914: mov ecx, eax
    rcx = t20;

    // 0x181328916: shr rsi, cl
    rsi = t21;

    // 0x181328919: imul rdx, r10
    rdx = t22;

    // 0x181328927: mov r14, r15
    r14 = v3213;

    // 0x18132892a: xor r14, r10
    r14 = t23;

    // 0x18132892d: imul r14, r10
    r14 = t24;

    // 0x181328931: mov rax, r14
    rax = v3336;

    // 0x181328934: shr rax, 0x3c
    rax = t25;

    // 0x181328938: mov r15, r14
    r15 = v3336;

    // 0x18132893e: shr r15, cl
    r15 = t26;

    // 0x181328941: mov ecx, eax
    rcx = t27;

    // 0x181328943: shr r15, cl
    r15 = t28;

    // 0x181328946: xor rsi, r11
    rsi = t29;

    // 0x181328949: imul rsi, r9
    rsi = t30;

    // 0x18132894d: xor r15, r14
    r15 = t31;

    // 0x181328950: imul r15, r10
    r15 = t32;

    // 0x181328958: xor rdx, rbx
    rdx = t33;

    // 0x18132895b: xor rsi, rbx
    rsi = t34;

    // 0x18132895e: xor r15, rbx
    r15 = t35;

    // 0x181328973: sete cl
    rcx = t36;

    // 0x181328979: setne r9b
    r9 = t37;

    // 0x181328993: sete cl
    rcx = t38;

    // 0x18132899a: setne r9b
    r9 = t39;

    // 0x1813289b3: sete cl
    rcx = t40;

    // 0x1813289b9: setne sil
    rsi = t41;

    // 0x1813289c1: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1813289d3: mov rsi, rax
    rsi = v3566;

    // 0x1813289d6: mov rbx, rax
    rbx = v3566;

    // 0x1813289d9: xor rsi, rdx
    rsi = t42;

    // 0x1813289dc: imul rsi, rdx
    rsi = t43;

    // 0x1813289e0: mov rax, rsi
    rax = v3581;

    // 0x1813289e3: shr rax, 0x3c
    rax = t44;

    // 0x1813289e7: mov r13, rdi
    r13 = v3158;

    // 0x1813289f9: mov r10, rsi
    r10 = v3581;

    // 0x1813289ff: shr r10, cl
    r10 = t45;

    // 0x181328a02: mov ecx, eax
    rcx = t46;

    // 0x181328a04: shr r10, cl
    r10 = t47;

    // 0x181328a11: mov r11, rbx
    r11 = v3572;

    // 0x181328a14: xor r11, r9
    r11 = t48;

    // 0x181328a17: imul r11, r9
    r11 = t49;

    // 0x181328a1b: mov rax, r11
    rax = v3656;

    // 0x181328a1e: shr rax, 0x3c
    rax = t50;

    // 0x181328a22: mov r14, r11
    r14 = v3656;

    // 0x181328a28: shr r14, cl
    r14 = t51;

    // 0x181328a2b: mov ecx, eax
    rcx = t52;

    // 0x181328a2d: shr r14, cl
    r14 = t53;

    // 0x181328a30: xor r10, rsi
    r10 = t54;

    // 0x181328a33: imul r10, rdx
    r10 = t55;

    // 0x181328a37: xor r14, r11
    r14 = t56;

    // 0x181328a3a: imul r14, r9
    r14 = t57;

    // 0x181328a3e: xor r14, r10
    r14 = t58;

    // 0x181328a50: sete cl
    rcx = t59;

    // 0x181328a53: mov r11, rcx
    r11 = v3736;

    // 0x181328a67: mov r14, rbx
    r14 = v3572;

    // 0x181328a71: mov rsi, rbx
    rsi = v3572;

    // 0x181328a74: xor rsi, rdx
    rsi = t60;

    // 0x181328a77: imul rsi, rdx
    rsi = t61;

    // 0x181328a7b: mov rax, rsi
    rax = v3775;

    // 0x181328a7e: shr rax, 0x3c
    rax = t62;

    // 0x181328a82: mov r9, rsi
    r9 = v3775;

    // 0x181328a8c: shr r9, cl
    r9 = t63;

    // 0x181328a8f: mov ecx, eax
    rcx = t64;

    // 0x181328a91: shr r9, cl
    r9 = t65;

    // 0x181328a94: xor r9, rsi
    r9 = t66;

    // 0x181328a97: imul r9, rdx
    r9 = t67;

    // 0x181328a9b: xor r9, r10
    r9 = t68;

    // 0x181328aab: sete bl
    rbx = t69;

    // 0x181328abb: mov rsi, r14
    rsi = v3753;

    // 0x181328abe: xor rsi, rdx
    rsi = t70;

    // 0x181328ac1: imul rsi, rdx
    rsi = t71;

    // 0x181328ac5: mov rax, rsi
    rax = v3858;

    // 0x181328ac8: shr rax, 0x3c
    rax = t72;

    // 0x181328acc: mov r9, rsi
    r9 = v3858;

    // 0x181328ad2: shr r9, cl
    r9 = t73;

    // 0x181328ad5: mov ecx, eax
    rcx = t74;

    // 0x181328ad7: shr r9, cl
    r9 = t75;

    // 0x181328ada: xor r9, rsi
    r9 = t76;

    // 0x181328add: imul r9, rdx
    r9 = t77;

    // 0x181328ae1: mov edi, r11d
    rdi = t78;

    // 0x181328ae4: and dil, bl
    rdi = t79;

    // 0x181328aeb: and dil, r15b
    rdi = t80;

    // 0x181328aee: xor r9, r10
    r9 = t81;

    // 0x181328b00: sete cl
    rcx = t82;

    // 0x181328b06: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181328b18: mov r11, rax
    r11 = v3955;

    // 0x181328b1b: mov rbx, rax
    rbx = v3955;

    // 0x181328b1e: xor r11, r9
    r11 = v3957;

    // 0x181328b25: mov rax, r11
    rax = v3970;

    // 0x181328b35: mov r14, r11
    r14 = v3970;

    // 0x181328b53: mov r13, rbx
    r13 = v3961;

    // 0x181328b56: xor r13, r12
    r13 = v4031;

    // 0x181328b5d: mov rax, r13
    rax = v4042;

    // 0x181328b64: mov rsi, r13
    rsi = v4042;

    // 0x181328b82: mov r12, rsi
    r12 = v4093;

    // 0x181328bad: mov r11, rbx
    r11 = v3961;

    // 0x181328bb0: xor r11, r9
    r11 = v4134;

    // 0x181328bb7: mov rax, r11
    rax = v4156;

    // 0x181328bbe: mov r14, r11
    r14 = v4156;

    // 0x181328bd8: mov r13, r12
    r13 = v4104;

    // 0x181328bf1: mov r12, rcx
    r12 = v4241;

    // 0x181328c05: mov r11, rbx
    r11 = v3961;

    // 0x181328c08: xor r11, r9
    r11 = v4256;

    // 0x181328c0f: mov rax, r11
    rax = v4267;

    // 0x181328c16: mov r14, r11
    r14 = v4267;

    // 0x181328c20: shr r14, cl
    r14 = v4284;

    // 0x181328c44: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2944;

    // 0x181328c5e: mov r14, qword ptr [rbp - 0x60]
    r14 = v3158;

    // 0x181328c72: mov rbx, rcx
    rbx = v4382;

    // 0x181328c7e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2850;

    // 0x181328c85: or rax, r11
    rax = v4396;

    // 0x181328c88: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3457;

    // 0x181328c8c: or rcx, rax
    rcx = t83;

    // 0x181328c8f: mov r9, qword ptr [rbp - 0x40]
    r9 = v3553;

    // 0x181328c93: or r9, rcx
    r9 = t84;

    // 0x181328c96: mov rax, qword ptr [rbp - 0x48]
    rax = v3507;

    // 0x181328c9a: or rax, r9
    rax = t85;

    // 0x181328cc2: movzx ecx, dil
    rcx = t86;

    // 0x181328cc6: and ecx, dword ptr [rbp - 0x10]
    rcx = t87;

    // 0x181328cd0: or rax, r12
    rax = v4432;

    // 0x181328cd3: or rax, rcx
    rax = t88;

    // 0x181328ce0: imul rcx, rax
    rcx = t89;

    // 0x181328cee: mul rdx
    rax = t90;
    rdx = t91;

    // 0x181328cf1: add rdx, rcx
    rdx = t92;

    // 0x181328cf4: mov r15, qword ptr [rbp - 0x90]
    r15 = v2673;

    // 0x181328cfb: xor rbx, qword ptr [r15 + 0xf0]
    rbx = t93;

    // 0x181328d13: add rax, rcx
    rax = t94;

    // 0x181328d16: mov r9, rax
    r9 = v4577;

    // 0x181328d2a: adc rax, rdx
    rax = t95;

    // 0x181328d34: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x181328d3e: mov rax, qword ptr [r15 + 0x38]
    rax = v2050;

    // 0x181328d5f: mov rbx, qword ptr [r15 + 0x78]
    rbx = v2048;

    // 0x181328d63: mov rax, qword ptr [r15 + 0x80]
    rax = v2049;

    // 0x181328d71: mov rax, qword ptr [r15 + 0xb8]
    rax = v2054;

    // 0x181328d7f: mov rax, qword ptr [r15 + 0xc8]
    rax = v2051;

    // 0x181328da9: mov rax, qword ptr [r15 + 0x178]
    rax = v2057;

    // 0x181328dd6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3083;

    // 0x181328e19: mov rcx, rdi
    rcx = v4835;

    // 0x181328e1c: mov rax, qword ptr [rbp - 0x38]
    rax = v2809;

    // 0x181328e23: mov rdx, rcx
    rdx = v4841;

    // 0x181328e3f: imul r9, rdx
    r9 = v4861;

    // 0x181328e46: mov rsi, rax
    rsi = v4839;

    // 0x181328e6e: mov r9, qword ptr [rbp - 0x98]
    r9 = v2796;

    // 0x181328eb3: mov r15, r13
    r15 = v4346;

    // 0x181328ec6: mov rdi, r14
    rdi = v4371;

    // 0x181328edc: imul r8, rdx
    r8 = v5016;

    // 0x181328f0a: add r11, rdx
    r11 = v5071;

    // 0x181328f17: mov r12, rbx
    r12 = v4671;

    // 0x181328f1a: xor r12, r9
    r12 = t96;

    // 0x181328f1d: imul r12, r9
    r12 = t97;

    // 0x181328f21: mov r8, r12
    r8 = v5102;

    // 0x181328f24: shr r8, 0x3c
    r8 = t98;

    // 0x181328f30: mov r14, r12
    r14 = v5102;

    // 0x181328f35: shr r14, cl
    r14 = t99;

    // 0x181328f38: mov ecx, r8d
    rcx = t100;

    // 0x181328f3b: shr r14, cl
    r14 = t101;

    // 0x181328f3e: xor r14, r12
    r14 = t102;

    // 0x181328f4b: mov r8, rbx
    r8 = v4671;

    // 0x181328f4e: xor r8, r12
    r8 = t103;

    // 0x181328f51: imul r8, r12
    r8 = t104;

    // 0x181328f55: mov rax, r8
    rax = v5171;

    // 0x181328f58: shr rax, 0x3c
    rax = t105;

    // 0x181328f5c: mov r13, r8
    r13 = v5171;

    // 0x181328f61: shr r13, cl
    r13 = t106;

    // 0x181328f64: mov ecx, eax
    rcx = t107;

    // 0x181328f66: shr r13, cl
    r13 = t108;

    // 0x181328f69: imul r14, r9
    r14 = t109;

    // 0x181328f6d: xor r13, r8
    r13 = t110;

    // 0x181328f70: imul r13, r12
    r13 = t111;

    // 0x181328f74: xor r14, r13
    r14 = t112;

    // 0x181328f81: mov r8, rbx
    r8 = v4671;

    // 0x181328f84: xor r8, rax
    r8 = t113;

    // 0x181328f87: imul r8, rax
    r8 = t114;

    // 0x181328f8b: mov r9, r8
    r9 = v5238;

    // 0x181328f8e: shr r9, 0x3c
    r9 = t115;

    // 0x181328f92: mov r12, r8
    r12 = v5238;

    // 0x181328f97: shr r12, cl
    r12 = t116;

    // 0x181328f9a: mov ecx, r9d
    rcx = t117;

    // 0x181328f9d: shr r12, cl
    r12 = t118;

    // 0x181328faa: add r9, r14
    r9 = t119;

    // 0x181328fad: xor r12, r8
    r12 = t120;

    // 0x181328fb0: imul r12, rax
    r12 = t121;

    // 0x181328fb4: xor r12, r13
    r12 = t122;

    // 0x181328fc1: mov r8, rbx
    r8 = v4671;

    // 0x181328fcb: xor r8, rsi
    r8 = t123;

    // 0x181328fce: imul r8, rsi
    r8 = t124;

    // 0x181328fd2: mov rax, r8
    rax = v5322;

    // 0x181328fd5: shr rax, 0x3c
    rax = t125;

    // 0x181328fd9: mov r14, r8
    r14 = v5322;

    // 0x181328fde: shr r14, cl
    r14 = t126;

    // 0x181328fe1: mov ecx, eax
    rcx = t127;

    // 0x181328fe3: shr r14, cl
    r14 = t128;

    // 0x181328ff0: xor rax, r12
    rax = t129;

    // 0x181328ff3: xor r14, r8
    r14 = t130;

    // 0x181328ff6: imul r14, rsi
    r14 = t131;

    // 0x181328ffa: xor r14, r13
    r14 = t132;

    // 0x181329007: xor rcx, r14
    rcx = t133;

    // 0x18132900d: or rcx, rax
    rcx = t134;

    // 0x181329010: sete r14b
    r14 = t135;

    // 0x18132901e: mov rsi, rbx
    rsi = v4671;

    // 0x181329021: xor rsi, rax
    rsi = t136;

    // 0x181329024: imul rsi, rax
    rsi = t137;

    // 0x181329028: mov r8, rsi
    r8 = v5419;

    // 0x18132902b: shr r8, 0x3c
    r8 = t138;

    // 0x18132902f: mov r12, rsi
    r12 = v5419;

    // 0x181329034: shr r12, cl
    r12 = t139;

    // 0x181329037: mov ecx, r8d
    rcx = t140;

    // 0x18132903a: shr r12, cl
    r12 = t141;

    // 0x18132903d: xor r12, rsi
    r12 = t142;

    // 0x181329040: imul r12, rax
    r12 = t143;

    // 0x181329044: xor r12, r13
    r12 = t144;

    // 0x18132905e: mov rax, qword ptr [rax + r11]
    rax = v4768;

    // 0x18132906e: sete al
    rax = t145;

    // 0x181329071: and eax, r14d
    rax = t146;

    // 0x181329074: mov rsi, rax
    rsi = v5501;

    // 0x181329085: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3134;

    // 0x181329089: xor rcx, rax
    rcx = t147;

    // 0x18132908c: imul rcx, rax
    rcx = t148;

    // 0x181329090: mov rdx, rcx
    rdx = v5532;

    // 0x181329093: shr rdx, 0x3c
    rdx = t149;

    // 0x181329097: mov r8, rcx
    r8 = v5532;

    // 0x18132909a: mov r11, rcx
    r11 = v5532;

    // 0x18132909d: mov cl, byte ptr [rbp - 0x30]
    rcx = t150;

    // 0x1813290a0: shr r8, cl
    r8 = t151;

    // 0x1813290a3: mov ecx, edx
    rcx = t152;

    // 0x1813290a5: shr r8, cl
    r8 = t153;

    // 0x1813290a8: xor r8, r11
    r8 = t154;

    // 0x1813290ab: imul r8, rax
    r8 = t155;

    // 0x1813290af: xor r8, qword ptr [rbp - 0x80]
    r8 = t156;

    // 0x1813290b3: mov rax, r8
    rax = v5579;

    // 0x1813290ba: imul r9, rsi
    r9 = t157;

    // 0x1813290c0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2880;

    // 0x1813290da: sub r8, r9
    r8 = t158;

    // 0x1813290dd: imul r8, rdx
    r8 = v5627;

    // 0x1813290e1: add r8, r9
    r8 = t159;

    // 0x1813290e4: sub rax, r8
    rax = t160;

    // 0x1813290f1: add r9, rax
    r9 = t161;

    // 0x1813290f4: mov rax, qword ptr [rbp - 0x58]
    rax = v3494;

    // 0x1813290f8: and al, cl
    rax = t162;

    // 0x1813290fa: and al, byte ptr [rbp - 0x1c]
    rax = t163;

    // 0x1813290fd: movzx eax, al
    rax = t164;

    // 0x181329106: mov r12d, eax
    r12 = t164;

    // 0x181329109: and r12d, dword ptr [rbp - 0xc]
    r12 = t165;

    // 0x18132910d: imul r9, r12
    r9 = t166;

    // 0x18132911b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3572;

    // 0x181329122: xor rsi, rax
    rsi = t167;

    // 0x181329125: imul rsi, rax
    rsi = t168;

    // 0x181329129: mov rdx, rsi
    rdx = v5717;

    // 0x18132912c: shr rdx, 0x3c
    rdx = t169;

    // 0x181329130: mov r11, rsi
    r11 = v5717;

    // 0x181329136: shr r11, cl
    r11 = t170;

    // 0x181329139: mov ecx, edx
    rcx = t171;

    // 0x18132913b: shr r11, cl
    r11 = t172;

    // 0x18132913e: add r9, r8
    r9 = t173;

    // 0x181329141: xor r11, rsi
    r11 = t174;

    // 0x181329144: imul r11, rax
    r11 = t175;

    // 0x181329148: xor r11, r10
    r11 = t176;

    // 0x18132914b: mov r14, r11
    r14 = v5770;

    // 0x181329164: sub r10, r9
    r10 = t177;

    // 0x181329171: imul r10, rax
    r10 = v5801;

    // 0x181329175: sub r14, r9
    r14 = t178;

    // 0x181329178: sub r14, r10
    r14 = t179;

    // 0x181329185: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3961;

    // 0x18132918c: mov rsi, rbx
    rsi = v5844;

    // 0x18132918f: xor rsi, rax
    rsi = v5842;

    // 0x181329196: mov rdx, rsi
    rdx = v5855;

    // 0x18132919d: mov r11, rsi
    r11 = v5855;

    // 0x1813291a0: mov cl, byte ptr [rbp - 0x68]
    rcx = t180;

    // 0x1813291b5: add rcx, r14
    rcx = t181;

    // 0x1813291ca: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4502;

    // 0x1813291d1: imul rcx, r8
    rcx = t182;

    // 0x1813291d5: lea rax, [r10 + rcx]
    rax = t183;

    // 0x1813291d9: add rax, r9
    rax = t184;

    // 0x1813291dc: mov rdx, r11
    rdx = v5909;

    // 0x1813291df: sub rdx, r9
    rdx = t185;

    // 0x1813291e2: sub rdx, r10
    rdx = t186;

    // 0x1813291e5: sub rdx, rcx
    rdx = t187;

    // 0x1813291e8: mov r10, rdi
    r10 = v4997;

    // 0x1813291ee: mov r9, r15
    r9 = v4991;

    // 0x1813291fe: sub rsi, rax
    rsi = t188;

    // 0x181329208: mov r11, rcx
    r11 = v5992;

    // 0x18132920f: sub rdx, rsi
    rdx = v5961;

    // 0x18132921c: add rdi, rdx
    rdi = t189;

    // 0x18132921f: add rax, qword ptr [rbp - 0xe8]
    rax = t190;

    // 0x181329226: add rax, rsi
    rax = v6029;

    // 0x181329233: add rsi, rax
    rsi = t191;

    // 0x181329236: mov rax, qword ptr [rbp - 0xf0]
    rax = v4241;

    // 0x181329258: add rsi, rdi
    rsi = v6047;

    // 0x181329262: mov r15, r10
    r15 = v5969;

    // 0x181329274: mov r10, qword ptr [rbp - 0x120]
    r10 = v4822;

    // 0x18132927b: or r10, rax
    r10 = v6140;

    // 0x18132927e: mov r9, qword ptr [rbp - 0x90]
    r9 = v2673;

    // 0x181329288: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4632;

    // 0x18132928f: sub rsi, rbx
    rsi = v6169;

    // 0x181329292: mov rax, r8
    rax = v5927;

    // 0x181329295: mov rdi, r8
    rdi = v5927;

    // 0x181329298: or rax, r11
    rax = v6179;

    // 0x18132929b: or r10, r13
    r10 = v6086;

    // 0x18132929e: or r10, rax
    r10 = v6183;

    // 0x1813292a1: mov rcx, rax
    rcx = v6183;

    // 0x1813292a8: mov rax, rsi
    rax = v6171;

    // 0x1813292ab: imul rax, r10
    rax = t192;

    // 0x1813292af: add rax, rbx
    rax = v6219;

    // 0x1813292b2: mov r8, r9
    r8 = v6156;

    // 0x1813292c3: mov r9, qword ptr [rbp - 0x130]
    r9 = v4658;

    // 0x1813292ca: sub rax, r9
    rax = v6246;

    // 0x1813292d2: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4645;

    // 0x1813292d9: sbb rsi, rdx
    rsi = v6258;

    // 0x1813292dc: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4479;

    // 0x1813292eb: add rax, r9
    rax = v6248;

    // 0x1813292f9: mov r14, qword ptr [rbp - 0x110]
    r14 = v5483;

    // 0x181329300: mov rax, r14
    rax = v6318;

    // 0x181329303: mov r9, qword ptr [rbp - 0x118]
    r9 = v4671;

    // 0x18132930a: sub rax, r9
    rax = t193;

    // 0x18132930d: mov r11, r12
    r11 = v5695;

    // 0x181329310: mov rsi, r12
    rsi = v5695;

    // 0x181329313: mov r12, qword ptr [rbp - 0x108]
    r12 = v5607;

    // 0x18132931a: or rsi, r12
    rsi = t194;

    // 0x18132931d: imul rsi, rax
    rsi = t195;

    // 0x181329321: mov rax, qword ptr [rbp - 0xd0]
    rax = v4557;

    // 0x181329328: sub rax, r9
    rax = t196;

    // 0x18132932b: sub rax, rsi
    rax = t197;

    // 0x18132932e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5809;

    // 0x181329335: imul rax, rdx
    rax = v6359;

    // 0x181329339: add rax, rsi
    rax = t198;

    // 0x18132933c: add r9, rax
    r9 = t199;

    // 0x18132933f: mov rsi, rcx
    rsi = v6204;

    // 0x181329342: or rsi, r13
    rsi = v6389;

    // 0x181329345: neg rax
    rax = t200;

    // 0x181329348: imul rax, rsi
    rax = t201;

    // 0x18132934c: add rax, r9
    rax = t202;

    // 0x181329353: mov rbx, qword ptr [rbp - 0x140]
    rbx = v4686;

    // 0x18132935a: mov rax, qword ptr [rbp - 0x148]
    rax = v4673;

    // 0x181329361: sub rax, rbx
    rax = t203;

    // 0x181329364: imul rax, r10
    rax = t204;

    // 0x181329368: add rax, rbx
    rax = t205;

    // 0x181329372: mov rax, rdi
    rax = v6181;

    // 0x181329375: imul rax, rbx
    rax = t206;

    // 0x181329383: imul rdi, rax
    rdi = t207;

    // 0x181329391: imul rax, r9
    rax = t208;

    // 0x181329398: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2796;

    // 0x1813293b0: sub rdi, rbx
    rdi = t209;

    // 0x1813293b3: add r10, rdi
    r10 = t210;

    // 0x1813293c6: add r9, rdi
    r9 = t211;

    // 0x1813293c9: mov r15, qword ptr [rbp - 0x28]
    r15 = v5992;

    // 0x1813293d1: sub r9, r10
    r9 = v6538;

    // 0x1813293de: add rdi, r9
    rdi = t212;

    // 0x1813293e1: add rax, rbx
    rax = t213;

    // 0x1813293e4: add rax, r10
    rax = v6570;

    // 0x1813293ef: add rax, rdi
    rax = v6578;

    // 0x181329403: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4904;

    // 0x18132941c: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4699;

    // 0x181329423: sub rax, rcx
    rax = t214;

    // 0x181329426: imul rax, r12
    rax = v6636;

    // 0x18132942a: mov r9, r12
    r9 = v6336;

    // 0x18132942d: sub rdi, rcx
    rdi = t215;

    // 0x181329430: sub rdi, rax
    rdi = t216;

    // 0x181329433: imul rdi, r11
    rdi = t217;

    // 0x181329437: add rdi, rax
    rdi = t218;

    // 0x18132943a: add rcx, rdi
    rcx = t219;

    // 0x18132943d: or rsi, rdx
    rsi = t220;

    // 0x181329440: mov r10, rdx
    r10 = v6367;

    // 0x181329443: neg rdi
    rdi = t221;

    // 0x181329446: imul rdi, rsi
    rdi = t222;

    // 0x18132944a: add rdi, rcx
    rdi = t223;

    // 0x181329454: mov rax, qword ptr [rbp - 0xe0]
    rax = v3572;

    // 0x18132945b: sub r14, rax
    r14 = t224;

    // 0x18132945e: or r13, r15
    r13 = v6546;

    // 0x181329465: add r14, rax
    r14 = v6726;

    // 0x181329472: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4725;

    // 0x181329479: sub rsi, rcx
    rsi = v6757;

    // 0x181329481: mov rax, qword ptr [rbp - 0x170]
    rax = v4712;

    // 0x181329488: sbb rdi, rax
    rdi = v6769;

    // 0x181329492: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4479;

    // 0x1813294a1: add rsi, rcx
    rsi = v6759;

    // 0x1813294b5: mov r12, r8
    r12 = v6231;

    // 0x1813294b8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3507;

    // 0x1813294bc: or cl, byte ptr [rbp - 0x50]
    rcx = t225;

    // 0x1813294bf: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2850;

    // 0x1813294c6: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6127;

    // 0x1813294d0: mov rax, qword ptr [rbp - 0x40]
    rax = v3553;

    // 0x1813294d4: or al, sil
    rax = t41;

    // 0x1813294d7: or al, cl
    rax = t226;

    // 0x1813294d9: and al, dl
    rax = t227;

    // 0x1813294e5: imul r15, qword ptr [rbp - 0x38]
    r15 = t228;

    // 0x1813294f4: add rcx, r15
    rcx = t229;

    // 0x1813294f7: imul rcx, r9
    rcx = v6893;

    // 0x1813294ff: sub r15, rcx
    r15 = t230;

    // 0x18132950c: add r9, r15
    r9 = t231;

    // 0x18132950f: imul r9, r11
    r9 = t232;

    // 0x181329525: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4557;

    // 0x18132952c: imul rdx, rsi
    rdx = t233;

    // 0x181329530: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4738;

    // 0x181329537: sub rsi, rcx
    rsi = t234;

    // 0x18132953a: mov r8, r10
    r8 = v6693;

    // 0x18132953d: imul rsi, r10
    rsi = v6961;

    // 0x181329541: sub r15, r9
    r15 = t235;

    // 0x18132954e: add r9, r15
    r9 = t236;

    // 0x181329551: imul r9, r10
    r9 = v6985;

    // 0x18132955c: or bl, al
    rbx = t237;

    // 0x18132956c: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3961;

    // 0x181329577: movzx r11d, bl
    r11 = t238;

    // 0x181329591: add rax, r10
    rax = v7023;

    // 0x1813295aa: add r14, qword ptr [rbp - 0x1b8]
    r14 = v3033;

    // 0x1813295b1: add r9, r11
    r9 = v7051;

    // 0x1813295b4: add r14, r11
    r14 = v7065;

    // 0x1813295b7: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4502;

    // 0x1813295c2: add rax, r9
    rax = v7091;

    // 0x1813295c5: sub r14, r9
    r14 = v7081;

    // 0x1813295d9: add r9, rax
    r9 = v7095;

    // 0x1813295e4: sub rdx, rcx
    rdx = t239;

    // 0x1813295e7: sub rdx, rsi
    rdx = t240;

    // 0x1813295ea: imul rdx, r10
    rdx = t241;

    // 0x1813295ee: imul rdi, rcx
    rdi = t242;

    // 0x1813295f2: lea rax, [rsi + rcx]
    rax = t243;

    // 0x1813295f6: add rsi, rdx
    rsi = t244;

    // 0x1813295f9: sub rdi, rsi
    rdi = t245;

    // 0x181329601: add rdx, rax
    rdx = t246;

    // 0x181329604: add rsi, rdi
    rsi = v7170;

    // 0x181329607: add rdx, rdi
    rdx = v7190;

    // 0x18132960a: neg rsi
    rsi = t247;

    // 0x181329612: add rdx, rsi
    rdx = v7206;

    // 0x18132961d: mov rax, qword ptr [rbp - 0x188]
    rax = v4577;

    // 0x181329624: mov rdi, qword ptr [rbp - 0x190]
    rdi = v4751;

    // 0x18132962e: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4600;

    // 0x181329639: add rdx, rsi
    rdx = v7256;

    // 0x18132963c: add rdx, qword ptr [rbp - 0x88]
    rdx = v4781;

    // 0x181329653: mov r9, qword ptr [rbp - 0x58]
    r9 = v3494;

    // 0x181329657: mov eax, dword ptr [rbp - 0xc]
    rax = t248;

    // 0x18132965a: and r9d, eax
    r9 = t249;

    // 0x18132965d: mov edx, eax
    rdx = t248;

    // 0x18132965f: and dl, byte ptr [rbp - 0x9c]
    rdx = t250;

    // 0x181329672: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4619;

    // 0x18132967c: mov rax, qword ptr [rbp - 0x60]
    rax = v3158;

    // 0x181329686: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2880;

    // 0x18132969b: mov eax, edx
    rax = t251;

    // 0x18132969d: mul cl
    rax = t252;

    // 0x18132969f: mov edx, eax
    rdx = t253;

    // 0x1813296a4: mov eax, dword ptr [rbp - 0x10]
    rax = t254;

    // 0x1813296a7: and al, byte ptr [rbp - 1]
    rax = t255;

    // 0x1813296aa: and al, byte ptr [rbp - 8]
    rax = t256;

    // 0x1813296bd: add rdi, qword ptr [rbp - 0x178]
    rdi = t257;

    // 0x1813296c4: mov ecx, eax
    rcx = t258;

    // 0x1813296c6: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v3736;

    // 0x1813296cd: and cl, r14b
    rcx = t259;

    // 0x1813296d0: mov r10b, 0x48
    r10 = t260;

    // 0x1813296d3: sub r10b, bl
    r10 = t261;

    // 0x1813296d6: lea eax, [r10 + rdi]
    rax = t262;

    // 0x1813296da: sub al, dl
    rax = t263;

    // 0x1813296dc: mul cl
    rax = t264;

    // 0x181329709: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4441;

    // 0x181329713: imul rcx, rsi
    rcx = v7515;

    // 0x181329717: mov r8d, dword ptr [rbp - 0x1c]
    r8 = t265;

    // 0x18132971b: and r8d, r12d
    r8 = t266;

    // 0x18132971e: and r9d, r8d
    r9 = t267;

    // 0x181329731: imul r9, rax
    r9 = t268;

    // 0x181329735: movzx eax, byte ptr [rbp - 0x10]
    rax = t269;

    // 0x181329739: and r14d, eax
    r14 = t270;

    // 0x18132973c: shr rdi, 8
    rdi = t271;

    // 0x181329740: lea rsi, [rcx + r9]
    rsi = t272;

    // 0x181329744: sub rdi, rsi
    rdi = t273;

    // 0x181329747: imul rdi, r14
    rdi = t274;

    // 0x181329758: mov r14, r11
    r14 = v7326;

    // 0x18132975b: lea eax, [r8 + r10]
    rax = t275;

    // 0x181329766: sub r8, r9
    r8 = t276;

    // 0x181329769: sub r8, rdi
    r8 = t277;

    // 0x181329774: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2944;

    // 0x18132977b: mov r12, qword ptr [rbp - 0x60]
    r12 = v7338;

    // 0x181329793: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4241;

    // 0x1813297a1: lea ecx, [rdx + r10]
    rcx = t278;

    // 0x1813297a9: sub rdx, rsi
    rdx = t279;

    // 0x1813297ac: add rsi, rdi
    rsi = t280;

    // 0x1813297af: sub rdx, rdi
    rdx = t281;

    // 0x1813297b2: add rsi, r8
    rsi = v7724;

    // 0x1813297b5: sub rdx, r8
    rdx = v7732;

    // 0x1813297bc: add rdx, rsi
    rdx = v7740;

    // 0x1813297bf: mov sil, byte ptr [rbp - 0xc]
    rsi = t282;

    // 0x1813297c3: sub al, sil
    rax = t283;

    // 0x1813297c6: mov dil, byte ptr [rbp - 8]
    rdi = t284;

    // 0x1813297ca: sub al, dil
    rax = t285;

    // 0x1813297cd: mul r12b
    rax = t286;

    // 0x1813297d0: mov r8d, eax
    r8 = t287;

    // 0x1813297d3: sub cl, sil
    rcx = t288;

    // 0x1813297d6: sub cl, dil
    rcx = t289;

    // 0x1813297d9: sub cl, al
    rcx = t289;

    // 0x1813297db: mov eax, ecx
    rax = t290;

    // 0x1813297dd: mul r11b
    rax = t291;

    // 0x1813297e0: add bl, sil
    rbx = t292;

    // 0x1813297e3: add bl, dil
    rbx = t293;

    // 0x1813297e6: add bl, r8b
    rbx = t293;

    // 0x1813297e9: add bl, al
    rbx = t293;

    // 0x1813297eb: add bl, 0xb8
    rbx = t294;

    // 0x1813297ee: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x1813297fd: mov rax, rdx
    rax = v7760;

    // 0x181329800: shr rax, 0x30
    rax = t295;

    // 0x181329814: shr rdx, 0x20
    rdx = t296;

    // 0x181329825: mov cl, 0x42
    rcx = t297;

    // 0x181329827: sub cl, r13b
    rcx = t298;

    // 0x18132982a: mov al, byte ptr [rbp - 0x58]
    rax = t299;

    // 0x18132982d: mul cl
    rax = t300;

    // 0x18132982f: add al, r13b
    rax = t301;

    // 0x18132983f: add rcx, qword ptr [rbp - 0x80]
    rcx = t302;

    // 0x18132987d: imul rax, qword ptr [rbp - 0x38]
    rax = t303;

    // 0x181329882: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6993;

    // 0x181329886: sub r15, rsi
    r15 = t304;

    // 0x181329893: add rcx, r15
    rcx = t305;

    // 0x181329896: imul rcx, qword ptr [rbp - 0x68]
    rcx = t306;

    // 0x18132989b: sub r15, rcx
    r15 = t307;

    // 0x1813298a8: add rdx, r15
    rdx = t308;

    // 0x1813298b0: add rax, qword ptr [rbp - 0x98]
    rax = t309;

    // 0x1813298b7: add rax, qword ptr [rbp - 0x50]
    rax = t310;

    // 0x1813298bb: add rax, qword ptr [rbp - 0x48]
    rax = t311;

    // 0x1813298bf: add rax, rsi
    rax = t312;

    // 0x1813298c2: add rax, rcx
    rax = t313;

    // 0x1813298c5: add rax, rdx
    rax = v8068;

    // 0x1813298d2: add rcx, rax
    rcx = t314;

    // 0x1813298d5: add rcx, qword ptr [rbp - 0x78]
    rcx = t315;

    // 0x1813298e0: pop rbp
    rbp = v2057;

    // 0x1803ce05e: mov rsp, r12
    rsp = v7866;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6223;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6410;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6445;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6601;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6707;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6747;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7125;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7226;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fd39: mov rbx, r8
    rbx = v8134;

    // 0x18000fd3c: mov rdi, rdx
    rdi = v8144;

    // 0x18000fd3f: mov rsi, rcx
    rsi = v8142;

    // 0x18000fd4c: mov rdx, rcx
    rdx = v8142;

    // 0x18000fd4f: imul rdx, rax
    rdx = t316;

    // 0x18000fd53: mov r14, rdx
    r14 = v8320;

    // 0x18000fd56: shr r14, 0x20
    r14 = t317;

    // 0x18000fd5a: mov rcx, rdx
    rcx = v8320;

    // 0x18000fd5d: shr rcx, 0x3c
    rcx = t318;

    // 0x18000fd61: shr r14, cl
    r14 = t319;

    // 0x18000fd64: xor r14, rdx
    r14 = t320;

    // 0x18000fd67: imul r14, rax
    r14 = t321;

    // 0x18000fd6b: xor r14, rsi
    r14 = t322;

    // 0x18000fd78: imul rax, r14
    rax = t323;

    // 0x18000fd86: xor r9, rsi
    r9 = t324;

    // 0x18000fd89: xor r9, rax
    r9 = t325;

    // 0x18000fd96: imul rax, r14
    rax = t326;

    // 0x18000fda4: xor r8, rax
    r8 = t327;

    // 0x18000fdb1: imul rax, r14
    rax = t328;

    // 0x18000fdbc: sub r10, rax
    r10 = t329;

    // 0x18000fdbf: lea rdx, [rsp + 0xc0]
    rdx = 0x7fff001feeb0;

    // 0x18000fdc7: mov rcx, rbx
    rcx = v8310;

    // 0x18000fdca: call r10
    rsp = 0x7fff001fede8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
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
    *(uint8_t*)0x7fff001fee7f = t337;
    *(uint8_t*)0x7fff001fee7e = t338;
    *(uint8_t*)0x7fff001fee7d = t339;
    *(uint8_t*)0x7fff001fee7c = t340;
    *(uint8_t*)0x7fff001fee7b = t341;
    *(uint8_t*)0x7fff001fee7a = t342;
    *(uint8_t*)0x7fff001fee79 = t343;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t351;
    *(uint8_t*)0x7fff001feebe = t352;
    *(uint8_t*)0x7fff001feebd = t353;
    *(uint8_t*)0x7fff001feebc = t354;
    *(uint8_t*)0x7fff001feebb = t355;
    *(uint8_t*)0x7fff001feeba = t356;
    *(uint8_t*)0x7fff001feeb9 = t357;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t358;
    *(uint8_t*)0x7fff001feec6 = t359;
    *(uint8_t*)0x7fff001feec5 = t360;
    *(uint8_t*)0x7fff001feec4 = t361;
    *(uint8_t*)0x7fff001feec3 = t362;
    *(uint8_t*)0x7fff001feec2 = t363;
    *(uint8_t*)0x7fff001feec1 = t364;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t365;
    *(uint8_t*)0x7fff001feee6 = t366;
    *(uint8_t*)0x7fff001feee5 = t367;
    *(uint8_t*)0x7fff001feee4 = t368;
    *(uint8_t*)0x7fff001feee3 = t369;
    *(uint8_t*)0x7fff001feee2 = t370;
    *(uint8_t*)0x7fff001feee1 = t371;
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
    *(uint8_t*)0x7fff001feeff = t372;
    *(uint8_t*)0x7fff001feefe = t373;
    *(uint8_t*)0x7fff001feefd = t374;
    *(uint8_t*)0x7fff001feefc = t375;
    *(uint8_t*)0x7fff001feefb = t376;
    *(uint8_t*)0x7fff001feefa = t377;
    *(uint8_t*)0x7fff001feef9 = t378;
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
    *(uint8_t*)0x7fff001fef0f = t379;
    *(uint8_t*)0x7fff001fef0e = t380;
    *(uint8_t*)0x7fff001fef0d = t381;
    *(uint8_t*)0x7fff001fef0c = t382;
    *(uint8_t*)0x7fff001fef0b = t383;
    *(uint8_t*)0x7fff001fef0a = t384;
    *(uint8_t*)0x7fff001fef09 = t385;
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
    *(uint8_t*)0x7fff001fef37 = t386;
    *(uint8_t*)0x7fff001fef36 = t387;
    *(uint8_t*)0x7fff001fef35 = t388;
    *(uint8_t*)0x7fff001fef34 = t389;
    *(uint8_t*)0x7fff001fef33 = t390;
    *(uint8_t*)0x7fff001fef32 = t391;
    *(uint8_t*)0x7fff001fef31 = t392;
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
    *(uint8_t*)0x7fff001fef67 = t393;
    *(uint8_t*)0x7fff001fef66 = t394;
    *(uint8_t*)0x7fff001fef65 = t395;
    *(uint8_t*)0x7fff001fef64 = t396;
    *(uint8_t*)0x7fff001fef63 = t397;
    *(uint8_t*)0x7fff001fef62 = t398;
    *(uint8_t*)0x7fff001fef61 = t399;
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
    *(uint8_t*)0x7fff001fef7f = t400;
    *(uint8_t*)0x7fff001fef7e = t401;
    *(uint8_t*)0x7fff001fef7d = t402;
    *(uint8_t*)0x7fff001fef7c = t403;
    *(uint8_t*)0x7fff001fef7b = t404;
    *(uint8_t*)0x7fff001fef7a = t405;
    *(uint8_t*)0x7fff001fef79 = t406;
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
    *(uint8_t*)0x7fff001fefbf = t407;
    *(uint8_t*)0x7fff001fefbe = t408;
    *(uint8_t*)0x7fff001fefbd = t409;
    *(uint8_t*)0x7fff001fefbc = t410;
    *(uint8_t*)0x7fff001fefbb = t411;
    *(uint8_t*)0x7fff001fefba = t412;
    *(uint8_t*)0x7fff001fefb9 = t413;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180396760: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a415ae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a415c8: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v2735;

    // 0x18132873e: push rbp
    *(uint8_t*)0x7fff001fee37 = t407;
    *(uint8_t*)0x7fff001fee36 = t408;
    *(uint8_t*)0x7fff001fee35 = t409;
    *(uint8_t*)0x7fff001fee34 = t410;
    *(uint8_t*)0x7fff001fee33 = t411;
    *(uint8_t*)0x7fff001fee32 = t412;
    *(uint8_t*)0x7fff001fee31 = t413;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18132874e: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v2796;

    // 0x18132875d: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2809;

    // 0x181328782: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x34f0f10c72179345;

    // 0x181328788: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2850;

    // 0x18132879b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x34f0f10c72179346;

    // 0x1813287a1: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2880;

    // 0x1813287d2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf57fddb69770c278;

    // 0x181328805: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2944;

    // 0x18132882c: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x9b;
    *(uint8_t*)0x7fff001fec7e = 0x4a;
    *(uint8_t*)0x7fff001fec7d = 0xd;
    *(uint8_t*)0x7fff001fec7c = 0x11;
    *(uint8_t*)0x7fff001fec7b = 0x1e;
    *(uint8_t*)0x7fff001fec7a = 0xf4;
    *(uint8_t*)0x7fff001fec79 = 0x1c;
    *(uint64_t*)0x7fff001fec78 = v3033;

    // 0x181328857: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3083;

    // 0x18132886a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3511d2fe9efe674;

    // 0x181328870: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x1813288ad: mov ecx, eax
    *(bytes<0>*)<sym> = t414;

    // 0x1813288e3: mov ecx, eax
    *(bytes<0>*)<sym> = t415;

    // 0x1813288f5: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t416;
    *(uint8_t*)0x7fff001fee0e = t417;
    *(uint8_t*)0x7fff001fee0d = t418;
    *(uint8_t*)0x7fff001fee0c = t419;
    *(uint8_t*)0x7fff001fee0b = t420;
    *(uint8_t*)0x7fff001fee0a = t421;
    *(uint8_t*)0x7fff001fee09 = t422;
    *(uint64_t*)0x7fff001fee08 = v3134;

    // 0x181328914: mov ecx, eax
    *(bytes<0>*)<sym> = t423;

    // 0x181328941: mov ecx, eax
    *(bytes<0>*)<sym> = t424;

    // 0x181328954: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t425;
    *(uint8_t*)0x7fff001fedb6 = t426;
    *(uint8_t*)0x7fff001fedb5 = t427;
    *(uint8_t*)0x7fff001fedb4 = t428;
    *(uint8_t*)0x7fff001fedb3 = t429;
    *(uint8_t*)0x7fff001fedb2 = t430;
    *(uint8_t*)0x7fff001fedb1 = t431;
    *(uint64_t*)0x7fff001fedb0 = v3207;

    // 0x181328970: cmp r15, rax
    *(bytes<0>*)<sym> = t432;

    // 0x181328976: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t433;
    *(uint32_t*)0x7fff001fee24 = t434;

    // 0x18132897d: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3457;

    // 0x181328990: cmp rsi, rax
    *(bytes<0>*)<sym> = t435;

    // 0x181328996: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3494;

    // 0x18132899e: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3507;

    // 0x1813289b0: cmp rdx, rax
    *(bytes<0>*)<sym> = t436;

    // 0x1813289b6: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = t437;
    *(uint32_t*)0x7fff001fee14 = t438;

    // 0x1813289bd: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3553;

    // 0x1813289ea: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3158;

    // 0x181328a02: mov ecx, eax
    *(bytes<0>*)<sym> = t439;

    // 0x181328a2b: mov ecx, eax
    *(bytes<0>*)<sym> = t440;

    // 0x181328a4d: cmp r14, rax
    *(bytes<0>*)<sym> = t441;

    // 0x181328a56: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3736;

    // 0x181328a6a: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t442;
    *(uint8_t*)0x7fff001fed56 = t443;
    *(uint8_t*)0x7fff001fed55 = t444;
    *(uint8_t*)0x7fff001fed54 = t445;
    *(uint8_t*)0x7fff001fed53 = t446;
    *(uint8_t*)0x7fff001fed52 = t447;
    *(uint8_t*)0x7fff001fed51 = t448;
    *(uint64_t*)0x7fff001fed50 = v3572;

    // 0x181328a8f: mov ecx, eax
    *(bytes<0>*)<sym> = t449;

    // 0x181328aa8: cmp r9, rax
    *(bytes<0>*)<sym> = t450;

    // 0x181328aae: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t451;
    *(uint8_t*)0x7fff001fee2f = t451;

    // 0x181328ad5: mov ecx, eax
    *(bytes<0>*)<sym> = t452;

    // 0x181328ae1: mov edi, r11d
    *(bytes<0>*)<sym> = t453;

    // 0x181328afd: cmp r9, rax
    *(bytes<0>*)<sym> = t454;

    // 0x181328b03: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = t455;

    // 0x181328b42: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x181328b91: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf89f225b2efe9665;

    // 0x181328b99: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee18 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x181328ba6: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3961;

    // 0x181328bdb: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x86;
    *(uint8_t*)0x7fff001fedc6 = 0x84;
    *(uint8_t*)0x7fff001fedc5 = 0xde;
    *(uint8_t*)0x7fff001fedc4 = 0x8a;
    *(uint64_t*)0x7fff001fedc0 = v4104;

    // 0x181328beb: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc89bb1191769560;

    // 0x181328bf4: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4241;

    // 0x181328c39: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa37f316ceb46a989;

    // 0x181328c3f: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x181328ca4: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4441;

    // 0x181328cb1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4461;

    // 0x181328cbb: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4479;

    // 0x181328cc2: movzx ecx, dil
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

    // 0x181328cc6: and ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t458;

    // 0x181328cc9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t459;
    *(uint8_t*)0x7fff001fed8e = t460;
    *(uint8_t*)0x7fff001fed8d = t461;
    *(uint8_t*)0x7fff001fed8c = t462;
    *(uint8_t*)0x7fff001fed8b = t463;
    *(uint8_t*)0x7fff001fed8a = t464;
    *(uint8_t*)0x7fff001fed89 = t465;
    *(uint64_t*)0x7fff001fed88 = v4502;

    // 0x181328d02: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t466;
    *(uint8_t*)0x7fff001fed66 = t467;
    *(uint8_t*)0x7fff001fed65 = t468;
    *(uint8_t*)0x7fff001fed64 = t469;
    *(uint8_t*)0x7fff001fed63 = t470;
    *(uint8_t*)0x7fff001fed62 = t471;
    *(uint8_t*)0x7fff001fed61 = t472;
    *(uint64_t*)0x7fff001fed60 = v4557;

    // 0x181328d19: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t473;
    *(uint8_t*)0x7fff001fecae = t474;
    *(uint8_t*)0x7fff001fecad = t475;
    *(uint8_t*)0x7fff001fecac = t476;
    *(uint8_t*)0x7fff001fecab = t477;
    *(uint8_t*)0x7fff001fecaa = t478;
    *(uint8_t*)0x7fff001feca9 = t479;
    *(uint64_t*)0x7fff001feca8 = v4577;

    // 0x181328d2d: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t480;
    *(uint8_t*)0x7fff001fec9e = t481;
    *(uint8_t*)0x7fff001fec9d = t482;
    *(uint8_t*)0x7fff001fec9c = t483;
    *(uint8_t*)0x7fff001fec9b = t484;
    *(uint8_t*)0x7fff001fec9a = t485;
    *(uint8_t*)0x7fff001fec99 = t486;
    *(uint64_t*)0x7fff001fec98 = v4600;

    // 0x181328d37: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x5f;
    *(uint8_t*)0x7fff001fed4e = 0x3c;
    *(uint8_t*)0x7fff001fed4d = 0x8d;
    *(uint8_t*)0x7fff001fed4c = 0x61;
    *(uint8_t*)0x7fff001fed4b = 0x4c;
    *(uint8_t*)0x7fff001fed4a = 0x52;
    *(uint8_t*)0x7fff001fed49 = 0x12;
    *(uint64_t*)0x7fff001fed48 = v4619;

    // 0x181328d42: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t487;
    *(uint8_t*)0x7fff001fed0e = t488;
    *(uint8_t*)0x7fff001fed0d = t489;
    *(uint8_t*)0x7fff001fed0c = t490;
    *(uint8_t*)0x7fff001fed0b = t491;
    *(uint8_t*)0x7fff001fed0a = t492;
    *(uint8_t*)0x7fff001fed09 = t493;
    *(uint64_t*)0x7fff001fed08 = v4632;

    // 0x181328d4d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4645;

    // 0x181328d58: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4658;

    // 0x181328d6a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t494;
    *(uint8_t*)0x7fff001fecee = t495;
    *(uint8_t*)0x7fff001feced = t496;
    *(uint8_t*)0x7fff001fecec = t497;
    *(uint8_t*)0x7fff001feceb = t498;
    *(uint8_t*)0x7fff001fecea = t499;
    *(uint8_t*)0x7fff001fece9 = t500;
    *(uint64_t*)0x7fff001fece8 = v4673;

    // 0x181328d78: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t501;
    *(uint8_t*)0x7fff001fecf6 = t502;
    *(uint8_t*)0x7fff001fecf5 = t503;
    *(uint8_t*)0x7fff001fecf4 = t504;
    *(uint8_t*)0x7fff001fecf3 = t505;
    *(uint8_t*)0x7fff001fecf2 = t506;
    *(uint8_t*)0x7fff001fecf1 = t507;
    *(uint64_t*)0x7fff001fecf0 = v4686;

    // 0x181328d86: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t508;
    *(uint8_t*)0x7fff001fecde = t509;
    *(uint8_t*)0x7fff001fecdd = t510;
    *(uint8_t*)0x7fff001fecdc = t511;
    *(uint8_t*)0x7fff001fecdb = t512;
    *(uint8_t*)0x7fff001fecda = t513;
    *(uint8_t*)0x7fff001fecd9 = t514;
    *(uint64_t*)0x7fff001fecd8 = v4699;

    // 0x181328d94: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4712;

    // 0x181328da2: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4725;

    // 0x181328db0: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t515;
    *(uint8_t*)0x7fff001fecb6 = t516;
    *(uint8_t*)0x7fff001fecb5 = t517;
    *(uint8_t*)0x7fff001fecb4 = t518;
    *(uint8_t*)0x7fff001fecb3 = t519;
    *(uint8_t*)0x7fff001fecb2 = t520;
    *(uint8_t*)0x7fff001fecb1 = t521;
    *(uint64_t*)0x7fff001fecb0 = v4738;

    // 0x181328dbe: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4751;

    // 0x181328ddd: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001fec67 = 0x33;
    *(uint8_t*)0x7fff001fec66 = 0xe;
    *(uint8_t*)0x7fff001fec65 = 0x9f;
    *(uint8_t*)0x7fff001fec64 = 0x71;
    *(uint8_t*)0x7fff001fec63 = 0xa2;
    *(uint8_t*)0x7fff001fec62 = 0x5f;
    *(uint8_t*)0x7fff001fec61 = 0xae;
    *(uint64_t*)0x7fff001fec60 = v4768;

    // 0x181328de5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4781;

    // 0x181328e05: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3511d2fe9efe673;

    // 0x181328e0b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4822;

    // 0x181328e5a: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0xa2;
    *(uint8_t*)0x7fff001fece2 = 0x5f;
    *(uint8_t*)0x7fff001fece1 = 0xae;
    *(uint64_t*)0x7fff001fece0 = v4904;

    // 0x181328f38: mov ecx, r8d
    *(bytes<0>*)<sym> = t522;

    // 0x181328f64: mov ecx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x181328f9a: mov ecx, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x181328fc4: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t525;
    *(uint8_t*)0x7fff001fed1e = t526;
    *(uint8_t*)0x7fff001fed1d = t527;
    *(uint8_t*)0x7fff001fed1c = t528;
    *(uint8_t*)0x7fff001fed1b = t529;
    *(uint8_t*)0x7fff001fed1a = t530;
    *(uint8_t*)0x7fff001fed19 = t531;
    *(uint64_t*)0x7fff001fed18 = v4671;

    // 0x181328fe1: mov ecx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x181329037: mov ecx, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x181329051: cmp r12, rax
    *(bytes<0>*)<sym> = t534;

    // 0x181329062: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x33;
    *(uint8_t*)0x7fff001fed26 = 0xe;
    *(uint8_t*)0x7fff001fed25 = 0x9f;
    *(uint8_t*)0x7fff001fed24 = 0x71;
    *(uint8_t*)0x7fff001fed23 = 0xa2;
    *(uint8_t*)0x7fff001fed22 = 0x5f;
    *(uint8_t*)0x7fff001fed21 = 0xae;
    *(uint64_t*)0x7fff001fed20 = v5483;

    // 0x181329071: and eax, r14d
    *(bytes<0>*)<sym> = t535;

    // 0x181329077: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t536;
    *(uint8_t*)0x7fff001fedfe = t537;
    *(uint8_t*)0x7fff001fedfd = t538;
    *(uint8_t*)0x7fff001fedfc = t539;
    *(uint8_t*)0x7fff001fedfb = t540;
    *(uint8_t*)0x7fff001fedfa = t541;
    *(uint8_t*)0x7fff001fedf9 = t542;
    *(uint64_t*)0x7fff001fedf8 = v5501;

    // 0x1813290a3: mov ecx, edx
    *(bytes<0>*)<sym> = t543;

    // 0x1813290b6: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t544;
    *(uint8_t*)0x7fff001fedb6 = t545;
    *(uint8_t*)0x7fff001fedb5 = t546;
    *(uint8_t*)0x7fff001fedb4 = t547;
    *(uint8_t*)0x7fff001fedb3 = t548;
    *(uint8_t*)0x7fff001fedb2 = t549;
    *(uint8_t*)0x7fff001fedb1 = t550;
    *(uint64_t*)0x7fff001fedb0 = v5579;

    // 0x1813290c9: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5607;

    // 0x1813290fd: movzx eax, al
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x181329100: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = t553;
    *(uint8_t*)0x7fff001fed96 = t554;
    *(uint8_t*)0x7fff001fed95 = t555;
    *(uint8_t*)0x7fff001fed94 = v5681;
    *(uint32_t*)0x7fff001fed94 = v5682;

    // 0x181329109: and r12d, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t556;

    // 0x181329139: mov ecx, edx
    *(bytes<0>*)<sym> = t557;

    // 0x18132914e: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t558;
    *(uint8_t*)0x7fff001fecbe = t559;
    *(uint8_t*)0x7fff001fecbd = t560;
    *(uint8_t*)0x7fff001fecbc = t561;
    *(uint8_t*)0x7fff001fecbb = t562;
    *(uint8_t*)0x7fff001fecba = t563;
    *(uint8_t*)0x7fff001fecb9 = t564;
    *(uint64_t*)0x7fff001fecb8 = v5770;

    // 0x18132916a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5809;

    // 0x1813291c3: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0xe3;
    *(uint8_t*)0x7fff001fecd6 = 0xf;
    *(uint8_t*)0x7fff001fecd5 = 0xac;
    *(uint8_t*)0x7fff001fecd4 = 0xc4;
    *(uint8_t*)0x7fff001fecd3 = 0x9a;
    *(uint8_t*)0x7fff001fecd2 = 0x6e;
    *(uint8_t*)0x7fff001fecd1 = 0x62;
    *(uint64_t*)0x7fff001fecd0 = v5909;

    // 0x18132920b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5992;

    // 0x18132924a: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18132925b: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t565;
    *(uint8_t*)0x7fff001fedbe = t566;
    *(uint8_t*)0x7fff001fedbd = t567;
    *(uint8_t*)0x7fff001fedbc = t568;
    *(uint8_t*)0x7fff001fedbb = t569;
    *(uint8_t*)0x7fff001fedba = t570;
    *(uint8_t*)0x7fff001fedb9 = t571;
    *(uint64_t*)0x7fff001fedb8 = v6097;

    // 0x18132926a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6127;

    // 0x181329285: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = t565;
    *(uint8_t*)0x7fff001fee46 = t566;
    *(uint8_t*)0x7fff001fee45 = t567;
    *(uint8_t*)0x7fff001fee44 = t568;
    *(uint8_t*)0x7fff001fee43 = t569;
    *(uint8_t*)0x7fff001fee42 = t570;
    *(uint8_t*)0x7fff001fee41 = t571;
    *(uint64_t*)0x7fff001fee40 = v6097;

    // 0x1813292a4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t572;
    *(uint8_t*)0x7fff001fedce = t573;
    *(uint8_t*)0x7fff001fedcd = t574;
    *(uint8_t*)0x7fff001fedcc = t575;
    *(uint8_t*)0x7fff001fedcb = t463;
    *(uint8_t*)0x7fff001fedca = t464;
    *(uint8_t*)0x7fff001fedc9 = t465;
    *(uint64_t*)0x7fff001fedc8 = v6183;

    // 0x1813292b5: mov qword ptr [r9 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t576;
    *(uint8_t*)0x7fff001fee7e = t577;
    *(uint8_t*)0x7fff001fee7d = t578;
    *(uint8_t*)0x7fff001fee7c = t579;
    *(uint8_t*)0x7fff001fee7b = t580;
    *(uint8_t*)0x7fff001fee7a = t581;
    *(uint8_t*)0x7fff001fee79 = t582;
    *(uint64_t*)0x7fff001fee78 = v6223;

    // 0x1813292f1: mov qword ptr [r8 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6280;

    // 0x1813292f5: mov qword ptr [r8 + 0x70], rsi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v6288;

    // 0x18132934f: mov qword ptr [r8 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t583;
    *(uint8_t*)0x7fff001feebe = t584;
    *(uint8_t*)0x7fff001feebd = t585;
    *(uint8_t*)0x7fff001feebc = t586;
    *(uint8_t*)0x7fff001feebb = t587;
    *(uint8_t*)0x7fff001feeba = t588;
    *(uint8_t*)0x7fff001feeb9 = t589;
    *(uint64_t*)0x7fff001feeb8 = v6410;

    // 0x18132936b: mov qword ptr [r8 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t590;
    *(uint8_t*)0x7fff001feec6 = t591;
    *(uint8_t*)0x7fff001feec5 = t592;
    *(uint8_t*)0x7fff001feec4 = t593;
    *(uint8_t*)0x7fff001feec3 = t594;
    *(uint8_t*)0x7fff001feec2 = t595;
    *(uint8_t*)0x7fff001feec1 = t596;
    *(uint64_t*)0x7fff001feec0 = v6445;

    // 0x1813293e7: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6086;

    // 0x1813293f2: mov qword ptr [r8 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t597;
    *(uint8_t*)0x7fff001feefe = t598;
    *(uint8_t*)0x7fff001feefd = t599;
    *(uint8_t*)0x7fff001feefc = t600;
    *(uint8_t*)0x7fff001feefb = t601;
    *(uint8_t*)0x7fff001feefa = t602;
    *(uint8_t*)0x7fff001feef9 = t603;
    *(uint64_t*)0x7fff001feef8 = v6601;

    // 0x18132944d: mov qword ptr [r8 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t604;
    *(uint8_t*)0x7fff001fef0e = t605;
    *(uint8_t*)0x7fff001fef0d = t606;
    *(uint8_t*)0x7fff001fef0c = t607;
    *(uint8_t*)0x7fff001fef0b = t608;
    *(uint8_t*)0x7fff001fef0a = t609;
    *(uint8_t*)0x7fff001fef09 = t610;
    *(uint64_t*)0x7fff001fef08 = v6707;

    // 0x18132948b: mov qword ptr [r8 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t611;
    *(uint8_t*)0x7fff001fef66 = t612;
    *(uint8_t*)0x7fff001fef65 = t613;
    *(uint8_t*)0x7fff001fef64 = t614;
    *(uint8_t*)0x7fff001fef63 = t615;
    *(uint8_t*)0x7fff001fef62 = t616;
    *(uint8_t*)0x7fff001fef61 = t617;
    *(uint64_t*)0x7fff001fef60 = v6747;

    // 0x1813294a7: mov qword ptr [r8 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v6802;

    // 0x1813294ae: mov qword ptr [r8 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v6810;

    // 0x1813294fb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t618;
    *(uint8_t*)0x7fff001fede6 = t619;
    *(uint8_t*)0x7fff001fede5 = t620;
    *(uint8_t*)0x7fff001fede4 = t621;
    *(uint8_t*)0x7fff001fede3 = t622;
    *(uint8_t*)0x7fff001fede2 = t623;
    *(uint8_t*)0x7fff001fede1 = t624;
    *(uint64_t*)0x7fff001fede0 = v6901;

    // 0x181329513: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t625;
    *(uint8_t*)0x7fff001fedee = t626;
    *(uint8_t*)0x7fff001feded = t627;
    *(uint8_t*)0x7fff001fedec = t628;
    *(uint8_t*)0x7fff001fedeb = t629;
    *(uint8_t*)0x7fff001fedea = t630;
    *(uint8_t*)0x7fff001fede9 = t631;
    *(uint64_t*)0x7fff001fede8 = v6934;

    // 0x181329555: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t632;
    *(uint8_t*)0x7fff001fedf6 = t633;
    *(uint8_t*)0x7fff001fedf5 = t634;
    *(uint8_t*)0x7fff001fedf4 = t635;
    *(uint8_t*)0x7fff001fedf3 = t636;
    *(uint8_t*)0x7fff001fedf2 = t637;
    *(uint8_t*)0x7fff001fedf1 = t638;
    *(uint64_t*)0x7fff001fedf0 = v6993;

    // 0x181329577: movzx r11d, bl
    *(bytes<0>*)<sym> = t639;
    *(bytes<0>*)<sym> = t640;

    // 0x1813295dc: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7125;

    // 0x181329615: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t641;
    *(uint8_t*)0x7fff001fefbe = t642;
    *(uint8_t*)0x7fff001fefbd = t643;
    *(uint8_t*)0x7fff001fefbc = t644;
    *(uint8_t*)0x7fff001fefbb = t645;
    *(uint8_t*)0x7fff001fefba = t646;
    *(uint8_t*)0x7fff001fefb9 = t647;
    *(uint64_t*)0x7fff001fefb8 = v7226;

    // 0x181329643: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7268;

    // 0x18132964b: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7249;

    // 0x181329657: mov eax, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t434;

    // 0x18132965a: and r9d, eax
    *(bytes<0>*)<sym> = t648;

    // 0x181329682: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x81;
    *(uint8_t*)0x7fff001fedd6 = 0xb7;
    *(uint8_t*)0x7fff001fedd5 = 0xdd;
    *(uint8_t*)0x7fff001fedd4 = 0x43;
    *(uint8_t*)0x7fff001fedd3 = 0xfd;
    *(uint8_t*)0x7fff001fedd2 = 0xa5;
    *(uint8_t*)0x7fff001fedd1 = 0x78;
    *(uint64_t*)0x7fff001fedd0 = v7338;

    // 0x18132969b: mov eax, edx
    *(bytes<0>*)<sym> = t649;

    // 0x18132969f: mov edx, eax
    *(bytes<0>*)<sym> = t650;

    // 0x1813296a1: mov byte ptr [rbp - 0xc], al
    *(uint8_t*)0x7fff001fee24 = t651;
    *(uint8_t*)0x7fff001fee24 = t651;

    // 0x1813296a4: mov eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t455;

    // 0x1813296ad: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t652;

    // 0x1813296c4: mov ecx, eax
    *(bytes<0>*)<sym> = t652;

    // 0x1813296d6: lea eax, [r10 + rdi]
    *(bytes<0>*)<sym> = t653;

    // 0x181329717: mov r8d, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t438;

    // 0x18132971b: and r8d, r12d
    *(bytes<0>*)<sym> = t654;

    // 0x18132971e: and r9d, r8d
    *(bytes<0>*)<sym> = t655;

    // 0x181329735: movzx eax, byte ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t656;

    // 0x181329739: and r14d, eax
    *(bytes<0>*)<sym> = t657;

    // 0x18132975b: lea eax, [r8 + r10]
    *(bytes<0>*)<sym> = t658;

    // 0x1813297a1: lea ecx, [rdx + r10]
    *(bytes<0>*)<sym> = t659;

    // 0x1813297d0: mov r8d, eax
    *(bytes<0>*)<sym> = t660;

    // 0x1813297db: mov eax, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x181329804: mov byte ptr [r12 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t662;
    *(uint8_t*)0x7fff001fefdf = t662;

    // 0x18132980c: mov dword ptr [r12 + 0x199], edx
    *(uint8_t*)0x7fff001fefdc = t663;
    *(uint8_t*)0x7fff001fefdb = t664;
    *(uint8_t*)0x7fff001fefda = t665;
    *(uint32_t*)0x7fff001fefd9 = t666;

    // 0x181329818: mov word ptr [r12 + 0x19d], dx
    *(uint8_t*)0x7fff001fefde = t667;
    *(uint8_t*)0x7fff001fefdd = t668;
    *(uint16_t*)0x7fff001fefdd = t669;

    // 0x181329854: mov word ptr [r12 + 0x1a5], 0x5927
    *(uint16_t*)0x7fff001fefe5 = 0x5927;

    // 0x18132985f: mov dword ptr [r12 + 0x1a1], 0x1ccf74cb
    *(uint32_t*)0x7fff001fefe1 = 0x1ccf74cb;

    // 0x18132986b: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t670;
    *(uint8_t*)0x7fff001fefee = t671;
    *(uint8_t*)0x7fff001fefed = t672;
    *(uint8_t*)0x7fff001fefec = t673;
    *(uint8_t*)0x7fff001fefeb = t674;
    *(uint8_t*)0x7fff001fefea = t675;
    *(uint8_t*)0x7fff001fefe9 = t676;
    *(uint64_t*)0x7fff001fefe8 = v7945;

    // 0x1803ce061: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x1803ce066;

    // 0x1803ce06e: call 0x18000fd26
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x1803ce073;

    // 0x18000fd26: push r15
    *(uint8_t*)0x7fff001feff7 = t677;
    *(uint8_t*)0x7fff001feff6 = t678;
    *(uint8_t*)0x7fff001feff5 = t679;
    *(uint8_t*)0x7fff001feff4 = t680;
    *(uint8_t*)0x7fff001feff3 = t681;
    *(uint8_t*)0x7fff001feff2 = t682;
    *(uint8_t*)0x7fff001feff1 = t683;
    *(uint64_t*)0x7fff001feff0 = v8150;

    // 0x18000fd28: push r14
    *(uint8_t*)0x7fff001fefef = t684;
    *(uint8_t*)0x7fff001fefee = t685;
    *(uint8_t*)0x7fff001fefed = t686;
    *(uint8_t*)0x7fff001fefec = t687;
    *(uint8_t*)0x7fff001fefeb = t688;
    *(uint8_t*)0x7fff001fefea = t689;
    *(uint8_t*)0x7fff001fefe9 = t690;
    *(uint64_t*)0x7fff001fefe8 = v8154;

    // 0x18000fd2a: push r13
    *(uint8_t*)0x7fff001fefe7 = t691;
    *(uint8_t*)0x7fff001fefe6 = t692;
    *(uint8_t*)0x7fff001fefe5 = t693;
    *(uint8_t*)0x7fff001fefe4 = t694;
    *(uint8_t*)0x7fff001fefe3 = t695;
    *(uint8_t*)0x7fff001fefe2 = t696;
    *(uint8_t*)0x7fff001fefe1 = t697;
    *(uint64_t*)0x7fff001fefe0 = v8174;

    // 0x18000fd2c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8164;

    // 0x18000fd2e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t698;
    *(uint8_t*)0x7fff001fefd6 = t699;
    *(uint8_t*)0x7fff001fefd5 = t700;
    *(uint8_t*)0x7fff001fefd4 = t701;
    *(uint8_t*)0x7fff001fefd3 = t702;
    *(uint8_t*)0x7fff001fefd2 = t703;
    *(uint8_t*)0x7fff001fefd1 = t704;
    *(uint64_t*)0x7fff001fefd0 = v8170;

    // 0x18000fd2f: push rdi
    *(uint8_t*)0x7fff001fefcf = t705;
    *(uint8_t*)0x7fff001fefce = t706;
    *(uint8_t*)0x7fff001fefcd = t707;
    *(uint8_t*)0x7fff001fefcc = t708;
    *(uint8_t*)0x7fff001fefcb = t709;
    *(uint8_t*)0x7fff001fefca = t710;
    *(uint8_t*)0x7fff001fefc9 = t711;
    *(uint64_t*)0x7fff001fefc8 = v8128;

    // 0x18000fd30: push rbp
    *(uint8_t*)0x7fff001fefc7 = t712;
    *(uint8_t*)0x7fff001fefc6 = t713;
    *(uint8_t*)0x7fff001fefc5 = t714;
    *(uint8_t*)0x7fff001fefc4 = t715;
    *(uint8_t*)0x7fff001fefc3 = t716;
    *(uint8_t*)0x7fff001fefc2 = t717;
    *(uint8_t*)0x7fff001fefc1 = t718;
    *(uint64_t*)0x7fff001fefc0 = v8184;

    // 0x18000fd31: push rbx
    *(uint8_t*)0x7fff001fefbf = t719;
    *(uint8_t*)0x7fff001fefbe = t720;
    *(uint8_t*)0x7fff001fefbd = t721;
    *(uint8_t*)0x7fff001fefbc = t722;
    *(uint8_t*)0x7fff001fefbb = t723;
    *(uint8_t*)0x7fff001fefba = t724;
    *(uint8_t*)0x7fff001fefb9 = t725;
    *(uint64_t*)0x7fff001fefb8 = v8162;

    // 0x18000fdca: call r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x80;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0xfd;
    *(uint64_t*)0x7fff001fede8 = 0x18000fdcd;

    // 0x87496a4140746704: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t726;
    *(uint8_t*)0xfcaa8950e7330db2 = t726;

    // 0x87496a4140746706: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t727;
    *(uint8_t*)0xfcaa8950e7330db2 = t727;

    // 0x87496a4140746708: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t728;
    *(uint8_t*)0xfcaa8950e7330db2 = t728;

    // 0x87496a414074670a: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t729;
    *(uint8_t*)0xfcaa8950e7330db2 = t729;

    // 0x87496a414074670c: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t730;
    *(uint8_t*)0xfcaa8950e7330db2 = t730;

    // 0x87496a414074670e: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t731;
    *(uint8_t*)0xfcaa8950e7330db2 = t731;

    // 0x87496a4140746710: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t732;
    *(uint8_t*)0xfcaa8950e7330db2 = t732;

    // 0x87496a4140746712: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t733;
    *(uint8_t*)0xfcaa8950e7330db2 = t733;

    // 0x87496a4140746714: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t734;
    *(uint8_t*)0xfcaa8950e7330db2 = t734;

    // 0x87496a4140746716: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t735;
    *(uint8_t*)0xfcaa8950e7330db2 = t735;

    // 0x87496a4140746718: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t736;
    *(uint8_t*)0xfcaa8950e7330db2 = t736;

    // 0x87496a414074671a: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t737;
    *(uint8_t*)0xfcaa8950e7330db2 = t737;

    // 0x87496a414074671c: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t738;
    *(uint8_t*)0xfcaa8950e7330db2 = t738;

    // 0x87496a414074671e: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t739;
    *(uint8_t*)0xfcaa8950e7330db2 = t739;

    // 0x87496a4140746720: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t740;
    *(uint8_t*)0xfcaa8950e7330db2 = t740;

    // 0x87496a4140746722: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t741;
    *(uint8_t*)0xfcaa8950e7330db2 = t741;

    // 0x87496a4140746724: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t742;
    *(uint8_t*)0xfcaa8950e7330db2 = t742;

    // 0x87496a4140746726: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t743;
    *(uint8_t*)0xfcaa8950e7330db2 = t743;

    // 0x87496a4140746728: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t744;
    *(uint8_t*)0xfcaa8950e7330db2 = t744;

    // 0x87496a414074672a: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t745;
    *(uint8_t*)0xfcaa8950e7330db2 = t745;

    // 0x87496a414074672c: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t746;
    *(uint8_t*)0xfcaa8950e7330db2 = t746;

    // 0x87496a414074672e: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t747;
    *(uint8_t*)0xfcaa8950e7330db2 = t747;

    // 0x87496a4140746730: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t748;
    *(uint8_t*)0xfcaa8950e7330db2 = t748;

    // 0x87496a4140746732: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t749;
    *(uint8_t*)0xfcaa8950e7330db2 = t749;

    // 0x87496a4140746734: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t750;
    *(uint8_t*)0xfcaa8950e7330db2 = t750;

    // 0x87496a4140746736: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t751;
    *(uint8_t*)0xfcaa8950e7330db2 = t751;

    // 0x87496a4140746738: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t752;
    *(uint8_t*)0xfcaa8950e7330db2 = t752;

    // 0x87496a414074673a: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t753;
    *(uint8_t*)0xfcaa8950e7330db2 = t753;

    // 0x87496a414074673c: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t754;
    *(uint8_t*)0xfcaa8950e7330db2 = t754;

    // 0x87496a414074673e: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t755;
    *(uint8_t*)0xfcaa8950e7330db2 = t755;

    // 0x87496a4140746740: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t756;
    *(uint8_t*)0xfcaa8950e7330db2 = t756;

    // 0x87496a4140746742: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t757;
    *(uint8_t*)0xfcaa8950e7330db2 = t757;

    // 0x87496a4140746744: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t758;
    *(uint8_t*)0xfcaa8950e7330db2 = t758;

    // 0x87496a4140746746: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t759;
    *(uint8_t*)0xfcaa8950e7330db2 = t759;

    // 0x87496a4140746748: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t760;
    *(uint8_t*)0xfcaa8950e7330db2 = t760;

    // 0x87496a414074674a: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t761;
    *(uint8_t*)0xfcaa8950e7330db2 = t761;

    // 0x87496a414074674c: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t762;
    *(uint8_t*)0xfcaa8950e7330db2 = t762;

    // 0x87496a414074674e: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t763;
    *(uint8_t*)0xfcaa8950e7330db2 = t763;

    // 0x87496a4140746750: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t764;
    *(uint8_t*)0xfcaa8950e7330db2 = t764;

    // 0x87496a4140746752: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t765;
    *(uint8_t*)0xfcaa8950e7330db2 = t765;

    // 0x87496a4140746754: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t766;
    *(uint8_t*)0xfcaa8950e7330db2 = t766;

    // 0x87496a4140746756: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t767;
    *(uint8_t*)0xfcaa8950e7330db2 = t767;

    // 0x87496a4140746758: add byte ptr [rax], al
    *(uint8_t*)0xfcaa8950e7330db2 = t768;
    *(uint8_t*)0xfcaa8950e7330db2 = t768;
```
