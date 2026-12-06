# Devirtualized pseudocode — chain driver_14047af28

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047af28` |
| seed | `0x4ce05b0b92ea4f99` |
| insns_emulated | `3959` |
| expected_insns | `1270` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cef78` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1199 |
| raw mem_writes | 6785 |
| stmts after lifting | 2878 |
| constant-only writes before fold | 1436 |
| constant-only writes after fold  | 1436 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 750 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cef7a
```

## CSE common sub-expressions

```
    t1 = (v3646 + v2996)
    t2 = (v3654 - v2818)
    t3 = (v3656 - v3719)
    t4 = (v3742 + v3719)
    t5 = zext<?>(v3785)
    t6 = zext<?>(v3788)
    t7 = zext<?>(v3796)
    t8 = zext<?>(v3799)
    t9 = (v3809 >> 0x18)
   t10 = zext<?>(v3840)
   t11 = zext<?>(v3843)
   t12 = zext<?>(v3861)
   t13 = zext<?>(v3864)
   t14 = (v3865 << 0x18)
   t15 = (v3800 | v3875)
   t16 = zext<?>(v3889)
   t17 = (v3783 >> 0x30)
   t18 = zext<?>(v3972)
   t19 = concat(extract<63:16>(v3973), (extract<15:0>(v3897) + zext<?>(v3917)))
   t20 = zext<?>(v3984)
   t21 = (v3985 << 0x30)
   t22 = (v3882 & v3994)
   t23 = (v3996 - v4003)
   t24 = (v4005 + v3987)
   t25 = (v4042 - v4050)
   t26 = (v4062 + v4054)
   t27 = (v4087 + v2782)
   t28 = (v4124 + 0xfffffffffffffef0)
   t29 = -(v4087)
   t30 = zext<?>(v4192)
   t31 = zext<?>(v4195)
   t32 = zext<?>(v4210)
   t33 = zext<?>(v4213)
   t34 = (v4221 >> 0x1c)
   t35 = zext<?>(v4230)
   t36 = zext<?>(v4233)
   t37 = concat(0x0, ((v4257 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4265)
   t39 = (v4268 << 0x1c)
   t40 = (v4214 | v4270)
   t41 = (v4284 >> 0x38)
   t42 = concat(extract<63:8>(v4266), ((v4298 == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, (((v4257 == 1) ? 0x1 : 0x0) & ((v4298 == 1) ? 0x1 : 0x0)))
   t44 = concat(0x0, ((((v4257 == 1) ? 0x1 : 0x0) & ((v4298 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4286)))
   t45 = zext<?>(v4318)
   t46 = (v4319 << 0x38)
   t47 = (v4277 & v4328)
   t48 = (v4330 | v4321)
   t49 = (v4344 - v4337)
   t50 = zext<?>(v4427)
   t51 = zext<?>(v4432)
   t52 = concat(0x0, ((v4449 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4457)
   t54 = (v4460 << 0x1c)
   t55 = (v4433 | v4462)
   t56 = concat(extract<63:8>(v4458), ((v4481 == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, (((v4449 == 1) ? 0x1 : 0x0) & ((v4481 == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, ((((v4449 == 1) ? 0x1 : 0x0) & ((v4481 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4286)))
   t59 = zext<?>(v4501)
   t60 = (v4502 << 0x38)
   t61 = (v4469 & v4328)
   t62 = (v4511 | v4504)
   t63 = (v4538 - v4518)
   t64 = zext<?>(v4563)
   t65 = zext<?>(v4568)
   t66 = concat(0x0, ((v4585 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v4593)
   t68 = (v4596 << 0x1c)
   t69 = (v4569 | v4598)
   t70 = concat(extract<63:8>(v4594), ((v4617 == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, (((v4585 == 1) ? 0x1 : 0x0) & ((v4617 == 1) ? 0x1 : 0x0)))
   t72 = concat(0x0, ((((v4585 == 1) ? 0x1 : 0x0) & ((v4617 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4286)))
   t73 = zext<?>(v4637)
   t74 = (v4638 << 0x38)
   t75 = (v4605 & v4328)
   t76 = (v4647 | v4640)
   t77 = (v4672 - v4654)
   t78 = zext<?>(v4699)
   t79 = zext<?>(v4704)
   t80 = zext<?>(v4720)
   t81 = zext<?>(v4723)
   t82 = (v4724 << 0x1c)
   t83 = (v4705 | v4747)
   t84 = zext<?>(v4761)
   t85 = zext<?>(v4783)
   t86 = concat(extract<63:8>(v4784), (extract<7:0>(v4286) + zext<?>(v4771)))
   t87 = zext<?>(v4814)
   t88 = (v4815 << 0x38)
   t89 = (v4754 & v4328)
   t90 = (v4824 | v4817)
   t91 = (v4849 - v4831)
   t92 = zext<?>(v4874)
   t93 = zext<?>(v4879)
   t94 = concat(0x0, ((v4896 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4904)
   t96 = (v4907 << 0x1c)
   t97 = (v4880 | v4909)
   t98 = concat(extract<63:8>(v4905), ((v4928 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, (((v4896 == 1) ? 0x1 : 0x0) & ((v4928 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, ((((v4896 == 1) ? 0x1 : 0x0) & ((v4928 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4286)))
  t101 = zext<?>(v4948)
  t102 = (v4949 << 0x38)
  t103 = (v4916 & v4328)
  t104 = (v4958 | v4951)
  t105 = (v4983 - v4965)
  t106 = zext<?>(v5008)
  t107 = zext<?>(v5011)
  t108 = concat(0x0, ((v5028 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v5036)
  t110 = (v5039 << 0x1c)
  t111 = (v5012 | v5041)
  t112 = concat(extract<63:8>(v5037), ((v5060 == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, (((v5028 == 1) ? 0x1 : 0x0) & ((v5060 == 1) ? 0x1 : 0x0)))
  t114 = concat(0x0, ((((v5028 == 1) ? 0x1 : 0x0) & ((v5060 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4286)))
  t115 = zext<?>(v5080)
  t116 = (v5081 << 0x38)
  t117 = (v5048 & v4328)
  t118 = (v5090 | v5083)
  t119 = (v5117 - v5099)
  t120 = (v5142 - v4190)
  t121 = zext<?>(v5171)
  t122 = zext<?>(v5182)
  t123 = concat(0x0, ((v5199 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5209)
  t125 = (v5218 << 0x18)
  t126 = (v5183 | v5220)
  t127 = concat(0x0, ((v5246 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5250)
  t129 = zext<?>(v5258)
  t130 = (v5259 << 0x30)
  t131 = (v5227 & v5274)
  t132 = (v5276 - v4536)
  t133 = (v5283 + v5267)
  t134 = zext<?>(v5305)
  t135 = zext<?>(v5310)
  t136 = zext<?>(v5326)
  t137 = (v5327 << 0x1c)
  t138 = (v5311 | v5337)
  t139 = zext<?>(v5351)
  t140 = concat(extract<63:8>(v4286), (extract<7:0>(v4286) + zext<?>(v5361)))
  t141 = zext<?>(v5376)
  t142 = (v5377 << 0x38)
  t143 = (v5344 & v5097)
  t144 = (v5301 + v5144)
  t145 = (v5386 - v5393)
  t146 = (v5395 + v5379)
  t147 = -(v5436)
  t148 = (v6747 ^ v6743)
  t149 = (v6749 * v6743)
  t150 = (v6760 >> 0x3c)
  t151 = (v6769 >> 0x20)
  t152 = (v6771 >> (zext<64>(extract<7:0>(v6762)) & 0x3f))
  t153 = (v6778 ^ v6756)
  t154 = (v6797 * v6743)
  t155 = (v6810 ^ v6808)
  t156 = (v6812 * v6808)
  t157 = (v6823 >> 0x3c)
  t158 = (v6832 >> 0x20)
  t159 = (v6834 >> (zext<64>(extract<7:0>(v6825)) & 0x3f))
  t160 = (v6841 ^ v6819)
  t161 = (v6848 * v6808)
  t162 = (v6855 ^ v6804)
  t163 = (v6902 ^ v6895)
  t164 = (v6917 ^ v6915)
  t165 = (v6919 * v6915)
  t166 = (v6930 >> 0x3c)
  t167 = (v6939 >> 0x20)
  t168 = (v6941 >> (zext<64>(extract<7:0>(v6932)) & 0x3f))
  t169 = (v6948 ^ v6926)
  t170 = (v7001 * v6915)
  t171 = (v7008 ^ v6804)
  t172 = (v7019 ^ v7012)
  t173 = (v7034 ^ v7032)
  t174 = (v7036 * v7032)
  t175 = (v7047 >> 0x3c)
  t176 = (v7056 >> 0x20)
  t177 = (v7058 >> (zext<64>(extract<7:0>(v7049)) & 0x3f))
  t178 = (v7065 ^ v7043)
  t179 = (v7072 * v7032)
  t180 = (v7079 ^ v6804)
  t181 = (v7090 ^ v7083)
  t182 = (v7021 | v6904)
  t183 = (v7103 | v7092)
  t184 = concat(0x0, ((v7115 == 1) ? 0x1 : 0x0))
  t185 = (v7130 ^ v7128)
  t186 = (v7132 * v7128)
  t187 = (v7143 >> 0x3c)
  t188 = (v7152 >> 0x20)
  t189 = (v7154 >> (zext<64>(extract<7:0>(v7145)) & 0x3f))
  t190 = (v7161 ^ v7139)
  t191 = (v7168 * v7128)
  t192 = (v7175 ^ v6804)
  t193 = (v7197 - v6789)
  t194 = (v7215 + v7207)
  t195 = (v7227 ^ v7225)
  t196 = (v7229 * v7225)
  t197 = (v7240 >> 0x3c)
  t198 = (v7249 >> 0x20)
  t199 = (v7251 >> (zext<64>(extract<7:0>(v7242)) & 0x3f))
  t200 = (v7258 ^ v7236)
  t201 = (v7274 ^ v7272)
  t202 = (v7276 * v7272)
  t203 = (v7287 >> 0x3c)
  t204 = (v7296 >> 0x20)
  t205 = (v7298 >> (zext<64>(extract<7:0>(v7289)) & 0x3f))
  t206 = (v7265 * v7225)
  t207 = (v7305 ^ v7283)
  t208 = (v7316 * v7272)
  t209 = (v7323 ^ v7312)
  t210 = (v7336 ^ v7334)
  t211 = (v7338 * v7334)
  t212 = (v7349 >> 0x3c)
  t213 = (v7358 >> 0x20)
  t214 = (v7360 >> (zext<64>(extract<7:0>(v7351)) & 0x3f))
  t215 = (v7374 ^ v7327)
  t216 = (v7367 ^ v7345)
  t217 = (v7383 * v7334)
  t218 = (v7390 ^ v7312)
  t219 = (v7401 ^ v7394)
  t220 = (v7403 | v7376)
  t221 = (v7419 ^ v7417)
  t222 = (v7421 * v7417)
  t223 = (v7432 >> 0x3c)
  t224 = (v7441 >> 0x20)
  t225 = (v7443 >> (zext<64>(extract<7:0>(v7434)) & 0x3f))
  t226 = (v7450 ^ v7428)
  t227 = (v7457 * v7417)
  t228 = (v7464 ^ v7312)
  t229 = (v7475 ^ v7468)
  t230 = (v7477 | v7410)
  t231 = concat(0x0, ((v7559 == 1) ? 0x1 : 0x0))
  t232 = (v7576 ^ v7574)
  t233 = (v7578 * v7574)
  t234 = (v7589 >> 0x3c)
  t235 = (v7598 >> 0x20)
  t236 = (v7600 >> (zext<64>(extract<7:0>(v7591)) & 0x3f))
  t237 = (v7607 ^ v7585)
  t238 = (v7660 * v7574)
  t239 = (v7667 ^ v7312)
  t240 = (v7689 - v6789)
  t241 = (v7723 + v7715)
  t242 = zext<?>(v7759)
  t243 = (v7803 - v7805)
  t244 = zext<?>(v7850)
  t245 = zext<?>(v7853)
  t246 = zext<?>(v7861)
  t247 = zext<?>(v7870)
  t248 = zext<?>(v7875)
  t249 = zext<?>(v7883)
  t250 = zext<?>(v7892)
  t251 = zext<?>(v7895)
  t252 = zext<?>(v7904)
  t253 = (v7914 >> 0x1c)
  t254 = (v7923 >> 0x1b)
  t255 = zext<?>(v7932)
  t256 = concat(0x0, ((v7949 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, (((~(v7966) & ~(v7970)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v7991)
  t259 = zext<?>(v8002)
  t260 = zext<?>(v8007)
  t261 = zext<?>(v8015)
  t262 = zext<?>(v8024)
  t263 = zext<?>(v8033)
  t264 = (v8025 << 0x1c)
  t265 = (v7905 | v8041)
  t266 = (v8057 >> 0x38)
  t267 = (v8055 >> 0x37)
  t268 = concat(extract<63:8>(v8066), (extract<7:0>(v8066) & 0xd5))
  t269 = concat(0x879a9, ((v8082 == 1) ? 0x1 : 0x0))
  t270 = concat(extract<63:8>(v7992), ((v8095 == 1) ? 0x1 : 0x0))
  t271 = concat(0x0, (((v7949 == 1) ? 0x1 : 0x0) & ((v8095 == 1) ? 0x1 : 0x0)))
  t272 = concat(0x0, ((((v7949 == 1) ? 0x1 : 0x0) & ((v8095 == 1) ? 0x1 : 0x0)) | ((v8082 == 1) ? 0x1 : 0x0)))
  t273 = zext<?>(v8113)
  t274 = concat(extract<63:8>(v8114), ((v8119 == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, ((((~(v7966) & ~(v7970)) == 1) ? 0x1 : 0x0) & ((v8119 == 1) ? 0x1 : 0x0)))
  t276 = concat(extract<63:8>(v8114), (((~(v8132) & ~(v8136)) == 1) ? 0x1 : 0x0))
  t277 = concat(extract<63:8>(v8114), ((((~(v8132) & ~(v8136)) == 1) ? 0x1 : 0x0) | ((((~(v7966) & ~(v7970)) == 1) ? 0x1 : 0x0) & ((v8119 == 1) ? 0x1 : 0x0))))
  t278 = concat(extract<63:8>(v8114), (((((~(v8132) & ~(v8136)) == 1) ? 0x1 : 0x0) | ((((~(v7966) & ~(v7970)) == 1) ? 0x1 : 0x0) & ((v8119 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v8066) & 0xd5)))
  t279 = concat(0x0, (((((v7949 == 1) ? 0x1 : 0x0) & ((v8095 == 1) ? 0x1 : 0x0)) | ((v8082 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8059)))
  t280 = (v8048 & v8180)
  t281 = concat(0x0, ((((((v7949 == 1) ? 0x1 : 0x0) & ((v8095 == 1) ? 0x1 : 0x0)) | ((v8082 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8059)) - (((((~(v8132) & ~(v8136)) == 1) ? 0x1 : 0x0) | ((((~(v7966) & ~(v7970)) == 1) ? 0x1 : 0x0) & ((v8119 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v8066) & 0xd5))))
  t282 = concat(0x0, (((((((v7949 == 1) ? 0x1 : 0x0) & ((v8095 == 1) ? 0x1 : 0x0)) | ((v8082 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8059)) - (((((~(v8132) & ~(v8136)) == 1) ? 0x1 : 0x0) | ((((~(v7966) & ~(v7970)) == 1) ? 0x1 : 0x0) & ((v8119 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v8066) & 0xd5))) + 0x6a))
  t283 = zext<?>(v8206)
  t284 = (v8207 << 0x38)
  t285 = (v8182 | v8209)
  t286 = concat(extract<63:8>(v8209), ((v7026 == 0) ? 0x1 : 0x0))
  t287 = concat(extract<63:8>(v8209), (((v7026 == 0) ? 0x1 : 0x0) | ((v6909 == 0) ? 0x1 : 0x0)))
  t288 = concat(0x0, ((v7097 == 0) ? 0x1 : 0x0))
  t289 = concat(extract<63:8>(v8114), 0x1)
  t290 = concat(0x0, (((v7097 == 0) ? 0x1 : 0x0) | 0x1))
  t291 = concat(0x0, ((((v7097 == 0) ? 0x1 : 0x0) | 0x1) | (((v7026 == 0) ? 0x1 : 0x0) | ((v6909 == 0) ? 0x1 : 0x0))))
  t292 = concat(extract<63:8>(v8209), 0xb0)
  t293 = concat(extract<63:8>(v8209), 0xb1)
  t294 = concat(0x0, (((((v7097 == 0) ? 0x1 : 0x0) | 0x1) | (((v7026 == 0) ? 0x1 : 0x0) | ((v6909 == 0) ? 0x1 : 0x0))) & 0xb1))
  t295 = zext<?>(v8284)
  t296 = (v8294 - v8216)
  t297 = (v8296 * v8287)
  t298 = (v8304 + v8216)
  t299 = (v8216 - v8316)
  t300 = (v8318 - v7835)
  t301 = (v8316 + v8338)
  t302 = -(v8338)
  t303 = (v8411 - v8413)
  t304 = (v8433 - v8413)
  t305 = (v8413 + v8427)
  t306 = (v8435 - v8427)
  t307 = (v8415 - v8427)
  t308 = zext<?>(v8512)
  t309 = (v8517 - v8513)
  t310 = (v8531 - v8513)
  t311 = (v8513 + v8527)
  t312 = (v8533 - v8527)
  t313 = -(v8541)
  t314 = (v8510 - v8610)
  t315 = (v8652 + v8610)
  t316 = (v8675 - v8677)
  t317 = (v8693 - v8677)
  t318 = (v8677 + v8689)
  t319 = (v8695 - v8689)
  t320 = (v8679 - v8689)
  t321 = zext<?>(v8814)
  t322 = concat(0x6cf45165f5d53b, ((v6909 == 0) ? 0x1 : 0x0))
  t323 = concat(0x6cf45165f5d53b, (((v6909 == 0) ? 0x1 : 0x0) | ((v7097 == 0) ? 0x1 : 0x0)))
  t324 = concat(0x99a7149cd126bc, ((v7026 == 0) ? 0x1 : 0x0))
  t325 = concat(0x99a7149cd126bc, (((v7026 == 0) ? 0x1 : 0x0) | 0x1))
  t326 = concat(0x99a7149cd126bc, ((((v7026 == 0) ? 0x1 : 0x0) | 0x1) | (((v6909 == 0) ? 0x1 : 0x0) | ((v7097 == 0) ? 0x1 : 0x0))))
  t327 = concat(0x99a7149cd126bc, (((((v7026 == 0) ? 0x1 : 0x0) | 0x1) | (((v6909 == 0) ? 0x1 : 0x0) | ((v7097 == 0) ? 0x1 : 0x0))) & 0xb1))
  t328 = zext<?>(v8862)
  t329 = (v8791 * v8865)
  t330 = (v8865 * v8783)
  t331 = (v8876 + v4389)
  t332 = (v8872 + zext<?>(v8882))
  t333 = (v8920 - v8431)
  t334 = (v8935 + v8927)
  t335 = (v8951 - v8431)
  t336 = (v8958 - v8945)
  t337 = (v8974 + v8966)
  t338 = (v8431 + v8988)
  t339 = -(v8988)
  t340 = (v9158 + v7179)
  t341 = (v9204 + v9196)
  t342 = (v9236 + v7671)
  t343 = (v9292 + v9284)
  t344 = zext<?>(v9606)
  t345 = (v9681 * v9679)
  t346 = (v9687 >> 0x20)
  t347 = (v9696 >> 0x3c)
  t348 = (v9689 >> (zext<64>(extract<7:0>(v9698)) & 0x3f))
  t349 = (v9705 ^ v9683)
  t350 = (v9712 * v9679)
  t351 = (v9719 ^ v9677)
  t352 = (v9730 * v9723)
  t353 = (v9736 ^ v9677)
  t354 = (v9738 ^ v9732)
  t355 = (v9752 * v9723)
  t356 = (v9758 ^ v9754)
  t357 = (v9767 * v9723)
  t358 = (v9773 - v9769)
  t359 = extract<63:56>(v2048)
  t360 = extract<55:48>(v2048)
  t361 = extract<47:40>(v2048)
  t362 = extract<39:32>(v2048)
  t363 = extract<31:24>(v2048)
  t364 = extract<23:16>(v2048)
  t365 = extract<15:8>(v2048)
  t366 = extract<63:56>(v2050)
  t367 = extract<55:48>(v2050)
  t368 = extract<47:40>(v2050)
  t369 = extract<39:32>(v2050)
  t370 = extract<31:24>(v2050)
  t371 = extract<23:16>(v2050)
  t372 = extract<15:8>(v2050)
  t373 = extract<63:56>(v2054)
  t374 = extract<55:48>(v2054)
  t375 = extract<47:40>(v2054)
  t376 = extract<39:32>(v2054)
  t377 = extract<31:24>(v2054)
  t378 = extract<23:16>(v2054)
  t379 = extract<15:8>(v2054)
  t380 = extract<63:56>(v2058)
  t381 = extract<55:48>(v2058)
  t382 = extract<47:40>(v2058)
  t383 = extract<39:32>(v2058)
  t384 = extract<31:24>(v2058)
  t385 = extract<23:16>(v2058)
  t386 = extract<15:8>(v2058)
  t387 = extract<63:56>(v2056)
  t388 = extract<55:48>(v2056)
  t389 = extract<47:40>(v2056)
  t390 = extract<39:32>(v2056)
  t391 = extract<31:24>(v2056)
  t392 = extract<23:16>(v2056)
  t393 = extract<15:8>(v2056)
  t394 = extract<63:56>(v2051)
  t395 = extract<55:48>(v2051)
  t396 = extract<47:40>(v2051)
  t397 = extract<39:32>(v2051)
  t398 = extract<31:24>(v2051)
  t399 = extract<23:16>(v2051)
  t400 = extract<15:8>(v2051)
  t401 = extract<63:56>(v2053)
  t402 = extract<55:48>(v2053)
  t403 = extract<47:40>(v2053)
  t404 = extract<39:32>(v2053)
  t405 = extract<31:24>(v2053)
  t406 = extract<23:16>(v2053)
  t407 = extract<15:8>(v2053)
  t408 = extract<63:56>(v2055)
  t409 = extract<55:48>(v2055)
  t410 = extract<47:40>(v2055)
  t411 = extract<39:32>(v2055)
  t412 = extract<31:24>(v2055)
  t413 = extract<23:16>(v2055)
  t414 = extract<15:8>(v2055)
  t415 = extract<63:56>(v2057)
  t416 = extract<55:48>(v2057)
  t417 = extract<47:40>(v2057)
  t418 = extract<39:32>(v2057)
  t419 = extract<31:24>(v2057)
  t420 = extract<23:16>(v2057)
  t421 = extract<15:8>(v2057)
  t422 = extract<63:56>(v2403)
  t423 = extract<55:48>(v2403)
  t424 = extract<47:40>(v2403)
  t425 = extract<39:32>(v2403)
  t426 = extract<31:24>(v2403)
  t427 = extract<23:16>(v2403)
  t428 = extract<15:8>(v2403)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2049)
  t437 = extract<55:48>(v2049)
  t438 = extract<47:40>(v2049)
  t439 = extract<39:32>(v2049)
  t440 = extract<31:24>(v2049)
  t441 = extract<23:16>(v2049)
  t442 = extract<15:8>(v2049)
  t443 = extract<63:56>(v2805)
  t444 = extract<55:48>(v2805)
  t445 = extract<47:40>(v2805)
  t446 = extract<39:32>(v2805)
  t447 = extract<31:24>(v2805)
  t448 = extract<23:16>(v2805)
  t449 = extract<15:8>(v2805)
  t450 = extract<63:56>(v2970)
  t451 = extract<55:48>(v2970)
  t452 = extract<47:40>(v2970)
  t453 = extract<39:32>(v2970)
  t454 = extract<31:24>(v2970)
  t455 = extract<23:16>(v2970)
  t456 = extract<15:8>(v2970)
  t457 = extract<63:56>(v2983)
  t458 = extract<55:48>(v2983)
  t459 = extract<47:40>(v2983)
  t460 = extract<39:32>(v2983)
  t461 = extract<31:24>(v2983)
  t462 = extract<23:16>(v2983)
  t463 = extract<15:8>(v2983)
  t464 = extract<63:56>(v3024)
  t465 = extract<55:48>(v3024)
  t466 = extract<47:40>(v3024)
  t467 = extract<39:32>(v3024)
  t468 = extract<31:24>(v3024)
  t469 = extract<23:16>(v3024)
  t470 = extract<15:8>(v3024)
  t471 = extract<63:56>(v3037)
  t472 = extract<55:48>(v3037)
  t473 = extract<47:40>(v3037)
  t474 = extract<39:32>(v3037)
  t475 = extract<31:24>(v3037)
  t476 = extract<23:16>(v3037)
  t477 = extract<15:8>(v3037)
  t478 = extract<63:56>(v3076)
  t479 = extract<55:48>(v3076)
  t480 = extract<47:40>(v3076)
  t481 = extract<39:32>(v3076)
  t482 = extract<31:24>(v3076)
  t483 = extract<23:16>(v3076)
  t484 = extract<15:8>(v3076)
  t485 = extract<63:56>(v2996)
  t486 = extract<55:48>(v2996)
  t487 = extract<47:40>(v2996)
  t488 = extract<39:32>(v2996)
  t489 = extract<31:24>(v2996)
  t490 = extract<23:16>(v2996)
  t491 = extract<15:8>(v2996)
  t492 = extract<31:0>(v3783)
  t493 = (v3785 & 0xffffff)
  t494 = extract<31:0>((0x8 + v2996))
  t495 = (v3796 & 0xffffff)
  t496 = extract<63:56>(v3783)
  t497 = extract<55:48>(v3783)
  t498 = extract<47:40>(v3783)
  t499 = extract<39:32>(v3783)
  t500 = extract<31:24>(v3783)
  t501 = extract<23:16>(v3783)
  t502 = extract<15:8>(v3783)
  t503 = extract<63:56>(v3822)
  t504 = extract<55:48>(v3822)
  t505 = extract<47:40>(v3822)
  t506 = extract<39:32>(v3822)
  t507 = extract<31:24>(v3822)
  t508 = extract<23:16>(v3822)
  t509 = extract<15:8>(v3822)
  t510 = extract<31:0>(v3822)
  t511 = (v3840 & 0xffffff)
  t512 = (v3799 - v3788)
  t513 = (v3861 + zext<?>(v3855))
  t514 = (v3864 & 0xffffff)
  t515 = extract<63:56>(v3897)
  t516 = extract<55:48>(v3897)
  t517 = extract<47:40>(v3897)
  t518 = extract<39:32>(v3897)
  t519 = extract<31:24>(v3897)
  t520 = extract<23:16>(v3897)
  t521 = extract<15:8>(v3897)
  t522 = (v3889 - v3843)
  t523 = extract<31:0>(v3897)
  t524 = (extract<15:0>(v3897) + zext<?>(v3917))
  t525 = zext<?>(v3983)
  t526 = extract<63:56>(v4126)
  t527 = extract<55:48>(v4126)
  t528 = extract<47:40>(v4126)
  t529 = extract<39:32>(v4126)
  t530 = extract<31:24>(v4126)
  t531 = extract<23:16>(v4126)
  t532 = extract<15:8>(v4126)
  t533 = extract<31:0>(v4190)
  t534 = (v4192 & 0xfffffff)
  t535 = extract<31:24>(v4195)
  t536 = extract<23:16>(v4195)
  t537 = extract<15:8>(v4195)
  t538 = extract<31:0>((0x60 + v4190))
  t539 = (v4210 & 0xfffffff)
  t540 = extract<31:0>(v4223)
  t541 = (v4230 & 0xfffffff)
  t542 = extract<31:24>(v4233)
  t543 = extract<23:16>(v4233)
  t544 = extract<15:8>(v4233)
  t545 = (v4213 - 0x60)
  t546 = extract<31:0>((v4263 + v4223))
  t547 = (v4265 & 0xfffffff)
  t548 = ((((v4257 == 1) ? 0x1 : 0x0) & ((v4298 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4286))
  t549 = zext<?>(v4317)
  t550 = extract<31:0>((0x50 + v4190))
  t551 = (v4427 & 0xfffffff)
  t552 = (v4432 - 0x50)
  t553 = extract<31:0>((v4455 + v4223))
  t554 = (v4457 & 0xfffffff)
  t555 = ((((v4449 == 1) ? 0x1 : 0x0) & ((v4481 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4286))
  t556 = zext<?>(v4500)
  t557 = extract<63:56>(v4518)
  t558 = extract<55:48>(v4518)
  t559 = extract<47:40>(v4518)
  t560 = extract<39:32>(v4518)
  t561 = extract<31:24>(v4518)
  t562 = extract<23:16>(v4518)
  t563 = extract<15:8>(v4518)
  t564 = extract<63:56>(v4548)
  t565 = extract<55:48>(v4548)
  t566 = extract<47:40>(v4548)
  t567 = extract<39:32>(v4548)
  t568 = extract<31:24>(v4548)
  t569 = extract<23:16>(v4548)
  t570 = extract<15:8>(v4548)
  t571 = extract<31:0>((0x40 + v4190))
  t572 = (v4563 & 0xfffffff)
  t573 = (v4568 - 0x40)
  t574 = extract<31:0>((v4591 + v4223))
  t575 = (v4593 & 0xfffffff)
  t576 = ((((v4585 == 1) ? 0x1 : 0x0) & ((v4617 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4286))
  t577 = zext<?>(v4636)
  t578 = extract<63:56>(v4654)
  t579 = extract<55:48>(v4654)
  t580 = extract<47:40>(v4654)
  t581 = extract<39:32>(v4654)
  t582 = extract<31:24>(v4654)
  t583 = extract<23:16>(v4654)
  t584 = extract<15:8>(v4654)
  t585 = extract<63:56>(v4684)
  t586 = extract<55:48>(v4684)
  t587 = extract<47:40>(v4684)
  t588 = extract<39:32>(v4684)
  t589 = extract<31:24>(v4684)
  t590 = extract<23:16>(v4684)
  t591 = extract<15:8>(v4684)
  t592 = extract<31:0>((0x30 + v4190))
  t593 = (v4699 & 0xfffffff)
  t594 = (v4704 - v4195)
  t595 = (v4720 + zext<?>(v4714))
  t596 = (v4723 & 0xfffffff)
  t597 = (v4761 - v4233)
  t598 = extract<31:0>(v4286)
  t599 = (extract<7:0>(v4286) + zext<?>(v4771))
  t600 = zext<?>(v4813)
  t601 = extract<63:56>(v4831)
  t602 = extract<55:48>(v4831)
  t603 = extract<47:40>(v4831)
  t604 = extract<39:32>(v4831)
  t605 = extract<31:24>(v4831)
  t606 = extract<23:16>(v4831)
  t607 = extract<15:8>(v4831)
  t608 = extract<63:56>(v4859)
  t609 = extract<55:48>(v4859)
  t610 = extract<47:40>(v4859)
  t611 = extract<39:32>(v4859)
  t612 = extract<31:24>(v4859)
  t613 = extract<23:16>(v4859)
  t614 = extract<15:8>(v4859)
  t615 = extract<31:0>((0x20 + v4190))
  t616 = (v4874 & 0xfffffff)
  t617 = (v4879 - 0x20)
  t618 = extract<31:0>((v4902 + v4223))
  t619 = (v4904 & 0xfffffff)
  t620 = ((((v4896 == 1) ? 0x1 : 0x0) & ((v4928 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4286))
  t621 = zext<?>(v4947)
  t622 = extract<63:56>(v4965)
  t623 = extract<55:48>(v4965)
  t624 = extract<47:40>(v4965)
  t625 = extract<39:32>(v4965)
  t626 = extract<31:24>(v4965)
  t627 = extract<23:16>(v4965)
  t628 = extract<15:8>(v4965)
  t629 = extract<63:56>(v4993)
  t630 = extract<55:48>(v4993)
  t631 = extract<47:40>(v4993)
  t632 = extract<39:32>(v4993)
  t633 = extract<31:24>(v4993)
  t634 = extract<23:16>(v4993)
  t635 = extract<15:8>(v4993)
  t636 = extract<31:0>((0x10 + v4190))
  t637 = (v5008 & 0xfffffff)
  t638 = (v5011 - 0x10)
  t639 = extract<31:0>((v5034 + v4223))
  t640 = (v5036 & 0xfffffff)
  t641 = ((((v5028 == 1) ? 0x1 : 0x0) & ((v5060 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4286))
  t642 = zext<?>(v5079)
  t643 = extract<63:56>(v5099)
  t644 = extract<55:48>(v5099)
  t645 = extract<47:40>(v5099)
  t646 = extract<39:32>(v5099)
  t647 = extract<31:24>(v5099)
  t648 = extract<23:16>(v5099)
  t649 = extract<15:8>(v5099)
  t650 = extract<63:56>(v5127)
  t651 = extract<55:48>(v5127)
  t652 = extract<47:40>(v5127)
  t653 = extract<39:32>(v5127)
  t654 = extract<31:24>(v5127)
  t655 = extract<23:16>(v5127)
  t656 = extract<15:8>(v5127)
  t657 = extract<63:56>(v5154)
  t658 = extract<55:48>(v5154)
  t659 = extract<47:40>(v5154)
  t660 = extract<39:32>(v5154)
  t661 = extract<31:24>(v5154)
  t662 = extract<23:16>(v5154)
  t663 = extract<15:8>(v5154)
  t664 = (extract<31:0>(v5169) + 0x10)
  t665 = (v5171 & 0xffffff)
  t666 = (v5182 - 0x10)
  t667 = (extract<31:0>(v5207) + extract<31:0>(v5205))
  t668 = (v5209 & 0xffffff)
  t669 = (extract<31:0>(v5248) & extract<31:0>(v5205))
  t670 = (v5250 + extract<31:0>(v3897))
  t671 = extract<31:0>((0x70 + v4190))
  t672 = (v5305 & 0xfffffff)
  t673 = (v5310 - v4195)
  t674 = (extract<31:0>(v4223) + zext<?>(v5320))
  t675 = (v5326 & 0xfffffff)
  t676 = (v5351 - v4233)
  t677 = (extract<7:0>(v4286) + zext<?>(v5361))
  t678 = zext<?>(v5375)
  t679 = extract<63:56>(v5417)
  t680 = extract<55:48>(v5417)
  t681 = extract<47:40>(v5417)
  t682 = extract<39:32>(v5417)
  t683 = extract<31:24>(v5417)
  t684 = extract<23:16>(v5417)
  t685 = extract<15:8>(v5417)
  t686 = extract<63:56>(v7179)
  t687 = extract<55:48>(v7179)
  t688 = extract<47:40>(v7179)
  t689 = extract<39:32>(v7179)
  t690 = extract<31:24>(v7179)
  t691 = extract<23:16>(v7179)
  t692 = extract<15:8>(v7179)
  t693 = extract<63:56>(v7671)
  t694 = extract<55:48>(v7671)
  t695 = extract<47:40>(v7671)
  t696 = extract<39:32>(v7671)
  t697 = extract<31:24>(v7671)
  t698 = extract<23:16>(v7671)
  t699 = extract<15:8>(v7671)
  t700 = extract<31:0>(v7561)
  t701 = extract<31:0>(v7805)
  t702 = (v7850 & 0x70c0743)
  t703 = (v7853 + v7853)
  t704 = extract<31:0>((v7805 + v7848))
  t705 = (v7870 & 0xfffffff)
  t706 = -(v7861)
  t707 = extract<31:0>((v7805 + v7884))
  t708 = (v7892 + 0x70c0743)
  t709 = (v7895 & 0xfffffff)
  t710 = (extract<31:0>(v7925) & 0xf35318)
  t711 = (v7875 - 0x70c0743)
  t712 = (v7904 - v7875)
  t713 = (extract<31:0>(v7916) + extract<31:0>(v7955))
  t714 = extract<31:0>((v7992 + v8000))
  t715 = (v8002 & 0xfffffff)
  t716 = (v8002 - v7932)
  t717 = (v8015 - extract<31:0>(v7972))
  t718 = (0xfffffff & v8024)
  t719 = (v8007 - 0x879a98c)
  t720 = (v7991 & 0xfffffff)
  t721 = (v7932 | extract<31:0>(v7972))
  t722 = (v8033 - v8007)
  t723 = (((((((v7949 == 1) ? 0x1 : 0x0) & ((v8095 == 1) ? 0x1 : 0x0)) | ((v8082 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8059)) - (((((~(v8132) & ~(v8136)) == 1) ? 0x1 : 0x0) | ((((~(v7966) & ~(v7970)) == 1) ? 0x1 : 0x0) & ((v8119 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v8066) & 0xd5))) + 0x6a)
  t724 = zext<?>(v8205)
  t725 = (((((v7097 == 0) ? 0x1 : 0x0) | 0x1) | (((v7026 == 0) ? 0x1 : 0x0) | ((v6909 == 0) ? 0x1 : 0x0))) & 0xb1)
  t726 = zext<?>(v8283)
  t727 = extract<63:56>(v8366)
  t728 = extract<55:48>(v8366)
  t729 = extract<47:40>(v8366)
  t730 = extract<39:32>(v8366)
  t731 = extract<31:24>(v8366)
  t732 = extract<23:16>(v8366)
  t733 = extract<15:8>(v8366)
  t734 = extract<63:56>(v8308)
  t735 = extract<55:48>(v8308)
  t736 = extract<47:40>(v8308)
  t737 = extract<39:32>(v8308)
  t738 = extract<31:24>(v8308)
  t739 = extract<23:16>(v8308)
  t740 = extract<15:8>(v8308)
  t741 = extract<63:56>(v8491)
  t742 = extract<55:48>(v8491)
  t743 = extract<47:40>(v8491)
  t744 = extract<39:32>(v8491)
  t745 = extract<31:24>(v8491)
  t746 = extract<23:16>(v8491)
  t747 = extract<15:8>(v8491)
  t748 = (extract<31:0>(v8510) * 0x84329a9d)
  t749 = extract<63:56>(v8591)
  t750 = extract<55:48>(v8591)
  t751 = extract<47:40>(v8591)
  t752 = extract<39:32>(v8591)
  t753 = extract<31:24>(v8591)
  t754 = extract<23:16>(v8591)
  t755 = extract<15:8>(v8591)
  t756 = extract<63:56>(v8656)
  t757 = extract<55:48>(v8656)
  t758 = extract<47:40>(v8656)
  t759 = extract<39:32>(v8656)
  t760 = extract<31:24>(v8656)
  t761 = extract<23:16>(v8656)
  t762 = extract<15:8>(v8656)
  t763 = extract<63:56>(v8751)
  t764 = extract<55:48>(v8751)
  t765 = extract<47:40>(v8751)
  t766 = extract<39:32>(v8751)
  t767 = extract<31:24>(v8751)
  t768 = extract<23:16>(v8751)
  t769 = extract<15:8>(v8751)
  t770 = (extract<31:0>(v8812) | 0x8a57eeb1)
  t771 = (((((v7026 == 0) ? 0x1 : 0x0) | 0x1) | (((v6909 == 0) ? 0x1 : 0x0) | ((v7097 == 0) ? 0x1 : 0x0))) & 0xb1)
  t772 = zext<?>(v8861)
  t773 = extract<63:56>(v8888)
  t774 = extract<55:48>(v8888)
  t775 = extract<47:40>(v8888)
  t776 = extract<39:32>(v8888)
  t777 = extract<31:24>(v8888)
  t778 = extract<23:16>(v8888)
  t779 = extract<15:8>(v8888)
  t780 = extract<63:56>(v8880)
  t781 = extract<55:48>(v8880)
  t782 = extract<47:40>(v8880)
  t783 = extract<39:32>(v8880)
  t784 = extract<31:24>(v8880)
  t785 = extract<23:16>(v8880)
  t786 = extract<15:8>(v8880)
  t787 = extract<63:56>(v9016)
  t788 = extract<55:48>(v9016)
  t789 = extract<47:40>(v9016)
  t790 = extract<39:32>(v9016)
  t791 = extract<31:24>(v9016)
  t792 = extract<23:16>(v9016)
  t793 = extract<15:8>(v9016)
  t794 = concat(v8897, v8898, v8899, v8900, v8901, v8902, v8903, v8904, v8908, v8909, v8910, v8911, v8912, v8913, v8914, v8915)
  t795 = extract<63:56>(v9572)
  t796 = extract<55:48>(v9572)
  t797 = extract<47:40>(v9572)
  t798 = extract<39:32>(v9572)
  t799 = extract<31:24>(v9572)
  t800 = extract<23:16>(v9572)
  t801 = extract<15:8>(v9572)
  t802 = extract<63:56>(v9604)
  t803 = extract<55:48>(v9604)
  t804 = extract<47:40>(v9604)
  t805 = extract<39:32>(v9604)
  t806 = extract<31:24>(v9604)
  t807 = extract<23:16>(v9604)
  t808 = extract<15:8>(v9604)
  t809 = extract<63:56>(v9602)
  t810 = extract<55:48>(v9602)
  t811 = extract<47:40>(v9602)
  t812 = extract<39:32>(v9602)
  t813 = extract<31:24>(v9602)
  t814 = extract<23:16>(v9602)
  t815 = extract<15:8>(v9602)
  t816 = extract<7:0>(v9769)
  t817 = (0x2 * extract<7:0>(v9769))
  t818 = (0x3 * extract<7:0>(v9769))
  t819 = (0x4 * extract<7:0>(v9769))
  t820 = (0x5 * extract<7:0>(v9769))
  t821 = (0x6 * extract<7:0>(v9769))
  t822 = (0x7 * extract<7:0>(v9769))
  t823 = (0x8 * extract<7:0>(v9769))
  t824 = (0x9 * extract<7:0>(v9769))
  t825 = (0xa * extract<7:0>(v9769))
  t826 = (0xb * extract<7:0>(v9769))
  t827 = (0xc * extract<7:0>(v9769))
  t828 = (0xd * extract<7:0>(v9769))
  t829 = (0xe * extract<7:0>(v9769))
  t830 = (0xf * extract<7:0>(v9769))
  t831 = (0x10 * extract<7:0>(v9769))
  t832 = (0x11 * extract<7:0>(v9769))
  t833 = (0x12 * extract<7:0>(v9769))
  t834 = (0x13 * extract<7:0>(v9769))
  t835 = (0x14 * extract<7:0>(v9769))
  t836 = (0x15 * extract<7:0>(v9769))
  t837 = (0x16 * extract<7:0>(v9769))
  t838 = (0x17 * extract<7:0>(v9769))
  t839 = (0x18 * extract<7:0>(v9769))
  t840 = (0x19 * extract<7:0>(v9769))
  t841 = (0x1a * extract<7:0>(v9769))
  t842 = (0x1b * extract<7:0>(v9769))
  t843 = (0x1c * extract<7:0>(v9769))
  t844 = (0x1d * extract<7:0>(v9769))
  t845 = (0x1e * extract<7:0>(v9769))
  t846 = (0x1f * extract<7:0>(v9769))
  t847 = (0x20 * extract<7:0>(v9769))
  t848 = (0x21 * extract<7:0>(v9769))
  t849 = (0x22 * extract<7:0>(v9769))
  t850 = (0x23 * extract<7:0>(v9769))
  t851 = (0x24 * extract<7:0>(v9769))
  t852 = (0x25 * extract<7:0>(v9769))
  t853 = (0x26 * extract<7:0>(v9769))
  t854 = (0x27 * extract<7:0>(v9769))
  t855 = (0x28 * extract<7:0>(v9769))
  t856 = (0x29 * extract<7:0>(v9769))
  t857 = (0x2a * extract<7:0>(v9769))
  t858 = (0x2b * extract<7:0>(v9769))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425feef0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404e2a41: mov rbp, rsp
    rbp = v2770;

    // 0x1404e2a4b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1404e2a56: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1404e2a62: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1404e2a6a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1404e2a89: mov rdx, rax
    rdx = v2833;

    // 0x1404e2ada: mov rbx, r8
    rbx = v2878;

    // 0x1404e2ae4: imul rsi, rdx
    rsi = v2853;

    // 0x1404e2ae8: mov r8, rdx
    r8 = v2935;

    // 0x1404e2af8: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1404e2b01: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1404e2b0d: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x1404e2b15: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1404e2b24: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1404e2b33: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x1404e2b42: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1404e2b6f: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1404e2b99: mov rdx, rax
    rdx = v2833;

    // 0x1404e2bac: imul rsi, r8
    rsi = v3123;

    // 0x1404e2bd1: mov rdx, rax
    rdx = v2833;

    // 0x1404e2be4: imul rsi, r8
    rsi = v3185;

    // 0x1404e2c0d: mov rdx, rax
    rdx = v2833;

    // 0x1404e2c20: imul rsi, r8
    rsi = v3258;

    // 0x1404e2c59: mov rcx, rax
    rcx = v2833;

    // 0x1404e2c6c: mov rdi, rsi
    rdi = v3339;

    // 0x1404e2c6f: imul rdi, r8
    rdi = v3347;

    // 0x1404e2ca4: sub rsi, r11
    rsi = v3399;

    // 0x1404e2ca7: add rdx, r11
    rdx = v3415;

    // 0x1404e2cae: add rdx, rsi
    rdx = v3435;

    // 0x1404e2cec: add rdi, r9
    rdi = v3493;

    // 0x1404e2d0a: mov rsi, rax
    rsi = v2833;

    // 0x1404e2d1d: imul rdi, r8
    rdi = v3547;

    // 0x1404e2d3b: mov rdi, rax
    rdi = v2833;

    // 0x1404e2d4e: imul r9, r8
    r9 = v3607;

    // 0x1404e2d72: lea r11, [rdi + r15]
    r11 = t1;

    // 0x1404e2d96: imul r14, r8
    r14 = v3683;

    // 0x1404e2da0: sub r11, r10
    r11 = t2;

    // 0x1404e2da3: imul r11, r8
    r11 = v3711;

    // 0x1404e2dab: sub rdi, r11
    rdi = t3;

    // 0x1404e2db8: add r9, r11
    r9 = t4;

    // 0x1404e2dbf: add r9, rdi
    r9 = v3761;

    // 0x1404e2dc8: mov rcx, r15
    rcx = v2996;

    // 0x1404e2dcb: mov r11d, ecx
    r11 = t5;

    // 0x1404e2dce: and r11d, r14d
    r11 = t6;

    // 0x1404e2dd1: lea eax, [r15 + 8]
    rax = t7;

    // 0x1404e2dd5: and eax, r14d
    rax = t8;

    // 0x1404e2dde: mov rdi, rcx
    rdi = v3783;

    // 0x1404e2de8: shr rdi, 0x18
    rdi = t9;

    // 0x1404e2df3: mov r14d, edi
    r14 = t10;

    // 0x1404e2df6: and r14d, r15d
    r14 = t11;

    // 0x1404e2e02: mov r11d, edi
    r11 = t12;

    // 0x1404e2e05: adc r11d, 0
    r11 = t13;

    // 0x1404e2e09: mov r15d, r11d
    r15 = t13;

    // 0x1404e2e0c: shl r11, 0x18
    r11 = t14;

    // 0x1404e2e10: or rax, r11
    rax = t15;

    // 0x1404e2e13: and r15d, r12d
    r15 = t16;

    // 0x1404e2e16: shr rcx, 0x30
    rcx = t17;

    // 0x1404e2e2b: mov rdx, qword ptr [r14 + rdx]
    rdx = v3505;

    // 0x1404e2e40: mov rdx, qword ptr [rdx + rsi]
    rdx = v3505;

    // 0x1404e2e55: mov rdx, qword ptr [rdx + rbx]
    rdx = v3505;

    // 0x1404e2e6e: mov edx, ecx
    rdx = t18;

    // 0x1404e2e70: adc dx, 0
    rdx = t19;

    // 0x1404e2e74: movzx edx, dx
    rdx = t20;

    // 0x1404e2e77: shl rdx, 0x30
    rdx = t21;

    // 0x1404e2e85: and rax, rcx
    rax = t22;

    // 0x1404e2e8f: sub rax, r11
    rax = t23;

    // 0x1404e2e92: add rax, rdx
    rax = t24;

    // 0x1404e2e9f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2820;

    // 0x1404e2ea9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2998;

    // 0x1404e2eb6: imul rax, r8
    rax = v4013;

    // 0x1404e2eba: sub rsi, rax
    rsi = t25;

    // 0x1404e2ec7: add r9, rsi
    r9 = t26;

    // 0x1404e2ed2: add r9, rax
    r9 = v4050;

    // 0x1404e2eed: lea rax, [r9 + rbp]
    rax = t27;

    // 0x1404e2ef1: add rax, -0x110
    rax = t28;

    // 0x1404e2efb: neg r9
    r9 = t29;

    // 0x1404e2f0a: sub r8, rdi
    r8 = v4105;

    // 0x1404e2f11: add r8, rdi
    r8 = v3970;

    // 0x1404e2f19: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3076;

    // 0x1404e2f20: mov edx, r12d
    rdx = t30;

    // 0x1404e2f23: and edx, ecx
    rdx = t31;

    // 0x1404e2f28: lea edi, [r12 + 0x60]
    rdi = t32;

    // 0x1404e2f2d: and edi, ecx
    rdi = t33;

    // 0x1404e2f2f: mov r13, r12
    r13 = v4190;

    // 0x1404e2f32: shr r13, 0x1c
    r13 = t34;

    // 0x1404e2f36: mov edx, r13d
    rdx = t35;

    // 0x1404e2f39: and edx, ecx
    rdx = t36;

    // 0x1404e2f43: setb dl
    rdx = t37;

    // 0x1404e2f46: lea ebx, [rdx + r13]
    rbx = t38;

    // 0x1404e2f4a: mov rsi, rbx
    rsi = v4266;

    // 0x1404e2f4d: shl rsi, 0x1c
    rsi = t39;

    // 0x1404e2f51: or rdi, rsi
    rdi = t40;

    // 0x1404e2f54: mov rsi, r12
    rsi = v4190;

    // 0x1404e2f57: shr rsi, 0x38
    rsi = t41;

    // 0x1404e2f61: sete bl
    rbx = t42;

    // 0x1404e2f64: and dl, bl
    rdx = t43;

    // 0x1404e2f66: add dl, sil
    rdx = t44;

    // 0x1404e2f69: movzx edx, dl
    rdx = t45;

    // 0x1404e2f6c: shl rdx, 0x38
    rdx = t46;

    // 0x1404e2f7a: and rdi, r15
    rdi = t47;

    // 0x1404e2f7d: or rdi, rdx
    rdi = t48;

    // 0x1404e2f80: mov rdx, r11
    rdx = v4003;

    // 0x1404e2f83: sub rdx, rdi
    rdx = t49;

    // 0x1404e2f86: mov r10, qword ptr [rbp - 0x20]
    r10 = v2941;

    // 0x1404e2f8a: imul rdx, r10
    rdx = v4346;

    // 0x1404e2fc3: lea ecx, [r12 + 0x50]
    rcx = t50;

    // 0x1404e2fcd: and ecx, eax
    rcx = t51;

    // 0x1404e2fd4: setb bl
    rbx = t52;

    // 0x1404e2fd7: lea eax, [rbx + r13]
    rax = t53;

    // 0x1404e2fdb: mov r14, rax
    r14 = v4458;

    // 0x1404e2fde: shl r14, 0x1c
    r14 = t54;

    // 0x1404e2fe2: or rcx, r14
    rcx = t55;

    // 0x1404e2fea: sete al
    rax = t56;

    // 0x1404e2fed: and bl, al
    rbx = t57;

    // 0x1404e2fef: add bl, sil
    rbx = t58;

    // 0x1404e2ff2: movzx eax, bl
    rax = t59;

    // 0x1404e2ff5: shl rax, 0x38
    rax = t60;

    // 0x1404e2ff9: and rcx, r15
    rcx = t61;

    // 0x1404e2ffc: or rcx, rax
    rcx = t62;

    // 0x1404e300a: mov rax, r11
    rax = v4536;

    // 0x1404e300d: sub rax, rcx
    rax = t63;

    // 0x1404e3010: imul rax, r10
    rax = v4540;

    // 0x1404e3018: lea ebx, [r12 + 0x40]
    rbx = t64;

    // 0x1404e3022: and ebx, eax
    rbx = t65;

    // 0x1404e3029: setb al
    rax = t66;

    // 0x1404e302c: lea ecx, [rax + r13]
    rcx = t67;

    // 0x1404e3030: mov r14, rcx
    r14 = v4594;

    // 0x1404e3033: shl r14, 0x1c
    r14 = t68;

    // 0x1404e3037: or rbx, r14
    rbx = t69;

    // 0x1404e3040: sete cl
    rcx = t70;

    // 0x1404e3043: and al, cl
    rax = t71;

    // 0x1404e3045: add al, sil
    rax = t72;

    // 0x1404e3048: movzx eax, al
    rax = t73;

    // 0x1404e304b: shl rax, 0x38
    rax = t74;

    // 0x1404e304f: and rbx, r15
    rbx = t75;

    // 0x1404e3052: or rbx, rax
    rbx = t76;

    // 0x1404e3059: mov rax, r11
    rax = v4536;

    // 0x1404e305c: sub rax, rbx
    rax = t77;

    // 0x1404e305f: mov r14, r10
    r14 = v4354;

    // 0x1404e3062: imul rax, r10
    rax = v4674;

    // 0x1404e306a: lea ebx, [r12 + 0x30]
    rbx = t78;

    // 0x1404e3075: and ebx, r10d
    rbx = t79;

    // 0x1404e307b: mov eax, r13d
    rax = t80;

    // 0x1404e307e: adc eax, 0
    rax = t81;

    // 0x1404e3081: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4126;

    // 0x1404e3089: mov ecx, eax
    rcx = t81;

    // 0x1404e308b: shl rax, 0x1c
    rax = t82;

    // 0x1404e308f: or rbx, rax
    rbx = t83;

    // 0x1404e3092: and ecx, r10d
    rcx = t84;

    // 0x1404e30ab: mov eax, esi
    rax = t85;

    // 0x1404e30ad: adc al, 0
    rax = t86;

    // 0x1404e30b3: movzx eax, al
    rax = t87;

    // 0x1404e30b6: shl rax, 0x38
    rax = t88;

    // 0x1404e30ba: and rbx, r15
    rbx = t89;

    // 0x1404e30bd: or rbx, rax
    rbx = t90;

    // 0x1404e30c4: mov rax, r11
    rax = v4536;

    // 0x1404e30c7: sub rax, rbx
    rax = t91;

    // 0x1404e30ca: imul rax, r14
    rax = v4851;

    // 0x1404e30d2: lea r8d, [r12 + 0x20]
    r8 = t92;

    // 0x1404e30dc: and r8d, ebx
    r8 = t93;

    // 0x1404e30e5: setb al
    rax = t94;

    // 0x1404e30e8: lea ecx, [rax + r13]
    rcx = t95;

    // 0x1404e30ec: mov rdx, rcx
    rdx = v4905;

    // 0x1404e30ef: shl rdx, 0x1c
    rdx = t96;

    // 0x1404e30f3: or r8, rdx
    r8 = t97;

    // 0x1404e30fc: sete cl
    rcx = t98;

    // 0x1404e30ff: and al, cl
    rax = t99;

    // 0x1404e3101: add al, sil
    rax = t100;

    // 0x1404e3104: movzx eax, al
    rax = t101;

    // 0x1404e3107: shl rax, 0x38
    rax = t102;

    // 0x1404e310b: and r8, r15
    r8 = t103;

    // 0x1404e310e: or r8, rax
    r8 = t104;

    // 0x1404e3115: mov rax, r11
    rax = v4536;

    // 0x1404e3118: sub rax, r8
    rax = t105;

    // 0x1404e311b: imul rax, r14
    rax = v4985;

    // 0x1404e3123: lea r8d, [r12 + 0x10]
    r8 = t106;

    // 0x1404e3128: and r8d, ebx
    r8 = t107;

    // 0x1404e3131: setb al
    rax = t108;

    // 0x1404e3134: lea ecx, [rax + r13]
    rcx = t109;

    // 0x1404e3138: mov rdx, rcx
    rdx = v5037;

    // 0x1404e313b: shl rdx, 0x1c
    rdx = t110;

    // 0x1404e313f: or r8, rdx
    r8 = t111;

    // 0x1404e3148: sete cl
    rcx = t112;

    // 0x1404e314b: and al, cl
    rax = t113;

    // 0x1404e314d: add al, sil
    rax = t114;

    // 0x1404e3150: movzx eax, al
    rax = t115;

    // 0x1404e3153: shl rax, 0x38
    rax = t116;

    // 0x1404e3157: and r8, r15
    r8 = t117;

    // 0x1404e315a: mov rdi, r15
    rdi = v4328;

    // 0x1404e315d: or r8, rax
    r8 = t118;

    // 0x1404e3167: mov rax, r11
    rax = v4536;

    // 0x1404e316a: sub rax, r8
    rax = t119;

    // 0x1404e316d: imul rax, r14
    rax = v5119;

    // 0x1404e3178: mov rax, r11
    rax = v4536;

    // 0x1404e317b: mov r8, r11
    r8 = v4536;

    // 0x1404e317e: sub rax, r12
    rax = t120;

    // 0x1404e3181: imul rax, r14
    rax = v5146;

    // 0x1404e3189: mov rax, qword ptr [rbp - 0xe8]
    rax = v3783;

    // 0x1404e3190: add eax, 0x10
    rax = t121;

    // 0x1404e3199: and eax, r15d
    rax = t122;

    // 0x1404e31a1: setb cl
    rcx = t123;

    // 0x1404e31a4: mov r9, qword ptr [rbp - 0x88]
    r9 = v3822;

    // 0x1404e31ab: add r9d, ecx
    r9 = t124;

    // 0x1404e31ae: mov rdx, r9
    rdx = v5210;

    // 0x1404e31b1: shl rdx, 0x18
    rdx = t125;

    // 0x1404e31b5: or rax, rdx
    rax = t126;

    // 0x1404e31c1: sete dl
    rdx = t127;

    // 0x1404e31c4: and edx, ecx
    rdx = t128;

    // 0x1404e31c6: add edx, dword ptr [rbp - 0x80]
    rdx = t129;

    // 0x1404e31c9: shl rdx, 0x30
    rdx = t130;

    // 0x1404e31d7: and rax, rbx
    rax = t131;

    // 0x1404e31da: sub rax, r11
    rax = t132;

    // 0x1404e31dd: add rax, rdx
    rax = t133;

    // 0x1404e31e0: mov r11, qword ptr [rbp - 0x28]
    r11 = v3312;

    // 0x1404e31e4: imul rax, r11
    rax = v5291;

    // 0x1404e31e8: lea r9d, [r12 + 0x70]
    r9 = t134;

    // 0x1404e31f2: and r9d, edx
    r9 = t135;

    // 0x1404e31f9: adc r13d, 0
    r13 = t136;

    // 0x1404e31fd: mov ecx, r13d
    rcx = t136;

    // 0x1404e3200: shl r13, 0x1c
    r13 = t137;

    // 0x1404e3204: or r9, r13
    r9 = t138;

    // 0x1404e3207: and ecx, edx
    rcx = t139;

    // 0x1404e320c: adc sil, 0
    rsi = t140;

    // 0x1404e3210: movzx ecx, sil
    rcx = t141;

    // 0x1404e3214: shl rcx, 0x38
    rcx = t142;

    // 0x1404e3218: and r9, rdi
    r9 = t143;

    // 0x1404e321b: lea rdx, [rax + r8]
    rdx = t144;

    // 0x1404e321f: sub r9, rdx
    r9 = t145;

    // 0x1404e3222: add r9, rcx
    r9 = t146;

    // 0x1404e3225: mov r14, qword ptr [rbp - 0x60]
    r14 = v2897;

    // 0x1404e322d: add rdx, r9
    rdx = v5393;

    // 0x1404e3237: add r9, rax
    r9 = v5301;

    // 0x1404e323f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3970;

    // 0x1404e324c: neg r9
    r9 = t147;

    // 0x1404e324f: mov r13, qword ptr [rbp - 0x50]
    r13 = v2878;

    // 0x1404e325b: mov rcx, rdx
    rcx = v5446;

    // 0x1404e325e: mov rsi, rdx
    rsi = v5446;

    // 0x1404e326e: mov rax, rcx
    rax = v5510;

    // 0x1404e3275: or rdi, rax
    rdi = v5450;

    // 0x1404e3278: mov rax, rsi
    rax = v5484;

    // 0x1404e3296: or rdi, rsi
    rdi = v5574;

    // 0x1404e32a3: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2820;

    // 0x1404e32b0: mov r15, rdi
    r15 = v5588;

    // 0x1404e32c7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2818;

    // 0x1404e32e1: mov rdx, rcx
    rdx = v5639;

    // 0x1404e3301: imul rcx, r11
    rcx = v5668;

    // 0x1404e3319: add rdi, rcx
    rdi = v5693;

    // 0x1404e335e: add rcx, rdx
    rcx = v5773;

    // 0x1404e3372: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3011;

    // 0x1404e3379: mov rsi, r11
    rsi = v5806;

    // 0x1404e337c: xor rsi, r9
    rsi = v5804;

    // 0x1404e3383: mov rcx, rsi
    rcx = v5817;

    // 0x1404e338a: mov rax, rsi
    rax = v5817;

    // 0x1404e33a1: mov r8, r11
    r8 = v5806;

    // 0x1404e33a4: xor r8, rdx
    r8 = v5853;

    // 0x1404e33ab: mov rcx, r8
    rcx = v5864;

    // 0x1404e33b2: mov rsi, r8
    rsi = v5864;

    // 0x1404e33d4: mov r8, r11
    r8 = v5806;

    // 0x1404e33d7: xor r8, r9
    r8 = v5915;

    // 0x1404e33de: mov rcx, r8
    rcx = v5926;

    // 0x1404e33e5: mov r10, r8
    r10 = v5926;

    // 0x1404e341d: mov r8, r11
    r8 = v5806;

    // 0x1404e3420: xor r8, r9
    r8 = v5992;

    // 0x1404e3427: mov rcx, r8
    rcx = v6003;

    // 0x1404e342e: mov r10, r8
    r10 = v6003;

    // 0x1404e3453: add rbx, r15
    rbx = v5614;

    // 0x1404e3490: mov r8, r11
    r8 = v5806;

    // 0x1404e3493: xor r8, rsi
    r8 = v6142;

    // 0x1404e349a: mov rcx, r8
    rcx = v6153;

    // 0x1404e34a1: mov r10, r8
    r10 = v6153;

    // 0x1404e34cc: mov r8, rax
    r8 = v6214;

    // 0x1404e34d9: mov rsi, r11
    rsi = v5806;

    // 0x1404e34dc: xor rsi, rax
    rsi = v6223;

    // 0x1404e34e3: mov rcx, rsi
    rcx = v6234;

    // 0x1404e34ea: mov rdi, rsi
    rdi = v6234;

    // 0x1404e34f8: mov r10, r8
    r10 = v6263;

    // 0x1404e350c: mov rsi, r11
    rsi = v5806;

    // 0x1404e350f: xor rsi, rdx
    rsi = v6280;

    // 0x1404e3516: mov rcx, rsi
    rcx = v6291;

    // 0x1404e351d: mov rax, rsi
    rax = v6291;

    // 0x1404e3548: mov rdi, r11
    rdi = v5806;

    // 0x1404e354b: xor rdi, rdx
    rdi = v6347;

    // 0x1404e3552: mov rcx, rdi
    rcx = v6358;

    // 0x1404e3559: mov r8, rdi
    r8 = v6358;

    // 0x1404e3586: mov rbx, r12
    rbx = v5597;

    // 0x1404e3589: mov r12, qword ptr [rbp - 0x28]
    r12 = v3312;

    // 0x1404e359e: mov r9, r10
    r9 = v6267;

    // 0x1404e35a8: sub rdx, r10
    rdx = v6451;

    // 0x1404e35b2: imul rdx, rdi
    rdx = v6474;

    // 0x1404e35c7: mov r8, r11
    r8 = v5806;

    // 0x1404e35ca: mov r15, r11
    r15 = v5806;

    // 0x1404e35cd: xor r8, rdi
    r8 = v6495;

    // 0x1404e35d4: mov rcx, r8
    rcx = v6508;

    // 0x1404e35db: mov r10, r8
    r10 = v6508;

    // 0x1404e35e2: shr r10, cl
    r10 = v6523;

    // 0x1404e35e5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4518;

    // 0x1404e35e9: mov r11, qword ptr [rbp - 0x30]
    r11 = v4548;

    // 0x1404e35f2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4654;

    // 0x1404e35f6: mov r11, qword ptr [rbp - 0x68]
    r11 = v4684;

    // 0x1404e3606: mov rdi, r12
    rdi = v6431;

    // 0x1404e362b: mov r11, rsi
    r11 = v6626;

    // 0x1404e363c: mov rdi, r15
    rdi = v6499;

    // 0x1404e363f: xor rdi, rsi
    rdi = v6646;

    // 0x1404e3646: mov rcx, rdi
    rcx = v6657;

    // 0x1404e364d: mov r8, rdi
    r8 = v6657;

    // 0x1404e3665: add rdx, r9
    rdx = v6482;

    // 0x1404e3668: mov rax, r8
    rax = v6697;

    // 0x1404e3685: mov r10, qword ptr [rbp - 0x40]
    r10 = v2970;

    // 0x1404e3689: mov rdi, r10
    rdi = v6745;

    // 0x1404e368c: xor rdi, rsi
    rdi = t148;

    // 0x1404e368f: imul rdi, rsi
    rdi = t149;

    // 0x1404e3693: mov rcx, rdi
    rcx = v6756;

    // 0x1404e3696: shr rcx, 0x3c
    rcx = t150;

    // 0x1404e369a: mov rax, rdi
    rax = v6756;

    // 0x1404e369d: shr rax, 0x20
    rax = t151;

    // 0x1404e36a1: shr rax, cl
    rax = t152;

    // 0x1404e36a8: add r15, rdx
    r15 = v6715;

    // 0x1404e36ab: xor rax, rdi
    rax = t153;

    // 0x1404e36ae: imul rax, rsi
    rax = t154;

    // 0x1404e36bc: mov rsi, r10
    rsi = v6745;

    // 0x1404e36bf: xor rsi, rdx
    rsi = t155;

    // 0x1404e36c2: imul rsi, rdx
    rsi = t156;

    // 0x1404e36c6: mov rcx, rsi
    rcx = v6819;

    // 0x1404e36c9: shr rcx, 0x3c
    rcx = t157;

    // 0x1404e36cd: mov rdi, rsi
    rdi = v6819;

    // 0x1404e36d0: shr rdi, 0x20
    rdi = t158;

    // 0x1404e36d4: shr rdi, cl
    rdi = t159;

    // 0x1404e36d7: xor rdi, rsi
    rdi = t160;

    // 0x1404e36da: imul rdi, rdx
    rdi = t161;

    // 0x1404e36fb: xor rdi, rax
    rdi = t162;

    // 0x1404e3708: xor rdx, rdi
    rdx = t163;

    // 0x1404e3719: mov rdi, r10
    rdi = v6745;

    // 0x1404e371c: xor rdi, rsi
    rdi = t164;

    // 0x1404e371f: imul rdi, rsi
    rdi = t165;

    // 0x1404e3723: mov rcx, rdi
    rcx = v6926;

    // 0x1404e3726: shr rcx, 0x3c
    rcx = t166;

    // 0x1404e372a: mov r8, rdi
    r8 = v6926;

    // 0x1404e372d: shr r8, 0x20
    r8 = t167;

    // 0x1404e3731: shr r8, cl
    r8 = t168;

    // 0x1404e3734: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4831;

    // 0x1404e3738: mov r9, qword ptr [rbp - 0x38]
    r9 = v4859;

    // 0x1404e3741: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4993;

    // 0x1404e3745: mov r9, qword ptr [rbp - 0x58]
    r9 = v4965;

    // 0x1404e374e: xor r8, rdi
    r8 = t169;

    // 0x1404e3751: imul r8, rsi
    r8 = t170;

    // 0x1404e3755: xor r8, rax
    r8 = t171;

    // 0x1404e3762: xor rsi, r8
    rsi = t172;

    // 0x1404e3773: mov r8, r10
    r8 = v6745;

    // 0x1404e3776: xor r8, rdi
    r8 = t173;

    // 0x1404e3779: imul r8, rdi
    r8 = t174;

    // 0x1404e377d: mov rcx, r8
    rcx = v7043;

    // 0x1404e3780: shr rcx, 0x3c
    rcx = t175;

    // 0x1404e3784: mov r9, r8
    r9 = v7043;

    // 0x1404e3787: shr r9, 0x20
    r9 = t176;

    // 0x1404e378b: shr r9, cl
    r9 = t177;

    // 0x1404e378e: xor r9, r8
    r9 = t178;

    // 0x1404e3791: imul r9, rdi
    r9 = t179;

    // 0x1404e3795: xor r9, rax
    r9 = t180;

    // 0x1404e37a2: xor rcx, r9
    rcx = t181;

    // 0x1404e37a9: or rsi, rdx
    rsi = t182;

    // 0x1404e37ac: or rsi, rcx
    rsi = t183;

    // 0x1404e37b5: sete r13b
    r13 = t184;

    // 0x1404e37c6: mov rsi, r10
    rsi = v6745;

    // 0x1404e37c9: xor rsi, rdx
    rsi = t185;

    // 0x1404e37cc: imul rsi, rdx
    rsi = t186;

    // 0x1404e37d0: mov rcx, rsi
    rcx = v7139;

    // 0x1404e37d3: shr rcx, 0x3c
    rcx = t187;

    // 0x1404e37d7: mov rdi, rsi
    rdi = v7139;

    // 0x1404e37da: shr rdi, 0x20
    rdi = t188;

    // 0x1404e37de: shr rdi, cl
    rdi = t189;

    // 0x1404e37e1: xor rdi, rsi
    rdi = t190;

    // 0x1404e37e4: imul rdi, rdx
    rdi = t191;

    // 0x1404e37e8: xor rdi, rax
    rdi = t192;

    // 0x1404e37ef: mov rax, rdi
    rax = v7179;

    // 0x1404e37f2: sub rax, r15
    rax = t193;

    // 0x1404e37f5: sub rax, r12
    rax = v7199;

    // 0x1404e3802: add r14, rax
    r14 = t194;

    // 0x1404e380f: mov rsi, r10
    rsi = v6745;

    // 0x1404e3812: xor rsi, rdx
    rsi = t195;

    // 0x1404e3815: imul rsi, rdx
    rsi = t196;

    // 0x1404e3819: mov rcx, rsi
    rcx = v7236;

    // 0x1404e381c: shr rcx, 0x3c
    rcx = t197;

    // 0x1404e3820: mov rax, rsi
    rax = v7236;

    // 0x1404e3823: shr rax, 0x20
    rax = t198;

    // 0x1404e3827: shr rax, cl
    rax = t199;

    // 0x1404e382a: xor rax, rsi
    rax = t200;

    // 0x1404e3837: mov r8, r10
    r8 = v6745;

    // 0x1404e383a: xor r8, rdi
    r8 = t201;

    // 0x1404e383d: imul r8, rdi
    r8 = t202;

    // 0x1404e3841: mov rcx, r8
    rcx = v7283;

    // 0x1404e3844: shr rcx, 0x3c
    rcx = t203;

    // 0x1404e3848: mov rsi, r8
    rsi = v7283;

    // 0x1404e384b: shr rsi, 0x20
    rsi = t204;

    // 0x1404e384f: shr rsi, cl
    rsi = t205;

    // 0x1404e3852: imul rax, rdx
    rax = t206;

    // 0x1404e3856: xor rsi, r8
    rsi = t207;

    // 0x1404e3859: imul rsi, rdi
    rsi = t208;

    // 0x1404e385d: xor rsi, rax
    rsi = t209;

    // 0x1404e386a: mov rdi, r10
    rdi = v6745;

    // 0x1404e386d: xor rdi, rdx
    rdi = t210;

    // 0x1404e3870: imul rdi, rdx
    rdi = t211;

    // 0x1404e3874: mov rcx, rdi
    rcx = v7345;

    // 0x1404e3877: shr rcx, 0x3c
    rcx = t212;

    // 0x1404e387b: mov r8, rdi
    r8 = v7345;

    // 0x1404e387e: shr r8, 0x20
    r8 = t213;

    // 0x1404e3882: shr r8, cl
    r8 = t214;

    // 0x1404e388f: xor rcx, rsi
    rcx = t215;

    // 0x1404e3892: xor r8, rdi
    r8 = t216;

    // 0x1404e3895: imul r8, rdx
    r8 = t217;

    // 0x1404e3899: xor r8, rax
    r8 = t218;

    // 0x1404e38a6: xor rsi, r8
    rsi = t219;

    // 0x1404e38a9: or rsi, rcx
    rsi = t220;

    // 0x1404e38b6: mov rdi, r10
    rdi = v6745;

    // 0x1404e38b9: xor rdi, rdx
    rdi = t221;

    // 0x1404e38bc: imul rdi, rdx
    rdi = t222;

    // 0x1404e38c0: mov rcx, rdi
    rcx = v7428;

    // 0x1404e38c3: shr rcx, 0x3c
    rcx = t223;

    // 0x1404e38c7: mov r8, rdi
    r8 = v7428;

    // 0x1404e38ca: shr r8, 0x20
    r8 = t224;

    // 0x1404e38ce: shr r8, cl
    r8 = t225;

    // 0x1404e38d1: xor r8, rdi
    r8 = t226;

    // 0x1404e38d4: imul r8, rdx
    r8 = t227;

    // 0x1404e38d8: xor r8, rax
    r8 = t228;

    // 0x1404e38e5: xor rcx, r8
    rcx = t229;

    // 0x1404e38f2: mov r8, qword ptr [rbp - 0x50]
    r8 = v2878;

    // 0x1404e38fd: add rbx, r15
    rbx = v6789;

    // 0x1404e391c: or rcx, rsi
    rcx = t230;

    // 0x1404e391f: sete r11b
    r11 = t231;

    // 0x1404e3931: mov rdi, r10
    rdi = v6745;

    // 0x1404e3934: xor rdi, rsi
    rdi = t232;

    // 0x1404e3937: imul rdi, rsi
    rdi = t233;

    // 0x1404e393b: mov rcx, rdi
    rcx = v7585;

    // 0x1404e393e: shr rcx, 0x3c
    rcx = t234;

    // 0x1404e3942: mov r10, rdi
    r10 = v7585;

    // 0x1404e3945: shr r10, 0x20
    r10 = t235;

    // 0x1404e3949: shr r10, cl
    r10 = t236;

    // 0x1404e394c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5099;

    // 0x1404e3953: mov r9, qword ptr [rbp - 0x90]
    r9 = v5127;

    // 0x1404e395f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3076;

    // 0x1404e3966: mov r9, qword ptr [rbp - 0x20]
    r9 = v5154;

    // 0x1404e396f: xor r10, rdi
    r10 = t237;

    // 0x1404e3972: imul r10, rsi
    r10 = t238;

    // 0x1404e3976: xor r10, rax
    r10 = t239;

    // 0x1404e3980: mov rax, r10
    rax = v7671;

    // 0x1404e3983: sub rax, r15
    rax = t240;

    // 0x1404e3986: sub rax, r12
    rax = v7691;

    // 0x1404e3989: sub rax, r14
    rax = v7699;

    // 0x1404e398c: sub rax, rdx
    rax = v7707;

    // 0x1404e3999: add rcx, rax
    rcx = t241;

    // 0x1404e39a3: add rbx, rdx
    rbx = v7733;

    // 0x1404e39b3: mov edx, r11d
    rdx = t242;

    // 0x1404e39c1: add rax, rcx
    rax = v7751;

    // 0x1404e39c8: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2983;

    // 0x1404e39cf: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2805;

    // 0x1404e39d6: sub r14, r12
    r14 = t243;

    // 0x1404e39d9: mov rax, qword ptr [rbp - 0x48]
    rax = v6626;

    // 0x1404e39dd: or rax, qword ptr [rbp - 0x10]
    rax = v6433;

    // 0x1404e39e8: imul r14, rax
    r14 = v7807;

    // 0x1404e39ec: mov r15, r13
    r15 = v7121;

    // 0x1404e39ef: or r15, qword ptr [rbp - 0x30]
    r15 = v6878;

    // 0x1404e39f8: mov ecx, r12d
    rcx = t244;

    // 0x1404e39fb: and ecx, eax
    rcx = t245;

    // 0x1404e39fd: add ecx, ecx
    rcx = t246;

    // 0x1404e39ff: lea edi, [r12 + rax]
    rdi = t247;

    // 0x1404e3a08: and edi, edx
    rdi = t248;

    // 0x1404e3a0a: neg ecx
    rcx = t249;

    // 0x1404e3a0c: lea r8d, [r12 + rcx]
    r8 = t250;

    // 0x1404e3a10: add r8d, 0x70c0743
    r8 = t251;

    // 0x1404e3a17: and r8d, edx
    r8 = t252;

    // 0x1404e3a20: mov rsi, r12
    rsi = v7805;

    // 0x1404e3a23: shr rsi, 0x1c
    rsi = t253;

    // 0x1404e3a27: mov rdx, r12
    rdx = v7805;

    // 0x1404e3a2a: shr rdx, 0x1b
    rdx = t254;

    // 0x1404e3a2e: and edx, 0xf35318
    rdx = t255;

    // 0x1404e3a38: setb bl
    rbx = t256;

    // 0x1404e3a40: seta cl
    rcx = t257;

    // 0x1404e3a43: mov rax, qword ptr [rbp - 0x88]
    rax = v5417;

    // 0x1404e3a4a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5467;

    // 0x1404e3a4e: mov r10, qword ptr [rbp - 0x118]
    r10 = v6063;

    // 0x1404e3a59: add esi, ebx
    rsi = t258;

    // 0x1404e3a61: lea edi, [rsi + r10]
    rdi = t259;

    // 0x1404e3a65: mov r11d, edi
    r11 = t259;

    // 0x1404e3a68: and r11d, r9d
    r11 = t260;

    // 0x1404e3a6b: sub edi, edx
    rdi = t261;

    // 0x1404e3a6d: sub edi, ecx
    rdi = t262;

    // 0x1404e3a6f: and r9d, edi
    r9 = t263;

    // 0x1404e3a72: shl rdi, 0x1c
    rdi = t264;

    // 0x1404e3a76: or r8, rdi
    r8 = t265;

    // 0x1404e3a79: mov rax, r12
    rax = v7805;

    // 0x1404e3a7c: mov rdi, r12
    rdi = v7805;

    // 0x1404e3a7f: shr rdi, 0x38
    rdi = t266;

    // 0x1404e3a83: shr rax, 0x37
    rax = t267;

    // 0x1404e3a87: and al, 0xd5
    rax = t268;

    // 0x1404e3a8c: setb r10b
    r10 = t269;

    // 0x1404e3a96: sete sil
    rsi = t270;

    // 0x1404e3a9a: and bl, sil
    rbx = t271;

    // 0x1404e3a9d: or bl, r10b
    rbx = t272;

    // 0x1404e3aa0: or edx, ecx
    rdx = t273;

    // 0x1404e3aa2: sete dl
    rdx = t274;

    // 0x1404e3aa5: and cl, dl
    rcx = t275;

    // 0x1404e3aaa: seta dl
    rdx = t276;

    // 0x1404e3aad: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5785;

    // 0x1404e3ab4: mov r9, qword ptr [rbp - 0x128]
    r9 = v6084;

    // 0x1404e3abb: mov r10, qword ptr [rbp - 0x120]
    r10 = v6111;

    // 0x1404e3ac6: or dl, cl
    rdx = t277;

    // 0x1404e3ac8: add dl, al
    rdx = t278;

    // 0x1404e3aca: add bl, dil
    rbx = t279;

    // 0x1404e3ad7: and r8, rax
    r8 = t280;

    // 0x1404e3ada: sub bl, dl
    rbx = t281;

    // 0x1404e3adc: add bl, 0x6a
    rbx = t282;

    // 0x1404e3adf: movzx eax, bl
    rax = t283;

    // 0x1404e3ae2: shl rax, 0x38
    rax = t284;

    // 0x1404e3ae6: or r8, rax
    r8 = t285;

    // 0x1404e3ae9: mov al, byte ptr [rbp - 0x18]
    rax = t286;

    // 0x1404e3aec: or al, byte ptr [rbp - 0x28]
    rax = t287;

    // 0x1404e3aef: mov cl, byte ptr [rbp - 0x38]
    rcx = t288;

    // 0x1404e3af2: mov dl, byte ptr [rbp - 1]
    rdx = t289;

    // 0x1404e3af5: or cl, dl
    rcx = t290;

    // 0x1404e3af7: or cl, al
    rcx = t291;

    // 0x1404e3af9: mov r12, qword ptr [rbp - 0x20]
    r12 = v7762;

    // 0x1404e3afd: mov r13, r12
    r13 = v8250;

    // 0x1404e3b00: mov r11, qword ptr [rbp - 0x58]
    r11 = v7530;

    // 0x1404e3b04: or r13, r11
    r13 = v8254;

    // 0x1404e3b07: mov al, byte ptr [rbp - 8]
    rax = t292;

    // 0x1404e3b0a: or al, dl
    rax = t293;

    // 0x1404e3b0f: and cl, al
    rcx = t294;

    // 0x1404e3b11: movzx eax, cl
    rax = t295;

    // 0x1404e3b14: or rax, r13
    rax = v8285;

    // 0x1404e3b17: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2983;

    // 0x1404e3b1e: sub rcx, r8
    rcx = t296;

    // 0x1404e3b21: imul rcx, rax
    rcx = t297;

    // 0x1404e3b25: add rcx, r8
    rcx = t298;

    // 0x1404e3b28: mov rax, qword ptr [rbp - 0xb8]
    rax = v2805;

    // 0x1404e3b2f: sub r8, rax
    r8 = t299;

    // 0x1404e3b32: sub r8, r14
    r8 = t300;

    // 0x1404e3b39: add r8, r14
    r8 = v7835;

    // 0x1404e3b3c: add rax, r8
    rax = t301;

    // 0x1404e3b3f: neg r8
    r8 = t302;

    // 0x1404e3b46: add r8, rax
    r8 = v8346;

    // 0x1404e3b49: mov rbx, qword ptr [rbp - 0x170]
    rbx = v2673;

    // 0x1404e3b50: mov rax, qword ptr [rbp - 0x40]
    rax = v7784;

    // 0x1404e3b5f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3783;

    // 0x1404e3b66: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3955;

    // 0x1404e3b6d: sub rdi, rdx
    rdi = t303;

    // 0x1404e3b70: mov rax, rdi
    rax = v8415;

    // 0x1404e3b73: mov r9, qword ptr [rbp - 0x90]
    r9 = v7817;

    // 0x1404e3b7a: imul rax, r9
    rax = v8423;

    // 0x1404e3b7e: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3076;

    // 0x1404e3b85: mov rcx, r10
    rcx = v8431;

    // 0x1404e3b88: sub rcx, rdx
    rcx = t304;

    // 0x1404e3b8b: add rdx, rax
    rdx = t305;

    // 0x1404e3b8e: sub rcx, rax
    rcx = t306;

    // 0x1404e3b91: sub rdi, rax
    rdi = t307;

    // 0x1404e3b98: add rdx, rcx
    rdx = v8443;

    // 0x1404e3b9b: sub rdi, rcx
    rdi = v8459;

    // 0x1404e3ba2: add rdi, rdx
    rdi = v8471;

    // 0x1404e3bac: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3024;

    // 0x1404e3bb3: imul eax, ecx, 0x84329a9d
    rax = t308;

    // 0x1404e3bb9: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5588;

    // 0x1404e3bc0: sub rdx, rax
    rdx = t309;

    // 0x1404e3bc3: imul rdx, r9
    rdx = v8519;

    // 0x1404e3bc7: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4105;

    // 0x1404e3bce: sub rdi, rax
    rdi = t310;

    // 0x1404e3bd1: add rax, rdx
    rax = t311;

    // 0x1404e3bd4: sub rdi, rdx
    rdi = t312;

    // 0x1404e3bdb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3011;

    // 0x1404e3be2: sub rdx, rax
    rdx = t313;

    // 0x1404e3be5: add rax, rdi
    rax = v8541;

    // 0x1404e3be8: sub rdx, rdi
    rdx = v8563;

    // 0x1404e3bef: add rdx, rax
    rdx = v8571;

    // 0x1404e3bf9: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3925;

    // 0x1404e3c00: sub rcx, rdx
    rcx = t314;

    // 0x1404e3c03: mov rax, r11
    rax = v8254;

    // 0x1404e3c06: or rax, qword ptr [rbp - 0x10]
    rax = v6433;

    // 0x1404e3c0a: or rax, r12
    rax = v8622;

    // 0x1404e3c0d: or rax, r15
    rax = v8629;

    // 0x1404e3c10: mov r14, qword ptr [rbp - 0x48]
    r14 = v6626;

    // 0x1404e3c14: or rax, r14
    rax = v8636;

    // 0x1404e3c17: imul rax, rcx
    rax = v8612;

    // 0x1404e3c1b: add rax, rdx
    rax = t315;

    // 0x1404e3c25: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3037;

    // 0x1404e3c2c: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3940;

    // 0x1404e3c33: sub rdi, rcx
    rdi = t316;

    // 0x1404e3c36: mov rax, rdi
    rax = v8679;

    // 0x1404e3c39: imul rax, r9
    rax = v8687;

    // 0x1404e3c3d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2805;

    // 0x1404e3c44: sub rdx, rcx
    rdx = t317;

    // 0x1404e3c47: add rcx, rax
    rcx = t318;

    // 0x1404e3c4a: sub rdx, rax
    rdx = t319;

    // 0x1404e3c4d: sub rdi, rax
    rdi = t320;

    // 0x1404e3c54: add rcx, rdx
    rcx = v8703;

    // 0x1404e3c57: sub rdi, rdx
    rdi = v8719;

    // 0x1404e3c5e: add rdi, rcx
    rdi = v8731;

    // 0x1404e3c61: mov r8, qword ptr [rbp - 0x180]
    r8 = v3063;

    // 0x1404e3c79: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3050;

    // 0x1404e3c9a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2820;

    // 0x1404e3ca1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7561;

    // 0x1404e3ca5: or esi, edi
    rsi = t321;

    // 0x1404e3caa: mov al, byte ptr [rbp - 0x28]
    rax = t322;

    // 0x1404e3cad: or al, byte ptr [rbp - 0x38]
    rax = t323;

    // 0x1404e3cb0: mov r8b, byte ptr [rbp - 0x18]
    r8 = t324;

    // 0x1404e3cb4: or r8b, byte ptr [rbp - 1]
    r8 = t325;

    // 0x1404e3cb8: or r8b, al
    r8 = t326;

    // 0x1404e3cbb: and r8b, byte ptr [rbp - 8]
    r8 = t327;

    // 0x1404e3cbf: movzx eax, r8b
    rax = t328;

    // 0x1404e3cc3: or rax, rsi
    rax = v8863;

    // 0x1404e3cc6: imul rdx, rax
    rdx = t329;

    // 0x1404e3cca: imul rax, rcx
    rax = t330;

    // 0x1404e3cce: add rax, qword ptr [rbp - 0xd8]
    rax = t331;

    // 0x1404e3cd5: adc rdx, qword ptr [rbp - 0xe0]
    rdx = t332;

    // 0x1404e3cf7: sub rax, r10
    rax = t333;

    // 0x1404e3d04: add rcx, rax
    rcx = t334;

    // 0x1404e3d07: imul rcx, r9
    rcx = v8937;

    // 0x1404e3d18: sub rax, r10
    rax = t335;

    // 0x1404e3d1b: sub rax, rcx
    rax = t336;

    // 0x1404e3d28: add rdx, rax
    rdx = t337;

    // 0x1404e3d2f: add rdx, rcx
    rdx = v8945;

    // 0x1404e3d32: add r10, rdx
    r10 = t338;

    // 0x1404e3d35: neg rdx
    rdx = t339;

    // 0x1404e3d3c: add rdx, r10
    rdx = v8996;

    // 0x1404e3d50: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3970;

    // 0x1404e3d57: sub rax, rcx
    rax = v9035;

    // 0x1404e3d5a: mov r9, r14
    r9 = v8643;

    // 0x1404e3d61: add rax, rcx
    rax = v9037;

    // 0x1404e3d6e: sub rcx, rax
    rcx = v9061;

    // 0x1404e3d71: mov r15, qword ptr [rbp - 0x68]
    r15 = v7121;

    // 0x1404e3d86: sub rdx, rax
    rdx = v9079;

    // 0x1404e3d89: add rax, rcx
    rax = v9073;

    // 0x1404e3d8c: sub rdx, rcx
    rdx = v9086;

    // 0x1404e3da0: add rcx, rax
    rcx = v9094;

    // 0x1404e3db7: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2998;

    // 0x1404e3dbe: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2792;

    // 0x1404e3ddd: add rdx, qword ptr [rbp - 0x70]
    rdx = t340;

    // 0x1404e3de5: sub rdx, rcx
    rdx = v9184;

    // 0x1404e3df2: add rdi, rdx
    rdi = t341;

    // 0x1404e3e09: sub r10, rcx
    r10 = v9228;

    // 0x1404e3e0c: mov rsi, r10
    rsi = v9236;

    // 0x1404e3e0f: sub rsi, rdi
    rsi = v9244;

    // 0x1404e3e23: add r10, qword ptr [rbp - 0x98]
    r10 = t342;

    // 0x1404e3e2a: sub r10, rdi
    r10 = v9268;

    // 0x1404e3e2d: sub r10, r8
    r10 = v9276;

    // 0x1404e3e3a: add rsi, r10
    rsi = t343;

    // 0x1404e3e41: add rcx, rax
    rcx = v9145;

    // 0x1404e3e44: add rcx, rdi
    rcx = v9306;

    // 0x1404e3e47: add rcx, r8
    rcx = v9314;

    // 0x1404e3e57: add rax, rsi
    rax = v9332;

    // 0x1404e3e61: add rdx, qword ptr [rbp - 0xa0]
    rdx = v9220;

    // 0x1404e3e79: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6433;

    // 0x1404e3e7d: imul rax, rdi
    rax = v9378;

    // 0x1404e3e8b: imul rdi, rcx
    rdi = v9386;

    // 0x1404e3ea1: sub rdi, rdx
    rdi = v9388;

    // 0x1404e3eb6: sub rdi, rsi
    rdi = v9400;

    // 0x1404e3ec0: sub rdi, rcx
    rdi = v9422;

    // 0x1404e3ec3: mov r8, rdi
    r8 = v9442;

    // 0x1404e3eda: add rax, rdx
    rax = v9466;

    // 0x1404e3edd: add rax, rsi
    rax = v9474;

    // 0x1404e3ee0: add rax, rcx
    rax = v9482;

    // 0x1404e3ee3: add rax, rdi
    rax = v9490;

    // 0x1404e3ef7: mov r12, rbx
    r12 = v8374;

    // 0x1404e3f01: pop rbp
    rbp = v2057;

    // 0x1403ca26d: mov rsp, r12
    rsp = v9524;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8366;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8308;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8491;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8591;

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
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8656;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8751;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t344;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9016;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9609;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9552;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9552;

    // 0x1401b0898: imul rdx, rax
    rdx = t345;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9683;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t346;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9683;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t347;

    // 0x1401b08aa: shr rbx, cl
    rbx = t348;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t349;

    // 0x1401b08b0: imul rbx, rax
    rbx = t350;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t351;

    // 0x1401b08c1: imul rax, rbx
    rax = t352;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t353;

    // 0x1401b08d2: xor rcx, rax
    rcx = t354;

    // 0x1401b08df: imul rax, rbx
    rax = t355;

    // 0x1401b08ed: xor r8, rax
    r8 = t356;

    // 0x1401b08fa: imul rax, rbx
    rax = t357;

    // 0x1401b0905: sub r9, rax
    r9 = t358;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t359;
    *(uint8_t*)0x7fff001fee4e = t360;
    *(uint8_t*)0x7fff001fee4d = t361;
    *(uint8_t*)0x7fff001fee4c = t362;
    *(uint8_t*)0x7fff001fee4b = t363;
    *(uint8_t*)0x7fff001fee4a = t364;
    *(uint8_t*)0x7fff001fee49 = t365;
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
    *(uint8_t*)0x7fff001fee77 = t366;
    *(uint8_t*)0x7fff001fee76 = t367;
    *(uint8_t*)0x7fff001fee75 = t368;
    *(uint8_t*)0x7fff001fee74 = t369;
    *(uint8_t*)0x7fff001fee73 = t370;
    *(uint8_t*)0x7fff001fee72 = t371;
    *(uint8_t*)0x7fff001fee71 = t372;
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
    *(uint8_t*)0x7fff001fee97 = t373;
    *(uint8_t*)0x7fff001fee96 = t374;
    *(uint8_t*)0x7fff001fee95 = t375;
    *(uint8_t*)0x7fff001fee94 = t376;
    *(uint8_t*)0x7fff001fee93 = t377;
    *(uint8_t*)0x7fff001fee92 = t378;
    *(uint8_t*)0x7fff001fee91 = t379;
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
    *(uint8_t*)0x7fff001feecf = t380;
    *(uint8_t*)0x7fff001feece = t381;
    *(uint8_t*)0x7fff001feecd = t382;
    *(uint8_t*)0x7fff001feecc = t383;
    *(uint8_t*)0x7fff001feecb = t384;
    *(uint8_t*)0x7fff001feeca = t385;
    *(uint8_t*)0x7fff001feec9 = t386;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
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
    *(uint8_t*)0x7fff001fef2f = t394;
    *(uint8_t*)0x7fff001fef2e = t395;
    *(uint8_t*)0x7fff001fef2d = t396;
    *(uint8_t*)0x7fff001fef2c = t397;
    *(uint8_t*)0x7fff001fef2b = t398;
    *(uint8_t*)0x7fff001fef2a = t399;
    *(uint8_t*)0x7fff001fef29 = t400;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t401;
    *(uint8_t*)0x7fff001fef3e = t402;
    *(uint8_t*)0x7fff001fef3d = t403;
    *(uint8_t*)0x7fff001fef3c = t404;
    *(uint8_t*)0x7fff001fef3b = t405;
    *(uint8_t*)0x7fff001fef3a = t406;
    *(uint8_t*)0x7fff001fef39 = t407;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t408;
    *(uint8_t*)0x7fff001fef46 = t409;
    *(uint8_t*)0x7fff001fef45 = t410;
    *(uint8_t*)0x7fff001fef44 = t411;
    *(uint8_t*)0x7fff001fef43 = t412;
    *(uint8_t*)0x7fff001fef42 = t413;
    *(uint8_t*)0x7fff001fef41 = t414;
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
    *(uint8_t*)0x7fff001fef67 = t415;
    *(uint8_t*)0x7fff001fef66 = t416;
    *(uint8_t*)0x7fff001fef65 = t417;
    *(uint8_t*)0x7fff001fef64 = t418;
    *(uint8_t*)0x7fff001fef63 = t419;
    *(uint8_t*)0x7fff001fef62 = t420;
    *(uint8_t*)0x7fff001fef61 = t421;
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
    *(uint8_t*)0x7fff001fef97 = t422;
    *(uint8_t*)0x7fff001fef96 = t423;
    *(uint8_t*)0x7fff001fef95 = t424;
    *(uint8_t*)0x7fff001fef94 = t425;
    *(uint8_t*)0x7fff001fef93 = t426;
    *(uint8_t*)0x7fff001fef92 = t427;
    *(uint8_t*)0x7fff001fef91 = t428;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t429;
    *(uint8_t*)0x7fff001fef9e = t430;
    *(uint8_t*)0x7fff001fef9d = t431;
    *(uint8_t*)0x7fff001fef9c = t432;
    *(uint8_t*)0x7fff001fef9b = t433;
    *(uint8_t*)0x7fff001fef9a = t434;
    *(uint8_t*)0x7fff001fef99 = t435;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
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

    // 0x14047af3f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425fef01: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425fef12: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404e2a40: push rbp
    *(uint8_t*)0x7fff001fee37 = t415;
    *(uint8_t*)0x7fff001fee36 = t416;
    *(uint8_t*)0x7fff001fee35 = t417;
    *(uint8_t*)0x7fff001fee34 = t418;
    *(uint8_t*)0x7fff001fee33 = t419;
    *(uint8_t*)0x7fff001fee32 = t420;
    *(uint8_t*)0x7fff001fee31 = t421;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404e2a4f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x4f;
    *(uint8_t*)0x7fff001fed3e = 0xeb;
    *(uint8_t*)0x7fff001fed3d = 0x18;
    *(uint8_t*)0x7fff001fed3c = 0xf0;
    *(uint8_t*)0x7fff001fed3b = 0xed;
    *(uint8_t*)0x7fff001fed3a = 0x7e;
    *(uint8_t*)0x7fff001fed39 = 0x1d;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x1404e2a5b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t443;
    *(uint8_t*)0x7fff001fed7e = t444;
    *(uint8_t*)0x7fff001fed7d = t445;
    *(uint8_t*)0x7fff001fed7c = t446;
    *(uint8_t*)0x7fff001fed7b = t447;
    *(uint8_t*)0x7fff001fed7a = t448;
    *(uint8_t*)0x7fff001fed79 = t449;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x1404e2aa9: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xbac846ee8b7e99e4;

    // 0x1404e2abd: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xe49ef7ea5c80ff8e;

    // 0x1404e2ace: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xe49ef7ea5c80ff8d;

    // 0x1404e2ad4: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1404e2add: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2878;

    // 0x1404e2af1: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1404e2afd: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t450;
    *(uint8_t*)0x7fff001fedf6 = t451;
    *(uint8_t*)0x7fff001fedf5 = t452;
    *(uint8_t*)0x7fff001fedf4 = t453;
    *(uint8_t*)0x7fff001fedf3 = t454;
    *(uint8_t*)0x7fff001fedf2 = t455;
    *(uint8_t*)0x7fff001fedf1 = t456;
    *(uint64_t*)0x7fff001fedf0 = v2970;

    // 0x1404e2b06: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t457;
    *(uint8_t*)0x7fff001fed46 = t458;
    *(uint8_t*)0x7fff001fed45 = t459;
    *(uint8_t*)0x7fff001fed44 = t460;
    *(uint8_t*)0x7fff001fed43 = t461;
    *(uint8_t*)0x7fff001fed42 = t462;
    *(uint8_t*)0x7fff001fed41 = t463;
    *(uint64_t*)0x7fff001fed40 = v2983;

    // 0x1404e2b1d: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2998;

    // 0x1404e2b2c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3011;

    // 0x1404e2b3b: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = t464;
    *(uint8_t*)0x7fff001fecce = t465;
    *(uint8_t*)0x7fff001feccd = t466;
    *(uint8_t*)0x7fff001feccc = t467;
    *(uint8_t*)0x7fff001feccb = t468;
    *(uint8_t*)0x7fff001fecca = t469;
    *(uint8_t*)0x7fff001fecc9 = t470;
    *(uint64_t*)0x7fff001fecc8 = v3024;

    // 0x1404e2b4a: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t471;
    *(uint8_t*)0x7fff001fecbe = t472;
    *(uint8_t*)0x7fff001fecbd = t473;
    *(uint8_t*)0x7fff001fecbc = t474;
    *(uint8_t*)0x7fff001fecbb = t475;
    *(uint8_t*)0x7fff001fecba = t476;
    *(uint8_t*)0x7fff001fecb9 = t477;
    *(uint64_t*)0x7fff001fecb8 = v3037;

    // 0x1404e2b59: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3050;

    // 0x1404e2b68: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3063;

    // 0x1404e2b77: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t478;
    *(uint8_t*)0x7fff001fed86 = t479;
    *(uint8_t*)0x7fff001fed85 = t480;
    *(uint8_t*)0x7fff001fed84 = t481;
    *(uint8_t*)0x7fff001fed83 = t482;
    *(uint8_t*)0x7fff001fed82 = t483;
    *(uint8_t*)0x7fff001fed81 = t484;
    *(uint64_t*)0x7fff001fed80 = v3076;

    // 0x1404e2b88: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed27 = t457;
    *(uint8_t*)0x7fff001fed26 = t458;
    *(uint8_t*)0x7fff001fed25 = t459;
    *(uint8_t*)0x7fff001fed24 = t460;
    *(uint8_t*)0x7fff001fed23 = t461;
    *(uint8_t*)0x7fff001fed22 = t462;
    *(uint8_t*)0x7fff001fed21 = t463;
    *(uint64_t*)0x7fff001fed20 = v2983;

    // 0x1404e2bc0: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fed27 = t485;
    *(uint8_t*)0x7fff001fed26 = t486;
    *(uint8_t*)0x7fff001fed25 = t487;
    *(uint8_t*)0x7fff001fed24 = t488;
    *(uint8_t*)0x7fff001fed23 = t489;
    *(uint8_t*)0x7fff001fed22 = t490;
    *(uint8_t*)0x7fff001fed21 = t491;
    *(uint64_t*)0x7fff001fed20 = v2996;

    // 0x1404e2be8: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2941;

    // 0x1404e2bfc: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001fed27 = t471;
    *(uint8_t*)0x7fff001fed26 = t472;
    *(uint8_t*)0x7fff001fed25 = t473;
    *(uint8_t*)0x7fff001fed24 = t474;
    *(uint8_t*)0x7fff001fed23 = t475;
    *(uint8_t*)0x7fff001fed22 = t476;
    *(uint8_t*)0x7fff001fed21 = t477;
    *(uint64_t*)0x7fff001fed20 = v3037;

    // 0x1404e2c44: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x1ffbda8f6da69f14;

    // 0x1404e2c55: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001fed27 = t464;
    *(uint8_t*)0x7fff001fed26 = t465;
    *(uint8_t*)0x7fff001fed25 = t466;
    *(uint8_t*)0x7fff001fed24 = t467;
    *(uint8_t*)0x7fff001fed23 = t468;
    *(uint8_t*)0x7fff001fed22 = t469;
    *(uint8_t*)0x7fff001fed21 = t470;
    *(uint64_t*)0x7fff001fed20 = v3024;

    // 0x1404e2c80: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3355;

    // 0x1404e2cf9: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed20 = v3505;

    // 0x1404e2d34: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0xb5;
    *(uint8_t*)0x7fff001fed8e = 0x75;
    *(uint8_t*)0x7fff001fed8d = 0x94;
    *(uint8_t*)0x7fff001fed8c = 0x29;
    *(uint8_t*)0x7fff001fed8b = 0x8a;
    *(uint8_t*)0x7fff001fed8a = 0x57;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2820;

    // 0x1404e2da7: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3312;

    // 0x1404e2db1: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x1404e2dcb: mov r11d, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1404e2dce: and r11d, r14d
    *(bytes<0>*)<sym> = t493;

    // 0x1404e2dd1: lea eax, [r15 + 8]
    *(bytes<0>*)<sym> = t494;

    // 0x1404e2dd5: and eax, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x1404e2de1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t496;
    *(uint8_t*)0x7fff001fed4e = t497;
    *(uint8_t*)0x7fff001fed4d = t498;
    *(uint8_t*)0x7fff001fed4c = t499;
    *(uint8_t*)0x7fff001fed4b = t500;
    *(uint8_t*)0x7fff001fed4a = t501;
    *(uint8_t*)0x7fff001fed49 = t502;
    *(uint64_t*)0x7fff001fed48 = v3783;

    // 0x1404e2dec: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t503;
    *(uint8_t*)0x7fff001fedae = t504;
    *(uint8_t*)0x7fff001fedad = t505;
    *(uint8_t*)0x7fff001fedac = t506;
    *(uint8_t*)0x7fff001fedab = t507;
    *(uint8_t*)0x7fff001fedaa = t508;
    *(uint8_t*)0x7fff001feda9 = t509;
    *(uint64_t*)0x7fff001feda8 = v3822;

    // 0x1404e2df3: mov r14d, edi
    *(bytes<0>*)<sym> = t510;

    // 0x1404e2df6: and r14d, r15d
    *(bytes<0>*)<sym> = t511;

    // 0x1404e2dff: cmp eax, r11d
    *(bytes<0>*)<sym> = t512;

    // 0x1404e2e02: mov r11d, edi
    *(bytes<0>*)<sym> = t510;

    // 0x1404e2e05: adc r11d, 0
    *(bytes<0>*)<sym> = t513;

    // 0x1404e2e13: and r15d, r12d
    *(bytes<0>*)<sym> = t514;

    // 0x1404e2e1a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t515;
    *(uint8_t*)0x7fff001fedb6 = t516;
    *(uint8_t*)0x7fff001fedb5 = t517;
    *(uint8_t*)0x7fff001fedb4 = t518;
    *(uint8_t*)0x7fff001fedb3 = t519;
    *(uint8_t*)0x7fff001fedb2 = t520;
    *(uint8_t*)0x7fff001fedb1 = t521;
    *(uint64_t*)0x7fff001fedb0 = v3897;

    // 0x1404e2e1e: cmp r15d, r14d
    *(bytes<0>*)<sym> = t522;

    // 0x1404e2e2f: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xd4;
    *(uint8_t*)0x7fff001fecde = 0xcd;
    *(uint8_t*)0x7fff001fecdd = 0xe3;
    *(uint8_t*)0x7fff001fecdc = 0x46;
    *(uint8_t*)0x7fff001fecdb = 0xc6;
    *(uint8_t*)0x7fff001fecda = 0x40;
    *(uint8_t*)0x7fff001fecd9 = 0x83;
    *(uint64_t*)0x7fff001fecd8 = v3925;

    // 0x1404e2e44: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xd4;
    *(uint8_t*)0x7fff001fecd6 = 0xcd;
    *(uint8_t*)0x7fff001fecd5 = 0xe3;
    *(uint8_t*)0x7fff001fecd4 = 0x46;
    *(uint8_t*)0x7fff001fecd3 = 0xc6;
    *(uint8_t*)0x7fff001fecd2 = 0x40;
    *(uint8_t*)0x7fff001fecd1 = 0x83;
    *(uint64_t*)0x7fff001fecd0 = v3940;

    // 0x1404e2e59: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xd4;
    *(uint8_t*)0x7fff001fece6 = 0xcd;
    *(uint8_t*)0x7fff001fece5 = 0xe3;
    *(uint8_t*)0x7fff001fece4 = 0x46;
    *(uint8_t*)0x7fff001fece3 = 0xc6;
    *(uint8_t*)0x7fff001fece2 = 0x40;
    *(uint8_t*)0x7fff001fece1 = 0x83;
    *(uint64_t*)0x7fff001fece0 = v3955;

    // 0x1404e2e6e: mov edx, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1404e2e74: movzx edx, dx
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x1404e2eca: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2897;

    // 0x1404e2ee6: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x22;
    *(uint8_t*)0x7fff001fecee = 0xc4;
    *(uint8_t*)0x7fff001feced = 0x94;
    *(uint8_t*)0x7fff001fecec = 0x66;
    *(uint8_t*)0x7fff001feceb = 0x64;
    *(uint8_t*)0x7fff001fecea = 0x80;
    *(uint8_t*)0x7fff001fece9 = 0x44;
    *(uint64_t*)0x7fff001fece8 = v4105;

    // 0x1404e2ef7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t526;
    *(uint8_t*)0x7fff001fee1e = t527;
    *(uint8_t*)0x7fff001fee1d = t528;
    *(uint8_t*)0x7fff001fee1c = t529;
    *(uint8_t*)0x7fff001fee1b = t530;
    *(uint8_t*)0x7fff001fee1a = t531;
    *(uint8_t*)0x7fff001fee19 = t532;
    *(uint64_t*)0x7fff001fee18 = v4126;

    // 0x1404e2f03: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3970;

    // 0x1404e2f20: mov edx, r12d
    *(bytes<0>*)<sym> = t533;

    // 0x1404e2f23: and edx, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x1404e2f25: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = t535;
    *(uint8_t*)0x7fff001fee22 = t536;
    *(uint8_t*)0x7fff001fee21 = t537;
    *(uint32_t*)0x7fff001fee20 = v4195;

    // 0x1404e2f28: lea edi, [r12 + 0x60]
    *(bytes<0>*)<sym> = t538;

    // 0x1404e2f2d: and edi, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x1404e2f36: mov edx, r13d
    *(bytes<0>*)<sym> = t540;

    // 0x1404e2f39: and edx, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x1404e2f3b: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = t542;
    *(uint8_t*)0x7fff001fee2a = t543;
    *(uint8_t*)0x7fff001fee29 = t544;
    *(uint32_t*)0x7fff001fee28 = v4233;

    // 0x1404e2f40: cmp edi, 0x60
    *(bytes<0>*)<sym> = t545;

    // 0x1404e2f46: lea ebx, [rdx + r13]
    *(bytes<0>*)<sym> = t546;

    // 0x1404e2f5b: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = t547;

    // 0x1404e2f69: movzx edx, dl
    *(bytes<0>*)<sym> = t548;
    *(bytes<0>*)<sym> = t549;

    // 0x1404e2f9b: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x66;
    *(uint8_t*)0x7fff001fecf6 = 0x58;
    *(uint8_t*)0x7fff001fecf5 = 0xeb;
    *(uint8_t*)0x7fff001fecf4 = 0x63;
    *(uint8_t*)0x7fff001fecf3 = 0x2e;
    *(uint8_t*)0x7fff001fecf2 = 0xd9;
    *(uint8_t*)0x7fff001fecf1 = 0x43;
    *(uint64_t*)0x7fff001fecf0 = v4362;

    // 0x1404e2fb1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x61;
    *(uint8_t*)0x7fff001fed5e = 0x3c;
    *(uint8_t*)0x7fff001fed5d = 0x64;
    *(uint8_t*)0x7fff001fed5c = 0x68;
    *(uint8_t*)0x7fff001fed5b = 0xa4;
    *(uint8_t*)0x7fff001fed5a = 0x60;
    *(uint8_t*)0x7fff001fed59 = 0x2d;
    *(uint64_t*)0x7fff001fed58 = v4389;

    // 0x1404e2fbc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4408;

    // 0x1404e2fc3: lea ecx, [r12 + 0x50]
    *(bytes<0>*)<sym> = t550;

    // 0x1404e2fcd: and ecx, eax
    *(bytes<0>*)<sym> = t551;

    // 0x1404e2fd1: cmp ecx, 0x50
    *(bytes<0>*)<sym> = t552;

    // 0x1404e2fd7: lea eax, [rbx + r13]
    *(bytes<0>*)<sym> = t553;

    // 0x1404e2fe5: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t554;

    // 0x1404e2ff2: movzx eax, bl
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x1404e2fff: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t557;
    *(uint8_t*)0x7fff001fedee = t558;
    *(uint8_t*)0x7fff001feded = t559;
    *(uint8_t*)0x7fff001fedec = t560;
    *(uint8_t*)0x7fff001fedeb = t561;
    *(uint8_t*)0x7fff001fedea = t562;
    *(uint8_t*)0x7fff001fede9 = t563;
    *(uint64_t*)0x7fff001fede8 = v4518;

    // 0x1404e3014: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t564;
    *(uint8_t*)0x7fff001fee06 = t565;
    *(uint8_t*)0x7fff001fee05 = t566;
    *(uint8_t*)0x7fff001fee04 = t567;
    *(uint8_t*)0x7fff001fee03 = t568;
    *(uint8_t*)0x7fff001fee02 = t569;
    *(uint8_t*)0x7fff001fee01 = t570;
    *(uint64_t*)0x7fff001fee00 = v4548;

    // 0x1404e3018: lea ebx, [r12 + 0x40]
    *(bytes<0>*)<sym> = t571;

    // 0x1404e3022: and ebx, eax
    *(bytes<0>*)<sym> = t572;

    // 0x1404e3026: cmp ebx, 0x40
    *(bytes<0>*)<sym> = t573;

    // 0x1404e302c: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t574;

    // 0x1404e303a: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t575;

    // 0x1404e3048: movzx eax, al
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x1404e3055: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t578;
    *(uint8_t*)0x7fff001fedbe = t579;
    *(uint8_t*)0x7fff001fedbd = t580;
    *(uint8_t*)0x7fff001fedbc = t581;
    *(uint8_t*)0x7fff001fedbb = t582;
    *(uint8_t*)0x7fff001fedba = t583;
    *(uint8_t*)0x7fff001fedb9 = t584;
    *(uint64_t*)0x7fff001fedb8 = v4654;

    // 0x1404e3066: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t585;
    *(uint8_t*)0x7fff001fedce = t586;
    *(uint8_t*)0x7fff001fedcd = t587;
    *(uint8_t*)0x7fff001fedcc = t588;
    *(uint8_t*)0x7fff001fedcb = t589;
    *(uint8_t*)0x7fff001fedca = t590;
    *(uint8_t*)0x7fff001fedc9 = t591;
    *(uint64_t*)0x7fff001fedc8 = v4684;

    // 0x1404e306a: lea ebx, [r12 + 0x30]
    *(bytes<0>*)<sym> = t592;

    // 0x1404e3075: and ebx, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x1404e3078: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t594;

    // 0x1404e307b: mov eax, r13d
    *(bytes<0>*)<sym> = t540;

    // 0x1404e307e: adc eax, 0
    *(bytes<0>*)<sym> = t595;

    // 0x1404e3085: mov qword ptr [r9 + rcx], r8
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v4180;

    // 0x1404e3092: and ecx, r10d
    *(bytes<0>*)<sym> = t596;

    // 0x1404e3095: cmp ecx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t597;

    // 0x1404e30ab: mov eax, esi
    *(bytes<0>*)<sym> = t598;

    // 0x1404e30b3: movzx eax, al
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x1404e30c0: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t601;
    *(uint8_t*)0x7fff001fee1e = t602;
    *(uint8_t*)0x7fff001fee1d = t603;
    *(uint8_t*)0x7fff001fee1c = t604;
    *(uint8_t*)0x7fff001fee1b = t605;
    *(uint8_t*)0x7fff001fee1a = t606;
    *(uint8_t*)0x7fff001fee19 = t607;
    *(uint64_t*)0x7fff001fee18 = v4831;

    // 0x1404e30ce: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t608;
    *(uint8_t*)0x7fff001fedfe = t609;
    *(uint8_t*)0x7fff001fedfd = t610;
    *(uint8_t*)0x7fff001fedfc = t611;
    *(uint8_t*)0x7fff001fedfb = t612;
    *(uint8_t*)0x7fff001fedfa = t613;
    *(uint8_t*)0x7fff001fedf9 = t614;
    *(uint64_t*)0x7fff001fedf8 = v4859;

    // 0x1404e30d2: lea r8d, [r12 + 0x20]
    *(bytes<0>*)<sym> = t615;

    // 0x1404e30dc: and r8d, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x1404e30e1: cmp r8d, 0x20
    *(bytes<0>*)<sym> = t617;

    // 0x1404e30e8: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t618;

    // 0x1404e30f6: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t619;

    // 0x1404e3104: movzx eax, al
    *(bytes<0>*)<sym> = t620;
    *(bytes<0>*)<sym> = t621;

    // 0x1404e3111: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t622;
    *(uint8_t*)0x7fff001fedde = t623;
    *(uint8_t*)0x7fff001feddd = t624;
    *(uint8_t*)0x7fff001feddc = t625;
    *(uint8_t*)0x7fff001feddb = t626;
    *(uint8_t*)0x7fff001fedda = t627;
    *(uint8_t*)0x7fff001fedd9 = t628;
    *(uint64_t*)0x7fff001fedd8 = v4965;

    // 0x1404e311f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t629;
    *(uint8_t*)0x7fff001fedc6 = t630;
    *(uint8_t*)0x7fff001fedc5 = t631;
    *(uint8_t*)0x7fff001fedc4 = t632;
    *(uint8_t*)0x7fff001fedc3 = t633;
    *(uint8_t*)0x7fff001fedc2 = t634;
    *(uint8_t*)0x7fff001fedc1 = t635;
    *(uint64_t*)0x7fff001fedc0 = v4993;

    // 0x1404e3123: lea r8d, [r12 + 0x10]
    *(bytes<0>*)<sym> = t636;

    // 0x1404e3128: and r8d, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x1404e312d: cmp r8d, 0x10
    *(bytes<0>*)<sym> = t638;

    // 0x1404e3134: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t639;

    // 0x1404e3142: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t640;

    // 0x1404e3150: movzx eax, al
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x1404e3160: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t643;
    *(uint8_t*)0x7fff001fed9e = t644;
    *(uint8_t*)0x7fff001fed9d = t645;
    *(uint8_t*)0x7fff001fed9c = t646;
    *(uint8_t*)0x7fff001fed9b = t647;
    *(uint8_t*)0x7fff001fed9a = t648;
    *(uint8_t*)0x7fff001fed99 = t649;
    *(uint64_t*)0x7fff001fed98 = v5099;

    // 0x1404e3171: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t650;
    *(uint8_t*)0x7fff001feda6 = t651;
    *(uint8_t*)0x7fff001feda5 = t652;
    *(uint8_t*)0x7fff001feda4 = t653;
    *(uint8_t*)0x7fff001feda3 = t654;
    *(uint8_t*)0x7fff001feda2 = t655;
    *(uint8_t*)0x7fff001feda1 = t656;
    *(uint64_t*)0x7fff001feda0 = v5127;

    // 0x1404e3185: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t657;
    *(uint8_t*)0x7fff001fee16 = t658;
    *(uint8_t*)0x7fff001fee15 = t659;
    *(uint8_t*)0x7fff001fee14 = t660;
    *(uint8_t*)0x7fff001fee13 = t661;
    *(uint8_t*)0x7fff001fee12 = t662;
    *(uint8_t*)0x7fff001fee11 = t663;
    *(uint64_t*)0x7fff001fee10 = v5154;

    // 0x1404e3190: add eax, 0x10
    *(bytes<0>*)<sym> = t664;

    // 0x1404e3199: and eax, r15d
    *(bytes<0>*)<sym> = t665;

    // 0x1404e319e: cmp eax, 0x10
    *(bytes<0>*)<sym> = t666;

    // 0x1404e31ab: add r9d, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x1404e31ba: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t668;

    // 0x1404e31c4: and edx, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x1404e31c6: add edx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t670;

    // 0x1404e31e8: lea r9d, [r12 + 0x70]
    *(bytes<0>*)<sym> = t671;

    // 0x1404e31f2: and r9d, edx
    *(bytes<0>*)<sym> = t672;

    // 0x1404e31f5: cmp r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t673;

    // 0x1404e31f9: adc r13d, 0
    *(bytes<0>*)<sym> = t674;

    // 0x1404e3207: and ecx, edx
    *(bytes<0>*)<sym> = t675;

    // 0x1404e3209: cmp ecx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t676;

    // 0x1404e3210: movzx ecx, sil
    *(bytes<0>*)<sym> = t677;
    *(bytes<0>*)<sym> = t678;

    // 0x1404e3230: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t679;
    *(uint8_t*)0x7fff001fedae = t680;
    *(uint8_t*)0x7fff001fedad = t681;
    *(uint8_t*)0x7fff001fedac = t682;
    *(uint8_t*)0x7fff001fedab = t683;
    *(uint8_t*)0x7fff001fedaa = t684;
    *(uint8_t*)0x7fff001feda9 = t685;
    *(uint64_t*)0x7fff001feda8 = v5417;

    // 0x1404e3257: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5467;

    // 0x1404e3267: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e3281: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e32b3: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1;
    *(uint8_t*)0x7fff001fecf9 = 0x16;
    *(uint64_t*)0x7fff001fecf8 = v5588;

    // 0x1404e3361: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x1b;
    *(uint8_t*)0x7fff001fed01 = 0x8;
    *(uint64_t*)0x7fff001fed00 = v5785;

    // 0x1404e3456: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1;
    *(uint8_t*)0x7fff001fed19 = 0x16;
    *(uint64_t*)0x7fff001fed18 = v6063;

    // 0x1404e3468: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v6084;

    // 0x1404e3476: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6111;

    // 0x1404e34bf: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfee185dacce70e0d;

    // 0x1404e3590: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6433;

    // 0x1404e35a1: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6267;

    // 0x1404e3619: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x30598f9144141765;

    // 0x1404e362e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6626;

    // 0x1404e3661: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xa4;
    *(uint8_t*)0x7fff001fedbe = 0x52;
    *(uint8_t*)0x7fff001fedbd = 0x37;
    *(uint8_t*)0x7fff001fedbc = 0xf9;
    *(uint8_t*)0x7fff001fedbb = 0x4a;
    *(uint8_t*)0x7fff001fedba = 0x35;
    *(uint8_t*)0x7fff001fedb9 = 0xbd;
    *(uint64_t*)0x7fff001fedb8 = v6697;

    // 0x1404e36f3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6878;

    // 0x1404e37eb: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t686;
    *(uint8_t*)0x7fff001fedc6 = t687;
    *(uint8_t*)0x7fff001fedc5 = t688;
    *(uint8_t*)0x7fff001fedc4 = t689;
    *(uint8_t*)0x7fff001fedc3 = t690;
    *(uint8_t*)0x7fff001fedc2 = t691;
    *(uint8_t*)0x7fff001fedc1 = t692;
    *(uint64_t*)0x7fff001fedc0 = v7179;

    // 0x1404e38ec: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7121;

    // 0x1404e3911: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7530;

    // 0x1404e3923: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7561;

    // 0x1404e396a: movups xmmword ptr [r9 + rcx], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x61;
    *(uint8_t*)0x7fff001fed26 = 0x3c;
    *(uint8_t*)0x7fff001fed25 = 0x64;
    *(uint8_t*)0x7fff001fed24 = 0x68;
    *(uint8_t*)0x7fff001fed23 = 0xa4;
    *(uint8_t*)0x7fff001fed22 = 0x60;
    *(uint8_t*)0x7fff001fed21 = 0x2d;
    *(uint128_t*)0x7fff001fed20 = 0x613c6468a4602d0e;

    // 0x1404e3979: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t693;
    *(uint8_t*)0x7fff001fed9e = t694;
    *(uint8_t*)0x7fff001fed9d = t695;
    *(uint8_t*)0x7fff001fed9c = t696;
    *(uint8_t*)0x7fff001fed9b = t697;
    *(uint8_t*)0x7fff001fed9a = t698;
    *(uint8_t*)0x7fff001fed99 = t699;
    *(uint64_t*)0x7fff001fed98 = v7671;

    // 0x1404e39b3: mov edx, r11d
    *(bytes<0>*)<sym> = t700;

    // 0x1404e39b9: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7762;

    // 0x1404e39c4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x23;
    *(uint8_t*)0x7fff001fedf6 = 0xee;
    *(uint8_t*)0x7fff001fedf5 = 0x8f;
    *(uint8_t*)0x7fff001fedf4 = 0xcd;
    *(uint8_t*)0x7fff001fedf3 = 0x81;
    *(uint8_t*)0x7fff001fedf2 = 0x74;
    *(uint8_t*)0x7fff001fedf1 = 0x7a;
    *(uint64_t*)0x7fff001fedf0 = v7784;

    // 0x1404e39e1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7817;

    // 0x1404e39f8: mov ecx, r12d
    *(bytes<0>*)<sym> = t701;

    // 0x1404e39fb: and ecx, eax
    *(bytes<0>*)<sym> = t702;

    // 0x1404e39fd: add ecx, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x1404e39ff: lea edi, [r12 + rax]
    *(bytes<0>*)<sym> = t704;

    // 0x1404e3a08: and edi, edx
    *(bytes<0>*)<sym> = t705;

    // 0x1404e3a0a: neg ecx
    *(bytes<0>*)<sym> = t706;

    // 0x1404e3a0c: lea r8d, [r12 + rcx]
    *(bytes<0>*)<sym> = t707;

    // 0x1404e3a10: add r8d, 0x70c0743
    *(bytes<0>*)<sym> = t708;

    // 0x1404e3a17: and r8d, edx
    *(bytes<0>*)<sym> = t709;

    // 0x1404e3a2e: and edx, 0xf35318
    *(bytes<0>*)<sym> = t710;

    // 0x1404e3a36: cmp edi, eax
    *(bytes<0>*)<sym> = t711;

    // 0x1404e3a3d: cmp r8d, edi
    *(bytes<0>*)<sym> = t712;

    // 0x1404e3a55: mov qword ptr [rdi + rax], r10
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x1;
    *(uint8_t*)0x11 = 0x16;
    *(uint64_t*)0x10 = v7978;

    // 0x1404e3a59: add esi, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x1404e3a61: lea edi, [rsi + r10]
    *(bytes<0>*)<sym> = t714;

    // 0x1404e3a68: and r11d, r9d
    *(bytes<0>*)<sym> = t715;

    // 0x1404e3a6b: sub edi, edx
    *(bytes<0>*)<sym> = t716;

    // 0x1404e3a6d: sub edi, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x1404e3a6f: and r9d, edi
    *(bytes<0>*)<sym> = t718;

    // 0x1404e3a89: cmp r11d, r10d
    *(bytes<0>*)<sym> = t719;

    // 0x1404e3a90: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t720;

    // 0x1404e3aa0: or edx, ecx
    *(bytes<0>*)<sym> = t721;

    // 0x1404e3aa7: cmp r9d, r11d
    *(bytes<0>*)<sym> = t722;

    // 0x1404e3ac2: mov qword ptr [r10 + r9], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v8140;

    // 0x1404e3adf: movzx eax, bl
    *(bytes<0>*)<sym> = t723;
    *(bytes<0>*)<sym> = t724;

    // 0x1404e3b11: movzx eax, cl
    *(bytes<0>*)<sym> = t725;
    *(bytes<0>*)<sym> = t726;

    // 0x1404e3b54: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = 0x23;
    *(uint8_t*)0x7fff001fee46 = 0xee;
    *(uint8_t*)0x7fff001fee45 = 0x8f;
    *(uint8_t*)0x7fff001fee44 = 0xcd;
    *(uint8_t*)0x7fff001fee43 = 0x81;
    *(uint8_t*)0x7fff001fee42 = 0x74;
    *(uint8_t*)0x7fff001fee41 = 0x7a;
    *(uint64_t*)0x7fff001fee40 = v8376;

    // 0x1404e3b57: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t727;
    *(uint8_t*)0x7fff001fee4e = t728;
    *(uint8_t*)0x7fff001fee4d = t729;
    *(uint8_t*)0x7fff001fee4c = t730;
    *(uint8_t*)0x7fff001fee4b = t731;
    *(uint8_t*)0x7fff001fee4a = t732;
    *(uint8_t*)0x7fff001fee49 = t733;
    *(uint64_t*)0x7fff001fee48 = v8366;

    // 0x1404e3b5b: mov qword ptr [rbx + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t734;
    *(uint8_t*)0x7fff001fee96 = t735;
    *(uint8_t*)0x7fff001fee95 = t736;
    *(uint8_t*)0x7fff001fee94 = t737;
    *(uint8_t*)0x7fff001fee93 = t738;
    *(uint8_t*)0x7fff001fee92 = t739;
    *(uint8_t*)0x7fff001fee91 = t740;
    *(uint64_t*)0x7fff001fee90 = v8308;

    // 0x1404e3ba5: mov qword ptr [rbx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t741;
    *(uint8_t*)0x7fff001feece = t742;
    *(uint8_t*)0x7fff001feecd = t743;
    *(uint8_t*)0x7fff001feecc = t744;
    *(uint8_t*)0x7fff001feecb = t745;
    *(uint8_t*)0x7fff001feeca = t746;
    *(uint8_t*)0x7fff001feec9 = t747;
    *(uint64_t*)0x7fff001feec8 = v8491;

    // 0x1404e3bb3: imul eax, ecx, 0x84329a9d
    *(bytes<0>*)<sym> = t748;

    // 0x1404e3bf2: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t749;
    *(uint8_t*)0x7fff001fef36 = t750;
    *(uint8_t*)0x7fff001fef35 = t751;
    *(uint8_t*)0x7fff001fef34 = t752;
    *(uint8_t*)0x7fff001fef33 = t753;
    *(uint8_t*)0x7fff001fef32 = t754;
    *(uint8_t*)0x7fff001fef31 = t755;
    *(uint64_t*)0x7fff001fef30 = v8591;

    // 0x1404e3c1e: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t756;
    *(uint8_t*)0x7fff001fef96 = t757;
    *(uint8_t*)0x7fff001fef95 = t758;
    *(uint8_t*)0x7fff001fef94 = t759;
    *(uint8_t*)0x7fff001fef93 = t760;
    *(uint8_t*)0x7fff001fef92 = t761;
    *(uint8_t*)0x7fff001fef91 = t762;
    *(uint64_t*)0x7fff001fef90 = v8656;

    // 0x1404e3c93: mov qword ptr [rbx + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t763;
    *(uint8_t*)0x7fff001fef9e = t764;
    *(uint8_t*)0x7fff001fef9d = t765;
    *(uint8_t*)0x7fff001fef9c = t766;
    *(uint8_t*)0x7fff001fef9b = t767;
    *(uint8_t*)0x7fff001fef9a = t768;
    *(uint8_t*)0x7fff001fef99 = t769;
    *(uint64_t*)0x7fff001fef98 = v8751;

    // 0x1404e3ca5: or esi, edi
    *(bytes<0>*)<sym> = t770;

    // 0x1404e3cbf: movzx eax, r8b
    *(bytes<0>*)<sym> = t771;
    *(bytes<0>*)<sym> = t772;

    // 0x1404e3cdc: mov qword ptr [rbx + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t773;
    *(uint8_t*)0x7fff001fefae = t774;
    *(uint8_t*)0x7fff001fefad = t775;
    *(uint8_t*)0x7fff001fefac = t776;
    *(uint8_t*)0x7fff001fefab = t777;
    *(uint8_t*)0x7fff001fefaa = t778;
    *(uint8_t*)0x7fff001fefa9 = t779;
    *(uint64_t*)0x7fff001fefa8 = v8888;

    // 0x1404e3ce3: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t780;
    *(uint8_t*)0x7fff001fefa6 = t781;
    *(uint8_t*)0x7fff001fefa5 = t782;
    *(uint8_t*)0x7fff001fefa4 = t783;
    *(uint8_t*)0x7fff001fefa3 = t784;
    *(uint8_t*)0x7fff001fefa2 = t785;
    *(uint8_t*)0x7fff001fefa1 = t786;
    *(uint64_t*)0x7fff001fefa0 = v8880;

    // 0x1404e3d3f: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t787;
    *(uint8_t*)0x7fff001fefb6 = t788;
    *(uint8_t*)0x7fff001fefb5 = t789;
    *(uint8_t*)0x7fff001fefb4 = t790;
    *(uint8_t*)0x7fff001fefb3 = t791;
    *(uint8_t*)0x7fff001fefb2 = t792;
    *(uint8_t*)0x7fff001fefb1 = t793;
    *(uint64_t*)0x7fff001fefb0 = v9016;

    // 0x1404e3da3: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v9124;

    // 0x1404e3e5a: mov qword ptr [rbx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9340;

    // 0x1404e3e68: mov qword ptr [rbx + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9359;

    // 0x1403ca270: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x1403ca275;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t794;

    // 0x1403ca27d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x1403ca281;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t795;
    *(uint8_t*)0x7fff001feff6 = t796;
    *(uint8_t*)0x7fff001feff5 = t797;
    *(uint8_t*)0x7fff001feff4 = t798;
    *(uint8_t*)0x7fff001feff3 = t799;
    *(uint8_t*)0x7fff001feff2 = t800;
    *(uint8_t*)0x7fff001feff1 = t801;
    *(uint64_t*)0x7fff001feff0 = v9572;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t802;
    *(uint8_t*)0x7fff001fefee = t803;
    *(uint8_t*)0x7fff001fefed = t804;
    *(uint8_t*)0x7fff001fefec = t805;
    *(uint8_t*)0x7fff001fefeb = t806;
    *(uint8_t*)0x7fff001fefea = t807;
    *(uint8_t*)0x7fff001fefe9 = t808;
    *(uint64_t*)0x7fff001fefe8 = v9604;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t809;
    *(uint8_t*)0x7fff001fefe6 = t810;
    *(uint8_t*)0x7fff001fefe5 = t811;
    *(uint8_t*)0x7fff001fefe4 = t812;
    *(uint8_t*)0x7fff001fefe3 = t813;
    *(uint8_t*)0x7fff001fefe2 = t814;
    *(uint8_t*)0x7fff001fefe1 = t815;
    *(uint64_t*)0x7fff001fefe0 = v9602;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;
```
