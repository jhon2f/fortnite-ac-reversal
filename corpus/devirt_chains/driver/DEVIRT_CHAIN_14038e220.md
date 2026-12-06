# Devirtualized pseudocode — chain driver_14038e220

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038e220` |
| seed | `0xec004ada69f861dc` |
| insns_emulated | `4004` |
| expected_insns | `1213` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa1e0b37f7ecf12d8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1321 |
| raw mem_writes | 7351 |
| stmts after lifting | 3920 |
| constant-only writes before fold | 2203 |
| constant-only writes after fold  | 2203 |
| byte-stores coalesced | 267 |
| stmts killed by DCE | 1547 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0xcb96aa7e29d74bdc
   rcx = 0x10
   rdx = 0x7fff001fef40
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feef8
   rip = 0xa1e0b37f7ecf12da
```

## CSE common sub-expressions

```
    t1 = (v3735 ^ v3733)
    t2 = (v3737 * v3733)
    t3 = (v3748 >> 0x3c)
    t4 = (v3757 >> 0x20)
    t5 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
    t6 = (v3766 ^ v3744)
    t7 = (v3782 ^ v3780)
    t8 = (v3784 * v3780)
    t9 = (v3795 >> 0x3c)
   t10 = (v3804 >> 0x20)
   t11 = (v3806 >> (zext<64>(extract<7:0>(v3797)) & 0x3f))
   t12 = (v3773 * v3733)
   t13 = (v3813 ^ v3791)
   t14 = (v3824 * v3780)
   t15 = (v3820 ^ v3831)
   t16 = (v3842 ^ v3835)
   t17 = concat(0x0, ((v3856 == 0) ? 0x1 : 0x0))
   t18 = (v3884 ^ v3882)
   t19 = (v3886 * v3882)
   t20 = (v3897 >> 0x3c)
   t21 = (v3906 >> 0x20)
   t22 = (v3908 >> (zext<64>(extract<7:0>(v3899)) & 0x3f))
   t23 = (v3915 ^ v3893)
   t24 = (v3922 * v3882)
   t25 = (v3929 ^ v3831)
   t26 = (v3940 ^ v3933)
   t27 = concat(0x0, ((v3954 == 0) ? 0x1 : 0x0))
   t28 = (v3982 ^ v3980)
   t29 = (v3984 * v3980)
   t30 = (v3995 >> 0x3c)
   t31 = (v4004 >> 0x20)
   t32 = (v4006 >> (zext<64>(extract<7:0>(v3997)) & 0x3f))
   t33 = (v4013 ^ v3991)
   t34 = (v4020 * v3980)
   t35 = (v4027 ^ v3831)
   t36 = (v4038 ^ v4031)
   t37 = concat(0x0, ((v4052 == 0) ? 0x1 : 0x0))
   t38 = (v4080 ^ v4078)
   t39 = (v4082 * v4078)
   t40 = (v4093 >> 0x3c)
   t41 = (v4102 >> 0x20)
   t42 = (v4104 >> (zext<64>(extract<7:0>(v4095)) & 0x3f))
   t43 = (v4120 ^ v4118)
   t44 = (v4122 * v4118)
   t45 = (v4133 >> 0x3c)
   t46 = (v4142 >> 0x20)
   t47 = (v4144 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
   t48 = (v4111 ^ v4089)
   t49 = (v4158 * v4078)
   t50 = (v4151 ^ v4129)
   t51 = (v4169 * v4118)
   t52 = (v4176 ^ v4165)
   t53 = (v4187 ^ v4180)
   t54 = (v4198 ^ v4196)
   t55 = (v4200 * v4196)
   t56 = (v4211 >> 0x3c)
   t57 = (v4220 >> 0x20)
   t58 = (v4222 >> (zext<64>(extract<7:0>(v4213)) & 0x3f))
   t59 = (v4229 ^ v4207)
   t60 = (v4236 * v4196)
   t61 = (v4243 ^ v4165)
   t62 = (v4265 ^ v4247)
   t63 = (v4276 ^ v4274)
   t64 = (v4289 * v4274)
   t65 = (v4300 >> 0x3c)
   t66 = (v4309 >> 0x20)
   t67 = (v4311 >> (zext<64>(extract<7:0>(v4302)) & 0x3f))
   t68 = (v4267 | v4189)
   t69 = (v4318 ^ v4296)
   t70 = (v4332 * v4274)
   t71 = (v4339 ^ v4165)
   t72 = (v4350 ^ v4343)
   t73 = (v4352 | v4325)
   t74 = concat(0x0, ((v4430 == 1) ? 0x1 : 0x0))
   t75 = (v4434 | v3967)
   t76 = (v4443 | v4436)
   t77 = (v4445 | v4503)
   t78 = (v4542 * v4535)
   t79 = (v4548 + v4544)
   t80 = zext<?>(v4666)
   t81 = (v5481 | v3851)
   t82 = (v5483 | v4047)
   t83 = concat(0x0, ((v5542 == 1) ? 0x1 : 0x0))
   t84 = (v5570 ^ v5566)
   t85 = (v5572 * v5566)
   t86 = (v5583 >> 0x3c)
   t87 = (v5592 >> 0x20)
   t88 = (v5594 >> (zext<64>(extract<7:0>(v5585)) & 0x3f))
   t89 = (v5601 ^ v5579)
   t90 = (v5608 * v5566)
   t91 = (v5615 ^ v3831)
   t92 = (v5655 + v5647)
   t93 = (v5872 ^ v5868)
   t94 = (v5874 * v5868)
   t95 = (v5885 >> 0x3c)
   t96 = (v5894 >> 0x20)
   t97 = (v5896 >> (zext<64>(extract<7:0>(v5887)) & 0x3f))
   t98 = (v5903 ^ v5881)
   t99 = (v5920 * v5868)
  t100 = (v5927 ^ v4165)
  t101 = (v5976 + v5968)
  t102 = zext<?>(v6049)
  t103 = zext<?>(v6052)
  t104 = zext<?>(v6071)
  t105 = zext<?>(v6074)
  t106 = zext<?>(v6082)
  t107 = zext<?>(v6091)
  t108 = zext<?>(v6100)
  t109 = zext<?>(v6108)
  t110 = zext<?>(v6117)
  t111 = zext<?>(v6120)
  t112 = zext<?>(v6131)
  t113 = (v6139 >> 0x1b)
  t114 = zext<?>(v6148)
  t115 = zext<?>(v6164)
  t116 = (v6183 >> 0x1a)
  t117 = zext<?>(v6205)
  t118 = zext<?>(v6208)
  t119 = concat(0x0, (((~(v6225) & ~(v6229)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v6241)
  t121 = zext<?>(v6244)
  t122 = zext<?>(v6255)
  t123 = zext<?>(v6264)
  t124 = (v6265 << 0x1b)
  t125 = (v6132 | v6275)
  t126 = zext<?>(v6289)
  t127 = (v6297 >> 0x36)
  t128 = (v6319 >> 0x35)
  t129 = zext<?>(v6339)
  t130 = zext<?>(v6347)
  t131 = concat(0x0, (((~(v6364) & ~(v6368)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v6372)
  t133 = zext<?>(v6380)
  t134 = concat(0x0, ((v6401 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6405)
  t136 = zext<?>(v6413)
  t137 = zext<?>(v6421)
  t138 = zext<?>(v6438)
  t139 = concat(extract<63:16>(v6439), (extract<15:0>(v6306) + zext<?>(v6432)))
  t140 = zext<?>(v6449)
  t141 = zext<?>(v6458)
  t142 = (v6459 << 0x36)
  t143 = (v6478 ^ v6474)
  t144 = (v6480 * v6474)
  t145 = (v6491 >> 0x3c)
  t146 = (v6500 >> 0x20)
  t147 = (v6502 >> (zext<64>(extract<7:0>(v6493)) & 0x3f))
  t148 = (v6282 & v6516)
  t149 = (v6518 | v6467)
  t150 = (v6509 ^ v6487)
  t151 = (v6534 * v6474)
  t152 = (v6547 ^ v6545)
  t153 = (v6549 * v6545)
  t154 = (v6560 >> 0x3c)
  t155 = (v6569 >> 0x20)
  t156 = (v6571 >> (zext<64>(extract<7:0>(v6562)) & 0x3f))
  t157 = (v6578 ^ v6556)
  t158 = (v6585 * v6545)
  t159 = (v6592 ^ v6541)
  t160 = (v6605 ^ v6603)
  t161 = (v6607 * v6603)
  t162 = (v6618 >> 0x3c)
  t163 = (v6627 >> 0x20)
  t164 = (v6629 >> (zext<64>(extract<7:0>(v6620)) & 0x3f))
  t165 = (v6643 ^ v6596)
  t166 = (v6636 ^ v6614)
  t167 = (v6652 * v6603)
  t168 = (v6659 ^ v6541)
  t169 = (v6672 ^ v6670)
  t170 = (v6674 * v6670)
  t171 = (v6685 >> 0x3c)
  t172 = (v6694 >> 0x20)
  t173 = (v6698 >> (zext<64>(extract<7:0>(v6687)) & 0x3f))
  t174 = (v6712 ^ v6663)
  t175 = (v6714 | v6645)
  t176 = (v6705 ^ v6696)
  t177 = (v6728 * v6670)
  t178 = (v6735 ^ v6541)
  t179 = (v6746 ^ v6739)
  t180 = (v6768 - v6770)
  t181 = (v6805 * v6755)
  t182 = (v6807 - v6797)
  t183 = (v4729 - v6797)
  t184 = (v6748 | v6721)
  t185 = concat(0x0, ((v6871 == 1) ? 0x1 : 0x0))
  t186 = (v6877 & 0xffffffffffffff00)
  t187 = (v6879 - v6849)
  t188 = (v6886 + v6873)
  t189 = (v6921 * v6875)
  t190 = (v6923 - v6849)
  t191 = (v6875 - v6849)
  t192 = (v7136 & v4614)
  t193 = (v7186 - v7138)
  t194 = (v7195 - v7211)
  t195 = (v7233 - v7211)
  t196 = (v7256 + v7248)
  t197 = zext<?>(v7295)
  t198 = zext<?>(v7298)
  t199 = zext<?>(v7306)
  t200 = zext<?>(v7315)
  t201 = zext<?>(v7320)
  t202 = zext<?>(v7328)
  t203 = zext<?>(v7337)
  t204 = zext<?>(v7340)
  t205 = zext<?>(v7349)
  t206 = (v6185 >> 0x1f)
  t207 = (v7364 >> 0x1e)
  t208 = zext<?>(v7373)
  t209 = concat(0x0, ((v7390 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((~(v7407) & ~(v7411)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v7415)
  t212 = zext<?>(v7426)
  t213 = zext<?>(v7431)
  t214 = zext<?>(v7439)
  t215 = zext<?>(v7448)
  t216 = zext<?>(v7457)
  t217 = (v7449 << 0x1f)
  t218 = (v7350 | v7465)
  t219 = (v7479 >> 0x3e)
  t220 = (v7293 >> 0x3d)
  t221 = concat(extract<63:8>(v7488), (extract<7:0>(v7488) & 0x2))
  t222 = concat(extract<63:8>(v7416), ((v7507 == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, (((v7390 == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0)))
  t224 = concat(extract<63:8>(v7416), ((v7520 == 1) ? 0x1 : 0x0))
  t225 = concat(extract<63:8>(v7416), (((v7520 == 1) ? 0x1 : 0x0) | (((v7390 == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0))))
  t226 = zext<?>(v7535)
  t227 = zext<?>(v7543)
  t228 = concat(0x0, ((v7557 == 1) ? 0x1 : 0x0))
  t229 = concat(0x0, ((((~(v7407) & ~(v7411)) == 1) ? 0x1 : 0x0) & ((v7557 == 1) ? 0x1 : 0x0)))
  t230 = concat(0x0, (((~(v7570) & ~(v7574)) == 1) ? 0x1 : 0x0))
  t231 = concat(0x0, ((((~(v7570) & ~(v7574)) == 1) ? 0x1 : 0x0) | ((((~(v7407) & ~(v7411)) == 1) ? 0x1 : 0x0) & ((v7557 == 1) ? 0x1 : 0x0))))
  t232 = concat(0x0, (((((~(v7570) & ~(v7574)) == 1) ? 0x1 : 0x0) | ((((~(v7407) & ~(v7411)) == 1) ? 0x1 : 0x0) & ((v7557 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7488) & 0x2)))
  t233 = concat(extract<63:8>(v7416), ((((v7520 == 1) ? 0x1 : 0x0) | (((v7390 == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7481)))
  t234 = (v7600 & v7472)
  t235 = concat(extract<63:8>(v7416), (((((v7520 == 1) ? 0x1 : 0x0) | (((v7390 == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7481)) - (((((~(v7570) & ~(v7574)) == 1) ? 0x1 : 0x0) | ((((~(v7407) & ~(v7411)) == 1) ? 0x1 : 0x0) & ((v7557 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7488) & 0x2))))
  t236 = concat(extract<63:8>(v7416), ((((((v7520 == 1) ? 0x1 : 0x0) | (((v7390 == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7481)) - (((((~(v7570) & ~(v7574)) == 1) ? 0x1 : 0x0) | ((((~(v7407) & ~(v7411)) == 1) ? 0x1 : 0x0) & ((v7557 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7488) & 0x2))) + 0x1))
  t237 = zext<?>(v7625)
  t238 = (v7626 << 0x3e)
  t239 = (v7602 - v7211)
  t240 = (v7643 + v7628)
  t241 = (v7659 - v7211)
  t242 = (v7733 - v7147)
  t243 = (v7743 + v7735)
  t244 = concat(0x0, (((v4052 == 0) ? 0x1 : 0x0) | v3977))
  t245 = concat(0x0, (((v3856 == 0) ? 0x1 : 0x0) | 0x1))
  t246 = concat(0x0, ((((v3856 == 0) ? 0x1 : 0x0) | 0x1) | (((v4052 == 0) ? 0x1 : 0x0) | v3977)))
  t247 = concat(0x0, (((((v3856 == 0) ? 0x1 : 0x0) | 0x1) | (((v4052 == 0) ? 0x1 : 0x0) | v3977)) & 0x81))
  t248 = zext<?>(v7828)
  t249 = (v7831 * v7745)
  t250 = (v7838 + v7167)
  t251 = zext<?>(v7854)
  t252 = zext<?>(v7857)
  t253 = zext<?>(v7865)
  t254 = zext<?>(v7874)
  t255 = zext<?>(v7885)
  t256 = zext<?>(v7893)
  t257 = zext<?>(v7902)
  t258 = zext<?>(v7905)
  t259 = zext<?>(v7914)
  t260 = zext<?>(v7926)
  t261 = concat(0x0, (((~(v7943) & ~(v7947)) == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v7961)
  t263 = zext<?>(v7972)
  t264 = zext<?>(v7983)
  t265 = (v7984 << 0x1b)
  t266 = (v7915 | v7994)
  t267 = zext<?>(v8008)
  t268 = zext<?>(v8016)
  t269 = zext<?>(v8026)
  t270 = zext<?>(v8041)
  t271 = concat(0x0, ((v8047 == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v8051)
  t273 = concat(0x0, (((~(v8068) & ~(v8072)) == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v8076)
  t275 = zext<?>(v8084)
  t276 = concat(extract<63:16>(v8139), (extract<15:0>(v8139) + zext<?>(v8094)))
  t277 = zext<?>(v8160)
  t278 = (v8001 & v8169)
  t279 = zext<?>(v8178)
  t280 = (v8179 << 0x36)
  t281 = (v8171 | v8187)
  t282 = (v8231 - v8194)
  t283 = (v8241 + v8194)
  t284 = (v8273 - v8266)
  t285 = (v8283 + v8275)
  t286 = (v8299 + v8293)
  t287 = (v8326 * v6532)
  t288 = (v8443 - v5336)
  t289 = (v8453 + v8445)
  t290 = (v8328 - v6849)
  t291 = zext<?>(v9950)
  t292 = zext<?>(v10027)
  t293 = zext<?>(v10104)
  t294 = zext<?>(v10257)
  t295 = zext<?>(v10486)
  t296 = zext<?>(v10525)
  t297 = zext<?>(v10602)
  t298 = zext<?>(v10717)
  t299 = zext<?>(v10756)
  t300 = (v11080 ^ v10928)
  t301 = (v11301 * v11299)
  t302 = (v11307 >> 0x20)
  t303 = (v11316 >> 0x3c)
  t304 = (v11309 >> (zext<64>(extract<7:0>(v11318)) & 0x3f))
  t305 = (v11325 ^ v11303)
  t306 = (v11332 * v11299)
  t307 = (v11339 ^ v11175)
  t308 = (v11395 * v11343)
  t309 = (v11401 ^ v11291)
  t310 = (v11403 ^ v11397)
  t311 = (v11437 * v11343)
  t312 = (v11443 - v11439)
  t313 = extract<63:56>(v2048)
  t314 = extract<55:48>(v2048)
  t315 = extract<47:40>(v2048)
  t316 = extract<39:32>(v2048)
  t317 = extract<31:24>(v2048)
  t318 = extract<23:16>(v2048)
  t319 = extract<15:8>(v2048)
  t320 = extract<63:56>(v2050)
  t321 = extract<55:48>(v2050)
  t322 = extract<47:40>(v2050)
  t323 = extract<39:32>(v2050)
  t324 = extract<31:24>(v2050)
  t325 = extract<23:16>(v2050)
  t326 = extract<15:8>(v2050)
  t327 = extract<63:56>(v2054)
  t328 = extract<55:48>(v2054)
  t329 = extract<47:40>(v2054)
  t330 = extract<39:32>(v2054)
  t331 = extract<31:24>(v2054)
  t332 = extract<23:16>(v2054)
  t333 = extract<15:8>(v2054)
  t334 = extract<63:56>(v2058)
  t335 = extract<55:48>(v2058)
  t336 = extract<47:40>(v2058)
  t337 = extract<39:32>(v2058)
  t338 = extract<31:24>(v2058)
  t339 = extract<23:16>(v2058)
  t340 = extract<15:8>(v2058)
  t341 = extract<63:56>(v2056)
  t342 = extract<55:48>(v2056)
  t343 = extract<47:40>(v2056)
  t344 = extract<39:32>(v2056)
  t345 = extract<31:24>(v2056)
  t346 = extract<23:16>(v2056)
  t347 = extract<15:8>(v2056)
  t348 = extract<63:56>(v2051)
  t349 = extract<55:48>(v2051)
  t350 = extract<47:40>(v2051)
  t351 = extract<39:32>(v2051)
  t352 = extract<31:24>(v2051)
  t353 = extract<23:16>(v2051)
  t354 = extract<15:8>(v2051)
  t355 = extract<63:56>(v2053)
  t356 = extract<55:48>(v2053)
  t357 = extract<47:40>(v2053)
  t358 = extract<39:32>(v2053)
  t359 = extract<31:24>(v2053)
  t360 = extract<23:16>(v2053)
  t361 = extract<15:8>(v2053)
  t362 = extract<63:56>(v2055)
  t363 = extract<55:48>(v2055)
  t364 = extract<47:40>(v2055)
  t365 = extract<39:32>(v2055)
  t366 = extract<31:24>(v2055)
  t367 = extract<23:16>(v2055)
  t368 = extract<15:8>(v2055)
  t369 = extract<63:56>(v2057)
  t370 = extract<55:48>(v2057)
  t371 = extract<47:40>(v2057)
  t372 = extract<39:32>(v2057)
  t373 = extract<31:24>(v2057)
  t374 = extract<23:16>(v2057)
  t375 = extract<15:8>(v2057)
  t376 = extract<63:56>(v2403)
  t377 = extract<55:48>(v2403)
  t378 = extract<47:40>(v2403)
  t379 = extract<39:32>(v2403)
  t380 = extract<31:24>(v2403)
  t381 = extract<23:16>(v2403)
  t382 = extract<15:8>(v2403)
  t383 = extract<63:56>(v2059)
  t384 = extract<55:48>(v2059)
  t385 = extract<47:40>(v2059)
  t386 = extract<39:32>(v2059)
  t387 = extract<31:24>(v2059)
  t388 = extract<23:16>(v2059)
  t389 = extract<15:8>(v2059)
  t390 = extract<63:56>(v2049)
  t391 = extract<55:48>(v2049)
  t392 = extract<47:40>(v2049)
  t393 = extract<39:32>(v2049)
  t394 = extract<31:24>(v2049)
  t395 = extract<23:16>(v2049)
  t396 = extract<15:8>(v2049)
  t397 = extract<63:56>(v3851)
  t398 = extract<55:48>(v3851)
  t399 = extract<47:40>(v3851)
  t400 = extract<39:32>(v3851)
  t401 = extract<31:24>(v3851)
  t402 = extract<23:16>(v3851)
  t403 = extract<15:8>(v3851)
  t404 = extract<63:56>(v3949)
  t405 = extract<55:48>(v3949)
  t406 = extract<47:40>(v3949)
  t407 = extract<39:32>(v3949)
  t408 = extract<31:24>(v3949)
  t409 = extract<23:16>(v3949)
  t410 = extract<15:8>(v3949)
  t411 = extract<63:56>(v4047)
  t412 = extract<55:48>(v4047)
  t413 = extract<47:40>(v4047)
  t414 = extract<39:32>(v4047)
  t415 = extract<31:24>(v4047)
  t416 = extract<23:16>(v4047)
  t417 = extract<15:8>(v4047)
  t418 = extract<63:56>(v4165)
  t419 = extract<55:48>(v4165)
  t420 = extract<47:40>(v4165)
  t421 = extract<39:32>(v4165)
  t422 = extract<31:24>(v4165)
  t423 = extract<23:16>(v4165)
  t424 = extract<15:8>(v4165)
  t425 = extract<63:56>(v3731)
  t426 = extract<55:48>(v3731)
  t427 = extract<47:40>(v3731)
  t428 = extract<39:32>(v3731)
  t429 = extract<31:24>(v3731)
  t430 = extract<23:16>(v3731)
  t431 = extract<15:8>(v3731)
  t432 = extract<63:56>(v4588)
  t433 = extract<55:48>(v4588)
  t434 = extract<47:40>(v4588)
  t435 = extract<39:32>(v4588)
  t436 = extract<31:24>(v4588)
  t437 = extract<23:16>(v4588)
  t438 = extract<15:8>(v4588)
  t439 = extract<63:56>(v4601)
  t440 = extract<55:48>(v4601)
  t441 = extract<47:40>(v4601)
  t442 = extract<39:32>(v4601)
  t443 = extract<31:24>(v4601)
  t444 = extract<23:16>(v4601)
  t445 = extract<15:8>(v4601)
  t446 = extract<63:56>(v4614)
  t447 = extract<55:48>(v4614)
  t448 = extract<47:40>(v4614)
  t449 = extract<39:32>(v4614)
  t450 = extract<31:24>(v4614)
  t451 = extract<23:16>(v4614)
  t452 = extract<15:8>(v4614)
  t453 = extract<63:56>(v4640)
  t454 = extract<55:48>(v4640)
  t455 = extract<47:40>(v4640)
  t456 = extract<39:32>(v4640)
  t457 = extract<31:24>(v4640)
  t458 = extract<23:16>(v4640)
  t459 = extract<15:8>(v4640)
  t460 = extract<63:56>(v4653)
  t461 = extract<55:48>(v4653)
  t462 = extract<47:40>(v4653)
  t463 = extract<39:32>(v4653)
  t464 = extract<31:24>(v4653)
  t465 = extract<23:16>(v4653)
  t466 = extract<15:8>(v4653)
  t467 = extract<31:0>(v2059)
  t468 = extract<63:56>(v4667)
  t469 = extract<55:48>(v4667)
  t470 = extract<47:40>(v4667)
  t471 = extract<39:32>(v4667)
  t472 = extract<63:56>(v4680)
  t473 = extract<55:48>(v4680)
  t474 = extract<47:40>(v4680)
  t475 = extract<39:32>(v4680)
  t476 = extract<31:24>(v4680)
  t477 = extract<23:16>(v4680)
  t478 = extract<15:8>(v4680)
  t479 = extract<63:56>(v5619)
  t480 = extract<55:48>(v5619)
  t481 = extract<47:40>(v5619)
  t482 = extract<39:32>(v5619)
  t483 = extract<31:24>(v5619)
  t484 = extract<23:16>(v5619)
  t485 = extract<15:8>(v5619)
  t486 = extract<31:0>(v6047)
  t487 = (v6049 & 0x7ffffff)
  t488 = extract<31:24>(v6052)
  t489 = extract<23:16>(v6052)
  t490 = extract<15:8>(v6052)
  t491 = (v6071 & 0x2799a1b)
  t492 = (v6074 + v6074)
  t493 = (0x2799a1b + extract<31:0>(v6047))
  t494 = (v6091 & 0x7ffffff)
  t495 = -(v6082)
  t496 = extract<31:0>((v6047 + v6109))
  t497 = (v6117 + 0x2799a1b)
  t498 = (v6120 & 0x7ffffff)
  t499 = extract<31:0>(v6141)
  t500 = extract<63:56>(v6141)
  t501 = extract<55:48>(v6141)
  t502 = extract<47:40>(v6141)
  t503 = extract<39:32>(v6141)
  t504 = extract<31:24>(v6141)
  t505 = extract<23:16>(v6141)
  t506 = extract<15:8>(v6141)
  t507 = (v6148 & 0x7ffffff)
  t508 = extract<31:24>(v6164)
  t509 = extract<23:16>(v6164)
  t510 = extract<15:8>(v6164)
  t511 = extract<7:0>(v6164)
  t512 = extract<63:56>(v6187)
  t513 = extract<55:48>(v6187)
  t514 = extract<47:40>(v6187)
  t515 = extract<39:32>(v6187)
  t516 = extract<31:24>(v6187)
  t517 = extract<23:16>(v6187)
  t518 = extract<15:8>(v6187)
  t519 = extract<31:0>(v6187)
  t520 = (v6205 & 0x6460f4c)
  t521 = (v6131 - v6100)
  t522 = (v6100 - v6052)
  t523 = extract<31:0>(v6151)
  t524 = ((v6241 + 0x72307a6) + zext<?>(v6235))
  t525 = (v6244 - v6208)
  t526 = (v6255 - extract<31:0>(v6231))
  t527 = (v6264 & 0x7ffffff)
  t528 = extract<63:56>(v6299)
  t529 = extract<55:48>(v6299)
  t530 = extract<47:40>(v6299)
  t531 = extract<39:32>(v6299)
  t532 = extract<31:24>(v6299)
  t533 = extract<23:16>(v6299)
  t534 = extract<15:8>(v6299)
  t535 = extract<63:56>(v6321)
  t536 = extract<55:48>(v6321)
  t537 = extract<47:40>(v6321)
  t538 = extract<39:32>(v6321)
  t539 = extract<31:24>(v6321)
  t540 = extract<23:16>(v6321)
  t541 = extract<15:8>(v6321)
  t542 = (extract<31:0>(v6321) & 0x3dd)
  t543 = (v6244 & 0x7ffffff)
  t544 = (v6289 - v6347)
  t545 = (v6208 | extract<31:0>(v6231))
  t546 = -(v6372)
  t547 = (v6380 & 0x7ffffff)
  t548 = (extract<31:0>(v6403) & extract<31:0>(v6231))
  t549 = (v6405 | extract<31:0>(v6370))
  t550 = (v6413 + v6339)
  t551 = (v6347 - v6164)
  t552 = extract<31:0>(v6306)
  t553 = (extract<31:0>(v6441) - v6421)
  t554 = (v6449 + 0x3ee)
  t555 = extract<63:56>(v6532)
  t556 = extract<55:48>(v6532)
  t557 = extract<47:40>(v6532)
  t558 = extract<39:32>(v6532)
  t559 = extract<31:24>(v6532)
  t560 = extract<23:16>(v6532)
  t561 = extract<15:8>(v6532)
  t562 = extract<63:56>(v6849)
  t563 = extract<55:48>(v6849)
  t564 = extract<47:40>(v6849)
  t565 = extract<39:32>(v6849)
  t566 = extract<31:24>(v6849)
  t567 = extract<23:16>(v6849)
  t568 = extract<15:8>(v6849)
  t569 = extract<63:56>(v7037)
  t570 = extract<55:48>(v7037)
  t571 = extract<47:40>(v7037)
  t572 = extract<39:32>(v7037)
  t573 = extract<31:24>(v7037)
  t574 = extract<23:16>(v7037)
  t575 = extract<15:8>(v7037)
  t576 = extract<63:56>(v7272)
  t577 = extract<55:48>(v7272)
  t578 = extract<47:40>(v7272)
  t579 = extract<39:32>(v7272)
  t580 = extract<31:24>(v7272)
  t581 = extract<23:16>(v7272)
  t582 = extract<15:8>(v7272)
  t583 = extract<31:0>(v7293)
  t584 = (v7295 & 0x1aacb3b2)
  t585 = (v7298 + v7298)
  t586 = extract<31:0>((v6185 + v7291))
  t587 = (v7315 & 0x7fffffff)
  t588 = -(v7306)
  t589 = extract<31:0>((v6185 + v7329))
  t590 = (v7337 + 0x1aacb3b2)
  t591 = (v7340 & 0x7fffffff)
  t592 = (extract<31:0>(v7366) & 0x3b88f4e4)
  t593 = (v7320 - 0x1aacb3b2)
  t594 = (v7349 - v7320)
  t595 = (extract<31:0>(v7357) + extract<31:0>(v7396))
  t596 = extract<31:0>((v7416 + v7424))
  t597 = (v7426 & 0x7fffffff)
  t598 = (v7426 - v7373)
  t599 = (v7439 - extract<31:0>(v7413))
  t600 = (0x7fffffff & v7448)
  t601 = (v7415 & 0x7fffffff)
  t602 = (v7431 - 0x1dc47a72)
  t603 = (v7373 | extract<31:0>(v7413))
  t604 = -(v7535)
  t605 = (v7543 & 0x7fffffff)
  t606 = (v7457 - v7431)
  t607 = ((((((v7520 == 1) ? 0x1 : 0x0) | (((v7390 == 1) ? 0x1 : 0x0) & ((v7507 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7481)) - (((((~(v7570) & ~(v7574)) == 1) ? 0x1 : 0x0) | ((((~(v7407) & ~(v7411)) == 1) ? 0x1 : 0x0) & ((v7557 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7488) & 0x2))) + 0x1)
  t608 = zext<?>(v7624)
  t609 = (((((v3856 == 0) ? 0x1 : 0x0) | 0x1) | (((v4052 == 0) ? 0x1 : 0x0) | v3977)) & 0x81)
  t610 = zext<?>(v7827)
  t611 = extract<31:0>(v7852)
  t612 = (v7854 & 0x27d91df)
  t613 = (v7857 + v7857)
  t614 = (0x27d91df + extract<31:0>(v7852))
  t615 = (v7874 & 0x7ffffff)
  t616 = -(v7865)
  t617 = extract<31:0>((v7852 + v7894))
  t618 = (v7902 + 0x27d91df)
  t619 = (v7905 & 0x7ffffff)
  t620 = (extract<31:0>(v7924) & 0x17e6fa)
  t621 = (v7914 - v7885)
  t622 = (v7885 - v6052)
  t623 = ((extract<31:0>(v7959) + 0xbf37d) + zext<?>(v7953))
  t624 = (v7961 - v7926)
  t625 = (v7972 - extract<31:0>(v7949))
  t626 = (v7983 & 0x7ffffff)
  t627 = (v7961 & 0x7ffffff)
  t628 = (extract<31:0>(v8024) & 0x2ba)
  t629 = (v7926 | extract<31:0>(v7949))
  t630 = (extract<31:0>(v8049) & extract<31:0>(v7949))
  t631 = (v8008 - v8016)
  t632 = (extract<31:0>(v8074) | v8051)
  t633 = (v8076 | v8026)
  t634 = (v8016 - v6164)
  t635 = extract<63:56>(v8115)
  t636 = extract<55:48>(v8115)
  t637 = extract<47:40>(v8115)
  t638 = extract<39:32>(v8115)
  t639 = extract<31:24>(v8115)
  t640 = extract<23:16>(v8115)
  t641 = extract<15:8>(v8115)
  t642 = extract<63:56>(v7731)
  t643 = extract<55:48>(v7731)
  t644 = extract<47:40>(v7731)
  t645 = extract<39:32>(v7731)
  t646 = extract<31:24>(v7731)
  t647 = extract<23:16>(v7731)
  t648 = extract<15:8>(v7731)
  t649 = extract<63:56>(v7842)
  t650 = extract<55:48>(v7842)
  t651 = extract<47:40>(v7842)
  t652 = extract<39:32>(v7842)
  t653 = extract<31:24>(v7842)
  t654 = extract<23:16>(v7842)
  t655 = extract<15:8>(v7842)
  t656 = (extract<31:0>(v8141) - v8084)
  t657 = (v8160 + 0x35d)
  t658 = extract<63:56>(v8245)
  t659 = extract<55:48>(v8245)
  t660 = extract<47:40>(v8245)
  t661 = extract<39:32>(v8245)
  t662 = extract<31:24>(v8245)
  t663 = extract<23:16>(v8245)
  t664 = extract<15:8>(v8245)
  t665 = extract<63:56>(v8307)
  t666 = extract<55:48>(v8307)
  t667 = extract<47:40>(v8307)
  t668 = extract<39:32>(v8307)
  t669 = extract<31:24>(v8307)
  t670 = extract<23:16>(v8307)
  t671 = extract<15:8>(v8307)
  t672 = extract<63:56>(v8745)
  t673 = extract<55:48>(v8745)
  t674 = extract<47:40>(v8745)
  t675 = extract<39:32>(v8745)
  t676 = extract<31:24>(v8745)
  t677 = extract<23:16>(v8745)
  t678 = extract<15:8>(v8745)
  t679 = extract<63:56>(v9170)
  t680 = extract<55:48>(v9170)
  t681 = extract<47:40>(v9170)
  t682 = extract<39:32>(v9170)
  t683 = extract<31:24>(v9170)
  t684 = extract<23:16>(v9170)
  t685 = extract<15:8>(v9170)
  t686 = extract<63:56>(v9176)
  t687 = extract<55:48>(v9176)
  t688 = extract<47:40>(v9176)
  t689 = extract<39:32>(v9176)
  t690 = extract<31:24>(v9176)
  t691 = extract<23:16>(v9176)
  t692 = extract<15:8>(v9176)
  t693 = extract<63:56>(v9182)
  t694 = extract<55:48>(v9182)
  t695 = extract<47:40>(v9182)
  t696 = extract<39:32>(v9182)
  t697 = extract<31:24>(v9182)
  t698 = extract<23:16>(v9182)
  t699 = extract<15:8>(v9182)
  t700 = extract<63:56>(v9190)
  t701 = extract<55:48>(v9190)
  t702 = extract<47:40>(v9190)
  t703 = extract<39:32>(v9190)
  t704 = extract<31:24>(v9190)
  t705 = extract<23:16>(v9190)
  t706 = extract<15:8>(v9190)
  t707 = extract<63:56>(v9220)
  t708 = extract<55:48>(v9220)
  t709 = extract<47:40>(v9220)
  t710 = extract<39:32>(v9220)
  t711 = extract<31:24>(v9220)
  t712 = extract<23:16>(v9220)
  t713 = extract<15:8>(v9220)
  t714 = extract<63:56>(v9200)
  t715 = extract<55:48>(v9200)
  t716 = extract<47:40>(v9200)
  t717 = extract<39:32>(v9200)
  t718 = extract<31:24>(v9200)
  t719 = extract<23:16>(v9200)
  t720 = extract<15:8>(v9200)
  t721 = extract<63:56>(v9204)
  t722 = extract<55:48>(v9204)
  t723 = extract<47:40>(v9204)
  t724 = extract<39:32>(v9204)
  t725 = extract<31:24>(v9204)
  t726 = extract<23:16>(v9204)
  t727 = extract<15:8>(v9204)
  t728 = extract<63:56>(v9206)
  t729 = extract<55:48>(v9206)
  t730 = extract<47:40>(v9206)
  t731 = extract<39:32>(v9206)
  t732 = extract<31:24>(v9206)
  t733 = extract<23:16>(v9206)
  t734 = extract<15:8>(v9206)
  t735 = extract<63:56>(v9212)
  t736 = extract<55:48>(v9212)
  t737 = extract<47:40>(v9212)
  t738 = extract<39:32>(v9212)
  t739 = extract<31:24>(v9212)
  t740 = extract<23:16>(v9212)
  t741 = extract<15:8>(v9212)
  t742 = extract<63:56>(v9592)
  t743 = extract<55:48>(v9592)
  t744 = extract<47:40>(v9592)
  t745 = extract<39:32>(v9592)
  t746 = extract<31:24>(v9592)
  t747 = extract<23:16>(v9592)
  t748 = extract<15:8>(v9592)
  t749 = extract<63:56>(v9222)
  t750 = extract<55:48>(v9222)
  t751 = extract<47:40>(v9222)
  t752 = extract<39:32>(v9222)
  t753 = extract<31:24>(v9222)
  t754 = extract<23:16>(v9222)
  t755 = extract<15:8>(v9222)
  t756 = concat(v9283, v9284, v9285, v9286, v9287, v9288, v9289, v9290, v9264, v9265, v9266, v9267, v9268, v9269, v9270, v9271)
  t757 = concat(v9313, v9314, v9315, v9316, v9317, v9318, v9319, v9320, v9294, v9295, v9296, v9297, v9298, v9299, v9300, v9301)
  t758 = concat(v9354, v9355, v9356, v9357, v9358, v9359, v9360, v9361, v9343, v9344, v9345, v9346, v9347, v9348, v9349, v9350)
  t759 = concat(v9460, v9461, v9462, v9463, v9464, v9465, v9466, v9467, v9422, v9423, v9424, v9425, v9426, v9427, v9428, v9429)
  t760 = concat(v9650, v9651, v9652, v9653, v9654, v9655, v9656, v9657, v9639, v9640, v9641, v9642, v9643, v9644, v9645, v9646)
  t761 = concat(v9672, v9673, v9674, v9675, v9676, v9677, v9678, v9679, v9661, v9662, v9663, v9664, v9665, v9666, v9667, v9668)
  t762 = concat(v9713, v9714, v9715, v9716, v9717, v9718, v9719, v9720, v9694, v9695, v9696, v9697, v9698, v9699, v9700, v9701)
  t763 = concat(v9773, v9774, v9775, v9776, v9777, v9778, v9779, v9780, v9754, v9755, v9756, v9757, v9758, v9759, v9760, v9761)
  t764 = concat(v9803, v9804, v9805, v9806, v9807, v9808, v9809, v9810, v9784, v9785, v9786, v9787, v9788, v9789, v9790, v9791)
  t765 = extract<63:56>(v10930)
  t766 = extract<55:48>(v10930)
  t767 = extract<47:40>(v10930)
  t768 = extract<39:32>(v10930)
  t769 = extract<31:24>(v10930)
  t770 = extract<23:16>(v10930)
  t771 = extract<15:8>(v10930)
  t772 = extract<63:56>(v10938)
  t773 = extract<55:48>(v10938)
  t774 = extract<47:40>(v10938)
  t775 = extract<39:32>(v10938)
  t776 = extract<31:24>(v10938)
  t777 = extract<23:16>(v10938)
  t778 = extract<15:8>(v10938)
  t779 = extract<63:56>(v10936)
  t780 = extract<55:48>(v10936)
  t781 = extract<47:40>(v10936)
  t782 = extract<39:32>(v10936)
  t783 = extract<31:24>(v10936)
  t784 = extract<23:16>(v10936)
  t785 = extract<15:8>(v10936)
  t786 = extract<63:56>(v10949)
  t787 = extract<55:48>(v10949)
  t788 = extract<47:40>(v10949)
  t789 = extract<39:32>(v10949)
  t790 = extract<31:24>(v10949)
  t791 = extract<23:16>(v10949)
  t792 = extract<15:8>(v10949)
  t793 = extract<63:56>(v10928)
  t794 = extract<55:48>(v10928)
  t795 = extract<47:40>(v10928)
  t796 = extract<39:32>(v10928)
  t797 = extract<31:24>(v10928)
  t798 = extract<23:16>(v10928)
  t799 = extract<15:8>(v10928)
  t800 = extract<63:56>(v11082)
  t801 = extract<55:48>(v11082)
  t802 = extract<47:40>(v11082)
  t803 = extract<39:32>(v11082)
  t804 = extract<31:24>(v11082)
  t805 = extract<23:16>(v11082)
  t806 = extract<15:8>(v11082)
  t807 = extract<63:56>(v11181)
  t808 = extract<55:48>(v11181)
  t809 = extract<47:40>(v11181)
  t810 = extract<39:32>(v11181)
  t811 = extract<31:24>(v11181)
  t812 = extract<23:16>(v11181)
  t813 = extract<15:8>(v11181)
  t814 = extract<63:56>(v11157)
  t815 = extract<55:48>(v11157)
  t816 = extract<47:40>(v11157)
  t817 = extract<39:32>(v11157)
  t818 = extract<31:24>(v11157)
  t819 = extract<23:16>(v11157)
  t820 = extract<15:8>(v11157)
  t821 = extract<63:56>(v11165)
  t822 = extract<55:48>(v11165)
  t823 = extract<47:40>(v11165)
  t824 = extract<39:32>(v11165)
  t825 = extract<31:24>(v11165)
  t826 = extract<23:16>(v11165)
  t827 = extract<15:8>(v11165)
  t828 = extract<63:56>(v11197)
  t829 = extract<55:48>(v11197)
  t830 = extract<47:40>(v11197)
  t831 = extract<39:32>(v11197)
  t832 = extract<31:24>(v11197)
  t833 = extract<23:16>(v11197)
  t834 = extract<15:8>(v11197)
  t835 = extract<63:56>(v11195)
  t836 = extract<55:48>(v11195)
  t837 = extract<47:40>(v11195)
  t838 = extract<39:32>(v11195)
  t839 = extract<31:24>(v11195)
  t840 = extract<23:16>(v11195)
  t841 = extract<15:8>(v11195)
  t842 = extract<63:56>(v11297)
  t843 = extract<55:48>(v11297)
  t844 = extract<47:40>(v11297)
  t845 = extract<39:32>(v11297)
  t846 = extract<31:24>(v11297)
  t847 = extract<23:16>(v11297)
  t848 = extract<15:8>(v11297)
  t849 = extract<7:0>(v11439)
  t850 = (0x2 * extract<7:0>(v11439))
  t851 = (0x3 * extract<7:0>(v11439))
  t852 = (0x4 * extract<7:0>(v11439))
  t853 = (0x5 * extract<7:0>(v11439))
  t854 = (0x6 * extract<7:0>(v11439))
  t855 = (0x7 * extract<7:0>(v11439))
  t856 = (0x8 * extract<7:0>(v11439))
  t857 = (0x9 * extract<7:0>(v11439))
  t858 = (0xa * extract<7:0>(v11439))
  t859 = (0xb * extract<7:0>(v11439))
  t860 = (0xc * extract<7:0>(v11439))
  t861 = (0xd * extract<7:0>(v11439))
  t862 = (0xe * extract<7:0>(v11439))
  t863 = (0xf * extract<7:0>(v11439))
  t864 = (0x10 * extract<7:0>(v11439))
  t865 = (0x11 * extract<7:0>(v11439))
  t866 = (0x12 * extract<7:0>(v11439))
  t867 = (0x13 * extract<7:0>(v11439))
  t868 = (0x14 * extract<7:0>(v11439))
  t869 = (0x15 * extract<7:0>(v11439))
  t870 = (0x16 * extract<7:0>(v11439))
  t871 = (0x17 * extract<7:0>(v11439))
  t872 = (0x18 * extract<7:0>(v11439))
  t873 = (0x19 * extract<7:0>(v11439))
  t874 = (0x1a * extract<7:0>(v11439))
  t875 = (0x1b * extract<7:0>(v11439))
  t876 = (0x1c * extract<7:0>(v11439))
  t877 = (0x1d * extract<7:0>(v11439))
  t878 = (0x1e * extract<7:0>(v11439))
  t879 = (0x1f * extract<7:0>(v11439))
  t880 = (0x20 * extract<7:0>(v11439))
  t881 = (0x21 * extract<7:0>(v11439))
  t882 = (0x22 * extract<7:0>(v11439))
  t883 = (0x23 * extract<7:0>(v11439))
  t884 = (0x24 * extract<7:0>(v11439))
  t885 = (0x25 * extract<7:0>(v11439))
  t886 = (0x26 * extract<7:0>(v11439))
  t887 = (0x27 * extract<7:0>(v11439))
  t888 = (0x28 * extract<7:0>(v11439))
  t889 = (0x29 * extract<7:0>(v11439))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14298624d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428ba0fa: mov rbp, rsp
    rbp = v2770;

    // 0x1428ba104: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1428ba10c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1428ba11b: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1428ba14b: mov rdi, rcx
    rdi = v2831;

    // 0x1428ba14e: mov rbx, rcx
    rbx = v2831;

    // 0x1428ba151: xor rdi, rax
    rdi = v2833;

    // 0x1428ba158: mov rcx, rdi
    rcx = v2846;

    // 0x1428ba15f: mov rdx, rdi
    rdx = v2846;

    // 0x1428ba16c: mov r15, r8
    r15 = v2875;

    // 0x1428ba184: mov r8, rbx
    r8 = v2837;

    // 0x1428ba187: xor r8, rdi
    r8 = v2907;

    // 0x1428ba18e: mov rcx, r8
    rcx = v2918;

    // 0x1428ba195: mov r9, r8
    r9 = v2918;

    // 0x1428ba1b6: mov r14, r9
    r14 = v2964;

    // 0x1428ba1dc: mov r8, rbx
    r8 = v2837;

    // 0x1428ba1df: xor r8, rdx
    r8 = v3006;

    // 0x1428ba1e6: mov rcx, r8
    rcx = v3017;

    // 0x1428ba1ed: mov r9, r8
    r9 = v3017;

    // 0x1428ba223: or rcx, rdi
    rcx = v2986;

    // 0x1428ba233: mov r8, rbx
    r8 = v2837;

    // 0x1428ba236: xor r8, rdi
    r8 = v3120;

    // 0x1428ba23d: mov rcx, r8
    rcx = v3131;

    // 0x1428ba244: mov r9, r8
    r9 = v3131;

    // 0x1428ba285: imul rcx, rdi
    rcx = v3230;

    // 0x1428ba2a0: mov r8, rdi
    r8 = v3264;

    // 0x1428ba2ee: or rdi, r8
    rdi = v3315;

    // 0x1428ba2f1: mov r11, r8
    r11 = v3266;

    // 0x1428ba2f8: imul rax, rdi
    rax = v3357;

    // 0x1428ba306: mov r9, rbx
    r9 = v2837;

    // 0x1428ba309: xor r9, rdi
    r9 = v3405;

    // 0x1428ba310: mov rcx, r9
    rcx = v3416;

    // 0x1428ba317: mov rdx, r9
    rdx = v3416;

    // 0x1428ba31e: shr rdx, cl
    rdx = v3431;

    // 0x1428ba339: mov rdi, rbx
    rdi = v2837;

    // 0x1428ba33c: xor rdi, rax
    rdi = v3475;

    // 0x1428ba343: mov rcx, rdi
    rcx = v3486;

    // 0x1428ba34a: mov rsi, rdi
    rsi = v3486;

    // 0x1428ba379: mov rdi, rbx
    rdi = v2837;

    // 0x1428ba37c: xor rdi, rdx
    rdi = v3542;

    // 0x1428ba383: mov rcx, rdi
    rcx = v3564;

    // 0x1428ba38a: mov r9, rdi
    r9 = v3564;

    // 0x1428ba3b4: or rcx, rax
    rcx = v3535;

    // 0x1428ba3c4: mov rdi, rbx
    rdi = v2837;

    // 0x1428ba3c7: xor rdi, rax
    rdi = v3647;

    // 0x1428ba3ce: mov rcx, rdi
    rcx = v3658;

    // 0x1428ba3d5: mov r9, rdi
    r9 = v3658;

    // 0x1428ba400: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1428ba412: mov rdx, r8
    rdx = v3731;

    // 0x1428ba415: xor rdx, r9
    rdx = t1;

    // 0x1428ba418: imul rdx, r9
    rdx = t2;

    // 0x1428ba41c: mov rcx, rdx
    rcx = v3744;

    // 0x1428ba41f: shr rcx, 0x3c
    rcx = t3;

    // 0x1428ba423: mov rdi, rdx
    rdi = v3744;

    // 0x1428ba426: shr rdi, 0x20
    rdi = t4;

    // 0x1428ba42a: shr rdi, cl
    rdi = t5;

    // 0x1428ba42d: xor rdi, rdx
    rdi = t6;

    // 0x1428ba43a: mov r13, r8
    r13 = v3731;

    // 0x1428ba43d: xor r13, rbx
    r13 = t7;

    // 0x1428ba440: imul r13, rbx
    r13 = t8;

    // 0x1428ba444: mov rcx, r13
    rcx = v3791;

    // 0x1428ba447: shr rcx, 0x3c
    rcx = t9;

    // 0x1428ba44b: mov r12, r13
    r12 = v3791;

    // 0x1428ba44e: shr r12, 0x20
    r12 = t10;

    // 0x1428ba452: shr r12, cl
    r12 = t11;

    // 0x1428ba455: imul rdi, r9
    rdi = t12;

    // 0x1428ba459: xor r12, r13
    r12 = t13;

    // 0x1428ba45c: imul r12, rbx
    r12 = t14;

    // 0x1428ba460: xor rdi, r12
    rdi = t15;

    // 0x1428ba46f: xor rcx, rdi
    rcx = t16;

    // 0x1428ba476: setne al
    rax = t17;

    // 0x1428ba48a: mov r9, r8
    r9 = v3731;

    // 0x1428ba48d: xor r9, rdi
    r9 = t18;

    // 0x1428ba490: imul r9, rdi
    r9 = t19;

    // 0x1428ba494: mov rcx, r9
    rcx = v3893;

    // 0x1428ba497: shr rcx, 0x3c
    rcx = t20;

    // 0x1428ba49b: mov rbx, r9
    rbx = v3893;

    // 0x1428ba49e: shr rbx, 0x20
    rbx = t21;

    // 0x1428ba4a2: shr rbx, cl
    rbx = t22;

    // 0x1428ba4a5: xor rbx, r9
    rbx = t23;

    // 0x1428ba4a8: imul rbx, rdi
    rbx = t24;

    // 0x1428ba4ac: xor rbx, r12
    rbx = t25;

    // 0x1428ba4bb: xor rcx, rbx
    rcx = t26;

    // 0x1428ba4c2: setne al
    rax = t27;

    // 0x1428ba4d6: mov r9, r8
    r9 = v3731;

    // 0x1428ba4d9: xor r9, rdi
    r9 = t28;

    // 0x1428ba4dc: imul r9, rdi
    r9 = t29;

    // 0x1428ba4e0: mov rcx, r9
    rcx = v3991;

    // 0x1428ba4e3: shr rcx, 0x3c
    rcx = t30;

    // 0x1428ba4e7: mov rbx, r9
    rbx = v3991;

    // 0x1428ba4ea: shr rbx, 0x20
    rbx = t31;

    // 0x1428ba4ee: shr rbx, cl
    rbx = t32;

    // 0x1428ba4f1: xor rbx, r9
    rbx = t33;

    // 0x1428ba4f4: imul rbx, rdi
    rbx = t34;

    // 0x1428ba4f8: xor rbx, r12
    rbx = t35;

    // 0x1428ba507: xor rcx, rbx
    rcx = t36;

    // 0x1428ba511: setne al
    rax = t37;

    // 0x1428ba525: mov rbx, r8
    rbx = v3731;

    // 0x1428ba528: xor rbx, r9
    rbx = t38;

    // 0x1428ba52b: imul rbx, r9
    rbx = t39;

    // 0x1428ba52f: mov rcx, rbx
    rcx = v4089;

    // 0x1428ba532: shr rcx, 0x3c
    rcx = t40;

    // 0x1428ba536: mov rsi, rbx
    rsi = v4089;

    // 0x1428ba539: shr rsi, 0x20
    rsi = t41;

    // 0x1428ba53d: shr rsi, cl
    rsi = t42;

    // 0x1428ba54a: mov rax, r8
    rax = v3731;

    // 0x1428ba54d: xor rax, r13
    rax = t43;

    // 0x1428ba550: imul rax, r13
    rax = t44;

    // 0x1428ba554: mov rcx, rax
    rcx = v4129;

    // 0x1428ba557: shr rcx, 0x3c
    rcx = t45;

    // 0x1428ba55b: mov r15, rax
    r15 = v4129;

    // 0x1428ba55e: shr r15, 0x20
    r15 = t46;

    // 0x1428ba562: shr r15, cl
    r15 = t47;

    // 0x1428ba565: xor rsi, rbx
    rsi = t48;

    // 0x1428ba568: imul rsi, r9
    rsi = t49;

    // 0x1428ba56c: xor r15, rax
    r15 = t50;

    // 0x1428ba56f: imul r15, r13
    r15 = t51;

    // 0x1428ba573: xor r15, rsi
    r15 = t52;

    // 0x1428ba580: xor r9, r15
    r9 = t53;

    // 0x1428ba58d: mov rbx, r8
    rbx = v3731;

    // 0x1428ba590: xor rbx, rax
    rbx = t54;

    // 0x1428ba593: imul rbx, rax
    rbx = t55;

    // 0x1428ba597: mov rcx, rbx
    rcx = v4207;

    // 0x1428ba59a: shr rcx, 0x3c
    rcx = t56;

    // 0x1428ba59e: mov r15, rbx
    r15 = v4207;

    // 0x1428ba5a1: shr r15, 0x20
    r15 = t57;

    // 0x1428ba5a5: shr r15, cl
    r15 = t58;

    // 0x1428ba5a8: xor r15, rbx
    r15 = t59;

    // 0x1428ba5ab: imul r15, rax
    r15 = t60;

    // 0x1428ba5af: xor r15, rsi
    r15 = t61;

    // 0x1428ba5c0: xor rbx, r15
    rbx = t62;

    // 0x1428ba5cd: mov r15, r8
    r15 = v3731;

    // 0x1428ba5d7: xor r15, rax
    r15 = t63;

    // 0x1428ba5da: imul r15, rax
    r15 = t64;

    // 0x1428ba5de: mov rcx, r15
    rcx = v4296;

    // 0x1428ba5e1: shr rcx, 0x3c
    rcx = t65;

    // 0x1428ba5e5: mov r13, r15
    r13 = v4296;

    // 0x1428ba5e8: shr r13, 0x20
    r13 = t66;

    // 0x1428ba5ec: shr r13, cl
    r13 = t67;

    // 0x1428ba5ef: or rbx, r9
    rbx = t68;

    // 0x1428ba5f2: xor r13, r15
    r13 = t69;

    // 0x1428ba5f5: imul r13, rax
    r13 = t70;

    // 0x1428ba5f9: xor r13, rsi
    r13 = t71;

    // 0x1428ba606: xor rax, r13
    rax = t72;

    // 0x1428ba609: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3212;

    // 0x1428ba612: mov r15, rcx
    r15 = v4363;

    // 0x1428ba619: mov r13, r11
    r13 = v3388;

    // 0x1428ba61f: mov r11, qword ptr [rbp - 0x40]
    r11 = v2807;

    // 0x1428ba62c: mov rdi, rdx
    rdi = v4398;

    // 0x1428ba638: or rax, rbx
    rax = t73;

    // 0x1428ba63b: sete dl
    rdx = t74;

    // 0x1428ba63e: mov rax, qword ptr [rbp - 0xe8]
    rax = v4065;

    // 0x1428ba645: or rax, qword ptr [rbp - 0xf0]
    rax = t75;

    // 0x1428ba64c: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3869;

    // 0x1428ba653: or r9, rax
    r9 = t76;

    // 0x1428ba660: or rdi, rdx
    rdi = v4452;

    // 0x1428ba671: mov rcx, rax
    rcx = v4488;

    // 0x1428ba674: or rcx, qword ptr [rbp - 0x38]
    rcx = v3315;

    // 0x1428ba67f: or r9, rcx
    r9 = t77;

    // 0x1428ba682: or r9, r15
    r9 = v4521;

    // 0x1428ba685: or r9, rdi
    r9 = v4528;

    // 0x1428ba692: imul rax, r9
    rax = t78;

    // 0x1428ba6a0: add rcx, rax
    rcx = t79;

    // 0x1428ba6a3: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x1428ba6b9: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1428ba6c3: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1428ba6cb: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1428ba6d6: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1428ba6e1: mov rdi, qword ptr [rax + 0xc0]
    rdi = v2390;

    // 0x1428ba6ef: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1428ba6fd: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1428ba708: mov ecx, dword ptr [rax + 0x158]
    rcx = t80;

    // 0x1428ba712: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1428ba72a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3445;

    // 0x1428ba749: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2792;

    // 0x1428ba756: mov rax, r9
    rax = v4729;

    // 0x1428ba763: mov r15, rsi
    r15 = v4359;

    // 0x1428ba766: imul rax, rsi
    rax = v4741;

    // 0x1428ba773: imul r10, qword ptr [rbp - 0x28]
    r10 = v4771;

    // 0x1428ba7c0: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2875;

    // 0x1428ba7d4: imul r14, r10
    r14 = v4864;

    // 0x1428ba7d8: mov rbx, qword ptr [rbp - 8]
    rbx = v3285;

    // 0x1428ba7e3: sub rax, rcx
    rax = v4882;

    // 0x1428ba7f9: add r8, rcx
    r8 = v4916;

    // 0x1428ba800: add r8, r10
    r8 = v4924;

    // 0x1428ba82d: imul rsi, r15
    rsi = v4972;

    // 0x1428ba855: mov r14, rbx
    r14 = v4876;

    // 0x1428ba868: sub rax, r10
    rax = v5034;

    // 0x1428ba87f: add rcx, r10
    rcx = v5064;

    // 0x1428ba88f: add rdi, rsi
    rdi = v5082;

    // 0x1428ba89c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2794;

    // 0x1428ba8a3: mov r11, rdx
    r11 = v5100;

    // 0x1428ba8a6: xor r11, r10
    r11 = v5098;

    // 0x1428ba8ad: mov rcx, r11
    rcx = v5111;

    // 0x1428ba8b4: mov rsi, r11
    rsi = v5111;

    // 0x1428ba8cb: mov rbx, rdx
    rbx = v5100;

    // 0x1428ba8ce: xor rbx, r11
    rbx = v5147;

    // 0x1428ba8d5: mov rcx, rbx
    rcx = v5158;

    // 0x1428ba8dc: mov rax, rbx
    rax = v5158;

    // 0x1428ba8fb: mov r11, rdx
    r11 = v5100;

    // 0x1428ba8fe: xor r11, r10
    r11 = v5202;

    // 0x1428ba905: mov rcx, r11
    rcx = v5213;

    // 0x1428ba90c: mov rbx, r11
    rbx = v5213;

    // 0x1428ba937: mov rbx, rdx
    rbx = v5100;

    // 0x1428ba93a: xor rbx, r10
    rbx = v5269;

    // 0x1428ba941: mov rcx, rbx
    rcx = v5280;

    // 0x1428ba948: mov r15, rbx
    r15 = v5280;

    // 0x1428ba991: xor rdx, r11
    rdx = v5380;

    // 0x1428ba998: mov rcx, rdx
    rcx = v5389;

    // 0x1428ba99f: mov r15, rdx
    r15 = v5389;

    // 0x1428ba9dd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3949;

    // 0x1428ba9e1: or rdx, qword ptr [rbp - 0x20]
    rdx = t81;

    // 0x1428ba9e9: mov rax, qword ptr [rbp - 0x40]
    rax = v2807;

    // 0x1428ba9ed: mov rcx, r14
    rcx = v5023;

    // 0x1428baa00: sub rsi, rbx
    rsi = v5516;

    // 0x1428baa09: or rdx, qword ptr [rbp - 0x90]
    rdx = t82;

    // 0x1428baa10: sete al
    rax = t83;

    // 0x1428baa15: mov rdi, rax
    rdi = v5546;

    // 0x1428baa26: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3731;

    // 0x1428baa2d: mov rdx, r15
    rdx = v5568;

    // 0x1428baa30: xor rdx, rax
    rdx = t84;

    // 0x1428baa33: imul rdx, rax
    rdx = t85;

    // 0x1428baa37: mov rcx, rdx
    rcx = v5579;

    // 0x1428baa3a: shr rcx, 0x3c
    rcx = t86;

    // 0x1428baa3e: mov r8, rdx
    r8 = v5579;

    // 0x1428baa41: shr r8, 0x20
    r8 = t87;

    // 0x1428baa45: shr r8, cl
    r8 = t88;

    // 0x1428baa48: xor r8, rdx
    r8 = t89;

    // 0x1428baa4b: imul r8, rax
    r8 = t90;

    // 0x1428baa4f: xor r8, r12
    r8 = t91;

    // 0x1428baa59: add rsi, rbx
    rsi = v5490;

    // 0x1428baa5c: mov rcx, r8
    rcx = v5619;

    // 0x1428baa5f: sub rcx, rsi
    rcx = v5645;

    // 0x1428baa6c: add rax, rcx
    rax = t92;

    // 0x1428baa79: mov r11, qword ptr [rbp - 0x80]
    r11 = v2837;

    // 0x1428baa7d: mov r8, r11
    r8 = v5667;

    // 0x1428baa80: xor r8, rdx
    r8 = v5665;

    // 0x1428baa87: mov rcx, r8
    rcx = v5678;

    // 0x1428baa8e: mov r10, r8
    r10 = v5678;

    // 0x1428baaaa: add rax, rsi
    rax = v5637;

    // 0x1428baaad: sub r10, rax
    r10 = v5718;

    // 0x1428baac7: mov rdi, r11
    rdi = v5667;

    // 0x1428baaca: xor rdi, rsi
    rdi = v5755;

    // 0x1428baad1: mov rcx, rdi
    rcx = v5766;

    // 0x1428baad8: mov r10, rdi
    r10 = v5766;

    // 0x1428bab0a: sub r8, rsi
    r8 = v5830;

    // 0x1428bab12: sub r10, rax
    r10 = v5806;

    // 0x1428bab15: sub r10, rdx
    r10 = v5844;

    // 0x1428bab18: sub r10, r8
    r10 = v5852;

    // 0x1428bab25: mov rdi, r15
    rdi = v5568;

    // 0x1428bab28: mov rbx, r15
    rbx = v5568;

    // 0x1428bab2b: xor rbx, r11
    rbx = t93;

    // 0x1428bab2e: imul rbx, r11
    rbx = t94;

    // 0x1428bab32: mov rcx, rbx
    rcx = v5881;

    // 0x1428bab35: shr rcx, 0x3c
    rcx = t95;

    // 0x1428bab39: mov r14, rbx
    r14 = v5881;

    // 0x1428bab3c: shr r14, 0x20
    r14 = t96;

    // 0x1428bab40: shr r14, cl
    r14 = t97;

    // 0x1428bab50: xor r14, rbx
    r14 = t98;

    // 0x1428bab53: imul r14, r11
    r14 = t99;

    // 0x1428bab57: xor r14, qword ptr [rbp - 0x78]
    r14 = t100;

    // 0x1428bab5b: sub r14, rax
    r14 = v5931;

    // 0x1428bab5e: sub r14, rdx
    r14 = v5938;

    // 0x1428bab61: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4398;

    // 0x1428bab6c: sub r14, r8
    r14 = v5946;

    // 0x1428bab6f: sub r14, rcx
    r14 = v5960;

    // 0x1428bab7c: add rax, r14
    rax = t101;

    // 0x1428bab7f: add rsi, qword ptr [rbp - 0x108]
    rsi = v4575;

    // 0x1428bab86: add rsi, r8
    rsi = v5986;

    // 0x1428bab89: add rsi, rcx
    rsi = v5994;

    // 0x1428bab99: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4452;

    // 0x1428baba4: add rcx, rax
    rcx = v6012;

    // 0x1428babb0: mov rdx, rdi
    rdx = v5870;

    // 0x1428babb3: mov eax, edx
    rax = t102;

    // 0x1428babb5: and eax, esi
    rax = t103;

    // 0x1428babb7: mov edi, eax
    rdi = t103;

    // 0x1428babc1: mov eax, edx
    rax = t104;

    // 0x1428babc3: and eax, ecx
    rax = t105;

    // 0x1428babc5: add eax, eax
    rax = t106;

    // 0x1428babc7: add ecx, edx
    rcx = t107;

    // 0x1428babc9: and ecx, esi
    rcx = t108;

    // 0x1428babcb: neg eax
    rax = t109;

    // 0x1428babcd: lea r8d, [rdx + rax]
    r8 = t110;

    // 0x1428babd1: add r8d, 0x2799a1b
    r8 = t111;

    // 0x1428babdd: and r8d, eax
    r8 = t112;

    // 0x1428babe0: mov r10, rdx
    r10 = v6047;

    // 0x1428babe3: shr r10, 0x1b
    r10 = t113;

    // 0x1428babe7: mov esi, r10d
    rsi = t114;

    // 0x1428babea: mov r14, r10
    r14 = v6141;

    // 0x1428babf1: and esi, eax
    rsi = t115;

    // 0x1428babf3: mov r10d, esi
    r10 = t115;

    // 0x1428bac01: mov rax, rdx
    rax = v6047;

    // 0x1428bac04: mov r12, rdx
    r12 = v6047;

    // 0x1428bac07: shr rax, 0x1a
    rax = t116;

    // 0x1428bac0f: mov edx, eax
    rdx = t117;

    // 0x1428bac11: and edx, 0x6460f4c
    rdx = t118;

    // 0x1428bac1c: seta al
    rax = t119;

    // 0x1428bac21: mov ecx, r14d
    rcx = t120;

    // 0x1428bac24: adc ecx, 0x72307a6
    rcx = t121;

    // 0x1428bac2a: mov esi, ecx
    rsi = t121;

    // 0x1428bac2c: sub esi, edx
    rsi = t122;

    // 0x1428bac2e: sub esi, eax
    rsi = t123;

    // 0x1428bac30: mov edi, esi
    rdi = t123;

    // 0x1428bac32: shl rsi, 0x1b
    rsi = t124;

    // 0x1428bac36: or r8, rsi
    r8 = t125;

    // 0x1428bac39: and edi, ebx
    rdi = t126;

    // 0x1428bac3b: mov rsi, r12
    rsi = v6185;

    // 0x1428bac3e: shr rsi, 0x36
    rsi = t127;

    // 0x1428bac42: mov r14, rsi
    r14 = v6299;

    // 0x1428bac4c: mov rsi, r12
    rsi = v6185;

    // 0x1428bac4f: shr rsi, 0x35
    rsi = t128;

    // 0x1428bac57: and esi, 0x3dd
    rsi = t129;

    // 0x1428bac5d: and ecx, ebx
    rcx = t130;

    // 0x1428bac63: seta bl
    rbx = t131;

    // 0x1428bac66: or edx, eax
    rdx = t132;

    // 0x1428bac68: neg edx
    rdx = t133;

    // 0x1428bac72: sete dil
    rdi = t134;

    // 0x1428bac76: and edi, eax
    rdi = t135;

    // 0x1428bac78: or edi, ebx
    rdi = t136;

    // 0x1428bac7a: add edi, esi
    rdi = t137;

    // 0x1428bac7f: mov edx, r14d
    rdx = t138;

    // 0x1428bac82: adc dx, 0
    rdx = t139;

    // 0x1428bac86: sub edx, edi
    rdx = t140;

    // 0x1428bac88: add edx, 0x3ee
    rdx = t141;

    // 0x1428bac8e: shl rdx, 0x36
    rdx = t142;

    // 0x1428bac9c: mov r14, qword ptr [rbp - 0x60]
    r14 = v4667;

    // 0x1428baca0: mov rdi, r14
    rdi = v6476;

    // 0x1428baca3: xor rdi, rsi
    rdi = t143;

    // 0x1428baca6: imul rdi, rsi
    rdi = t144;

    // 0x1428bacaa: mov rcx, rdi
    rcx = v6487;

    // 0x1428bacad: shr rcx, 0x3c
    rcx = t145;

    // 0x1428bacb1: mov rax, rdi
    rax = v6487;

    // 0x1428bacb4: shr rax, 0x20
    rax = t146;

    // 0x1428bacb8: shr rax, cl
    rax = t147;

    // 0x1428bacc5: and r8, rcx
    r8 = t148;

    // 0x1428bacc8: or r8, rdx
    r8 = t149;

    // 0x1428baccb: mov rbx, r8
    rbx = v6525;

    // 0x1428bacce: xor rax, rdi
    rax = t150;

    // 0x1428bacd1: imul rax, rsi
    rax = t151;

    // 0x1428bacdf: mov rdi, r14
    rdi = v6476;

    // 0x1428bace2: xor rdi, rdx
    rdi = t152;

    // 0x1428bace5: imul rdi, rdx
    rdi = t153;

    // 0x1428bace9: mov rcx, rdi
    rcx = v6556;

    // 0x1428bacec: shr rcx, 0x3c
    rcx = t154;

    // 0x1428bacf0: mov rsi, rdi
    rsi = v6556;

    // 0x1428bacf3: shr rsi, 0x20
    rsi = t155;

    // 0x1428bacf7: shr rsi, cl
    rsi = t156;

    // 0x1428bacfa: xor rsi, rdi
    rsi = t157;

    // 0x1428bacfd: imul rsi, rdx
    rsi = t158;

    // 0x1428bad01: xor rsi, rax
    rsi = t159;

    // 0x1428bad0e: mov r8, r14
    r8 = v6476;

    // 0x1428bad11: xor r8, rdi
    r8 = t160;

    // 0x1428bad14: imul r8, rdi
    r8 = t161;

    // 0x1428bad18: mov rcx, r8
    rcx = v6614;

    // 0x1428bad1b: shr rcx, 0x3c
    rcx = t162;

    // 0x1428bad1f: mov rdx, r8
    rdx = v6614;

    // 0x1428bad22: shr rdx, 0x20
    rdx = t163;

    // 0x1428bad26: shr rdx, cl
    rdx = t164;

    // 0x1428bad33: xor r10, rsi
    r10 = t165;

    // 0x1428bad36: xor rdx, r8
    rdx = t166;

    // 0x1428bad39: imul rdx, rdi
    rdx = t167;

    // 0x1428bad3d: xor rdx, rax
    rdx = t168;

    // 0x1428bad4a: mov r8, r14
    r8 = v6476;

    // 0x1428bad4d: xor r8, rsi
    r8 = t169;

    // 0x1428bad50: imul r8, rsi
    r8 = t170;

    // 0x1428bad54: mov rcx, r8
    rcx = v6681;

    // 0x1428bad57: shr rcx, 0x3c
    rcx = t171;

    // 0x1428bad5b: mov rdi, r8
    rdi = v6681;

    // 0x1428bad5e: mov r14, r8
    r14 = v6681;

    // 0x1428bad61: shr rdi, 0x20
    rdi = t172;

    // 0x1428bad65: shr rdi, cl
    rdi = t173;

    // 0x1428bad72: xor r8, rdx
    r8 = t174;

    // 0x1428bad75: or r8, r10
    r8 = t175;

    // 0x1428bad78: xor rdi, r14
    rdi = t176;

    // 0x1428bad7b: imul rdi, rsi
    rdi = t177;

    // 0x1428bad7f: xor rdi, rax
    rdi = t178;

    // 0x1428bad8c: xor rdx, rdi
    rdx = t179;

    // 0x1428bad8f: mov rdi, rbx
    rdi = v6532;

    // 0x1428bad99: mov rax, rbx
    rax = v6532;

    // 0x1428bad9c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4653;

    // 0x1428bada0: sub rax, rsi
    rax = t180;

    // 0x1428bada3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5498;

    // 0x1428badb2: add rsi, rax
    rsi = v6770;

    // 0x1428badbf: imul rcx, rdi
    rcx = t181;

    // 0x1428badc3: sub rcx, rsi
    rcx = t182;

    // 0x1428badc6: mov r10, qword ptr [rbp - 0x20]
    r10 = v5546;

    // 0x1428badce: sub r9, rsi
    r9 = t183;

    // 0x1428badd1: sub r9, rcx
    r9 = v6825;

    // 0x1428badd4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4363;

    // 0x1428baddc: lea rax, [rcx + rsi]
    rax = v6797;

    // 0x1428bade0: mov r14, rsi
    r14 = v6797;

    // 0x1428bade3: add rax, r9
    rax = v6847;

    // 0x1428bade8: or rdx, r8
    rdx = t184;

    // 0x1428badeb: sete sil
    rsi = t185;

    // 0x1428badef: mov r8, qword ptr [rbp - 0x10]
    r8 = v4588;

    // 0x1428badf3: mov rdx, r8
    rdx = v6875;

    // 0x1428badf6: and rdx, 0xffffffffffffff00
    rdx = t186;

    // 0x1428badfd: sub rdx, r14
    rdx = t187;

    // 0x1428bae04: add rdx, rsi
    rdx = t188;

    // 0x1428bae07: sub rdx, rcx
    rdx = v6905;

    // 0x1428bae14: imul rsi, r8
    rsi = t189;

    // 0x1428bae18: sub rsi, r14
    rsi = t190;

    // 0x1428bae1b: sub rsi, rcx
    rsi = v6927;

    // 0x1428bae1e: sub r8, r14
    r8 = t191;

    // 0x1428bae21: sub r8, rcx
    r8 = v6943;

    // 0x1428bae24: mov rcx, r8
    rcx = v6951;

    // 0x1428bae27: sub rdx, r9
    rdx = v6913;

    // 0x1428bae2a: sub rsi, r9
    rsi = v6935;

    // 0x1428bae2d: sub rcx, r9
    rcx = v6959;

    // 0x1428bae35: add rax, rdx
    rax = v6851;

    // 0x1428bae38: sub rsi, rdx
    rsi = v6969;

    // 0x1428bae3b: sub rcx, rdx
    rcx = v6977;

    // 0x1428bae42: add rax, rsi
    rax = v6989;

    // 0x1428bae45: sub rcx, rsi
    rcx = v7005;

    // 0x1428bae4c: add rcx, rax
    rcx = v7017;

    // 0x1428bae5d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2807;

    // 0x1428bae6e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4627;

    // 0x1428baea3: mov rax, rsi
    rax = v7079;

    // 0x1428baea6: and rax, qword ptr [rbp - 0xd0]
    rax = t192;

    // 0x1428baee6: sub r13, rax
    r13 = t193;

    // 0x1428baeed: add r13, rax
    r13 = v7138;

    // 0x1428baef0: sub r9, r13
    r9 = t194;

    // 0x1428baf04: sub rax, r13
    rax = t195;

    // 0x1428baf07: sub rax, r9
    rax = v7240;

    // 0x1428baf14: add r11, rax
    r11 = t196;

    // 0x1428baf1b: lea rax, [r9 + r13]
    rax = v7211;

    // 0x1428baf1f: add rax, r11
    rax = v7270;

    // 0x1428baf2e: mov r15, r12
    r15 = v6185;

    // 0x1428baf31: mov ecx, r15d
    rcx = t197;

    // 0x1428baf34: and ecx, eax
    rcx = t198;

    // 0x1428baf36: add ecx, ecx
    rcx = t199;

    // 0x1428baf38: lea edx, [r12 + rax]
    rdx = t200;

    // 0x1428baf41: and edx, esi
    rdx = t201;

    // 0x1428baf43: neg ecx
    rcx = t202;

    // 0x1428baf45: lea r10d, [r12 + rcx]
    r10 = t203;

    // 0x1428baf49: add r10d, 0x1aacb3b2
    r10 = t204;

    // 0x1428baf50: and r10d, esi
    r10 = t205;

    // 0x1428baf53: shr r12, 0x1f
    r12 = t206;

    // 0x1428baf57: mov rdi, r15
    rdi = v7293;

    // 0x1428baf5a: shr rdi, 0x1e
    rdi = t207;

    // 0x1428baf5e: and edi, 0x3b88f4e4
    rdi = t208;

    // 0x1428baf68: setb cl
    rcx = t209;

    // 0x1428baf70: seta al
    rax = t210;

    // 0x1428baf73: add r12d, ecx
    r12 = t211;

    // 0x1428baf7b: lea r14d, [r12 + rbx]
    r14 = t212;

    // 0x1428baf7f: mov edx, r14d
    rdx = t212;

    // 0x1428baf82: and edx, esi
    rdx = t213;

    // 0x1428baf84: sub r14d, edi
    r14 = t214;

    // 0x1428baf87: sub r14d, eax
    r14 = t215;

    // 0x1428baf8a: and esi, r14d
    rsi = t216;

    // 0x1428baf8d: shl r14, 0x1f
    r14 = t217;

    // 0x1428baf91: or r10, r14
    r10 = t218;

    // 0x1428baf94: mov r8, r15
    r8 = v7293;

    // 0x1428baf97: shr r8, 0x3e
    r8 = t219;

    // 0x1428baf9b: shr r15, 0x3d
    r15 = t220;

    // 0x1428baf9f: and r15b, 2
    r15 = t221;

    // 0x1428bafaa: sete r12b
    r12 = t222;

    // 0x1428bafae: and cl, r12b
    rcx = t223;

    // 0x1428bafb3: setb r12b
    r12 = t224;

    // 0x1428bafb7: or r12b, cl
    r12 = t225;

    // 0x1428bafba: or edi, eax
    rdi = t226;

    // 0x1428bafbc: neg edi
    rdi = t227;

    // 0x1428bafc4: sete cl
    rcx = t228;

    // 0x1428bafc7: and al, cl
    rax = t229;

    // 0x1428bafcb: seta cl
    rcx = t230;

    // 0x1428bafce: or cl, al
    rcx = t231;

    // 0x1428bafd0: or cl, r15b
    rcx = t232;

    // 0x1428bafd3: add r12b, r8b
    r12 = t233;

    // 0x1428bafe0: and rax, r10
    rax = t234;

    // 0x1428bafe3: sub r12b, cl
    r12 = t235;

    // 0x1428bafe6: inc r12b
    r12 = t236;

    // 0x1428bafe9: movzx ecx, r12b
    rcx = t237;

    // 0x1428bafed: shl rcx, 0x3e
    rcx = t238;

    // 0x1428baff1: sub rax, r13
    rax = t239;

    // 0x1428baff4: sub rax, r9
    rax = v7635;

    // 0x1428baff7: add rax, rcx
    rax = t240;

    // 0x1428baffa: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4601;

    // 0x1428bb001: sub rcx, r13
    rcx = t241;

    // 0x1428bb004: sub rcx, r9
    rcx = v7661;

    // 0x1428bb007: sub rax, r11
    rax = v7651;

    // 0x1428bb00a: sub rcx, r11
    rcx = v7669;

    // 0x1428bb00d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4488;

    // 0x1428bb015: mov rdi, qword ptr [rbp - 0x110]
    rdi = v7272;

    // 0x1428bb01c: add rdi, rax
    rdi = v7699;

    // 0x1428bb01f: sub rcx, rax
    rcx = v7685;

    // 0x1428bb022: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4470;

    // 0x1428bb02d: add rcx, rdi
    rcx = v7701;

    // 0x1428bb030: mov r10, rcx
    r10 = v7723;

    // 0x1428bb033: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4614;

    // 0x1428bb03a: sub rcx, qword ptr [rbp - 0x118]
    rcx = t242;

    // 0x1428bb04b: add rax, rcx
    rax = t243;

    // 0x1428bb04e: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4065;

    // 0x1428bb055: or r9b, byte ptr [rbp - 0xf0]
    r9 = t244;

    // 0x1428bb05c: mov r15, qword ptr [rbp - 0x40]
    r15 = v2807;

    // 0x1428bb065: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3315;

    // 0x1428bb06c: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3869;

    // 0x1428bb073: or r8b, dil
    r8 = t245;

    // 0x1428bb076: or r8b, r9b
    r8 = t246;

    // 0x1428bb079: and r8b, cl
    r8 = t247;

    // 0x1428bb07c: mov rdi, rsi
    rdi = v7693;

    // 0x1428bb07f: or rdi, qword ptr [rbp - 0x50]
    rdi = v4363;

    // 0x1428bb083: or rdi, r14
    rdi = v7717;

    // 0x1428bb08a: movzx ecx, r8b
    rcx = t248;

    // 0x1428bb08e: or rcx, rdi
    rcx = v7829;

    // 0x1428bb091: imul rcx, rax
    rcx = t249;

    // 0x1428bb095: add rcx, qword ptr [rbp - 0x120]
    rcx = t250;

    // 0x1428bb0a1: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3731;

    // 0x1428bb0a8: mov eax, r12d
    rax = t251;

    // 0x1428bb0ab: and eax, esi
    rax = t252;

    // 0x1428bb0ad: add eax, eax
    rax = t253;

    // 0x1428bb0af: add esi, r12d
    rsi = t254;

    // 0x1428bb0b7: and esi, edx
    rsi = t255;

    // 0x1428bb0b9: neg eax
    rax = t256;

    // 0x1428bb0bb: lea r8d, [r12 + rax]
    r8 = t257;

    // 0x1428bb0bf: add r8d, 0x27d91df
    r8 = t258;

    // 0x1428bb0c6: and r8d, edx
    r8 = t259;

    // 0x1428bb0ce: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6187;

    // 0x1428bb0d2: and edi, 0x17e6fa
    rdi = t260;

    // 0x1428bb0dd: seta dl
    rdx = t261;

    // 0x1428bb0e3: mov rax, qword ptr [rbp - 0x78]
    rax = v6141;

    // 0x1428bb0e7: adc eax, 0xbf37d
    rax = t262;

    // 0x1428bb0ec: mov esi, eax
    rsi = t262;

    // 0x1428bb0ee: sub esi, edi
    rsi = t263;

    // 0x1428bb0f0: mov r9, rdi
    r9 = v7927;

    // 0x1428bb0f3: sub esi, edx
    rsi = t264;

    // 0x1428bb0f5: mov edi, esi
    rdi = t264;

    // 0x1428bb0f7: shl rsi, 0x1b
    rsi = t265;

    // 0x1428bb0fb: or r8, rsi
    r8 = t266;

    // 0x1428bb0fe: and edi, ebx
    rdi = t267;

    // 0x1428bb100: and eax, ebx
    rax = t268;

    // 0x1428bb102: mov r11, qword ptr [rbp - 0x68]
    r11 = v6321;

    // 0x1428bb106: and r11d, 0x2ba
    r11 = t269;

    // 0x1428bb10f: or r9d, edx
    r9 = t270;

    // 0x1428bb112: sete sil
    rsi = t271;

    // 0x1428bb116: and esi, edx
    rsi = t272;

    // 0x1428bb11c: seta dl
    rdx = t273;

    // 0x1428bb11f: or edx, esi
    rdx = t274;

    // 0x1428bb121: or edx, r11d
    rdx = t275;

    // 0x1428bb12a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2673;

    // 0x1428bb131: mov rsi, qword ptr [rbp - 8]
    rsi = v6026;

    // 0x1428bb138: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7037;

    // 0x1428bb144: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6299;

    // 0x1428bb14b: adc si, 0
    rsi = t276;

    // 0x1428bb153: sub esi, edx
    rsi = t277;

    // 0x1428bb15f: and r8, rax
    r8 = t278;

    // 0x1428bb162: add esi, 0x35d
    rsi = t279;

    // 0x1428bb168: shl rsi, 0x36
    rsi = t280;

    // 0x1428bb16c: or r8, rsi
    r8 = t281;

    // 0x1428bb16f: mov rax, qword ptr [rbp - 0x170]
    rax = v3091;

    // 0x1428bb176: or rax, qword ptr [rbp - 0x150]
    rax = v4503;

    // 0x1428bb17d: or rax, qword ptr [rbp - 0x168]
    rax = v8203;

    // 0x1428bb184: or rax, qword ptr [rbp - 0x178]
    rax = v8210;

    // 0x1428bb18b: or rax, r14
    rax = v8217;

    // 0x1428bb18e: mov rcx, r12
    rcx = v7852;

    // 0x1428bb191: sub rcx, r8
    rcx = t282;

    // 0x1428bb194: imul rcx, rax
    rcx = v8233;

    // 0x1428bb198: add rcx, r8
    rcx = t283;

    // 0x1428bb1af: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4640;

    // 0x1428bb1b6: sub rsi, rcx
    rsi = t284;

    // 0x1428bb1c3: add rdx, rsi
    rdx = t285;

    // 0x1428bb1c6: imul rdx, rax
    rdx = v8285;

    // 0x1428bb1d7: add rsi, rdx
    rsi = t286;

    // 0x1428bb1eb: imul rdx, qword ptr [rbp - 0x130]
    rdx = t287;

    // 0x1428bb1fd: mov rax, r15
    rax = v7762;

    // 0x1428bb20b: mov rsi, qword ptr [rbp - 0x128]
    rsi = v7079;

    // 0x1428bb22e: mov r14, qword ptr [rbp - 0x60]
    r14 = v7117;

    // 0x1428bb243: sub r14, rsi
    r14 = v8408;

    // 0x1428bb246: mov rax, qword ptr [rbp - 0x18]
    rax = v5498;

    // 0x1428bb24e: add r14, rsi
    r14 = v8362;

    // 0x1428bb251: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5619;

    // 0x1428bb258: sub rsi, qword ptr [rbp - 0x30]
    rsi = t288;

    // 0x1428bb266: add r11, rsi
    r11 = t289;

    // 0x1428bb282: add r9, r10
    r9 = v8469;

    // 0x1428bb289: sub rdx, qword ptr [rbp - 0x48]
    rdx = t290;

    // 0x1428bb28d: mov r15, qword ptr [rbp - 0x20]
    r15 = v5546;

    // 0x1428bb295: sub rcx, r14
    rcx = v8417;

    // 0x1428bb2a0: sub r10, r9
    r10 = v8465;

    // 0x1428bb2ad: add rbx, r10
    rbx = v8521;

    // 0x1428bb2b4: mov rax, qword ptr [rbp - 0xe0]
    rax = v2794;

    // 0x1428bb2db: sub rdi, rax
    rdi = v8336;

    // 0x1428bb2eb: add r12, rax
    r12 = v8535;

    // 0x1428bb2ee: add r15, r13
    r15 = v8563;

    // 0x1428bb2f1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4363;

    // 0x1428bb2f9: add r12, r15
    r12 = v8589;

    // 0x1428bb2fc: sub r13, r15
    r13 = v8549;

    // 0x1428bb30d: mov r15, r13
    r15 = v8601;

    // 0x1428bb310: mov rax, qword ptr [rbp - 0x58]
    rax = v4488;

    // 0x1428bb318: add r12, r15
    r12 = v8619;

    // 0x1428bb31b: add rdi, r13
    rdi = v8601;

    // 0x1428bb31e: sub rdi, r15
    rdi = v8631;

    // 0x1428bb321: sub r13, r15
    r13 = v8601;

    // 0x1428bb324: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4398;

    // 0x1428bb32f: add r12, rdi
    r12 = v8657;

    // 0x1428bb332: sub r13, rdi
    r13 = v8647;

    // 0x1428bb33d: add r13, r12
    r13 = v8661;

    // 0x1428bb340: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x1428bb34f: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4560;

    // 0x1428bb35e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6849;

    // 0x1428bb362: add rdi, rdx
    rdi = v8715;

    // 0x1428bb365: add rdx, qword ptr [rbp - 0x88]
    rdx = v6782;

    // 0x1428bb374: add rdx, rdi
    rdx = v8717;

    // 0x1428bb37f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2792;

    // 0x1428bb386: sub rdi, r14
    rdi = v8764;

    // 0x1428bb391: sub rdi, rcx
    rdi = v8774;

    // 0x1428bb394: sub r8, rdx
    r8 = v8194;

    // 0x1428bb39b: sub rdi, r8
    rdi = v8784;

    // 0x1428bb3ab: mov r14, qword ptr [rbp - 0x160]
    r14 = v4680;

    // 0x1428bb3b2: sub r14, rdx
    r14 = v8822;

    // 0x1428bb3b5: add rdx, r8
    rdx = v8800;

    // 0x1428bb3b8: sub r14, r8
    r14 = v8824;

    // 0x1428bb3bf: mov rdi, rax
    rdi = v8617;

    // 0x1428bb3c2: add rdx, rcx
    rdx = v8848;

    // 0x1428bb3c5: sub r14, rcx
    r14 = v8840;

    // 0x1428bb3d0: add r14, rdx
    r14 = v8854;

    // 0x1428bb3db: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5336;

    // 0x1428bb3df: mov rax, qword ptr [rbp - 0x98]
    rax = v5806;

    // 0x1428bb3e9: sub rax, r11
    rax = v8897;

    // 0x1428bb3ec: mov rdx, rax
    rdx = v8905;

    // 0x1428bb403: add rcx, r11
    rcx = v8925;

    // 0x1428bb406: mov rdx, rcx
    rdx = v8933;

    // 0x1428bb41a: add rcx, rax
    rcx = v8945;

    // 0x1428bb434: sub r10, rbx
    r10 = v8513;

    // 0x1428bb441: add rcx, r10
    rcx = v8990;

    // 0x1428bb448: sub r10, rcx
    r10 = v8982;

    // 0x1428bb455: add rdx, r10
    rdx = v9012;

    // 0x1428bb45c: sub r10, rdx
    r10 = v9004;

    // 0x1428bb469: add rsi, r10
    rsi = v9034;

    // 0x1428bb470: sub r10, rsi
    r10 = v9026;

    // 0x1428bb47d: add rdi, r10
    rdi = v9056;

    // 0x1428bb488: add rax, qword ptr [rbp - 0xc8]
    rax = v4627;

    // 0x1428bb48f: add rax, r9
    rax = v9070;

    // 0x1428bb492: add rax, rbx
    rax = v9078;

    // 0x1428bb495: add rax, rcx
    rax = v9086;

    // 0x1428bb498: add rax, rdx
    rax = v9094;

    // 0x1428bb49b: add rax, rsi
    rax = v9102;

    // 0x1428bb49e: add rax, rdi
    rax = v9110;

    // 0x1428bb4b9: pop rbp
    rbp = v2057;

    // 0x14045b685: mov rsp, r12
    rsp = v8689;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8115;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7731;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7842;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8245;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8307;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8681;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8702;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8745;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8874;

    // 0x14038d2f8: pop rax
    rax = v9202;

    // 0x14038d313: pop rax
    rax = v9470;

    // 0x14038d3d5: pop rbx
    rbx = v9220;

    // 0x14038d3d6: pop rax
    rax = v9517;

    // 0x1423533a1: mov rax, qword ptr [r12 + 0xb8]
    rax = v9579;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9895;

    // 0x14038efcd: mov rsp, r12
    rsp = v9862;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t291;
    zmm0 = t292;
    zmm0 = t293;
    zmm0 = t294;
    zmm0 = t295;
    zmm0 = t296;
    zmm0 = t297;
    zmm0 = t298;
    zmm0 = t299;

    // 0x14038f004: mov r12, rsp
    r12 = v9935;

    // 0x141a4cf98: mov rcx, qword ptr [r12]
    rcx = v9170;

    // 0x141a4cf9c: mov rdx, qword ptr [r12 + 0x80]
    rdx = v9190;

    // 0x141a4cfb4: mov rdi, qword ptr [r12 + 0x148]
    rdi = v9592;

    // 0x141a4cfbc: mov r8, qword ptr [r12 + 0x150]
    r8 = v9222;

    // 0x141a4cfd0: or r9, qword ptr [r12 + 0x28]
    r9 = v9176;

    // 0x141a4d02a: xor rsi, rcx
    rsi = t300;

    // 0x1403d51f1: mov rsp, r12
    rsp = v10909;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10949;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11050;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9182;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10928;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v11082;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10949;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9204;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9206;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9212;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9592;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v9222;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v11013;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x140024392: mov rsi, r9
    rsi = v11175;

    // 0x140024395: mov rdi, r8
    rdi = v11151;

    // 0x140024398: mov rbx, rdx
    rbx = v11201;

    // 0x14002439b: mov rax, rcx
    rax = v11145;

    // 0x1400243a8: mov r8, r9
    r8 = v11175;

    // 0x1400243ab: imul r8, rdx
    r8 = t301;

    // 0x1400243af: mov r14, r8
    r14 = v11303;

    // 0x1400243b2: shr r14, 0x20
    r14 = t302;

    // 0x1400243b6: mov rcx, r8
    rcx = v11303;

    // 0x1400243b9: shr rcx, 0x3c
    rcx = t303;

    // 0x1400243bd: shr r14, cl
    r14 = t304;

    // 0x1400243c0: xor r14, r8
    r14 = t305;

    // 0x1400243c3: imul r14, rdx
    r14 = t306;

    // 0x1400243c7: xor r14, r9
    r14 = t307;

    // 0x1400243f8: lea rdx, [rsp + 0x40]
    rdx = 0x7fff001fef40;

    // 0x14002440e: imul rax, r14
    rax = t308;

    // 0x14002441c: xor r8, rsi
    r8 = t309;

    // 0x14002441f: xor r8, rax
    r8 = t310;

    // 0x140024422: lea r15, [rsp + 0x30]
    r15 = 0x7fff001fef30;

    // 0x140024427: mov r9, r15
    r9 = v11417;

    // 0x14002442d: and ecx, 0x1f
    rcx = 0x10;

    // 0x140024430: shr r9, 5
    r9 = 0x3fff800ff79;

    // 0x14002443e: imul rax, r14
    rax = t311;

    // 0x140024449: sub r10, rax
    r10 = t312;

    // 0x14002444c: call r10
    rsp = 0x7fff001feef8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t313;
    *(uint8_t*)0x7fff001fee4e = t314;
    *(uint8_t*)0x7fff001fee4d = t315;
    *(uint8_t*)0x7fff001fee4c = t316;
    *(uint8_t*)0x7fff001fee4b = t317;
    *(uint8_t*)0x7fff001fee4a = t318;
    *(uint8_t*)0x7fff001fee49 = t319;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t320;
    *(uint8_t*)0x7fff001fee76 = t321;
    *(uint8_t*)0x7fff001fee75 = t322;
    *(uint8_t*)0x7fff001fee74 = t323;
    *(uint8_t*)0x7fff001fee73 = t324;
    *(uint8_t*)0x7fff001fee72 = t325;
    *(uint8_t*)0x7fff001fee71 = t326;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t327;
    *(uint8_t*)0x7fff001fee96 = t328;
    *(uint8_t*)0x7fff001fee95 = t329;
    *(uint8_t*)0x7fff001fee94 = t330;
    *(uint8_t*)0x7fff001fee93 = t331;
    *(uint8_t*)0x7fff001fee92 = t332;
    *(uint8_t*)0x7fff001fee91 = t333;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t334;
    *(uint8_t*)0x7fff001feece = t335;
    *(uint8_t*)0x7fff001feecd = t336;
    *(uint8_t*)0x7fff001feecc = t337;
    *(uint8_t*)0x7fff001feecb = t338;
    *(uint8_t*)0x7fff001feeca = t339;
    *(uint8_t*)0x7fff001feec9 = t340;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t348;
    *(uint8_t*)0x7fff001fef2e = t349;
    *(uint8_t*)0x7fff001fef2d = t350;
    *(uint8_t*)0x7fff001fef2c = t351;
    *(uint8_t*)0x7fff001fef2b = t352;
    *(uint8_t*)0x7fff001fef2a = t353;
    *(uint8_t*)0x7fff001fef29 = t354;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t355;
    *(uint8_t*)0x7fff001fef3e = t356;
    *(uint8_t*)0x7fff001fef3d = t357;
    *(uint8_t*)0x7fff001fef3c = t358;
    *(uint8_t*)0x7fff001fef3b = t359;
    *(uint8_t*)0x7fff001fef3a = t360;
    *(uint8_t*)0x7fff001fef39 = t361;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t362;
    *(uint8_t*)0x7fff001fef46 = t363;
    *(uint8_t*)0x7fff001fef45 = t364;
    *(uint8_t*)0x7fff001fef44 = t365;
    *(uint8_t*)0x7fff001fef43 = t366;
    *(uint8_t*)0x7fff001fef42 = t367;
    *(uint8_t*)0x7fff001fef41 = t368;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t369;
    *(uint8_t*)0x7fff001fef66 = t370;
    *(uint8_t*)0x7fff001fef65 = t371;
    *(uint8_t*)0x7fff001fef64 = t372;
    *(uint8_t*)0x7fff001fef63 = t373;
    *(uint8_t*)0x7fff001fef62 = t374;
    *(uint8_t*)0x7fff001fef61 = t375;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t376;
    *(uint8_t*)0x7fff001fef96 = t377;
    *(uint8_t*)0x7fff001fef95 = t378;
    *(uint8_t*)0x7fff001fef94 = t379;
    *(uint8_t*)0x7fff001fef93 = t380;
    *(uint8_t*)0x7fff001fef92 = t381;
    *(uint8_t*)0x7fff001fef91 = t382;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t383;
    *(uint8_t*)0x7fff001fef9e = t384;
    *(uint8_t*)0x7fff001fef9d = t385;
    *(uint8_t*)0x7fff001fef9c = t386;
    *(uint8_t*)0x7fff001fef9b = t387;
    *(uint8_t*)0x7fff001fef9a = t388;
    *(uint8_t*)0x7fff001fef99 = t389;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t390;
    *(uint8_t*)0x7fff001fefb6 = t391;
    *(uint8_t*)0x7fff001fefb5 = t392;
    *(uint8_t*)0x7fff001fefb4 = t393;
    *(uint8_t*)0x7fff001fefb3 = t394;
    *(uint8_t*)0x7fff001fefb2 = t395;
    *(uint8_t*)0x7fff001fefb1 = t396;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14038e237: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14298625e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14298626f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428ba0f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t369;
    *(uint8_t*)0x7fff001fee36 = t370;
    *(uint8_t*)0x7fff001fee35 = t371;
    *(uint8_t*)0x7fff001fee34 = t372;
    *(uint8_t*)0x7fff001fee33 = t373;
    *(uint8_t*)0x7fff001fee32 = t374;
    *(uint8_t*)0x7fff001fee31 = t375;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428ba114: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2794;

    // 0x1428ba137: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1428ba16f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2875;

    // 0x1428ba1cb: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2993;

    // 0x1428ba201: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v2975;

    // 0x1428ba21a: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3091;

    // 0x1428ba264: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ba26b: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3195;

    // 0x1428ba27d: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3212;

    // 0x1428ba295: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1428ba299: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xb2a8e9c0392b125e;

    // 0x1428ba2af: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xd7aa75bbc1000eb6;

    // 0x1428ba2b6: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3285;

    // 0x1428ba2c6: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xd7aa75bbc1000eb5;

    // 0x1428ba2cd: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3315;

    // 0x1428ba2db: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x1428ba2f4: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3381;

    // 0x1428ba324: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3445;

    // 0x1428ba375: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v2837;

    // 0x1428ba39e: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3522;

    // 0x1428ba3f6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ba472: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t397;
    *(uint8_t*)0x7fff001fee16 = t398;
    *(uint8_t*)0x7fff001fee15 = t399;
    *(uint8_t*)0x7fff001fee14 = t400;
    *(uint8_t*)0x7fff001fee13 = t401;
    *(uint8_t*)0x7fff001fee12 = t402;
    *(uint8_t*)0x7fff001fee11 = t403;
    *(uint64_t*)0x7fff001fee10 = v3851;

    // 0x1428ba479: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3869;

    // 0x1428ba4be: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t404;
    *(uint8_t*)0x7fff001fee1e = t405;
    *(uint8_t*)0x7fff001fee1d = t406;
    *(uint8_t*)0x7fff001fee1c = t407;
    *(uint8_t*)0x7fff001fee1b = t408;
    *(uint8_t*)0x7fff001fee1a = t409;
    *(uint8_t*)0x7fff001fee19 = t410;
    *(uint64_t*)0x7fff001fee18 = v3949;

    // 0x1428ba4c5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3967;

    // 0x1428ba50a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t411;
    *(uint8_t*)0x7fff001feda6 = t412;
    *(uint8_t*)0x7fff001feda5 = t413;
    *(uint8_t*)0x7fff001feda4 = t414;
    *(uint8_t*)0x7fff001feda3 = t415;
    *(uint8_t*)0x7fff001feda2 = t416;
    *(uint8_t*)0x7fff001feda1 = t417;
    *(uint64_t*)0x7fff001feda0 = v4047;

    // 0x1428ba514: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4065;

    // 0x1428ba5b2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t418;
    *(uint8_t*)0x7fff001fedbe = t419;
    *(uint8_t*)0x7fff001fedbd = t420;
    *(uint8_t*)0x7fff001fedbc = t421;
    *(uint8_t*)0x7fff001fedbb = t422;
    *(uint8_t*)0x7fff001fedba = t423;
    *(uint8_t*)0x7fff001fedb9 = t424;
    *(uint64_t*)0x7fff001fedb8 = v4165;

    // 0x1428ba5d0: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t425;
    *(uint8_t*)0x7fff001fed7e = t426;
    *(uint8_t*)0x7fff001fed7d = t427;
    *(uint8_t*)0x7fff001fed7c = t428;
    *(uint8_t*)0x7fff001fed7b = t429;
    *(uint8_t*)0x7fff001fed7a = t430;
    *(uint8_t*)0x7fff001fed79 = t431;
    *(uint64_t*)0x7fff001fed78 = v3731;

    // 0x1428ba615: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4363;

    // 0x1428ba62f: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4398;

    // 0x1428ba659: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4452;

    // 0x1428ba663: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4470;

    // 0x1428ba66d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4488;

    // 0x1428ba678: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4503;

    // 0x1428ba6b2: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4560;

    // 0x1428ba6bc: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x1;
    *(uint8_t*)0x7fff001fed2e = 0xef;
    *(uint8_t*)0x7fff001fed2d = 0xda;
    *(uint8_t*)0x7fff001fed2c = 0xe8;
    *(uint8_t*)0x7fff001fed2b = 0x24;
    *(uint8_t*)0x7fff001fed2a = 0xc1;
    *(uint8_t*)0x7fff001fed29 = 0xf9;
    *(uint64_t*)0x7fff001fed28 = v4575;

    // 0x1428ba6c7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t432;
    *(uint8_t*)0x7fff001fee26 = t433;
    *(uint8_t*)0x7fff001fee25 = t434;
    *(uint8_t*)0x7fff001fee24 = t435;
    *(uint8_t*)0x7fff001fee23 = t436;
    *(uint8_t*)0x7fff001fee22 = t437;
    *(uint8_t*)0x7fff001fee21 = t438;
    *(uint64_t*)0x7fff001fee20 = v4588;

    // 0x1428ba6cf: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t439;
    *(uint8_t*)0x7fff001fecf6 = t440;
    *(uint8_t*)0x7fff001fecf5 = t441;
    *(uint8_t*)0x7fff001fecf4 = t442;
    *(uint8_t*)0x7fff001fecf3 = t443;
    *(uint8_t*)0x7fff001fecf2 = t444;
    *(uint8_t*)0x7fff001fecf1 = t445;
    *(uint64_t*)0x7fff001fecf0 = v4601;

    // 0x1428ba6da: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t446;
    *(uint8_t*)0x7fff001fed66 = t447;
    *(uint8_t*)0x7fff001fed65 = t448;
    *(uint8_t*)0x7fff001fed64 = t449;
    *(uint8_t*)0x7fff001fed63 = t450;
    *(uint8_t*)0x7fff001fed62 = t451;
    *(uint8_t*)0x7fff001fed61 = t452;
    *(uint64_t*)0x7fff001fed60 = v4614;

    // 0x1428ba6e8: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v4627;

    // 0x1428ba6f6: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t453;
    *(uint8_t*)0x7fff001fecee = t454;
    *(uint8_t*)0x7fff001feced = t455;
    *(uint8_t*)0x7fff001fecec = t456;
    *(uint8_t*)0x7fff001feceb = t457;
    *(uint8_t*)0x7fff001fecea = t458;
    *(uint8_t*)0x7fff001fece9 = t459;
    *(uint64_t*)0x7fff001fece8 = v4640;

    // 0x1428ba704: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t460;
    *(uint8_t*)0x7fff001fedee = t461;
    *(uint8_t*)0x7fff001feded = t462;
    *(uint8_t*)0x7fff001fedec = t463;
    *(uint8_t*)0x7fff001fedeb = t464;
    *(uint8_t*)0x7fff001fedea = t465;
    *(uint8_t*)0x7fff001fede9 = t466;
    *(uint64_t*)0x7fff001fede8 = v4653;

    // 0x1428ba708: mov ecx, dword ptr [rax + 0x158]
    *(bytes<0>*)<sym> = t467;

    // 0x1428ba70e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t468;
    *(uint8_t*)0x7fff001fedd6 = t469;
    *(uint8_t*)0x7fff001fedd5 = t470;
    *(uint8_t*)0x7fff001fedd4 = t471;
    *(uint8_t*)0x7fff001fedd3 = t387;
    *(uint8_t*)0x7fff001fedd2 = t388;
    *(uint8_t*)0x7fff001fedd1 = t389;
    *(uint64_t*)0x7fff001fedd0 = v4667;

    // 0x1428ba719: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t472;
    *(uint8_t*)0x7fff001fecd6 = t473;
    *(uint8_t*)0x7fff001fecd5 = t474;
    *(uint8_t*)0x7fff001fecd4 = t475;
    *(uint8_t*)0x7fff001fecd3 = t476;
    *(uint8_t*)0x7fff001fecd2 = t477;
    *(uint8_t*)0x7fff001fecd1 = t478;
    *(uint64_t*)0x7fff001fecd0 = v4680;

    // 0x1428ba72e: mov qword ptr [rax + rcx], r8
    *(uint8_t*)0x7fff001fecaf = t425;
    *(uint8_t*)0x7fff001fecae = t426;
    *(uint8_t*)0x7fff001fecad = t427;
    *(uint8_t*)0x7fff001fecac = t428;
    *(uint8_t*)0x7fff001fecab = t429;
    *(uint8_t*)0x7fff001fecaa = t430;
    *(uint8_t*)0x7fff001feca9 = t431;
    *(uint64_t*)0x7fff001feca8 = v3731;

    // 0x1428ba785: mov dword ptr [r10 + rcx], eax
    *(uint8_t*)0x7fff001fecab = 0xef;
    *(uint8_t*)0x7fff001fecaa = 0x5b;
    *(uint8_t*)0x7fff001feca9 = 0x7c;
    *(uint32_t*)0x7fff001feca8 = 0xef5b7c10;

    // 0x1428ba96c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5336;

    // 0x1428ba9b3: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0x79;
    *(uint64_t*)0x7fff001ff008 = v5090;

    // 0x1428ba9cb: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbdfd2878cd2245c5;

    // 0x1428ba9d9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5463;

    // 0x1428ba9f2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5498;

    // 0x1428baa18: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5546;

    // 0x1428baa52: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t479;
    *(uint8_t*)0x7fff001feda6 = t480;
    *(uint8_t*)0x7fff001feda5 = t481;
    *(uint8_t*)0x7fff001feda4 = t482;
    *(uint8_t*)0x7fff001feda3 = t483;
    *(uint8_t*)0x7fff001feda2 = t484;
    *(uint8_t*)0x7fff001feda1 = t485;
    *(uint64_t*)0x7fff001feda0 = v5619;

    // 0x1428baaf0: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x20;
    *(uint8_t*)0x7fff001fed9e = 0xd0;
    *(uint8_t*)0x7fff001fed9d = 0xe;
    *(uint8_t*)0x7fff001fed9c = 0x31;
    *(uint8_t*)0x7fff001fed9b = 0x95;
    *(uint8_t*)0x7fff001fed9a = 0xb4;
    *(uint8_t*)0x7fff001fed99 = 0x54;
    *(uint64_t*)0x7fff001fed98 = v5806;

    // 0x1428baba7: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6026;

    // 0x1428babb3: mov eax, edx
    *(bytes<0>*)<sym> = t486;

    // 0x1428babb5: and eax, esi
    *(bytes<0>*)<sym> = t487;

    // 0x1428babb9: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = t488;
    *(uint8_t*)0x7fff001fedc2 = t489;
    *(uint8_t*)0x7fff001fedc1 = t490;
    *(uint32_t*)0x7fff001fedc0 = v6052;

    // 0x1428babc1: mov eax, edx
    *(bytes<0>*)<sym> = t486;

    // 0x1428babc3: and eax, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x1428babc5: add eax, eax
    *(bytes<0>*)<sym> = t492;

    // 0x1428babc7: add ecx, edx
    *(bytes<0>*)<sym> = t493;

    // 0x1428babc9: and ecx, esi
    *(bytes<0>*)<sym> = t494;

    // 0x1428babcb: neg eax
    *(bytes<0>*)<sym> = t495;

    // 0x1428babcd: lea r8d, [rdx + rax]
    *(bytes<0>*)<sym> = t496;

    // 0x1428babd1: add r8d, 0x2799a1b
    *(bytes<0>*)<sym> = t497;

    // 0x1428babdd: and r8d, eax
    *(bytes<0>*)<sym> = t498;

    // 0x1428babe7: mov esi, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x1428babed: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t500;
    *(uint8_t*)0x7fff001fedbe = t501;
    *(uint8_t*)0x7fff001fedbd = t502;
    *(uint8_t*)0x7fff001fedbc = t503;
    *(uint8_t*)0x7fff001fedbb = t504;
    *(uint8_t*)0x7fff001fedba = t505;
    *(uint8_t*)0x7fff001fedb9 = t506;
    *(uint64_t*)0x7fff001fedb8 = v6141;

    // 0x1428babf1: and esi, eax
    *(bytes<0>*)<sym> = t507;

    // 0x1428babf6: mov dword ptr [rbp - 0xac], esi
    *(uint8_t*)0x7fff001fed87 = t508;
    *(uint8_t*)0x7fff001fed86 = t509;
    *(uint8_t*)0x7fff001fed85 = t510;
    *(uint8_t*)0x7fff001fed84 = t511;
    *(uint32_t*)0x7fff001fed84 = v6164;

    // 0x1428bac0b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t512;
    *(uint8_t*)0x7fff001fedb6 = t513;
    *(uint8_t*)0x7fff001fedb5 = t514;
    *(uint8_t*)0x7fff001fedb4 = t515;
    *(uint8_t*)0x7fff001fedb3 = t516;
    *(uint8_t*)0x7fff001fedb2 = t517;
    *(uint8_t*)0x7fff001fedb1 = t518;
    *(uint64_t*)0x7fff001fedb0 = v6187;

    // 0x1428bac0f: mov edx, eax
    *(bytes<0>*)<sym> = t519;

    // 0x1428bac11: and edx, 0x6460f4c
    *(bytes<0>*)<sym> = t520;

    // 0x1428bac19: cmp r8d, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x1428bac1f: cmp ecx, edi
    *(bytes<0>*)<sym> = t522;

    // 0x1428bac21: mov ecx, r14d
    *(bytes<0>*)<sym> = t523;

    // 0x1428bac24: adc ecx, 0x72307a6
    *(bytes<0>*)<sym> = t524;

    // 0x1428bac2c: sub esi, edx
    *(bytes<0>*)<sym> = t525;

    // 0x1428bac2e: sub esi, eax
    *(bytes<0>*)<sym> = t526;

    // 0x1428bac39: and edi, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x1428bac45: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t528;
    *(uint8_t*)0x7fff001fecfe = t529;
    *(uint8_t*)0x7fff001fecfd = t530;
    *(uint8_t*)0x7fff001fecfc = t531;
    *(uint8_t*)0x7fff001fecfb = t532;
    *(uint8_t*)0x7fff001fecfa = t533;
    *(uint8_t*)0x7fff001fecf9 = t534;
    *(uint64_t*)0x7fff001fecf8 = v6299;

    // 0x1428bac53: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t535;
    *(uint8_t*)0x7fff001fedce = t536;
    *(uint8_t*)0x7fff001fedcd = t537;
    *(uint8_t*)0x7fff001fedcc = t538;
    *(uint8_t*)0x7fff001fedcb = t539;
    *(uint8_t*)0x7fff001fedca = t540;
    *(uint8_t*)0x7fff001fedc9 = t541;
    *(uint64_t*)0x7fff001fedc8 = v6321;

    // 0x1428bac57: and esi, 0x3dd
    *(bytes<0>*)<sym> = t542;

    // 0x1428bac5d: and ecx, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x1428bac61: cmp edi, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x1428bac66: or edx, eax
    *(bytes<0>*)<sym> = t545;

    // 0x1428bac68: neg edx
    *(bytes<0>*)<sym> = t546;

    // 0x1428bac6c: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t547;

    // 0x1428bac76: and edi, eax
    *(bytes<0>*)<sym> = t548;

    // 0x1428bac78: or edi, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x1428bac7a: add edi, esi
    *(bytes<0>*)<sym> = t550;

    // 0x1428bac7c: cmp ecx, r10d
    *(bytes<0>*)<sym> = t551;

    // 0x1428bac7f: mov edx, r14d
    *(bytes<0>*)<sym> = t552;

    // 0x1428bac86: sub edx, edi
    *(bytes<0>*)<sym> = t553;

    // 0x1428bac88: add edx, 0x3ee
    *(bytes<0>*)<sym> = t554;

    // 0x1428bad92: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t555;
    *(uint8_t*)0x7fff001fed06 = t556;
    *(uint8_t*)0x7fff001fed05 = t557;
    *(uint8_t*)0x7fff001fed04 = t558;
    *(uint8_t*)0x7fff001fed03 = t559;
    *(uint8_t*)0x7fff001fed02 = t560;
    *(uint8_t*)0x7fff001fed01 = t561;
    *(uint64_t*)0x7fff001fed00 = v6532;

    // 0x1428badab: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6782;

    // 0x1428bae00: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t562;
    *(uint8_t*)0x7fff001fedee = t563;
    *(uint8_t*)0x7fff001feded = t564;
    *(uint8_t*)0x7fff001fedec = t565;
    *(uint8_t*)0x7fff001fedeb = t566;
    *(uint8_t*)0x7fff001fedea = t567;
    *(uint8_t*)0x7fff001fede9 = t568;
    *(uint64_t*)0x7fff001fede8 = v6849;

    // 0x1428bae4f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t569;
    *(uint8_t*)0x7fff001fee26 = t570;
    *(uint8_t*)0x7fff001fee25 = t571;
    *(uint8_t*)0x7fff001fee24 = t572;
    *(uint8_t*)0x7fff001fee23 = t573;
    *(uint8_t*)0x7fff001fee22 = t574;
    *(uint8_t*)0x7fff001fee21 = t575;
    *(uint64_t*)0x7fff001fee20 = v7037;

    // 0x1428bae7b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x31;
    *(uint8_t*)0x7fff001fed09 = 0xd0;
    *(uint64_t*)0x7fff001fed08 = v7079;

    // 0x1428bae9f: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v7117;

    // 0x1428baeba: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xaa;
    *(uint8_t*)0x7fff001fed1e = 0x1e;
    *(uint8_t*)0x7fff001fed1d = 0xf2;
    *(uint8_t*)0x7fff001fed1c = 0x1c;
    *(uint8_t*)0x7fff001fed1b = 0x4b;
    *(uint8_t*)0x7fff001fed1a = 0xb5;
    *(uint8_t*)0x7fff001fed19 = 0xb9;
    *(uint64_t*)0x7fff001fed18 = v7147;

    // 0x1428baece: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xc2;
    *(uint8_t*)0x7fff001fed16 = 0x6d;
    *(uint8_t*)0x7fff001fed15 = 0xe4;
    *(uint8_t*)0x7fff001fed14 = 0x4b;
    *(uint8_t*)0x7fff001fed13 = 0xf1;
    *(uint8_t*)0x7fff001fed12 = 0x97;
    *(uint8_t*)0x7fff001fed11 = 0x7d;
    *(uint64_t*)0x7fff001fed10 = v7167;

    // 0x1428baf22: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t576;
    *(uint8_t*)0x7fff001fed26 = t577;
    *(uint8_t*)0x7fff001fed25 = t578;
    *(uint8_t*)0x7fff001fed24 = t579;
    *(uint8_t*)0x7fff001fed23 = t580;
    *(uint8_t*)0x7fff001fed22 = t581;
    *(uint8_t*)0x7fff001fed21 = t582;
    *(uint64_t*)0x7fff001fed20 = v7272;

    // 0x1428baf31: mov ecx, r15d
    *(bytes<0>*)<sym> = t583;

    // 0x1428baf34: and ecx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x1428baf36: add ecx, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x1428baf38: lea edx, [r12 + rax]
    *(bytes<0>*)<sym> = t586;

    // 0x1428baf41: and edx, esi
    *(bytes<0>*)<sym> = t587;

    // 0x1428baf43: neg ecx
    *(bytes<0>*)<sym> = t588;

    // 0x1428baf45: lea r10d, [r12 + rcx]
    *(bytes<0>*)<sym> = t589;

    // 0x1428baf49: add r10d, 0x1aacb3b2
    *(bytes<0>*)<sym> = t590;

    // 0x1428baf50: and r10d, esi
    *(bytes<0>*)<sym> = t591;

    // 0x1428baf5e: and edi, 0x3b88f4e4
    *(bytes<0>*)<sym> = t592;

    // 0x1428baf66: cmp edx, eax
    *(bytes<0>*)<sym> = t593;

    // 0x1428baf6d: cmp r10d, edx
    *(bytes<0>*)<sym> = t594;

    // 0x1428baf73: add r12d, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x1428baf7b: lea r14d, [r12 + rbx]
    *(bytes<0>*)<sym> = t596;

    // 0x1428baf82: and edx, esi
    *(bytes<0>*)<sym> = t597;

    // 0x1428baf84: sub r14d, edi
    *(bytes<0>*)<sym> = t598;

    // 0x1428baf87: sub r14d, eax
    *(bytes<0>*)<sym> = t599;

    // 0x1428baf8a: and esi, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x1428bafa3: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = t601;

    // 0x1428bafb1: cmp edx, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x1428bafba: or edi, eax
    *(bytes<0>*)<sym> = t603;

    // 0x1428bafbc: neg edi
    *(bytes<0>*)<sym> = t604;

    // 0x1428bafbe: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t605;

    // 0x1428bafc9: cmp esi, edx
    *(bytes<0>*)<sym> = t606;

    // 0x1428bafe9: movzx ecx, r12b
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x1428bb086: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7809;

    // 0x1428bb08a: movzx ecx, r8b
    *(bytes<0>*)<sym> = t609;
    *(bytes<0>*)<sym> = t610;

    // 0x1428bb0a8: mov eax, r12d
    *(bytes<0>*)<sym> = t611;

    // 0x1428bb0ab: and eax, esi
    *(bytes<0>*)<sym> = t612;

    // 0x1428bb0ad: add eax, eax
    *(bytes<0>*)<sym> = t613;

    // 0x1428bb0af: add esi, r12d
    *(bytes<0>*)<sym> = t614;

    // 0x1428bb0b7: and esi, edx
    *(bytes<0>*)<sym> = t615;

    // 0x1428bb0b9: neg eax
    *(bytes<0>*)<sym> = t616;

    // 0x1428bb0bb: lea r8d, [r12 + rax]
    *(bytes<0>*)<sym> = t617;

    // 0x1428bb0bf: add r8d, 0x27d91df
    *(bytes<0>*)<sym> = t618;

    // 0x1428bb0c6: and r8d, edx
    *(bytes<0>*)<sym> = t619;

    // 0x1428bb0d2: and edi, 0x17e6fa
    *(bytes<0>*)<sym> = t620;

    // 0x1428bb0da: cmp r8d, esi
    *(bytes<0>*)<sym> = t621;

    // 0x1428bb0e0: cmp esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t622;

    // 0x1428bb0e7: adc eax, 0xbf37d
    *(bytes<0>*)<sym> = t623;

    // 0x1428bb0ee: sub esi, edi
    *(bytes<0>*)<sym> = t624;

    // 0x1428bb0f3: sub esi, edx
    *(bytes<0>*)<sym> = t625;

    // 0x1428bb0fe: and edi, ebx
    *(bytes<0>*)<sym> = t626;

    // 0x1428bb100: and eax, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x1428bb106: and r11d, 0x2ba
    *(bytes<0>*)<sym> = t628;

    // 0x1428bb10f: or r9d, edx
    *(bytes<0>*)<sym> = t629;

    // 0x1428bb116: and esi, edx
    *(bytes<0>*)<sym> = t630;

    // 0x1428bb11a: cmp edi, eax
    *(bytes<0>*)<sym> = t631;

    // 0x1428bb11f: or edx, esi
    *(bytes<0>*)<sym> = t632;

    // 0x1428bb121: or edx, r11d
    *(bytes<0>*)<sym> = t633;

    // 0x1428bb124: cmp eax, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t634;

    // 0x1428bb135: mov qword ptr [rdi], rsi
    *(uint64_t*)0x7fff001fee40 = v8102;

    // 0x1428bb13c: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t635;
    *(uint8_t*)0x7fff001fee4e = t636;
    *(uint8_t*)0x7fff001fee4d = t637;
    *(uint8_t*)0x7fff001fee4c = t638;
    *(uint8_t*)0x7fff001fee4b = t639;
    *(uint8_t*)0x7fff001fee4a = t640;
    *(uint8_t*)0x7fff001fee49 = t641;
    *(uint64_t*)0x7fff001fee48 = v8115;

    // 0x1428bb140: mov qword ptr [rdi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t642;
    *(uint8_t*)0x7fff001fee76 = t643;
    *(uint8_t*)0x7fff001fee75 = t644;
    *(uint8_t*)0x7fff001fee74 = t645;
    *(uint8_t*)0x7fff001fee73 = t646;
    *(uint8_t*)0x7fff001fee72 = t647;
    *(uint8_t*)0x7fff001fee71 = t648;
    *(uint64_t*)0x7fff001fee70 = v7731;

    // 0x1428bb14f: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t649;
    *(uint8_t*)0x7fff001fee96 = t650;
    *(uint8_t*)0x7fff001fee95 = t651;
    *(uint8_t*)0x7fff001fee94 = t652;
    *(uint8_t*)0x7fff001fee93 = t653;
    *(uint8_t*)0x7fff001fee92 = t654;
    *(uint8_t*)0x7fff001fee91 = t655;
    *(uint64_t*)0x7fff001fee90 = v7842;

    // 0x1428bb153: sub esi, edx
    *(bytes<0>*)<sym> = t656;

    // 0x1428bb162: add esi, 0x35d
    *(bytes<0>*)<sym> = t657;

    // 0x1428bb19b: mov qword ptr [rdi + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t658;
    *(uint8_t*)0x7fff001feece = t659;
    *(uint8_t*)0x7fff001feecd = t660;
    *(uint8_t*)0x7fff001feecc = t661;
    *(uint8_t*)0x7fff001feecb = t662;
    *(uint8_t*)0x7fff001feeca = t663;
    *(uint8_t*)0x7fff001feec9 = t664;
    *(uint64_t*)0x7fff001feec8 = v8245;

    // 0x1428bb1da: mov qword ptr [rdi + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t665;
    *(uint8_t*)0x7fff001fef2e = t666;
    *(uint8_t*)0x7fff001fef2d = t667;
    *(uint8_t*)0x7fff001fef2c = t668;
    *(uint8_t*)0x7fff001fef2b = t669;
    *(uint8_t*)0x7fff001fef2a = t670;
    *(uint8_t*)0x7fff001fef29 = t671;
    *(uint64_t*)0x7fff001fef28 = v8307;

    // 0x1428bb222: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8371;

    // 0x1428bb347: mov qword ptr [r12 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v8681;

    // 0x1428bb356: mov qword ptr [r12 + 0x128], rdi
    *(uint64_t*)0x7fff001fef68 = v8702;

    // 0x1428bb377: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t672;
    *(uint8_t*)0x7fff001fef96 = t673;
    *(uint8_t*)0x7fff001fef95 = t674;
    *(uint8_t*)0x7fff001fef94 = t675;
    *(uint8_t*)0x7fff001fef93 = t676;
    *(uint8_t*)0x7fff001fef92 = t677;
    *(uint8_t*)0x7fff001fef91 = t678;
    *(uint64_t*)0x7fff001fef90 = v8745;

    // 0x1428bb3d3: mov qword ptr [r12 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v8874;

    // 0x1428bb41d: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8957;

    // 0x14045b695: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x14045b699;

    // 0x1404634ec: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1404634f1;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t679;
    *(uint8_t*)0x7fff001fee3e = t680;
    *(uint8_t*)0x7fff001fee3d = t681;
    *(uint8_t*)0x7fff001fee3c = t682;
    *(uint8_t*)0x7fff001fee3b = t683;
    *(uint8_t*)0x7fff001fee3a = t684;
    *(uint8_t*)0x7fff001fee39 = t685;
    *(uint64_t*)0x7fff001fee38 = v9170;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t686;
    *(uint8_t*)0x7fff001fee66 = t687;
    *(uint8_t*)0x7fff001fee65 = t688;
    *(uint8_t*)0x7fff001fee64 = t689;
    *(uint8_t*)0x7fff001fee63 = t690;
    *(uint8_t*)0x7fff001fee62 = t691;
    *(uint8_t*)0x7fff001fee61 = t692;
    *(uint64_t*)0x7fff001fee60 = v9176;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v9180;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t693;
    *(uint8_t*)0x7fff001fee86 = t694;
    *(uint8_t*)0x7fff001fee85 = t695;
    *(uint8_t*)0x7fff001fee84 = t696;
    *(uint8_t*)0x7fff001fee83 = t697;
    *(uint8_t*)0x7fff001fee82 = t698;
    *(uint8_t*)0x7fff001fee81 = t699;
    *(uint64_t*)0x7fff001fee80 = v9182;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t700;
    *(uint8_t*)0x7fff001feebe = t701;
    *(uint8_t*)0x7fff001feebd = t702;
    *(uint8_t*)0x7fff001feebc = t703;
    *(uint8_t*)0x7fff001feebb = t704;
    *(uint8_t*)0x7fff001feeba = t705;
    *(uint8_t*)0x7fff001feeb9 = t706;
    *(uint64_t*)0x7fff001feeb8 = v9190;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v9202;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9456;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v9470;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9504;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9517;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t707;
    *(uint8_t*)0x7fff001fee1e = t708;
    *(uint8_t*)0x7fff001fee1d = t709;
    *(uint8_t*)0x7fff001fee1c = t710;
    *(uint8_t*)0x7fff001fee1b = t711;
    *(uint8_t*)0x7fff001fee1a = t712;
    *(uint8_t*)0x7fff001fee19 = t713;
    *(uint64_t*)0x7fff001fee18 = v9220;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9579;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t714;
    *(uint8_t*)0x7fff001fef1e = t715;
    *(uint8_t*)0x7fff001fef1d = t716;
    *(uint8_t*)0x7fff001fef1c = t717;
    *(uint8_t*)0x7fff001fef1b = t718;
    *(uint8_t*)0x7fff001fef1a = t719;
    *(uint8_t*)0x7fff001fef19 = t720;
    *(uint64_t*)0x7fff001fef18 = v9200;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v9595;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t721;
    *(uint8_t*)0x7fff001fef2e = t722;
    *(uint8_t*)0x7fff001fef2d = t723;
    *(uint8_t*)0x7fff001fef2c = t724;
    *(uint8_t*)0x7fff001fef2b = t725;
    *(uint8_t*)0x7fff001fef2a = t726;
    *(uint8_t*)0x7fff001fef29 = t727;
    *(uint64_t*)0x7fff001fef28 = v9204;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t728;
    *(uint8_t*)0x7fff001fef36 = t729;
    *(uint8_t*)0x7fff001fef35 = t730;
    *(uint8_t*)0x7fff001fef34 = t731;
    *(uint8_t*)0x7fff001fef33 = t732;
    *(uint8_t*)0x7fff001fef32 = t733;
    *(uint8_t*)0x7fff001fef31 = t734;
    *(uint64_t*)0x7fff001fef30 = v9206;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v9208;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t735;
    *(uint8_t*)0x7fff001fef56 = t736;
    *(uint8_t*)0x7fff001fef55 = t737;
    *(uint8_t*)0x7fff001fef54 = t738;
    *(uint8_t*)0x7fff001fef53 = t739;
    *(uint8_t*)0x7fff001fef52 = t740;
    *(uint8_t*)0x7fff001fef51 = t741;
    *(uint64_t*)0x7fff001fef50 = v9212;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v9214;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t742;
    *(uint8_t*)0x7fff001fef86 = t743;
    *(uint8_t*)0x7fff001fef85 = t744;
    *(uint8_t*)0x7fff001fef84 = t745;
    *(uint8_t*)0x7fff001fef83 = t746;
    *(uint8_t*)0x7fff001fef82 = t747;
    *(uint8_t*)0x7fff001fef81 = t748;
    *(uint64_t*)0x7fff001fef80 = v9592;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t749;
    *(uint8_t*)0x7fff001fef8e = t750;
    *(uint8_t*)0x7fff001fef8d = t751;
    *(uint8_t*)0x7fff001fef8c = t752;
    *(uint8_t*)0x7fff001fef8b = t753;
    *(uint8_t*)0x7fff001fef8a = t754;
    *(uint8_t*)0x7fff001fef89 = t755;
    *(uint64_t*)0x7fff001fef88 = v9222;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9226;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x1423533a9: mov qword ptr [r12 + 0x190], 0xffffffffffffff88
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff88;

    // 0x1423533bc: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x40;
    *(uint8_t*)0x7fff001fefd2 = 0x42;
    *(uint8_t*)0x7fff001fefd1 = 0xbb;
    *(uint64_t*)0x7fff001fefd0 = v9895;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9917;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t756;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v9283;
    *(uint8_t*)0x7fff001fedce = v9284;
    *(uint8_t*)0x7fff001fedcd = v9285;
    *(uint8_t*)0x7fff001fedcc = v9286;
    *(uint8_t*)0x7fff001fedcb = v9287;
    *(uint8_t*)0x7fff001fedca = v9288;
    *(uint8_t*)0x7fff001fedc9 = v9289;
    *(uint8_t*)0x7fff001fedc7 = v9264;
    *(uint8_t*)0x7fff001fedc6 = v9265;
    *(uint8_t*)0x7fff001fedc5 = v9266;
    *(uint8_t*)0x7fff001fedc4 = v9267;
    *(uint8_t*)0x7fff001fedc3 = v9268;
    *(uint8_t*)0x7fff001fedc2 = v9269;
    *(uint8_t*)0x7fff001fedc1 = v9270;
    *(uint128_t*)0x7fff001fedc0 = v9950;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t757;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v9313;
    *(uint8_t*)0x7fff001fedee = v9314;
    *(uint8_t*)0x7fff001feded = v9315;
    *(uint8_t*)0x7fff001fedec = v9316;
    *(uint8_t*)0x7fff001fedeb = v9317;
    *(uint8_t*)0x7fff001fedea = v9318;
    *(uint8_t*)0x7fff001fede9 = v9319;
    *(uint8_t*)0x7fff001fede7 = v9294;
    *(uint8_t*)0x7fff001fede6 = v9295;
    *(uint8_t*)0x7fff001fede5 = v9296;
    *(uint8_t*)0x7fff001fede4 = v9297;
    *(uint8_t*)0x7fff001fede3 = v9298;
    *(uint8_t*)0x7fff001fede2 = v9299;
    *(uint8_t*)0x7fff001fede1 = v9300;
    *(uint128_t*)0x7fff001fede0 = v10027;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t758;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v9354;
    *(uint8_t*)0x7fff001fee0e = v9355;
    *(uint8_t*)0x7fff001fee0d = v9356;
    *(uint8_t*)0x7fff001fee0c = v9357;
    *(uint8_t*)0x7fff001fee0b = v9358;
    *(uint8_t*)0x7fff001fee0a = v9359;
    *(uint8_t*)0x7fff001fee09 = v9360;
    *(uint8_t*)0x7fff001fee07 = v9343;
    *(uint8_t*)0x7fff001fee06 = v9344;
    *(uint8_t*)0x7fff001fee05 = v9345;
    *(uint8_t*)0x7fff001fee04 = v9346;
    *(uint8_t*)0x7fff001fee03 = v9347;
    *(uint8_t*)0x7fff001fee02 = v9348;
    *(uint8_t*)0x7fff001fee01 = v9349;
    *(uint128_t*)0x7fff001fee00 = v10104;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t759;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v9460;
    *(uint8_t*)0x7fff001fee4e = v9461;
    *(uint8_t*)0x7fff001fee4d = v9462;
    *(uint8_t*)0x7fff001fee4c = v9463;
    *(uint8_t*)0x7fff001fee4b = v9464;
    *(uint8_t*)0x7fff001fee4a = v9465;
    *(uint8_t*)0x7fff001fee49 = v9466;
    *(uint8_t*)0x7fff001fee47 = v9422;
    *(uint8_t*)0x7fff001fee46 = v9423;
    *(uint8_t*)0x7fff001fee45 = v9424;
    *(uint8_t*)0x7fff001fee44 = v9425;
    *(uint8_t*)0x7fff001fee43 = v9426;
    *(uint8_t*)0x7fff001fee42 = v9427;
    *(uint8_t*)0x7fff001fee41 = v9428;
    *(uint128_t*)0x7fff001fee40 = v10257;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint128_t*)0x7fff001fee60 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x3d;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t760;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v9650;
    *(uint8_t*)0x7fff001feeae = v9651;
    *(uint8_t*)0x7fff001feead = v9652;
    *(uint8_t*)0x7fff001feeac = v9653;
    *(uint8_t*)0x7fff001feeab = v9654;
    *(uint8_t*)0x7fff001feeaa = v9655;
    *(uint8_t*)0x7fff001feea9 = v9656;
    *(uint8_t*)0x7fff001feea7 = v9639;
    *(uint8_t*)0x7fff001feea6 = v9640;
    *(uint8_t*)0x7fff001feea5 = v9641;
    *(uint8_t*)0x7fff001feea4 = v9642;
    *(uint8_t*)0x7fff001feea3 = v9643;
    *(uint8_t*)0x7fff001feea2 = v9644;
    *(uint8_t*)0x7fff001feea1 = v9645;
    *(uint128_t*)0x7fff001feea0 = v10486;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t761;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9672;
    *(uint8_t*)0x7fff001feebe = v9673;
    *(uint8_t*)0x7fff001feebd = v9674;
    *(uint8_t*)0x7fff001feebc = v9675;
    *(uint8_t*)0x7fff001feebb = v9676;
    *(uint8_t*)0x7fff001feeba = v9677;
    *(uint8_t*)0x7fff001feeb9 = v9678;
    *(uint8_t*)0x7fff001feeb7 = v9661;
    *(uint8_t*)0x7fff001feeb6 = v9662;
    *(uint8_t*)0x7fff001feeb5 = v9663;
    *(uint8_t*)0x7fff001feeb4 = v9664;
    *(uint8_t*)0x7fff001feeb3 = v9665;
    *(uint8_t*)0x7fff001feeb2 = v9666;
    *(uint8_t*)0x7fff001feeb1 = v9667;
    *(uint128_t*)0x7fff001feeb0 = v10525;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t762;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v9713;
    *(uint8_t*)0x7fff001feede = v9714;
    *(uint8_t*)0x7fff001feedd = v9715;
    *(uint8_t*)0x7fff001feedc = v9716;
    *(uint8_t*)0x7fff001feedb = v9717;
    *(uint8_t*)0x7fff001feeda = v9718;
    *(uint8_t*)0x7fff001feed9 = v9719;
    *(uint8_t*)0x7fff001feed7 = v9694;
    *(uint8_t*)0x7fff001feed6 = v9695;
    *(uint8_t*)0x7fff001feed5 = v9696;
    *(uint8_t*)0x7fff001feed4 = v9697;
    *(uint8_t*)0x7fff001feed3 = v9698;
    *(uint8_t*)0x7fff001feed2 = v9699;
    *(uint8_t*)0x7fff001feed1 = v9700;
    *(uint128_t*)0x7fff001feed0 = v10602;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t763;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v9773;
    *(uint8_t*)0x7fff001fef0e = v9774;
    *(uint8_t*)0x7fff001fef0d = v9775;
    *(uint8_t*)0x7fff001fef0c = v9776;
    *(uint8_t*)0x7fff001fef0b = v9777;
    *(uint8_t*)0x7fff001fef0a = v9778;
    *(uint8_t*)0x7fff001fef09 = v9779;
    *(uint8_t*)0x7fff001fef07 = v9754;
    *(uint8_t*)0x7fff001fef06 = v9755;
    *(uint8_t*)0x7fff001fef05 = v9756;
    *(uint8_t*)0x7fff001fef04 = v9757;
    *(uint8_t*)0x7fff001fef03 = v9758;
    *(uint8_t*)0x7fff001fef02 = v9759;
    *(uint8_t*)0x7fff001fef01 = v9760;
    *(uint128_t*)0x7fff001fef00 = v10717;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t764;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v9803;
    *(uint8_t*)0x7fff001fef1e = v9804;
    *(uint8_t*)0x7fff001fef1d = v9805;
    *(uint8_t*)0x7fff001fef1c = v9806;
    *(uint8_t*)0x7fff001fef1b = v9807;
    *(uint8_t*)0x7fff001fef1a = v9808;
    *(uint8_t*)0x7fff001fef19 = v9809;
    *(uint8_t*)0x7fff001fef17 = v9784;
    *(uint8_t*)0x7fff001fef16 = v9785;
    *(uint8_t*)0x7fff001fef15 = v9786;
    *(uint8_t*)0x7fff001fef14 = v9787;
    *(uint8_t*)0x7fff001fef13 = v9788;
    *(uint8_t*)0x7fff001fef12 = v9789;
    *(uint8_t*)0x7fff001fef11 = v9790;
    *(uint128_t*)0x7fff001fef10 = v10756;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a4cfd5: mov qword ptr [rsi - 8], rdx
    *(uint8_t*)0x7fff001feff7 = t765;
    *(uint8_t*)0x7fff001feff6 = t766;
    *(uint8_t*)0x7fff001feff5 = t767;
    *(uint8_t*)0x7fff001feff4 = t768;
    *(uint8_t*)0x7fff001feff3 = t769;
    *(uint8_t*)0x7fff001feff2 = t770;
    *(uint8_t*)0x7fff001feff1 = t771;
    *(uint64_t*)0x7fff001feff0 = v10930;

    // 0x141a4cfd9: mov qword ptr [rsi - 0x10], r8
    *(uint8_t*)0x7fff001fefef = t772;
    *(uint8_t*)0x7fff001fefee = t773;
    *(uint8_t*)0x7fff001fefed = t774;
    *(uint8_t*)0x7fff001fefec = t775;
    *(uint8_t*)0x7fff001fefeb = t776;
    *(uint8_t*)0x7fff001fefea = t777;
    *(uint8_t*)0x7fff001fefe9 = t778;
    *(uint64_t*)0x7fff001fefe8 = v10938;

    // 0x141a4cfdd: mov qword ptr [rsi - 0x18], rdi
    *(uint8_t*)0x7fff001fefe7 = t779;
    *(uint8_t*)0x7fff001fefe6 = t780;
    *(uint8_t*)0x7fff001fefe5 = t781;
    *(uint8_t*)0x7fff001fefe4 = t782;
    *(uint8_t*)0x7fff001fefe3 = t783;
    *(uint8_t*)0x7fff001fefe2 = t784;
    *(uint8_t*)0x7fff001fefe1 = t785;
    *(uint64_t*)0x7fff001fefe0 = v10936;

    // 0x141a4cfe5: mov qword ptr [rsi - 0x20], 0xeac40ce
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0xe;
    *(uint8_t*)0x7fff001fefda = 0xac;
    *(uint8_t*)0x7fff001fefd9 = 0x40;
    *(uint64_t*)0x7fff001fefd8 = 0xeac40ce;

    // 0x141a4cfed: mov qword ptr [rax + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v10989;

    // 0x141a4cff8: mov qword ptr [rsi - 0x50], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x141a4d007: mov qword ptr [rsi - 0x70], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x2;
    *(uint8_t*)0x7fff001fef89 = 0x43;
    *(uint64_t*)0x7fff001fef88 = v11026;

    // 0x141a4d00b: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fedc7 = t786;
    *(uint8_t*)0x7fff001fedc6 = t787;
    *(uint8_t*)0x7fff001fedc5 = t788;
    *(uint8_t*)0x7fff001fedc4 = t789;
    *(uint8_t*)0x7fff001fedc3 = t790;
    *(uint8_t*)0x7fff001fedc2 = t791;
    *(uint8_t*)0x7fff001fedc1 = t792;
    *(uint64_t*)0x7fff001fedc0 = v10949;

    // 0x141a4d013: mov qword ptr [r12 + 0x28], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xef;
    *(uint64_t*)0x7fff001fede8 = v11050;

    // 0x141a4d018: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001fee47 = t793;
    *(uint8_t*)0x7fff001fee46 = t794;
    *(uint8_t*)0x7fff001fee45 = t795;
    *(uint8_t*)0x7fff001fee44 = t796;
    *(uint8_t*)0x7fff001fee43 = t797;
    *(uint8_t*)0x7fff001fee42 = t798;
    *(uint8_t*)0x7fff001fee41 = t799;
    *(uint64_t*)0x7fff001fee40 = v10928;

    // 0x141a4d02d: mov qword ptr [r12 + 0xe0], rsi
    *(uint8_t*)0x7fff001feea7 = t800;
    *(uint8_t*)0x7fff001feea6 = t801;
    *(uint8_t*)0x7fff001feea5 = t802;
    *(uint8_t*)0x7fff001feea4 = t803;
    *(uint8_t*)0x7fff001feea3 = t804;
    *(uint8_t*)0x7fff001feea2 = t805;
    *(uint8_t*)0x7fff001feea1 = t806;
    *(uint64_t*)0x7fff001feea0 = v11082;

    // 0x141a4d035: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001feeaf = t786;
    *(uint8_t*)0x7fff001feeae = t787;
    *(uint8_t*)0x7fff001feead = t788;
    *(uint8_t*)0x7fff001feeac = t789;
    *(uint8_t*)0x7fff001feeab = t790;
    *(uint8_t*)0x7fff001feeaa = t791;
    *(uint8_t*)0x7fff001feea9 = t792;
    *(uint64_t*)0x7fff001feea8 = v10949;

    // 0x141a4d03d: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xef;
    *(uint64_t*)0x7fff001fef28 = v11013;

    // 0x1403d51f4: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x3d;
    *(uint8_t*)0x7fff001fedb9 = 0x51;
    *(uint64_t*)0x7fff001fedb8 = 0x1403d51f9;

    // 0x1403d5201: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x3d;
    *(uint8_t*)0x7fff001fef79 = 0x52;
    *(uint64_t*)0x7fff001fef78 = 0x1403d5205;

    // 0x140024387: push r15
    *(uint8_t*)0x7fff001fef77 = t807;
    *(uint8_t*)0x7fff001fef76 = t808;
    *(uint8_t*)0x7fff001fef75 = t809;
    *(uint8_t*)0x7fff001fef74 = t810;
    *(uint8_t*)0x7fff001fef73 = t811;
    *(uint8_t*)0x7fff001fef72 = t812;
    *(uint8_t*)0x7fff001fef71 = t813;
    *(uint64_t*)0x7fff001fef70 = v11181;

    // 0x140024389: push r14
    *(uint8_t*)0x7fff001fef6f = t814;
    *(uint8_t*)0x7fff001fef6e = t815;
    *(uint8_t*)0x7fff001fef6d = t816;
    *(uint8_t*)0x7fff001fef6c = t817;
    *(uint8_t*)0x7fff001fef6b = t818;
    *(uint8_t*)0x7fff001fef6a = t819;
    *(uint8_t*)0x7fff001fef69 = t820;
    *(uint64_t*)0x7fff001fef68 = v11157;

    // 0x14002438b: push rsi
    *(uint8_t*)0x7fff001fef67 = t821;
    *(uint8_t*)0x7fff001fef66 = t822;
    *(uint8_t*)0x7fff001fef65 = t823;
    *(uint8_t*)0x7fff001fef64 = t824;
    *(uint8_t*)0x7fff001fef63 = t825;
    *(uint8_t*)0x7fff001fef62 = t826;
    *(uint8_t*)0x7fff001fef61 = t827;
    *(uint64_t*)0x7fff001fef60 = v11165;

    // 0x14002438c: push rdi
    *(uint8_t*)0x7fff001fef5f = t828;
    *(uint8_t*)0x7fff001fef5e = t829;
    *(uint8_t*)0x7fff001fef5d = t830;
    *(uint8_t*)0x7fff001fef5c = t831;
    *(uint8_t*)0x7fff001fef5b = t832;
    *(uint8_t*)0x7fff001fef5a = t833;
    *(uint8_t*)0x7fff001fef59 = t834;
    *(uint64_t*)0x7fff001fef58 = v11197;

    // 0x14002438d: push rbx
    *(uint8_t*)0x7fff001fef57 = t835;
    *(uint8_t*)0x7fff001fef56 = t836;
    *(uint8_t*)0x7fff001fef55 = t837;
    *(uint8_t*)0x7fff001fef54 = t838;
    *(uint8_t*)0x7fff001fef53 = t839;
    *(uint8_t*)0x7fff001fef52 = t840;
    *(uint8_t*)0x7fff001fef51 = t841;
    *(uint64_t*)0x7fff001fef50 = v11195;

    // 0x1400243ca: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fef4f = t842;
    *(uint8_t*)0x7fff001fef4e = t843;
    *(uint8_t*)0x7fff001fef4d = t844;
    *(uint8_t*)0x7fff001fef4c = t845;
    *(uint8_t*)0x7fff001fef4b = t846;
    *(uint8_t*)0x7fff001fef4a = t847;
    *(uint8_t*)0x7fff001fef49 = t848;
    *(uint64_t*)0x7fff001fef48 = v11297;

    // 0x1400243cf: test rax, rax
    *(bytes<0>*)<sym> = v11297;

    // 0x1400243fd: mov word ptr [rdx], cx
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint16_t*)0x7fff001fef40 = 0x0;

    // 0x140024400: mov word ptr [rdx + 2], ax
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint16_t*)0x7fff001fef42 = 0x0;

    // 0x14002444c: call r10
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x2;
    *(uint8_t*)0x7fff001feef9 = 0x44;
    *(uint64_t*)0x7fff001feef8 = 0x14002444f;

    // 0xa1e0b37f7ecefff8: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t849;
    *(uint8_t*)0xcb96aa7e29d74bdc = t849;

    // 0xa1e0b37f7ecefffa: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t850;
    *(uint8_t*)0xcb96aa7e29d74bdc = t850;

    // 0xa1e0b37f7ecefffc: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t851;
    *(uint8_t*)0xcb96aa7e29d74bdc = t851;

    // 0xa1e0b37f7ecefffe: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t852;
    *(uint8_t*)0xcb96aa7e29d74bdc = t852;

    // 0xa1e0b37f7ecf0000: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t853;
    *(uint8_t*)0xcb96aa7e29d74bdc = t853;

    // 0xa1e0b37f7ecf0002: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t854;
    *(uint8_t*)0xcb96aa7e29d74bdc = t854;

    // 0xa1e0b37f7ecf0004: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t855;
    *(uint8_t*)0xcb96aa7e29d74bdc = t855;

    // 0xa1e0b37f7ecf0006: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t856;
    *(uint8_t*)0xcb96aa7e29d74bdc = t856;

    // 0xa1e0b37f7ecf0008: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t857;
    *(uint8_t*)0xcb96aa7e29d74bdc = t857;

    // 0xa1e0b37f7ecf000a: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t858;
    *(uint8_t*)0xcb96aa7e29d74bdc = t858;

    // 0xa1e0b37f7ecf000c: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t859;
    *(uint8_t*)0xcb96aa7e29d74bdc = t859;

    // 0xa1e0b37f7ecf000e: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t860;
    *(uint8_t*)0xcb96aa7e29d74bdc = t860;

    // 0xa1e0b37f7ecf0010: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t861;
    *(uint8_t*)0xcb96aa7e29d74bdc = t861;

    // 0xa1e0b37f7ecf0012: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t862;
    *(uint8_t*)0xcb96aa7e29d74bdc = t862;

    // 0xa1e0b37f7ecf0014: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t863;
    *(uint8_t*)0xcb96aa7e29d74bdc = t863;

    // 0xa1e0b37f7ecf0016: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t864;
    *(uint8_t*)0xcb96aa7e29d74bdc = t864;

    // 0xa1e0b37f7ecf0018: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t865;
    *(uint8_t*)0xcb96aa7e29d74bdc = t865;

    // 0xa1e0b37f7ecf001a: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t866;
    *(uint8_t*)0xcb96aa7e29d74bdc = t866;

    // 0xa1e0b37f7ecf001c: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t867;
    *(uint8_t*)0xcb96aa7e29d74bdc = t867;

    // 0xa1e0b37f7ecf001e: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t868;
    *(uint8_t*)0xcb96aa7e29d74bdc = t868;

    // 0xa1e0b37f7ecf0020: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t869;
    *(uint8_t*)0xcb96aa7e29d74bdc = t869;

    // 0xa1e0b37f7ecf0022: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t870;
    *(uint8_t*)0xcb96aa7e29d74bdc = t870;

    // 0xa1e0b37f7ecf0024: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t871;
    *(uint8_t*)0xcb96aa7e29d74bdc = t871;

    // 0xa1e0b37f7ecf0026: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t872;
    *(uint8_t*)0xcb96aa7e29d74bdc = t872;

    // 0xa1e0b37f7ecf0028: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t873;
    *(uint8_t*)0xcb96aa7e29d74bdc = t873;

    // 0xa1e0b37f7ecf002a: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t874;
    *(uint8_t*)0xcb96aa7e29d74bdc = t874;

    // 0xa1e0b37f7ecf002c: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t875;
    *(uint8_t*)0xcb96aa7e29d74bdc = t875;

    // 0xa1e0b37f7ecf002e: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t876;
    *(uint8_t*)0xcb96aa7e29d74bdc = t876;

    // 0xa1e0b37f7ecf0030: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t877;
    *(uint8_t*)0xcb96aa7e29d74bdc = t877;

    // 0xa1e0b37f7ecf0032: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t878;
    *(uint8_t*)0xcb96aa7e29d74bdc = t878;

    // 0xa1e0b37f7ecf0034: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t879;
    *(uint8_t*)0xcb96aa7e29d74bdc = t879;

    // 0xa1e0b37f7ecf0036: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t880;
    *(uint8_t*)0xcb96aa7e29d74bdc = t880;

    // 0xa1e0b37f7ecf0038: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t881;
    *(uint8_t*)0xcb96aa7e29d74bdc = t881;

    // 0xa1e0b37f7ecf003a: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t882;
    *(uint8_t*)0xcb96aa7e29d74bdc = t882;

    // 0xa1e0b37f7ecf003c: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t883;
    *(uint8_t*)0xcb96aa7e29d74bdc = t883;

    // 0xa1e0b37f7ecf003e: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t884;
    *(uint8_t*)0xcb96aa7e29d74bdc = t884;

    // 0xa1e0b37f7ecf0040: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t885;
    *(uint8_t*)0xcb96aa7e29d74bdc = t885;

    // 0xa1e0b37f7ecf0042: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t886;
    *(uint8_t*)0xcb96aa7e29d74bdc = t886;

    // 0xa1e0b37f7ecf0044: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t887;
    *(uint8_t*)0xcb96aa7e29d74bdc = t887;

    // 0xa1e0b37f7ecf0046: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t888;
    *(uint8_t*)0xcb96aa7e29d74bdc = t888;

    // 0xa1e0b37f7ecf0048: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t889;
    *(uint8_t*)0xcb96aa7e29d74bdc = t889;
```
