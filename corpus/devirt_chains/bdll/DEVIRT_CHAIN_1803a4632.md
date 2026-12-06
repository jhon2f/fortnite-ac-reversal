# Devirtualized pseudocode — chain bdll_1803a4632

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a4632` |
| seed | `0xf7caa4a3ed884bb9` |
| insns_emulated | `1033` |
| expected_insns | `5346` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803e60fb)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803e60fb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 883 |
| raw mem_writes | 1344 |
| stmts after lifting | 2227 |
| constant-only writes before fold | 1281 |
| constant-only writes after fold  | 1281 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 573 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xee7658a2aeb645bd
   rcx = 0x1803e60ea
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803e60fb
```

## CSE common sub-expressions

```
    t1 = (v2937 - v2883)
    t2 = (v2947 - v2817)
    t3 = (v2957 + v2949)
    t4 = (v2817 + v2883)
    t5 = (v2971 + v2967)
    t6 = (v3009 - v3002)
    t7 = (v3019 + v3011)
    t8 = (v3002 + v2883)
    t9 = (v3033 + v3029)
   t10 = (v3058 - v3051)
   t11 = (v3068 + v3060)
   t12 = (v3051 + v2883)
   t13 = (v3082 + v3078)
   t14 = (v3400 - v3393)
   t15 = (v3410 + v3402)
   t16 = (v3393 + v2883)
   t17 = (v3424 + v3420)
   t18 = (v2939 - v3474)
   t19 = (v3489 + v3481)
   t20 = (v3474 + v2883)
   t21 = (v3503 + v3499)
   t22 = (v2883 - v3541)
   t23 = (v3543 + v3534)
   t24 = (v3559 + v3551)
   t25 = (v3573 ^ v3571)
   t26 = (v3575 * v3571)
   t27 = (v3586 >> 0x3c)
   t28 = (v3595 >> 0x20)
   t29 = (v3597 >> (zext<64>(extract<7:0>(v3588)) & 0x3f))
   t30 = (v3613 ^ v3611)
   t31 = (v3615 * v3611)
   t32 = (v3626 >> 0x3c)
   t33 = (v3635 >> 0x20)
   t34 = (v3637 >> (zext<64>(extract<7:0>(v3628)) & 0x3f))
   t35 = (v3604 ^ v3582)
   t36 = (v3651 * v3571)
   t37 = (v3644 ^ v3622)
   t38 = (v3662 * v3611)
   t39 = (v3675 ^ v3673)
   t40 = (v3677 * v3673)
   t41 = (v3688 >> 0x3c)
   t42 = (v3697 >> 0x20)
   t43 = (v3699 >> (zext<64>(extract<7:0>(v3690)) & 0x3f))
   t44 = (v3706 ^ v3684)
   t45 = (v3713 * v3673)
   t46 = (v3658 ^ v3669)
   t47 = (v3757 + v3739)
   t48 = (v3720 ^ v3669)
   t49 = concat(0x0, ((v3789 == 0) ? 0x1 : 0x0))
   t50 = concat(extract<63:8>(v3420), ((v3789 == 1) ? 0x1 : 0x0))
   t51 = (v3812 ^ v3810)
   t52 = (v3814 * v3810)
   t53 = (v3825 >> 0x3c)
   t54 = (v3834 >> 0x20)
   t55 = (v3836 >> (zext<64>(extract<7:0>(v3827)) & 0x3f))
   t56 = (v3843 ^ v3821)
   t57 = (v3850 * v3810)
   t58 = (v3857 ^ v3669)
   t59 = concat(0x0, ((v3890 == 0) ? 0x1 : 0x0))
   t60 = concat(0x0, ((v3890 == 1) ? 0x1 : 0x0))
   t61 = (v3282 ^ v3920)
   t62 = (v3922 * v3920)
   t63 = (v3933 >> 0x3c)
   t64 = (v3942 >> 0x20)
   t65 = (v3944 >> (zext<64>(extract<7:0>(v3935)) & 0x3f))
   t66 = (v3951 ^ v3929)
   t67 = (v3958 * v3920)
   t68 = (v3965 ^ v3669)
   t69 = zext<?>(v3976)
   t70 = concat(extract<63:8>(v3977), (((v3890 == 1) ? 0x1 : 0x0) & ((v3789 == 1) ? 0x1 : 0x0)))
   t71 = concat(0x0, ((v4001 == 0) ? 0x1 : 0x0))
   t72 = concat(0x0, ((v4001 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4028)
   t74 = zext<?>(v4038)
   t75 = (v3759 * v4039)
   t76 = (v4255 - v4057)
   t77 = (v4591 - v4583)
   t78 = (v4601 + v4593)
   t79 = (v4642 ^ v4640)
   t80 = (v4644 * v4640)
   t81 = (v4655 >> 0x3c)
   t82 = (v4664 >> 0x20)
   t83 = (v4666 >> (zext<64>(extract<7:0>(v4657)) & 0x3f))
   t84 = (v4673 ^ v4651)
   t85 = (v4692 * v4640)
   t86 = (v4705 ^ v4703)
   t87 = (v4707 * v4703)
   t88 = (v4718 >> 0x3c)
   t89 = (v4727 >> 0x20)
   t90 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
   t91 = (v4736 ^ v4714)
   t92 = (v4743 * v4703)
   t93 = (v4776 - v4684)
   t94 = (v4699 ^ v4750)
   t95 = (v4826 ^ v4824)
   t96 = (v4828 * v4824)
   t97 = (v4839 >> 0x3c)
   t98 = (v4848 >> 0x20)
   t99 = (v4850 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
  t100 = (v4857 ^ v4835)
  t101 = (v4864 * v4824)
  t102 = (v4871 ^ v4750)
  t103 = concat(0x0, ((v4890 == 1) ? 0x1 : 0x0))
  t104 = (v4900 ^ v4898)
  t105 = (v4902 * v4898)
  t106 = (v4913 >> 0x3c)
  t107 = (v4922 >> 0x20)
  t108 = (v4924 >> (zext<64>(extract<7:0>(v4915)) & 0x3f))
  t109 = (v4931 ^ v4909)
  t110 = (v4938 * v4898)
  t111 = (v4945 ^ v4750)
  t112 = concat(0x0, ((v4964 == 1) ? 0x1 : 0x0))
  t113 = (v4974 ^ v4972)
  t114 = (v4976 * v4972)
  t115 = (v4987 >> 0x3c)
  t116 = (v4996 >> 0x20)
  t117 = (v4998 >> (zext<64>(extract<7:0>(v4989)) & 0x3f))
  t118 = (v5005 ^ v4983)
  t119 = (v5012 * v4972)
  t120 = (v5019 ^ v4750)
  t121 = (v5023 - v4684)
  t122 = (v5048 ^ v5046)
  t123 = (v5050 * v5046)
  t124 = (v5061 >> 0x3c)
  t125 = (v5070 >> 0x20)
  t126 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
  t127 = (v5086 + v5038)
  t128 = (v5079 ^ v5057)
  t129 = (v5096 * v5046)
  t130 = (v5109 ^ v5107)
  t131 = (v5111 * v5107)
  t132 = (v5122 >> 0x3c)
  t133 = (v5131 >> 0x20)
  t134 = (v5133 >> (zext<64>(extract<7:0>(v5124)) & 0x3f))
  t135 = (v5140 ^ v5118)
  t136 = (v5147 * v5107)
  t137 = zext<?>(v5158)
  t138 = concat(extract<63:8>(v5159), (((v4890 == 1) ? 0x1 : 0x0) & ((v4818 == 1) ? 0x1 : 0x0)))
  t139 = concat(extract<63:8>(v5159), ((((v4890 == 1) ? 0x1 : 0x0) & ((v4818 == 1) ? 0x1 : 0x0)) & ((v4964 == 1) ? 0x1 : 0x0)))
  t140 = zext<?>(v5176)
  t141 = (v5222 - v5214)
  t142 = (v5154 ^ v5103)
  t143 = concat(0x35a7612fa4fc9c, ((v5264 == 1) ? 0x1 : 0x0))
  t144 = (v5270 ^ v5268)
  t145 = (v5272 * v5268)
  t146 = (v5283 >> 0x3c)
  t147 = (v5292 >> 0x20)
  t148 = (v5294 >> (zext<64>(extract<7:0>(v5285)) & 0x3f))
  t149 = (v5301 ^ v5279)
  t150 = (v5308 * v5268)
  t151 = (v5315 ^ v5103)
  t152 = concat(0x0, ((v5334 == 1) ? 0x1 : 0x0))
  t153 = (v5344 ^ v5342)
  t154 = (v5346 * v5342)
  t155 = (v5357 >> 0x3c)
  t156 = (v5366 >> 0x20)
  t157 = (v5368 >> (zext<64>(extract<7:0>(v5359)) & 0x3f))
  t158 = (v5375 ^ v5353)
  t159 = (v5382 * v5342)
  t160 = (v5389 ^ v5103)
  t161 = concat(extract<63:8>(v5393), ((v5408 == 1) ? 0x1 : 0x0))
  t162 = (v3254 ^ v5416)
  t163 = (v5418 * v5416)
  t164 = (v5429 >> 0x3c)
  t165 = (v5438 >> 0x20)
  t166 = (v5440 >> (zext<64>(extract<7:0>(v5431)) & 0x3f))
  t167 = (v5447 ^ v5425)
  t168 = (v5454 * v5416)
  t169 = (v5461 ^ v5103)
  t170 = (v5483 - v4684)
  t171 = (v5517 + v5509)
  t172 = (v5214 + v3098)
  t173 = (v5543 + v5535)
  t174 = concat(0x0, (((v5334 == 1) ? 0x1 : 0x0) & ((v5264 == 1) ? 0x1 : 0x0)))
  t175 = concat(0x0, ((((v5334 == 1) ? 0x1 : 0x0) & ((v5264 == 1) ? 0x1 : 0x0)) & ((v5408 == 1) ? 0x1 : 0x0)))
  t176 = zext<?>(v5572)
  t177 = (v5649 * v5651)
  t178 = concat(extract<63:8>(v5651), ((v4890 == 1) ? 0x1 : 0x0))
  t179 = concat(extract<63:8>(v5651), (((v4890 == 1) ? 0x1 : 0x0) & ((v4964 == 1) ? 0x1 : 0x0)))
  t180 = concat(extract<63:8>(v5651), ((((v4890 == 1) ? 0x1 : 0x0) & ((v4964 == 1) ? 0x1 : 0x0)) & ((v4818 == 1) ? 0x1 : 0x0)))
  t181 = zext<?>(v5736)
  t182 = concat(0x0, (((v5334 == 1) ? 0x1 : 0x0) & ((v5408 == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, ((((v5334 == 1) ? 0x1 : 0x0) & ((v5408 == 1) ? 0x1 : 0x0)) & ((v5264 == 1) ? 0x1 : 0x0)))
  t184 = zext<?>(v5781)
  t185 = concat(v3522, v3523, v3524, v3525, v3526, v3527, v3528, v5707)
  t186 = concat(extract<63:8>(v5661), 0x1)
  t187 = (v6169 - v6171)
  t188 = (v5848 - v6171)
  t189 = (v6171 + v6208)
  t190 = (v6212 - v6208)
  t191 = (v6173 - v6208)
  t192 = (v6302 - v6295)
  t193 = (v6312 + v6304)
  t194 = (v6344 + v6338)
  t195 = (v6387 | v3892)
  t196 = (v6389 | v6380)
  t197 = (v6405 * v6407)
  t198 = (v6420 * v6407)
  t199 = (v6433 * v6427)
  t200 = (v6435 + v6409)
  t201 = (v6447 * v6431)
  t202 = (v6427 * v6403)
  t203 = (v6453 + v6449)
  t204 = (v6497 * v6499)
  t205 = zext<?>(v6832)
  t206 = concat(extract<63:8>(v6833), (((v3789 == 0) ? 0x1 : 0x0) | ((v4001 == 0) ? 0x1 : 0x0)))
  t207 = (v6835 | v6844)
  t208 = (v6846 | v6830)
  t209 = concat(0x0, ((v5264 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((v5264 == 1) ? 0x1 : 0x0) & ((v5408 == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, ((((v5264 == 1) ? 0x1 : 0x0) & ((v5408 == 1) ? 0x1 : 0x0)) & ((v5334 == 1) ? 0x1 : 0x0)))
  t212 = concat(extract<63:8>(v6878), 0x0)
  t213 = zext<?>(v6888)
  t214 = (v6759 * v6898)
  t215 = (v6909 - v6905)
  t216 = (v6919 + v6905)
  t217 = zext<?>(v6948)
  t218 = concat(extract<63:8>(v6949), (((v3890 == 0) ? 0x1 : 0x0) | (((v3789 == 0) ? 0x1 : 0x0) | ((v4001 == 0) ? 0x1 : 0x0))))
  t219 = zext<?>(v6966)
  t220 = concat(extract<63:16>(v6969), (zext<?>(v6965) * 0xc0))
  t221 = zext<?>(v6975)
  t222 = concat(extract<63:8>(v6971), 0xf8)
  t223 = concat(extract<63:8>(v6971), (0xf8 - extract<7:0>((zext<?>(v6965) * 0xc0))))
  t224 = concat(extract<63:16>(v6969), 0x0)
  t225 = concat(extract<63:8>(v6988), extract<7:0>((zext<?>(v6965) * 0xc0)))
  t226 = concat(extract<63:8>(v6988), (extract<7:0>((zext<?>(v6965) * 0xc0)) + 0x40))
  t227 = (v7012 >> 0x30)
  t228 = (v6933 >> 0x20)
  t229 = zext<?>(v7044)
  t230 = zext<?>(v7049)
  t231 = concat(extract<63:8>(v7050), (extract<7:0>(v7049) + 0xa9))
  t232 = concat(extract<63:16>(v7050), 0x0)
  t233 = concat(extract<63:8>(v7062), extract<7:0>(v7044))
  t234 = (v7074 * v6898)
  t235 = (v6898 * v7080)
  t236 = (v7086 + v7082)
  t237 = (v7076 + v7080)
  t238 = concat(extract<63:8>(v7062), (extract<7:0>(v7044) + 0x4e))
  t239 = (v7128 >> 0x30)
  t240 = (v7108 >> 0x20)
  t241 = zext<?>(v7196)
  t242 = concat(extract<63:8>(v7199), (v4027 & ((v4001 == 1) ? 0x1 : 0x0)))
  t243 = concat(extract<63:16>(v7199), (zext<?>((v4027 & ((v4001 == 1) ? 0x1 : 0x0))) * 0x5c))
  t244 = zext<?>(v7212)
  t245 = concat(extract<63:8>(v7213), (extract<7:0>((zext<?>((v4027 & ((v4001 == 1) ? 0x1 : 0x0))) * 0x5c)) + 0x3))
  t246 = concat(0x995e28, (0x37 - (extract<7:0>((zext<?>((v4027 & ((v4001 == 1) ? 0x1 : 0x0))) * 0x5c)) + 0x3)))
  t247 = (v7245 + v3739)
  t248 = concat(extract<63:8>(v7261), (((v4001 == 1) ? 0x1 : 0x0) & ((v3789 == 1) ? 0x1 : 0x0)))
  t249 = zext<?>(v7271)
  t250 = zext<?>(v7276)
  t251 = (v7291 - v7284)
  t252 = (v7277 * v7293)
  t253 = (v7301 + v7284)
  t254 = (v7315 - v7305)
  t255 = (v7342 - v7334)
  t256 = concat(0x0, (extract<7:0>((zext<?>((v4027 & ((v4001 == 1) ? 0x1 : 0x0))) * 0x5c)) + 0x3))
  t257 = concat(extract<63:8>(v7334), 0xde)
  t258 = concat(extract<63:8>(v7334), (0xde - (extract<7:0>((zext<?>((v4027 & ((v4001 == 1) ? 0x1 : 0x0))) * 0x5c)) + 0x3)))
  t259 = concat(extract<63:16>(v7334), 0x0)
  t260 = concat(extract<63:8>(v7382), (extract<7:0>((zext<?>((v4027 & ((v4001 == 1) ? 0x1 : 0x0))) * 0x5c)) + 0x3))
  t261 = (v7398 >> 0x30)
  t262 = (v7356 >> 0x20)
  t263 = (v7432 + v5465)
  t264 = (v7253 >> 0x38)
  t265 = zext<?>(v7455)
  t266 = concat(extract<63:8>(v7456), (extract<7:0>(v7440) - extract<7:0>(v7448)))
  t267 = concat(0x0, (extract<7:0>(v7440) - extract<7:0>(v7448)))
  t268 = concat(0x0, extract<7:0>(v7472))
  t269 = (v7440 >> 0x8)
  t270 = (v7582 * v7584)
  t271 = (v7590 * v7584)
  t272 = (v7596 + v7592)
  t273 = (v7618 + v7610)
  t274 = (v7640 + v7632)
  t275 = (v7662 + v7654)
  t276 = (v7684 + v7676)
  t277 = (v7706 + v7698)
  t278 = (v7586 + v3176)
  t279 = (v7768 + v5610)
  t280 = (v7784 + v7776)
  t281 = concat(v7408, v7426, v7427, v7412, v7413, v7414, v7415, v7395)
  t282 = zext<?>(v7808)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2050)
  t291 = extract<55:48>(v2050)
  t292 = extract<47:40>(v2050)
  t293 = extract<39:32>(v2050)
  t294 = extract<31:24>(v2050)
  t295 = extract<23:16>(v2050)
  t296 = extract<15:8>(v2050)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2049)
  t312 = extract<55:48>(v2049)
  t313 = extract<47:40>(v2049)
  t314 = extract<39:32>(v2049)
  t315 = extract<31:24>(v2049)
  t316 = extract<23:16>(v2049)
  t317 = extract<15:8>(v2049)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2054)
  t326 = extract<55:48>(v2054)
  t327 = extract<47:40>(v2054)
  t328 = extract<39:32>(v2054)
  t329 = extract<31:24>(v2054)
  t330 = extract<23:16>(v2054)
  t331 = extract<15:8>(v2054)
  t332 = extract<63:56>(v2051)
  t333 = extract<55:48>(v2051)
  t334 = extract<47:40>(v2051)
  t335 = extract<39:32>(v2051)
  t336 = extract<31:24>(v2051)
  t337 = extract<23:16>(v2051)
  t338 = extract<15:8>(v2051)
  t339 = extract<63:56>(v2247)
  t340 = extract<55:48>(v2247)
  t341 = extract<47:40>(v2247)
  t342 = extract<39:32>(v2247)
  t343 = extract<31:24>(v2247)
  t344 = extract<23:16>(v2247)
  t345 = extract<15:8>(v2247)
  t346 = extract<63:56>(v2058)
  t347 = extract<55:48>(v2058)
  t348 = extract<47:40>(v2058)
  t349 = extract<39:32>(v2058)
  t350 = extract<31:24>(v2058)
  t351 = extract<23:16>(v2058)
  t352 = extract<15:8>(v2058)
  t353 = extract<63:56>(v2053)
  t354 = extract<55:48>(v2053)
  t355 = extract<47:40>(v2053)
  t356 = extract<39:32>(v2053)
  t357 = extract<31:24>(v2053)
  t358 = extract<23:16>(v2053)
  t359 = extract<15:8>(v2053)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2979)
  t368 = extract<55:48>(v2979)
  t369 = extract<47:40>(v2979)
  t370 = extract<39:32>(v2979)
  t371 = extract<31:24>(v2979)
  t372 = extract<23:16>(v2979)
  t373 = extract<15:8>(v2979)
  t374 = extract<63:56>(v3111)
  t375 = extract<55:48>(v3111)
  t376 = extract<47:40>(v3111)
  t377 = extract<39:32>(v3111)
  t378 = extract<31:24>(v3111)
  t379 = extract<23:16>(v3111)
  t380 = extract<15:8>(v3111)
  t381 = extract<63:56>(v3215)
  t382 = extract<55:48>(v3215)
  t383 = extract<47:40>(v3215)
  t384 = extract<39:32>(v3215)
  t385 = extract<31:24>(v3215)
  t386 = extract<23:16>(v3215)
  t387 = extract<15:8>(v3215)
  t388 = extract<63:56>(v3228)
  t389 = extract<55:48>(v3228)
  t390 = extract<47:40>(v3228)
  t391 = extract<39:32>(v3228)
  t392 = extract<31:24>(v3228)
  t393 = extract<23:16>(v3228)
  t394 = extract<15:8>(v3228)
  t395 = extract<63:56>(v3241)
  t396 = extract<55:48>(v3241)
  t397 = extract<47:40>(v3241)
  t398 = extract<39:32>(v3241)
  t399 = extract<31:24>(v3241)
  t400 = extract<23:16>(v3241)
  t401 = extract<15:8>(v3241)
  t402 = extract<63:56>(v3256)
  t403 = extract<55:48>(v3256)
  t404 = extract<47:40>(v3256)
  t405 = extract<39:32>(v3256)
  t406 = extract<31:24>(v3256)
  t407 = extract<23:16>(v3256)
  t408 = extract<15:8>(v3256)
  t409 = extract<63:56>(v3282)
  t410 = extract<55:48>(v3282)
  t411 = extract<47:40>(v3282)
  t412 = extract<39:32>(v3282)
  t413 = extract<31:24>(v3282)
  t414 = extract<23:16>(v3282)
  t415 = extract<15:8>(v3282)
  t416 = extract<63:56>(v3739)
  t417 = extract<55:48>(v3739)
  t418 = extract<47:40>(v3739)
  t419 = extract<39:32>(v3739)
  t420 = extract<31:24>(v3739)
  t421 = extract<23:16>(v3739)
  t422 = extract<15:8>(v3739)
  t423 = (v3767 - v3774)
  t424 = (v3861 - v3868)
  t425 = extract<31:0>(v3907)
  t426 = (v3969 - v3986)
  t427 = ((v4001 == 1) ? 0x1 : 0x0)
  t428 = extract<31:0>(v4018)
  t429 = (((v3890 == 1) ? 0x1 : 0x0) & ((v3789 == 1) ? 0x1 : 0x0))
  t430 = zext<?>(v4027)
  t431 = extract<31:24>(v4028)
  t432 = extract<23:16>(v4028)
  t433 = extract<15:8>(v4028)
  t434 = (v4028 & extract<31:0>(v4018))
  t435 = extract<63:56>(v4039)
  t436 = extract<55:48>(v4039)
  t437 = extract<47:40>(v4039)
  t438 = extract<39:32>(v4039)
  t439 = extract<31:24>(v4038)
  t440 = extract<23:16>(v4038)
  t441 = extract<15:8>(v4038)
  t442 = (v4803 - v4810)
  t443 = (v4875 - v4882)
  t444 = ((v4890 == 1) ? 0x1 : 0x0)
  t445 = (v4949 - v4956)
  t446 = ((v4964 == 1) ? 0x1 : 0x0)
  t447 = extract<31:0>(v4892)
  t448 = ((((v4890 == 1) ? 0x1 : 0x0) & ((v4818 == 1) ? 0x1 : 0x0)) & ((v4964 == 1) ? 0x1 : 0x0))
  t449 = zext<?>(v5175)
  t450 = (v5249 - v5256)
  t451 = (v5319 - v5326)
  t452 = ((v5334 == 1) ? 0x1 : 0x0)
  t453 = (v5393 - v5400)
  t454 = ((v5408 == 1) ? 0x1 : 0x0)
  t455 = extract<63:56>(v5465)
  t456 = extract<55:48>(v5465)
  t457 = extract<47:40>(v5465)
  t458 = extract<39:32>(v5465)
  t459 = extract<31:24>(v5465)
  t460 = extract<23:16>(v5465)
  t461 = extract<15:8>(v5465)
  t462 = ((v5264 == 1) ? 0x1 : 0x0)
  t463 = ((((v5334 == 1) ? 0x1 : 0x0) & ((v5264 == 1) ? 0x1 : 0x0)) & ((v5408 == 1) ? 0x1 : 0x0))
  t464 = zext<?>(v5571)
  t465 = extract<31:24>(v5572)
  t466 = extract<23:16>(v5572)
  t467 = extract<15:8>(v5572)
  t468 = ((((v4890 == 1) ? 0x1 : 0x0) & ((v4964 == 1) ? 0x1 : 0x0)) & ((v4818 == 1) ? 0x1 : 0x0))
  t469 = zext<?>(v5735)
  t470 = ((((v5334 == 1) ? 0x1 : 0x0) & ((v5408 == 1) ? 0x1 : 0x0)) & ((v5264 == 1) ? 0x1 : 0x0))
  t471 = zext<?>(v5780)
  t472 = extract<63:56>(v5610)
  t473 = extract<55:48>(v5610)
  t474 = extract<47:40>(v5610)
  t475 = extract<39:32>(v5610)
  t476 = extract<31:24>(v5610)
  t477 = extract<23:16>(v5610)
  t478 = extract<15:8>(v5610)
  t479 = extract<63:56>(v5661)
  t480 = extract<55:48>(v5661)
  t481 = extract<47:40>(v5661)
  t482 = extract<39:32>(v5661)
  t483 = extract<31:24>(v5661)
  t484 = extract<23:16>(v5661)
  t485 = extract<15:8>(v5661)
  t486 = extract<63:56>(v6272)
  t487 = extract<55:48>(v6272)
  t488 = extract<47:40>(v6272)
  t489 = extract<39:32>(v6272)
  t490 = extract<31:24>(v6272)
  t491 = extract<23:16>(v6272)
  t492 = extract<15:8>(v6272)
  t493 = extract<63:56>(v6352)
  t494 = extract<55:48>(v6352)
  t495 = extract<47:40>(v6352)
  t496 = extract<39:32>(v6352)
  t497 = extract<31:24>(v6352)
  t498 = extract<23:16>(v6352)
  t499 = extract<15:8>(v6352)
  t500 = extract<63:56>(v6478)
  t501 = extract<55:48>(v6478)
  t502 = extract<47:40>(v6478)
  t503 = extract<39:32>(v6478)
  t504 = extract<31:24>(v6478)
  t505 = extract<23:16>(v6478)
  t506 = extract<15:8>(v6478)
  t507 = extract<63:56>(v6509)
  t508 = extract<55:48>(v6509)
  t509 = extract<47:40>(v6509)
  t510 = extract<39:32>(v6509)
  t511 = extract<31:24>(v6509)
  t512 = extract<23:16>(v6509)
  t513 = extract<15:8>(v6509)
  t514 = extract<31:0>(v6830)
  t515 = ((((v5264 == 1) ? 0x1 : 0x0) & ((v5408 == 1) ? 0x1 : 0x0)) & ((v5334 == 1) ? 0x1 : 0x0))
  t516 = zext<?>(v6887)
  t517 = extract<31:0>(v6844)
  t518 = (((v3890 == 0) ? 0x1 : 0x0) | (((v3789 == 0) ? 0x1 : 0x0) | ((v4001 == 0) ? 0x1 : 0x0)))
  t519 = zext<?>(v6965)
  t520 = extract<31:0>(v6971)
  t521 = extract<7:0>(v7014)
  t522 = extract<31:24>(v6933)
  t523 = extract<23:16>(v6933)
  t524 = extract<15:8>(v6933)
  t525 = extract<7:0>(v6933)
  t526 = extract<31:0>(v6933)
  t527 = extract<15:8>(v7032)
  t528 = extract<7:0>(v7032)
  t529 = extract<15:0>(v7032)
  t530 = (v6966 * 0xffffffb2)
  t531 = (v6966 * 0x4e)
  t532 = (extract<7:0>(v7044) + 0x4e)
  t533 = extract<7:0>(v7130)
  t534 = extract<31:24>(v7108)
  t535 = extract<23:16>(v7108)
  t536 = extract<15:8>(v7108)
  t537 = extract<7:0>(v7108)
  t538 = extract<31:0>(v7108)
  t539 = extract<15:8>(v7148)
  t540 = extract<7:0>(v7148)
  t541 = extract<15:0>(v7148)
  t542 = extract<31:0>(v7208)
  t543 = (((v4001 == 1) ? 0x1 : 0x0) & ((v3789 == 1) ? 0x1 : 0x0))
  t544 = zext<?>(v7270)
  t545 = (extract<31:0>(v7274) & v7271)
  t546 = extract<7:0>(v7400)
  t547 = extract<31:24>(v7356)
  t548 = extract<23:16>(v7356)
  t549 = extract<15:8>(v7356)
  t550 = extract<7:0>(v7356)
  t551 = extract<31:0>(v7356)
  t552 = extract<15:8>(v7418)
  t553 = extract<7:0>(v7418)
  t554 = extract<15:0>(v7418)
  t555 = extract<31:0>(v7440)
  t556 = extract<7:0>(v7472)
  t557 = concat(v7138, v7156, v7157, v7142, v7143, v7144, v7145, v7125, v7022, v7040, v7041, v7026, v7027, v7028, v7029, v7009)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180390241: lea r12, [rsp + 8]
    r12 = 0x7fff001fee40;

    // 0x181129560: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180641899: mov rbp, rsp
    rbp = v2791;

    // 0x1806418a3: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2752;

    // 0x1806418f2: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180641928: sub rsi, rax
    rsi = t1;

    // 0x18064192b: mov rdx, rsi
    rdx = v2939;

    // 0x18064192e: sub rdx, r8
    rdx = t2;

    // 0x18064193b: add rdi, rdx
    rdi = t3;

    // 0x18064193e: imul rdi, r10
    rdi = v2959;

    // 0x180641942: add r8, rax
    r8 = t4;

    // 0x180641945: add r8, rdi
    r8 = t5;

    // 0x180641948: mov r11, r8
    r11 = v2979;

    // 0x18064195f: mov rdx, rsi
    rdx = v2939;

    // 0x180641962: sub rdx, rdi
    rdx = t6;

    // 0x18064196f: add r8, rdx
    r8 = t7;

    // 0x180641972: imul r8, r10
    r8 = v3021;

    // 0x180641976: add rdi, rax
    rdi = t8;

    // 0x180641979: add rdi, r8
    rdi = t9;

    // 0x180641989: mov rdx, rsi
    rdx = v2939;

    // 0x18064198c: sub rdx, r8
    rdx = t10;

    // 0x180641999: add r9, rdx
    r9 = t11;

    // 0x18064199c: imul r9, r10
    r9 = v3070;

    // 0x1806419a0: add r8, rax
    r8 = t12;

    // 0x1806419a3: add r8, r9
    r8 = t13;

    // 0x1806419a6: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1806419b1: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1806419e7: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180641a0b: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180641a17: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180641a26: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180641a35: mov r15, qword ptr [r12 + 0xb8]
    r15 = v2054;

    // 0x180641a3d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180641a5b: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180641a81: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180641af4: mov r11, rsi
    r11 = v2939;

    // 0x180641af7: sub r11, r8
    r11 = t14;

    // 0x180641b04: add rbx, r11
    rbx = t15;

    // 0x180641b07: imul rbx, r10
    rbx = v3412;

    // 0x180641b0b: add r8, rax
    r8 = t16;

    // 0x180641b0e: add r8, rbx
    r8 = t17;

    // 0x180641b32: sub rsi, rdi
    rsi = t18;

    // 0x180641b3f: add r8, rsi
    r8 = t19;

    // 0x180641b42: imul r8, r10
    r8 = v3491;

    // 0x180641b46: add rdi, rax
    rdi = t20;

    // 0x180641b49: add rdi, r8
    rdi = t21;

    // 0x180641b6e: sub rax, rsi
    rax = t22;

    // 0x180641b71: add rax, rcx
    rax = t23;

    // 0x180641b7e: add rcx, rax
    rcx = t24;

    // 0x180641b81: mov r11, rcx
    r11 = v3561;

    // 0x180641b8e: mov rdi, rdx
    rdi = v3282;

    // 0x180641b91: xor rdi, rax
    rdi = t25;

    // 0x180641b94: imul rdi, rax
    rdi = t26;

    // 0x180641b98: mov rcx, rdi
    rcx = v3582;

    // 0x180641b9b: shr rcx, 0x3c
    rcx = t27;

    // 0x180641b9f: mov r10, rdi
    r10 = v3582;

    // 0x180641ba2: shr r10, 0x20
    r10 = t28;

    // 0x180641ba6: shr r10, cl
    r10 = t29;

    // 0x180641bb3: mov r9, rdx
    r9 = v3282;

    // 0x180641bb6: xor r9, r8
    r9 = t30;

    // 0x180641bb9: imul r9, r8
    r9 = t31;

    // 0x180641bbd: mov rcx, r9
    rcx = v3622;

    // 0x180641bc0: shr rcx, 0x3c
    rcx = t32;

    // 0x180641bc4: mov rsi, r9
    rsi = v3622;

    // 0x180641bc7: shr rsi, 0x20
    rsi = t33;

    // 0x180641bcb: shr rsi, cl
    rsi = t34;

    // 0x180641bce: xor r10, rdi
    r10 = t35;

    // 0x180641bd1: imul r10, rax
    r10 = t36;

    // 0x180641bd5: xor rsi, r9
    rsi = t37;

    // 0x180641bd8: imul rsi, r8
    rsi = t38;

    // 0x180641be6: mov rdi, rdx
    rdi = v3282;

    // 0x180641be9: xor rdi, rax
    rdi = t39;

    // 0x180641bec: imul rdi, rax
    rdi = t40;

    // 0x180641bf0: mov rcx, rdi
    rcx = v3684;

    // 0x180641bf3: shr rcx, 0x3c
    rcx = t41;

    // 0x180641bf7: mov r8, rdi
    r8 = v3684;

    // 0x180641bfa: shr r8, 0x20
    r8 = t42;

    // 0x180641bfe: shr r8, cl
    r8 = t43;

    // 0x180641c01: xor r8, rdi
    r8 = t44;

    // 0x180641c04: imul r8, rax
    r8 = t45;

    // 0x180641c13: xor r10, rsi
    r10 = t46;

    // 0x180641c27: add rax, r10
    rax = t47;

    // 0x180641c2a: xor r8, rsi
    r8 = t48;

    // 0x180641c3c: setne dil
    rdi = t49;

    // 0x180641c47: sete bl
    rbx = t50;

    // 0x180641c57: mov r8, rdx
    r8 = v3282;

    // 0x180641c5a: xor r8, rdi
    r8 = t51;

    // 0x180641c5d: imul r8, rdi
    r8 = t52;

    // 0x180641c61: mov rcx, r8
    rcx = v3821;

    // 0x180641c64: shr rcx, 0x3c
    rcx = t53;

    // 0x180641c68: mov r9, r8
    r9 = v3821;

    // 0x180641c6b: shr r9, 0x20
    r9 = t54;

    // 0x180641c6f: shr r9, cl
    r9 = t55;

    // 0x180641c72: xor r9, r8
    r9 = t56;

    // 0x180641c75: imul r9, rdi
    r9 = t57;

    // 0x180641c79: xor r9, rsi
    r9 = t58;

    // 0x180641c8e: setne r8b
    r8 = t59;

    // 0x180641c99: sete dil
    rdi = t60;

    // 0x180641c9d: mov r9, rdi
    r9 = v3905;

    // 0x180641cb1: xor rdx, rdi
    rdx = t61;

    // 0x180641cb4: imul rdx, rdi
    rdx = t62;

    // 0x180641cb8: mov rcx, rdx
    rcx = v3929;

    // 0x180641cbb: shr rcx, 0x3c
    rcx = t63;

    // 0x180641cbf: mov r8, rdx
    r8 = v3929;

    // 0x180641cc2: shr r8, 0x20
    r8 = t64;

    // 0x180641cc6: shr r8, cl
    r8 = t65;

    // 0x180641cc9: xor r8, rdx
    r8 = t66;

    // 0x180641ccc: imul r8, rdi
    r8 = t67;

    // 0x180641cd0: xor r8, rsi
    r8 = t68;

    // 0x180641cd3: mov ecx, r9d
    rcx = t69;

    // 0x180641cd6: and cl, bl
    rcx = t70;

    // 0x180641ce7: setne sil
    rsi = t71;

    // 0x180641cf7: sete dl
    rdx = t72;

    // 0x180641cfd: movzx ecx, cl
    rcx = t73;

    // 0x180641d03: and ecx, edx
    rcx = t74;

    // 0x180641d0c: imul rax, rcx
    rax = t75;

    // 0x180641d43: mov r9, qword ptr [rbp - 0x70]
    r9 = v3310;

    // 0x180641d47: mov rsi, r9
    rsi = v4110;

    // 0x180641d4a: xor rsi, rdx
    rsi = v4108;

    // 0x180641d51: mov rcx, rsi
    rcx = v4121;

    // 0x180641d58: mov rdi, rsi
    rdi = v4121;

    // 0x180641d73: mov r8, r9
    r8 = v4110;

    // 0x180641d76: xor r8, rdx
    r8 = v4161;

    // 0x180641d7d: mov rcx, r8
    rcx = v4172;

    // 0x180641d84: mov rsi, r8
    rsi = v4172;

    // 0x180641db7: sub rdx, rax
    rdx = t76;

    // 0x180641de5: mov r8, r9
    r8 = v4110;

    // 0x180641de8: mov r11, r9
    r11 = v4110;

    // 0x180641deb: xor r8, rdi
    r8 = v4302;

    // 0x180641df2: mov rcx, r8
    rcx = v4315;

    // 0x180641df9: mov r9, r8
    r9 = v4315;

    // 0x180641e00: shr r9, cl
    r9 = v4330;

    // 0x180641e26: mov r14, rcx
    r14 = v4389;

    // 0x180641e3a: mov r8, r11
    r8 = v4306;

    // 0x180641e3d: xor r8, rdi
    r8 = v4404;

    // 0x180641e44: mov rcx, r8
    rcx = v4415;

    // 0x180641e4b: mov r9, r8
    r9 = v4415;

    // 0x180641e8e: mov r8, r11
    r8 = v4306;

    // 0x180641e91: xor r8, rdi
    r8 = v4514;

    // 0x180641e98: mov rcx, r8
    rcx = v4525;

    // 0x180641e9f: mov r9, r8
    r9 = v4525;

    // 0x180641eba: add rdx, rax
    rdx = v4057;

    // 0x180641ebd: mov rax, r9
    rax = v4565;

    // 0x180641ec0: sub rax, rdx
    rax = t77;

    // 0x180641ecd: add rsi, rax
    rsi = t78;

    // 0x180641ed9: mov r9, rax
    r9 = v4620;

    // 0x180641eed: mov r8, r15
    r8 = v3254;

    // 0x180641ef0: xor r8, rax
    r8 = t79;

    // 0x180641ef3: imul r8, rax
    r8 = t80;

    // 0x180641ef7: mov rcx, r8
    rcx = v4651;

    // 0x180641efa: shr rcx, 0x3c
    rcx = t81;

    // 0x180641efe: mov rdi, r8
    rdi = v4651;

    // 0x180641f01: shr rdi, 0x20
    rdi = t82;

    // 0x180641f05: shr rdi, cl
    rdi = t83;

    // 0x180641f0c: add rsi, rdx
    rsi = v4583;

    // 0x180641f0f: xor rdi, r8
    rdi = t84;

    // 0x180641f12: imul rdi, rax
    rdi = t85;

    // 0x180641f20: mov r8, r15
    r8 = v3254;

    // 0x180641f23: xor r8, rdx
    r8 = t86;

    // 0x180641f26: imul r8, rdx
    r8 = t87;

    // 0x180641f2a: mov rcx, r8
    rcx = v4714;

    // 0x180641f2d: shr rcx, 0x3c
    rcx = t88;

    // 0x180641f31: mov rax, r8
    rax = v4714;

    // 0x180641f34: shr rax, 0x20
    rax = t89;

    // 0x180641f38: shr rax, cl
    rax = t90;

    // 0x180641f3b: xor rax, r8
    rax = t91;

    // 0x180641f3e: imul rax, rdx
    rax = t92;

    // 0x180641f5a: sub rdx, rsi
    rdx = t93;

    // 0x180641f6b: xor rdi, rax
    rdi = t94;

    // 0x180641f89: mov r8, r15
    r8 = v3254;

    // 0x180641f8c: xor r8, rdi
    r8 = t95;

    // 0x180641f8f: imul r8, rdi
    r8 = t96;

    // 0x180641f93: mov rcx, r8
    rcx = v4835;

    // 0x180641f96: shr rcx, 0x3c
    rcx = t97;

    // 0x180641f9a: mov r9, r8
    r9 = v4835;

    // 0x180641f9d: shr r9, 0x20
    r9 = t98;

    // 0x180641fa1: shr r9, cl
    r9 = t99;

    // 0x180641fa4: xor r9, r8
    r9 = t100;

    // 0x180641fa7: imul r9, rdi
    r9 = t101;

    // 0x180641fab: xor r9, rax
    r9 = t102;

    // 0x180641fbb: sete r14b
    r14 = t103;

    // 0x180641fcd: mov r8, r15
    r8 = v3254;

    // 0x180641fd0: xor r8, rdi
    r8 = t104;

    // 0x180641fd3: imul r8, rdi
    r8 = t105;

    // 0x180641fd7: mov rcx, r8
    rcx = v4909;

    // 0x180641fda: shr rcx, 0x3c
    rcx = t106;

    // 0x180641fde: mov r9, r8
    r9 = v4909;

    // 0x180641fe1: shr r9, 0x20
    r9 = t107;

    // 0x180641fe5: shr r9, cl
    r9 = t108;

    // 0x180641fe8: xor r9, r8
    r9 = t109;

    // 0x180641feb: imul r9, rdi
    r9 = t110;

    // 0x180641fef: xor r9, rax
    r9 = t111;

    // 0x180641fff: sete bl
    rbx = t112;

    // 0x18064200f: mov r8, r15
    r8 = v3254;

    // 0x180642012: xor r8, rdi
    r8 = t113;

    // 0x180642015: imul r8, rdi
    r8 = t114;

    // 0x180642019: mov rcx, r8
    rcx = v4983;

    // 0x18064201c: shr rcx, 0x3c
    rcx = t115;

    // 0x180642020: mov r9, r8
    r9 = v4983;

    // 0x180642023: shr r9, 0x20
    r9 = t116;

    // 0x180642027: shr r9, cl
    r9 = t117;

    // 0x18064202a: xor r9, r8
    r9 = t118;

    // 0x18064202d: imul r9, rdi
    r9 = t119;

    // 0x180642031: xor r9, rax
    r9 = t120;

    // 0x180642034: sub r9, rsi
    r9 = t121;

    // 0x180642037: sub r9, rdx
    r9 = v5030;

    // 0x180642044: mov r11, r15
    r11 = v3254;

    // 0x180642047: xor r11, rax
    r11 = t122;

    // 0x18064204a: imul r11, rax
    r11 = t123;

    // 0x18064204e: mov rcx, r11
    rcx = v5057;

    // 0x180642051: shr rcx, 0x3c
    rcx = t124;

    // 0x180642055: mov r8, r11
    r8 = v5057;

    // 0x180642058: shr r8, 0x20
    r8 = t125;

    // 0x18064205c: shr r8, cl
    r8 = t126;

    // 0x180642069: add rdi, r9
    rdi = t127;

    // 0x18064206c: xor r8, r11
    r8 = t128;

    // 0x18064206f: imul r8, rax
    r8 = t129;

    // 0x18064207d: mov r9, r15
    r9 = v3254;

    // 0x180642080: xor r9, rax
    r9 = t130;

    // 0x180642083: imul r9, rax
    r9 = t131;

    // 0x180642087: mov rcx, r9
    rcx = v5118;

    // 0x18064208a: shr rcx, 0x3c
    rcx = t132;

    // 0x18064208e: mov r11, r9
    r11 = v5118;

    // 0x180642091: shr r11, 0x20
    r11 = t133;

    // 0x180642095: shr r11, cl
    r11 = t134;

    // 0x180642098: xor r11, r9
    r11 = t135;

    // 0x18064209b: imul r11, rax
    r11 = t136;

    // 0x18064209f: mov eax, r14d
    rax = t137;

    // 0x1806420a2: and al, byte ptr [rbp - 0x10]
    rax = t138;

    // 0x1806420a5: and al, bl
    rax = t139;

    // 0x1806420a7: movzx eax, al
    rax = t140;

    // 0x1806420b5: mov rax, qword ptr [rbp - 0x20]
    rax = v2855;

    // 0x1806420c2: add r9, rsi
    r9 = v4684;

    // 0x1806420cf: sub rax, r9
    rax = t141;

    // 0x1806420dd: xor r11, r8
    r11 = t142;

    // 0x1806420ed: sete r13b
    r13 = t143;

    // 0x1806420fb: mov r10, r15
    r10 = v3254;

    // 0x1806420fe: xor r10, r11
    r10 = t144;

    // 0x180642101: imul r10, r11
    r10 = t145;

    // 0x180642105: mov rcx, r10
    rcx = v5279;

    // 0x180642108: shr rcx, 0x3c
    rcx = t146;

    // 0x18064210c: mov r14, r10
    r14 = v5279;

    // 0x18064210f: shr r14, 0x20
    r14 = t147;

    // 0x180642113: shr r14, cl
    r14 = t148;

    // 0x180642116: xor r14, r10
    r14 = t149;

    // 0x180642119: imul r14, r11
    r14 = t150;

    // 0x18064211d: xor r14, r8
    r14 = t151;

    // 0x18064212d: sete bl
    rbx = t152;

    // 0x18064213d: mov r11, r15
    r11 = v3254;

    // 0x180642140: xor r11, r10
    r11 = t153;

    // 0x180642143: imul r11, r10
    r11 = t154;

    // 0x180642147: mov rcx, r11
    rcx = v5353;

    // 0x18064214a: shr rcx, 0x3c
    rcx = t155;

    // 0x18064214e: mov r14, r11
    r14 = v5353;

    // 0x180642151: shr r14, 0x20
    r14 = t156;

    // 0x180642155: shr r14, cl
    r14 = t157;

    // 0x180642158: xor r14, r11
    r14 = t158;

    // 0x18064215b: imul r14, r10
    r14 = t159;

    // 0x18064215f: xor r14, r8
    r14 = t160;

    // 0x18064216f: sete r14b
    r14 = t161;

    // 0x180642181: xor r15, r10
    r15 = t162;

    // 0x180642184: imul r15, r10
    r15 = t163;

    // 0x180642188: mov rcx, r15
    rcx = v5425;

    // 0x18064218b: shr rcx, 0x3c
    rcx = t164;

    // 0x18064218f: mov r11, r15
    r11 = v5425;

    // 0x180642192: shr r11, 0x20
    r11 = t165;

    // 0x180642196: shr r11, cl
    r11 = t166;

    // 0x180642199: xor r11, r15
    r11 = t167;

    // 0x18064219c: imul r11, r10
    r11 = t168;

    // 0x1806421a0: xor r11, r8
    r11 = t169;

    // 0x1806421aa: mov rcx, r11
    rcx = v5465;

    // 0x1806421ad: sub rcx, rsi
    rcx = t170;

    // 0x1806421b0: sub rcx, rdx
    rcx = v5485;

    // 0x1806421b3: sub rcx, rdi
    rcx = v5493;

    // 0x1806421b6: sub rcx, rax
    rcx = v5501;

    // 0x1806421c3: add rdx, rcx
    rdx = t171;

    // 0x1806421c6: add r9, qword ptr [rbp - 0xc8]
    r9 = t172;

    // 0x1806421cd: add r9, rax
    r9 = v5527;

    // 0x1806421da: add r8, r9
    r8 = t173;

    // 0x1806421e1: and bl, r13b
    rbx = t174;

    // 0x1806421e4: and bl, r14b
    rbx = t175;

    // 0x1806421e7: movzx eax, bl
    rax = t176;

    // 0x1806421ed: mov ecx, eax
    rcx = t176;

    // 0x1806421ef: mov r10, qword ptr [rbp - 0x20]
    r10 = v2855;

    // 0x1806421fa: mov rsi, rcx
    rsi = v5586;

    // 0x180642201: add r8, rdx
    r8 = v5545;

    // 0x18064220e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3137;

    // 0x18064221b: or rdx, rcx
    rdx = v5629;

    // 0x18064222f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3111;

    // 0x180642233: imul rax, rcx
    rax = t177;

    // 0x18064223b: add rax, rcx
    rax = v5651;

    // 0x180642245: mov r14, qword ptr [rbp - 0x110]
    r14 = v3124;

    // 0x18064224c: mov rdi, r14
    rdi = v5688;

    // 0x18064225c: mov r9, qword ptr [rbp - 0x100]
    r9 = v2979;

    // 0x180642263: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3269;

    // 0x18064226e: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4485;

    // 0x18064227c: mov cl, byte ptr [rbp - 4]
    rcx = t178;

    // 0x18064227f: and cl, byte ptr [rbp - 3]
    rcx = t179;

    // 0x180642282: and cl, byte ptr [rbp - 0x10]
    rcx = t180;

    // 0x180642285: movzx esi, cl
    rsi = t181;

    // 0x180642297: mov bl, byte ptr [rbp - 2]
    rbx = t152;

    // 0x18064229a: and bl, byte ptr [rbp - 1]
    rbx = t182;

    // 0x18064229d: and bl, r13b
    rbx = t183;

    // 0x1806422a0: movzx ecx, bl
    rcx = t184;

    // 0x1806422a6: mov r10, rcx
    r10 = v5784;

    // 0x1806422a9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2813;

    // 0x1806422d7: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3724;

    // 0x1806422de: mov rbx, qword ptr [r11 + rbx]
    rbx = t185;

    // 0x1806422eb: setne al
    rax = t186;

    // 0x180642306: imul rdi, rcx
    rdi = v5692;

    // 0x18064230a: mov rax, rcx
    rax = v5924;

    // 0x18064230d: mul qword ptr [rbp - 0x28]
    rax = v5669;

    // 0x180642311: add rdx, rdi
    rdx = v5931;

    // 0x180642323: mov r15, qword ptr [rbp - 0x118]
    r15 = v3336;

    // 0x18064232a: mov r8, qword ptr [rbp - 0x120]
    r8 = v3163;

    // 0x180642331: sub r8, r15
    r8 = v5979;

    // 0x180642334: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3323;

    // 0x180642338: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3150;

    // 0x18064233f: sbb rdi, rsi
    rdi = v5991;

    // 0x180642347: mov rax, rcx
    rax = v5924;

    // 0x180642351: add rdx, rdi
    rdx = v6019;

    // 0x180642354: add rax, r15
    rax = v5977;

    // 0x180642364: mov r8, qword ptr [rbp - 0x138]
    r8 = v3189;

    // 0x18064236b: mov rcx, r8
    rcx = v6069;

    // 0x18064237c: mov rax, rcx
    rax = v6073;

    // 0x180642390: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3202;

    // 0x18064239f: mov r14, r10
    r14 = v5791;

    // 0x1806423a2: add rsi, rdx
    rsi = v6082;

    // 0x1806423a5: add rsi, rdi
    rsi = v6088;

    // 0x1806423a8: add rax, r8
    rax = v6069;

    // 0x1806423c1: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3215;

    // 0x1806423c8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3111;

    // 0x1806423cc: sub rsi, rcx
    rsi = t187;

    // 0x1806423cf: mov r10, qword ptr [rbp - 0x160]
    r10 = v2902;

    // 0x1806423df: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5179;

    // 0x1806423e3: or rax, rdi
    rax = v6192;

    // 0x1806423e6: imul rax, rsi
    rax = v6173;

    // 0x1806423ea: sub rbx, rcx
    rbx = t188;

    // 0x1806423ed: add rcx, rax
    rcx = t189;

    // 0x1806423f0: sub rbx, rax
    rbx = t190;

    // 0x1806423f3: sub rsi, rax
    rsi = t191;

    // 0x1806423f6: mov r8, qword ptr [rbp - 0x60]
    r8 = v5232;

    // 0x1806423fe: add rcx, rbx
    rcx = v6220;

    // 0x180642401: sub rsi, rbx
    rsi = v6236;

    // 0x180642404: mov r9, qword ptr [rbp - 0x58]
    r9 = v5586;

    // 0x18064240c: add rsi, rcx
    rsi = v6250;

    // 0x18064241e: mov r11, qword ptr [rbp - 0x50]
    r11 = v2813;

    // 0x180642425: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3228;

    // 0x18064242c: sub rsi, rax
    rsi = t192;

    // 0x180642439: add rcx, rsi
    rcx = t193;

    // 0x180642442: or rdx, r9
    rdx = v6324;

    // 0x180642445: imul rdx, rcx
    rdx = v6314;

    // 0x180642456: add rcx, rdx
    rcx = t194;

    // 0x180642461: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4237;

    // 0x180642468: or rcx, qword ptr [rbp - 0xa8]
    rcx = v4786;

    // 0x18064246f: or rcx, qword ptr [rbp - 0x88]
    rcx = v4003;

    // 0x180642476: mov rax, qword ptr [rbp - 0x98]
    rax = v3791;

    // 0x18064247d: or rax, qword ptr [rbp - 0x90]
    rax = t195;

    // 0x180642484: or rax, rcx
    rax = t196;

    // 0x180642495: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3241;

    // 0x18064249c: imul rdx, rsi
    rdx = t197;

    // 0x1806424a0: or rax, rdi
    rax = v6396;

    // 0x1806424a3: or rax, qword ptr [rbp - 0xa0]
    rax = v6413;

    // 0x1806424aa: imul rax, rsi
    rax = t198;

    // 0x1806424ae: mov rdi, rsi
    rdi = v6407;

    // 0x1806424bb: imul rsi, rax
    rsi = t199;

    // 0x1806424bf: add rsi, rdx
    rsi = t200;

    // 0x1806424cc: imul rdx, rdi
    rdx = t201;

    // 0x1806424d0: imul rax, rcx
    rax = t202;

    // 0x1806424d4: add rax, rdx
    rax = t203;

    // 0x1806424d7: mov rcx, r9
    rcx = v6266;

    // 0x1806424da: or rcx, r8
    rcx = v6244;

    // 0x1806424e1: add rax, rsi
    rax = v6439;

    // 0x1806424f6: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3256;

    // 0x1806424fd: imul rax, rdx
    rax = t204;

    // 0x180642505: add rax, rdx
    rax = v6499;

    // 0x180642510: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x18064251a: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3297;

    // 0x180642521: sub rdx, rsi
    rdx = v6532;

    // 0x180642529: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3284;

    // 0x180642530: sbb rbx, rdi
    rbx = v6544;

    // 0x180642533: mov r8, r10
    r8 = v6181;

    // 0x180642536: or r8, qword ptr [rbp - 0x18]
    r8 = v6554;

    // 0x18064253a: or r8, r14
    r8 = v6556;

    // 0x18064253d: or r8, qword ptr [rbp - 0x10]
    r8 = v6563;

    // 0x180642541: mov rax, r8
    rax = v6570;

    // 0x18064254b: add rdx, rbx
    rdx = v6584;

    // 0x18064254e: add rax, rsi
    rax = v6530;

    // 0x18064256e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3310;

    // 0x18064257a: add rax, rdx
    rax = v6636;

    // 0x18064257d: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x180642587: mov rdx, r15
    rdx = v5977;

    // 0x18064258a: sub rdx, rcx
    rdx = v6658;

    // 0x180642592: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3323;

    // 0x180642596: sbb rdi, rsi
    rdi = v6670;

    // 0x1806425a1: mov rax, r8
    rax = v6570;

    // 0x1806425ab: add rdx, rdi
    rdx = v6698;

    // 0x1806425ae: add rax, rcx
    rax = v6656;

    // 0x1806425d6: add rax, r15
    rax = v6757;

    // 0x1806425de: mov rcx, r11
    rcx = v6293;

    // 0x1806425f9: mov r13, qword ptr [rbp - 0x130]
    r13 = v4389;

    // 0x180642603: or r13d, esi
    r13 = 0x0;

    // 0x180642606: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3791;

    // 0x18064260d: mov ebx, esi
    rbx = t205;

    // 0x18064260f: mov r9, qword ptr [rbp - 0x88]
    r9 = v4003;

    // 0x180642616: or bl, r9b
    rbx = t206;

    // 0x180642619: mov r10, qword ptr [rbp - 0x90]
    r10 = v3892;

    // 0x180642620: or r9, r10
    r9 = t207;

    // 0x180642623: or r9, rsi
    r9 = t208;

    // 0x180642626: mov sil, byte ptr [rbp - 5]
    rsi = t209;

    // 0x18064262a: and sil, byte ptr [rbp - 1]
    rsi = t210;

    // 0x18064262e: and sil, byte ptr [rbp - 2]
    rsi = t211;

    // 0x180642632: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2855;

    // 0x180642636: mov r11d, dword ptr [rbp - 0x2c]
    r11 = t176;

    // 0x18064263a: and r11b, dil
    r11 = t212;

    // 0x18064263d: movzx esi, sil
    rsi = t213;

    // 0x180642643: or r9, r13
    r9 = v6853;

    // 0x180642646: imul rax, r9
    rax = t214;

    // 0x180642654: sub r8, rax
    r8 = t215;

    // 0x180642661: add rdi, rax
    rdi = t216;

    // 0x180642668: add rdi, r8
    rdi = v6921;

    // 0x18064266b: or r14b, cl
    r14 = 0x0;

    // 0x18064266e: mov eax, r10d
    rax = t217;

    // 0x180642671: or al, bl
    rax = t218;

    // 0x180642673: or al, r14b
    rax = t218;

    // 0x180642676: movzx ecx, al
    rcx = t219;

    // 0x180642679: mov eax, ecx
    rax = t219;

    // 0x18064267b: mul dl
    rax = t220;

    // 0x18064267d: mov edx, eax
    rdx = t221;

    // 0x18064267f: mov al, 0xf8
    rax = t222;

    // 0x180642681: sub al, dl
    rax = t223;

    // 0x180642683: mul r11b
    rax = t224;

    // 0x180642686: add al, dl
    rax = t225;

    // 0x180642688: add al, 0x40
    rax = t226;

    // 0x180642692: mov rax, rdi
    rax = v6933;

    // 0x180642695: shr rax, 0x30
    rax = t227;

    // 0x1806426a9: shr rdi, 0x20
    rdi = t228;

    // 0x1806426b6: imul edx, ecx, -0x4e
    rdx = t229;

    // 0x1806426b9: imul eax, ecx, 0x4e
    rax = t230;

    // 0x1806426bc: add al, 0xa9
    rax = t231;

    // 0x1806426be: mul r11b
    rax = t232;

    // 0x1806426c1: add al, dl
    rax = t233;

    // 0x1806426cd: imul rcx, r9
    rcx = t234;

    // 0x1806426db: imul r9, rdx
    r9 = t235;

    // 0x1806426e9: add rdi, r9
    rdi = t236;

    // 0x1806426ec: add rcx, rdx
    rcx = t237;

    // 0x1806426f3: add rcx, rdi
    rcx = v7096;

    // 0x1806426f6: add al, 0x4e
    rax = t238;

    // 0x180642700: mov rax, rcx
    rax = v7108;

    // 0x180642703: shr rax, 0x30
    rax = t239;

    // 0x180642717: shr rcx, 0x20
    rcx = t240;

    // 0x180642724: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3098;

    // 0x18064272b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3176;

    // 0x180642753: mov r15d, dword ptr [rbp - 0x44]
    r15 = t241;

    // 0x180642757: mov eax, dword ptr [rbp - 0x48]
    rax = t73;

    // 0x18064275a: and al, r15b
    rax = t242;

    // 0x18064275d: mul cl
    rax = t243;

    // 0x18064275f: mov ecx, eax
    rcx = t244;

    // 0x180642761: add cl, r9b
    rcx = t245;

    // 0x180642764: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3349;

    // 0x18064276d: sub dl, cl
    rdx = t246;

    // 0x180642783: add r8, qword ptr [rbp - 0x190]
    r8 = t247;

    // 0x18064278a: mov eax, r15d
    rax = t241;

    // 0x18064278d: and al, byte ptr [rbp - 8]
    rax = t248;

    // 0x180642790: movzx eax, al
    rax = t249;

    // 0x180642793: mov r15, qword ptr [rbp - 0x188]
    r15 = v3905;

    // 0x18064279a: and r15d, eax
    r15 = t250;

    // 0x1806427a1: mov rax, r8
    rax = v7253;

    // 0x1806427a4: sub rax, r9
    rax = t251;

    // 0x1806427a7: imul r15, rax
    r15 = t252;

    // 0x1806427ab: add r15, r9
    r15 = t253;

    // 0x1806427ae: mov rax, rbx
    rax = v7223;

    // 0x1806427b4: sub rax, r15
    rax = t254;

    // 0x1806427bb: add rax, r15
    rax = v7305;

    // 0x1806427c8: sub r9, rax
    r9 = t255;

    // 0x1806427cf: add r9, rax
    r9 = v7334;

    // 0x1806427d2: add dl, cl
    rdx = t256;

    // 0x1806427d4: mov al, 0xde
    rax = t257;

    // 0x1806427d6: sub al, dl
    rax = t258;

    // 0x1806427d8: mul r11b
    rax = t259;

    // 0x1806427db: add al, dl
    rax = t260;

    // 0x1806427e5: mov rax, r9
    rax = v7356;

    // 0x1806427e8: shr rax, 0x30
    rax = t261;

    // 0x1806427fc: shr r9, 0x20
    r9 = t262;

    // 0x180642816: add rcx, qword ptr [rbp - 0x108]
    rcx = t263;

    // 0x18064281d: shr r8, 0x38
    r8 = t264;

    // 0x180642821: mov edx, ecx
    rdx = t265;

    // 0x180642823: sub dl, r8b
    rdx = t266;

    // 0x18064282c: sub r8b, al
    r8 = v7448;

    // 0x18064282f: add al, dl
    rax = t267;

    // 0x180642834: add al, r8b
    rax = t268;

    // 0x18064283f: shr rcx, 8
    rcx = t269;

    // 0x180642847: mov rax, rcx
    rax = v7511;

    // 0x18064287c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4620;

    // 0x180642887: add rax, rdi
    rax = v7174;

    // 0x18064289c: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4039;

    // 0x1806428a3: imul rax, rcx
    rax = t270;

    // 0x1806428b1: imul rdx, rcx
    rdx = t271;

    // 0x1806428bf: add rcx, rdx
    rcx = t272;

    // 0x1806428ca: sub rdx, rcx
    rdx = v7592;

    // 0x1806428d7: add rsi, rdx
    rsi = t273;

    // 0x1806428da: imul rsi, r8
    rsi = 0x0;

    // 0x1806428de: sub rdx, rsi
    rdx = v7610;

    // 0x1806428eb: add rdi, rdx
    rdi = t274;

    // 0x1806428ee: imul rdi, qword ptr [rbp - 0xa8]
    rdi = 0x0;

    // 0x1806428f6: sub rdx, rdi
    rdx = v7632;

    // 0x180642903: add r8, rdx
    r8 = t275;

    // 0x180642906: imul r8, qword ptr [rbp - 0x68]
    r8 = 0x0;

    // 0x18064290b: sub rdx, r8
    rdx = v7654;

    // 0x180642918: add r9, rdx
    r9 = t276;

    // 0x18064291b: imul r9, qword ptr [rbp - 0x60]
    r9 = 0x0;

    // 0x180642920: sub rdx, r9
    rdx = v7676;

    // 0x18064292d: add r10, rdx
    r10 = t277;

    // 0x180642930: imul r10, qword ptr [rbp - 0x58]
    r10 = 0x0;

    // 0x180642935: add rax, qword ptr [rbp - 0xb8]
    rax = t278;

    // 0x18064293c: add rax, rcx
    rax = v7720;

    // 0x18064293f: add rax, rsi
    rax = v7728;

    // 0x180642942: add rax, rdi
    rax = v7736;

    // 0x180642945: add rax, r8
    rax = v7744;

    // 0x180642948: add rax, r9
    rax = v7752;

    // 0x18064294b: add rax, r10
    rax = v7760;

    // 0x18064294e: add rax, qword ptr [r12]
    rax = t279;

    // 0x18064295c: add rcx, rax
    rcx = t280;

    // 0x180642966: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803e60ea: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = t281;

    // 0x1803e60f2: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t282;

    // 0x1803a463a: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x1803a463f;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t283;
    *(uint8_t*)0x7fff001fee4e = t284;
    *(uint8_t*)0x7fff001fee4d = t285;
    *(uint8_t*)0x7fff001fee4c = t286;
    *(uint8_t*)0x7fff001fee4b = t287;
    *(uint8_t*)0x7fff001fee4a = t288;
    *(uint8_t*)0x7fff001fee49 = t289;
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
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t290;
    *(uint8_t*)0x7fff001fee7e = t291;
    *(uint8_t*)0x7fff001fee7d = t292;
    *(uint8_t*)0x7fff001fee7c = t293;
    *(uint8_t*)0x7fff001fee7b = t294;
    *(uint8_t*)0x7fff001fee7a = t295;
    *(uint8_t*)0x7fff001fee79 = t296;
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
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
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
    *(uint8_t*)0x7fff001feebf = t304;
    *(uint8_t*)0x7fff001feebe = t305;
    *(uint8_t*)0x7fff001feebd = t306;
    *(uint8_t*)0x7fff001feebc = t307;
    *(uint8_t*)0x7fff001feebb = t308;
    *(uint8_t*)0x7fff001feeba = t309;
    *(uint8_t*)0x7fff001feeb9 = t310;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t311;
    *(uint8_t*)0x7fff001feec6 = t312;
    *(uint8_t*)0x7fff001feec5 = t313;
    *(uint8_t*)0x7fff001feec4 = t314;
    *(uint8_t*)0x7fff001feec3 = t315;
    *(uint8_t*)0x7fff001feec2 = t316;
    *(uint8_t*)0x7fff001feec1 = t317;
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
    *(uint8_t*)0x7fff001feee7 = t318;
    *(uint8_t*)0x7fff001feee6 = t319;
    *(uint8_t*)0x7fff001feee5 = t320;
    *(uint8_t*)0x7fff001feee4 = t321;
    *(uint8_t*)0x7fff001feee3 = t322;
    *(uint8_t*)0x7fff001feee2 = t323;
    *(uint8_t*)0x7fff001feee1 = t324;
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
    *(uint8_t*)0x7fff001feeff = t325;
    *(uint8_t*)0x7fff001feefe = t326;
    *(uint8_t*)0x7fff001feefd = t327;
    *(uint8_t*)0x7fff001feefc = t328;
    *(uint8_t*)0x7fff001feefb = t329;
    *(uint8_t*)0x7fff001feefa = t330;
    *(uint8_t*)0x7fff001feef9 = t331;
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
    *(uint8_t*)0x7fff001fef0f = t332;
    *(uint8_t*)0x7fff001fef0e = t333;
    *(uint8_t*)0x7fff001fef0d = t334;
    *(uint8_t*)0x7fff001fef0c = t335;
    *(uint8_t*)0x7fff001fef0b = t336;
    *(uint8_t*)0x7fff001fef0a = t337;
    *(uint8_t*)0x7fff001fef09 = t338;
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
    *(uint8_t*)0x7fff001fef37 = t339;
    *(uint8_t*)0x7fff001fef36 = t340;
    *(uint8_t*)0x7fff001fef35 = t341;
    *(uint8_t*)0x7fff001fef34 = t342;
    *(uint8_t*)0x7fff001fef33 = t343;
    *(uint8_t*)0x7fff001fef32 = t344;
    *(uint8_t*)0x7fff001fef31 = t345;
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
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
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
    *(uint8_t*)0x7fff001fef7f = t353;
    *(uint8_t*)0x7fff001fef7e = t354;
    *(uint8_t*)0x7fff001fef7d = t355;
    *(uint8_t*)0x7fff001fef7c = t356;
    *(uint8_t*)0x7fff001fef7b = t357;
    *(uint8_t*)0x7fff001fef7a = t358;
    *(uint8_t*)0x7fff001fef79 = t359;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t360;
    *(uint8_t*)0x7fff001fefbe = t361;
    *(uint8_t*)0x7fff001fefbd = t362;
    *(uint8_t*)0x7fff001fefbc = t363;
    *(uint8_t*)0x7fff001fefbb = t364;
    *(uint8_t*)0x7fff001fefba = t365;
    *(uint8_t*)0x7fff001fefb9 = t366;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803a4649: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181129571: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18112957c: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x2e16cff5d294e86229c3309f995e2837;

    // 0x181129592: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180641898: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806418c2: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8d2a725c85158f97;

    // 0x1806418c5: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x1806418d6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8d2a725c85158f98;

    // 0x1806418e9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd12c9c82f6581d08;

    // 0x1806418ef: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180641906: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd12c9c82f6581d07;

    // 0x18064190d: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2902;

    // 0x180641919: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2855;

    // 0x18064194b: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t367;
    *(uint8_t*)0x7fff001fed36 = t368;
    *(uint8_t*)0x7fff001fed35 = t369;
    *(uint8_t*)0x7fff001fed34 = t370;
    *(uint8_t*)0x7fff001fed33 = t371;
    *(uint8_t*)0x7fff001fed32 = t372;
    *(uint8_t*)0x7fff001fed31 = t373;
    *(uint64_t*)0x7fff001fed30 = v2979;

    // 0x1806419aa: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xd6;
    *(uint8_t*)0x7fff001fed6e = 0xea;
    *(uint8_t*)0x7fff001fed6d = 0xc;
    *(uint8_t*)0x7fff001fed6c = 0x2a;
    *(uint8_t*)0x7fff001fed6b = 0xa9;
    *(uint8_t*)0x7fff001fed6a = 0xea;
    *(uint8_t*)0x7fff001fed69 = 0x96;
    *(uint64_t*)0x7fff001fed68 = v3098;

    // 0x1806419b6: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t374;
    *(uint8_t*)0x7fff001fedbe = t375;
    *(uint8_t*)0x7fff001fedbd = t376;
    *(uint8_t*)0x7fff001fedbc = t377;
    *(uint8_t*)0x7fff001fedbb = t378;
    *(uint8_t*)0x7fff001fedba = t379;
    *(uint8_t*)0x7fff001fedb9 = t380;
    *(uint64_t*)0x7fff001fedb8 = v3111;

    // 0x1806419bf: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3124;

    // 0x1806419cb: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3137;

    // 0x1806419d4: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3150;

    // 0x1806419e0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3163;

    // 0x1806419ec: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v3176;

    // 0x1806419f8: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3189;

    // 0x180641a04: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3202;

    // 0x180641a10: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t381;
    *(uint8_t*)0x7fff001fecee = t382;
    *(uint8_t*)0x7fff001feced = t383;
    *(uint8_t*)0x7fff001fecec = t384;
    *(uint8_t*)0x7fff001feceb = t385;
    *(uint8_t*)0x7fff001fecea = t386;
    *(uint8_t*)0x7fff001fece9 = t387;
    *(uint64_t*)0x7fff001fece8 = v3215;

    // 0x180641a1f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t388;
    *(uint8_t*)0x7fff001fece6 = t389;
    *(uint8_t*)0x7fff001fece5 = t390;
    *(uint8_t*)0x7fff001fece4 = t391;
    *(uint8_t*)0x7fff001fece3 = t392;
    *(uint8_t*)0x7fff001fece2 = t393;
    *(uint8_t*)0x7fff001fece1 = t394;
    *(uint64_t*)0x7fff001fece0 = v3228;

    // 0x180641a2e: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t395;
    *(uint8_t*)0x7fff001fecde = t396;
    *(uint8_t*)0x7fff001fecdd = t397;
    *(uint8_t*)0x7fff001fecdc = t398;
    *(uint8_t*)0x7fff001fecdb = t399;
    *(uint8_t*)0x7fff001fecda = t400;
    *(uint8_t*)0x7fff001fecd9 = t401;
    *(uint64_t*)0x7fff001fecd8 = v3241;

    // 0x180641a45: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t402;
    *(uint8_t*)0x7fff001fecce = t403;
    *(uint8_t*)0x7fff001feccd = t404;
    *(uint8_t*)0x7fff001feccc = t405;
    *(uint8_t*)0x7fff001feccb = t406;
    *(uint8_t*)0x7fff001fecca = t407;
    *(uint8_t*)0x7fff001fecc9 = t408;
    *(uint64_t*)0x7fff001fecc8 = v3256;

    // 0x180641a54: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3269;

    // 0x180641a6b: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3284;

    // 0x180641a7a: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3297;

    // 0x180641a89: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3310;

    // 0x180641a95: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3323;

    // 0x180641aa1: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3336;

    // 0x180641ab0: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x29;
    *(uint8_t*)0x7fff001fed76 = 0xc3;
    *(uint8_t*)0x7fff001fed75 = 0x30;
    *(uint8_t*)0x7fff001fed74 = 0x9f;
    *(uint8_t*)0x7fff001fed73 = 0x99;
    *(uint8_t*)0x7fff001fed72 = 0x5e;
    *(uint8_t*)0x7fff001fed71 = 0x28;
    *(uint64_t*)0x7fff001fed70 = v3349;

    // 0x180641b1b: movdqu xmmword ptr [r11 + r8], xmm1
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x180641b21: mov qword ptr [r9 + rdi], rcx
    *(uint64_t*)0x7fff001fec80 = v3269;

    // 0x180641b56: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001fec87 = t409;
    *(uint8_t*)0x7fff001fec86 = t410;
    *(uint8_t*)0x7fff001fec85 = t411;
    *(uint8_t*)0x7fff001fec84 = t412;
    *(uint8_t*)0x7fff001fec83 = t413;
    *(uint8_t*)0x7fff001fec82 = t414;
    *(uint8_t*)0x7fff001fec81 = t415;
    *(uint64_t*)0x7fff001fec80 = v3282;

    // 0x180641c0c: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3724;

    // 0x180641c16: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t416;
    *(uint8_t*)0x7fff001feca6 = t417;
    *(uint8_t*)0x7fff001feca5 = t418;
    *(uint8_t*)0x7fff001feca4 = t419;
    *(uint8_t*)0x7fff001feca3 = t420;
    *(uint8_t*)0x7fff001feca2 = t421;
    *(uint8_t*)0x7fff001feca1 = t422;
    *(uint64_t*)0x7fff001feca0 = v3739;

    // 0x180641c39: cmp r8, rcx
    *(bytes<0>*)<sym> = t423;

    // 0x180641c40: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3791;

    // 0x180641c8b: cmp r9, rcx
    *(bytes<0>*)<sym> = t424;

    // 0x180641c92: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3892;

    // 0x180641ca0: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3905;

    // 0x180641cd3: mov ecx, r9d
    *(bytes<0>*)<sym> = t425;

    // 0x180641ce4: cmp r8, rdx
    *(bytes<0>*)<sym> = t426;

    // 0x180641ceb: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4003;

    // 0x180641cfa: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t427;
    *(uint32_t*)0x7fff001fedec = t428;

    // 0x180641cfd: movzx ecx, cl
    *(bytes<0>*)<sym> = t429;
    *(bytes<0>*)<sym> = t430;

    // 0x180641d00: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = t431;
    *(uint8_t*)0x7fff001fedea = t432;
    *(uint8_t*)0x7fff001fede9 = t433;
    *(uint8_t*)0x7fff001fede8 = v4027;
    *(uint32_t*)0x7fff001fede8 = v4028;

    // 0x180641d03: and ecx, edx
    *(bytes<0>*)<sym> = t434;

    // 0x180641d05: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t435;
    *(uint8_t*)0x7fff001fec9e = t436;
    *(uint8_t*)0x7fff001fec9d = t437;
    *(uint8_t*)0x7fff001fec9c = t438;
    *(uint8_t*)0x7fff001fec9b = t439;
    *(uint8_t*)0x7fff001fec9a = t440;
    *(uint8_t*)0x7fff001fec99 = t441;
    *(uint64_t*)0x7fff001fec98 = v4039;

    // 0x180641d1c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf6477563c711cfcf;

    // 0x180641d22: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x180641d31: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf6477563c711cfd0;

    // 0x180641d9b: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x1;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x180641da1: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180641da6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4237;

    // 0x180641dce: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x38;
    *(uint8_t*)0x7fff001fed4e = 0x4b;
    *(uint8_t*)0x7fff001fed4d = 0x7c;
    *(uint8_t*)0x7fff001fed4c = 0x4a;
    *(uint8_t*)0x7fff001fed4b = 0x82;
    *(uint8_t*)0x7fff001fed4a = 0x44;
    *(uint8_t*)0x7fff001fed49 = 0xb9;
    *(uint64_t*)0x7fff001fed48 = v4278;

    // 0x180641dd8: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180641e1c: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x83;
    *(uint8_t*)0x7fff001fed56 = 0xef;
    *(uint8_t*)0x7fff001fed55 = 0x29;
    *(uint8_t*)0x7fff001fed54 = 0xa9;
    *(uint8_t*)0x7fff001fed53 = 0xf2;
    *(uint8_t*)0x7fff001fed52 = 0x9a;
    *(uint8_t*)0x7fff001fed51 = 0x8f;
    *(uint64_t*)0x7fff001fed50 = v4371;

    // 0x180641e29: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4389;

    // 0x180641e74: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x53;
    *(uint8_t*)0x7fff001fed5e = 0x7a;
    *(uint8_t*)0x7fff001fed5d = 0xcc;
    *(uint8_t*)0x7fff001fed5c = 0xba;
    *(uint8_t*)0x7fff001fed5b = 0x3;
    *(uint8_t*)0x7fff001fed5a = 0x89;
    *(uint8_t*)0x7fff001fed59 = 0x64;
    *(uint64_t*)0x7fff001fed58 = v4485;

    // 0x180641e81: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180641eb3: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x5b;
    *(uint8_t*)0x7fff001fecb6 = 0x55;
    *(uint8_t*)0x7fff001fecb5 = 0x4f;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0xfd;
    *(uint8_t*)0x7fff001fecb2 = 0xfd;
    *(uint8_t*)0x7fff001fecb1 = 0xa5;
    *(uint64_t*)0x7fff001fecb0 = v4565;

    // 0x180641ed3: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x180641edc: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4620;

    // 0x180641f42: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x35;
    *(uint8_t*)0x7fff001fede6 = 0xa7;
    *(uint8_t*)0x7fff001fede5 = 0x61;
    *(uint8_t*)0x7fff001fede4 = 0x2f;
    *(uint8_t*)0x7fff001fede3 = 0xa4;
    *(uint8_t*)0x7fff001fede2 = 0xfc;
    *(uint8_t*)0x7fff001fede1 = 0x9c;
    *(uint64_t*)0x7fff001fede0 = v2813;

    // 0x180641f60: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4786;

    // 0x180641f78: cmp rdi, rcx
    *(bytes<0>*)<sym> = t442;

    // 0x180641fb8: cmp r9, rcx
    *(bytes<0>*)<sym> = t443;

    // 0x180641fbf: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t444;
    *(uint8_t*)0x7fff001fee2c = t444;

    // 0x180641ffc: cmp r9, rcx
    *(bytes<0>*)<sym> = t445;

    // 0x180642002: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t446;
    *(uint8_t*)0x7fff001fee2d = t446;

    // 0x18064209f: mov eax, r14d
    *(bytes<0>*)<sym> = t447;

    // 0x1806420a7: movzx eax, al
    *(bytes<0>*)<sym> = t448;
    *(bytes<0>*)<sym> = t449;

    // 0x1806420ad: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5179;

    // 0x1806420d5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5232;

    // 0x1806420ea: cmp r11, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x18064212a: cmp r14, rcx
    *(bytes<0>*)<sym> = t451;

    // 0x180642130: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t452;
    *(uint8_t*)0x7fff001fee2e = t452;

    // 0x18064216c: cmp r14, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x180642173: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t454;
    *(uint8_t*)0x7fff001fee2f = t454;

    // 0x1806421a3: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t455;
    *(uint8_t*)0x7fff001fed2e = t456;
    *(uint8_t*)0x7fff001fed2d = t457;
    *(uint8_t*)0x7fff001fed2c = t458;
    *(uint8_t*)0x7fff001fed2b = t459;
    *(uint8_t*)0x7fff001fed2a = t460;
    *(uint8_t*)0x7fff001fed29 = t461;
    *(uint64_t*)0x7fff001fed28 = v5465;

    // 0x1806421dd: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = t462;
    *(uint8_t*)0x7fff001fee2b = t462;

    // 0x1806421e7: movzx eax, bl
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x1806421ea: mov dword ptr [rbp - 0x2c], eax
    *(uint8_t*)0x7fff001fee07 = t465;
    *(uint8_t*)0x7fff001fee06 = t466;
    *(uint8_t*)0x7fff001fee05 = t467;
    *(uint8_t*)0x7fff001fee04 = v5571;
    *(uint32_t*)0x7fff001fee04 = v5572;

    // 0x1806421fd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5586;

    // 0x18064221e: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x99;
    *(uint8_t*)0x7fff001fed62 = 0x5e;
    *(uint8_t*)0x7fff001fed61 = 0x28;
    *(uint64_t*)0x7fff001fed60 = v5631;

    // 0x180642241: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x66;
    *(uint8_t*)0x7fff001fee0a = 0xa1;
    *(uint8_t*)0x7fff001fee09 = 0xd7;
    *(uint64_t*)0x7fff001fee08 = v5669;

    // 0x180642285: movzx esi, cl
    *(bytes<0>*)<sym> = t468;
    *(bytes<0>*)<sym> = t469;

    // 0x1806422a0: movzx ecx, bl
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x1806422bc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5808;

    // 0x1806422e2: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t472;
    *(uint8_t*)0x7fff001fee46 = t473;
    *(uint8_t*)0x7fff001fee45 = t474;
    *(uint8_t*)0x7fff001fee44 = t475;
    *(uint8_t*)0x7fff001fee43 = t476;
    *(uint8_t*)0x7fff001fee42 = t477;
    *(uint8_t*)0x7fff001fee41 = t478;
    *(uint64_t*)0x7fff001fee40 = v5610;

    // 0x1806422e6: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t479;
    *(uint8_t*)0x7fff001fee4e = t480;
    *(uint8_t*)0x7fff001fee4d = t481;
    *(uint8_t*)0x7fff001fee4c = t482;
    *(uint8_t*)0x7fff001fee4b = t483;
    *(uint8_t*)0x7fff001fee4a = t484;
    *(uint8_t*)0x7fff001fee49 = t485;
    *(uint64_t*)0x7fff001fee48 = v5661;

    // 0x1806422f9: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5890;

    // 0x18064231e: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v5950;

    // 0x180642342: mov qword ptr [r12 + 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v5958;

    // 0x180642357: mov qword ptr [r12 + 0x28], rax
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v6031;

    // 0x18064235f: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6050;

    // 0x1806423ae: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6120;

    // 0x1806423b3: mov qword ptr [r12 + 0x70], rsi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v6128;

    // 0x18064240f: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t486;
    *(uint8_t*)0x7fff001feebe = t487;
    *(uint8_t*)0x7fff001feebd = t488;
    *(uint8_t*)0x7fff001feebc = t489;
    *(uint8_t*)0x7fff001feebb = t490;
    *(uint8_t*)0x7fff001feeba = t491;
    *(uint8_t*)0x7fff001feeb9 = t492;
    *(uint64_t*)0x7fff001feeb8 = v6272;

    // 0x180642459: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t493;
    *(uint8_t*)0x7fff001feec6 = t494;
    *(uint8_t*)0x7fff001feec5 = t495;
    *(uint8_t*)0x7fff001feec4 = t496;
    *(uint8_t*)0x7fff001feec3 = t497;
    *(uint8_t*)0x7fff001feec2 = t498;
    *(uint8_t*)0x7fff001feec1 = t499;
    *(uint64_t*)0x7fff001feec0 = v6352;

    // 0x1806424e4: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t500;
    *(uint8_t*)0x7fff001feee6 = t501;
    *(uint8_t*)0x7fff001feee5 = t502;
    *(uint8_t*)0x7fff001feee4 = t503;
    *(uint8_t*)0x7fff001feee3 = t504;
    *(uint8_t*)0x7fff001feee2 = t505;
    *(uint8_t*)0x7fff001feee1 = t506;
    *(uint64_t*)0x7fff001feee0 = v6478;

    // 0x180642508: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t507;
    *(uint8_t*)0x7fff001fef36 = t508;
    *(uint8_t*)0x7fff001fef35 = t509;
    *(uint8_t*)0x7fff001fef34 = t510;
    *(uint8_t*)0x7fff001fef33 = t511;
    *(uint8_t*)0x7fff001fef32 = t512;
    *(uint8_t*)0x7fff001fef31 = t513;
    *(uint64_t*)0x7fff001fef30 = v6509;

    // 0x180642554: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v6596;

    // 0x18064255c: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v6604;

    // 0x180642599: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6646;

    // 0x1806425b4: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6710;

    // 0x1806425bc: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6718;

    // 0x18064260d: mov ebx, esi
    *(bytes<0>*)<sym> = t514;

    // 0x18064263d: movzx esi, sil
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x18064266e: mov eax, r10d
    *(bytes<0>*)<sym> = t517;

    // 0x180642676: movzx ecx, al
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x18064267d: mov edx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x180642699: mov byte ptr [r12 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t521;
    *(uint8_t*)0x7fff001fefdf = t521;

    // 0x1806426a1: mov dword ptr [r12 + 0x199], edi
    *(uint8_t*)0x7fff001fefdc = t522;
    *(uint8_t*)0x7fff001fefdb = t523;
    *(uint8_t*)0x7fff001fefda = t524;
    *(uint8_t*)0x7fff001fefd9 = t525;
    *(uint32_t*)0x7fff001fefd9 = t526;

    // 0x1806426ad: mov word ptr [r12 + 0x19d], di
    *(uint8_t*)0x7fff001fefde = t527;
    *(uint8_t*)0x7fff001fefdd = t528;
    *(uint16_t*)0x7fff001fefdd = t529;

    // 0x1806426b6: imul edx, ecx, -0x4e
    *(bytes<0>*)<sym> = t530;

    // 0x1806426b9: imul eax, ecx, 0x4e
    *(bytes<0>*)<sym> = t531;

    // 0x1806426f8: mov byte ptr [r12 + 0x1a0], al
    *(uint8_t*)0x7fff001fefe0 = t532;
    *(uint8_t*)0x7fff001fefe0 = t532;

    // 0x180642707: mov byte ptr [r12 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = t533;
    *(uint8_t*)0x7fff001fefe7 = t533;

    // 0x18064270f: mov dword ptr [r12 + 0x1a1], ecx
    *(uint8_t*)0x7fff001fefe4 = t534;
    *(uint8_t*)0x7fff001fefe3 = t535;
    *(uint8_t*)0x7fff001fefe2 = t536;
    *(uint8_t*)0x7fff001fefe1 = t537;
    *(uint32_t*)0x7fff001fefe1 = t538;

    // 0x18064271b: mov word ptr [r12 + 0x1a5], cx
    *(uint8_t*)0x7fff001fefe6 = t539;
    *(uint8_t*)0x7fff001fefe5 = t540;
    *(uint16_t*)0x7fff001fefe5 = t541;

    // 0x180642753: mov r15d, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t428;

    // 0x18064275f: mov ecx, eax
    *(bytes<0>*)<sym> = t542;

    // 0x180642790: movzx eax, al
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x18064279a: and r15d, eax
    *(bytes<0>*)<sym> = t545;

    // 0x1806427ec: mov byte ptr [r12 + 0x1af], al
    *(uint8_t*)0x7fff001fefef = t546;
    *(uint8_t*)0x7fff001fefef = t546;

    // 0x1806427f4: mov dword ptr [r12 + 0x1a9], r9d
    *(uint8_t*)0x7fff001fefec = t547;
    *(uint8_t*)0x7fff001fefeb = t548;
    *(uint8_t*)0x7fff001fefea = t549;
    *(uint8_t*)0x7fff001fefe9 = t550;
    *(uint32_t*)0x7fff001fefe9 = t551;

    // 0x180642800: mov word ptr [r12 + 0x1ad], r9w
    *(uint8_t*)0x7fff001fefee = t552;
    *(uint8_t*)0x7fff001fefed = t553;
    *(uint16_t*)0x7fff001fefed = t554;

    // 0x180642821: mov edx, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x180642837: mov byte ptr [r12 + 0x1b0], al
    *(uint8_t*)0x7fff001feff0 = t556;
    *(uint8_t*)0x7fff001feff0 = t556;

    // 0x18064284e: mov byte ptr [r12 + 0x1b7], al
    *(uint8_t*)0x7fff001feff7 = 0x0;

    // 0x180642856: mov dword ptr [r12 + 0x1b1], ecx
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint32_t*)0x7fff001feff1 = 0x0;

    // 0x180642862: mov word ptr [r12 + 0x1b5], cx
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint16_t*)0x7fff001feff5 = 0x0;

    // 0x18064288a: mov qword ptr [r12 + 0x1b8], rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = v7563;

    // 0x1803e60f2: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t557;
```
