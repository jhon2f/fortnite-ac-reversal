# Devirtualized pseudocode — chain bdll_1803ab5c5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ab5c5` |
| seed | `0x8991bfdcec89456` |
| insns_emulated | `3753` |
| expected_insns | `1221` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb302d9679ea9713a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1183 |
| raw mem_writes | 6167 |
| stmts after lifting | 2581 |
| constant-only writes before fold | 1221 |
| constant-only writes after fold  | 1221 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 631 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0xa0a2168b2eb1afe0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb302d9679ea9713c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2894)
    t2 = zext<?>(v2899)
    t3 = (v2907 >> 0x15)
    t4 = concat(0x0, ((v2925 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2933)
    t6 = (v2936 << 0x15)
    t7 = (v2900 | v2938)
    t8 = (v2952 >> 0x2a)
    t9 = concat(0x0, ((v2999 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3003)
   t11 = zext<?>(v3011)
   t12 = zext<?>(v3020)
   t13 = (v3012 << 0x2a)
   t14 = (v2945 & v3035)
   t15 = (v3037 | v3028)
   t16 = (v3051 >> 0x3f)
   t17 = concat(extract<63:8>(v3021), ((v3076 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((v2925 == 1) ? 0x1 : 0x0) & ((v3076 == 1) ? 0x1 : 0x0)))
   t19 = concat(0x0, ((((v2925 == 1) ? 0x1 : 0x0) & ((v3076 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3053)))
   t20 = zext<?>(v3095)
   t21 = (v3096 << 0x3f)
   t22 = ((extract<0:0>((v3044 >> 0x3f)) == 0) ? v3044 : (v3044 & (v3044 - 0x8000000000000000)))
   t23 = (v3106 - v2873)
   t24 = (v3108 + v3098)
   t25 = zext<?>(v3124)
   t26 = zext<?>(v3131)
   t27 = zext<?>(v3165)
   t28 = zext<?>(v3175)
   t29 = zext<?>(v3185)
   t30 = zext<?>(v3287)
   t31 = zext<?>(v3295)
   t32 = zext<?>(v3313)
   t33 = zext<?>(v3321)
   t34 = concat(extract<63:8>(v3314), 0x0)
   t35 = concat(0x0, extract<7:0>(v3321))
   t36 = zext<?>(v3421)
   t37 = zext<?>(v3426)
   t38 = zext<?>(v3436)
   t39 = zext<?>(v3444)
   t40 = (v3454 ^ v3452)
   t41 = (v3456 * v3452)
   t42 = (v3467 >> 0x3c)
   t43 = (v3476 >> 0x20)
   t44 = (v3478 >> (zext<64>(extract<7:0>(v3469)) & 0x3f))
   t45 = (v3494 ^ v3492)
   t46 = (v3496 * v3492)
   t47 = (v3507 >> 0x3c)
   t48 = (v3516 >> 0x20)
   t49 = (v3518 >> (zext<64>(extract<7:0>(v3509)) & 0x3f))
   t50 = (v3485 ^ v3463)
   t51 = (v3532 * v3452)
   t52 = (v3525 ^ v3503)
   t53 = (v3543 * v3492)
   t54 = (v3550 ^ v3539)
   t55 = concat(0x0, ((v3583 == 0) ? 0x1 : 0x0))
   t56 = concat(0x0, ((v3583 == 1) ? 0x1 : 0x0))
   t57 = (v3613 ^ v3600)
   t58 = (v3615 * v3600)
   t59 = (v3626 >> 0x3c)
   t60 = (v3635 >> 0x20)
   t61 = (v3637 >> (zext<64>(extract<7:0>(v3628)) & 0x3f))
   t62 = (v3644 ^ v3622)
   t63 = (v3651 * v3600)
   t64 = (v3658 ^ v3539)
   t65 = concat(0x0, ((v3691 == 0) ? 0x1 : 0x0))
   t66 = concat(0x0, ((v3691 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v3708)
   t68 = (v3445 ^ v3711)
   t69 = (v3713 * v3711)
   t70 = (v3724 >> 0x3c)
   t71 = (v3733 >> 0x20)
   t72 = (v3735 >> (zext<64>(extract<7:0>(v3726)) & 0x3f))
   t73 = zext<?>(v3749)
   t74 = (v3742 ^ v3720)
   t75 = (v3764 * v3711)
   t76 = (v3771 ^ v3539)
   t77 = concat(0x0, ((v3797 == 0) ? 0x1 : 0x0))
   t78 = concat(0x0, ((v3797 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v3825)
   t80 = (v3826 * v3116)
   t81 = (v3833 + v2875)
   t82 = zext<?>(v3847)
   t83 = zext<?>(v3858)
   t84 = concat(0x0, ((v3875 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v3883)
   t86 = (v3892 << 0x15)
   t87 = (v3859 | v3894)
   t88 = concat(0x0, ((v3920 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v3924)
   t90 = zext<?>(v3932)
   t91 = zext<?>(v3941)
   t92 = (v3933 << 0x2a)
   t93 = (v3901 & v3956)
   t94 = (v3958 | v3949)
   t95 = concat(extract<63:8>(v3949), ((v3977 == 1) ? 0x1 : 0x0))
   t96 = concat(0x0, (((v3875 == 1) ? 0x1 : 0x0) & ((v3977 == 1) ? 0x1 : 0x0)))
   t97 = concat(0x0, ((((v3875 == 1) ? 0x1 : 0x0) & ((v3977 == 1) ? 0x1 : 0x0)) ^ v3068))
   t98 = zext<?>(v3996)
   t99 = (v3997 << 0x3f)
  t100 = ((extract<0:0>((v3965 >> 0x3f)) == 0) ? v3965 : (v3965 & (v3965 - 0x8000000000000000)))
  t101 = (v4007 | v3999)
  t102 = (v3153 << 0x20)
  t103 = (v4166 & v4159)
  t104 = (v3277 << 0x2c)
  t105 = (v4168 | v4175)
  t106 = (v4189 & v4182)
  t107 = (v3422 << 0x38)
  t108 = (v4191 | v4198)
  t109 = (v4214 ^ v4212)
  t110 = (v4216 * v4212)
  t111 = (v4227 >> 0x3c)
  t112 = (v4236 >> 0x20)
  t113 = (v4238 >> (zext<64>(extract<7:0>(v4229)) & 0x3f))
  t114 = (v4245 ^ v4223)
  t115 = (v4261 ^ v4259)
  t116 = (v4263 * v4259)
  t117 = (v4274 >> 0x3c)
  t118 = (v4283 >> 0x20)
  t119 = (v4285 >> (zext<64>(extract<7:0>(v4276)) & 0x3f))
  t120 = (v4252 * v4212)
  t121 = (v4292 ^ v4270)
  t122 = (v4303 * v4259)
  t123 = (v4299 ^ v4310)
  t124 = (v4323 ^ v4321)
  t125 = (v4325 * v4321)
  t126 = (v4336 >> 0x3c)
  t127 = (v4345 >> 0x20)
  t128 = (v4347 >> (zext<64>(extract<7:0>(v4338)) & 0x3f))
  t129 = (v4361 ^ v4314)
  t130 = (v4354 ^ v4332)
  t131 = (v4370 * v4321)
  t132 = (v4377 ^ v4310)
  t133 = (v4388 ^ v4381)
  t134 = (v4390 | v4363)
  t135 = (v4205 ^ v4404)
  t136 = (v4406 * v4404)
  t137 = (v4417 >> 0x3c)
  t138 = (v4426 >> 0x20)
  t139 = (v4428 >> (zext<64>(extract<7:0>(v4419)) & 0x3f))
  t140 = (v4435 ^ v4413)
  t141 = (v4442 * v4404)
  t142 = (v4449 ^ v4310)
  t143 = (v4460 ^ v4453)
  t144 = (v4469 - v4009)
  t145 = (v4009 - v4137)
  t146 = (v4462 | v4397)
  t147 = concat(0x0, ((v4499 == 0) ? 0x1 : 0x0))
  t148 = (v4501 * v4471)
  t149 = (v4503 + v4479)
  t150 = (v4903 ^ v4901)
  t151 = (v4905 * v4901)
  t152 = (v4916 >> 0x3c)
  t153 = (v4925 >> 0x20)
  t154 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
  t155 = (v4934 ^ v4912)
  t156 = (v4941 * v4901)
  t157 = (v4954 ^ v4952)
  t158 = (v4956 * v4952)
  t159 = (v4967 >> 0x3c)
  t160 = (v4976 >> 0x20)
  t161 = (v4978 >> (zext<64>(extract<7:0>(v4969)) & 0x3f))
  t162 = (v4985 ^ v4963)
  t163 = (v4992 * v4952)
  t164 = (v4999 ^ v4948)
  t165 = (v5012 ^ v5010)
  t166 = (v5016 * v5010)
  t167 = (v5027 >> 0x3c)
  t168 = (v5036 >> 0x20)
  t169 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
  t170 = (v5052 ^ v5003)
  t171 = (v5045 ^ v5023)
  t172 = (v5061 * v5010)
  t173 = (v5068 ^ v4948)
  t174 = (v5079 ^ v5072)
  t175 = (v5081 | v5054)
  t176 = (v5097 ^ v5095)
  t177 = (v5110 * v5095)
  t178 = (v5121 >> 0x3c)
  t179 = (v5130 >> 0x20)
  t180 = (v5132 >> (zext<64>(extract<7:0>(v5123)) & 0x3f))
  t181 = (v5139 ^ v5117)
  t182 = (v5146 * v5095)
  t183 = (v5153 ^ v4948)
  t184 = (v5164 ^ v5157)
  t185 = (v5166 | v5088)
  t186 = concat(0x0, ((v5212 == 1) ? 0x1 : 0x0))
  t187 = (v5253 ^ v5251)
  t188 = (v5255 * v5251)
  t189 = (v5266 >> 0x3c)
  t190 = (v5275 >> 0x20)
  t191 = (v5277 >> (zext<64>(extract<7:0>(v5268)) & 0x3f))
  t192 = (v5284 ^ v5262)
  t193 = (v5291 * v5251)
  t194 = (v5298 ^ v4948)
  t195 = (v5338 + v5330)
  t196 = (v5500 ^ v5498)
  t197 = (v5502 * v5498)
  t198 = (v5513 >> 0x3c)
  t199 = (v5522 >> 0x20)
  t200 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
  t201 = (v5531 ^ v5509)
  t202 = (v5538 * v5498)
  t203 = (v5545 ^ v3539)
  t204 = (v5560 + v5556)
  t205 = (v5562 + v5621)
  t206 = zext<?>(v6614)
  t207 = zext<?>(v6619)
  t208 = zext<?>(v6627)
  t209 = zext<?>(v6630)
  t210 = (v6638 >> 0x15)
  t211 = zext<?>(v6647)
  t212 = zext<?>(v6650)
  t213 = concat(0x0, (((~(v6678) & ~(v6682)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6686)
  t215 = zext<?>(v6695)
  t216 = (v6696 << 0x15)
  t217 = (v6631 | v6706)
  t218 = zext<?>(v6720)
  t219 = (v6728 >> 0x2a)
  t220 = zext<?>(v6737)
  t221 = zext<?>(v6740)
  t222 = concat(0x0, (((~(v6766) & ~(v6770)) == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, ((v6786 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v6790)
  t225 = zext<?>(v6793)
  t226 = zext<?>(v6801)
  t227 = zext<?>(v6809)
  t228 = zext<?>(v6818)
  t229 = (v6819 << 0x2a)
  t230 = (v6713 & v6836)
  t231 = (v6838 | v6829)
  t232 = (v6612 >> 0x3f)
  t233 = zext<?>(v6866)
  t234 = zext<?>(v6874)
  t235 = concat(0x0, (((~(v6884) & ~(v6888)) == 1) ? 0x1 : 0x0))
  t236 = concat(0x0, (((v6786 == 1) ? 0x1 : 0x0) & (((~(v6678) & ~(v6682)) == 1) ? 0x1 : 0x0)))
  t237 = concat(0x0, ((((~(v6766) & ~(v6770)) == 1) ? 0x1 : 0x0) | (((v6786 == 1) ? 0x1 : 0x0) & (((~(v6678) & ~(v6682)) == 1) ? 0x1 : 0x0))))
  t238 = concat(0x0, ((v6911 == 1) ? 0x1 : 0x0))
  t239 = concat(0x0, (((v6911 == 1) ? 0x1 : 0x0) & ((((~(v6766) & ~(v6770)) == 1) ? 0x1 : 0x0) | (((v6786 == 1) ? 0x1 : 0x0) & (((~(v6678) & ~(v6682)) == 1) ? 0x1 : 0x0)))))
  t240 = concat(0x0, ((((v6911 == 1) ? 0x1 : 0x0) & ((((~(v6766) & ~(v6770)) == 1) ? 0x1 : 0x0) | (((v6786 == 1) ? 0x1 : 0x0) & (((~(v6678) & ~(v6682)) == 1) ? 0x1 : 0x0)))) | (((~(v6884) & ~(v6888)) == 1) ? 0x1 : 0x0)))
  t241 = concat(0x0, (((((v6911 == 1) ? 0x1 : 0x0) & ((((~(v6766) & ~(v6770)) == 1) ? 0x1 : 0x0) | (((v6786 == 1) ? 0x1 : 0x0) & (((~(v6678) & ~(v6682)) == 1) ? 0x1 : 0x0)))) | (((~(v6884) & ~(v6888)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6866)))
  t242 = zext<?>(v6937)
  t243 = (v6938 << 0x3f)
  t244 = ((extract<0:0>((v6845 >> 0x3f)) == 0) ? v6845 : (v6845 & (v6845 - 0x8000000000000000)))
  t245 = (v6948 | v6940)
  t246 = (v6993 | v3585)
  t247 = (v7002 | v6995)
  t248 = (v7004 | v6986)
  t249 = zext<?>(v7114)
  t250 = zext<?>(v7122)
  t251 = zext<?>(v7131)
  t252 = zext<?>(v7138)
  t253 = (v7147 >> 0x14)
  t254 = zext<?>(v7165)
  t255 = (v7173 - v6957)
  t256 = (v7186 * v7018)
  t257 = (v7194 + v6957)
  t258 = (v7258 ^ v7134)
  t259 = (v7278 * v7280)
  t260 = (v7280 - v7260)
  t261 = (v7282 - v7340)
  t262 = zext<?>(v7401)
  t263 = zext<?>(v7409)
  t264 = (v7417 >> 0x15)
  t265 = zext<?>(v7444)
  t266 = concat(0x0, (((~(v7462) & ~(v7466)) == 1) ? 0x1 : 0x0))
  t267 = concat(0x0, (((~(v7479) & ~(v7483)) == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v7494)
  t269 = zext<?>(v7505)
  t270 = zext<?>(v7514)
  t271 = (v7515 << 0x15)
  t272 = (v7410 | v7525)
  t273 = (v7539 >> 0x29)
  t274 = zext<?>(v7557)
  t275 = zext<?>(v7576)
  t276 = zext<?>(v7584)
  t277 = (v7592 >> 0x2a)
  t278 = zext<?>(v7637)
  t279 = concat(0x0, (((~(v7655) & ~(v7659)) == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v7670)
  t281 = concat(0x0, ((v7691 == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v7695)
  t283 = zext<?>(v7698)
  t284 = zext<?>(v7706)
  t285 = concat(0x0, (((~(v7723) & ~(v7727)) == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v7731)
  t287 = zext<?>(v7734)
  t288 = zext<?>(v7743)
  t289 = concat(0x0, ((v7764 == 1) ? 0x1 : 0x0))
  t290 = (v7532 & v7768)
  t291 = zext<?>(v7777)
  t292 = zext<?>(v7780)
  t293 = zext<?>(v7788)
  t294 = zext<?>(v7796)
  t295 = zext<?>(v7807)
  t296 = zext<?>(v7817)
  t297 = zext<?>(v7826)
  t298 = zext<?>(v7835)
  t299 = (v7827 << 0x2a)
  t300 = (v7770 | v7843)
  t301 = (v7859 >> 0x3f)
  t302 = zext<?>(v7877)
  t303 = (v7885 >> 0x3e)
  t304 = concat(extract<63:8>(v7878), (((~(v7917) & ~(v7921)) == 1) ? 0x1 : 0x0))
  t305 = concat(0x0, (((v7691 == 1) ? 0x1 : 0x0) & v7667))
  t306 = concat(0x0, ((((~(v7655) & ~(v7659)) == 1) ? 0x1 : 0x0) | (((v7691 == 1) ? 0x1 : 0x0) & v7667)))
  t307 = zext<?>(v7939)
  t308 = concat(extract<63:8>(v7857), ((v7953 == 1) ? 0x1 : 0x0))
  t309 = concat(extract<63:8>(v7857), (((v7953 == 1) ? 0x1 : 0x0) & ((((~(v7655) & ~(v7659)) == 1) ? 0x1 : 0x0) | (((v7691 == 1) ? 0x1 : 0x0) & v7667))))
  t310 = concat(extract<63:8>(v7857), ((((v7953 == 1) ? 0x1 : 0x0) & ((((~(v7655) & ~(v7659)) == 1) ? 0x1 : 0x0) | (((v7691 == 1) ? 0x1 : 0x0) & v7667))) | (((~(v7917) & ~(v7921)) == 1) ? 0x1 : 0x0)))
  t311 = concat(extract<63:8>(v7857), (((((v7953 == 1) ? 0x1 : 0x0) & ((((~(v7655) & ~(v7659)) == 1) ? 0x1 : 0x0) | (((v7691 == 1) ? 0x1 : 0x0) & v7667))) | (((~(v7917) & ~(v7921)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7861)))
  t312 = concat(extract<63:8>(v8001), (((~(v7980) & ~(v7984)) == 1) ? 0x1 : 0x0))
  t313 = concat(0x0, (((v7764 == 1) ? 0x1 : 0x0) & v7491))
  t314 = concat(0x0, ((((~(v7723) & ~(v7727)) == 1) ? 0x1 : 0x0) | (((v7764 == 1) ? 0x1 : 0x0) & v7491)))
  t315 = zext<?>(v8043)
  t316 = zext<?>(v8052)
  t317 = concat(extract<63:8>(v8053), ((v8066 == 1) ? 0x1 : 0x0))
  t318 = concat(extract<63:8>(v8053), (((v8066 == 1) ? 0x1 : 0x0) & ((((~(v7723) & ~(v7727)) == 1) ? 0x1 : 0x0) | (((v7764 == 1) ? 0x1 : 0x0) & v7491))))
  t319 = concat(extract<63:8>(v8053), ((((v8066 == 1) ? 0x1 : 0x0) & ((((~(v7723) & ~(v7727)) == 1) ? 0x1 : 0x0) | (((v7764 == 1) ? 0x1 : 0x0) & v7491))) | (((~(v7980) & ~(v7984)) == 1) ? 0x1 : 0x0)))
  t320 = concat(extract<63:8>(v8053), (((((v8066 == 1) ? 0x1 : 0x0) & ((((~(v7723) & ~(v7727)) == 1) ? 0x1 : 0x0) | (((v7764 == 1) ? 0x1 : 0x0) & v7491))) | (((~(v7980) & ~(v7984)) == 1) ? 0x1 : 0x0)) ^ (((((v7953 == 1) ? 0x1 : 0x0) & ((((~(v7655) & ~(v7659)) == 1) ? 0x1 : 0x0) | (((v7691 == 1) ? 0x1 : 0x0) & v7667))) | (((~(v7917) & ~(v7921)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7861))))
  t321 = zext<?>(v8092)
  t322 = (v8093 << 0x3f)
  t323 = ((extract<0:0>((v7850 >> 0x3f)) == 0) ? v7850 : (v7850 & (v7850 - 0x8000000000000000)))
  t324 = (v8103 - v8105)
  t325 = (v8107 + v8095)
  t326 = (v8192 - v8190)
  t327 = (v8235 - v8227)
  t328 = zext<?>(v8288)
  t329 = (v8291 - v8289)
  t330 = (v8293 * v7011)
  t331 = (v8301 + v8289)
  t332 = (v8328 - v8335)
  t333 = (v8345 + v8337)
  t334 = concat(0x0, (((v3797 == 0) ? 0x1 : 0x0) | v3595))
  t335 = concat(0x0, (((v3691 == 0) ? 0x1 : 0x0) | (((v3797 == 0) ? 0x1 : 0x0) | v3595)))
  t336 = concat(0x0, ((((v3691 == 0) ? 0x1 : 0x0) | (((v3797 == 0) ? 0x1 : 0x0) | v3595)) | 0x1))
  t337 = zext<?>(v8408)
  t338 = (v8450 - v8448)
  t339 = (v8894 + v5302)
  t340 = (v9247 * v9245)
  t341 = (v9253 >> 0x20)
  t342 = (v9262 >> 0x3c)
  t343 = (v9255 >> (zext<64>(extract<7:0>(v9264)) & 0x3f))
  t344 = (v9271 ^ v9249)
  t345 = (v9280 * v9245)
  t346 = (v9287 ^ v9243)
  t347 = (v9298 * v9291)
  t348 = -(v9300)
  t349 = (v9316 * v9291)
  t350 = -(v9318)
  t351 = (v9334 * v9291)
  t352 = -(v9336)
  t353 = (v9352 * v9291)
  t354 = (v9358 ^ v9243)
  t355 = (v9360 ^ v9354)
  t356 = (v9374 * v9291)
  t357 = (v9380 - v9376)
  t358 = extract<63:56>(v2059)
  t359 = extract<55:48>(v2059)
  t360 = extract<47:40>(v2059)
  t361 = extract<39:32>(v2059)
  t362 = extract<31:24>(v2059)
  t363 = extract<23:16>(v2059)
  t364 = extract<15:8>(v2059)
  t365 = extract<63:56>(v2050)
  t366 = extract<55:48>(v2050)
  t367 = extract<47:40>(v2050)
  t368 = extract<39:32>(v2050)
  t369 = extract<31:24>(v2050)
  t370 = extract<23:16>(v2050)
  t371 = extract<15:8>(v2050)
  t372 = extract<63:56>(v2056)
  t373 = extract<55:48>(v2056)
  t374 = extract<47:40>(v2056)
  t375 = extract<39:32>(v2056)
  t376 = extract<31:24>(v2056)
  t377 = extract<23:16>(v2056)
  t378 = extract<15:8>(v2056)
  t379 = extract<63:56>(v2048)
  t380 = extract<55:48>(v2048)
  t381 = extract<47:40>(v2048)
  t382 = extract<39:32>(v2048)
  t383 = extract<31:24>(v2048)
  t384 = extract<23:16>(v2048)
  t385 = extract<15:8>(v2048)
  t386 = extract<63:56>(v2049)
  t387 = extract<55:48>(v2049)
  t388 = extract<47:40>(v2049)
  t389 = extract<39:32>(v2049)
  t390 = extract<31:24>(v2049)
  t391 = extract<23:16>(v2049)
  t392 = extract<15:8>(v2049)
  t393 = extract<63:56>(v2055)
  t394 = extract<55:48>(v2055)
  t395 = extract<47:40>(v2055)
  t396 = extract<39:32>(v2055)
  t397 = extract<31:24>(v2055)
  t398 = extract<23:16>(v2055)
  t399 = extract<15:8>(v2055)
  t400 = extract<63:56>(v2054)
  t401 = extract<55:48>(v2054)
  t402 = extract<47:40>(v2054)
  t403 = extract<39:32>(v2054)
  t404 = extract<31:24>(v2054)
  t405 = extract<23:16>(v2054)
  t406 = extract<15:8>(v2054)
  t407 = extract<63:56>(v2051)
  t408 = extract<55:48>(v2051)
  t409 = extract<47:40>(v2051)
  t410 = extract<39:32>(v2051)
  t411 = extract<31:24>(v2051)
  t412 = extract<23:16>(v2051)
  t413 = extract<15:8>(v2051)
  t414 = extract<63:56>(v2247)
  t415 = extract<55:48>(v2247)
  t416 = extract<47:40>(v2247)
  t417 = extract<39:32>(v2247)
  t418 = extract<31:24>(v2247)
  t419 = extract<23:16>(v2247)
  t420 = extract<15:8>(v2247)
  t421 = extract<63:56>(v2058)
  t422 = extract<55:48>(v2058)
  t423 = extract<47:40>(v2058)
  t424 = extract<39:32>(v2058)
  t425 = extract<31:24>(v2058)
  t426 = extract<23:16>(v2058)
  t427 = extract<15:8>(v2058)
  t428 = extract<63:56>(v2053)
  t429 = extract<55:48>(v2053)
  t430 = extract<47:40>(v2053)
  t431 = extract<39:32>(v2053)
  t432 = extract<31:24>(v2053)
  t433 = extract<23:16>(v2053)
  t434 = extract<15:8>(v2053)
  t435 = extract<63:56>(v2057)
  t436 = extract<55:48>(v2057)
  t437 = extract<47:40>(v2057)
  t438 = extract<39:32>(v2057)
  t439 = extract<31:24>(v2057)
  t440 = extract<23:16>(v2057)
  t441 = extract<15:8>(v2057)
  t442 = extract<31:0>((0x4 + v2792))
  t443 = (v2894 & 0x1fffff)
  t444 = (v2899 - 0x4)
  t445 = extract<31:0>((v2931 + v2909))
  t446 = extract<63:56>(v2792)
  t447 = extract<55:48>(v2792)
  t448 = extract<47:40>(v2792)
  t449 = extract<39:32>(v2792)
  t450 = extract<31:24>(v2792)
  t451 = extract<23:16>(v2792)
  t452 = extract<15:8>(v2792)
  t453 = extract<63:56>(v2967)
  t454 = extract<55:48>(v2967)
  t455 = extract<47:40>(v2967)
  t456 = extract<39:32>(v2967)
  t457 = extract<31:24>(v2967)
  t458 = extract<23:16>(v2967)
  t459 = extract<15:8>(v2967)
  t460 = (v2933 & 0x1fffff)
  t461 = (extract<31:0>(v3001) & extract<31:0>(v2931))
  t462 = (v3003 + extract<31:0>(v2974))
  t463 = (v2933 | v3011)
  t464 = extract<63:56>(v3053)
  t465 = extract<55:48>(v3053)
  t466 = extract<47:40>(v3053)
  t467 = extract<39:32>(v3053)
  t468 = extract<31:24>(v3053)
  t469 = extract<23:16>(v3053)
  t470 = extract<15:8>(v3053)
  t471 = (v3020 & 0x1fffff)
  t472 = ((((v2925 == 1) ? 0x1 : 0x0) & ((v3076 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3053))
  t473 = zext<?>(v3094)
  t474 = extract<31:0>(v2057)
  t475 = (v3124 & 0xfff)
  t476 = (v3124 >> 0xc)
  t477 = (v3175 & 0xfff)
  t478 = (v3175 << 0xc)
  t479 = (v3287 | v3165)
  t480 = (v3124 >> 0x18)
  t481 = extract<7:0>(v3321)
  t482 = zext<?>(v3420)
  t483 = (v3421 << 0x18)
  t484 = (v3295 & 0xffffff)
  t485 = (v3436 | v3426)
  t486 = (v3554 - v3561)
  t487 = extract<63:56>(v3445)
  t488 = extract<55:48>(v3445)
  t489 = extract<47:40>(v3445)
  t490 = extract<39:32>(v3445)
  t491 = extract<31:24>(v3444)
  t492 = extract<23:16>(v3444)
  t493 = extract<15:8>(v3444)
  t494 = (v3662 - v3669)
  t495 = extract<31:0>(v3706)
  t496 = (v3708 & extract<31:0>(v3598))
  t497 = extract<31:24>(v3749)
  t498 = extract<23:16>(v3749)
  t499 = extract<15:8>(v3749)
  t500 = (v3775 - v3782)
  t501 = extract<31:0>(v3814)
  t502 = (v3749 & extract<31:0>(v3814))
  t503 = extract<31:0>((0x8 + v3845))
  t504 = (v3847 & 0x1fffff)
  t505 = (v3858 - 0x8)
  t506 = (extract<31:0>(v2909) + extract<31:0>(v3881))
  t507 = (v3883 & 0x1fffff)
  t508 = (extract<31:0>(v3922) & extract<31:0>(v3881))
  t509 = (v3924 + extract<31:0>(v2967))
  t510 = (v3883 | v3932)
  t511 = (v3941 & 0x1fffff)
  t512 = ((((v3875 == 1) ? 0x1 : 0x0) & ((v3977 == 1) ? 0x1 : 0x0)) ^ v3068)
  t513 = zext<?>(v3995)
  t514 = extract<63:56>(v4031)
  t515 = extract<55:48>(v4031)
  t516 = extract<47:40>(v4031)
  t517 = extract<39:32>(v4031)
  t518 = extract<31:24>(v4031)
  t519 = extract<23:16>(v4031)
  t520 = extract<15:8>(v4031)
  t521 = extract<63:56>(v4044)
  t522 = extract<55:48>(v4044)
  t523 = extract<47:40>(v4044)
  t524 = extract<39:32>(v4044)
  t525 = extract<31:24>(v4044)
  t526 = extract<23:16>(v4044)
  t527 = extract<15:8>(v4044)
  t528 = extract<63:56>(v4072)
  t529 = extract<55:48>(v4072)
  t530 = extract<47:40>(v4072)
  t531 = extract<39:32>(v4072)
  t532 = extract<31:24>(v4072)
  t533 = extract<23:16>(v4072)
  t534 = extract<15:8>(v4072)
  t535 = extract<63:56>(v4085)
  t536 = extract<55:48>(v4085)
  t537 = extract<47:40>(v4085)
  t538 = extract<39:32>(v4085)
  t539 = extract<31:24>(v4085)
  t540 = extract<23:16>(v4085)
  t541 = extract<15:8>(v4085)
  t542 = extract<63:56>(v4098)
  t543 = extract<55:48>(v4098)
  t544 = extract<47:40>(v4098)
  t545 = extract<39:32>(v4098)
  t546 = extract<31:24>(v4098)
  t547 = extract<23:16>(v4098)
  t548 = extract<15:8>(v4098)
  t549 = extract<63:56>(v4111)
  t550 = extract<55:48>(v4111)
  t551 = extract<47:40>(v4111)
  t552 = extract<39:32>(v4111)
  t553 = extract<31:24>(v4111)
  t554 = extract<23:16>(v4111)
  t555 = extract<15:8>(v4111)
  t556 = extract<63:56>(v4124)
  t557 = extract<55:48>(v4124)
  t558 = extract<47:40>(v4124)
  t559 = extract<39:32>(v4124)
  t560 = extract<31:24>(v4124)
  t561 = extract<23:16>(v4124)
  t562 = extract<15:8>(v4124)
  t563 = extract<63:56>(v5014)
  t564 = extract<55:48>(v5014)
  t565 = extract<47:40>(v5014)
  t566 = extract<39:32>(v5014)
  t567 = extract<31:24>(v5014)
  t568 = extract<23:16>(v5014)
  t569 = extract<15:8>(v5014)
  t570 = extract<63:56>(v5302)
  t571 = extract<55:48>(v5302)
  t572 = extract<47:40>(v5302)
  t573 = extract<39:32>(v5302)
  t574 = extract<31:24>(v5302)
  t575 = extract<23:16>(v5302)
  t576 = extract<15:8>(v5302)
  t577 = extract<31:0>(v6612)
  t578 = (v6614 & 0x1fffff)
  t579 = extract<31:0>((v6604 + v6612))
  t580 = (v6627 & 0x1fffff)
  t581 = extract<31:0>(v6640)
  t582 = (v6647 & 0x1fffff)
  t583 = (v6619 - v6630)
  t584 = (0x847adce4 + extract<31:0>(v6684))
  t585 = (extract<31:0>(v6640) + v6686)
  t586 = (v6695 & 0x1fffff)
  t587 = extract<31:0>(v6730)
  t588 = (v6737 & 0x1fffff)
  t589 = (v6650 - v6720)
  t590 = (v6686 & 0x1fffff)
  t591 = extract<31:0>(v6788)
  t592 = (v6790 & extract<31:0>(v6684))
  t593 = (v6793 | extract<31:0>(v6772))
  t594 = (v6801 + 0x285423)
  t595 = (extract<31:0>(v6730) + v6809)
  t596 = (extract<31:0>(v6852) ^ 0x1)
  t597 = (v6818 & 0x1fffff)
  t598 = (v6740 - v6874)
  t599 = (v6809 & 0x1fffff)
  t600 = (((((v6911 == 1) ? 0x1 : 0x0) & ((((~(v6766) & ~(v6770)) == 1) ? 0x1 : 0x0) | (((v6786 == 1) ? 0x1 : 0x0) & (((~(v6678) & ~(v6682)) == 1) ? 0x1 : 0x0)))) | (((~(v6884) & ~(v6888)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6866))
  t601 = zext<?>(v6936)
  t602 = extract<63:56>(v7011)
  t603 = extract<55:48>(v7011)
  t604 = extract<47:40>(v7011)
  t605 = extract<39:32>(v7011)
  t606 = extract<31:24>(v7011)
  t607 = extract<23:16>(v7011)
  t608 = extract<15:8>(v7011)
  t609 = extract<63:56>(v7076)
  t610 = extract<55:48>(v7076)
  t611 = extract<47:40>(v7076)
  t612 = extract<39:32>(v7076)
  t613 = extract<31:24>(v7076)
  t614 = extract<23:16>(v7076)
  t615 = extract<15:8>(v7076)
  t616 = (0xdf2af763 & extract<31:0>(v7112))
  t617 = (v7114 + v7114)
  t618 = extract<31:0>((v7102 + v7112))
  t619 = (v7131 - v7122)
  t620 = (extract<31:0>(v7149) & 0xba515df2)
  t621 = extract<63:56>(v6957)
  t622 = extract<55:48>(v6957)
  t623 = extract<47:40>(v6957)
  t624 = extract<39:32>(v6957)
  t625 = extract<31:24>(v6957)
  t626 = extract<23:16>(v6957)
  t627 = extract<15:8>(v6957)
  t628 = extract<63:56>(v7198)
  t629 = extract<55:48>(v7198)
  t630 = extract<47:40>(v7198)
  t631 = extract<39:32>(v7198)
  t632 = extract<31:24>(v7198)
  t633 = extract<23:16>(v7198)
  t634 = extract<15:8>(v7198)
  t635 = extract<63:56>(v7260)
  t636 = extract<55:48>(v7260)
  t637 = extract<47:40>(v7260)
  t638 = extract<39:32>(v7260)
  t639 = extract<31:24>(v7260)
  t640 = extract<23:16>(v7260)
  t641 = extract<15:8>(v7260)
  t642 = extract<63:56>(v7286)
  t643 = extract<55:48>(v7286)
  t644 = extract<47:40>(v7286)
  t645 = extract<39:32>(v7286)
  t646 = extract<31:24>(v7286)
  t647 = extract<23:16>(v7286)
  t648 = extract<15:8>(v7286)
  t649 = extract<63:56>(v7371)
  t650 = extract<55:48>(v7371)
  t651 = extract<47:40>(v7371)
  t652 = extract<39:32>(v7371)
  t653 = extract<31:24>(v7371)
  t654 = extract<23:16>(v7371)
  t655 = extract<15:8>(v7371)
  t656 = (v7131 & 0x1fffff)
  t657 = (v7138 & 0x1fffff)
  t658 = (0x5d28aef9 + extract<31:0>(v7419))
  t659 = (0xaf763 - v7401)
  t660 = (v7409 - v7401)
  t661 = extract<31:0>(v7485)
  t662 = (v7444 + extract<31:0>(v7468))
  t663 = (v7494 - v7165)
  t664 = (v7505 - extract<31:0>(v7485))
  t665 = (extract<31:0>(v7541) & 0x885d2)
  t666 = extract<63:56>(v7558)
  t667 = extract<55:48>(v7558)
  t668 = extract<47:40>(v7558)
  t669 = extract<39:32>(v7558)
  t670 = extract<31:24>(v7557)
  t671 = extract<23:16>(v7557)
  t672 = extract<15:8>(v7557)
  t673 = (v7494 & 0x1fffff)
  t674 = (v7514 & 0x1fffff)
  t675 = extract<63:56>(v7594)
  t676 = extract<55:48>(v7594)
  t677 = extract<47:40>(v7594)
  t678 = extract<39:32>(v7594)
  t679 = extract<31:24>(v7594)
  t680 = extract<23:16>(v7594)
  t681 = extract<15:8>(v7594)
  t682 = (0x442e9 + extract<31:0>(v7594))
  t683 = (0x8aef9 - v7576)
  t684 = (((~(v7462) & ~(v7466)) == 1) ? 0x1 : 0x0)
  t685 = extract<31:0>(v7468)
  t686 = (extract<31:0>(v7419) + extract<31:0>(v7468))
  t687 = (v7670 & 0x1fffff)
  t688 = extract<31:0>(v7693)
  t689 = (v7695 & extract<31:0>(v7468))
  t690 = (v7698 | extract<31:0>(v7661))
  t691 = (v7584 - v7576)
  t692 = (v7165 + v7731)
  t693 = -(v7734)
  t694 = (v7743 & 0x1fffff)
  t695 = extract<31:0>(v7766)
  t696 = (v7777 & v7731)
  t697 = (v7780 | extract<31:0>(v7729))
  t698 = (v7637 + v7706)
  t699 = (v7796 & 0x1fffff)
  t700 = (v7796 - v7557)
  t701 = (v7817 - v7788)
  t702 = (0x1fffff & v7826)
  t703 = extract<31:0>(v7861)
  t704 = (0x442e9 - v7807)
  t705 = (v7706 + extract<31:0>(v7594))
  t706 = (v7939 & 0x1fffff)
  t707 = (v7835 - v7807)
  t708 = extract<63:56>(v8001)
  t709 = extract<55:48>(v8001)
  t710 = extract<47:40>(v8001)
  t711 = extract<39:32>(v8001)
  t712 = extract<31:24>(v8001)
  t713 = extract<23:16>(v8001)
  t714 = extract<15:8>(v8001)
  t715 = extract<63:56>(v8016)
  t716 = extract<55:48>(v8016)
  t717 = extract<47:40>(v8016)
  t718 = extract<39:32>(v8016)
  t719 = extract<31:24>(v8016)
  t720 = extract<23:16>(v8016)
  t721 = extract<15:8>(v8016)
  t722 = (v7788 + v7557)
  t723 = -(v8043)
  t724 = (v8052 & 0x1fffff)
  t725 = (((((v8066 == 1) ? 0x1 : 0x0) & ((((~(v7723) & ~(v7727)) == 1) ? 0x1 : 0x0) | (((v7764 == 1) ? 0x1 : 0x0) & v7491))) | (((~(v7980) & ~(v7984)) == 1) ? 0x1 : 0x0)) ^ (((((v7953 == 1) ? 0x1 : 0x0) & ((((~(v7655) & ~(v7659)) == 1) ? 0x1 : 0x0) | (((v7691 == 1) ? 0x1 : 0x0) & v7667))) | (((~(v7917) & ~(v7921)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7861)))
  t726 = zext<?>(v8091)
  t727 = extract<63:56>(v8171)
  t728 = extract<55:48>(v8171)
  t729 = extract<47:40>(v8171)
  t730 = extract<39:32>(v8171)
  t731 = extract<31:24>(v8171)
  t732 = extract<23:16>(v8171)
  t733 = extract<15:8>(v8171)
  t734 = extract<63:56>(v8269)
  t735 = extract<55:48>(v8269)
  t736 = extract<47:40>(v8269)
  t737 = extract<39:32>(v8269)
  t738 = extract<31:24>(v8269)
  t739 = extract<23:16>(v8269)
  t740 = extract<15:8>(v8269)
  t741 = extract<31:0>(v8190)
  t742 = extract<63:56>(v8305)
  t743 = extract<55:48>(v8305)
  t744 = extract<47:40>(v8305)
  t745 = extract<39:32>(v8305)
  t746 = extract<31:24>(v8305)
  t747 = extract<23:16>(v8305)
  t748 = extract<15:8>(v8305)
  t749 = ((((v3691 == 0) ? 0x1 : 0x0) | (((v3797 == 0) ? 0x1 : 0x0) | v3595)) | 0x1)
  t750 = zext<?>(v8407)
  t751 = extract<63:56>(v8429)
  t752 = extract<55:48>(v8429)
  t753 = extract<47:40>(v8429)
  t754 = extract<39:32>(v8429)
  t755 = extract<31:24>(v8429)
  t756 = extract<23:16>(v8429)
  t757 = extract<15:8>(v8429)
  t758 = extract<63:56>(v8480)
  t759 = extract<55:48>(v8480)
  t760 = extract<47:40>(v8480)
  t761 = extract<39:32>(v8480)
  t762 = extract<31:24>(v8480)
  t763 = extract<23:16>(v8480)
  t764 = extract<15:8>(v8480)
  t765 = extract<63:56>(v9119)
  t766 = extract<55:48>(v9119)
  t767 = extract<47:40>(v9119)
  t768 = extract<39:32>(v9119)
  t769 = extract<31:24>(v9119)
  t770 = extract<23:16>(v9119)
  t771 = extract<15:8>(v9119)
  t772 = extract<63:56>(v9123)
  t773 = extract<55:48>(v9123)
  t774 = extract<47:40>(v9123)
  t775 = extract<39:32>(v9123)
  t776 = extract<31:24>(v9123)
  t777 = extract<23:16>(v9123)
  t778 = extract<15:8>(v9123)
  t779 = extract<63:56>(v9139)
  t780 = extract<55:48>(v9139)
  t781 = extract<47:40>(v9139)
  t782 = extract<39:32>(v9139)
  t783 = extract<31:24>(v9139)
  t784 = extract<23:16>(v9139)
  t785 = extract<15:8>(v9139)
  t786 = extract<63:56>(v9097)
  t787 = extract<55:48>(v9097)
  t788 = extract<47:40>(v9097)
  t789 = extract<39:32>(v9097)
  t790 = extract<31:24>(v9097)
  t791 = extract<23:16>(v9097)
  t792 = extract<15:8>(v9097)
  t793 = extract<63:56>(v9131)
  t794 = extract<55:48>(v9131)
  t795 = extract<47:40>(v9131)
  t796 = extract<39:32>(v9131)
  t797 = extract<31:24>(v9131)
  t798 = extract<23:16>(v9131)
  t799 = extract<15:8>(v9131)
  t800 = extract<7:0>(v9376)
  t801 = (0x2 * extract<7:0>(v9376))
  t802 = (0x3 * extract<7:0>(v9376))
  t803 = (0x4 * extract<7:0>(v9376))
  t804 = (0x5 * extract<7:0>(v9376))
  t805 = (0x6 * extract<7:0>(v9376))
  t806 = (0x7 * extract<7:0>(v9376))
  t807 = (0x8 * extract<7:0>(v9376))
  t808 = (0x9 * extract<7:0>(v9376))
  t809 = (0xa * extract<7:0>(v9376))
  t810 = (0xb * extract<7:0>(v9376))
  t811 = (0xc * extract<7:0>(v9376))
  t812 = (0xd * extract<7:0>(v9376))
  t813 = (0xe * extract<7:0>(v9376))
  t814 = (0xf * extract<7:0>(v9376))
  t815 = (0x10 * extract<7:0>(v9376))
  t816 = (0x11 * extract<7:0>(v9376))
  t817 = (0x12 * extract<7:0>(v9376))
  t818 = (0x13 * extract<7:0>(v9376))
  t819 = (0x14 * extract<7:0>(v9376))
  t820 = (0x15 * extract<7:0>(v9376))
  t821 = (0x16 * extract<7:0>(v9376))
  t822 = (0x17 * extract<7:0>(v9376))
  t823 = (0x18 * extract<7:0>(v9376))
  t824 = (0x19 * extract<7:0>(v9376))
  t825 = (0x1a * extract<7:0>(v9376))
  t826 = (0x1b * extract<7:0>(v9376))
  t827 = (0x1c * extract<7:0>(v9376))
  t828 = (0x1d * extract<7:0>(v9376))
  t829 = (0x1e * extract<7:0>(v9376))
  t830 = (0x1f * extract<7:0>(v9376))
  t831 = (0x20 * extract<7:0>(v9376))
  t832 = (0x21 * extract<7:0>(v9376))
  t833 = (0x22 * extract<7:0>(v9376))
  t834 = (0x23 * extract<7:0>(v9376))
  t835 = (0x24 * extract<7:0>(v9376))
  t836 = (0x25 * extract<7:0>(v9376))
  t837 = (0x26 * extract<7:0>(v9376))
  t838 = (0x27 * extract<7:0>(v9376))
  t839 = (0x28 * extract<7:0>(v9376))
  t840 = (0x29 * extract<7:0>(v9376))
  t841 = (0x2a * extract<7:0>(v9376))
  t842 = (0x2b * extract<7:0>(v9376))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18010c922: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804c67a4: mov rbp, rsp
    rbp = v2770;

    // 0x1804c67ae: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1804c67b6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1804c67f9: mov rdx, rcx
    rdx = v2869;

    // 0x1804c67fc: mov rdi, rcx
    rdi = v2869;

    // 0x1804c6806: lea r9d, [rsi + 4]
    r9 = t1;

    // 0x1804c680f: and r9d, ecx
    r9 = t2;

    // 0x1804c6812: mov r13, rsi
    r13 = v2792;

    // 0x1804c6815: shr r13, 0x15
    r13 = t3;

    // 0x1804c681f: setb cl
    rcx = t4;

    // 0x1804c6822: lea eax, [rcx + r13]
    rax = t5;

    // 0x1804c6826: mov rdx, rax
    rdx = v2934;

    // 0x1804c6829: shl rdx, 0x15
    rdx = t6;

    // 0x1804c682d: or r9, rdx
    r9 = t7;

    // 0x1804c6830: mov rdx, rsi
    rdx = v2792;

    // 0x1804c6833: mov r8, rsi
    r8 = v2792;

    // 0x1804c683a: shr rdx, 0x2a
    rdx = t8;

    // 0x1804c683e: mov rsi, rdx
    rsi = v2967;

    // 0x1804c684c: sete dl
    rdx = t9;

    // 0x1804c684f: and edx, ecx
    rdx = t10;

    // 0x1804c6851: add edx, esi
    rdx = t11;

    // 0x1804c6853: or eax, edx
    rax = t12;

    // 0x1804c6855: shl rdx, 0x2a
    rdx = t13;

    // 0x1804c6863: and r9, rsi
    r9 = t14;

    // 0x1804c6866: or r9, rdx
    r9 = t15;

    // 0x1804c6869: mov rdx, r8
    rdx = v2954;

    // 0x1804c686c: shr rdx, 0x3f
    rdx = t16;

    // 0x1804c6879: sete al
    rax = t17;

    // 0x1804c687c: and cl, al
    rcx = t18;

    // 0x1804c687e: xor cl, dl
    rcx = t19;

    // 0x1804c6880: movzx eax, cl
    rax = t20;

    // 0x1804c6883: shl rax, 0x3f
    rax = t21;

    // 0x1804c6887: btr r9, 0x3f
    r9 = t22;

    // 0x1804c688c: sub r9, rdi
    r9 = t23;

    // 0x1804c688f: add r9, rax
    r9 = t24;

    // 0x1804c6892: mov esi, dword ptr [r12 + 0x178]
    rsi = t25;

    // 0x1804c689f: mov eax, esi
    rax = t25;

    // 0x1804c68a1: and eax, edx
    rax = t26;

    // 0x1804c68a3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1804c68b1: mov r11d, esi
    r11 = t25;

    // 0x1804c68b4: sub r11d, ecx
    r11 = t25;

    // 0x1804c68b7: mov rdi, rcx
    rdi = v3139;

    // 0x1804c68ba: mov ecx, r11d
    rcx = t25;

    // 0x1804c68bd: and ecx, edx
    rcx = t27;

    // 0x1804c68bf: mov r8d, esi
    r8 = t25;

    // 0x1804c68c2: shr r8d, 0xc
    r8 = t28;

    // 0x1804c68c6: mov r15d, r8d
    r15 = t28;

    // 0x1804c68c9: and r15d, edx
    r15 = t29;

    // 0x1804c68d6: mov rbx, rdi
    rbx = v3161;

    // 0x1804c6902: add r8d, eax
    r8 = t28;

    // 0x1804c6905: mov edi, r8d
    rdi = t28;

    // 0x1804c6908: shl edi, 0xc
    rdi = t30;

    // 0x1804c690b: or edi, ecx
    rdi = t31;

    // 0x1804c6910: mov ecx, r8d
    rcx = t28;

    // 0x1804c6913: and ecx, edx
    rcx = t32;

    // 0x1804c6915: shr esi, 0x18
    rsi = t33;

    // 0x1804c6935: seta cl
    rcx = t34;

    // 0x1804c6949: add r14b, sil
    r14 = t35;

    // 0x1804c694c: sub r14b, r10b
    r14 = t35;

    // 0x1804c694f: movzx r12d, r14b
    r12 = t36;

    // 0x1804c6953: mov eax, r12d
    rax = t36;

    // 0x1804c6956: shl eax, 0x18
    rax = t37;

    // 0x1804c695e: and edi, ecx
    rdi = t38;

    // 0x1804c6960: or edi, eax
    rdi = t39;

    // 0x1804c696c: mov rdx, rdi
    rdx = v3445;

    // 0x1804c696f: xor rdx, rax
    rdx = t40;

    // 0x1804c6972: imul rdx, rax
    rdx = t41;

    // 0x1804c6976: mov rcx, rdx
    rcx = v3463;

    // 0x1804c6979: shr rcx, 0x3c
    rcx = t42;

    // 0x1804c697d: mov r10, rdx
    r10 = v3463;

    // 0x1804c6980: shr r10, 0x20
    r10 = t43;

    // 0x1804c6984: shr r10, cl
    r10 = t44;

    // 0x1804c6991: mov rbx, rdi
    rbx = v3445;

    // 0x1804c6994: xor rbx, rsi
    rbx = t45;

    // 0x1804c6997: imul rbx, rsi
    rbx = t46;

    // 0x1804c699b: mov rcx, rbx
    rcx = v3503;

    // 0x1804c699e: shr rcx, 0x3c
    rcx = t47;

    // 0x1804c69a2: mov r14, rbx
    r14 = v3503;

    // 0x1804c69a5: shr r14, 0x20
    r14 = t48;

    // 0x1804c69a9: shr r14, cl
    r14 = t49;

    // 0x1804c69ac: xor r10, rdx
    r10 = t50;

    // 0x1804c69af: imul r10, rax
    r10 = t51;

    // 0x1804c69b3: xor r14, rbx
    r14 = t52;

    // 0x1804c69b6: imul r14, rsi
    r14 = t53;

    // 0x1804c69ba: xor r14, r10
    r14 = t54;

    // 0x1804c69cf: setne cl
    rcx = t55;

    // 0x1804c69d9: sete r15b
    r15 = t56;

    // 0x1804c69eb: mov rdx, rdi
    rdx = v3445;

    // 0x1804c69ee: xor rdx, rax
    rdx = t57;

    // 0x1804c69f1: imul rdx, rax
    rdx = t58;

    // 0x1804c69f5: mov rcx, rdx
    rcx = v3622;

    // 0x1804c69f8: shr rcx, 0x3c
    rcx = t59;

    // 0x1804c69fc: mov rsi, rdx
    rsi = v3622;

    // 0x1804c69ff: shr rsi, 0x20
    rsi = t60;

    // 0x1804c6a03: shr rsi, cl
    rsi = t61;

    // 0x1804c6a06: xor rsi, rdx
    rsi = t62;

    // 0x1804c6a09: imul rsi, rax
    rsi = t63;

    // 0x1804c6a0d: xor rsi, r10
    rsi = t64;

    // 0x1804c6a21: setne cl
    rcx = t65;

    // 0x1804c6a2b: sete dl
    rdx = t66;

    // 0x1804c6a2e: mov ebx, edx
    rbx = t67;

    // 0x1804c6a3a: xor rdi, rax
    rdi = t68;

    // 0x1804c6a3d: imul rdi, rax
    rdi = t69;

    // 0x1804c6a41: mov rcx, rdi
    rcx = v3720;

    // 0x1804c6a44: shr rcx, 0x3c
    rcx = t70;

    // 0x1804c6a48: mov rsi, rdi
    rsi = v3720;

    // 0x1804c6a4b: shr rsi, 0x20
    rsi = t71;

    // 0x1804c6a4f: shr rsi, cl
    rsi = t72;

    // 0x1804c6a52: and ebx, r15d
    rbx = t73;

    // 0x1804c6a58: xor rsi, rdi
    rsi = t74;

    // 0x1804c6a5b: imul rsi, rax
    rsi = t75;

    // 0x1804c6a5f: xor rsi, r10
    rsi = t76;

    // 0x1804c6a71: setne cl
    rcx = t77;

    // 0x1804c6a80: sete al
    rax = t78;

    // 0x1804c6a86: mov ecx, ebx
    rcx = t73;

    // 0x1804c6a88: and ecx, eax
    rcx = t79;

    // 0x1804c6a8a: imul rcx, r9
    rcx = t80;

    // 0x1804c6a8e: add rcx, qword ptr [rbp - 8]
    rcx = t81;

    // 0x1804c6a92: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x1804c6a96: lea r9d, [rax + 8]
    r9 = t82;

    // 0x1804c6a9a: mov r15, qword ptr [rbp - 0x10]
    r15 = v2854;

    // 0x1804c6aa7: and r9d, eax
    r9 = t83;

    // 0x1804c6ab0: setb bl
    rbx = t84;

    // 0x1804c6ab3: add r13d, ebx
    r13 = t85;

    // 0x1804c6ab6: mov rax, r13
    rax = v3884;

    // 0x1804c6ab9: shl rax, 0x15
    rax = t86;

    // 0x1804c6abd: or r9, rax
    r9 = t87;

    // 0x1804c6ac9: sete al
    rax = t88;

    // 0x1804c6acc: and eax, ebx
    rax = t89;

    // 0x1804c6ace: add eax, dword ptr [rbp - 0x28]
    rax = t90;

    // 0x1804c6ad1: or r13d, eax
    r13 = t91;

    // 0x1804c6ad4: shl rax, 0x2a
    rax = t92;

    // 0x1804c6ae2: and r9, rdx
    r9 = t93;

    // 0x1804c6ae5: or r9, rax
    r9 = t94;

    // 0x1804c6aef: sete al
    rax = t95;

    // 0x1804c6af2: and bl, al
    rbx = t96;

    // 0x1804c6af4: xor bl, byte ptr [rbp - 0x48]
    rbx = t97;

    // 0x1804c6af7: movzx eax, bl
    rax = t98;

    // 0x1804c6afa: shl rax, 0x3f
    rax = t99;

    // 0x1804c6afe: btr r9, 0x3f
    r9 = t100;

    // 0x1804c6b03: or r9, rax
    r9 = t101;

    // 0x1804c6b06: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x1804c6b0d: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x1804c6b14: mov rdx, qword ptr [rax + 8]
    rdx = v2059;

    // 0x1804c6b1c: mov rdx, qword ptr [rax + 0x38]
    rdx = v2050;

    // 0x1804c6b24: mov rdx, qword ptr [rax + 0x50]
    rdx = v2234;

    // 0x1804c6b2f: mov rbx, qword ptr [rax + 0x78]
    rbx = v2048;

    // 0x1804c6b33: mov rdx, qword ptr [rax + 0x80]
    rdx = v2049;

    // 0x1804c6b41: mov rdx, qword ptr [rax + 0xa0]
    rdx = v2055;

    // 0x1804c6b4f: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2247;

    // 0x1804c6b5d: mov rdx, qword ptr [rax + 0x120]
    rdx = v2058;

    // 0x1804c6b68: mov rax, qword ptr [rax + 0x138]
    rax = v2053;

    // 0x1804c6b7f: shl r11, 0x20
    r11 = t102;

    // 0x1804c6b83: or r11, rax
    r11 = v4152;

    // 0x1804c6b90: and rcx, r11
    rcx = t103;

    // 0x1804c6b93: shl r8, 0x2c
    r8 = t104;

    // 0x1804c6b97: or rcx, r8
    rcx = t105;

    // 0x1804c6ba4: and rax, rcx
    rax = t106;

    // 0x1804c6ba7: shl r12, 0x38
    r12 = t107;

    // 0x1804c6bab: or rax, r12
    rax = t108;

    // 0x1804c6bb8: mov rdx, rax
    rdx = v4205;

    // 0x1804c6bbb: xor rdx, rdi
    rdx = t109;

    // 0x1804c6bbe: imul rdx, rdi
    rdx = t110;

    // 0x1804c6bc2: mov rcx, rdx
    rcx = v4223;

    // 0x1804c6bc5: shr rcx, 0x3c
    rcx = t111;

    // 0x1804c6bc9: mov rsi, rdx
    rsi = v4223;

    // 0x1804c6bcc: shr rsi, 0x20
    rsi = t112;

    // 0x1804c6bd0: shr rsi, cl
    rsi = t113;

    // 0x1804c6bd3: xor rsi, rdx
    rsi = t114;

    // 0x1804c6be0: mov r11, rax
    r11 = v4205;

    // 0x1804c6be3: xor r11, r8
    r11 = t115;

    // 0x1804c6be6: imul r11, r8
    r11 = t116;

    // 0x1804c6bea: mov rcx, r11
    rcx = v4270;

    // 0x1804c6bed: shr rcx, 0x3c
    rcx = t117;

    // 0x1804c6bf1: mov rdx, r11
    rdx = v4270;

    // 0x1804c6bf4: shr rdx, 0x20
    rdx = t118;

    // 0x1804c6bf8: shr rdx, cl
    rdx = t119;

    // 0x1804c6bfb: imul rsi, rdi
    rsi = t120;

    // 0x1804c6bff: xor rdx, r11
    rdx = t121;

    // 0x1804c6c02: imul rdx, r8
    rdx = t122;

    // 0x1804c6c06: xor rsi, rdx
    rsi = t123;

    // 0x1804c6c13: mov r8, rax
    r8 = v4205;

    // 0x1804c6c16: xor r8, rdi
    r8 = t124;

    // 0x1804c6c19: imul r8, rdi
    r8 = t125;

    // 0x1804c6c1d: mov rcx, r8
    rcx = v4332;

    // 0x1804c6c20: shr rcx, 0x3c
    rcx = t126;

    // 0x1804c6c24: mov r11, r8
    r11 = v4332;

    // 0x1804c6c27: shr r11, 0x20
    r11 = t127;

    // 0x1804c6c2b: shr r11, cl
    r11 = t128;

    // 0x1804c6c38: xor rcx, rsi
    rcx = t129;

    // 0x1804c6c3b: xor r11, r8
    r11 = t130;

    // 0x1804c6c3e: imul r11, rdi
    r11 = t131;

    // 0x1804c6c42: xor r11, rdx
    r11 = t132;

    // 0x1804c6c4f: xor rsi, r11
    rsi = t133;

    // 0x1804c6c52: or rsi, rcx
    rsi = t134;

    // 0x1804c6c5f: xor rax, rdi
    rax = t135;

    // 0x1804c6c62: imul rax, rdi
    rax = t136;

    // 0x1804c6c66: mov rcx, rax
    rcx = v4413;

    // 0x1804c6c69: shr rcx, 0x3c
    rcx = t137;

    // 0x1804c6c6d: mov r8, rax
    r8 = v4413;

    // 0x1804c6c70: shr r8, 0x20
    r8 = t138;

    // 0x1804c6c74: shr r8, cl
    r8 = t139;

    // 0x1804c6c77: xor r8, rax
    r8 = t140;

    // 0x1804c6c7a: imul r8, rdi
    r8 = t141;

    // 0x1804c6c7e: xor r8, rdx
    r8 = t142;

    // 0x1804c6c8b: xor rcx, r8
    rcx = t143;

    // 0x1804c6c92: sub rdx, r9
    rdx = t144;

    // 0x1804c6c95: sub r9, r13
    r9 = t145;

    // 0x1804c6c9a: or rcx, rsi
    rcx = t146;

    // 0x1804c6c9d: setne al
    rax = t147;

    // 0x1804c6ca0: imul rax, rdx
    rax = t148;

    // 0x1804c6ca4: add rax, r9
    rax = t149;

    // 0x1804c6cb1: mov r11, qword ptr [rbp - 0x70]
    r11 = v3161;

    // 0x1804c6cb5: mov rdx, r11
    rdx = v4517;

    // 0x1804c6cb8: xor rdx, rsi
    rdx = v4515;

    // 0x1804c6cbf: mov rcx, rdx
    rcx = v4528;

    // 0x1804c6cc6: mov r8, rdx
    r8 = v4528;

    // 0x1804c6cdd: mov r9, r11
    r9 = v4517;

    // 0x1804c6ce0: xor r9, rdi
    r9 = v4564;

    // 0x1804c6ce7: mov rcx, r9
    rcx = v4575;

    // 0x1804c6cee: mov rdx, r9
    rdx = v4575;

    // 0x1804c6d10: mov r9, r11
    r9 = v4517;

    // 0x1804c6d13: mov r14, r11
    r14 = v4517;

    // 0x1804c6d16: xor r9, rdi
    r9 = v4626;

    // 0x1804c6d1d: mov rcx, r9
    rcx = v4639;

    // 0x1804c6d24: mov r11, r9
    r11 = v4639;

    // 0x1804c6d5c: mov r9, r14
    r9 = v4630;

    // 0x1804c6d5f: xor r9, rdi
    r9 = v4705;

    // 0x1804c6d66: mov rcx, r9
    rcx = v4716;

    // 0x1804c6d6d: mov r11, r9
    r11 = v4716;

    // 0x1804c6da5: mov r9, r14
    r9 = v4630;

    // 0x1804c6da8: xor r9, r8
    r9 = v4792;

    // 0x1804c6daf: mov rcx, r9
    rcx = v4803;

    // 0x1804c6db6: mov r11, r9
    r11 = v4803;

    // 0x1804c6dee: mov r14, qword ptr [rbp - 0x68]
    r14 = v2794;

    // 0x1804c6e03: mov r8, rbx
    r8 = v4070;

    // 0x1804c6e06: xor r8, rdi
    r8 = t150;

    // 0x1804c6e09: imul r8, rdi
    r8 = t151;

    // 0x1804c6e0d: mov rcx, r8
    rcx = v4912;

    // 0x1804c6e10: shr rcx, 0x3c
    rcx = t152;

    // 0x1804c6e14: mov r9, r8
    r9 = v4912;

    // 0x1804c6e17: shr r9, 0x20
    r9 = t153;

    // 0x1804c6e1b: shr r9, cl
    r9 = t154;

    // 0x1804c6e1e: xor r9, r8
    r9 = t155;

    // 0x1804c6e21: imul r9, rdi
    r9 = t156;

    // 0x1804c6e2f: mov r11, rbx
    r11 = v4070;

    // 0x1804c6e32: xor r11, r8
    r11 = t157;

    // 0x1804c6e35: imul r11, r8
    r11 = t158;

    // 0x1804c6e39: mov rcx, r11
    rcx = v4963;

    // 0x1804c6e3c: shr rcx, 0x3c
    rcx = t159;

    // 0x1804c6e40: mov rdi, r11
    rdi = v4963;

    // 0x1804c6e43: shr rdi, 0x20
    rdi = t160;

    // 0x1804c6e47: shr rdi, cl
    rdi = t161;

    // 0x1804c6e4a: xor rdi, r11
    rdi = t162;

    // 0x1804c6e4d: imul rdi, r8
    rdi = t163;

    // 0x1804c6e51: xor rdi, r9
    rdi = t164;

    // 0x1804c6e5e: mov r11, rbx
    r11 = v4070;

    // 0x1804c6e61: mov r15, rbx
    r15 = v4070;

    // 0x1804c6e64: xor r11, r8
    r11 = t165;

    // 0x1804c6e67: imul r11, r8
    r11 = t166;

    // 0x1804c6e6b: mov rcx, r11
    rcx = v5023;

    // 0x1804c6e6e: shr rcx, 0x3c
    rcx = t167;

    // 0x1804c6e72: mov rbx, r11
    rbx = v5023;

    // 0x1804c6e75: shr rbx, 0x20
    rbx = t168;

    // 0x1804c6e79: shr rbx, cl
    rbx = t169;

    // 0x1804c6e86: xor rcx, rdi
    rcx = t170;

    // 0x1804c6e89: xor rbx, r11
    rbx = t171;

    // 0x1804c6e8c: imul rbx, r8
    rbx = t172;

    // 0x1804c6e90: xor rbx, r9
    rbx = t173;

    // 0x1804c6e9d: xor r11, rbx
    r11 = t174;

    // 0x1804c6ea0: or r11, rcx
    r11 = t175;

    // 0x1804c6ead: mov r8, r15
    r8 = v5014;

    // 0x1804c6eb4: xor r8, rdi
    r8 = t176;

    // 0x1804c6eb7: imul r8, rdi
    r8 = t177;

    // 0x1804c6ebb: mov rcx, r8
    rcx = v5117;

    // 0x1804c6ebe: shr rcx, 0x3c
    rcx = t178;

    // 0x1804c6ec2: mov rbx, r8
    rbx = v5117;

    // 0x1804c6ec5: shr rbx, 0x20
    rbx = t179;

    // 0x1804c6ec9: shr rbx, cl
    rbx = t180;

    // 0x1804c6ecc: xor rbx, r8
    rbx = t181;

    // 0x1804c6ecf: imul rbx, rdi
    rbx = t182;

    // 0x1804c6ed3: xor rbx, r9
    rbx = t183;

    // 0x1804c6ee0: xor rcx, rbx
    rcx = t184;

    // 0x1804c6ef6: sub r8, rdx
    r8 = v5193;

    // 0x1804c6efd: or rcx, r11
    rcx = t185;

    // 0x1804c6f10: sete al
    rax = t186;

    // 0x1804c6f15: mov rdi, rax
    rdi = v5231;

    // 0x1804c6f29: mov rsi, r15
    rsi = v5014;

    // 0x1804c6f2c: xor rsi, rax
    rsi = t187;

    // 0x1804c6f2f: imul rsi, rax
    rsi = t188;

    // 0x1804c6f33: mov rcx, rsi
    rcx = v5262;

    // 0x1804c6f36: shr rcx, 0x3c
    rcx = t189;

    // 0x1804c6f3a: mov r11, rsi
    r11 = v5262;

    // 0x1804c6f3d: shr r11, 0x20
    r11 = t190;

    // 0x1804c6f41: shr r11, cl
    r11 = t191;

    // 0x1804c6f44: xor r11, rsi
    r11 = t192;

    // 0x1804c6f47: imul r11, rax
    r11 = t193;

    // 0x1804c6f4b: xor r11, r9
    r11 = t194;

    // 0x1804c6f55: add r8, rdx
    r8 = v4876;

    // 0x1804c6f58: mov rcx, r11
    rcx = v5302;

    // 0x1804c6f5b: sub rcx, r8
    rcx = v5328;

    // 0x1804c6f68: add rsi, rcx
    rsi = t195;

    // 0x1804c6f79: sub r15, r8
    r15 = v5352;

    // 0x1804c6f7c: sub r15, rsi
    r15 = v5354;

    // 0x1804c6f7f: mov rcx, rbx
    rcx = v5214;

    // 0x1804c6f86: add rcx, qword ptr [rbp - 0x38]
    rcx = v4139;

    // 0x1804c6fa1: mov rdi, r9
    rdi = v5389;

    // 0x1804c6fa4: xor rdi, rdx
    rdi = v5396;

    // 0x1804c6fab: mov rcx, rdi
    rcx = v5407;

    // 0x1804c6fb2: mov rbx, rdi
    rbx = v5407;

    // 0x1804c6fc6: mov r13, r9
    r13 = v5389;

    // 0x1804c6fc9: xor r13, r12
    r13 = v5436;

    // 0x1804c6fd0: mov rcx, r13
    rcx = v5447;

    // 0x1804c6fd7: mov r11, r13
    r11 = v5447;

    // 0x1804c6ff9: mov rax, qword ptr [rbp - 0x20]
    rax = v3445;

    // 0x1804c6ffd: xor rax, rdx
    rax = t196;

    // 0x1804c7000: imul rax, rdx
    rax = t197;

    // 0x1804c7004: mov rcx, rax
    rcx = v5509;

    // 0x1804c7007: shr rcx, 0x3c
    rcx = t198;

    // 0x1804c700b: mov rdi, rax
    rdi = v5509;

    // 0x1804c700e: shr rdi, 0x20
    rdi = t199;

    // 0x1804c7012: shr rdi, cl
    rdi = t200;

    // 0x1804c7015: xor rdi, rax
    rdi = t201;

    // 0x1804c7018: imul rdi, rdx
    rdi = t202;

    // 0x1804c701c: xor rdi, r10
    rdi = t203;

    // 0x1804c702c: add rdx, rdi
    rdx = t204;

    // 0x1804c702f: mov r13, qword ptr [rbp - 0x10]
    r13 = v2854;

    // 0x1804c7047: sub rbx, r8
    rbx = v5598;

    // 0x1804c704a: sub rbx, rsi
    rbx = v5605;

    // 0x1804c704d: sub rbx, r15
    rbx = v5613;

    // 0x1804c7050: add rdx, rbx
    rdx = t205;

    // 0x1804c705d: mov r10, r9
    r10 = v5389;

    // 0x1804c7060: xor r10, rdi
    r10 = v5637;

    // 0x1804c7067: mov rcx, r10
    rcx = v5648;

    // 0x1804c706e: mov r12, r10
    r12 = v5648;

    // 0x1804c70a7: mov r10, r9
    r10 = v5389;

    // 0x1804c70aa: xor r10, rdi
    r10 = v5734;

    // 0x1804c70b1: mov rcx, r10
    rcx = v5745;

    // 0x1804c70b8: mov r12, r10
    r12 = v5745;

    // 0x1804c70f5: xor r9, r10
    r9 = v5831;

    // 0x1804c70fc: mov rcx, r9
    rcx = v5840;

    // 0x1804c7103: mov r12, r9
    r12 = v5840;

    // 0x1804c7137: mov ecx, dword ptr [rbp - 0x58]
    rcx = t73;

    // 0x1804c714b: mov r11, qword ptr [rbp - 0x70]
    r11 = v3161;

    // 0x1804c714f: mov r10, r11
    r10 = v5951;

    // 0x1804c7152: xor r10, r9
    r10 = v5949;

    // 0x1804c7159: mov rcx, r10
    rcx = v5962;

    // 0x1804c7160: mov rdi, r10
    rdi = v5962;

    // 0x1804c716f: mov rbx, rax
    rbx = v5998;

    // 0x1804c7187: mov r10, r11
    r10 = v5951;

    // 0x1804c718a: mov rax, r11
    rax = v5951;

    // 0x1804c718d: xor r10, r9
    r10 = v6029;

    // 0x1804c7194: mov rcx, r10
    rcx = v6042;

    // 0x1804c719b: mov r11, r10
    r11 = v6042;

    // 0x1804c71cf: mov r10, rax
    r10 = v6033;

    // 0x1804c71d2: xor r10, r9
    r10 = v6112;

    // 0x1804c71d9: mov rcx, r10
    rcx = v6123;

    // 0x1804c71e0: mov r11, r10
    r11 = v6123;

    // 0x1804c7215: mov r11, rax
    r11 = v6033;

    // 0x1804c7218: mov r13, rax
    r13 = v6033;

    // 0x1804c721b: xor r11, r10
    r11 = v6196;

    // 0x1804c7222: mov rcx, r11
    rcx = v6209;

    // 0x1804c7229: mov r14, r11
    r14 = v6209;

    // 0x1804c7255: mov r11, rax
    r11 = v6270;

    // 0x1804c7262: mov r10, r13
    r10 = v6200;

    // 0x1804c7265: xor r10, r9
    r10 = v6279;

    // 0x1804c726c: mov rcx, r10
    rcx = v6290;

    // 0x1804c7273: mov rax, r10
    rax = v6290;

    // 0x1804c728e: mov rcx, rax
    rcx = v6337;

    // 0x1804c7291: sub rcx, r8
    rcx = v6355;

    // 0x1804c7294: sub rcx, rsi
    rcx = v6357;

    // 0x1804c7297: sub rcx, r15
    rcx = v6365;

    // 0x1804c729a: sub rcx, rdx
    rcx = v6373;

    // 0x1804c72aa: add r8, qword ptr [rbp - 0x48]
    r8 = v4018;

    // 0x1804c72ae: add r8, rsi
    r8 = v6399;

    // 0x1804c72b1: add r8, r15
    r8 = v6407;

    // 0x1804c72b4: add r8, rdx
    r8 = v6415;

    // 0x1804c72c8: mov r13, r11
    r13 = v6319;

    // 0x1804c72d2: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5214;

    // 0x1804c72e6: mov r9, rdx
    r9 = v6460;

    // 0x1804c72e9: xor r9, rsi
    r9 = v6467;

    // 0x1804c72f0: mov rcx, r9
    rcx = v6478;

    // 0x1804c72f7: mov r8, r9
    r8 = v6478;

    // 0x1804c7301: add rax, rdi
    rax = v6433;

    // 0x1804c7312: xor rdx, rdi
    rdx = v6526;

    // 0x1804c7319: mov rcx, rdx
    rcx = v6535;

    // 0x1804c7320: mov r14, rdx
    r14 = v6535;

    // 0x1804c7355: mov r15, qword ptr [rbp - 0x60]
    r15 = v4124;

    // 0x1804c7359: mov esi, r15d
    rsi = t206;

    // 0x1804c7361: and esi, edx
    rsi = t207;

    // 0x1804c7363: lea eax, [rcx + r15]
    rax = t208;

    // 0x1804c7367: and eax, edx
    rax = t209;

    // 0x1804c7369: mov rdi, r15
    rdi = v6612;

    // 0x1804c736c: shr rdi, 0x15
    rdi = t210;

    // 0x1804c7370: mov ebx, edi
    rbx = t211;

    // 0x1804c7372: and ebx, edx
    rbx = t212;

    // 0x1804c737a: mov r8, rcx
    r8 = v6604;

    // 0x1804c7385: seta dl
    rdx = t213;

    // 0x1804c7388: add r8d, edx
    r8 = t214;

    // 0x1804c738b: add edi, r8d
    rdi = t215;

    // 0x1804c738e: mov r10d, edi
    r10 = t215;

    // 0x1804c7391: shl rdi, 0x15
    rdi = t216;

    // 0x1804c7395: or rax, rdi
    rax = t217;

    // 0x1804c7398: and r10d, r12d
    r10 = t218;

    // 0x1804c739b: mov r9, r15
    r9 = v6612;

    // 0x1804c739e: shr r9, 0x2a
    r9 = t219;

    // 0x1804c73a2: mov edi, r9d
    rdi = t220;

    // 0x1804c73a5: and edi, r12d
    rdi = t221;

    // 0x1804c73a8: mov r11, rcx
    r11 = v6604;

    // 0x1804c73b4: seta sil
    rsi = t222;

    // 0x1804c73c1: sete bl
    rbx = t223;

    // 0x1804c73c4: mov r8d, ebx
    r8 = t224;

    // 0x1804c73c7: and r8d, edx
    r8 = t225;

    // 0x1804c73ca: or r8d, esi
    r8 = t226;

    // 0x1804c73cd: add r8d, r11d
    r8 = t227;

    // 0x1804c73d0: add r9d, r8d
    r9 = t228;

    // 0x1804c73d3: mov r10d, r9d
    r10 = t228;

    // 0x1804c73d6: shl r9, 0x2a
    r9 = t229;

    // 0x1804c73e4: and rax, r11
    rax = t230;

    // 0x1804c73e7: or rax, r9
    rax = t231;

    // 0x1804c73ea: shr r15, 0x3f
    r15 = t232;

    // 0x1804c73f2: xor r15d, ecx
    r15 = t233;

    // 0x1804c73f5: and r10d, r12d
    r10 = t234;

    // 0x1804c73fb: seta cl
    rcx = t235;

    // 0x1804c73fe: and bl, dl
    rbx = t236;

    // 0x1804c7400: or sil, bl
    rsi = t237;

    // 0x1804c740a: sete dl
    rdx = t238;

    // 0x1804c740d: and dl, sil
    rdx = t239;

    // 0x1804c7410: or dl, cl
    rdx = t240;

    // 0x1804c7412: xor dl, r15b
    rdx = t241;

    // 0x1804c7415: movzx ecx, dl
    rcx = t242;

    // 0x1804c7418: shl rcx, 0x3f
    rcx = t243;

    // 0x1804c741c: btr rax, 0x3f
    rax = t244;

    // 0x1804c7421: or rax, rcx
    rax = t245;

    // 0x1804c7424: mov r8, rax
    r8 = v6950;

    // 0x1804c7427: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2824;

    // 0x1804c742e: or rcx, r13
    rcx = v6959;

    // 0x1804c7431: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5816;

    // 0x1804c743b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5911;

    // 0x1804c7446: or rsi, rdx
    rsi = v6979;

    // 0x1804c7449: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3799;

    // 0x1804c7450: or rdx, qword ptr [rbp - 0xc0]
    rdx = t246;

    // 0x1804c7457: mov rax, qword ptr [rbp - 0xb8]
    rax = v3693;

    // 0x1804c745e: or rax, rdx
    rax = t247;

    // 0x1804c7461: or rax, rsi
    rax = t248;

    // 0x1804c7464: mov r11, rax
    r11 = v7011;

    // 0x1804c746e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2794;

    // 0x1804c747c: or rdx, rcx
    rdx = v6961;

    // 0x1804c747f: or rdx, qword ptr [rbp - 0x18]
    rdx = v7046;

    // 0x1804c748d: imul rcx, rdx
    rcx = v7060;

    // 0x1804c749e: imul rax, qword ptr [rbp - 0x30]
    rax = v4044;

    // 0x1804c74c7: mov rax, qword ptr [rbp - 0x28]
    rax = v4111;

    // 0x1804c74cb: and ecx, eax
    rcx = t249;

    // 0x1804c74cd: add ecx, ecx
    rcx = t250;

    // 0x1804c74cf: lea r9d, [r10 + rax]
    r9 = t251;

    // 0x1804c74d3: mov rbx, rax
    rbx = v7112;

    // 0x1804c74d6: mov esi, r9d
    rsi = t251;

    // 0x1804c74d9: sub r9d, ecx
    r9 = t252;

    // 0x1804c74dc: mov rcx, rax
    rcx = v7112;

    // 0x1804c74df: shr rcx, 0x14
    rcx = t253;

    // 0x1804c74e3: mov rdx, r10
    rdx = v7102;

    // 0x1804c74ea: and ecx, edx
    rcx = t254;

    // 0x1804c74ec: mov rax, qword ptr [rbp - 0x40]
    rax = v4031;

    // 0x1804c74f7: sub rax, r8
    rax = t255;

    // 0x1804c74fa: imul rax, r11
    rax = t256;

    // 0x1804c74fe: add rax, r8
    rax = t257;

    // 0x1804c752d: mov rdx, rax
    rdx = v7239;

    // 0x1804c7530: xor rdx, rbx
    rdx = t258;

    // 0x1804c7544: mov r15, qword ptr [rbp - 0x50]
    r15 = v5014;

    // 0x1804c7548: imul rdi, r15
    rdi = t259;

    // 0x1804c754c: sub r15, rdx
    r15 = t260;

    // 0x1804c7553: mov rax, qword ptr [rbp - 8]
    rax = v5175;

    // 0x1804c7557: or rax, qword ptr [rbp - 0xa0]
    rax = v5231;

    // 0x1804c756d: add rax, rdx
    rax = v7260;

    // 0x1804c7570: sub rdi, rax
    rdi = t261;

    // 0x1804c757f: add rax, rdi
    rax = v7340;

    // 0x1804c7593: and esi, eax
    rsi = t262;

    // 0x1804c7595: and r9d, eax
    r9 = t263;

    // 0x1804c7598: mov rdx, rbx
    rdx = v7134;

    // 0x1804c759b: shr rdx, 0x15
    rdx = t264;

    // 0x1804c759f: mov r8, r10
    r8 = v7102;

    // 0x1804c75ac: add r8d, edx
    r8 = t265;

    // 0x1804c75b3: seta al
    rax = t266;

    // 0x1804c75bb: seta dil
    rdi = t267;

    // 0x1804c75c2: add r8d, eax
    r8 = t268;

    // 0x1804c75c5: mov r11d, r8d
    r11 = t268;

    // 0x1804c75c8: sub r8d, ecx
    r8 = t269;

    // 0x1804c75cb: sub r8d, edi
    r8 = t270;

    // 0x1804c75ce: mov r14d, r8d
    r14 = t270;

    // 0x1804c75d1: shl r8, 0x15
    r8 = t271;

    // 0x1804c75d5: or r9, r8
    r9 = t272;

    // 0x1804c75d8: mov rdi, rbx
    rdi = v7134;

    // 0x1804c75db: shr rdi, 0x29
    rdi = t273;

    // 0x1804c75df: mov rsi, r10
    rsi = v7102;

    // 0x1804c75e6: and edi, esi
    rdi = t274;

    // 0x1804c75ef: and r11d, r12d
    r11 = t275;

    // 0x1804c75f2: and r14d, r12d
    r14 = t276;

    // 0x1804c75f5: mov rsi, rbx
    rsi = v7134;

    // 0x1804c75f8: shr rsi, 0x2a
    rsi = t277;

    // 0x1804c7603: mov r8, r10
    r8 = v7102;

    // 0x1804c7613: add r8d, esi
    r8 = t278;

    // 0x1804c761c: seta r15b
    r15 = t279;

    // 0x1804c7623: add edx, eax
    rdx = t280;

    // 0x1804c762d: sete dil
    rdi = t281;

    // 0x1804c7631: mov esi, edi
    rsi = t282;

    // 0x1804c7633: and esi, eax
    rsi = t283;

    // 0x1804c7635: or esi, r15d
    rsi = t284;

    // 0x1804c763e: seta r13b
    r13 = t285;

    // 0x1804c7642: mov edx, dword ptr [rbp - 0x30]
    rdx = t286;

    // 0x1804c7645: add ecx, edx
    rcx = t287;

    // 0x1804c7647: neg ecx
    rcx = t288;

    // 0x1804c7651: sete bl
    rbx = t289;

    // 0x1804c765e: and r9, rax
    r9 = t290;

    // 0x1804c7661: mov ecx, ebx
    rcx = t291;

    // 0x1804c7663: and ecx, edx
    rcx = t292;

    // 0x1804c7665: or ecx, r13d
    rcx = t293;

    // 0x1804c7668: add r8d, esi
    r8 = t294;

    // 0x1804c766b: mov r14d, r8d
    r14 = t294;

    // 0x1804c766e: and r14d, r12d
    r14 = t295;

    // 0x1804c7671: mov r11, qword ptr [rbp - 0xd0]
    r11 = v7558;

    // 0x1804c7678: sub r8d, r11d
    r8 = t296;

    // 0x1804c767b: sub r8d, ecx
    r8 = t297;

    // 0x1804c767e: and r12d, r8d
    r12 = t298;

    // 0x1804c7681: shl r8, 0x2a
    r8 = t299;

    // 0x1804c7685: or r9, r8
    r9 = t300;

    // 0x1804c7688: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4111;

    // 0x1804c768c: mov rax, rdx
    rax = v7857;

    // 0x1804c768f: shr rax, 0x3f
    rax = t301;

    // 0x1804c7693: mov r8, r10
    r8 = v7102;

    // 0x1804c769a: xor eax, r8d
    rax = t302;

    // 0x1804c769d: mov r8, rdx
    r8 = v7857;

    // 0x1804c76a0: shr r8, 0x3e
    r8 = t303;

    // 0x1804c76ab: xor r8d, eax
    r8 = t302;

    // 0x1804c76b2: seta al
    rax = t304;

    // 0x1804c76b5: and dil, byte ptr [rbp - 0x74]
    rdi = t305;

    // 0x1804c76b9: or r15b, dil
    r15 = t306;

    // 0x1804c76bc: add esi, dword ptr [rbp - 0xd8]
    rsi = t307;

    // 0x1804c76c8: sete dl
    rdx = t308;

    // 0x1804c76cb: and dl, r15b
    rdx = t309;

    // 0x1804c76ce: or dl, al
    rdx = t310;

    // 0x1804c76d0: xor dl, r8b
    rdx = t311;

    // 0x1804c76d6: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x1804c76dd: mov rax, qword ptr [rbp - 0x10]
    rax = v6507;

    // 0x1804c76e5: mov rax, qword ptr [rbp - 0xe0]
    rax = v7198;

    // 0x1804c76f1: seta al
    rax = t312;

    // 0x1804c76f4: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7076;

    // 0x1804c7700: and bl, byte ptr [rbp - 0x30]
    rbx = t313;

    // 0x1804c7703: or r13b, bl
    r13 = t314;

    // 0x1804c7706: add ecx, r11d
    rcx = t315;

    // 0x1804c7709: neg ecx
    rcx = t316;

    // 0x1804c7711: sete cl
    rcx = t317;

    // 0x1804c7714: and cl, r13b
    rcx = t318;

    // 0x1804c7717: or cl, al
    rcx = t319;

    // 0x1804c7719: xor cl, dl
    rcx = t320;

    // 0x1804c771b: movzx eax, cl
    rax = t321;

    // 0x1804c771e: shl rax, 0x3f
    rax = t322;

    // 0x1804c7722: btr r9, 0x3f
    r9 = t323;

    // 0x1804c7727: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7371;

    // 0x1804c772e: sub r9, rcx
    r9 = t324;

    // 0x1804c7731: add r9, rax
    r9 = t325;

    // 0x1804c7734: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7356;

    // 0x1804c773b: add rdx, qword ptr [rbp - 0xf8]
    rdx = v7325;

    // 0x1804c7742: mov rax, qword ptr [rbp - 0x50]
    rax = v7286;

    // 0x1804c7746: sub rax, rdx
    rax = v8133;

    // 0x1804c7749: mov r10, qword ptr [rbp - 0x18]
    r10 = v5998;

    // 0x1804c7751: add rcx, r9
    rcx = v8105;

    // 0x1804c7754: sub rax, r9
    rax = v8135;

    // 0x1804c7757: mov r15, qword ptr [rbp - 0x128]
    r15 = v6319;

    // 0x1804c7762: add rax, rcx
    rax = v8149;

    // 0x1804c776a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4031;

    // 0x1804c776e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4072;

    // 0x1804c7775: sub rsi, rdx
    rsi = t326;

    // 0x1804c7778: mov rax, qword ptr [rbp - 8]
    rax = v7307;

    // 0x1804c777c: mov r11, qword ptr [rbp - 0x20]
    r11 = v5581;

    // 0x1804c7780: or rax, r11
    rax = v8204;

    // 0x1804c7783: mov rcx, rax
    rcx = v8206;

    // 0x1804c778a: sub rsi, rcx
    rsi = v8194;

    // 0x1804c778d: add rcx, rdx
    rcx = v8190;

    // 0x1804c7790: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6957;

    // 0x1804c7797: sub rdi, rcx
    rdi = t327;

    // 0x1804c779e: add rcx, rdi
    rcx = v8227;

    // 0x1804c77a1: sub rsi, rdi
    rsi = v8219;

    // 0x1804c77a8: add rsi, rcx
    rsi = v8249;

    // 0x1804c77b3: mov ecx, edx
    rcx = t328;

    // 0x1804c77b5: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4085;

    // 0x1804c77bc: sub rdx, rcx
    rdx = t329;

    // 0x1804c77bf: imul rdx, qword ptr [rbp - 0x110]
    rdx = t330;

    // 0x1804c77c7: add rdx, rcx
    rdx = t331;

    // 0x1804c77dc: mov r13, qword ptr [rbp - 0x68]
    r13 = v2794;

    // 0x1804c77e3: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4098;

    // 0x1804c77ea: sub rdx, rdi
    rdx = t332;

    // 0x1804c77f7: add rcx, rdx
    rcx = t333;

    // 0x1804c77fa: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5719;

    // 0x1804c7804: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5911;

    // 0x1804c7815: mov r8, rsi
    r8 = v8373;

    // 0x1804c7818: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3799;

    // 0x1804c781f: or sil, byte ptr [rbp - 0xc0]
    rsi = t334;

    // 0x1804c7826: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3693;

    // 0x1804c782d: or dl, sil
    rdx = t335;

    // 0x1804c7830: or dl, r8b
    rdx = t336;

    // 0x1804c7833: movzx edx, dl
    rdx = t337;

    // 0x1804c7840: add rdx, rdi
    rdx = v8335;

    // 0x1804c784b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7260;

    // 0x1804c7852: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4111;

    // 0x1804c7856: sub rdi, rcx
    rdi = t338;

    // 0x1804c7859: mov rdx, r15
    rdx = v8165;

    // 0x1804c785c: or rdx, rax
    rdx = v8206;

    // 0x1804c785f: or rdx, r10
    rdx = v8143;

    // 0x1804c7866: add rdx, rcx
    rdx = v8448;

    // 0x1804c7869: mov r10, qword ptr [rbp - 0x70]
    r10 = v3161;

    // 0x1804c786d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7219;

    // 0x1804c7888: mov r14, qword ptr [rbp - 0x98]
    r14 = v5214;

    // 0x1804c7907: add rcx, rax
    rcx = v8490;

    // 0x1804c791a: sub r10, rax
    r10 = v8502;

    // 0x1804c791d: add rax, qword ptr [rbp - 0x60]
    rax = v7239;

    // 0x1804c7921: mov r11, qword ptr [rbp - 0x18]
    r11 = v5998;

    // 0x1804c7929: sub r10, rsi
    r10 = v8729;

    // 0x1804c792c: add rax, rsi
    rax = v8737;

    // 0x1804c7933: add rax, r10
    rax = v8759;

    // 0x1804c794b: mov r8, qword ptr [rbp - 0x48]
    r8 = v4018;

    // 0x1804c794f: mov rcx, r8
    rcx = v8799;

    // 0x1804c7966: mov r9, qword ptr [rbp - 0x20]
    r9 = v5581;

    // 0x1804c796e: sub rcx, rdx
    rcx = v8821;

    // 0x1804c797e: add rdx, rax
    rdx = v8792;

    // 0x1804c7992: add rax, rsi
    rax = v8863;

    // 0x1804c79a7: add rax, qword ptr [rbp - 0x130]
    rax = t339;

    // 0x1804c79b6: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4057;

    // 0x1804c79bd: mov rdx, r8
    rdx = v8799;

    // 0x1804c79d0: add rcx, rax
    rcx = v8922;

    // 0x1804c79e5: mov rcx, qword ptr [rbp - 8]
    rcx = v7307;

    // 0x1804c7a0c: lea rdx, [r8 + rcx]
    rdx = v8971;

    // 0x1804c7a14: sub r8, rdx
    r8 = v8967;

    // 0x1804c7a21: add rsi, r8
    rsi = v8987;

    // 0x1804c7a28: sub r8, rsi
    r8 = v8979;

    // 0x1804c7a2b: add r8, rcx
    r8 = v8971;

    // 0x1804c7a32: add rax, rdi
    rax = v8908;

    // 0x1804c7a35: add rax, rdx
    rax = v9021;

    // 0x1804c7a38: add rax, rsi
    rax = v9029;

    // 0x1804c7a3b: add rax, r8
    rax = v9037;

    // 0x1804c7a56: pop rbp
    rbp = v2057;

    // 0x1803ee951: mov rsp, r12
    rsp = v7986;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8001;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8016;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8171;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8269;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8305;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8429;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8480;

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
    rax = v8771;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v9111;

    // 0x180198970: mov r8, rcx
    r8 = v9111;

    // 0x180198973: imul r8, rax
    r8 = t340;

    // 0x180198977: mov r14, r8
    r14 = v9249;

    // 0x18019897a: shr r14, 0x20
    r14 = t341;

    // 0x18019897e: mov rcx, r8
    rcx = v9249;

    // 0x180198981: shr rcx, 0x3c
    rcx = t342;

    // 0x180198985: shr r14, cl
    r14 = t343;

    // 0x180198988: mov rsi, rdx
    rsi = v9113;

    // 0x18019898b: xor r14, r8
    r14 = t344;

    // 0x18019898e: imul r14, rax
    r14 = t345;

    // 0x180198992: xor r14, rdi
    r14 = t346;

    // 0x18019899f: imul rax, r14
    rax = t347;

    // 0x1801989aa: neg rax
    rax = t348;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t349;

    // 0x1801989c6: neg rax
    rax = t350;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t351;

    // 0x1801989e2: neg rax
    rax = t352;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t353;

    // 0x180198a01: xor r8, rdi
    r8 = t354;

    // 0x180198a04: xor r8, rax
    r8 = t355;

    // 0x180198a11: imul rax, r14
    rax = t356;

    // 0x180198a1c: sub r9, rax
    r9 = t357;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t358;
    *(uint8_t*)0x7fff001fee4e = t359;
    *(uint8_t*)0x7fff001fee4d = t360;
    *(uint8_t*)0x7fff001fee4c = t361;
    *(uint8_t*)0x7fff001fee4b = t362;
    *(uint8_t*)0x7fff001fee4a = t363;
    *(uint8_t*)0x7fff001fee49 = t364;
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
    *(uint8_t*)0x7fff001fee7f = t365;
    *(uint8_t*)0x7fff001fee7e = t366;
    *(uint8_t*)0x7fff001fee7d = t367;
    *(uint8_t*)0x7fff001fee7c = t368;
    *(uint8_t*)0x7fff001fee7b = t369;
    *(uint8_t*)0x7fff001fee7a = t370;
    *(uint8_t*)0x7fff001fee79 = t371;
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
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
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
    *(uint8_t*)0x7fff001feebf = t379;
    *(uint8_t*)0x7fff001feebe = t380;
    *(uint8_t*)0x7fff001feebd = t381;
    *(uint8_t*)0x7fff001feebc = t382;
    *(uint8_t*)0x7fff001feebb = t383;
    *(uint8_t*)0x7fff001feeba = t384;
    *(uint8_t*)0x7fff001feeb9 = t385;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t386;
    *(uint8_t*)0x7fff001feec6 = t387;
    *(uint8_t*)0x7fff001feec5 = t388;
    *(uint8_t*)0x7fff001feec4 = t389;
    *(uint8_t*)0x7fff001feec3 = t390;
    *(uint8_t*)0x7fff001feec2 = t391;
    *(uint8_t*)0x7fff001feec1 = t392;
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
    *(uint8_t*)0x7fff001feee7 = t393;
    *(uint8_t*)0x7fff001feee6 = t394;
    *(uint8_t*)0x7fff001feee5 = t395;
    *(uint8_t*)0x7fff001feee4 = t396;
    *(uint8_t*)0x7fff001feee3 = t397;
    *(uint8_t*)0x7fff001feee2 = t398;
    *(uint8_t*)0x7fff001feee1 = t399;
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
    *(uint8_t*)0x7fff001feeff = t400;
    *(uint8_t*)0x7fff001feefe = t401;
    *(uint8_t*)0x7fff001feefd = t402;
    *(uint8_t*)0x7fff001feefc = t403;
    *(uint8_t*)0x7fff001feefb = t404;
    *(uint8_t*)0x7fff001feefa = t405;
    *(uint8_t*)0x7fff001feef9 = t406;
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
    *(uint8_t*)0x7fff001fef0f = t407;
    *(uint8_t*)0x7fff001fef0e = t408;
    *(uint8_t*)0x7fff001fef0d = t409;
    *(uint8_t*)0x7fff001fef0c = t410;
    *(uint8_t*)0x7fff001fef0b = t411;
    *(uint8_t*)0x7fff001fef0a = t412;
    *(uint8_t*)0x7fff001fef09 = t413;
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
    *(uint8_t*)0x7fff001fef37 = t414;
    *(uint8_t*)0x7fff001fef36 = t415;
    *(uint8_t*)0x7fff001fef35 = t416;
    *(uint8_t*)0x7fff001fef34 = t417;
    *(uint8_t*)0x7fff001fef33 = t418;
    *(uint8_t*)0x7fff001fef32 = t419;
    *(uint8_t*)0x7fff001fef31 = t420;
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
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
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
    *(uint8_t*)0x7fff001fef7f = t428;
    *(uint8_t*)0x7fff001fef7e = t429;
    *(uint8_t*)0x7fff001fef7d = t430;
    *(uint8_t*)0x7fff001fef7c = t431;
    *(uint8_t*)0x7fff001fef7b = t432;
    *(uint8_t*)0x7fff001fef7a = t433;
    *(uint8_t*)0x7fff001fef79 = t434;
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
    *(uint8_t*)0x7fff001fefbf = t435;
    *(uint8_t*)0x7fff001fefbe = t436;
    *(uint8_t*)0x7fff001fefbd = t437;
    *(uint8_t*)0x7fff001fefbc = t438;
    *(uint8_t*)0x7fff001fefbb = t439;
    *(uint8_t*)0x7fff001fefba = t440;
    *(uint8_t*)0x7fff001fefb9 = t441;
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

    // 0x1803ab5dc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18010c933: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18010c944: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804c67a3: push rbp
    *(uint8_t*)0x7fff001fee37 = t435;
    *(uint8_t*)0x7fff001fee36 = t436;
    *(uint8_t*)0x7fff001fee35 = t437;
    *(uint8_t*)0x7fff001fee34 = t438;
    *(uint8_t*)0x7fff001fee33 = t439;
    *(uint8_t*)0x7fff001fee32 = t440;
    *(uint8_t*)0x7fff001fee31 = t441;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804c67be: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x98;
    *(uint8_t*)0x7fff001fedce = 0x29;
    *(uint8_t*)0x7fff001fedcd = 0x49;
    *(uint8_t*)0x7fff001fedcc = 0x38;
    *(uint8_t*)0x7fff001fedcb = 0x78;
    *(uint8_t*)0x7fff001fedca = 0x69;
    *(uint8_t*)0x7fff001fedc9 = 0xb9;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1804c67ce: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xbf0e1978580e8a7b;

    // 0x1804c67d4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2824;

    // 0x1804c67e7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xbf0e1978580e8a7c;

    // 0x1804c67ed: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x1804c6802: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2875;

    // 0x1804c6806: lea r9d, [rsi + 4]
    *(bytes<0>*)<sym> = t442;

    // 0x1804c680f: and r9d, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x1804c681b: cmp r9d, 4
    *(bytes<0>*)<sym> = t444;

    // 0x1804c6822: lea eax, [rcx + r13]
    *(bytes<0>*)<sym> = t445;

    // 0x1804c6836: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t446;
    *(uint8_t*)0x7fff001fedf6 = t447;
    *(uint8_t*)0x7fff001fedf5 = t448;
    *(uint8_t*)0x7fff001fedf4 = t449;
    *(uint8_t*)0x7fff001fedf3 = t450;
    *(uint8_t*)0x7fff001fedf2 = t451;
    *(uint8_t*)0x7fff001fedf1 = t452;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1804c6841: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t453;
    *(uint8_t*)0x7fff001fee0e = t454;
    *(uint8_t*)0x7fff001fee0d = t455;
    *(uint8_t*)0x7fff001fee0c = t456;
    *(uint8_t*)0x7fff001fee0b = t457;
    *(uint8_t*)0x7fff001fee0a = t458;
    *(uint8_t*)0x7fff001fee09 = t459;
    *(uint64_t*)0x7fff001fee08 = v2967;

    // 0x1804c6847: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t460;

    // 0x1804c684f: and edx, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x1804c6851: add edx, esi
    *(bytes<0>*)<sym> = t462;

    // 0x1804c6853: or eax, edx
    *(bytes<0>*)<sym> = t463;

    // 0x1804c6870: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t464;
    *(uint8_t*)0x7fff001fedee = t465;
    *(uint8_t*)0x7fff001feded = t466;
    *(uint8_t*)0x7fff001fedec = t467;
    *(uint8_t*)0x7fff001fedeb = t468;
    *(uint8_t*)0x7fff001fedea = t469;
    *(uint8_t*)0x7fff001fede9 = t470;
    *(uint64_t*)0x7fff001fede8 = v3053;

    // 0x1804c6874: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t471;

    // 0x1804c6880: movzx eax, cl
    *(bytes<0>*)<sym> = t472;
    *(bytes<0>*)<sym> = t473;

    // 0x1804c6892: mov esi, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t474;

    // 0x1804c68a1: and eax, edx
    *(bytes<0>*)<sym> = t475;

    // 0x1804c68bd: and ecx, edx
    *(bytes<0>*)<sym> = t475;

    // 0x1804c68c2: shr r8d, 0xc
    *(bytes<0>*)<sym> = t476;

    // 0x1804c68c9: and r15d, edx
    *(bytes<0>*)<sym> = t477;

    // 0x1804c68cc: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1804c68d9: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3161;

    // 0x1804c68e4: test r14d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c68f2: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c6908: shl edi, 0xc
    *(bytes<0>*)<sym> = t478;

    // 0x1804c690b: or edi, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x1804c6913: and ecx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x1804c6915: shr esi, 0x18
    *(bytes<0>*)<sym> = t480;

    // 0x1804c691d: test r12d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c6931: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c6938: test eax, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c694f: movzx r12d, r14b
    *(bytes<0>*)<sym> = t481;
    *(bytes<0>*)<sym> = t482;

    // 0x1804c6956: shl eax, 0x18
    *(bytes<0>*)<sym> = t483;

    // 0x1804c695e: and edi, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x1804c6960: or edi, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1804c69cc: cmp r14, rax
    *(bytes<0>*)<sym> = t486;

    // 0x1804c69d2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3585;

    // 0x1804c69e7: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t487;
    *(uint8_t*)0x7fff001fee16 = t488;
    *(uint8_t*)0x7fff001fee15 = t489;
    *(uint8_t*)0x7fff001fee14 = t490;
    *(uint8_t*)0x7fff001fee13 = t491;
    *(uint8_t*)0x7fff001fee12 = t492;
    *(uint8_t*)0x7fff001fee11 = t493;
    *(uint64_t*)0x7fff001fee10 = v3445;

    // 0x1804c6a1e: cmp rsi, rax
    *(bytes<0>*)<sym> = t494;

    // 0x1804c6a24: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3693;

    // 0x1804c6a2e: mov ebx, edx
    *(bytes<0>*)<sym> = t495;

    // 0x1804c6a52: and ebx, r15d
    *(bytes<0>*)<sym> = t496;

    // 0x1804c6a55: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = t497;
    *(uint8_t*)0x7fff001fedda = t498;
    *(uint8_t*)0x7fff001fedd9 = t499;
    *(uint32_t*)0x7fff001fedd8 = v3749;

    // 0x1804c6a6e: cmp rsi, rax
    *(bytes<0>*)<sym> = t500;

    // 0x1804c6a74: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3799;

    // 0x1804c6a83: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = t501;

    // 0x1804c6a88: and ecx, eax
    *(bytes<0>*)<sym> = t502;

    // 0x1804c6a96: lea r9d, [rax + 8]
    *(bytes<0>*)<sym> = t503;

    // 0x1804c6aa7: and r9d, eax
    *(bytes<0>*)<sym> = t504;

    // 0x1804c6aac: cmp r9d, 8
    *(bytes<0>*)<sym> = t505;

    // 0x1804c6ab3: add r13d, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x1804c6ac2: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t507;

    // 0x1804c6acc: and eax, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x1804c6ace: add eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t509;

    // 0x1804c6ad1: or r13d, eax
    *(bytes<0>*)<sym> = t510;

    // 0x1804c6ae8: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t511;

    // 0x1804c6af7: movzx eax, bl
    *(bytes<0>*)<sym> = t512;
    *(bytes<0>*)<sym> = t513;

    // 0x1804c6b10: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xe5;
    *(uint8_t*)0x7fff001fedee = 0x9f;
    *(uint8_t*)0x7fff001feded = 0x4b;
    *(uint8_t*)0x7fff001fedec = 0x3a;
    *(uint8_t*)0x7fff001fedeb = 0x72;
    *(uint8_t*)0x7fff001fedea = 0x8;
    *(uint8_t*)0x7fff001fede9 = 0x4b;
    *(uint64_t*)0x7fff001fede8 = v4018;

    // 0x1804c6b18: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t514;
    *(uint8_t*)0x7fff001fedf6 = t515;
    *(uint8_t*)0x7fff001fedf5 = t516;
    *(uint8_t*)0x7fff001fedf4 = t517;
    *(uint8_t*)0x7fff001fedf3 = t518;
    *(uint8_t*)0x7fff001fedf2 = t519;
    *(uint8_t*)0x7fff001fedf1 = t520;
    *(uint64_t*)0x7fff001fedf0 = v4031;

    // 0x1804c6b20: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t521;
    *(uint8_t*)0x7fff001fee06 = t522;
    *(uint8_t*)0x7fff001fee05 = t523;
    *(uint8_t*)0x7fff001fee04 = t524;
    *(uint8_t*)0x7fff001fee03 = t525;
    *(uint8_t*)0x7fff001fee02 = t526;
    *(uint8_t*)0x7fff001fee01 = t527;
    *(uint64_t*)0x7fff001fee00 = v4044;

    // 0x1804c6b28: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v4057;

    // 0x1804c6b3a: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t528;
    *(uint8_t*)0x7fff001fecfe = t529;
    *(uint8_t*)0x7fff001fecfd = t530;
    *(uint8_t*)0x7fff001fecfc = t531;
    *(uint8_t*)0x7fff001fecfb = t532;
    *(uint8_t*)0x7fff001fecfa = t533;
    *(uint8_t*)0x7fff001fecf9 = t534;
    *(uint64_t*)0x7fff001fecf8 = v4072;

    // 0x1804c6b48: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t535;
    *(uint8_t*)0x7fff001fecf6 = t536;
    *(uint8_t*)0x7fff001fecf5 = t537;
    *(uint8_t*)0x7fff001fecf4 = t538;
    *(uint8_t*)0x7fff001fecf3 = t539;
    *(uint8_t*)0x7fff001fecf2 = t540;
    *(uint8_t*)0x7fff001fecf1 = t541;
    *(uint64_t*)0x7fff001fecf0 = v4085;

    // 0x1804c6b56: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t542;
    *(uint8_t*)0x7fff001fecee = t543;
    *(uint8_t*)0x7fff001feced = t544;
    *(uint8_t*)0x7fff001fecec = t545;
    *(uint8_t*)0x7fff001feceb = t546;
    *(uint8_t*)0x7fff001fecea = t547;
    *(uint8_t*)0x7fff001fece9 = t548;
    *(uint64_t*)0x7fff001fece8 = v4098;

    // 0x1804c6b64: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t549;
    *(uint8_t*)0x7fff001fee0e = t550;
    *(uint8_t*)0x7fff001fee0d = t551;
    *(uint8_t*)0x7fff001fee0c = t552;
    *(uint8_t*)0x7fff001fee0b = t553;
    *(uint8_t*)0x7fff001fee0a = t554;
    *(uint8_t*)0x7fff001fee09 = t555;
    *(uint64_t*)0x7fff001fee08 = v4111;

    // 0x1804c6b6f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t556;
    *(uint8_t*)0x7fff001fedd6 = t557;
    *(uint8_t*)0x7fff001fedd5 = t558;
    *(uint8_t*)0x7fff001fedd4 = t559;
    *(uint8_t*)0x7fff001fedd3 = t560;
    *(uint8_t*)0x7fff001fedd2 = t561;
    *(uint8_t*)0x7fff001fedd1 = t562;
    *(uint64_t*)0x7fff001fedd0 = v4124;

    // 0x1804c6b7b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4139;

    // 0x1804c6dd6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdb5fe5a70f8fd404;

    // 0x1804c6df2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf83a0d5baaf8dcee;

    // 0x1804c6eb0: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t563;
    *(uint8_t*)0x7fff001fede6 = t564;
    *(uint8_t*)0x7fff001fede5 = t565;
    *(uint8_t*)0x7fff001fede4 = t566;
    *(uint8_t*)0x7fff001fede3 = t567;
    *(uint8_t*)0x7fff001fede2 = t568;
    *(uint8_t*)0x7fff001fede1 = t569;
    *(uint64_t*)0x7fff001fede0 = v5014;

    // 0x1804c6ee8: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5175;

    // 0x1804c6f04: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5214;

    // 0x1804c6f18: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5231;

    // 0x1804c6f4e: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t570;
    *(uint8_t*)0x7fff001fed06 = t571;
    *(uint8_t*)0x7fff001fed05 = t572;
    *(uint8_t*)0x7fff001fed04 = t573;
    *(uint8_t*)0x7fff001fed03 = t574;
    *(uint8_t*)0x7fff001fed02 = t575;
    *(uint8_t*)0x7fff001fed01 = t576;
    *(uint64_t*)0x7fff001fed00 = v5302;

    // 0x1804c703c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5581;

    // 0x1804c7090: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd432a6da9263aaa3;

    // 0x1804c7096: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5719;

    // 0x1804c70da: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x827a6130eef6fc4d;

    // 0x1804c70e0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5816;

    // 0x1804c7126: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x46c8e3926e8a4392;

    // 0x1804c712d: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5911;

    // 0x1804c7172: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5998;

    // 0x1804c71bf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xce6425d5b2de7446;

    // 0x1804c7204: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xebdf38bed1040130;

    // 0x1804c7247: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x32d7a0f2fb9915d2;

    // 0x1804c728a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x91;
    *(uint8_t*)0x7fff001fedde = 0x38;
    *(uint8_t*)0x7fff001feddd = 0x88;
    *(uint8_t*)0x7fff001feddc = 0x31;
    *(uint8_t*)0x7fff001feddb = 0x3;
    *(uint8_t*)0x7fff001fedda = 0x43;
    *(uint8_t*)0x7fff001fedd9 = 0x3;
    *(uint64_t*)0x7fff001fedd8 = v6337;

    // 0x1804c72cb: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6319;

    // 0x1804c7304: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xda;
    *(uint8_t*)0x7fff001fee26 = 0x23;
    *(uint8_t*)0x7fff001fee25 = 0xc2;
    *(uint8_t*)0x7fff001fee24 = 0x8e;
    *(uint8_t*)0x7fff001fee23 = 0x56;
    *(uint8_t*)0x7fff001fee22 = 0x2e;
    *(uint8_t*)0x7fff001fee21 = 0xad;
    *(uint64_t*)0x7fff001fee20 = v6507;

    // 0x1804c7359: mov esi, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x1804c7361: and esi, edx
    *(bytes<0>*)<sym> = t578;

    // 0x1804c7363: lea eax, [rcx + r15]
    *(bytes<0>*)<sym> = t579;

    // 0x1804c7367: and eax, edx
    *(bytes<0>*)<sym> = t580;

    // 0x1804c7370: mov ebx, edi
    *(bytes<0>*)<sym> = t581;

    // 0x1804c7372: and ebx, edx
    *(bytes<0>*)<sym> = t582;

    // 0x1804c7383: cmp esi, eax
    *(bytes<0>*)<sym> = t583;

    // 0x1804c7388: add r8d, edx
    *(bytes<0>*)<sym> = t584;

    // 0x1804c738b: add edi, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x1804c7398: and r10d, r12d
    *(bytes<0>*)<sym> = t586;

    // 0x1804c73a2: mov edi, r9d
    *(bytes<0>*)<sym> = t587;

    // 0x1804c73a5: and edi, r12d
    *(bytes<0>*)<sym> = t588;

    // 0x1804c73b1: cmp ebx, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x1804c73ba: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t590;

    // 0x1804c73c4: mov r8d, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x1804c73c7: and r8d, edx
    *(bytes<0>*)<sym> = t592;

    // 0x1804c73ca: or r8d, esi
    *(bytes<0>*)<sym> = t593;

    // 0x1804c73cd: add r8d, r11d
    *(bytes<0>*)<sym> = t594;

    // 0x1804c73d0: add r9d, r8d
    *(bytes<0>*)<sym> = t595;

    // 0x1804c73f2: xor r15d, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x1804c73f5: and r10d, r12d
    *(bytes<0>*)<sym> = t597;

    // 0x1804c73f8: cmp edi, r10d
    *(bytes<0>*)<sym> = t598;

    // 0x1804c7403: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t599;

    // 0x1804c7415: movzx ecx, dl
    *(bytes<0>*)<sym> = t600;
    *(bytes<0>*)<sym> = t601;

    // 0x1804c7467: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t602;
    *(uint8_t*)0x7fff001fed26 = t603;
    *(uint8_t*)0x7fff001fed25 = t604;
    *(uint8_t*)0x7fff001fed24 = t605;
    *(uint8_t*)0x7fff001fed23 = t606;
    *(uint8_t*)0x7fff001fed22 = t607;
    *(uint8_t*)0x7fff001fed21 = t608;
    *(uint64_t*)0x7fff001fed20 = v7011;

    // 0x1804c74a3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t609;
    *(uint8_t*)0x7fff001fed2e = t610;
    *(uint8_t*)0x7fff001fed2d = t611;
    *(uint8_t*)0x7fff001fed2c = t612;
    *(uint8_t*)0x7fff001fed2b = t613;
    *(uint8_t*)0x7fff001fed2a = t614;
    *(uint8_t*)0x7fff001fed29 = t615;
    *(uint64_t*)0x7fff001fed28 = v7076;

    // 0x1804c74cb: and ecx, eax
    *(bytes<0>*)<sym> = t616;

    // 0x1804c74cd: add ecx, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x1804c74cf: lea r9d, [r10 + rax]
    *(bytes<0>*)<sym> = t618;

    // 0x1804c74d9: sub r9d, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x1804c74ea: and ecx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x1804c74f0: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t621;
    *(uint8_t*)0x7fff001fed36 = t622;
    *(uint8_t*)0x7fff001fed35 = t623;
    *(uint8_t*)0x7fff001fed34 = t624;
    *(uint8_t*)0x7fff001fed33 = t625;
    *(uint8_t*)0x7fff001fed32 = t626;
    *(uint8_t*)0x7fff001fed31 = t627;
    *(uint64_t*)0x7fff001fed30 = v6957;

    // 0x1804c7501: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t628;
    *(uint8_t*)0x7fff001fed56 = t629;
    *(uint8_t*)0x7fff001fed55 = t630;
    *(uint8_t*)0x7fff001fed54 = t631;
    *(uint8_t*)0x7fff001fed53 = t632;
    *(uint8_t*)0x7fff001fed52 = t633;
    *(uint8_t*)0x7fff001fed51 = t634;
    *(uint64_t*)0x7fff001fed50 = v7198;

    // 0x1804c7515: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x8c;
    *(uint8_t*)0x7fff001fed16 = 0x3;
    *(uint8_t*)0x7fff001fed15 = 0xd8;
    *(uint8_t*)0x7fff001fed14 = 0x88;
    *(uint8_t*)0x7fff001fed13 = 0x69;
    *(uint8_t*)0x7fff001fed12 = 0xf5;
    *(uint8_t*)0x7fff001fed11 = 0x6d;
    *(uint64_t*)0x7fff001fed10 = v7219;

    // 0x1804c7529: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x41;
    *(uint8_t*)0x7fff001fedd6 = 0xd5;
    *(uint8_t*)0x7fff001fedd5 = 0xb9;
    *(uint8_t*)0x7fff001fedd4 = 0x37;
    *(uint8_t*)0x7fff001fedd3 = 0x88;
    *(uint8_t*)0x7fff001fedd2 = 0x54;
    *(uint8_t*)0x7fff001fedd1 = 0x8f;
    *(uint64_t*)0x7fff001fedd0 = v7239;

    // 0x1804c7533: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t635;
    *(uint8_t*)0x7fff001fed1e = t636;
    *(uint8_t*)0x7fff001fed1d = t637;
    *(uint8_t*)0x7fff001fed1c = t638;
    *(uint8_t*)0x7fff001fed1b = t639;
    *(uint8_t*)0x7fff001fed1a = t640;
    *(uint8_t*)0x7fff001fed19 = t641;
    *(uint64_t*)0x7fff001fed18 = v7260;

    // 0x1804c754f: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t642;
    *(uint8_t*)0x7fff001fede6 = t643;
    *(uint8_t*)0x7fff001fede5 = t644;
    *(uint8_t*)0x7fff001fede4 = t645;
    *(uint8_t*)0x7fff001fede3 = t646;
    *(uint8_t*)0x7fff001fede2 = t647;
    *(uint8_t*)0x7fff001fede1 = t648;
    *(uint64_t*)0x7fff001fede0 = v7286;

    // 0x1804c755e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7307;

    // 0x1804c7566: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7325;

    // 0x1804c7578: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7356;

    // 0x1804c7582: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t649;
    *(uint8_t*)0x7fff001fed4e = t650;
    *(uint8_t*)0x7fff001fed4d = t651;
    *(uint8_t*)0x7fff001fed4c = t652;
    *(uint8_t*)0x7fff001fed4b = t653;
    *(uint8_t*)0x7fff001fed4a = t654;
    *(uint8_t*)0x7fff001fed49 = t655;
    *(uint64_t*)0x7fff001fed48 = v7371;

    // 0x1804c7593: and esi, eax
    *(bytes<0>*)<sym> = t656;

    // 0x1804c7595: and r9d, eax
    *(bytes<0>*)<sym> = t657;

    // 0x1804c75ac: add r8d, edx
    *(bytes<0>*)<sym> = t658;

    // 0x1804c75b1: cmp edi, esi
    *(bytes<0>*)<sym> = t659;

    // 0x1804c75b8: cmp r9d, esi
    *(bytes<0>*)<sym> = t660;

    // 0x1804c75bf: mov dword ptr [rbp - 0x30], edi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t661;

    // 0x1804c75c2: add r8d, eax
    *(bytes<0>*)<sym> = t662;

    // 0x1804c75c8: sub r8d, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x1804c75cb: sub r8d, edi
    *(bytes<0>*)<sym> = t664;

    // 0x1804c75e6: and edi, esi
    *(bytes<0>*)<sym> = t665;

    // 0x1804c75e8: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t666;
    *(uint8_t*)0x7fff001fed66 = t667;
    *(uint8_t*)0x7fff001fed65 = t668;
    *(uint8_t*)0x7fff001fed64 = t669;
    *(uint8_t*)0x7fff001fed63 = t670;
    *(uint8_t*)0x7fff001fed62 = t671;
    *(uint8_t*)0x7fff001fed61 = t672;
    *(uint64_t*)0x7fff001fed60 = v7558;

    // 0x1804c75ef: and r11d, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x1804c75f2: and r14d, r12d
    *(bytes<0>*)<sym> = t674;

    // 0x1804c75fc: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t675;
    *(uint8_t*)0x7fff001fed5e = t676;
    *(uint8_t*)0x7fff001fed5d = t677;
    *(uint8_t*)0x7fff001fed5c = t678;
    *(uint8_t*)0x7fff001fed5b = t679;
    *(uint8_t*)0x7fff001fed5a = t680;
    *(uint8_t*)0x7fff001fed59 = t681;
    *(uint64_t*)0x7fff001fed58 = v7594;

    // 0x1804c7610: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x4;
    *(uint8_t*)0x7fff001fedb9 = 0x42;
    *(uint8_t*)0x7fff001fedb8 = 0xe9;
    *(uint32_t*)0x7fff001fedb8 = 0x442e9;

    // 0x1804c7613: add r8d, esi
    *(bytes<0>*)<sym> = t682;

    // 0x1804c7619: cmp r13d, r11d
    *(bytes<0>*)<sym> = t683;

    // 0x1804c7620: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t684;
    *(uint32_t*)0x7fff001fedbc = t685;

    // 0x1804c7623: add edx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x1804c7627: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t687;

    // 0x1804c7631: mov esi, edi
    *(bytes<0>*)<sym> = t688;

    // 0x1804c7633: and esi, eax
    *(bytes<0>*)<sym> = t689;

    // 0x1804c7635: or esi, r15d
    *(bytes<0>*)<sym> = t690;

    // 0x1804c763b: cmp r14d, r11d
    *(bytes<0>*)<sym> = t691;

    // 0x1804c7642: mov edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t661;

    // 0x1804c7645: add ecx, edx
    *(bytes<0>*)<sym> = t692;

    // 0x1804c7647: neg ecx
    *(bytes<0>*)<sym> = t693;

    // 0x1804c764b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t694;

    // 0x1804c7661: mov ecx, ebx
    *(bytes<0>*)<sym> = t695;

    // 0x1804c7663: and ecx, edx
    *(bytes<0>*)<sym> = t696;

    // 0x1804c7665: or ecx, r13d
    *(bytes<0>*)<sym> = t697;

    // 0x1804c7668: add r8d, esi
    *(bytes<0>*)<sym> = t698;

    // 0x1804c766e: and r14d, r12d
    *(bytes<0>*)<sym> = t699;

    // 0x1804c7678: sub r8d, r11d
    *(bytes<0>*)<sym> = t700;

    // 0x1804c767b: sub r8d, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x1804c767e: and r12d, r8d
    *(bytes<0>*)<sym> = t702;

    // 0x1804c769a: xor eax, r8d
    *(bytes<0>*)<sym> = t703;

    // 0x1804c76ae: cmp dword ptr [rbp - 0x78], r14d
    *(bytes<0>*)<sym> = t704;

    // 0x1804c76bc: add esi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t705;

    // 0x1804c76c2: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t706;

    // 0x1804c76d3: cmp r12d, r14d
    *(bytes<0>*)<sym> = t707;

    // 0x1804c76e1: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xda;
    *(uint8_t*)0x7fff001fee46 = 0x23;
    *(uint8_t*)0x7fff001fee45 = 0xc2;
    *(uint8_t*)0x7fff001fee44 = 0x8e;
    *(uint8_t*)0x7fff001fee43 = 0x56;
    *(uint8_t*)0x7fff001fee42 = 0x2e;
    *(uint8_t*)0x7fff001fee41 = 0xad;
    *(uint64_t*)0x7fff001fee40 = v7988;

    // 0x1804c76ec: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t708;
    *(uint8_t*)0x7fff001fee4e = t709;
    *(uint8_t*)0x7fff001fee4d = t710;
    *(uint8_t*)0x7fff001fee4c = t711;
    *(uint8_t*)0x7fff001fee4b = t712;
    *(uint8_t*)0x7fff001fee4a = t713;
    *(uint8_t*)0x7fff001fee49 = t714;
    *(uint64_t*)0x7fff001fee48 = v8001;

    // 0x1804c76fb: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t715;
    *(uint8_t*)0x7fff001fee7e = t716;
    *(uint8_t*)0x7fff001fee7d = t717;
    *(uint8_t*)0x7fff001fee7c = t718;
    *(uint8_t*)0x7fff001fee7b = t719;
    *(uint8_t*)0x7fff001fee7a = t720;
    *(uint8_t*)0x7fff001fee79 = t721;
    *(uint64_t*)0x7fff001fee78 = v8016;

    // 0x1804c7706: add ecx, r11d
    *(bytes<0>*)<sym> = t722;

    // 0x1804c7709: neg ecx
    *(bytes<0>*)<sym> = t723;

    // 0x1804c770b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t724;

    // 0x1804c771b: movzx eax, cl
    *(bytes<0>*)<sym> = t725;
    *(bytes<0>*)<sym> = t726;

    // 0x1804c7765: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t727;
    *(uint8_t*)0x7fff001feebe = t728;
    *(uint8_t*)0x7fff001feebd = t729;
    *(uint8_t*)0x7fff001feebc = t730;
    *(uint8_t*)0x7fff001feebb = t731;
    *(uint8_t*)0x7fff001feeba = t732;
    *(uint8_t*)0x7fff001feeb9 = t733;
    *(uint64_t*)0x7fff001feeb8 = v8171;

    // 0x1804c77ab: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t734;
    *(uint8_t*)0x7fff001feec6 = t735;
    *(uint8_t*)0x7fff001feec5 = t736;
    *(uint8_t*)0x7fff001feec4 = t737;
    *(uint8_t*)0x7fff001feec3 = t738;
    *(uint8_t*)0x7fff001feec2 = t739;
    *(uint8_t*)0x7fff001feec1 = t740;
    *(uint64_t*)0x7fff001feec0 = v8269;

    // 0x1804c77b3: mov ecx, edx
    *(bytes<0>*)<sym> = t741;

    // 0x1804c77ca: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t742;
    *(uint8_t*)0x7fff001feee6 = t743;
    *(uint8_t*)0x7fff001feee5 = t744;
    *(uint8_t*)0x7fff001feee4 = t745;
    *(uint8_t*)0x7fff001feee3 = t746;
    *(uint8_t*)0x7fff001feee2 = t747;
    *(uint8_t*)0x7fff001feee1 = t748;
    *(uint64_t*)0x7fff001feee0 = v8305;

    // 0x1804c7833: movzx edx, dl
    *(bytes<0>*)<sym> = t749;
    *(bytes<0>*)<sym> = t750;

    // 0x1804c7843: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t751;
    *(uint8_t*)0x7fff001fef36 = t752;
    *(uint8_t*)0x7fff001fef35 = t753;
    *(uint8_t*)0x7fff001fef34 = t754;
    *(uint8_t*)0x7fff001fef33 = t755;
    *(uint8_t*)0x7fff001fef32 = t756;
    *(uint8_t*)0x7fff001fef31 = t757;
    *(uint64_t*)0x7fff001fef30 = v8429;

    // 0x1804c78ad: cmp r9w, 1
    *(bytes<0>*)<sym> = 0xffe;

    // 0x1804c78d0: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0xfff;

    // 0x1804c78e5: cmp bx, 1
    *(bytes<0>*)<sym> = 0xffe;

    // 0x1804c78ec: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t758;
    *(uint8_t*)0x7fff001fef66 = t759;
    *(uint8_t*)0x7fff001fef65 = t760;
    *(uint8_t*)0x7fff001fef64 = t761;
    *(uint8_t*)0x7fff001fef63 = t762;
    *(uint8_t*)0x7fff001fef62 = t763;
    *(uint8_t*)0x7fff001fef61 = t764;
    *(uint64_t*)0x7fff001fef60 = v8480;

    // 0x1804c7936: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x41;
    *(uint8_t*)0x7fff001fefb6 = 0xd5;
    *(uint8_t*)0x7fff001fefb5 = 0xb9;
    *(uint8_t*)0x7fff001fefb4 = 0x37;
    *(uint8_t*)0x7fff001fefb3 = 0x88;
    *(uint8_t*)0x7fff001fefb2 = 0x54;
    *(uint8_t*)0x7fff001fefb1 = 0x8f;
    *(uint64_t*)0x7fff001fefb0 = v8771;

    // 0x1804c7995: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8875;

    // 0x1804c79d3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8930;

    // 0x1803ee954: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ee959;

    // 0x1803ee961: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ee966;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t765;
    *(uint8_t*)0x7fff001feff6 = t766;
    *(uint8_t*)0x7fff001feff5 = t767;
    *(uint8_t*)0x7fff001feff4 = t768;
    *(uint8_t*)0x7fff001feff3 = t769;
    *(uint8_t*)0x7fff001feff2 = t770;
    *(uint8_t*)0x7fff001feff1 = t771;
    *(uint64_t*)0x7fff001feff0 = v9119;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t772;
    *(uint8_t*)0x7fff001fefee = t773;
    *(uint8_t*)0x7fff001fefed = t774;
    *(uint8_t*)0x7fff001fefec = t775;
    *(uint8_t*)0x7fff001fefeb = t776;
    *(uint8_t*)0x7fff001fefea = t777;
    *(uint8_t*)0x7fff001fefe9 = t778;
    *(uint64_t*)0x7fff001fefe8 = v9123;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t779;
    *(uint8_t*)0x7fff001fefe6 = t780;
    *(uint8_t*)0x7fff001fefe5 = t781;
    *(uint8_t*)0x7fff001fefe4 = t782;
    *(uint8_t*)0x7fff001fefe3 = t783;
    *(uint8_t*)0x7fff001fefe2 = t784;
    *(uint8_t*)0x7fff001fefe1 = t785;
    *(uint64_t*)0x7fff001fefe0 = v9139;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t786;
    *(uint8_t*)0x7fff001fefde = t787;
    *(uint8_t*)0x7fff001fefdd = t788;
    *(uint8_t*)0x7fff001fefdc = t789;
    *(uint8_t*)0x7fff001fefdb = t790;
    *(uint8_t*)0x7fff001fefda = t791;
    *(uint8_t*)0x7fff001fefd9 = t792;
    *(uint64_t*)0x7fff001fefd8 = v9097;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t793;
    *(uint8_t*)0x7fff001fefd6 = t794;
    *(uint8_t*)0x7fff001fefd5 = t795;
    *(uint8_t*)0x7fff001fefd4 = t796;
    *(uint8_t*)0x7fff001fefd3 = t797;
    *(uint8_t*)0x7fff001fefd2 = t798;
    *(uint8_t*)0x7fff001fefd1 = t799;
    *(uint64_t*)0x7fff001fefd0 = v9131;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xb302d9679ea95e46: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t800;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t800;

    // 0xb302d9679ea95e48: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t801;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t801;

    // 0xb302d9679ea95e4a: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t802;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t802;

    // 0xb302d9679ea95e4c: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t803;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t803;

    // 0xb302d9679ea95e4e: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t804;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t804;

    // 0xb302d9679ea95e50: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t805;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t805;

    // 0xb302d9679ea95e52: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t806;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t806;

    // 0xb302d9679ea95e54: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t807;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t807;

    // 0xb302d9679ea95e56: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t808;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t808;

    // 0xb302d9679ea95e58: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t809;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t809;

    // 0xb302d9679ea95e5a: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t810;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t810;

    // 0xb302d9679ea95e5c: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t811;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t811;

    // 0xb302d9679ea95e5e: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t812;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t812;

    // 0xb302d9679ea95e60: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t813;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t813;

    // 0xb302d9679ea95e62: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t814;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t814;

    // 0xb302d9679ea95e64: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t815;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t815;

    // 0xb302d9679ea95e66: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t816;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t816;

    // 0xb302d9679ea95e68: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t817;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t817;

    // 0xb302d9679ea95e6a: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t818;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t818;

    // 0xb302d9679ea95e6c: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t819;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t819;

    // 0xb302d9679ea95e6e: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t820;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t820;

    // 0xb302d9679ea95e70: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t821;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t821;

    // 0xb302d9679ea95e72: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t822;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t822;

    // 0xb302d9679ea95e74: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t823;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t823;

    // 0xb302d9679ea95e76: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t824;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t824;

    // 0xb302d9679ea95e78: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t825;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t825;

    // 0xb302d9679ea95e7a: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t826;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t826;

    // 0xb302d9679ea95e7c: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t827;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t827;

    // 0xb302d9679ea95e7e: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t828;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t828;

    // 0xb302d9679ea95e80: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t829;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t829;

    // 0xb302d9679ea95e82: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t830;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t830;

    // 0xb302d9679ea95e84: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t831;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t831;

    // 0xb302d9679ea95e86: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t832;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t832;

    // 0xb302d9679ea95e88: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t833;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t833;

    // 0xb302d9679ea95e8a: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t834;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t834;

    // 0xb302d9679ea95e8c: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t835;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t835;

    // 0xb302d9679ea95e8e: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t836;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t836;

    // 0xb302d9679ea95e90: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t837;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t837;

    // 0xb302d9679ea95e92: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t838;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t838;

    // 0xb302d9679ea95e94: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t839;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t839;

    // 0xb302d9679ea95e96: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t840;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t840;

    // 0xb302d9679ea95e98: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t841;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t841;

    // 0xb302d9679ea95e9a: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t842;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t842;
```
