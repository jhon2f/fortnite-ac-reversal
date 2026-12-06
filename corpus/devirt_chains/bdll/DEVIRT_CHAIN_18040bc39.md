# Devirtualized pseudocode — chain bdll_18040bc39

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040bc39` |
| seed | `0xe8e8caa7d6bf9d64` |
| insns_emulated | `1393` |
| expected_insns | `1332` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f8698` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1203 |
| raw mem_writes | 1704 |
| stmts after lifting | 2907 |
| constant-only writes before fold | 1472 |
| constant-only writes after fold  | 1472 |
| byte-stores coalesced | 183 |
| stmts killed by DCE | 1043 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3360 ^ v3358)
    t2 = (v3362 * v3358)
    t3 = (v3373 >> 0x3c)
    t4 = (v3382 >> 0x20)
    t5 = (v3384 >> (zext<64>(extract<7:0>(v3375)) & 0x3f))
    t6 = (v3400 ^ v3398)
    t7 = (v3402 * v3398)
    t8 = (v3413 >> 0x3c)
    t9 = (v3422 >> 0x20)
   t10 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t11 = (v3391 ^ v3369)
   t12 = (v3438 * v3358)
   t13 = (v3431 ^ v3409)
   t14 = (v3449 * v3398)
   t15 = (v3456 ^ v3445)
   t16 = (v3467 ^ v3460)
   t17 = (v3478 ^ v3476)
   t18 = (v3480 * v3476)
   t19 = (v3491 >> 0x3c)
   t20 = (v3500 >> 0x20)
   t21 = (v3502 >> (zext<64>(extract<7:0>(v3493)) & 0x3f))
   t22 = (v3509 ^ v3487)
   t23 = (v3516 * v3476)
   t24 = (v3523 ^ v3445)
   t25 = (v3534 ^ v3527)
   t26 = (v3536 | v3469)
   t27 = concat(extract<63:8>(v3460), ((v3582 == 1) ? 0x1 : 0x0))
   t28 = (v3588 ^ v3586)
   t29 = (v3590 * v3586)
   t30 = (v3601 >> 0x3c)
   t31 = (v3610 >> 0x20)
   t32 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t33 = (v3619 ^ v3597)
   t34 = (v3626 * v3586)
   t35 = (v3633 ^ v3445)
   t36 = concat(0x0, ((v3659 == 1) ? 0x1 : 0x0))
   t37 = (v3687 ^ v3685)
   t38 = (v3689 * v3685)
   t39 = (v3700 >> 0x3c)
   t40 = (v3709 >> 0x20)
   t41 = (v3711 >> (zext<64>(extract<7:0>(v3702)) & 0x3f))
   t42 = (v3718 ^ v3696)
   t43 = (v3725 * v3685)
   t44 = (v3732 ^ v3445)
   t45 = (v3783 + v3764)
   t46 = (v4369 ^ v4367)
   t47 = (v4371 * v4367)
   t48 = (v4382 >> 0x3c)
   t49 = (v4391 >> 0x20)
   t50 = (v4393 >> (zext<64>(extract<7:0>(v4384)) & 0x3f))
   t51 = (v4400 ^ v4378)
   t52 = (v4452 * v4367)
   t53 = (v4465 ^ v4463)
   t54 = (v4467 * v4463)
   t55 = (v4478 >> 0x3c)
   t56 = (v4487 >> 0x20)
   t57 = (v4489 >> (zext<64>(extract<7:0>(v4480)) & 0x3f))
   t58 = (v4496 ^ v4474)
   t59 = (v4503 * v4463)
   t60 = (v4510 ^ v4459)
   t61 = (v4523 ^ v4521)
   t62 = (v4525 * v4521)
   t63 = (v4536 >> 0x3c)
   t64 = (v4545 >> 0x20)
   t65 = (v4547 >> (zext<64>(extract<7:0>(v4538)) & 0x3f))
   t66 = (v4561 ^ v4514)
   t67 = (v4554 ^ v4532)
   t68 = (v4570 * v4521)
   t69 = (v4577 ^ v4459)
   t70 = (v4588 ^ v4581)
   t71 = (v4590 | v4563)
   t72 = concat(extract<63:8>(v4627), ((v4632 == 1) ? 0x1 : 0x0))
   t73 = (v4638 ^ v4636)
   t74 = (v4640 * v4636)
   t75 = (v4651 >> 0x3c)
   t76 = (v4660 >> 0x20)
   t77 = (v4662 >> (zext<64>(extract<7:0>(v4653)) & 0x3f))
   t78 = concat(extract<63:8>(v4627), 0x0)
   t79 = (v4669 ^ v4647)
   t80 = (v4698 * v4636)
   t81 = (v4705 ^ v4459)
   t82 = concat(0x0, ((v4731 == 1) ? 0x1 : 0x0))
   t83 = (v4746 ^ v4744)
   t84 = (v4748 * v4744)
   t85 = (v4759 >> 0x3c)
   t86 = (v4768 >> 0x20)
   t87 = (v4770 >> (zext<64>(extract<7:0>(v4761)) & 0x3f))
   t88 = (v4777 ^ v4755)
   t89 = (v4784 * v4744)
   t90 = (v4791 ^ v4459)
   t91 = (v4836 + v4828)
   t92 = (v4976 >> 0x28)
   t93 = (v4985 - v4978)
   t94 = (v4995 + v4978)
   t95 = zext<?>(v5009)
   t96 = zext<?>(v5012)
   t97 = zext<?>(v5020)
   t98 = zext<?>(v5025)
   t99 = zext<?>(v5033)
  t100 = zext<?>(v5042)
  t101 = zext<?>(v5051)
  t102 = zext<?>(v5060)
  t103 = (v3318 - v5068)
  t104 = (v5078 + v5068)
  t105 = concat(0x0, ((v5099 == 1) ? 0x1 : 0x0))
  t106 = concat(0x0, (((~(v5116) & ~(v5120)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v5124)
  t108 = zext<?>(v5127)
  t109 = (v5136 << 0x1f)
  t110 = (v5061 | v5138)
  t111 = zext<?>(v5152)
  t112 = zext<?>(v5160)
  t113 = zext<?>(v5163)
  t114 = concat(extract<63:8>(v4709), ((v5170 == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, (((v5099 == 1) ? 0x1 : 0x0) & ((v5170 == 1) ? 0x1 : 0x0)))
  t116 = concat(extract<63:8>(v4999), (((~(v5183) & ~(v5187)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5228)
  t118 = concat(extract<63:8>(v5128), ((v5235 == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, ((((~(v5116) & ~(v5120)) == 1) ? 0x1 : 0x0) & ((v5235 == 1) ? 0x1 : 0x0)))
  t120 = concat(0x0, (((((~(v5116) & ~(v5120)) == 1) ? 0x1 : 0x0) & ((v5235 == 1) ? 0x1 : 0x0)) | (((~(v5183) & ~(v5187)) == 1) ? 0x1 : 0x0)))
  t121 = concat(0x0, ((((v5099 == 1) ? 0x1 : 0x0) & ((v5170 == 1) ? 0x1 : 0x0)) - (((((~(v5116) & ~(v5120)) == 1) ? 0x1 : 0x0) & ((v5235 == 1) ? 0x1 : 0x0)) | (((~(v5183) & ~(v5187)) == 1) ? 0x1 : 0x0))))
  t122 = (v5261 & v5145)
  t123 = zext<?>(v5271)
  t124 = (v5272 << 0x3e)
  t125 = (v5263 | v5274)
  t126 = -(v5068)
  t127 = (v5298 + v5068)
  t128 = (v5068 - v5281)
  t129 = (v5320 + v5281)
  t130 = (v5354 - v5347)
  t131 = (v5364 + v5356)
  t132 = (v5380 + v5374)
  t133 = (v5478 + v5470)
  t134 = (v4795 + v3877)
  t135 = (v5501 - v5420)
  t136 = (v5529 + v5521)
  t137 = zext<?>(v5864)
  t138 = zext<?>(v5985)
  t139 = zext<?>(v6016)
  t140 = zext<?>(v6107)
  t141 = zext<?>(v6198)
  t142 = zext<?>(v6229)
  t143 = zext<?>(v6260)
  t144 = zext<?>(v6321)
  t145 = zext<?>(v6352)
  t146 = zext<?>(v6473)
  t147 = zext<?>(v6564)
  t148 = (v6830 ^ v6828)
  t149 = (v6832 * v6828)
  t150 = (v6843 >> 0x3c)
  t151 = (v6852 >> 0x20)
  t152 = (v6854 >> (zext<64>(extract<7:0>(v6845)) & 0x3f))
  t153 = (v6861 ^ v6839)
  t154 = (v6878 * v6828)
  t155 = (v6891 ^ v6889)
  t156 = (v6893 * v6889)
  t157 = (v6904 >> 0x3c)
  t158 = (v6913 >> 0x20)
  t159 = (v6915 >> (zext<64>(extract<7:0>(v6906)) & 0x3f))
  t160 = (v6922 ^ v6900)
  t161 = (v6929 * v6889)
  t162 = (v6936 ^ v6885)
  t163 = (v6949 ^ v6947)
  t164 = (v6951 * v6947)
  t165 = (v6962 >> 0x3c)
  t166 = (v6971 >> 0x20)
  t167 = (v6973 >> (zext<64>(extract<7:0>(v6964)) & 0x3f))
  t168 = (v6987 + v6940)
  t169 = (v6980 ^ v6958)
  t170 = (v6997 * v6947)
  t171 = (v7004 ^ v6885)
  t172 = (v7017 ^ v7015)
  t173 = (v7030 * v7015)
  t174 = (v7041 >> 0x3c)
  t175 = (v7050 >> 0x20)
  t176 = (v7052 >> (zext<64>(extract<7:0>(v7043)) & 0x3f))
  t177 = (v7066 ^ v7008)
  t178 = (v7059 ^ v7037)
  t179 = (v7075 * v7015)
  t180 = (v7082 ^ v6885)
  t181 = (v7093 ^ v7086)
  t182 = (v7095 | v7068)
  t183 = concat(0x0, ((v7155 == 1) ? 0x1 : 0x0))
  t184 = (v7161 ^ v7159)
  t185 = (v7163 * v7159)
  t186 = (v7174 >> 0x3c)
  t187 = (v7183 >> 0x20)
  t188 = (v7185 >> (zext<64>(extract<7:0>(v7176)) & 0x3f))
  t189 = (v7192 ^ v7170)
  t190 = (v7199 * v7159)
  t191 = (v7206 ^ v6885)
  t192 = concat(0x0, ((v7225 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v7233)
  t194 = (v7234 * v6989)
  t195 = (v7270 ^ v7268)
  t196 = (v7272 * v7268)
  t197 = (v7283 >> 0x3c)
  t198 = (v7292 >> 0x20)
  t199 = (v7294 >> (zext<64>(extract<7:0>(v7285)) & 0x3f))
  t200 = (v7310 ^ v7308)
  t201 = (v7312 * v7308)
  t202 = (v7323 >> 0x3c)
  t203 = (v7332 >> 0x20)
  t204 = (v7334 >> (zext<64>(extract<7:0>(v7325)) & 0x3f))
  t205 = (v7301 ^ v7279)
  t206 = (v7348 * v7268)
  t207 = (v7341 ^ v7319)
  t208 = (v7359 * v7308)
  t209 = (v7366 ^ v7355)
  t210 = (v7377 ^ v7370)
  t211 = (v7388 ^ v7386)
  t212 = (v7390 * v7386)
  t213 = (v7401 >> 0x3c)
  t214 = (v7410 >> 0x20)
  t215 = (v7412 >> (zext<64>(extract<7:0>(v7403)) & 0x3f))
  t216 = (v7419 ^ v7397)
  t217 = (v7426 * v7386)
  t218 = (v7433 ^ v7355)
  t219 = (v7444 ^ v7437)
  t220 = (v7473 - v7245)
  t221 = (v7446 | v7379)
  t222 = concat(extract<63:8>(v7370), ((v7492 == 1) ? 0x1 : 0x0))
  t223 = (v7498 ^ v7496)
  t224 = (v7500 * v7496)
  t225 = (v7511 >> 0x3c)
  t226 = (v7520 >> 0x20)
  t227 = (v7522 >> (zext<64>(extract<7:0>(v7513)) & 0x3f))
  t228 = (v7529 ^ v7507)
  t229 = (v7536 * v7496)
  t230 = concat(0x0, (0x1 & ((v7492 == 1) ? 0x1 : 0x0)))
  t231 = (v7543 ^ v7355)
  t232 = concat(0x0, ((v7569 == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v7576)
  t234 = zext<?>(v7579)
  t235 = (v7600 ^ v7598)
  t236 = (v7602 * v7598)
  t237 = (v7613 >> 0x3c)
  t238 = (v7622 >> 0x20)
  t239 = (v7624 >> (zext<64>(extract<7:0>(v7615)) & 0x3f))
  t240 = (v7631 ^ v7609)
  t241 = (v7638 * v7598)
  t242 = (v7645 ^ v7355)
  t243 = (v7649 - v7245)
  t244 = (v7675 - v7483)
  t245 = (v7696 + v7677)
  t246 = (v7698 * v7580)
  t247 = (v7752 ^ v7748)
  t248 = (v7754 * v7748)
  t249 = (v7765 >> 0x3c)
  t250 = (v7774 >> 0x20)
  t251 = (v7776 >> (zext<64>(extract<7:0>(v7767)) & 0x3f))
  t252 = (v7783 ^ v7761)
  t253 = (v7872 * v7748)
  t254 = (v7885 ^ v7883)
  t255 = (v7887 * v7883)
  t256 = (v7898 >> 0x3c)
  t257 = (v7907 >> 0x20)
  t258 = (v7909 >> (zext<64>(extract<7:0>(v7900)) & 0x3f))
  t259 = (v7916 ^ v7894)
  t260 = (v7923 * v7883)
  t261 = (v7930 ^ v7879)
  t262 = (v7943 ^ v7941)
  t263 = (v7945 * v7941)
  t264 = (v7956 >> 0x3c)
  t265 = (v7965 >> 0x20)
  t266 = (v7967 >> (zext<64>(extract<7:0>(v7958)) & 0x3f))
  t267 = (v7981 ^ v7934)
  t268 = (v7974 ^ v7952)
  t269 = (v7990 * v7941)
  t270 = (v7997 ^ v7879)
  t271 = (v8008 ^ v8001)
  t272 = concat(extract<63:8>(v8001), 0x1)
  t273 = (v7245 + v7483)
  t274 = (v8028 + v7706)
  t275 = (v8049 - v8030)
  t276 = (v8010 | v7983)
  t277 = concat(extract<63:8>(v8076), ((v8081 == 1) ? 0x1 : 0x0))
  t278 = (v8100 ^ v8085)
  t279 = (v8102 * v8085)
  t280 = (v8113 >> 0x3c)
  t281 = (v8122 >> 0x20)
  t282 = (v8124 >> (zext<64>(extract<7:0>(v8115)) & 0x3f))
  t283 = (v8131 ^ v8109)
  t284 = (v8138 * v8085)
  t285 = concat(extract<63:8>(v8076), (((v8081 == 1) ? 0x1 : 0x0) & 0x1))
  t286 = (v8145 ^ v7879)
  t287 = concat(0x0, ((v8178 == 1) ? 0x1 : 0x0))
  t288 = (v8186 ^ v8184)
  t289 = (v8188 * v8184)
  t290 = (v8199 >> 0x3c)
  t291 = (v8208 >> 0x20)
  t292 = (v8210 >> (zext<64>(extract<7:0>(v8201)) & 0x3f))
  t293 = zext<?>(v8225)
  t294 = zext<?>(v8228)
  t295 = (v8217 ^ v8195)
  t296 = (v8247 * v8184)
  t297 = (v8254 ^ v7879)
  t298 = (v8258 - v8265)
  t299 = (v8267 - v8072)
  t300 = (v8285 ^ v8283)
  t301 = (v8287 * v8283)
  t302 = (v8298 >> 0x3c)
  t303 = (v8307 >> 0x20)
  t304 = (v8309 >> (zext<64>(extract<7:0>(v8300)) & 0x3f))
  t305 = (v8323 + v8275)
  t306 = (v8325 * v8229)
  t307 = (v8072 + v8333)
  t308 = (v8337 + v8265)
  t309 = (v8358 - v8350)
  t310 = (v8316 ^ v8294)
  t311 = (v8368 * v8283)
  t312 = (v8381 ^ v8379)
  t313 = (v8383 * v8379)
  t314 = (v8394 >> 0x3c)
  t315 = (v8403 >> 0x20)
  t316 = (v8405 >> (zext<64>(extract<7:0>(v8396)) & 0x3f))
  t317 = (v8412 ^ v8390)
  t318 = (v8419 * v8379)
  t319 = (v8426 ^ v8375)
  t320 = (v8439 ^ v8437)
  t321 = (v8441 * v8437)
  t322 = (v8452 >> 0x3c)
  t323 = (v8461 >> 0x20)
  t324 = (v8463 >> (zext<64>(extract<7:0>(v8454)) & 0x3f))
  t325 = (v8477 ^ v8430)
  t326 = (v8470 ^ v8448)
  t327 = (v8486 * v8437)
  t328 = (v8493 ^ v8375)
  t329 = (v8504 ^ v8497)
  t330 = (v8506 | v8479)
  t331 = concat(extract<63:8>(v8543), ((v8548 == 1) ? 0x1 : 0x0))
  t332 = (v8554 ^ v8552)
  t333 = (v8556 * v8552)
  t334 = (v8567 >> 0x3c)
  t335 = (v8576 >> 0x20)
  t336 = (v8578 >> (zext<64>(extract<7:0>(v8569)) & 0x3f))
  t337 = concat(extract<63:8>(v8543), 0x0)
  t338 = (v8585 ^ v8563)
  t339 = (v8614 * v8552)
  t340 = (v8621 ^ v8375)
  t341 = concat(0x0, ((v8647 == 1) ? 0x1 : 0x0))
  t342 = (v8662 ^ v8660)
  t343 = (v8664 * v8660)
  t344 = (v8675 >> 0x3c)
  t345 = (v8684 >> 0x20)
  t346 = (v8686 >> (zext<64>(extract<7:0>(v8677)) & 0x3f))
  t347 = (v8693 ^ v8671)
  t348 = (v8700 * v8660)
  t349 = (v8707 ^ v8375)
  t350 = (v8718 - v8030)
  t351 = (v8720 - v8072)
  t352 = (v8728 - v8333)
  t353 = (v8752 + v8744)
  t354 = (v8764 + v8762)
  t355 = (v8779 + v8766)
  t356 = (v8781 + v7706)
  t357 = (v8789 + v8337)
  t358 = (v8805 + v8817)
  t359 = (v8892 >> 0x8)
  t360 = (v8901 - v8894)
  t361 = (v8911 + v8894)
  t362 = zext<?>(v8925)
  t363 = zext<?>(v8928)
  t364 = zext<?>(v8936)
  t365 = zext<?>(v8941)
  t366 = zext<?>(v8949)
  t367 = zext<?>(v8958)
  t368 = zext<?>(v8967)
  t369 = zext<?>(v8976)
  t370 = (v7227 - v8984)
  t371 = (v8994 + v8984)
  t372 = concat(0x0, ((v9015 == 1) ? 0x1 : 0x0))
  t373 = concat(0x0, (((~(v9032) & ~(v9036)) == 1) ? 0x1 : 0x0))
  t374 = zext<?>(v9040)
  t375 = zext<?>(v9043)
  t376 = (v9052 << 0x1f)
  t377 = (v8977 | v9054)
  t378 = zext<?>(v9068)
  t379 = zext<?>(v9076)
  t380 = zext<?>(v9079)
  t381 = concat(extract<63:8>(v8625), ((v9086 == 1) ? 0x1 : 0x0))
  t382 = concat(0x0, (((v9015 == 1) ? 0x1 : 0x0) & ((v9086 == 1) ? 0x1 : 0x0)))
  t383 = concat(extract<63:8>(v8915), (((~(v9099) & ~(v9103)) == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v9144)
  t385 = concat(extract<63:8>(v9044), ((v9151 == 1) ? 0x1 : 0x0))
  t386 = concat(0x0, ((((~(v9032) & ~(v9036)) == 1) ? 0x1 : 0x0) & ((v9151 == 1) ? 0x1 : 0x0)))
  t387 = concat(0x0, (((((~(v9032) & ~(v9036)) == 1) ? 0x1 : 0x0) & ((v9151 == 1) ? 0x1 : 0x0)) | (((~(v9099) & ~(v9103)) == 1) ? 0x1 : 0x0)))
  t388 = concat(0x0, ((((v9015 == 1) ? 0x1 : 0x0) & ((v9086 == 1) ? 0x1 : 0x0)) - (((((~(v9032) & ~(v9036)) == 1) ? 0x1 : 0x0) & ((v9151 == 1) ? 0x1 : 0x0)) | (((~(v9099) & ~(v9103)) == 1) ? 0x1 : 0x0))))
  t389 = (v9177 & v9061)
  t390 = zext<?>(v9187)
  t391 = (v9188 << 0x3e)
  t392 = (v9179 | v9190)
  t393 = (v9204 - v8984)
  t394 = (v9214 + v8984)
  t395 = (v8984 - v9197)
  t396 = (v9236 + v9197)
  t397 = (v9270 - v9263)
  t398 = (v9280 + v9272)
  t399 = (v9296 + v9290)
  t400 = (v9370 - v7245)
  t401 = (v7656 - v9382)
  t402 = (v9394 + v9386)
  t403 = (v9396 * v9404)
  t404 = (v9404 | v9380)
  t405 = (v8711 + v7790)
  t406 = (v9362 * v9410)
  t407 = (v9417 - v9336)
  t408 = (v9429 - v9425)
  t409 = (v9445 + v9437)
  t410 = (v9425 + v9336)
  t411 = (v9463 + v9455)
  t412 = (v9498 + v9496)
  t413 = (v9500 + v9382)
  t414 = (v9516 + v9508)
  t415 = (v9518 + v9406)
  t416 = (v9545 | v8059)
  t417 = (v9554 * v9410)
  t418 = (v9410 * v9560)
  t419 = (v9566 + v9562)
  t420 = (v9568 * v9547)
  t421 = (v9562 - v9576)
  t422 = (v9588 + v9580)
  t423 = (v9610 + v9602)
  t424 = (v9612 + 0x67cde)
  t425 = (v9556 + v9496)
  t426 = (v9632 + v9576)
  t427 = (v9664 + v9656)
  t428 = (v9666 + v9107)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2050)
  t437 = extract<55:48>(v2050)
  t438 = extract<47:40>(v2050)
  t439 = extract<39:32>(v2050)
  t440 = extract<31:24>(v2050)
  t441 = extract<23:16>(v2050)
  t442 = extract<15:8>(v2050)
  t443 = extract<63:56>(v2056)
  t444 = extract<55:48>(v2056)
  t445 = extract<47:40>(v2056)
  t446 = extract<39:32>(v2056)
  t447 = extract<31:24>(v2056)
  t448 = extract<23:16>(v2056)
  t449 = extract<15:8>(v2056)
  t450 = extract<63:56>(v2048)
  t451 = extract<55:48>(v2048)
  t452 = extract<47:40>(v2048)
  t453 = extract<39:32>(v2048)
  t454 = extract<31:24>(v2048)
  t455 = extract<23:16>(v2048)
  t456 = extract<15:8>(v2048)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v2055)
  t465 = extract<55:48>(v2055)
  t466 = extract<47:40>(v2055)
  t467 = extract<39:32>(v2055)
  t468 = extract<31:24>(v2055)
  t469 = extract<23:16>(v2055)
  t470 = extract<15:8>(v2055)
  t471 = extract<63:56>(v2054)
  t472 = extract<55:48>(v2054)
  t473 = extract<47:40>(v2054)
  t474 = extract<39:32>(v2054)
  t475 = extract<31:24>(v2054)
  t476 = extract<23:16>(v2054)
  t477 = extract<15:8>(v2054)
  t478 = extract<63:56>(v2051)
  t479 = extract<55:48>(v2051)
  t480 = extract<47:40>(v2051)
  t481 = extract<39:32>(v2051)
  t482 = extract<31:24>(v2051)
  t483 = extract<23:16>(v2051)
  t484 = extract<15:8>(v2051)
  t485 = extract<63:56>(v2247)
  t486 = extract<55:48>(v2247)
  t487 = extract<47:40>(v2247)
  t488 = extract<39:32>(v2247)
  t489 = extract<31:24>(v2247)
  t490 = extract<23:16>(v2247)
  t491 = extract<15:8>(v2247)
  t492 = extract<63:56>(v2058)
  t493 = extract<55:48>(v2058)
  t494 = extract<47:40>(v2058)
  t495 = extract<39:32>(v2058)
  t496 = extract<31:24>(v2058)
  t497 = extract<23:16>(v2058)
  t498 = extract<15:8>(v2058)
  t499 = extract<63:56>(v2053)
  t500 = extract<55:48>(v2053)
  t501 = extract<47:40>(v2053)
  t502 = extract<39:32>(v2053)
  t503 = extract<31:24>(v2053)
  t504 = extract<23:16>(v2053)
  t505 = extract<15:8>(v2053)
  t506 = extract<63:56>(v2057)
  t507 = extract<55:48>(v2057)
  t508 = extract<47:40>(v2057)
  t509 = extract<39:32>(v2057)
  t510 = extract<31:24>(v2057)
  t511 = extract<23:16>(v2057)
  t512 = extract<15:8>(v2057)
  t513 = (v3644 - v3651)
  t514 = extract<63:56>(v3903)
  t515 = extract<55:48>(v3903)
  t516 = extract<47:40>(v3903)
  t517 = extract<39:32>(v3903)
  t518 = extract<31:24>(v3903)
  t519 = extract<23:16>(v3903)
  t520 = extract<15:8>(v3903)
  t521 = extract<63:56>(v3916)
  t522 = extract<55:48>(v3916)
  t523 = extract<47:40>(v3916)
  t524 = extract<39:32>(v3916)
  t525 = extract<31:24>(v3916)
  t526 = extract<23:16>(v3916)
  t527 = extract<15:8>(v3916)
  t528 = extract<63:56>(v3929)
  t529 = extract<55:48>(v3929)
  t530 = extract<47:40>(v3929)
  t531 = extract<39:32>(v3929)
  t532 = extract<31:24>(v3929)
  t533 = extract<23:16>(v3929)
  t534 = extract<15:8>(v3929)
  t535 = extract<63:56>(v3318)
  t536 = extract<55:48>(v3318)
  t537 = extract<47:40>(v3318)
  t538 = extract<39:32>(v3318)
  t539 = extract<31:24>(v3318)
  t540 = extract<23:16>(v3318)
  t541 = extract<15:8>(v3318)
  t542 = (v4709 - v4716)
  t543 = extract<31:0>(v4974)
  t544 = (v5009 | 0x3ff)
  t545 = extract<31:0>((v4974 + v5007))
  t546 = (v5020 & 0x7fffffff)
  t547 = -(v5012)
  t548 = (v5033 + extract<31:0>(v4974))
  t549 = (v5042 + 0x3ff)
  t550 = (v5051 & 0x7fffffff)
  t551 = (v5025 - 0x3ff)
  t552 = (v5060 - v5025)
  t553 = extract<31:0>(v5105)
  t554 = (v5124 - extract<31:0>(v5122))
  t555 = (extract<31:0>(v4974) >> 0x1f)
  t556 = (v5160 + v5152)
  t557 = (v5127 - v5163)
  t558 = extract<63:56>(v5082)
  t559 = extract<55:48>(v5082)
  t560 = extract<47:40>(v5082)
  t561 = extract<39:32>(v5082)
  t562 = extract<31:24>(v5082)
  t563 = extract<23:16>(v5082)
  t564 = extract<15:8>(v5082)
  t565 = extract<63:56>(v4999)
  t566 = extract<55:48>(v4999)
  t567 = extract<47:40>(v4999)
  t568 = extract<39:32>(v4999)
  t569 = extract<31:24>(v4999)
  t570 = extract<23:16>(v4999)
  t571 = extract<15:8>(v4999)
  t572 = (v5152 + extract<31:0>(v5122))
  t573 = ((((v5099 == 1) ? 0x1 : 0x0) & ((v5170 == 1) ? 0x1 : 0x0)) - (((((~(v5116) & ~(v5120)) == 1) ? 0x1 : 0x0) & ((v5235 == 1) ? 0x1 : 0x0)) | (((~(v5183) & ~(v5187)) == 1) ? 0x1 : 0x0)))
  t574 = zext<?>(v5270)
  t575 = extract<63:56>(v5324)
  t576 = extract<55:48>(v5324)
  t577 = extract<47:40>(v5324)
  t578 = extract<39:32>(v5324)
  t579 = extract<31:24>(v5324)
  t580 = extract<23:16>(v5324)
  t581 = extract<15:8>(v5324)
  t582 = extract<63:56>(v5388)
  t583 = extract<55:48>(v5388)
  t584 = extract<47:40>(v5388)
  t585 = extract<39:32>(v5388)
  t586 = extract<31:24>(v5388)
  t587 = extract<23:16>(v5388)
  t588 = extract<15:8>(v5388)
  t589 = extract<63:56>(v5310)
  t590 = extract<55:48>(v5310)
  t591 = extract<47:40>(v5310)
  t592 = extract<39:32>(v5310)
  t593 = extract<31:24>(v5310)
  t594 = extract<23:16>(v5310)
  t595 = extract<15:8>(v5310)
  t596 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5408, v5409, v5410, v5411, v5412, v5413, v5414, v5415)
  t597 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t598 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t599 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t600 = concat(v5397, v5398, v5399, v5400, v5401, v5402, v5403, v5404, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t601 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t602 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t603 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5333, v5334, v5335, v5336, v5337, v5338, v5339, v5340)
  t604 = concat(v5216, v5217, v5218, v5219, v5220, v5221, v5222, v5223, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t605 = concat(v5205, v5206, v5207, v5208, v5209, v5210, v5211, v5212, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t606 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5194, v5195, v5196, v5197, v5198, v5199, v5200, v5201)
  t607 = extract<63:56>(v5774)
  t608 = extract<55:48>(v5774)
  t609 = extract<47:40>(v5774)
  t610 = extract<39:32>(v5774)
  t611 = extract<31:24>(v5774)
  t612 = extract<23:16>(v5774)
  t613 = extract<15:8>(v5774)
  t614 = extract<63:56>(v6705)
  t615 = extract<55:48>(v6705)
  t616 = extract<47:40>(v6705)
  t617 = extract<39:32>(v6705)
  t618 = extract<31:24>(v6705)
  t619 = extract<23:16>(v6705)
  t620 = extract<15:8>(v6705)
  t621 = (v7210 - v7217)
  t622 = (extract<31:0>(v7231) & extract<31:0>(v7157))
  t623 = (v7554 - v7561)
  t624 = (0x1 & ((v7492 == 1) ? 0x1 : 0x0))
  t625 = zext<?>(v7575)
  t626 = (extract<31:0>(v7573) & v7576)
  t627 = extract<63:56>(v7580)
  t628 = extract<55:48>(v7580)
  t629 = extract<47:40>(v7580)
  t630 = extract<39:32>(v7580)
  t631 = extract<31:24>(v7579)
  t632 = extract<23:16>(v7579)
  t633 = extract<15:8>(v7579)
  t634 = extract<63:56>(v7245)
  t635 = extract<55:48>(v7245)
  t636 = extract<47:40>(v7245)
  t637 = extract<39:32>(v7245)
  t638 = extract<31:24>(v7245)
  t639 = extract<23:16>(v7245)
  t640 = extract<15:8>(v7245)
  t641 = extract<63:56>(v7483)
  t642 = extract<55:48>(v7483)
  t643 = extract<47:40>(v7483)
  t644 = extract<39:32>(v7483)
  t645 = extract<31:24>(v7483)
  t646 = extract<23:16>(v7483)
  t647 = extract<15:8>(v7483)
  t648 = extract<63:56>(v7706)
  t649 = extract<55:48>(v7706)
  t650 = extract<47:40>(v7706)
  t651 = extract<39:32>(v7706)
  t652 = extract<31:24>(v7706)
  t653 = extract<23:16>(v7706)
  t654 = extract<15:8>(v7706)
  t655 = extract<63:56>(v7816)
  t656 = extract<55:48>(v7816)
  t657 = extract<47:40>(v7816)
  t658 = extract<39:32>(v7816)
  t659 = extract<31:24>(v7816)
  t660 = extract<23:16>(v7816)
  t661 = extract<15:8>(v7816)
  t662 = extract<63:56>(v7829)
  t663 = extract<55:48>(v7829)
  t664 = extract<47:40>(v7829)
  t665 = extract<39:32>(v7829)
  t666 = extract<31:24>(v7829)
  t667 = extract<23:16>(v7829)
  t668 = extract<15:8>(v7829)
  t669 = extract<63:56>(v7842)
  t670 = extract<55:48>(v7842)
  t671 = extract<47:40>(v7842)
  t672 = extract<39:32>(v7842)
  t673 = extract<31:24>(v7842)
  t674 = extract<23:16>(v7842)
  t675 = extract<15:8>(v7842)
  t676 = extract<63:56>(v8030)
  t677 = extract<55:48>(v8030)
  t678 = extract<47:40>(v8030)
  t679 = extract<39:32>(v8030)
  t680 = extract<31:24>(v8030)
  t681 = extract<23:16>(v8030)
  t682 = extract<15:8>(v8030)
  t683 = (v8156 - v8163)
  t684 = (((v8081 == 1) ? 0x1 : 0x0) & 0x1)
  t685 = zext<?>(v8224)
  t686 = (extract<31:0>(v8182) & v8225)
  t687 = extract<63:56>(v8229)
  t688 = extract<55:48>(v8229)
  t689 = extract<47:40>(v8229)
  t690 = extract<39:32>(v8229)
  t691 = extract<31:24>(v8228)
  t692 = extract<23:16>(v8228)
  t693 = extract<15:8>(v8228)
  t694 = extract<63:56>(v8337)
  t695 = extract<55:48>(v8337)
  t696 = extract<47:40>(v8337)
  t697 = extract<39:32>(v8337)
  t698 = extract<31:24>(v8337)
  t699 = extract<23:16>(v8337)
  t700 = extract<15:8>(v8337)
  t701 = extract<63:56>(v7227)
  t702 = extract<55:48>(v7227)
  t703 = extract<47:40>(v7227)
  t704 = extract<39:32>(v7227)
  t705 = extract<31:24>(v7227)
  t706 = extract<23:16>(v7227)
  t707 = extract<15:8>(v7227)
  t708 = (v8625 - v8632)
  t709 = extract<63:56>(v8766)
  t710 = extract<55:48>(v8766)
  t711 = extract<47:40>(v8766)
  t712 = extract<39:32>(v8766)
  t713 = extract<31:24>(v8766)
  t714 = extract<23:16>(v8766)
  t715 = extract<15:8>(v8766)
  t716 = extract<63:56>(v8827)
  t717 = extract<55:48>(v8827)
  t718 = extract<47:40>(v8827)
  t719 = extract<39:32>(v8827)
  t720 = extract<31:24>(v8827)
  t721 = extract<23:16>(v8827)
  t722 = extract<15:8>(v8827)
  t723 = extract<31:0>(v8890)
  t724 = (v8925 | 0x3ff)
  t725 = extract<31:0>((v8890 + v8923))
  t726 = (v8936 & 0x7fffffff)
  t727 = -(v8928)
  t728 = (v8949 + extract<31:0>(v8890))
  t729 = (v8958 + 0x3ff)
  t730 = (v8967 & 0x7fffffff)
  t731 = (v8941 - 0x3ff)
  t732 = (v8976 - v8941)
  t733 = extract<31:0>(v9021)
  t734 = (v9040 - extract<31:0>(v9038))
  t735 = (extract<31:0>(v8890) >> 0x1f)
  t736 = (v9076 + v9068)
  t737 = (v9043 - v9079)
  t738 = extract<63:56>(v9107)
  t739 = extract<55:48>(v9107)
  t740 = extract<47:40>(v9107)
  t741 = extract<39:32>(v9107)
  t742 = extract<31:24>(v9107)
  t743 = extract<23:16>(v9107)
  t744 = extract<15:8>(v9107)
  t745 = extract<63:56>(v8998)
  t746 = extract<55:48>(v8998)
  t747 = extract<47:40>(v8998)
  t748 = extract<39:32>(v8998)
  t749 = extract<31:24>(v8998)
  t750 = extract<23:16>(v8998)
  t751 = extract<15:8>(v8998)
  t752 = extract<63:56>(v8915)
  t753 = extract<55:48>(v8915)
  t754 = extract<47:40>(v8915)
  t755 = extract<39:32>(v8915)
  t756 = extract<31:24>(v8915)
  t757 = extract<23:16>(v8915)
  t758 = extract<15:8>(v8915)
  t759 = (v9068 + extract<31:0>(v9038))
  t760 = ((((v9015 == 1) ? 0x1 : 0x0) & ((v9086 == 1) ? 0x1 : 0x0)) - (((((~(v9032) & ~(v9036)) == 1) ? 0x1 : 0x0) & ((v9151 == 1) ? 0x1 : 0x0)) | (((~(v9099) & ~(v9103)) == 1) ? 0x1 : 0x0)))
  t761 = zext<?>(v9186)
  t762 = extract<63:56>(v9240)
  t763 = extract<55:48>(v9240)
  t764 = extract<47:40>(v9240)
  t765 = extract<39:32>(v9240)
  t766 = extract<31:24>(v9240)
  t767 = extract<23:16>(v9240)
  t768 = extract<15:8>(v9240)
  t769 = extract<63:56>(v9304)
  t770 = extract<55:48>(v9304)
  t771 = extract<47:40>(v9304)
  t772 = extract<39:32>(v9304)
  t773 = extract<31:24>(v9304)
  t774 = extract<23:16>(v9304)
  t775 = extract<15:8>(v9304)
  t776 = extract<63:56>(v9226)
  t777 = extract<55:48>(v9226)
  t778 = extract<47:40>(v9226)
  t779 = extract<39:32>(v9226)
  t780 = extract<31:24>(v9226)
  t781 = extract<23:16>(v9226)
  t782 = extract<15:8>(v9226)
  t783 = extract<63:56>(v9477)
  t784 = extract<55:48>(v9477)
  t785 = extract<47:40>(v9477)
  t786 = extract<39:32>(v9477)
  t787 = extract<31:24>(v9477)
  t788 = extract<23:16>(v9477)
  t789 = extract<15:8>(v9477)
  t790 = extract<63:56>(v9526)
  t791 = extract<55:48>(v9526)
  t792 = extract<47:40>(v9526)
  t793 = extract<39:32>(v9526)
  t794 = extract<31:24>(v9526)
  t795 = extract<23:16>(v9526)
  t796 = extract<15:8>(v9526)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18084137c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814567db: mov rbp, rsp
    rbp = v2770;

    // 0x1814567e5: mov r13, r12
    r13 = v2673;

    // 0x1814567e8: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1814567f0: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x1814567f8: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x181456849: mov r11, rax
    r11 = v2862;

    // 0x181456884: mov r8, r15
    r8 = v2796;

    // 0x181456887: xor r8, rdi
    r8 = v2919;

    // 0x18145688e: mov rcx, r8
    rcx = v2930;

    // 0x181456895: mov rdx, r8
    rdx = v2930;

    // 0x1814568bd: mov rdi, r15
    rdi = v2796;

    // 0x1814568c0: xor rdi, rsi
    rdi = v2980;

    // 0x1814568c7: mov rcx, rdi
    rcx = v2991;

    // 0x1814568ce: mov r8, rdi
    r8 = v2991;

    // 0x1814568ec: mov r10, r15
    r10 = v2796;

    // 0x1814568ef: xor r10, r9
    r10 = v3038;

    // 0x1814568f6: mov rcx, r10
    rcx = v3049;

    // 0x1814568fd: mov rdi, r10
    rdi = v3049;

    // 0x181456904: shr rdi, cl
    rdi = v3064;

    // 0x181456928: mov r9, r15
    r9 = v2796;

    // 0x18145692f: xor r9, r8
    r9 = v3106;

    // 0x181456936: mov rcx, r9
    rcx = v3128;

    // 0x18145693d: mov r10, r9
    r10 = v3128;

    // 0x181456998: mov r9, r15
    r9 = v2796;

    // 0x18145699b: xor r9, r8
    r9 = v3250;

    // 0x1814569a2: mov rcx, r9
    rcx = v3261;

    // 0x1814569a9: mov r10, r9
    r10 = v3261;

    // 0x1814569ca: mov r14, qword ptr [r12 + 0x38]
    r14 = v2050;

    // 0x1814569dd: mov r15, rcx
    r15 = v3331;

    // 0x1814569ec: mov r11, rbx
    r11 = v2798;

    // 0x1814569ff: mov r8, r14
    r8 = v3318;

    // 0x181456a02: xor r8, rdi
    r8 = t1;

    // 0x181456a05: imul r8, rdi
    r8 = t2;

    // 0x181456a09: mov rcx, r8
    rcx = v3369;

    // 0x181456a0c: shr rcx, 0x3c
    rcx = t3;

    // 0x181456a10: mov rsi, r8
    rsi = v3369;

    // 0x181456a13: shr rsi, 0x20
    rsi = t4;

    // 0x181456a17: shr rsi, cl
    rsi = t5;

    // 0x181456a24: mov r10, r14
    r10 = v3318;

    // 0x181456a27: xor r10, r9
    r10 = t6;

    // 0x181456a2a: imul r10, r9
    r10 = t7;

    // 0x181456a2e: mov rcx, r10
    rcx = v3409;

    // 0x181456a31: shr rcx, 0x3c
    rcx = t8;

    // 0x181456a35: mov rbx, r10
    rbx = v3409;

    // 0x181456a38: shr rbx, 0x20
    rbx = t9;

    // 0x181456a3c: shr rbx, cl
    rbx = t10;

    // 0x181456a3f: xor rsi, r8
    rsi = t11;

    // 0x181456a42: imul rsi, rdi
    rsi = t12;

    // 0x181456a46: xor rbx, r10
    rbx = t13;

    // 0x181456a49: imul rbx, r9
    rbx = t14;

    // 0x181456a4d: xor rbx, rsi
    rbx = t15;

    // 0x181456a5a: xor rdi, rbx
    rdi = t16;

    // 0x181456a67: mov r9, r14
    r9 = v3318;

    // 0x181456a6a: xor r9, r8
    r9 = t17;

    // 0x181456a6d: imul r9, r8
    r9 = t18;

    // 0x181456a71: mov rcx, r9
    rcx = v3487;

    // 0x181456a74: shr rcx, 0x3c
    rcx = t19;

    // 0x181456a78: mov r10, r9
    r10 = v3487;

    // 0x181456a7b: shr r10, 0x20
    r10 = t20;

    // 0x181456a7f: shr r10, cl
    r10 = t21;

    // 0x181456a82: xor r10, r9
    r10 = t22;

    // 0x181456a85: imul r10, r8
    r10 = t23;

    // 0x181456a89: xor r10, rsi
    r10 = t24;

    // 0x181456a96: xor rcx, r10
    rcx = t25;

    // 0x181456ab0: sub r12, r15
    r12 = v3563;

    // 0x181456ab7: or rcx, rdi
    rcx = t26;

    // 0x181456aba: sete bl
    rbx = t27;

    // 0x181456ac7: mov r8, r14
    r8 = v3318;

    // 0x181456aca: xor r8, rdi
    r8 = t28;

    // 0x181456acd: imul r8, rdi
    r8 = t29;

    // 0x181456ad1: mov rcx, r8
    rcx = v3597;

    // 0x181456ad4: shr rcx, 0x3c
    rcx = t30;

    // 0x181456ad8: mov r10, r8
    r10 = v3597;

    // 0x181456adb: shr r10, 0x20
    r10 = t31;

    // 0x181456adf: shr r10, cl
    r10 = t32;

    // 0x181456ae2: xor r10, r8
    r10 = t33;

    // 0x181456ae5: imul r10, rdi
    r10 = t34;

    // 0x181456aeb: xor r10, rsi
    r10 = t35;

    // 0x181456b00: sete al
    rax = t36;

    // 0x181456b19: mov rdi, r14
    rdi = v3318;

    // 0x181456b1c: xor rdi, rdx
    rdi = t37;

    // 0x181456b1f: imul rdi, rdx
    rdi = t38;

    // 0x181456b23: mov rcx, rdi
    rcx = v3696;

    // 0x181456b26: shr rcx, 0x3c
    rcx = t39;

    // 0x181456b2a: mov r10, rdi
    r10 = v3696;

    // 0x181456b2d: shr r10, 0x20
    r10 = t40;

    // 0x181456b31: shr r10, cl
    r10 = t41;

    // 0x181456b34: xor r10, rdi
    r10 = t42;

    // 0x181456b37: imul r10, rdx
    r10 = t43;

    // 0x181456b3b: xor r10, rsi
    r10 = t44;

    // 0x181456b3e: sub r10, r15
    r10 = v3736;

    // 0x181456b45: mov rcx, r10
    rcx = v3743;

    // 0x181456b48: sub rcx, r12
    rcx = v3762;

    // 0x181456b59: add rsi, rcx
    rsi = t45;

    // 0x181456b71: mov r9, r11
    r9 = v3346;

    // 0x181456b86: mov r11, qword ptr [rbp - 0x38]
    r11 = v2796;

    // 0x181456b8a: mov r8, r11
    r8 = v3837;

    // 0x181456b8d: xor r8, rdi
    r8 = v3835;

    // 0x181456b94: mov rcx, r8
    rcx = v3848;

    // 0x181456b9b: mov rdx, r8
    rdx = v3848;

    // 0x181456ba5: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x181456bad: mov rax, qword ptr [r13 + 0x50]
    rax = v2234;

    // 0x181456bb8: mov rax, qword ptr [r13 + 0x78]
    rax = v2048;

    // 0x181456bc0: mov rax, qword ptr [r13 + 0x80]
    rax = v2049;

    // 0x181456bcb: mov rax, qword ptr [r13 + 0xc8]
    rax = v2051;

    // 0x181456bdd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2883;

    // 0x181456be1: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3204;

    // 0x181456bfa: mov r8, r11
    r8 = v3837;

    // 0x181456bfd: xor r8, rdi
    r8 = v3970;

    // 0x181456c04: mov rcx, r8
    rcx = v3981;

    // 0x181456c0b: mov rax, r8
    rax = v3981;

    // 0x181456c29: mov r8, r11
    r8 = v3837;

    // 0x181456c2c: xor r8, rdi
    r8 = v4028;

    // 0x181456c33: mov rcx, r8
    rcx = v4039;

    // 0x181456c3a: mov rbx, r8
    rbx = v4039;

    // 0x181456c75: add r9, rsi
    r9 = v3793;

    // 0x181456c86: sub r8, r9
    r8 = v4136;

    // 0x181456ca9: mov r9, r11
    r9 = v3837;

    // 0x181456cac: mov r12, r11
    r12 = v3837;

    // 0x181456caf: xor r12, rdi
    r12 = v4172;

    // 0x181456cb6: mov rcx, r12
    rcx = v4196;

    // 0x181456cbd: mov r15, r12
    r15 = v4196;

    // 0x181456cc4: shr r15, cl
    r15 = v4211;

    // 0x181456ce6: mov r11, rsi
    r11 = v4267;

    // 0x181456cf3: mov r15, r9
    r15 = v4185;

    // 0x181456cf6: xor r15, rsi
    r15 = v4271;

    // 0x181456cfd: mov rcx, r15
    rcx = v4282;

    // 0x181456d04: mov rdi, r15
    rdi = v4282;

    // 0x181456d22: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4117;

    // 0x181456d26: sub rdi, rbx
    rdi = v4342;

    // 0x181456d29: sub rdi, r8
    rdi = v4351;

    // 0x181456d36: mov r15, r14
    r15 = v3318;

    // 0x181456d39: xor r15, rdx
    r15 = t46;

    // 0x181456d3c: imul r15, rdx
    r15 = t47;

    // 0x181456d40: mov rcx, r15
    rcx = v4378;

    // 0x181456d43: shr rcx, 0x3c
    rcx = t48;

    // 0x181456d47: mov rax, r15
    rax = v4378;

    // 0x181456d4a: shr rax, 0x20
    rax = t49;

    // 0x181456d4e: shr rax, cl
    rax = t50;

    // 0x181456d6a: add rcx, rbx
    rcx = v4349;

    // 0x181456d77: sub rdi, rcx
    rdi = v4442;

    // 0x181456d7a: xor rax, r15
    rax = t51;

    // 0x181456d7d: imul rax, rdx
    rax = t52;

    // 0x181456d8b: mov r12, r14
    r12 = v3318;

    // 0x181456d8e: xor r12, r15
    r12 = t53;

    // 0x181456d91: imul r12, r15
    r12 = t54;

    // 0x181456d95: mov rcx, r12
    rcx = v4474;

    // 0x181456d98: shr rcx, 0x3c
    rcx = t55;

    // 0x181456d9c: mov rdx, r12
    rdx = v4474;

    // 0x181456d9f: shr rdx, 0x20
    rdx = t56;

    // 0x181456da3: shr rdx, cl
    rdx = t57;

    // 0x181456da6: xor rdx, r12
    rdx = t58;

    // 0x181456da9: imul rdx, r15
    rdx = t59;

    // 0x181456dad: xor rdx, rax
    rdx = t60;

    // 0x181456dba: mov r11, r14
    r11 = v3318;

    // 0x181456dbd: xor r11, r15
    r11 = t61;

    // 0x181456dc0: imul r11, r15
    r11 = t62;

    // 0x181456dc4: mov rcx, r11
    rcx = v4532;

    // 0x181456dc7: shr rcx, 0x3c
    rcx = t63;

    // 0x181456dcb: mov r12, r11
    r12 = v4532;

    // 0x181456dce: shr r12, 0x20
    r12 = t64;

    // 0x181456dd2: shr r12, cl
    r12 = t65;

    // 0x181456ddf: xor rcx, rdx
    rcx = t66;

    // 0x181456de2: xor r12, r11
    r12 = t67;

    // 0x181456de5: imul r12, r15
    r12 = t68;

    // 0x181456de9: xor r12, rax
    r12 = t69;

    // 0x181456df6: xor rdx, r12
    rdx = t70;

    // 0x181456df9: mov r9, qword ptr [rbp - 0x28]
    r9 = v3346;

    // 0x181456e00: mov r13, qword ptr [rbp - 0x88]
    r13 = v2831;

    // 0x181456e16: or rdx, rcx
    rdx = t71;

    // 0x181456e19: sete dl
    rdx = t72;

    // 0x181456e26: mov r15, r14
    r15 = v3318;

    // 0x181456e29: xor r15, r11
    r15 = t73;

    // 0x181456e2c: imul r15, r11
    r15 = t74;

    // 0x181456e30: mov rcx, r15
    rcx = v4647;

    // 0x181456e33: shr rcx, 0x3c
    rcx = t75;

    // 0x181456e37: mov r12, r15
    r12 = v4647;

    // 0x181456e3a: shr r12, 0x20
    r12 = t76;

    // 0x181456e3e: shr r12, cl
    r12 = t77;

    // 0x181456e45: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3219;

    // 0x181456e50: and dl, r13b
    rdx = t78;

    // 0x181456e53: xor r12, r15
    r12 = t79;

    // 0x181456e56: imul r12, r11
    r12 = t80;

    // 0x181456e5a: xor r12, rax
    r12 = t81;

    // 0x181456e6d: sete r13b
    r13 = t82;

    // 0x181456e81: mov r15, r14
    r15 = v3318;

    // 0x181456e84: xor r15, r11
    r15 = t83;

    // 0x181456e87: imul r15, r11
    r15 = t84;

    // 0x181456e8b: mov rcx, r15
    rcx = v4755;

    // 0x181456e8e: shr rcx, 0x3c
    rcx = t85;

    // 0x181456e92: mov r9, r15
    r9 = v4755;

    // 0x181456e95: shr r9, 0x20
    r9 = t86;

    // 0x181456e99: shr r9, cl
    r9 = t87;

    // 0x181456e9c: xor r9, r15
    r9 = t88;

    // 0x181456e9f: imul r9, r11
    r9 = t89;

    // 0x181456ea3: xor r9, rax
    r9 = t90;

    // 0x181456ea6: mov rax, r9
    rax = v4795;

    // 0x181456ea9: sub rax, qword ptr [rbp - 0x10]
    rax = v4802;

    // 0x181456ead: sub rax, r8
    rax = v4804;

    // 0x181456eb0: sub rax, rsi
    rax = v4812;

    // 0x181456eb3: sub rax, rdi
    rax = v4820;

    // 0x181456ec0: add rcx, rax
    rcx = t91;

    // 0x181456ec3: mov rax, qword ptr [rbp - 0x48]
    rax = v3877;

    // 0x181456ec7: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3335;

    // 0x181456ecb: lea rdx, [rsi + rax]
    rdx = v4846;

    // 0x181456ed3: mov rax, qword ptr [rbp - 0x30]
    rax = v3573;

    // 0x181456ed7: add rax, rdx
    rax = v4850;

    // 0x181456eda: add rax, qword ptr [rbp - 0x60]
    rax = v4865;

    // 0x181456ede: add rax, qword ptr [rbp - 0x58]
    rax = v4873;

    // 0x181456ee2: add rax, rdi
    rax = v4881;

    // 0x181456ef6: add rax, rcx
    rax = v4903;

    // 0x181456efd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3346;

    // 0x181456f0e: or rbx, r13
    rbx = v4945;

    // 0x181456f17: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3903;

    // 0x181456f1b: mov rax, rdx
    rax = v4974;

    // 0x181456f1e: shr rax, cl
    rax = t92;

    // 0x181456f21: mov rcx, rdx
    rcx = v4974;

    // 0x181456f24: sub rcx, rax
    rcx = t93;

    // 0x181456f27: imul rcx, rbx
    rcx = v4987;

    // 0x181456f2b: add rcx, rax
    rcx = t94;

    // 0x181456f33: mov edi, edx
    rdi = t95;

    // 0x181456f35: or edi, eax
    rdi = t96;

    // 0x181456f37: lea r11d, [rdx + rax]
    r11 = t97;

    // 0x181456f41: and r11d, r8d
    r11 = t98;

    // 0x181456f44: neg edi
    rdi = t99;

    // 0x181456f46: add edi, edx
    rdi = t100;

    // 0x181456f48: add edi, 0x3ff
    rdi = t101;

    // 0x181456f4e: and edi, r8d
    rdi = t102;

    // 0x181456f51: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3916;

    // 0x181456f55: sub r14, rsi
    r14 = t103;

    // 0x181456f58: imul r14, rbx
    r14 = v5070;

    // 0x181456f5c: add r14, rsi
    r14 = t104;

    // 0x181456f65: setb r8b
    r8 = t105;

    // 0x181456f6e: seta al
    rax = t106;

    // 0x181456f71: mov r11d, r8d
    r11 = t107;

    // 0x181456f74: sub r11d, eax
    r11 = t108;

    // 0x181456f77: mov r15, r11
    r15 = v5128;

    // 0x181456f7a: shl r15, 0x1f
    r15 = t109;

    // 0x181456f7e: or rdi, r15
    rdi = t110;

    // 0x181456f81: shr edx, 0x1f
    rdx = t111;

    // 0x181456f84: mov r15d, r8d
    r15 = t112;

    // 0x181456f87: add r15d, edx
    r15 = t113;

    // 0x181456f8a: sete r12b
    r12 = t114;

    // 0x181456f8e: and r8b, r12b
    r8 = t115;

    // 0x181456f94: mov r12, qword ptr [rbp - 0x68]
    r12 = v2792;

    // 0x181456f98: mov r15, qword ptr [rbp - 0x30]
    r15 = v4911;

    // 0x181456faa: seta cl
    rcx = t116;

    // 0x181456fad: add edx, eax
    rdx = t117;

    // 0x181456faf: sete r11b
    r11 = t118;

    // 0x181456fb3: and al, r11b
    rax = t119;

    // 0x181456fb6: or al, cl
    rax = t120;

    // 0x181456fb8: sub r8b, al
    r8 = t121;

    // 0x181456fc5: and rcx, rdi
    rcx = t122;

    // 0x181456fc8: movzx eax, r8b
    rax = t123;

    // 0x181456fcc: shl rax, 0x3e
    rax = t124;

    // 0x181456fd0: or rcx, rax
    rcx = t125;

    // 0x181456fd3: mov rax, qword ptr [rbp - 0x38]
    rax = v2796;

    // 0x181456fd7: sub rax, rsi
    rax = t126;

    // 0x181456fda: imul rax, rbx
    rax = v5290;

    // 0x181456fde: add rax, rsi
    rax = t127;

    // 0x181456fe1: mov r8, rax
    r8 = v5302;

    // 0x181456fe4: sub rsi, rcx
    rsi = t128;

    // 0x181456fe7: imul rsi, rbx
    rsi = v5312;

    // 0x181456feb: add rsi, rcx
    rsi = t129;

    // 0x181457000: mov r11, qword ptr [rbp - 0x28]
    r11 = v3346;

    // 0x181457007: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3929;

    // 0x18145700e: sub rdi, rax
    rdi = t130;

    // 0x18145701b: add rcx, rdi
    rcx = t131;

    // 0x18145701e: imul rcx, rbx
    rcx = v5366;

    // 0x18145702f: add rdi, rcx
    rdi = t132;

    // 0x181457071: sub rax, qword ptr [rbp - 0x40]
    rax = v5454;

    // 0x181457075: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3545;

    // 0x181457080: sub r10, rax
    r10 = v3743;

    // 0x18145708d: add r11, r10
    r11 = t133;

    // 0x181457090: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3667;

    // 0x18145709b: or r8, rbx
    r8 = v5464;

    // 0x18145709e: add r9, qword ptr [rbp - 0x48]
    r9 = t134;

    // 0x1814570a6: sub r9, rcx
    r9 = t135;

    // 0x1814570a9: sub r9, rdi
    r9 = v5513;

    // 0x1814570b6: add r10, r9
    r10 = t136;

    // 0x1814570b9: add rdi, rcx
    rdi = v5420;

    // 0x1814570cd: add rcx, r10
    rcx = v5549;

    // 0x1814570d8: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3890;

    // 0x1814570df: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4850;

    // 0x1814570e6: add rcx, rax
    rcx = v5584;

    // 0x1814570f6: add rax, r11
    rax = v5602;

    // 0x181457101: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4313;

    // 0x181457105: or rdx, qword ptr [rbp - 0x20]
    rdx = v4146;

    // 0x18145712f: add rcx, r8
    rcx = v5650;

    // 0x181457136: sub r8, rcx
    r8 = v5646;

    // 0x181457143: add rdx, r8
    rdx = v5672;

    // 0x18145714b: sub r8, rdx
    r8 = v5664;

    // 0x181457158: add rsi, r8
    rsi = v5694;

    // 0x181457166: add rax, rdi
    rax = v5580;

    // 0x181457169: add rax, rcx
    rax = v5716;

    // 0x18145716c: add rax, rdx
    rax = v5724;

    // 0x18145716f: add rax, rsi
    rax = v5732;

    // 0x181457189: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5561;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5610;

    // 0x18039059f: mov rsp, r12
    rsp = v5189;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t137;
    zmm0 = t138;
    zmm0 = t139;
    zmm0 = t140;
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;
    zmm0 = t147;

    // 0x1803905d6: mov r12, rsp
    r12 = v6587;

    // 0x1814567db: mov rbp, rsp
    rbp = v6679;

    // 0x1814567e5: mov r13, r12
    r13 = v6596;

    // 0x1814567f0: mov r15, qword ptr [r12 + 0x170]
    r15 = v5310;

    // 0x1814567f8: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6640;

    // 0x181456849: mov r11, rax
    r11 = v6771;

    // 0x181456884: mov r8, r15
    r8 = v6705;

    // 0x181456887: xor r8, rdi
    r8 = t148;

    // 0x18145688a: imul r8, rdi
    r8 = t149;

    // 0x18145688e: mov rcx, r8
    rcx = v6839;

    // 0x181456891: shr rcx, 0x3c
    rcx = t150;

    // 0x181456895: mov rdx, r8
    rdx = v6839;

    // 0x181456898: shr rdx, 0x20
    rdx = t151;

    // 0x18145689c: shr rdx, cl
    rdx = t152;

    // 0x1814568ac: xor rdx, r8
    rdx = t153;

    // 0x1814568af: imul rdx, rdi
    rdx = t154;

    // 0x1814568bd: mov rdi, r15
    rdi = v6705;

    // 0x1814568c0: xor rdi, rsi
    rdi = t155;

    // 0x1814568c3: imul rdi, rsi
    rdi = t156;

    // 0x1814568c7: mov rcx, rdi
    rcx = v6900;

    // 0x1814568ca: shr rcx, 0x3c
    rcx = t157;

    // 0x1814568ce: mov r8, rdi
    r8 = v6900;

    // 0x1814568d1: shr r8, 0x20
    r8 = t158;

    // 0x1814568d5: shr r8, cl
    r8 = t159;

    // 0x1814568d8: xor r8, rdi
    r8 = t160;

    // 0x1814568db: imul r8, rsi
    r8 = t161;

    // 0x1814568df: xor r8, rdx
    r8 = t162;

    // 0x1814568ec: mov r10, r15
    r10 = v6705;

    // 0x1814568ef: xor r10, r9
    r10 = t163;

    // 0x1814568f2: imul r10, r9
    r10 = t164;

    // 0x1814568f6: mov rcx, r10
    rcx = v6958;

    // 0x1814568f9: shr rcx, 0x3c
    rcx = t165;

    // 0x1814568fd: mov rdi, r10
    rdi = v6958;

    // 0x181456900: shr rdi, 0x20
    rdi = t166;

    // 0x181456904: shr rdi, cl
    rdi = t167;

    // 0x181456911: add rsi, r8
    rsi = t168;

    // 0x181456914: xor rdi, r10
    rdi = t169;

    // 0x181456917: imul rdi, r9
    rdi = t170;

    // 0x18145691b: xor rdi, rdx
    rdi = t171;

    // 0x181456928: mov r9, r15
    r9 = v6705;

    // 0x18145692f: xor r9, r8
    r9 = t172;

    // 0x181456932: imul r9, r8
    r9 = t173;

    // 0x181456936: mov rcx, r9
    rcx = v7037;

    // 0x181456939: shr rcx, 0x3c
    rcx = t174;

    // 0x18145693d: mov r10, r9
    r10 = v7037;

    // 0x181456940: shr r10, 0x20
    r10 = t175;

    // 0x181456944: shr r10, cl
    r10 = t176;

    // 0x181456951: xor rcx, rdi
    rcx = t177;

    // 0x181456954: xor r10, r9
    r10 = t178;

    // 0x181456957: imul r10, r8
    r10 = t179;

    // 0x18145695b: xor r10, rdx
    r10 = t180;

    // 0x181456968: xor r8, r10
    r8 = t181;

    // 0x181456987: or r8, rcx
    r8 = t182;

    // 0x18145698a: sete dil
    rdi = t183;

    // 0x181456998: mov r9, r15
    r9 = v6705;

    // 0x18145699b: xor r9, r8
    r9 = t184;

    // 0x18145699e: imul r9, r8
    r9 = t185;

    // 0x1814569a2: mov rcx, r9
    rcx = v7170;

    // 0x1814569a5: shr rcx, 0x3c
    rcx = t186;

    // 0x1814569a9: mov r10, r9
    r10 = v7170;

    // 0x1814569ac: shr r10, 0x20
    r10 = t187;

    // 0x1814569b0: shr r10, cl
    r10 = t188;

    // 0x1814569b3: xor r10, r9
    r10 = t189;

    // 0x1814569b6: imul r10, r8
    r10 = t190;

    // 0x1814569ba: xor r10, rdx
    r10 = t191;

    // 0x1814569ca: mov r14, qword ptr [r12 + 0x38]
    r14 = v5082;

    // 0x1814569d4: sete cl
    rcx = t192;

    // 0x1814569d7: and ecx, edi
    rcx = t193;

    // 0x1814569d9: imul rcx, rsi
    rcx = t194;

    // 0x1814569dd: mov r15, rcx
    r15 = v7241;

    // 0x1814569ec: mov r11, rbx
    r11 = v6707;

    // 0x1814569ff: mov r8, r14
    r8 = v7227;

    // 0x181456a02: xor r8, rdi
    r8 = t195;

    // 0x181456a05: imul r8, rdi
    r8 = t196;

    // 0x181456a09: mov rcx, r8
    rcx = v7279;

    // 0x181456a0c: shr rcx, 0x3c
    rcx = t197;

    // 0x181456a10: mov rsi, r8
    rsi = v7279;

    // 0x181456a13: shr rsi, 0x20
    rsi = t198;

    // 0x181456a17: shr rsi, cl
    rsi = t199;

    // 0x181456a24: mov r10, r14
    r10 = v7227;

    // 0x181456a27: xor r10, r9
    r10 = t200;

    // 0x181456a2a: imul r10, r9
    r10 = t201;

    // 0x181456a2e: mov rcx, r10
    rcx = v7319;

    // 0x181456a31: shr rcx, 0x3c
    rcx = t202;

    // 0x181456a35: mov rbx, r10
    rbx = v7319;

    // 0x181456a38: shr rbx, 0x20
    rbx = t203;

    // 0x181456a3c: shr rbx, cl
    rbx = t204;

    // 0x181456a3f: xor rsi, r8
    rsi = t205;

    // 0x181456a42: imul rsi, rdi
    rsi = t206;

    // 0x181456a46: xor rbx, r10
    rbx = t207;

    // 0x181456a49: imul rbx, r9
    rbx = t208;

    // 0x181456a4d: xor rbx, rsi
    rbx = t209;

    // 0x181456a5a: xor rdi, rbx
    rdi = t210;

    // 0x181456a67: mov r9, r14
    r9 = v7227;

    // 0x181456a6a: xor r9, r8
    r9 = t211;

    // 0x181456a6d: imul r9, r8
    r9 = t212;

    // 0x181456a71: mov rcx, r9
    rcx = v7397;

    // 0x181456a74: shr rcx, 0x3c
    rcx = t213;

    // 0x181456a78: mov r10, r9
    r10 = v7397;

    // 0x181456a7b: shr r10, 0x20
    r10 = t214;

    // 0x181456a7f: shr r10, cl
    r10 = t215;

    // 0x181456a82: xor r10, r9
    r10 = t216;

    // 0x181456a85: imul r10, r8
    r10 = t217;

    // 0x181456a89: xor r10, rsi
    r10 = t218;

    // 0x181456a96: xor rcx, r10
    rcx = t219;

    // 0x181456ab0: sub r12, r15
    r12 = t220;

    // 0x181456ab3: imul r12, r8
    r12 = v7475;

    // 0x181456ab7: or rcx, rdi
    rcx = t221;

    // 0x181456aba: sete bl
    rbx = t222;

    // 0x181456ac7: mov r8, r14
    r8 = v7227;

    // 0x181456aca: xor r8, rdi
    r8 = t223;

    // 0x181456acd: imul r8, rdi
    r8 = t224;

    // 0x181456ad1: mov rcx, r8
    rcx = v7507;

    // 0x181456ad4: shr rcx, 0x3c
    rcx = t225;

    // 0x181456ad8: mov r10, r8
    r10 = v7507;

    // 0x181456adb: shr r10, 0x20
    r10 = t226;

    // 0x181456adf: shr r10, cl
    r10 = t227;

    // 0x181456ae2: xor r10, r8
    r10 = t228;

    // 0x181456ae5: imul r10, rdi
    r10 = t229;

    // 0x181456ae9: and dl, bl
    rdx = t230;

    // 0x181456aeb: xor r10, rsi
    r10 = t231;

    // 0x181456b00: sete al
    rax = t232;

    // 0x181456b03: movzx ecx, dl
    rcx = t233;

    // 0x181456b06: and eax, ecx
    rax = t234;

    // 0x181456b19: mov rdi, r14
    rdi = v7227;

    // 0x181456b1c: xor rdi, rdx
    rdi = t235;

    // 0x181456b1f: imul rdi, rdx
    rdi = t236;

    // 0x181456b23: mov rcx, rdi
    rcx = v7609;

    // 0x181456b26: shr rcx, 0x3c
    rcx = t237;

    // 0x181456b2a: mov r10, rdi
    r10 = v7609;

    // 0x181456b2d: shr r10, 0x20
    r10 = t238;

    // 0x181456b31: shr r10, cl
    r10 = t239;

    // 0x181456b34: xor r10, rdi
    r10 = t240;

    // 0x181456b37: imul r10, rdx
    r10 = t241;

    // 0x181456b3b: xor r10, rsi
    r10 = t242;

    // 0x181456b3e: sub r10, r15
    r10 = t243;

    // 0x181456b45: mov rcx, r10
    rcx = v7656;

    // 0x181456b48: sub rcx, r12
    rcx = t244;

    // 0x181456b59: add rsi, rcx
    rsi = t245;

    // 0x181456b5c: imul rsi, rax
    rsi = t246;

    // 0x181456b71: mov r9, r11
    r9 = v7256;

    // 0x181456b86: mov r11, qword ptr [rbp - 0x38]
    r11 = v6705;

    // 0x181456b8a: mov r8, r11
    r8 = v7750;

    // 0x181456b8d: xor r8, rdi
    r8 = t247;

    // 0x181456b90: imul r8, rdi
    r8 = t248;

    // 0x181456b94: mov rcx, r8
    rcx = v7761;

    // 0x181456b97: shr rcx, 0x3c
    rcx = t249;

    // 0x181456b9b: mov rdx, r8
    rdx = v7761;

    // 0x181456b9e: shr rdx, 0x20
    rdx = t250;

    // 0x181456ba2: shr rdx, cl
    rdx = t251;

    // 0x181456ba5: mov rax, qword ptr [r13]
    rax = v6619;

    // 0x181456bb8: mov rax, qword ptr [r13 + 0x78]
    rax = v4999;

    // 0x181456bc0: mov rax, qword ptr [r13 + 0x80]
    rax = v5324;

    // 0x181456bcb: mov rax, qword ptr [r13 + 0xc8]
    rax = v5388;

    // 0x181456bdd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6792;

    // 0x181456be1: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7113;

    // 0x181456be9: xor rdx, r8
    rdx = t252;

    // 0x181456bec: imul rdx, rdi
    rdx = t253;

    // 0x181456bfa: mov r8, r11
    r8 = v7750;

    // 0x181456bfd: xor r8, rdi
    r8 = t254;

    // 0x181456c00: imul r8, rdi
    r8 = t255;

    // 0x181456c04: mov rcx, r8
    rcx = v7894;

    // 0x181456c07: shr rcx, 0x3c
    rcx = t256;

    // 0x181456c0b: mov rax, r8
    rax = v7894;

    // 0x181456c0e: shr rax, 0x20
    rax = t257;

    // 0x181456c12: shr rax, cl
    rax = t258;

    // 0x181456c15: xor rax, r8
    rax = t259;

    // 0x181456c18: imul rax, rdi
    rax = t260;

    // 0x181456c1c: xor rax, rdx
    rax = t261;

    // 0x181456c29: mov r8, r11
    r8 = v7750;

    // 0x181456c2c: xor r8, rdi
    r8 = t262;

    // 0x181456c2f: imul r8, rdi
    r8 = t263;

    // 0x181456c33: mov rcx, r8
    rcx = v7952;

    // 0x181456c36: shr rcx, 0x3c
    rcx = t264;

    // 0x181456c3a: mov rbx, r8
    rbx = v7952;

    // 0x181456c3d: shr rbx, 0x20
    rbx = t265;

    // 0x181456c41: shr rbx, cl
    rbx = t266;

    // 0x181456c4e: xor rcx, rax
    rcx = t267;

    // 0x181456c51: xor rbx, r8
    rbx = t268;

    // 0x181456c54: imul rbx, rdi
    rbx = t269;

    // 0x181456c58: xor rbx, rdx
    rbx = t270;

    // 0x181456c65: xor rax, rbx
    rax = t271;

    // 0x181456c6b: mov bl, byte ptr [rbp - 0x18]
    rbx = t272;

    // 0x181456c71: lea r9, [r15 + r12]
    r9 = t273;

    // 0x181456c75: add r9, rsi
    r9 = t274;

    // 0x181456c86: sub r8, r9
    r8 = t275;

    // 0x181456c91: imul r8, rdi
    r8 = v8051;

    // 0x181456c95: or rax, rcx
    rax = t276;

    // 0x181456c98: sete al
    rax = t277;

    // 0x181456ca9: mov r9, r11
    r9 = v7750;

    // 0x181456cac: mov r12, r11
    r12 = v7750;

    // 0x181456caf: xor r12, rdi
    r12 = t278;

    // 0x181456cb2: imul r12, rdi
    r12 = t279;

    // 0x181456cb6: mov rcx, r12
    rcx = v8109;

    // 0x181456cb9: shr rcx, 0x3c
    rcx = t280;

    // 0x181456cbd: mov r15, r12
    r15 = v8109;

    // 0x181456cc0: shr r15, 0x20
    r15 = t281;

    // 0x181456cc4: shr r15, cl
    r15 = t282;

    // 0x181456cc7: xor r15, r12
    r15 = t283;

    // 0x181456cca: imul r15, rdi
    r15 = t284;

    // 0x181456cce: and al, bl
    rax = t285;

    // 0x181456cd0: xor r15, rdx
    r15 = t286;

    // 0x181456ce2: sete sil
    rsi = t287;

    // 0x181456ce6: mov r11, rsi
    r11 = v8180;

    // 0x181456cf3: mov r15, r9
    r15 = v8098;

    // 0x181456cf6: xor r15, rsi
    r15 = t288;

    // 0x181456cf9: imul r15, rsi
    r15 = t289;

    // 0x181456cfd: mov rcx, r15
    rcx = v8195;

    // 0x181456d00: shr rcx, 0x3c
    rcx = t290;

    // 0x181456d04: mov rdi, r15
    rdi = v8195;

    // 0x181456d07: shr rdi, 0x20
    rdi = t291;

    // 0x181456d0b: shr rdi, cl
    rdi = t292;

    // 0x181456d0e: movzx eax, al
    rax = t293;

    // 0x181456d11: and r11d, eax
    r11 = t294;

    // 0x181456d18: xor rdi, r15
    rdi = t295;

    // 0x181456d1b: imul rdi, rsi
    rdi = t296;

    // 0x181456d1f: xor rdi, rdx
    rdi = t297;

    // 0x181456d22: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8030;

    // 0x181456d26: sub rdi, rbx
    rdi = t298;

    // 0x181456d29: sub rdi, r8
    rdi = t299;

    // 0x181456d36: mov r15, r14
    r15 = v7227;

    // 0x181456d39: xor r15, rdx
    r15 = t300;

    // 0x181456d3c: imul r15, rdx
    r15 = t301;

    // 0x181456d40: mov rcx, r15
    rcx = v8294;

    // 0x181456d43: shr rcx, 0x3c
    rcx = t302;

    // 0x181456d47: mov rax, r15
    rax = v8294;

    // 0x181456d4a: shr rax, 0x20
    rax = t303;

    // 0x181456d4e: shr rax, cl
    rax = t304;

    // 0x181456d5b: add rsi, rdi
    rsi = t305;

    // 0x181456d5e: imul rsi, r11
    rsi = t306;

    // 0x181456d62: lea rcx, [r8 + rsi]
    rcx = t307;

    // 0x181456d6a: add rcx, rbx
    rcx = t308;

    // 0x181456d77: sub rdi, rcx
    rdi = t309;

    // 0x181456d7a: xor rax, r15
    rax = t310;

    // 0x181456d7d: imul rax, rdx
    rax = t311;

    // 0x181456d8b: mov r12, r14
    r12 = v7227;

    // 0x181456d8e: xor r12, r15
    r12 = t312;

    // 0x181456d91: imul r12, r15
    r12 = t313;

    // 0x181456d95: mov rcx, r12
    rcx = v8390;

    // 0x181456d98: shr rcx, 0x3c
    rcx = t314;

    // 0x181456d9c: mov rdx, r12
    rdx = v8390;

    // 0x181456d9f: shr rdx, 0x20
    rdx = t315;

    // 0x181456da3: shr rdx, cl
    rdx = t316;

    // 0x181456da6: xor rdx, r12
    rdx = t317;

    // 0x181456da9: imul rdx, r15
    rdx = t318;

    // 0x181456dad: xor rdx, rax
    rdx = t319;

    // 0x181456dba: mov r11, r14
    r11 = v7227;

    // 0x181456dbd: xor r11, r15
    r11 = t320;

    // 0x181456dc0: imul r11, r15
    r11 = t321;

    // 0x181456dc4: mov rcx, r11
    rcx = v8448;

    // 0x181456dc7: shr rcx, 0x3c
    rcx = t322;

    // 0x181456dcb: mov r12, r11
    r12 = v8448;

    // 0x181456dce: shr r12, 0x20
    r12 = t323;

    // 0x181456dd2: shr r12, cl
    r12 = t324;

    // 0x181456ddf: xor rcx, rdx
    rcx = t325;

    // 0x181456de2: xor r12, r11
    r12 = t326;

    // 0x181456de5: imul r12, r15
    r12 = t327;

    // 0x181456de9: xor r12, rax
    r12 = t328;

    // 0x181456df6: xor rdx, r12
    rdx = t329;

    // 0x181456df9: mov r9, qword ptr [rbp - 0x28]
    r9 = v7256;

    // 0x181456e00: mov r13, qword ptr [rbp - 0x88]
    r13 = v6740;

    // 0x181456e16: or rdx, rcx
    rdx = t330;

    // 0x181456e19: sete dl
    rdx = t331;

    // 0x181456e26: mov r15, r14
    r15 = v7227;

    // 0x181456e29: xor r15, r11
    r15 = t332;

    // 0x181456e2c: imul r15, r11
    r15 = t333;

    // 0x181456e30: mov rcx, r15
    rcx = v8563;

    // 0x181456e33: shr rcx, 0x3c
    rcx = t334;

    // 0x181456e37: mov r12, r15
    r12 = v8563;

    // 0x181456e3a: shr r12, 0x20
    r12 = t335;

    // 0x181456e3e: shr r12, cl
    r12 = t336;

    // 0x181456e45: mov rbx, qword ptr [rbp - 0x98]
    rbx = v7128;

    // 0x181456e50: and dl, r13b
    rdx = t337;

    // 0x181456e53: xor r12, r15
    r12 = t338;

    // 0x181456e56: imul r12, r11
    r12 = t339;

    // 0x181456e5a: xor r12, rax
    r12 = t340;

    // 0x181456e6d: sete r13b
    r13 = t341;

    // 0x181456e81: mov r15, r14
    r15 = v7227;

    // 0x181456e84: xor r15, r11
    r15 = t342;

    // 0x181456e87: imul r15, r11
    r15 = t343;

    // 0x181456e8b: mov rcx, r15
    rcx = v8671;

    // 0x181456e8e: shr rcx, 0x3c
    rcx = t344;

    // 0x181456e92: mov r9, r15
    r9 = v8671;

    // 0x181456e95: shr r9, 0x20
    r9 = t345;

    // 0x181456e99: shr r9, cl
    r9 = t346;

    // 0x181456e9c: xor r9, r15
    r9 = t347;

    // 0x181456e9f: imul r9, r11
    r9 = t348;

    // 0x181456ea3: xor r9, rax
    r9 = t349;

    // 0x181456ea6: mov rax, r9
    rax = v8711;

    // 0x181456ea9: sub rax, qword ptr [rbp - 0x10]
    rax = t350;

    // 0x181456ead: sub rax, r8
    rax = t351;

    // 0x181456eb0: sub rax, rsi
    rax = t352;

    // 0x181456eb3: sub rax, rdi
    rax = v8736;

    // 0x181456ec0: add rcx, rax
    rcx = t353;

    // 0x181456ec3: mov rax, qword ptr [rbp - 0x48]
    rax = v7790;

    // 0x181456ec7: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7245;

    // 0x181456ecb: lea rdx, [rsi + rax]
    rdx = t354;

    // 0x181456ed3: mov rax, qword ptr [rbp - 0x30]
    rax = v7483;

    // 0x181456ed7: add rax, rdx
    rax = t355;

    // 0x181456eda: add rax, qword ptr [rbp - 0x60]
    rax = t356;

    // 0x181456ede: add rax, qword ptr [rbp - 0x58]
    rax = t357;

    // 0x181456ee2: add rax, rdi
    rax = v8797;

    // 0x181456ef3: add rax, rdx
    rax = t358;

    // 0x181456ef6: add rax, rcx
    rax = v8819;

    // 0x181456efd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7256;

    // 0x181456f0e: or rbx, r13
    rbx = v8861;

    // 0x181456f17: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7816;

    // 0x181456f1b: mov rax, rdx
    rax = v8890;

    // 0x181456f1e: shr rax, cl
    rax = t359;

    // 0x181456f21: mov rcx, rdx
    rcx = v8890;

    // 0x181456f24: sub rcx, rax
    rcx = t360;

    // 0x181456f27: imul rcx, rbx
    rcx = v8903;

    // 0x181456f2b: add rcx, rax
    rcx = t361;

    // 0x181456f33: mov edi, edx
    rdi = t362;

    // 0x181456f35: or edi, eax
    rdi = t363;

    // 0x181456f37: lea r11d, [rdx + rax]
    r11 = t364;

    // 0x181456f41: and r11d, r8d
    r11 = t365;

    // 0x181456f44: neg edi
    rdi = t366;

    // 0x181456f46: add edi, edx
    rdi = t367;

    // 0x181456f48: add edi, 0x3ff
    rdi = t368;

    // 0x181456f4e: and edi, r8d
    rdi = t369;

    // 0x181456f51: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7829;

    // 0x181456f55: sub r14, rsi
    r14 = t370;

    // 0x181456f58: imul r14, rbx
    r14 = v8986;

    // 0x181456f5c: add r14, rsi
    r14 = t371;

    // 0x181456f65: setb r8b
    r8 = t372;

    // 0x181456f6e: seta al
    rax = t373;

    // 0x181456f71: mov r11d, r8d
    r11 = t374;

    // 0x181456f74: sub r11d, eax
    r11 = t375;

    // 0x181456f77: mov r15, r11
    r15 = v9044;

    // 0x181456f7a: shl r15, 0x1f
    r15 = t376;

    // 0x181456f7e: or rdi, r15
    rdi = t377;

    // 0x181456f81: shr edx, 0x1f
    rdx = t378;

    // 0x181456f84: mov r15d, r8d
    r15 = t379;

    // 0x181456f87: add r15d, edx
    r15 = t380;

    // 0x181456f8a: sete r12b
    r12 = t381;

    // 0x181456f8e: and r8b, r12b
    r8 = t382;

    // 0x181456f94: mov r12, qword ptr [rbp - 0x68]
    r12 = v6701;

    // 0x181456f98: mov r15, qword ptr [rbp - 0x30]
    r15 = v8827;

    // 0x181456faa: seta cl
    rcx = t383;

    // 0x181456fad: add edx, eax
    rdx = t384;

    // 0x181456faf: sete r11b
    r11 = t385;

    // 0x181456fb3: and al, r11b
    rax = t386;

    // 0x181456fb6: or al, cl
    rax = t387;

    // 0x181456fb8: sub r8b, al
    r8 = t388;

    // 0x181456fc5: and rcx, rdi
    rcx = t389;

    // 0x181456fc8: movzx eax, r8b
    rax = t390;

    // 0x181456fcc: shl rax, 0x3e
    rax = t391;

    // 0x181456fd0: or rcx, rax
    rcx = t392;

    // 0x181456fd3: mov rax, qword ptr [rbp - 0x38]
    rax = v6705;

    // 0x181456fd7: sub rax, rsi
    rax = t393;

    // 0x181456fda: imul rax, rbx
    rax = v9206;

    // 0x181456fde: add rax, rsi
    rax = t394;

    // 0x181456fe1: mov r8, rax
    r8 = v9218;

    // 0x181456fe4: sub rsi, rcx
    rsi = t395;

    // 0x181456fe7: imul rsi, rbx
    rsi = v9228;

    // 0x181456feb: add rsi, rcx
    rsi = t396;

    // 0x181457000: mov r11, qword ptr [rbp - 0x28]
    r11 = v7256;

    // 0x181457007: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7842;

    // 0x18145700e: sub rdi, rax
    rdi = t397;

    // 0x18145701b: add rcx, rdi
    rcx = t398;

    // 0x18145701e: imul rcx, rbx
    rcx = v9282;

    // 0x18145702f: add rdi, rcx
    rdi = t399;

    // 0x181457071: sub rax, qword ptr [rbp - 0x40]
    rax = t400;

    // 0x181457075: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7455;

    // 0x18145707c: imul rax, rbx
    rax = v9372;

    // 0x181457080: sub r10, rax
    r10 = t401;

    // 0x18145708d: add r11, r10
    r11 = t402;

    // 0x181457090: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7580;

    // 0x181457097: imul r11, r8
    r11 = t403;

    // 0x18145709b: or r8, rbx
    r8 = t404;

    // 0x18145709e: add r9, qword ptr [rbp - 0x48]
    r9 = t405;

    // 0x1814570a2: imul rdi, r8
    rdi = t406;

    // 0x1814570a6: sub r9, rcx
    r9 = t407;

    // 0x1814570a9: sub r9, rdi
    r9 = t408;

    // 0x1814570b6: add r10, r9
    r10 = t409;

    // 0x1814570b9: add rdi, rcx
    rdi = t410;

    // 0x1814570c6: add rcx, rdi
    rcx = t411;

    // 0x1814570cd: add rcx, r10
    rcx = v9465;

    // 0x1814570d8: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7803;

    // 0x1814570df: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8766;

    // 0x1814570e3: add rcx, rdi
    rcx = t412;

    // 0x1814570e6: add rcx, rax
    rcx = t413;

    // 0x1814570f3: add rax, rcx
    rax = t414;

    // 0x1814570f6: add rax, r11
    rax = t415;

    // 0x181457101: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8229;

    // 0x181457105: or rdx, qword ptr [rbp - 0x20]
    rdx = t416;

    // 0x181457113: imul rax, r8
    rax = t417;

    // 0x181457121: imul r8, rcx
    r8 = t418;

    // 0x18145712f: add rcx, r8
    rcx = t419;

    // 0x181457132: imul rcx, rdx
    rcx = t420;

    // 0x181457136: sub r8, rcx
    r8 = t421;

    // 0x181457143: add rdx, r8
    rdx = t422;

    // 0x18145714b: sub r8, rdx
    r8 = v9580;

    // 0x181457158: add rsi, r8
    rsi = t423;

    // 0x18145715b: add rsi, 0x67cde
    rsi = t424;

    // 0x181457166: add rax, rdi
    rax = t425;

    // 0x181457169: add rax, rcx
    rax = t426;

    // 0x18145716c: add rax, rdx
    rax = v9640;

    // 0x18145716f: add rax, rsi
    rax = v9648;

    // 0x18145717c: add rcx, rax
    rcx = t427;

    // 0x18145717f: add rcx, r15
    rcx = t428;

    // 0x181457189: pop rbp
    rbp = v5774;

    // 0x1803f8688: mov rsp, r12
    rsp = v9105;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8998;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8915;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9240;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9304;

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
    rsi = v2058;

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
    rax = v9226;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f8698: ret
    rsp = 0x7fff001ff040;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t436;
    *(uint8_t*)0x7fff001fee7e = t437;
    *(uint8_t*)0x7fff001fee7d = t438;
    *(uint8_t*)0x7fff001fee7c = t439;
    *(uint8_t*)0x7fff001fee7b = t440;
    *(uint8_t*)0x7fff001fee7a = t441;
    *(uint8_t*)0x7fff001fee79 = t442;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t443;
    *(uint8_t*)0x7fff001fee26 = t444;
    *(uint8_t*)0x7fff001fee25 = t445;
    *(uint8_t*)0x7fff001fee24 = t446;
    *(uint8_t*)0x7fff001fee23 = t447;
    *(uint8_t*)0x7fff001fee22 = t448;
    *(uint8_t*)0x7fff001fee21 = t449;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t450;
    *(uint8_t*)0x7fff001feebe = t451;
    *(uint8_t*)0x7fff001feebd = t452;
    *(uint8_t*)0x7fff001feebc = t453;
    *(uint8_t*)0x7fff001feebb = t454;
    *(uint8_t*)0x7fff001feeba = t455;
    *(uint8_t*)0x7fff001feeb9 = t456;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t457;
    *(uint8_t*)0x7fff001feec6 = t458;
    *(uint8_t*)0x7fff001feec5 = t459;
    *(uint8_t*)0x7fff001feec4 = t460;
    *(uint8_t*)0x7fff001feec3 = t461;
    *(uint8_t*)0x7fff001feec2 = t462;
    *(uint8_t*)0x7fff001feec1 = t463;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t464;
    *(uint8_t*)0x7fff001feee6 = t465;
    *(uint8_t*)0x7fff001feee5 = t466;
    *(uint8_t*)0x7fff001feee4 = t467;
    *(uint8_t*)0x7fff001feee3 = t468;
    *(uint8_t*)0x7fff001feee2 = t469;
    *(uint8_t*)0x7fff001feee1 = t470;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t471;
    *(uint8_t*)0x7fff001feefe = t472;
    *(uint8_t*)0x7fff001feefd = t473;
    *(uint8_t*)0x7fff001feefc = t474;
    *(uint8_t*)0x7fff001feefb = t475;
    *(uint8_t*)0x7fff001feefa = t476;
    *(uint8_t*)0x7fff001feef9 = t477;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t478;
    *(uint8_t*)0x7fff001fef0e = t479;
    *(uint8_t*)0x7fff001fef0d = t480;
    *(uint8_t*)0x7fff001fef0c = t481;
    *(uint8_t*)0x7fff001fef0b = t482;
    *(uint8_t*)0x7fff001fef0a = t483;
    *(uint8_t*)0x7fff001fef09 = t484;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t485;
    *(uint8_t*)0x7fff001fef36 = t486;
    *(uint8_t*)0x7fff001fef35 = t487;
    *(uint8_t*)0x7fff001fef34 = t488;
    *(uint8_t*)0x7fff001fef33 = t489;
    *(uint8_t*)0x7fff001fef32 = t490;
    *(uint8_t*)0x7fff001fef31 = t491;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t492;
    *(uint8_t*)0x7fff001fef66 = t493;
    *(uint8_t*)0x7fff001fef65 = t494;
    *(uint8_t*)0x7fff001fef64 = t495;
    *(uint8_t*)0x7fff001fef63 = t496;
    *(uint8_t*)0x7fff001fef62 = t497;
    *(uint8_t*)0x7fff001fef61 = t498;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t499;
    *(uint8_t*)0x7fff001fef7e = t500;
    *(uint8_t*)0x7fff001fef7d = t501;
    *(uint8_t*)0x7fff001fef7c = t502;
    *(uint8_t*)0x7fff001fef7b = t503;
    *(uint8_t*)0x7fff001fef7a = t504;
    *(uint8_t*)0x7fff001fef79 = t505;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t506;
    *(uint8_t*)0x7fff001fefbe = t507;
    *(uint8_t*)0x7fff001fefbd = t508;
    *(uint8_t*)0x7fff001fefbc = t509;
    *(uint8_t*)0x7fff001fefbb = t510;
    *(uint8_t*)0x7fff001fefba = t511;
    *(uint8_t*)0x7fff001fefb9 = t512;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x18040bc50: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18084138d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18084139e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814567da: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18145680a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3cfb735b5f39e6a9;

    // 0x18145681e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3cfb735b5f39e6aa;

    // 0x181456866: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2883;

    // 0x18145692b: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x18145696b: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x181456976: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3204;

    // 0x18145697e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3219;

    // 0x1814569c7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7c3b1322f1e12bd7;

    // 0x1814569ef: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcdfdb022ea80e122;

    // 0x181456a9f: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3545;

    // 0x181456af8: cmp r10, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x181456b08: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3667;

    // 0x181456b41: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3335;

    // 0x181456b4b: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3573;

    // 0x181456b60: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3793;

    // 0x181456b6e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa3541f0cd4a14058;

    // 0x181456b74: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3346;

    // 0x181456ba9: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3877;

    // 0x181456bb1: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v3890;

    // 0x181456bbc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t514;
    *(uint8_t*)0x7fff001fedc6 = t515;
    *(uint8_t*)0x7fff001fedc5 = t516;
    *(uint8_t*)0x7fff001fedc4 = t517;
    *(uint8_t*)0x7fff001fedc3 = t518;
    *(uint8_t*)0x7fff001fedc2 = t519;
    *(uint8_t*)0x7fff001fedc1 = t520;
    *(uint64_t*)0x7fff001fedc0 = v3903;

    // 0x181456bc7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t521;
    *(uint8_t*)0x7fff001fedb6 = t522;
    *(uint8_t*)0x7fff001fedb5 = t523;
    *(uint8_t*)0x7fff001fedb4 = t524;
    *(uint8_t*)0x7fff001fedb3 = t525;
    *(uint8_t*)0x7fff001fedb2 = t526;
    *(uint8_t*)0x7fff001fedb1 = t527;
    *(uint64_t*)0x7fff001fedb0 = v3916;

    // 0x181456bd2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t528;
    *(uint8_t*)0x7fff001feda6 = t529;
    *(uint8_t*)0x7fff001feda5 = t530;
    *(uint8_t*)0x7fff001feda4 = t531;
    *(uint8_t*)0x7fff001feda3 = t532;
    *(uint8_t*)0x7fff001feda2 = t533;
    *(uint8_t*)0x7fff001feda1 = t534;
    *(uint64_t*)0x7fff001feda0 = v3929;

    // 0x181456be5: mov qword ptr [rbx + rax], rcx
    *(uint64_t*)0x7fff001fede0 = v3944;

    // 0x181456c78: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4117;

    // 0x181456c8d: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4146;

    // 0x181456ca5: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x181456cdf: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x62d1ecaf3b6b6ba9;

    // 0x181456d14: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4313;

    // 0x181456d66: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4421;

    // 0x181456e0e: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4610;

    // 0x181456e4c: mov qword ptr [rbx + rcx], r14
    *(uint8_t*)0x7fff001fede7 = t535;
    *(uint8_t*)0x7fff001fede6 = t536;
    *(uint8_t*)0x7fff001fede5 = t537;
    *(uint8_t*)0x7fff001fede4 = t538;
    *(uint8_t*)0x7fff001fede3 = t539;
    *(uint8_t*)0x7fff001fede2 = t540;
    *(uint8_t*)0x7fff001fede1 = t541;
    *(uint64_t*)0x7fff001fede0 = v3318;

    // 0x181456e6a: cmp r12, rcx
    *(bytes<0>*)<sym> = t542;

    // 0x181456ecf: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4850;

    // 0x181456ef9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4911;

    // 0x181456f33: mov edi, edx
    *(bytes<0>*)<sym> = t543;

    // 0x181456f35: or edi, eax
    *(bytes<0>*)<sym> = t544;

    // 0x181456f37: lea r11d, [rdx + rax]
    *(bytes<0>*)<sym> = t545;

    // 0x181456f41: and r11d, r8d
    *(bytes<0>*)<sym> = t546;

    // 0x181456f44: neg edi
    *(bytes<0>*)<sym> = t547;

    // 0x181456f46: add edi, edx
    *(bytes<0>*)<sym> = t548;

    // 0x181456f48: add edi, 0x3ff
    *(bytes<0>*)<sym> = t549;

    // 0x181456f4e: and edi, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x181456f62: cmp r11d, eax
    *(bytes<0>*)<sym> = t551;

    // 0x181456f6b: cmp edi, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x181456f71: mov r11d, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x181456f74: sub r11d, eax
    *(bytes<0>*)<sym> = t554;

    // 0x181456f81: shr edx, 0x1f
    *(bytes<0>*)<sym> = t555;

    // 0x181456f84: mov r15d, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x181456f87: add r15d, edx
    *(bytes<0>*)<sym> = t556;

    // 0x181456f91: cmp r11d, r15d
    *(bytes<0>*)<sym> = t557;

    // 0x181456f9c: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v5191;

    // 0x181456fa0: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t558;
    *(uint8_t*)0x7fff001fee7e = t559;
    *(uint8_t*)0x7fff001fee7d = t560;
    *(uint8_t*)0x7fff001fee7c = t561;
    *(uint8_t*)0x7fff001fee7b = t562;
    *(uint8_t*)0x7fff001fee7a = t563;
    *(uint8_t*)0x7fff001fee79 = t564;
    *(uint64_t*)0x7fff001fee78 = v5082;

    // 0x181456fa5: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t565;
    *(uint8_t*)0x7fff001feebe = t566;
    *(uint8_t*)0x7fff001feebd = t567;
    *(uint8_t*)0x7fff001feebc = t568;
    *(uint8_t*)0x7fff001feebb = t569;
    *(uint8_t*)0x7fff001feeba = t570;
    *(uint8_t*)0x7fff001feeb9 = t571;
    *(uint64_t*)0x7fff001feeb8 = v4999;

    // 0x181456fad: add edx, eax
    *(bytes<0>*)<sym> = t572;

    // 0x181456fc8: movzx eax, r8b
    *(bytes<0>*)<sym> = t573;
    *(bytes<0>*)<sym> = t574;

    // 0x181456fee: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t575;
    *(uint8_t*)0x7fff001feec6 = t576;
    *(uint8_t*)0x7fff001feec5 = t577;
    *(uint8_t*)0x7fff001feec4 = t578;
    *(uint8_t*)0x7fff001feec3 = t579;
    *(uint8_t*)0x7fff001feec2 = t580;
    *(uint8_t*)0x7fff001feec1 = t581;
    *(uint64_t*)0x7fff001feec0 = v5324;

    // 0x181457032: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t582;
    *(uint8_t*)0x7fff001fef0e = t583;
    *(uint8_t*)0x7fff001fef0d = t584;
    *(uint8_t*)0x7fff001fef0c = t585;
    *(uint8_t*)0x7fff001fef0b = t586;
    *(uint8_t*)0x7fff001fef0a = t587;
    *(uint8_t*)0x7fff001fef09 = t588;
    *(uint64_t*)0x7fff001fef08 = v5388;

    // 0x18145703a: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t589;
    *(uint8_t*)0x7fff001fefb6 = t590;
    *(uint8_t*)0x7fff001fefb5 = t591;
    *(uint8_t*)0x7fff001fefb4 = t592;
    *(uint8_t*)0x7fff001fefb3 = t593;
    *(uint8_t*)0x7fff001fefb2 = t594;
    *(uint8_t*)0x7fff001fefb1 = t595;
    *(uint64_t*)0x7fff001fefb0 = v5310;

    // 0x1814570d0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5561;

    // 0x1814570f9: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5610;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5778;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x380000000000000000;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t596;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2633;
    *(uint8_t*)0x7fff001feff6 = v2634;
    *(uint8_t*)0x7fff001feff5 = v2635;
    *(uint8_t*)0x7fff001feff4 = v2636;
    *(uint8_t*)0x7fff001feff3 = v2637;
    *(uint8_t*)0x7fff001feff2 = v2638;
    *(uint8_t*)0x7fff001feff1 = v2639;
    *(uint8_t*)0x7fff001feff0 = v2640;
    *(uint8_t*)0x7fff001fefef = v5408;
    *(uint8_t*)0x7fff001fefee = v5409;
    *(uint8_t*)0x7fff001fefed = v5410;
    *(uint8_t*)0x7fff001fefec = v5411;
    *(uint8_t*)0x7fff001fefeb = v5412;
    *(uint8_t*)0x7fff001fefea = v5413;
    *(uint8_t*)0x7fff001fefe9 = v5414;
    *(uint128_t*)0x7fff001fefe8 = v5864;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t597;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2554;
    *(uint8_t*)0x7fff001fefb6 = v2555;
    *(uint8_t*)0x7fff001fefb5 = v2556;
    *(uint8_t*)0x7fff001fefb4 = v2557;
    *(uint8_t*)0x7fff001fefb3 = v2558;
    *(uint8_t*)0x7fff001fefb2 = v2559;
    *(uint8_t*)0x7fff001fefb1 = v2560;
    *(uint8_t*)0x7fff001fefaf = v2535;
    *(uint8_t*)0x7fff001fefae = v2536;
    *(uint8_t*)0x7fff001fefad = v2537;
    *(uint8_t*)0x7fff001fefac = v2538;
    *(uint8_t*)0x7fff001fefab = v2539;
    *(uint8_t*)0x7fff001fefaa = v2540;
    *(uint8_t*)0x7fff001fefa9 = v2541;
    *(uint128_t*)0x7fff001fefa8 = v5985;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t598;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2543;
    *(uint8_t*)0x7fff001fefa6 = v2544;
    *(uint8_t*)0x7fff001fefa5 = v2545;
    *(uint8_t*)0x7fff001fefa4 = v2546;
    *(uint8_t*)0x7fff001fefa3 = v2547;
    *(uint8_t*)0x7fff001fefa2 = v2548;
    *(uint8_t*)0x7fff001fefa1 = v2549;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v6016;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t599;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2475;
    *(uint8_t*)0x7fff001fef76 = v2476;
    *(uint8_t*)0x7fff001fef75 = v2477;
    *(uint8_t*)0x7fff001fef74 = v2478;
    *(uint8_t*)0x7fff001fef73 = v2479;
    *(uint8_t*)0x7fff001fef72 = v2480;
    *(uint8_t*)0x7fff001fef71 = v2481;
    *(uint8_t*)0x7fff001fef70 = v2482;
    *(uint8_t*)0x7fff001fef6f = v2464;
    *(uint8_t*)0x7fff001fef6e = v2465;
    *(uint8_t*)0x7fff001fef6d = v2466;
    *(uint8_t*)0x7fff001fef6c = v2467;
    *(uint8_t*)0x7fff001fef6b = v2468;
    *(uint8_t*)0x7fff001fef6a = v2469;
    *(uint8_t*)0x7fff001fef69 = v2470;
    *(uint128_t*)0x7fff001fef68 = v6107;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t600;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v5397;
    *(uint8_t*)0x7fff001fef46 = v5398;
    *(uint8_t*)0x7fff001fef45 = v5399;
    *(uint8_t*)0x7fff001fef44 = v5400;
    *(uint8_t*)0x7fff001fef43 = v5401;
    *(uint8_t*)0x7fff001fef42 = v5402;
    *(uint8_t*)0x7fff001fef41 = v5403;
    *(uint8_t*)0x7fff001fef3f = v2401;
    *(uint8_t*)0x7fff001fef3e = v2402;
    *(uint8_t*)0x7fff001fef3d = v2403;
    *(uint8_t*)0x7fff001fef3c = v2404;
    *(uint8_t*)0x7fff001fef3b = v2405;
    *(uint8_t*)0x7fff001fef3a = v2406;
    *(uint8_t*)0x7fff001fef39 = v2407;
    *(uint128_t*)0x7fff001fef38 = v6198;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t601;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2376;
    *(uint8_t*)0x7fff001fef36 = v2377;
    *(uint8_t*)0x7fff001fef35 = v2378;
    *(uint8_t*)0x7fff001fef34 = v2379;
    *(uint8_t*)0x7fff001fef33 = v2380;
    *(uint8_t*)0x7fff001fef32 = v2381;
    *(uint8_t*)0x7fff001fef31 = v2382;
    *(uint8_t*)0x7fff001fef2f = v2357;
    *(uint8_t*)0x7fff001fef2e = v2358;
    *(uint8_t*)0x7fff001fef2d = v2359;
    *(uint8_t*)0x7fff001fef2c = v2360;
    *(uint8_t*)0x7fff001fef2b = v2361;
    *(uint8_t*)0x7fff001fef2a = v2362;
    *(uint8_t*)0x7fff001fef29 = v2363;
    *(uint128_t*)0x7fff001fef28 = v6229;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t602;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2365;
    *(uint8_t*)0x7fff001fef26 = v2366;
    *(uint8_t*)0x7fff001fef25 = v2367;
    *(uint8_t*)0x7fff001fef24 = v2368;
    *(uint8_t*)0x7fff001fef23 = v2369;
    *(uint8_t*)0x7fff001fef22 = v2370;
    *(uint8_t*)0x7fff001fef21 = v2371;
    *(uint8_t*)0x7fff001fef1f = v2346;
    *(uint8_t*)0x7fff001fef1e = v2347;
    *(uint8_t*)0x7fff001fef1d = v2348;
    *(uint8_t*)0x7fff001fef1c = v2349;
    *(uint8_t*)0x7fff001fef1b = v2350;
    *(uint8_t*)0x7fff001fef1a = v2351;
    *(uint8_t*)0x7fff001fef19 = v2352;
    *(uint128_t*)0x7fff001fef18 = v6260;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t603;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2316;
    *(uint8_t*)0x7fff001fef06 = v2317;
    *(uint8_t*)0x7fff001fef05 = v2318;
    *(uint8_t*)0x7fff001fef04 = v2319;
    *(uint8_t*)0x7fff001fef03 = v2320;
    *(uint8_t*)0x7fff001fef02 = v2321;
    *(uint8_t*)0x7fff001fef01 = v2322;
    *(uint8_t*)0x7fff001feeff = v5333;
    *(uint8_t*)0x7fff001feefe = v5334;
    *(uint8_t*)0x7fff001feefd = v5335;
    *(uint8_t*)0x7fff001feefc = v5336;
    *(uint8_t*)0x7fff001feefb = v5337;
    *(uint8_t*)0x7fff001feefa = v5338;
    *(uint8_t*)0x7fff001feef9 = v5339;
    *(uint128_t*)0x7fff001feef8 = v6321;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t604;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v5216;
    *(uint8_t*)0x7fff001feef6 = v5217;
    *(uint8_t*)0x7fff001feef5 = v5218;
    *(uint8_t*)0x7fff001feef4 = v5219;
    *(uint8_t*)0x7fff001feef3 = v5220;
    *(uint8_t*)0x7fff001feef2 = v5221;
    *(uint8_t*)0x7fff001feef1 = v5222;
    *(uint8_t*)0x7fff001feeef = v2275;
    *(uint8_t*)0x7fff001feeee = v2276;
    *(uint8_t*)0x7fff001feeed = v2277;
    *(uint8_t*)0x7fff001feeec = v2278;
    *(uint8_t*)0x7fff001feeeb = v2279;
    *(uint8_t*)0x7fff001feeea = v2280;
    *(uint8_t*)0x7fff001feee9 = v2281;
    *(uint128_t*)0x7fff001feee8 = v6352;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x7f;
    *(uint8_t*)0x7fff001feeca = 0xff;
    *(uint8_t*)0x7fff001feec9 = 0xb6;
    *(uint128_t*)0x7fff001feec8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t605;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v5205;
    *(uint8_t*)0x7fff001feeb6 = v5206;
    *(uint8_t*)0x7fff001feeb5 = v5207;
    *(uint8_t*)0x7fff001feeb4 = v5208;
    *(uint8_t*)0x7fff001feeb3 = v5209;
    *(uint8_t*)0x7fff001feeb2 = v5210;
    *(uint8_t*)0x7fff001feeb1 = v5211;
    *(uint8_t*)0x7fff001feeaf = v2146;
    *(uint8_t*)0x7fff001feeae = v2147;
    *(uint8_t*)0x7fff001feead = v2148;
    *(uint8_t*)0x7fff001feeac = v2149;
    *(uint8_t*)0x7fff001feeab = v2150;
    *(uint8_t*)0x7fff001feeaa = v2151;
    *(uint8_t*)0x7fff001feea9 = v2152;
    *(uint128_t*)0x7fff001feea8 = v6473;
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
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t606;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v5194;
    *(uint8_t*)0x7fff001fee7e = v5195;
    *(uint8_t*)0x7fff001fee7d = v5196;
    *(uint8_t*)0x7fff001fee7c = v5197;
    *(uint8_t*)0x7fff001fee7b = v5198;
    *(uint8_t*)0x7fff001fee7a = v5199;
    *(uint8_t*)0x7fff001fee79 = v5200;
    *(uint128_t*)0x7fff001fee78 = v6564;

    // 0x18089fdbd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee78 = v6619;

    // 0x18089fdce: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff010 = v6640;

    // 0x1814567da: push rbp
    *(uint8_t*)0x7fff001fee67 = t607;
    *(uint8_t*)0x7fff001fee66 = t608;
    *(uint8_t*)0x7fff001fee65 = t609;
    *(uint8_t*)0x7fff001fee64 = t610;
    *(uint8_t*)0x7fff001fee63 = t611;
    *(uint8_t*)0x7fff001fee62 = t612;
    *(uint8_t*)0x7fff001fee61 = t613;
    *(uint64_t*)0x7fff001fee60 = v5774;

    // 0x18145680a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9d4f4de6fa8bd949;

    // 0x18145680d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee5f = 0x1;

    // 0x18145681e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9d4f4de6fa8bd94a;

    // 0x181456866: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v6792;

    // 0x18145692b: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fee2f = t614;
    *(uint8_t*)0x7fff001fee2e = t615;
    *(uint8_t*)0x7fff001fee2d = t616;
    *(uint8_t*)0x7fff001fee2c = t617;
    *(uint8_t*)0x7fff001fee2b = t618;
    *(uint8_t*)0x7fff001fee2a = t619;
    *(uint8_t*)0x7fff001fee29 = t620;
    *(uint64_t*)0x7fff001fee28 = v6705;

    // 0x18145696b: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6740;

    // 0x181456976: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee40 = v7113;

    // 0x18145697e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7128;

    // 0x1814569c7: cmp r10, rcx
    *(bytes<0>*)<sym> = t621;

    // 0x1814569d7: and ecx, edi
    *(bytes<0>*)<sym> = t622;

    // 0x1814569ef: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2e518aae85d2d3c2;

    // 0x181456a9f: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7455;

    // 0x181456af8: cmp r10, rcx
    *(bytes<0>*)<sym> = t623;

    // 0x181456b03: movzx ecx, dl
    *(bytes<0>*)<sym> = t624;
    *(bytes<0>*)<sym> = t625;

    // 0x181456b06: and eax, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x181456b08: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fedbf = t627;
    *(uint8_t*)0x7fff001fedbe = t628;
    *(uint8_t*)0x7fff001fedbd = t629;
    *(uint8_t*)0x7fff001fedbc = t630;
    *(uint8_t*)0x7fff001fedbb = t631;
    *(uint8_t*)0x7fff001fedba = t632;
    *(uint8_t*)0x7fff001fedb9 = t633;
    *(uint64_t*)0x7fff001fedb8 = v7580;

    // 0x181456b41: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fee27 = t634;
    *(uint8_t*)0x7fff001fee26 = t635;
    *(uint8_t*)0x7fff001fee25 = t636;
    *(uint8_t*)0x7fff001fee24 = t637;
    *(uint8_t*)0x7fff001fee23 = t638;
    *(uint8_t*)0x7fff001fee22 = t639;
    *(uint8_t*)0x7fff001fee21 = t640;
    *(uint64_t*)0x7fff001fee20 = v7245;

    // 0x181456b4b: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee37 = t641;
    *(uint8_t*)0x7fff001fee36 = t642;
    *(uint8_t*)0x7fff001fee35 = t643;
    *(uint8_t*)0x7fff001fee34 = t644;
    *(uint8_t*)0x7fff001fee33 = t645;
    *(uint8_t*)0x7fff001fee32 = t646;
    *(uint8_t*)0x7fff001fee31 = t647;
    *(uint64_t*)0x7fff001fee30 = v7483;

    // 0x181456b60: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fee07 = t648;
    *(uint8_t*)0x7fff001fee06 = t649;
    *(uint8_t*)0x7fff001fee05 = t650;
    *(uint8_t*)0x7fff001fee04 = t651;
    *(uint8_t*)0x7fff001fee03 = t652;
    *(uint8_t*)0x7fff001fee02 = t653;
    *(uint8_t*)0x7fff001fee01 = t654;
    *(uint64_t*)0x7fff001fee00 = v7706;

    // 0x181456b6e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3a7f9986ff332f8;

    // 0x181456b74: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee3f = 0x8e;
    *(uint8_t*)0x7fff001fee3e = 0xa7;
    *(uint8_t*)0x7fff001fee3d = 0x9d;
    *(uint8_t*)0x7fff001fee3c = 0x2d;
    *(uint8_t*)0x7fff001fee3b = 0xba;
    *(uint8_t*)0x7fff001fee3a = 0x78;
    *(uint8_t*)0x7fff001fee39 = 0x7b;
    *(uint64_t*)0x7fff001fee38 = v7256;

    // 0x181456ba9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee1f = 0x25;
    *(uint8_t*)0x7fff001fee1e = 0x13;
    *(uint8_t*)0x7fff001fee1d = 0x54;
    *(uint8_t*)0x7fff001fee1c = 0x78;
    *(uint8_t*)0x7fff001fee1b = 0x7d;
    *(uint8_t*)0x7fff001fee1a = 0x64;
    *(uint8_t*)0x7fff001fee19 = 0x95;
    *(uint64_t*)0x7fff001fee18 = v7790;

    // 0x181456bb1: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v7803;

    // 0x181456bbc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedf7 = t655;
    *(uint8_t*)0x7fff001fedf6 = t656;
    *(uint8_t*)0x7fff001fedf5 = t657;
    *(uint8_t*)0x7fff001fedf4 = t658;
    *(uint8_t*)0x7fff001fedf3 = t659;
    *(uint8_t*)0x7fff001fedf2 = t660;
    *(uint8_t*)0x7fff001fedf1 = t661;
    *(uint64_t*)0x7fff001fedf0 = v7816;

    // 0x181456bc7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fede7 = t662;
    *(uint8_t*)0x7fff001fede6 = t663;
    *(uint8_t*)0x7fff001fede5 = t664;
    *(uint8_t*)0x7fff001fede4 = t665;
    *(uint8_t*)0x7fff001fede3 = t666;
    *(uint8_t*)0x7fff001fede2 = t667;
    *(uint8_t*)0x7fff001fede1 = t668;
    *(uint64_t*)0x7fff001fede0 = v7829;

    // 0x181456bd2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fedd7 = t669;
    *(uint8_t*)0x7fff001fedd6 = t670;
    *(uint8_t*)0x7fff001fedd5 = t671;
    *(uint8_t*)0x7fff001fedd4 = t672;
    *(uint8_t*)0x7fff001fedd3 = t673;
    *(uint8_t*)0x7fff001fedd2 = t674;
    *(uint8_t*)0x7fff001fedd1 = t675;
    *(uint64_t*)0x7fff001fedd0 = v7842;

    // 0x181456be5: mov qword ptr [rbx + rax], rcx
    *(uint64_t*)0x7fff001fee10 = v7857;

    // 0x181456c78: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee57 = t676;
    *(uint8_t*)0x7fff001fee56 = t677;
    *(uint8_t*)0x7fff001fee55 = t678;
    *(uint8_t*)0x7fff001fee54 = t679;
    *(uint8_t*)0x7fff001fee53 = t680;
    *(uint8_t*)0x7fff001fee52 = t681;
    *(uint8_t*)0x7fff001fee51 = t682;
    *(uint64_t*)0x7fff001fee50 = v8030;

    // 0x181456c8d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v8059;

    // 0x181456ca5: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v6701;

    // 0x181456cdf: cmp r15, rcx
    *(bytes<0>*)<sym> = t683;

    // 0x181456d0e: movzx eax, al
    *(bytes<0>*)<sym> = t684;
    *(bytes<0>*)<sym> = t685;

    // 0x181456d11: and r11d, eax
    *(bytes<0>*)<sym> = t686;

    // 0x181456d14: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee4f = t687;
    *(uint8_t*)0x7fff001fee4e = t688;
    *(uint8_t*)0x7fff001fee4d = t689;
    *(uint8_t*)0x7fff001fee4c = t690;
    *(uint8_t*)0x7fff001fee4b = t691;
    *(uint8_t*)0x7fff001fee4a = t692;
    *(uint8_t*)0x7fff001fee49 = t693;
    *(uint64_t*)0x7fff001fee48 = v8229;

    // 0x181456d66: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee0f = t694;
    *(uint8_t*)0x7fff001fee0e = t695;
    *(uint8_t*)0x7fff001fee0d = t696;
    *(uint8_t*)0x7fff001fee0c = t697;
    *(uint8_t*)0x7fff001fee0b = t698;
    *(uint8_t*)0x7fff001fee0a = t699;
    *(uint8_t*)0x7fff001fee09 = t700;
    *(uint64_t*)0x7fff001fee08 = v8337;

    // 0x181456e0e: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8526;

    // 0x181456e4c: mov qword ptr [rbx + rcx], r14
    *(uint8_t*)0x7fff001fee17 = t701;
    *(uint8_t*)0x7fff001fee16 = t702;
    *(uint8_t*)0x7fff001fee15 = t703;
    *(uint8_t*)0x7fff001fee14 = t704;
    *(uint8_t*)0x7fff001fee13 = t705;
    *(uint8_t*)0x7fff001fee12 = t706;
    *(uint8_t*)0x7fff001fee11 = t707;
    *(uint64_t*)0x7fff001fee10 = v7227;

    // 0x181456e6a: cmp r12, rcx
    *(bytes<0>*)<sym> = t708;

    // 0x181456ecf: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = t709;
    *(uint8_t*)0x7fff001fee56 = t710;
    *(uint8_t*)0x7fff001fee55 = t711;
    *(uint8_t*)0x7fff001fee54 = t712;
    *(uint8_t*)0x7fff001fee53 = t713;
    *(uint8_t*)0x7fff001fee52 = t714;
    *(uint8_t*)0x7fff001fee51 = t715;
    *(uint64_t*)0x7fff001fee50 = v8766;

    // 0x181456ef9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee37 = t716;
    *(uint8_t*)0x7fff001fee36 = t717;
    *(uint8_t*)0x7fff001fee35 = t718;
    *(uint8_t*)0x7fff001fee34 = t719;
    *(uint8_t*)0x7fff001fee33 = t720;
    *(uint8_t*)0x7fff001fee32 = t721;
    *(uint8_t*)0x7fff001fee31 = t722;
    *(uint64_t*)0x7fff001fee30 = v8827;

    // 0x181456f33: mov edi, edx
    *(bytes<0>*)<sym> = t723;

    // 0x181456f35: or edi, eax
    *(bytes<0>*)<sym> = t724;

    // 0x181456f37: lea r11d, [rdx + rax]
    *(bytes<0>*)<sym> = t725;

    // 0x181456f41: and r11d, r8d
    *(bytes<0>*)<sym> = t726;

    // 0x181456f44: neg edi
    *(bytes<0>*)<sym> = t727;

    // 0x181456f46: add edi, edx
    *(bytes<0>*)<sym> = t728;

    // 0x181456f48: add edi, 0x3ff
    *(bytes<0>*)<sym> = t729;

    // 0x181456f4e: and edi, r8d
    *(bytes<0>*)<sym> = t730;

    // 0x181456f62: cmp r11d, eax
    *(bytes<0>*)<sym> = t731;

    // 0x181456f6b: cmp edi, r11d
    *(bytes<0>*)<sym> = t732;

    // 0x181456f71: mov r11d, r8d
    *(bytes<0>*)<sym> = t733;

    // 0x181456f74: sub r11d, eax
    *(bytes<0>*)<sym> = t734;

    // 0x181456f81: shr edx, 0x1f
    *(bytes<0>*)<sym> = t735;

    // 0x181456f84: mov r15d, r8d
    *(bytes<0>*)<sym> = t733;

    // 0x181456f87: add r15d, edx
    *(bytes<0>*)<sym> = t736;

    // 0x181456f91: cmp r11d, r15d
    *(bytes<0>*)<sym> = t737;

    // 0x181456f9c: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee7f = t738;
    *(uint8_t*)0x7fff001fee7e = t739;
    *(uint8_t*)0x7fff001fee7d = t740;
    *(uint8_t*)0x7fff001fee7c = t741;
    *(uint8_t*)0x7fff001fee7b = t742;
    *(uint8_t*)0x7fff001fee7a = t743;
    *(uint8_t*)0x7fff001fee79 = t744;
    *(uint64_t*)0x7fff001fee78 = v9107;

    // 0x181456fa0: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001feeb7 = t745;
    *(uint8_t*)0x7fff001feeb6 = t746;
    *(uint8_t*)0x7fff001feeb5 = t747;
    *(uint8_t*)0x7fff001feeb4 = t748;
    *(uint8_t*)0x7fff001feeb3 = t749;
    *(uint8_t*)0x7fff001feeb2 = t750;
    *(uint8_t*)0x7fff001feeb1 = t751;
    *(uint64_t*)0x7fff001feeb0 = v8998;

    // 0x181456fa5: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feef7 = t752;
    *(uint8_t*)0x7fff001feef6 = t753;
    *(uint8_t*)0x7fff001feef5 = t754;
    *(uint8_t*)0x7fff001feef4 = t755;
    *(uint8_t*)0x7fff001feef3 = t756;
    *(uint8_t*)0x7fff001feef2 = t757;
    *(uint8_t*)0x7fff001feef1 = t758;
    *(uint64_t*)0x7fff001feef0 = v8915;

    // 0x181456fad: add edx, eax
    *(bytes<0>*)<sym> = t759;

    // 0x181456fc8: movzx eax, r8b
    *(bytes<0>*)<sym> = t760;
    *(bytes<0>*)<sym> = t761;

    // 0x181456fee: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feeff = t762;
    *(uint8_t*)0x7fff001feefe = t763;
    *(uint8_t*)0x7fff001feefd = t764;
    *(uint8_t*)0x7fff001feefc = t765;
    *(uint8_t*)0x7fff001feefb = t766;
    *(uint8_t*)0x7fff001feefa = t767;
    *(uint8_t*)0x7fff001feef9 = t768;
    *(uint64_t*)0x7fff001feef8 = v9240;

    // 0x181457032: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef47 = t769;
    *(uint8_t*)0x7fff001fef46 = t770;
    *(uint8_t*)0x7fff001fef45 = t771;
    *(uint8_t*)0x7fff001fef44 = t772;
    *(uint8_t*)0x7fff001fef43 = t773;
    *(uint8_t*)0x7fff001fef42 = t774;
    *(uint8_t*)0x7fff001fef41 = t775;
    *(uint64_t*)0x7fff001fef40 = v9304;

    // 0x18145703a: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefef = t776;
    *(uint8_t*)0x7fff001fefee = t777;
    *(uint8_t*)0x7fff001fefed = t778;
    *(uint8_t*)0x7fff001fefec = t779;
    *(uint8_t*)0x7fff001fefeb = t780;
    *(uint8_t*)0x7fff001fefea = t781;
    *(uint8_t*)0x7fff001fefe9 = t782;
    *(uint64_t*)0x7fff001fefe8 = v9226;

    // 0x1814570d0: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff017 = t783;
    *(uint8_t*)0x7fff001ff016 = t784;
    *(uint8_t*)0x7fff001ff015 = t785;
    *(uint8_t*)0x7fff001ff014 = t786;
    *(uint8_t*)0x7fff001ff013 = t787;
    *(uint8_t*)0x7fff001ff012 = t788;
    *(uint8_t*)0x7fff001ff011 = t789;
    *(uint64_t*)0x7fff001ff010 = v9477;

    // 0x1814570f9: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t790;
    *(uint8_t*)0x7fff001ff01e = t791;
    *(uint8_t*)0x7fff001ff01d = t792;
    *(uint8_t*)0x7fff001ff01c = t793;
    *(uint8_t*)0x7fff001ff01b = t794;
    *(uint8_t*)0x7fff001ff01a = t795;
    *(uint8_t*)0x7fff001ff019 = t796;
    *(uint64_t*)0x7fff001ff018 = v9526;

    // 0x1803f868b: call 0x180390039
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x3f;
    *(uint8_t*)0x7fff001fee71 = 0x86;
    *(uint64_t*)0x7fff001fee70 = 0x1803f8690;
```
