# Devirtualized pseudocode — chain driver_14049b0f6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049b0f6` |
| seed | `0x54ccf1e84a35852c` |
| insns_emulated | `4000` |
| expected_insns | `1175` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df8715` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1112 |
| raw mem_writes | 6706 |
| stmts after lifting | 2376 |
| constant-only writes before fold | 1103 |
| constant-only writes after fold  | 1103 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 578 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df8717
```

## CSE common sub-expressions

```
    t1 = (v2798 * v2794)
    t2 = (v2913 * v2794)
    t3 = (v2915 + v2894)
    t4 = (v2919 - v2817)
    t5 = (v2937 + v2929)
    t6 = (v2947 + v2951)
    t7 = (v2983 + v2800)
    t8 = (v3252 ^ v3250)
    t9 = (v3254 * v3250)
   t10 = (v3265 >> 0x3c)
   t11 = (v3274 >> 0x20)
   t12 = (v3276 >> (zext<64>(extract<7:0>(v3267)) & 0x3f))
   t13 = (v3283 ^ v3261)
   t14 = (v3300 * v3250)
   t15 = (v3313 ^ v3311)
   t16 = (v3315 * v3311)
   t17 = (v3326 >> 0x3c)
   t18 = (v3335 >> 0x20)
   t19 = (v3337 >> (zext<64>(extract<7:0>(v3328)) & 0x3f))
   t20 = (v3344 ^ v3322)
   t21 = (v3351 * v3311)
   t22 = (v3307 ^ v3358)
   t23 = (v3369 ^ v3362)
   t24 = (v3380 ^ v3378)
   t25 = (v3382 * v3378)
   t26 = (v3393 >> 0x3c)
   t27 = (v3402 >> 0x20)
   t28 = (v3404 >> (zext<64>(extract<7:0>(v3395)) & 0x3f))
   t29 = (v3411 ^ v3389)
   t30 = (v3418 * v3378)
   t31 = (v3425 ^ v3358)
   t32 = (v3447 ^ v3429)
   t33 = (v3449 | v3371)
   t34 = concat(0x0, ((v3468 == 1) ? 0x1 : 0x0))
   t35 = (v3474 ^ v3472)
   t36 = (v3476 * v3472)
   t37 = (v3487 >> 0x3c)
   t38 = (v3496 >> 0x20)
   t39 = (v3498 >> (zext<64>(extract<7:0>(v3489)) & 0x3f))
   t40 = (v3505 ^ v3483)
   t41 = (v3646 * v3472)
   t42 = (v3653 ^ v3358)
   t43 = concat(0x0, ((v3679 == 1) ? 0x1 : 0x0))
   t44 = (v3698 ^ v3685)
   t45 = (v3700 * v3685)
   t46 = (v3711 >> 0x3c)
   t47 = (v3720 >> 0x20)
   t48 = (v3722 >> (zext<64>(extract<7:0>(v3713)) & 0x3f))
   t49 = zext<?>(v3736)
   t50 = (v3729 ^ v3707)
   t51 = (v3744 * v3685)
   t52 = (v2800 ^ v3755)
   t53 = (v3757 * v3755)
   t54 = (v3768 >> 0x3c)
   t55 = (v3777 >> 0x20)
   t56 = (v3779 >> (zext<64>(extract<7:0>(v3770)) & 0x3f))
   t57 = (v3786 ^ v3764)
   t58 = (v3793 * v3755)
   t59 = zext<?>(v3804)
   t60 = zext<?>(v3807)
   t61 = (v3800 ^ v3751)
   t62 = (v3822 ^ v3815)
   t63 = (v3831 + v3824)
   t64 = (v3841 & v3843)
   t65 = (v3856 >> 0x13)
   t66 = (v3858 & v3843)
   t67 = (v3292 * v3737)
   t68 = (v3922 - v3903)
   t69 = (v3903 + v3920)
   t70 = zext<?>(v3963)
   t71 = zext<?>(v3975)
   t72 = zext<?>(v3986)
   t73 = zext<?>(v3989)
   t74 = zext<?>(v3997)
   t75 = zext<?>(v4008)
   t76 = zext<?>(v4017)
   t77 = zext<?>(v4024)
   t78 = zext<?>(v4032)
   t79 = zext<?>(v4040)
   t80 = zext<?>(v4057)
   t81 = concat(0x0, (((~(v4081) & ~(v4085)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v4113)
   t83 = zext<?>(v4121)
   t84 = zext<?>(v4135)
   t85 = zext<?>(v4145)
   t86 = concat(0x0, zext<?>(v4155))
   t87 = concat(extract<63:16>(v4089), (extract<15:0>(v4057) + zext<?>(v4171)))
   t88 = zext<?>(v4185)
   t89 = zext<?>(v4194)
   t90 = zext<?>(v4203)
   t91 = zext<?>(v4211)
   t92 = (v4247 * v3737)
   t93 = (v4259 + v4255)
   t94 = (v4280 - v4255)
   t95 = concat(extract<63:8>(v4290), v4223)
   t96 = zext<?>(v4307)
   t97 = concat(extract<63:8>(v4308), (v4223 & 0x1))
   t98 = concat(extract<63:8>(v4308), ((v4223 & 0x1) + (v4223 & 0x1)))
   t99 = zext<?>(v4325)
  t100 = concat(extract<63:8>(v4326), (extract<7:0>((0x1 + v4305)) - ((v4223 & 0x1) + (v4223 & 0x1))))
  t101 = zext<?>(v4338)
  t102 = concat(extract<63:8>(v4339), (v4223 & 0x7))
  t103 = concat(extract<63:8>(v4328), (extract<7:0>((0x1 + v4305)) & 0x7))
  t104 = zext<?>(v4355)
  t105 = concat(extract<63:8>(v4356), (v4223 >> 0x3))
  t106 = zext<?>(v4365)
  t107 = concat(extract<63:8>(v4366), ((v4223 >> 0x3) & 0x7))
  t108 = concat(extract<63:8>(v4356), ((v4223 >> 0x3) + zext<?>(v4377)))
  t109 = zext<?>(v4391)
  t110 = concat(extract<63:8>(v4392), (((v4223 >> 0x3) + zext<?>(v4377)) & 0x7))
  t111 = concat(extract<63:8>(v4326), ((extract<7:0>((0x1 + v4305)) - ((v4223 & 0x1) + (v4223 & 0x1))) & 0x7))
  t112 = concat(extract<63:8>(v4356), (((v4223 >> 0x3) + zext<?>(v4377)) - zext<?>(v4410)))
  t113 = zext<?>(v4424)
  t114 = concat(extract<63:8>(v4356), ((((v4223 >> 0x3) + zext<?>(v4377)) - zext<?>(v4410)) << 0x3))
  t115 = concat(extract<63:8>(v4356), (((((v4223 >> 0x3) + zext<?>(v4377)) - zext<?>(v4410)) << 0x3) | ((extract<7:0>((0x1 + v4305)) - ((v4223 & 0x1) + (v4223 & 0x1))) & 0x7)))
  t116 = concat(extract<63:8>(v4425), ((((v4223 >> 0x3) + zext<?>(v4377)) - zext<?>(v4410)) & 0x7))
  t117 = concat(extract<63:8>(v4290), (v4223 >> 0x6))
  t118 = concat(extract<63:8>(v4290), ((v4223 >> 0x6) + zext<?>(v4457)))
  t119 = concat(extract<63:8>(v4290), (((v4223 >> 0x6) + zext<?>(v4457)) - zext<?>(v4473)))
  t120 = concat(extract<63:8>(v4290), ((((v4223 >> 0x6) + zext<?>(v4457)) - zext<?>(v4473)) << 0x6))
  t121 = concat(extract<63:8>(v4356), ((((((v4223 >> 0x3) + zext<?>(v4377)) - zext<?>(v4410)) << 0x3) | ((extract<7:0>((0x1 + v4305)) - ((v4223 & 0x1) + (v4223 & 0x1))) & 0x7)) & 0x3f))
  t122 = concat(extract<63:8>(v4356), (((((((v4223 >> 0x3) + zext<?>(v4377)) - zext<?>(v4410)) << 0x3) | ((extract<7:0>((0x1 + v4305)) - ((v4223 & 0x1) + (v4223 & 0x1))) & 0x7)) & 0x3f) | ((((v4223 >> 0x6) + zext<?>(v4457)) - zext<?>(v4473)) << 0x6)))
  t123 = (v4617 & v4613)
  t124 = (v4637 >> 0x18)
  t125 = (v4641 & v4613)
  t126 = (v4734 >> 0x30)
  t127 = (v4985 * v3737)
  t128 = (v5006 - v4993)
  t129 = (v5022 + v5014)
  t130 = (v5034 + v4993)
  t131 = (v5046 - v5038)
  t132 = (v5038 + v2782)
  t133 = (v5060 + 0xffffffffffffff48)
  t134 = (v5062 + v5056)
  t135 = (v5123 - v5038)
  t136 = (v5125 + v5135)
  t137 = (v5142 - v5089)
  t138 = (v5158 + v5150)
  t139 = (v5679 ^ v5675)
  t140 = (v5681 * v5675)
  t141 = (v5692 >> 0x3c)
  t142 = (v5701 >> 0x20)
  t143 = (v5703 >> (zext<64>(extract<7:0>(v5694)) & 0x3f))
  t144 = (v5719 ^ v5717)
  t145 = (v5723 * v5717)
  t146 = (v5734 >> 0x3c)
  t147 = (v5743 >> 0x20)
  t148 = (v5745 >> (zext<64>(extract<7:0>(v5736)) & 0x3f))
  t149 = (v5710 ^ v5688)
  t150 = (v5759 * v5675)
  t151 = (v5752 ^ v5730)
  t152 = (v5770 * v5717)
  t153 = (v5766 ^ v5777)
  t154 = (v5788 ^ v5781)
  t155 = (v5799 ^ v5797)
  t156 = (v5801 * v5797)
  t157 = (v5812 >> 0x3c)
  t158 = (v5821 >> 0x20)
  t159 = (v5823 >> (zext<64>(extract<7:0>(v5814)) & 0x3f))
  t160 = (v5830 ^ v5808)
  t161 = (v5837 * v5797)
  t162 = (v5844 ^ v5777)
  t163 = (v5855 ^ v5848)
  t164 = (v5857 | v5790)
  t165 = concat(0x0, ((v5876 == 1) ? 0x1 : 0x0))
  t166 = (v5882 ^ v5880)
  t167 = (v5884 * v5880)
  t168 = (v5895 >> 0x3c)
  t169 = (v5904 >> 0x20)
  t170 = (v5906 >> (zext<64>(extract<7:0>(v5897)) & 0x3f))
  t171 = (v5913 ^ v5891)
  t172 = (v5937 * v5880)
  t173 = (v5944 ^ v5777)
  t174 = concat(0x0, ((v5963 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v5984)
  t176 = zext<?>(v5992)
  t177 = (v6004 - v6002)
  t178 = (v6014 + v6006)
  t179 = (v6016 * v6000)
  t180 = (v6052 - v6024)
  t181 = (v6054 - v6002)
  t182 = (v6121 ^ v6119)
  t183 = (v6123 * v6119)
  t184 = (v6134 >> 0x3c)
  t185 = (v6143 >> 0x20)
  t186 = (v6145 >> (zext<64>(extract<7:0>(v6136)) & 0x3f))
  t187 = (v6152 ^ v6130)
  t188 = (v6159 * v6119)
  t189 = (v6166 ^ v3358)
  t190 = (v6177 + v6170)
  t191 = (v6191 ^ v6187)
  t192 = (v6193 * v6187)
  t193 = (v6204 >> 0x3c)
  t194 = (v6213 >> 0x20)
  t195 = (v6215 >> (zext<64>(extract<7:0>(v6206)) & 0x3f))
  t196 = (v6231 ^ v6229)
  t197 = (v6233 * v6229)
  t198 = (v6244 >> 0x3c)
  t199 = (v6253 >> 0x20)
  t200 = (v6255 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
  t201 = (v6222 ^ v6200)
  t202 = (v6269 * v6187)
  t203 = (v6262 ^ v6240)
  t204 = (v6280 * v6229)
  t205 = (v6287 ^ v6276)
  t206 = (v6298 ^ v6291)
  t207 = (v6322 ^ v6320)
  t208 = (v6324 * v6320)
  t209 = (v6335 >> 0x3c)
  t210 = (v6344 >> 0x20)
  t211 = (v6346 >> (zext<64>(extract<7:0>(v6337)) & 0x3f))
  t212 = (v6353 ^ v6331)
  t213 = (v6360 * v6320)
  t214 = (v6367 ^ v6276)
  t215 = (v6378 ^ v6371)
  t216 = (v6402 ^ v6400)
  t217 = (v6404 * v6400)
  t218 = (v6415 >> 0x3c)
  t219 = (v6424 >> 0x20)
  t220 = (v6426 >> (zext<64>(extract<7:0>(v6417)) & 0x3f))
  t221 = (v6433 ^ v6411)
  t222 = (v6440 * v6400)
  t223 = (v6447 ^ v6276)
  t224 = (v6458 ^ v6451)
  t225 = (v6179 * v6039)
  t226 = (v6508 - v6480)
  t227 = (v6522 | v6307)
  t228 = (v6524 | v6467)
  t229 = concat(0x0, ((v6543 == 1) ? 0x1 : 0x0))
  t230 = (v6551 ^ v6549)
  t231 = (v6553 * v6549)
  t232 = (v6564 >> 0x3c)
  t233 = (v6573 >> 0x20)
  t234 = (v6575 >> (zext<64>(extract<7:0>(v6566)) & 0x3f))
  t235 = zext<?>(v6589)
  t236 = (v6582 ^ v6560)
  t237 = (v6610 * v6549)
  t238 = (v6617 ^ v6276)
  t239 = (v6518 + v6480)
  t240 = (v6621 - v6628)
  t241 = (v6644 + v6636)
  t242 = (v6646 * v6597)
  t243 = (v6696 + v6628)
  t244 = (v6866 - v6700)
  t245 = (v7072 - v6700)
  t246 = (v7074 - v6889)
  t247 = (v7090 + v7082)
  t248 = (v7104 ^ v7100)
  t249 = (v7106 * v7100)
  t250 = (v7117 >> 0x3c)
  t251 = (v7126 >> 0x20)
  t252 = (v7128 >> (zext<64>(extract<7:0>(v7119)) & 0x3f))
  t253 = (v7144 ^ v7142)
  t254 = (v7146 * v7142)
  t255 = (v7157 >> 0x3c)
  t256 = (v7166 >> 0x20)
  t257 = (v7168 >> (zext<64>(extract<7:0>(v7159)) & 0x3f))
  t258 = (v7135 ^ v7113)
  t259 = (v7182 * v7100)
  t260 = (v7175 ^ v7153)
  t261 = (v7193 * v7142)
  t262 = (v7189 ^ v7200)
  t263 = (v7211 ^ v7204)
  t264 = (v7222 ^ v7220)
  t265 = (v7224 * v7220)
  t266 = (v7235 >> 0x3c)
  t267 = (v7244 >> 0x20)
  t268 = (v7246 >> (zext<64>(extract<7:0>(v7237)) & 0x3f))
  t269 = (v7253 ^ v7231)
  t270 = (v7260 * v7220)
  t271 = (v7267 ^ v7200)
  t272 = (v7278 ^ v7271)
  t273 = (v7289 ^ v7287)
  t274 = (v7291 * v7287)
  t275 = (v7302 >> 0x3c)
  t276 = (v7311 >> 0x20)
  t277 = (v7313 >> (zext<64>(extract<7:0>(v7304)) & 0x3f))
  t278 = (v7280 | v7213)
  t279 = (v7320 ^ v7298)
  t280 = (v7334 * v7287)
  t281 = (v7341 ^ v7200)
  t282 = (v7352 ^ v7345)
  t283 = (v7365 + v6700)
  t284 = (v7388 - v7367)
  t285 = (v7367 + v3523)
  t286 = (v7398 + v7419)
  t287 = (v7354 | v7327)
  t288 = concat(0x0, ((v7443 == 1) ? 0x1 : 0x0))
  t289 = (v7451 ^ v7449)
  t290 = (v7453 * v7449)
  t291 = (v7464 >> 0x3c)
  t292 = (v7473 >> 0x20)
  t293 = (v7475 >> (zext<64>(extract<7:0>(v7466)) & 0x3f))
  t294 = zext<?>(v7489)
  t295 = (v7482 ^ v7460)
  t296 = (v7497 * v7449)
  t297 = (v7504 ^ v7200)
  t298 = (v7508 - v6700)
  t299 = (v7515 - v6889)
  t300 = (v7531 - v7419)
  t301 = (v7547 + v7539)
  t302 = (v7549 * v7490)
  t303 = (v7557 + v7423)
  t304 = (v7593 - v7600)
  t305 = (v7610 + v7602)
  t306 = (v7612 * v7620)
  t307 = (v7626 | v6490)
  t308 = (v7665 + v7622)
  t309 = -(v7667)
  t310 = (v7675 * v7628)
  t311 = (v7622 + v7685)
  t312 = (v7102 - v7667)
  t313 = (v7697 - v7685)
  t314 = (v7685 + v7683)
  t315 = -(v7689)
  t316 = (v7713 - v7740)
  t317 = (v7715 + v7740)
  t318 = (v7760 | v7406)
  t319 = (v7744 * v7762)
  t320 = (v7752 + v7769)
  t321 = (v7783 - v7792)
  t322 = (v7802 + v7794)
  t323 = (v7804 * v7620)
  t324 = (v7818 - v7792)
  t325 = (v7820 - v7812)
  t326 = (v7828 * v7628)
  t327 = (v7836 + v7812)
  t328 = (v7792 + v7840)
  t329 = (v7856 | v7725)
  t330 = -(v7840)
  t331 = (v7865 * v7858)
  t332 = (v7873 + v7848)
  t333 = (v7898 - v7905)
  t334 = (v7915 + v7907)
  t335 = (v7917 * v7816)
  t336 = -(v7905)
  t337 = (v8039 - v7948)
  t338 = (v8055 * v7628)
  t339 = (v8063 + v7948)
  t340 = (v7905 + v8067)
  t341 = -(v8067)
  t342 = (v8083 * v7858)
  t343 = (v8091 + v8075)
  t344 = zext<?>(v8119)
  t345 = zext<?>(v8127)
  t346 = (v8128 + v8113)
  t347 = (v8136 * v8144)
  t348 = (v8113 - v8146)
  t349 = (v8162 * v7628)
  t350 = (v8150 - v8170)
  t351 = (v8174 + v5599)
  t352 = (v8194 - v8190)
  t353 = (v8202 * v7762)
  t354 = (v8146 + v8107)
  t355 = (v8214 + v8170)
  t356 = (v8222 + v8190)
  t357 = (v8230 + v8210)
  t358 = (v8246 | v6380)
  t359 = concat(extract<63:8>(v8170), 0x0)
  t360 = (v8248 | v6300)
  t361 = concat(extract<63:8>(v8095), ((v8273 == 0) ? 0x1 : 0x0))
  t362 = concat(extract<63:8>(v8095), (((v8273 == 0) ? 0x1 : 0x0) & 0x68))
  t363 = zext<?>(v8355)
  t364 = (v8356 | v7858)
  t365 = (v8369 * v8358)
  t366 = (v7628 * v6085)
  t367 = (v8404 - v8400)
  t368 = (v8406 * v7858)
  t369 = (v8420 + v2794)
  t370 = (v8422 + v8400)
  t371 = (v8440 + v8438)
  t372 = (v8442 + v8418)
  t373 = (v8544 * v8144)
  t374 = (v8550 * v8144)
  t375 = (v8556 + v8552)
  t376 = (v8552 - v8566)
  t377 = (v8578 + v8570)
  t378 = (v8580 * v6590)
  t379 = (v8570 - v8588)
  t380 = (v8600 + v8592)
  t381 = (v8592 - v8610)
  t382 = (v8636 + v8626)
  t383 = (v8626 - v8646)
  t384 = (v8658 + v8650)
  t385 = (v8660 * v7490)
  t386 = (v8546 + v3588)
  t387 = (v8672 + v8566)
  t388 = (v8680 + v8588)
  t389 = (v8688 + v8610)
  t390 = (v8704 + v8646)
  t391 = (v8712 + v8668)
  t392 = (v8728 + v8720)
  t393 = (v8730 + v8277)
  t394 = extract<63:56>(v2048)
  t395 = extract<55:48>(v2048)
  t396 = extract<47:40>(v2048)
  t397 = extract<39:32>(v2048)
  t398 = extract<31:24>(v2048)
  t399 = extract<23:16>(v2048)
  t400 = extract<15:8>(v2048)
  t401 = extract<63:56>(v2050)
  t402 = extract<55:48>(v2050)
  t403 = extract<47:40>(v2050)
  t404 = extract<39:32>(v2050)
  t405 = extract<31:24>(v2050)
  t406 = extract<23:16>(v2050)
  t407 = extract<15:8>(v2050)
  t408 = extract<63:56>(v2054)
  t409 = extract<55:48>(v2054)
  t410 = extract<47:40>(v2054)
  t411 = extract<39:32>(v2054)
  t412 = extract<31:24>(v2054)
  t413 = extract<23:16>(v2054)
  t414 = extract<15:8>(v2054)
  t415 = extract<63:56>(v2058)
  t416 = extract<55:48>(v2058)
  t417 = extract<47:40>(v2058)
  t418 = extract<39:32>(v2058)
  t419 = extract<31:24>(v2058)
  t420 = extract<23:16>(v2058)
  t421 = extract<15:8>(v2058)
  t422 = extract<63:56>(v2056)
  t423 = extract<55:48>(v2056)
  t424 = extract<47:40>(v2056)
  t425 = extract<39:32>(v2056)
  t426 = extract<31:24>(v2056)
  t427 = extract<23:16>(v2056)
  t428 = extract<15:8>(v2056)
  t429 = extract<63:56>(v2051)
  t430 = extract<55:48>(v2051)
  t431 = extract<47:40>(v2051)
  t432 = extract<39:32>(v2051)
  t433 = extract<31:24>(v2051)
  t434 = extract<23:16>(v2051)
  t435 = extract<15:8>(v2051)
  t436 = extract<63:56>(v2053)
  t437 = extract<55:48>(v2053)
  t438 = extract<47:40>(v2053)
  t439 = extract<39:32>(v2053)
  t440 = extract<31:24>(v2053)
  t441 = extract<23:16>(v2053)
  t442 = extract<15:8>(v2053)
  t443 = extract<63:56>(v2055)
  t444 = extract<55:48>(v2055)
  t445 = extract<47:40>(v2055)
  t446 = extract<39:32>(v2055)
  t447 = extract<31:24>(v2055)
  t448 = extract<23:16>(v2055)
  t449 = extract<15:8>(v2055)
  t450 = extract<63:56>(v2057)
  t451 = extract<55:48>(v2057)
  t452 = extract<47:40>(v2057)
  t453 = extract<39:32>(v2057)
  t454 = extract<31:24>(v2057)
  t455 = extract<23:16>(v2057)
  t456 = extract<15:8>(v2057)
  t457 = extract<63:56>(v2403)
  t458 = extract<55:48>(v2403)
  t459 = extract<47:40>(v2403)
  t460 = extract<39:32>(v2403)
  t461 = extract<31:24>(v2403)
  t462 = extract<23:16>(v2403)
  t463 = extract<15:8>(v2403)
  t464 = extract<63:56>(v2059)
  t465 = extract<55:48>(v2059)
  t466 = extract<47:40>(v2059)
  t467 = extract<39:32>(v2059)
  t468 = extract<31:24>(v2059)
  t469 = extract<23:16>(v2059)
  t470 = extract<15:8>(v2059)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<63:56>(v2794)
  t479 = extract<55:48>(v2794)
  t480 = extract<47:40>(v2794)
  t481 = extract<39:32>(v2794)
  t482 = extract<31:24>(v2794)
  t483 = extract<23:16>(v2794)
  t484 = extract<15:8>(v2794)
  t485 = extract<63:56>(v3358)
  t486 = extract<55:48>(v3358)
  t487 = extract<47:40>(v3358)
  t488 = extract<39:32>(v3358)
  t489 = extract<31:24>(v3358)
  t490 = extract<23:16>(v3358)
  t491 = extract<15:8>(v3358)
  t492 = extract<63:56>(v3536)
  t493 = extract<55:48>(v3536)
  t494 = extract<47:40>(v3536)
  t495 = extract<39:32>(v3536)
  t496 = extract<31:24>(v3536)
  t497 = extract<23:16>(v3536)
  t498 = extract<15:8>(v3536)
  t499 = extract<63:56>(v3549)
  t500 = extract<55:48>(v3549)
  t501 = extract<47:40>(v3549)
  t502 = extract<39:32>(v3549)
  t503 = extract<31:24>(v3549)
  t504 = extract<23:16>(v3549)
  t505 = extract<15:8>(v3549)
  t506 = extract<63:56>(v3575)
  t507 = extract<55:48>(v3575)
  t508 = extract<47:40>(v3575)
  t509 = extract<39:32>(v3575)
  t510 = extract<31:24>(v3575)
  t511 = extract<23:16>(v3575)
  t512 = extract<15:8>(v3575)
  t513 = extract<63:56>(v3601)
  t514 = extract<55:48>(v3601)
  t515 = extract<47:40>(v3601)
  t516 = extract<39:32>(v3601)
  t517 = extract<31:24>(v3601)
  t518 = extract<23:16>(v3601)
  t519 = extract<15:8>(v3601)
  t520 = extract<63:56>(v3614)
  t521 = extract<55:48>(v3614)
  t522 = extract<47:40>(v3614)
  t523 = extract<39:32>(v3614)
  t524 = extract<31:24>(v3614)
  t525 = extract<23:16>(v3614)
  t526 = extract<15:8>(v3614)
  t527 = extract<63:56>(v3627)
  t528 = extract<55:48>(v3627)
  t529 = extract<47:40>(v3627)
  t530 = extract<39:32>(v3627)
  t531 = extract<31:24>(v3627)
  t532 = extract<23:16>(v3627)
  t533 = extract<15:8>(v3627)
  t534 = (v3657 - v3664)
  t535 = extract<63:56>(v2800)
  t536 = extract<55:48>(v2800)
  t537 = extract<47:40>(v2800)
  t538 = extract<39:32>(v2800)
  t539 = extract<31:24>(v2800)
  t540 = extract<23:16>(v2800)
  t541 = extract<15:8>(v2800)
  t542 = (extract<31:0>(v3683) & extract<31:0>(v3470))
  t543 = extract<31:0>(v3800)
  t544 = (v3804 ^ extract<31:0>(v3751))
  t545 = extract<63:56>(v3737)
  t546 = extract<55:48>(v3737)
  t547 = extract<47:40>(v3737)
  t548 = extract<39:32>(v3737)
  t549 = extract<31:24>(v3736)
  t550 = extract<23:16>(v3736)
  t551 = extract<15:8>(v3736)
  t552 = (v3807 ^ 0x1ea27a69)
  t553 = (v3963 + 0x31520c90)
  t554 = extract<31:0>((v3976 + v3971))
  t555 = (v3975 & 0xc)
  t556 = (v3989 + v3989)
  t557 = (v3986 - v3997)
  t558 = extract<31:0>((0x31520c90 + v3964))
  t559 = (v4017 & 0x1fffff)
  t560 = (v3975 & 0x1fffff)
  t561 = (v3986 & 0x1fffff)
  t562 = (v4017 >> 0x15)
  t563 = (v4024 - v4032)
  t564 = extract<31:24>(v4032)
  t565 = extract<23:16>(v4032)
  t566 = extract<15:8>(v4032)
  t567 = extract<7:0>(v4032)
  t568 = (v4032 >> 0x14)
  t569 = extract<31:0>((v4089 + v4087))
  t570 = extract<63:56>(v4122)
  t571 = extract<55:48>(v4122)
  t572 = extract<47:40>(v4122)
  t573 = extract<39:32>(v4122)
  t574 = extract<31:24>((v4089 + v4087))
  t575 = extract<23:16>((v4089 + v4087))
  t576 = extract<15:8>((v4089 + v4087))
  t577 = extract<31:0>((v4114 + (v4122 * 0x2)))
  t578 = (v4008 & 0x1fffff)
  t579 = (v4040 - v4145)
  t580 = (v4040 - v4032)
  t581 = (extract<31:0>(v4177) + extract<31:0>(v4087))
  t582 = (v4185 - extract<31:0>(v4161))
  t583 = (v4194 << 0x15)
  t584 = (v4203 | v4145)
  t585 = extract<31:24>(v4211)
  t586 = extract<23:16>(v4211)
  t587 = extract<15:8>(v4211)
  t588 = extract<63:56>(v4261)
  t589 = extract<55:48>(v4261)
  t590 = extract<47:40>(v4261)
  t591 = extract<39:32>(v4261)
  t592 = extract<31:24>(v4261)
  t593 = extract<23:16>(v4261)
  t594 = extract<15:8>(v4261)
  t595 = extract<63:56>(v4290)
  t596 = extract<55:48>(v4290)
  t597 = extract<47:40>(v4290)
  t598 = extract<39:32>(v4290)
  t599 = extract<31:24>(v4290)
  t600 = extract<23:16>(v4290)
  t601 = extract<15:8>(v4290)
  t602 = extract<31:0>(v4305)
  t603 = extract<31:0>((0x1 + v4305))
  t604 = extract<31:0>(v4358)
  t605 = ((extract<7:0>((0x1 + v4305)) & 0x7) - (v4223 & 0x7))
  t606 = extract<31:0>(v4383)
  t607 = ((extract<7:0>((0x1 + v4305)) & 0x7) - ((extract<7:0>((0x1 + v4305)) - ((v4223 & 0x1) + (v4223 & 0x1))) & 0x7))
  t608 = extract<31:0>(v4416)
  t609 = ((((v4223 >> 0x3) + zext<?>(v4377)) & 0x7) - ((v4223 >> 0x3) & 0x7))
  t610 = ((((v4223 >> 0x3) + zext<?>(v4377)) & 0x7) - ((((v4223 >> 0x3) + zext<?>(v4377)) - zext<?>(v4410)) & 0x7))
  t611 = extract<63:56>(v5070)
  t612 = extract<55:48>(v5070)
  t613 = extract<47:40>(v5070)
  t614 = extract<39:32>(v5070)
  t615 = extract<31:24>(v5070)
  t616 = extract<23:16>(v5070)
  t617 = extract<15:8>(v5070)
  t618 = extract<63:56>(v5238)
  t619 = extract<55:48>(v5238)
  t620 = extract<47:40>(v5238)
  t621 = extract<39:32>(v5238)
  t622 = extract<31:24>(v5238)
  t623 = extract<23:16>(v5238)
  t624 = extract<15:8>(v5238)
  t625 = (v5948 - v5955)
  t626 = (extract<31:0>(v5982) & extract<31:0>(v5878))
  t627 = (v5984 | v3736)
  t628 = extract<63:56>(v6024)
  t629 = extract<55:48>(v6024)
  t630 = extract<47:40>(v6024)
  t631 = extract<39:32>(v6024)
  t632 = extract<31:24>(v6024)
  t633 = extract<23:16>(v6024)
  t634 = extract<15:8>(v6024)
  t635 = extract<63:56>(v6000)
  t636 = extract<55:48>(v6000)
  t637 = extract<47:40>(v6000)
  t638 = extract<39:32>(v6000)
  t639 = extract<31:24>(v5992)
  t640 = extract<23:16>(v5992)
  t641 = extract<15:8>(v5992)
  t642 = extract<63:56>(v6054)
  t643 = extract<55:48>(v6054)
  t644 = extract<47:40>(v6054)
  t645 = extract<39:32>(v6054)
  t646 = extract<31:24>(v6054)
  t647 = extract<23:16>(v6054)
  t648 = extract<15:8>(v6054)
  t649 = extract<63:56>(v6085)
  t650 = extract<55:48>(v6085)
  t651 = extract<47:40>(v6085)
  t652 = extract<39:32>(v6085)
  t653 = extract<31:24>(v6085)
  t654 = extract<23:16>(v6085)
  t655 = extract<15:8>(v6085)
  t656 = extract<63:56>(v6300)
  t657 = extract<55:48>(v6300)
  t658 = extract<47:40>(v6300)
  t659 = extract<39:32>(v6300)
  t660 = extract<31:24>(v6300)
  t661 = extract<23:16>(v6300)
  t662 = extract<15:8>(v6300)
  t663 = extract<63:56>(v6380)
  t664 = extract<55:48>(v6380)
  t665 = extract<47:40>(v6380)
  t666 = extract<39:32>(v6380)
  t667 = extract<31:24>(v6380)
  t668 = extract<23:16>(v6380)
  t669 = extract<15:8>(v6380)
  t670 = extract<63:56>(v6460)
  t671 = extract<55:48>(v6460)
  t672 = extract<47:40>(v6460)
  t673 = extract<39:32>(v6460)
  t674 = extract<31:24>(v6460)
  t675 = extract<23:16>(v6460)
  t676 = extract<15:8>(v6460)
  t677 = (extract<31:0>(v6547) & 0x1)
  t678 = extract<63:56>(v6590)
  t679 = extract<55:48>(v6590)
  t680 = extract<47:40>(v6590)
  t681 = extract<39:32>(v6590)
  t682 = extract<31:24>(v6589)
  t683 = extract<23:16>(v6589)
  t684 = extract<15:8>(v6589)
  t685 = (extract<31:0>(v7447) & 0x1)
  t686 = extract<63:56>(v7490)
  t687 = extract<55:48>(v7490)
  t688 = extract<47:40>(v7490)
  t689 = extract<39:32>(v7490)
  t690 = extract<31:24>(v7489)
  t691 = extract<23:16>(v7489)
  t692 = extract<15:8>(v7489)
  t693 = extract<63:56>(v7572)
  t694 = extract<55:48>(v7572)
  t695 = extract<47:40>(v7572)
  t696 = extract<39:32>(v7572)
  t697 = extract<31:24>(v7572)
  t698 = extract<23:16>(v7572)
  t699 = extract<15:8>(v7572)
  t700 = extract<63:56>(v7877)
  t701 = extract<55:48>(v7877)
  t702 = extract<47:40>(v7877)
  t703 = extract<39:32>(v7877)
  t704 = extract<31:24>(v7877)
  t705 = extract<23:16>(v7877)
  t706 = extract<15:8>(v7877)
  t707 = (v4121 << 0x15)
  t708 = (v8119 + v4032)
  t709 = extract<63:56>(v8277)
  t710 = extract<55:48>(v8277)
  t711 = extract<47:40>(v8277)
  t712 = extract<39:32>(v8277)
  t713 = extract<31:24>(v8277)
  t714 = extract<23:16>(v8277)
  t715 = extract<15:8>(v8277)
  t716 = extract<63:56>(v7773)
  t717 = extract<55:48>(v7773)
  t718 = extract<47:40>(v7773)
  t719 = extract<39:32>(v7773)
  t720 = extract<31:24>(v7773)
  t721 = extract<23:16>(v7773)
  t722 = extract<15:8>(v7773)
  t723 = extract<63:56>(v8301)
  t724 = extract<55:48>(v8301)
  t725 = extract<47:40>(v8301)
  t726 = extract<39:32>(v8301)
  t727 = extract<31:24>(v8301)
  t728 = extract<23:16>(v8301)
  t729 = extract<15:8>(v8301)
  t730 = extract<63:56>(v8095)
  t731 = extract<55:48>(v8095)
  t732 = extract<47:40>(v8095)
  t733 = extract<39:32>(v8095)
  t734 = extract<31:24>(v8095)
  t735 = extract<23:16>(v8095)
  t736 = extract<15:8>(v8095)
  t737 = extract<63:56>(v8238)
  t738 = extract<55:48>(v8238)
  t739 = extract<47:40>(v8238)
  t740 = extract<39:32>(v8238)
  t741 = extract<31:24>(v8238)
  t742 = extract<23:16>(v8238)
  t743 = extract<15:8>(v8238)
  t744 = (((v8273 == 0) ? 0x1 : 0x0) & 0x68)
  t745 = zext<?>(v8354)
  t746 = extract<63:56>(v8381)
  t747 = extract<55:48>(v8381)
  t748 = extract<47:40>(v8381)
  t749 = extract<39:32>(v8381)
  t750 = extract<31:24>(v8381)
  t751 = extract<23:16>(v8381)
  t752 = extract<15:8>(v8381)
  t753 = extract<63:56>(v8450)
  t754 = extract<55:48>(v8450)
  t755 = extract<47:40>(v8450)
  t756 = extract<39:32>(v8450)
  t757 = extract<31:24>(v8450)
  t758 = extract<23:16>(v8450)
  t759 = extract<15:8>(v8450)
  t760 = extract<7:0>(v8804)
  t761 = (0x2 * extract<7:0>(v8804))
  t762 = (0x3 * extract<7:0>(v8804))
  t763 = (0x4 * extract<7:0>(v8804))
  t764 = (0x5 * extract<7:0>(v8804))
  t765 = (0x6 * extract<7:0>(v8804))
  t766 = (0x7 * extract<7:0>(v8804))
  t767 = (0x8 * extract<7:0>(v8804))
  t768 = (0x9 * extract<7:0>(v8804))
  t769 = (0xa * extract<7:0>(v8804))
  t770 = (0xb * extract<7:0>(v8804))
  t771 = (0xc * extract<7:0>(v8804))
  t772 = (0xd * extract<7:0>(v8804))
  t773 = (0xe * extract<7:0>(v8804))
  t774 = (0xf * extract<7:0>(v8804))
  t775 = (0x10 * extract<7:0>(v8804))
  t776 = (0x11 * extract<7:0>(v8804))
  t777 = (0x12 * extract<7:0>(v8804))
  t778 = (0x13 * extract<7:0>(v8804))
  t779 = (0x14 * extract<7:0>(v8804))
  t780 = (0x15 * extract<7:0>(v8804))
  t781 = (0x16 * extract<7:0>(v8804))
  t782 = (0x17 * extract<7:0>(v8804))
  t783 = (0x18 * extract<7:0>(v8804))
  t784 = (0x19 * extract<7:0>(v8804))
  t785 = (0x1a * extract<7:0>(v8804))
  t786 = (0x1b * extract<7:0>(v8804))
  t787 = (0x1c * extract<7:0>(v8804))
  t788 = (0x1d * extract<7:0>(v8804))
  t789 = (0x1e * extract<7:0>(v8804))
  t790 = (0x1f * extract<7:0>(v8804))
  t791 = (0x20 * extract<7:0>(v8804))
  t792 = (0x21 * extract<7:0>(v8804))
  t793 = (0x22 * extract<7:0>(v8804))
  t794 = (0x23 * extract<7:0>(v8804))
  t795 = (0x24 * extract<7:0>(v8804))
  t796 = (0x25 * extract<7:0>(v8804))
  t797 = (0x26 * extract<7:0>(v8804))
  t798 = (0x27 * extract<7:0>(v8804))
  t799 = (0x28 * extract<7:0>(v8804))
  t800 = (0x29 * extract<7:0>(v8804))
  t801 = (0x2a * extract<7:0>(v8804))
  t802 = (0x2b * extract<7:0>(v8804))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14173bed1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14127d36f: mov rbp, rsp
    rbp = v2770;

    // 0x14127d379: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14127d381: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14127d389: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14127d39b: imul r9, rdi
    r9 = t1;

    // 0x14127d3de: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14127d405: imul rcx, rdi
    rcx = t2;

    // 0x14127d409: add rcx, rax
    rcx = t3;

    // 0x14127d40c: mov rax, rsi
    rax = v2817;

    // 0x14127d40f: sub rcx, rsi
    rcx = t4;

    // 0x14127d41c: add rsi, rcx
    rsi = t5;

    // 0x14127d41f: imul rsi, rdx
    rsi = v2939;

    // 0x14127d426: mov rdi, r8
    rdi = v2792;

    // 0x14127d434: add rsi, rax
    rsi = t6;

    // 0x14127d437: add rsi, r9
    rsi = t7;

    // 0x14127d446: mov r13, rbx
    r13 = v2999;

    // 0x14127d46f: add rdx, rcx
    rdx = v3025;

    // 0x14127d472: mov rax, rdx
    rax = v3035;

    // 0x14127d4da: mov rax, rdi
    rax = v2959;

    // 0x14127d4f4: mov rdi, r12
    rdi = v2673;

    // 0x14127d501: mov rax, r9
    rax = v2800;

    // 0x14127d504: xor rax, r12
    rax = t8;

    // 0x14127d507: imul rax, r12
    rax = t9;

    // 0x14127d50b: mov rcx, rax
    rcx = v3261;

    // 0x14127d50e: shr rcx, 0x3c
    rcx = t10;

    // 0x14127d512: mov r14, rax
    r14 = v3261;

    // 0x14127d515: shr r14, 0x20
    r14 = t11;

    // 0x14127d519: shr r14, cl
    r14 = t12;

    // 0x14127d529: xor r14, rax
    r14 = t13;

    // 0x14127d52c: imul r14, r12
    r14 = t14;

    // 0x14127d53a: mov r15, r9
    r15 = v2800;

    // 0x14127d53d: xor r15, rax
    r15 = t15;

    // 0x14127d540: imul r15, rax
    r15 = t16;

    // 0x14127d544: mov rcx, r15
    rcx = v3322;

    // 0x14127d547: shr rcx, 0x3c
    rcx = t17;

    // 0x14127d54b: mov rdx, r15
    rdx = v3322;

    // 0x14127d54e: shr rdx, 0x20
    rdx = t18;

    // 0x14127d552: shr rdx, cl
    rdx = t19;

    // 0x14127d555: xor rdx, r15
    rdx = t20;

    // 0x14127d558: imul rdx, rax
    rdx = t21;

    // 0x14127d55c: xor r14, rdx
    r14 = t22;

    // 0x14127d569: xor rax, r14
    rax = t23;

    // 0x14127d576: mov r15, r9
    r15 = v2800;

    // 0x14127d579: xor r15, r14
    r15 = t24;

    // 0x14127d57c: imul r15, r14
    r15 = t25;

    // 0x14127d580: mov rcx, r15
    rcx = v3389;

    // 0x14127d583: shr rcx, 0x3c
    rcx = t26;

    // 0x14127d587: mov r12, r15
    r12 = v3389;

    // 0x14127d58a: shr r12, 0x20
    r12 = t27;

    // 0x14127d58e: shr r12, cl
    r12 = t28;

    // 0x14127d591: xor r12, r15
    r12 = t29;

    // 0x14127d594: imul r12, r14
    r12 = t30;

    // 0x14127d598: xor r12, rdx
    r12 = t31;

    // 0x14127d5a9: xor rcx, r12
    rcx = t32;

    // 0x14127d5af: or rcx, rax
    rcx = t33;

    // 0x14127d5b2: sete r14b
    r14 = t34;

    // 0x14127d5c0: mov r15, r9
    r15 = v2800;

    // 0x14127d5c3: xor r15, rax
    r15 = t35;

    // 0x14127d5c6: imul r15, rax
    r15 = t36;

    // 0x14127d5ca: mov rcx, r15
    rcx = v3483;

    // 0x14127d5cd: shr rcx, 0x3c
    rcx = t37;

    // 0x14127d5d1: mov r12, r15
    r12 = v3483;

    // 0x14127d5d4: shr r12, 0x20
    r12 = t38;

    // 0x14127d5d8: shr r12, cl
    r12 = t39;

    // 0x14127d5e2: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x14127d5ec: mov rcx, qword ptr [rdi + 8]
    rcx = v2048;

    // 0x14127d5f7: mov rcx, qword ptr [rdi + 0x30]
    rcx = v2050;

    // 0x14127d60d: mov rcx, qword ptr [rdi + 0x88]
    rcx = v2058;

    // 0x14127d61b: mov rcx, qword ptr [rdi + 0xc0]
    rcx = v2390;

    // 0x14127d629: mov rcx, qword ptr [rdi + 0xe8]
    rcx = v2051;

    // 0x14127d637: mov rcx, qword ptr [rdi + 0x150]
    rcx = v2403;

    // 0x14127d645: mov rcx, qword ptr [rdi + 0x158]
    rcx = v2059;

    // 0x14127d661: xor r12, r15
    r12 = t40;

    // 0x14127d664: imul r12, rax
    r12 = t41;

    // 0x14127d668: xor r12, rdx
    r12 = t42;

    // 0x14127d67a: sete cl
    rcx = t43;

    // 0x14127d67d: mov rdx, rcx
    rdx = v3681;

    // 0x14127d68e: mov r11, r9
    r11 = v2800;

    // 0x14127d691: xor r11, rsi
    r11 = t44;

    // 0x14127d694: imul r11, rsi
    r11 = t45;

    // 0x14127d698: mov rcx, r11
    rcx = v3707;

    // 0x14127d69b: shr rcx, 0x3c
    rcx = t46;

    // 0x14127d69f: mov rax, r11
    rax = v3707;

    // 0x14127d6a2: shr rax, 0x20
    rax = t47;

    // 0x14127d6a6: shr rax, cl
    rax = t48;

    // 0x14127d6a9: and edx, r14d
    rdx = t49;

    // 0x14127d6ac: xor rax, r11
    rax = t50;

    // 0x14127d6af: imul rax, rsi
    rax = t51;

    // 0x14127d6bd: xor r9, rsi
    r9 = t52;

    // 0x14127d6c0: imul r9, rsi
    r9 = t53;

    // 0x14127d6c4: mov rcx, r9
    rcx = v3764;

    // 0x14127d6c7: shr rcx, 0x3c
    rcx = t54;

    // 0x14127d6cb: mov r14, r9
    r14 = v3764;

    // 0x14127d6ce: shr r14, 0x20
    r14 = t55;

    // 0x14127d6d2: shr r14, cl
    r14 = t56;

    // 0x14127d6d5: xor r14, r9
    r14 = t57;

    // 0x14127d6d8: imul r14, rsi
    r14 = t58;

    // 0x14127d6dc: mov r11d, r14d
    r11 = t59;

    // 0x14127d6df: xor r11d, eax
    r11 = t60;

    // 0x14127d6e2: xor r14, rax
    r14 = t61;

    // 0x14127d6ef: xor rcx, r14
    rcx = t62;

    // 0x14127d6fc: add rax, rcx
    rax = t63;

    // 0x14127d6ff: mov rcx, rax
    rcx = v3833;

    // 0x14127d707: and rcx, rdi
    rcx = t64;

    // 0x14127d70e: mov rsi, rax
    rsi = v3833;

    // 0x14127d711: shr rsi, 0x13
    rsi = t65;

    // 0x14127d715: and rsi, rdi
    rsi = t66;

    // 0x14127d720: add rax, rsi
    rax = v3872;

    // 0x14127d727: add rax, rcx
    rax = v3852;

    // 0x14127d72a: imul r8, rdx
    r8 = t67;

    // 0x14127d747: sub r9, r8
    r9 = t68;

    // 0x14127d74a: add r8, rcx
    r8 = t69;

    // 0x14127d74d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2866;

    // 0x14127d751: imul r9, rcx
    r9 = v3941;

    // 0x14127d755: xor r11d, 0x1ea27a69
    r11 = t70;

    // 0x14127d760: lea esi, [rax + r11]
    rsi = t70;

    // 0x14127d764: add esi, 0x31520c90
    rsi = t71;

    // 0x14127d76a: mov edi, esi
    rdi = t71;

    // 0x14127d76c: lea r10d, [rsi + r14]
    r10 = t72;

    // 0x14127d770: and esi, r14d
    rsi = t73;

    // 0x14127d773: add esi, esi
    rsi = t74;

    // 0x14127d775: mov r15d, r10d
    r15 = t72;

    // 0x14127d778: sub r10d, esi
    r10 = t75;

    // 0x14127d77b: lea esi, [r11 + 0x31520c90]
    rsi = t76;

    // 0x14127d782: mov r13d, esi
    r13 = t76;

    // 0x14127d78a: and r13d, ebx
    r13 = t77;

    // 0x14127d78d: and edi, ebx
    rdi = t78;

    // 0x14127d78f: and r15d, ebx
    r15 = t79;

    // 0x14127d799: shr esi, 0x15
    rsi = t80;

    // 0x14127d7a6: seta r12b
    r12 = t81;

    // 0x14127d7aa: add eax, esi
    rax = t80;

    // 0x14127d7b6: mov esi, edi
    rsi = t78;

    // 0x14127d7b8: shr esi, 0x14
    rsi = t82;

    // 0x14127d7bb: lea r13d, [rax + r12]
    r13 = t83;

    // 0x14127d7c6: lea esi, [rsi + r13*2]
    rsi = t84;

    // 0x14127d7cd: and r10d, ebx
    r10 = t85;

    // 0x14127d7d3: adc si, 0
    rsi = t86;

    // 0x14127d7da: adc ax, r11w
    rax = t87;

    // 0x14127d7de: add eax, r12d
    rax = t88;

    // 0x14127d7e1: sub eax, esi
    rax = t89;

    // 0x14127d7e3: shl eax, 0x15
    rax = t90;

    // 0x14127d7e6: or eax, r10d
    rax = t91;

    // 0x14127d7f7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2796;

    // 0x14127d80f: imul rsi, rdx
    rsi = t92;

    // 0x14127d81a: add rbx, rsi
    rbx = t93;

    // 0x14127d821: mov rax, qword ptr [rbp - 0x10]
    rax = v3922;

    // 0x14127d825: sub rax, rsi
    rax = t94;

    // 0x14127d828: imul rax, rcx
    rax = v4282;

    // 0x14127d830: mov al, byte ptr [rax + rbx]
    rax = t95;

    // 0x14127d833: mov ebx, eax
    rbx = t96;

    // 0x14127d835: and bl, 1
    rbx = t97;

    // 0x14127d838: add bl, bl
    rbx = t98;

    // 0x14127d83a: lea esi, [rax + 1]
    rsi = t99;

    // 0x14127d83d: mov r8d, esi
    r8 = t99;

    // 0x14127d840: sub sil, bl
    rsi = t100;

    // 0x14127d843: mov r9d, eax
    r9 = t101;

    // 0x14127d846: and r9b, 7
    r9 = t102;

    // 0x14127d84a: and r8b, 7
    r8 = t103;

    // 0x14127d84e: mov r12d, eax
    r12 = t104;

    // 0x14127d851: shr r12b, 3
    r12 = t105;

    // 0x14127d855: mov r10d, r12d
    r10 = t106;

    // 0x14127d858: and r10b, 7
    r10 = t107;

    // 0x14127d85f: adc r12b, 0
    r12 = t108;

    // 0x14127d863: mov r9d, r12d
    r9 = t109;

    // 0x14127d866: and r9b, 7
    r9 = t110;

    // 0x14127d86a: and sil, 7
    rsi = t111;

    // 0x14127d871: sbb r12b, 0
    r12 = t112;

    // 0x14127d875: mov r8d, r12d
    r8 = t113;

    // 0x14127d878: shl r12b, 3
    r12 = t114;

    // 0x14127d87c: or r12b, sil
    r12 = t115;

    // 0x14127d87f: and r8b, 7
    r8 = t116;

    // 0x14127d883: shr al, 6
    rax = t117;

    // 0x14127d889: adc al, 0
    rax = t118;

    // 0x14127d88e: sbb al, 0
    rax = t119;

    // 0x14127d890: shl al, 6
    rax = t120;

    // 0x14127d893: and r12b, 0x3f
    r12 = t121;

    // 0x14127d897: or r12b, al
    r12 = t122;

    // 0x14127d8a4: mov rcx, rdi
    rcx = v4228;

    // 0x14127d8aa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2894;

    // 0x14127d8b1: mov rdi, rax
    rdi = v4512;

    // 0x14127d8e6: imul rsi, rax
    rsi = v4533;

    // 0x14127d8f9: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3627;

    // 0x14127d900: mov r10, r9
    r10 = v4615;

    // 0x14127d903: and r10, rdi
    r10 = t123;

    // 0x14127d906: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2879;

    // 0x14127d90d: mov rsi, rbx
    rsi = v4626;

    // 0x14127d913: mov r8, r9
    r8 = v4615;

    // 0x14127d916: mov r13, r9
    r13 = v4615;

    // 0x14127d919: shr r8, 0x18
    r8 = t124;

    // 0x14127d91d: and r8, rdi
    r8 = t125;

    // 0x14127d927: mov r9, r8
    r9 = v4648;

    // 0x14127d932: mov r14, r10
    r14 = v4619;

    // 0x14127d939: mov rdi, r11
    rdi = v4670;

    // 0x14127d940: add rdi, r14
    rdi = v4676;

    // 0x14127d947: mov r10, r9
    r10 = v4697;

    // 0x14127d94e: add r10, rdi
    r10 = v4689;

    // 0x14127d961: mov r15, r13
    r15 = v4639;

    // 0x14127d964: shr r15, 0x30
    r15 = t126;

    // 0x14127d990: or rsi, r10
    rsi = v4727;

    // 0x14127d9a4: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3588;

    // 0x14127d9b5: mov rsi, rdi
    rsi = v4856;

    // 0x14127d9b8: mov r9, rdi
    r9 = v4856;

    // 0x14127d9cb: imul rdi, rax
    rdi = v4878;

    // 0x14127d9f2: imul rsi, rax
    rsi = v4925;

    // 0x14127da0d: mov r8, qword ptr [rbp - 0x20]
    r8 = v3212;

    // 0x14127da21: imul rsi, qword ptr [rbp - 0x28]
    rsi = t127;

    // 0x14127da36: sub rax, rsi
    rax = t128;

    // 0x14127da43: add rdi, rax
    rdi = t129;

    // 0x14127da46: mov r10, qword ptr [rbp - 0x18]
    r10 = v2866;

    // 0x14127da4a: imul rdi, r10
    rdi = v5024;

    // 0x14127da4e: add rdi, rsi
    rdi = t130;

    // 0x14127da51: mov rax, qword ptr [rbp - 0x10]
    rax = v3922;

    // 0x14127da55: sub rax, rdi
    rax = t131;

    // 0x14127da58: imul rax, rdx
    rax = v5048;

    // 0x14127da5c: lea rdx, [rdi + rbp]
    rdx = t132;

    // 0x14127da60: add rdx, -0xb8
    rdx = t133;

    // 0x14127da67: add rdx, rax
    rdx = t134;

    // 0x14127da6e: mov rsi, rax
    rsi = v5056;

    // 0x14127da83: mov r11, rdx
    r11 = v5108;

    // 0x14127da8a: mov rdx, r8
    rdx = v4973;

    // 0x14127da8d: sub rdx, rdi
    rdx = t135;

    // 0x14127da9d: add rdx, rax
    rdx = t136;

    // 0x14127daa0: sub rdx, rsi
    rdx = t137;

    // 0x14127daad: add rax, rdx
    rax = t138;

    // 0x14127dab0: mov r14, rax
    r14 = v5160;

    // 0x14127dad0: mov rcx, rbx
    rcx = v4626;

    // 0x14127dae1: mov rax, rcx
    rax = v5198;

    // 0x14127dae7: mov rdi, rax
    rdi = v5209;

    // 0x14127dafe: add rsi, rdx
    rsi = v5210;

    // 0x14127db01: imul r14, r11
    r14 = v5168;

    // 0x14127db23: mov rcx, rax
    rcx = v5264;

    // 0x14127db26: mov r11, rdx
    r11 = v5265;

    // 0x14127db29: imul r15, r10
    r15 = v5218;

    // 0x14127db2d: add rcx, rdi
    rcx = v5214;

    // 0x14127db60: mov rdi, rcx
    rdi = v5277;

    // 0x14127db6d: mov rax, rcx
    rax = v5277;

    // 0x14127db89: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4290;

    // 0x14127db8d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4261;

    // 0x14127dbaa: mov rsi, rcx
    rsi = v5277;

    // 0x14127dc06: mov rax, rcx
    rax = v5599;

    // 0x14127dc26: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5645;

    // 0x14127dc38: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3627;

    // 0x14127dc3f: mov r8, rdx
    r8 = v5677;

    // 0x14127dc42: xor r8, rdi
    r8 = t139;

    // 0x14127dc45: imul r8, rdi
    r8 = t140;

    // 0x14127dc49: mov rcx, r8
    rcx = v5688;

    // 0x14127dc4c: shr rcx, 0x3c
    rcx = t141;

    // 0x14127dc50: mov rsi, r8
    rsi = v5688;

    // 0x14127dc53: shr rsi, 0x20
    rsi = t142;

    // 0x14127dc57: shr rsi, cl
    rsi = t143;

    // 0x14127dc64: mov r10, rdx
    r10 = v5677;

    // 0x14127dc67: mov r11, rdx
    r11 = v5677;

    // 0x14127dc6a: xor r10, r9
    r10 = t144;

    // 0x14127dc6d: imul r10, r9
    r10 = t145;

    // 0x14127dc71: mov rcx, r10
    rcx = v5730;

    // 0x14127dc74: shr rcx, 0x3c
    rcx = t146;

    // 0x14127dc78: mov rdx, r10
    rdx = v5730;

    // 0x14127dc7b: shr rdx, 0x20
    rdx = t147;

    // 0x14127dc7f: shr rdx, cl
    rdx = t148;

    // 0x14127dc82: xor rsi, r8
    rsi = t149;

    // 0x14127dc85: imul rsi, rdi
    rsi = t150;

    // 0x14127dc89: xor rdx, r10
    rdx = t151;

    // 0x14127dc8c: imul rdx, r9
    rdx = t152;

    // 0x14127dc90: xor rsi, rdx
    rsi = t153;

    // 0x14127dc9d: xor rdi, rsi
    rdi = t154;

    // 0x14127dcaa: mov r8, r11
    r8 = v5721;

    // 0x14127dcad: xor r8, rsi
    r8 = t155;

    // 0x14127dcb0: imul r8, rsi
    r8 = t156;

    // 0x14127dcb4: mov rcx, r8
    rcx = v5808;

    // 0x14127dcb7: shr rcx, 0x3c
    rcx = t157;

    // 0x14127dcbb: mov r9, r8
    r9 = v5808;

    // 0x14127dcbe: shr r9, 0x20
    r9 = t158;

    // 0x14127dcc2: shr r9, cl
    r9 = t159;

    // 0x14127dcc5: xor r9, r8
    r9 = t160;

    // 0x14127dcc8: imul r9, rsi
    r9 = t161;

    // 0x14127dccc: xor r9, rdx
    r9 = t162;

    // 0x14127dcd9: xor rcx, r9
    rcx = t163;

    // 0x14127dcde: or rcx, rdi
    rcx = t164;

    // 0x14127dce1: sete sil
    rsi = t165;

    // 0x14127dcef: mov r8, r11
    r8 = v5721;

    // 0x14127dcf2: xor r8, rdi
    r8 = t166;

    // 0x14127dcf5: imul r8, rdi
    r8 = t167;

    // 0x14127dcf9: mov rcx, r8
    rcx = v5891;

    // 0x14127dcfc: shr rcx, 0x3c
    rcx = t168;

    // 0x14127dd00: mov r9, r8
    r9 = v5891;

    // 0x14127dd03: shr r9, 0x20
    r9 = t169;

    // 0x14127dd07: shr r9, cl
    r9 = t170;

    // 0x14127dd14: mov r10, qword ptr [rbp - 0x48]
    r10 = v4825;

    // 0x14127dd18: mov r11, qword ptr [rbp - 0x88]
    r11 = v4594;

    // 0x14127dd23: xor r9, r8
    r9 = t171;

    // 0x14127dd26: imul r9, rdi
    r9 = t172;

    // 0x14127dd2a: xor r9, rdx
    r9 = t173;

    // 0x14127dd44: mov rcx, qword ptr [rcx + r13]
    rcx = v5922;

    // 0x14127dd54: sete cl
    rcx = t174;

    // 0x14127dd57: and ecx, esi
    rcx = t175;

    // 0x14127dd59: or ecx, dword ptr [rbp - 0x28]
    rcx = t176;

    // 0x14127dd5c: mov rsi, rcx
    rsi = v5993;

    // 0x14127dd5f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2794;

    // 0x14127dd66: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2951;

    // 0x14127dd6a: sub rdx, rcx
    rdx = t177;

    // 0x14127dd77: add rdi, rdx
    rdi = t178;

    // 0x14127dd7a: imul rdi, rsi
    rdi = t179;

    // 0x14127dd85: mov r14, rsi
    r14 = v6000;

    // 0x14127dd96: sub rdx, rdi
    rdx = t180;

    // 0x14127dd9d: sub rdx, rcx
    rdx = t181;

    // 0x14127ddaa: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4945;

    // 0x14127ddae: add rdx, qword ptr [rcx + rsi]
    rdx = v6073;

    // 0x14127ddb6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5070;

    // 0x14127ddba: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5238;

    // 0x14127ddcc: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2800;

    // 0x14127ddd0: xor rsi, rax
    rsi = t182;

    // 0x14127ddd3: imul rsi, rax
    rsi = t183;

    // 0x14127ddd7: mov rcx, rsi
    rcx = v6130;

    // 0x14127ddda: shr rcx, 0x3c
    rcx = t184;

    // 0x14127ddde: mov rdx, rsi
    rdx = v6130;

    // 0x14127dde1: shr rdx, 0x20
    rdx = t185;

    // 0x14127dde5: shr rdx, cl
    rdx = t186;

    // 0x14127dde8: xor rdx, rsi
    rdx = t187;

    // 0x14127ddeb: imul rdx, rax
    rdx = t188;

    // 0x14127ddef: xor rdx, qword ptr [rbp - 0x38]
    rdx = t189;

    // 0x14127ddfd: add rax, rdx
    rax = t190;

    // 0x14127de0a: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3575;

    // 0x14127de11: mov rdi, r10
    rdi = v6189;

    // 0x14127de14: xor rdi, rsi
    rdi = t191;

    // 0x14127de17: imul rdi, rsi
    rdi = t192;

    // 0x14127de1b: mov rcx, rdi
    rcx = v6200;

    // 0x14127de1e: shr rcx, 0x3c
    rcx = t193;

    // 0x14127de22: mov rdx, rdi
    rdx = v6200;

    // 0x14127de25: shr rdx, 0x20
    rdx = t194;

    // 0x14127de29: shr rdx, cl
    rdx = t195;

    // 0x14127de36: mov r9, r10
    r9 = v6189;

    // 0x14127de39: xor r9, r8
    r9 = t196;

    // 0x14127de3c: imul r9, r8
    r9 = t197;

    // 0x14127de40: mov rcx, r9
    rcx = v6240;

    // 0x14127de43: shr rcx, 0x3c
    rcx = t198;

    // 0x14127de47: mov r11, r9
    r11 = v6240;

    // 0x14127de4a: shr r11, 0x20
    r11 = t199;

    // 0x14127de4e: shr r11, cl
    r11 = t200;

    // 0x14127de51: xor rdx, rdi
    rdx = t201;

    // 0x14127de54: imul rdx, rsi
    rdx = t202;

    // 0x14127de58: xor r11, r9
    r11 = t203;

    // 0x14127de5b: imul r11, r8
    r11 = t204;

    // 0x14127de5f: xor r11, rdx
    r11 = t205;

    // 0x14127de6c: xor rcx, r11
    rcx = t206;

    // 0x14127de6f: mov r9, rcx
    r9 = v6300;

    // 0x14127de80: mov rdi, r10
    rdi = v6189;

    // 0x14127de83: xor rdi, rsi
    rdi = t207;

    // 0x14127de86: imul rdi, rsi
    rdi = t208;

    // 0x14127de8a: mov rcx, rdi
    rcx = v6331;

    // 0x14127de8d: shr rcx, 0x3c
    rcx = t209;

    // 0x14127de91: mov r8, rdi
    r8 = v6331;

    // 0x14127de94: shr r8, 0x20
    r8 = t210;

    // 0x14127de98: shr r8, cl
    r8 = t211;

    // 0x14127de9b: xor r8, rdi
    r8 = t212;

    // 0x14127de9e: imul r8, rsi
    r8 = t213;

    // 0x14127dea2: xor r8, rdx
    r8 = t214;

    // 0x14127deaf: xor rcx, r8
    rcx = t215;

    // 0x14127deb2: mov rbx, rcx
    rbx = v6380;

    // 0x14127dec3: mov rdi, r10
    rdi = v6189;

    // 0x14127dec6: xor rdi, rsi
    rdi = t216;

    // 0x14127dec9: imul rdi, rsi
    rdi = t217;

    // 0x14127decd: mov rcx, rdi
    rcx = v6411;

    // 0x14127ded0: shr rcx, 0x3c
    rcx = t218;

    // 0x14127ded4: mov r8, rdi
    r8 = v6411;

    // 0x14127ded7: shr r8, 0x20
    r8 = t219;

    // 0x14127dedb: shr r8, cl
    r8 = t220;

    // 0x14127dede: xor r8, rdi
    r8 = t221;

    // 0x14127dee1: imul r8, rsi
    r8 = t222;

    // 0x14127dee5: xor r8, rdx
    r8 = t223;

    // 0x14127def2: xor rcx, r8
    rcx = t224;

    // 0x14127def5: mov r8, rcx
    r8 = v6460;

    // 0x14127defc: imul rax, r14
    rax = t225;

    // 0x14127df00: mov r14, qword ptr [rbp - 0x50]
    r14 = v2796;

    // 0x14127df07: mov r11, qword ptr [rbp - 0x18]
    r11 = v2866;

    // 0x14127df1c: sub rdi, rax
    rdi = t226;

    // 0x14127df1f: imul rdi, rcx
    rdi = v6510;

    // 0x14127df23: mov rcx, rbx
    rcx = v6387;

    // 0x14127df26: or rcx, r9
    rcx = t227;

    // 0x14127df2b: or rcx, r8
    rcx = t228;

    // 0x14127df2e: sete sil
    rsi = t229;

    // 0x14127df32: mov rbx, rsi
    rbx = v6545;

    // 0x14127df3f: mov r8, r10
    r8 = v6189;

    // 0x14127df42: xor r8, rsi
    r8 = t230;

    // 0x14127df45: imul r8, rsi
    r8 = t231;

    // 0x14127df49: mov rcx, r8
    rcx = v6560;

    // 0x14127df4c: shr rcx, 0x3c
    rcx = t232;

    // 0x14127df50: mov r9, r8
    r9 = v6560;

    // 0x14127df53: shr r9, 0x20
    r9 = t233;

    // 0x14127df57: shr r9, cl
    r9 = t234;

    // 0x14127df5a: and ebx, r11d
    rbx = t235;

    // 0x14127df5d: mov r11, rbx
    r11 = v6590;

    // 0x14127df64: xor r9, r8
    r9 = t236;

    // 0x14127df67: imul r9, rsi
    r9 = t237;

    // 0x14127df6b: xor r9, rdx
    r9 = t238;

    // 0x14127df6e: add rdi, rax
    rdi = t239;

    // 0x14127df71: sub r9, rdi
    r9 = t240;

    // 0x14127df7e: add rbx, r9
    rbx = t241;

    // 0x14127df8b: mov r8, qword ptr [rbp - 0x98]
    r8 = v2879;

    // 0x14127df92: mov rdx, r8
    rdx = v6656;

    // 0x14127df95: xor rdx, rax
    rdx = v6654;

    // 0x14127df9c: mov rcx, rdx
    rcx = v6667;

    // 0x14127dfa3: mov rsi, rdx
    rsi = v6667;

    // 0x14127dfad: imul rbx, r11
    rbx = t242;

    // 0x14127dfb1: add rbx, rdi
    rbx = t243;

    // 0x14127dfc5: mov rdi, r8
    rdi = v6656;

    // 0x14127dfc8: xor rdi, rdx
    rdi = v6719;

    // 0x14127dfcf: mov rcx, rdi
    rcx = v6730;

    // 0x14127dfd6: mov rax, rdi
    rax = v6730;

    // 0x14127dff4: mov rdi, r8
    rdi = v6656;

    // 0x14127dff7: mov r9, r8
    r9 = v6656;

    // 0x14127dffa: xor rdi, rdx
    rdi = v6777;

    // 0x14127e001: mov rcx, rdi
    rcx = v6790;

    // 0x14127e008: mov r8, rdi
    r8 = v6790;

    // 0x14127e036: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4558;

    // 0x14127e049: sub r11, rbx
    r11 = t244;

    // 0x14127e053: imul r11, rdx
    r11 = v6868;

    // 0x14127e06a: mov rdi, r9
    rdi = v6781;

    // 0x14127e06d: xor rdi, rdx
    rdi = v6909;

    // 0x14127e074: mov rcx, rdi
    rcx = v6920;

    // 0x14127e07b: mov r8, rdi
    r8 = v6920;

    // 0x14127e0a9: mov rdi, rcx
    rdi = v6983;

    // 0x14127e0ba: mov r8, r9
    r8 = v6781;

    // 0x14127e0bd: xor r8, rax
    r8 = v7003;

    // 0x14127e0c4: mov rcx, r8
    rcx = v7014;

    // 0x14127e0cb: mov rdx, r8
    rdx = v7014;

    // 0x14127e0e3: mov rax, rdx
    rax = v7054;

    // 0x14127e0e6: sub rax, rbx
    rax = t245;

    // 0x14127e0e9: sub rax, r11
    rax = t246;

    // 0x14127e0f6: add r15, rax
    r15 = t247;

    // 0x14127e103: mov r14, r10
    r14 = v6189;

    // 0x14127e106: mov r9, r10
    r9 = v6189;

    // 0x14127e109: xor r9, rsi
    r9 = t248;

    // 0x14127e10c: imul r9, rsi
    r9 = t249;

    // 0x14127e110: mov rcx, r9
    rcx = v7113;

    // 0x14127e113: shr rcx, 0x3c
    rcx = t250;

    // 0x14127e117: mov r8, r9
    r8 = v7113;

    // 0x14127e11a: shr r8, 0x20
    r8 = t251;

    // 0x14127e11e: shr r8, cl
    r8 = t252;

    // 0x14127e12b: mov r13, r10
    r13 = v6189;

    // 0x14127e12e: xor r13, r12
    r13 = t253;

    // 0x14127e131: imul r13, r12
    r13 = t254;

    // 0x14127e135: mov rcx, r13
    rcx = v7153;

    // 0x14127e138: shr rcx, 0x3c
    rcx = t255;

    // 0x14127e13c: mov rdx, r13
    rdx = v7153;

    // 0x14127e13f: shr rdx, 0x20
    rdx = t256;

    // 0x14127e143: shr rdx, cl
    rdx = t257;

    // 0x14127e146: xor r8, r9
    r8 = t258;

    // 0x14127e149: imul r8, rsi
    r8 = t259;

    // 0x14127e14d: xor rdx, r13
    rdx = t260;

    // 0x14127e150: imul rdx, r12
    rdx = t261;

    // 0x14127e154: xor r8, rdx
    r8 = t262;

    // 0x14127e161: xor rsi, r8
    rsi = t263;

    // 0x14127e16e: mov r9, r10
    r9 = v6189;

    // 0x14127e171: xor r9, r8
    r9 = t264;

    // 0x14127e174: imul r9, r8
    r9 = t265;

    // 0x14127e178: mov rcx, r9
    rcx = v7231;

    // 0x14127e17b: shr rcx, 0x3c
    rcx = t266;

    // 0x14127e17f: mov r13, r9
    r13 = v7231;

    // 0x14127e182: shr r13, 0x20
    r13 = t267;

    // 0x14127e186: shr r13, cl
    r13 = t268;

    // 0x14127e189: xor r13, r9
    r13 = t269;

    // 0x14127e18c: imul r13, r8
    r13 = t270;

    // 0x14127e190: xor r13, rdx
    r13 = t271;

    // 0x14127e19d: xor r12, r13
    r12 = t272;

    // 0x14127e1aa: mov r9, r10
    r9 = v6189;

    // 0x14127e1ad: xor r9, r8
    r9 = t273;

    // 0x14127e1b0: imul r9, r8
    r9 = t274;

    // 0x14127e1b4: mov rcx, r9
    rcx = v7298;

    // 0x14127e1b7: shr rcx, 0x3c
    rcx = t275;

    // 0x14127e1bb: mov r13, r9
    r13 = v7298;

    // 0x14127e1be: shr r13, 0x20
    r13 = t276;

    // 0x14127e1c2: shr r13, cl
    r13 = t277;

    // 0x14127e1c5: or r12, rsi
    r12 = t278;

    // 0x14127e1c8: xor r13, r9
    r13 = t279;

    // 0x14127e1cb: imul r13, r8
    r13 = t280;

    // 0x14127e1cf: xor r13, rdx
    r13 = t281;

    // 0x14127e1dc: xor rcx, r13
    rcx = t282;

    // 0x14127e1e3: lea rsi, [r11 + r15]
    rsi = v6889;

    // 0x14127e1e7: add rsi, rbx
    rsi = t283;

    // 0x14127e1ea: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5108;

    // 0x14127e1f1: mov r10, qword ptr [rbp - 0x50]
    r10 = v2796;

    // 0x14127e202: sub r8, rsi
    r8 = t284;

    // 0x14127e205: add rsi, qword ptr [rbp - 0xd0]
    rsi = t285;

    // 0x14127e214: imul r8, rax
    r8 = v7390;

    // 0x14127e218: add rsi, r8
    rsi = t286;

    // 0x14127e21d: or rcx, r12
    rcx = t287;

    // 0x14127e220: sete al
    rax = t288;

    // 0x14127e223: mov r9, rax
    r9 = v7445;

    // 0x14127e230: mov rax, r14
    rax = v7102;

    // 0x14127e233: xor rax, r12
    rax = t289;

    // 0x14127e236: imul rax, r12
    rax = t290;

    // 0x14127e23a: mov rcx, rax
    rcx = v7460;

    // 0x14127e23d: shr rcx, 0x3c
    rcx = t291;

    // 0x14127e241: mov r13, rax
    r13 = v7460;

    // 0x14127e244: shr r13, 0x20
    r13 = t292;

    // 0x14127e248: shr r13, cl
    r13 = t293;

    // 0x14127e24b: and r9d, edi
    r9 = t294;

    // 0x14127e24e: xor r13, rax
    r13 = t295;

    // 0x14127e251: imul r13, r12
    r13 = t296;

    // 0x14127e255: xor r13, rdx
    r13 = t297;

    // 0x14127e258: sub r13, rbx
    r13 = t298;

    // 0x14127e25b: sub r13, r11
    r13 = t299;

    // 0x14127e25e: sub r13, r15
    r13 = v7523;

    // 0x14127e261: sub r13, r8
    r13 = t300;

    // 0x14127e26e: add rax, r13
    rax = t301;

    // 0x14127e271: imul rax, r9
    rax = t302;

    // 0x14127e279: add rax, rsi
    rax = t303;

    // 0x14127e290: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3536;

    // 0x14127e297: sub rcx, rdx
    rcx = t304;

    // 0x14127e2a4: add rax, rcx
    rax = t305;

    // 0x14127e2a7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6000;

    // 0x14127e2ab: imul rax, rdi
    rax = t306;

    // 0x14127e2af: mov r11, qword ptr [rbp - 0x18]
    r11 = v6590;

    // 0x14127e2b3: or r11, qword ptr [rbp - 0x28]
    r11 = t307;

    // 0x14127e2ba: mov r8, r10
    r8 = v7379;

    // 0x14127e2c3: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5967;

    // 0x14127e2ca: mov r12, r10
    r12 = v7654;

    // 0x14127e2d0: mov rcx, rdx
    rcx = v7600;

    // 0x14127e2d3: add rcx, rax
    rcx = t308;

    // 0x14127e2d6: sub r12, rcx
    r12 = t309;

    // 0x14127e2d9: mov rdx, rcx
    rdx = v7667;

    // 0x14127e2dc: imul r12, r11
    r12 = t310;

    // 0x14127e2e0: add rax, r12
    rax = t311;

    // 0x14127e2e3: sub r14, rcx
    r14 = t312;

    // 0x14127e2e6: sub r14, r12
    r14 = t313;

    // 0x14127e2e9: mov rcx, r14
    rcx = v7705;

    // 0x14127e2ec: add r12, rdx
    r12 = t314;

    // 0x14127e2ef: mov r15, qword ptr [rbp - 0x30]
    r15 = v6983;

    // 0x14127e2f3: or r15, qword ptr [rbp - 0x38]
    r15 = v6876;

    // 0x14127e2f7: neg rax
    rax = t315;

    // 0x14127e2fa: imul rax, r15
    rax = v7732;

    // 0x14127e2fe: sub rcx, rax
    rcx = t316;

    // 0x14127e301: add r12, rax
    r12 = t317;

    // 0x14127e304: mov r14, r9
    r14 = v7490;

    // 0x14127e307: or r14, qword ptr [rbp - 0x40]
    r14 = t318;

    // 0x14127e30b: imul rcx, r14
    rcx = t319;

    // 0x14127e30f: add r12, rcx
    r12 = t320;

    // 0x14127e31f: mov r9, r8
    r9 = v7637;

    // 0x14127e322: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3549;

    // 0x14127e329: sub rax, rdx
    rax = t321;

    // 0x14127e336: add rcx, rax
    rcx = t322;

    // 0x14127e339: imul rcx, rdi
    rcx = t323;

    // 0x14127e33d: mov r8, rdi
    r8 = v7620;

    // 0x14127e340: mov rax, qword ptr [rbp - 0xb0]
    rax = v3614;

    // 0x14127e347: sub rax, rdx
    rax = t324;

    // 0x14127e34a: sub rax, rcx
    rax = t325;

    // 0x14127e34d: imul rax, r11
    rax = t326;

    // 0x14127e351: add rax, rcx
    rax = t327;

    // 0x14127e354: add rdx, rax
    rdx = t328;

    // 0x14127e357: mov rbx, r14
    rbx = v7762;

    // 0x14127e35a: or rbx, r15
    rbx = t329;

    // 0x14127e35d: neg rax
    rax = t330;

    // 0x14127e360: imul rax, rbx
    rax = t331;

    // 0x14127e364: add rax, rdx
    rax = t332;

    // 0x14127e37b: mov r9, qword ptr [rbp - 0x110]
    r9 = v3601;

    // 0x14127e382: sub rax, r9
    rax = t333;

    // 0x14127e38f: add rdi, rax
    rdi = t334;

    // 0x14127e392: mov rdx, r10
    rdx = v7654;

    // 0x14127e395: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3562;

    // 0x14127e39c: or rdx, rsi
    rdx = v7927;

    // 0x14127e39f: lea rax, [r10 + rsi]
    rax = v7927;

    // 0x14127e3a3: mov r13, rax
    r13 = v7936;

    // 0x14127e3a9: imul rdi, r8
    rdi = t335;

    // 0x14127e3b7: mov rdx, r10
    rdx = v7654;

    // 0x14127e3e0: sub rax, r9
    rax = t336;

    // 0x14127e3e3: sub rax, rdi
    rax = t337;

    // 0x14127e3e6: add rax, r10
    rax = v8047;

    // 0x14127e3e9: imul rax, r11
    rax = t338;

    // 0x14127e3ed: add rax, rdi
    rax = t339;

    // 0x14127e3f0: add r9, rax
    r9 = t340;

    // 0x14127e3f3: neg rax
    rax = t341;

    // 0x14127e3f6: imul rax, rbx
    rax = t342;

    // 0x14127e3fa: add rax, r9
    rax = t343;

    // 0x14127e407: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3181;

    // 0x14127e420: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4122;

    // 0x14127e427: shl edi, 0x15
    rdi = t344;

    // 0x14127e42a: add edi, dword ptr [rbp - 0xbc]
    rdi = t345;

    // 0x14127e430: add rdi, rcx
    rdi = t346;

    // 0x14127e433: mov r8, qword ptr [rbp - 0x20]
    r8 = v6000;

    // 0x14127e437: imul rdi, r8
    rdi = t347;

    // 0x14127e43b: sub rcx, rdi
    rcx = t348;

    // 0x14127e43e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2879;

    // 0x14127e447: add rdx, rcx
    rdx = v8150;

    // 0x14127e44a: imul rdx, r11
    rdx = t349;

    // 0x14127e44e: sub rcx, rdx
    rcx = t350;

    // 0x14127e451: add rsi, rcx
    rsi = v8174;

    // 0x14127e454: imul rsi, r15
    rsi = v8182;

    // 0x14127e458: add rcx, qword ptr [rbp - 0x90]
    rcx = t351;

    // 0x14127e45f: sub rcx, rsi
    rcx = t352;

    // 0x14127e462: imul rcx, r14
    rcx = t353;

    // 0x14127e466: add rdi, r10
    rdi = t354;

    // 0x14127e469: add rdi, rdx
    rdi = t355;

    // 0x14127e46c: add rdi, rsi
    rdi = t356;

    // 0x14127e46f: add rdi, rcx
    rdi = t357;

    // 0x14127e472: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6460;

    // 0x14127e476: or rsi, qword ptr [rbp - 0x60]
    rsi = t358;

    // 0x14127e47a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2796;

    // 0x14127e480: mov dl, byte ptr [rbp - 1]
    rdx = t359;

    // 0x14127e485: or rsi, qword ptr [rbp - 0x68]
    rsi = t360;

    // 0x14127e489: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3248;

    // 0x14127e490: mov r14, qword ptr [rbp - 0xe0]
    r14 = v7572;

    // 0x14127e49e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7877;

    // 0x14127e4b7: mov r12, rsi
    r12 = v8275;

    // 0x14127e4ba: setne al
    rax = t361;

    // 0x14127e4bd: or al, dl
    rax = t361;

    // 0x14127e4bf: and al, cl
    rax = t362;

    // 0x14127e4c1: movzx eax, al
    rax = t363;

    // 0x14127e4c4: or rax, rbx
    rax = t364;

    // 0x14127e4c7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3627;

    // 0x14127e4ce: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4825;

    // 0x14127e4d2: sub rcx, rdx
    rcx = v8365;

    // 0x14127e4d5: imul rcx, rax
    rcx = t365;

    // 0x14127e4d9: add rcx, rdx
    rcx = v8377;

    // 0x14127e4e3: imul r11, qword ptr [rbp - 0x78]
    r11 = t366;

    // 0x14127e4e8: mov rax, qword ptr [rbp - 0x80]
    rax = v6054;

    // 0x14127e4ec: sub rax, r11
    rax = t367;

    // 0x14127e4ef: imul rax, rbx
    rax = t368;

    // 0x14127e4f3: mov rcx, rax
    rcx = v8414;

    // 0x14127e4f6: mov rax, qword ptr [rbp - 0x88]
    rax = v6024;

    // 0x14127e4fd: add rax, qword ptr [rbp - 0xc8]
    rax = t369;

    // 0x14127e504: add rax, r11
    rax = t370;

    // 0x14127e507: mov rdx, rax
    rdx = v8430;

    // 0x14127e514: add rax, rdx
    rax = t371;

    // 0x14127e517: add rax, rcx
    rax = t372;

    // 0x14127e52b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6876;

    // 0x14127e52f: imul rax, rdi
    rax = v8469;

    // 0x14127e54e: imul rax, rdi
    rax = v8495;

    // 0x14127e566: mov r9, qword ptr [rbp - 0x30]
    r9 = v6983;

    // 0x14127e56e: add rdx, rcx
    rdx = v8511;

    // 0x14127e582: imul rax, r8
    rax = t373;

    // 0x14127e590: imul rdx, r8
    rdx = t374;

    // 0x14127e59e: add rcx, rdx
    rcx = t375;

    // 0x14127e5a1: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8558;

    // 0x14127e5a6: sub rdx, rcx
    rdx = t376;

    // 0x14127e5b3: add rsi, rdx
    rsi = t377;

    // 0x14127e5b6: imul rsi, qword ptr [rbp - 0x18]
    rsi = t378;

    // 0x14127e5bb: sub rdx, rsi
    rdx = t379;

    // 0x14127e5c8: add r8, rdx
    r8 = t380;

    // 0x14127e5cb: imul r8, rdi
    r8 = v8602;

    // 0x14127e5cf: sub rdx, r8
    rdx = t381;

    // 0x14127e5d6: sub rdx, r9
    rdx = v8614;

    // 0x14127e5d9: mov r10, r9
    r10 = v8622;

    // 0x14127e5e6: add rdi, rdx
    rdi = t382;

    // 0x14127e5e9: imul rdi, qword ptr [rbp - 0x40]
    rdi = v8638;

    // 0x14127e5ee: sub rdx, rdi
    rdx = t383;

    // 0x14127e5fb: add r9, rdx
    r9 = t384;

    // 0x14127e5fe: imul r9, qword ptr [rbp - 0x10]
    r9 = t385;

    // 0x14127e603: add rax, qword ptr [rbp - 0xa8]
    rax = t386;

    // 0x14127e60a: add rax, rcx
    rax = t387;

    // 0x14127e60d: add rax, rsi
    rax = t388;

    // 0x14127e610: add rax, r8
    rax = t389;

    // 0x14127e613: add rax, r10
    rax = v8696;

    // 0x14127e616: add rax, rdi
    rax = t390;

    // 0x14127e619: add rax, r9
    rax = t391;

    // 0x14127e626: add rcx, rax
    rcx = t392;

    // 0x14127e629: add rcx, r14
    rcx = t393;

    // 0x14127e633: pop rbp
    rbp = v2057;

    // 0x1403e03e6: mov rsp, r12
    rsp = v8336;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7773;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8301;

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
    r9 = v8095;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8238;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8381;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8450;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e03f6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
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
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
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
    *(uint8_t*)0x7fff001fee97 = t408;
    *(uint8_t*)0x7fff001fee96 = t409;
    *(uint8_t*)0x7fff001fee95 = t410;
    *(uint8_t*)0x7fff001fee94 = t411;
    *(uint8_t*)0x7fff001fee93 = t412;
    *(uint8_t*)0x7fff001fee92 = t413;
    *(uint8_t*)0x7fff001fee91 = t414;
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
    *(uint8_t*)0x7fff001feecf = t415;
    *(uint8_t*)0x7fff001feece = t416;
    *(uint8_t*)0x7fff001feecd = t417;
    *(uint8_t*)0x7fff001feecc = t418;
    *(uint8_t*)0x7fff001feecb = t419;
    *(uint8_t*)0x7fff001feeca = t420;
    *(uint8_t*)0x7fff001feec9 = t421;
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
    *(uint8_t*)0x7fff001fee27 = t422;
    *(uint8_t*)0x7fff001fee26 = t423;
    *(uint8_t*)0x7fff001fee25 = t424;
    *(uint8_t*)0x7fff001fee24 = t425;
    *(uint8_t*)0x7fff001fee23 = t426;
    *(uint8_t*)0x7fff001fee22 = t427;
    *(uint8_t*)0x7fff001fee21 = t428;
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
    *(uint8_t*)0x7fff001fef2f = t429;
    *(uint8_t*)0x7fff001fef2e = t430;
    *(uint8_t*)0x7fff001fef2d = t431;
    *(uint8_t*)0x7fff001fef2c = t432;
    *(uint8_t*)0x7fff001fef2b = t433;
    *(uint8_t*)0x7fff001fef2a = t434;
    *(uint8_t*)0x7fff001fef29 = t435;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t436;
    *(uint8_t*)0x7fff001fef3e = t437;
    *(uint8_t*)0x7fff001fef3d = t438;
    *(uint8_t*)0x7fff001fef3c = t439;
    *(uint8_t*)0x7fff001fef3b = t440;
    *(uint8_t*)0x7fff001fef3a = t441;
    *(uint8_t*)0x7fff001fef39 = t442;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t443;
    *(uint8_t*)0x7fff001fef46 = t444;
    *(uint8_t*)0x7fff001fef45 = t445;
    *(uint8_t*)0x7fff001fef44 = t446;
    *(uint8_t*)0x7fff001fef43 = t447;
    *(uint8_t*)0x7fff001fef42 = t448;
    *(uint8_t*)0x7fff001fef41 = t449;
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
    *(uint8_t*)0x7fff001fef67 = t450;
    *(uint8_t*)0x7fff001fef66 = t451;
    *(uint8_t*)0x7fff001fef65 = t452;
    *(uint8_t*)0x7fff001fef64 = t453;
    *(uint8_t*)0x7fff001fef63 = t454;
    *(uint8_t*)0x7fff001fef62 = t455;
    *(uint8_t*)0x7fff001fef61 = t456;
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
    *(uint8_t*)0x7fff001fef97 = t457;
    *(uint8_t*)0x7fff001fef96 = t458;
    *(uint8_t*)0x7fff001fef95 = t459;
    *(uint8_t*)0x7fff001fef94 = t460;
    *(uint8_t*)0x7fff001fef93 = t461;
    *(uint8_t*)0x7fff001fef92 = t462;
    *(uint8_t*)0x7fff001fef91 = t463;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t464;
    *(uint8_t*)0x7fff001fef9e = t465;
    *(uint8_t*)0x7fff001fef9d = t466;
    *(uint8_t*)0x7fff001fef9c = t467;
    *(uint8_t*)0x7fff001fef9b = t468;
    *(uint8_t*)0x7fff001fef9a = t469;
    *(uint8_t*)0x7fff001fef99 = t470;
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
    *(uint8_t*)0x7fff001fefb7 = t471;
    *(uint8_t*)0x7fff001fefb6 = t472;
    *(uint8_t*)0x7fff001fefb5 = t473;
    *(uint8_t*)0x7fff001fefb4 = t474;
    *(uint8_t*)0x7fff001fefb3 = t475;
    *(uint8_t*)0x7fff001fefb2 = t476;
    *(uint8_t*)0x7fff001fefb1 = t477;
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

    // 0x14049b10d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14173bee2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14173bef3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14127d36e: push rbp
    *(uint8_t*)0x7fff001fee37 = t450;
    *(uint8_t*)0x7fff001fee36 = t451;
    *(uint8_t*)0x7fff001fee35 = t452;
    *(uint8_t*)0x7fff001fee34 = t453;
    *(uint8_t*)0x7fff001fee33 = t454;
    *(uint8_t*)0x7fff001fee32 = t455;
    *(uint8_t*)0x7fff001fee31 = t456;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14127d39f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t478;
    *(uint8_t*)0x7fff001fed6e = t479;
    *(uint8_t*)0x7fff001fed6d = t480;
    *(uint8_t*)0x7fff001fed6c = t481;
    *(uint8_t*)0x7fff001fed6b = t482;
    *(uint8_t*)0x7fff001fed6a = t483;
    *(uint8_t*)0x7fff001fed69 = t484;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x14127d3bd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6630af9d8558020d;

    // 0x14127d3c0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14127d3d0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6630af9d8558020e;

    // 0x14127d3d3: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x92;
    *(uint8_t*)0x7fff001fede6 = 0xfc;
    *(uint8_t*)0x7fff001fede5 = 0xb3;
    *(uint8_t*)0x7fff001fede4 = 0x68;
    *(uint8_t*)0x7fff001fede3 = 0xdb;
    *(uint8_t*)0x7fff001fede2 = 0x11;
    *(uint8_t*)0x7fff001fede1 = 0xae;
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x14127d3da: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2866;

    // 0x14127d3e6: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2879;

    // 0x14127d3f7: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2894;

    // 0x14127d429: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x14127d430: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2951;

    // 0x14127d489: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127d4b5: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x14127d4c6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0xd4;
    *(uint8_t*)0x7fff001fed0a = 0x32;
    *(uint8_t*)0x7fff001fed09 = 0xae;
    *(uint64_t*)0x7fff001fed08 = v3181;

    // 0x14127d4e0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3212;

    // 0x14127d59b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t485;
    *(uint8_t*)0x7fff001fedfe = t486;
    *(uint8_t*)0x7fff001fedfd = t487;
    *(uint8_t*)0x7fff001fedfc = t488;
    *(uint8_t*)0x7fff001fedfb = t489;
    *(uint8_t*)0x7fff001fedfa = t490;
    *(uint8_t*)0x7fff001fedf9 = t491;
    *(uint64_t*)0x7fff001fedf8 = v3358;

    // 0x14127d5db: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v3248;

    // 0x14127d5e5: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x9d;
    *(uint8_t*)0x7fff001fed66 = 0x28;
    *(uint8_t*)0x7fff001fed65 = 0x7b;
    *(uint8_t*)0x7fff001fed64 = 0xb9;
    *(uint8_t*)0x7fff001fed63 = 0x63;
    *(uint8_t*)0x7fff001fed62 = 0x73;
    *(uint8_t*)0x7fff001fed61 = 0x12;
    *(uint64_t*)0x7fff001fed60 = v3523;

    // 0x14127d5f0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t492;
    *(uint8_t*)0x7fff001fed36 = t493;
    *(uint8_t*)0x7fff001fed35 = t494;
    *(uint8_t*)0x7fff001fed34 = t495;
    *(uint8_t*)0x7fff001fed33 = t496;
    *(uint8_t*)0x7fff001fed32 = t497;
    *(uint8_t*)0x7fff001fed31 = t498;
    *(uint64_t*)0x7fff001fed30 = v3536;

    // 0x14127d5fb: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t499;
    *(uint8_t*)0x7fff001fed2e = t500;
    *(uint8_t*)0x7fff001fed2d = t501;
    *(uint8_t*)0x7fff001fed2c = t502;
    *(uint8_t*)0x7fff001fed2b = t503;
    *(uint8_t*)0x7fff001fed2a = t504;
    *(uint8_t*)0x7fff001fed29 = t505;
    *(uint64_t*)0x7fff001fed28 = v3549;

    // 0x14127d606: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3562;

    // 0x14127d614: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t506;
    *(uint8_t*)0x7fff001fed46 = t507;
    *(uint8_t*)0x7fff001fed45 = t508;
    *(uint8_t*)0x7fff001fed44 = t509;
    *(uint8_t*)0x7fff001fed43 = t510;
    *(uint8_t*)0x7fff001fed42 = t511;
    *(uint8_t*)0x7fff001fed41 = t512;
    *(uint64_t*)0x7fff001fed40 = v3575;

    // 0x14127d622: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3588;

    // 0x14127d630: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t513;
    *(uint8_t*)0x7fff001fed26 = t514;
    *(uint8_t*)0x7fff001fed25 = t515;
    *(uint8_t*)0x7fff001fed24 = t516;
    *(uint8_t*)0x7fff001fed23 = t517;
    *(uint8_t*)0x7fff001fed22 = t518;
    *(uint8_t*)0x7fff001fed21 = t519;
    *(uint64_t*)0x7fff001fed20 = v3601;

    // 0x14127d63e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t520;
    *(uint8_t*)0x7fff001fed86 = t521;
    *(uint8_t*)0x7fff001fed85 = t522;
    *(uint8_t*)0x7fff001fed84 = t523;
    *(uint8_t*)0x7fff001fed83 = t524;
    *(uint8_t*)0x7fff001fed82 = t525;
    *(uint8_t*)0x7fff001fed81 = t526;
    *(uint64_t*)0x7fff001fed80 = v3614;

    // 0x14127d64c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t527;
    *(uint8_t*)0x7fff001fed96 = t528;
    *(uint8_t*)0x7fff001fed95 = t529;
    *(uint8_t*)0x7fff001fed94 = t530;
    *(uint8_t*)0x7fff001fed93 = t531;
    *(uint8_t*)0x7fff001fed92 = t532;
    *(uint8_t*)0x7fff001fed91 = t533;
    *(uint64_t*)0x7fff001fed90 = v3627;

    // 0x14127d677: cmp r12, rax
    *(bytes<0>*)<sym> = t534;

    // 0x14127d68a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t535;
    *(uint8_t*)0x7fff001fee06 = t536;
    *(uint8_t*)0x7fff001fee05 = t537;
    *(uint8_t*)0x7fff001fee04 = t538;
    *(uint8_t*)0x7fff001fee03 = t539;
    *(uint8_t*)0x7fff001fee02 = t540;
    *(uint8_t*)0x7fff001fee01 = t541;
    *(uint64_t*)0x7fff001fee00 = v2800;

    // 0x14127d6a9: and edx, r14d
    *(bytes<0>*)<sym> = t542;

    // 0x14127d6dc: mov r11d, r14d
    *(bytes<0>*)<sym> = t543;

    // 0x14127d6df: xor r11d, eax
    *(bytes<0>*)<sym> = t544;

    // 0x14127d72e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t545;
    *(uint8_t*)0x7fff001fee0e = t546;
    *(uint8_t*)0x7fff001fee0d = t547;
    *(uint8_t*)0x7fff001fee0c = t548;
    *(uint8_t*)0x7fff001fee0b = t549;
    *(uint8_t*)0x7fff001fee0a = t550;
    *(uint8_t*)0x7fff001fee09 = t551;
    *(uint64_t*)0x7fff001fee08 = v3737;

    // 0x14127d743: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3922;

    // 0x14127d755: xor r11d, 0x1ea27a69
    *(bytes<0>*)<sym> = t552;

    // 0x14127d764: add esi, 0x31520c90
    *(bytes<0>*)<sym> = t553;

    // 0x14127d76c: lea r10d, [rsi + r14]
    *(bytes<0>*)<sym> = t554;

    // 0x14127d770: and esi, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x14127d773: add esi, esi
    *(bytes<0>*)<sym> = t556;

    // 0x14127d778: sub r10d, esi
    *(bytes<0>*)<sym> = t557;

    // 0x14127d77b: lea esi, [r11 + 0x31520c90]
    *(bytes<0>*)<sym> = t558;

    // 0x14127d78a: and r13d, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x14127d78d: and edi, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x14127d78f: and r15d, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x14127d799: shr esi, 0x15
    *(bytes<0>*)<sym> = t562;

    // 0x14127d7a3: cmp r13d, edi
    *(bytes<0>*)<sym> = t563;

    // 0x14127d7b0: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fed77 = t564;
    *(uint8_t*)0x7fff001fed76 = t565;
    *(uint8_t*)0x7fff001fed75 = t566;
    *(uint8_t*)0x7fff001fed74 = t567;
    *(uint32_t*)0x7fff001fed74 = v4032;

    // 0x14127d7b8: shr esi, 0x14
    *(bytes<0>*)<sym> = t568;

    // 0x14127d7bb: lea r13d, [rax + r12]
    *(bytes<0>*)<sym> = t569;

    // 0x14127d7bf: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t570;
    *(uint8_t*)0x7fff001fed3e = t571;
    *(uint8_t*)0x7fff001fed3d = t572;
    *(uint8_t*)0x7fff001fed3c = t573;
    *(uint8_t*)0x7fff001fed3b = t574;
    *(uint8_t*)0x7fff001fed3a = t575;
    *(uint8_t*)0x7fff001fed39 = t576;
    *(uint64_t*)0x7fff001fed38 = v4122;

    // 0x14127d7c6: lea esi, [rsi + r13*2]
    *(bytes<0>*)<sym> = t577;

    // 0x14127d7cd: and r10d, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x14127d7d0: cmp r15d, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x14127d7d7: cmp r15d, edi
    *(bytes<0>*)<sym> = t580;

    // 0x14127d7de: add eax, r12d
    *(bytes<0>*)<sym> = t581;

    // 0x14127d7e1: sub eax, esi
    *(bytes<0>*)<sym> = t582;

    // 0x14127d7e3: shl eax, 0x15
    *(bytes<0>*)<sym> = t583;

    // 0x14127d7e6: or eax, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x14127d7e9: mov dword ptr [r9 + r8], eax
    *(uint8_t*)0x7fff001fed5b = t585;
    *(uint8_t*)0x7fff001fed5a = t586;
    *(uint8_t*)0x7fff001fed59 = t587;
    *(uint32_t*)0x7fff001fed58 = v4211;

    // 0x14127d81d: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t588;
    *(uint8_t*)0x7fff001fedbe = t589;
    *(uint8_t*)0x7fff001fedbd = t590;
    *(uint8_t*)0x7fff001fedbc = t591;
    *(uint8_t*)0x7fff001fedbb = t592;
    *(uint8_t*)0x7fff001fedba = t593;
    *(uint8_t*)0x7fff001fedb9 = t594;
    *(uint64_t*)0x7fff001fedb8 = v4261;

    // 0x14127d82c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t595;
    *(uint8_t*)0x7fff001fedb6 = t596;
    *(uint8_t*)0x7fff001fedb5 = t597;
    *(uint8_t*)0x7fff001fedb4 = t598;
    *(uint8_t*)0x7fff001fedb3 = t599;
    *(uint8_t*)0x7fff001fedb2 = t600;
    *(uint8_t*)0x7fff001fedb1 = t601;
    *(uint64_t*)0x7fff001fedb0 = v4290;

    // 0x14127d833: mov ebx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x14127d83a: lea esi, [rax + 1]
    *(bytes<0>*)<sym> = t603;

    // 0x14127d843: mov r9d, eax
    *(bytes<0>*)<sym> = t602;

    // 0x14127d84e: mov r12d, eax
    *(bytes<0>*)<sym> = t602;

    // 0x14127d855: mov r10d, r12d
    *(bytes<0>*)<sym> = t604;

    // 0x14127d85c: cmp r8b, r9b
    *(bytes<0>*)<sym> = t605;

    // 0x14127d863: mov r9d, r12d
    *(bytes<0>*)<sym> = t606;

    // 0x14127d86e: cmp r8b, sil
    *(bytes<0>*)<sym> = t607;

    // 0x14127d875: mov r8d, r12d
    *(bytes<0>*)<sym> = t608;

    // 0x14127d886: cmp r9b, r10b
    *(bytes<0>*)<sym> = t609;

    // 0x14127d88b: cmp r9b, r8b
    *(bytes<0>*)<sym> = t610;

    // 0x14127d8cd: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x4f2eef1d18c18de4;

    // 0x14127d8df: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4558;

    // 0x14127d8ed: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4594;

    // 0x14127d97f: cmp r14, rdi
    *(bytes<0>*)<sym> = v4676;

    // 0x14127d986: cmp r10, rdi
    *(bytes<0>*)<sym> = v4727;

    // 0x14127d993: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4825;

    // 0x14127d9fc: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4945;

    // 0x14127da6a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t611;
    *(uint8_t*)0x7fff001fedd6 = t612;
    *(uint8_t*)0x7fff001fedd5 = t613;
    *(uint8_t*)0x7fff001fedd4 = t614;
    *(uint8_t*)0x7fff001fedd3 = t615;
    *(uint8_t*)0x7fff001fedd2 = t616;
    *(uint8_t*)0x7fff001fedd1 = t617;
    *(uint64_t*)0x7fff001fedd0 = v5070;

    // 0x14127da7d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x305748bef2d91a0;

    // 0x14127da86: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5108;

    // 0x14127db05: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t618;
    *(uint8_t*)0x7fff001fedde = t619;
    *(uint8_t*)0x7fff001feddd = t620;
    *(uint8_t*)0x7fff001feddc = t621;
    *(uint8_t*)0x7fff001feddb = t622;
    *(uint8_t*)0x7fff001fedda = t623;
    *(uint8_t*)0x7fff001fedd9 = t624;
    *(uint64_t*)0x7fff001fedd8 = v5238;

    // 0x14127db7b: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127db81: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x51df717f;

    // 0x14127dbb9: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127dbc3: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127dbd0: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x7c6ae67e;

    // 0x14127dbf5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xfe;
    *(uint8_t*)0x7fff001feda6 = 0x35;
    *(uint8_t*)0x7fff001feda5 = 0x73;
    *(uint8_t*)0x7fff001feda4 = 0x3f;
    *(uint8_t*)0x7fff001feda3 = 0x51;
    *(uint8_t*)0x7fff001feda2 = 0xdf;
    *(uint8_t*)0x7fff001feda1 = 0x71;
    *(uint64_t*)0x7fff001feda0 = v5599;

    // 0x14127dd1f: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5922;

    // 0x14127dd37: cmp r9, rcx
    *(bytes<0>*)<sym> = t625;

    // 0x14127dd48: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5967;

    // 0x14127dd57: and ecx, esi
    *(bytes<0>*)<sym> = t626;

    // 0x14127dd59: or ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t627;

    // 0x14127dd7e: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t628;
    *(uint8_t*)0x7fff001fedae = t629;
    *(uint8_t*)0x7fff001fedad = t630;
    *(uint8_t*)0x7fff001fedac = t631;
    *(uint8_t*)0x7fff001fedab = t632;
    *(uint8_t*)0x7fff001fedaa = t633;
    *(uint8_t*)0x7fff001feda9 = t634;
    *(uint64_t*)0x7fff001feda8 = v6024;

    // 0x14127dd88: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t635;
    *(uint8_t*)0x7fff001fee16 = t636;
    *(uint8_t*)0x7fff001fee15 = t637;
    *(uint8_t*)0x7fff001fee14 = t638;
    *(uint8_t*)0x7fff001fee13 = t639;
    *(uint8_t*)0x7fff001fee12 = t640;
    *(uint8_t*)0x7fff001fee11 = t641;
    *(uint64_t*)0x7fff001fee10 = v6000;

    // 0x14127dd99: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t642;
    *(uint8_t*)0x7fff001fedb6 = t643;
    *(uint8_t*)0x7fff001fedb5 = t644;
    *(uint8_t*)0x7fff001fedb4 = t645;
    *(uint8_t*)0x7fff001fedb3 = t646;
    *(uint8_t*)0x7fff001fedb2 = t647;
    *(uint8_t*)0x7fff001fedb1 = t648;
    *(uint64_t*)0x7fff001fedb0 = v6054;

    // 0x14127ddb2: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t649;
    *(uint8_t*)0x7fff001fedbe = t650;
    *(uint8_t*)0x7fff001fedbd = t651;
    *(uint8_t*)0x7fff001fedbc = t652;
    *(uint8_t*)0x7fff001fedbb = t653;
    *(uint8_t*)0x7fff001fedba = t654;
    *(uint8_t*)0x7fff001fedb9 = t655;
    *(uint64_t*)0x7fff001fedb8 = v6085;

    // 0x14127ddbe: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v5667;

    // 0x14127de72: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t656;
    *(uint8_t*)0x7fff001fedce = t657;
    *(uint8_t*)0x7fff001fedcd = t658;
    *(uint8_t*)0x7fff001fedcc = t659;
    *(uint8_t*)0x7fff001fedcb = t660;
    *(uint8_t*)0x7fff001fedca = t661;
    *(uint8_t*)0x7fff001fedc9 = t662;
    *(uint64_t*)0x7fff001fedc8 = v6300;

    // 0x14127deb5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t663;
    *(uint8_t*)0x7fff001fedd6 = t664;
    *(uint8_t*)0x7fff001fedd5 = t665;
    *(uint8_t*)0x7fff001fedd4 = t666;
    *(uint8_t*)0x7fff001fedd3 = t667;
    *(uint8_t*)0x7fff001fedd2 = t668;
    *(uint8_t*)0x7fff001fedd1 = t669;
    *(uint64_t*)0x7fff001fedd0 = v6380;

    // 0x14127def8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t670;
    *(uint8_t*)0x7fff001fedde = t671;
    *(uint8_t*)0x7fff001feddd = t672;
    *(uint8_t*)0x7fff001feddc = t673;
    *(uint8_t*)0x7fff001feddb = t674;
    *(uint8_t*)0x7fff001fedda = t675;
    *(uint8_t*)0x7fff001fedd9 = t676;
    *(uint64_t*)0x7fff001fedd8 = v6460;

    // 0x14127df0e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6490;

    // 0x14127df5a: and ebx, r11d
    *(bytes<0>*)<sym> = t677;

    // 0x14127df60: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t678;
    *(uint8_t*)0x7fff001fee1e = t679;
    *(uint8_t*)0x7fff001fee1d = t680;
    *(uint8_t*)0x7fff001fee1c = t681;
    *(uint8_t*)0x7fff001fee1b = t682;
    *(uint8_t*)0x7fff001fee1a = t683;
    *(uint8_t*)0x7fff001fee19 = t684;
    *(uint64_t*)0x7fff001fee18 = v6590;

    // 0x14127e04f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6876;

    // 0x14127e099: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x64f06a36285e2f17;

    // 0x14127e0ac: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6983;

    // 0x14127e0df: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xb9;
    *(uint8_t*)0x7fff001fedc6 = 0x45;
    *(uint8_t*)0x7fff001fedc5 = 0xe1;
    *(uint8_t*)0x7fff001fedc4 = 0x34;
    *(uint8_t*)0x7fff001fedc3 = 0xac;
    *(uint8_t*)0x7fff001fedc2 = 0x85;
    *(uint8_t*)0x7fff001fedc1 = 0xdb;
    *(uint64_t*)0x7fff001fedc0 = v7054;

    // 0x14127e210: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7406;

    // 0x14127e24b: and r9d, edi
    *(bytes<0>*)<sym> = t685;

    // 0x14127e275: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t686;
    *(uint8_t*)0x7fff001fee26 = t687;
    *(uint8_t*)0x7fff001fee25 = t688;
    *(uint8_t*)0x7fff001fee24 = t689;
    *(uint8_t*)0x7fff001fee23 = t690;
    *(uint8_t*)0x7fff001fee22 = t691;
    *(uint8_t*)0x7fff001fee21 = t692;
    *(uint64_t*)0x7fff001fee20 = v7490;

    // 0x14127e27c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t693;
    *(uint8_t*)0x7fff001fed56 = t694;
    *(uint8_t*)0x7fff001fed55 = t695;
    *(uint8_t*)0x7fff001fed54 = t696;
    *(uint8_t*)0x7fff001fed53 = t697;
    *(uint8_t*)0x7fff001fed52 = t698;
    *(uint8_t*)0x7fff001fed51 = t699;
    *(uint64_t*)0x7fff001fed50 = v7572;

    // 0x14127e367: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t700;
    *(uint8_t*)0x7fff001fed86 = t701;
    *(uint8_t*)0x7fff001fed85 = t702;
    *(uint8_t*)0x7fff001fed84 = t703;
    *(uint8_t*)0x7fff001fed83 = t704;
    *(uint8_t*)0x7fff001fed82 = t705;
    *(uint8_t*)0x7fff001fed81 = t706;
    *(uint64_t*)0x7fff001fed80 = v7877;

    // 0x14127e3cd: cmp r13, rdx
    *(bytes<0>*)<sym> = v7963;

    // 0x14127e3d6: cmp r13, rax
    *(bytes<0>*)<sym> = v7963;

    // 0x14127e427: shl edi, 0x15
    *(bytes<0>*)<sym> = t707;

    // 0x14127e42a: add edi, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t708;

    // 0x14127e497: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fee47 = t709;
    *(uint8_t*)0x7fff001fee46 = t710;
    *(uint8_t*)0x7fff001fee45 = t711;
    *(uint8_t*)0x7fff001fee44 = t712;
    *(uint8_t*)0x7fff001fee43 = t713;
    *(uint8_t*)0x7fff001fee42 = t714;
    *(uint8_t*)0x7fff001fee41 = t715;
    *(uint64_t*)0x7fff001fee40 = v8277;

    // 0x14127e49a: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t716;
    *(uint8_t*)0x7fff001fee4e = t717;
    *(uint8_t*)0x7fff001fee4d = t718;
    *(uint8_t*)0x7fff001fee4c = t719;
    *(uint8_t*)0x7fff001fee4b = t720;
    *(uint8_t*)0x7fff001fee4a = t721;
    *(uint8_t*)0x7fff001fee49 = t722;
    *(uint64_t*)0x7fff001fee48 = v7773;

    // 0x14127e4a5: mov qword ptr [rsi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t723;
    *(uint8_t*)0x7fff001fee76 = t724;
    *(uint8_t*)0x7fff001fee75 = t725;
    *(uint8_t*)0x7fff001fee74 = t726;
    *(uint8_t*)0x7fff001fee73 = t727;
    *(uint8_t*)0x7fff001fee72 = t728;
    *(uint8_t*)0x7fff001fee71 = t729;
    *(uint64_t*)0x7fff001fee70 = v8301;

    // 0x14127e4a9: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t730;
    *(uint8_t*)0x7fff001fef2e = t731;
    *(uint8_t*)0x7fff001fef2d = t732;
    *(uint8_t*)0x7fff001fef2c = t733;
    *(uint8_t*)0x7fff001fef2b = t734;
    *(uint8_t*)0x7fff001fef2a = t735;
    *(uint8_t*)0x7fff001fef29 = t736;
    *(uint64_t*)0x7fff001fef28 = v8095;

    // 0x14127e4b0: mov qword ptr [rsi + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t737;
    *(uint8_t*)0x7fff001fef36 = t738;
    *(uint8_t*)0x7fff001fef35 = t739;
    *(uint8_t*)0x7fff001fef34 = t740;
    *(uint8_t*)0x7fff001fef33 = t741;
    *(uint8_t*)0x7fff001fef32 = t742;
    *(uint8_t*)0x7fff001fef31 = t743;
    *(uint64_t*)0x7fff001fef30 = v8238;

    // 0x14127e4c1: movzx eax, al
    *(bytes<0>*)<sym> = t744;
    *(bytes<0>*)<sym> = t745;

    // 0x14127e4dc: mov qword ptr [rsi + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t746;
    *(uint8_t*)0x7fff001fef9e = t747;
    *(uint8_t*)0x7fff001fef9d = t748;
    *(uint8_t*)0x7fff001fef9c = t749;
    *(uint8_t*)0x7fff001fef9b = t750;
    *(uint8_t*)0x7fff001fef9a = t751;
    *(uint8_t*)0x7fff001fef99 = t752;
    *(uint64_t*)0x7fff001fef98 = v8381;

    // 0x14127e51a: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t753;
    *(uint8_t*)0x7fff001fefb6 = t754;
    *(uint8_t*)0x7fff001fefb5 = t755;
    *(uint8_t*)0x7fff001fefb4 = t756;
    *(uint8_t*)0x7fff001fefb3 = t757;
    *(uint8_t*)0x7fff001fefb2 = t758;
    *(uint8_t*)0x7fff001fefb1 = t759;
    *(uint64_t*)0x7fff001fefb0 = v8450;

    // 0x14127e571: mov qword ptr [rsi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x37;
    *(uint8_t*)0x7fff001fefde = 0x8e;
    *(uint8_t*)0x7fff001fefdd = 0x1f;
    *(uint8_t*)0x7fff001fefdc = 0xac;
    *(uint8_t*)0x7fff001fefdb = 0xf9;
    *(uint8_t*)0x7fff001fefda = 0x2d;
    *(uint8_t*)0x7fff001fefd9 = 0xbb;
    *(uint64_t*)0x7fff001fefd8 = v8525;

    // 0x1403e03e9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x3;
    *(uint64_t*)0x7fff001fee38 = 0x1403e03ee;

    // 0x1403e03f6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x3;
    *(uint64_t*)0x7fff001feff8 = 0x1403e03fa;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t760;
    *(uint8_t*)0xfe35733f51df717f = t760;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t761;
    *(uint8_t*)0xfe35733f51df717f = t761;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t762;
    *(uint8_t*)0xfe35733f51df717f = t762;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t763;
    *(uint8_t*)0xfe35733f51df717f = t763;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t764;
    *(uint8_t*)0xfe35733f51df717f = t764;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t765;
    *(uint8_t*)0xfe35733f51df717f = t765;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t766;
    *(uint8_t*)0xfe35733f51df717f = t766;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t767;
    *(uint8_t*)0xfe35733f51df717f = t767;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t768;
    *(uint8_t*)0xfe35733f51df717f = t768;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t769;
    *(uint8_t*)0xfe35733f51df717f = t769;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t770;
    *(uint8_t*)0xfe35733f51df717f = t770;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t771;
    *(uint8_t*)0xfe35733f51df717f = t771;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t772;
    *(uint8_t*)0xfe35733f51df717f = t772;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t773;
    *(uint8_t*)0xfe35733f51df717f = t773;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t774;
    *(uint8_t*)0xfe35733f51df717f = t774;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t775;
    *(uint8_t*)0xfe35733f51df717f = t775;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t776;
    *(uint8_t*)0xfe35733f51df717f = t776;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t777;
    *(uint8_t*)0xfe35733f51df717f = t777;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t778;
    *(uint8_t*)0xfe35733f51df717f = t778;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t779;
    *(uint8_t*)0xfe35733f51df717f = t779;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t780;
    *(uint8_t*)0xfe35733f51df717f = t780;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t781;
    *(uint8_t*)0xfe35733f51df717f = t781;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t782;
    *(uint8_t*)0xfe35733f51df717f = t782;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t783;
    *(uint8_t*)0xfe35733f51df717f = t783;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t784;
    *(uint8_t*)0xfe35733f51df717f = t784;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t785;
    *(uint8_t*)0xfe35733f51df717f = t785;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t786;
    *(uint8_t*)0xfe35733f51df717f = t786;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t787;
    *(uint8_t*)0xfe35733f51df717f = t787;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t788;
    *(uint8_t*)0xfe35733f51df717f = t788;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t789;
    *(uint8_t*)0xfe35733f51df717f = t789;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t790;
    *(uint8_t*)0xfe35733f51df717f = t790;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t791;
    *(uint8_t*)0xfe35733f51df717f = t791;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t792;
    *(uint8_t*)0xfe35733f51df717f = t792;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t793;
    *(uint8_t*)0xfe35733f51df717f = t793;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t794;
    *(uint8_t*)0xfe35733f51df717f = t794;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t795;
    *(uint8_t*)0xfe35733f51df717f = t795;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t796;
    *(uint8_t*)0xfe35733f51df717f = t796;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t797;
    *(uint8_t*)0xfe35733f51df717f = t797;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t798;
    *(uint8_t*)0xfe35733f51df717f = t798;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t799;
    *(uint8_t*)0xfe35733f51df717f = t799;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t800;
    *(uint8_t*)0xfe35733f51df717f = t800;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t801;
    *(uint8_t*)0xfe35733f51df717f = t801;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t802;
    *(uint8_t*)0xfe35733f51df717f = t802;
```
