# Devirtualized pseudocode — chain driver_14049b904

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049b904` |
| seed | `0xb0a6b17ea5068762` |
| insns_emulated | `4000` |
| expected_insns | `1554` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1450 |
| raw mem_writes | 6276 |
| stmts after lifting | 7726 |
| constant-only writes before fold | 6008 |
| constant-only writes after fold  | 6008 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 5446 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12a2
```

## CSE common sub-expressions

```
    t1 = (v2996 ^ v3176)
    t2 = (v3189 * v2961)
    t3 = (v3202 & v3200)
    t4 = (v3311 & v3291)
    t5 = (v3196 >> 0x26)
    t6 = zext<?>(v3551)
    t7 = (v3552 << 0x26)
    t8 = (v3560 | v3541)
    t9 = (v3576 ^ v3574)
   t10 = (v3578 * v3574)
   t11 = (v3589 >> 0x3c)
   t12 = (v3598 >> 0x20)
   t13 = (v3600 >> (zext<64>(extract<7:0>(v3591)) & 0x3f))
   t14 = (v3607 ^ v3585)
   t15 = (v3614 * v3574)
   t16 = (v3627 ^ v3625)
   t17 = (v3629 * v3625)
   t18 = (v3640 >> 0x3c)
   t19 = (v3649 >> 0x20)
   t20 = (v3651 >> (zext<64>(extract<7:0>(v3642)) & 0x3f))
   t21 = (v3658 ^ v3636)
   t22 = (v3665 * v3625)
   t23 = (v3672 ^ v3621)
   t24 = (v3685 ^ v3683)
   t25 = (v3687 * v3683)
   t26 = (v3698 >> 0x3c)
   t27 = (v3707 >> 0x20)
   t28 = (v3709 >> (zext<64>(extract<7:0>(v3700)) & 0x3f))
   t29 = (v3723 ^ v3676)
   t30 = (v3716 ^ v3694)
   t31 = (v3732 * v3683)
   t32 = (v3739 ^ v3621)
   t33 = (v3567 ^ v3750)
   t34 = (v3752 * v3750)
   t35 = (v3763 >> 0x3c)
   t36 = (v3772 >> 0x20)
   t37 = (v3774 >> (zext<64>(extract<7:0>(v3765)) & 0x3f))
   t38 = (v3788 ^ v3743)
   t39 = (v3790 | v3725)
   t40 = (v3781 ^ v3759)
   t41 = (v3804 * v3750)
   t42 = (v3811 ^ v3621)
   t43 = (v3822 ^ v3815)
   t44 = (v2961 * v3176)
   t45 = (v3837 & v3845)
   t46 = (v3831 >> 0x26)
   t47 = zext<?>(v3869)
   t48 = (v3870 << 0x26)
   t49 = (v3878 | v3847)
   t50 = (v3894 ^ v3892)
   t51 = (v3896 * v3892)
   t52 = (v3907 >> 0x3c)
   t53 = (v3916 >> 0x20)
   t54 = (v3918 >> (zext<64>(extract<7:0>(v3909)) & 0x3f))
   t55 = (v3934 ^ v3932)
   t56 = (v3936 * v3932)
   t57 = (v3947 >> 0x3c)
   t58 = (v3956 >> 0x20)
   t59 = (v3958 >> (zext<64>(extract<7:0>(v3949)) & 0x3f))
   t60 = (v3925 ^ v3903)
   t61 = (v3972 * v3892)
   t62 = (v3965 ^ v3943)
   t63 = (v3983 * v3932)
   t64 = (v3990 ^ v3979)
   t65 = (v4001 ^ v3994)
   t66 = (v4012 ^ v4010)
   t67 = (v4014 * v4010)
   t68 = (v4025 >> 0x3c)
   t69 = (v4034 >> 0x20)
   t70 = (v4036 >> (zext<64>(extract<7:0>(v4027)) & 0x3f))
   t71 = (v4043 ^ v4021)
   t72 = (v4050 * v4010)
   t73 = (v4057 ^ v3979)
   t74 = (v4068 ^ v4061)
   t75 = (v3885 ^ v4077)
   t76 = (v4079 * v4077)
   t77 = (v4090 >> 0x3c)
   t78 = (v4099 >> 0x20)
   t79 = (v4101 >> (zext<64>(extract<7:0>(v4092)) & 0x3f))
   t80 = (v4108 ^ v4086)
   t81 = (v4115 * v4077)
   t82 = (v4122 ^ v3979)
   t83 = concat(0x0, ((v4141 == 0) ? 0x1 : 0x0))
   t84 = (v4070 | v4003)
   t85 = concat(0x0, ((v4170 == 0) ? 0x1 : 0x0))
   t86 = concat(0x0, (((v4170 == 0) ? 0x1 : 0x0) | ((v4141 == 0) ? 0x1 : 0x0)))
   t87 = (v3824 | v3797)
   t88 = concat(0x0, ((v4215 == 0) ? 0x1 : 0x0))
   t89 = zext<?>(v4230)
   t90 = concat(extract<63:8>(v4231), ((((v4170 == 0) ? 0x1 : 0x0) | ((v4141 == 0) ? 0x1 : 0x0)) | ((v4215 == 0) ? 0x1 : 0x0)))
   t91 = zext<?>(v4240)
   t92 = concat(extract<63:8>(v4249), (extract<7:0>(v4240) - ((((v4170 == 0) ? 0x1 : 0x0) | ((v4141 == 0) ? 0x1 : 0x0)) | ((v4215 == 0) ? 0x1 : 0x0))))
   t93 = concat(extract<63:8>(v4231), (((~(v4261) & ~(v4265)) == 1) ? 0x1 : 0x0))
   t94 = concat(extract<63:8>(v4249), ((extract<7:0>(v4240) - ((((v4170 == 0) ? 0x1 : 0x0) | ((v4141 == 0) ? 0x1 : 0x0)) | ((v4215 == 0) ? 0x1 : 0x0))) & 0x7))
   t95 = zext<?>(v4284)
   t96 = concat(extract<63:8>(v4285), ((((~(v4261) & ~(v4265)) == 1) ? 0x1 : 0x0) - zext<?>(v4278)))
   t97 = zext<?>(v4295)
   t98 = concat(extract<63:8>(v4296), (extract<7:0>((v4287 * 0x8)) | ((extract<7:0>(v4240) - ((((v4170 == 0) ? 0x1 : 0x0) | ((v4141 == 0) ? 0x1 : 0x0)) | ((v4215 == 0) ? 0x1 : 0x0))) & 0x7)))
   t99 = concat(extract<63:8>(v4231), (((~(v4307) & ~(v4311)) == 1) ? 0x1 : 0x0))
  t100 = concat(extract<63:8>(v4296), ((extract<7:0>((v4287 * 0x8)) | ((extract<7:0>(v4240) - ((((v4170 == 0) ? 0x1 : 0x0) | ((v4141 == 0) ? 0x1 : 0x0)) | ((v4215 == 0) ? 0x1 : 0x0))) & 0x7)) & 0x3f))
  t101 = concat(extract<63:8>(v4231), ((((~(v4307) & ~(v4311)) == 1) ? 0x1 : 0x0) << 0x6))
  t102 = concat(extract<63:8>(v4296), (((extract<7:0>((v4287 * 0x8)) | ((extract<7:0>(v4240) - ((((v4170 == 0) ? 0x1 : 0x0) | ((v4141 == 0) ? 0x1 : 0x0)) | ((v4215 == 0) ? 0x1 : 0x0))) & 0x7)) & 0x3f) - ((((~(v4307) & ~(v4311)) == 1) ? 0x1 : 0x0) << 0x6)))
  t103 = zext<?>(v4338)
  t104 = (v4343 ^ v4341)
  t105 = (v4347 * v4341)
  t106 = (v4358 >> 0x3c)
  t107 = (v4367 >> 0x20)
  t108 = (v4369 >> (zext<64>(extract<7:0>(v4360)) & 0x3f))
  t109 = (v4376 ^ v4354)
  t110 = (v4383 * v4341)
  t111 = (v4345 ^ v4394)
  t112 = (v4398 * v4394)
  t113 = (v4409 >> 0x3c)
  t114 = (v4418 >> 0x20)
  t115 = (v4420 >> (zext<64>(extract<7:0>(v4411)) & 0x3f))
  t116 = (v4427 ^ v4405)
  t117 = (v4434 * v4394)
  t118 = (v4390 ^ v4441)
  t119 = (v4454 ^ v4445)
  t120 = (v4465 ^ v4463)
  t121 = (v4478 * v4463)
  t122 = (v4489 >> 0x3c)
  t123 = (v4498 >> 0x20)
  t124 = (v4500 >> (zext<64>(extract<7:0>(v4491)) & 0x3f))
  t125 = (v4507 ^ v4485)
  t126 = (v4514 * v4463)
  t127 = (v4521 ^ v4452)
  t128 = (v4543 ^ v4536)
  t129 = (v4545 | v4456)
  t130 = concat(0x0, ((v4564 == 1) ? 0x1 : 0x0))
  t131 = (v4570 ^ v4568)
  t132 = (v4572 * v4568)
  t133 = (v4583 >> 0x3c)
  t134 = (v4592 >> 0x20)
  t135 = (v4594 >> (zext<64>(extract<7:0>(v4585)) & 0x3f))
  t136 = (v4601 ^ v4579)
  t137 = (v4608 * v4568)
  t138 = (v4615 ^ v4452)
  t139 = concat(0x0, ((v4634 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v4640)
  t141 = (v4680 * v4641)
  t142 = (v4672 + v4682)
  t143 = (v4761 ^ v4759)
  t144 = (v4765 * v4759)
  t145 = (v4776 >> 0x3c)
  t146 = (v4785 >> 0x20)
  t147 = (v4787 >> (zext<64>(extract<7:0>(v4778)) & 0x3f))
  t148 = (v4794 ^ v4772)
  t149 = (v4801 * v4759)
  t150 = (v4814 ^ v4812)
  t151 = (v4816 * v4812)
  t152 = (v4827 >> 0x3c)
  t153 = (v4836 >> 0x20)
  t154 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
  t155 = (v4845 ^ v4823)
  t156 = (v4852 * v4812)
  t157 = (v4859 ^ v4808)
  t158 = (v4872 ^ v4870)
  t159 = (v4887 * v4870)
  t160 = (v4898 >> 0x3c)
  t161 = (v4907 >> 0x20)
  t162 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
  t163 = (v4923 ^ v4863)
  t164 = (v4916 ^ v4894)
  t165 = (v4932 * v4870)
  t166 = (v4939 ^ v4808)
  t167 = (v4950 ^ v4943)
  t168 = (v4952 | v4925)
  t169 = concat(extract<63:8>(v4959), ((v4964 == 1) ? 0x1 : 0x0))
  t170 = (v4970 ^ v4968)
  t171 = (v4972 * v4968)
  t172 = (v4983 >> 0x3c)
  t173 = (v4992 >> 0x20)
  t174 = (v4994 >> (zext<64>(extract<7:0>(v4985)) & 0x3f))
  t175 = (v5001 ^ v4979)
  t176 = (v5008 * v4968)
  t177 = concat(extract<63:8>(v4959), (((v4964 == 1) ? 0x1 : 0x0) & 0x1))
  t178 = (v5015 ^ v4808)
  t179 = concat(0x0, ((v5054 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v5061)
  t181 = zext<?>(v5064)
  t182 = (v5106 * v4641)
  t183 = (v5124 + v5132)
  t184 = (v5224 * v5244)
  t185 = (v5274 * v5244)
  t186 = (v5287 * v5285)
  t187 = (v5281 + v5289)
  t188 = (v5323 + v5304)
  t189 = (v5500 * v4641)
  t190 = (v5550 + v5558)
  t191 = (v5593 - v5611)
  t192 = (v5625 + v5617)
  t193 = (v5900 * v4641)
  t194 = (v5916 + v5908)
  t195 = (v5930 ^ v5928)
  t196 = (v5932 * v5928)
  t197 = (v5943 >> 0x3c)
  t198 = (v5952 >> 0x20)
  t199 = (v5954 >> (zext<64>(extract<7:0>(v5945)) & 0x3f))
  t200 = (v5961 ^ v5939)
  t201 = (v5977 ^ v5975)
  t202 = (v5979 * v5975)
  t203 = (v5990 >> 0x3c)
  t204 = (v5999 >> 0x20)
  t205 = (v6001 >> (zext<64>(extract<7:0>(v5992)) & 0x3f))
  t206 = (v5968 * v5928)
  t207 = (v6008 ^ v5986)
  t208 = (v6019 * v5975)
  t209 = (v6026 ^ v6015)
  t210 = (v6039 ^ v6037)
  t211 = (v6041 * v6037)
  t212 = (v6052 >> 0x3c)
  t213 = (v6061 >> 0x20)
  t214 = (v6063 >> (zext<64>(extract<7:0>(v6054)) & 0x3f))
  t215 = (v6077 + v6030)
  t216 = (v6070 ^ v6048)
  t217 = (v6087 * v6037)
  t218 = (v6094 ^ v6015)
  t219 = (v6105 ^ v6098)
  t220 = (v6116 ^ v6114)
  t221 = (v6118 * v6114)
  t222 = (v6129 >> 0x3c)
  t223 = (v6138 >> 0x20)
  t224 = (v6140 >> (zext<64>(extract<7:0>(v6131)) & 0x3f))
  t225 = (v6147 ^ v6125)
  t226 = (v6154 * v6114)
  t227 = (v6161 ^ v6015)
  t228 = (v6172 ^ v6165)
  t229 = (v6183 * v6181)
  t230 = (v6202 * v6181)
  t231 = (v6210 * v6208)
  t232 = (v6204 + v6212)
  t233 = (v6174 | v6107)
  t234 = concat(0x0, ((v6281 == 1) ? 0x1 : 0x0))
  t235 = (v5696 ^ v6285)
  t236 = (v6287 * v6285)
  t237 = (v6298 >> 0x3c)
  t238 = (v6307 >> 0x20)
  t239 = (v6309 >> (zext<64>(extract<7:0>(v6300)) & 0x3f))
  t240 = (v6316 ^ v6294)
  t241 = (v6323 * v6285)
  t242 = (v6330 ^ v6015)
  t243 = concat(0x0, ((v6349 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v6355)
  t245 = (v6356 * v6079)
  t246 = (v6371 ^ v6369)
  t247 = (v6373 * v6369)
  t248 = (v6384 >> 0x3c)
  t249 = (v6393 >> 0x20)
  t250 = (v6395 >> (zext<64>(extract<7:0>(v6386)) & 0x3f))
  t251 = (v6402 ^ v6380)
  t252 = (v6409 * v6369)
  t253 = (v6416 ^ v4808)
  t254 = (v6431 ^ v6427)
  t255 = (v6433 * v6427)
  t256 = (v6444 >> 0x3c)
  t257 = (v6453 >> 0x20)
  t258 = (v6455 >> (zext<64>(extract<7:0>(v6446)) & 0x3f))
  t259 = (v6469 + v6420)
  t260 = (v6462 ^ v6440)
  t261 = (v6479 * v6427)
  t262 = (v6492 ^ v6490)
  t263 = (v6494 * v6490)
  t264 = (v6505 >> 0x3c)
  t265 = (v6514 >> 0x20)
  t266 = (v6516 >> (zext<64>(extract<7:0>(v6507)) & 0x3f))
  t267 = (v6523 ^ v6501)
  t268 = (v6530 * v6490)
  t269 = (v6537 ^ v6486)
  t270 = (v6548 ^ v6541)
  t271 = (v6559 ^ v6557)
  t272 = (v6561 * v6557)
  t273 = (v6572 >> 0x3c)
  t274 = (v6581 >> 0x20)
  t275 = (v6583 >> (zext<64>(extract<7:0>(v6574)) & 0x3f))
  t276 = (v6590 ^ v6568)
  t277 = (v6597 * v6557)
  t278 = (v6604 ^ v6486)
  t279 = (v6617 ^ v6615)
  t280 = (v6619 * v6615)
  t281 = (v6630 >> 0x3c)
  t282 = (v6639 >> 0x20)
  t283 = (v6641 >> (zext<64>(extract<7:0>(v6632)) & 0x3f))
  t284 = (v6655 ^ v6608)
  t285 = (v6657 | v6550)
  t286 = (v6648 ^ v6626)
  t287 = (v6671 * v6615)
  t288 = (v6678 ^ v6486)
  t289 = (v6689 ^ v6682)
  t290 = -(v6731)
  t291 = (v6752 - v6367)
  t292 = (v6754 + 0x2ea4c)
  t293 = (v6733 - v6770)
  t294 = (v6471 + v6774)
  t295 = (v6782 * v5065)
  t296 = (v6774 - v6790)
  t297 = (v6826 + v6818)
  t298 = (v6691 | v6664)
  t299 = concat(0x0, ((v6858 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v6868)
  t301 = (v6429 ^ v6889)
  t302 = (v6891 * v6889)
  t303 = (v6902 >> 0x3c)
  t304 = (v6911 >> 0x20)
  t305 = (v6913 >> (zext<64>(extract<7:0>(v6904)) & 0x3f))
  t306 = (v6920 ^ v6898)
  t307 = (v6927 * v6889)
  t308 = (v6934 ^ v6486)
  t309 = (v6818 + v6938)
  t310 = (v6956 - v6849)
  t311 = (v6968 ^ v6966)
  t312 = (v6970 * v6966)
  t313 = (v6981 >> 0x3c)
  t314 = (v6990 >> 0x20)
  t315 = (v6992 >> (zext<64>(extract<7:0>(v6983)) & 0x3f))
  t316 = (v7006 + v6958)
  t317 = (v6999 ^ v6977)
  t318 = (v7016 * v6966)
  t319 = (v7023 ^ v4452)
  t320 = (v7008 * v6876)
  t321 = (v6818 - v6849)
  t322 = (v7060 - v7045)
  t323 = (v7076 + v7068)
  t324 = (v7111 + v7103)
  t325 = (v7113 + v7027)
  t326 = (v7424 + v7426)
  t327 = (v6770 + v7428)
  t328 = (v7447 + v6790)
  t329 = (v7455 + v6849)
  t330 = (v7463 + v7045)
  t331 = (v7487 + v7479)
  t332 = (v7524 * v7531)
  t333 = (v7539 * v7541)
  t334 = (v7543 + v7537)
  t335 = (v7531 * v7541)
  t336 = (v7595 - v7563)
  t337 = (v7597 + v7559)
  t338 = (v7613 - v7563)
  t339 = (v7563 + v7547)
  t340 = (v7637 * v7639)
  t341 = (v7621 - v7641)
  t342 = (v7605 - v7641)
  t343 = (v7629 + v7641)
  t344 = (v7744 - v7736)
  t345 = (v7746 + v7754)
  t346 = (v7773 * v7756)
  t347 = (v7795 - v7736)
  t348 = (v7797 - v7791)
  t349 = (v7805 + v7754)
  t350 = (v7756 - v7791)
  t351 = (v7791 + v7736)
  t352 = (v7857 + v7849)
  t353 = (v7985 >> 0x19)
  t354 = zext<?>(v8021)
  t355 = zext<?>(v8037)
  t356 = zext<?>(v8079)
  t357 = (v8087 >> 0x1a)
  t358 = concat(0x0, (((~(v8134) & ~(v8138)) == 1) ? 0x1 : 0x0))
  t359 = (v8195 >> 0x34)
  t360 = zext<?>(v8204)
  t361 = (v8193 >> 0x33)
  t362 = zext<?>(v8282)
  t363 = zext<?>(v8295)
  t364 = zext<?>(v8308)
  t365 = (v8296 << 0x1a)
  t366 = zext<?>(v8332)
  t367 = zext<?>(v8354)
  t368 = concat(0x0, (((~(v8371) & ~(v8375)) == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v8379)
  t370 = concat(0x0, ((v8394 == 1) ? 0x1 : 0x0))
  t371 = zext<?>(v8398)
  t372 = zext<?>(v8406)
  t373 = zext<?>(v8414)
  t374 = (v8080 + v8325)
  t375 = (v8472 << 0x34)
  t376 = (v8491 & v8500)
  t377 = (v8502 | v8493)
  t378 = (v8516 - v8509)
  t379 = (v8552 * v8518)
  t380 = (v8559 + v8526)
  t381 = (v8607 & v8609)
  t382 = (v8578 & v8609)
  t383 = (v8632 >> 0x26)
  t384 = zext<?>(v8645)
  t385 = zext<?>(v8661)
  t386 = zext<?>(v8685)
  t387 = (v8686 << 0x26)
  t388 = (v8767 | v6836)
  t389 = (v8776 | v5065)
  t390 = (v8794 * v8759)
  t391 = (v8801 + v8739)
  t392 = (v8634 - v8701)
  t393 = (v8845 - v8701)
  t394 = (v8841 + v8701)
  t395 = (v8855 + v8701)
  t396 = (v8905 * v8897)
  t397 = (v8911 * v8899)
  t398 = (v8907 + v8913)
  t399 = (v8917 * v8778)
  t400 = zext<?>(v8981)
  t401 = (v9098 | v8769)
  t402 = (v9123 * v9121)
  t403 = (v9129 + v9125)
  t404 = (v9131 * v5711)
  t405 = (v9143 * v8899)
  t406 = (v9149 * v8897)
  t407 = (v9145 + v9151)
  t408 = (v8903 * v8897)
  t409 = (v9167 + v9163)
  t410 = (v9169 + v8913)
  t411 = (v9163 + v8913)
  t412 = (v9155 + v8925)
  t413 = (v9177 - v8925)
  t414 = (v9185 - v8925)
  t415 = (v9237 | v4172)
  t416 = (v9246 + v9239)
  t417 = (v9239 | v9246)
  t418 = (v9257 - v9250)
  t419 = concat(0x0, (((~(v9289) & ~(v9293)) == 1) ? 0x1 : 0x0))
  t420 = zext<?>(v9305)
  t421 = (v9306 << 0x26)
  t422 = (v9259 & v9271)
  t423 = (v9321 | v9314)
  t424 = (v9337 ^ v9335)
  t425 = (v9339 * v9335)
  t426 = (v9350 >> 0x3c)
  t427 = (v9359 >> 0x20)
  t428 = (v9361 >> (zext<64>(extract<7:0>(v9352)) & 0x3f))
  t429 = (v9328 ^ v9375)
  t430 = (v9377 * v9375)
  t431 = (v9388 >> 0x3c)
  t432 = (v9397 >> 0x20)
  t433 = (v9399 >> (zext<64>(extract<7:0>(v9390)) & 0x3f))
  t434 = (v9368 ^ v9346)
  t435 = (v9413 * v9335)
  t436 = (v9406 ^ v9384)
  t437 = (v9424 * v9375)
  t438 = (v9431 ^ v9420)
  t439 = (v9442 ^ v9435)
  t440 = (v9451 + v9444)
  t441 = (v9453 + v9267)
  t442 = (v9271 & v9461)
  t443 = (v9470 & v9461)
  t444 = (v9472 + v6862)
  t445 = (v9453 >> 0x26)
  t446 = zext<?>(v9511)
  t447 = (v9512 << 0x26)
  t448 = (v9520 | v9479)
  t449 = (v9534 * v9527)
  t450 = (v9536 + v9229)
  t451 = (v9564 * v5737)
  t452 = (v9577 * v9579)
  t453 = (v9581 + v9575)
  t454 = (v9593 + v9595)
  t455 = (v9609 - v9595)
  t456 = (v9624 + v9616)
  t457 = (v9645 * v5724)
  t458 = zext<?>(v9659)
  t459 = zext<?>(v9672)
  t460 = (v9680 >> 0x1a)
  t461 = concat(0x0, (((~(v9698) & ~(v9702)) == 1) ? 0x1 : 0x0))
  t462 = zext<?>(v9708)
  t463 = zext<?>(v9719)
  t464 = zext<?>(v9728)
  t465 = zext<?>(v9737)
  t466 = zext<?>(v9746)
  t467 = zext<?>(v9755)
  t468 = (v9747 << 0x1a)
  t469 = (v9673 | v9763)
  t470 = (v9653 >> 0x34)
  t471 = concat(0x0, (((~(v9793) & ~(v9797)) == 1) ? 0x1 : 0x0))
  t472 = zext<?>(v9801)
  t473 = concat(0x0, ((v9822 == 1) ? 0x1 : 0x0))
  t474 = zext<?>(v9826)
  t475 = zext<?>(v9834)
  t476 = zext<?>(v9842)
  t477 = zext<?>(v9851)
  t478 = (v9770 & v9860)
  t479 = (v9852 << 0x34)
  t480 = (v9862 | v9869)
  t481 = (v9885 ^ v9883)
  t482 = (v9887 * v9883)
  t483 = (v9898 >> 0x3c)
  t484 = (v9907 >> 0x20)
  t485 = (v9909 >> (zext<64>(extract<7:0>(v9900)) & 0x3f))
  t486 = (v9916 ^ v9894)
  t487 = (v9923 * v9883)
  t488 = (v9936 ^ v9934)
  t489 = (v9938 * v9934)
  t490 = (v9949 >> 0x3c)
  t491 = (v9958 >> 0x20)
  t492 = (v9960 >> (zext<64>(extract<7:0>(v9951)) & 0x3f))
  t493 = (v9967 ^ v9945)
  t494 = (v9974 * v9934)
  t495 = (v9930 ^ v9981)
  t496 = (v9994 ^ v9992)
  t497 = (v9996 * v9992)
  t498 = (v10007 >> 0x3c)
  t499 = (v10016 >> 0x20)
  t500 = (v10018 >> (zext<64>(extract<7:0>(v10009)) & 0x3f))
  t501 = (v10032 ^ v9985)
  t502 = (v10025 ^ v10003)
  t503 = (v10041 * v9992)
  t504 = (v10048 ^ v9981)
  t505 = (v10059 ^ v10052)
  t506 = (v10061 | v10034)
  t507 = concat(0x0, ((v10080 == 1) ? 0x1 : 0x0))
  t508 = (v9876 ^ v10084)
  t509 = (v10086 * v10084)
  t510 = (v10097 >> 0x3c)
  t511 = (v10106 >> 0x20)
  t512 = (v10108 >> (zext<64>(extract<7:0>(v10099)) & 0x3f))
  t513 = (v10115 ^ v10093)
  t514 = (v10122 * v10084)
  t515 = (v10129 ^ v9981)
  t516 = concat(0x0, ((v10155 == 1) ? 0x1 : 0x0))
  t517 = zext<?>(v10289)
  t518 = (v10290 * v9626)
  t519 = (v10297 + v9597)
  t520 = (v10309 * v10311)
  t521 = (v10323 - v10319)
  t522 = (v10325 + v10313)
  t523 = (v10341 * v10345)
  t524 = (v10351 - v10347)
  t525 = (v10353 - v10319)
  t526 = (v10319 + v9585)
  t527 = (v10343 - v10347)
  t528 = (v10369 + v10347)
  t529 = (v10440 - v6367)
  t530 = (v10456 - v10452)
  t531 = (v10466 - v10470)
  t532 = (v10480 + v10472)
  t533 = (v10482 * v10345)
  t534 = (v10468 - v10490)
  t535 = (v10502 + v10494)
  t536 = (v10504 + v7027)
  t537 = (v10452 + v7428)
  t538 = (v10520 + v10490)
  t539 = (v10536 + v10528)
  t540 = (v10571 + v6938)
  t541 = (v10612 * v5065)
  t542 = (v10606 - v10614)
  t543 = (v10626 + v10618)
  t544 = (v10618 - v10636)
  t545 = (v10648 + v10640)
  t546 = (v10650 * v10345)
  t547 = (v10640 - v10658)
  t548 = (v10610 + v10662)
  t549 = (v10694 + v10614)
  t550 = (v10702 + v10636)
  t551 = (v10710 + v10658)
  t552 = (v10734 + v10159)
  t553 = (v10750 + v10742)
  t554 = extract<63:56>(v2048)
  t555 = extract<55:48>(v2048)
  t556 = extract<47:40>(v2048)
  t557 = extract<39:32>(v2048)
  t558 = extract<31:24>(v2048)
  t559 = extract<23:16>(v2048)
  t560 = extract<15:8>(v2048)
  t561 = extract<63:56>(v2050)
  t562 = extract<55:48>(v2050)
  t563 = extract<47:40>(v2050)
  t564 = extract<39:32>(v2050)
  t565 = extract<31:24>(v2050)
  t566 = extract<23:16>(v2050)
  t567 = extract<15:8>(v2050)
  t568 = extract<63:56>(v2054)
  t569 = extract<55:48>(v2054)
  t570 = extract<47:40>(v2054)
  t571 = extract<39:32>(v2054)
  t572 = extract<31:24>(v2054)
  t573 = extract<23:16>(v2054)
  t574 = extract<15:8>(v2054)
  t575 = extract<63:56>(v2058)
  t576 = extract<55:48>(v2058)
  t577 = extract<47:40>(v2058)
  t578 = extract<39:32>(v2058)
  t579 = extract<31:24>(v2058)
  t580 = extract<23:16>(v2058)
  t581 = extract<15:8>(v2058)
  t582 = extract<63:56>(v2056)
  t583 = extract<55:48>(v2056)
  t584 = extract<47:40>(v2056)
  t585 = extract<39:32>(v2056)
  t586 = extract<31:24>(v2056)
  t587 = extract<23:16>(v2056)
  t588 = extract<15:8>(v2056)
  t589 = extract<63:56>(v2051)
  t590 = extract<55:48>(v2051)
  t591 = extract<47:40>(v2051)
  t592 = extract<39:32>(v2051)
  t593 = extract<31:24>(v2051)
  t594 = extract<23:16>(v2051)
  t595 = extract<15:8>(v2051)
  t596 = extract<63:56>(v2053)
  t597 = extract<55:48>(v2053)
  t598 = extract<47:40>(v2053)
  t599 = extract<39:32>(v2053)
  t600 = extract<31:24>(v2053)
  t601 = extract<23:16>(v2053)
  t602 = extract<15:8>(v2053)
  t603 = extract<63:56>(v2055)
  t604 = extract<55:48>(v2055)
  t605 = extract<47:40>(v2055)
  t606 = extract<39:32>(v2055)
  t607 = extract<31:24>(v2055)
  t608 = extract<23:16>(v2055)
  t609 = extract<15:8>(v2055)
  t610 = extract<63:56>(v2057)
  t611 = extract<55:48>(v2057)
  t612 = extract<47:40>(v2057)
  t613 = extract<39:32>(v2057)
  t614 = extract<31:24>(v2057)
  t615 = extract<23:16>(v2057)
  t616 = extract<15:8>(v2057)
  t617 = extract<63:56>(v2403)
  t618 = extract<55:48>(v2403)
  t619 = extract<47:40>(v2403)
  t620 = extract<39:32>(v2403)
  t621 = extract<31:24>(v2403)
  t622 = extract<23:16>(v2403)
  t623 = extract<15:8>(v2403)
  t624 = extract<63:56>(v2059)
  t625 = extract<55:48>(v2059)
  t626 = extract<47:40>(v2059)
  t627 = extract<39:32>(v2059)
  t628 = extract<31:24>(v2059)
  t629 = extract<23:16>(v2059)
  t630 = extract<15:8>(v2059)
  t631 = extract<63:56>(v2049)
  t632 = extract<55:48>(v2049)
  t633 = extract<47:40>(v2049)
  t634 = extract<39:32>(v2049)
  t635 = extract<31:24>(v2049)
  t636 = extract<23:16>(v2049)
  t637 = extract<15:8>(v2049)
  t638 = extract<63:56>(v3176)
  t639 = extract<55:48>(v3176)
  t640 = extract<47:40>(v3176)
  t641 = extract<39:32>(v3176)
  t642 = extract<31:24>(v3176)
  t643 = extract<23:16>(v3176)
  t644 = extract<15:8>(v3176)
  t645 = extract<63:56>(v3204)
  t646 = extract<55:48>(v3204)
  t647 = extract<47:40>(v3204)
  t648 = extract<39:32>(v3204)
  t649 = extract<31:24>(v3204)
  t650 = extract<23:16>(v3204)
  t651 = extract<15:8>(v3204)
  t652 = extract<63:56>(v3313)
  t653 = extract<55:48>(v3313)
  t654 = extract<47:40>(v3313)
  t655 = extract<39:32>(v3313)
  t656 = extract<31:24>(v3313)
  t657 = extract<23:16>(v3313)
  t658 = extract<15:8>(v3313)
  t659 = (v3541 - v3204)
  t660 = (extract<31:0>(v3331) + zext<?>(v3545))
  t661 = (extract<31:0>(v3854) + zext<?>(v3863))
  t662 = (v4126 - v4133)
  t663 = extract<31:0>(v4185)
  t664 = (extract<31:0>(v4217) + extract<31:0>(v4185))
  t665 = ((((v4170 == 0) ? 0x1 : 0x0) | ((v4141 == 0) ? 0x1 : 0x0)) - extract<7:0>(v4240))
  t666 = (extract<7:0>(v4240) - ((extract<7:0>(v4240) - ((((v4170 == 0) ? 0x1 : 0x0) | ((v4141 == 0) ? 0x1 : 0x0)) | ((v4215 == 0) ? 0x1 : 0x0))) & 0x7))
  t667 = extract<31:0>(v4267)
  t668 = extract<31:0>((v4287 * 0x8))
  t669 = (((((~(v4261) & ~(v4265)) == 1) ? 0x1 : 0x0) - zext<?>(v4278)) - (((~(v4261) & ~(v4265)) == 1) ? 0x1 : 0x0))
  t670 = (((extract<7:0>((v4287 * 0x8)) | ((extract<7:0>(v4240) - ((((v4170 == 0) ? 0x1 : 0x0) | ((v4141 == 0) ? 0x1 : 0x0)) | ((v4215 == 0) ? 0x1 : 0x0))) & 0x7)) & 0x3f) - ((((~(v4307) & ~(v4311)) == 1) ? 0x1 : 0x0) << 0x6))
  t671 = zext<?>(v4337)
  t672 = extract<63:56>(v4396)
  t673 = extract<55:48>(v4396)
  t674 = extract<47:40>(v4396)
  t675 = extract<39:32>(v4396)
  t676 = extract<31:24>(v4338)
  t677 = extract<23:16>(v4338)
  t678 = extract<15:8>(v4338)
  t679 = extract<63:56>(v4452)
  t680 = extract<55:48>(v4452)
  t681 = extract<47:40>(v4452)
  t682 = extract<39:32>(v4452)
  t683 = extract<31:24>(v4452)
  t684 = extract<23:16>(v4452)
  t685 = extract<15:8>(v4452)
  t686 = (v4619 - v4626)
  t687 = (extract<31:0>(v4638) & extract<31:0>(v4566))
  t688 = extract<63:56>(v4763)
  t689 = extract<55:48>(v4763)
  t690 = extract<47:40>(v4763)
  t691 = extract<39:32>(v4763)
  t692 = extract<31:24>(v4763)
  t693 = extract<23:16>(v4763)
  t694 = extract<15:8>(v4763)
  t695 = (v5039 - v5046)
  t696 = (((v4964 == 1) ? 0x1 : 0x0) & 0x1)
  t697 = zext<?>(v5060)
  t698 = (extract<31:0>(v5058) & v5061)
  t699 = extract<63:56>(v5065)
  t700 = extract<55:48>(v5065)
  t701 = extract<47:40>(v5065)
  t702 = extract<39:32>(v5065)
  t703 = extract<31:24>(v5064)
  t704 = extract<23:16>(v5064)
  t705 = extract<15:8>(v5064)
  t706 = extract<63:56>(v4641)
  t707 = extract<55:48>(v4641)
  t708 = extract<47:40>(v4641)
  t709 = extract<39:32>(v4641)
  t710 = extract<31:24>(v4640)
  t711 = extract<23:16>(v4640)
  t712 = extract<15:8>(v4640)
  t713 = extract<63:56>(v5224)
  t714 = extract<55:48>(v5224)
  t715 = extract<47:40>(v5224)
  t716 = extract<39:32>(v5224)
  t717 = extract<63:56>(v5244)
  t718 = extract<55:48>(v5244)
  t719 = extract<47:40>(v5244)
  t720 = extract<39:32>(v5244)
  t721 = extract<31:24>(v5244)
  t722 = extract<23:16>(v5244)
  t723 = extract<15:8>(v5244)
  t724 = extract<63:56>(v5257)
  t725 = extract<55:48>(v5257)
  t726 = extract<47:40>(v5257)
  t727 = extract<39:32>(v5257)
  t728 = extract<31:24>(v5257)
  t729 = extract<23:16>(v5257)
  t730 = extract<15:8>(v5257)
  t731 = extract<63:56>(v5289)
  t732 = extract<55:48>(v5289)
  t733 = extract<47:40>(v5289)
  t734 = extract<39:32>(v5289)
  t735 = extract<31:24>(v5289)
  t736 = extract<23:16>(v5289)
  t737 = extract<15:8>(v5289)
  t738 = extract<63:56>(v5304)
  t739 = extract<55:48>(v5304)
  t740 = extract<47:40>(v5304)
  t741 = extract<39:32>(v5304)
  t742 = extract<31:24>(v5304)
  t743 = extract<23:16>(v5304)
  t744 = extract<15:8>(v5304)
  t745 = extract<63:56>(v5325)
  t746 = extract<55:48>(v5325)
  t747 = extract<47:40>(v5325)
  t748 = extract<39:32>(v5325)
  t749 = extract<31:24>(v5325)
  t750 = extract<23:16>(v5325)
  t751 = extract<15:8>(v5325)
  t752 = extract<63:56>(v5670)
  t753 = extract<55:48>(v5670)
  t754 = extract<47:40>(v5670)
  t755 = extract<39:32>(v5670)
  t756 = extract<31:24>(v5670)
  t757 = extract<23:16>(v5670)
  t758 = extract<15:8>(v5670)
  t759 = extract<63:56>(v5683)
  t760 = extract<55:48>(v5683)
  t761 = extract<47:40>(v5683)
  t762 = extract<39:32>(v5683)
  t763 = extract<31:24>(v5683)
  t764 = extract<23:16>(v5683)
  t765 = extract<15:8>(v5683)
  t766 = extract<63:56>(v5698)
  t767 = extract<55:48>(v5698)
  t768 = extract<47:40>(v5698)
  t769 = extract<39:32>(v5698)
  t770 = extract<31:24>(v5698)
  t771 = extract<23:16>(v5698)
  t772 = extract<15:8>(v5698)
  t773 = extract<63:56>(v5711)
  t774 = extract<55:48>(v5711)
  t775 = extract<47:40>(v5711)
  t776 = extract<39:32>(v5711)
  t777 = extract<31:24>(v5711)
  t778 = extract<23:16>(v5711)
  t779 = extract<15:8>(v5711)
  t780 = extract<63:56>(v5724)
  t781 = extract<55:48>(v5724)
  t782 = extract<47:40>(v5724)
  t783 = extract<39:32>(v5724)
  t784 = extract<31:24>(v5724)
  t785 = extract<23:16>(v5724)
  t786 = extract<15:8>(v5724)
  t787 = extract<63:56>(v5737)
  t788 = extract<55:48>(v5737)
  t789 = extract<47:40>(v5737)
  t790 = extract<39:32>(v5737)
  t791 = extract<31:24>(v5737)
  t792 = extract<23:16>(v5737)
  t793 = extract<15:8>(v5737)
  t794 = extract<63:56>(v5649)
  t795 = extract<55:48>(v5649)
  t796 = extract<47:40>(v5649)
  t797 = extract<39:32>(v5649)
  t798 = extract<31:24>(v5649)
  t799 = extract<23:16>(v5649)
  t800 = extract<15:8>(v5649)
  t801 = extract<63:56>(v6185)
  t802 = extract<55:48>(v6185)
  t803 = extract<47:40>(v6185)
  t804 = extract<39:32>(v6185)
  t805 = extract<31:24>(v6185)
  t806 = extract<23:16>(v6185)
  t807 = extract<15:8>(v6185)
  t808 = extract<63:56>(v6212)
  t809 = extract<55:48>(v6212)
  t810 = extract<47:40>(v6212)
  t811 = extract<39:32>(v6212)
  t812 = extract<31:24>(v6212)
  t813 = extract<23:16>(v6212)
  t814 = extract<15:8>(v6212)
  t815 = extract<63:56>(v6227)
  t816 = extract<55:48>(v6227)
  t817 = extract<47:40>(v6227)
  t818 = extract<39:32>(v6227)
  t819 = extract<31:24>(v6227)
  t820 = extract<23:16>(v6227)
  t821 = extract<15:8>(v6227)
  t822 = extract<63:56>(v6246)
  t823 = extract<55:48>(v6246)
  t824 = extract<47:40>(v6246)
  t825 = extract<39:32>(v6246)
  t826 = extract<31:24>(v6246)
  t827 = extract<23:16>(v6246)
  t828 = extract<15:8>(v6246)
  t829 = (v6334 - v6341)
  t830 = (extract<31:0>(v6353) & extract<31:0>(v6283))
  t831 = extract<63:56>(v6367)
  t832 = extract<55:48>(v6367)
  t833 = extract<47:40>(v6367)
  t834 = extract<39:32>(v6367)
  t835 = extract<31:24>(v6367)
  t836 = extract<23:16>(v6367)
  t837 = extract<15:8>(v6367)
  t838 = extract<63:56>(v6733)
  t839 = extract<55:48>(v6733)
  t840 = extract<47:40>(v6733)
  t841 = extract<39:32>(v6733)
  t842 = extract<31:24>(v6733)
  t843 = extract<23:16>(v6733)
  t844 = extract<15:8>(v6733)
  t845 = extract<63:56>(v6790)
  t846 = extract<55:48>(v6790)
  t847 = extract<47:40>(v6790)
  t848 = extract<39:32>(v6790)
  t849 = extract<31:24>(v6790)
  t850 = extract<23:16>(v6790)
  t851 = extract<15:8>(v6790)
  t852 = (extract<31:0>(v6866) & 0x1)
  t853 = extract<63:56>(v6869)
  t854 = extract<55:48>(v6869)
  t855 = extract<47:40>(v6869)
  t856 = extract<39:32>(v6869)
  t857 = extract<31:24>(v6868)
  t858 = extract<23:16>(v6868)
  t859 = extract<15:8>(v6868)
  t860 = extract<63:56>(v6938)
  t861 = extract<55:48>(v6938)
  t862 = extract<47:40>(v6938)
  t863 = extract<39:32>(v6938)
  t864 = extract<31:24>(v6938)
  t865 = extract<23:16>(v6938)
  t866 = extract<15:8>(v6938)
  t867 = extract<63:56>(v7027)
  t868 = extract<55:48>(v7027)
  t869 = extract<47:40>(v7027)
  t870 = extract<39:32>(v7027)
  t871 = extract<31:24>(v7027)
  t872 = extract<23:16>(v7027)
  t873 = extract<15:8>(v7027)
  t874 = extract<63:56>(v7428)
  t875 = extract<55:48>(v7428)
  t876 = extract<47:40>(v7428)
  t877 = extract<39:32>(v7428)
  t878 = extract<31:24>(v7428)
  t879 = extract<23:16>(v7428)
  t880 = extract<15:8>(v7428)
  t881 = extract<63:56>(v7503)
  t882 = extract<55:48>(v7503)
  t883 = extract<47:40>(v7503)
  t884 = extract<39:32>(v7503)
  t885 = extract<31:24>(v7503)
  t886 = extract<23:16>(v7503)
  t887 = extract<15:8>(v7503)
  t888 = extract<63:56>(v7708)
  t889 = extract<55:48>(v7708)
  t890 = extract<47:40>(v7708)
  t891 = extract<39:32>(v7708)
  t892 = extract<31:24>(v7708)
  t893 = extract<23:16>(v7708)
  t894 = extract<15:8>(v7708)
  t895 = extract<63:56>(v7773)
  t896 = extract<55:48>(v7773)
  t897 = extract<47:40>(v7773)
  t898 = extract<39:32>(v7773)
  t899 = extract<63:56>(v7871)
  t900 = extract<55:48>(v7871)
  t901 = extract<47:40>(v7871)
  t902 = extract<39:32>(v7871)
  t903 = extract<31:24>(v7871)
  t904 = extract<23:16>(v7871)
  t905 = extract<15:8>(v7871)
  t906 = extract<31:0>(v7983)
  t907 = extract<63:56>(v8022)
  t908 = extract<55:48>(v8022)
  t909 = extract<47:40>(v8022)
  t910 = extract<39:32>(v8022)
  t911 = extract<31:24>(v7983)
  t912 = extract<23:16>(v7983)
  t913 = extract<15:8>(v7983)
  t914 = (v8021 & 0x3ffffff)
  t915 = -(v8037)
  t916 = extract<63:56>(v8080)
  t917 = extract<55:48>(v8080)
  t918 = extract<47:40>(v8080)
  t919 = extract<39:32>(v8080)
  t920 = extract<31:24>(v8079)
  t921 = extract<23:16>(v8079)
  t922 = extract<15:8>(v8079)
  t923 = extract<31:0>(v8197)
  t924 = extract<63:56>(v8089)
  t925 = extract<55:48>(v8089)
  t926 = extract<47:40>(v8089)
  t927 = extract<39:32>(v8089)
  t928 = extract<31:24>(v8089)
  t929 = extract<23:16>(v8089)
  t930 = extract<15:8>(v8089)
  t931 = extract<31:0>(v8089)
  t932 = (v8282 + extract<31:0>(v8140))
  t933 = (v8295 & 0x3ffffff)
  t934 = extract<31:24>(v8308)
  t935 = extract<23:16>(v8308)
  t936 = extract<15:8>(v8308)
  t937 = (v8332 & 0x3ffffff)
  t938 = -(v8354)
  t939 = extract<31:0>((v8140 + v8089))
  t940 = (v8379 & 0x3ffffff)
  t941 = (extract<31:0>(v8396) & extract<31:0>(v8341))
  t942 = (v8398 | extract<31:0>(v8377))
  t943 = (v8406 + v8204)
  t944 = extract<63:56>(v8472)
  t945 = extract<55:48>(v8472)
  t946 = extract<47:40>(v8472)
  t947 = extract<39:32>(v8472)
  t948 = extract<31:24>(v8414)
  t949 = extract<23:16>(v8414)
  t950 = extract<15:8>(v8414)
  t951 = extract<63:56>(v8509)
  t952 = extract<55:48>(v8509)
  t953 = extract<47:40>(v8509)
  t954 = extract<39:32>(v8509)
  t955 = extract<31:24>(v8509)
  t956 = extract<23:16>(v8509)
  t957 = extract<15:8>(v8509)
  t958 = extract<63:56>(v8588)
  t959 = extract<55:48>(v8588)
  t960 = extract<47:40>(v8588)
  t961 = extract<39:32>(v8588)
  t962 = extract<31:24>(v8588)
  t963 = extract<23:16>(v8588)
  t964 = extract<15:8>(v8588)
  t965 = extract<31:0>(v8636)
  t966 = (v8618 - v8611)
  t967 = (extract<31:0>(v8636) + zext<?>(v8655))
  t968 = (v8661 - (v8645 + zext<?>(v8679)))
  t969 = extract<63:56>(v8805)
  t970 = extract<55:48>(v8805)
  t971 = extract<47:40>(v8805)
  t972 = extract<39:32>(v8805)
  t973 = extract<31:24>(v8805)
  t974 = extract<23:16>(v8805)
  t975 = extract<15:8>(v8805)
  t976 = extract<63:56>(v8859)
  t977 = extract<55:48>(v8859)
  t978 = extract<47:40>(v8859)
  t979 = extract<39:32>(v8859)
  t980 = extract<31:24>(v8859)
  t981 = extract<23:16>(v8859)
  t982 = extract<15:8>(v8859)
  t983 = extract<63:56>(v8878)
  t984 = extract<55:48>(v8878)
  t985 = extract<47:40>(v8878)
  t986 = extract<39:32>(v8878)
  t987 = extract<31:24>(v8878)
  t988 = extract<23:16>(v8878)
  t989 = extract<15:8>(v8878)
  t990 = zext<?>(v4200)
  t991 = (v9246 - v9248)
  t992 = (v9248 - v9259)
  t993 = (extract<31:0>(v9295) - zext<?>(v9299))
  t994 = (v9463 - v9273)
  t995 = (extract<31:0>(v9496) + zext<?>(v9505))
  t996 = extract<31:0>((v9653 + v9657))
  t997 = (v9659 & 0x3ffffff)
  t998 = (v8079 - v9672)
  t999 = extract<31:0>(v9706)
  t1000 = concat(v8348, v8349, v8350, v8351)
  t1001 = (v9719 + extract<31:0>(v9682))
  t1002 = (v9728 + extract<31:0>(v9704))
  t1003 = (v9737 + v9708)
  t1004 = (0x3ffffff & v9746)
  t1005 = (v8308 - v9755)
  t1006 = (extract<31:0>(v9682) + extract<31:0>(v9704))
  t1007 = (v9801 & 0x3ffffff)
  t1008 = (extract<31:0>(v9824) & extract<31:0>(v9704))
  t1009 = (v9826 | extract<31:0>(v9799))
  t1010 = (v9834 + extract<31:0>(v9777))
  t1011 = (v9842 + v8414)
  t1012 = (v10133 - v10140)
  t1013 = extract<63:56>(v10159)
  t1014 = extract<55:48>(v10159)
  t1015 = extract<47:40>(v10159)
  t1016 = extract<39:32>(v10159)
  t1017 = extract<31:24>(v10159)
  t1018 = extract<23:16>(v10159)
  t1019 = extract<15:8>(v10159)
  t1020 = extract<63:56>(v10172)
  t1021 = extract<55:48>(v10172)
  t1022 = extract<47:40>(v10172)
  t1023 = extract<39:32>(v10172)
  t1024 = extract<31:24>(v10172)
  t1025 = extract<23:16>(v10172)
  t1026 = extract<15:8>(v10172)
  t1027 = extract<63:56>(v10185)
  t1028 = extract<55:48>(v10185)
  t1029 = extract<47:40>(v10185)
  t1030 = extract<39:32>(v10185)
  t1031 = extract<31:24>(v10185)
  t1032 = extract<23:16>(v10185)
  t1033 = extract<15:8>(v10185)
  t1034 = extract<63:56>(v10198)
  t1035 = extract<55:48>(v10198)
  t1036 = extract<47:40>(v10198)
  t1037 = extract<39:32>(v10198)
  t1038 = extract<31:24>(v10198)
  t1039 = extract<23:16>(v10198)
  t1040 = extract<15:8>(v10198)
  t1041 = extract<63:56>(v10211)
  t1042 = extract<55:48>(v10211)
  t1043 = extract<47:40>(v10211)
  t1044 = extract<39:32>(v10211)
  t1045 = extract<31:24>(v10211)
  t1046 = extract<23:16>(v10211)
  t1047 = extract<15:8>(v10211)
  t1048 = extract<63:56>(v10224)
  t1049 = extract<55:48>(v10224)
  t1050 = extract<47:40>(v10224)
  t1051 = extract<39:32>(v10224)
  t1052 = extract<31:24>(v10224)
  t1053 = extract<23:16>(v10224)
  t1054 = extract<15:8>(v10224)
  t1055 = extract<63:56>(v10237)
  t1056 = extract<55:48>(v10237)
  t1057 = extract<47:40>(v10237)
  t1058 = extract<39:32>(v10237)
  t1059 = extract<31:24>(v10237)
  t1060 = extract<23:16>(v10237)
  t1061 = extract<15:8>(v10237)
  t1062 = extract<63:56>(v9139)
  t1063 = extract<55:48>(v9139)
  t1064 = extract<47:40>(v9139)
  t1065 = extract<39:32>(v9139)
  t1066 = extract<31:24>(v9139)
  t1067 = extract<23:16>(v9139)
  t1068 = extract<15:8>(v9139)
  t1069 = extract<63:56>(v9554)
  t1070 = extract<55:48>(v9554)
  t1071 = extract<47:40>(v9554)
  t1072 = extract<39:32>(v9554)
  t1073 = extract<31:24>(v9554)
  t1074 = extract<23:16>(v9554)
  t1075 = extract<15:8>(v9554)
  t1076 = (extract<31:0>(v10287) & extract<31:0>(v10082))
  t1077 = extract<63:56>(v10421)
  t1078 = extract<55:48>(v10421)
  t1079 = extract<47:40>(v10421)
  t1080 = extract<39:32>(v10421)
  t1081 = extract<31:24>(v10421)
  t1082 = extract<23:16>(v10421)
  t1083 = extract<15:8>(v10421)
  t1084 = extract<63:56>(v10550)
  t1085 = extract<55:48>(v10550)
  t1086 = extract<47:40>(v10550)
  t1087 = extract<39:32>(v10550)
  t1088 = extract<31:24>(v10550)
  t1089 = extract<23:16>(v10550)
  t1090 = extract<15:8>(v10550)
  t1091 = extract<63:56>(v10579)
  t1092 = extract<55:48>(v10579)
  t1093 = extract<47:40>(v10579)
  t1094 = extract<39:32>(v10579)
  t1095 = extract<31:24>(v10579)
  t1096 = extract<23:16>(v10579)
  t1097 = extract<15:8>(v10579)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416d4825: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f2a9fd: mov rbp, rsp
    rbp = v2770;

    // 0x140f2aa0c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140f2aa4a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140f2aac0: mov rdi, rcx
    rdi = v2988;

    // 0x140f2aad0: mov rax, r11
    rax = v2792;

    // 0x140f2aad6: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140f2aade: mov r10, r12
    r10 = v2673;

    // 0x140f2aae8: mov r9, rcx
    r9 = v3020;

    // 0x140f2aaee: mov rdx, r9
    rdx = v3037;

    // 0x140f2aaf5: mov r12, rdx
    r12 = v3046;

    // 0x140f2aafc: mov rbx, rcx
    rbx = v3020;

    // 0x140f2aaff: mov r14, rcx
    r14 = v3020;

    // 0x140f2ab0d: mov r13, rbx
    r13 = v3085;

    // 0x140f2ab18: mov rcx, r14
    rcx = v3098;

    // 0x140f2ab26: mov rcx, r11
    rcx = v2792;

    // 0x140f2ab2d: mov rdx, r11
    rdx = v2792;

    // 0x140f2ab42: mov rsi, qword ptr [r10 + 0xf8]
    rsi = v2053;

    // 0x140f2ab50: xor rdi, rsi
    rdi = t1;

    // 0x140f2ab53: imul rdi, r15
    rdi = t2;

    // 0x140f2ab61: mov rax, rdi
    rax = v3196;

    // 0x140f2ab64: and rax, rsi
    rax = t3;

    // 0x140f2ab6f: mov r11, r9
    r11 = v3222;

    // 0x140f2ab76: add r11, r12
    r11 = v3050;

    // 0x140f2ab79: mov rsi, r13
    rsi = v3094;

    // 0x140f2ab80: add rsi, r11
    rsi = v3235;

    // 0x140f2ab8a: mov r12, r11
    r12 = v3235;

    // 0x140f2ab9d: mov rax, rsi
    rax = v3252;

    // 0x140f2abb1: lea rax, [rdi + rsi]
    rax = v3196;

    // 0x140f2abb5: and rax, r11
    rax = t4;

    // 0x140f2abbc: shr rdi, 0x26
    rdi = t5;

    // 0x140f2abc0: mov rax, r10
    rax = v3282;

    // 0x140f2abcb: mov r11, rbx
    r11 = v3085;

    // 0x140f2abfd: add rcx, rbx
    rcx = v3382;

    // 0x140f2ac00: add r14, rdx
    r14 = v3378;

    // 0x140f2ac03: add r14, rcx
    r14 = v3425;

    // 0x140f2ac06: add r8, r11
    r8 = v3360;

    // 0x140f2ac09: add r8, r9
    r8 = v3364;

    // 0x140f2ac0c: add r13, qword ptr [rbp - 8]
    r13 = v3114;

    // 0x140f2ac10: add r13, r8
    r13 = v3457;

    // 0x140f2ac1d: add r13, r14
    r13 = v3481;

    // 0x140f2ac2d: mov r9, qword ptr [rbp - 0x50]
    r9 = v3340;

    // 0x140f2ac34: mov rax, qword ptr [rbp - 0x58]
    rax = v3313;

    // 0x140f2ac3c: adc edi, r9d
    rdi = t6;

    // 0x140f2ac3f: shl rdi, 0x26
    rdi = t7;

    // 0x140f2ac43: or rdi, rax
    rdi = t8;

    // 0x140f2ac50: mov rdx, rdi
    rdx = v3567;

    // 0x140f2ac53: xor rdx, rax
    rdx = t9;

    // 0x140f2ac56: imul rdx, rax
    rdx = t10;

    // 0x140f2ac5a: mov rcx, rdx
    rcx = v3585;

    // 0x140f2ac5d: shr rcx, 0x3c
    rcx = t11;

    // 0x140f2ac61: mov rbx, rdx
    rbx = v3585;

    // 0x140f2ac64: shr rbx, 0x20
    rbx = t12;

    // 0x140f2ac68: shr rbx, cl
    rbx = t13;

    // 0x140f2ac6b: xor rbx, rdx
    rbx = t14;

    // 0x140f2ac6e: imul rbx, rax
    rbx = t15;

    // 0x140f2ac7c: mov rsi, rdi
    rsi = v3567;

    // 0x140f2ac7f: xor rsi, rax
    rsi = t16;

    // 0x140f2ac82: imul rsi, rax
    rsi = t17;

    // 0x140f2ac86: mov rcx, rsi
    rcx = v3636;

    // 0x140f2ac89: shr rcx, 0x3c
    rcx = t18;

    // 0x140f2ac8d: mov rdx, rsi
    rdx = v3636;

    // 0x140f2ac90: shr rdx, 0x20
    rdx = t19;

    // 0x140f2ac94: shr rdx, cl
    rdx = t20;

    // 0x140f2ac97: xor rdx, rsi
    rdx = t21;

    // 0x140f2ac9a: imul rdx, rax
    rdx = t22;

    // 0x140f2ac9e: xor rdx, rbx
    rdx = t23;

    // 0x140f2acab: mov r8, rdi
    r8 = v3567;

    // 0x140f2acae: xor r8, rsi
    r8 = t24;

    // 0x140f2acb1: imul r8, rsi
    r8 = t25;

    // 0x140f2acb5: mov rcx, r8
    rcx = v3694;

    // 0x140f2acb8: shr rcx, 0x3c
    rcx = t26;

    // 0x140f2acbc: mov rax, r8
    rax = v3694;

    // 0x140f2acbf: shr rax, 0x20
    rax = t27;

    // 0x140f2acc3: shr rax, cl
    rax = t28;

    // 0x140f2acd0: xor r10, rdx
    r10 = t29;

    // 0x140f2acd3: xor rax, r8
    rax = t30;

    // 0x140f2acd6: imul rax, rsi
    rax = t31;

    // 0x140f2acda: xor rax, rbx
    rax = t32;

    // 0x140f2ace7: xor rdi, rdx
    rdi = t33;

    // 0x140f2acea: imul rdi, rdx
    rdi = t34;

    // 0x140f2acee: mov rcx, rdi
    rcx = v3759;

    // 0x140f2acf1: shr rcx, 0x3c
    rcx = t35;

    // 0x140f2acf5: mov rsi, rdi
    rsi = v3759;

    // 0x140f2acf8: shr rsi, 0x20
    rsi = t36;

    // 0x140f2acfc: shr rsi, cl
    rsi = t37;

    // 0x140f2ad09: xor r11, rax
    r11 = t38;

    // 0x140f2ad0c: or r11, r10
    r11 = t39;

    // 0x140f2ad0f: xor rsi, rdi
    rsi = t40;

    // 0x140f2ad12: imul rsi, rdx
    rsi = t41;

    // 0x140f2ad16: xor rsi, rbx
    rsi = t42;

    // 0x140f2ad23: xor rdi, rsi
    rdi = t43;

    // 0x140f2ad26: imul r15, qword ptr [rbp - 0x88]
    r15 = t44;

    // 0x140f2ad2e: mov rax, qword ptr [rbp - 0x118]
    rax = v3252;

    // 0x140f2ad35: add rax, r15
    rax = v3831;

    // 0x140f2ad42: and rax, rcx
    rax = t45;

    // 0x140f2ad45: shr r15, 0x26
    r15 = t46;

    // 0x140f2ad4d: adc r15d, r9d
    r15 = t47;

    // 0x140f2ad50: shl r15, 0x26
    r15 = t48;

    // 0x140f2ad54: or r15, rax
    r15 = t49;

    // 0x140f2ad61: mov rdx, r15
    rdx = v3885;

    // 0x140f2ad64: xor rdx, rax
    rdx = t50;

    // 0x140f2ad67: imul rdx, rax
    rdx = t51;

    // 0x140f2ad6b: mov rcx, rdx
    rcx = v3903;

    // 0x140f2ad6e: shr rcx, 0x3c
    rcx = t52;

    // 0x140f2ad72: mov r8, rdx
    r8 = v3903;

    // 0x140f2ad75: shr r8, 0x20
    r8 = t53;

    // 0x140f2ad79: shr r8, cl
    r8 = t54;

    // 0x140f2ad86: mov r10, r15
    r10 = v3885;

    // 0x140f2ad89: xor r10, rsi
    r10 = t55;

    // 0x140f2ad8c: imul r10, rsi
    r10 = t56;

    // 0x140f2ad90: mov rcx, r10
    rcx = v3943;

    // 0x140f2ad93: shr rcx, 0x3c
    rcx = t57;

    // 0x140f2ad97: mov rbx, r10
    rbx = v3943;

    // 0x140f2ad9a: shr rbx, 0x20
    rbx = t58;

    // 0x140f2ad9e: shr rbx, cl
    rbx = t59;

    // 0x140f2ada1: xor r8, rdx
    r8 = t60;

    // 0x140f2ada4: imul r8, rax
    r8 = t61;

    // 0x140f2ada8: xor rbx, r10
    rbx = t62;

    // 0x140f2adab: imul rbx, rsi
    rbx = t63;

    // 0x140f2adaf: xor rbx, r8
    rbx = t64;

    // 0x140f2adbc: xor rax, rbx
    rax = t65;

    // 0x140f2adc9: mov rsi, r15
    rsi = v3885;

    // 0x140f2adcc: xor rsi, rdx
    rsi = t66;

    // 0x140f2adcf: imul rsi, rdx
    rsi = t67;

    // 0x140f2add3: mov rcx, rsi
    rcx = v4021;

    // 0x140f2add6: shr rcx, 0x3c
    rcx = t68;

    // 0x140f2adda: mov r10, rsi
    r10 = v4021;

    // 0x140f2addd: shr r10, 0x20
    r10 = t69;

    // 0x140f2ade1: shr r10, cl
    r10 = t70;

    // 0x140f2ade4: xor r10, rsi
    r10 = t71;

    // 0x140f2ade7: imul r10, rdx
    r10 = t72;

    // 0x140f2adeb: xor r10, r8
    r10 = t73;

    // 0x140f2adf8: xor rdx, r10
    rdx = t74;

    // 0x140f2ae05: xor r15, rsi
    r15 = t75;

    // 0x140f2ae08: imul r15, rsi
    r15 = t76;

    // 0x140f2ae0c: mov rcx, r15
    rcx = v4086;

    // 0x140f2ae0f: shr rcx, 0x3c
    rcx = t77;

    // 0x140f2ae13: mov r10, r15
    r10 = v4086;

    // 0x140f2ae16: shr r10, 0x20
    r10 = t78;

    // 0x140f2ae1a: shr r10, cl
    r10 = t79;

    // 0x140f2ae1d: xor r10, r15
    r10 = t80;

    // 0x140f2ae20: imul r10, rsi
    r10 = t81;

    // 0x140f2ae24: xor r10, r8
    r10 = t82;

    // 0x140f2ae39: setne cl
    rcx = t83;

    // 0x140f2ae45: or rdx, rax
    rdx = t84;

    // 0x140f2ae48: setne sil
    rsi = t85;

    // 0x140f2ae53: or sil, cl
    rsi = t86;

    // 0x140f2ae5f: or rdi, r11
    rdi = t87;

    // 0x140f2ae62: setne cl
    rcx = t88;

    // 0x140f2ae6c: mov eax, esi
    rax = t89;

    // 0x140f2ae6e: or al, cl
    rax = t90;

    // 0x140f2ae70: add ecx, esi
    rcx = t91;

    // 0x140f2ae72: mov edx, ecx
    rdx = t91;

    // 0x140f2ae74: sub dl, al
    rdx = t92;

    // 0x140f2ae79: seta al
    rax = t93;

    // 0x140f2ae7c: and dl, 7
    rdx = t94;

    // 0x140f2ae81: mov ecx, eax
    rcx = t95;

    // 0x140f2ae83: sbb cl, 0
    rcx = t96;

    // 0x140f2ae86: lea esi, [rcx*8]
    rsi = t97;

    // 0x140f2ae8d: or sil, dl
    rsi = t98;

    // 0x140f2ae92: seta al
    rax = t99;

    // 0x140f2ae95: and sil, 0x3f
    rsi = t100;

    // 0x140f2ae99: shl al, 6
    rax = t101;

    // 0x140f2ae9c: sub sil, al
    rsi = t102;

    // 0x140f2ae9f: movzx eax, sil
    rax = t103;

    // 0x140f2aead: mov rsi, rax
    rsi = v4339;

    // 0x140f2aeb0: mov rdi, rax
    rdi = v4339;

    // 0x140f2aeb3: xor rsi, rdx
    rsi = t104;

    // 0x140f2aeb6: imul rsi, rdx
    rsi = t105;

    // 0x140f2aeba: mov rcx, rsi
    rcx = v4354;

    // 0x140f2aebd: shr rcx, 0x3c
    rcx = t106;

    // 0x140f2aec1: mov rax, rsi
    rax = v4354;

    // 0x140f2aec4: shr rax, 0x20
    rax = t107;

    // 0x140f2aec8: shr rax, cl
    rax = t108;

    // 0x140f2aecb: xor rax, rsi
    rax = t109;

    // 0x140f2aece: imul rax, rdx
    rax = t110;

    // 0x140f2aedc: mov rsi, rdi
    rsi = v4345;

    // 0x140f2aedf: xor rdi, rdx
    rdi = t111;

    // 0x140f2aee2: imul rdi, rdx
    rdi = t112;

    // 0x140f2aee6: mov rcx, rdi
    rcx = v4405;

    // 0x140f2aee9: shr rcx, 0x3c
    rcx = t113;

    // 0x140f2aeed: mov r8, rdi
    r8 = v4405;

    // 0x140f2aef0: shr r8, 0x20
    r8 = t114;

    // 0x140f2aef4: shr r8, cl
    r8 = t115;

    // 0x140f2aef7: xor r8, rdi
    r8 = t116;

    // 0x140f2aefa: imul r8, rdx
    r8 = t117;

    // 0x140f2aefe: xor rax, r8
    rax = t118;

    // 0x140f2af01: mov r9, r8
    r9 = v4441;

    // 0x140f2af0e: xor rdx, rax
    rdx = t119;

    // 0x140f2af1b: mov rdi, rsi
    rdi = v4396;

    // 0x140f2af25: xor rdi, rax
    rdi = t120;

    // 0x140f2af28: imul rdi, rax
    rdi = t121;

    // 0x140f2af2c: mov rcx, rdi
    rcx = v4485;

    // 0x140f2af2f: shr rcx, 0x3c
    rcx = t122;

    // 0x140f2af33: mov r8, rdi
    r8 = v4485;

    // 0x140f2af36: shr r8, 0x20
    r8 = t123;

    // 0x140f2af3a: shr r8, cl
    r8 = t124;

    // 0x140f2af3d: xor r8, rdi
    r8 = t125;

    // 0x140f2af40: imul r8, rax
    r8 = t126;

    // 0x140f2af48: xor r8, r9
    r8 = t127;

    // 0x140f2af55: xor rcx, r8
    rcx = t128;

    // 0x140f2af5a: or rcx, rdx
    rcx = t129;

    // 0x140f2af5d: sete al
    rax = t130;

    // 0x140f2af6a: mov rdi, rsi
    rdi = v4396;

    // 0x140f2af6d: xor rdi, rdx
    rdi = t131;

    // 0x140f2af70: imul rdi, rdx
    rdi = t132;

    // 0x140f2af74: mov rcx, rdi
    rcx = v4579;

    // 0x140f2af77: shr rcx, 0x3c
    rcx = t133;

    // 0x140f2af7b: mov r8, rdi
    r8 = v4579;

    // 0x140f2af7e: shr r8, 0x20
    r8 = t134;

    // 0x140f2af82: shr r8, cl
    r8 = t135;

    // 0x140f2af85: xor r8, rdi
    r8 = t136;

    // 0x140f2af88: imul r8, rdx
    r8 = t137;

    // 0x140f2af8c: xor r8, r9
    r8 = t138;

    // 0x140f2afa2: sete r14b
    r14 = t139;

    // 0x140f2afa6: and r14d, eax
    r14 = t140;

    // 0x140f2afb0: mov r8, qword ptr [rbp - 0x70]
    r8 = v2867;

    // 0x140f2afb7: mov rax, qword ptr [rbp - 0x28]
    rax = v2871;

    // 0x140f2afcb: mov rax, qword ptr [rbp - 0x30]
    rax = v2931;

    // 0x140f2afcf: imul rax, r14
    rax = t141;

    // 0x140f2afd3: add r13, rax
    r13 = t142;

    // 0x140f2afd6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2854;

    // 0x140f2afea: mov r11, qword ptr [rbp - 0x90]
    r11 = v2794;

    // 0x140f2aff7: mov rsi, rdx
    rsi = v4719;

    // 0x140f2b00c: mov r15, rdx
    r15 = v4740;

    // 0x140f2b013: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x140f2b01a: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x140f2b02b: mov rdx, rcx
    rdx = v4757;

    // 0x140f2b02e: mov r9, rcx
    r9 = v4757;

    // 0x140f2b031: xor rdx, rax
    rdx = t143;

    // 0x140f2b034: imul rdx, rax
    rdx = t144;

    // 0x140f2b038: mov rcx, rdx
    rcx = v4772;

    // 0x140f2b03b: shr rcx, 0x3c
    rcx = t145;

    // 0x140f2b03f: mov r12, rdx
    r12 = v4772;

    // 0x140f2b042: shr r12, 0x20
    r12 = t146;

    // 0x140f2b046: shr r12, cl
    r12 = t147;

    // 0x140f2b049: xor r12, rdx
    r12 = t148;

    // 0x140f2b04c: imul r12, rax
    r12 = t149;

    // 0x140f2b05a: mov rdi, r9
    rdi = v4763;

    // 0x140f2b05d: xor rdi, rdx
    rdi = t150;

    // 0x140f2b060: imul rdi, rdx
    rdi = t151;

    // 0x140f2b064: mov rcx, rdi
    rcx = v4823;

    // 0x140f2b067: shr rcx, 0x3c
    rcx = t152;

    // 0x140f2b06b: mov rax, rdi
    rax = v4823;

    // 0x140f2b06e: shr rax, 0x20
    rax = t153;

    // 0x140f2b072: shr rax, cl
    rax = t154;

    // 0x140f2b075: xor rax, rdi
    rax = t155;

    // 0x140f2b078: imul rax, rdx
    rax = t156;

    // 0x140f2b07c: xor rax, r12
    rax = t157;

    // 0x140f2b089: mov rdi, r9
    rdi = v4763;

    // 0x140f2b08c: mov r10, r9
    r10 = v4763;

    // 0x140f2b093: xor rdi, rdx
    rdi = t158;

    // 0x140f2b096: imul rdi, rdx
    rdi = t159;

    // 0x140f2b09a: mov rcx, rdi
    rcx = v4894;

    // 0x140f2b09d: shr rcx, 0x3c
    rcx = t160;

    // 0x140f2b0a1: mov r9, rdi
    r9 = v4894;

    // 0x140f2b0a4: shr r9, 0x20
    r9 = t161;

    // 0x140f2b0a8: shr r9, cl
    r9 = t162;

    // 0x140f2b0b5: xor rcx, rax
    rcx = t163;

    // 0x140f2b0b8: xor r9, rdi
    r9 = t164;

    // 0x140f2b0bb: imul r9, rdx
    r9 = t165;

    // 0x140f2b0bf: xor r9, r12
    r9 = t166;

    // 0x140f2b0cc: xor rax, r9
    rax = t167;

    // 0x140f2b0cf: or rax, rcx
    rax = t168;

    // 0x140f2b0d2: sete al
    rax = t169;

    // 0x140f2b0df: mov rdi, r10
    rdi = v4874;

    // 0x140f2b0e2: xor rdi, rdx
    rdi = t170;

    // 0x140f2b0e5: imul rdi, rdx
    rdi = t171;

    // 0x140f2b0e9: mov rcx, rdi
    rcx = v4979;

    // 0x140f2b0ec: shr rcx, 0x3c
    rcx = t172;

    // 0x140f2b0f0: mov r9, rdi
    r9 = v4979;

    // 0x140f2b0f3: shr r9, 0x20
    r9 = t173;

    // 0x140f2b0f7: shr r9, cl
    r9 = t174;

    // 0x140f2b0fa: xor r9, rdi
    r9 = t175;

    // 0x140f2b0fd: imul r9, rdx
    r9 = t176;

    // 0x140f2b101: and al, sil
    rax = t177;

    // 0x140f2b104: mov r10, rsi
    r10 = v4721;

    // 0x140f2b10b: xor r9, r12
    r9 = t178;

    // 0x140f2b120: sete cl
    rcx = t179;

    // 0x140f2b123: movzx eax, al
    rax = t180;

    // 0x140f2b126: and ecx, eax
    rcx = t181;

    // 0x140f2b128: mov rdi, rcx
    rdi = v5065;

    // 0x140f2b13c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2891;

    // 0x140f2b160: imul rdx, r14
    rdx = t182;

    // 0x140f2b168: add rsi, rdx
    rsi = t183;

    // 0x140f2b19a: or rdx, r15
    rdx = v4742;

    // 0x140f2b1a4: or rdi, rdx
    rdi = v5072;

    // 0x140f2b1ab: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2673;

    // 0x140f2b1b2: mov rdx, qword ptr [r15 + 8]
    rdx = v2048;

    // 0x140f2b1bd: imul rdi, rdx
    rdi = t184;

    // 0x140f2b1d5: imul rax, rdx
    rax = t185;

    // 0x140f2b1e3: mov rdx, rdi
    rdx = v5257;

    // 0x140f2b1e6: imul rdx, r9
    rdx = t186;

    // 0x140f2b1f1: add rax, rdx
    rax = t187;

    // 0x140f2b1fb: mov rdx, qword ptr [r15 + 0x150]
    rdx = v2403;

    // 0x140f2b202: add rdx, rax
    rdx = t188;

    // 0x140f2b20d: imul rcx, r10
    rcx = v5174;

    // 0x140f2b239: mov r10, rax
    r10 = v5399;

    // 0x140f2b249: mov rax, qword ptr [r15 + 0xa8]
    rax = v2315;

    // 0x140f2b250: mov rdi, rax
    rdi = v5412;

    // 0x140f2b2ac: mov rdi, r10
    rdi = v5401;

    // 0x140f2b2af: imul rbx, r10
    rbx = v5455;

    // 0x140f2b2c6: imul rax, r14
    rax = t189;

    // 0x140f2b2ca: add rbx, rax
    rbx = t190;

    // 0x140f2b2da: mov r10, qword ptr [rbp - 0x70]
    r10 = v2867;

    // 0x140f2b2de: mov rcx, r10
    rcx = v5579;

    // 0x140f2b2e1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3020;

    // 0x140f2b2e5: sub rcx, rdx
    rcx = v5581;

    // 0x140f2b2eb: mov rax, qword ptr [rbp - 8]
    rax = v4763;

    // 0x140f2b2ef: sub rax, rdx
    rax = v5601;

    // 0x140f2b2f2: imul rax, rdi
    rax = v5603;

    // 0x140f2b2f6: mov r14, rdi
    r14 = v5526;

    // 0x140f2b2f9: sub rcx, rax
    rcx = t191;

    // 0x140f2b306: add rdi, rcx
    rdi = t192;

    // 0x140f2b309: add rax, rdx
    rax = v5611;

    // 0x140f2b30c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2854;

    // 0x140f2b314: add rdi, rax
    rdi = v5635;

    // 0x140f2b317: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x140f2b321: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x140f2b32c: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x140f2b334: mov r8, qword ptr [r15 + 0x88]
    r8 = v2058;

    // 0x140f2b33b: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x140f2b346: mov rcx, qword ptr [r15 + 0x100]
    rcx = v2055;

    // 0x140f2b354: mov rcx, qword ptr [r15 + 0x120]
    rcx = v2057;

    // 0x140f2b362: mov rax, qword ptr [r15 + 0x170]
    rax = v2049;

    // 0x140f2b399: mov rdi, rcx
    rdi = v5750;

    // 0x140f2b3af: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4740;

    // 0x140f2b3b3: or rcx, r14
    rcx = v5615;

    // 0x140f2b3b6: imul rsi, rcx
    rsi = v5811;

    // 0x140f2b400: imul r13, qword ptr [rbp - 0x78]
    r13 = t193;

    // 0x140f2b405: add r13, rdx
    r13 = t194;

    // 0x140f2b412: mov rsi, r8
    rsi = v5696;

    // 0x140f2b415: xor rsi, rax
    rsi = t195;

    // 0x140f2b418: imul rsi, rax
    rsi = t196;

    // 0x140f2b41c: mov rcx, rsi
    rcx = v5939;

    // 0x140f2b41f: shr rcx, 0x3c
    rcx = t197;

    // 0x140f2b423: mov rdi, rsi
    rdi = v5939;

    // 0x140f2b426: shr rdi, 0x20
    rdi = t198;

    // 0x140f2b42a: shr rdi, cl
    rdi = t199;

    // 0x140f2b42d: xor rdi, rsi
    rdi = t200;

    // 0x140f2b43a: mov rbx, r8
    rbx = v5696;

    // 0x140f2b43d: xor rbx, rsi
    rbx = t201;

    // 0x140f2b440: imul rbx, rsi
    rbx = t202;

    // 0x140f2b444: mov rcx, rbx
    rcx = v5986;

    // 0x140f2b447: shr rcx, 0x3c
    rcx = t203;

    // 0x140f2b44b: mov r9, rbx
    r9 = v5986;

    // 0x140f2b44e: shr r9, 0x20
    r9 = t204;

    // 0x140f2b452: shr r9, cl
    r9 = t205;

    // 0x140f2b455: imul rdi, rax
    rdi = t206;

    // 0x140f2b459: xor r9, rbx
    r9 = t207;

    // 0x140f2b45c: imul r9, rsi
    r9 = t208;

    // 0x140f2b460: xor r9, rdi
    r9 = t209;

    // 0x140f2b46d: mov rdx, r8
    rdx = v5696;

    // 0x140f2b470: xor rdx, rax
    rdx = t210;

    // 0x140f2b473: imul rdx, rax
    rdx = t211;

    // 0x140f2b477: mov rcx, rdx
    rcx = v6048;

    // 0x140f2b47a: shr rcx, 0x3c
    rcx = t212;

    // 0x140f2b47e: mov rsi, rdx
    rsi = v6048;

    // 0x140f2b481: shr rsi, 0x20
    rsi = t213;

    // 0x140f2b485: shr rsi, cl
    rsi = t214;

    // 0x140f2b492: add rbx, r9
    rbx = t215;

    // 0x140f2b495: xor rsi, rdx
    rsi = t216;

    // 0x140f2b498: imul rsi, rax
    rsi = t217;

    // 0x140f2b49c: xor rsi, rdi
    rsi = t218;

    // 0x140f2b4a9: xor r9, rsi
    r9 = t219;

    // 0x140f2b4b6: mov rdx, r8
    rdx = v5696;

    // 0x140f2b4b9: xor rdx, rax
    rdx = t220;

    // 0x140f2b4bc: imul rdx, rax
    rdx = t221;

    // 0x140f2b4c0: mov rcx, rdx
    rcx = v6125;

    // 0x140f2b4c3: shr rcx, 0x3c
    rcx = t222;

    // 0x140f2b4c7: mov rsi, rdx
    rsi = v6125;

    // 0x140f2b4ca: shr rsi, 0x20
    rsi = t223;

    // 0x140f2b4ce: shr rsi, cl
    rsi = t224;

    // 0x140f2b4d1: xor rsi, rdx
    rsi = t225;

    // 0x140f2b4d4: imul rsi, rax
    rsi = t226;

    // 0x140f2b4d8: xor rsi, rdi
    rsi = t227;

    // 0x140f2b4e5: xor rcx, rsi
    rcx = t228;

    // 0x140f2b4e8: mov r10, qword ptr [rbp - 0x60]
    r10 = v5737;

    // 0x140f2b4ec: mov rax, qword ptr [rbp - 0x58]
    rax = v5224;

    // 0x140f2b4f0: imul rax, r10
    rax = t229;

    // 0x140f2b506: imul rsi, r10
    rsi = t230;

    // 0x140f2b514: mov rdx, rax
    rdx = v6185;

    // 0x140f2b517: imul rdx, r10
    rdx = t231;

    // 0x140f2b522: add rsi, rdx
    rsi = t232;

    // 0x140f2b52c: add r15, rsi
    r15 = v6227;

    // 0x140f2b53d: or rcx, r9
    rcx = t233;

    // 0x140f2b540: sete al
    rax = t234;

    // 0x140f2b54d: xor r8, rdx
    r8 = t235;

    // 0x140f2b550: imul r8, rdx
    r8 = t236;

    // 0x140f2b554: mov rcx, r8
    rcx = v6294;

    // 0x140f2b557: shr rcx, 0x3c
    rcx = t237;

    // 0x140f2b55b: mov rsi, r8
    rsi = v6294;

    // 0x140f2b55e: shr rsi, 0x20
    rsi = t238;

    // 0x140f2b562: shr rsi, cl
    rsi = t239;

    // 0x140f2b565: xor rsi, r8
    rsi = t240;

    // 0x140f2b568: imul rsi, rdx
    rsi = t241;

    // 0x140f2b56c: xor rsi, rdi
    rsi = t242;

    // 0x140f2b581: sete cl
    rcx = t243;

    // 0x140f2b584: and ecx, eax
    rcx = t244;

    // 0x140f2b586: imul rcx, rbx
    rcx = t245;

    // 0x140f2b58a: mov r11, rcx
    r11 = v6363;

    // 0x140f2b597: mov rsi, qword ptr [rbp - 8]
    rsi = v4763;

    // 0x140f2b59b: xor rsi, rdx
    rsi = t246;

    // 0x140f2b59e: imul rsi, rdx
    rsi = t247;

    // 0x140f2b5a2: mov rcx, rsi
    rcx = v6380;

    // 0x140f2b5a5: shr rcx, 0x3c
    rcx = t248;

    // 0x140f2b5a9: mov rax, rsi
    rax = v6380;

    // 0x140f2b5ac: shr rax, 0x20
    rax = t249;

    // 0x140f2b5b0: shr rax, cl
    rax = t250;

    // 0x140f2b5b3: xor rax, rsi
    rax = t251;

    // 0x140f2b5b6: imul rax, rdx
    rax = t252;

    // 0x140f2b5ba: xor rax, r12
    rax = t253;

    // 0x140f2b5c7: mov r10, qword ptr [rbp - 0x20]
    r10 = v5683;

    // 0x140f2b5cb: mov rsi, r10
    rsi = v6429;

    // 0x140f2b5ce: xor rsi, rdx
    rsi = t254;

    // 0x140f2b5d1: imul rsi, rdx
    rsi = t255;

    // 0x140f2b5d5: mov rcx, rsi
    rcx = v6440;

    // 0x140f2b5d8: shr rcx, 0x3c
    rcx = t256;

    // 0x140f2b5dc: mov rdi, rsi
    rdi = v6440;

    // 0x140f2b5df: shr rdi, 0x20
    rdi = t257;

    // 0x140f2b5e3: shr rdi, cl
    rdi = t258;

    // 0x140f2b5f0: add r12, rax
    r12 = t259;

    // 0x140f2b5f3: xor rdi, rsi
    rdi = t260;

    // 0x140f2b5f6: imul rdi, rdx
    rdi = t261;

    // 0x140f2b604: mov rdx, r10
    rdx = v6429;

    // 0x140f2b607: xor rdx, rax
    rdx = t262;

    // 0x140f2b60a: imul rdx, rax
    rdx = t263;

    // 0x140f2b60e: mov rcx, rdx
    rcx = v6501;

    // 0x140f2b611: shr rcx, 0x3c
    rcx = t264;

    // 0x140f2b615: mov rsi, rdx
    rsi = v6501;

    // 0x140f2b618: shr rsi, 0x20
    rsi = t265;

    // 0x140f2b61c: shr rsi, cl
    rsi = t266;

    // 0x140f2b61f: xor rsi, rdx
    rsi = t267;

    // 0x140f2b622: imul rsi, rax
    rsi = t268;

    // 0x140f2b626: xor rsi, rdi
    rsi = t269;

    // 0x140f2b633: xor rax, rsi
    rax = t270;

    // 0x140f2b640: mov r8, r10
    r8 = v6429;

    // 0x140f2b643: xor r8, rsi
    r8 = t271;

    // 0x140f2b646: imul r8, rsi
    r8 = t272;

    // 0x140f2b64a: mov rcx, r8
    rcx = v6568;

    // 0x140f2b64d: shr rcx, 0x3c
    rcx = t273;

    // 0x140f2b651: mov rdx, r8
    rdx = v6568;

    // 0x140f2b654: shr rdx, 0x20
    rdx = t274;

    // 0x140f2b658: shr rdx, cl
    rdx = t275;

    // 0x140f2b65b: xor rdx, r8
    rdx = t276;

    // 0x140f2b65e: imul rdx, rsi
    rdx = t277;

    // 0x140f2b662: xor rdx, rdi
    rdx = t278;

    // 0x140f2b66f: mov r8, r10
    r8 = v6429;

    // 0x140f2b672: xor r8, rsi
    r8 = t279;

    // 0x140f2b675: imul r8, rsi
    r8 = t280;

    // 0x140f2b679: mov rcx, r8
    rcx = v6626;

    // 0x140f2b67c: shr rcx, 0x3c
    rcx = t281;

    // 0x140f2b680: mov r9, r8
    r9 = v6626;

    // 0x140f2b683: shr r9, 0x20
    r9 = t282;

    // 0x140f2b687: shr r9, cl
    r9 = t283;

    // 0x140f2b694: xor rcx, rdx
    rcx = t284;

    // 0x140f2b697: or rcx, rax
    rcx = t285;

    // 0x140f2b69a: xor r9, r8
    r9 = t286;

    // 0x140f2b69d: imul r9, rsi
    r9 = t287;

    // 0x140f2b6a1: xor r9, rdi
    r9 = t288;

    // 0x140f2b6ae: xor rdx, r9
    rdx = t289;

    // 0x140f2b6b1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4721;

    // 0x140f2b6b5: mov rax, qword ptr [rbp - 0x90]
    rax = v2794;

    // 0x140f2b6c9: mov rbx, r11
    rbx = v6367;

    // 0x140f2b6cc: neg rbx
    rbx = t290;

    // 0x140f2b6e0: sub r15, r11
    r15 = t291;

    // 0x140f2b6e3: add r15, 0x2ea4c
    r15 = t292;

    // 0x140f2b6ea: imul r15, rsi
    r15 = v6762;

    // 0x140f2b6ee: sub rbx, r15
    rbx = t293;

    // 0x140f2b6f1: add r12, rbx
    r12 = t294;

    // 0x140f2b6f4: imul r12, qword ptr [rbp - 0x30]
    r12 = t295;

    // 0x140f2b700: mov r8, r14
    r8 = v5615;

    // 0x140f2b709: mov r11, rax
    r11 = v6700;

    // 0x140f2b70c: sub rbx, r12
    rbx = t296;

    // 0x140f2b719: add r14, rbx
    r14 = t297;

    // 0x140f2b727: imul r14, rax
    r14 = v6828;

    // 0x140f2b72b: or rdx, rcx
    rdx = t298;

    // 0x140f2b740: sete al
    rax = t299;

    // 0x140f2b743: and eax, r8d
    rax = t300;

    // 0x140f2b746: mov r9, rax
    r9 = v6869;

    // 0x140f2b757: xor r10, rdx
    r10 = t301;

    // 0x140f2b75a: imul r10, rdx
    r10 = t302;

    // 0x140f2b75e: mov rcx, r10
    rcx = v6898;

    // 0x140f2b761: shr rcx, 0x3c
    rcx = t303;

    // 0x140f2b765: mov rax, r10
    rax = v6898;

    // 0x140f2b768: shr rax, 0x20
    rax = t304;

    // 0x140f2b76c: shr rax, cl
    rax = t305;

    // 0x140f2b76f: xor rax, r10
    rax = t306;

    // 0x140f2b772: imul rax, rdx
    rax = t307;

    // 0x140f2b776: xor rax, rdi
    rax = t308;

    // 0x140f2b780: lea r8, [rbx + rax]
    r8 = t309;

    // 0x140f2b784: sub r8, r14
    r8 = t310;

    // 0x140f2b791: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4396;

    // 0x140f2b798: xor rsi, rdx
    rsi = t311;

    // 0x140f2b79b: imul rsi, rdx
    rsi = t312;

    // 0x140f2b79f: mov rcx, rsi
    rcx = v6977;

    // 0x140f2b7a2: shr rcx, 0x3c
    rcx = t313;

    // 0x140f2b7a6: mov rax, rsi
    rax = v6977;

    // 0x140f2b7a9: shr rax, 0x20
    rax = t314;

    // 0x140f2b7ad: shr rax, cl
    rax = t315;

    // 0x140f2b7ba: add rdi, r8
    rdi = t316;

    // 0x140f2b7bd: xor rax, rsi
    rax = t317;

    // 0x140f2b7c0: imul rax, rdx
    rax = t318;

    // 0x140f2b7c4: xor rax, qword ptr [rbp - 0x80]
    rax = t319;

    // 0x140f2b7cc: imul rdi, r9
    rdi = t320;

    // 0x140f2b7d0: mov r10, qword ptr [rbp - 0x10]
    r10 = v2854;

    // 0x140f2b7da: sub rbx, r14
    rbx = t321;

    // 0x140f2b7dd: sub rbx, rdi
    rbx = t322;

    // 0x140f2b7ea: add rsi, rbx
    rsi = t323;

    // 0x140f2b7f8: sub rbx, rsi
    rbx = v7068;

    // 0x140f2b805: add r8, rbx
    r8 = t324;

    // 0x140f2b812: mov r9, r12
    r9 = v6862;

    // 0x140f2b81c: mov rcx, r9
    rcx = v7132;

    // 0x140f2b823: mov r11, r9
    r11 = v7132;

    // 0x140f2b837: mov rax, r12
    rax = v6862;

    // 0x140f2b841: mov rcx, rax
    rcx = v7172;

    // 0x140f2b848: mov r13, rax
    r13 = v7172;

    // 0x140f2b84f: shr r13, cl
    r13 = v7187;

    // 0x140f2b881: mov rdx, r12
    rdx = v6862;

    // 0x140f2b88b: mov rcx, rdx
    rcx = v7261;

    // 0x140f2b892: mov rbx, rdx
    rbx = v7261;

    // 0x140f2b8c4: mov rcx, r12
    rcx = v7326;

    // 0x140f2b8cb: mov r13, r12
    r13 = v7326;

    // 0x140f2b8ef: add r8, qword ptr [rbp - 0x80]
    r8 = t325;

    // 0x140f2b8fe: or eax, dword ptr [rbp - 0x78]
    rax = t140;

    // 0x140f2b904: mov rdx, rax
    rdx = v7415;

    // 0x140f2b907: mov rax, qword ptr [rbp - 0x110]
    rax = v5657;

    // 0x140f2b90e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6367;

    // 0x140f2b915: add rax, rcx
    rax = t326;

    // 0x140f2b91c: add r15, rax
    r15 = t327;

    // 0x140f2b91f: add r15, qword ptr [rbp - 0x98]
    r15 = t328;

    // 0x140f2b926: add r15, r14
    r15 = t329;

    // 0x140f2b929: add r15, rdi
    r15 = t330;

    // 0x140f2b92c: add r15, rsi
    r15 = v7471;

    // 0x140f2b939: add rax, r15
    rax = t331;

    // 0x140f2b940: mov r10, rdx
    r10 = v7422;

    // 0x140f2b943: add rax, r8
    rax = v7489;

    // 0x140f2b95a: mov rax, qword ptr [rbp - 0xb0]
    rax = v5244;

    // 0x140f2b961: imul rcx, rax
    rcx = t332;

    // 0x140f2b965: mov rdx, rcx
    rdx = v7533;

    // 0x140f2b968: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5257;

    // 0x140f2b979: imul r8, rcx
    r8 = t333;

    // 0x140f2b97d: add r8, rdx
    r8 = t334;

    // 0x140f2b980: imul rax, rcx
    rax = t335;

    // 0x140f2b984: mov r9, rax
    r9 = v7555;

    // 0x140f2b987: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5325;

    // 0x140f2b98b: imul rdi, qword ptr [rbp - 0xd0]
    rdi = v7561;

    // 0x140f2b993: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2794;

    // 0x140f2b9a2: mov rax, qword ptr [rbp - 0xe8]
    rax = v5752;

    // 0x140f2b9ac: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5289;

    // 0x140f2b9b3: sub rsi, rdi
    rsi = t336;

    // 0x140f2b9b6: add rsi, r9
    rsi = t337;

    // 0x140f2b9b9: add rax, qword ptr [rbp - 0xc0]
    rax = v5304;

    // 0x140f2b9c0: sub rax, rdi
    rax = t338;

    // 0x140f2b9c3: add rdi, r8
    rdi = t339;

    // 0x140f2b9c6: mov rcx, rsi
    rcx = v7605;

    // 0x140f2b9c9: mov r9, qword ptr [rbp - 0x40]
    r9 = v6869;

    // 0x140f2b9cd: imul rcx, r9
    rcx = t340;

    // 0x140f2b9d1: sub rax, rcx
    rax = t341;

    // 0x140f2b9d4: sub rsi, rcx
    rsi = t342;

    // 0x140f2b9d7: add rdi, rcx
    rdi = t343;

    // 0x140f2b9da: mov r8, qword ptr [rbp - 8]
    r8 = v7086;

    // 0x140f2b9e2: sub rsi, rax
    rsi = v7653;

    // 0x140f2b9e5: mov rcx, rdi
    rcx = v7661;

    // 0x140f2b9e8: add rcx, rax
    rcx = v7683;

    // 0x140f2b9f3: add rcx, rsi
    rcx = v7685;

    // 0x140f2ba0b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5670;

    // 0x140f2ba12: sub rdi, rax
    rdi = t344;

    // 0x140f2ba1f: add rdi, rcx
    rdi = t345;

    // 0x140f2ba22: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5369;

    // 0x140f2ba26: or rdx, qword ptr [rbp - 0xf0]
    rdx = v5188;

    // 0x140f2ba2d: or rdx, r9
    rdx = v7639;

    // 0x140f2ba34: imul rdx, rdi
    rdx = t346;

    // 0x140f2ba38: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5711;

    // 0x140f2ba3f: sub rsi, rax
    rsi = t347;

    // 0x140f2ba42: sub rsi, rdx
    rsi = t348;

    // 0x140f2ba45: add rsi, rcx
    rsi = t349;

    // 0x140f2ba48: sub rdi, rdx
    rdi = t350;

    // 0x140f2ba4b: add rdx, rax
    rdx = t351;

    // 0x140f2ba52: sub rdi, rsi
    rdi = v7821;

    // 0x140f2ba55: add rdx, rsi
    rdx = v7829;

    // 0x140f2ba62: add rax, rdx
    rax = t352;

    // 0x140f2ba69: add rax, rdi
    rax = v7859;

    // 0x140f2ba73: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2792;

    // 0x140f2ba77: mov rax, rdx
    rax = v7890;

    // 0x140f2ba7e: mov r10, qword ptr [rbp - 0x38]
    r10 = v3020;

    // 0x140f2ba86: mov rcx, r10
    rcx = v7901;

    // 0x140f2ba91: add rcx, rax
    rcx = v7903;

    // 0x140f2baa7: mov rsi, rdx
    rsi = v7945;

    // 0x140f2baaa: mov rdx, rcx
    rdx = v7920;

    // 0x140f2bab5: add rdx, rax
    rdx = v7944;

    // 0x140f2baba: mov r9, qword ptr [rbp - 0x88]
    r9 = v3176;

    // 0x140f2bac1: mov rax, r9
    rax = v7983;

    // 0x140f2bac4: shr rax, 0x19
    rax = t353;

    // 0x140f2bac8: mov r10, rdx
    r10 = v7967;

    // 0x140f2badd: lea esi, [rdx + r9]
    rsi = t354;

    // 0x140f2bae8: mov edi, esi
    rdi = t354;

    // 0x140f2baea: and edi, r11d
    rdi = t355;

    // 0x140f2bafa: mov r12d, esi
    r12 = t354;

    // 0x140f2bafd: sub r12d, ebx
    r12 = t354;

    // 0x140f2bb00: and r12d, r11d
    r12 = t356;

    // 0x140f2bb03: mov r13, r9
    r13 = v7983;

    // 0x140f2bb06: shr r13, 0x1a
    r13 = t357;

    // 0x140f2bb0a: mov r15, rdx
    r15 = v7967;

    // 0x140f2bb22: seta bl
    rbx = t358;

    // 0x140f2bb37: mov r8, rdx
    r8 = v7967;

    // 0x140f2bb41: mov rdi, r9
    rdi = v7983;

    // 0x140f2bb44: mov rcx, r9
    rcx = v7983;

    // 0x140f2bb47: shr rcx, 0x34
    rcx = t359;

    // 0x140f2bb4b: add r8d, ecx
    r8 = t360;

    // 0x140f2bb4e: shr rdi, 0x33
    rdi = t361;

    // 0x140f2bb58: sub r8d, edi
    r8 = t360;

    // 0x140f2bb71: lea r9d, [r15 + r13]
    r9 = t362;

    // 0x140f2bb75: mov ecx, r9d
    rcx = t362;

    // 0x140f2bb78: sub ecx, r10d
    rcx = t362;

    // 0x140f2bb7b: add ecx, ebx
    rcx = t363;

    // 0x140f2bb7d: mov edi, ecx
    rdi = t363;

    // 0x140f2bb84: and edi, edx
    rdi = t364;

    // 0x140f2bb86: mov r10d, edi
    r10 = t364;

    // 0x140f2bb8f: shl rcx, 0x1a
    rcx = t365;

    // 0x140f2bb93: add r9d, ebx
    r9 = t366;

    // 0x140f2bb96: mov r11, rbx
    r11 = v8140;

    // 0x140f2bba0: and r9d, edx
    r9 = t367;

    // 0x140f2bba8: seta dil
    rdi = t368;

    // 0x140f2bbac: lea edx, [rbx + r13]
    rdx = t369;

    // 0x140f2bbb8: sete bl
    rbx = t370;

    // 0x140f2bbbb: and ebx, r11d
    rbx = t371;

    // 0x140f2bbbe: or ebx, edi
    rbx = t372;

    // 0x140f2bbc0: add ebx, r8d
    rbx = t373;

    // 0x140f2bbdb: mov rax, rbx
    rax = v8415;

    // 0x140f2bbde: sub eax, edi
    rax = t373;

    // 0x140f2bbe7: lea rdx, [r12 + rcx]
    rdx = t374;

    // 0x140f2bbeb: shl rax, 0x34
    rax = t375;

    // 0x140f2bbf9: and rdx, rcx
    rdx = t376;

    // 0x140f2bbfc: or rdx, rax
    rdx = t377;

    // 0x140f2bbff: mov rax, qword ptr [rbp - 0x68]
    rax = v2792;

    // 0x140f2bc03: sub rax, rdx
    rax = t378;

    // 0x140f2bc06: mov rsi, rdx
    rsi = v8509;

    // 0x140f2bc10: mov r13, qword ptr [rbp - 0x18]
    r13 = v7773;

    // 0x140f2bc14: mov rbx, qword ptr [rbp - 8]
    rbx = v7086;

    // 0x140f2bc18: or r13, rbx
    r13 = v8539;

    // 0x140f2bc1b: mov r11, qword ptr [rbp - 0x10]
    r11 = v7501;

    // 0x140f2bc1f: or r13, r11
    r13 = v8543;

    // 0x140f2bc22: imul r13, rax
    r13 = t379;

    // 0x140f2bc26: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5752;

    // 0x140f2bc2d: mov rax, r8
    rax = v8563;

    // 0x140f2bc30: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5683;

    // 0x140f2bc34: or rax, rdi
    rax = v8567;

    // 0x140f2bc37: lea rcx, [r8 + rdi]
    rcx = v8567;

    // 0x140f2bc3b: mov rdx, rcx
    rdx = v8576;

    // 0x140f2bc41: add r13, rsi
    r13 = t380;

    // 0x140f2bc48: mov rax, rdi
    rax = v8567;

    // 0x140f2bc55: and rax, r9
    rax = t381;

    // 0x140f2bc58: and rdx, r9
    rdx = t382;

    // 0x140f2bc5f: mov rsi, rdi
    rsi = v8567;

    // 0x140f2bc62: mov r10, rdi
    r10 = v8567;

    // 0x140f2bc65: shr rsi, 0x26
    rsi = t383;

    // 0x140f2bc6c: or edi, esi
    rdi = t384;

    // 0x140f2bc71: adc r8d, esi
    r8 = t385;

    // 0x140f2bc7a: sbb r8d, edi
    r8 = t386;

    // 0x140f2bc7d: shl r8, 0x26
    r8 = t387;

    // 0x140f2bc81: or r8, rcx
    r8 = v8694;

    // 0x140f2bc84: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v2824;

    // 0x140f2bc8b: or rsi, qword ptr [rbp - 0xf0]
    rsi = v8708;

    // 0x140f2bc9c: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5412;

    // 0x140f2bca7: mov r9, qword ptr [rbp - 0x28]
    r9 = v6702;

    // 0x140f2bcab: mov rcx, r9
    rcx = v8725;

    // 0x140f2bcae: imul rcx, rdi
    rcx = v8719;

    // 0x140f2bce2: mov r14, qword ptr [rbp - 0x40]
    r14 = v6869;

    // 0x140f2bce6: or r14, qword ptr [rbp - 0xd0]
    r14 = t388;

    // 0x140f2bced: mov r15, r14
    r15 = v8769;

    // 0x140f2bcf0: or r15, qword ptr [rbp - 0x30]
    r15 = t389;

    // 0x140f2bcf4: mov rax, r15
    rax = v8778;

    // 0x140f2bcf7: or rax, rbx
    rax = v8785;

    // 0x140f2bcfa: or rax, r11
    rax = v8787;

    // 0x140f2bcfd: imul rax, rdi
    rax = t390;

    // 0x140f2bd01: add rax, rdx
    rax = t391;

    // 0x140f2bd08: sub r10, r8
    r10 = t392;

    // 0x140f2bd0b: mov rax, rsi
    rax = v8710;

    // 0x140f2bd0e: or rax, r11
    rax = v8832;

    // 0x140f2bd11: imul r10, rax
    r10 = v8824;

    // 0x140f2bd15: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5698;

    // 0x140f2bd19: sub rcx, r8
    rcx = t393;

    // 0x140f2bd1c: imul rcx, rax
    rcx = v8847;

    // 0x140f2bd20: add r10, r8
    r10 = t394;

    // 0x140f2bd27: add rcx, r8
    rcx = t395;

    // 0x140f2bd2e: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5724;

    // 0x140f2bd35: imul r9, r13
    r9 = v8897;

    // 0x140f2bd47: imul rdx, r13
    rdx = t396;

    // 0x140f2bd55: imul r12, r9
    r12 = t397;

    // 0x140f2bd59: add rdx, r12
    rdx = t398;

    // 0x140f2bd5c: imul rdx, r15
    rdx = t399;

    // 0x140f2bd6e: mov r8, qword ptr [rbp - 0x38]
    r8 = v3020;

    // 0x140f2bd76: mov r11, qword ptr [rbp - 0x170]
    r11 = v5206;

    // 0x140f2bd7d: or r15, r11
    r15 = v8778;

    // 0x140f2bd8e: mov rcx, r15
    rcx = v8948;

    // 0x140f2bd95: add rcx, rdi
    rcx = v8935;

    // 0x140f2bdad: movzx edi, byte ptr [rbp - 0x188]
    rdi = t400;

    // 0x140f2bdb4: or rdi, rsi
    rdi = v8982;

    // 0x140f2bdbf: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3504;

    // 0x140f2bdca: add rax, rsi
    rax = v8993;

    // 0x140f2bdcd: add rax, r15
    rax = v8968;

    // 0x140f2bdd0: add rax, rdi
    rax = v8984;

    // 0x140f2bdd7: add r8, r15
    r8 = v8968;

    // 0x140f2bdda: mov rdi, qword ptr [rbp - 8]
    rdi = v7086;

    // 0x140f2bde2: add rcx, rax
    rcx = v9044;

    // 0x140f2bde5: sub r8, rax
    r8 = v9034;

    // 0x140f2bde8: mov r10, qword ptr [rbp - 0x10]
    r10 = v7501;

    // 0x140f2bdf0: add r8, rcx
    r8 = v9048;

    // 0x140f2bdf7: mov rax, r11
    rax = v8939;

    // 0x140f2bdfa: or rax, rdi
    rax = v9042;

    // 0x140f2bdfd: or rax, qword ptr [rbp - 0x30]
    rax = v5065;

    // 0x140f2be01: or rax, r14
    rax = t401;

    // 0x140f2be04: or rax, r10
    rax = v9105;

    // 0x140f2be07: mov r11, r10
    r11 = v9064;

    // 0x140f2be0a: mov rcx, rax
    rcx = v9112;

    // 0x140f2be17: imul rax, rcx
    rax = t402;

    // 0x140f2be25: add r15, rax
    r15 = t403;

    // 0x140f2be28: imul r15, qword ptr [rbp - 0x108]
    r15 = t404;

    // 0x140f2be3a: imul r10, r9
    r10 = t405;

    // 0x140f2be48: imul rax, r13
    rax = t406;

    // 0x140f2be4c: add r10, rax
    r10 = t407;

    // 0x140f2be4f: imul rbx, r13
    rbx = t408;

    // 0x140f2be53: mov rax, qword ptr [rbp - 0x1b8]
    rax = v2988;

    // 0x140f2be5a: add rax, rbx
    rax = t409;

    // 0x140f2be5d: add rax, r12
    rax = t410;

    // 0x140f2be60: add rbx, r12
    rbx = t411;

    // 0x140f2be63: add r10, rdx
    r10 = t412;

    // 0x140f2be66: sub rax, rdx
    rax = t413;

    // 0x140f2be69: sub rbx, rdx
    rbx = t414;

    // 0x140f2be70: add r10, rax
    r10 = v9193;

    // 0x140f2be73: sub rbx, rax
    rbx = v9209;

    // 0x140f2be76: mov rax, qword ptr [rbp - 0x198]
    rax = v4145;

    // 0x140f2be7d: or rax, qword ptr [rbp - 0x1a0]
    rax = t415;

    // 0x140f2be84: mov rdi, qword ptr [rbp - 0x190]
    rdi = v4217;

    // 0x140f2be8b: lea rcx, [rdi + rax]
    rcx = t416;

    // 0x140f2be8f: or rax, rdi
    rax = t417;

    // 0x140f2be92: mov rsi, rcx
    rsi = v9248;

    // 0x140f2be95: sub rsi, rax
    rsi = t418;

    // 0x140f2be98: mov r14, qword ptr [rbp - 0x70]
    r14 = v2867;

    // 0x140f2be9c: mov r12, r14
    r12 = v9267;

    // 0x140f2beb1: seta dl
    rdx = t419;

    // 0x140f2beb7: sbb edx, 0
    rdx = t420;

    // 0x140f2beba: shl rdx, 0x26
    rdx = t421;

    // 0x140f2bebe: and rsi, r13
    rsi = t422;

    // 0x140f2bec1: or rsi, rdx
    rsi = t423;

    // 0x140f2bece: mov rdi, rsi
    rdi = v9328;

    // 0x140f2bed1: xor rdi, r8
    rdi = t424;

    // 0x140f2bed4: imul rdi, r8
    rdi = t425;

    // 0x140f2bed8: mov rcx, rdi
    rcx = v9346;

    // 0x140f2bedb: shr rcx, 0x3c
    rcx = t426;

    // 0x140f2bedf: mov rdx, rdi
    rdx = v9346;

    // 0x140f2bee2: shr rdx, 0x20
    rdx = t427;

    // 0x140f2bee6: shr rdx, cl
    rdx = t428;

    // 0x140f2bef3: xor rsi, r9
    rsi = t429;

    // 0x140f2bef6: imul rsi, r9
    rsi = t430;

    // 0x140f2befa: mov rcx, rsi
    rcx = v9384;

    // 0x140f2befd: shr rcx, 0x3c
    rcx = t431;

    // 0x140f2bf01: mov rax, rsi
    rax = v9384;

    // 0x140f2bf04: shr rax, 0x20
    rax = t432;

    // 0x140f2bf08: shr rax, cl
    rax = t433;

    // 0x140f2bf0b: xor rdx, rdi
    rdx = t434;

    // 0x140f2bf0e: imul rdx, r8
    rdx = t435;

    // 0x140f2bf12: xor rax, rsi
    rax = t436;

    // 0x140f2bf15: imul rax, r9
    rax = t437;

    // 0x140f2bf19: xor rax, rdx
    rax = t438;

    // 0x140f2bf26: xor rcx, rax
    rcx = t439;

    // 0x140f2bf33: add rax, rcx
    rax = t440;

    // 0x140f2bf36: lea rcx, [rax + r14]
    rcx = t441;

    // 0x140f2bf3a: and r13, rcx
    r13 = t442;

    // 0x140f2bf47: and rdx, rcx
    rdx = t443;

    // 0x140f2bf4a: add rdx, qword ptr [rbp - 0x148]
    rdx = t444;

    // 0x140f2bf51: mov rcx, r14
    rcx = v9267;

    // 0x140f2bf58: shr rax, 0x26
    rax = t445;

    // 0x140f2bf5f: adc eax, ecx
    rax = t446;

    // 0x140f2bf61: shl rax, 0x26
    rax = t447;

    // 0x140f2bf65: or rax, rdx
    rax = t448;

    // 0x140f2bf72: imul r12, rax
    r12 = t449;

    // 0x140f2bf76: add r12, rbx
    r12 = t450;

    // 0x140f2bf7d: mov rbx, r11
    rbx = v9119;

    // 0x140f2bf80: add r12, r10
    r12 = v9221;

    // 0x140f2bf90: imul rax, qword ptr [rbp - 0x60]
    rax = t451;

    // 0x140f2bf95: mov rcx, rax
    rcx = v9571;

    // 0x140f2bf98: mov r13, qword ptr [rbp - 0x58]
    r13 = v6185;

    // 0x140f2bfa6: imul r13, rax
    r13 = t452;

    // 0x140f2bfaa: add r13, rcx
    r13 = t453;

    // 0x140f2bfad: mov r11, qword ptr [rbp - 0x158]
    r11 = v6227;

    // 0x140f2bfb4: mov rax, qword ptr [rbp - 0x128]
    rax = v8509;

    // 0x140f2bfbb: add r11, rax
    r11 = t454;

    // 0x140f2bfc8: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2794;

    // 0x140f2bfd2: sub rcx, rax
    rcx = t455;

    // 0x140f2bfdf: add rax, rcx
    rax = t456;

    // 0x140f2bffc: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t457;

    // 0x140f2c004: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8022;

    // 0x140f2c00b: lea esi, [rcx + rdx]
    rsi = t458;

    // 0x140f2c00e: sub esi, dword ptr [rbp - 0xb8]
    rsi = t458;

    // 0x140f2c01a: and esi, r10d
    rsi = t459;

    // 0x140f2c01d: mov r8, rcx
    r8 = v9653;

    // 0x140f2c020: shr r8, 0x1a
    r8 = t460;

    // 0x140f2c02c: seta dl
    rdx = t461;

    // 0x140f2c02f: mov r9, qword ptr [rbp - 0x98]
    r9 = v8089;

    // 0x140f2c036: sub r9d, dword ptr [rbp - 0x88]
    r9 = t462;

    // 0x140f2c03d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8098;

    // 0x140f2c044: add edi, dword ptr [rbp - 0x140]
    rdi = t463;

    // 0x140f2c04a: add edi, r8d
    rdi = t464;

    // 0x140f2c04d: add edi, edx
    rdi = t465;

    // 0x140f2c04f: add edi, r9d
    rdi = t466;

    // 0x140f2c052: and r10d, edi
    r10 = t467;

    // 0x140f2c055: shl rdi, 0x1a
    rdi = t468;

    // 0x140f2c059: or rsi, rdi
    rsi = t469;

    // 0x140f2c05c: shr rcx, 0x34
    rcx = t470;

    // 0x140f2c069: seta dil
    rdi = t471;

    // 0x140f2c06d: add r8d, edx
    r8 = t472;

    // 0x140f2c07a: sete r9b
    r9 = t473;

    // 0x140f2c07e: and r9d, edx
    r9 = t474;

    // 0x140f2c081: or r9d, edi
    r9 = t475;

    // 0x140f2c084: add r9d, ecx
    r9 = t476;

    // 0x140f2c087: add r9d, dword ptr [rbp - 0x138]
    r9 = t477;

    // 0x140f2c098: and rsi, rcx
    rsi = t478;

    // 0x140f2c09b: shl r9, 0x34
    r9 = t479;

    // 0x140f2c09f: or rsi, r9
    rsi = t480;

    // 0x140f2c0ac: mov r8, rsi
    r8 = v9876;

    // 0x140f2c0af: xor r8, rdx
    r8 = t481;

    // 0x140f2c0b2: imul r8, rdx
    r8 = t482;

    // 0x140f2c0b6: mov rcx, r8
    rcx = v9894;

    // 0x140f2c0b9: shr rcx, 0x3c
    rcx = t483;

    // 0x140f2c0bd: mov rdi, r8
    rdi = v9894;

    // 0x140f2c0c0: shr rdi, 0x20
    rdi = t484;

    // 0x140f2c0c4: shr rdi, cl
    rdi = t485;

    // 0x140f2c0c7: xor rdi, r8
    rdi = t486;

    // 0x140f2c0ca: imul rdi, rdx
    rdi = t487;

    // 0x140f2c0d8: mov r9, rsi
    r9 = v9876;

    // 0x140f2c0db: xor r9, r8
    r9 = t488;

    // 0x140f2c0de: imul r9, r8
    r9 = t489;

    // 0x140f2c0e2: mov rcx, r9
    rcx = v9945;

    // 0x140f2c0e5: shr rcx, 0x3c
    rcx = t490;

    // 0x140f2c0e9: mov rdx, r9
    rdx = v9945;

    // 0x140f2c0ec: shr rdx, 0x20
    rdx = t491;

    // 0x140f2c0f0: shr rdx, cl
    rdx = t492;

    // 0x140f2c0f3: xor rdx, r9
    rdx = t493;

    // 0x140f2c0f6: imul rdx, r8
    rdx = t494;

    // 0x140f2c0fa: xor rdi, rdx
    rdi = t495;

    // 0x140f2c107: mov r9, rsi
    r9 = v9876;

    // 0x140f2c10a: xor r9, r8
    r9 = t496;

    // 0x140f2c10d: imul r9, r8
    r9 = t497;

    // 0x140f2c111: mov rcx, r9
    rcx = v10003;

    // 0x140f2c114: shr rcx, 0x3c
    rcx = t498;

    // 0x140f2c118: mov r10, r9
    r10 = v10003;

    // 0x140f2c11b: shr r10, 0x20
    r10 = t499;

    // 0x140f2c11f: shr r10, cl
    r10 = t500;

    // 0x140f2c12c: xor rcx, rdi
    rcx = t501;

    // 0x140f2c12f: xor r10, r9
    r10 = t502;

    // 0x140f2c132: imul r10, r8
    r10 = t503;

    // 0x140f2c136: xor r10, rdx
    r10 = t504;

    // 0x140f2c143: xor r8, r10
    r8 = t505;

    // 0x140f2c148: or r8, rcx
    r8 = t506;

    // 0x140f2c14b: sete dil
    rdi = t507;

    // 0x140f2c159: xor rsi, r8
    rsi = t508;

    // 0x140f2c15c: imul rsi, r8
    rsi = t509;

    // 0x140f2c160: mov rcx, rsi
    rcx = v10093;

    // 0x140f2c163: shr rcx, 0x3c
    rcx = t510;

    // 0x140f2c167: mov r9, rsi
    r9 = v10093;

    // 0x140f2c16a: shr r9, 0x20
    r9 = t511;

    // 0x140f2c16e: shr r9, cl
    r9 = t512;

    // 0x140f2c171: xor r9, rsi
    r9 = t513;

    // 0x140f2c174: imul r9, r8
    r9 = t514;

    // 0x140f2c178: xor r9, rdx
    r9 = t515;

    // 0x140f2c18a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2673;

    // 0x140f2c191: mov r10, qword ptr [rbp - 0xc8]
    r10 = v7503;

    // 0x140f2c19b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7708;

    // 0x140f2c1a3: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7871;

    // 0x140f2c1ae: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8588;

    // 0x140f2c1b6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8859;

    // 0x140f2c1be: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8805;

    // 0x140f2c1c9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8878;

    // 0x140f2c1d4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9070;

    // 0x140f2c1ed: mov r12, rdx
    r12 = v10157;

    // 0x140f2c1f0: sete cl
    rcx = t516;

    // 0x140f2c1f3: and ecx, edi
    rcx = t517;

    // 0x140f2c1f5: imul rcx, rax
    rcx = t518;

    // 0x140f2c1f9: add rcx, r11
    rcx = t519;

    // 0x140f2c1fc: mov rax, qword ptr [rbp - 0x60]
    rax = v5737;

    // 0x140f2c20a: imul rax, rdx
    rax = t520;

    // 0x140f2c20e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6836;

    // 0x140f2c215: imul rcx, rdi
    rcx = v10301;

    // 0x140f2c219: mov rdx, qword ptr [rbp - 0x178]
    rdx = v6212;

    // 0x140f2c220: sub rdx, rcx
    rdx = t521;

    // 0x140f2c223: add rdx, rax
    rdx = t522;

    // 0x140f2c226: mov rax, rdx
    rax = v10333;

    // 0x140f2c229: mov rsi, rdx
    rsi = v10333;

    // 0x140f2c22c: mov r11, qword ptr [rbp - 0x40]
    r11 = v6869;

    // 0x140f2c230: imul rax, r11
    rax = t523;

    // 0x140f2c234: mov rdx, qword ptr [rbp - 0x180]
    rdx = v6246;

    // 0x140f2c23b: sub rdx, rax
    rdx = t524;

    // 0x140f2c23e: sub rdx, rcx
    rdx = t525;

    // 0x140f2c241: add rcx, r13
    rcx = t526;

    // 0x140f2c244: sub rsi, rax
    rsi = t527;

    // 0x140f2c247: add rcx, rax
    rcx = t528;

    // 0x140f2c24a: mov rax, rdx
    rax = v10361;

    // 0x140f2c24d: mov r14, qword ptr [rbp - 8]
    r14 = v7086;

    // 0x140f2c255: sub rsi, rax
    rsi = v10377;

    // 0x140f2c258: add rcx, rax
    rcx = v10385;

    // 0x140f2c25f: add rcx, rsi
    rcx = v10409;

    // 0x140f2c274: sub rax, qword ptr [rbp - 0x100]
    rax = t529;

    // 0x140f2c27b: mov r8, qword ptr [rbp - 0x28]
    r8 = v6702;

    // 0x140f2c27f: imul rax, r8
    rax = v10442;

    // 0x140f2c283: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6733;

    // 0x140f2c28a: sub rdx, rax
    rdx = t530;

    // 0x140f2c28d: mov rcx, rdx
    rcx = v10458;

    // 0x140f2c290: mov r9, rdx
    r9 = v10458;

    // 0x140f2c293: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5657;

    // 0x140f2c29a: sub rcx, rsi
    rcx = t531;

    // 0x140f2c2a7: add rdx, rcx
    rdx = t532;

    // 0x140f2c2aa: imul rdx, r11
    rdx = t533;

    // 0x140f2c2ae: sub r9, rdx
    r9 = t534;

    // 0x140f2c2bb: add rcx, r9
    rcx = t535;

    // 0x140f2c2be: add rcx, qword ptr [rbp - 0x80]
    rcx = t536;

    // 0x140f2c2c2: add rax, qword ptr [rbp - 0x78]
    rax = t537;

    // 0x140f2c2c6: add rax, rdx
    rax = t538;

    // 0x140f2c2d3: add rdx, rax
    rdx = t539;

    // 0x140f2c2da: add rdx, rcx
    rdx = v10538;

    // 0x140f2c2f2: add rax, qword ptr [rbp - 0x160]
    rax = t540;

    // 0x140f2c30b: imul rax, r8
    rax = v10598;

    // 0x140f2c319: imul r8, rcx
    r8 = v10604;

    // 0x140f2c32b: imul rdx, qword ptr [rbp - 0x30]
    rdx = t541;

    // 0x140f2c330: sub r8, rdx
    r8 = t542;

    // 0x140f2c33d: add rsi, r8
    rsi = t543;

    // 0x140f2c340: imul rsi, rdi
    rsi = v10628;

    // 0x140f2c344: sub r8, rsi
    r8 = t544;

    // 0x140f2c351: add rdi, r8
    rdi = t545;

    // 0x140f2c354: imul rdi, r11
    rdi = t546;

    // 0x140f2c358: sub r8, rdi
    r8 = t547;

    // 0x140f2c35b: add rcx, r8
    rcx = t548;

    // 0x140f2c362: sub r8, rcx
    r8 = v10662;

    // 0x140f2c36d: add rax, rdx
    rax = t549;

    // 0x140f2c370: add rax, rsi
    rax = t550;

    // 0x140f2c373: add rax, rdi
    rax = t551;

    // 0x140f2c376: add rax, rcx
    rax = v10718;

    // 0x140f2c379: add rax, r8
    rax = v10726;

    // 0x140f2c37c: add rax, r10
    rax = t552;

    // 0x140f2c389: add rcx, rax
    rcx = t553;

    // 0x140f2c393: pop rbp
    rbp = v2057;

    // 0x1403c71e0: mov rsp, r12
    rsp = v10285;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10172;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10185;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10198;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10211;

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
    r9 = v10237;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10250;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9139;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9554;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10421;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c71f0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t554;
    *(uint8_t*)0x7fff001fee4e = t555;
    *(uint8_t*)0x7fff001fee4d = t556;
    *(uint8_t*)0x7fff001fee4c = t557;
    *(uint8_t*)0x7fff001fee4b = t558;
    *(uint8_t*)0x7fff001fee4a = t559;
    *(uint8_t*)0x7fff001fee49 = t560;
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
    *(uint8_t*)0x7fff001fee77 = t561;
    *(uint8_t*)0x7fff001fee76 = t562;
    *(uint8_t*)0x7fff001fee75 = t563;
    *(uint8_t*)0x7fff001fee74 = t564;
    *(uint8_t*)0x7fff001fee73 = t565;
    *(uint8_t*)0x7fff001fee72 = t566;
    *(uint8_t*)0x7fff001fee71 = t567;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t568;
    *(uint8_t*)0x7fff001fee96 = t569;
    *(uint8_t*)0x7fff001fee95 = t570;
    *(uint8_t*)0x7fff001fee94 = t571;
    *(uint8_t*)0x7fff001fee93 = t572;
    *(uint8_t*)0x7fff001fee92 = t573;
    *(uint8_t*)0x7fff001fee91 = t574;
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
    *(uint8_t*)0x7fff001feecf = t575;
    *(uint8_t*)0x7fff001feece = t576;
    *(uint8_t*)0x7fff001feecd = t577;
    *(uint8_t*)0x7fff001feecc = t578;
    *(uint8_t*)0x7fff001feecb = t579;
    *(uint8_t*)0x7fff001feeca = t580;
    *(uint8_t*)0x7fff001feec9 = t581;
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
    *(uint8_t*)0x7fff001fee27 = t582;
    *(uint8_t*)0x7fff001fee26 = t583;
    *(uint8_t*)0x7fff001fee25 = t584;
    *(uint8_t*)0x7fff001fee24 = t585;
    *(uint8_t*)0x7fff001fee23 = t586;
    *(uint8_t*)0x7fff001fee22 = t587;
    *(uint8_t*)0x7fff001fee21 = t588;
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
    *(uint8_t*)0x7fff001fef2f = t589;
    *(uint8_t*)0x7fff001fef2e = t590;
    *(uint8_t*)0x7fff001fef2d = t591;
    *(uint8_t*)0x7fff001fef2c = t592;
    *(uint8_t*)0x7fff001fef2b = t593;
    *(uint8_t*)0x7fff001fef2a = t594;
    *(uint8_t*)0x7fff001fef29 = t595;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t596;
    *(uint8_t*)0x7fff001fef3e = t597;
    *(uint8_t*)0x7fff001fef3d = t598;
    *(uint8_t*)0x7fff001fef3c = t599;
    *(uint8_t*)0x7fff001fef3b = t600;
    *(uint8_t*)0x7fff001fef3a = t601;
    *(uint8_t*)0x7fff001fef39 = t602;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t603;
    *(uint8_t*)0x7fff001fef46 = t604;
    *(uint8_t*)0x7fff001fef45 = t605;
    *(uint8_t*)0x7fff001fef44 = t606;
    *(uint8_t*)0x7fff001fef43 = t607;
    *(uint8_t*)0x7fff001fef42 = t608;
    *(uint8_t*)0x7fff001fef41 = t609;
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
    *(uint8_t*)0x7fff001fef67 = t610;
    *(uint8_t*)0x7fff001fef66 = t611;
    *(uint8_t*)0x7fff001fef65 = t612;
    *(uint8_t*)0x7fff001fef64 = t613;
    *(uint8_t*)0x7fff001fef63 = t614;
    *(uint8_t*)0x7fff001fef62 = t615;
    *(uint8_t*)0x7fff001fef61 = t616;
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
    *(uint8_t*)0x7fff001fef97 = t617;
    *(uint8_t*)0x7fff001fef96 = t618;
    *(uint8_t*)0x7fff001fef95 = t619;
    *(uint8_t*)0x7fff001fef94 = t620;
    *(uint8_t*)0x7fff001fef93 = t621;
    *(uint8_t*)0x7fff001fef92 = t622;
    *(uint8_t*)0x7fff001fef91 = t623;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t624;
    *(uint8_t*)0x7fff001fef9e = t625;
    *(uint8_t*)0x7fff001fef9d = t626;
    *(uint8_t*)0x7fff001fef9c = t627;
    *(uint8_t*)0x7fff001fef9b = t628;
    *(uint8_t*)0x7fff001fef9a = t629;
    *(uint8_t*)0x7fff001fef99 = t630;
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
    *(uint8_t*)0x7fff001fefb7 = t631;
    *(uint8_t*)0x7fff001fefb6 = t632;
    *(uint8_t*)0x7fff001fefb5 = t633;
    *(uint8_t*)0x7fff001fefb4 = t634;
    *(uint8_t*)0x7fff001fefb3 = t635;
    *(uint8_t*)0x7fff001fefb2 = t636;
    *(uint8_t*)0x7fff001fefb1 = t637;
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

    // 0x14049b91b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416d4836: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416d4847: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f2a9fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t610;
    *(uint8_t*)0x7fff001fee36 = t611;
    *(uint8_t*)0x7fff001fee35 = t612;
    *(uint8_t*)0x7fff001fee34 = t613;
    *(uint8_t*)0x7fff001fee33 = t614;
    *(uint8_t*)0x7fff001fee32 = t615;
    *(uint8_t*)0x7fff001fee31 = t616;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f2aa14: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xbf;
    *(uint8_t*)0x7fff001feda6 = 0x5d;
    *(uint8_t*)0x7fff001feda5 = 0x5e;
    *(uint8_t*)0x7fff001feda4 = 0x87;
    *(uint8_t*)0x7fff001feda3 = 0x91;
    *(uint8_t*)0x7fff001feda2 = 0xa1;
    *(uint8_t*)0x7fff001feda1 = 0x44;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x140f2aa27: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf874adabb640a1b3;

    // 0x140f2aa2d: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v2824;

    // 0x140f2aa40: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf874adabb640a1b4;

    // 0x140f2aa46: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x140f2aa5f: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2871;

    // 0x140f2aa6d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x140f2aa71: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2867;

    // 0x140f2aa85: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2931;

    // 0x140f2aac3: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x90;
    *(uint8_t*)0x7fff001fec7e = 0xda;
    *(uint8_t*)0x7fff001fec7d = 0xbb;
    *(uint8_t*)0x7fff001fec7c = 0x1d;
    *(uint8_t*)0x7fff001fec7b = 0x44;
    *(uint8_t*)0x7fff001fec7a = 0x8b;
    *(uint8_t*)0x7fff001fec79 = 0x89;
    *(uint64_t*)0x7fff001fec78 = v2988;

    // 0x140f2aae1: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140f2aaf8: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3046;

    // 0x140f2ab02: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3020;

    // 0x140f2ab22: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3114;

    // 0x140f2ab29: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140f2ab49: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t638;
    *(uint8_t*)0x7fff001fedae = t639;
    *(uint8_t*)0x7fff001fedad = t640;
    *(uint8_t*)0x7fff001fedac = t641;
    *(uint8_t*)0x7fff001fedab = t642;
    *(uint8_t*)0x7fff001fedaa = t643;
    *(uint8_t*)0x7fff001feda9 = t644;
    *(uint64_t*)0x7fff001feda8 = v3176;

    // 0x140f2ab67: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t645;
    *(uint8_t*)0x7fff001fedd6 = t646;
    *(uint8_t*)0x7fff001fedd5 = t647;
    *(uint8_t*)0x7fff001fedd4 = t648;
    *(uint8_t*)0x7fff001fedd3 = t649;
    *(uint8_t*)0x7fff001fedd2 = t650;
    *(uint8_t*)0x7fff001fedd1 = t651;
    *(uint64_t*)0x7fff001fedd0 = v3204;

    // 0x140f2ab83: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3252;

    // 0x140f2abad: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3293;

    // 0x140f2abb8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t652;
    *(uint8_t*)0x7fff001fedde = t653;
    *(uint8_t*)0x7fff001feddd = t654;
    *(uint8_t*)0x7fff001feddc = t655;
    *(uint8_t*)0x7fff001feddb = t656;
    *(uint8_t*)0x7fff001fedda = t657;
    *(uint8_t*)0x7fff001fedd9 = t658;
    *(uint64_t*)0x7fff001fedd8 = v3313;

    // 0x140f2abc7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3340;

    // 0x140f2abf5: cmp qword ptr [rbp - 0x48], r12
    *(bytes<0>*)<sym> = v3046;

    // 0x140f2ac17: cmp r10, r12
    *(bytes<0>*)<sym> = v3282;

    // 0x140f2ac20: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3504;

    // 0x140f2ac38: cmp rax, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t659;

    // 0x140f2ac3c: adc edi, r9d
    *(bytes<0>*)<sym> = t660;

    // 0x140f2ad49: cmp rax, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v3847;

    // 0x140f2ad4d: adc r15d, r9d
    *(bytes<0>*)<sym> = t661;

    // 0x140f2ae31: cmp r10, rcx
    *(bytes<0>*)<sym> = t662;

    // 0x140f2ae3c: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4145;

    // 0x140f2ae4c: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4172;

    // 0x140f2ae56: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4185;

    // 0x140f2ae65: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4217;

    // 0x140f2ae6c: mov eax, esi
    *(bytes<0>*)<sym> = t663;

    // 0x140f2ae70: add ecx, esi
    *(bytes<0>*)<sym> = t664;

    // 0x140f2ae76: cmp sil, cl
    *(bytes<0>*)<sym> = t665;

    // 0x140f2ae7f: cmp cl, dl
    *(bytes<0>*)<sym> = t666;

    // 0x140f2ae81: mov ecx, eax
    *(bytes<0>*)<sym> = t667;

    // 0x140f2ae86: lea esi, [rcx*8]
    *(bytes<0>*)<sym> = t668;

    // 0x140f2ae90: cmp cl, al
    *(bytes<0>*)<sym> = t669;

    // 0x140f2ae9f: movzx eax, sil
    *(bytes<0>*)<sym> = t670;
    *(bytes<0>*)<sym> = t671;

    // 0x140f2af1e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t672;
    *(uint8_t*)0x7fff001fed6e = t673;
    *(uint8_t*)0x7fff001fed6d = t674;
    *(uint8_t*)0x7fff001fed6c = t675;
    *(uint8_t*)0x7fff001fed6b = t676;
    *(uint8_t*)0x7fff001fed6a = t677;
    *(uint8_t*)0x7fff001fed69 = t678;
    *(uint64_t*)0x7fff001fed68 = v4396;

    // 0x140f2af44: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t679;
    *(uint8_t*)0x7fff001fedb6 = t680;
    *(uint8_t*)0x7fff001fedb5 = t681;
    *(uint8_t*)0x7fff001fedb4 = t682;
    *(uint8_t*)0x7fff001fedb3 = t683;
    *(uint8_t*)0x7fff001fedb2 = t684;
    *(uint8_t*)0x7fff001fedb1 = t685;
    *(uint64_t*)0x7fff001fedb0 = v4452;

    // 0x140f2af99: cmp r8, rcx
    *(bytes<0>*)<sym> = t686;

    // 0x140f2afa6: and r14d, eax
    *(bytes<0>*)<sym> = t687;

    // 0x140f2aff1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3ac5a910dabb58ea;

    // 0x140f2b006: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3ac5a910dabb58e9;

    // 0x140f2b00f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4740;

    // 0x140f2b08f: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t688;
    *(uint8_t*)0x7fff001fee2e = t689;
    *(uint8_t*)0x7fff001fee2d = t690;
    *(uint8_t*)0x7fff001fee2c = t691;
    *(uint8_t*)0x7fff001fee2b = t692;
    *(uint8_t*)0x7fff001fee2a = t693;
    *(uint8_t*)0x7fff001fee29 = t694;
    *(uint64_t*)0x7fff001fee28 = v4763;

    // 0x140f2b107: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4721;

    // 0x140f2b118: cmp r9, rcx
    *(bytes<0>*)<sym> = t695;

    // 0x140f2b123: movzx eax, al
    *(bytes<0>*)<sym> = t696;
    *(bytes<0>*)<sym> = t697;

    // 0x140f2b126: and ecx, eax
    *(bytes<0>*)<sym> = t698;

    // 0x140f2b12b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t699;
    *(uint8_t*)0x7fff001fee06 = t700;
    *(uint8_t*)0x7fff001fee05 = t701;
    *(uint8_t*)0x7fff001fee04 = t702;
    *(uint8_t*)0x7fff001fee03 = t703;
    *(uint8_t*)0x7fff001fee02 = t704;
    *(uint8_t*)0x7fff001fee01 = t705;
    *(uint64_t*)0x7fff001fee00 = v5065;

    // 0x140f2b164: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t706;
    *(uint8_t*)0x7fff001fedbe = t707;
    *(uint8_t*)0x7fff001fedbd = t708;
    *(uint8_t*)0x7fff001fedbc = t709;
    *(uint8_t*)0x7fff001fedbb = t710;
    *(uint8_t*)0x7fff001fedba = t711;
    *(uint8_t*)0x7fff001fedb9 = t712;
    *(uint64_t*)0x7fff001fedb8 = v4641;

    // 0x140f2b193: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5188;

    // 0x140f2b19d: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5206;

    // 0x140f2b1a7: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t713;
    *(uint8_t*)0x7fff001fedde = t714;
    *(uint8_t*)0x7fff001feddd = t715;
    *(uint8_t*)0x7fff001feddc = t716;
    *(uint8_t*)0x7fff001feddb = t703;
    *(uint8_t*)0x7fff001fedda = t704;
    *(uint8_t*)0x7fff001fedd9 = t705;
    *(uint64_t*)0x7fff001fedd8 = v5224;

    // 0x140f2b1b6: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t717;
    *(uint8_t*)0x7fff001fed86 = t718;
    *(uint8_t*)0x7fff001fed85 = t719;
    *(uint8_t*)0x7fff001fed84 = t720;
    *(uint8_t*)0x7fff001fed83 = t721;
    *(uint8_t*)0x7fff001fed82 = t722;
    *(uint8_t*)0x7fff001fed81 = t723;
    *(uint64_t*)0x7fff001fed80 = v5244;

    // 0x140f2b1c1: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t724;
    *(uint8_t*)0x7fff001fed8e = t725;
    *(uint8_t*)0x7fff001fed8d = t726;
    *(uint8_t*)0x7fff001fed8c = t727;
    *(uint8_t*)0x7fff001fed8b = t728;
    *(uint8_t*)0x7fff001fed8a = t729;
    *(uint8_t*)0x7fff001fed89 = t730;
    *(uint64_t*)0x7fff001fed88 = v5257;

    // 0x140f2b1ea: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t731;
    *(uint8_t*)0x7fff001fed7e = t732;
    *(uint8_t*)0x7fff001fed7d = t733;
    *(uint8_t*)0x7fff001fed7c = t734;
    *(uint8_t*)0x7fff001fed7b = t735;
    *(uint8_t*)0x7fff001fed7a = t736;
    *(uint8_t*)0x7fff001fed79 = t737;
    *(uint64_t*)0x7fff001fed78 = v5289;

    // 0x140f2b1f4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t738;
    *(uint8_t*)0x7fff001fed76 = t739;
    *(uint8_t*)0x7fff001fed75 = t740;
    *(uint8_t*)0x7fff001fed74 = t741;
    *(uint8_t*)0x7fff001fed73 = t742;
    *(uint8_t*)0x7fff001fed72 = t743;
    *(uint8_t*)0x7fff001fed71 = t744;
    *(uint64_t*)0x7fff001fed70 = v5304;

    // 0x140f2b205: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t745;
    *(uint8_t*)0x7fff001fedee = t746;
    *(uint8_t*)0x7fff001feded = t747;
    *(uint8_t*)0x7fff001fedec = t748;
    *(uint8_t*)0x7fff001fedeb = t749;
    *(uint8_t*)0x7fff001fedea = t750;
    *(uint8_t*)0x7fff001fede9 = t751;
    *(uint64_t*)0x7fff001fede8 = v5325;

    // 0x140f2b21d: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x2971122c3020b6f;

    // 0x140f2b223: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5369;

    // 0x140f2b233: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x2971122c3020b70;

    // 0x140f2b253: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v5412;

    // 0x140f2b31a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x84;
    *(uint8_t*)0x7fff001fed26 = 0x64;
    *(uint8_t*)0x7fff001fed25 = 0xc;
    *(uint8_t*)0x7fff001fed24 = 0xdb;
    *(uint8_t*)0x7fff001fed23 = 0x1b;
    *(uint8_t*)0x7fff001fed22 = 0xe;
    *(uint8_t*)0x7fff001fed21 = 0x44;
    *(uint64_t*)0x7fff001fed20 = v5657;

    // 0x140f2b325: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t752;
    *(uint8_t*)0x7fff001fed96 = t753;
    *(uint8_t*)0x7fff001fed95 = t754;
    *(uint8_t*)0x7fff001fed94 = t755;
    *(uint8_t*)0x7fff001fed93 = t756;
    *(uint8_t*)0x7fff001fed92 = t757;
    *(uint8_t*)0x7fff001fed91 = t758;
    *(uint64_t*)0x7fff001fed90 = v5670;

    // 0x140f2b330: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t759;
    *(uint8_t*)0x7fff001fee16 = t760;
    *(uint8_t*)0x7fff001fee15 = t761;
    *(uint8_t*)0x7fff001fee14 = t762;
    *(uint8_t*)0x7fff001fee13 = t763;
    *(uint8_t*)0x7fff001fee12 = t764;
    *(uint8_t*)0x7fff001fee11 = t765;
    *(uint64_t*)0x7fff001fee10 = v5683;

    // 0x140f2b342: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t766;
    *(uint8_t*)0x7fff001fede6 = t767;
    *(uint8_t*)0x7fff001fede5 = t768;
    *(uint8_t*)0x7fff001fede4 = t769;
    *(uint8_t*)0x7fff001fede3 = t770;
    *(uint8_t*)0x7fff001fede2 = t771;
    *(uint8_t*)0x7fff001fede1 = t772;
    *(uint64_t*)0x7fff001fede0 = v5698;

    // 0x140f2b34d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t773;
    *(uint8_t*)0x7fff001fed2e = t774;
    *(uint8_t*)0x7fff001fed2d = t775;
    *(uint8_t*)0x7fff001fed2c = t776;
    *(uint8_t*)0x7fff001fed2b = t777;
    *(uint8_t*)0x7fff001fed2a = t778;
    *(uint8_t*)0x7fff001fed29 = t779;
    *(uint64_t*)0x7fff001fed28 = v5711;

    // 0x140f2b35b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t780;
    *(uint8_t*)0x7fff001fed3e = t781;
    *(uint8_t*)0x7fff001fed3d = t782;
    *(uint8_t*)0x7fff001fed3c = t783;
    *(uint8_t*)0x7fff001fed3b = t784;
    *(uint8_t*)0x7fff001fed3a = t785;
    *(uint8_t*)0x7fff001fed39 = t786;
    *(uint64_t*)0x7fff001fed38 = v5724;

    // 0x140f2b369: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t787;
    *(uint8_t*)0x7fff001fedd6 = t788;
    *(uint8_t*)0x7fff001fedd5 = t789;
    *(uint8_t*)0x7fff001fedd4 = t790;
    *(uint8_t*)0x7fff001fedd3 = t791;
    *(uint8_t*)0x7fff001fedd2 = t792;
    *(uint8_t*)0x7fff001fedd1 = t793;
    *(uint64_t*)0x7fff001fedd0 = v5737;

    // 0x140f2b379: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5752;

    // 0x140f2b388: mov qword ptr [rbx + r9], rdi
    *(uint8_t*)0x7fff001ff00f = t794;
    *(uint8_t*)0x7fff001ff00e = t795;
    *(uint8_t*)0x7fff001ff00d = t796;
    *(uint8_t*)0x7fff001ff00c = t797;
    *(uint8_t*)0x7fff001ff00b = t798;
    *(uint8_t*)0x7fff001ff00a = t799;
    *(uint8_t*)0x7fff001ff009 = t800;
    *(uint64_t*)0x7fff001ff008 = v5649;

    // 0x140f2b3d3: mov byte ptr [rsi + rax], cl
    *(uint8_t*)0x7fff001fed50 = 0x11;

    // 0x140f2b4f4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t801;
    *(uint8_t*)0x7fff001fedde = t802;
    *(uint8_t*)0x7fff001feddd = t803;
    *(uint8_t*)0x7fff001feddc = t804;
    *(uint8_t*)0x7fff001feddb = t805;
    *(uint8_t*)0x7fff001fedda = t806;
    *(uint8_t*)0x7fff001fedd9 = t807;
    *(uint64_t*)0x7fff001fedd8 = v6185;

    // 0x140f2b51b: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t808;
    *(uint8_t*)0x7fff001fecbe = t809;
    *(uint8_t*)0x7fff001fecbd = t810;
    *(uint8_t*)0x7fff001fecbc = t811;
    *(uint8_t*)0x7fff001fecbb = t812;
    *(uint8_t*)0x7fff001fecba = t813;
    *(uint8_t*)0x7fff001fecb9 = t814;
    *(uint64_t*)0x7fff001fecb8 = v6212;

    // 0x140f2b525: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t815;
    *(uint8_t*)0x7fff001fecde = t816;
    *(uint8_t*)0x7fff001fecdd = t817;
    *(uint8_t*)0x7fff001fecdc = t818;
    *(uint8_t*)0x7fff001fecdb = t819;
    *(uint8_t*)0x7fff001fecda = t820;
    *(uint8_t*)0x7fff001fecd9 = t821;
    *(uint64_t*)0x7fff001fecd8 = v6227;

    // 0x140f2b52f: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = t822;
    *(uint8_t*)0x7fff001fecb6 = t823;
    *(uint8_t*)0x7fff001fecb5 = t824;
    *(uint8_t*)0x7fff001fecb4 = t825;
    *(uint8_t*)0x7fff001fecb3 = t826;
    *(uint8_t*)0x7fff001fecb2 = t827;
    *(uint8_t*)0x7fff001fecb1 = t828;
    *(uint64_t*)0x7fff001fecb0 = v6246;

    // 0x140f2b579: cmp rsi, rcx
    *(bytes<0>*)<sym> = t829;

    // 0x140f2b584: and ecx, eax
    *(bytes<0>*)<sym> = t830;

    // 0x140f2b6be: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6702;

    // 0x140f2b6c2: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t831;
    *(uint8_t*)0x7fff001fed36 = t832;
    *(uint8_t*)0x7fff001fed35 = t833;
    *(uint8_t*)0x7fff001fed34 = t834;
    *(uint8_t*)0x7fff001fed33 = t835;
    *(uint8_t*)0x7fff001fed32 = t836;
    *(uint8_t*)0x7fff001fed31 = t837;
    *(uint64_t*)0x7fff001fed30 = v6367;

    // 0x140f2b6cf: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t838;
    *(uint8_t*)0x7fff001fecce = t839;
    *(uint8_t*)0x7fff001feccd = t840;
    *(uint8_t*)0x7fff001feccc = t841;
    *(uint8_t*)0x7fff001feccb = t842;
    *(uint8_t*)0x7fff001fecca = t843;
    *(uint8_t*)0x7fff001fecc9 = t844;
    *(uint64_t*)0x7fff001fecc8 = v6733;

    // 0x140f2b6f9: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t845;
    *(uint8_t*)0x7fff001fed9e = t846;
    *(uint8_t*)0x7fff001fed9d = t847;
    *(uint8_t*)0x7fff001fed9c = t848;
    *(uint8_t*)0x7fff001fed9b = t849;
    *(uint8_t*)0x7fff001fed9a = t850;
    *(uint8_t*)0x7fff001fed99 = t851;
    *(uint64_t*)0x7fff001fed98 = v6790;

    // 0x140f2b720: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6836;

    // 0x140f2b743: and eax, r8d
    *(bytes<0>*)<sym> = t852;

    // 0x140f2b749: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t853;
    *(uint8_t*)0x7fff001fedf6 = t854;
    *(uint8_t*)0x7fff001fedf5 = t855;
    *(uint8_t*)0x7fff001fedf4 = t856;
    *(uint8_t*)0x7fff001fedf3 = t857;
    *(uint8_t*)0x7fff001fedf2 = t858;
    *(uint8_t*)0x7fff001fedf1 = t859;
    *(uint64_t*)0x7fff001fedf0 = v6869;

    // 0x140f2b779: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t860;
    *(uint8_t*)0x7fff001fecd6 = t861;
    *(uint8_t*)0x7fff001fecd5 = t862;
    *(uint8_t*)0x7fff001fecd4 = t863;
    *(uint8_t*)0x7fff001fecd3 = t864;
    *(uint8_t*)0x7fff001fecd2 = t865;
    *(uint8_t*)0x7fff001fecd1 = t866;
    *(uint64_t*)0x7fff001fecd0 = v6938;

    // 0x140f2b7c8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t867;
    *(uint8_t*)0x7fff001fedb6 = t868;
    *(uint8_t*)0x7fff001fedb5 = t869;
    *(uint8_t*)0x7fff001fedb4 = t870;
    *(uint8_t*)0x7fff001fedb3 = t871;
    *(uint8_t*)0x7fff001fedb2 = t872;
    *(uint8_t*)0x7fff001fedb1 = t873;
    *(uint64_t*)0x7fff001fedb0 = v7027;

    // 0x140f2b7f0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7086;

    // 0x140f2b87a: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6862;

    // 0x140f2b918: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t874;
    *(uint8_t*)0x7fff001fedbe = t875;
    *(uint8_t*)0x7fff001fedbd = t876;
    *(uint8_t*)0x7fff001fedbc = t877;
    *(uint8_t*)0x7fff001fedbb = t878;
    *(uint8_t*)0x7fff001fedba = t879;
    *(uint8_t*)0x7fff001fedb9 = t880;
    *(uint64_t*)0x7fff001fedb8 = v7428;

    // 0x140f2b946: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t881;
    *(uint8_t*)0x7fff001fed6e = t882;
    *(uint8_t*)0x7fff001fed6d = t883;
    *(uint8_t*)0x7fff001fed6c = t884;
    *(uint8_t*)0x7fff001fed6b = t885;
    *(uint8_t*)0x7fff001fed6a = t886;
    *(uint8_t*)0x7fff001fed69 = t887;
    *(uint64_t*)0x7fff001fed68 = v7503;

    // 0x140f2b9ef: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7501;

    // 0x140f2b9f6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t888;
    *(uint8_t*)0x7fff001fedee = t889;
    *(uint8_t*)0x7fff001feded = t890;
    *(uint8_t*)0x7fff001fedec = t891;
    *(uint8_t*)0x7fff001fedeb = t892;
    *(uint8_t*)0x7fff001fedea = t893;
    *(uint8_t*)0x7fff001fede9 = t894;
    *(uint64_t*)0x7fff001fede8 = v7708;

    // 0x140f2ba30: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t895;
    *(uint8_t*)0x7fff001fee1e = t896;
    *(uint8_t*)0x7fff001fee1d = t897;
    *(uint8_t*)0x7fff001fee1c = t898;
    *(uint8_t*)0x7fff001fee1b = t857;
    *(uint8_t*)0x7fff001fee1a = t858;
    *(uint8_t*)0x7fff001fee19 = t859;
    *(uint64_t*)0x7fff001fee18 = v7773;

    // 0x140f2ba6c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t899;
    *(uint8_t*)0x7fff001fed76 = t900;
    *(uint8_t*)0x7fff001fed75 = t901;
    *(uint8_t*)0x7fff001fed74 = t902;
    *(uint8_t*)0x7fff001fed73 = t903;
    *(uint8_t*)0x7fff001fed72 = t904;
    *(uint8_t*)0x7fff001fed71 = t905;
    *(uint64_t*)0x7fff001fed70 = v7871;

    // 0x140f2badd: lea esi, [rdx + r9]
    *(bytes<0>*)<sym> = t906;

    // 0x140f2bae1: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t907;
    *(uint8_t*)0x7fff001fed86 = t908;
    *(uint8_t*)0x7fff001fed85 = t909;
    *(uint8_t*)0x7fff001fed84 = t910;
    *(uint8_t*)0x7fff001fed83 = t911;
    *(uint8_t*)0x7fff001fed82 = t912;
    *(uint8_t*)0x7fff001fed81 = t913;
    *(uint64_t*)0x7fff001fed80 = v8022;

    // 0x140f2baea: and edi, r11d
    *(bytes<0>*)<sym> = t914;

    // 0x140f2baf4: mov dword ptr [rbp - 0xb8], ebx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140f2bb00: and r12d, r11d
    *(bytes<0>*)<sym> = t914;

    // 0x140f2bb14: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8098;

    // 0x140f2bb20: cmp eax, edi
    *(bytes<0>*)<sym> = t915;

    // 0x140f2bb27: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f2bb2a: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t916;
    *(uint8_t*)0x7fff001fed06 = t917;
    *(uint8_t*)0x7fff001fed05 = t918;
    *(uint8_t*)0x7fff001fed04 = t919;
    *(uint8_t*)0x7fff001fed03 = t920;
    *(uint8_t*)0x7fff001fed02 = t921;
    *(uint8_t*)0x7fff001fed01 = t922;
    *(uint64_t*)0x7fff001fed00 = v8080;

    // 0x140f2bb4b: add r8d, ecx
    *(bytes<0>*)<sym> = t923;

    // 0x140f2bb5e: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8242;

    // 0x140f2bb6a: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t924;
    *(uint8_t*)0x7fff001fed9e = t925;
    *(uint8_t*)0x7fff001fed9d = t926;
    *(uint8_t*)0x7fff001fed9c = t927;
    *(uint8_t*)0x7fff001fed9b = t928;
    *(uint8_t*)0x7fff001fed9a = t929;
    *(uint8_t*)0x7fff001fed99 = t930;
    *(uint64_t*)0x7fff001fed98 = v8089;

    // 0x140f2bb71: lea r9d, [r15 + r13]
    *(bytes<0>*)<sym> = t931;

    // 0x140f2bb7b: add ecx, ebx
    *(bytes<0>*)<sym> = t932;

    // 0x140f2bb84: and edi, edx
    *(bytes<0>*)<sym> = t933;

    // 0x140f2bb89: mov dword ptr [rbp - 0xa0], edi
    *(uint8_t*)0x7fff001fed93 = t934;
    *(uint8_t*)0x7fff001fed92 = t935;
    *(uint8_t*)0x7fff001fed91 = t936;
    *(uint32_t*)0x7fff001fed90 = v8308;

    // 0x140f2bb93: add r9d, ebx
    *(bytes<0>*)<sym> = t932;

    // 0x140f2bb99: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8140;

    // 0x140f2bba0: and r9d, edx
    *(bytes<0>*)<sym> = t937;

    // 0x140f2bba5: cmp r14d, r9d
    *(bytes<0>*)<sym> = t938;

    // 0x140f2bbac: lea edx, [rbx + r13]
    *(bytes<0>*)<sym> = t939;

    // 0x140f2bbb2: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t940;

    // 0x140f2bbbb: and ebx, r11d
    *(bytes<0>*)<sym> = t941;

    // 0x140f2bbbe: or ebx, edi
    *(bytes<0>*)<sym> = t942;

    // 0x140f2bbc0: add ebx, r8d
    *(bytes<0>*)<sym> = t943;

    // 0x140f2bbc5: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f2bbcd: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f2bbe0: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t944;
    *(uint8_t*)0x7fff001fecfe = t945;
    *(uint8_t*)0x7fff001fecfd = t946;
    *(uint8_t*)0x7fff001fecfc = t947;
    *(uint8_t*)0x7fff001fecfb = t948;
    *(uint8_t*)0x7fff001fecfa = t949;
    *(uint8_t*)0x7fff001fecf9 = t950;
    *(uint64_t*)0x7fff001fecf8 = v8472;

    // 0x140f2bc09: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t951;
    *(uint8_t*)0x7fff001fed0e = t952;
    *(uint8_t*)0x7fff001fed0d = t953;
    *(uint8_t*)0x7fff001fed0c = t954;
    *(uint8_t*)0x7fff001fed0b = t955;
    *(uint8_t*)0x7fff001fed0a = t956;
    *(uint8_t*)0x7fff001fed09 = t957;
    *(uint64_t*)0x7fff001fed08 = v8509;

    // 0x140f2bc44: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t958;
    *(uint8_t*)0x7fff001fee1e = t959;
    *(uint8_t*)0x7fff001fee1d = t960;
    *(uint8_t*)0x7fff001fee1c = t961;
    *(uint8_t*)0x7fff001fee1b = t962;
    *(uint8_t*)0x7fff001fee1a = t963;
    *(uint8_t*)0x7fff001fee19 = t964;
    *(uint64_t*)0x7fff001fee18 = v8588;

    // 0x140f2bc6c: or edi, esi
    *(bytes<0>*)<sym> = t965;

    // 0x140f2bc6e: cmp rdx, rax
    *(bytes<0>*)<sym> = t966;

    // 0x140f2bc71: adc r8d, esi
    *(bytes<0>*)<sym> = t967;

    // 0x140f2bc77: cmp rdx, rcx
    *(bytes<0>*)<sym> = v8618;

    // 0x140f2bc7a: sbb r8d, edi
    *(bytes<0>*)<sym> = t968;

    // 0x140f2bd04: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t969;
    *(uint8_t*)0x7fff001fedce = t970;
    *(uint8_t*)0x7fff001fedcd = t971;
    *(uint8_t*)0x7fff001fedcc = t972;
    *(uint8_t*)0x7fff001fedcb = t973;
    *(uint8_t*)0x7fff001fedca = t974;
    *(uint8_t*)0x7fff001fedc9 = t975;
    *(uint64_t*)0x7fff001fedc8 = v8805;

    // 0x140f2bd23: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t976;
    *(uint8_t*)0x7fff001fee16 = t977;
    *(uint8_t*)0x7fff001fee15 = t978;
    *(uint8_t*)0x7fff001fee14 = t979;
    *(uint8_t*)0x7fff001fee13 = t980;
    *(uint8_t*)0x7fff001fee12 = t981;
    *(uint8_t*)0x7fff001fee11 = t982;
    *(uint64_t*)0x7fff001fee10 = v8859;

    // 0x140f2bd2a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t983;
    *(uint8_t*)0x7fff001fede6 = t984;
    *(uint8_t*)0x7fff001fede5 = t985;
    *(uint8_t*)0x7fff001fede4 = t986;
    *(uint8_t*)0x7fff001fede3 = t987;
    *(uint8_t*)0x7fff001fede2 = t988;
    *(uint8_t*)0x7fff001fede1 = t989;
    *(uint64_t*)0x7fff001fede0 = v8878;

    // 0x140f2bdad: movzx edi, byte ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = t990;

    // 0x140f2bdf3: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9070;

    // 0x140f2beae: cmp rdi, rcx
    *(bytes<0>*)<sym> = t991;

    // 0x140f2beb4: cmp rcx, rsi
    *(bytes<0>*)<sym> = t992;

    // 0x140f2beb7: sbb edx, 0
    *(bytes<0>*)<sym> = t993;

    // 0x140f2bf5c: cmp r13, r12
    *(bytes<0>*)<sym> = t994;

    // 0x140f2bf5f: adc eax, ecx
    *(bytes<0>*)<sym> = t995;

    // 0x140f2c00b: lea esi, [rcx + rdx]
    *(bytes<0>*)<sym> = t996;

    // 0x140f2c01a: and esi, r10d
    *(bytes<0>*)<sym> = t997;

    // 0x140f2c026: cmp dword ptr [rbp - 0x130], esi
    *(bytes<0>*)<sym> = t998;

    // 0x140f2c036: sub r9d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t999;

    // 0x140f2c044: add edi, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t1000;

    // 0x140f2c04a: add edi, r8d
    *(bytes<0>*)<sym> = t1001;

    // 0x140f2c04d: add edi, edx
    *(bytes<0>*)<sym> = t1002;

    // 0x140f2c04f: add edi, r9d
    *(bytes<0>*)<sym> = t1003;

    // 0x140f2c052: and r10d, edi
    *(bytes<0>*)<sym> = t1004;

    // 0x140f2c062: cmp dword ptr [rbp - 0xa0], r10d
    *(bytes<0>*)<sym> = t1005;

    // 0x140f2c06d: add r8d, edx
    *(bytes<0>*)<sym> = t1006;

    // 0x140f2c073: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t1007;

    // 0x140f2c07e: and r9d, edx
    *(bytes<0>*)<sym> = t1008;

    // 0x140f2c081: or r9d, edi
    *(bytes<0>*)<sym> = t1009;

    // 0x140f2c084: add r9d, ecx
    *(bytes<0>*)<sym> = t1010;

    // 0x140f2c087: add r9d, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t1011;

    // 0x140f2c187: cmp r9, rdx
    *(bytes<0>*)<sym> = t1012;

    // 0x140f2c198: mov qword ptr [rdx], r10
    *(uint8_t*)0x7fff001fee47 = t1013;
    *(uint8_t*)0x7fff001fee46 = t1014;
    *(uint8_t*)0x7fff001fee45 = t1015;
    *(uint8_t*)0x7fff001fee44 = t1016;
    *(uint8_t*)0x7fff001fee43 = t1017;
    *(uint8_t*)0x7fff001fee42 = t1018;
    *(uint8_t*)0x7fff001fee41 = t1019;
    *(uint64_t*)0x7fff001fee40 = v10159;

    // 0x140f2c19f: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t1020;
    *(uint8_t*)0x7fff001fee4e = t1021;
    *(uint8_t*)0x7fff001fee4d = t1022;
    *(uint8_t*)0x7fff001fee4c = t1023;
    *(uint8_t*)0x7fff001fee4b = t1024;
    *(uint8_t*)0x7fff001fee4a = t1025;
    *(uint8_t*)0x7fff001fee49 = t1026;
    *(uint64_t*)0x7fff001fee48 = v10172;

    // 0x140f2c1aa: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t1027;
    *(uint8_t*)0x7fff001fee76 = t1028;
    *(uint8_t*)0x7fff001fee75 = t1029;
    *(uint8_t*)0x7fff001fee74 = t1030;
    *(uint8_t*)0x7fff001fee73 = t1031;
    *(uint8_t*)0x7fff001fee72 = t1032;
    *(uint8_t*)0x7fff001fee71 = t1033;
    *(uint64_t*)0x7fff001fee70 = v10185;

    // 0x140f2c1b2: mov qword ptr [rdx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t1034;
    *(uint8_t*)0x7fff001fee8e = t1035;
    *(uint8_t*)0x7fff001fee8d = t1036;
    *(uint8_t*)0x7fff001fee8c = t1037;
    *(uint8_t*)0x7fff001fee8b = t1038;
    *(uint8_t*)0x7fff001fee8a = t1039;
    *(uint8_t*)0x7fff001fee89 = t1040;
    *(uint64_t*)0x7fff001fee88 = v10198;

    // 0x140f2c1ba: mov qword ptr [rdx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t1041;
    *(uint8_t*)0x7fff001fee96 = t1042;
    *(uint8_t*)0x7fff001fee95 = t1043;
    *(uint8_t*)0x7fff001fee94 = t1044;
    *(uint8_t*)0x7fff001fee93 = t1045;
    *(uint8_t*)0x7fff001fee92 = t1046;
    *(uint8_t*)0x7fff001fee91 = t1047;
    *(uint64_t*)0x7fff001fee90 = v10211;

    // 0x140f2c1c2: mov qword ptr [rdx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t1048;
    *(uint8_t*)0x7fff001feeee = t1049;
    *(uint8_t*)0x7fff001feeed = t1050;
    *(uint8_t*)0x7fff001feeec = t1051;
    *(uint8_t*)0x7fff001feeeb = t1052;
    *(uint8_t*)0x7fff001feeea = t1053;
    *(uint8_t*)0x7fff001feee9 = t1054;
    *(uint64_t*)0x7fff001feee8 = v10224;

    // 0x140f2c1cd: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t1055;
    *(uint8_t*)0x7fff001fef2e = t1056;
    *(uint8_t*)0x7fff001fef2d = t1057;
    *(uint8_t*)0x7fff001fef2c = t1058;
    *(uint8_t*)0x7fff001fef2b = t1059;
    *(uint8_t*)0x7fff001fef2a = t1060;
    *(uint8_t*)0x7fff001fef29 = t1061;
    *(uint64_t*)0x7fff001fef28 = v10237;

    // 0x140f2c1d8: mov qword ptr [rdx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10250;

    // 0x140f2c1df: mov qword ptr [rdx + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t1062;
    *(uint8_t*)0x7fff001fef46 = t1063;
    *(uint8_t*)0x7fff001fef45 = t1064;
    *(uint8_t*)0x7fff001fef44 = t1065;
    *(uint8_t*)0x7fff001fef43 = t1066;
    *(uint8_t*)0x7fff001fef42 = t1067;
    *(uint8_t*)0x7fff001fef41 = t1068;
    *(uint64_t*)0x7fff001fef40 = v9139;

    // 0x140f2c1e6: mov qword ptr [rdx + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t1069;
    *(uint8_t*)0x7fff001fef66 = t1070;
    *(uint8_t*)0x7fff001fef65 = t1071;
    *(uint8_t*)0x7fff001fef64 = t1072;
    *(uint8_t*)0x7fff001fef63 = t1073;
    *(uint8_t*)0x7fff001fef62 = t1074;
    *(uint8_t*)0x7fff001fef61 = t1075;
    *(uint64_t*)0x7fff001fef60 = v9554;

    // 0x140f2c1f3: and ecx, edi
    *(bytes<0>*)<sym> = t1076;

    // 0x140f2c262: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1077;
    *(uint8_t*)0x7fff001fefb6 = t1078;
    *(uint8_t*)0x7fff001fefb5 = t1079;
    *(uint8_t*)0x7fff001fefb4 = t1080;
    *(uint8_t*)0x7fff001fefb3 = t1081;
    *(uint8_t*)0x7fff001fefb2 = t1082;
    *(uint8_t*)0x7fff001fefb1 = t1083;
    *(uint64_t*)0x7fff001fefb0 = v10421;

    // 0x140f2c2dd: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1084;
    *(uint8_t*)0x7fff001fefde = t1085;
    *(uint8_t*)0x7fff001fefdd = t1086;
    *(uint8_t*)0x7fff001fefdc = t1087;
    *(uint8_t*)0x7fff001fefdb = t1088;
    *(uint8_t*)0x7fff001fefda = t1089;
    *(uint8_t*)0x7fff001fefd9 = t1090;
    *(uint64_t*)0x7fff001fefd8 = v10550;

    // 0x140f2c2f9: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1091;
    *(uint8_t*)0x7fff001fefe6 = t1092;
    *(uint8_t*)0x7fff001fefe5 = t1093;
    *(uint8_t*)0x7fff001fefe4 = t1094;
    *(uint8_t*)0x7fff001fefe3 = t1095;
    *(uint8_t*)0x7fff001fefe2 = t1096;
    *(uint8_t*)0x7fff001fefe1 = t1097;
    *(uint64_t*)0x7fff001fefe0 = v10579;

    // 0x1403c71e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x71;
    *(uint64_t*)0x7fff001fee38 = 0x1403c71e8;

    // 0x1403c71f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x71;
    *(uint64_t*)0x7fff001feff8 = 0x1403c71f4;

    // 0x12a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
