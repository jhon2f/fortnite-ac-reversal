# Devirtualized pseudocode — chain bdll_1803a8ed6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a8ed6` |
| seed | `0x40f3d73485d49db` |
| insns_emulated | `10000` |
| expected_insns | `1117` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6aa2d05677c15ad2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1096 |
| raw mem_writes | 18853 |
| stmts after lifting | 19949 |
| constant-only writes before fold | 18478 |
| constant-only writes after fold  | 18478 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 17997 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.61 |

## Final register state (meta.final_regs)

```
   rax = 0x94d049bb133111eb
   rcx = 0x5fc1ffe8711fffe8
   rdx = 0x18
   r12 = 0x18
   r13 = 0x7fff001ff090
   rsp = 0x7fff001fef78
   rip = 0x6aa2d05677c15ad4
```

## CSE common sub-expressions

```
    t1 = (v2922 - v2909)
    t2 = (v2924 - v2861)
    t3 = (v2940 + v2932)
    t4 = (v2861 + v2909)
    t5 = zext<?>(v3109)
    t6 = zext<?>(v3139)
    t7 = (v3149 >> 0x19)
    t8 = concat(0x0, (((~(v3218) & ~(v3222)) == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3226)
   t10 = (v3239 << 0x19)
   t11 = (v3140 | v3249)
   t12 = zext<?>(v3263)
   t13 = (v3271 >> 0x32)
   t14 = concat(0x0, ((v3332 == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3336)
   t16 = concat(0x0, (((~(v3376) & ~(v3380)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3384)
   t18 = zext<?>(v3439)
   t19 = (v3448 << 0x32)
   t20 = (v3256 & v3463)
   t21 = (v3465 | v3456)
   t22 = (v3481 ^ v3479)
   t23 = (v3483 * v3479)
   t24 = (v3494 >> 0x3c)
   t25 = (v3503 >> 0x20)
   t26 = (v3505 >> (zext<64>(extract<7:0>(v3496)) & 0x3f))
   t27 = (v3521 ^ v3519)
   t28 = (v3523 * v3519)
   t29 = (v3534 >> 0x3c)
   t30 = (v3543 >> 0x20)
   t31 = (v3545 >> (zext<64>(extract<7:0>(v3536)) & 0x3f))
   t32 = (v3512 ^ v3490)
   t33 = (v3559 * v3479)
   t34 = (v3552 ^ v3530)
   t35 = (v3570 * v3519)
   t36 = (v3577 ^ v3566)
   t37 = (v3588 ^ v3581)
   t38 = (v3599 ^ v3597)
   t39 = (v3601 * v3597)
   t40 = (v3612 >> 0x3c)
   t41 = (v3621 >> 0x20)
   t42 = (v3623 >> (zext<64>(extract<7:0>(v3614)) & 0x3f))
   t43 = (v3630 ^ v3608)
   t44 = (v3637 * v3597)
   t45 = (v3644 ^ v3566)
   t46 = (v3655 ^ v3648)
   t47 = (v3657 | v3590)
   t48 = concat(0x0, ((v3676 == 1) ? 0x1 : 0x0))
   t49 = (v3682 ^ v3680)
   t50 = (v3695 * v3680)
   t51 = (v3706 >> 0x3c)
   t52 = (v3715 >> 0x20)
   t53 = (v3717 >> (zext<64>(extract<7:0>(v3708)) & 0x3f))
   t54 = (v3724 ^ v3702)
   t55 = (v3731 * v3680)
   t56 = (v3738 ^ v3566)
   t57 = concat(0x0, ((v3757 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v3763)
   t59 = (v3771 * v3764)
   t60 = (v3789 - v3773)
   t61 = (v3807 + v3773)
   t62 = (v3869 * v3764)
   t63 = (v3877 - v3885)
   t64 = (v3910 + v3885)
   t65 = zext<?>(v3987)
   t66 = (v3988 ^ v3979)
   t67 = (v3990 & v3960)
   t68 = (v4019 ^ v4015)
   t69 = (v4021 * v4015)
   t70 = (v4032 >> 0x3c)
   t71 = (v4041 >> 0x20)
   t72 = (v4043 >> (zext<64>(extract<7:0>(v4034)) & 0x3f))
   t73 = (v4050 ^ v4028)
   t74 = (v4068 ^ v4066)
   t75 = (v4070 * v4066)
   t76 = (v4081 >> 0x3c)
   t77 = (v4090 >> 0x20)
   t78 = (v4092 >> (zext<64>(extract<7:0>(v4083)) & 0x3f))
   t79 = (v4064 * v4015)
   t80 = (v4099 ^ v4077)
   t81 = (v4110 * v4066)
   t82 = (v4123 ^ v4121)
   t83 = (v4125 * v4121)
   t84 = (v4136 >> 0x3c)
   t85 = (v4145 >> 0x20)
   t86 = (v4147 >> (zext<64>(extract<7:0>(v4138)) & 0x3f))
   t87 = (v4154 ^ v4132)
   t88 = (v4161 * v4121)
   t89 = (v4168 ^ v4117)
   t90 = (v4179 ^ v4172)
   t91 = (v4190 ^ v4188)
   t92 = (v4194 * v4188)
   t93 = (v4205 >> 0x3c)
   t94 = (v4214 >> 0x20)
   t95 = (v4216 >> (zext<64>(extract<7:0>(v4207)) & 0x3f))
   t96 = (v4223 ^ v4201)
   t97 = (v4230 * v4188)
   t98 = (v4237 ^ v4117)
   t99 = (v4248 ^ v4241)
  t100 = (v4277 + v3151)
  t101 = (v4279 + v4259)
  t102 = (v4106 ^ v4117)
  t103 = (v4324 + v4306)
  t104 = (v4250 | v4181)
  t105 = concat(0x0, ((v4346 == 1) ? 0x1 : 0x0))
  t106 = (v4352 ^ v4350)
  t107 = (v4354 * v4350)
  t108 = (v4365 >> 0x3c)
  t109 = (v4374 >> 0x20)
  t110 = (v4376 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
  t111 = (v4383 ^ v4361)
  t112 = (v4390 * v4350)
  t113 = (v4397 ^ v4117)
  t114 = concat(0x0, ((v4423 == 1) ? 0x1 : 0x0))
  t115 = (v4429 ^ v4427)
  t116 = (v4431 * v4427)
  t117 = (v4442 >> 0x3c)
  t118 = (v4451 >> 0x20)
  t119 = (v4453 >> (zext<64>(extract<7:0>(v4444)) & 0x3f))
  t120 = zext<?>(v4467)
  t121 = (v4460 ^ v4438)
  t122 = (v4486 * v4427)
  t123 = (v4493 ^ v3566)
  t124 = (v4326 * v4468)
  t125 = (v4519 - v4515)
  t126 = (v4529 + v4521)
  t127 = (v4531 * v3889)
  t128 = (v4539 + v4515)
  t129 = (v4555 ^ v4551)
  t130 = (v4557 * v4551)
  t131 = (v4568 >> 0x3c)
  t132 = (v4577 >> 0x20)
  t133 = (v4579 >> (zext<64>(extract<7:0>(v4570)) & 0x3f))
  t134 = (v4595 ^ v4593)
  t135 = (v4597 * v4593)
  t136 = (v4608 >> 0x3c)
  t137 = (v4617 >> 0x20)
  t138 = (v4619 >> (zext<64>(extract<7:0>(v4610)) & 0x3f))
  t139 = (v4586 ^ v4564)
  t140 = (v4633 * v4551)
  t141 = (v4626 ^ v4604)
  t142 = (v4644 * v4593)
  t143 = (v4640 ^ v4651)
  t144 = (v4662 ^ v4655)
  t145 = (v4673 ^ v4671)
  t146 = (v4675 * v4671)
  t147 = (v4686 >> 0x3c)
  t148 = (v4695 >> 0x20)
  t149 = (v4697 >> (zext<64>(extract<7:0>(v4688)) & 0x3f))
  t150 = (v4704 ^ v4682)
  t151 = (v4711 * v4671)
  t152 = (v4718 ^ v4651)
  t153 = (v4729 ^ v4722)
  t154 = (v4740 ^ v4738)
  t155 = (v4742 * v4738)
  t156 = (v4753 >> 0x3c)
  t157 = (v4762 >> 0x20)
  t158 = (v4764 >> (zext<64>(extract<7:0>(v4755)) & 0x3f))
  t159 = (v4731 | v4664)
  t160 = (v4771 ^ v4749)
  t161 = (v4785 * v4738)
  t162 = (v4792 ^ v4651)
  t163 = (v4803 ^ v4796)
  t164 = (v4834 - v4543)
  t165 = (v4805 | v4778)
  t166 = concat(0x0, ((v4853 == 1) ? 0x1 : 0x0))
  t167 = (v4879 ^ v4877)
  t168 = (v4881 * v4877)
  t169 = (v4892 >> 0x3c)
  t170 = (v4901 >> 0x20)
  t171 = (v4903 >> (zext<64>(extract<7:0>(v4894)) & 0x3f))
  t172 = (v4910 ^ v4888)
  t173 = (v4917 * v4877)
  t174 = (v4924 ^ v4651)
  t175 = (v4946 - v4543)
  t176 = (v4964 + v4956)
  t177 = (v5050 - v5042)
  t178 = zext<?>(v5113)
  t179 = zext<?>(v5116)
  t180 = zext<?>(v5124)
  t181 = zext<?>(v5127)
  t182 = (v5135 >> 0x1f)
  t183 = zext<?>(v5144)
  t184 = zext<?>(v5147)
  t185 = concat(0x0, (((~(v5173) & ~(v5177)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v5181)
  t187 = zext<?>(v5190)
  t188 = (v5191 << 0x1f)
  t189 = (v5128 | v5201)
  t190 = (v5215 >> 0x3e)
  t191 = concat(0x0, (0x1 + extract<7:0>(v5217)))
  t192 = zext<?>(v5239)
  t193 = concat(extract<63:8>(v5217), (((~(v5249) & ~(v5253)) == 1) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v5148), ((v5262 == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, ((((~(v5173) & ~(v5177)) == 1) ? 0x1 : 0x0) & ((v5262 == 1) ? 0x1 : 0x0)))
  t196 = concat(0x0, (((((~(v5173) & ~(v5177)) == 1) ? 0x1 : 0x0) & ((v5262 == 1) ? 0x1 : 0x0)) | (((~(v5249) & ~(v5253)) == 1) ? 0x1 : 0x0)))
  t197 = concat(0x0, ((((((~(v5173) & ~(v5177)) == 1) ? 0x1 : 0x0) & ((v5262 == 1) ? 0x1 : 0x0)) | (((~(v5249) & ~(v5253)) == 1) ? 0x1 : 0x0)) + (0x1 + extract<7:0>(v5217))))
  t198 = zext<?>(v5289)
  t199 = (v5290 << 0x3e)
  t200 = (v5301 & v5299)
  t201 = (v5303 | v5292)
  t202 = (v5319 ^ v5317)
  t203 = (v5321 * v5317)
  t204 = (v5332 >> 0x3c)
  t205 = (v5341 >> 0x20)
  t206 = (v5343 >> (zext<64>(extract<7:0>(v5334)) & 0x3f))
  t207 = (v5350 ^ v5328)
  t208 = (v5357 * v5317)
  t209 = (v5370 ^ v5368)
  t210 = (v5372 * v5368)
  t211 = (v5383 >> 0x3c)
  t212 = (v5392 >> 0x20)
  t213 = (v5394 >> (zext<64>(extract<7:0>(v5385)) & 0x3f))
  t214 = (v5401 ^ v5379)
  t215 = (v5408 * v5368)
  t216 = (v5415 ^ v5364)
  t217 = (v5426 ^ v5419)
  t218 = (v5450 ^ v5448)
  t219 = (v5452 * v5448)
  t220 = (v5463 >> 0x3c)
  t221 = (v5472 >> 0x20)
  t222 = (v5474 >> (zext<64>(extract<7:0>(v5465)) & 0x3f))
  t223 = (v5481 ^ v5459)
  t224 = (v5488 * v5448)
  t225 = (v5495 ^ v5364)
  t226 = (v5506 ^ v5499)
  t227 = (v5526 | v5508)
  t228 = concat(extract<63:8>(v5459), ((v5533 == 1) ? 0x1 : 0x0))
  t229 = (v5539 ^ v5537)
  t230 = (v5554 * v5537)
  t231 = (v5565 >> 0x3c)
  t232 = (v5574 >> 0x20)
  t233 = (v5576 >> (zext<64>(extract<7:0>(v5567)) & 0x3f))
  t234 = (v5583 ^ v5561)
  t235 = (v5590 * v5537)
  t236 = concat(extract<63:8>(v5459), 0x0)
  t237 = (v5597 ^ v5364)
  t238 = (v5615 ^ v5608)
  t239 = concat(0x0, ((v5629 == 1) ? 0x1 : 0x0))
  t240 = (v5648 ^ v5646)
  t241 = (v5650 * v5646)
  t242 = (v5661 >> 0x3c)
  t243 = (v5670 >> 0x20)
  t244 = (v5672 >> (zext<64>(extract<7:0>(v5663)) & 0x3f))
  t245 = (v5679 ^ v5657)
  t246 = (v5697 * v5646)
  t247 = (v5704 ^ v5364)
  t248 = (v5726 - v4543)
  t249 = (v5760 + v5752)
  t250 = (v5774 ^ v5770)
  t251 = (v5776 * v5770)
  t252 = (v5787 >> 0x3c)
  t253 = (v5796 >> 0x20)
  t254 = (v5798 >> (zext<64>(extract<7:0>(v5789)) & 0x3f))
  t255 = (v5814 ^ v5812)
  t256 = (v5816 * v5812)
  t257 = (v5827 >> 0x3c)
  t258 = (v5836 >> 0x20)
  t259 = (v5838 >> (zext<64>(extract<7:0>(v5829)) & 0x3f))
  t260 = (v5805 ^ v5783)
  t261 = (v5852 * v5770)
  t262 = (v5845 ^ v5823)
  t263 = (v5863 * v5812)
  t264 = (v5870 ^ v5859)
  t265 = (v5881 ^ v5874)
  t266 = (v5892 ^ v5890)
  t267 = (v5894 * v5890)
  t268 = (v5905 >> 0x3c)
  t269 = (v5914 >> 0x20)
  t270 = (v5916 >> (zext<64>(extract<7:0>(v5907)) & 0x3f))
  t271 = (v5923 ^ v5901)
  t272 = (v5930 * v5890)
  t273 = (v5937 ^ v5859)
  t274 = (v5948 ^ v5941)
  t275 = (v5950 | v5883)
  t276 = concat(extract<63:8>(v5941), ((v5968 == 1) ? 0x1 : 0x0))
  t277 = (v5974 ^ v5972)
  t278 = (v5976 * v5972)
  t279 = (v5987 >> 0x3c)
  t280 = (v5996 >> 0x20)
  t281 = (v5998 >> (zext<64>(extract<7:0>(v5989)) & 0x3f))
  t282 = concat(extract<63:8>(v5941), 0x0)
  t283 = (v6005 ^ v5983)
  t284 = (v6036 * v5972)
  t285 = (v6043 ^ v5859)
  t286 = concat(0x0, ((v6069 == 1) ? 0x1 : 0x0))
  t287 = (v6077 ^ v6075)
  t288 = (v6079 * v6075)
  t289 = (v6090 >> 0x3c)
  t290 = (v6099 >> 0x20)
  t291 = (v6101 >> (zext<64>(extract<7:0>(v6092)) & 0x3f))
  t292 = (v6108 ^ v6086)
  t293 = (v6124 * v6075)
  t294 = (v6131 ^ v5859)
  t295 = (v6153 - v4543)
  t296 = (v6195 + v6187)
  t297 = (v4543 + v2792)
  t298 = (v6237 + v6229)
  t299 = (v6333 | v6342)
  t300 = (v6285 * v6344)
  t301 = (v6398 ^ v3024)
  t302 = (v6406 >> 0x17)
  t303 = (v6439 - v6432)
  t304 = (v6449 * v6324)
  t305 = (v6432 + v6451)
  t306 = (v6463 - v6455)
  t307 = (v6465 * v6342)
  t308 = (v6451 + v6473)
  t309 = (v6441 - v6477)
  t310 = (v6530 - v6455)
  t311 = (v6551 - v6473)
  t312 = (v6473 + v6455)
  t313 = (v6559 + v6591)
  t314 = (v6678 * v6680)
  t315 = (v6680 - v6686)
  t316 = (v6698 | v6342)
  t317 = (v6688 * v6705)
  t318 = (v6723 + v6686)
  t319 = (v6523 - v6727)
  t320 = (v6735 + v6591)
  t321 = (v6682 - v6727)
  t322 = (v6849 ^ v6845)
  t323 = (v6851 * v6845)
  t324 = (v6862 >> 0x3c)
  t325 = (v6871 >> 0x20)
  t326 = (v6873 >> (zext<64>(extract<7:0>(v6864)) & 0x3f))
  t327 = (v6847 ^ v6897)
  t328 = (v6899 * v6897)
  t329 = (v6910 >> 0x3c)
  t330 = (v6919 >> 0x20)
  t331 = (v6921 >> (zext<64>(extract<7:0>(v6912)) & 0x3f))
  t332 = (v6880 ^ v6858)
  t333 = (v6935 * v6845)
  t334 = (v6928 ^ v6906)
  t335 = (v6946 * v6897)
  t336 = (v6953 ^ v6942)
  t337 = (v6964 ^ v6957)
  t338 = (v6973 + v6966)
  t339 = (v6983 * v6889)
  t340 = zext<?>(v6989)
  t341 = zext<?>(v6994)
  t342 = zext<?>(v7004)
  t343 = zext<?>(v7007)
  t344 = (v7015 >> 0x19)
  t345 = zext<?>(v7024)
  t346 = zext<?>(v7027)
  t347 = concat(0x0, (((~(v7046) & ~(v7050)) == 1) ? 0x1 : 0x0))
  t348 = zext<?>(v7073)
  t349 = zext<?>(v7082)
  t350 = zext<?>(v7091)
  t351 = (v7083 << 0x19)
  t352 = (v7008 | v7099)
  t353 = (v6975 >> 0x32)
  t354 = zext<?>(v7120)
  t355 = concat(0x0, (((~(v7138) & ~(v7142)) == 1) ? 0x1 : 0x0))
  t356 = concat(0x0, ((v7158 == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v7162)
  t358 = zext<?>(v7170)
  t359 = zext<?>(v7178)
  t360 = (v7106 & v7187)
  t361 = (v7179 << 0x32)
  t362 = (v7189 | v7196)
  t363 = (v7210 * v7203)
  t364 = (v6889 - v6985)
  t365 = (v7224 - v7002)
  t366 = (v7226 + v7212)
  t367 = (v7234 * v3764)
  t368 = (v7216 - v7242)
  t369 = (v6985 + v4287)
  t370 = (v7265 + v7242)
  t371 = (v7298 - v7300)
  t372 = (v7302 - v7291)
  t373 = (v7320 + v7318)
  t374 = (v7322 * v6344)
  t375 = (v7344 + v7330)
  t376 = (v7360 | v5428)
  t377 = (v7369 - v7371)
  t378 = (v7362 | v5508)
  t379 = concat(extract<63:8>(v7381), ((v7386 == 0) ? 0x1 : 0x0))
  t380 = concat(extract<63:8>(v7381), (((v7386 == 0) ? 0x1 : 0x0) | 0x1))
  t381 = zext<?>(v7398)
  t382 = -(v7431)
  t383 = (v7433 * v6705)
  t384 = (v7441 + v7431)
  t385 = (v7464 - v7445)
  t386 = (v7466 + v7474)
  t387 = (v7488 ^ v7484)
  t388 = (v7490 * v7484)
  t389 = (v7501 >> 0x3c)
  t390 = (v7510 >> 0x20)
  t391 = (v7512 >> (zext<64>(extract<7:0>(v7503)) & 0x3f))
  t392 = (v7519 ^ v7497)
  t393 = (v7486 ^ v7533)
  t394 = (v7535 * v7533)
  t395 = (v7546 >> 0x3c)
  t396 = (v7555 >> 0x20)
  t397 = (v7557 >> (zext<64>(extract<7:0>(v7548)) & 0x3f))
  t398 = (v7526 * v7484)
  t399 = (v7564 ^ v7542)
  t400 = (v7575 * v7533)
  t401 = (v7582 ^ v7571)
  t402 = (v7593 ^ v7586)
  t403 = (v7602 + v7595)
  t404 = zext<?>(v7618)
  t405 = zext<?>(v7623)
  t406 = zext<?>(v7633)
  t407 = zext<?>(v7642)
  t408 = (v7659 >> 0x1f)
  t409 = zext<?>(v7668)
  t410 = zext<?>(v7671)
  t411 = concat(0x0, (((~(v7688) & ~(v7692)) == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v7696)
  t413 = zext<?>(v7705)
  t414 = zext<?>(v7714)
  t415 = (v7706 << 0x1f)
  t416 = (v7643 | v7722)
  t417 = (v7604 >> 0x3e)
  t418 = concat(extract<63:8>(v7807), (((~(v7760) & ~(v7764)) == 1) ? 0x1 : 0x0))
  t419 = concat(extract<63:8>(v7352), ((v7860 == 1) ? 0x1 : 0x0))
  t420 = concat(0x0, ((((~(v7688) & ~(v7692)) == 1) ? 0x1 : 0x0) & ((v7860 == 1) ? 0x1 : 0x0)))
  t421 = concat(0x0, (((((~(v7688) & ~(v7692)) == 1) ? 0x1 : 0x0) & ((v7860 == 1) ? 0x1 : 0x0)) | (((~(v7760) & ~(v7764)) == 1) ? 0x1 : 0x0)))
  t422 = concat(0x0, ((((((~(v7688) & ~(v7692)) == 1) ? 0x1 : 0x0) & ((v7860 == 1) ? 0x1 : 0x0)) | (((~(v7760) & ~(v7764)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7750)))
  t423 = (v7729 & v7886)
  t424 = zext<?>(v7896)
  t425 = (v7897 << 0x3e)
  t426 = (v7888 | v7899)
  t427 = (v7913 * v7906)
  t428 = (v7915 - v7921)
  t429 = (v7994 - v7992)
  t430 = (v8004 + v7996)
  t431 = (v8006 * v3764)
  t432 = (v7992 + v8023)
  t433 = -(v8027)
  t434 = (v8037 - v8039)
  t435 = (v8049 + v8041)
  t436 = (v8061 + v8041)
  t437 = (v8091 + v8083)
  t438 = (v8101 + v5708)
  t439 = (v8133 + v8125)
  t440 = (v8143 + v8039)
  t441 = (v8145 + v8023)
  t442 = (v8205 + v8197)
  t443 = (v8238 + v4928)
  t444 = (v8252 * v8254)
  t445 = (v8256 + v8059)
  t446 = (v8268 + v6135)
  t447 = (v8306 + v8298)
  t448 = (v8365 * v8254)
  t449 = (v8371 + v8367)
  t450 = (v8373 * v3764)
  t451 = (v8367 - v8381)
  t452 = (v8393 + v8385)
  t453 = (v8415 + v8407)
  t454 = (v8437 + v8429)
  t455 = (v8459 + v8451)
  t456 = (v8260 + v8381)
  t457 = (v8513 + v8505)
  t458 = (v8515 + v6262)
  t459 = (v8745 << 0x17)
  t460 = (v8749 | v7056)
  t461 = (v8765 * v8763)
  t462 = (v8771 >> 0x20)
  t463 = (v8780 >> 0x3c)
  t464 = (v8773 >> (zext<64>(extract<7:0>(v8782)) & 0x3f))
  t465 = (v8767 ^ v8789)
  t466 = (v8805 * v8763)
  t467 = (v8812 ^ v8756)
  t468 = (v8825 * v8816)
  t469 = (v8849 ^ v8756)
  t470 = (v8853 ^ v8827)
  t471 = (v8823 * v8816)
  t472 = (v8871 - v8867)
  t473 = extract<63:56>(v2059)
  t474 = extract<55:48>(v2059)
  t475 = extract<47:40>(v2059)
  t476 = extract<39:32>(v2059)
  t477 = extract<31:24>(v2059)
  t478 = extract<23:16>(v2059)
  t479 = extract<15:8>(v2059)
  t480 = extract<63:56>(v2050)
  t481 = extract<55:48>(v2050)
  t482 = extract<47:40>(v2050)
  t483 = extract<39:32>(v2050)
  t484 = extract<31:24>(v2050)
  t485 = extract<23:16>(v2050)
  t486 = extract<15:8>(v2050)
  t487 = extract<63:56>(v2056)
  t488 = extract<55:48>(v2056)
  t489 = extract<47:40>(v2056)
  t490 = extract<39:32>(v2056)
  t491 = extract<31:24>(v2056)
  t492 = extract<23:16>(v2056)
  t493 = extract<15:8>(v2056)
  t494 = extract<63:56>(v2048)
  t495 = extract<55:48>(v2048)
  t496 = extract<47:40>(v2048)
  t497 = extract<39:32>(v2048)
  t498 = extract<31:24>(v2048)
  t499 = extract<23:16>(v2048)
  t500 = extract<15:8>(v2048)
  t501 = extract<63:56>(v2049)
  t502 = extract<55:48>(v2049)
  t503 = extract<47:40>(v2049)
  t504 = extract<39:32>(v2049)
  t505 = extract<31:24>(v2049)
  t506 = extract<23:16>(v2049)
  t507 = extract<15:8>(v2049)
  t508 = extract<63:56>(v2055)
  t509 = extract<55:48>(v2055)
  t510 = extract<47:40>(v2055)
  t511 = extract<39:32>(v2055)
  t512 = extract<31:24>(v2055)
  t513 = extract<23:16>(v2055)
  t514 = extract<15:8>(v2055)
  t515 = extract<63:56>(v2054)
  t516 = extract<55:48>(v2054)
  t517 = extract<47:40>(v2054)
  t518 = extract<39:32>(v2054)
  t519 = extract<31:24>(v2054)
  t520 = extract<23:16>(v2054)
  t521 = extract<15:8>(v2054)
  t522 = extract<63:56>(v2051)
  t523 = extract<55:48>(v2051)
  t524 = extract<47:40>(v2051)
  t525 = extract<39:32>(v2051)
  t526 = extract<31:24>(v2051)
  t527 = extract<23:16>(v2051)
  t528 = extract<15:8>(v2051)
  t529 = extract<63:56>(v2247)
  t530 = extract<55:48>(v2247)
  t531 = extract<47:40>(v2247)
  t532 = extract<39:32>(v2247)
  t533 = extract<31:24>(v2247)
  t534 = extract<23:16>(v2247)
  t535 = extract<15:8>(v2247)
  t536 = extract<63:56>(v2058)
  t537 = extract<55:48>(v2058)
  t538 = extract<47:40>(v2058)
  t539 = extract<39:32>(v2058)
  t540 = extract<31:24>(v2058)
  t541 = extract<23:16>(v2058)
  t542 = extract<15:8>(v2058)
  t543 = extract<63:56>(v2053)
  t544 = extract<55:48>(v2053)
  t545 = extract<47:40>(v2053)
  t546 = extract<39:32>(v2053)
  t547 = extract<31:24>(v2053)
  t548 = extract<23:16>(v2053)
  t549 = extract<15:8>(v2053)
  t550 = extract<63:56>(v2057)
  t551 = extract<55:48>(v2057)
  t552 = extract<47:40>(v2057)
  t553 = extract<39:32>(v2057)
  t554 = extract<31:24>(v2057)
  t555 = extract<23:16>(v2057)
  t556 = extract<15:8>(v2057)
  t557 = extract<63:56>(v2805)
  t558 = extract<55:48>(v2805)
  t559 = extract<47:40>(v2805)
  t560 = extract<39:32>(v2805)
  t561 = extract<31:24>(v2805)
  t562 = extract<23:16>(v2805)
  t563 = extract<15:8>(v2805)
  t564 = extract<63:56>(v2818)
  t565 = extract<55:48>(v2818)
  t566 = extract<47:40>(v2818)
  t567 = extract<39:32>(v2818)
  t568 = extract<31:24>(v2818)
  t569 = extract<23:16>(v2818)
  t570 = extract<15:8>(v2818)
  t571 = extract<63:56>(v2844)
  t572 = extract<55:48>(v2844)
  t573 = extract<47:40>(v2844)
  t574 = extract<39:32>(v2844)
  t575 = extract<31:24>(v2844)
  t576 = extract<23:16>(v2844)
  t577 = extract<15:8>(v2844)
  t578 = extract<63:56>(v2909)
  t579 = extract<55:48>(v2909)
  t580 = extract<47:40>(v2909)
  t581 = extract<39:32>(v2909)
  t582 = extract<31:24>(v2909)
  t583 = extract<23:16>(v2909)
  t584 = extract<15:8>(v2909)
  t585 = extract<63:56>(v2950)
  t586 = extract<55:48>(v2950)
  t587 = extract<47:40>(v2950)
  t588 = extract<39:32>(v2950)
  t589 = extract<31:24>(v2950)
  t590 = extract<23:16>(v2950)
  t591 = extract<15:8>(v2950)
  t592 = extract<63:56>(v2985)
  t593 = extract<55:48>(v2985)
  t594 = extract<47:40>(v2985)
  t595 = extract<39:32>(v2985)
  t596 = extract<31:24>(v2985)
  t597 = extract<23:16>(v2985)
  t598 = extract<15:8>(v2985)
  t599 = extract<63:56>(v3011)
  t600 = extract<55:48>(v3011)
  t601 = extract<47:40>(v3011)
  t602 = extract<39:32>(v3011)
  t603 = extract<31:24>(v3011)
  t604 = extract<23:16>(v3011)
  t605 = extract<15:8>(v3011)
  t606 = extract<63:56>(v3024)
  t607 = extract<55:48>(v3024)
  t608 = extract<47:40>(v3024)
  t609 = extract<39:32>(v3024)
  t610 = extract<31:24>(v3024)
  t611 = extract<23:16>(v3024)
  t612 = extract<15:8>(v3024)
  t613 = extract<63:56>(v3050)
  t614 = extract<55:48>(v3050)
  t615 = extract<47:40>(v3050)
  t616 = extract<39:32>(v3050)
  t617 = extract<31:24>(v3050)
  t618 = extract<23:16>(v3050)
  t619 = extract<15:8>(v3050)
  t620 = extract<31:0>(v3107)
  t621 = (v3109 & 0x1ffffff)
  t622 = extract<63:56>(v3153)
  t623 = extract<55:48>(v3153)
  t624 = extract<47:40>(v3153)
  t625 = extract<39:32>(v3153)
  t626 = extract<31:24>(v3153)
  t627 = extract<23:16>(v3153)
  t628 = extract<15:8>(v3153)
  t629 = -(v3139)
  t630 = extract<31:0>((v3224 + v3160))
  t631 = (v3226 & 0x1ffffff)
  t632 = extract<63:56>(v3151)
  t633 = extract<55:48>(v3151)
  t634 = extract<47:40>(v3151)
  t635 = extract<39:32>(v3151)
  t636 = extract<31:24>(v3151)
  t637 = extract<23:16>(v3151)
  t638 = extract<15:8>(v3151)
  t639 = extract<63:56>(v3284)
  t640 = extract<55:48>(v3284)
  t641 = extract<47:40>(v3284)
  t642 = extract<39:32>(v3284)
  t643 = extract<31:24>(v3284)
  t644 = extract<23:16>(v3284)
  t645 = extract<15:8>(v3284)
  t646 = (extract<31:0>(v3334) & extract<31:0>(v3224))
  t647 = -(v3263)
  t648 = (extract<31:0>(v3382) | v3336)
  t649 = (v3384 + extract<31:0>(v3284))
  t650 = extract<63:56>(v3472)
  t651 = extract<55:48>(v3472)
  t652 = extract<47:40>(v3472)
  t653 = extract<39:32>(v3472)
  t654 = extract<31:24>(v3472)
  t655 = extract<23:16>(v3472)
  t656 = extract<15:8>(v3472)
  t657 = (v3742 - v3749)
  t658 = (extract<31:0>(v3761) & extract<31:0>(v3678))
  t659 = extract<63:56>(v3829)
  t660 = extract<55:48>(v3829)
  t661 = extract<47:40>(v3829)
  t662 = extract<39:32>(v3829)
  t663 = extract<31:24>(v3829)
  t664 = extract<23:16>(v3829)
  t665 = extract<15:8>(v3829)
  t666 = extract<63:56>(v3764)
  t667 = extract<55:48>(v3764)
  t668 = extract<47:40>(v3764)
  t669 = extract<39:32>(v3764)
  t670 = extract<31:24>(v3763)
  t671 = extract<23:16>(v3763)
  t672 = extract<15:8>(v3763)
  t673 = extract<63:56>(v3930)
  t674 = extract<55:48>(v3930)
  t675 = extract<47:40>(v3930)
  t676 = extract<39:32>(v3930)
  t677 = extract<31:24>(v3930)
  t678 = extract<23:16>(v3930)
  t679 = extract<15:8>(v3930)
  t680 = extract<31:0>(v3024)
  t681 = extract<63:56>(v3997)
  t682 = extract<55:48>(v3997)
  t683 = extract<47:40>(v3997)
  t684 = extract<39:32>(v3997)
  t685 = extract<31:24>(v3997)
  t686 = extract<23:16>(v3997)
  t687 = extract<15:8>(v3997)
  t688 = extract<63:56>(v4287)
  t689 = extract<55:48>(v4287)
  t690 = extract<47:40>(v4287)
  t691 = extract<39:32>(v4287)
  t692 = extract<31:24>(v4287)
  t693 = extract<23:16>(v4287)
  t694 = extract<15:8>(v4287)
  t695 = extract<63:56>(v4306)
  t696 = extract<55:48>(v4306)
  t697 = extract<47:40>(v4306)
  t698 = extract<39:32>(v4306)
  t699 = extract<31:24>(v4306)
  t700 = extract<23:16>(v4306)
  t701 = extract<15:8>(v4306)
  t702 = (v4401 - v4408)
  t703 = (extract<31:0>(v4425) & extract<31:0>(v4348))
  t704 = extract<63:56>(v4468)
  t705 = extract<55:48>(v4468)
  t706 = extract<47:40>(v4468)
  t707 = extract<39:32>(v4468)
  t708 = extract<31:24>(v4467)
  t709 = extract<23:16>(v4467)
  t710 = extract<15:8>(v4467)
  t711 = extract<63:56>(v4497)
  t712 = extract<55:48>(v4497)
  t713 = extract<47:40>(v4497)
  t714 = extract<39:32>(v4497)
  t715 = extract<31:24>(v4497)
  t716 = extract<23:16>(v4497)
  t717 = extract<15:8>(v4497)
  t718 = extract<63:56>(v4928)
  t719 = extract<55:48>(v4928)
  t720 = extract<47:40>(v4928)
  t721 = extract<39:32>(v4928)
  t722 = extract<31:24>(v4928)
  t723 = extract<23:16>(v4928)
  t724 = extract<15:8>(v4928)
  t725 = extract<31:0>(v5111)
  t726 = (v5113 & 0x7fffffff)
  t727 = extract<31:0>((v5105 + v4553))
  t728 = (v5124 & 0x7fffffff)
  t729 = extract<31:0>(v5137)
  t730 = (v5144 & 0x7fffffff)
  t731 = (v5116 - v5127)
  t732 = (0xaf829f5a + extract<31:0>(v5179))
  t733 = (extract<31:0>(v5137) + v5181)
  t734 = (v5190 & 0x7fffffff)
  t735 = (v5147 - v5239)
  t736 = (v5181 & 0x7fffffff)
  t737 = ((((((~(v5173) & ~(v5177)) == 1) ? 0x1 : 0x0) & ((v5262 == 1) ? 0x1 : 0x0)) | (((~(v5249) & ~(v5253)) == 1) ? 0x1 : 0x0)) + (0x1 + extract<7:0>(v5217)))
  t738 = zext<?>(v5288)
  t739 = extract<63:56>(v5428)
  t740 = extract<55:48>(v5428)
  t741 = extract<47:40>(v5428)
  t742 = extract<39:32>(v5428)
  t743 = extract<31:24>(v5428)
  t744 = extract<23:16>(v5428)
  t745 = extract<15:8>(v5428)
  t746 = extract<63:56>(v5508)
  t747 = extract<55:48>(v5508)
  t748 = extract<47:40>(v5508)
  t749 = extract<39:32>(v5508)
  t750 = extract<31:24>(v5508)
  t751 = extract<23:16>(v5508)
  t752 = extract<15:8>(v5508)
  t753 = extract<63:56>(v5310)
  t754 = extract<55:48>(v5310)
  t755 = extract<47:40>(v5310)
  t756 = extract<39:32>(v5310)
  t757 = extract<31:24>(v5310)
  t758 = extract<23:16>(v5310)
  t759 = extract<15:8>(v5310)
  t760 = extract<63:56>(v5624)
  t761 = extract<55:48>(v5624)
  t762 = extract<47:40>(v5624)
  t763 = extract<39:32>(v5624)
  t764 = extract<31:24>(v5624)
  t765 = extract<23:16>(v5624)
  t766 = extract<15:8>(v5624)
  t767 = extract<63:56>(v5708)
  t768 = extract<55:48>(v5708)
  t769 = extract<47:40>(v5708)
  t770 = extract<39:32>(v5708)
  t771 = extract<31:24>(v5708)
  t772 = extract<23:16>(v5708)
  t773 = extract<15:8>(v5708)
  t774 = extract<63:56>(v6014)
  t775 = extract<55:48>(v6014)
  t776 = extract<47:40>(v6014)
  t777 = extract<39:32>(v6014)
  t778 = extract<31:24>(v6014)
  t779 = extract<23:16>(v6014)
  t780 = extract<15:8>(v6014)
  t781 = (v6047 - v6054)
  t782 = extract<63:56>(v6135)
  t783 = extract<55:48>(v6135)
  t784 = extract<47:40>(v6135)
  t785 = extract<39:32>(v6135)
  t786 = extract<31:24>(v6135)
  t787 = extract<23:16>(v6135)
  t788 = extract<15:8>(v6135)
  t789 = extract<63:56>(v6262)
  t790 = extract<55:48>(v6262)
  t791 = extract<47:40>(v6262)
  t792 = extract<39:32>(v6262)
  t793 = extract<31:24>(v6262)
  t794 = extract<23:16>(v6262)
  t795 = extract<15:8>(v6262)
  t796 = extract<63:56>(v6344)
  t797 = extract<55:48>(v6344)
  t798 = extract<47:40>(v6344)
  t799 = extract<39:32>(v6344)
  t800 = extract<31:24>(v6344)
  t801 = extract<23:16>(v6344)
  t802 = extract<15:8>(v6344)
  t803 = extract<63:56>(v6366)
  t804 = extract<55:48>(v6366)
  t805 = extract<47:40>(v6366)
  t806 = extract<39:32>(v6366)
  t807 = extract<31:24>(v6366)
  t808 = extract<23:16>(v6366)
  t809 = extract<15:8>(v6366)
  t810 = extract<63:56>(v6659)
  t811 = extract<55:48>(v6659)
  t812 = extract<47:40>(v6659)
  t813 = extract<39:32>(v6659)
  t814 = extract<31:24>(v6659)
  t815 = extract<23:16>(v6659)
  t816 = extract<15:8>(v6659)
  t817 = extract<63:56>(v6705)
  t818 = extract<55:48>(v6705)
  t819 = extract<47:40>(v6705)
  t820 = extract<39:32>(v6705)
  t821 = extract<31:24>(v6705)
  t822 = extract<23:16>(v6705)
  t823 = extract<15:8>(v6705)
  t824 = extract<63:56>(v6826)
  t825 = extract<55:48>(v6826)
  t826 = extract<47:40>(v6826)
  t827 = extract<39:32>(v6826)
  t828 = extract<31:24>(v6826)
  t829 = extract<23:16>(v6826)
  t830 = extract<15:8>(v6826)
  t831 = extract<31:0>(v6975)
  t832 = (v6989 & 0x1ffffff)
  t833 = extract<31:0>((v7002 + v6975))
  t834 = (v7004 & 0x1ffffff)
  t835 = extract<31:0>(v7017)
  t836 = (v7024 & 0x1ffffff)
  t837 = (v6994 - v7007)
  t838 = extract<63:56>(v7056)
  t839 = extract<55:48>(v7056)
  t840 = extract<47:40>(v7056)
  t841 = extract<39:32>(v7056)
  t842 = extract<31:24>(v7056)
  t843 = extract<23:16>(v7056)
  t844 = extract<15:8>(v7056)
  t845 = (extract<31:0>(v7071) + extract<31:0>(v7052))
  t846 = (extract<31:0>(v7017) + v7073)
  t847 = (0x1ffffff & v7082)
  t848 = (extract<31:0>(v7113) + extract<31:0>(v3284))
  t849 = (v7027 - v7091)
  t850 = (v7073 & 0x1ffffff)
  t851 = (extract<31:0>(v7160) & extract<31:0>(v7052))
  t852 = (v7162 | extract<31:0>(v7144))
  t853 = (v7170 + v7120)
  t854 = (((v7386 == 0) ? 0x1 : 0x0) | 0x1)
  t855 = zext<?>(v7397)
  t856 = extract<63:56>(v7445)
  t857 = extract<55:48>(v7445)
  t858 = extract<47:40>(v7445)
  t859 = extract<39:32>(v7445)
  t860 = extract<31:24>(v7445)
  t861 = extract<23:16>(v7445)
  t862 = extract<15:8>(v7445)
  t863 = extract<31:0>(v7604)
  t864 = (v7618 & 0x7fffffff)
  t865 = (0x1ff000 + extract<31:0>(v7604))
  t866 = (v7633 & 0x7fffffff)
  t867 = extract<31:0>(v7661)
  t868 = (v7668 & 0x7fffffff)
  t869 = (v7623 - v7642)
  t870 = (0xfffe + extract<31:0>(v7694))
  t871 = (extract<31:0>(v7661) + v7696)
  t872 = (0x7fffffff & v7705)
  t873 = (v7671 - v7714)
  t874 = extract<63:56>(v7768)
  t875 = extract<55:48>(v7768)
  t876 = extract<47:40>(v7768)
  t877 = extract<39:32>(v7768)
  t878 = extract<31:24>(v7768)
  t879 = extract<23:16>(v7768)
  t880 = extract<15:8>(v7768)
  t881 = extract<63:56>(v7781)
  t882 = extract<55:48>(v7781)
  t883 = extract<47:40>(v7781)
  t884 = extract<39:32>(v7781)
  t885 = extract<31:24>(v7781)
  t886 = extract<23:16>(v7781)
  t887 = extract<15:8>(v7781)
  t888 = extract<63:56>(v7794)
  t889 = extract<55:48>(v7794)
  t890 = extract<47:40>(v7794)
  t891 = extract<39:32>(v7794)
  t892 = extract<31:24>(v7794)
  t893 = extract<23:16>(v7794)
  t894 = extract<15:8>(v7794)
  t895 = extract<63:56>(v7807)
  t896 = extract<55:48>(v7807)
  t897 = extract<47:40>(v7807)
  t898 = extract<39:32>(v7807)
  t899 = extract<31:24>(v7807)
  t900 = extract<23:16>(v7807)
  t901 = extract<15:8>(v7807)
  t902 = extract<63:56>(v7281)
  t903 = extract<55:48>(v7281)
  t904 = extract<47:40>(v7281)
  t905 = extract<39:32>(v7281)
  t906 = extract<31:24>(v7281)
  t907 = extract<23:16>(v7281)
  t908 = extract<15:8>(v7281)
  t909 = extract<63:56>(v7352)
  t910 = extract<55:48>(v7352)
  t911 = extract<47:40>(v7352)
  t912 = extract<39:32>(v7352)
  t913 = extract<31:24>(v7352)
  t914 = extract<23:16>(v7352)
  t915 = extract<15:8>(v7352)
  t916 = extract<63:56>(v7421)
  t917 = extract<55:48>(v7421)
  t918 = extract<47:40>(v7421)
  t919 = extract<39:32>(v7421)
  t920 = extract<31:24>(v7421)
  t921 = extract<23:16>(v7421)
  t922 = extract<15:8>(v7421)
  t923 = (v7696 & 0x7fffffff)
  t924 = ((((((~(v7688) & ~(v7692)) == 1) ? 0x1 : 0x0) & ((v7860 == 1) ? 0x1 : 0x0)) | (((~(v7760) & ~(v7764)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7750))
  t925 = zext<?>(v7895)
  t926 = extract<63:56>(v7973)
  t927 = extract<55:48>(v7973)
  t928 = extract<47:40>(v7973)
  t929 = extract<39:32>(v7973)
  t930 = extract<31:24>(v7973)
  t931 = extract<23:16>(v7973)
  t932 = extract<15:8>(v7973)
  t933 = extract<63:56>(v8219)
  t934 = extract<55:48>(v8219)
  t935 = extract<47:40>(v8219)
  t936 = extract<39:32>(v8219)
  t937 = extract<31:24>(v8219)
  t938 = extract<23:16>(v8219)
  t939 = extract<15:8>(v8219)
  t940 = extract<63:56>(v8579)
  t941 = extract<55:48>(v8579)
  t942 = extract<47:40>(v8579)
  t943 = extract<39:32>(v8579)
  t944 = extract<31:24>(v8579)
  t945 = extract<23:16>(v8579)
  t946 = extract<15:8>(v8579)
  t947 = extract<63:56>(v8583)
  t948 = extract<55:48>(v8583)
  t949 = extract<47:40>(v8583)
  t950 = extract<39:32>(v8583)
  t951 = extract<31:24>(v8583)
  t952 = extract<23:16>(v8583)
  t953 = extract<15:8>(v8583)
  t954 = extract<63:56>(v8603)
  t955 = extract<55:48>(v8603)
  t956 = extract<47:40>(v8603)
  t957 = extract<39:32>(v8603)
  t958 = extract<31:24>(v8603)
  t959 = extract<23:16>(v8603)
  t960 = extract<15:8>(v8603)
  t961 = extract<63:56>(v8599)
  t962 = extract<55:48>(v8599)
  t963 = extract<47:40>(v8599)
  t964 = extract<39:32>(v8599)
  t965 = extract<31:24>(v8599)
  t966 = extract<23:16>(v8599)
  t967 = extract<15:8>(v8599)
  t968 = extract<63:56>(v8557)
  t969 = extract<55:48>(v8557)
  t970 = extract<47:40>(v8557)
  t971 = extract<39:32>(v8557)
  t972 = extract<31:24>(v8557)
  t973 = extract<23:16>(v8557)
  t974 = extract<15:8>(v8557)
  t975 = extract<63:56>(v8613)
  t976 = extract<55:48>(v8613)
  t977 = extract<47:40>(v8613)
  t978 = extract<39:32>(v8613)
  t979 = extract<31:24>(v8613)
  t980 = extract<23:16>(v8613)
  t981 = extract<15:8>(v8613)
  t982 = extract<63:56>(v8591)
  t983 = extract<55:48>(v8591)
  t984 = extract<47:40>(v8591)
  t985 = extract<39:32>(v8591)
  t986 = extract<31:24>(v8591)
  t987 = extract<23:16>(v8591)
  t988 = extract<15:8>(v8591)
  t989 = (v8747 - v8741)
  t990 = -(v8741)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181071461: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18120f1d2: mov rbp, rsp
    rbp = v2770;

    // 0x18120f1dc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18120f1e7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18120f1f3: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18120f1fc: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18120f208: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18120f211: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18120f241: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x18120f257: sub rcx, rdx
    rcx = t1;

    // 0x18120f25a: sub rcx, rax
    rcx = t2;

    // 0x18120f267: add rdi, rcx
    rdi = t3;

    // 0x18120f26a: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18120f27a: add rax, rdx
    rax = t4;

    // 0x18120f27d: add rax, rdi
    rax = v2967;

    // 0x18120f280: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x18120f288: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18120f294: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18120f2a0: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18120f2af: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18120f2bb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18120f2ca: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18120f30c: mov rax, r9
    rax = v2983;

    // 0x18120f30f: mov r15d, eax
    r15 = t5;

    // 0x18120f312: sub r15d, esi
    r15 = t5;

    // 0x18120f323: and r15d, ecx
    r15 = t6;

    // 0x18120f32b: mov rcx, rax
    rcx = v3107;

    // 0x18120f32e: mov r13, rax
    r13 = v3107;

    // 0x18120f331: shr rcx, 0x19
    rcx = t7;

    // 0x18120f335: mov rdx, rcx
    rdx = v3153;

    // 0x18120f33f: mov rcx, rsi
    rcx = v3065;

    // 0x18120f35b: seta r10b
    r10 = t8;

    // 0x18120f35f: lea r11d, [r10 + rdx]
    r11 = t9;

    // 0x18120f363: mov r9d, r11d
    r9 = t9;

    // 0x18120f366: sub r9d, ecx
    r9 = t9;

    // 0x18120f369: sub r9d, eax
    r9 = t9;

    // 0x18120f36c: mov r14d, r9d
    r14 = t9;

    // 0x18120f36f: shl r9, 0x19
    r9 = t10;

    // 0x18120f373: or r15, r9
    r15 = t11;

    // 0x18120f376: and r14d, ebx
    r14 = t12;

    // 0x18120f379: mov rdx, r13
    rdx = v3151;

    // 0x18120f383: shr rdx, 0x32
    rdx = t13;

    // 0x18120f3a3: sete r12b
    r12 = t14;

    // 0x18120f3a7: and r12d, r10d
    r12 = t15;

    // 0x18120f3b6: seta r10b
    r10 = t16;

    // 0x18120f3ba: or r10d, r12d
    r10 = t17;

    // 0x18120f3d6: add r10d, edx
    r10 = t18;

    // 0x18120f3d9: sub r10d, r14d
    r10 = t18;

    // 0x18120f3dc: shl r10, 0x32
    r10 = t19;

    // 0x18120f3ea: and r15, rax
    r15 = t20;

    // 0x18120f3ed: or r15, r10
    r15 = t21;

    // 0x18120f3fa: mov r10, r15
    r10 = v3472;

    // 0x18120f3fd: xor r10, r9
    r10 = t22;

    // 0x18120f400: imul r10, r9
    r10 = t23;

    // 0x18120f404: mov rcx, r10
    rcx = v3490;

    // 0x18120f407: shr rcx, 0x3c
    rcx = t24;

    // 0x18120f40b: mov rax, r10
    rax = v3490;

    // 0x18120f40e: shr rax, 0x20
    rax = t25;

    // 0x18120f412: shr rax, cl
    rax = t26;

    // 0x18120f41f: mov r14, r15
    r14 = v3472;

    // 0x18120f422: xor r14, r11
    r14 = t27;

    // 0x18120f425: imul r14, r11
    r14 = t28;

    // 0x18120f429: mov rcx, r14
    rcx = v3530;

    // 0x18120f42c: shr rcx, 0x3c
    rcx = t29;

    // 0x18120f430: mov r12, r14
    r12 = v3530;

    // 0x18120f433: shr r12, 0x20
    r12 = t30;

    // 0x18120f437: shr r12, cl
    r12 = t31;

    // 0x18120f43a: xor rax, r10
    rax = t32;

    // 0x18120f43d: imul rax, r9
    rax = t33;

    // 0x18120f441: xor r12, r14
    r12 = t34;

    // 0x18120f444: imul r12, r11
    r12 = t35;

    // 0x18120f448: xor r12, rax
    r12 = t36;

    // 0x18120f455: xor r10, r12
    r10 = t37;

    // 0x18120f462: mov r11, r15
    r11 = v3472;

    // 0x18120f465: xor r11, r9
    r11 = t38;

    // 0x18120f468: imul r11, r9
    r11 = t39;

    // 0x18120f46c: mov rcx, r11
    rcx = v3608;

    // 0x18120f46f: shr rcx, 0x3c
    rcx = t40;

    // 0x18120f473: mov r14, r11
    r14 = v3608;

    // 0x18120f476: shr r14, 0x20
    r14 = t41;

    // 0x18120f47a: shr r14, cl
    r14 = t42;

    // 0x18120f47d: xor r14, r11
    r14 = t43;

    // 0x18120f480: imul r14, r9
    r14 = t44;

    // 0x18120f484: xor r14, rax
    r14 = t45;

    // 0x18120f491: xor rcx, r14
    rcx = t46;

    // 0x18120f497: or rcx, r10
    rcx = t47;

    // 0x18120f49a: sete r9b
    r9 = t48;

    // 0x18120f4a8: mov r11, r15
    r11 = v3472;

    // 0x18120f4b2: xor r11, r10
    r11 = t49;

    // 0x18120f4b5: imul r11, r10
    r11 = t50;

    // 0x18120f4b9: mov rcx, r11
    rcx = v3702;

    // 0x18120f4bc: shr rcx, 0x3c
    rcx = t51;

    // 0x18120f4c0: mov r14, r11
    r14 = v3702;

    // 0x18120f4c3: shr r14, 0x20
    r14 = t52;

    // 0x18120f4c7: shr r14, cl
    r14 = t53;

    // 0x18120f4ca: xor r14, r11
    r14 = t54;

    // 0x18120f4cd: imul r14, r10
    r14 = t55;

    // 0x18120f4d1: xor r14, rax
    r14 = t56;

    // 0x18120f4e7: sete r10b
    r10 = t57;

    // 0x18120f4eb: and r10d, r9d
    r10 = t58;

    // 0x18120f4f2: imul rcx, r10
    rcx = t59;

    // 0x18120f4f6: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2998;

    // 0x18120f507: sub r8, rcx
    r8 = t60;

    // 0x18120f50a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3069;

    // 0x18120f511: add rdx, rcx
    rdx = t61;

    // 0x18120f514: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2896;

    // 0x18120f51c: add rdx, r8
    rdx = v3815;

    // 0x18120f52d: mov r14, qword ptr [rbp - 0x38]
    r14 = v2857;

    // 0x18120f547: imul rdi, r10
    rdi = t62;

    // 0x18120f54b: mov r12, r10
    r12 = v3764;

    // 0x18120f552: sub rcx, rdi
    rcx = t63;

    // 0x18120f558: add rdx, rdi
    rdx = t64;

    // 0x18120f55f: add rdx, rcx
    rdx = v3918;

    // 0x18120f59d: mov ecx, dword ptr [rbp - 0x30]
    rcx = t65;

    // 0x18120f5a0: xor rcx, rdi
    rcx = t66;

    // 0x18120f5a3: and rcx, rsi
    rcx = t67;

    // 0x18120f5b7: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2985;

    // 0x18120f5bb: mov rsi, rdx
    rsi = v4017;

    // 0x18120f5be: xor rsi, rdi
    rsi = t68;

    // 0x18120f5c1: imul rsi, rdi
    rsi = t69;

    // 0x18120f5c5: mov rcx, rsi
    rcx = v4028;

    // 0x18120f5c8: shr rcx, 0x3c
    rcx = t70;

    // 0x18120f5cc: mov r8, rsi
    r8 = v4028;

    // 0x18120f5cf: shr r8, 0x20
    r8 = t71;

    // 0x18120f5d3: shr r8, cl
    r8 = t72;

    // 0x18120f5d6: xor r8, rsi
    r8 = t73;

    // 0x18120f5d9: mov r11, r8
    r11 = v4057;

    // 0x18120f5e6: mov r9, rdx
    r9 = v4017;

    // 0x18120f5e9: xor r9, r8
    r9 = t74;

    // 0x18120f5ec: imul r9, r8
    r9 = t75;

    // 0x18120f5f0: mov rcx, r9
    rcx = v4077;

    // 0x18120f5f3: shr rcx, 0x3c
    rcx = t76;

    // 0x18120f5f7: mov rsi, r9
    rsi = v4077;

    // 0x18120f5fa: shr rsi, 0x20
    rsi = t77;

    // 0x18120f5fe: shr rsi, cl
    rsi = t78;

    // 0x18120f601: imul r11, rdi
    r11 = t79;

    // 0x18120f605: xor rsi, r9
    rsi = t80;

    // 0x18120f608: imul rsi, r8
    rsi = t81;

    // 0x18120f616: mov r8, rdx
    r8 = v4017;

    // 0x18120f619: xor r8, rdi
    r8 = t82;

    // 0x18120f61c: imul r8, rdi
    r8 = t83;

    // 0x18120f620: mov rcx, r8
    rcx = v4132;

    // 0x18120f623: shr rcx, 0x3c
    rcx = t84;

    // 0x18120f627: mov r10, r8
    r10 = v4132;

    // 0x18120f62a: shr r10, 0x20
    r10 = t85;

    // 0x18120f62e: shr r10, cl
    r10 = t86;

    // 0x18120f631: xor r10, r8
    r10 = t87;

    // 0x18120f634: imul r10, rdi
    r10 = t88;

    // 0x18120f638: xor r10, rsi
    r10 = t89;

    // 0x18120f645: xor r9, r10
    r9 = t90;

    // 0x18120f652: mov r8, rdx
    r8 = v4017;

    // 0x18120f655: mov rbx, rdx
    rbx = v4017;

    // 0x18120f658: xor r8, rdi
    r8 = t91;

    // 0x18120f65b: imul r8, rdi
    r8 = t92;

    // 0x18120f65f: mov rcx, r8
    rcx = v4201;

    // 0x18120f662: shr rcx, 0x3c
    rcx = t93;

    // 0x18120f666: mov r10, r8
    r10 = v4201;

    // 0x18120f669: shr r10, 0x20
    r10 = t94;

    // 0x18120f66d: shr r10, cl
    r10 = t95;

    // 0x18120f670: xor r10, r8
    r10 = t96;

    // 0x18120f673: imul r10, rdi
    r10 = t97;

    // 0x18120f677: xor r10, rsi
    r10 = t98;

    // 0x18120f684: xor rcx, r10
    rcx = t99;

    // 0x18120f6a5: add rdx, r13
    rdx = t100;

    // 0x18120f6a8: add rdx, rdi
    rdx = t101;

    // 0x18120f6b2: xor r11, rsi
    r11 = t102;

    // 0x18120f6c6: add rdi, r11
    rdi = t103;

    // 0x18120f6cc: or rcx, r9
    rcx = t104;

    // 0x18120f6cf: sete r8b
    r8 = t105;

    // 0x18120f6dd: mov r10, rbx
    r10 = v4192;

    // 0x18120f6e0: xor r10, r9
    r10 = t106;

    // 0x18120f6e3: imul r10, r9
    r10 = t107;

    // 0x18120f6e7: mov rcx, r10
    rcx = v4361;

    // 0x18120f6ea: shr rcx, 0x3c
    rcx = t108;

    // 0x18120f6ee: mov r11, r10
    r11 = v4361;

    // 0x18120f6f1: shr r11, 0x20
    r11 = t109;

    // 0x18120f6f5: shr r11, cl
    r11 = t110;

    // 0x18120f6f8: xor r11, r10
    r11 = t111;

    // 0x18120f6fb: imul r11, r9
    r11 = t112;

    // 0x18120f6ff: xor r11, rsi
    r11 = t113;

    // 0x18120f712: sete r10b
    r10 = t114;

    // 0x18120f720: mov r9, r15
    r9 = v3472;

    // 0x18120f723: xor r9, rsi
    r9 = t115;

    // 0x18120f726: imul r9, rsi
    r9 = t116;

    // 0x18120f72a: mov rcx, r9
    rcx = v4438;

    // 0x18120f72d: shr rcx, 0x3c
    rcx = t117;

    // 0x18120f731: mov rdx, r9
    rdx = v4438;

    // 0x18120f734: shr rdx, 0x20
    rdx = t118;

    // 0x18120f738: shr rdx, cl
    rdx = t119;

    // 0x18120f73b: and r10d, r8d
    r10 = t120;

    // 0x18120f742: xor rdx, r9
    rdx = t121;

    // 0x18120f745: imul rdx, rsi
    rdx = t122;

    // 0x18120f749: xor rdx, rax
    rdx = t123;

    // 0x18120f753: imul rdi, r10
    rdi = t124;

    // 0x18120f757: mov rcx, rdx
    rcx = v4497;

    // 0x18120f75a: sub rcx, rdi
    rcx = t125;

    // 0x18120f767: add rbx, rcx
    rbx = t126;

    // 0x18120f76a: imul rbx, r12
    rbx = t127;

    // 0x18120f76e: add rbx, rdi
    rbx = t128;

    // 0x18120f77b: mov r13, qword ptr [rbp - 0x98]
    r13 = v2805;

    // 0x18120f782: mov r9, r13
    r9 = v4553;

    // 0x18120f785: xor r9, rsi
    r9 = t129;

    // 0x18120f788: imul r9, rsi
    r9 = t130;

    // 0x18120f78c: mov rcx, r9
    rcx = v4564;

    // 0x18120f78f: shr rcx, 0x3c
    rcx = t131;

    // 0x18120f793: mov r8, r9
    r8 = v4564;

    // 0x18120f796: shr r8, 0x20
    r8 = t132;

    // 0x18120f79a: shr r8, cl
    r8 = t133;

    // 0x18120f7a7: mov r11, r13
    r11 = v4553;

    // 0x18120f7aa: xor r11, r10
    r11 = t134;

    // 0x18120f7ad: imul r11, r10
    r11 = t135;

    // 0x18120f7b1: mov rcx, r11
    rcx = v4604;

    // 0x18120f7b4: shr rcx, 0x3c
    rcx = t136;

    // 0x18120f7b8: mov rdi, r11
    rdi = v4604;

    // 0x18120f7bb: shr rdi, 0x20
    rdi = t137;

    // 0x18120f7bf: shr rdi, cl
    rdi = t138;

    // 0x18120f7c2: xor r8, r9
    r8 = t139;

    // 0x18120f7c5: imul r8, rsi
    r8 = t140;

    // 0x18120f7c9: xor rdi, r11
    rdi = t141;

    // 0x18120f7cc: imul rdi, r10
    rdi = t142;

    // 0x18120f7d0: xor r8, rdi
    r8 = t143;

    // 0x18120f7dd: xor rsi, r8
    rsi = t144;

    // 0x18120f7ea: mov r9, r13
    r9 = v4553;

    // 0x18120f7ed: xor r9, r8
    r9 = t145;

    // 0x18120f7f0: imul r9, r8
    r9 = t146;

    // 0x18120f7f4: mov rcx, r9
    rcx = v4682;

    // 0x18120f7f7: shr rcx, 0x3c
    rcx = t147;

    // 0x18120f7fb: mov r10, r9
    r10 = v4682;

    // 0x18120f7fe: shr r10, 0x20
    r10 = t148;

    // 0x18120f802: shr r10, cl
    r10 = t149;

    // 0x18120f805: xor r10, r9
    r10 = t150;

    // 0x18120f808: imul r10, r8
    r10 = t151;

    // 0x18120f80c: xor r10, rdi
    r10 = t152;

    // 0x18120f819: xor r8, r10
    r8 = t153;

    // 0x18120f826: mov r10, r13
    r10 = v4553;

    // 0x18120f829: xor r10, r9
    r10 = t154;

    // 0x18120f82c: imul r10, r9
    r10 = t155;

    // 0x18120f830: mov rcx, r10
    rcx = v4749;

    // 0x18120f833: shr rcx, 0x3c
    rcx = t156;

    // 0x18120f837: mov r11, r10
    r11 = v4749;

    // 0x18120f83a: shr r11, 0x20
    r11 = t157;

    // 0x18120f83e: shr r11, cl
    r11 = t158;

    // 0x18120f841: or r8, rsi
    r8 = t159;

    // 0x18120f844: xor r11, r10
    r11 = t160;

    // 0x18120f847: imul r11, r9
    r11 = t161;

    // 0x18120f84b: xor r11, rdi
    r11 = t162;

    // 0x18120f858: xor rcx, r11
    rcx = t163;

    // 0x18120f85e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2896;

    // 0x18120f872: sub r12, rbx
    r12 = t164;

    // 0x18120f879: or rcx, r8
    rcx = t165;

    // 0x18120f881: sete al
    rax = t166;

    // 0x18120f897: mov r8, r13
    r8 = v4553;

    // 0x18120f89a: xor r8, rdx
    r8 = t167;

    // 0x18120f89d: imul r8, rdx
    r8 = t168;

    // 0x18120f8a1: mov rcx, r8
    rcx = v4888;

    // 0x18120f8a4: shr rcx, 0x3c
    rcx = t169;

    // 0x18120f8a8: mov rsi, r8
    rsi = v4888;

    // 0x18120f8ab: shr rsi, 0x20
    rsi = t170;

    // 0x18120f8af: shr rsi, cl
    rsi = t171;

    // 0x18120f8b2: xor rsi, r8
    rsi = t172;

    // 0x18120f8b5: imul rsi, rdx
    rsi = t173;

    // 0x18120f8b9: xor rsi, rdi
    rsi = t174;

    // 0x18120f8c3: mov rcx, rsi
    rcx = v4928;

    // 0x18120f8c6: sub rcx, rbx
    rcx = t175;

    // 0x18120f8c9: sub rcx, r12
    rcx = v4948;

    // 0x18120f8d6: add rdx, rcx
    rdx = t176;

    // 0x18120f913: add rcx, rbx
    rcx = v4543;

    // 0x18120f920: sub r8, rcx
    r8 = t177;

    // 0x18120f958: mov rdx, r13
    rdx = v4553;

    // 0x18120f95b: mov r14d, edx
    r14 = t178;

    // 0x18120f95e: and r14d, esi
    r14 = t179;

    // 0x18120f961: lea edi, [rcx + r13]
    rdi = t180;

    // 0x18120f965: and edi, esi
    rdi = t181;

    // 0x18120f967: mov rax, r13
    rax = v4553;

    // 0x18120f96a: shr rax, 0x1f
    rax = t182;

    // 0x18120f96e: mov r10d, eax
    r10 = t183;

    // 0x18120f971: and r10d, esi
    r10 = t184;

    // 0x18120f974: mov r11, rcx
    r11 = v5105;

    // 0x18120f981: seta r9b
    r9 = t185;

    // 0x18120f985: add r11d, r9d
    r11 = t186;

    // 0x18120f988: add eax, r11d
    rax = t187;

    // 0x18120f98b: mov r14d, eax
    r14 = t187;

    // 0x18120f98e: shl rax, 0x1f
    rax = t188;

    // 0x18120f992: or rdi, rax
    rdi = t189;

    // 0x18120f995: mov rax, r13
    rax = v4553;

    // 0x18120f998: shr rax, 0x3e
    rax = t190;

    // 0x18120f9a0: add cl, al
    rcx = t191;

    // 0x18120f9a2: and r14d, esi
    r14 = t192;

    // 0x18120f9a8: seta al
    rax = t193;

    // 0x18120f9b2: sete r10b
    r10 = t194;

    // 0x18120f9b6: and r9b, r10b
    r9 = t195;

    // 0x18120f9b9: or r9b, al
    r9 = t196;

    // 0x18120f9bc: add r9b, cl
    r9 = t197;

    // 0x18120f9bf: movzx eax, r9b
    rax = t198;

    // 0x18120f9c3: shl rax, 0x3e
    rax = t199;

    // 0x18120f9d1: mov rdx, rdi
    rdx = v5208;

    // 0x18120f9d4: and rdx, rcx
    rdx = t200;

    // 0x18120f9d7: or rdx, rax
    rdx = t201;

    // 0x18120f9e4: mov r10, rdx
    r10 = v5310;

    // 0x18120f9e7: xor r10, rax
    r10 = t202;

    // 0x18120f9ea: imul r10, rax
    r10 = t203;

    // 0x18120f9ee: mov rcx, r10
    rcx = v5328;

    // 0x18120f9f1: shr rcx, 0x3c
    rcx = t204;

    // 0x18120f9f5: mov r9, r10
    r9 = v5328;

    // 0x18120f9f8: shr r9, 0x20
    r9 = t205;

    // 0x18120f9fc: shr r9, cl
    r9 = t206;

    // 0x18120f9ff: xor r9, r10
    r9 = t207;

    // 0x18120fa02: imul r9, rax
    r9 = t208;

    // 0x18120fa10: mov r10, rdx
    r10 = v5310;

    // 0x18120fa13: xor r10, rax
    r10 = t209;

    // 0x18120fa16: imul r10, rax
    r10 = t210;

    // 0x18120fa1a: mov rcx, r10
    rcx = v5379;

    // 0x18120fa1d: shr rcx, 0x3c
    rcx = t211;

    // 0x18120fa21: mov r11, r10
    r11 = v5379;

    // 0x18120fa24: shr r11, 0x20
    r11 = t212;

    // 0x18120fa28: shr r11, cl
    r11 = t213;

    // 0x18120fa2b: xor r11, r10
    r11 = t214;

    // 0x18120fa2e: imul r11, rax
    r11 = t215;

    // 0x18120fa32: xor r11, r9
    r11 = t216;

    // 0x18120fa3f: xor rax, r11
    rax = t217;

    // 0x18120fa42: mov rsi, rax
    rsi = v5428;

    // 0x18120fa56: mov r10, rdx
    r10 = v5310;

    // 0x18120fa59: xor r10, rax
    r10 = t218;

    // 0x18120fa5c: imul r10, rax
    r10 = t219;

    // 0x18120fa60: mov rcx, r10
    rcx = v5459;

    // 0x18120fa63: shr rcx, 0x3c
    rcx = t220;

    // 0x18120fa67: mov r11, r10
    r11 = v5459;

    // 0x18120fa6a: shr r11, 0x20
    r11 = t221;

    // 0x18120fa6e: shr r11, cl
    r11 = t222;

    // 0x18120fa71: xor r11, r10
    r11 = t223;

    // 0x18120fa74: imul r11, rax
    r11 = t224;

    // 0x18120fa78: xor r11, r9
    r11 = t225;

    // 0x18120fa85: xor rcx, r11
    rcx = t226;

    // 0x18120fa8f: mov rax, rsi
    rax = v5435;

    // 0x18120fa92: or rax, rcx
    rax = t227;

    // 0x18120fa95: sete r10b
    r10 = t228;

    // 0x18120faa3: mov r11, rdx
    r11 = v5310;

    // 0x18120faa6: mov rsi, rdx
    rsi = v5310;

    // 0x18120fab0: xor r11, rax
    r11 = t229;

    // 0x18120fab3: imul r11, rax
    r11 = t230;

    // 0x18120fab7: mov rcx, r11
    rcx = v5561;

    // 0x18120faba: shr rcx, 0x3c
    rcx = t231;

    // 0x18120fabe: mov r14, r11
    r14 = v5561;

    // 0x18120fac1: shr r14, 0x20
    r14 = t232;

    // 0x18120fac5: shr r14, cl
    r14 = t233;

    // 0x18120fac8: xor r14, r11
    r14 = t234;

    // 0x18120facb: imul r14, rax
    r14 = t235;

    // 0x18120facf: and r10b, byte ptr [rbp - 0x28]
    r10 = t236;

    // 0x18120fad3: xor r14, r9
    r14 = t237;

    // 0x18120fae2: xor rcx, r14
    rcx = t238;

    // 0x18120faec: sete al
    rax = t239;

    // 0x18120faef: mov rdx, rax
    rdx = v5642;

    // 0x18120fafc: mov r11, rsi
    r11 = v5541;

    // 0x18120faff: xor r11, rax
    r11 = t240;

    // 0x18120fb02: imul r11, rax
    r11 = t241;

    // 0x18120fb06: mov rcx, r11
    rcx = v5657;

    // 0x18120fb09: shr rcx, 0x3c
    rcx = t242;

    // 0x18120fb0d: mov rsi, r11
    rsi = v5657;

    // 0x18120fb10: shr rsi, 0x20
    rsi = t243;

    // 0x18120fb14: shr rsi, cl
    rsi = t244;

    // 0x18120fb1d: mov r13, rdx
    r13 = v5688;

    // 0x18120fb20: xor rsi, r11
    rsi = t245;

    // 0x18120fb23: imul rsi, rax
    rsi = t246;

    // 0x18120fb27: xor rsi, r9
    rsi = t247;

    // 0x18120fb31: mov rax, rsi
    rax = v5708;

    // 0x18120fb34: sub rax, rbx
    rax = t248;

    // 0x18120fb37: sub rax, r12
    rax = v5728;

    // 0x18120fb3a: sub rax, qword ptr [rbp - 0x20]
    rax = v5736;

    // 0x18120fb3e: sub rax, r8
    rax = v5744;

    // 0x18120fb4b: add r9, rax
    r9 = t249;

    // 0x18120fb58: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3050;

    // 0x18120fb5c: mov r14, rdi
    r14 = v5772;

    // 0x18120fb5f: xor r14, r11
    r14 = t250;

    // 0x18120fb62: imul r14, r11
    r14 = t251;

    // 0x18120fb66: mov rcx, r14
    rcx = v5783;

    // 0x18120fb69: shr rcx, 0x3c
    rcx = t252;

    // 0x18120fb6d: mov r10, r14
    r10 = v5783;

    // 0x18120fb70: shr r10, 0x20
    r10 = t253;

    // 0x18120fb74: shr r10, cl
    r10 = t254;

    // 0x18120fb81: mov rdx, rdi
    rdx = v5772;

    // 0x18120fb84: xor rdx, rsi
    rdx = t255;

    // 0x18120fb87: imul rdx, rsi
    rdx = t256;

    // 0x18120fb8b: mov rcx, rdx
    rcx = v5823;

    // 0x18120fb8e: shr rcx, 0x3c
    rcx = t257;

    // 0x18120fb92: mov rax, rdx
    rax = v5823;

    // 0x18120fb95: shr rax, 0x20
    rax = t258;

    // 0x18120fb99: shr rax, cl
    rax = t259;

    // 0x18120fb9c: xor r10, r14
    r10 = t260;

    // 0x18120fb9f: imul r10, r11
    r10 = t261;

    // 0x18120fba3: xor rax, rdx
    rax = t262;

    // 0x18120fba6: imul rax, rsi
    rax = t263;

    // 0x18120fbaa: xor rax, r10
    rax = t264;

    // 0x18120fbb7: xor rdx, rax
    rdx = t265;

    // 0x18120fbc4: mov rsi, rdi
    rsi = v5772;

    // 0x18120fbc7: xor rsi, rax
    rsi = t266;

    // 0x18120fbca: imul rsi, rax
    rsi = t267;

    // 0x18120fbce: mov rcx, rsi
    rcx = v5901;

    // 0x18120fbd1: shr rcx, 0x3c
    rcx = t268;

    // 0x18120fbd5: mov r11, rsi
    r11 = v5901;

    // 0x18120fbd8: shr r11, 0x20
    r11 = t269;

    // 0x18120fbdc: shr r11, cl
    r11 = t270;

    // 0x18120fbdf: xor r11, rsi
    r11 = t271;

    // 0x18120fbe2: imul r11, rax
    r11 = t272;

    // 0x18120fbe6: xor r11, r10
    r11 = t273;

    // 0x18120fbf3: xor rax, r11
    rax = t274;

    // 0x18120fbfa: mov r15, r13
    r15 = v5695;

    // 0x18120fbfd: or rax, rdx
    rax = t275;

    // 0x18120fc00: sete r11b
    r11 = t276;

    // 0x18120fc0e: mov rdx, rdi
    rdx = v5772;

    // 0x18120fc11: xor rdx, rax
    rdx = t277;

    // 0x18120fc14: imul rdx, rax
    rdx = t278;

    // 0x18120fc18: mov rcx, rdx
    rcx = v5983;

    // 0x18120fc1b: shr rcx, 0x3c
    rcx = t279;

    // 0x18120fc1f: mov rsi, rdx
    rsi = v5983;

    // 0x18120fc22: shr rsi, 0x20
    rsi = t280;

    // 0x18120fc26: shr rsi, cl
    rsi = t281;

    // 0x18120fc33: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4287;

    // 0x18120fc3a: mov r13, qword ptr [rbp - 0x10]
    r13 = v3829;

    // 0x18120fc42: and r11b, byte ptr [rbp - 0x28]
    r11 = t282;

    // 0x18120fc46: xor rsi, rdx
    rsi = t283;

    // 0x18120fc49: imul rsi, rax
    rsi = t284;

    // 0x18120fc4d: xor rsi, r10
    rsi = t285;

    // 0x18120fc5f: sete cl
    rcx = t286;

    // 0x18120fc62: mov rsi, rcx
    rsi = v6071;

    // 0x18120fc6f: mov rdx, rdi
    rdx = v5772;

    // 0x18120fc72: xor rdx, rax
    rdx = t287;

    // 0x18120fc75: imul rdx, rax
    rdx = t288;

    // 0x18120fc79: mov rcx, rdx
    rcx = v6086;

    // 0x18120fc7c: shr rcx, 0x3c
    rcx = t289;

    // 0x18120fc80: mov rdi, rdx
    rdi = v6086;

    // 0x18120fc83: shr rdi, 0x20
    rdi = t290;

    // 0x18120fc87: shr rdi, cl
    rdi = t291;

    // 0x18120fc90: xor rdi, rdx
    rdi = t292;

    // 0x18120fc93: imul rdi, rax
    rdi = t293;

    // 0x18120fc97: xor rdi, r10
    rdi = t294;

    // 0x18120fc9e: mov rax, rdi
    rax = v6135;

    // 0x18120fca1: sub rax, rbx
    rax = t295;

    // 0x18120fca4: sub rax, r12
    rax = v6155;

    // 0x18120fca7: sub rax, qword ptr [rbp - 0x20]
    rax = v6163;

    // 0x18120fcab: sub rax, r8
    rax = v6171;

    // 0x18120fcae: sub rax, r9
    rax = v6179;

    // 0x18120fcbb: add rcx, rax
    rcx = t296;

    // 0x18120fcbe: add rbx, qword ptr [rbp - 0xb8]
    rbx = t297;

    // 0x18120fcc5: add rbx, qword ptr [rbp - 0xd0]
    rbx = v6205;

    // 0x18120fccc: add rbx, r8
    rbx = v6213;

    // 0x18120fccf: add rbx, r9
    rbx = v6221;

    // 0x18120fcdc: add rax, rbx
    rax = t298;

    // 0x18120fce7: add rax, rcx
    rax = v6239;

    // 0x18120fcee: mov rax, qword ptr [rbp - 0x80]
    rax = v2818;

    // 0x18120fcf2: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3065;

    // 0x18120fcf9: sub rax, rcx
    rax = v6281;

    // 0x18120fcfc: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4816;

    // 0x18120fd00: mov r11, rbx
    r11 = v6293;

    // 0x18120fd03: mov r13, qword ptr [rbp - 0x18]
    r13 = v5088;

    // 0x18120fd07: or r11, r13
    r11 = v6297;

    // 0x18120fd0a: mov r8, qword ptr [rbp - 0x90]
    r8 = v4859;

    // 0x18120fd11: or r11, r8
    r11 = v6306;

    // 0x18120fd14: or r11, rsi
    r11 = v6117;

    // 0x18120fd17: mov rdi, r11
    rdi = v6315;

    // 0x18120fd1a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4468;

    // 0x18120fd1e: or rdi, rsi
    rdi = v6324;

    // 0x18120fd21: or rdi, r15
    rdi = v6326;

    // 0x18120fd24: mov r9, r15
    r9 = v5961;

    // 0x18120fd27: mov r14, qword ptr [rbp - 0x40]
    r14 = v3764;

    // 0x18120fd2b: or rdi, r14
    rdi = t299;

    // 0x18120fd32: imul rax, rdi
    rax = t300;

    // 0x18120fd36: add rax, rcx
    rax = v6362;

    // 0x18120fd47: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2857;

    // 0x18120fd5b: xor rax, qword ptr [rbp - 0x30]
    rax = t301;

    // 0x18120fd61: mov r12, rdi
    r12 = v6387;

    // 0x18120fd6a: shr rax, cl
    rax = t302;

    // 0x18120fd6d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2844;

    // 0x18120fd71: sub rdi, rax
    rdi = t303;

    // 0x18120fd74: mov rcx, rdi
    rcx = v6441;

    // 0x18120fd77: imul rcx, rsi
    rcx = t304;

    // 0x18120fd7b: add rax, rcx
    rax = t305;

    // 0x18120fd7e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2985;

    // 0x18120fd82: sub rsi, rax
    rsi = t306;

    // 0x18120fd85: imul rsi, r14
    rsi = t307;

    // 0x18120fd89: add rcx, rsi
    rcx = t308;

    // 0x18120fd8c: sub rdi, rcx
    rdi = t309;

    // 0x18120fd8f: mov rcx, rbx
    rcx = v6293;

    // 0x18120fd92: or rcx, r8
    rcx = v6306;

    // 0x18120fd95: mov rdx, rdi
    rdx = v6485;

    // 0x18120fd9c: mov rbx, rcx
    rbx = v6495;

    // 0x18120fdb0: mov rcx, r10
    rcx = v6523;

    // 0x18120fdb7: sub rcx, rax
    rcx = t310;

    // 0x18120fdba: sub rcx, rdx
    rcx = v6543;

    // 0x18120fdbd: sub rcx, rsi
    rcx = t311;

    // 0x18120fdc0: add rsi, rax
    rsi = t312;

    // 0x18120fdc3: sub rdi, rdx
    rdi = v6485;

    // 0x18120fdc6: add rsi, rdx
    rsi = v6567;

    // 0x18120fdd3: add rcx, r15
    rcx = t313;

    // 0x18120fdd6: mov rax, rcx
    rax = v6593;

    // 0x18120fddd: sub rdi, rax
    rdi = v6575;

    // 0x18120fde0: sub rcx, rax
    rcx = v6593;

    // 0x18120fde3: add rsi, rax
    rsi = v6583;

    // 0x18120fde6: mov r8, r9
    r8 = v6340;

    // 0x18120fded: sub rcx, rdi
    rcx = v6615;

    // 0x18120fdf0: add rsi, rdi
    rsi = v6623;

    // 0x18120fdf3: mov r9, qword ptr [rbp - 0x10]
    r9 = v6117;

    // 0x18120fdfb: add rsi, rcx
    rsi = v6645;

    // 0x18120fe0c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2950;

    // 0x18120fe10: imul rax, rcx
    rax = t314;

    // 0x18120fe14: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2909;

    // 0x18120fe1b: sub rcx, rdx
    rcx = t315;

    // 0x18120fe1e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4468;

    // 0x18120fe22: or rbx, rdi
    rbx = v6696;

    // 0x18120fe25: or rbx, r14
    rbx = t316;

    // 0x18120fe2c: imul rcx, rbx
    rcx = t317;

    // 0x18120fe30: add rcx, rdx
    rcx = t318;

    // 0x18120fe33: sub r10, rcx
    r10 = t319;

    // 0x18120fe36: add r10, r15
    r10 = t320;

    // 0x18120fe39: mov rsi, r10
    rsi = v6743;

    // 0x18120fe40: sub rax, rcx
    rax = t321;

    // 0x18120fe43: sub rax, rsi
    rax = v6757;

    // 0x18120fe46: sub r10, rsi
    r10 = v6743;

    // 0x18120fe49: add rsi, rcx
    rsi = v6727;

    // 0x18120fe50: mov rbx, r8
    rbx = v6631;

    // 0x18120fe5a: sub r10, rax
    r10 = v6773;

    // 0x18120fe5d: add rsi, rax
    rsi = v6781;

    // 0x18120fe64: add rsi, r10
    rsi = v6814;

    // 0x18120fe75: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3472;

    // 0x18120fe7c: mov r14, r8
    r14 = v6847;

    // 0x18120fe7f: xor r14, rax
    r14 = t322;

    // 0x18120fe82: imul r14, rax
    r14 = t323;

    // 0x18120fe86: mov rcx, r14
    rcx = v6858;

    // 0x18120fe89: shr rcx, 0x3c
    rcx = t324;

    // 0x18120fe8d: mov rsi, r14
    rsi = v6858;

    // 0x18120fe90: shr rsi, 0x20
    rsi = t325;

    // 0x18120fe94: shr rsi, cl
    rsi = t326;

    // 0x18120feb2: xor r8, r12
    r8 = t327;

    // 0x18120feb5: imul r8, r12
    r8 = t328;

    // 0x18120feb9: mov rcx, r8
    rcx = v6906;

    // 0x18120febc: shr rcx, 0x3c
    rcx = t329;

    // 0x18120fec0: mov r13, r8
    r13 = v6906;

    // 0x18120fec3: shr r13, 0x20
    r13 = t330;

    // 0x18120fec7: shr r13, cl
    r13 = t331;

    // 0x18120feca: xor rsi, r14
    rsi = t332;

    // 0x18120fecd: imul rsi, rax
    rsi = t333;

    // 0x18120fed1: xor r13, r8
    r13 = t334;

    // 0x18120fed4: imul r13, r12
    r13 = t335;

    // 0x18120fed8: xor r13, rsi
    r13 = t336;

    // 0x18120fee5: xor rcx, r13
    rcx = t337;

    // 0x18120fef2: add rax, rcx
    rax = t338;

    // 0x18120fef5: mov r14, rdi
    r14 = v6696;

    // 0x18120fef8: imul r14, rdx
    r14 = t339;

    // 0x18120fefc: mov r15d, eax
    r15 = t340;

    // 0x18120ff04: and r15d, esi
    r15 = t341;

    // 0x18120ff07: mov r9, qword ptr [rbp - 0x108]
    r9 = v3151;

    // 0x18120ff0e: lea ecx, [r9 + rax]
    rcx = t342;

    // 0x18120ff12: and ecx, esi
    rcx = t343;

    // 0x18120ff14: mov r12, rax
    r12 = v6975;

    // 0x18120ff17: shr r12, 0x19
    r12 = t344;

    // 0x18120ff1b: mov r13d, r12d
    r13 = t345;

    // 0x18120ff1e: and r13d, esi
    r13 = t346;

    // 0x18120ff2b: seta sil
    rsi = t347;

    // 0x18120ff39: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3997;

    // 0x18120ff40: mov r10, qword ptr [rbp - 0x118]
    r10 = v3930;

    // 0x18120ff4b: mov r8, qword ptr [rbp - 0x140]
    r8 = v3153;

    // 0x18120ff52: add r8d, esi
    r8 = t348;

    // 0x18120ff55: add r12d, r8d
    r12 = t349;

    // 0x18120ff58: and edi, r12d
    rdi = t350;

    // 0x18120ff5b: shl r12, 0x19
    r12 = t351;

    // 0x18120ff5f: or rcx, r12
    rcx = t352;

    // 0x18120ff62: shr rax, 0x32
    rax = t353;

    // 0x18120ff66: add eax, dword ptr [rbp - 0x138]
    rax = t354;

    // 0x18120ff72: seta r15b
    r15 = t355;

    // 0x18120ff80: sete r12b
    r12 = t356;

    // 0x18120ff84: and r12d, esi
    r12 = t357;

    // 0x18120ff87: or r12d, r15d
    r12 = t358;

    // 0x18120ff8a: add r12d, eax
    r12 = t359;

    // 0x18120ff97: and rcx, rax
    rcx = t360;

    // 0x18120ff9a: shl r12, 0x32
    r12 = t361;

    // 0x18120ff9e: or rcx, r12
    rcx = t362;

    // 0x18120ffab: imul rax, rcx
    rax = t363;

    // 0x18120ffaf: sub rdx, r14
    rdx = t364;

    // 0x18120ffb2: mov rcx, rdx
    rcx = v7216;

    // 0x18120ffb5: sub rcx, r9
    rcx = t365;

    // 0x18120ffb8: add rcx, rax
    rcx = t366;

    // 0x18120ffbb: imul rcx, qword ptr [rbp - 0x40]
    rcx = t367;

    // 0x18120ffc0: or r11, rbx
    r11 = v6793;

    // 0x18120ffc3: sub rdx, rcx
    rdx = t368;

    // 0x18120ffca: add r14, qword ptr [rbp - 0xa0]
    r14 = t369;

    // 0x18120ffd1: add r14, rcx
    r14 = t370;

    // 0x18120ffd4: add r14, rdx
    r14 = v7273;

    // 0x18120ffe5: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3011;

    // 0x18120ffec: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2998;

    // 0x18120fff0: sub rcx, rdi
    rcx = t371;

    // 0x18120fff3: sub rcx, rax
    rcx = t372;

    // 0x18120fff6: mov rdx, rcx
    rdx = v7310;

    // 0x181210003: add rcx, rdx
    rcx = t373;

    // 0x181210006: imul rcx, qword ptr [rbp - 0x50]
    rcx = t374;

    // 0x18121001b: add rbx, rcx
    rbx = t375;

    // 0x18121001e: mov rax, qword ptr [rbp - 0xd8]
    rax = v5624;

    // 0x181210025: or rax, qword ptr [rbp - 0xe8]
    rax = t376;

    // 0x18121002c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2805;

    // 0x181210033: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2909;

    // 0x18121003a: sub rcx, rdx
    rcx = t377;

    // 0x18121003d: or rax, qword ptr [rbp - 0xf0]
    rax = t378;

    // 0x181210044: setne al
    rax = t379;

    // 0x181210047: or al, byte ptr [rbp - 1]
    rax = t380;

    // 0x18121004a: movzx r8d, al
    r8 = t381;

    // 0x18121004e: mov r15, qword ptr [rbp - 0x18]
    r15 = v5088;

    // 0x18121005d: add r8, rdx
    r8 = v7371;

    // 0x181210060: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3037;

    // 0x181210067: mov rax, qword ptr [rbp - 0xa8]
    rax = v3997;

    // 0x18121006e: sub rcx, rax
    rcx = t382;

    // 0x181210071: imul rcx, qword ptr [rbp - 0x60]
    rcx = t383;

    // 0x181210076: add rcx, rax
    rcx = t384;

    // 0x181210080: mov r10, qword ptr [rbp - 0x58]
    r10 = v6523;

    // 0x181210084: sub r10, rcx
    r10 = t385;

    // 0x181210091: add r10, rax
    r10 = t386;

    // 0x18121009e: mov rax, qword ptr [rbp - 0xe0]
    rax = v5310;

    // 0x1812100a5: mov r9, rax
    r9 = v7486;

    // 0x1812100a8: xor r9, rdx
    r9 = t387;

    // 0x1812100ab: imul r9, rdx
    r9 = t388;

    // 0x1812100af: mov rcx, r9
    rcx = v7497;

    // 0x1812100b2: shr rcx, 0x3c
    rcx = t389;

    // 0x1812100b6: mov rsi, r9
    rsi = v7497;

    // 0x1812100b9: shr rsi, 0x20
    rsi = t390;

    // 0x1812100bd: shr rsi, cl
    rsi = t391;

    // 0x1812100c0: xor rsi, r9
    rsi = t392;

    // 0x1812100cd: xor rax, r9
    rax = t393;

    // 0x1812100d0: imul rax, r9
    rax = t394;

    // 0x1812100d4: mov rcx, rax
    rcx = v7542;

    // 0x1812100d7: shr rcx, 0x3c
    rcx = t395;

    // 0x1812100db: mov r11, rax
    r11 = v7542;

    // 0x1812100de: shr r11, 0x20
    r11 = t396;

    // 0x1812100e2: shr r11, cl
    r11 = t397;

    // 0x1812100e5: imul rsi, rdx
    rsi = t398;

    // 0x1812100e9: xor r11, rax
    r11 = t399;

    // 0x1812100ec: imul r11, r9
    r11 = t400;

    // 0x1812100f0: xor r11, rsi
    r11 = t401;

    // 0x1812100fd: xor rcx, r11
    rcx = t402;

    // 0x18121010a: add r9, rcx
    r9 = t403;

    // 0x18121010d: mov r13, r10
    r13 = v7476;

    // 0x181210114: mov esi, r9d
    rsi = t404;

    // 0x18121011c: and esi, eax
    rsi = t405;

    // 0x18121011e: mov rcx, rdi
    rcx = v7300;

    // 0x181210121: add edi, r9d
    rdi = t406;

    // 0x181210124: and edi, eax
    rdi = t407;

    // 0x181210126: mov r11, rcx
    r11 = v7631;

    // 0x18121012d: mov r15, r9
    r15 = v7604;

    // 0x181210130: shr r15, 0x1f
    r15 = t408;

    // 0x181210134: mov r12d, r15d
    r12 = t409;

    // 0x181210137: and r12d, eax
    r12 = t410;

    // 0x18121013e: seta dl
    rdx = t411;

    // 0x181210141: add r11d, edx
    r11 = t412;

    // 0x181210144: add r15d, r11d
    r15 = t413;

    // 0x181210147: and eax, r15d
    rax = t414;

    // 0x18121014a: shl r15, 0x1f
    r15 = t415;

    // 0x18121014e: or rdi, r15
    rdi = t416;

    // 0x181210155: shr r9, 0x3e
    r9 = t417;

    // 0x181210159: add r9b, cl
    r9 = v7743;

    // 0x18121015f: mov r12, qword ptr [rbp - 0x150]
    r12 = v2673;

    // 0x181210166: mov rax, qword ptr [rbp - 0x20]
    rax = v6262;

    // 0x18121016e: mov rax, qword ptr [rbp - 0x80]
    rax = v6366;

    // 0x181210177: mov rax, qword ptr [rbp - 0x48]
    rax = v6659;

    // 0x181210180: mov rax, qword ptr [rbp - 0x30]
    rax = v6826;

    // 0x1812101a4: seta al
    rax = t418;

    // 0x1812101ae: sete bl
    rbx = t419;

    // 0x1812101b1: and dl, bl
    rdx = t420;

    // 0x1812101b3: or dl, al
    rdx = t421;

    // 0x1812101b5: add dl, r9b
    rdx = t422;

    // 0x1812101c2: and rdi, rax
    rdi = t423;

    // 0x1812101c5: movzx eax, dl
    rax = t424;

    // 0x1812101c8: shl rax, 0x3e
    rax = t425;

    // 0x1812101cc: or rdi, rax
    rdi = t426;

    // 0x1812101d9: imul rax, rdi
    rax = t427;

    // 0x1812101dd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7445;

    // 0x1812101e4: add rcx, r13
    rcx = v7919;

    // 0x1812101e7: sub r10, r13
    r10 = v7476;

    // 0x1812101ea: sub rax, rcx
    rax = t428;

    // 0x1812101ed: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6631;

    // 0x1812101f8: sub r10, rax
    r10 = v7929;

    // 0x1812101fb: add rax, rcx
    rax = v7921;

    // 0x1812101fe: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6117;

    // 0x181210206: add rax, r10
    rax = v7959;

    // 0x181210211: mov r11, qword ptr [rbp - 0x130]
    r11 = v4306;

    // 0x181210218: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4497;

    // 0x18121021f: sub rcx, r11
    rcx = t429;

    // 0x18121022c: add rax, rcx
    rax = t430;

    // 0x18121023d: imul rax, qword ptr [rbp - 0x40]
    rax = t431;

    // 0x181210242: lea rdi, [r11 + rax]
    rdi = t432;

    // 0x181210246: neg rdi
    rdi = t433;

    // 0x181210249: mov rcx, rdi
    rcx = v8029;

    // 0x18121024c: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2792;

    // 0x181210253: sub rcx, r9
    rcx = t434;

    // 0x181210260: add rdx, rcx
    rdx = t435;

    // 0x181210263: mov r14, qword ptr [rbp - 0x158]
    r14 = v2831;

    // 0x18121026d: add rsi, rcx
    rsi = t436;

    // 0x181210270: mov r15, qword ptr [rbp - 0x68]
    r15 = v6495;

    // 0x181210278: sub rsi, rdx
    rsi = v8069;

    // 0x181210285: add rcx, rsi
    rcx = t437;

    // 0x181210288: sub rdi, rdx
    rdi = v8029;

    // 0x18121028b: add rdi, qword ptr [rbp - 0xf8]
    rdi = t438;

    // 0x181210292: mov rsi, rcx
    rsi = v8093;

    // 0x181210295: mov r10, qword ptr [rbp - 0x18]
    r10 = v5088;

    // 0x18121029d: sub rdi, rsi
    rdi = v8109;

    // 0x1812102aa: add r8, rdi
    r8 = t439;

    // 0x1812102ad: mov rdi, r11
    rdi = v7992;

    // 0x1812102b0: add rdi, r9
    rdi = t440;

    // 0x1812102b3: add rdi, rax
    rdi = t441;

    // 0x1812102b6: add rdi, rdx
    rdi = v8153;

    // 0x1812102b9: sub rcx, rsi
    rcx = v8093;

    // 0x1812102bc: add rdi, rsi
    rdi = v8161;

    // 0x1812102c3: sub rcx, r8
    rcx = v8169;

    // 0x1812102c6: add rdi, r8
    rdi = v8177;

    // 0x1812102d3: add rax, rdi
    rax = t442;

    // 0x1812102da: add rax, rcx
    rax = v8207;

    // 0x1812102ef: add rcx, qword ptr [rbp - 0x120]
    rcx = t443;

    // 0x181210308: mov r11, qword ptr [rbp - 0x70]
    r11 = v4468;

    // 0x18121030c: imul rax, r11
    rax = t444;

    // 0x181210310: add rax, r14
    rax = t445;

    // 0x181210313: sub r14, rcx
    r14 = v8059;

    // 0x181210323: add r14, qword ptr [rbp - 0x28]
    r14 = t446;

    // 0x18121032b: sub r14, rsi
    r14 = v8286;

    // 0x181210338: add rdi, r14
    rdi = t447;

    // 0x18121033b: add rcx, r9
    rcx = v8039;

    // 0x18121033e: add rcx, rsi
    rcx = v8316;

    // 0x181210352: add rdx, rdi
    rdx = v8334;

    // 0x181210367: imul rcx, r11
    rcx = t448;

    // 0x181210375: add rdx, rcx
    rdx = t449;

    // 0x181210378: imul rdx, qword ptr [rbp - 0x40]
    rdx = t450;

    // 0x18121037d: sub rcx, rdx
    rcx = t451;

    // 0x18121038a: add rsi, rcx
    rsi = t452;

    // 0x181210391: sub rcx, rsi
    rcx = v8385;

    // 0x18121039e: add rdi, rcx
    rdi = t453;

    // 0x1812103a5: sub rcx, rdi
    rcx = v8407;

    // 0x1812103b2: add r8, rcx
    r8 = t454;

    // 0x1812103b9: sub rcx, r8
    rcx = v8429;

    // 0x1812103c6: add r9, rcx
    r9 = t455;

    // 0x1812103cd: add rax, rdx
    rax = t456;

    // 0x1812103d0: add rax, rsi
    rax = v8473;

    // 0x1812103d3: add rax, rdi
    rax = v8481;

    // 0x1812103d6: add rax, r8
    rax = v8489;

    // 0x1812103d9: add rax, r9
    rax = v8497;

    // 0x1812103e6: add rcx, rax
    rcx = t457;

    // 0x1812103e9: add rcx, qword ptr [rbp - 0x20]
    rcx = t458;

    // 0x1812103f4: pop rbp
    rbp = v2057;

    // 0x1803d2e57: mov rsp, r12
    rsp = v7766;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7781;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7794;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7807;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7281;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7352;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7421;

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
    rax = v7973;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18010faec: mov r13, r9
    r13 = v8585;

    // 0x18010faef: mov rbx, r8
    rbx = v8563;

    // 0x18010faf2: mov rbp, rdx
    rbp = v8573;

    // 0x18010faf5: mov r8, rcx
    r8 = v8571;

    // 0x18010faf8: mov r12, qword ptr [rsp + 0xa8]
    r12 = v6014;

    // 0x18010fb00: shl r8, 0x17
    r8 = t459;

    // 0x18010fb04: or r8, qword ptr [rsp + 0xa0]
    r8 = t460;

    // 0x18010fb0c: movabs rax, 0x94d049bb133111eb
    rax = 0x94d049bb133111eb;

    // 0x18010fb16: mov r14, r8
    r14 = v8756;

    // 0x18010fb19: imul r14, rax
    r14 = t461;

    // 0x18010fb1d: mov rdx, r14
    rdx = v8767;

    // 0x18010fb20: shr rdx, 0x20
    rdx = t462;

    // 0x18010fb24: mov rcx, r14
    rcx = v8767;

    // 0x18010fb27: shr rcx, 0x3c
    rcx = t463;

    // 0x18010fb2b: shr rdx, cl
    rdx = t464;

    // 0x18010fb37: xor r14, rdx
    r14 = t465;

    // 0x18010fb3a: imul r14, rax
    r14 = t466;

    // 0x18010fb3e: xor r14, r8
    r14 = t467;

    // 0x18010fb5f: mov rdi, qword ptr [rbp + 8]
    rdi = 0x0;

    // 0x18010fc23: imul r15, r14
    r15 = t468;

    // 0x18010fc27: xor r15, r8
    r15 = t469;

    // 0x18010fc2a: xor r15, rdx
    r15 = t470;

    // 0x18010fc2d: imul rcx, r14
    rcx = t471;

    // 0x18010fc38: sub rsi, rcx
    rsi = t472;

    // 0x18010fc3b: mov r14, r12
    r14 = v8747;

    // 0x18010fc3e: mov rcx, r15
    rcx = v8860;

    // 0x18010fc41: mov rdx, r14
    rdx = v8881;

    // 0x18010fc44: call rsi
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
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
    *(uint8_t*)0x7fff001fee7f = t480;
    *(uint8_t*)0x7fff001fee7e = t481;
    *(uint8_t*)0x7fff001fee7d = t482;
    *(uint8_t*)0x7fff001fee7c = t483;
    *(uint8_t*)0x7fff001fee7b = t484;
    *(uint8_t*)0x7fff001fee7a = t485;
    *(uint8_t*)0x7fff001fee79 = t486;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t487;
    *(uint8_t*)0x7fff001fee26 = t488;
    *(uint8_t*)0x7fff001fee25 = t489;
    *(uint8_t*)0x7fff001fee24 = t490;
    *(uint8_t*)0x7fff001fee23 = t491;
    *(uint8_t*)0x7fff001fee22 = t492;
    *(uint8_t*)0x7fff001fee21 = t493;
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
    *(uint8_t*)0x7fff001feebf = t494;
    *(uint8_t*)0x7fff001feebe = t495;
    *(uint8_t*)0x7fff001feebd = t496;
    *(uint8_t*)0x7fff001feebc = t497;
    *(uint8_t*)0x7fff001feebb = t498;
    *(uint8_t*)0x7fff001feeba = t499;
    *(uint8_t*)0x7fff001feeb9 = t500;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t501;
    *(uint8_t*)0x7fff001feec6 = t502;
    *(uint8_t*)0x7fff001feec5 = t503;
    *(uint8_t*)0x7fff001feec4 = t504;
    *(uint8_t*)0x7fff001feec3 = t505;
    *(uint8_t*)0x7fff001feec2 = t506;
    *(uint8_t*)0x7fff001feec1 = t507;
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
    *(uint8_t*)0x7fff001feee7 = t508;
    *(uint8_t*)0x7fff001feee6 = t509;
    *(uint8_t*)0x7fff001feee5 = t510;
    *(uint8_t*)0x7fff001feee4 = t511;
    *(uint8_t*)0x7fff001feee3 = t512;
    *(uint8_t*)0x7fff001feee2 = t513;
    *(uint8_t*)0x7fff001feee1 = t514;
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
    *(uint8_t*)0x7fff001feeff = t515;
    *(uint8_t*)0x7fff001feefe = t516;
    *(uint8_t*)0x7fff001feefd = t517;
    *(uint8_t*)0x7fff001feefc = t518;
    *(uint8_t*)0x7fff001feefb = t519;
    *(uint8_t*)0x7fff001feefa = t520;
    *(uint8_t*)0x7fff001feef9 = t521;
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
    *(uint8_t*)0x7fff001fef0f = t522;
    *(uint8_t*)0x7fff001fef0e = t523;
    *(uint8_t*)0x7fff001fef0d = t524;
    *(uint8_t*)0x7fff001fef0c = t525;
    *(uint8_t*)0x7fff001fef0b = t526;
    *(uint8_t*)0x7fff001fef0a = t527;
    *(uint8_t*)0x7fff001fef09 = t528;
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
    *(uint8_t*)0x7fff001fef37 = t529;
    *(uint8_t*)0x7fff001fef36 = t530;
    *(uint8_t*)0x7fff001fef35 = t531;
    *(uint8_t*)0x7fff001fef34 = t532;
    *(uint8_t*)0x7fff001fef33 = t533;
    *(uint8_t*)0x7fff001fef32 = t534;
    *(uint8_t*)0x7fff001fef31 = t535;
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
    *(uint8_t*)0x7fff001fef67 = t536;
    *(uint8_t*)0x7fff001fef66 = t537;
    *(uint8_t*)0x7fff001fef65 = t538;
    *(uint8_t*)0x7fff001fef64 = t539;
    *(uint8_t*)0x7fff001fef63 = t540;
    *(uint8_t*)0x7fff001fef62 = t541;
    *(uint8_t*)0x7fff001fef61 = t542;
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
    *(uint8_t*)0x7fff001fef7f = t543;
    *(uint8_t*)0x7fff001fef7e = t544;
    *(uint8_t*)0x7fff001fef7d = t545;
    *(uint8_t*)0x7fff001fef7c = t546;
    *(uint8_t*)0x7fff001fef7b = t547;
    *(uint8_t*)0x7fff001fef7a = t548;
    *(uint8_t*)0x7fff001fef79 = t549;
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
    *(uint8_t*)0x7fff001fefbf = t550;
    *(uint8_t*)0x7fff001fefbe = t551;
    *(uint8_t*)0x7fff001fefbd = t552;
    *(uint8_t*)0x7fff001fefbc = t553;
    *(uint8_t*)0x7fff001fefbb = t554;
    *(uint8_t*)0x7fff001fefba = t555;
    *(uint8_t*)0x7fff001fefb9 = t556;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a8eed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181071472: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181071483: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18120f1d1: push rbp
    *(uint8_t*)0x7fff001fee37 = t550;
    *(uint8_t*)0x7fff001fee36 = t551;
    *(uint8_t*)0x7fff001fee35 = t552;
    *(uint8_t*)0x7fff001fee34 = t553;
    *(uint8_t*)0x7fff001fee33 = t554;
    *(uint8_t*)0x7fff001fee32 = t555;
    *(uint8_t*)0x7fff001fee31 = t556;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18120f1e0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xe7;
    *(uint8_t*)0x7fff001fed7e = 0x1c;
    *(uint8_t*)0x7fff001fed7d = 0x17;
    *(uint8_t*)0x7fff001fed7c = 0x93;
    *(uint8_t*)0x7fff001fed7b = 0xb2;
    *(uint8_t*)0x7fff001fed7a = 0x82;
    *(uint8_t*)0x7fff001fed79 = 0xd3;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x18120f1ec: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t557;
    *(uint8_t*)0x7fff001fed9e = t558;
    *(uint8_t*)0x7fff001fed9d = t559;
    *(uint8_t*)0x7fff001fed9c = t560;
    *(uint8_t*)0x7fff001fed9b = t561;
    *(uint8_t*)0x7fff001fed9a = t562;
    *(uint8_t*)0x7fff001fed99 = t563;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x18120f1f8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t564;
    *(uint8_t*)0x7fff001fedb6 = t565;
    *(uint8_t*)0x7fff001fedb5 = t566;
    *(uint8_t*)0x7fff001fedb4 = t567;
    *(uint8_t*)0x7fff001fedb3 = t568;
    *(uint8_t*)0x7fff001fedb2 = t569;
    *(uint8_t*)0x7fff001fedb1 = t570;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x18120f201: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v2831;

    // 0x18120f20d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t571;
    *(uint8_t*)0x7fff001fedde = t572;
    *(uint8_t*)0x7fff001feddd = t573;
    *(uint8_t*)0x7fff001feddc = t574;
    *(uint8_t*)0x7fff001feddb = t575;
    *(uint8_t*)0x7fff001fedda = t576;
    *(uint8_t*)0x7fff001fedd9 = t577;
    *(uint64_t*)0x7fff001fedd8 = v2844;

    // 0x18120f232: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdd16c39115f6978a;

    // 0x18120f235: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x84;
    *(uint8_t*)0x7fff001fedfe = 0x76;
    *(uint8_t*)0x7fff001fedfd = 0x1e;
    *(uint8_t*)0x7fff001fedfc = 0xc9;
    *(uint8_t*)0x7fff001fedfb = 0x9c;
    *(uint8_t*)0x7fff001fedfa = 0x5f;
    *(uint8_t*)0x7fff001fedf9 = 0x98;
    *(uint64_t*)0x7fff001fedf8 = v2857;

    // 0x18120f23d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2896;

    // 0x18120f249: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t578;
    *(uint8_t*)0x7fff001fed86 = t579;
    *(uint8_t*)0x7fff001fed85 = t580;
    *(uint8_t*)0x7fff001fed84 = t581;
    *(uint8_t*)0x7fff001fed83 = t582;
    *(uint8_t*)0x7fff001fed82 = t583;
    *(uint8_t*)0x7fff001fed81 = t584;
    *(uint64_t*)0x7fff001fed80 = v2909;

    // 0x18120f272: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t585;
    *(uint8_t*)0x7fff001fedd6 = t586;
    *(uint8_t*)0x7fff001fedd5 = t587;
    *(uint8_t*)0x7fff001fedd4 = t588;
    *(uint8_t*)0x7fff001fedd3 = t589;
    *(uint8_t*)0x7fff001fedd2 = t590;
    *(uint8_t*)0x7fff001fedd1 = t591;
    *(uint64_t*)0x7fff001fedd0 = v2950;

    // 0x18120f290: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t592;
    *(uint8_t*)0x7fff001fedee = t593;
    *(uint8_t*)0x7fff001feded = t594;
    *(uint8_t*)0x7fff001fedec = t595;
    *(uint8_t*)0x7fff001fedeb = t596;
    *(uint8_t*)0x7fff001fedea = t597;
    *(uint8_t*)0x7fff001fede9 = t598;
    *(uint64_t*)0x7fff001fede8 = v2985;

    // 0x18120f29c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2998;

    // 0x18120f2a8: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t599;
    *(uint8_t*)0x7fff001fecee = t600;
    *(uint8_t*)0x7fff001feced = t601;
    *(uint8_t*)0x7fff001fecec = t602;
    *(uint8_t*)0x7fff001feceb = t603;
    *(uint8_t*)0x7fff001fecea = t604;
    *(uint8_t*)0x7fff001fece9 = t605;
    *(uint64_t*)0x7fff001fece8 = v3011;

    // 0x18120f2b7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t606;
    *(uint8_t*)0x7fff001fee06 = t607;
    *(uint8_t*)0x7fff001fee05 = t608;
    *(uint8_t*)0x7fff001fee04 = t609;
    *(uint8_t*)0x7fff001fee03 = t610;
    *(uint8_t*)0x7fff001fee02 = t611;
    *(uint8_t*)0x7fff001fee01 = t612;
    *(uint64_t*)0x7fff001fee00 = v3024;

    // 0x18120f2c3: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3037;

    // 0x18120f2d2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t613;
    *(uint8_t*)0x7fff001fede6 = t614;
    *(uint8_t*)0x7fff001fede5 = t615;
    *(uint8_t*)0x7fff001fede4 = t616;
    *(uint8_t*)0x7fff001fede3 = t617;
    *(uint8_t*)0x7fff001fede2 = t618;
    *(uint8_t*)0x7fff001fede1 = t619;
    *(uint64_t*)0x7fff001fede0 = v3050;

    // 0x18120f2f1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3069;

    // 0x18120f30f: mov r15d, eax
    *(bytes<0>*)<sym> = t620;

    // 0x18120f323: and r15d, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x18120f338: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t622;
    *(uint8_t*)0x7fff001fecf6 = t623;
    *(uint8_t*)0x7fff001fecf5 = t624;
    *(uint8_t*)0x7fff001fecf4 = t625;
    *(uint8_t*)0x7fff001fecf3 = t626;
    *(uint8_t*)0x7fff001fecf2 = t627;
    *(uint8_t*)0x7fff001fecf1 = t628;
    *(uint64_t*)0x7fff001fecf0 = v3153;

    // 0x18120f342: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3065;

    // 0x18120f34f: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18120f358: cmp r9d, r15d
    *(bytes<0>*)<sym> = t629;

    // 0x18120f35f: lea r11d, [r10 + rdx]
    *(bytes<0>*)<sym> = t630;

    // 0x18120f376: and r14d, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x18120f37c: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t632;
    *(uint8_t*)0x7fff001fed2e = t633;
    *(uint8_t*)0x7fff001fed2d = t634;
    *(uint8_t*)0x7fff001fed2c = t635;
    *(uint8_t*)0x7fff001fed2b = t636;
    *(uint8_t*)0x7fff001fed2a = t637;
    *(uint8_t*)0x7fff001fed29 = t638;
    *(uint64_t*)0x7fff001fed28 = v3151;

    // 0x18120f387: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t639;
    *(uint8_t*)0x7fff001fecfe = t640;
    *(uint8_t*)0x7fff001fecfd = t641;
    *(uint8_t*)0x7fff001fecfc = t642;
    *(uint8_t*)0x7fff001fecfb = t643;
    *(uint8_t*)0x7fff001fecfa = t644;
    *(uint8_t*)0x7fff001fecf9 = t645;
    *(uint64_t*)0x7fff001fecf8 = v3284;

    // 0x18120f392: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x18120f39c: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = t631;

    // 0x18120f3a7: and r12d, r10d
    *(bytes<0>*)<sym> = t646;

    // 0x18120f3b3: cmp ecx, r14d
    *(bytes<0>*)<sym> = t647;

    // 0x18120f3ba: or r10d, r12d
    *(bytes<0>*)<sym> = t648;

    // 0x18120f3c3: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18120f3d6: add r10d, edx
    *(bytes<0>*)<sym> = t649;

    // 0x18120f4ab: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t650;
    *(uint8_t*)0x7fff001fed6e = t651;
    *(uint8_t*)0x7fff001fed6d = t652;
    *(uint8_t*)0x7fff001fed6c = t653;
    *(uint8_t*)0x7fff001fed6b = t654;
    *(uint8_t*)0x7fff001fed6a = t655;
    *(uint8_t*)0x7fff001fed69 = t656;
    *(uint64_t*)0x7fff001fed68 = v3472;

    // 0x18120f4de: cmp r14, rcx
    *(bytes<0>*)<sym> = t657;

    // 0x18120f4eb: and r10d, r9d
    *(bytes<0>*)<sym> = t658;

    // 0x18120f51f: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t659;
    *(uint8_t*)0x7fff001fee26 = t660;
    *(uint8_t*)0x7fff001fee25 = t661;
    *(uint8_t*)0x7fff001fee24 = t662;
    *(uint8_t*)0x7fff001fee23 = t663;
    *(uint8_t*)0x7fff001fee22 = t664;
    *(uint8_t*)0x7fff001fee21 = t665;
    *(uint64_t*)0x7fff001fee20 = v3829;

    // 0x18120f54e: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t666;
    *(uint8_t*)0x7fff001fedf6 = t667;
    *(uint8_t*)0x7fff001fedf5 = t668;
    *(uint8_t*)0x7fff001fedf4 = t669;
    *(uint8_t*)0x7fff001fedf3 = t670;
    *(uint8_t*)0x7fff001fedf2 = t671;
    *(uint8_t*)0x7fff001fedf1 = t672;
    *(uint64_t*)0x7fff001fedf0 = v3764;

    // 0x18120f562: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t673;
    *(uint8_t*)0x7fff001fed1e = t674;
    *(uint8_t*)0x7fff001fed1d = t675;
    *(uint8_t*)0x7fff001fed1c = t676;
    *(uint8_t*)0x7fff001fed1b = t677;
    *(uint8_t*)0x7fff001fed1a = t678;
    *(uint8_t*)0x7fff001fed19 = t679;
    *(uint64_t*)0x7fff001fed18 = v3930;

    // 0x18120f59d: mov ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t680;

    // 0x18120f5a6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t681;
    *(uint8_t*)0x7fff001fed8e = t682;
    *(uint8_t*)0x7fff001fed8d = t683;
    *(uint8_t*)0x7fff001fed8c = t684;
    *(uint8_t*)0x7fff001fed8b = t685;
    *(uint8_t*)0x7fff001fed8a = t686;
    *(uint8_t*)0x7fff001fed89 = t687;
    *(uint64_t*)0x7fff001fed88 = v3997;

    // 0x18120f694: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xac;
    *(uint8_t*)0x7fff001fed36 = 0xb;
    *(uint8_t*)0x7fff001fed35 = 0x24;
    *(uint8_t*)0x7fff001fed34 = 0x94;
    *(uint8_t*)0x7fff001fed33 = 0x50;
    *(uint8_t*)0x7fff001fed32 = 0x15;
    *(uint8_t*)0x7fff001fed31 = 0x51;
    *(uint64_t*)0x7fff001fed30 = v4259;

    // 0x18120f6ab: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t688;
    *(uint8_t*)0x7fff001fed96 = t689;
    *(uint8_t*)0x7fff001fed95 = t690;
    *(uint8_t*)0x7fff001fed94 = t691;
    *(uint8_t*)0x7fff001fed93 = t692;
    *(uint8_t*)0x7fff001fed92 = t693;
    *(uint8_t*)0x7fff001fed91 = t694;
    *(uint64_t*)0x7fff001fed90 = v4287;

    // 0x18120f6b5: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t695;
    *(uint8_t*)0x7fff001fed06 = t696;
    *(uint8_t*)0x7fff001fed05 = t697;
    *(uint8_t*)0x7fff001fed04 = t698;
    *(uint8_t*)0x7fff001fed03 = t699;
    *(uint8_t*)0x7fff001fed02 = t700;
    *(uint8_t*)0x7fff001fed01 = t701;
    *(uint64_t*)0x7fff001fed00 = v4306;

    // 0x18120f70f: cmp r11, rcx
    *(bytes<0>*)<sym> = t702;

    // 0x18120f73b: and r10d, r8d
    *(bytes<0>*)<sym> = t703;

    // 0x18120f73e: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t704;
    *(uint8_t*)0x7fff001fedc6 = t705;
    *(uint8_t*)0x7fff001fedc5 = t706;
    *(uint8_t*)0x7fff001fedc4 = t707;
    *(uint8_t*)0x7fff001fedc3 = t708;
    *(uint8_t*)0x7fff001fedc2 = t709;
    *(uint8_t*)0x7fff001fedc1 = t710;
    *(uint64_t*)0x7fff001fedc0 = v4468;

    // 0x18120f74c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t711;
    *(uint8_t*)0x7fff001fed0e = t712;
    *(uint8_t*)0x7fff001fed0d = t713;
    *(uint8_t*)0x7fff001fed0c = t714;
    *(uint8_t*)0x7fff001fed0b = t715;
    *(uint8_t*)0x7fff001fed0a = t716;
    *(uint8_t*)0x7fff001fed09 = t717;
    *(uint64_t*)0x7fff001fed08 = v4497;

    // 0x18120f864: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4816;

    // 0x18120f886: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4859;

    // 0x18120f8bc: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t718;
    *(uint8_t*)0x7fff001fed16 = t719;
    *(uint8_t*)0x7fff001fed15 = t720;
    *(uint8_t*)0x7fff001fed14 = t721;
    *(uint8_t*)0x7fff001fed13 = t722;
    *(uint8_t*)0x7fff001fed12 = t723;
    *(uint8_t*)0x7fff001fed11 = t724;
    *(uint64_t*)0x7fff001fed10 = v4928;

    // 0x18120f8dd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4974;

    // 0x18120f8eb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xba3c1f1414b238c7;

    // 0x18120f8ee: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18120f8fe: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xba3c1f1414b238c8;

    // 0x18120f905: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18120f90c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5029;

    // 0x18120f946: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5088;

    // 0x18120f95b: mov r14d, edx
    *(bytes<0>*)<sym> = t725;

    // 0x18120f95e: and r14d, esi
    *(bytes<0>*)<sym> = t726;

    // 0x18120f961: lea edi, [rcx + r13]
    *(bytes<0>*)<sym> = t727;

    // 0x18120f965: and edi, esi
    *(bytes<0>*)<sym> = t728;

    // 0x18120f96e: mov r10d, eax
    *(bytes<0>*)<sym> = t729;

    // 0x18120f971: and r10d, esi
    *(bytes<0>*)<sym> = t730;

    // 0x18120f97e: cmp r14d, edi
    *(bytes<0>*)<sym> = t731;

    // 0x18120f985: add r11d, r9d
    *(bytes<0>*)<sym> = t732;

    // 0x18120f988: add eax, r11d
    *(bytes<0>*)<sym> = t733;

    // 0x18120f9a2: and r14d, esi
    *(bytes<0>*)<sym> = t734;

    // 0x18120f9a5: cmp r10d, r14d
    *(bytes<0>*)<sym> = t735;

    // 0x18120f9ab: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t736;

    // 0x18120f9bf: movzx eax, r9b
    *(bytes<0>*)<sym> = t737;
    *(bytes<0>*)<sym> = t738;

    // 0x18120fa45: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t739;
    *(uint8_t*)0x7fff001fed4e = t740;
    *(uint8_t*)0x7fff001fed4d = t741;
    *(uint8_t*)0x7fff001fed4c = t742;
    *(uint8_t*)0x7fff001fed4b = t743;
    *(uint8_t*)0x7fff001fed4a = t744;
    *(uint8_t*)0x7fff001fed49 = t745;
    *(uint64_t*)0x7fff001fed48 = v5428;

    // 0x18120fa88: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t746;
    *(uint8_t*)0x7fff001fed46 = t747;
    *(uint8_t*)0x7fff001fed45 = t748;
    *(uint8_t*)0x7fff001fed44 = t749;
    *(uint8_t*)0x7fff001fed43 = t750;
    *(uint8_t*)0x7fff001fed42 = t751;
    *(uint8_t*)0x7fff001fed41 = t752;
    *(uint64_t*)0x7fff001fed40 = v5508;

    // 0x18120faa9: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t753;
    *(uint8_t*)0x7fff001fed56 = t754;
    *(uint8_t*)0x7fff001fed55 = t755;
    *(uint8_t*)0x7fff001fed54 = t756;
    *(uint8_t*)0x7fff001fed53 = t757;
    *(uint8_t*)0x7fff001fed52 = t758;
    *(uint8_t*)0x7fff001fed51 = t759;
    *(uint64_t*)0x7fff001fed50 = v5310;

    // 0x18120fae5: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t760;
    *(uint8_t*)0x7fff001fed5e = t761;
    *(uint8_t*)0x7fff001fed5d = t762;
    *(uint8_t*)0x7fff001fed5c = t763;
    *(uint8_t*)0x7fff001fed5b = t764;
    *(uint8_t*)0x7fff001fed5a = t765;
    *(uint8_t*)0x7fff001fed59 = t766;
    *(uint64_t*)0x7fff001fed58 = v5624;

    // 0x18120fb2a: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t767;
    *(uint8_t*)0x7fff001fed3e = t768;
    *(uint8_t*)0x7fff001fed3d = t769;
    *(uint8_t*)0x7fff001fed3c = t770;
    *(uint8_t*)0x7fff001fed3b = t771;
    *(uint8_t*)0x7fff001fed3a = t772;
    *(uint8_t*)0x7fff001fed39 = t773;
    *(uint64_t*)0x7fff001fed38 = v5708;

    // 0x18120fc3e: mov qword ptr [rcx + r13], r14
    *(uint8_t*)0x7fff001ff02f = t774;
    *(uint8_t*)0x7fff001ff02e = t775;
    *(uint8_t*)0x7fff001ff02d = t776;
    *(uint8_t*)0x7fff001ff02c = t777;
    *(uint8_t*)0x7fff001ff02b = t778;
    *(uint8_t*)0x7fff001ff02a = t779;
    *(uint8_t*)0x7fff001ff029 = t780;
    *(uint64_t*)0x7fff001ff028 = v6014;

    // 0x18120fc5c: cmp rsi, rax
    *(bytes<0>*)<sym> = t781;

    // 0x18120fc9a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t782;
    *(uint8_t*)0x7fff001fee0e = t783;
    *(uint8_t*)0x7fff001fee0d = t784;
    *(uint8_t*)0x7fff001fee0c = t785;
    *(uint8_t*)0x7fff001fee0b = t786;
    *(uint8_t*)0x7fff001fee0a = t787;
    *(uint8_t*)0x7fff001fee09 = t788;
    *(uint64_t*)0x7fff001fee08 = v6135;

    // 0x18120fcdf: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6117;

    // 0x18120fcea: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t789;
    *(uint8_t*)0x7fff001fee16 = t790;
    *(uint8_t*)0x7fff001fee15 = t791;
    *(uint8_t*)0x7fff001fee14 = t792;
    *(uint8_t*)0x7fff001fee13 = t793;
    *(uint8_t*)0x7fff001fee12 = t794;
    *(uint8_t*)0x7fff001fee11 = t795;
    *(uint64_t*)0x7fff001fee10 = v6262;

    // 0x18120fd2e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t796;
    *(uint8_t*)0x7fff001fede6 = t797;
    *(uint8_t*)0x7fff001fede5 = t798;
    *(uint8_t*)0x7fff001fede4 = t799;
    *(uint8_t*)0x7fff001fede3 = t800;
    *(uint8_t*)0x7fff001fede2 = t801;
    *(uint8_t*)0x7fff001fede1 = t802;
    *(uint64_t*)0x7fff001fede0 = v6344;

    // 0x18120fd39: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t803;
    *(uint8_t*)0x7fff001fedb6 = t804;
    *(uint8_t*)0x7fff001fedb5 = t805;
    *(uint8_t*)0x7fff001fedb4 = t806;
    *(uint8_t*)0x7fff001fedb3 = t807;
    *(uint8_t*)0x7fff001fedb2 = t808;
    *(uint8_t*)0x7fff001fedb1 = t809;
    *(uint64_t*)0x7fff001fedb0 = v6366;

    // 0x18120fd9f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6495;

    // 0x18120fdb3: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0xe1;
    *(uint8_t*)0x7fff001fedde = 0x41;
    *(uint8_t*)0x7fff001feddd = 0xf6;
    *(uint8_t*)0x7fff001feddc = 0x8;
    *(uint8_t*)0x7fff001feddb = 0xa4;
    *(uint8_t*)0x7fff001fedda = 0xd1;
    *(uint8_t*)0x7fff001fedd9 = 0x5c;
    *(uint64_t*)0x7fff001fedd8 = v6523;

    // 0x18120fdfe: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t810;
    *(uint8_t*)0x7fff001fedee = t811;
    *(uint8_t*)0x7fff001feded = t812;
    *(uint8_t*)0x7fff001fedec = t813;
    *(uint8_t*)0x7fff001fedeb = t814;
    *(uint8_t*)0x7fff001fedea = t815;
    *(uint8_t*)0x7fff001fede9 = t816;
    *(uint64_t*)0x7fff001fede8 = v6659;

    // 0x18120fe28: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t817;
    *(uint8_t*)0x7fff001fedd6 = t818;
    *(uint8_t*)0x7fff001fedd5 = t819;
    *(uint8_t*)0x7fff001fedd4 = t820;
    *(uint8_t*)0x7fff001fedd3 = t821;
    *(uint8_t*)0x7fff001fedd2 = t822;
    *(uint8_t*)0x7fff001fedd1 = t823;
    *(uint64_t*)0x7fff001fedd0 = v6705;

    // 0x18120fe53: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6631;

    // 0x18120fe67: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t824;
    *(uint8_t*)0x7fff001fee06 = t825;
    *(uint8_t*)0x7fff001fee05 = t826;
    *(uint8_t*)0x7fff001fee04 = t827;
    *(uint8_t*)0x7fff001fee03 = t828;
    *(uint8_t*)0x7fff001fee02 = t829;
    *(uint8_t*)0x7fff001fee01 = t830;
    *(uint64_t*)0x7fff001fee00 = v6826;

    // 0x18120fefc: mov r15d, eax
    *(bytes<0>*)<sym> = t831;

    // 0x18120ff04: and r15d, esi
    *(bytes<0>*)<sym> = t832;

    // 0x18120ff0e: lea ecx, [r9 + rax]
    *(bytes<0>*)<sym> = t833;

    // 0x18120ff12: and ecx, esi
    *(bytes<0>*)<sym> = t834;

    // 0x18120ff1b: mov r13d, r12d
    *(bytes<0>*)<sym> = t835;

    // 0x18120ff1e: and r13d, esi
    *(bytes<0>*)<sym> = t836;

    // 0x18120ff28: cmp r15d, ecx
    *(bytes<0>*)<sym> = t837;

    // 0x18120ff47: mov qword ptr [r15 + r10], r8
    *(uint8_t*)0x7fff001ff027 = t838;
    *(uint8_t*)0x7fff001ff026 = t839;
    *(uint8_t*)0x7fff001ff025 = t840;
    *(uint8_t*)0x7fff001ff024 = t841;
    *(uint8_t*)0x7fff001ff023 = t842;
    *(uint8_t*)0x7fff001ff022 = t843;
    *(uint8_t*)0x7fff001ff021 = t844;
    *(uint64_t*)0x7fff001ff020 = v7056;

    // 0x18120ff52: add r8d, esi
    *(bytes<0>*)<sym> = t845;

    // 0x18120ff55: add r12d, r8d
    *(bytes<0>*)<sym> = t846;

    // 0x18120ff58: and edi, r12d
    *(bytes<0>*)<sym> = t847;

    // 0x18120ff66: add eax, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t848;

    // 0x18120ff6f: cmp r13d, edi
    *(bytes<0>*)<sym> = t849;

    // 0x18120ff79: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t850;

    // 0x18120ff84: and r12d, esi
    *(bytes<0>*)<sym> = t851;

    // 0x18120ff87: or r12d, r15d
    *(bytes<0>*)<sym> = t852;

    // 0x18120ff8a: add r12d, eax
    *(bytes<0>*)<sym> = t853;

    // 0x18121004a: movzx r8d, al
    *(bytes<0>*)<sym> = t854;
    *(bytes<0>*)<sym> = t855;

    // 0x181210079: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t856;
    *(uint8_t*)0x7fff001fedae = t857;
    *(uint8_t*)0x7fff001fedad = t858;
    *(uint8_t*)0x7fff001fedac = t859;
    *(uint8_t*)0x7fff001fedab = t860;
    *(uint8_t*)0x7fff001fedaa = t861;
    *(uint8_t*)0x7fff001feda9 = t862;
    *(uint64_t*)0x7fff001feda8 = v7445;

    // 0x181210114: mov esi, r9d
    *(bytes<0>*)<sym> = t863;

    // 0x18121011c: and esi, eax
    *(bytes<0>*)<sym> = t864;

    // 0x181210121: add edi, r9d
    *(bytes<0>*)<sym> = t865;

    // 0x181210124: and edi, eax
    *(bytes<0>*)<sym> = t866;

    // 0x181210134: mov r12d, r15d
    *(bytes<0>*)<sym> = t867;

    // 0x181210137: and r12d, eax
    *(bytes<0>*)<sym> = t868;

    // 0x18121013c: cmp esi, edi
    *(bytes<0>*)<sym> = t869;

    // 0x181210141: add r11d, edx
    *(bytes<0>*)<sym> = t870;

    // 0x181210144: add r15d, r11d
    *(bytes<0>*)<sym> = t871;

    // 0x181210147: and eax, r15d
    *(bytes<0>*)<sym> = t872;

    // 0x18121015c: cmp r12d, eax
    *(bytes<0>*)<sym> = t873;

    // 0x18121016a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t874;
    *(uint8_t*)0x7fff001fee46 = t875;
    *(uint8_t*)0x7fff001fee45 = t876;
    *(uint8_t*)0x7fff001fee44 = t877;
    *(uint8_t*)0x7fff001fee43 = t878;
    *(uint8_t*)0x7fff001fee42 = t879;
    *(uint8_t*)0x7fff001fee41 = t880;
    *(uint64_t*)0x7fff001fee40 = v7768;

    // 0x181210172: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t881;
    *(uint8_t*)0x7fff001fee7e = t882;
    *(uint8_t*)0x7fff001fee7d = t883;
    *(uint8_t*)0x7fff001fee7c = t884;
    *(uint8_t*)0x7fff001fee7b = t885;
    *(uint8_t*)0x7fff001fee7a = t886;
    *(uint8_t*)0x7fff001fee79 = t887;
    *(uint64_t*)0x7fff001fee78 = v7781;

    // 0x18121017b: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t888;
    *(uint8_t*)0x7fff001feebe = t889;
    *(uint8_t*)0x7fff001feebd = t890;
    *(uint8_t*)0x7fff001feebc = t891;
    *(uint8_t*)0x7fff001feebb = t892;
    *(uint8_t*)0x7fff001feeba = t893;
    *(uint8_t*)0x7fff001feeb9 = t894;
    *(uint64_t*)0x7fff001feeb8 = v7794;

    // 0x181210184: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t895;
    *(uint8_t*)0x7fff001feec6 = t896;
    *(uint8_t*)0x7fff001feec5 = t897;
    *(uint8_t*)0x7fff001feec4 = t898;
    *(uint8_t*)0x7fff001feec3 = t899;
    *(uint8_t*)0x7fff001feec2 = t900;
    *(uint8_t*)0x7fff001feec1 = t901;
    *(uint64_t*)0x7fff001feec0 = v7807;

    // 0x18121018c: mov qword ptr [r12 + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t902;
    *(uint8_t*)0x7fff001feee6 = t903;
    *(uint8_t*)0x7fff001feee5 = t904;
    *(uint8_t*)0x7fff001feee4 = t905;
    *(uint8_t*)0x7fff001feee3 = t906;
    *(uint8_t*)0x7fff001feee2 = t907;
    *(uint8_t*)0x7fff001feee1 = t908;
    *(uint64_t*)0x7fff001feee0 = v7281;

    // 0x181210194: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t909;
    *(uint8_t*)0x7fff001fef0e = t910;
    *(uint8_t*)0x7fff001fef0d = t911;
    *(uint8_t*)0x7fff001fef0c = t912;
    *(uint8_t*)0x7fff001fef0b = t913;
    *(uint8_t*)0x7fff001fef0a = t914;
    *(uint8_t*)0x7fff001fef09 = t915;
    *(uint64_t*)0x7fff001fef08 = v7352;

    // 0x18121019c: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t916;
    *(uint8_t*)0x7fff001fef36 = t917;
    *(uint8_t*)0x7fff001fef35 = t918;
    *(uint8_t*)0x7fff001fef34 = t919;
    *(uint8_t*)0x7fff001fef33 = t920;
    *(uint8_t*)0x7fff001fef32 = t921;
    *(uint8_t*)0x7fff001fef31 = t922;
    *(uint64_t*)0x7fff001fef30 = v7421;

    // 0x1812101a7: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t923;

    // 0x1812101c5: movzx eax, dl
    *(bytes<0>*)<sym> = t924;
    *(bytes<0>*)<sym> = t925;

    // 0x181210209: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t926;
    *(uint8_t*)0x7fff001fefb6 = t927;
    *(uint8_t*)0x7fff001fefb5 = t928;
    *(uint8_t*)0x7fff001fefb4 = t929;
    *(uint8_t*)0x7fff001fefb3 = t930;
    *(uint8_t*)0x7fff001fefb2 = t931;
    *(uint8_t*)0x7fff001fefb1 = t932;
    *(uint64_t*)0x7fff001fefb0 = v7973;

    // 0x1812102dd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t933;
    *(uint8_t*)0x7fff001fefde = t934;
    *(uint8_t*)0x7fff001fefdd = t935;
    *(uint8_t*)0x7fff001fefdc = t936;
    *(uint8_t*)0x7fff001fefdb = t937;
    *(uint8_t*)0x7fff001fefda = t938;
    *(uint8_t*)0x7fff001fefd9 = t939;
    *(uint64_t*)0x7fff001fefd8 = v8219;

    // 0x181210355: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8346;

    // 0x1803d2e5a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x1803d2e5f;

    // 0x1803d2e67: call 0x18010fadc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = 0x1803d2e6c;

    // 0x18010fadc: push r15
    *(uint8_t*)0x7fff001feff7 = t940;
    *(uint8_t*)0x7fff001feff6 = t941;
    *(uint8_t*)0x7fff001feff5 = t942;
    *(uint8_t*)0x7fff001feff4 = t943;
    *(uint8_t*)0x7fff001feff3 = t944;
    *(uint8_t*)0x7fff001feff2 = t945;
    *(uint8_t*)0x7fff001feff1 = t946;
    *(uint64_t*)0x7fff001feff0 = v8579;

    // 0x18010fade: push r14
    *(uint8_t*)0x7fff001fefef = t947;
    *(uint8_t*)0x7fff001fefee = t948;
    *(uint8_t*)0x7fff001fefed = t949;
    *(uint8_t*)0x7fff001fefec = t950;
    *(uint8_t*)0x7fff001fefeb = t951;
    *(uint8_t*)0x7fff001fefea = t952;
    *(uint8_t*)0x7fff001fefe9 = t953;
    *(uint64_t*)0x7fff001fefe8 = v8583;

    // 0x18010fae0: push r13
    *(uint8_t*)0x7fff001fefe7 = t954;
    *(uint8_t*)0x7fff001fefe6 = t955;
    *(uint8_t*)0x7fff001fefe5 = t956;
    *(uint8_t*)0x7fff001fefe4 = t957;
    *(uint8_t*)0x7fff001fefe3 = t958;
    *(uint8_t*)0x7fff001fefe2 = t959;
    *(uint8_t*)0x7fff001fefe1 = t960;
    *(uint64_t*)0x7fff001fefe0 = v8603;

    // 0x18010fae2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8593;

    // 0x18010fae4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t961;
    *(uint8_t*)0x7fff001fefd6 = t962;
    *(uint8_t*)0x7fff001fefd5 = t963;
    *(uint8_t*)0x7fff001fefd4 = t964;
    *(uint8_t*)0x7fff001fefd3 = t965;
    *(uint8_t*)0x7fff001fefd2 = t966;
    *(uint8_t*)0x7fff001fefd1 = t967;
    *(uint64_t*)0x7fff001fefd0 = v8599;

    // 0x18010fae5: push rdi
    *(uint8_t*)0x7fff001fefcf = t968;
    *(uint8_t*)0x7fff001fefce = t969;
    *(uint8_t*)0x7fff001fefcd = t970;
    *(uint8_t*)0x7fff001fefcc = t971;
    *(uint8_t*)0x7fff001fefcb = t972;
    *(uint8_t*)0x7fff001fefca = t973;
    *(uint8_t*)0x7fff001fefc9 = t974;
    *(uint64_t*)0x7fff001fefc8 = v8557;

    // 0x18010fae6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t975;
    *(uint8_t*)0x7fff001fefc6 = t976;
    *(uint8_t*)0x7fff001fefc5 = t977;
    *(uint8_t*)0x7fff001fefc4 = t978;
    *(uint8_t*)0x7fff001fefc3 = t979;
    *(uint8_t*)0x7fff001fefc2 = t980;
    *(uint8_t*)0x7fff001fefc1 = t981;
    *(uint64_t*)0x7fff001fefc0 = v8613;

    // 0x18010fae7: push rbx
    *(uint8_t*)0x7fff001fefbf = t982;
    *(uint8_t*)0x7fff001fefbe = t983;
    *(uint8_t*)0x7fff001fefbd = t984;
    *(uint8_t*)0x7fff001fefbc = t985;
    *(uint8_t*)0x7fff001fefbb = t986;
    *(uint8_t*)0x7fff001fefba = t987;
    *(uint8_t*)0x7fff001fefb9 = t988;
    *(uint64_t*)0x7fff001fefb8 = v8591;

    // 0x18010fb2e: cmp r12, rbx
    *(bytes<0>*)<sym> = t989;

    // 0x18010fb63: cmp rdi, rbx
    *(bytes<0>*)<sym> = t990;

    // 0x18010fc1e: cmp r12, rbx
    *(bytes<0>*)<sym> = t989;

    // 0x18010fc44: call rsi
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x10;
    *(uint8_t*)0x7fff001fef79 = 0xfc;
    *(uint64_t*)0x7fff001fef78 = 0x18010fc46;

    // 0x6aa2d05677c15ad2: add byte ptr [rax], al
    *(uint8_t*)0x94d049bb133111eb = 0x2d;
```
