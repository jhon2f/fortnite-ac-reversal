# Devirtualized pseudocode — chain driver_1403cbc36

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cbc36` |
| seed | `0xc549a380ab10d2be` |
| insns_emulated | `3738` |
| expected_insns | `1227` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x600000001722` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1120 |
| raw mem_writes | 6457 |
| stmts after lifting | 2754 |
| constant-only writes before fold | 1172 |
| constant-only writes after fold  | 1172 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 681 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x600000001724
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = zext<?>(v3136)
    t3 = zext<?>(v3139)
    t4 = zext<?>(v3150)
    t5 = zext<?>(v3160)
    t6 = zext<?>(v3169)
    t7 = zext<?>(v3197)
    t8 = zext<?>(v3211)
    t9 = concat(0x0, (((~(v3228) & ~(v3232)) == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, ((v3248 == 0) ? 0x1 : 0x0))
   t11 = zext<?>(v3252)
   t12 = zext<?>(v3263)
   t13 = zext<?>(v3272)
   t14 = zext<?>(v3281)
   t15 = zext<?>(v3289)
   t16 = zext<?>(v3298)
   t17 = zext<?>(v3306)
   t18 = zext<?>(v3314)
   t19 = zext<?>(v3331)
   t20 = zext<?>(v3334)
   t21 = concat(extract<63:8>(v3299), (((~(v3344) & ~(v3348)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3352)
   t23 = concat(extract<63:8>(v3353), ((v3366 == 1) ? 0x1 : 0x0))
   t24 = concat(0x0, ((((~(v3228) & ~(v3232)) == 1) ? 0x1 : 0x0) & ((v3366 == 1) ? 0x1 : 0x0)))
   t25 = concat(0x0, (((((~(v3228) & ~(v3232)) == 1) ? 0x1 : 0x0) & ((v3366 == 1) ? 0x1 : 0x0)) | (((~(v3344) & ~(v3348)) == 1) ? 0x1 : 0x0)))
   t26 = concat(extract<63:8>(v3282), ((v3389 == 0) ? 0x1 : 0x0))
   t27 = concat(extract<63:8>(v3299), ((v3389 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, (((v3248 == 0) ? 0x1 : 0x0) & ((v3389 == 1) ? 0x1 : 0x0)))
   t29 = concat(0x0, ((((v3248 == 0) ? 0x1 : 0x0) & ((v3389 == 1) ? 0x1 : 0x0)) | ((v3389 == 0) ? 0x1 : 0x0)))
   t30 = concat(0x0, (((((v3248 == 0) ? 0x1 : 0x0) & ((v3389 == 1) ? 0x1 : 0x0)) | ((v3389 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3334)))
   t31 = concat(0x0, -((((((v3248 == 0) ? 0x1 : 0x0) & ((v3389 == 1) ? 0x1 : 0x0)) | ((v3389 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3334))))
   t32 = concat(0x0, (-((((((v3248 == 0) ? 0x1 : 0x0) & ((v3389 == 1) ? 0x1 : 0x0)) | ((v3389 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3334))) + (((((~(v3228) & ~(v3232)) == 1) ? 0x1 : 0x0) & ((v3366 == 1) ? 0x1 : 0x0)) | (((~(v3344) & ~(v3348)) == 1) ? 0x1 : 0x0))))
   t33 = zext<?>(v3434)
   t34 = zext<?>(v3437)
   t35 = zext<?>(v3445)
   t36 = zext<?>(v3453)
   t37 = (v3463 ^ v3461)
   t38 = (v3465 * v3461)
   t39 = (v3476 >> 0x3c)
   t40 = (v3485 >> 0x20)
   t41 = (v3487 >> (zext<64>(extract<7:0>(v3478)) & 0x3f))
   t42 = (v3494 ^ v3472)
   t43 = (v3510 ^ v3508)
   t44 = (v3512 * v3508)
   t45 = (v3523 >> 0x3c)
   t46 = (v3532 >> 0x20)
   t47 = (v3534 >> (zext<64>(extract<7:0>(v3525)) & 0x3f))
   t48 = (v3501 * v3461)
   t49 = (v3541 ^ v3519)
   t50 = (v3552 * v3508)
   t51 = (v3548 ^ v3559)
   t52 = concat(0x0, ((v3585 == 1) ? 0x1 : 0x0))
   t53 = (v3591 ^ v3589)
   t54 = (v3606 * v3589)
   t55 = (v3617 >> 0x3c)
   t56 = (v3626 >> 0x20)
   t57 = (v3628 >> (zext<64>(extract<7:0>(v3619)) & 0x3f))
   t58 = (v3635 ^ v3613)
   t59 = (v3642 * v3589)
   t60 = (v3649 ^ v3559)
   t61 = concat(0x0, ((v3686 == 1) ? 0x1 : 0x0))
   t62 = (v3692 ^ v3690)
   t63 = (v3694 * v3690)
   t64 = (v3705 >> 0x3c)
   t65 = (v3714 >> 0x20)
   t66 = (v3716 >> (zext<64>(extract<7:0>(v3707)) & 0x3f))
   t67 = zext<?>(v3730)
   t68 = (v3723 ^ v3701)
   t69 = (v3745 * v3690)
   t70 = (v3752 ^ v3559)
   t71 = concat(0x0, ((v3771 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v3786)
   t73 = (v3787 * v2961)
   t74 = (v3129 + v3112)
   t75 = (v3808 - v3798)
   t76 = (v3810 + v2923)
   t77 = (v3826 + v3818)
   t78 = (v3828 + v3794)
   t79 = (v3850 - v3798)
   t80 = (v3852 - v3844)
   t81 = (v3868 + v3860)
   t82 = (v3844 + v3798)
   t83 = (v3878 + v3888)
   t84 = (v4137 & v4124)
   t85 = (v4135 >> 0x19)
   t86 = (v4162 & v4124)
   t87 = (v4314 >> 0x32)
   t88 = (v4704 >> 0x38)
   t89 = (v4651 * v3086)
   t90 = (v4717 >> 0x38)
   t91 = (v4737 >> 0x1c)
   t92 = zext<?>(v4746)
   t93 = zext<?>(v4751)
   t94 = concat(0x0, ((v4772 == 0) ? 0x1 : 0x0))
   t95 = zext<?>(v4776)
   t96 = zext<?>(v4781)
   t97 = concat(extract<63:8>(v4782), ((v4795 == 0) ? 0x1 : 0x0))
   t98 = concat(0x3, ((v4795 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v4823)
  t100 = zext<?>(v4832)
  t101 = zext<?>(v4841)
  t102 = concat(extract<63:8>(v4842), (((v4772 == 0) ? 0x1 : 0x0) & ((v4795 == 1) ? 0x1 : 0x0)))
  t103 = concat(extract<63:8>(v4842), ((((v4772 == 0) ? 0x1 : 0x0) & ((v4795 == 1) ? 0x1 : 0x0)) | ((v4795 == 0) ? 0x1 : 0x0)))
  t104 = zext<?>(v4893)
  t105 = zext<?>(v4904)
  t106 = concat(0x0, (((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v4929)
  t108 = zext<?>(v4940)
  t109 = concat(0x0, (((~(v4950) & ~(v4954)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v4958)
  t111 = zext<?>(v4961)
  t112 = concat(extract<63:8>(v4777), ((v4975 == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, ((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) & ((v4975 == 1) ? 0x1 : 0x0)))
  t114 = concat(0x0, (((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) & ((v4975 == 1) ? 0x1 : 0x0)) | (((~(v4950) & ~(v4954)) == 1) ? 0x1 : 0x0)))
  t115 = (v4993 >> 0x1c)
  t116 = zext<?>(v5002)
  t117 = zext<?>(v5005)
  t118 = zext<?>(v5013)
  t119 = zext<?>(v5016)
  t120 = zext<?>(v5024)
  t121 = zext<?>(v5033)
  t122 = concat(0x0, (((~(v5050) & ~(v5054)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5058)
  t124 = zext<?>(v5067)
  t125 = zext<?>(v5078)
  t126 = concat(extract<63:8>(v5079), (((~(v5088) & ~(v5092)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v5096)
  t128 = concat(extract<63:8>(v5097), ((v5104 == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v4842), (((((v4772 == 0) ? 0x1 : 0x0) & ((v4795 == 1) ? 0x1 : 0x0)) | ((v4795 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4706)))
  t130 = zext<?>(v5137)
  t131 = concat(extract<63:8>(v5138), (extract<7:0>(v5118) - (((((v4772 == 0) ? 0x1 : 0x0) & ((v4795 == 1) ? 0x1 : 0x0)) | ((v4795 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4706))))
  t132 = concat(extract<63:8>(v5138), ((extract<7:0>(v5118) - (((((v4772 == 0) ? 0x1 : 0x0) & ((v4795 == 1) ? 0x1 : 0x0)) | ((v4795 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4706))) + (((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) & ((v4975 == 1) ? 0x1 : 0x0)) | (((~(v4950) & ~(v4954)) == 1) ? 0x1 : 0x0))))
  t133 = concat(0x0, ((((~(v5050) & ~(v5054)) == 1) ? 0x1 : 0x0) & ((v5104 == 1) ? 0x1 : 0x0)))
  t134 = concat(0x0, (((((~(v5050) & ~(v5054)) == 1) ? 0x1 : 0x0) & ((v5104 == 1) ? 0x1 : 0x0)) | (((~(v5088) & ~(v5092)) == 1) ? 0x1 : 0x0)))
  t135 = concat(extract<63:8>(v5138), (((extract<7:0>(v5118) - (((((v4772 == 0) ? 0x1 : 0x0) & ((v4795 == 1) ? 0x1 : 0x0)) | ((v4795 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4706))) + (((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) & ((v4975 == 1) ? 0x1 : 0x0)) | (((~(v4950) & ~(v4954)) == 1) ? 0x1 : 0x0))) + (((((~(v5050) & ~(v5054)) == 1) ? 0x1 : 0x0) & ((v5104 == 1) ? 0x1 : 0x0)) | (((~(v5088) & ~(v5092)) == 1) ? 0x1 : 0x0))))
  t136 = zext<?>(v5178)
  t137 = concat(extract<63:8>(v5179), ((((extract<7:0>(v5118) - (((((v4772 == 0) ? 0x1 : 0x0) & ((v4795 == 1) ? 0x1 : 0x0)) | ((v4795 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4706))) + (((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) & ((v4975 == 1) ? 0x1 : 0x0)) | (((~(v4950) & ~(v4954)) == 1) ? 0x1 : 0x0))) + (((((~(v5050) & ~(v5054)) == 1) ? 0x1 : 0x0) & ((v5104 == 1) ? 0x1 : 0x0)) | (((~(v5088) & ~(v5092)) == 1) ? 0x1 : 0x0))) >> 0x7))
  t138 = (v5188 >> 0x3f)
  t139 = zext<?>(v5197)
  t140 = zext<?>(v5206)
  t141 = zext<?>(v5269)
  t142 = zext<?>(v5291)
  t143 = concat(0x0, v5134)
  t144 = zext<?>(v5340)
  t145 = (v5068 << 0x1c)
  t146 = (v5034 | v5350)
  t147 = zext<?>(v5365)
  t148 = (v5366 << 0x38)
  t149 = (v5357 & v5375)
  t150 = (v5377 | v5368)
  t151 = (v5393 ^ v5391)
  t152 = (v5395 * v5391)
  t153 = (v5406 >> 0x3c)
  t154 = (v5415 >> 0x20)
  t155 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
  t156 = (v5424 ^ v5402)
  t157 = (v5440 ^ v5438)
  t158 = (v5442 * v5438)
  t159 = (v5453 >> 0x3c)
  t160 = (v5462 >> 0x20)
  t161 = (v5464 >> (zext<64>(extract<7:0>(v5455)) & 0x3f))
  t162 = (v5431 * v5391)
  t163 = (v5471 ^ v5449)
  t164 = (v5482 * v5438)
  t165 = (v5478 ^ v5489)
  t166 = (v5502 ^ v5500)
  t167 = (v5504 * v5500)
  t168 = (v5515 >> 0x3c)
  t169 = (v5524 >> 0x20)
  t170 = (v5526 >> (zext<64>(extract<7:0>(v5517)) & 0x3f))
  t171 = (v5540 ^ v5493)
  t172 = (v5533 ^ v5511)
  t173 = (v5549 * v5500)
  t174 = (v5556 ^ v5489)
  t175 = (v5567 ^ v5560)
  t176 = (v5569 | v5542)
  t177 = (v5384 ^ v5583)
  t178 = (v5585 * v5583)
  t179 = (v5596 >> 0x3c)
  t180 = (v5605 >> 0x20)
  t181 = (v5607 >> (zext<64>(extract<7:0>(v5598)) & 0x3f))
  t182 = (v5614 ^ v5592)
  t183 = (v5621 * v5583)
  t184 = (v5628 ^ v5489)
  t185 = (v5639 ^ v5632)
  t186 = concat(extract<63:8>(v5648), (v5134 >> 0x7))
  t187 = concat(extract<63:8>(v5190), (extract<7:0>(v5190) ^ (v5134 >> 0x7)))
  t188 = zext<?>(v5664)
  t189 = concat(extract<63:8>(v5665), (((((extract<7:0>(v5118) - (((((v4772 == 0) ? 0x1 : 0x0) & ((v4795 == 1) ? 0x1 : 0x0)) | ((v4795 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4706))) + (((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) & ((v4975 == 1) ? 0x1 : 0x0)) | (((~(v4950) & ~(v4954)) == 1) ? 0x1 : 0x0))) + (((((~(v5050) & ~(v5054)) == 1) ? 0x1 : 0x0) & ((v5104 == 1) ? 0x1 : 0x0)) | (((~(v5088) & ~(v5092)) == 1) ? 0x1 : 0x0))) >> 0x7) ^ (v5134 >> 0x7)))
  t190 = concat(extract<63:8>(v5665), ((((((extract<7:0>(v5118) - (((((v4772 == 0) ? 0x1 : 0x0) & ((v4795 == 1) ? 0x1 : 0x0)) | ((v4795 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4706))) + (((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) & ((v4975 == 1) ? 0x1 : 0x0)) | (((~(v4950) & ~(v4954)) == 1) ? 0x1 : 0x0))) + (((((~(v5050) & ~(v5054)) == 1) ? 0x1 : 0x0) & ((v5104 == 1) ? 0x1 : 0x0)) | (((~(v5088) & ~(v5092)) == 1) ? 0x1 : 0x0))) >> 0x7) ^ (v5134 >> 0x7)) & (extract<7:0>(v5190) ^ (v5134 >> 0x7))))
  t191 = (v5641 | v5576)
  t192 = concat(extract<63:8>(v5341), ((v5693 == 0) ? 0x1 : 0x0))
  t193 = zext<?>(v5991)
  t194 = (v6007 * v5992)
  t195 = (v6071 * v5992)
  t196 = (v6077 + v6073)
  t197 = zext<?>(v6122)
  t198 = zext<?>(v6130)
  t199 = (v6153 ^ v6151)
  t200 = (v6155 * v6151)
  t201 = (v6166 >> 0x3c)
  t202 = (v6175 >> 0x20)
  t203 = (v6177 >> (zext<64>(extract<7:0>(v6168)) & 0x3f))
  t204 = (v6184 ^ v6162)
  t205 = (v6191 * v6151)
  t206 = (v6198 ^ v3559)
  t207 = (v6226 ^ v6222)
  t208 = (v6228 * v6222)
  t209 = (v6239 >> 0x3c)
  t210 = (v6248 >> 0x20)
  t211 = (v6250 >> (zext<64>(extract<7:0>(v6241)) & 0x3f))
  t212 = (v6257 ^ v6235)
  t213 = (v6273 ^ v6271)
  t214 = (v6275 * v6271)
  t215 = (v6286 >> 0x3c)
  t216 = (v6295 >> 0x20)
  t217 = (v6297 >> (zext<64>(extract<7:0>(v6288)) & 0x3f))
  t218 = (v6264 * v6222)
  t219 = (v6304 ^ v6282)
  t220 = (v6315 * v6271)
  t221 = (v6311 ^ v6322)
  t222 = (v6335 ^ v6333)
  t223 = (v6337 * v6333)
  t224 = (v6348 >> 0x3c)
  t225 = (v6357 >> 0x20)
  t226 = (v6359 >> (zext<64>(extract<7:0>(v6350)) & 0x3f))
  t227 = (v6373 ^ v6326)
  t228 = (v6366 ^ v6344)
  t229 = (v6382 * v6333)
  t230 = (v6389 ^ v6322)
  t231 = (v6400 ^ v6393)
  t232 = (v6402 | v6375)
  t233 = (v6418 ^ v6416)
  t234 = (v6420 * v6416)
  t235 = (v6431 >> 0x3c)
  t236 = (v6440 >> 0x20)
  t237 = (v6442 >> (zext<64>(extract<7:0>(v6433)) & 0x3f))
  t238 = (v6449 ^ v6427)
  t239 = (v6456 * v6416)
  t240 = (v6463 ^ v6322)
  t241 = (v6474 ^ v6467)
  t242 = (v6073 - v6091)
  t243 = (v6491 + v6209)
  t244 = (v6493 + v6483)
  t245 = (v6501 * v6138)
  t246 = (v6483 - v6509)
  t247 = (v6532 + v6524)
  t248 = (v6476 | v6409)
  t249 = concat(0x0, ((v6564 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v6570)
  t251 = (v6224 ^ v6589)
  t252 = (v6591 * v6589)
  t253 = (v6602 >> 0x3c)
  t254 = (v6611 >> 0x20)
  t255 = (v6613 >> (zext<64>(extract<7:0>(v6604)) & 0x3f))
  t256 = (v6620 ^ v6598)
  t257 = (v6627 * v6589)
  t258 = (v6634 ^ v6322)
  t259 = (v6524 + v6638)
  t260 = (v6645 - v6555)
  t261 = (v6655 + v6647)
  t262 = (v6657 * v6571)
  t263 = (v6524 - v6555)
  t264 = (v6867 - v6852)
  t265 = (v6883 + v6875)
  t266 = (v7027 + v7019)
  t267 = (v7037 + v2980)
  t268 = (v7039 + v6087)
  t269 = (v7047 + v6509)
  t270 = (v7055 + v6555)
  t271 = (v7063 + v6852)
  t272 = (v7101 + v7093)
  t273 = (v7103 + 0xfffffffffff8aaa8)
  t274 = (v7134 * v7136)
  t275 = concat(extract<63:8>(v7019), 0x0)
  t276 = concat(extract<63:8>(v7019), 0xf8)
  t277 = (v7174 * v7144)
  t278 = (v7206 - v7196)
  t279 = (v7192 + v7216)
  t280 = (v7144 - v7220)
  t281 = (v7236 - v7196)
  t282 = (v7238 - v7216)
  t283 = (v7138 - v7196)
  t284 = (v7254 - v7216)
  t285 = (v7216 + v7196)
  t286 = (v7228 * v6571)
  t287 = (v7246 - v7278)
  t288 = (v7262 - v7278)
  t289 = (v7270 + v7278)
  t290 = (v7362 - v7355)
  t291 = (v7372 + v7364)
  t292 = (v7439 + v7384)
  t293 = (v7462 + v2792)
  t294 = (v7464 + v7474)
  t295 = (v7500 & v7204)
  t296 = (v7509 - v7502)
  t297 = (v7519 + v7502)
  t298 = (v7502 - v7542)
  t299 = (v7556 * v7542)
  t300 = (v7601 << 0x1c)
  t301 = (v7610 | v7603)
  t302 = (v7612 & v7619)
  t303 = zext<?>(v7628)
  t304 = (v7629 << 0x38)
  t305 = (v7621 | v7631)
  t306 = (v7645 * v7638)
  t307 = (v7638 * v7662)
  t308 = (v7700 * v7708)
  t309 = (v7710 + v7698)
  t310 = (v7722 - v7714)
  t311 = (v7738 - v7714)
  t312 = (v7740 - v7734)
  t313 = (v7767 + v7748)
  t314 = (v7769 * v7172)
  t315 = (v6638 - v7714)
  t316 = (v7794 - v7734)
  t317 = (v7802 - v7779)
  t318 = (v7818 + v7810)
  t319 = (v7119 + v7830)
  t320 = (v7894 + v7875)
  t321 = (v7904 * v7896)
  t322 = zext<?>(v7923)
  t323 = (v7924 + v7875)
  t324 = (v7926 - v7906)
  t325 = (v7906 + v7944)
  t326 = (v7896 - v7948)
  t327 = (v7961 * v7980)
  t328 = (v7828 * v7980)
  t329 = (v7708 * v8014)
  t330 = (v8031 * v8012)
  t331 = (v7830 + v8033)
  t332 = (v8033 - v8041)
  t333 = (v8014 + v8058)
  t334 = (v8066 * v7777)
  t335 = (v8058 - v8074)
  t336 = (v8097 + v8089)
  t337 = (v8089 - v8107)
  t338 = (v8037 + v8122)
  t339 = (v8130 * v7980)
  t340 = (v7980 | v7942)
  t341 = (v8192 * v8190)
  t342 = (v8182 + v8194)
  t343 = (v8198 * v8012)
  t344 = concat(extract<63:8>(v8206), (v5990 ^ 0x1))
  t345 = zext<?>(v8243)
  t346 = (v8244 | v8056)
  t347 = (v8257 ^ v8253)
  t348 = (v8259 * v8253)
  t349 = (v8270 >> 0x3c)
  t350 = (v8279 >> 0x20)
  t351 = (v8281 >> (zext<64>(extract<7:0>(v8272)) & 0x3f))
  t352 = (v8246 * v8216)
  t353 = (v8255 ^ v8310)
  t354 = (v8312 * v8310)
  t355 = (v8334 >> 0x3c)
  t356 = (v8343 >> 0x20)
  t357 = (v8345 >> (zext<64>(extract<7:0>(v8336)) & 0x3f))
  t358 = (v8214 - v8306)
  t359 = (v8397 >> 0x6)
  t360 = (v8370 + v4585)
  t361 = (v8399 + v7875)
  t362 = (v8442 - v7906)
  t363 = (v8450 - v7944)
  t364 = (v8468 + v7734)
  t365 = (v8470 + v7714)
  t366 = (v8478 + v7997)
  t367 = (v8122 - v8138)
  t368 = (v8513 + v8505)
  t369 = (v8548 + v8540)
  t370 = (v8194 + v8560)
  t371 = (v8560 - v3099)
  t372 = (v8595 - v8597)
  t373 = (v8622 - v8597)
  t374 = (v8655 - v8486)
  t375 = (v8702 * v6131)
  t376 = (v8708 - v8306)
  t377 = (v8710 - v8704)
  t378 = (v8306 + v7664)
  t379 = (v8734 - v8704)
  t380 = (v8726 + v8704)
  t381 = (v8736 * v8752)
  t382 = (v8718 - v8754)
  t383 = (v8744 + v8754)
  t384 = (v8799 * v8801)
  t385 = (v8822 * v8801)
  t386 = (v8801 & 0xffffffffffffff00)
  t387 = (v8840 | v8833)
  t388 = (v8849 * v8842)
  t389 = (v8558 - v8208)
  t390 = (v8851 + v8855)
  t391 = zext<?>(v8875)
  t392 = zext<?>(v8885)
  t393 = zext<?>(v8892)
  t394 = zext<?>(v8900)
  t395 = zext<?>(v8905)
  t396 = concat(extract<63:8>(v8906), (extract<7:0>(v8905) ^ 0xc3))
  t397 = concat(extract<63:8>(v8906), ((extract<7:0>(v8905) ^ 0xc3) + 0x20))
  t398 = zext<?>(v8929)
  t399 = (v8930 | v8833)
  t400 = (v8939 * v8932)
  t401 = (v8855 - v8871)
  t402 = (v8945 + v8941)
  t403 = (v8953 * v6131)
  t404 = (v8829 - v8208)
  t405 = (v8965 - v8871)
  t406 = (v8973 - v8961)
  t407 = (v8981 * v8752)
  t408 = (v8562 - v8871)
  t409 = (v8993 - v8208)
  t410 = (v9001 - v8961)
  t411 = (v9009 - v8989)
  t412 = (v8208 + v8803)
  t413 = (v9029 + v8871)
  t414 = (v9037 + v8961)
  t415 = (v9045 + v8989)
  t416 = (v9114 + v7948)
  t417 = (v9116 + v7982)
  t418 = (v9142 + v9140)
  t419 = (v9171 + v2980)
  t420 = (v9181 + v9173)
  t421 = (v9210 + v9212)
  t422 = (v9214 + 0xfffffffffff8aaa8)
  t423 = (v9230 + v8016)
  t424 = (v9232 + v8074)
  t425 = (v9240 + v8107)
  t426 = (v9248 + v8138)
  t427 = (v9282 + v9280)
  t428 = (v9284 + v9222)
  t429 = extract<63:56>(v2048)
  t430 = extract<55:48>(v2048)
  t431 = extract<47:40>(v2048)
  t432 = extract<39:32>(v2048)
  t433 = extract<31:24>(v2048)
  t434 = extract<23:16>(v2048)
  t435 = extract<15:8>(v2048)
  t436 = extract<63:56>(v2050)
  t437 = extract<55:48>(v2050)
  t438 = extract<47:40>(v2050)
  t439 = extract<39:32>(v2050)
  t440 = extract<31:24>(v2050)
  t441 = extract<23:16>(v2050)
  t442 = extract<15:8>(v2050)
  t443 = extract<63:56>(v2054)
  t444 = extract<55:48>(v2054)
  t445 = extract<47:40>(v2054)
  t446 = extract<39:32>(v2054)
  t447 = extract<31:24>(v2054)
  t448 = extract<23:16>(v2054)
  t449 = extract<15:8>(v2054)
  t450 = extract<63:56>(v2058)
  t451 = extract<55:48>(v2058)
  t452 = extract<47:40>(v2058)
  t453 = extract<39:32>(v2058)
  t454 = extract<31:24>(v2058)
  t455 = extract<23:16>(v2058)
  t456 = extract<15:8>(v2058)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2051)
  t465 = extract<55:48>(v2051)
  t466 = extract<47:40>(v2051)
  t467 = extract<39:32>(v2051)
  t468 = extract<31:24>(v2051)
  t469 = extract<23:16>(v2051)
  t470 = extract<15:8>(v2051)
  t471 = extract<63:56>(v2053)
  t472 = extract<55:48>(v2053)
  t473 = extract<47:40>(v2053)
  t474 = extract<39:32>(v2053)
  t475 = extract<31:24>(v2053)
  t476 = extract<23:16>(v2053)
  t477 = extract<15:8>(v2053)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2057)
  t486 = extract<55:48>(v2057)
  t487 = extract<47:40>(v2057)
  t488 = extract<39:32>(v2057)
  t489 = extract<31:24>(v2057)
  t490 = extract<23:16>(v2057)
  t491 = extract<15:8>(v2057)
  t492 = extract<63:56>(v2403)
  t493 = extract<55:48>(v2403)
  t494 = extract<47:40>(v2403)
  t495 = extract<39:32>(v2403)
  t496 = extract<31:24>(v2403)
  t497 = extract<23:16>(v2403)
  t498 = extract<15:8>(v2403)
  t499 = extract<63:56>(v2059)
  t500 = extract<55:48>(v2059)
  t501 = extract<47:40>(v2059)
  t502 = extract<39:32>(v2059)
  t503 = extract<31:24>(v2059)
  t504 = extract<23:16>(v2059)
  t505 = extract<15:8>(v2059)
  t506 = extract<63:56>(v2049)
  t507 = extract<55:48>(v2049)
  t508 = extract<47:40>(v2049)
  t509 = extract<39:32>(v2049)
  t510 = extract<31:24>(v2049)
  t511 = extract<23:16>(v2049)
  t512 = extract<15:8>(v2049)
  t513 = extract<63:56>(v2792)
  t514 = extract<55:48>(v2792)
  t515 = extract<47:40>(v2792)
  t516 = extract<39:32>(v2792)
  t517 = extract<31:24>(v2792)
  t518 = extract<23:16>(v2792)
  t519 = extract<15:8>(v2792)
  t520 = extract<63:56>(v2993)
  t521 = extract<55:48>(v2993)
  t522 = extract<47:40>(v2993)
  t523 = extract<39:32>(v2993)
  t524 = extract<31:24>(v2993)
  t525 = extract<23:16>(v2993)
  t526 = extract<15:8>(v2993)
  t527 = extract<63:56>(v3006)
  t528 = extract<55:48>(v3006)
  t529 = extract<47:40>(v3006)
  t530 = extract<39:32>(v3006)
  t531 = extract<31:24>(v3006)
  t532 = extract<23:16>(v3006)
  t533 = extract<15:8>(v3006)
  t534 = extract<63:56>(v3047)
  t535 = extract<55:48>(v3047)
  t536 = extract<47:40>(v3047)
  t537 = extract<39:32>(v3047)
  t538 = extract<31:24>(v3047)
  t539 = extract<23:16>(v3047)
  t540 = extract<15:8>(v3047)
  t541 = extract<63:56>(v3073)
  t542 = extract<55:48>(v3073)
  t543 = extract<47:40>(v3073)
  t544 = extract<39:32>(v3073)
  t545 = extract<31:24>(v3073)
  t546 = extract<23:16>(v3073)
  t547 = extract<15:8>(v3073)
  t548 = extract<63:56>(v3086)
  t549 = extract<55:48>(v3086)
  t550 = extract<47:40>(v3086)
  t551 = extract<39:32>(v3086)
  t552 = extract<31:24>(v3086)
  t553 = extract<23:16>(v3086)
  t554 = extract<15:8>(v3086)
  t555 = extract<63:56>(v3099)
  t556 = extract<55:48>(v3099)
  t557 = extract<47:40>(v3099)
  t558 = extract<39:32>(v3099)
  t559 = extract<31:24>(v3099)
  t560 = extract<23:16>(v3099)
  t561 = extract<15:8>(v3099)
  t562 = extract<63:56>(v3112)
  t563 = extract<55:48>(v3112)
  t564 = extract<47:40>(v3112)
  t565 = extract<39:32>(v3112)
  t566 = extract<31:24>(v3112)
  t567 = extract<23:16>(v3112)
  t568 = extract<15:8>(v3112)
  t569 = extract<31:0>(v3032)
  t570 = -(v3136)
  t571 = (v3139 & 0x7fff)
  t572 = -(extract<31:0>(v3032))
  t573 = (v3160 & 0x7fff)
  t574 = extract<63:56>(v3032)
  t575 = extract<55:48>(v3032)
  t576 = extract<47:40>(v3032)
  t577 = extract<39:32>(v3032)
  t578 = extract<31:24>(v3032)
  t579 = extract<23:16>(v3032)
  t580 = extract<15:8>(v3032)
  t581 = (v3197 >> 0xf)
  t582 = (extract<15:0>(v3150) - extract<15:0>(v3169))
  t583 = (v3211 + extract<31:0>(v3250))
  t584 = -(v3252)
  t585 = (v3272 & 0x7fff)
  t586 = (v3263 + extract<31:0>(v3234))
  t587 = (0x7fff & v3289)
  t588 = (v3289 << 0xf)
  t589 = (v3306 | v3169)
  t590 = (v3331 >> 0x1e)
  t591 = (extract<15:0>(v3281) - extract<15:0>(v3298))
  t592 = extract<31:0>(v3234)
  t593 = (v3352 & 0x7fff)
  t594 = (-((((((v3248 == 0) ? 0x1 : 0x0) & ((v3389 == 1) ? 0x1 : 0x0)) | ((v3389 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3334))) + (((((~(v3228) & ~(v3232)) == 1) ? 0x1 : 0x0) & ((v3366 == 1) ? 0x1 : 0x0)) | (((~(v3344) & ~(v3348)) == 1) ? 0x1 : 0x0)))
  t595 = zext<?>(v3433)
  t596 = (v3434 << 0x1e)
  t597 = (v3314 & 0x3fffffff)
  t598 = (v3445 | v3437)
  t599 = (v3563 - v3570)
  t600 = extract<63:56>(v3454)
  t601 = extract<55:48>(v3454)
  t602 = extract<47:40>(v3454)
  t603 = extract<39:32>(v3454)
  t604 = extract<31:24>(v3453)
  t605 = extract<23:16>(v3453)
  t606 = extract<15:8>(v3453)
  t607 = extract<63:56>(v3559)
  t608 = extract<55:48>(v3559)
  t609 = extract<47:40>(v3559)
  t610 = extract<39:32>(v3559)
  t611 = extract<31:24>(v3559)
  t612 = extract<23:16>(v3559)
  t613 = extract<15:8>(v3559)
  t614 = (v3653 - v3671)
  t615 = (extract<31:0>(v3688) & extract<31:0>(v3587))
  t616 = extract<31:24>(v3730)
  t617 = extract<23:16>(v3730)
  t618 = extract<15:8>(v3730)
  t619 = (v3756 - v3763)
  t620 = extract<31:0>(v3775)
  t621 = (v3730 & extract<31:0>(v3775))
  t622 = extract<63:56>(v3892)
  t623 = extract<55:48>(v3892)
  t624 = extract<47:40>(v3892)
  t625 = extract<39:32>(v3892)
  t626 = extract<31:24>(v3892)
  t627 = extract<23:16>(v3892)
  t628 = extract<15:8>(v3892)
  t629 = extract<63:56>(v4719)
  t630 = extract<55:48>(v4719)
  t631 = extract<47:40>(v4719)
  t632 = extract<39:32>(v4719)
  t633 = extract<31:24>(v4719)
  t634 = extract<23:16>(v4719)
  t635 = extract<15:8>(v4719)
  t636 = extract<31:0>(v4702)
  t637 = -(v4746)
  t638 = (v4751 & 0xfffffff)
  t639 = extract<31:0>((v4739 + v4774))
  t640 = -(v4776)
  t641 = (v4781 & 0xfffffff)
  t642 = -(extract<31:0>(v4739))
  t643 = (v4823 - extract<31:0>(v4774))
  t644 = extract<31:0>(v4774)
  t645 = -(extract<31:0>(v4749))
  t646 = (v4893 & 0xfffffff)
  t647 = -(v4904)
  t648 = (v4832 + extract<31:0>(v4927))
  t649 = (v4929 & 0xfffffff)
  t650 = -(v4940)
  t651 = extract<31:0>(v4927)
  t652 = (v4958 - v4776)
  t653 = (v4961 & 0xfffffff)
  t654 = extract<31:0>(v4995)
  t655 = (v5002 & 0xfffffff)
  t656 = extract<31:0>(v4713)
  t657 = (v5013 & 0xfffffff)
  t658 = (v4893 + extract<31:0>(v4713))
  t659 = (v5024 & 0xfffffff)
  t660 = (v4904 - v5033)
  t661 = (v4929 + extract<31:0>(v4995))
  t662 = (v5058 + extract<31:0>(v5056))
  t663 = (v5067 & 0xfffffff)
  t664 = (v4940 - v5078)
  t665 = extract<31:0>((v5056 + v4995))
  t666 = (v5096 & 0xfffffff)
  t667 = extract<63:56>(v5118)
  t668 = extract<55:48>(v5118)
  t669 = extract<47:40>(v5118)
  t670 = extract<39:32>(v5118)
  t671 = extract<31:24>(v5118)
  t672 = extract<23:16>(v5118)
  t673 = extract<15:8>(v5118)
  t674 = extract<31:0>(v5118)
  t675 = extract<31:0>(v5170)
  t676 = (v5197 & 0xfffffff)
  t677 = extract<63:56>(v5207)
  t678 = extract<55:48>(v5207)
  t679 = extract<47:40>(v5207)
  t680 = extract<39:32>(v5207)
  t681 = extract<31:24>(v5206)
  t682 = extract<23:16>(v5206)
  t683 = extract<15:8>(v5206)
  t684 = extract<63:56>(v5270)
  t685 = extract<55:48>(v5270)
  t686 = extract<47:40>(v5270)
  t687 = extract<39:32>(v5270)
  t688 = extract<31:24>(v4995)
  t689 = extract<23:16>(v4995)
  t690 = extract<15:8>(v4995)
  t691 = (0xfffffff & v5269)
  t692 = extract<31:0>(v5332)
  t693 = (((extract<7:0>(v5118) - (((((v4772 == 0) ? 0x1 : 0x0) & ((v4795 == 1) ? 0x1 : 0x0)) | ((v4795 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4706))) + (((((~(v4921) & ~(v4925)) == 1) ? 0x1 : 0x0) & ((v4975 == 1) ? 0x1 : 0x0)) | (((~(v4950) & ~(v4954)) == 1) ? 0x1 : 0x0))) + (((((~(v5050) & ~(v5054)) == 1) ? 0x1 : 0x0) & ((v5104 == 1) ? 0x1 : 0x0)) | (((~(v5088) & ~(v5092)) == 1) ? 0x1 : 0x0)))
  t694 = zext<?>(v5364)
  t695 = extract<31:0>(v5181)
  t696 = zext<?>(v5990)
  t697 = extract<63:56>(v5992)
  t698 = extract<55:48>(v5992)
  t699 = extract<47:40>(v5992)
  t700 = extract<39:32>(v5992)
  t701 = extract<31:24>(v5991)
  t702 = extract<23:16>(v5991)
  t703 = extract<15:8>(v5991)
  t704 = extract<63:56>(v6015)
  t705 = extract<55:48>(v6015)
  t706 = extract<47:40>(v6015)
  t707 = extract<39:32>(v6015)
  t708 = extract<31:24>(v6015)
  t709 = extract<23:16>(v6015)
  t710 = extract<15:8>(v6015)
  t711 = extract<63:56>(v6087)
  t712 = extract<55:48>(v6087)
  t713 = extract<47:40>(v6087)
  t714 = extract<39:32>(v6087)
  t715 = extract<31:24>(v6087)
  t716 = extract<23:16>(v6087)
  t717 = extract<15:8>(v6087)
  t718 = (0x1 & extract<31:0>(v3775))
  t719 = (v6122 & v3730)
  t720 = extract<63:56>(v6131)
  t721 = extract<55:48>(v6131)
  t722 = extract<47:40>(v6131)
  t723 = extract<39:32>(v6131)
  t724 = extract<31:24>(v6130)
  t725 = extract<23:16>(v6130)
  t726 = extract<15:8>(v6130)
  t727 = extract<63:56>(v6202)
  t728 = extract<55:48>(v6202)
  t729 = extract<47:40>(v6202)
  t730 = extract<39:32>(v6202)
  t731 = extract<31:24>(v6202)
  t732 = extract<23:16>(v6202)
  t733 = extract<15:8>(v6202)
  t734 = (extract<31:0>(v6568) & 0x1)
  t735 = extract<63:56>(v6571)
  t736 = extract<55:48>(v6571)
  t737 = extract<47:40>(v6571)
  t738 = extract<39:32>(v6571)
  t739 = extract<31:24>(v6570)
  t740 = extract<23:16>(v6570)
  t741 = extract<15:8>(v6570)
  t742 = extract<63:56>(v7111)
  t743 = extract<55:48>(v7111)
  t744 = extract<47:40>(v7111)
  t745 = extract<39:32>(v7111)
  t746 = extract<31:24>(v7111)
  t747 = extract<23:16>(v7111)
  t748 = extract<15:8>(v7111)
  t749 = extract<63:56>(v7174)
  t750 = extract<55:48>(v7174)
  t751 = extract<47:40>(v7174)
  t752 = extract<39:32>(v7174)
  t753 = extract<63:56>(v7332)
  t754 = extract<55:48>(v7332)
  t755 = extract<47:40>(v7332)
  t756 = extract<39:32>(v7332)
  t757 = extract<31:24>(v7332)
  t758 = extract<23:16>(v7332)
  t759 = extract<15:8>(v7332)
  t760 = extract<63:56>(v7443)
  t761 = extract<55:48>(v7443)
  t762 = extract<47:40>(v7443)
  t763 = extract<39:32>(v7443)
  t764 = extract<31:24>(v7443)
  t765 = extract<23:16>(v7443)
  t766 = extract<15:8>(v7443)
  t767 = extract<63:56>(v7481)
  t768 = extract<55:48>(v7481)
  t769 = extract<47:40>(v7481)
  t770 = extract<39:32>(v7481)
  t771 = extract<31:24>(v7481)
  t772 = extract<23:16>(v7481)
  t773 = extract<15:8>(v7481)
  t774 = extract<63:56>(v7523)
  t775 = extract<55:48>(v7523)
  t776 = extract<47:40>(v7523)
  t777 = extract<39:32>(v7523)
  t778 = extract<31:24>(v7523)
  t779 = extract<23:16>(v7523)
  t780 = extract<15:8>(v7523)
  t781 = extract<63:56>(v7582)
  t782 = extract<55:48>(v7582)
  t783 = extract<47:40>(v7582)
  t784 = extract<39:32>(v7582)
  t785 = extract<31:24>(v7582)
  t786 = extract<23:16>(v7582)
  t787 = extract<15:8>(v7582)
  t788 = zext<?>(v5347)
  t789 = extract<63:56>(v7647)
  t790 = extract<55:48>(v7647)
  t791 = extract<47:40>(v7647)
  t792 = extract<39:32>(v7647)
  t793 = extract<31:24>(v7647)
  t794 = extract<23:16>(v7647)
  t795 = extract<15:8>(v7647)
  t796 = extract<63:56>(v7664)
  t797 = extract<55:48>(v7664)
  t798 = extract<47:40>(v7664)
  t799 = extract<39:32>(v7664)
  t800 = extract<31:24>(v7664)
  t801 = extract<23:16>(v7664)
  t802 = extract<15:8>(v7664)
  t803 = extract<63:56>(v7734)
  t804 = extract<55:48>(v7734)
  t805 = extract<47:40>(v7734)
  t806 = extract<39:32>(v7734)
  t807 = extract<31:24>(v7734)
  t808 = extract<23:16>(v7734)
  t809 = extract<15:8>(v7734)
  t810 = extract<63:56>(v7779)
  t811 = extract<55:48>(v7779)
  t812 = extract<47:40>(v7779)
  t813 = extract<39:32>(v7779)
  t814 = extract<31:24>(v7779)
  t815 = extract<23:16>(v7779)
  t816 = extract<15:8>(v7779)
  t817 = extract<63:56>(v7832)
  t818 = extract<55:48>(v7832)
  t819 = extract<47:40>(v7832)
  t820 = extract<39:32>(v7832)
  t821 = extract<31:24>(v7832)
  t822 = extract<23:16>(v7832)
  t823 = extract<15:8>(v7832)
  t824 = extract<63:56>(v7906)
  t825 = extract<55:48>(v7906)
  t826 = extract<47:40>(v7906)
  t827 = extract<39:32>(v7906)
  t828 = extract<31:24>(v7906)
  t829 = extract<23:16>(v7906)
  t830 = extract<15:8>(v7906)
  t831 = extract<31:0>(v7921)
  t832 = extract<63:56>(v7948)
  t833 = extract<55:48>(v7948)
  t834 = extract<47:40>(v7948)
  t835 = extract<39:32>(v7948)
  t836 = extract<31:24>(v7948)
  t837 = extract<23:16>(v7948)
  t838 = extract<15:8>(v7948)
  t839 = extract<63:56>(v7961)
  t840 = extract<55:48>(v7961)
  t841 = extract<47:40>(v7961)
  t842 = extract<39:32>(v7961)
  t843 = extract<31:24>(v7961)
  t844 = extract<23:16>(v7961)
  t845 = extract<15:8>(v7961)
  t846 = extract<63:56>(v7982)
  t847 = extract<55:48>(v7982)
  t848 = extract<47:40>(v7982)
  t849 = extract<39:32>(v7982)
  t850 = extract<31:24>(v7982)
  t851 = extract<23:16>(v7982)
  t852 = extract<15:8>(v7982)
  t853 = extract<63:56>(v7997)
  t854 = extract<55:48>(v7997)
  t855 = extract<47:40>(v7997)
  t856 = extract<39:32>(v7997)
  t857 = extract<31:24>(v7997)
  t858 = extract<23:16>(v7997)
  t859 = extract<15:8>(v7997)
  t860 = extract<63:56>(v8016)
  t861 = extract<55:48>(v8016)
  t862 = extract<47:40>(v8016)
  t863 = extract<39:32>(v8016)
  t864 = extract<31:24>(v8016)
  t865 = extract<23:16>(v8016)
  t866 = extract<15:8>(v8016)
  t867 = extract<63:56>(v8041)
  t868 = extract<55:48>(v8041)
  t869 = extract<47:40>(v8041)
  t870 = extract<39:32>(v8041)
  t871 = extract<31:24>(v8041)
  t872 = extract<23:16>(v8041)
  t873 = extract<15:8>(v8041)
  t874 = extract<63:56>(v8074)
  t875 = extract<55:48>(v8074)
  t876 = extract<47:40>(v8074)
  t877 = extract<39:32>(v8074)
  t878 = extract<31:24>(v8074)
  t879 = extract<23:16>(v8074)
  t880 = extract<15:8>(v8074)
  t881 = extract<63:56>(v8107)
  t882 = extract<55:48>(v8107)
  t883 = extract<47:40>(v8107)
  t884 = extract<39:32>(v8107)
  t885 = extract<31:24>(v8107)
  t886 = extract<23:16>(v8107)
  t887 = extract<15:8>(v8107)
  t888 = extract<63:56>(v8138)
  t889 = extract<55:48>(v8138)
  t890 = extract<47:40>(v8138)
  t891 = extract<39:32>(v8138)
  t892 = extract<31:24>(v8138)
  t893 = extract<23:16>(v8138)
  t894 = extract<15:8>(v8138)
  t895 = extract<63:56>(v8153)
  t896 = extract<55:48>(v8153)
  t897 = extract<47:40>(v8153)
  t898 = extract<39:32>(v8153)
  t899 = extract<31:24>(v8153)
  t900 = extract<23:16>(v8153)
  t901 = extract<15:8>(v8153)
  t902 = extract<63:56>(v8216)
  t903 = extract<55:48>(v8216)
  t904 = extract<47:40>(v8216)
  t905 = extract<39:32>(v8216)
  t906 = extract<31:24>(v8216)
  t907 = extract<23:16>(v8216)
  t908 = extract<15:8>(v8216)
  t909 = (v5990 ^ 0x1)
  t910 = zext<?>(v8242)
  t911 = extract<63:56>(v8288)
  t912 = extract<55:48>(v8288)
  t913 = extract<47:40>(v8288)
  t914 = extract<39:32>(v8288)
  t915 = extract<31:24>(v8288)
  t916 = extract<23:16>(v8288)
  t917 = extract<15:8>(v8288)
  t918 = extract<63:56>(v8319)
  t919 = extract<55:48>(v8319)
  t920 = extract<47:40>(v8319)
  t921 = extract<39:32>(v8319)
  t922 = extract<31:24>(v8319)
  t923 = extract<23:16>(v8319)
  t924 = extract<15:8>(v8319)
  t925 = extract<63:56>(v8352)
  t926 = extract<55:48>(v8352)
  t927 = extract<47:40>(v8352)
  t928 = extract<39:32>(v8352)
  t929 = extract<31:24>(v8352)
  t930 = extract<23:16>(v8352)
  t931 = extract<15:8>(v8352)
  t932 = extract<63:56>(v8370)
  t933 = extract<55:48>(v8370)
  t934 = extract<47:40>(v8370)
  t935 = extract<39:32>(v8370)
  t936 = extract<31:24>(v8370)
  t937 = extract<23:16>(v8370)
  t938 = extract<15:8>(v8370)
  t939 = extract<63:56>(v8423)
  t940 = extract<55:48>(v8423)
  t941 = extract<47:40>(v8423)
  t942 = extract<39:32>(v8423)
  t943 = extract<31:24>(v8423)
  t944 = extract<23:16>(v8423)
  t945 = extract<15:8>(v8423)
  t946 = extract<63:56>(v8486)
  t947 = extract<55:48>(v8486)
  t948 = extract<47:40>(v8486)
  t949 = extract<39:32>(v8486)
  t950 = extract<31:24>(v8486)
  t951 = extract<23:16>(v8486)
  t952 = extract<15:8>(v8486)
  t953 = extract<63:56>(v8778)
  t954 = extract<55:48>(v8778)
  t955 = extract<47:40>(v8778)
  t956 = extract<39:32>(v8778)
  t957 = extract<31:24>(v8778)
  t958 = extract<23:16>(v8778)
  t959 = extract<15:8>(v8778)
  t960 = (extract<31:0>(v8266) ^ extract<31:0>(v8288))
  t961 = (0x11db6d67 * v8875)
  t962 = (extract<31:0>(v8890) ^ extract<31:0>(v8352))
  t963 = (0x5499d139 * v8892)
  t964 = (v8900 ^ v8885)
  t965 = ((extract<7:0>(v8905) ^ 0xc3) + 0x20)
  t966 = zext<?>(v8928)
  t967 = extract<63:56>(v9061)
  t968 = extract<55:48>(v9061)
  t969 = extract<47:40>(v9061)
  t970 = extract<39:32>(v9061)
  t971 = extract<31:24>(v9061)
  t972 = extract<23:16>(v9061)
  t973 = extract<15:8>(v9061)
  t974 = extract<63:56>(v9080)
  t975 = extract<55:48>(v9080)
  t976 = extract<47:40>(v9080)
  t977 = extract<39:32>(v9080)
  t978 = extract<31:24>(v9080)
  t979 = extract<23:16>(v9080)
  t980 = extract<15:8>(v9080)
  t981 = extract<63:56>(v9095)
  t982 = extract<55:48>(v9095)
  t983 = extract<47:40>(v9095)
  t984 = extract<39:32>(v9095)
  t985 = extract<31:24>(v9095)
  t986 = extract<23:16>(v9095)
  t987 = extract<15:8>(v9095)
  t988 = extract<63:56>(v9152)
  t989 = extract<55:48>(v9152)
  t990 = extract<47:40>(v9152)
  t991 = extract<39:32>(v9152)
  t992 = extract<31:24>(v9152)
  t993 = extract<23:16>(v9152)
  t994 = extract<15:8>(v9152)
  t995 = extract<63:56>(v9191)
  t996 = extract<55:48>(v9191)
  t997 = extract<47:40>(v9191)
  t998 = extract<39:32>(v9191)
  t999 = extract<31:24>(v9191)
  t1000 = extract<23:16>(v9191)
  t1001 = extract<15:8>(v9191)
  t1002 = (vip_ctx_200 + extract<7:0>(v9360))
  t1003 = ((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1004 = (((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1005 = ((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1006 = (((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1007 = ((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1008 = (((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1009 = ((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1010 = (((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1011 = ((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1012 = (((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1013 = ((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1014 = (((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1015 = ((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1016 = (((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1017 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1018 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1019 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1020 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1021 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1022 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1023 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1024 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1025 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1026 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1027 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1028 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1029 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1030 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1031 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1032 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1033 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1034 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1035 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1036 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1037 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1038 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1039 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1040 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1041 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1042 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
  t1043 = ((((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360)) + extract<7:0>(v9360))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14135da11: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141574952: mov rbp, rsp
    rbp = v2770;

    // 0x14157495c: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141574964: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141574973: sub rdx, rdi
    rdx = t1;

    // 0x14157498c: mov rsi, rcx
    rsi = v2834;

    // 0x141574993: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1415749d1: imul rcx, rdx
    rcx = v2798;

    // 0x141574a04: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141574a0f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141574a18: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141574a2d: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141574a32: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141574a41: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141574a50: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141574a5f: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141574a6e: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141574a7d: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141574a8c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141574aa8: mov r15d, esi
    r15 = t2;

    // 0x141574aab: neg r15d
    r15 = t3;

    // 0x141574ab4: and r15d, r8d
    r15 = t4;

    // 0x141574aba: sub r14d, esi
    r14 = t5;

    // 0x141574abd: and r14d, r8d
    r14 = t6;

    // 0x141574ace: mov ebx, esi
    rbx = t7;

    // 0x141574ad7: shr ebx, 0xf
    rbx = t8;

    // 0x141574ae0: seta cl
    rcx = t9;

    // 0x141574ae8: setne dl
    rdx = t10;

    // 0x141574aeb: add ebx, edx
    rbx = t11;

    // 0x141574af0: sub edi, ebx
    rdi = t12;

    // 0x141574af2: neg ebx
    rbx = t13;

    // 0x141574af4: and ebx, r8d
    rbx = t14;

    // 0x141574af7: add edi, ecx
    rdi = t15;

    // 0x141574af9: and r8d, edi
    r8 = t16;

    // 0x141574afc: shl edi, 0xf
    rdi = t17;

    // 0x141574aff: or edi, r14d
    rdi = t18;

    // 0x141574b09: mov r15d, esi
    r15 = t19;

    // 0x141574b0c: shr r15d, 0x1e
    r15 = t20;

    // 0x141574b14: seta r8b
    r8 = t21;

    // 0x141574b18: add r11d, ecx
    r11 = t22;

    // 0x141574b22: sete r11b
    r11 = t23;

    // 0x141574b26: and cl, r11b
    rcx = t24;

    // 0x141574b29: or cl, r8b
    rcx = t25;

    // 0x141574b2e: setne bl
    rbx = t26;

    // 0x141574b31: sete r8b
    r8 = t27;

    // 0x141574b35: and dl, r8b
    rdx = t28;

    // 0x141574b38: or dl, bl
    rdx = t29;

    // 0x141574b3a: add dl, r15b
    rdx = t30;

    // 0x141574b3d: sub r14b, dl
    r14 = t31;

    // 0x141574b40: add r14b, cl
    r14 = t32;

    // 0x141574b43: movzx ecx, r14b
    rcx = t33;

    // 0x141574b47: shl ecx, 0x1e
    rcx = t34;

    // 0x141574b4a: and edi, 0x3fffffff
    rdi = t35;

    // 0x141574b50: or edi, ecx
    rdi = t36;

    // 0x141574b5c: mov r11, rdi
    r11 = v3454;

    // 0x141574b5f: xor r11, rdx
    r11 = t37;

    // 0x141574b62: imul r11, rdx
    r11 = t38;

    // 0x141574b66: mov rcx, r11
    rcx = v3472;

    // 0x141574b69: shr rcx, 0x3c
    rcx = t39;

    // 0x141574b6d: mov r8, r11
    r8 = v3472;

    // 0x141574b70: shr r8, 0x20
    r8 = t40;

    // 0x141574b74: shr r8, cl
    r8 = t41;

    // 0x141574b77: xor r8, r11
    r8 = t42;

    // 0x141574b84: mov rbx, rdi
    rbx = v3454;

    // 0x141574b87: xor rbx, r11
    rbx = t43;

    // 0x141574b8a: imul rbx, r11
    rbx = t44;

    // 0x141574b8e: mov rcx, rbx
    rcx = v3519;

    // 0x141574b91: shr rcx, 0x3c
    rcx = t45;

    // 0x141574b95: mov rax, rbx
    rax = v3519;

    // 0x141574b98: shr rax, 0x20
    rax = t46;

    // 0x141574b9c: shr rax, cl
    rax = t47;

    // 0x141574b9f: imul r8, rdx
    r8 = t48;

    // 0x141574ba3: xor rax, rbx
    rax = t49;

    // 0x141574ba6: imul rax, r11
    rax = t50;

    // 0x141574baa: xor r8, rax
    r8 = t51;

    // 0x141574bbc: sete dl
    rdx = t52;

    // 0x141574bc9: mov r11, rdi
    r11 = v3454;

    // 0x141574bcc: mov rsi, rdi
    rsi = v3454;

    // 0x141574bd6: xor r11, r8
    r11 = t53;

    // 0x141574bd9: imul r11, r8
    r11 = t54;

    // 0x141574bdd: mov rcx, r11
    rcx = v3613;

    // 0x141574be0: shr rcx, 0x3c
    rcx = t55;

    // 0x141574be4: mov rbx, r11
    rbx = v3613;

    // 0x141574be7: shr rbx, 0x20
    rbx = t56;

    // 0x141574beb: shr rbx, cl
    rbx = t57;

    // 0x141574bee: xor rbx, r11
    rbx = t58;

    // 0x141574bf1: imul rbx, r8
    rbx = t59;

    // 0x141574bf5: xor rbx, rax
    rbx = t60;

    // 0x141574c0b: sete dil
    rdi = t61;

    // 0x141574c19: mov r11, rsi
    r11 = v3593;

    // 0x141574c1c: xor r11, r8
    r11 = t62;

    // 0x141574c1f: imul r11, r8
    r11 = t63;

    // 0x141574c23: mov rcx, r11
    rcx = v3701;

    // 0x141574c26: shr rcx, 0x3c
    rcx = t64;

    // 0x141574c2a: mov rbx, r11
    rbx = v3701;

    // 0x141574c2d: shr rbx, 0x20
    rbx = t65;

    // 0x141574c31: shr rbx, cl
    rbx = t66;

    // 0x141574c34: and edi, edx
    rdi = t67;

    // 0x141574c39: xor rbx, r11
    rbx = t68;

    // 0x141574c3c: imul rbx, r8
    rbx = t69;

    // 0x141574c40: xor rbx, rax
    rbx = t70;

    // 0x141574c55: sete al
    rax = t71;

    // 0x141574c5e: mov ecx, edi
    rcx = t67;

    // 0x141574c60: and ecx, eax
    rcx = t72;

    // 0x141574c62: imul rcx, qword ptr [rbp - 0x10]
    rcx = t73;

    // 0x141574c67: add r9, qword ptr [rbp - 0x60]
    r9 = t74;

    // 0x141574c6b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2849;

    // 0x141574c6f: mov rdx, rdi
    rdx = v3806;

    // 0x141574c72: sub rdx, r9
    rdx = t75;

    // 0x141574c75: add rdx, r10
    rdx = t76;

    // 0x141574c82: add r8, rdx
    r8 = t77;

    // 0x141574c85: add r8, rcx
    r8 = t78;

    // 0x141574c88: imul r8, qword ptr [rbp - 0x58]
    r8 = v3836;

    // 0x141574c94: mov rcx, rsi
    rcx = v3848;

    // 0x141574c97: sub rcx, r9
    rcx = t79;

    // 0x141574c9a: sub rcx, r8
    rcx = t80;

    // 0x141574ca7: add rdx, rcx
    rdx = t81;

    // 0x141574caa: add r8, r9
    r8 = t82;

    // 0x141574cad: mov rax, qword ptr [rbp - 0x30]
    rax = v2834;

    // 0x141574cb1: imul rdx, rax
    rdx = v3870;

    // 0x141574cb5: add r8, rdx
    r8 = t83;

    // 0x141574ce0: imul rcx, rax
    rcx = v3949;

    // 0x141574d25: mov rax, qword ptr [rbp - 8]
    rax = v2932;

    // 0x141574d3c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3060;

    // 0x141574d53: add rdx, r8
    rdx = v4053;

    // 0x141574d6f: mov r8, rsi
    r8 = v4061;

    // 0x141574d75: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2792;

    // 0x141574d79: mov rcx, rdi
    rcx = v4135;

    // 0x141574d7c: and rcx, rax
    rcx = t84;

    // 0x141574d7f: mov rbx, rsi
    rbx = v4061;

    // 0x141574d89: shr rdi, 0x19
    rdi = t85;

    // 0x141574d8d: and rdi, rax
    rdi = t86;

    // 0x141574d97: mov r11, rcx
    r11 = v4139;

    // 0x141574da1: mov r12, rcx
    r12 = v4139;

    // 0x141574db0: mov rcx, r11
    rcx = v4217;

    // 0x141574db7: mov r14, rdi
    r14 = v4169;

    // 0x141574dbe: mov r13, r14
    r13 = v4232;

    // 0x141574dc5: add r13, r12
    r13 = v4213;

    // 0x141574dc8: mov r15, r13
    r15 = v4245;

    // 0x141574dcb: add r13, rcx
    r13 = v4223;

    // 0x141574dde: mov rdx, r13
    rdx = v4255;

    // 0x141574de1: mov r8, qword ptr [rbp - 0x38]
    r8 = v3019;

    // 0x141574de5: lea r9, [r8 + r13]
    r9 = v4281;

    // 0x141574dec: add r13, r13
    r13 = v4285;

    // 0x141574def: mov r10, r9
    r10 = v4283;

    // 0x141574df2: sub r9, r13
    r9 = v4283;

    // 0x141574df8: mov rax, qword ptr [rbp - 0x28]
    rax = v2792;

    // 0x141574dfc: shr rax, 0x32
    rax = t87;

    // 0x141574e04: mov rsi, qword ptr [rbp - 8]
    rsi = v4105;

    // 0x141574e25: mov rdx, r8
    rdx = v4281;

    // 0x141574e33: mov rsi, rcx
    rsi = v4272;

    // 0x141574e9d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3892;

    // 0x141574eb6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2794;

    // 0x141574efa: add rdx, rsi
    rdx = v4585;

    // 0x141574f01: mov rax, rdi
    rax = v4576;

    // 0x141574f0c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2993;

    // 0x141574f10: mov r11, rdx
    r11 = v4702;

    // 0x141574f13: shr r11, 0x38
    r11 = t88;

    // 0x141574f17: imul r13, qword ptr [rbp - 0xb0]
    r13 = t89;

    // 0x141574f1f: mov rax, r13
    rax = v4713;

    // 0x141574f22: shr rax, 0x38
    rax = t90;

    // 0x141574f2a: mov rcx, rdx
    rcx = v4702;

    // 0x141574f2d: shr rcx, 0x1c
    rcx = t91;

    // 0x141574f31: mov eax, edx
    rax = t92;

    // 0x141574f33: mov r15, rdx
    r15 = v4702;

    // 0x141574f36: neg eax
    rax = t93;

    // 0x141574f3f: setne dl
    rdx = t94;

    // 0x141574f42: lea eax, [rcx + rdx]
    rax = t95;

    // 0x141574f45: mov esi, eax
    rsi = t95;

    // 0x141574f47: neg esi
    rsi = t96;

    // 0x141574f4f: setne sil
    rsi = t97;

    // 0x141574f53: sete r8b
    r8 = t98;

    // 0x141574f57: mov r9, rdi
    r9 = v4576;

    // 0x141574f65: sub r14d, ecx
    r14 = t99;

    // 0x141574f68: sub r14d, edx
    r14 = t100;

    // 0x141574f6b: mov ebx, edx
    rbx = t101;

    // 0x141574f6d: and bl, r8b
    rbx = t102;

    // 0x141574f70: or bl, sil
    rbx = t103;

    // 0x141574f7f: mov rdx, rdi
    rdx = v4576;

    // 0x141574f8f: sub r10d, r15d
    r10 = t104;

    // 0x141574f92: mov esi, r10d
    rsi = t104;

    // 0x141574f95: and esi, r12d
    rsi = t105;

    // 0x141574f9d: seta dl
    rdx = t106;

    // 0x141574fa0: add r14d, edx
    r14 = t107;

    // 0x141574fa3: mov r15d, r14d
    r15 = t107;

    // 0x141574fa6: and r15d, r12d
    r15 = t108;

    // 0x141574fac: seta r8b
    r8 = t109;

    // 0x141574fb0: mov r9d, edx
    r9 = t110;

    // 0x141574fb3: sub r9d, eax
    r9 = t111;

    // 0x141574fbd: sete al
    rax = t112;

    // 0x141574fc0: and dl, al
    rdx = t113;

    // 0x141574fc2: or dl, r8b
    rdx = t114;

    // 0x141574fc5: mov rdi, r13
    rdi = v4713;

    // 0x141574fc8: shr rdi, 0x1c
    rdi = t115;

    // 0x141574fcc: mov r9d, edi
    r9 = t116;

    // 0x141574fcf: and r9d, r12d
    r9 = t117;

    // 0x141574fd2: mov r8d, r13d
    r8 = t118;

    // 0x141574fd5: and r8d, r12d
    r8 = t119;

    // 0x141574fd8: add r10d, r13d
    r10 = t120;

    // 0x141574fdb: and r10d, r12d
    r10 = t121;

    // 0x141574fe3: seta cl
    rcx = t122;

    // 0x141574fe6: add r14d, edi
    r14 = t123;

    // 0x141574fe9: add r14d, ecx
    r14 = t124;

    // 0x141574fec: mov esi, r14d
    rsi = t124;

    // 0x141574fef: and esi, r12d
    rsi = t125;

    // 0x141574ff5: seta sil
    rsi = t126;

    // 0x141574ff9: lea r15d, [rcx + rdi]
    r15 = t127;

    // 0x141575004: sete r15b
    r15 = t128;

    // 0x141575008: add bl, r11b
    rbx = t129;

    // 0x14157500b: mov rax, qword ptr [rbp - 0x10]
    rax = v4719;

    // 0x14157500f: add al, byte ptr [rbp - 0x80]
    rax = v5116;

    // 0x141575016: mov r11d, eax
    r11 = t130;

    // 0x141575019: sub r11b, bl
    r11 = t131;

    // 0x14157501c: add r11b, dl
    r11 = t132;

    // 0x14157501f: and cl, r15b
    rcx = t133;

    // 0x141575022: or cl, sil
    rcx = t134;

    // 0x141575025: add r11b, cl
    r11 = t135;

    // 0x141575028: mov r15d, r11d
    r15 = t136;

    // 0x14157502b: shr r15b, 7
    r15 = t137;

    // 0x14157502f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2993;

    // 0x141575033: shr rbx, 0x3f
    rbx = t138;

    // 0x141575037: add r13d, dword ptr [rbp - 0x18]
    r13 = t139;

    // 0x14157503b: and r13d, r12d
    r13 = t140;

    // 0x14157504b: mov rax, qword ptr [rbp - 0xa8]
    rax = v3961;

    // 0x141575052: mov rcx, qword ptr [rbp - 8]
    rcx = v4329;

    // 0x141575056: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4663;

    // 0x14157505e: mov rax, qword ptr [rbp - 0x70]
    rax = v4803;

    // 0x141575064: add edi, eax
    rdi = t141;

    // 0x141575066: mov rcx, rax
    rcx = v5261;

    // 0x14157506d: and r12d, edi
    r12 = t142;

    // 0x141575085: add sil, byte ptr [rbp - 0x10]
    rsi = t143;

    // 0x141575089: mov edx, esi
    rdx = t144;

    // 0x14157508e: shl r14, 0x1c
    r14 = t145;

    // 0x141575092: or r10, r14
    r10 = t146;

    // 0x141575095: movzx eax, r11b
    rax = t147;

    // 0x141575099: shl rax, 0x38
    rax = t148;

    // 0x1415750a7: and r10, rcx
    r10 = t149;

    // 0x1415750aa: or r10, rax
    r10 = t150;

    // 0x1415750b7: mov rax, r10
    rax = v5384;

    // 0x1415750ba: xor rax, rdi
    rax = t151;

    // 0x1415750bd: imul rax, rdi
    rax = t152;

    // 0x1415750c1: mov rcx, rax
    rcx = v5402;

    // 0x1415750c4: shr rcx, 0x3c
    rcx = t153;

    // 0x1415750c8: mov rsi, rax
    rsi = v5402;

    // 0x1415750cb: shr rsi, 0x20
    rsi = t154;

    // 0x1415750cf: shr rsi, cl
    rsi = t155;

    // 0x1415750d2: xor rsi, rax
    rsi = t156;

    // 0x1415750df: mov r9, r10
    r9 = v5384;

    // 0x1415750e2: xor r9, r8
    r9 = t157;

    // 0x1415750e5: imul r9, r8
    r9 = t158;

    // 0x1415750e9: mov rcx, r9
    rcx = v5449;

    // 0x1415750ec: shr rcx, 0x3c
    rcx = t159;

    // 0x1415750f0: mov rax, r9
    rax = v5449;

    // 0x1415750f3: shr rax, 0x20
    rax = t160;

    // 0x1415750f7: shr rax, cl
    rax = t161;

    // 0x1415750fa: imul rsi, rdi
    rsi = t162;

    // 0x1415750fe: xor rax, r9
    rax = t163;

    // 0x141575101: imul rax, r8
    rax = t164;

    // 0x141575105: xor rsi, rax
    rsi = t165;

    // 0x141575112: mov r8, r10
    r8 = v5384;

    // 0x141575115: xor r8, rdi
    r8 = t166;

    // 0x141575118: imul r8, rdi
    r8 = t167;

    // 0x14157511c: mov rcx, r8
    rcx = v5511;

    // 0x14157511f: shr rcx, 0x3c
    rcx = t168;

    // 0x141575123: mov r9, r8
    r9 = v5511;

    // 0x141575126: shr r9, 0x20
    r9 = t169;

    // 0x14157512a: shr r9, cl
    r9 = t170;

    // 0x141575137: xor rcx, rsi
    rcx = t171;

    // 0x14157513a: xor r9, r8
    r9 = t172;

    // 0x14157513d: imul r9, rdi
    r9 = t173;

    // 0x141575141: xor r9, rax
    r9 = t174;

    // 0x14157514e: xor rsi, r9
    rsi = t175;

    // 0x141575151: or rsi, rcx
    rsi = t176;

    // 0x14157515e: xor r10, rdi
    r10 = t177;

    // 0x141575161: imul r10, rdi
    r10 = t178;

    // 0x141575165: mov rcx, r10
    rcx = v5592;

    // 0x141575168: shr rcx, 0x3c
    rcx = t179;

    // 0x14157516c: mov r8, r10
    r8 = v5592;

    // 0x14157516f: shr r8, 0x20
    r8 = t180;

    // 0x141575173: shr r8, cl
    r8 = t181;

    // 0x141575176: xor r8, r10
    r8 = t182;

    // 0x141575179: imul r8, rdi
    r8 = t183;

    // 0x14157517d: xor r8, rax
    r8 = t184;

    // 0x14157518a: xor rcx, r8
    rcx = t185;

    // 0x14157518d: mov eax, edx
    rax = t144;

    // 0x14157518f: shr al, 7
    rax = t186;

    // 0x141575192: xor bl, al
    rbx = t187;

    // 0x141575194: mov edi, r15d
    rdi = t188;

    // 0x141575197: xor dil, al
    rdi = t189;

    // 0x14157519a: and dil, bl
    rdi = t190;

    // 0x1415751a0: or rcx, rsi
    rcx = t191;

    // 0x1415751a6: setne dl
    rdx = t192;

    // 0x1415751b8: mov r9, qword ptr [rbp - 0x90]
    r9 = v3060;

    // 0x1415751bf: mov r8, r9
    r8 = v5715;

    // 0x1415751c2: xor r8, rsi
    r8 = v5713;

    // 0x1415751c9: mov rcx, r8
    rcx = v5726;

    // 0x1415751d0: mov rdi, r8
    rdi = v5726;

    // 0x1415751ed: mov r8, r9
    r8 = v5715;

    // 0x1415751f0: mov r11, r9
    r11 = v5715;

    // 0x1415751f3: xor r8, rsi
    r8 = v5773;

    // 0x1415751fa: mov rcx, r8
    rcx = v5786;

    // 0x141575201: mov r9, r8
    r9 = v5786;

    // 0x14157522c: mov r10, r11
    r10 = v5777;

    // 0x14157522f: xor r10, r9
    r10 = v5842;

    // 0x141575236: mov rcx, r10
    rcx = v5853;

    // 0x14157523d: mov r8, r10
    r8 = v5853;

    // 0x14157525b: mov r10, r11
    r10 = v5777;

    // 0x14157525e: xor r10, r9
    r10 = v5900;

    // 0x141575265: mov rcx, r10
    rcx = v5911;

    // 0x14157526c: mov r11, r10
    r11 = v5911;

    // 0x14157529f: movzx r9d, al
    r9 = t193;

    // 0x1415752ba: imul rax, r9
    rax = t194;

    // 0x1415752c2: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x1415752d3: mov r14, rax
    r14 = v6030;

    // 0x1415752d6: mov r8, qword ptr [rbp - 0x58]
    r8 = v2879;

    // 0x1415752f5: imul rdx, r9
    rdx = t195;

    // 0x141575303: add rax, rdx
    rax = t196;

    // 0x141575306: imul rax, rdi
    rax = v6079;

    // 0x14157530a: mov r15, rax
    r15 = v6087;

    // 0x14157531f: and eax, dword ptr [rbp - 0xd0]
    rax = t197;

    // 0x141575325: and eax, dword ptr [rbp - 0x68]
    rax = t198;

    // 0x141575328: mov r10, rax
    r10 = v6131;

    // 0x141575339: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3454;

    // 0x141575340: xor rdi, rsi
    rdi = t199;

    // 0x141575343: imul rdi, rsi
    rdi = t200;

    // 0x141575347: mov rcx, rdi
    rcx = v6162;

    // 0x14157534a: shr rcx, 0x3c
    rcx = t201;

    // 0x14157534e: mov rax, rdi
    rax = v6162;

    // 0x141575351: shr rax, 0x20
    rax = t202;

    // 0x141575355: shr rax, cl
    rax = t203;

    // 0x141575358: xor rax, rdi
    rax = t204;

    // 0x14157535b: imul rax, rsi
    rax = t205;

    // 0x14157535f: xor rax, qword ptr [rbp - 0x50]
    rax = t206;

    // 0x141575363: mov rbx, rax
    rbx = v6202;

    // 0x141575374: mov rax, qword ptr [rbp - 0xa0]
    rax = v3032;

    // 0x14157537b: mov r8, rax
    r8 = v6224;

    // 0x14157537e: xor r8, rdi
    r8 = t207;

    // 0x141575381: imul r8, rdi
    r8 = t208;

    // 0x141575385: mov rcx, r8
    rcx = v6235;

    // 0x141575388: shr rcx, 0x3c
    rcx = t209;

    // 0x14157538c: mov rsi, r8
    rsi = v6235;

    // 0x14157538f: shr rsi, 0x20
    rsi = t210;

    // 0x141575393: shr rsi, cl
    rsi = t211;

    // 0x141575396: xor rsi, r8
    rsi = t212;

    // 0x1415753a3: mov r11, rax
    r11 = v6224;

    // 0x1415753a6: xor r11, r9
    r11 = t213;

    // 0x1415753a9: imul r11, r9
    r11 = t214;

    // 0x1415753ad: mov rcx, r11
    rcx = v6282;

    // 0x1415753b0: shr rcx, 0x3c
    rcx = t215;

    // 0x1415753b4: mov r8, r11
    r8 = v6282;

    // 0x1415753b7: shr r8, 0x20
    r8 = t216;

    // 0x1415753bb: shr r8, cl
    r8 = t217;

    // 0x1415753be: imul rsi, rdi
    rsi = t218;

    // 0x1415753c2: xor r8, r11
    r8 = t219;

    // 0x1415753c5: imul r8, r9
    r8 = t220;

    // 0x1415753c9: xor rsi, r8
    rsi = t221;

    // 0x1415753d6: mov r9, rax
    r9 = v6224;

    // 0x1415753d9: xor r9, rdi
    r9 = t222;

    // 0x1415753dc: imul r9, rdi
    r9 = t223;

    // 0x1415753e0: mov rcx, r9
    rcx = v6344;

    // 0x1415753e3: shr rcx, 0x3c
    rcx = t224;

    // 0x1415753e7: mov r11, r9
    r11 = v6344;

    // 0x1415753ea: shr r11, 0x20
    r11 = t225;

    // 0x1415753ee: shr r11, cl
    r11 = t226;

    // 0x1415753fb: xor rcx, rsi
    rcx = t227;

    // 0x1415753fe: xor r11, r9
    r11 = t228;

    // 0x141575401: imul r11, rdi
    r11 = t229;

    // 0x141575405: xor r11, r8
    r11 = t230;

    // 0x141575412: xor rdi, r11
    rdi = t231;

    // 0x141575415: or rdi, rcx
    rdi = t232;

    // 0x141575422: mov r9, rax
    r9 = v6224;

    // 0x141575425: xor r9, rsi
    r9 = t233;

    // 0x141575428: imul r9, rsi
    r9 = t234;

    // 0x14157542c: mov rcx, r9
    rcx = v6427;

    // 0x14157542f: shr rcx, 0x3c
    rcx = t235;

    // 0x141575433: mov r11, r9
    r11 = v6427;

    // 0x141575436: shr r11, 0x20
    r11 = t236;

    // 0x14157543a: shr r11, cl
    r11 = t237;

    // 0x14157543d: xor r11, r9
    r11 = t238;

    // 0x141575440: imul r11, rsi
    r11 = t239;

    // 0x141575444: xor r11, r8
    r11 = t240;

    // 0x141575451: xor rcx, r11
    rcx = t241;

    // 0x141575454: sub rdx, r15
    rdx = t242;

    // 0x141575461: add r9, rbx
    r9 = t243;

    // 0x141575464: add r9, rdx
    r9 = t244;

    // 0x141575467: imul r9, r10
    r9 = t245;

    // 0x14157546e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2834;

    // 0x141575475: sub rdx, r9
    rdx = t246;

    // 0x141575482: add r10, rdx
    r10 = t247;

    // 0x14157548d: imul r10, r11
    r10 = v6534;

    // 0x141575491: or rcx, rdi
    rcx = t248;

    // 0x141575499: sete bl
    rbx = t249;

    // 0x14157549c: and ebx, esi
    rbx = t250;

    // 0x1415754ac: xor rax, r11
    rax = t251;

    // 0x1415754af: imul rax, r11
    rax = t252;

    // 0x1415754b3: mov rcx, rax
    rcx = v6598;

    // 0x1415754b6: shr rcx, 0x3c
    rcx = t253;

    // 0x1415754ba: mov rdi, rax
    rdi = v6598;

    // 0x1415754bd: shr rdi, 0x20
    rdi = t254;

    // 0x1415754c1: shr rdi, cl
    rdi = t255;

    // 0x1415754c4: xor rdi, rax
    rdi = t256;

    // 0x1415754c7: imul rdi, r11
    rdi = t257;

    // 0x1415754cb: xor rdi, r8
    rdi = t258;

    // 0x1415754ce: lea rcx, [rdx + rdi]
    rcx = t259;

    // 0x1415754d2: sub rcx, r10
    rcx = t260;

    // 0x1415754df: add r8, rcx
    r8 = t261;

    // 0x1415754ec: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3019;

    // 0x1415754f0: mov r11, rsi
    r11 = v6667;

    // 0x1415754fa: mov rcx, r11
    rcx = v6678;

    // 0x141575501: mov r14, r11
    r14 = v6678;

    // 0x141575518: mov r13, rsi
    r13 = v6667;

    // 0x141575522: mov rcx, r13
    rcx = v6725;

    // 0x141575529: mov r11, r13
    r11 = v6725;

    // 0x14157554b: mov r12, rsi
    r12 = v6667;

    // 0x141575555: mov rcx, r12
    rcx = v6787;

    // 0x14157555c: mov r13, r12
    r13 = v6787;

    // 0x14157558a: imul r8, rbx
    r8 = t262;

    // 0x14157558e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4011;

    // 0x141575599: sub rdx, r10
    rdx = t263;

    // 0x14157559c: sub rdx, r8
    rdx = t264;

    // 0x1415755a9: add r15, rdx
    r15 = t265;

    // 0x1415755d6: mov rcx, rsi
    rcx = v6935;

    // 0x1415755dd: mov r13, rsi
    r13 = v6935;

    // 0x141575611: mov rsi, rax
    rsi = v7010;

    // 0x141575614: sub rdx, r15
    rdx = v6875;

    // 0x141575621: add rax, rdx
    rax = t266;

    // 0x141575624: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6015;

    // 0x141575628: add rcx, qword ptr [rbp - 0x120]
    rcx = t267;

    // 0x14157562f: add rcx, qword ptr [rbp - 8]
    rcx = t268;

    // 0x141575633: add rcx, r9
    rcx = t269;

    // 0x141575636: add rcx, r10
    rcx = t270;

    // 0x141575639: add rcx, r8
    rcx = t271;

    // 0x14157563c: add rcx, r15
    rcx = v7071;

    // 0x141575643: mov r11, rsi
    r11 = v7017;

    // 0x141575646: add rcx, rax
    rcx = v7079;

    // 0x141575653: add rax, rcx
    rax = t272;

    // 0x141575656: add rax, -0x75558
    rax = t273;

    // 0x14157565c: mov r14, rcx
    r14 = v7093;

    // 0x14157565f: mov r9, qword ptr [rbp - 0x108]
    r9 = v2673;

    // 0x141575673: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2993;

    // 0x141575677: imul rax, rcx
    rax = t274;

    // 0x14157567b: mov r10, qword ptr [rbp - 0x18]
    r10 = v4576;

    // 0x14157567f: sub rcx, r10
    rcx = v7136;

    // 0x141575682: mov dl, byte ptr [rbp - 0xf0]
    rdx = t275;

    // 0x14157568f: or dl, r15b
    rdx = t276;

    // 0x141575698: mov r13, qword ptr [rbp - 0x58]
    r13 = v6131;

    // 0x14157569c: or rdx, r13
    rdx = v7172;

    // 0x1415756a3: imul rdx, rcx
    rdx = t277;

    // 0x1415756a7: add r10, rdx
    r10 = v7192;

    // 0x1415756aa: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3086;

    // 0x1415756b1: mov rsi, r8
    rsi = v7204;

    // 0x1415756b4: sub rsi, r10
    rsi = t278;

    // 0x1415756b7: imul rsi, qword ptr [rbp - 0x50]
    rsi = v7208;

    // 0x1415756bc: add rdx, rsi
    rdx = t279;

    // 0x1415756bf: sub rcx, rdx
    rcx = t280;

    // 0x1415756c2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3019;

    // 0x1415756c6: sub rdx, r10
    rdx = t281;

    // 0x1415756c9: sub rdx, rsi
    rdx = t282;

    // 0x1415756cc: sub rax, r10
    rax = t283;

    // 0x1415756cf: sub rax, rsi
    rax = t284;

    // 0x1415756d2: add rsi, r10
    rsi = t285;

    // 0x1415756d5: imul rcx, qword ptr [rbp - 0x30]
    rcx = t286;

    // 0x1415756da: sub rdx, rcx
    rdx = t287;

    // 0x1415756dd: sub rax, rcx
    rax = t288;

    // 0x1415756e0: add rsi, rcx
    rsi = t289;

    // 0x1415756e3: mov r10, qword ptr [rbp - 0xa0]
    r10 = v6893;

    // 0x1415756ee: sub rax, rdx
    rax = v7290;

    // 0x1415756f1: add rsi, rdx
    rsi = v7298;

    // 0x1415756f8: add rsi, rax
    rsi = v7320;

    // 0x141575709: mov r12, qword ptr [rbp - 0x48]
    r12 = v2794;

    // 0x141575710: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3006;

    // 0x141575717: sub rsi, rax
    rsi = t290;

    // 0x141575724: add rcx, rsi
    rcx = t291;

    // 0x141575747: or rax, r11
    rax = v7414;

    // 0x141575751: imul rcx, rax
    rcx = v7374;

    // 0x141575755: add rcx, rsi
    rcx = t292;

    // 0x141575766: add rdx, qword ptr [rbp - 0x28]
    rdx = t293;

    // 0x141575777: add rdx, rcx
    rdx = t294;

    // 0x14157577e: mov rcx, rdx
    rcx = v7481;

    // 0x141575781: and rcx, r8
    rcx = t295;

    // 0x141575784: mov rdx, r8
    rdx = v7204;

    // 0x141575787: sub rdx, rcx
    rdx = t296;

    // 0x14157578a: imul rdx, rax
    rdx = v7511;

    // 0x14157578e: add rdx, rcx
    rdx = t297;

    // 0x141575798: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3047;

    // 0x14157579f: sub rcx, rdx
    rcx = t298;

    // 0x1415757b0: imul rax, rdx
    rax = t299;

    // 0x1415757b4: add rdx, rcx
    rdx = v7542;

    // 0x1415757b7: sub rax, rcx
    rax = v7558;

    // 0x1415757be: add rax, rdx
    rax = v7562;

    // 0x1415757c8: mov rax, qword ptr [rbp - 0x78]
    rax = v5270;

    // 0x1415757cc: shl rax, 0x1c
    rax = t300;

    // 0x1415757d0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5207;

    // 0x1415757d4: or rcx, rax
    rcx = t301;

    // 0x1415757e1: and rcx, rax
    rcx = t302;

    // 0x1415757e4: movzx eax, byte ptr [rbp - 0x70]
    rax = t303;

    // 0x1415757e8: shl rax, 0x38
    rax = t304;

    // 0x1415757ec: or rcx, rax
    rcx = t305;

    // 0x1415757f9: imul rax, rcx
    rax = t306;

    // 0x14157580b: imul rcx, rax
    rcx = t307;

    // 0x141575816: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3125;

    // 0x141575832: mov rax, qword ptr [rbp - 0x100]
    rax = v3034;

    // 0x14157583c: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5992;

    // 0x141575843: imul r15, r9
    r15 = t308;

    // 0x141575847: add r15, rax
    r15 = t309;

    // 0x141575854: sub rcx, r15
    rcx = t310;

    // 0x141575857: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6051;

    // 0x14157585e: imul rcx, r8
    rcx = v7724;

    // 0x141575862: mov rax, qword ptr [rbp - 0x68]
    rax = v6202;

    // 0x141575866: sub rax, r15
    rax = t311;

    // 0x141575869: sub rax, rcx
    rax = t312;

    // 0x14157587d: add rsi, rax
    rsi = t313;

    // 0x141575880: mov rdx, r13
    rdx = v7172;

    // 0x141575883: imul rsi, r13
    rsi = t314;

    // 0x14157588b: sub rdi, r15
    rdi = t315;

    // 0x14157588e: sub rdi, rcx
    rdi = t316;

    // 0x141575891: sub rdi, rsi
    rdi = t317;

    // 0x14157589e: add rax, rdi
    rax = t318;

    // 0x1415758a1: mov r13, rax
    r13 = v7820;

    // 0x1415758ae: add r14, rcx
    r14 = t319;

    // 0x1415758bf: mov r10, r12
    r10 = v7353;

    // 0x1415758e0: mov rax, qword ptr [rbp - 0x60]
    rax = v3112;

    // 0x1415758e4: add rax, rbx
    rax = t320;

    // 0x1415758e7: mov rdi, qword ptr [rbp - 8]
    rdi = v7174;

    // 0x1415758eb: imul rdi, rax
    rdi = t321;

    // 0x1415758f3: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3073;

    // 0x1415758fa: mov r11d, esi
    r11 = t322;

    // 0x1415758fd: add r11, rbx
    r11 = t323;

    // 0x141575900: sub r11, rdi
    r11 = t324;

    // 0x141575903: mov r14, qword ptr [rbp - 0x50]
    r14 = v6542;

    // 0x141575907: imul r11, r14
    r11 = v7934;

    // 0x14157590b: lea rbx, [rdi + r11]
    rbx = t325;

    // 0x141575916: sub rax, rbx
    rax = t326;

    // 0x14157591d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6571;

    // 0x141575921: imul rax, rdi
    rax = t327;

    // 0x14157592c: imul r13, rdi
    r13 = t328;

    // 0x141575937: mov rbx, r9
    rbx = v7708;

    // 0x141575944: imul r9, rax
    r9 = t329;

    // 0x141575956: imul r13, rbx
    r13 = t330;

    // 0x14157595a: mov r9, rcx
    r9 = v7830;

    // 0x14157595d: lea r12, [rcx + r13]
    r12 = t331;

    // 0x141575961: imul r12, r8
    r12 = v8039;

    // 0x141575969: mov rcx, r8
    rcx = v7732;

    // 0x14157596c: sub r13, r12
    r13 = t332;

    // 0x14157596f: add rax, r13
    rax = t333;

    // 0x141575972: imul rax, rdx
    rax = t334;

    // 0x14157597a: sub r13, rax
    r13 = t335;

    // 0x141575987: add rdx, r13
    rdx = t336;

    // 0x14157598a: imul rdx, r14
    rdx = v8099;

    // 0x141575992: sub r13, rdx
    r13 = t337;

    // 0x141575995: add r9, r13
    r9 = t338;

    // 0x141575998: imul r9, rdi
    r9 = t339;

    // 0x1415759a0: or rdi, r14
    rdi = t340;

    // 0x1415759cb: mov r9, rsi
    r9 = v7921;

    // 0x1415759ce: imul r9, r14
    r9 = t341;

    // 0x1415759d2: add rdi, r9
    rdi = t342;

    // 0x1415759d5: mov rax, rbx
    rax = v8012;

    // 0x1415759d8: imul rdi, rbx
    rdi = t343;

    // 0x1415759dc: mov r8, qword ptr [rbp - 0x90]
    r8 = v3060;

    // 0x1415759e3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7647;

    // 0x1415759e7: add r8, rdx
    r8 = v8214;

    // 0x1415759f1: xor al, 1
    rax = t344;

    // 0x1415759f3: movzx esi, al
    rsi = t345;

    // 0x1415759f6: or rsi, rcx
    rsi = t346;

    // 0x141575a03: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3454;

    // 0x141575a0a: mov r12, r10
    r12 = v8255;

    // 0x141575a0d: xor r12, rax
    r12 = t347;

    // 0x141575a10: imul r12, rax
    r12 = t348;

    // 0x141575a14: mov rcx, r12
    rcx = v8266;

    // 0x141575a17: shr rcx, 0x3c
    rcx = t349;

    // 0x141575a1b: mov rax, r12
    rax = v8266;

    // 0x141575a1e: shr rax, 0x20
    rax = t350;

    // 0x141575a22: shr rax, cl
    rax = t351;

    // 0x141575a29: imul rsi, r8
    rsi = t352;

    // 0x141575a37: xor r10, r8
    r10 = t353;

    // 0x141575a3a: imul r10, r8
    r10 = t354;

    // 0x141575a45: mov rcx, r10
    rcx = v8319;

    // 0x141575a48: shr rcx, 0x3c
    rcx = t355;

    // 0x141575a4c: mov rax, r10
    rax = v8319;

    // 0x141575a4f: shr rax, 0x20
    rax = t356;

    // 0x141575a53: shr rax, cl
    rax = t357;

    // 0x141575a5d: sub rdx, rsi
    rdx = t358;

    // 0x141575a60: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2794;

    // 0x141575a6c: mov rax, qword ptr [rbp - 0x40]
    rax = v7481;

    // 0x141575a70: shr rax, cl
    rax = t359;

    // 0x141575a7a: add rdx, qword ptr [rbp - 0x88]
    rdx = t360;

    // 0x141575a85: add rax, qword ptr [rbp - 0xc8]
    rax = t361;

    // 0x141575a8c: sub rax, qword ptr [rbp - 8]
    rax = t362;

    // 0x141575a90: sub rax, r11
    rax = t363;

    // 0x141575a93: mov rcx, rax
    rcx = v8458;

    // 0x141575a96: mov rax, qword ptr [rbp - 0x28]
    rax = v7779;

    // 0x141575a9a: add rax, qword ptr [rbp - 0xd0]
    rax = t364;

    // 0x141575aa1: add rax, r15
    rax = t365;

    // 0x141575aa4: add rax, qword ptr [rbp - 0x128]
    rax = t366;

    // 0x141575aaf: sub r13, qword ptr [rbp - 0x18]
    r13 = t367;

    // 0x141575abd: add rax, r13
    rax = t368;

    // 0x141575ac0: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6893;

    // 0x141575acf: sub r13, rax
    r13 = v8505;

    // 0x141575adc: add r10, r13
    r10 = t369;

    // 0x141575adf: mov rdx, r9
    rdx = v8194;

    // 0x141575ae2: mov rax, qword ptr [rbp - 0x20]
    rax = v7384;

    // 0x141575ae6: add r9, rax
    r9 = t370;

    // 0x141575ae9: sub rax, qword ptr [rbp - 0x118]
    rax = t371;

    // 0x141575af0: mov r15, qword ptr [rbp - 0xe0]
    r15 = v7091;

    // 0x141575aff: mov r13, rcx
    r13 = v8466;

    // 0x141575b02: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7982;

    // 0x141575b09: sub r13, rcx
    r13 = t372;

    // 0x141575b14: mov rax, qword ptr [rbp - 0x60]
    rax = v7961;

    // 0x141575b18: sub rax, rcx
    rax = t373;

    // 0x141575b1b: sub rax, r13
    rax = v8624;

    // 0x141575b30: sub rax, qword ptr [rbp - 0x28]
    rax = t374;

    // 0x141575b47: or r15, r11
    r15 = v8523;

    // 0x141575b4a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8370;

    // 0x141575b51: imul rcx, qword ptr [rbp - 0x58]
    rcx = t375;

    // 0x141575b56: mov r11, qword ptr [rbp - 0x90]
    r11 = v8216;

    // 0x141575b5d: sub r11, rsi
    r11 = t376;

    // 0x141575b60: sub r11, rcx
    r11 = t377;

    // 0x141575b63: add rsi, qword ptr [rbp - 0xf8]
    rsi = t378;

    // 0x141575b6a: mov rax, qword ptr [rbp - 0x38]
    rax = v8423;

    // 0x141575b6e: sub rax, rcx
    rax = t379;

    // 0x141575b71: add rsi, rcx
    rsi = t380;

    // 0x141575b74: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8153;

    // 0x141575b78: imul rax, rcx
    rax = t381;

    // 0x141575b7c: sub r11, rax
    r11 = t382;

    // 0x141575b7f: add rsi, rax
    rsi = t383;

    // 0x141575b86: add rsi, r11
    rsi = v8766;

    // 0x141575b89: mov r10, qword ptr [rbp - 0x108]
    r10 = v2673;

    // 0x141575ba1: mov r13, qword ptr [rbp - 0x110]
    r13 = v3073;

    // 0x141575ba8: imul r11, r13
    r11 = t384;

    // 0x141575bb5: imul r14, r13
    r14 = t385;

    // 0x141575bb9: and r13, 0xffffffffffffff00
    r13 = t386;

    // 0x141575bc3: or rax, r13
    rax = t387;

    // 0x141575bd0: imul rbx, rax
    rbx = t388;

    // 0x141575bd4: sub rdx, rdi
    rdx = t389;

    // 0x141575bd7: add rbx, rdx
    rbx = t390;

    // 0x141575bda: imul rbx, qword ptr [rbp - 0xa8]
    rbx = v8863;

    // 0x141575be2: xor r12d, dword ptr [rbp - 0x50]
    r12 = t391;

    // 0x141575bf0: imul eax, r12d
    rax = t392;

    // 0x141575bf4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8319;

    // 0x141575bfb: xor esi, dword ptr [rbp - 0xd8]
    rsi = t393;

    // 0x141575c01: imul r8d, esi
    r8 = t394;

    // 0x141575c05: xor r8d, eax
    r8 = t395;

    // 0x141575c08: xor r8b, 0xc3
    r8 = t396;

    // 0x141575c0c: add r8b, 0x20
    r8 = t397;

    // 0x141575c10: movzx eax, r8b
    rax = t398;

    // 0x141575c14: or rax, r13
    rax = t399;

    // 0x141575c21: imul r8, rax
    r8 = t400;

    // 0x141575c25: sub rdx, rbx
    rdx = t401;

    // 0x141575c28: add rdx, r8
    rdx = t402;

    // 0x141575c2b: imul rdx, qword ptr [rbp - 0x58]
    rdx = t403;

    // 0x141575c30: sub r14, rdi
    r14 = t404;

    // 0x141575c33: sub r14, rbx
    r14 = t405;

    // 0x141575c36: sub r14, rdx
    r14 = t406;

    // 0x141575c39: imul r14, rcx
    r14 = t407;

    // 0x141575c3d: sub r9, rbx
    r9 = t408;

    // 0x141575c40: sub r9, rdi
    r9 = t409;

    // 0x141575c43: sub r9, rdx
    r9 = t410;

    // 0x141575c46: sub r9, r14
    r9 = t411;

    // 0x141575c4d: add rdi, r11
    rdi = t412;

    // 0x141575c50: add rdi, rbx
    rdi = t413;

    // 0x141575c53: add rdi, rdx
    rdi = t414;

    // 0x141575c56: add rdi, r14
    rdi = t415;

    // 0x141575c59: add rdi, r9
    rdi = v9053;

    // 0x141575c63: mov rax, qword ptr [rbp - 0xb0]
    rax = v7523;

    // 0x141575c71: mov rax, qword ptr [rbp - 0x20]
    rax = v8580;

    // 0x141575c75: add rax, qword ptr [rbp - 0x118]
    rax = v3099;

    // 0x141575c83: mov rax, qword ptr [rbp - 0xf0]
    rax = v7855;

    // 0x141575c8a: add rax, qword ptr [rbp - 0xe8]
    rax = t416;

    // 0x141575c91: add rax, qword ptr [rbp - 0x98]
    rax = t417;

    // 0x141575c98: add rax, qword ptr [rbp - 0x40]
    rax = v9124;

    // 0x141575c9c: mov rdx, rax
    rdx = v9132;

    // 0x141575ca9: add rax, rdx
    rax = t418;

    // 0x141575cac: add rax, qword ptr [rbp - 0x60]
    rax = v9144;

    // 0x141575cb7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8486;

    // 0x141575cbb: add rdx, qword ptr [rbp - 0x120]
    rdx = t419;

    // 0x141575ccc: add rax, rdx
    rax = t420;

    // 0x141575ccf: add rax, qword ptr [rbp - 8]
    rax = v9183;

    // 0x141575cda: mov rax, qword ptr [rbp - 0x100]
    rax = v3034;

    // 0x141575ce1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7832;

    // 0x141575ce5: add rax, rcx
    rax = t421;

    // 0x141575ce8: add rax, -0x75558
    rax = t422;

    // 0x141575cee: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8041;

    // 0x141575cf2: add rcx, qword ptr [rbp - 0x80]
    rcx = t423;

    // 0x141575cf6: add rcx, qword ptr [rbp - 0x78]
    rcx = t424;

    // 0x141575cfa: add rcx, qword ptr [rbp - 0x70]
    rcx = t425;

    // 0x141575cfe: add rcx, qword ptr [rbp - 0x18]
    rcx = t426;

    // 0x141575d02: add rcx, qword ptr [rbp - 0x48]
    rcx = v9256;

    // 0x141575d06: add rcx, qword ptr [rbp - 0x88]
    rcx = v9264;

    // 0x141575d0d: mov rsi, rcx
    rsi = v9272;

    // 0x141575d1a: add rcx, rsi
    rcx = t427;

    // 0x141575d1d: add rcx, rax
    rcx = t428;

    // 0x141575d20: mov r12, r10
    r12 = v8786;

    // 0x141575d2a: pop rbp
    rbp = v2057;

    // 0x14043608b: mov rsp, r12
    rsp = v9300;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7332;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7443;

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
    r9 = v7582;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8778;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9061;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9080;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9095;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9152;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043609b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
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
    *(uint8_t*)0x7fff001fee77 = t436;
    *(uint8_t*)0x7fff001fee76 = t437;
    *(uint8_t*)0x7fff001fee75 = t438;
    *(uint8_t*)0x7fff001fee74 = t439;
    *(uint8_t*)0x7fff001fee73 = t440;
    *(uint8_t*)0x7fff001fee72 = t441;
    *(uint8_t*)0x7fff001fee71 = t442;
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
    *(uint8_t*)0x7fff001fee97 = t443;
    *(uint8_t*)0x7fff001fee96 = t444;
    *(uint8_t*)0x7fff001fee95 = t445;
    *(uint8_t*)0x7fff001fee94 = t446;
    *(uint8_t*)0x7fff001fee93 = t447;
    *(uint8_t*)0x7fff001fee92 = t448;
    *(uint8_t*)0x7fff001fee91 = t449;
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
    *(uint8_t*)0x7fff001feecf = t450;
    *(uint8_t*)0x7fff001feece = t451;
    *(uint8_t*)0x7fff001feecd = t452;
    *(uint8_t*)0x7fff001feecc = t453;
    *(uint8_t*)0x7fff001feecb = t454;
    *(uint8_t*)0x7fff001feeca = t455;
    *(uint8_t*)0x7fff001feec9 = t456;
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
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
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
    *(uint8_t*)0x7fff001fef2f = t464;
    *(uint8_t*)0x7fff001fef2e = t465;
    *(uint8_t*)0x7fff001fef2d = t466;
    *(uint8_t*)0x7fff001fef2c = t467;
    *(uint8_t*)0x7fff001fef2b = t468;
    *(uint8_t*)0x7fff001fef2a = t469;
    *(uint8_t*)0x7fff001fef29 = t470;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t471;
    *(uint8_t*)0x7fff001fef3e = t472;
    *(uint8_t*)0x7fff001fef3d = t473;
    *(uint8_t*)0x7fff001fef3c = t474;
    *(uint8_t*)0x7fff001fef3b = t475;
    *(uint8_t*)0x7fff001fef3a = t476;
    *(uint8_t*)0x7fff001fef39 = t477;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t478;
    *(uint8_t*)0x7fff001fef46 = t479;
    *(uint8_t*)0x7fff001fef45 = t480;
    *(uint8_t*)0x7fff001fef44 = t481;
    *(uint8_t*)0x7fff001fef43 = t482;
    *(uint8_t*)0x7fff001fef42 = t483;
    *(uint8_t*)0x7fff001fef41 = t484;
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
    *(uint8_t*)0x7fff001fef67 = t485;
    *(uint8_t*)0x7fff001fef66 = t486;
    *(uint8_t*)0x7fff001fef65 = t487;
    *(uint8_t*)0x7fff001fef64 = t488;
    *(uint8_t*)0x7fff001fef63 = t489;
    *(uint8_t*)0x7fff001fef62 = t490;
    *(uint8_t*)0x7fff001fef61 = t491;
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
    *(uint8_t*)0x7fff001fef97 = t492;
    *(uint8_t*)0x7fff001fef96 = t493;
    *(uint8_t*)0x7fff001fef95 = t494;
    *(uint8_t*)0x7fff001fef94 = t495;
    *(uint8_t*)0x7fff001fef93 = t496;
    *(uint8_t*)0x7fff001fef92 = t497;
    *(uint8_t*)0x7fff001fef91 = t498;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t499;
    *(uint8_t*)0x7fff001fef9e = t500;
    *(uint8_t*)0x7fff001fef9d = t501;
    *(uint8_t*)0x7fff001fef9c = t502;
    *(uint8_t*)0x7fff001fef9b = t503;
    *(uint8_t*)0x7fff001fef9a = t504;
    *(uint8_t*)0x7fff001fef99 = t505;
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
    *(uint8_t*)0x7fff001fefb7 = t506;
    *(uint8_t*)0x7fff001fefb6 = t507;
    *(uint8_t*)0x7fff001fefb5 = t508;
    *(uint8_t*)0x7fff001fefb4 = t509;
    *(uint8_t*)0x7fff001fefb3 = t510;
    *(uint8_t*)0x7fff001fefb2 = t511;
    *(uint8_t*)0x7fff001fefb1 = t512;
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

    // 0x1403cbc4d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14135da22: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14135da33: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141574951: push rbp
    *(uint8_t*)0x7fff001fee37 = t485;
    *(uint8_t*)0x7fff001fee36 = t486;
    *(uint8_t*)0x7fff001fee35 = t487;
    *(uint8_t*)0x7fff001fee34 = t488;
    *(uint8_t*)0x7fff001fee33 = t489;
    *(uint8_t*)0x7fff001fee32 = t490;
    *(uint8_t*)0x7fff001fee31 = t491;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141574976: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t513;
    *(uint8_t*)0x7fff001fee0e = t514;
    *(uint8_t*)0x7fff001fee0d = t515;
    *(uint8_t*)0x7fff001fee0c = t516;
    *(uint8_t*)0x7fff001fee0b = t517;
    *(uint8_t*)0x7fff001fee0a = t518;
    *(uint8_t*)0x7fff001fee09 = t519;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x141574986: cmp r13, rax
    *(bytes<0>*)<sym> = 0x49619127f47fb9a;

    // 0x14157498f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2834;

    // 0x14157499b: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2849;

    // 0x1415749ab: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x720b4a2690a90f36;

    // 0x1415749b1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2879;

    // 0x1415749bf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x720b4a2690a90f35;

    // 0x1415749ec: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2932;

    // 0x141574a00: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2961;

    // 0x141574a08: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x53;
    *(uint8_t*)0x7fff001fed16 = 0x4a;
    *(uint8_t*)0x7fff001fed15 = 0x42;
    *(uint8_t*)0x7fff001fed14 = 0x5c;
    *(uint8_t*)0x7fff001fed13 = 0xd3;
    *(uint8_t*)0x7fff001fed12 = 0x8f;
    *(uint8_t*)0x7fff001fed11 = 0xc1;
    *(uint64_t*)0x7fff001fed10 = v2980;

    // 0x141574a14: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t520;
    *(uint8_t*)0x7fff001fedf6 = t521;
    *(uint8_t*)0x7fff001fedf5 = t522;
    *(uint8_t*)0x7fff001fedf4 = t523;
    *(uint8_t*)0x7fff001fedf3 = t524;
    *(uint8_t*)0x7fff001fedf2 = t525;
    *(uint8_t*)0x7fff001fedf1 = t526;
    *(uint64_t*)0x7fff001fedf0 = v2993;

    // 0x141574a1d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t527;
    *(uint8_t*)0x7fff001fed3e = t528;
    *(uint8_t*)0x7fff001fed3d = t529;
    *(uint8_t*)0x7fff001fed3c = t530;
    *(uint8_t*)0x7fff001fed3b = t531;
    *(uint8_t*)0x7fff001fed3a = t532;
    *(uint8_t*)0x7fff001fed39 = t533;
    *(uint64_t*)0x7fff001fed38 = v3006;

    // 0x141574a29: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3019;

    // 0x141574a3a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3034;

    // 0x141574a49: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t534;
    *(uint8_t*)0x7fff001fed9e = t535;
    *(uint8_t*)0x7fff001fed9d = t536;
    *(uint8_t*)0x7fff001fed9c = t537;
    *(uint8_t*)0x7fff001fed9b = t538;
    *(uint8_t*)0x7fff001fed9a = t539;
    *(uint8_t*)0x7fff001fed99 = t540;
    *(uint64_t*)0x7fff001fed98 = v3047;

    // 0x141574a58: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3060;

    // 0x141574a67: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t541;
    *(uint8_t*)0x7fff001fed26 = t542;
    *(uint8_t*)0x7fff001fed25 = t543;
    *(uint8_t*)0x7fff001fed24 = t544;
    *(uint8_t*)0x7fff001fed23 = t545;
    *(uint8_t*)0x7fff001fed22 = t546;
    *(uint8_t*)0x7fff001fed21 = t547;
    *(uint64_t*)0x7fff001fed20 = v3073;

    // 0x141574a76: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t548;
    *(uint8_t*)0x7fff001fed86 = t549;
    *(uint8_t*)0x7fff001fed85 = t550;
    *(uint8_t*)0x7fff001fed84 = t551;
    *(uint8_t*)0x7fff001fed83 = t552;
    *(uint8_t*)0x7fff001fed82 = t553;
    *(uint8_t*)0x7fff001fed81 = t554;
    *(uint64_t*)0x7fff001fed80 = v3086;

    // 0x141574a85: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t555;
    *(uint8_t*)0x7fff001fed1e = t556;
    *(uint8_t*)0x7fff001fed1d = t557;
    *(uint8_t*)0x7fff001fed1c = t558;
    *(uint8_t*)0x7fff001fed1b = t559;
    *(uint8_t*)0x7fff001fed1a = t560;
    *(uint8_t*)0x7fff001fed19 = t561;
    *(uint64_t*)0x7fff001fed18 = v3099;

    // 0x141574a94: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t562;
    *(uint8_t*)0x7fff001fedd6 = t563;
    *(uint8_t*)0x7fff001fedd5 = t564;
    *(uint8_t*)0x7fff001fedd4 = t565;
    *(uint8_t*)0x7fff001fedd3 = t566;
    *(uint8_t*)0x7fff001fedd2 = t567;
    *(uint8_t*)0x7fff001fedd1 = t568;
    *(uint64_t*)0x7fff001fedd0 = v3112;

    // 0x141574aa8: mov r15d, esi
    *(bytes<0>*)<sym> = t569;

    // 0x141574aab: neg r15d
    *(bytes<0>*)<sym> = t570;

    // 0x141574ab4: and r15d, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x141574aba: sub r14d, esi
    *(bytes<0>*)<sym> = t572;

    // 0x141574abd: and r14d, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x141574ac3: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3125;

    // 0x141574ace: mov ebx, esi
    *(bytes<0>*)<sym> = t569;

    // 0x141574ad0: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t574;
    *(uint8_t*)0x7fff001fed96 = t575;
    *(uint8_t*)0x7fff001fed95 = t576;
    *(uint8_t*)0x7fff001fed94 = t577;
    *(uint8_t*)0x7fff001fed93 = t578;
    *(uint8_t*)0x7fff001fed92 = t579;
    *(uint8_t*)0x7fff001fed91 = t580;
    *(uint64_t*)0x7fff001fed90 = v3032;

    // 0x141574ad7: shr ebx, 0xf
    *(bytes<0>*)<sym> = t581;

    // 0x141574adc: cmp r15w, r14w
    *(bytes<0>*)<sym> = t582;

    // 0x141574ae5: test r15d, r15d
    *(bytes<0>*)<sym> = v3150;

    // 0x141574aeb: add ebx, edx
    *(bytes<0>*)<sym> = t583;

    // 0x141574af0: sub edi, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x141574af2: neg ebx
    *(bytes<0>*)<sym> = t584;

    // 0x141574af4: and ebx, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x141574af7: add edi, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x141574af9: and r8d, edi
    *(bytes<0>*)<sym> = t587;

    // 0x141574afc: shl edi, 0xf
    *(bytes<0>*)<sym> = t588;

    // 0x141574aff: or edi, r14d
    *(bytes<0>*)<sym> = t589;

    // 0x141574b09: mov r15d, esi
    *(bytes<0>*)<sym> = t569;

    // 0x141574b0c: shr r15d, 0x1e
    *(bytes<0>*)<sym> = t590;

    // 0x141574b10: cmp bx, r8w
    *(bytes<0>*)<sym> = t591;

    // 0x141574b18: add r11d, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x141574b1b: test r11d, 0x7fff
    *(bytes<0>*)<sym> = t593;

    // 0x141574b2c: test ebx, ebx
    *(bytes<0>*)<sym> = v3281;

    // 0x141574b43: movzx ecx, r14b
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x141574b47: shl ecx, 0x1e
    *(bytes<0>*)<sym> = t596;

    // 0x141574b4a: and edi, 0x3fffffff
    *(bytes<0>*)<sym> = t597;

    // 0x141574b50: or edi, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x141574bb9: cmp r8, rcx
    *(bytes<0>*)<sym> = t599;

    // 0x141574bcf: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t600;
    *(uint8_t*)0x7fff001fed76 = t601;
    *(uint8_t*)0x7fff001fed75 = t602;
    *(uint8_t*)0x7fff001fed74 = t603;
    *(uint8_t*)0x7fff001fed73 = t604;
    *(uint8_t*)0x7fff001fed72 = t605;
    *(uint8_t*)0x7fff001fed71 = t606;
    *(uint64_t*)0x7fff001fed70 = v3454;

    // 0x141574bf8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t607;
    *(uint8_t*)0x7fff001fede6 = t608;
    *(uint8_t*)0x7fff001fede5 = t609;
    *(uint8_t*)0x7fff001fede4 = t610;
    *(uint8_t*)0x7fff001fede3 = t611;
    *(uint8_t*)0x7fff001fede2 = t612;
    *(uint8_t*)0x7fff001fede1 = t613;
    *(uint64_t*)0x7fff001fede0 = v3559;

    // 0x141574c08: cmp rbx, rcx
    *(bytes<0>*)<sym> = t614;

    // 0x141574c34: and edi, edx
    *(bytes<0>*)<sym> = t615;

    // 0x141574c36: mov dword ptr [rbp - 0x68], edi
    *(uint8_t*)0x7fff001fedcb = t616;
    *(uint8_t*)0x7fff001fedca = t617;
    *(uint8_t*)0x7fff001fedc9 = t618;
    *(uint32_t*)0x7fff001fedc8 = v3730;

    // 0x141574c4d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t619;

    // 0x141574c58: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = t620;

    // 0x141574c60: and ecx, eax
    *(bytes<0>*)<sym> = t621;

    // 0x141574cb8: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t622;
    *(uint8_t*)0x7fff001fee26 = t623;
    *(uint8_t*)0x7fff001fee25 = t624;
    *(uint8_t*)0x7fff001fee24 = t625;
    *(uint8_t*)0x7fff001fee23 = t626;
    *(uint8_t*)0x7fff001fee22 = t627;
    *(uint8_t*)0x7fff001fee21 = t628;
    *(uint64_t*)0x7fff001fee20 = v3892;

    // 0x141574cc9: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x141574ce7: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3961;

    // 0x141574cf8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xefb9006244fc76ef;

    // 0x141574d0e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xefb9006244fc76f0;

    // 0x141574d14: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4011;

    // 0x141574d48: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4065;

    // 0x141574d66: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4105;

    // 0x141574d9a: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x141574da4: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4128;

    // 0x141574e0d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4329;

    // 0x141574e1e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4346;

    // 0x141574e2c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4373;

    // 0x141574e45: cmp r12, r15
    *(bytes<0>*)<sym> = v4213;

    // 0x141574e57: cmp rcx, r15
    *(bytes<0>*)<sym> = v4272;

    // 0x141574e75: cmp r10, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v4364;

    // 0x141574e8e: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141574ec7: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4585;

    // 0x141574efd: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4663;

    // 0x141574f08: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4684;

    // 0x141574f26: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t629;
    *(uint8_t*)0x7fff001fee26 = t630;
    *(uint8_t*)0x7fff001fee25 = t631;
    *(uint8_t*)0x7fff001fee24 = t632;
    *(uint8_t*)0x7fff001fee23 = t633;
    *(uint8_t*)0x7fff001fee22 = t634;
    *(uint8_t*)0x7fff001fee21 = t635;
    *(uint64_t*)0x7fff001fee20 = v4719;

    // 0x141574f31: mov eax, edx
    *(bytes<0>*)<sym> = t636;

    // 0x141574f36: neg eax
    *(bytes<0>*)<sym> = t637;

    // 0x141574f3a: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t638;

    // 0x141574f42: lea eax, [rcx + rdx]
    *(bytes<0>*)<sym> = t639;

    // 0x141574f47: neg esi
    *(bytes<0>*)<sym> = t640;

    // 0x141574f49: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t641;

    // 0x141574f61: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4803;

    // 0x141574f65: sub r14d, ecx
    *(bytes<0>*)<sym> = t642;

    // 0x141574f68: sub r14d, edx
    *(bytes<0>*)<sym> = t643;

    // 0x141574f6b: mov ebx, edx
    *(bytes<0>*)<sym> = t644;

    // 0x141574f82: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4576;

    // 0x141574f8f: sub r10d, r15d
    *(bytes<0>*)<sym> = t645;

    // 0x141574f95: and esi, r12d
    *(bytes<0>*)<sym> = t646;

    // 0x141574f9a: cmp r9d, esi
    *(bytes<0>*)<sym> = t647;

    // 0x141574fa0: add r14d, edx
    *(bytes<0>*)<sym> = t648;

    // 0x141574fa6: and r15d, r12d
    *(bytes<0>*)<sym> = t649;

    // 0x141574fa9: cmp r8d, r15d
    *(bytes<0>*)<sym> = t650;

    // 0x141574fb0: mov r9d, edx
    *(bytes<0>*)<sym> = t651;

    // 0x141574fb3: sub r9d, eax
    *(bytes<0>*)<sym> = t652;

    // 0x141574fb6: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t653;

    // 0x141574fcc: mov r9d, edi
    *(bytes<0>*)<sym> = t654;

    // 0x141574fcf: and r9d, r12d
    *(bytes<0>*)<sym> = t655;

    // 0x141574fd2: mov r8d, r13d
    *(bytes<0>*)<sym> = t656;

    // 0x141574fd5: and r8d, r12d
    *(bytes<0>*)<sym> = t657;

    // 0x141574fd8: add r10d, r13d
    *(bytes<0>*)<sym> = t658;

    // 0x141574fdb: and r10d, r12d
    *(bytes<0>*)<sym> = t659;

    // 0x141574fe0: cmp esi, r10d
    *(bytes<0>*)<sym> = t660;

    // 0x141574fe6: add r14d, edi
    *(bytes<0>*)<sym> = t661;

    // 0x141574fe9: add r14d, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x141574fef: and esi, r12d
    *(bytes<0>*)<sym> = t663;

    // 0x141574ff2: cmp r15d, esi
    *(bytes<0>*)<sym> = t664;

    // 0x141574ff9: lea r15d, [rcx + rdi]
    *(bytes<0>*)<sym> = t665;

    // 0x141574ffd: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = t666;

    // 0x141575012: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t667;
    *(uint8_t*)0x7fff001fee26 = t668;
    *(uint8_t*)0x7fff001fee25 = t669;
    *(uint8_t*)0x7fff001fee24 = t670;
    *(uint8_t*)0x7fff001fee23 = t671;
    *(uint8_t*)0x7fff001fee22 = t672;
    *(uint8_t*)0x7fff001fee21 = t673;
    *(uint64_t*)0x7fff001fee20 = v5118;

    // 0x141575016: mov r11d, eax
    *(bytes<0>*)<sym> = t674;

    // 0x141575028: mov r15d, r11d
    *(bytes<0>*)<sym> = t675;

    // 0x141575037: add r13d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t656;

    // 0x14157503b: and r13d, r12d
    *(bytes<0>*)<sym> = t676;

    // 0x14157503e: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t677;
    *(uint8_t*)0x7fff001fedb6 = t678;
    *(uint8_t*)0x7fff001fedb5 = t679;
    *(uint8_t*)0x7fff001fedb4 = t680;
    *(uint8_t*)0x7fff001fedb3 = t681;
    *(uint8_t*)0x7fff001fedb2 = t682;
    *(uint8_t*)0x7fff001fedb1 = t683;
    *(uint64_t*)0x7fff001fedb0 = v5207;

    // 0x141575044: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14157505a: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v5246;

    // 0x141575064: add edi, eax
    *(bytes<0>*)<sym> = t654;

    // 0x141575069: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t684;
    *(uint8_t*)0x7fff001fedbe = t685;
    *(uint8_t*)0x7fff001fedbd = t686;
    *(uint8_t*)0x7fff001fedbc = t687;
    *(uint8_t*)0x7fff001fedbb = t688;
    *(uint8_t*)0x7fff001fedba = t689;
    *(uint8_t*)0x7fff001fedb9 = t690;
    *(uint64_t*)0x7fff001fedb8 = v5270;

    // 0x14157506d: and r12d, edi
    *(bytes<0>*)<sym> = t691;

    // 0x141575070: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141575076: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141575089: mov edx, esi
    *(bytes<0>*)<sym> = t692;

    // 0x14157508b: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = t692;

    // 0x141575095: movzx eax, r11b
    *(bytes<0>*)<sym> = t693;
    *(bytes<0>*)<sym> = t694;

    // 0x141575194: mov edi, r15d
    *(bytes<0>*)<sym> = t695;

    // 0x14157529f: movzx r9d, al
    *(bytes<0>*)<sym> = t696;

    // 0x1415752a3: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t697;
    *(uint8_t*)0x7fff001fed5e = t698;
    *(uint8_t*)0x7fff001fed5d = t699;
    *(uint8_t*)0x7fff001fed5c = t700;
    *(uint8_t*)0x7fff001fed5b = t701;
    *(uint8_t*)0x7fff001fed5a = t702;
    *(uint8_t*)0x7fff001fed59 = t703;
    *(uint64_t*)0x7fff001fed58 = v5992;

    // 0x1415752be: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t704;
    *(uint8_t*)0x7fff001fee26 = t705;
    *(uint8_t*)0x7fff001fee25 = t706;
    *(uint8_t*)0x7fff001fee24 = t707;
    *(uint8_t*)0x7fff001fee23 = t708;
    *(uint8_t*)0x7fff001fee22 = t709;
    *(uint8_t*)0x7fff001fee21 = t710;
    *(uint64_t*)0x7fff001fee20 = v6015;

    // 0x1415752dd: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6051;

    // 0x14157530d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t711;
    *(uint8_t*)0x7fff001fee2e = t712;
    *(uint8_t*)0x7fff001fee2d = t713;
    *(uint8_t*)0x7fff001fee2c = t714;
    *(uint8_t*)0x7fff001fee2b = t715;
    *(uint8_t*)0x7fff001fee2a = t716;
    *(uint8_t*)0x7fff001fee29 = t717;
    *(uint64_t*)0x7fff001fee28 = v6087;

    // 0x14157531f: and eax, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t718;

    // 0x141575325: and eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t719;

    // 0x14157532b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t720;
    *(uint8_t*)0x7fff001fedde = t721;
    *(uint8_t*)0x7fff001feddd = t722;
    *(uint8_t*)0x7fff001feddc = t723;
    *(uint8_t*)0x7fff001feddb = t724;
    *(uint8_t*)0x7fff001fedda = t725;
    *(uint8_t*)0x7fff001fedd9 = t726;
    *(uint64_t*)0x7fff001fedd8 = v6131;

    // 0x141575366: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t727;
    *(uint8_t*)0x7fff001fedce = t728;
    *(uint8_t*)0x7fff001fedcd = t729;
    *(uint8_t*)0x7fff001fedcc = t730;
    *(uint8_t*)0x7fff001fedcb = t731;
    *(uint8_t*)0x7fff001fedca = t732;
    *(uint8_t*)0x7fff001fedc9 = t733;
    *(uint64_t*)0x7fff001fedc8 = v6202;

    // 0x141575489: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v6542;

    // 0x14157549c: and ebx, esi
    *(bytes<0>*)<sym> = t734;

    // 0x14157549e: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t735;
    *(uint8_t*)0x7fff001fee06 = t736;
    *(uint8_t*)0x7fff001fee05 = t737;
    *(uint8_t*)0x7fff001fee04 = t738;
    *(uint8_t*)0x7fff001fee03 = t739;
    *(uint8_t*)0x7fff001fee02 = t740;
    *(uint8_t*)0x7fff001fee01 = t741;
    *(uint64_t*)0x7fff001fee00 = v6571;

    // 0x1415755b0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6893;

    // 0x1415755fb: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcd31886aae753411;

    // 0x141575666: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t742;
    *(uint8_t*)0x7fff001fee46 = t743;
    *(uint8_t*)0x7fff001fee45 = t744;
    *(uint8_t*)0x7fff001fee44 = t745;
    *(uint8_t*)0x7fff001fee43 = t746;
    *(uint8_t*)0x7fff001fee42 = t747;
    *(uint8_t*)0x7fff001fee41 = t748;
    *(uint64_t*)0x7fff001fee40 = v7111;

    // 0x14157569f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t749;
    *(uint8_t*)0x7fff001fee2e = t750;
    *(uint8_t*)0x7fff001fee2d = t751;
    *(uint8_t*)0x7fff001fee2c = t752;
    *(uint8_t*)0x7fff001fee2b = t724;
    *(uint8_t*)0x7fff001fee2a = t725;
    *(uint8_t*)0x7fff001fee29 = t726;
    *(uint64_t*)0x7fff001fee28 = v7174;

    // 0x1415756fb: mov qword ptr [r9 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t753;
    *(uint8_t*)0x7fff001fee4e = t754;
    *(uint8_t*)0x7fff001fee4d = t755;
    *(uint8_t*)0x7fff001fee4c = t756;
    *(uint8_t*)0x7fff001fee4b = t757;
    *(uint8_t*)0x7fff001fee4a = t758;
    *(uint8_t*)0x7fff001fee49 = t759;
    *(uint64_t*)0x7fff001fee48 = v7332;

    // 0x141575734: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7384;

    // 0x14157574a: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7091;

    // 0x141575758: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t760;
    *(uint8_t*)0x7fff001fee76 = t761;
    *(uint8_t*)0x7fff001fee75 = t762;
    *(uint8_t*)0x7fff001fee74 = t763;
    *(uint8_t*)0x7fff001fee73 = t764;
    *(uint8_t*)0x7fff001fee72 = t765;
    *(uint8_t*)0x7fff001fee71 = t766;
    *(uint64_t*)0x7fff001fee70 = v7443;

    // 0x14157577a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t767;
    *(uint8_t*)0x7fff001fedf6 = t768;
    *(uint8_t*)0x7fff001fedf5 = t769;
    *(uint8_t*)0x7fff001fedf4 = t770;
    *(uint8_t*)0x7fff001fedf3 = t771;
    *(uint8_t*)0x7fff001fedf2 = t772;
    *(uint8_t*)0x7fff001fedf1 = t773;
    *(uint64_t*)0x7fff001fedf0 = v7481;

    // 0x141575791: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t774;
    *(uint8_t*)0x7fff001fed86 = t775;
    *(uint8_t*)0x7fff001fed85 = t776;
    *(uint8_t*)0x7fff001fed84 = t777;
    *(uint8_t*)0x7fff001fed83 = t778;
    *(uint8_t*)0x7fff001fed82 = t779;
    *(uint8_t*)0x7fff001fed81 = t780;
    *(uint64_t*)0x7fff001fed80 = v7523;

    // 0x1415757c1: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t781;
    *(uint8_t*)0x7fff001fef2e = t782;
    *(uint8_t*)0x7fff001fef2d = t783;
    *(uint8_t*)0x7fff001fef2c = t784;
    *(uint8_t*)0x7fff001fef2b = t785;
    *(uint8_t*)0x7fff001fef2a = t786;
    *(uint8_t*)0x7fff001fef29 = t787;
    *(uint64_t*)0x7fff001fef28 = v7582;

    // 0x1415757e4: movzx eax, byte ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t788;

    // 0x1415757fd: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t789;
    *(uint8_t*)0x7fff001fedfe = t790;
    *(uint8_t*)0x7fff001fedfd = t791;
    *(uint8_t*)0x7fff001fedfc = t792;
    *(uint8_t*)0x7fff001fedfb = t793;
    *(uint8_t*)0x7fff001fedfa = t794;
    *(uint8_t*)0x7fff001fedf9 = t795;
    *(uint64_t*)0x7fff001fedf8 = v7647;

    // 0x14157580f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t796;
    *(uint8_t*)0x7fff001fed3e = t797;
    *(uint8_t*)0x7fff001fed3d = t798;
    *(uint8_t*)0x7fff001fed3c = t799;
    *(uint8_t*)0x7fff001fed3b = t800;
    *(uint8_t*)0x7fff001fed3a = t801;
    *(uint8_t*)0x7fff001fed39 = t802;
    *(uint64_t*)0x7fff001fed38 = v7664;

    // 0x141575821: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v7681;

    // 0x14157586c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t803;
    *(uint8_t*)0x7fff001fed66 = t804;
    *(uint8_t*)0x7fff001fed65 = t805;
    *(uint8_t*)0x7fff001fed64 = t806;
    *(uint8_t*)0x7fff001fed63 = t807;
    *(uint8_t*)0x7fff001fed62 = t808;
    *(uint8_t*)0x7fff001fed61 = t809;
    *(uint64_t*)0x7fff001fed60 = v7734;

    // 0x141575887: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t810;
    *(uint8_t*)0x7fff001fee0e = t811;
    *(uint8_t*)0x7fff001fee0d = t812;
    *(uint8_t*)0x7fff001fee0c = t813;
    *(uint8_t*)0x7fff001fee0b = t814;
    *(uint8_t*)0x7fff001fee0a = t815;
    *(uint8_t*)0x7fff001fee09 = t816;
    *(uint64_t*)0x7fff001fee08 = v7779;

    // 0x1415758b1: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t817;
    *(uint8_t*)0x7fff001fee26 = t818;
    *(uint8_t*)0x7fff001fee25 = t819;
    *(uint8_t*)0x7fff001fee24 = t820;
    *(uint8_t*)0x7fff001fee23 = t821;
    *(uint8_t*)0x7fff001fee22 = t822;
    *(uint8_t*)0x7fff001fee21 = t823;
    *(uint64_t*)0x7fff001fee20 = v7832;

    // 0x1415758c5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x21;
    *(uint8_t*)0x7fff001fed46 = 0x5e;
    *(uint8_t*)0x7fff001fed45 = 0xaf;
    *(uint8_t*)0x7fff001fed44 = 0xaf;
    *(uint8_t*)0x7fff001fed43 = 0x91;
    *(uint8_t*)0x7fff001fed42 = 0x80;
    *(uint8_t*)0x7fff001fed41 = 0x4c;
    *(uint64_t*)0x7fff001fed40 = v7855;

    // 0x1415758d9: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xa4;
    *(uint8_t*)0x7fff001fed6e = 0xfb;
    *(uint8_t*)0x7fff001fed6d = 0xfd;
    *(uint8_t*)0x7fff001fed6c = 0x30;
    *(uint8_t*)0x7fff001fed6b = 0x66;
    *(uint8_t*)0x7fff001fed6a = 0xe6;
    *(uint8_t*)0x7fff001fed69 = 0x47;
    *(uint64_t*)0x7fff001fed68 = v7875;

    // 0x1415758ef: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t824;
    *(uint8_t*)0x7fff001fee2e = t825;
    *(uint8_t*)0x7fff001fee2d = t826;
    *(uint8_t*)0x7fff001fee2c = t827;
    *(uint8_t*)0x7fff001fee2b = t828;
    *(uint8_t*)0x7fff001fee2a = t829;
    *(uint8_t*)0x7fff001fee29 = t830;
    *(uint64_t*)0x7fff001fee28 = v7906;

    // 0x1415758fa: mov r11d, esi
    *(bytes<0>*)<sym> = t831;

    // 0x14157590f: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t832;
    *(uint8_t*)0x7fff001fed4e = t833;
    *(uint8_t*)0x7fff001fed4d = t834;
    *(uint8_t*)0x7fff001fed4c = t835;
    *(uint8_t*)0x7fff001fed4b = t836;
    *(uint8_t*)0x7fff001fed4a = t837;
    *(uint8_t*)0x7fff001fed49 = t838;
    *(uint64_t*)0x7fff001fed48 = v7948;

    // 0x141575919: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t839;
    *(uint8_t*)0x7fff001fedd6 = t840;
    *(uint8_t*)0x7fff001fedd5 = t841;
    *(uint8_t*)0x7fff001fedd4 = t842;
    *(uint8_t*)0x7fff001fedd3 = t843;
    *(uint8_t*)0x7fff001fedd2 = t844;
    *(uint8_t*)0x7fff001fedd1 = t845;
    *(uint64_t*)0x7fff001fedd0 = v7961;

    // 0x141575925: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t846;
    *(uint8_t*)0x7fff001fed9e = t847;
    *(uint8_t*)0x7fff001fed9d = t848;
    *(uint8_t*)0x7fff001fed9c = t849;
    *(uint8_t*)0x7fff001fed9b = t850;
    *(uint8_t*)0x7fff001fed9a = t851;
    *(uint8_t*)0x7fff001fed99 = t852;
    *(uint64_t*)0x7fff001fed98 = v7982;

    // 0x141575930: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = t853;
    *(uint8_t*)0x7fff001fed0e = t854;
    *(uint8_t*)0x7fff001fed0d = t855;
    *(uint8_t*)0x7fff001fed0c = t856;
    *(uint8_t*)0x7fff001fed0b = t857;
    *(uint8_t*)0x7fff001fed0a = t858;
    *(uint8_t*)0x7fff001fed09 = t859;
    *(uint64_t*)0x7fff001fed08 = v7997;

    // 0x141575948: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t860;
    *(uint8_t*)0x7fff001fedb6 = t861;
    *(uint8_t*)0x7fff001fedb5 = t862;
    *(uint8_t*)0x7fff001fedb4 = t863;
    *(uint8_t*)0x7fff001fedb3 = t864;
    *(uint8_t*)0x7fff001fedb2 = t865;
    *(uint8_t*)0x7fff001fedb1 = t866;
    *(uint64_t*)0x7fff001fedb0 = v8016;

    // 0x141575965: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t867;
    *(uint8_t*)0x7fff001fedce = t868;
    *(uint8_t*)0x7fff001fedcd = t869;
    *(uint8_t*)0x7fff001fedcc = t870;
    *(uint8_t*)0x7fff001fedcb = t871;
    *(uint8_t*)0x7fff001fedca = t872;
    *(uint8_t*)0x7fff001fedc9 = t873;
    *(uint64_t*)0x7fff001fedc8 = v8041;

    // 0x141575976: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t874;
    *(uint8_t*)0x7fff001fedbe = t875;
    *(uint8_t*)0x7fff001fedbd = t876;
    *(uint8_t*)0x7fff001fedbc = t877;
    *(uint8_t*)0x7fff001fedbb = t878;
    *(uint8_t*)0x7fff001fedba = t879;
    *(uint8_t*)0x7fff001fedb9 = t880;
    *(uint64_t*)0x7fff001fedb8 = v8074;

    // 0x14157598e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t881;
    *(uint8_t*)0x7fff001fedc6 = t882;
    *(uint8_t*)0x7fff001fedc5 = t883;
    *(uint8_t*)0x7fff001fedc4 = t884;
    *(uint8_t*)0x7fff001fedc3 = t885;
    *(uint8_t*)0x7fff001fedc2 = t886;
    *(uint8_t*)0x7fff001fedc1 = t887;
    *(uint64_t*)0x7fff001fedc0 = v8107;

    // 0x14157599c: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t888;
    *(uint8_t*)0x7fff001fee1e = t889;
    *(uint8_t*)0x7fff001fee1d = t890;
    *(uint8_t*)0x7fff001fee1c = t891;
    *(uint8_t*)0x7fff001fee1b = t892;
    *(uint8_t*)0x7fff001fee1a = t893;
    *(uint8_t*)0x7fff001fee19 = t894;
    *(uint64_t*)0x7fff001fee18 = v8138;

    // 0x1415759a3: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t895;
    *(uint8_t*)0x7fff001fee06 = t896;
    *(uint8_t*)0x7fff001fee05 = t897;
    *(uint8_t*)0x7fff001fee04 = t898;
    *(uint8_t*)0x7fff001fee03 = t899;
    *(uint8_t*)0x7fff001fee02 = t900;
    *(uint8_t*)0x7fff001fee01 = t901;
    *(uint64_t*)0x7fff001fee00 = v8153;

    // 0x1415759ea: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t902;
    *(uint8_t*)0x7fff001feda6 = t903;
    *(uint8_t*)0x7fff001feda5 = t904;
    *(uint8_t*)0x7fff001feda4 = t905;
    *(uint8_t*)0x7fff001feda3 = t906;
    *(uint8_t*)0x7fff001feda2 = t907;
    *(uint8_t*)0x7fff001feda1 = t908;
    *(uint64_t*)0x7fff001feda0 = v8216;

    // 0x1415759f3: movzx esi, al
    *(bytes<0>*)<sym> = t909;
    *(bytes<0>*)<sym> = t910;

    // 0x141575a25: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t911;
    *(uint8_t*)0x7fff001fede6 = t912;
    *(uint8_t*)0x7fff001fede5 = t913;
    *(uint8_t*)0x7fff001fede4 = t914;
    *(uint8_t*)0x7fff001fede3 = t915;
    *(uint8_t*)0x7fff001fede2 = t916;
    *(uint8_t*)0x7fff001fede1 = t917;
    *(uint64_t*)0x7fff001fede0 = v8288;

    // 0x141575a3e: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t918;
    *(uint8_t*)0x7fff001fed76 = t919;
    *(uint8_t*)0x7fff001fed75 = t920;
    *(uint8_t*)0x7fff001fed74 = t921;
    *(uint8_t*)0x7fff001fed73 = t922;
    *(uint8_t*)0x7fff001fed72 = t923;
    *(uint8_t*)0x7fff001fed71 = t924;
    *(uint64_t*)0x7fff001fed70 = v8319;

    // 0x141575a56: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t925;
    *(uint8_t*)0x7fff001fed5e = t926;
    *(uint8_t*)0x7fff001fed5d = t927;
    *(uint8_t*)0x7fff001fed5c = t928;
    *(uint8_t*)0x7fff001fed5b = t929;
    *(uint8_t*)0x7fff001fed5a = t930;
    *(uint8_t*)0x7fff001fed59 = t931;
    *(uint64_t*)0x7fff001fed58 = v8352;

    // 0x141575a73: add qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t932;
    *(uint8_t*)0x7fff001fed7e = t933;
    *(uint8_t*)0x7fff001fed7d = t934;
    *(uint8_t*)0x7fff001fed7c = t935;
    *(uint8_t*)0x7fff001fed7b = t936;
    *(uint8_t*)0x7fff001fed7a = t937;
    *(uint8_t*)0x7fff001fed79 = t938;
    *(uint64_t*)0x7fff001fed78 = v8370;

    // 0x141575a81: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t939;
    *(uint8_t*)0x7fff001fedfe = t940;
    *(uint8_t*)0x7fff001fedfd = t941;
    *(uint8_t*)0x7fff001fedfc = t942;
    *(uint8_t*)0x7fff001fedfb = t943;
    *(uint8_t*)0x7fff001fedfa = t944;
    *(uint8_t*)0x7fff001fedf9 = t945;
    *(uint64_t*)0x7fff001fedf8 = v8423;

    // 0x141575aab: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t946;
    *(uint8_t*)0x7fff001fee0e = t947;
    *(uint8_t*)0x7fff001fee0d = t948;
    *(uint8_t*)0x7fff001fee0c = t949;
    *(uint8_t*)0x7fff001fee0b = t950;
    *(uint8_t*)0x7fff001fee0a = t951;
    *(uint8_t*)0x7fff001fee09 = t952;
    *(uint64_t*)0x7fff001fee08 = v8486;

    // 0x141575acb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8525;

    // 0x141575afb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8580;

    // 0x141575b10: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8607;

    // 0x141575b22: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8640;

    // 0x141575b38: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8665;

    // 0x141575b40: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8680;

    // 0x141575b90: mov qword ptr [r10 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t953;
    *(uint8_t*)0x7fff001fef36 = t954;
    *(uint8_t*)0x7fff001fef35 = t955;
    *(uint8_t*)0x7fff001fef34 = t956;
    *(uint8_t*)0x7fff001fef33 = t957;
    *(uint8_t*)0x7fff001fef32 = t958;
    *(uint8_t*)0x7fff001fef31 = t959;
    *(uint64_t*)0x7fff001fef30 = v8778;

    // 0x141575be2: xor r12d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t960;

    // 0x141575bf0: imul eax, r12d
    *(bytes<0>*)<sym> = t961;

    // 0x141575bfb: xor esi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t962;

    // 0x141575c01: imul r8d, esi
    *(bytes<0>*)<sym> = t963;

    // 0x141575c05: xor r8d, eax
    *(bytes<0>*)<sym> = t964;

    // 0x141575c10: movzx eax, r8b
    *(bytes<0>*)<sym> = t965;
    *(bytes<0>*)<sym> = t966;

    // 0x141575c5c: mov qword ptr [r10 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t967;
    *(uint8_t*)0x7fff001fef3e = t968;
    *(uint8_t*)0x7fff001fef3d = t969;
    *(uint8_t*)0x7fff001fef3c = t970;
    *(uint8_t*)0x7fff001fef3b = t971;
    *(uint8_t*)0x7fff001fef3a = t972;
    *(uint8_t*)0x7fff001fef39 = t973;
    *(uint64_t*)0x7fff001fef38 = v9061;

    // 0x141575c6a: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t974;
    *(uint8_t*)0x7fff001fef66 = t975;
    *(uint8_t*)0x7fff001fef65 = t976;
    *(uint8_t*)0x7fff001fef64 = t977;
    *(uint8_t*)0x7fff001fef63 = t978;
    *(uint8_t*)0x7fff001fef62 = t979;
    *(uint8_t*)0x7fff001fef61 = t980;
    *(uint64_t*)0x7fff001fef60 = v9080;

    // 0x141575c7c: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t981;
    *(uint8_t*)0x7fff001fef9e = t982;
    *(uint8_t*)0x7fff001fef9d = t983;
    *(uint8_t*)0x7fff001fef9c = t984;
    *(uint8_t*)0x7fff001fef9b = t985;
    *(uint8_t*)0x7fff001fef9a = t986;
    *(uint8_t*)0x7fff001fef99 = t987;
    *(uint64_t*)0x7fff001fef98 = v9095;

    // 0x141575cb0: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t988;
    *(uint8_t*)0x7fff001fefb6 = t989;
    *(uint8_t*)0x7fff001fefb5 = t990;
    *(uint8_t*)0x7fff001fefb4 = t991;
    *(uint8_t*)0x7fff001fefb3 = t992;
    *(uint8_t*)0x7fff001fefb2 = t993;
    *(uint8_t*)0x7fff001fefb1 = t994;
    *(uint64_t*)0x7fff001fefb0 = v9152;

    // 0x141575cd3: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t995;
    *(uint8_t*)0x7fff001fefde = t996;
    *(uint8_t*)0x7fff001fefdd = t997;
    *(uint8_t*)0x7fff001fefdc = t998;
    *(uint8_t*)0x7fff001fefdb = t999;
    *(uint8_t*)0x7fff001fefda = t1000;
    *(uint8_t*)0x7fff001fefd9 = t1001;
    *(uint64_t*)0x7fff001fefd8 = v9191;

    // 0x14043608e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x140436093;

    // 0x14043609b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x14043609f;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1002;
    *(uint8_t*)0x600000000400 = t1002;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1003;
    *(uint8_t*)0x600000000400 = t1003;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1004;
    *(uint8_t*)0x600000000400 = t1004;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1005;
    *(uint8_t*)0x600000000400 = t1005;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1006;
    *(uint8_t*)0x600000000400 = t1006;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1007;
    *(uint8_t*)0x600000000400 = t1007;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1008;
    *(uint8_t*)0x600000000400 = t1008;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1009;
    *(uint8_t*)0x600000000400 = t1009;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1010;
    *(uint8_t*)0x600000000400 = t1010;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1011;
    *(uint8_t*)0x600000000400 = t1011;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1012;
    *(uint8_t*)0x600000000400 = t1012;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1013;
    *(uint8_t*)0x600000000400 = t1013;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1014;
    *(uint8_t*)0x600000000400 = t1014;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1015;
    *(uint8_t*)0x600000000400 = t1015;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1016;
    *(uint8_t*)0x600000000400 = t1016;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1017;
    *(uint8_t*)0x600000000400 = t1017;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1018;
    *(uint8_t*)0x600000000400 = t1018;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1019;
    *(uint8_t*)0x600000000400 = t1019;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1020;
    *(uint8_t*)0x600000000400 = t1020;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1021;
    *(uint8_t*)0x600000000400 = t1021;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1022;
    *(uint8_t*)0x600000000400 = t1022;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1023;
    *(uint8_t*)0x600000000400 = t1023;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1024;
    *(uint8_t*)0x600000000400 = t1024;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1025;
    *(uint8_t*)0x600000000400 = t1025;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1026;
    *(uint8_t*)0x600000000400 = t1026;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1027;
    *(uint8_t*)0x600000000400 = t1027;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1028;
    *(uint8_t*)0x600000000400 = t1028;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1029;
    *(uint8_t*)0x600000000400 = t1029;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1030;
    *(uint8_t*)0x600000000400 = t1030;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1031;
    *(uint8_t*)0x600000000400 = t1031;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1032;
    *(uint8_t*)0x600000000400 = t1032;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1033;
    *(uint8_t*)0x600000000400 = t1033;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1034;
    *(uint8_t*)0x600000000400 = t1034;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1035;
    *(uint8_t*)0x600000000400 = t1035;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1036;
    *(uint8_t*)0x600000000400 = t1036;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1037;
    *(uint8_t*)0x600000000400 = t1037;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1038;
    *(uint8_t*)0x600000000400 = t1038;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1039;
    *(uint8_t*)0x600000000400 = t1039;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1040;
    *(uint8_t*)0x600000000400 = t1040;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1041;
    *(uint8_t*)0x600000000400 = t1041;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1042;
    *(uint8_t*)0x600000000400 = t1042;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t1043;
    *(uint8_t*)0x600000000400 = t1043;
```
