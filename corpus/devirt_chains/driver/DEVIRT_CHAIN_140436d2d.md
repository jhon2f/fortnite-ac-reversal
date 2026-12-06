# Devirtualized pseudocode — chain driver_140436d2d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140436d2d` |
| seed | `0x1ce364630cd6dae4` |
| insns_emulated | `4000` |
| expected_insns | `1381` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1301 |
| raw mem_writes | 6630 |
| stmts after lifting | 7931 |
| constant-only writes before fold | 6546 |
| constant-only writes after fold  | 6546 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 5826 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259c4
```

## CSE common sub-expressions

```
    t1 = (v3066 >> 0x22)
    t2 = (v3045 ^ v3113)
    t3 = (v3126 * v3018)
    t4 = (v3146 & v3137)
    t5 = zext<?>(v3203)
    t6 = zext<?>(v3206)
    t7 = (v3225 >> 0x1a)
    t8 = concat(0x0, (((~(v3263) & ~(v3267)) == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3271)
   t10 = (v3280 << 0x1a)
   t11 = (v3284 | v3207)
   t12 = zext<?>(v3332)
   t13 = (v3133 >> 0x34)
   t14 = zext<?>(v3347)
   t15 = concat(0x0, (((~(v3365) & ~(v3369)) == 1) ? 0x1 : 0x0))
   t16 = concat(0x0, ((v3385 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3389)
   t18 = zext<?>(v3397)
   t19 = zext<?>(v3405)
   t20 = (v3406 << 0x34)
   t21 = (v3291 & v3421)
   t22 = (v3423 | v3414)
   t23 = (v3439 ^ v3437)
   t24 = (v3441 * v3437)
   t25 = (v3452 >> 0x3c)
   t26 = (v3461 >> 0x20)
   t27 = (v3463 >> (zext<64>(extract<7:0>(v3454)) & 0x3f))
   t28 = (v3470 ^ v3448)
   t29 = (v3486 ^ v3484)
   t30 = (v3488 * v3484)
   t31 = (v3499 >> 0x3c)
   t32 = (v3508 >> 0x20)
   t33 = (v3510 >> (zext<64>(extract<7:0>(v3501)) & 0x3f))
   t34 = (v3477 * v3437)
   t35 = (v3517 ^ v3495)
   t36 = (v3528 * v3484)
   t37 = (v3524 ^ v3535)
   t38 = (v3546 ^ v3539)
   t39 = concat(extract<63:8>(v3495), ((v3553 == 1) ? 0x1 : 0x0))
   t40 = (v3574 ^ v3572)
   t41 = (v3576 * v3572)
   t42 = (v3587 >> 0x3c)
   t43 = (v3596 >> 0x20)
   t44 = (v3598 >> (zext<64>(extract<7:0>(v3589)) & 0x3f))
   t45 = (v3605 ^ v3583)
   t46 = (v3612 * v3572)
   t47 = (v3619 ^ v3535)
   t48 = (v3630 ^ v3623)
   t49 = concat(extract<63:8>(v3623), ((v3637 == 1) ? 0x1 : 0x0))
   t50 = (v3430 ^ v3656)
   t51 = (v3658 * v3656)
   t52 = (v3669 >> 0x3c)
   t53 = (v3678 >> 0x20)
   t54 = (v3680 >> (zext<64>(extract<7:0>(v3671)) & 0x3f))
   t55 = (v3687 ^ v3665)
   t56 = (v3694 * v3656)
   t57 = (v3701 ^ v3535)
   t58 = zext<?>(v3712)
   t59 = concat(extract<63:8>(v3713), (((v3637 == 1) ? 0x1 : 0x0) & ((v3553 == 1) ? 0x1 : 0x0)))
   t60 = (v3722 ^ v3705)
   t61 = concat(0x0, ((v3729 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v3754)
   t63 = zext<?>(v3764)
   t64 = (v3018 * v3113)
   t65 = zext<?>(v3776)
   t66 = zext<?>(v3779)
   t67 = (v3787 >> 0x1a)
   t68 = concat(0x0, (((~(v3805) & ~(v3809)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v3813)
   t70 = (v3822 << 0x1a)
   t71 = (v3780 | v3832)
   t72 = (v3772 >> 0x34)
   t73 = zext<?>(v3853)
   t74 = zext<?>(v3862)
   t75 = concat(0x0, (((~(v3879) & ~(v3883)) == 1) ? 0x1 : 0x0))
   t76 = concat(0x0, ((v3899 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v3903)
   t78 = zext<?>(v3911)
   t79 = zext<?>(v3919)
   t80 = (v3920 << 0x34)
   t81 = (v3839 & v3935)
   t82 = (v3937 | v3928)
   t83 = (v3953 ^ v3951)
   t84 = (v3955 * v3951)
   t85 = (v3966 >> 0x3c)
   t86 = (v3975 >> 0x20)
   t87 = (v3977 >> (zext<64>(extract<7:0>(v3968)) & 0x3f))
   t88 = (v3984 ^ v3962)
   t89 = (v4000 ^ v3998)
   t90 = (v4002 * v3998)
   t91 = (v4013 >> 0x3c)
   t92 = (v4022 >> 0x20)
   t93 = (v4024 >> (zext<64>(extract<7:0>(v4015)) & 0x3f))
   t94 = (v3991 * v3951)
   t95 = (v4031 ^ v4009)
   t96 = (v4042 * v3998)
   t97 = (v4038 ^ v4049)
   t98 = (v4060 ^ v4053)
   t99 = concat(0xace6c515b95496, ((v4067 == 1) ? 0x1 : 0x0))
  t100 = (v4084 ^ v4082)
  t101 = (v4086 * v4082)
  t102 = (v4097 >> 0x3c)
  t103 = (v4106 >> 0x20)
  t104 = (v4108 >> (zext<64>(extract<7:0>(v4099)) & 0x3f))
  t105 = (v4115 ^ v4093)
  t106 = (v4122 * v4082)
  t107 = (v4129 ^ v4049)
  t108 = (v4140 ^ v4133)
  t109 = concat(0x1d162a92465697, ((v4147 == 1) ? 0x1 : 0x0))
  t110 = (v3944 ^ v4151)
  t111 = (v4153 * v4151)
  t112 = (v4164 >> 0x3c)
  t113 = (v4173 >> 0x20)
  t114 = (v4175 >> (zext<64>(extract<7:0>(v4166)) & 0x3f))
  t115 = (v4182 ^ v4160)
  t116 = (v4189 * v4151)
  t117 = (v4196 ^ v4049)
  t118 = concat(0x1d162a92465697, (((v4147 == 1) ? 0x1 : 0x0) & ((v4067 == 1) ? 0x1 : 0x0)))
  t119 = (v4214 ^ v4200)
  t120 = concat(0x0, ((v4221 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v4246)
  t122 = zext<?>(v4256)
  t123 = zext<?>(v4264)
  t124 = (v4307 * v4272)
  t125 = (v4299 + v4309)
  t126 = (v4451 ^ v4449)
  t127 = (v4455 * v4449)
  t128 = (v4466 >> 0x3c)
  t129 = (v4475 >> 0x20)
  t130 = (v4477 >> (zext<64>(extract<7:0>(v4468)) & 0x3f))
  t131 = (v4493 ^ v4491)
  t132 = (v4495 * v4491)
  t133 = (v4506 >> 0x3c)
  t134 = (v4515 >> 0x20)
  t135 = (v4517 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
  t136 = (v4484 ^ v4462)
  t137 = (v4531 * v4449)
  t138 = (v4524 ^ v4502)
  t139 = (v4542 * v4491)
  t140 = (v4538 ^ v4549)
  t141 = (v4560 ^ v4553)
  t142 = (v4584 ^ v4569)
  t143 = (v4586 * v4569)
  t144 = (v4597 >> 0x3c)
  t145 = (v4606 >> 0x20)
  t146 = (v4608 >> (zext<64>(extract<7:0>(v4599)) & 0x3f))
  t147 = (v4615 ^ v4593)
  t148 = (v4622 * v4569)
  t149 = (v4629 ^ v4549)
  t150 = (v4651 ^ v4633)
  t151 = (v4653 | v4562)
  t152 = concat(extract<63:8>(v4678), ((v4683 == 1) ? 0x1 : 0x0))
  t153 = (v4689 ^ v4687)
  t154 = (v4691 * v4687)
  t155 = (v4702 >> 0x3c)
  t156 = (v4711 >> 0x20)
  t157 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
  t158 = (v4720 ^ v4698)
  t159 = (v4727 * v4687)
  t160 = (v4734 ^ v4549)
  t161 = concat(0x0, ((v4762 == 1) ? 0x1 : 0x0))
  t162 = (v4792 ^ v4790)
  t163 = (v4796 * v4790)
  t164 = (v4807 >> 0x3c)
  t165 = (v4816 >> 0x20)
  t166 = (v4818 >> (zext<64>(extract<7:0>(v4809)) & 0x3f))
  t167 = (v4834 ^ v4832)
  t168 = (v4836 * v4832)
  t169 = (v4847 >> 0x3c)
  t170 = (v4856 >> 0x20)
  t171 = (v4858 >> (zext<64>(extract<7:0>(v4849)) & 0x3f))
  t172 = (v4825 ^ v4803)
  t173 = (v4872 * v4790)
  t174 = (v4865 ^ v4843)
  t175 = (v4883 * v4832)
  t176 = (v4879 ^ v4890)
  t177 = concat(0x0, ((v4942 == 1) ? 0x1 : 0x0))
  t178 = (v4952 ^ v4950)
  t179 = (v4965 * v4950)
  t180 = (v4976 >> 0x3c)
  t181 = (v4985 >> 0x20)
  t182 = (v4987 >> (zext<64>(extract<7:0>(v4978)) & 0x3f))
  t183 = (v4994 ^ v4972)
  t184 = (v5001 * v4950)
  t185 = (v5008 ^ v4890)
  t186 = concat(0x17dbe, ((v5027 == 1) ? 0x1 : 0x0))
  t187 = (v5037 ^ v5035)
  t188 = (v5039 * v5035)
  t189 = (v5050 >> 0x3c)
  t190 = (v5059 >> 0x20)
  t191 = (v5061 >> (zext<64>(extract<7:0>(v5052)) & 0x3f))
  t192 = (v5068 ^ v5046)
  t193 = (v5075 * v5035)
  t194 = (v5082 ^ v4890)
  t195 = concat(extract<63:8>(v5052), ((v5101 == 1) ? 0x1 : 0x0))
  t196 = (v5109 | v3632)
  t197 = concat(0x17dbe, (((v5027 == 1) ? 0x1 : 0x0) & ((v4942 == 1) ? 0x1 : 0x0)))
  t198 = concat(0x17dbe, ((((v5027 == 1) ? 0x1 : 0x0) & ((v4942 == 1) ? 0x1 : 0x0)) & ((v5101 == 1) ? 0x1 : 0x0)))
  t199 = zext<?>(v5133)
  t200 = (v5111 | v3548)
  t201 = concat(0x0, ((v5230 == 0) ? 0x1 : 0x0))
  t202 = (v4142 | v4062)
  t203 = (v5234 | v4216)
  t204 = concat(0x0, ((v5253 == 0) ? 0x1 : 0x0))
  t205 = zext<?>(v5257)
  t206 = (v5274 | v5258)
  t207 = (v5288 * v5281)
  t208 = (v5294 + v5290)
  t209 = (v5329 * v5364)
  t210 = (v5356 + v5366)
  t211 = (v5488 * v5364)
  t212 = (v5515 + v5523)
  t213 = (v5466 - v5544)
  t214 = (v5571 - v5464)
  t215 = (v5573 - v5498)
  t216 = (v5611 + v5603)
  t217 = (v5304 * v2057)
  t218 = (v6456 ^ v6454)
  t219 = (v6458 * v6454)
  t220 = (v6469 >> 0x3c)
  t221 = (v6478 >> 0x20)
  t222 = (v6480 >> (zext<64>(extract<7:0>(v6471)) & 0x3f))
  t223 = (v6487 ^ v6465)
  t224 = (v6494 * v6454)
  t225 = (v6501 ^ v4549)
  t226 = (v6555 + v6547)
  t227 = (v6609 ^ v6605)
  t228 = (v6611 * v6605)
  t229 = (v6622 >> 0x3c)
  t230 = (v6631 >> 0x20)
  t231 = (v6633 >> (zext<64>(extract<7:0>(v6624)) & 0x3f))
  t232 = (v6640 ^ v6618)
  t233 = (v6647 * v6605)
  t234 = (v6654 ^ v4890)
  t235 = (v6722 + v6714)
  t236 = (v6797 * v6607)
  t237 = zext<?>(v6941)
  t238 = zext<?>(v6946)
  t239 = zext<?>(v6967)
  t240 = zext<?>(v6970)
  t241 = zext<?>(v6973)
  t242 = zext<?>(v6983)
  t243 = zext<?>(v6994)
  t244 = zext<?>(v7020)
  t245 = zext<?>(v7028)
  t246 = zext<?>(v7038)
  t247 = (v6939 >> 0x1f)
  t248 = zext<?>(v7063)
  t249 = zext<?>(v7134)
  t250 = zext<?>(v7137)
  t251 = zext<?>(v7145)
  t252 = zext<?>(v7153)
  t253 = zext<?>(v7168)
  t254 = zext<?>(v7176)
  t255 = (v7184 >> 0x1f)
  t256 = zext<?>(v7193)
  t257 = zext<?>(v7196)
  t258 = zext<?>(v7213)
  t259 = concat(0x0, (((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v7249)
  t261 = zext<?>(v7259)
  t262 = zext<?>(v7270)
  t263 = zext<?>(v7287)
  t264 = concat(0x0, (((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0))
  t265 = concat(0x0, (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v7347)
  t267 = zext<?>(v7358)
  t268 = zext<?>(v7404)
  t269 = zext<?>(v7428)
  t270 = concat(0x0, (((~(v7459) & ~(v7463)) == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v7467)
  t272 = zext<?>(v7476)
  t273 = zext<?>(v7485)
  t274 = (v7477 << 0x1f)
  t275 = (v7177 | v7493)
  t276 = (v7527 >> 0x3e)
  t277 = concat(extract<63:8>(v7529), (extract<7:0>(v7529) - 0x2))
  t278 = concat(extract<63:16>(v7529), 0x0)
  t279 = concat(extract<63:8>(v7544), 0x2)
  t280 = (v7556 >> 0x3e)
  t281 = zext<?>(v7565)
  t282 = concat(extract<63:8>(v7566), (0x2 | extract<7:0>(v7558)))
  t283 = concat(extract<63:8>(v7566), (((~(v7581) & ~(v7585)) == 1) ? 0x1 : 0x0))
  t284 = concat(0xa1d951297eb218, ((v7611 == 1) ? 0x1 : 0x0))
  t285 = concat(0x0, ((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7611 == 1) ? 0x1 : 0x0)))
  t286 = concat(0x0, (((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7611 == 1) ? 0x1 : 0x0)) | (((~(v7581) & ~(v7585)) == 1) ? 0x1 : 0x0)))
  t287 = concat(extract<63:8>(v7566), ((v7636 == 1) ? 0x1 : 0x0))
  t288 = concat(0x0, ((((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0) & ((v7636 == 1) ? 0x1 : 0x0)))
  t289 = concat(0x0, (((~(v7651) & ~(v7655)) == 1) ? 0x1 : 0x0))
  t290 = concat(0x0, ((((~(v7651) & ~(v7655)) == 1) ? 0x1 : 0x0) | ((((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0) & ((v7636 == 1) ? 0x1 : 0x0))))
  t291 = concat(extract<63:8>(v7666), (((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v7678)
  t293 = zext<?>(v7687)
  t294 = concat(extract<63:8>(v7688), ((v7701 == 1) ? 0x1 : 0x0))
  t295 = concat(0x0, ((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7701 == 1) ? 0x1 : 0x0)))
  t296 = concat(0x0, (((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7701 == 1) ? 0x1 : 0x0)) | (((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0)))
  t297 = concat(extract<63:8>(v7486), (((~(v7721) & ~(v7725)) == 1) ? 0x1 : 0x0))
  t298 = concat(extract<63:8>(v7468), ((v7734 == 1) ? 0x1 : 0x0))
  t299 = concat(0x0, ((((~(v7459) & ~(v7463)) == 1) ? 0x1 : 0x0) & ((v7734 == 1) ? 0x1 : 0x0)))
  t300 = concat(0x0, (((((~(v7459) & ~(v7463)) == 1) ? 0x1 : 0x0) & ((v7734 == 1) ? 0x1 : 0x0)) | (((~(v7721) & ~(v7725)) == 1) ? 0x1 : 0x0)))
  t301 = concat(0x0, ((((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7701 == 1) ? 0x1 : 0x0)) | (((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v7558))))
  t302 = concat(0x0, (((((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7701 == 1) ? 0x1 : 0x0)) | (((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v7558))) + (((((~(v7459) & ~(v7463)) == 1) ? 0x1 : 0x0) & ((v7734 == 1) ? 0x1 : 0x0)) | (((~(v7721) & ~(v7725)) == 1) ? 0x1 : 0x0))))
  t303 = concat(extract<63:8>(v7544), (0x2 + extract<7:0>(v7558)))
  t304 = concat(extract<63:8>(v7544), ((0x2 + extract<7:0>(v7558)) + (((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7611 == 1) ? 0x1 : 0x0)) | (((~(v7581) & ~(v7585)) == 1) ? 0x1 : 0x0))))
  t305 = concat(extract<63:8>(v7544), (((0x2 + extract<7:0>(v7558)) + (((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7611 == 1) ? 0x1 : 0x0)) | (((~(v7581) & ~(v7585)) == 1) ? 0x1 : 0x0))) + ((((~(v7651) & ~(v7655)) == 1) ? 0x1 : 0x0) | ((((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0) & ((v7636 == 1) ? 0x1 : 0x0)))))
  t306 = concat(extract<63:8>(v7544), ((((0x2 + extract<7:0>(v7558)) + (((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7611 == 1) ? 0x1 : 0x0)) | (((~(v7581) & ~(v7585)) == 1) ? 0x1 : 0x0))) + ((((~(v7651) & ~(v7655)) == 1) ? 0x1 : 0x0) | ((((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0) & ((v7636 == 1) ? 0x1 : 0x0)))) - (((((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7701 == 1) ? 0x1 : 0x0)) | (((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v7558))) + (((((~(v7459) & ~(v7463)) == 1) ? 0x1 : 0x0) & ((v7734 == 1) ? 0x1 : 0x0)) | (((~(v7721) & ~(v7725)) == 1) ? 0x1 : 0x0)))))
  t307 = (v7800 & v7500)
  t308 = zext<?>(v7810)
  t309 = (v7811 << 0x3e)
  t310 = (v7822 + v7813)
  t311 = (v7940 - v7942)
  t312 = zext<?>(v8737)
  t313 = concat(extract<63:8>(v8738), (((v4221 == 1) ? 0x1 : 0x0) & v4253))
  t314 = zext<?>(v8749)
  t315 = concat(extract<63:8>(v8747), (v3753 & ((v3729 == 1) ? 0x1 : 0x0)))
  t316 = concat(0x0, ((v3637 == 1) ? 0x1 : 0x0))
  t317 = concat(0x0, (((v3637 == 1) ? 0x1 : 0x0) & ((v3729 == 1) ? 0x1 : 0x0)))
  t318 = concat(0x0, ((((v3637 == 1) ? 0x1 : 0x0) & ((v3729 == 1) ? 0x1 : 0x0)) & ((v3553 == 1) ? 0x1 : 0x0)))
  t319 = concat(extract<63:8>(v8747), ((v3753 & ((v3729 == 1) ? 0x1 : 0x0)) + (((v4221 == 1) ? 0x1 : 0x0) & v4253)))
  t320 = concat(0x0, (((((v3637 == 1) ? 0x1 : 0x0) & ((v3729 == 1) ? 0x1 : 0x0)) & ((v3553 == 1) ? 0x1 : 0x0)) & (((v4221 == 1) ? 0x1 : 0x0) & v4253)))
  t321 = zext<?>(v8790)
  t322 = zext<?>(v8793)
  t323 = concat(extract<63:8>(v8794), (((v3753 & ((v3729 == 1) ? 0x1 : 0x0)) + (((v4221 == 1) ? 0x1 : 0x0) & v4253)) - (((((v3637 == 1) ? 0x1 : 0x0) & ((v3729 == 1) ? 0x1 : 0x0)) & ((v3553 == 1) ? 0x1 : 0x0)) & (((v4221 == 1) ? 0x1 : 0x0) & v4253))))
  t324 = concat(extract<63:8>(v8791), (((~(v8806) & ~(v8810)) == 1) ? 0x1 : 0x0))
  t325 = concat(extract<63:8>(v8791), ((((~(v8806) & ~(v8810)) == 1) ? 0x1 : 0x0) - zext<?>(v8827)))
  t326 = concat(extract<63:8>(v8791), (((((~(v8806) & ~(v8810)) == 1) ? 0x1 : 0x0) - zext<?>(v8827)) << 0x5))
  t327 = concat(extract<63:8>(v8794), ((((v3753 & ((v3729 == 1) ? 0x1 : 0x0)) + (((v4221 == 1) ? 0x1 : 0x0) & v4253)) - (((((v3637 == 1) ? 0x1 : 0x0) & ((v3729 == 1) ? 0x1 : 0x0)) & ((v3553 == 1) ? 0x1 : 0x0)) & (((v4221 == 1) ? 0x1 : 0x0) & v4253))) & 0x1f))
  t328 = concat(extract<63:8>(v8794), (((((v3753 & ((v3729 == 1) ? 0x1 : 0x0)) + (((v4221 == 1) ? 0x1 : 0x0) & v4253)) - (((((v3637 == 1) ? 0x1 : 0x0) & ((v3729 == 1) ? 0x1 : 0x0)) & ((v3553 == 1) ? 0x1 : 0x0)) & (((v4221 == 1) ? 0x1 : 0x0) & v4253))) & 0x1f) | (((((~(v8806) & ~(v8810)) == 1) ? 0x1 : 0x0) - zext<?>(v8827)) << 0x5)))
  t329 = zext<?>(v8872)
  t330 = (v8882 * v8875)
  t331 = (v9122 - v9102)
  t332 = concat(0x0, ((v5027 == 1) ? 0x1 : 0x0))
  t333 = concat(0x0, (((v5027 == 1) ? 0x1 : 0x0) & ((v5101 == 1) ? 0x1 : 0x0)))
  t334 = concat(0x0, ((((v5027 == 1) ? 0x1 : 0x0) & ((v5101 == 1) ? 0x1 : 0x0)) & ((v4942 == 1) ? 0x1 : 0x0)))
  t335 = zext<?>(v9197)
  t336 = (v9312 - v9316)
  t337 = (v9506 + v6505)
  t338 = (v9508 + v9534)
  t339 = (v9669 + v6658)
  t340 = (v9705 + v9697)
  t341 = (v10187 * v10185)
  t342 = (v10193 >> 0x20)
  t343 = (v10202 >> 0x3c)
  t344 = (v10195 >> (zext<64>(extract<7:0>(v10204)) & 0x3f))
  t345 = (v10211 ^ v10189)
  t346 = (v10220 * v10185)
  t347 = (v10227 ^ v10181)
  t348 = (v10252 * v10231)
  t349 = -(v10254)
  t350 = (v10270 * v10231)
  t351 = (v10276 ^ v10181)
  t352 = (v10278 ^ v10272)
  t353 = (v10292 * v10231)
  t354 = (v10298 - v10294)
  t355 = extract<63:56>(v2048)
  t356 = extract<55:48>(v2048)
  t357 = extract<47:40>(v2048)
  t358 = extract<39:32>(v2048)
  t359 = extract<31:24>(v2048)
  t360 = extract<23:16>(v2048)
  t361 = extract<15:8>(v2048)
  t362 = extract<63:56>(v2050)
  t363 = extract<55:48>(v2050)
  t364 = extract<47:40>(v2050)
  t365 = extract<39:32>(v2050)
  t366 = extract<31:24>(v2050)
  t367 = extract<23:16>(v2050)
  t368 = extract<15:8>(v2050)
  t369 = extract<63:56>(v2054)
  t370 = extract<55:48>(v2054)
  t371 = extract<47:40>(v2054)
  t372 = extract<39:32>(v2054)
  t373 = extract<31:24>(v2054)
  t374 = extract<23:16>(v2054)
  t375 = extract<15:8>(v2054)
  t376 = extract<63:56>(v2058)
  t377 = extract<55:48>(v2058)
  t378 = extract<47:40>(v2058)
  t379 = extract<39:32>(v2058)
  t380 = extract<31:24>(v2058)
  t381 = extract<23:16>(v2058)
  t382 = extract<15:8>(v2058)
  t383 = extract<63:56>(v2056)
  t384 = extract<55:48>(v2056)
  t385 = extract<47:40>(v2056)
  t386 = extract<39:32>(v2056)
  t387 = extract<31:24>(v2056)
  t388 = extract<23:16>(v2056)
  t389 = extract<15:8>(v2056)
  t390 = extract<63:56>(v2051)
  t391 = extract<55:48>(v2051)
  t392 = extract<47:40>(v2051)
  t393 = extract<39:32>(v2051)
  t394 = extract<31:24>(v2051)
  t395 = extract<23:16>(v2051)
  t396 = extract<15:8>(v2051)
  t397 = extract<63:56>(v2053)
  t398 = extract<55:48>(v2053)
  t399 = extract<47:40>(v2053)
  t400 = extract<39:32>(v2053)
  t401 = extract<31:24>(v2053)
  t402 = extract<23:16>(v2053)
  t403 = extract<15:8>(v2053)
  t404 = extract<63:56>(v2055)
  t405 = extract<55:48>(v2055)
  t406 = extract<47:40>(v2055)
  t407 = extract<39:32>(v2055)
  t408 = extract<31:24>(v2055)
  t409 = extract<23:16>(v2055)
  t410 = extract<15:8>(v2055)
  t411 = extract<63:56>(v2057)
  t412 = extract<55:48>(v2057)
  t413 = extract<47:40>(v2057)
  t414 = extract<39:32>(v2057)
  t415 = extract<31:24>(v2057)
  t416 = extract<23:16>(v2057)
  t417 = extract<15:8>(v2057)
  t418 = extract<63:56>(v2403)
  t419 = extract<55:48>(v2403)
  t420 = extract<47:40>(v2403)
  t421 = extract<39:32>(v2403)
  t422 = extract<31:24>(v2403)
  t423 = extract<23:16>(v2403)
  t424 = extract<15:8>(v2403)
  t425 = extract<63:56>(v2059)
  t426 = extract<55:48>(v2059)
  t427 = extract<47:40>(v2059)
  t428 = extract<39:32>(v2059)
  t429 = extract<31:24>(v2059)
  t430 = extract<23:16>(v2059)
  t431 = extract<15:8>(v2059)
  t432 = extract<63:56>(v2049)
  t433 = extract<55:48>(v2049)
  t434 = extract<47:40>(v2049)
  t435 = extract<39:32>(v2049)
  t436 = extract<31:24>(v2049)
  t437 = extract<23:16>(v2049)
  t438 = extract<15:8>(v2049)
  t439 = extract<63:56>(v3053)
  t440 = extract<55:48>(v3053)
  t441 = extract<47:40>(v3053)
  t442 = extract<39:32>(v3053)
  t443 = extract<31:24>(v3053)
  t444 = extract<23:16>(v3053)
  t445 = extract<15:8>(v3053)
  t446 = extract<63:56>(v3113)
  t447 = extract<55:48>(v3113)
  t448 = extract<47:40>(v3113)
  t449 = extract<39:32>(v3113)
  t450 = extract<31:24>(v3113)
  t451 = extract<23:16>(v3113)
  t452 = extract<15:8>(v3113)
  t453 = extract<31:0>(v3133)
  t454 = (v3203 & 0x3ffffff)
  t455 = -(v3206)
  t456 = (extract<31:0>(v3227) + extract<31:0>(v3269))
  t457 = (v3271 & 0x3ffffff)
  t458 = extract<31:0>(v3340)
  t459 = -(v3332)
  t460 = (extract<31:0>(v3387) & extract<31:0>(v3269))
  t461 = (v3389 | extract<31:0>(v3371))
  t462 = (v3397 + v3347)
  t463 = extract<63:56>(v3548)
  t464 = extract<55:48>(v3548)
  t465 = extract<47:40>(v3548)
  t466 = extract<39:32>(v3548)
  t467 = extract<31:24>(v3548)
  t468 = extract<23:16>(v3548)
  t469 = extract<15:8>(v3548)
  t470 = ((v3553 == 1) ? 0x1 : 0x0)
  t471 = extract<63:56>(v3632)
  t472 = extract<55:48>(v3632)
  t473 = extract<47:40>(v3632)
  t474 = extract<39:32>(v3632)
  t475 = extract<31:24>(v3632)
  t476 = extract<23:16>(v3632)
  t477 = extract<15:8>(v3632)
  t478 = ((v3637 == 1) ? 0x1 : 0x0)
  t479 = extract<31:0>(v3650)
  t480 = extract<63:56>(v3724)
  t481 = extract<55:48>(v3724)
  t482 = extract<47:40>(v3724)
  t483 = extract<39:32>(v3724)
  t484 = extract<31:24>(v3724)
  t485 = extract<23:16>(v3724)
  t486 = extract<15:8>(v3724)
  t487 = ((v3729 == 1) ? 0x1 : 0x0)
  t488 = extract<31:0>(v3744)
  t489 = (((v3637 == 1) ? 0x1 : 0x0) & ((v3553 == 1) ? 0x1 : 0x0))
  t490 = zext<?>(v3753)
  t491 = extract<31:24>(v3754)
  t492 = extract<23:16>(v3754)
  t493 = extract<15:8>(v3754)
  t494 = (v3754 & extract<31:0>(v3744))
  t495 = extract<31:0>(v3772)
  t496 = (v3776 & 0x3ffffff)
  t497 = -(v3779)
  t498 = (extract<31:0>(v3789) + extract<31:0>(v3811))
  t499 = extract<31:0>(v3846)
  t500 = (v3813 & 0x3ffffff)
  t501 = -(v3862)
  t502 = (extract<31:0>(v3901) & extract<31:0>(v3811))
  t503 = (v3903 | extract<31:0>(v3885))
  t504 = (v3911 + v3853)
  t505 = extract<63:56>(v4062)
  t506 = extract<55:48>(v4062)
  t507 = extract<47:40>(v4062)
  t508 = extract<39:32>(v4062)
  t509 = extract<31:24>(v4062)
  t510 = extract<23:16>(v4062)
  t511 = extract<15:8>(v4062)
  t512 = extract<63:56>(v4216)
  t513 = extract<55:48>(v4216)
  t514 = extract<47:40>(v4216)
  t515 = extract<39:32>(v4216)
  t516 = extract<31:24>(v4216)
  t517 = extract<23:16>(v4216)
  t518 = extract<15:8>(v4216)
  t519 = ((v4221 == 1) ? 0x1 : 0x0)
  t520 = extract<31:0>(v4236)
  t521 = (((v4147 == 1) ? 0x1 : 0x0) & ((v4067 == 1) ? 0x1 : 0x0))
  t522 = zext<?>(v4245)
  t523 = extract<31:24>(v4246)
  t524 = extract<23:16>(v4246)
  t525 = extract<15:8>(v4246)
  t526 = (v4246 & extract<31:0>(v4236))
  t527 = (v4256 | v3764)
  t528 = extract<63:56>(v4265)
  t529 = extract<55:48>(v4265)
  t530 = extract<47:40>(v4265)
  t531 = extract<39:32>(v4265)
  t532 = extract<31:24>(v4264)
  t533 = extract<23:16>(v4264)
  t534 = extract<15:8>(v4264)
  t535 = extract<63:56>(v4453)
  t536 = extract<55:48>(v4453)
  t537 = extract<47:40>(v4453)
  t538 = extract<39:32>(v4453)
  t539 = extract<31:24>(v4453)
  t540 = extract<23:16>(v4453)
  t541 = extract<15:8>(v4453)
  t542 = extract<63:56>(v4549)
  t543 = extract<55:48>(v4549)
  t544 = extract<47:40>(v4549)
  t545 = extract<39:32>(v4549)
  t546 = extract<31:24>(v4549)
  t547 = extract<23:16>(v4549)
  t548 = extract<15:8>(v4549)
  t549 = (v4747 - v4754)
  t550 = (v4927 - v4934)
  t551 = ((v4942 == 1) ? 0x1 : 0x0)
  t552 = extract<63:56>(v4794)
  t553 = extract<55:48>(v4794)
  t554 = extract<47:40>(v4794)
  t555 = extract<39:32>(v4794)
  t556 = extract<31:24>(v4794)
  t557 = extract<23:16>(v4794)
  t558 = extract<15:8>(v4794)
  t559 = (v5012 - v5019)
  t560 = ((v5027 == 1) ? 0x1 : 0x0)
  t561 = (v5086 - v5093)
  t562 = ((v5101 == 1) ? 0x1 : 0x0)
  t563 = ((((v5027 == 1) ? 0x1 : 0x0) & ((v4942 == 1) ? 0x1 : 0x0)) & ((v5101 == 1) ? 0x1 : 0x0))
  t564 = zext<?>(v5132)
  t565 = (extract<31:0>(v5232) & extract<31:0>(v5255))
  t566 = extract<63:56>(v6048)
  t567 = extract<55:48>(v6048)
  t568 = extract<47:40>(v6048)
  t569 = extract<39:32>(v6048)
  t570 = extract<31:24>(v6048)
  t571 = extract<23:16>(v6048)
  t572 = extract<15:8>(v6048)
  t573 = extract<63:56>(v6204)
  t574 = extract<55:48>(v6204)
  t575 = extract<47:40>(v6204)
  t576 = extract<39:32>(v6204)
  t577 = extract<31:24>(v6204)
  t578 = extract<23:16>(v6204)
  t579 = extract<15:8>(v6204)
  t580 = extract<63:56>(v6230)
  t581 = extract<55:48>(v6230)
  t582 = extract<47:40>(v6230)
  t583 = extract<39:32>(v6230)
  t584 = extract<31:24>(v6230)
  t585 = extract<23:16>(v6230)
  t586 = extract<15:8>(v6230)
  t587 = extract<63:56>(v6243)
  t588 = extract<55:48>(v6243)
  t589 = extract<47:40>(v6243)
  t590 = extract<39:32>(v6243)
  t591 = extract<31:24>(v6243)
  t592 = extract<23:16>(v6243)
  t593 = extract<15:8>(v6243)
  t594 = extract<63:56>(v6256)
  t595 = extract<55:48>(v6256)
  t596 = extract<47:40>(v6256)
  t597 = extract<39:32>(v6256)
  t598 = extract<31:24>(v6256)
  t599 = extract<23:16>(v6256)
  t600 = extract<15:8>(v6256)
  t601 = extract<63:56>(v6295)
  t602 = extract<55:48>(v6295)
  t603 = extract<47:40>(v6295)
  t604 = extract<39:32>(v6295)
  t605 = extract<31:24>(v6295)
  t606 = extract<23:16>(v6295)
  t607 = extract<15:8>(v6295)
  t608 = extract<63:56>(v6505)
  t609 = extract<55:48>(v6505)
  t610 = extract<47:40>(v6505)
  t611 = extract<39:32>(v6505)
  t612 = extract<31:24>(v6505)
  t613 = extract<23:16>(v6505)
  t614 = extract<15:8>(v6505)
  t615 = extract<63:56>(v6658)
  t616 = extract<55:48>(v6658)
  t617 = extract<47:40>(v6658)
  t618 = extract<39:32>(v6658)
  t619 = extract<31:24>(v6658)
  t620 = extract<23:16>(v6658)
  t621 = extract<15:8>(v6658)
  t622 = extract<63:56>(v6920)
  t623 = extract<55:48>(v6920)
  t624 = extract<47:40>(v6920)
  t625 = extract<39:32>(v6920)
  t626 = extract<31:24>(v6920)
  t627 = extract<23:16>(v6920)
  t628 = extract<15:8>(v6920)
  t629 = extract<31:0>(v6939)
  t630 = (v6941 - 0x38f761ef)
  t631 = extract<31:0>((v6965 + 0x71eec3de))
  t632 = extract<31:0>((v6965 + v6961))
  t633 = (0x38f761ef | extract<31:0>(v6965))
  t634 = (v6967 - v6973)
  t635 = (v6970 - v6973)
  t636 = (v6994 & 0x38f761f0)
  t637 = (v6983 + 0x1)
  t638 = (v7028 - v7020)
  t639 = (extract<31:0>(v7056) - 0x28b3144e)
  t640 = extract<31:0>(v6981)
  t641 = (v7134 & 0x7fffffff)
  t642 = (v6970 & 0x7fffffff)
  t643 = (v6994 & 0x7fffffff)
  t644 = (v7028 & 0x7fffffff)
  t645 = (v7038 & 0x7fffffff)
  t646 = extract<31:0>(v7186)
  t647 = (v7193 & 0x7fffffff)
  t648 = extract<31:24>(v7196)
  t649 = extract<23:16>(v7196)
  t650 = extract<15:8>(v7196)
  t651 = extract<7:0>(v7196)
  t652 = (0x28b3144e | extract<31:0>(v7186))
  t653 = (v7137 - v7145)
  t654 = extract<31:0>((v7076 + v7236))
  t655 = extract<31:24>((v7076 + v7236))
  t656 = extract<23:16>((v7076 + v7236))
  t657 = extract<15:8>((v7076 + v7236))
  t658 = extract<7:0>((v7076 + v7236))
  t659 = (extract<31:0>(v7186) + v7249)
  t660 = (v7259 & 0x7fffffff)
  t661 = extract<31:24>(v7270)
  t662 = extract<23:16>(v7270)
  t663 = extract<15:8>(v7270)
  t664 = extract<7:0>(v7270)
  t665 = (v7259 - v7213)
  t666 = (0x38f761f0 - v7168)
  t667 = (v7153 - v7145)
  t668 = (v7287 - extract<31:0>(v7345))
  t669 = (v7347 & 0x7fffffff)
  t670 = extract<31:24>(v7358)
  t671 = extract<23:16>(v7358)
  t672 = extract<15:8>(v7358)
  t673 = extract<7:0>(v7358)
  t674 = extract<31:0>((v7348 + v7311))
  t675 = extract<63:56>(v7405)
  t676 = extract<55:48>(v7405)
  t677 = extract<47:40>(v7405)
  t678 = extract<39:32>(v7405)
  t679 = extract<31:24>((v7348 + v7311))
  t680 = extract<23:16>((v7348 + v7311))
  t681 = extract<15:8>((v7348 + v7311))
  t682 = (v7404 & 0x7fffffff)
  t683 = extract<31:24>(v7428)
  t684 = extract<23:16>(v7428)
  t685 = extract<15:8>(v7428)
  t686 = extract<7:0>(v7428)
  t687 = (v7176 - v7168)
  t688 = extract<31:0>(v7465)
  t689 = (v7404 - v7467)
  t690 = (0x7fffffff & v7476)
  t691 = extract<31:0>(v7548)
  t692 = (0x2 | extract<7:0>(v7558))
  t693 = (v7196 - v7270)
  t694 = (v7249 & 0x7fffffff)
  t695 = (extract<31:0>((v7348 + v7311)) & 0x7fffffff)
  t696 = -(v7428)
  t697 = (v7358 - v7270)
  t698 = (v7213 + extract<31:0>(v7345))
  t699 = -(v7678)
  t700 = (v7687 & 0x7fffffff)
  t701 = (v7485 - v7428)
  t702 = ((((0x2 + extract<7:0>(v7558)) + (((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7611 == 1) ? 0x1 : 0x0)) | (((~(v7581) & ~(v7585)) == 1) ? 0x1 : 0x0))) + ((((~(v7651) & ~(v7655)) == 1) ? 0x1 : 0x0) | ((((~(v7305) & ~(v7309)) == 1) ? 0x1 : 0x0) & ((v7636 == 1) ? 0x1 : 0x0)))) - (((((((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0) & ((v7701 == 1) ? 0x1 : 0x0)) | (((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v7558))) + (((((~(v7459) & ~(v7463)) == 1) ? 0x1 : 0x0) & ((v7734 == 1) ? 0x1 : 0x0)) | (((~(v7721) & ~(v7725)) == 1) ? 0x1 : 0x0))))
  t703 = zext<?>(v7809)
  t704 = extract<63:56>(v8025)
  t705 = extract<55:48>(v8025)
  t706 = extract<47:40>(v8025)
  t707 = extract<39:32>(v8025)
  t708 = extract<31:24>(v8025)
  t709 = extract<23:16>(v8025)
  t710 = extract<15:8>(v8025)
  t711 = extract<63:56>(v8087)
  t712 = extract<55:48>(v8087)
  t713 = extract<47:40>(v8087)
  t714 = extract<39:32>(v8087)
  t715 = extract<31:24>(v8087)
  t716 = extract<23:16>(v8087)
  t717 = extract<15:8>(v8087)
  t718 = extract<63:56>(v8248)
  t719 = extract<55:48>(v8248)
  t720 = extract<47:40>(v8248)
  t721 = extract<39:32>(v8248)
  t722 = extract<31:24>(v8248)
  t723 = extract<23:16>(v8248)
  t724 = extract<15:8>(v8248)
  t725 = extract<63:56>(v8543)
  t726 = extract<55:48>(v8543)
  t727 = extract<47:40>(v8543)
  t728 = extract<39:32>(v8543)
  t729 = extract<31:24>(v8543)
  t730 = extract<23:16>(v8543)
  t731 = extract<15:8>(v8543)
  t732 = extract<63:56>(v8556)
  t733 = extract<55:48>(v8556)
  t734 = extract<47:40>(v8556)
  t735 = extract<39:32>(v8556)
  t736 = extract<31:24>(v8556)
  t737 = extract<23:16>(v8556)
  t738 = extract<15:8>(v8556)
  t739 = extract<31:0>(v8783)
  t740 = extract<31:0>(v8775)
  t741 = ((((v4221 == 1) ? 0x1 : 0x0) & v4253) - ((v3753 & ((v3729 == 1) ? 0x1 : 0x0)) + (((v4221 == 1) ? 0x1 : 0x0) & v4253)))
  t742 = (((v3753 & ((v3729 == 1) ? 0x1 : 0x0)) + (((v4221 == 1) ? 0x1 : 0x0) & v4253)) - (((v3753 & ((v3729 == 1) ? 0x1 : 0x0)) + (((v4221 == 1) ? 0x1 : 0x0) & v4253)) - (((((v3637 == 1) ? 0x1 : 0x0) & ((v3729 == 1) ? 0x1 : 0x0)) & ((v3553 == 1) ? 0x1 : 0x0)) & (((v4221 == 1) ? 0x1 : 0x0) & v4253))))
  t743 = (((((v3753 & ((v3729 == 1) ? 0x1 : 0x0)) + (((v4221 == 1) ? 0x1 : 0x0) & v4253)) - (((((v3637 == 1) ? 0x1 : 0x0) & ((v3729 == 1) ? 0x1 : 0x0)) & ((v3553 == 1) ? 0x1 : 0x0)) & (((v4221 == 1) ? 0x1 : 0x0) & v4253))) & 0x1f) | (((((~(v8806) & ~(v8810)) == 1) ? 0x1 : 0x0) - zext<?>(v8827)) << 0x5))
  t744 = zext<?>(v8871)
  t745 = extract<63:56>(v9087)
  t746 = extract<55:48>(v9087)
  t747 = extract<47:40>(v9087)
  t748 = extract<39:32>(v9087)
  t749 = extract<31:24>(v9087)
  t750 = extract<23:16>(v9087)
  t751 = extract<15:8>(v9087)
  t752 = ((((v5027 == 1) ? 0x1 : 0x0) & ((v5101 == 1) ? 0x1 : 0x0)) & ((v4942 == 1) ? 0x1 : 0x0))
  t753 = zext<?>(v9196)
  t754 = extract<63:56>(v9172)
  t755 = extract<55:48>(v9172)
  t756 = extract<47:40>(v9172)
  t757 = extract<39:32>(v9172)
  t758 = extract<31:24>(v9172)
  t759 = extract<23:16>(v9172)
  t760 = extract<15:8>(v9172)
  t761 = extract<63:56>(v10059)
  t762 = extract<55:48>(v10059)
  t763 = extract<47:40>(v10059)
  t764 = extract<39:32>(v10059)
  t765 = extract<31:24>(v10059)
  t766 = extract<23:16>(v10059)
  t767 = extract<15:8>(v10059)
  t768 = extract<63:56>(v10067)
  t769 = extract<55:48>(v10067)
  t770 = extract<47:40>(v10067)
  t771 = extract<39:32>(v10067)
  t772 = extract<31:24>(v10067)
  t773 = extract<23:16>(v10067)
  t774 = extract<15:8>(v10067)
  t775 = extract<63:56>(v10099)
  t776 = extract<55:48>(v10099)
  t777 = extract<47:40>(v10099)
  t778 = extract<39:32>(v10099)
  t779 = extract<31:24>(v10099)
  t780 = extract<23:16>(v10099)
  t781 = extract<15:8>(v10099)
  t782 = extract<63:56>(v10097)
  t783 = extract<55:48>(v10097)
  t784 = extract<47:40>(v10097)
  t785 = extract<39:32>(v10097)
  t786 = extract<31:24>(v10097)
  t787 = extract<23:16>(v10097)
  t788 = extract<15:8>(v10097)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140170653: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14240a71a: mov rbp, rsp
    rbp = v2809;

    // 0x14240a724: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14240a72c: mov rcx, qword ptr [r12 + 0x1b0]
    rcx = v2770;

    // 0x14240a7e6: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14240a7f5: mov rax, rsi
    rax = v3053;

    // 0x14240a7f8: shr rax, 0x22
    rax = t1;

    // 0x14240a7fc: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14240a808: mov r14, rdx
    r14 = v3075;

    // 0x14240a81a: add r14, rax
    r14 = v3077;

    // 0x14240a81d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14240a829: xor rcx, rax
    rcx = t2;

    // 0x14240a82c: imul rcx, rdi
    rcx = t3;

    // 0x14240a83d: mov rax, rsi
    rax = v3053;

    // 0x14240a840: and rax, r8
    rax = t4;

    // 0x14240a846: mov r15, r14
    r15 = v3105;

    // 0x14240a851: add r14, rax
    r14 = v3155;

    // 0x14240a861: lea r8d, [rcx + r14]
    r8 = t5;

    // 0x14240a865: and r8d, eax
    r8 = t6;

    // 0x14240a86f: mov r12, rcx
    r12 = v3133;

    // 0x14240a872: shr r12, 0x1a
    r12 = t7;

    // 0x14240a876: mov rdx, r14
    rdx = v3176;

    // 0x14240a88f: seta r13b
    r13 = t8;

    // 0x14240a893: add r12d, r13d
    r12 = t9;

    // 0x14240a896: lea r11d, [r12 + rdx]
    r11 = t9;

    // 0x14240a89a: mov eax, r11d
    rax = t9;

    // 0x14240a89d: shl r11, 0x1a
    r11 = t10;

    // 0x14240a8a1: or r11, r8
    r11 = t11;

    // 0x14240a8a8: mov rsi, r14
    rsi = v3176;

    // 0x14240a8b9: and eax, r10d
    rax = t12;

    // 0x14240a8bc: shr rcx, 0x34
    rcx = t13;

    // 0x14240a8c0: add ecx, esi
    rcx = t14;

    // 0x14240a8c8: seta r8b
    r8 = t15;

    // 0x14240a8d5: sete al
    rax = t16;

    // 0x14240a8d8: and eax, r13d
    rax = t17;

    // 0x14240a8db: or eax, r8d
    rax = t18;

    // 0x14240a8de: add eax, ecx
    rax = t19;

    // 0x14240a8e0: shl rax, 0x34
    rax = t20;

    // 0x14240a8ee: and r11, rcx
    r11 = t21;

    // 0x14240a8f1: or r11, rax
    r11 = t22;

    // 0x14240a8fe: mov rax, r11
    rax = v3430;

    // 0x14240a901: xor rax, r12
    rax = t23;

    // 0x14240a904: imul rax, r12
    rax = t24;

    // 0x14240a908: mov rcx, rax
    rcx = v3448;

    // 0x14240a90b: shr rcx, 0x3c
    rcx = t25;

    // 0x14240a90f: mov r8, rax
    r8 = v3448;

    // 0x14240a912: shr r8, 0x20
    r8 = t26;

    // 0x14240a916: shr r8, cl
    r8 = t27;

    // 0x14240a919: xor r8, rax
    r8 = t28;

    // 0x14240a926: mov r13, r11
    r13 = v3430;

    // 0x14240a929: xor r13, rax
    r13 = t29;

    // 0x14240a92c: imul r13, rax
    r13 = t30;

    // 0x14240a930: mov rcx, r13
    rcx = v3495;

    // 0x14240a933: shr rcx, 0x3c
    rcx = t31;

    // 0x14240a937: mov r15, r13
    r15 = v3495;

    // 0x14240a93a: shr r15, 0x20
    r15 = t32;

    // 0x14240a93e: shr r15, cl
    r15 = t33;

    // 0x14240a941: imul r8, r12
    r8 = t34;

    // 0x14240a945: xor r15, r13
    r15 = t35;

    // 0x14240a948: imul r15, rax
    r15 = t36;

    // 0x14240a94c: xor r8, r15
    r8 = t37;

    // 0x14240a959: xor rax, r8
    rax = t38;

    // 0x14240a960: sete r13b
    r13 = t39;

    // 0x14240a972: mov r8, r11
    r8 = v3430;

    // 0x14240a975: xor r8, rax
    r8 = t40;

    // 0x14240a978: imul r8, rax
    r8 = t41;

    // 0x14240a97c: mov rcx, r8
    rcx = v3583;

    // 0x14240a97f: shr rcx, 0x3c
    rcx = t42;

    // 0x14240a983: mov r12, r8
    r12 = v3583;

    // 0x14240a986: shr r12, 0x20
    r12 = t43;

    // 0x14240a98a: shr r12, cl
    r12 = t44;

    // 0x14240a98d: xor r12, r8
    r12 = t45;

    // 0x14240a990: imul r12, rax
    r12 = t46;

    // 0x14240a994: xor r12, r15
    r12 = t47;

    // 0x14240a9a1: xor rax, r12
    rax = t48;

    // 0x14240a9a8: sete r12b
    r12 = t49;

    // 0x14240a9ba: xor r11, rax
    r11 = t50;

    // 0x14240a9bd: imul r11, rax
    r11 = t51;

    // 0x14240a9c1: mov rcx, r11
    rcx = v3665;

    // 0x14240a9c4: shr rcx, 0x3c
    rcx = t52;

    // 0x14240a9c8: mov r8, r11
    r8 = v3665;

    // 0x14240a9cb: shr r8, 0x20
    r8 = t53;

    // 0x14240a9cf: shr r8, cl
    r8 = t54;

    // 0x14240a9d2: xor r8, r11
    r8 = t55;

    // 0x14240a9d5: imul r8, rax
    r8 = t56;

    // 0x14240a9d9: xor r8, r15
    r8 = t57;

    // 0x14240a9dc: mov eax, r12d
    rax = t58;

    // 0x14240a9df: and al, r13b
    rax = t59;

    // 0x14240a9ec: xor rcx, r8
    rcx = t60;

    // 0x14240a9f8: sete cl
    rcx = t61;

    // 0x14240aa01: movzx r15d, al
    r15 = t62;

    // 0x14240aa0c: and r15d, ecx
    r15 = t63;

    // 0x14240aa0f: imul rdi, qword ptr [rbp - 0x60]
    rdi = t64;

    // 0x14240aa14: lea r13d, [rdi + r14]
    r13 = t65;

    // 0x14240aa18: and r13d, r10d
    r13 = t66;

    // 0x14240aa1b: mov r8, rdi
    r8 = v3772;

    // 0x14240aa1e: shr r8, 0x1a
    r8 = t67;

    // 0x14240aa27: seta cl
    rcx = t68;

    // 0x14240aa2a: add r8d, ecx
    r8 = t69;

    // 0x14240aa2d: add edx, r8d
    rdx = t69;

    // 0x14240aa30: mov eax, edx
    rax = t69;

    // 0x14240aa32: shl rdx, 0x1a
    rdx = t70;

    // 0x14240aa36: or r13, rdx
    r13 = t71;

    // 0x14240aa39: shr rdi, 0x34
    rdi = t72;

    // 0x14240aa3d: add edi, esi
    rdi = t73;

    // 0x14240aa3f: and eax, r10d
    rax = t74;

    // 0x14240aa47: seta dl
    rdx = t75;

    // 0x14240aa53: sete al
    rax = t76;

    // 0x14240aa56: and eax, ecx
    rax = t77;

    // 0x14240aa58: or eax, edx
    rax = t78;

    // 0x14240aa5a: add eax, edi
    rax = t79;

    // 0x14240aa5c: shl rax, 0x34
    rax = t80;

    // 0x14240aa6a: and r13, rcx
    r13 = t81;

    // 0x14240aa6d: or r13, rax
    r13 = t82;

    // 0x14240aa7a: mov rax, r13
    rax = v3944;

    // 0x14240aa7d: xor rax, rdi
    rax = t83;

    // 0x14240aa80: imul rax, rdi
    rax = t84;

    // 0x14240aa84: mov rcx, rax
    rcx = v3962;

    // 0x14240aa87: shr rcx, 0x3c
    rcx = t85;

    // 0x14240aa8b: mov rdx, rax
    rdx = v3962;

    // 0x14240aa8e: shr rdx, 0x20
    rdx = t86;

    // 0x14240aa92: shr rdx, cl
    rdx = t87;

    // 0x14240aa95: xor rdx, rax
    rdx = t88;

    // 0x14240aaa2: mov r8, r13
    r8 = v3944;

    // 0x14240aaa5: xor r8, rsi
    r8 = t89;

    // 0x14240aaa8: imul r8, rsi
    r8 = t90;

    // 0x14240aaac: mov rcx, r8
    rcx = v4009;

    // 0x14240aaaf: shr rcx, 0x3c
    rcx = t91;

    // 0x14240aab3: mov rax, r8
    rax = v4009;

    // 0x14240aab6: shr rax, 0x20
    rax = t92;

    // 0x14240aaba: shr rax, cl
    rax = t93;

    // 0x14240aabd: imul rdx, rdi
    rdx = t94;

    // 0x14240aac1: xor rax, r8
    rax = t95;

    // 0x14240aac4: imul rax, rsi
    rax = t96;

    // 0x14240aac8: xor rdx, rax
    rdx = t97;

    // 0x14240aad5: xor rcx, rdx
    rcx = t98;

    // 0x14240aadc: sete dil
    rdi = t99;

    // 0x14240aaea: mov rsi, r13
    rsi = v3944;

    // 0x14240aaed: xor rsi, rdx
    rsi = t100;

    // 0x14240aaf0: imul rsi, rdx
    rsi = t101;

    // 0x14240aaf4: mov rcx, rsi
    rcx = v4093;

    // 0x14240aaf7: shr rcx, 0x3c
    rcx = t102;

    // 0x14240aafb: mov r14, rsi
    r14 = v4093;

    // 0x14240aafe: shr r14, 0x20
    r14 = t103;

    // 0x14240ab02: shr r14, cl
    r14 = t104;

    // 0x14240ab05: xor r14, rsi
    r14 = t105;

    // 0x14240ab08: imul r14, rdx
    r14 = t106;

    // 0x14240ab0c: xor r14, rax
    r14 = t107;

    // 0x14240ab19: xor rbx, r14
    rbx = t108;

    // 0x14240ab1c: sete dl
    rdx = t109;

    // 0x14240ab29: xor r13, rsi
    r13 = t110;

    // 0x14240ab2c: imul r13, rsi
    r13 = t111;

    // 0x14240ab30: mov rcx, r13
    rcx = v4160;

    // 0x14240ab33: shr rcx, 0x3c
    rcx = t112;

    // 0x14240ab37: mov r12, r13
    r12 = v4160;

    // 0x14240ab3a: shr r12, 0x20
    r12 = t113;

    // 0x14240ab3e: shr r12, cl
    r12 = t114;

    // 0x14240ab41: xor r12, r13
    r12 = t115;

    // 0x14240ab44: imul r12, rsi
    r12 = t116;

    // 0x14240ab48: xor r12, rax
    r12 = t117;

    // 0x14240ab4b: and dl, dil
    rdx = t118;

    // 0x14240ab58: xor rax, r12
    rax = t119;

    // 0x14240ab64: sete cl
    rcx = t120;

    // 0x14240ab6d: movzx eax, dl
    rax = t121;

    // 0x14240ab76: and eax, ecx
    rax = t122;

    // 0x14240ab78: or eax, r15d
    rax = t123;

    // 0x14240ab7b: mov rcx, rax
    rcx = v4265;

    // 0x14240ab82: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2837;

    // 0x14240ab86: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2917;

    // 0x14240ab9a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2988;

    // 0x14240ab9e: imul rdx, rcx
    rdx = t124;

    // 0x14240aba2: add rax, rdx
    rax = t125;

    // 0x14240aba5: mov r12, qword ptr [rbp - 0x18]
    r12 = v2902;

    // 0x14240abb7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2833;

    // 0x14240abdd: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2831;

    // 0x14240abe7: mov rcx, r11
    rcx = v4366;

    // 0x14240abea: mov rdx, rsi
    rdx = v4285;

    // 0x14240abf0: sub rcx, rax
    rcx = v4378;

    // 0x14240ac00: mov rcx, rdx
    rcx = v4376;

    // 0x14240ac06: add rcx, rax
    rcx = v4406;

    // 0x14240ac0d: add rcx, rsi
    rcx = v4414;

    // 0x14240ac14: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2673;

    // 0x14240ac1b: mov rax, qword ptr [r14 + 0x158]
    rax = v2059;

    // 0x14240ac2c: mov r9, rax
    r9 = v4447;

    // 0x14240ac2f: mov rdx, rax
    rdx = v4447;

    // 0x14240ac32: xor r9, rsi
    r9 = t126;

    // 0x14240ac35: imul r9, rsi
    r9 = t127;

    // 0x14240ac39: mov rcx, r9
    rcx = v4462;

    // 0x14240ac3c: shr rcx, 0x3c
    rcx = t128;

    // 0x14240ac40: mov rax, r9
    rax = v4462;

    // 0x14240ac43: shr rax, 0x20
    rax = t129;

    // 0x14240ac47: shr rax, cl
    rax = t130;

    // 0x14240ac54: mov r15, rdx
    r15 = v4453;

    // 0x14240ac57: xor r15, r10
    r15 = t131;

    // 0x14240ac5a: imul r15, r10
    r15 = t132;

    // 0x14240ac5e: mov rcx, r15
    rcx = v4502;

    // 0x14240ac61: shr rcx, 0x3c
    rcx = t133;

    // 0x14240ac65: mov rdi, r15
    rdi = v4502;

    // 0x14240ac68: shr rdi, 0x20
    rdi = t134;

    // 0x14240ac6c: shr rdi, cl
    rdi = t135;

    // 0x14240ac6f: xor rax, r9
    rax = t136;

    // 0x14240ac72: imul rax, rsi
    rax = t137;

    // 0x14240ac76: xor rdi, r15
    rdi = t138;

    // 0x14240ac79: imul rdi, r10
    rdi = t139;

    // 0x14240ac7d: xor rax, rdi
    rax = t140;

    // 0x14240ac8a: xor rsi, rax
    rsi = t141;

    // 0x14240ac97: mov r15, rdx
    r15 = v4453;

    // 0x14240ac9e: mov r9, rdx
    r9 = v4453;

    // 0x14240aca1: xor r9, rax
    r9 = t142;

    // 0x14240aca4: imul r9, rax
    r9 = t143;

    // 0x14240aca8: mov rcx, r9
    rcx = v4593;

    // 0x14240acab: shr rcx, 0x3c
    rcx = t144;

    // 0x14240acaf: mov r10, r9
    r10 = v4593;

    // 0x14240acb2: shr r10, 0x20
    r10 = t145;

    // 0x14240acb6: shr r10, cl
    r10 = t146;

    // 0x14240acb9: xor r10, r9
    r10 = t147;

    // 0x14240acbc: imul r10, rax
    r10 = t148;

    // 0x14240acc0: xor r10, rdi
    r10 = t149;

    // 0x14240acd4: xor rax, r10
    rax = t150;

    // 0x14240ace6: or rax, rsi
    rax = t151;

    // 0x14240ace9: sete al
    rax = t152;

    // 0x14240acf6: mov r9, r15
    r9 = v4571;

    // 0x14240acf9: xor r9, rsi
    r9 = t153;

    // 0x14240acfc: imul r9, rsi
    r9 = t154;

    // 0x14240ad00: mov rcx, r9
    rcx = v4698;

    // 0x14240ad03: shr rcx, 0x3c
    rcx = t155;

    // 0x14240ad07: mov r10, r9
    r10 = v4698;

    // 0x14240ad0a: shr r10, 0x20
    r10 = t156;

    // 0x14240ad0e: shr r10, cl
    r10 = t157;

    // 0x14240ad11: xor r10, r9
    r10 = t158;

    // 0x14240ad14: imul r10, rsi
    r10 = t159;

    // 0x14240ad1d: xor r10, rdi
    r10 = t160;

    // 0x14240ad32: sete sil
    rsi = t161;

    // 0x14240ad3f: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x14240ad4d: mov r12, rax
    r12 = v4788;

    // 0x14240ad50: mov rsi, rax
    rsi = v4788;

    // 0x14240ad53: xor r12, r15
    r12 = t162;

    // 0x14240ad56: imul r12, r15
    r12 = t163;

    // 0x14240ad5a: mov rcx, r12
    rcx = v4803;

    // 0x14240ad5d: shr rcx, 0x3c
    rcx = t164;

    // 0x14240ad61: mov rax, r12
    rax = v4803;

    // 0x14240ad64: shr rax, 0x20
    rax = t165;

    // 0x14240ad68: shr rax, cl
    rax = t166;

    // 0x14240ad75: mov r9, rsi
    r9 = v4794;

    // 0x14240ad78: xor r9, r10
    r9 = t167;

    // 0x14240ad7b: imul r9, r10
    r9 = t168;

    // 0x14240ad7f: mov rcx, r9
    rcx = v4843;

    // 0x14240ad82: shr rcx, 0x3c
    rcx = t169;

    // 0x14240ad86: mov r13, r9
    r13 = v4843;

    // 0x14240ad89: shr r13, 0x20
    r13 = t170;

    // 0x14240ad8d: shr r13, cl
    r13 = t171;

    // 0x14240ad90: xor rax, r12
    rax = t172;

    // 0x14240ad93: imul rax, r15
    rax = t173;

    // 0x14240ad97: xor r13, r9
    r13 = t174;

    // 0x14240ad9a: imul r13, r10
    r13 = t175;

    // 0x14240ad9e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2833;

    // 0x14240adae: mov r14, r8
    r14 = v4360;

    // 0x14240adb8: xor rax, r13
    rax = t176;

    // 0x14240adc8: sete r8b
    r8 = t177;

    // 0x14240adda: mov r9, rsi
    r9 = v4794;

    // 0x14240ade4: xor r9, rax
    r9 = t178;

    // 0x14240ade7: imul r9, rax
    r9 = t179;

    // 0x14240adeb: mov rcx, r9
    rcx = v4972;

    // 0x14240adee: shr rcx, 0x3c
    rcx = t180;

    // 0x14240adf2: mov r10, r9
    r10 = v4972;

    // 0x14240adf5: shr r10, 0x20
    r10 = t181;

    // 0x14240adf9: shr r10, cl
    r10 = t182;

    // 0x14240adfc: xor r10, r9
    r10 = t183;

    // 0x14240adff: imul r10, rax
    r10 = t184;

    // 0x14240ae03: xor r10, r13
    r10 = t185;

    // 0x14240ae13: sete dl
    rdx = t186;

    // 0x14240ae23: mov r9, rsi
    r9 = v4794;

    // 0x14240ae26: xor r9, rax
    r9 = t187;

    // 0x14240ae29: imul r9, rax
    r9 = t188;

    // 0x14240ae2d: mov rcx, r9
    rcx = v5046;

    // 0x14240ae30: shr rcx, 0x3c
    rcx = t189;

    // 0x14240ae34: mov r10, r9
    r10 = v5046;

    // 0x14240ae37: shr r10, 0x20
    r10 = t190;

    // 0x14240ae3b: shr r10, cl
    r10 = t191;

    // 0x14240ae3e: xor r10, r9
    r10 = t192;

    // 0x14240ae41: imul r10, rax
    r10 = t193;

    // 0x14240ae45: xor r10, r13
    r10 = t194;

    // 0x14240ae55: sete cl
    rcx = t195;

    // 0x14240ae5b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3724;

    // 0x14240ae5f: or rsi, qword ptr [rbp - 0x30]
    rsi = t196;

    // 0x14240ae63: and dl, r8b
    rdx = t197;

    // 0x14240ae66: and dl, cl
    rdx = t198;

    // 0x14240ae68: movzx eax, dl
    rax = t199;

    // 0x14240ae7d: mov rdx, rax
    rdx = v5136;

    // 0x14240ae80: or rdx, rcx
    rdx = v5154;

    // 0x14240ae95: or rdx, rax
    rdx = v5187;

    // 0x14240ae9e: or rsi, qword ptr [rbp - 0x40]
    rsi = t200;

    // 0x14240aea2: setne al
    rax = t201;

    // 0x14240aea5: or rbx, qword ptr [rbp - 0x38]
    rbx = t202;

    // 0x14240aeab: or rbx, qword ptr [rbp - 0x70]
    rbx = t203;

    // 0x14240aeaf: setne cl
    rcx = t204;

    // 0x14240aeb2: and eax, ecx
    rax = t205;

    // 0x14240aeb4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2872;

    // 0x14240aeb8: or rcx, qword ptr [rbp - 0x10]
    rcx = v5265;

    // 0x14240aebc: or rcx, rdx
    rcx = v5267;

    // 0x14240aebf: or rcx, rax
    rcx = t206;

    // 0x14240aecc: imul rax, rcx
    rax = t207;

    // 0x14240aeda: add rcx, rax
    rcx = t208;

    // 0x14240aedd: mov r15, rcx
    r15 = v5296;

    // 0x14240aeea: mov r14, rdi
    r14 = v4894;

    // 0x14240aef0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2959;

    // 0x14240af21: mov r12, qword ptr [rbp - 0x28]
    r12 = v4265;

    // 0x14240af25: imul rcx, r12
    rcx = t209;

    // 0x14240af29: add r8, rcx
    r8 = t210;

    // 0x14240af2c: mov r10, qword ptr [rbp - 0x18]
    r10 = v2902;

    // 0x14240af37: sub r11, r8
    r11 = v5384;

    // 0x14240af47: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2831;

    // 0x14240af51: add rdx, r8
    rdx = v5412;

    // 0x14240af54: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4360;

    // 0x14240af5f: add rdx, rax
    rdx = v5420;

    // 0x14240af76: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x14240af7d: mov rsi, qword ptr [rdi + 0xa8]
    rsi = v2315;

    // 0x14240af8b: mov rcx, r11
    rcx = v5466;

    // 0x14240afbe: imul r8, r12
    r8 = t211;

    // 0x14240afc2: add rcx, r8
    rcx = t212;

    // 0x14240afcb: mov r8, qword ptr [rbp - 0x110]
    r8 = v3053;

    // 0x14240afd2: sub r11, r8
    r11 = t213;

    // 0x14240afd9: mov r12, rdx
    r12 = v5537;

    // 0x14240afe0: mov rdx, r8
    rdx = v5544;

    // 0x14240afe3: sub rdx, rsi
    rdx = t214;

    // 0x14240afe6: sub rdx, rax
    rdx = t215;

    // 0x14240afe9: add rdx, r11
    rdx = v5581;

    // 0x14240aff0: mov r11, r10
    r11 = v5378;

    // 0x14240aff3: sub rdx, rcx
    rdx = v5589;

    // 0x14240b000: add r8, rdx
    r8 = t216;

    // 0x14240b006: add rax, rcx
    rax = v5621;

    // 0x14240b00d: add rax, r8
    rax = v5629;

    // 0x14240b041: mov rcx, qword ptr [rdi + 0x198]
    rcx = v2729;

    // 0x14240b048: mov r10, qword ptr [rbp - 0x100]
    r10 = v3075;

    // 0x14240b04f: mov rdx, r10
    rdx = v5698;

    // 0x14240b059: add rdx, rcx
    rdx = v5696;

    // 0x14240b067: mov rcx, rdx
    rcx = v5714;

    // 0x14240b070: sub rcx, r8
    rcx = v5747;

    // 0x14240b083: add rax, r8
    rax = v5773;

    // 0x14240b093: mov rsi, rcx
    rsi = v5791;

    // 0x14240b0a4: mov r9, r10
    r9 = v5698;

    // 0x14240b0a7: xor r9, r8
    r9 = v5805;

    // 0x14240b0ae: mov rcx, r9
    rcx = v5816;

    // 0x14240b0b5: mov rax, r9
    rax = v5816;

    // 0x14240b0bf: add rsi, rdx
    rsi = v5799;

    // 0x14240b0da: mov r8, r10
    r8 = v5698;

    // 0x14240b0dd: mov rbx, r10
    rbx = v5698;

    // 0x14240b0e0: xor r8, rdx
    r8 = v5875;

    // 0x14240b0e7: mov rcx, r8
    rcx = v5888;

    // 0x14240b0ee: mov r9, r8
    r9 = v5888;

    // 0x14240b0f5: shr r9, cl
    r9 = v5903;

    // 0x14240b0fb: mov r11, r9
    r11 = v5917;

    // 0x14240b108: xor r10, r9
    r10 = v5926;

    // 0x14240b10f: mov rcx, r10
    rcx = v5935;

    // 0x14240b116: mov r8, r10
    r8 = v5935;

    // 0x14240b138: mov r9, rbx
    r9 = v5879;

    // 0x14240b13b: mov r12, rbx
    r12 = v5879;

    // 0x14240b13e: xor r9, rdx
    r9 = v5986;

    // 0x14240b145: mov rcx, r9
    rcx = v5999;

    // 0x14240b14c: mov r10, r9
    r10 = v5999;

    // 0x14240b16a: imul r15, qword ptr [rdi + 0x120]
    r15 = t217;

    // 0x14240b1b2: mov r9, r12
    r9 = v5990;

    // 0x14240b1b5: xor r9, r8
    r9 = v6123;

    // 0x14240b1bc: mov rcx, r9
    rcx = v6134;

    // 0x14240b1c3: mov r10, r9
    r10 = v6134;

    // 0x14240b1e4: mov r15, qword ptr [rdi]
    r15 = v2710;

    // 0x14240b1ee: mov rcx, qword ptr [rdi + 0x30]
    rcx = v2050;

    // 0x14240b204: mov rcx, qword ptr [rdi + 0xe8]
    rcx = v2051;

    // 0x14240b20f: mov rcx, qword ptr [rdi + 0xf8]
    rcx = v2053;

    // 0x14240b21d: mov rcx, qword ptr [rdi + 0x150]
    rcx = v2403;

    // 0x14240b247: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x14240b26e: mov rax, qword ptr [rdi + 0x1a0]
    rax = v2742;

    // 0x14240b286: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4426;

    // 0x14240b2aa: mov r8, qword ptr [rbp - 0x18]
    r8 = v2902;

    // 0x14240b2bf: sub rax, rdx
    rax = v6412;

    // 0x14240b2c6: add rax, rdx
    rax = v6386;

    // 0x14240b2c9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4265;

    // 0x14240b2de: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4453;

    // 0x14240b2e2: xor rsi, rdx
    rsi = t218;

    // 0x14240b2e5: imul rsi, rdx
    rsi = t219;

    // 0x14240b2e9: mov rcx, rsi
    rcx = v6465;

    // 0x14240b2ec: shr rcx, 0x3c
    rcx = t220;

    // 0x14240b2f0: mov r10, rsi
    r10 = v6465;

    // 0x14240b2f3: shr r10, 0x20
    r10 = t221;

    // 0x14240b2f7: shr r10, cl
    r10 = t222;

    // 0x14240b2fa: xor r10, rsi
    r10 = t223;

    // 0x14240b2fd: imul r10, rdx
    r10 = t224;

    // 0x14240b301: xor r10, qword ptr [rbp - 0xa8]
    r10 = t225;

    // 0x14240b319: sub r8, rax
    r8 = v6523;

    // 0x14240b320: mov rcx, r10
    rcx = v6505;

    // 0x14240b323: sub rcx, rax
    rcx = v6537;

    // 0x14240b326: sub rcx, r8
    rcx = v6539;

    // 0x14240b333: add r11, rcx
    r11 = t226;

    // 0x14240b34d: sub rdi, rcx
    rdi = v6573;

    // 0x14240b358: add rcx, rdi
    rcx = v6583;

    // 0x14240b365: sub r10, rcx
    r10 = v6595;

    // 0x14240b372: mov r12, qword ptr [rbp - 0x88]
    r12 = v4794;

    // 0x14240b379: mov rbx, r12
    rbx = v6607;

    // 0x14240b37c: xor rbx, r9
    rbx = t227;

    // 0x14240b37f: imul rbx, r9
    rbx = t228;

    // 0x14240b383: mov rcx, rbx
    rcx = v6618;

    // 0x14240b386: shr rcx, 0x3c
    rcx = t229;

    // 0x14240b38a: mov r14, rbx
    r14 = v6618;

    // 0x14240b38d: shr r14, 0x20
    r14 = t230;

    // 0x14240b391: shr r14, cl
    r14 = t231;

    // 0x14240b394: xor r14, rbx
    r14 = t232;

    // 0x14240b397: imul r14, r9
    r14 = t233;

    // 0x14240b39b: xor r14, r13
    r14 = t234;

    // 0x14240b3a5: mov rcx, r14
    rcx = v6658;

    // 0x14240b3a8: sub rcx, rax
    rcx = v6676;

    // 0x14240b3ab: sub rcx, r8
    rcx = v6678;

    // 0x14240b3ae: sub rcx, r11
    rcx = v6686;

    // 0x14240b3b9: sub rcx, rdi
    rcx = v6694;

    // 0x14240b3bc: sub rcx, r10
    rcx = v6706;

    // 0x14240b3c9: add rsi, rcx
    rsi = t235;

    // 0x14240b3cc: add rax, r15
    rax = v6191;

    // 0x14240b3cf: add rax, rdx
    rax = v6732;

    // 0x14240b3d2: add rax, rdi
    rax = v6740;

    // 0x14240b3d5: add rax, r10
    rax = v6748;

    // 0x14240b3ea: add rcx, rsi
    rcx = v6766;

    // 0x14240b3fb: imul r10, r12
    r10 = t236;

    // 0x14240b3ff: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2833;

    // 0x14240b40b: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6351;

    // 0x14240b412: mov r8, rsi
    r8 = v6822;

    // 0x14240b418: sub r12, r8
    r12 = v6607;

    // 0x14240b41b: mov rax, r12
    rax = v6833;

    // 0x14240b423: add r8, rax
    r8 = v6843;

    // 0x14240b42e: mov rdx, rsi
    rdx = v6822;

    // 0x14240b434: sub rdx, r8
    rdx = v6874;

    // 0x14240b43c: add r8, rdx
    r8 = v6889;

    // 0x14240b446: add rdx, rax
    rdx = v6843;

    // 0x14240b449: sub r12, rdx
    r12 = v6833;

    // 0x14240b450: mov r11, qword ptr [rbp - 0x40]
    r11 = v6295;

    // 0x14240b454: mov eax, r11d
    rax = t237;

    // 0x14240b457: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6334;

    // 0x14240b45e: sub eax, edx
    rax = t238;

    // 0x14240b460: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5537;

    // 0x14240b46a: mov r9, rdx
    r9 = v6944;

    // 0x14240b46d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3113;

    // 0x14240b471: lea r15d, [rdx + rcx*2]
    r15 = t239;

    // 0x14240b475: lea esi, [rdx + rcx]
    rsi = t240;

    // 0x14240b478: or ecx, edx
    rcx = t241;

    // 0x14240b47a: mov r13, rdx
    r13 = v6965;

    // 0x14240b47d: sub r15d, ecx
    r15 = t242;

    // 0x14240b480: mov edx, esi
    rdx = t240;

    // 0x14240b482: sub esi, ecx
    rsi = t243;

    // 0x14240b489: mov ebx, esi
    rbx = t243;

    // 0x14240b48b: and esi, eax
    rsi = t244;

    // 0x14240b48d: inc r15d
    r15 = t245;

    // 0x14240b490: mov r14d, r15d
    r14 = t245;

    // 0x14240b493: sub r15d, esi
    r15 = t246;

    // 0x14240b496: mov rcx, r9
    rcx = v6963;

    // 0x14240b49d: shr r11, 0x1f
    r11 = t247;

    // 0x14240b4a1: sub r11d, ecx
    r11 = t248;

    // 0x14240b4ab: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6436;

    // 0x14240b4ba: sub r10, r8
    r10 = v6799;

    // 0x14240b4bd: sub r10, rcx
    r10 = v7101;

    // 0x14240b4d1: mov esi, r13d
    rsi = t249;

    // 0x14240b4d4: and esi, edi
    rsi = t250;

    // 0x14240b4d6: and edx, edi
    rdx = t251;

    // 0x14240b4d8: and ebx, edi
    rbx = t252;

    // 0x14240b4dc: and r14d, edi
    r14 = t253;

    // 0x14240b4df: and r15d, edi
    r15 = t254;

    // 0x14240b4e2: mov rcx, r13
    rcx = v6981;

    // 0x14240b4e5: shr rcx, 0x1f
    rcx = t255;

    // 0x14240b4e9: mov r8d, ecx
    r8 = t256;

    // 0x14240b4ec: and r8d, edi
    r8 = t257;

    // 0x14240b4f9: or r8d, ecx
    r8 = t258;

    // 0x14240b501: seta r10b
    r10 = t259;

    // 0x14240b50c: lea esi, [r11 + r10]
    rsi = t260;

    // 0x14240b516: add ecx, esi
    rcx = t261;

    // 0x14240b518: mov esi, ecx
    rsi = t261;

    // 0x14240b51a: and esi, edi
    rsi = t262;

    // 0x14240b51c: mov r12d, esi
    r12 = t262;

    // 0x14240b525: sub ecx, r8d
    rcx = t263;

    // 0x14240b52e: seta r10b
    r10 = t264;

    // 0x14240b540: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5434;

    // 0x14240b552: seta sil
    rsi = t265;

    // 0x14240b556: sub ecx, esi
    rcx = t266;

    // 0x14240b558: mov edx, ecx
    rdx = t266;

    // 0x14240b55a: and edx, edi
    rdx = t267;

    // 0x14240b56f: lea eax, [rcx + r10]
    rax = t268;

    // 0x14240b57a: add eax, edx
    rax = t268;

    // 0x14240b57c: mov ebx, eax
    rbx = t268;

    // 0x14240b57e: and ebx, edi
    rbx = t269;

    // 0x14240b58d: seta bl
    rbx = t270;

    // 0x14240b590: add ecx, ebx
    rcx = t271;

    // 0x14240b592: sub eax, ecx
    rax = t272;

    // 0x14240b594: and edi, eax
    rdi = t273;

    // 0x14240b596: shl rax, 0x1f
    rax = t274;

    // 0x14240b59a: or r15, rax
    r15 = t275;

    // 0x14240b59d: mov r11, r9
    r11 = v6963;

    // 0x14240b5ae: mov rax, qword ptr [rbp - 0x40]
    rax = v6295;

    // 0x14240b5b2: shr rax, 0x3e
    rax = t276;

    // 0x14240b5b6: sub al, r11b
    rax = t277;

    // 0x14240b5b9: mul r14b
    rax = t278;

    // 0x14240b5bc: add al, r11b
    rax = t279;

    // 0x14240b5bf: mov r14, r13
    r14 = v6981;

    // 0x14240b5c2: shr r14, 0x3e
    r14 = t280;

    // 0x14240b5c6: mov r9d, eax
    r9 = t281;

    // 0x14240b5c9: or r9b, r14b
    r9 = t282;

    // 0x14240b5d7: seta r9b
    r9 = t283;

    // 0x14240b5e5: mov r13, qword ptr [rbp - 0x98]
    r13 = v5641;

    // 0x14240b5ec: mov r11, qword ptr [rbp - 0x90]
    r11 = v5845;

    // 0x14240b601: sete r12b
    r12 = t284;

    // 0x14240b605: mov r11, qword ptr [rbp - 0x130]
    r11 = v7236;

    // 0x14240b60c: and r11b, r12b
    r11 = t285;

    // 0x14240b60f: or r11b, r9b
    r11 = t286;

    // 0x14240b61c: sete r9b
    r9 = t287;

    // 0x14240b620: and r10b, r9b
    r10 = t288;

    // 0x14240b623: mov r12d, dword ptr [rbp - 0xc8]
    r12 = t269;

    // 0x14240b62d: seta dl
    rdx = t289;

    // 0x14240b630: or dl, r10b
    rdx = t290;

    // 0x14240b633: mov r9d, dword ptr [rbp - 0xc4]
    r9 = t262;

    // 0x14240b641: seta r9b
    r9 = t291;

    // 0x14240b645: add r8d, esi
    r8 = t292;

    // 0x14240b648: neg r8d
    r8 = t293;

    // 0x14240b652: sete r8b
    r8 = t294;

    // 0x14240b656: and sil, r8b
    rsi = t295;

    // 0x14240b659: or sil, r9b
    rsi = t296;

    // 0x14240b65f: seta dil
    rdi = t297;

    // 0x14240b665: sete cl
    rcx = t298;

    // 0x14240b668: and bl, cl
    rbx = t299;

    // 0x14240b66a: or bl, dil
    rbx = t300;

    // 0x14240b66d: add sil, byte ptr [rbp - 1]
    rsi = t301;

    // 0x14240b671: add sil, bl
    rsi = t302;

    // 0x14240b674: add al, r14b
    rax = t303;

    // 0x14240b677: add al, r11b
    rax = t304;

    // 0x14240b67a: add al, dl
    rax = t305;

    // 0x14240b67c: sub al, sil
    rax = t306;

    // 0x14240b689: and rcx, r15
    rcx = t307;

    // 0x14240b68c: movzx eax, al
    rax = t308;

    // 0x14240b68f: shl rax, 0x3e
    rax = t309;

    // 0x14240b693: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6893;

    // 0x14240b69a: sub rcx, rdx
    rcx = v7802;

    // 0x14240b69d: add rcx, rax
    rcx = t310;

    // 0x14240b6a0: mov rax, qword ptr [rbp - 0x140]
    rax = v7086;

    // 0x14240b6a7: sub rcx, rax
    rcx = v7830;

    // 0x14240b6aa: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7117;

    // 0x14240b6b1: add rax, rsi
    rax = v7848;

    // 0x14240b6b4: sub rcx, rsi
    rcx = v7840;

    // 0x14240b6b7: add rdx, rax
    rdx = v7850;

    // 0x14240b6ba: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6920;

    // 0x14240b6be: sub rsi, rax
    rsi = v7874;

    // 0x14240b6c9: add rdx, rcx
    rdx = v7884;

    // 0x14240b6cc: sub rsi, rcx
    rsi = v7876;

    // 0x14240b6d7: add rsi, rdx
    rsi = v7888;

    // 0x14240b6de: mov rax, qword ptr [rbp - 0x68]
    rax = v2833;

    // 0x14240b6e4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2872;

    // 0x14240b6ea: mov rsi, qword ptr [rbp - 0x150]
    rsi = v6204;

    // 0x14240b6f1: mov rdi, qword ptr [rbp - 0x148]
    rdi = v6243;

    // 0x14240b6f8: sub rsi, rdi
    rsi = t311;

    // 0x14240b6ff: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6368;

    // 0x14240b70d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6436;

    // 0x14240b711: or rcx, qword ptr [rbp - 0x10]
    rcx = v4770;

    // 0x14240b719: mov rax, qword ptr [rbp - 0x50]
    rax = v5200;

    // 0x14240b71d: or rax, rcx
    rax = v7976;

    // 0x14240b724: or rax, r8
    rax = v7956;

    // 0x14240b72b: add rax, rdi
    rax = v7942;

    // 0x14240b743: or rcx, qword ptr [rbp - 0x30]
    rcx = v8057;

    // 0x14240b751: imul r8, rcx
    r8 = v8071;

    // 0x14240b762: imul rax, qword ptr [rbp - 0x60]
    rax = v3113;

    // 0x14240b76b: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6351;

    // 0x14240b772: mov rcx, rsi
    rcx = v8102;

    // 0x14240b775: mov rdi, qword ptr [rbp - 0x158]
    rdi = v6217;

    // 0x14240b77c: or rcx, rdi
    rcx = v8106;

    // 0x14240b77f: lea r8, [rsi + rdi]
    r8 = v8106;

    // 0x14240b783: mov r9, r8
    r9 = v8115;

    // 0x14240b789: mov r10, rdi
    r10 = v8106;

    // 0x14240b79c: mov r11, rdi
    r11 = v8106;

    // 0x14240b7a3: mov rcx, rsi
    rcx = v8102;

    // 0x14240b7c1: or rcx, r8
    rcx = v8188;

    // 0x14240b7d2: mov r9, qword ptr [rbp - 0x48]
    r9 = v6230;

    // 0x14240b7d6: sub r9, rcx
    r9 = v8246;

    // 0x14240b7f0: mov r10, rsi
    r10 = v8102;

    // 0x14240b802: mov r11, rdi
    r11 = v8106;

    // 0x14240b836: or r8, rax
    r8 = v8408;

    // 0x14240b86b: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x14240b872: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6778;

    // 0x14240b87a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7908;

    // 0x14240b882: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8025;

    // 0x14240b88d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8087;

    // 0x14240b8cc: sub r8, rcx
    r8 = v8651;

    // 0x14240b8cf: sub r8, r9
    r8 = v8665;

    // 0x14240b8d2: add r8, rsi
    r8 = v8658;

    // 0x14240b8d9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8248;

    // 0x14240b8dd: sub rcx, r9
    rcx = v8691;

    // 0x14240b8e0: mov r9, qword ptr [rbp - 0x20]
    r9 = v6394;

    // 0x14240b8e8: add rax, r8
    rax = v8703;

    // 0x14240b8eb: sub rcx, r8
    rcx = v8693;

    // 0x14240b8f3: add rcx, rax
    rcx = v8707;

    // 0x14240b8f6: mov rdi, rcx
    rdi = v8727;

    // 0x14240b8f9: mov esi, dword ptr [rbp - 0xd8]
    rsi = t312;

    // 0x14240b8ff: and sil, byte ptr [rbp - 0xdc]
    rsi = t313;

    // 0x14240b906: mov edx, dword ptr [rbp - 0xe4]
    rdx = t62;

    // 0x14240b90c: mov ecx, dword ptr [rbp - 0xe0]
    rcx = t314;

    // 0x14240b912: and dl, cl
    rdx = t315;

    // 0x14240b914: mov al, byte ptr [rbp - 6]
    rax = t316;

    // 0x14240b917: and al, cl
    rax = t317;

    // 0x14240b919: and al, byte ptr [rbp - 7]
    rax = t318;

    // 0x14240b91c: add dl, sil
    rdx = t319;

    // 0x14240b91f: and al, sil
    rax = t320;

    // 0x14240b922: mov ecx, eax
    rcx = t321;

    // 0x14240b924: mov eax, edx
    rax = t322;

    // 0x14240b926: sub al, cl
    rax = t323;

    // 0x14240b92b: seta cl
    rcx = t324;

    // 0x14240b937: sbb cl, 0
    rcx = t325;

    // 0x14240b93a: shl cl, 5
    rcx = t326;

    // 0x14240b93d: and al, 0x1f
    rax = t327;

    // 0x14240b93f: or al, cl
    rax = t328;

    // 0x14240b941: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3176;

    // 0x14240b94f: movzx eax, al
    rax = t329;

    // 0x14240b952: or rax, rcx
    rax = v8873;

    // 0x14240b95f: imul rcx, rax
    rcx = t330;

    // 0x14240b963: mov rdx, rax
    rdx = v8875;

    // 0x14240b966: mov r8, qword ptr [rbp - 0x100]
    r8 = v3075;

    // 0x14240b96d: sub rdx, r8
    rdx = v8888;

    // 0x14240b978: sub rcx, rax
    rcx = v8884;

    // 0x14240b97b: mov r11, qword ptr [rbp - 0x28]
    r11 = v6436;

    // 0x14240b983: add rax, rcx
    rax = v8916;

    // 0x14240b986: add rcx, rdx
    rcx = v8900;

    // 0x14240b997: sub rdx, rcx
    rdx = v8938;

    // 0x14240b99d: mov rsi, rcx
    rsi = v8950;

    // 0x14240b9a0: sub rsi, r8
    rsi = v8958;

    // 0x14240b9a3: add rsi, qword ptr [rbp - 0x1a0]
    rsi = v5714;

    // 0x14240b9aa: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4770;

    // 0x14240b9b2: add rax, rdx
    rax = v8978;

    // 0x14240b9b5: sub rsi, rdx
    rsi = v8968;

    // 0x14240b9b8: sub rcx, rdx
    rcx = v8950;

    // 0x14240b9bb: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5187;

    // 0x14240b9c6: add rax, rsi
    rax = v9008;

    // 0x14240b9c9: sub rcx, rsi
    rcx = v8998;

    // 0x14240b9da: add rdx, rcx
    rdx = v9020;

    // 0x14240b9dd: mov r12, qword ptr [rbp - 0x118]
    r12 = v5154;

    // 0x14240b9e8: add rax, rcx
    rax = v9044;

    // 0x14240b9eb: sub rdx, rcx
    rdx = v9034;

    // 0x14240b9f3: add rdx, rax
    rdx = v9048;

    // 0x14240b9fd: mov rax, qword ptr [rbp - 0x178]
    rax = v6048;

    // 0x14240ba0b: mov rax, rbx
    rax = v8976;

    // 0x14240ba0e: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6256;

    // 0x14240ba27: add rcx, rsi
    rcx = v9102;

    // 0x14240ba2a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3053;

    // 0x14240ba31: sub rdx, rsi
    rdx = t331;

    // 0x14240ba42: add rdx, r8
    rdx = v9124;

    // 0x14240ba49: add rcx, rdx
    rcx = v9114;

    // 0x14240ba4c: sub r8, rdx
    r8 = v9134;

    // 0x14240ba4f: mov r14, qword ptr [rbp - 0x120]
    r14 = v5169;

    // 0x14240ba5a: add r8, rcx
    r8 = v9150;

    // 0x14240ba5d: mov al, byte ptr [rbp - 4]
    rax = t332;

    // 0x14240ba60: and al, byte ptr [rbp - 3]
    rax = t333;

    // 0x14240ba63: and al, byte ptr [rbp - 5]
    rax = t334;

    // 0x14240ba66: movzx ecx, al
    rcx = t335;

    // 0x14240ba6f: mov r10, qword ptr [rbp - 0x170]
    r10 = v6269;

    // 0x14240ba76: mov rax, r10
    rax = v9207;

    // 0x14240ba98: mov rdi, qword ptr [rbp - 0x180]
    rdi = v6282;

    // 0x14240baa7: add r9, rdx
    r9 = v9224;

    // 0x14240baaa: add r9, rsi
    r9 = v9217;

    // 0x14240baad: add rax, r10
    rax = v9207;

    // 0x14240bac8: mov r8, qword ptr [rbp - 0x80]
    r8 = v7976;

    // 0x14240bacc: or r8, qword ptr [rbp - 0x98]
    r8 = v7956;

    // 0x14240bad3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6295;

    // 0x14240bad7: mov rdi, rdx
    rdi = v9312;

    // 0x14240bada: mov rax, qword ptr [rbp - 0xf8]
    rax = v6334;

    // 0x14240bae1: sub rdx, rax
    rdx = t336;

    // 0x14240bae9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7332;

    // 0x14240baf0: sub rax, rsi
    rax = v9316;

    // 0x14240baf3: add rdx, rax
    rdx = v9332;

    // 0x14240baf6: sub rdi, rsi
    rdi = v9314;

    // 0x14240bb01: sub rdx, r8
    rdx = v9340;

    // 0x14240bb04: sub rdi, r8
    rdi = v9348;

    // 0x14240bb0b: add rax, rdx
    rax = v9378;

    // 0x14240bb0e: sub rdi, rdx
    rdi = v9370;

    // 0x14240bb15: add rdi, rax
    rdi = v9382;

    // 0x14240bb18: mov r14, qword ptr [rbp - 0x190]
    r14 = v6308;

    // 0x14240bb1f: mov rax, r14
    rax = v9410;

    // 0x14240bb41: mov r9, qword ptr [rbp - 0x198]
    r9 = v6321;

    // 0x14240bb50: add r8, rdx
    r8 = v9427;

    // 0x14240bb53: add r8, rsi
    r8 = v9420;

    // 0x14240bb56: add rax, r14
    rax = v9410;

    // 0x14240bb7b: add rax, qword ptr [rbp - 0x188]
    rax = t337;

    // 0x14240bb8c: mov r8, qword ptr [rbp - 0x168]
    r8 = v6191;

    // 0x14240bb9a: mov rdx, r8
    rdx = v9518;

    // 0x14240bb9d: sub rdx, rcx
    rdx = v9532;

    // 0x14240bba0: add rax, rdx
    rax = t338;

    // 0x14240bbb5: add rax, rcx
    rax = v9528;

    // 0x14240bbc5: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2831;

    // 0x14240bbcc: mov rdx, rsi
    rdx = v9581;

    // 0x14240bbcf: sub rdx, rax
    rdx = v9583;

    // 0x14240bbdf: mov r11, qword ptr [rbp - 0x38]
    r11 = v6368;

    // 0x14240bbe7: add rdx, rsi
    rdx = v9581;

    // 0x14240bbff: sub r8, rax
    r8 = v9518;

    // 0x14240bc02: sub r8, rcx
    r8 = v9633;

    // 0x14240bc1f: sub rdi, rax
    rdi = v9617;

    // 0x14240bc22: add rdi, qword ptr [rbp - 0xa8]
    rdi = t339;

    // 0x14240bc2d: sub rdi, rcx
    rdi = v9677;

    // 0x14240bc30: sub rdi, r9
    rdi = v9689;

    // 0x14240bc3d: add r10, rdi
    r10 = t340;

    // 0x14240bc40: add rcx, rax
    rcx = v9563;

    // 0x14240bc43: add rcx, r9
    rcx = v9685;

    // 0x14240bc50: add rax, rcx
    rax = v9731;

    // 0x14240bc53: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5136;

    // 0x14240bc5b: add rax, r10
    rax = v9733;

    // 0x14240bc73: add rax, r8
    rax = v9770;

    // 0x14240bcb4: add rcx, rax
    rcx = v9829;

    // 0x14240bcbc: sub rax, rcx
    rax = v9825;

    // 0x14240bcc9: add rsi, rax
    rsi = v9851;

    // 0x14240bcd1: sub rax, rsi
    rax = v9843;

    // 0x14240bcde: add rdi, rax
    rdi = v9873;

    // 0x14240bce6: sub rax, rdi
    rax = v9865;

    // 0x14240bcf3: add r8, rax
    r8 = v9895;

    // 0x14240bcfa: sub rax, r8
    rax = v9887;

    // 0x14240bd07: add r9, rax
    r9 = v9917;

    // 0x14240bd0e: sub rax, r9
    rax = v9909;

    // 0x14240bd1b: add r10, rax
    r10 = v9939;

    // 0x14240bd22: add rdx, rcx
    rdx = v9609;

    // 0x14240bd25: add rdx, rsi
    rdx = v9953;

    // 0x14240bd28: add rdx, rdi
    rdx = v9961;

    // 0x14240bd2b: add rdx, r8
    rdx = v9969;

    // 0x14240bd2e: add rdx, r9
    rdx = v9977;

    // 0x14240bd31: add rdx, r10
    rdx = v9985;

    // 0x14240bd45: mov r12, r13
    r12 = v8515;

    // 0x14240bd4f: pop rbp
    rbp = v2057;

    // 0x1403e851f: mov rsp, r12
    rsp = v10019;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8530;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8543;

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
    rsi = v8556;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8735;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9068;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9087;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9172;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9402;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10053;

    // 0x14014ff7b: mov rax, rcx
    rax = v10047;

    // 0x14014ff88: mov r10, rsi
    r10 = v10181;

    // 0x14014ff8b: imul r10, r8
    r10 = t341;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10189;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t342;

    // 0x14014ff96: mov rcx, r10
    rcx = v10189;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t343;

    // 0x14014ff9d: shr rbx, cl
    rbx = t344;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10103;

    // 0x14014ffa3: xor rbx, r10
    rbx = t345;

    // 0x14014ffa6: imul rbx, r8
    rbx = t346;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t347;

    // 0x14014ffb1: or rax, r9
    rax = v10077;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t348;

    // 0x14014ffc9: neg rcx
    rcx = t349;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t350;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t351;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t352;

    // 0x14014fff8: imul rdx, rbx
    rdx = t353;

    // 0x140150003: sub r9, rdx
    r9 = t354;

    // 0x140150006: mov rdx, rax
    rdx = v10245;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t355;
    *(uint8_t*)0x7fff001fee4e = t356;
    *(uint8_t*)0x7fff001fee4d = t357;
    *(uint8_t*)0x7fff001fee4c = t358;
    *(uint8_t*)0x7fff001fee4b = t359;
    *(uint8_t*)0x7fff001fee4a = t360;
    *(uint8_t*)0x7fff001fee49 = t361;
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
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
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
    *(uint8_t*)0x7fff001fee97 = t369;
    *(uint8_t*)0x7fff001fee96 = t370;
    *(uint8_t*)0x7fff001fee95 = t371;
    *(uint8_t*)0x7fff001fee94 = t372;
    *(uint8_t*)0x7fff001fee93 = t373;
    *(uint8_t*)0x7fff001fee92 = t374;
    *(uint8_t*)0x7fff001fee91 = t375;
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
    *(uint8_t*)0x7fff001feecf = t376;
    *(uint8_t*)0x7fff001feece = t377;
    *(uint8_t*)0x7fff001feecd = t378;
    *(uint8_t*)0x7fff001feecc = t379;
    *(uint8_t*)0x7fff001feecb = t380;
    *(uint8_t*)0x7fff001feeca = t381;
    *(uint8_t*)0x7fff001feec9 = t382;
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
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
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
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t397;
    *(uint8_t*)0x7fff001fef3e = t398;
    *(uint8_t*)0x7fff001fef3d = t399;
    *(uint8_t*)0x7fff001fef3c = t400;
    *(uint8_t*)0x7fff001fef3b = t401;
    *(uint8_t*)0x7fff001fef3a = t402;
    *(uint8_t*)0x7fff001fef39 = t403;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t404;
    *(uint8_t*)0x7fff001fef46 = t405;
    *(uint8_t*)0x7fff001fef45 = t406;
    *(uint8_t*)0x7fff001fef44 = t407;
    *(uint8_t*)0x7fff001fef43 = t408;
    *(uint8_t*)0x7fff001fef42 = t409;
    *(uint8_t*)0x7fff001fef41 = t410;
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
    *(uint8_t*)0x7fff001fef67 = t411;
    *(uint8_t*)0x7fff001fef66 = t412;
    *(uint8_t*)0x7fff001fef65 = t413;
    *(uint8_t*)0x7fff001fef64 = t414;
    *(uint8_t*)0x7fff001fef63 = t415;
    *(uint8_t*)0x7fff001fef62 = t416;
    *(uint8_t*)0x7fff001fef61 = t417;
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
    *(uint8_t*)0x7fff001fef97 = t418;
    *(uint8_t*)0x7fff001fef96 = t419;
    *(uint8_t*)0x7fff001fef95 = t420;
    *(uint8_t*)0x7fff001fef94 = t421;
    *(uint8_t*)0x7fff001fef93 = t422;
    *(uint8_t*)0x7fff001fef92 = t423;
    *(uint8_t*)0x7fff001fef91 = t424;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t425;
    *(uint8_t*)0x7fff001fef9e = t426;
    *(uint8_t*)0x7fff001fef9d = t427;
    *(uint8_t*)0x7fff001fef9c = t428;
    *(uint8_t*)0x7fff001fef9b = t429;
    *(uint8_t*)0x7fff001fef9a = t430;
    *(uint8_t*)0x7fff001fef99 = t431;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t432;
    *(uint8_t*)0x7fff001fefb6 = t433;
    *(uint8_t*)0x7fff001fefb5 = t434;
    *(uint8_t*)0x7fff001fefb4 = t435;
    *(uint8_t*)0x7fff001fefb3 = t436;
    *(uint8_t*)0x7fff001fefb2 = t437;
    *(uint8_t*)0x7fff001fefb1 = t438;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140436d44: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140170664: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140170672: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140170684: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140170696: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1401706ab: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14240a719: push rbp
    *(uint8_t*)0x7fff001fee37 = t411;
    *(uint8_t*)0x7fff001fee36 = t412;
    *(uint8_t*)0x7fff001fee35 = t413;
    *(uint8_t*)0x7fff001fee34 = t414;
    *(uint8_t*)0x7fff001fee33 = t415;
    *(uint8_t*)0x7fff001fee32 = t416;
    *(uint8_t*)0x7fff001fee31 = t417;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14240a741: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x14240a751: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf0811fc9b378b1dd;

    // 0x14240a757: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2872;

    // 0x14240a767: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf0811fc9b378b1de;

    // 0x14240a76d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2902;

    // 0x14240a77e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xd;
    *(uint8_t*)0x7fff001fedde = 0x43;
    *(uint8_t*)0x7fff001feddd = 0x9e;
    *(uint8_t*)0x7fff001feddc = 0xc4;
    *(uint64_t*)0x7fff001fedd8 = v2917;

    // 0x14240a782: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x23;
    *(uint8_t*)0x7fff001fedce = 0x9e;
    *(uint8_t*)0x7fff001fedcd = 0x29;
    *(uint8_t*)0x7fff001fedcc = 0x1d;
    *(uint8_t*)0x7fff001fedcb = 0x6b;
    *(uint8_t*)0x7fff001fedca = 0xf7;
    *(uint8_t*)0x7fff001fedc9 = 0xd2;
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x14240a78d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2831;

    // 0x14240a797: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2959;

    // 0x14240a7ab: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2988;

    // 0x14240a7ee: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t439;
    *(uint8_t*)0x7fff001fed26 = t440;
    *(uint8_t*)0x7fff001fed25 = t441;
    *(uint8_t*)0x7fff001fed24 = t442;
    *(uint8_t*)0x7fff001fed23 = t443;
    *(uint8_t*)0x7fff001fed22 = t444;
    *(uint8_t*)0x7fff001fed21 = t445;
    *(uint64_t*)0x7fff001fed20 = v3053;

    // 0x14240a80b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3075;

    // 0x14240a825: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t446;
    *(uint8_t*)0x7fff001fedd6 = t447;
    *(uint8_t*)0x7fff001fedd5 = t448;
    *(uint8_t*)0x7fff001fedd4 = t449;
    *(uint8_t*)0x7fff001fedd3 = t450;
    *(uint8_t*)0x7fff001fedd2 = t451;
    *(uint8_t*)0x7fff001fedd1 = t452;
    *(uint64_t*)0x7fff001fedd0 = v3113;

    // 0x14240a861: lea r8d, [rcx + r14]
    *(bytes<0>*)<sym> = t453;

    // 0x14240a865: and r8d, eax
    *(bytes<0>*)<sym> = t454;

    // 0x14240a868: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14240a88c: cmp ebx, r8d
    *(bytes<0>*)<sym> = t455;

    // 0x14240a893: add r12d, r13d
    *(bytes<0>*)<sym> = t456;

    // 0x14240a8ab: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3176;

    // 0x14240a8b9: and eax, r10d
    *(bytes<0>*)<sym> = t457;

    // 0x14240a8c0: add ecx, esi
    *(bytes<0>*)<sym> = t458;

    // 0x14240a8c5: cmp r9d, eax
    *(bytes<0>*)<sym> = t459;

    // 0x14240a8ce: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = t457;

    // 0x14240a8d8: and eax, r13d
    *(bytes<0>*)<sym> = t460;

    // 0x14240a8db: or eax, r8d
    *(bytes<0>*)<sym> = t461;

    // 0x14240a8de: add eax, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x14240a95c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t463;
    *(uint8_t*)0x7fff001fedf6 = t464;
    *(uint8_t*)0x7fff001fedf5 = t465;
    *(uint8_t*)0x7fff001fedf4 = t466;
    *(uint8_t*)0x7fff001fedf3 = t467;
    *(uint8_t*)0x7fff001fedf2 = t468;
    *(uint8_t*)0x7fff001fedf1 = t469;
    *(uint64_t*)0x7fff001fedf0 = v3548;

    // 0x14240a964: mov byte ptr [rbp - 7], r13b
    *(uint8_t*)0x7fff001fee29 = t470;
    *(uint8_t*)0x7fff001fee29 = t470;

    // 0x14240a9a4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t471;
    *(uint8_t*)0x7fff001fee06 = t472;
    *(uint8_t*)0x7fff001fee05 = t473;
    *(uint8_t*)0x7fff001fee04 = t474;
    *(uint8_t*)0x7fff001fee03 = t475;
    *(uint8_t*)0x7fff001fee02 = t476;
    *(uint8_t*)0x7fff001fee01 = t477;
    *(uint64_t*)0x7fff001fee00 = v3632;

    // 0x14240a9ac: mov byte ptr [rbp - 6], r12b
    *(uint8_t*)0x7fff001fee2a = t478;
    *(uint8_t*)0x7fff001fee2a = t478;

    // 0x14240a9dc: mov eax, r12d
    *(bytes<0>*)<sym> = t479;

    // 0x14240a9ef: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t480;
    *(uint8_t*)0x7fff001fede6 = t481;
    *(uint8_t*)0x7fff001fede5 = t482;
    *(uint8_t*)0x7fff001fede4 = t483;
    *(uint8_t*)0x7fff001fede3 = t484;
    *(uint8_t*)0x7fff001fede2 = t485;
    *(uint8_t*)0x7fff001fede1 = t486;
    *(uint64_t*)0x7fff001fede0 = v3724;

    // 0x14240a9fb: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t487;
    *(uint32_t*)0x7fff001fed50 = t488;

    // 0x14240aa01: movzx r15d, al
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x14240aa05: mov dword ptr [rbp - 0xe4], r15d
    *(uint8_t*)0x7fff001fed4f = t491;
    *(uint8_t*)0x7fff001fed4e = t492;
    *(uint8_t*)0x7fff001fed4d = t493;
    *(uint8_t*)0x7fff001fed4c = v3753;
    *(uint32_t*)0x7fff001fed4c = v3754;

    // 0x14240aa0c: and r15d, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x14240aa14: lea r13d, [rdi + r14]
    *(bytes<0>*)<sym> = t495;

    // 0x14240aa18: and r13d, r10d
    *(bytes<0>*)<sym> = t496;

    // 0x14240aa24: cmp ebx, r13d
    *(bytes<0>*)<sym> = t497;

    // 0x14240aa2a: add r8d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x14240aa3d: add edi, esi
    *(bytes<0>*)<sym> = t499;

    // 0x14240aa3f: and eax, r10d
    *(bytes<0>*)<sym> = t500;

    // 0x14240aa44: cmp r9d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x14240aa4c: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t500;

    // 0x14240aa56: and eax, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x14240aa58: or eax, edx
    *(bytes<0>*)<sym> = t503;

    // 0x14240aa5a: add eax, edi
    *(bytes<0>*)<sym> = t504;

    // 0x14240aad8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v4062;

    // 0x14240ab5b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t512;
    *(uint8_t*)0x7fff001fedc6 = t513;
    *(uint8_t*)0x7fff001fedc5 = t514;
    *(uint8_t*)0x7fff001fedc4 = t515;
    *(uint8_t*)0x7fff001fedc3 = t516;
    *(uint8_t*)0x7fff001fedc2 = t517;
    *(uint8_t*)0x7fff001fedc1 = t518;
    *(uint64_t*)0x7fff001fedc0 = v4216;

    // 0x14240ab67: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = t519;
    *(uint32_t*)0x7fff001fed58 = t520;

    // 0x14240ab6d: movzx eax, dl
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x14240ab70: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = t523;
    *(uint8_t*)0x7fff001fed56 = t524;
    *(uint8_t*)0x7fff001fed55 = t525;
    *(uint8_t*)0x7fff001fed54 = v4245;
    *(uint32_t*)0x7fff001fed54 = v4246;

    // 0x14240ab76: and eax, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x14240ab78: or eax, r15d
    *(bytes<0>*)<sym> = t527;

    // 0x14240ab7e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t528;
    *(uint8_t*)0x7fff001fee0e = t529;
    *(uint8_t*)0x7fff001fee0d = t530;
    *(uint8_t*)0x7fff001fee0c = t531;
    *(uint8_t*)0x7fff001fee0b = t532;
    *(uint8_t*)0x7fff001fee0a = t533;
    *(uint8_t*)0x7fff001fee09 = t534;
    *(uint64_t*)0x7fff001fee08 = v4265;

    // 0x14240abbb: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb6e85a32a5f4cf03;

    // 0x14240abbe: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14240abcf: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb6e85a32a5f4cf04;

    // 0x14240ac10: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4426;

    // 0x14240ac9a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t535;
    *(uint8_t*)0x7fff001fedbe = t536;
    *(uint8_t*)0x7fff001fedbd = t537;
    *(uint8_t*)0x7fff001fedbc = t538;
    *(uint8_t*)0x7fff001fedbb = t539;
    *(uint8_t*)0x7fff001fedba = t540;
    *(uint8_t*)0x7fff001fedb9 = t541;
    *(uint64_t*)0x7fff001fedb8 = v4453;

    // 0x14240acc3: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t542;
    *(uint8_t*)0x7fff001fed8e = t543;
    *(uint8_t*)0x7fff001fed8d = t544;
    *(uint8_t*)0x7fff001fed8c = t545;
    *(uint8_t*)0x7fff001fed8b = t546;
    *(uint8_t*)0x7fff001fed8a = t547;
    *(uint8_t*)0x7fff001fed89 = t548;
    *(uint64_t*)0x7fff001fed88 = v4549;

    // 0x14240ace3: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x1;
    *(uint8_t*)0x7fff001fedda = 0x7d;
    *(uint8_t*)0x7fff001fedd9 = 0xbe;
    *(uint32_t*)0x7fff001fedd8 = 0x17dbe60;

    // 0x14240ad2a: cmp r10, rax
    *(bytes<0>*)<sym> = t549;

    // 0x14240ad3b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4770;

    // 0x14240adb1: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4360;

    // 0x14240adc5: cmp rax, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x14240adcc: mov byte ptr [rbp - 5], r8b
    *(uint8_t*)0x7fff001fee2b = t551;
    *(uint8_t*)0x7fff001fee2b = t551;

    // 0x14240addd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t552;
    *(uint8_t*)0x7fff001fedae = t553;
    *(uint8_t*)0x7fff001fedad = t554;
    *(uint8_t*)0x7fff001fedac = t555;
    *(uint8_t*)0x7fff001fedab = t556;
    *(uint8_t*)0x7fff001fedaa = t557;
    *(uint8_t*)0x7fff001feda9 = t558;
    *(uint64_t*)0x7fff001feda8 = v4794;

    // 0x14240ae10: cmp r10, rax
    *(bytes<0>*)<sym> = t559;

    // 0x14240ae16: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = t560;
    *(uint8_t*)0x7fff001fee2c = t560;

    // 0x14240ae52: cmp r10, rax
    *(bytes<0>*)<sym> = t561;

    // 0x14240ae58: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = t562;
    *(uint8_t*)0x7fff001fee2d = t562;

    // 0x14240ae68: movzx eax, dl
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x14240ae6e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5136;

    // 0x14240ae76: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5154;

    // 0x14240ae83: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5169;

    // 0x14240ae8e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5187;

    // 0x14240ae98: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5200;

    // 0x14240aeb2: and eax, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x14240af62: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5434;

    // 0x14240afdc: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5537;

    // 0x14240b010: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5641;

    // 0x14240b05c: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x8c;
    *(uint8_t*)0x7fff001fec96 = 0xb6;
    *(uint8_t*)0x7fff001fec95 = 0x52;
    *(uint8_t*)0x7fff001fec94 = 0x95;
    *(uint8_t*)0x7fff001fec93 = 0xfe;
    *(uint8_t*)0x7fff001fec92 = 0xb0;
    *(uint8_t*)0x7fff001fec91 = 0xef;
    *(uint64_t*)0x7fff001fec90 = v5714;

    // 0x14240b0c2: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5845;

    // 0x14240b172: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = t566;
    *(uint8_t*)0x7fff001fecbe = t567;
    *(uint8_t*)0x7fff001fecbd = t568;
    *(uint8_t*)0x7fff001fecbc = t569;
    *(uint8_t*)0x7fff001fecbb = t570;
    *(uint8_t*)0x7fff001fecba = t571;
    *(uint8_t*)0x7fff001fecb9 = t572;
    *(uint64_t*)0x7fff001fecb8 = v6048;

    // 0x14240b18c: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = 0x4a;
    *(uint8_t*)0x7fff001fec8e = 0xa7;
    *(uint8_t*)0x7fff001fec8d = 0x71;
    *(uint8_t*)0x7fff001fec8c = 0xb6;
    *(uint8_t*)0x7fff001fec8b = 0xbc;
    *(uint8_t*)0x7fff001fec8a = 0x65;
    *(uint8_t*)0x7fff001fec89 = 0x46;
    *(uint64_t*)0x7fff001fec88 = v6079;

    // 0x14240b1e1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x31f46cab916ad1fd;

    // 0x14240b1e7: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = 0xd7;
    *(uint8_t*)0x7fff001fecce = 0x28;
    *(uint8_t*)0x7fff001feccd = 0x17;
    *(uint8_t*)0x7fff001feccc = 0xe1;
    *(uint8_t*)0x7fff001feccb = 0x44;
    *(uint8_t*)0x7fff001fecca = 0x69;
    *(uint8_t*)0x7fff001fecc9 = 0x66;
    *(uint64_t*)0x7fff001fecc8 = v6191;

    // 0x14240b1f2: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t573;
    *(uint8_t*)0x7fff001fece6 = t574;
    *(uint8_t*)0x7fff001fece5 = t575;
    *(uint8_t*)0x7fff001fece4 = t576;
    *(uint8_t*)0x7fff001fece3 = t577;
    *(uint8_t*)0x7fff001fece2 = t578;
    *(uint8_t*)0x7fff001fece1 = t579;
    *(uint64_t*)0x7fff001fece0 = v6204;

    // 0x14240b1fd: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v6217;

    // 0x14240b20b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t580;
    *(uint8_t*)0x7fff001fedee = t581;
    *(uint8_t*)0x7fff001feded = t582;
    *(uint8_t*)0x7fff001fedec = t583;
    *(uint8_t*)0x7fff001fedeb = t584;
    *(uint8_t*)0x7fff001fedea = t585;
    *(uint8_t*)0x7fff001fede9 = t586;
    *(uint64_t*)0x7fff001fede8 = v6230;

    // 0x14240b216: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t587;
    *(uint8_t*)0x7fff001fecee = t588;
    *(uint8_t*)0x7fff001feced = t589;
    *(uint8_t*)0x7fff001fecec = t590;
    *(uint8_t*)0x7fff001feceb = t591;
    *(uint8_t*)0x7fff001fecea = t592;
    *(uint8_t*)0x7fff001fece9 = t593;
    *(uint64_t*)0x7fff001fece8 = v6243;

    // 0x14240b224: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t594;
    *(uint8_t*)0x7fff001fecd6 = t595;
    *(uint8_t*)0x7fff001fecd5 = t596;
    *(uint8_t*)0x7fff001fecd4 = t597;
    *(uint8_t*)0x7fff001fecd3 = t598;
    *(uint8_t*)0x7fff001fecd2 = t599;
    *(uint8_t*)0x7fff001fecd1 = t600;
    *(uint64_t*)0x7fff001fecd0 = v6256;

    // 0x14240b232: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6269;

    // 0x14240b240: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6282;

    // 0x14240b24e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t601;
    *(uint8_t*)0x7fff001fedf6 = t602;
    *(uint8_t*)0x7fff001fedf5 = t603;
    *(uint8_t*)0x7fff001fedf4 = t604;
    *(uint8_t*)0x7fff001fedf3 = t605;
    *(uint8_t*)0x7fff001fedf2 = t606;
    *(uint8_t*)0x7fff001fedf1 = t607;
    *(uint64_t*)0x7fff001fedf0 = v6295;

    // 0x14240b259: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6308;

    // 0x14240b267: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6321;

    // 0x14240b275: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x94;
    *(uint8_t*)0x7fff001fed3e = 0x59;
    *(uint8_t*)0x7fff001fed3d = 0x8a;
    *(uint8_t*)0x7fff001fed3c = 0x27;
    *(uint8_t*)0x7fff001fed3b = 0x38;
    *(uint8_t*)0x7fff001fed3a = 0xf7;
    *(uint8_t*)0x7fff001fed39 = 0x61;
    *(uint64_t*)0x7fff001fed38 = v6334;

    // 0x14240b28e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6351;

    // 0x14240b29f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6368;

    // 0x14240b2b1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6394;

    // 0x14240b2d0: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6436;

    // 0x14240b308: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = t608;
    *(uint8_t*)0x7fff001fecae = t609;
    *(uint8_t*)0x7fff001fecad = t610;
    *(uint8_t*)0x7fff001fecac = t611;
    *(uint8_t*)0x7fff001fecab = t612;
    *(uint8_t*)0x7fff001fecaa = t613;
    *(uint8_t*)0x7fff001feca9 = t614;
    *(uint64_t*)0x7fff001feca8 = v6505;

    // 0x14240b39e: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t615;
    *(uint8_t*)0x7fff001fed8e = t616;
    *(uint8_t*)0x7fff001fed8d = t617;
    *(uint8_t*)0x7fff001fed8c = t618;
    *(uint8_t*)0x7fff001fed8b = t619;
    *(uint8_t*)0x7fff001fed8a = t620;
    *(uint8_t*)0x7fff001fed89 = t621;
    *(uint64_t*)0x7fff001fed88 = v6658;

    // 0x14240b3ed: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xbb;
    *(uint8_t*)0x7fff001fedbe = 0x28;
    *(uint8_t*)0x7fff001fedbd = 0x31;
    *(uint8_t*)0x7fff001fedbc = 0x70;
    *(uint8_t*)0x7fff001fedbb = 0x7d;
    *(uint8_t*)0x7fff001fedba = 0x9;
    *(uint8_t*)0x7fff001fedb9 = 0xc6;
    *(uint64_t*)0x7fff001fedb8 = v6778;

    // 0x14240b43f: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6893;

    // 0x14240b44c: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t622;
    *(uint8_t*)0x7fff001fee1e = t623;
    *(uint8_t*)0x7fff001fee1d = t624;
    *(uint8_t*)0x7fff001fee1c = t625;
    *(uint8_t*)0x7fff001fee1b = t626;
    *(uint8_t*)0x7fff001fee1a = t627;
    *(uint8_t*)0x7fff001fee19 = t628;
    *(uint64_t*)0x7fff001fee18 = v6920;

    // 0x14240b454: mov eax, r11d
    *(bytes<0>*)<sym> = t629;

    // 0x14240b45e: sub eax, edx
    *(bytes<0>*)<sym> = t630;

    // 0x14240b471: lea r15d, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t631;

    // 0x14240b475: lea esi, [rdx + rcx]
    *(bytes<0>*)<sym> = t632;

    // 0x14240b478: or ecx, edx
    *(bytes<0>*)<sym> = t633;

    // 0x14240b47d: sub r15d, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x14240b482: sub esi, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x14240b48b: and esi, eax
    *(bytes<0>*)<sym> = t636;

    // 0x14240b48d: inc r15d
    *(bytes<0>*)<sym> = t637;

    // 0x14240b493: sub r15d, esi
    *(bytes<0>*)<sym> = t638;

    // 0x14240b4a1: sub r11d, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x14240b4b3: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7086;

    // 0x14240b4c5: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7117;

    // 0x14240b4d1: mov esi, r13d
    *(bytes<0>*)<sym> = t640;

    // 0x14240b4d4: and esi, edi
    *(bytes<0>*)<sym> = t641;

    // 0x14240b4d6: and edx, edi
    *(bytes<0>*)<sym> = t642;

    // 0x14240b4d8: and ebx, edi
    *(bytes<0>*)<sym> = t643;

    // 0x14240b4dc: and r14d, edi
    *(bytes<0>*)<sym> = t644;

    // 0x14240b4df: and r15d, edi
    *(bytes<0>*)<sym> = t645;

    // 0x14240b4e9: mov r8d, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x14240b4ec: and r8d, edi
    *(bytes<0>*)<sym> = t647;

    // 0x14240b4ef: mov dword ptr [rbp - 0xd4], r8d
    *(uint8_t*)0x7fff001fed5f = t648;
    *(uint8_t*)0x7fff001fed5e = t649;
    *(uint8_t*)0x7fff001fed5d = t650;
    *(uint8_t*)0x7fff001fed5c = t651;
    *(uint32_t*)0x7fff001fed5c = v7196;

    // 0x14240b4f9: or r8d, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x14240b4ff: cmp esi, edx
    *(bytes<0>*)<sym> = t653;

    // 0x14240b505: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7236;

    // 0x14240b50c: lea esi, [r11 + r10]
    *(bytes<0>*)<sym> = t654;

    // 0x14240b510: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001fed63 = t655;
    *(uint8_t*)0x7fff001fed62 = t656;
    *(uint8_t*)0x7fff001fed61 = t657;
    *(uint8_t*)0x7fff001fed60 = t658;
    *(uint32_t*)0x7fff001fed60 = v7249;

    // 0x14240b516: add ecx, esi
    *(bytes<0>*)<sym> = t659;

    // 0x14240b51a: and esi, edi
    *(bytes<0>*)<sym> = t660;

    // 0x14240b51f: mov dword ptr [rbp - 0xc4], esi
    *(uint8_t*)0x7fff001fed6f = t661;
    *(uint8_t*)0x7fff001fed6e = t662;
    *(uint8_t*)0x7fff001fed6d = t663;
    *(uint8_t*)0x7fff001fed6c = t664;
    *(uint32_t*)0x7fff001fed6c = v7270;

    // 0x14240b525: sub ecx, r8d
    *(bytes<0>*)<sym> = t665;

    // 0x14240b52b: cmp eax, r14d
    *(bytes<0>*)<sym> = t666;

    // 0x14240b534: cmp ebx, edx
    *(bytes<0>*)<sym> = t667;

    // 0x14240b54b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7332;

    // 0x14240b556: sub ecx, esi
    *(bytes<0>*)<sym> = t668;

    // 0x14240b55a: and edx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x14240b55c: mov dword ptr [rbp - 0xcc], edx
    *(uint8_t*)0x7fff001fed67 = t670;
    *(uint8_t*)0x7fff001fed66 = t671;
    *(uint8_t*)0x7fff001fed65 = t672;
    *(uint8_t*)0x7fff001fed64 = t673;
    *(uint32_t*)0x7fff001fed64 = v7358;

    // 0x14240b564: test eax, eax
    *(bytes<0>*)<sym> = 0x38f761f0;

    // 0x14240b56f: lea eax, [rcx + r10]
    *(bytes<0>*)<sym> = t674;

    // 0x14240b573: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t675;
    *(uint8_t*)0x7fff001fed0e = t676;
    *(uint8_t*)0x7fff001fed0d = t677;
    *(uint8_t*)0x7fff001fed0c = t678;
    *(uint8_t*)0x7fff001fed0b = t679;
    *(uint8_t*)0x7fff001fed0a = t680;
    *(uint8_t*)0x7fff001fed09 = t681;
    *(uint64_t*)0x7fff001fed08 = v7405;

    // 0x14240b57e: and ebx, edi
    *(bytes<0>*)<sym> = t682;

    // 0x14240b580: mov dword ptr [rbp - 0xc8], ebx
    *(uint8_t*)0x7fff001fed6b = t683;
    *(uint8_t*)0x7fff001fed6a = t684;
    *(uint8_t*)0x7fff001fed69 = t685;
    *(uint8_t*)0x7fff001fed68 = t686;
    *(uint32_t*)0x7fff001fed68 = v7428;

    // 0x14240b58a: cmp r15d, r14d
    *(bytes<0>*)<sym> = t687;

    // 0x14240b590: add ecx, ebx
    *(bytes<0>*)<sym> = t688;

    // 0x14240b592: sub eax, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x14240b594: and edi, eax
    *(bytes<0>*)<sym> = t690;

    // 0x14240b5c6: mov r9d, eax
    *(bytes<0>*)<sym> = t691;

    // 0x14240b5cc: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t692;
    *(uint8_t*)0x7fff001fee2f = t692;

    // 0x14240b5d0: cmp dword ptr [rbp - 0xd4], r12d
    *(bytes<0>*)<sym> = t693;

    // 0x14240b5f3: mov qword ptr [r12 + r13], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7593;

    // 0x14240b5f7: test dword ptr [rbp - 0xd0], 0x7fffffff
    *(bytes<0>*)<sym> = t694;

    // 0x14240b612: test dword ptr [rbp - 0x128], 0x7fffffff
    *(bytes<0>*)<sym> = t695;

    // 0x14240b62a: cmp edx, r12d
    *(bytes<0>*)<sym> = t696;

    // 0x14240b63a: cmp dword ptr [rbp - 0xcc], r9d
    *(bytes<0>*)<sym> = t697;

    // 0x14240b645: add r8d, esi
    *(bytes<0>*)<sym> = t698;

    // 0x14240b648: neg r8d
    *(bytes<0>*)<sym> = t699;

    // 0x14240b64b: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t700;

    // 0x14240b65c: cmp edi, r12d
    *(bytes<0>*)<sym> = t701;

    // 0x14240b663: test ecx, ecx
    *(bytes<0>*)<sym> = v7467;

    // 0x14240b68c: movzx eax, al
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x14240b6da: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7908;

    // 0x14240b706: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7956;

    // 0x14240b715: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7976;

    // 0x14240b720: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7996;

    // 0x14240b72e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t704;
    *(uint8_t*)0x7fff001feda6 = t705;
    *(uint8_t*)0x7fff001feda5 = t706;
    *(uint8_t*)0x7fff001feda4 = t707;
    *(uint8_t*)0x7fff001feda3 = t708;
    *(uint8_t*)0x7fff001feda2 = t709;
    *(uint8_t*)0x7fff001feda1 = t710;
    *(uint64_t*)0x7fff001feda0 = v8025;

    // 0x14240b767: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t711;
    *(uint8_t*)0x7fff001fedd6 = t712;
    *(uint8_t*)0x7fff001fedd5 = t713;
    *(uint8_t*)0x7fff001fedd4 = t714;
    *(uint8_t*)0x7fff001fedd3 = t715;
    *(uint8_t*)0x7fff001fedd2 = t716;
    *(uint8_t*)0x7fff001fedd1 = t717;
    *(uint64_t*)0x7fff001fedd0 = v8087;

    // 0x14240b7af: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14240b7b8: cmp r9, r8
    *(bytes<0>*)<sym> = v8138;

    // 0x14240b7d9: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t718;
    *(uint8_t*)0x7fff001fedee = t719;
    *(uint8_t*)0x7fff001feded = t720;
    *(uint8_t*)0x7fff001fedec = t721;
    *(uint8_t*)0x7fff001fedeb = t722;
    *(uint8_t*)0x7fff001fedea = t723;
    *(uint8_t*)0x7fff001fede9 = t724;
    *(uint64_t*)0x7fff001fede8 = v8248;

    // 0x14240b813: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x14240b81c: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x14240b849: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0xffe80000;

    // 0x14240b855: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x180000;

    // 0x14240b868: cmp edx, r13d
    *(bytes<0>*)<sym> = 0xffe80000;

    // 0x14240b876: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = 0xbb;
    *(uint8_t*)0x7fff001fee46 = 0x28;
    *(uint8_t*)0x7fff001fee45 = 0x31;
    *(uint8_t*)0x7fff001fee44 = 0x70;
    *(uint8_t*)0x7fff001fee43 = 0x7d;
    *(uint8_t*)0x7fff001fee42 = 0x9;
    *(uint8_t*)0x7fff001fee41 = 0xc6;
    *(uint64_t*)0x7fff001fee40 = v8517;

    // 0x14240b87e: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8530;

    // 0x14240b889: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t725;
    *(uint8_t*)0x7fff001fee76 = t726;
    *(uint8_t*)0x7fff001fee75 = t727;
    *(uint8_t*)0x7fff001fee74 = t728;
    *(uint8_t*)0x7fff001fee73 = t729;
    *(uint8_t*)0x7fff001fee72 = t730;
    *(uint8_t*)0x7fff001fee71 = t731;
    *(uint64_t*)0x7fff001fee70 = v8543;

    // 0x14240b891: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t732;
    *(uint8_t*)0x7fff001feece = t733;
    *(uint8_t*)0x7fff001feecd = t734;
    *(uint8_t*)0x7fff001feecc = t735;
    *(uint8_t*)0x7fff001feecb = t736;
    *(uint8_t*)0x7fff001feeca = t737;
    *(uint8_t*)0x7fff001feec9 = t738;
    *(uint64_t*)0x7fff001feec8 = v8556;

    // 0x14240b8a3: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3e80000;

    // 0x14240b8f9: mov esi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t520;

    // 0x14240b90c: mov ecx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t488;

    // 0x14240b922: mov ecx, eax
    *(bytes<0>*)<sym> = t739;

    // 0x14240b924: mov eax, edx
    *(bytes<0>*)<sym> = t740;

    // 0x14240b928: cmp sil, dl
    *(bytes<0>*)<sym> = t741;

    // 0x14240b92e: mov qword ptr [r13 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8735;

    // 0x14240b935: cmp dl, al
    *(bytes<0>*)<sym> = t742;

    // 0x14240b94f: movzx eax, al
    *(bytes<0>*)<sym> = t743;
    *(bytes<0>*)<sym> = t744;

    // 0x14240b9f6: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9068;

    // 0x14240ba04: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t745;
    *(uint8_t*)0x7fff001fef66 = t746;
    *(uint8_t*)0x7fff001fef65 = t747;
    *(uint8_t*)0x7fff001fef64 = t748;
    *(uint8_t*)0x7fff001fef63 = t749;
    *(uint8_t*)0x7fff001fef62 = t750;
    *(uint8_t*)0x7fff001fef61 = t751;
    *(uint64_t*)0x7fff001fef60 = v9087;

    // 0x14240ba66: movzx ecx, al
    *(bytes<0>*)<sym> = t752;
    *(bytes<0>*)<sym> = t753;

    // 0x14240bab3: mov qword ptr [r13 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t754;
    *(uint8_t*)0x7fff001fef96 = t755;
    *(uint8_t*)0x7fff001fef95 = t756;
    *(uint8_t*)0x7fff001fef94 = t757;
    *(uint8_t*)0x7fff001fef93 = t758;
    *(uint8_t*)0x7fff001fef92 = t759;
    *(uint8_t*)0x7fff001fef91 = t760;
    *(uint64_t*)0x7fff001fef90 = v9172;

    // 0x14240baba: mov qword ptr [r13 + 0x168], r9
    *(uint64_t*)0x7fff001fefa8 = v9262;

    // 0x14240bac1: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9254;

    // 0x14240bb5c: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9402;

    // 0x14240bb63: mov qword ptr [r13 + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9465;

    // 0x14240bb6a: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9457;

    // 0x14240bc5e: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9747;

    // 0x14240bc76: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9772;

    // 0x14240bc87: mov qword ptr [r13 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9791;

    // 0x14240bc95: mov qword ptr [r13 + 0x1b0], rsi
    *(uint64_t*)0x7fff001feff0 = v9804;

    // 0x1403e8522: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x1403e8527;

    // 0x1403e852f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x1403e8533;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t761;
    *(uint8_t*)0x7fff001feff6 = t762;
    *(uint8_t*)0x7fff001feff5 = t763;
    *(uint8_t*)0x7fff001feff4 = t764;
    *(uint8_t*)0x7fff001feff3 = t765;
    *(uint8_t*)0x7fff001feff2 = t766;
    *(uint8_t*)0x7fff001feff1 = t767;
    *(uint64_t*)0x7fff001feff0 = v10059;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t768;
    *(uint8_t*)0x7fff001fefee = t769;
    *(uint8_t*)0x7fff001fefed = t770;
    *(uint8_t*)0x7fff001fefec = t771;
    *(uint8_t*)0x7fff001fefeb = t772;
    *(uint8_t*)0x7fff001fefea = t773;
    *(uint8_t*)0x7fff001fefe9 = t774;
    *(uint64_t*)0x7fff001fefe8 = v10067;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t775;
    *(uint8_t*)0x7fff001fefe6 = t776;
    *(uint8_t*)0x7fff001fefe5 = t777;
    *(uint8_t*)0x7fff001fefe4 = t778;
    *(uint8_t*)0x7fff001fefe3 = t779;
    *(uint8_t*)0x7fff001fefe2 = t780;
    *(uint8_t*)0x7fff001fefe1 = t781;
    *(uint64_t*)0x7fff001fefe0 = v10099;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t782;
    *(uint8_t*)0x7fff001fefde = t783;
    *(uint8_t*)0x7fff001fefdd = t784;
    *(uint8_t*)0x7fff001fefdc = t785;
    *(uint8_t*)0x7fff001fefdb = t786;
    *(uint8_t*)0x7fff001fefda = t787;
    *(uint8_t*)0x7fff001fefd9 = t788;
    *(uint64_t*)0x7fff001fefd8 = v10097;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd259c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
