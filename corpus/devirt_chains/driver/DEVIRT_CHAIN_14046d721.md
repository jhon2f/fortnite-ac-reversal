# Devirtualized pseudocode — chain driver_14046d721

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046d721` |
| seed | `0x2ce6b59f31a38505` |
| insns_emulated | `4000` |
| expected_insns | `1299` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa58138fe62a0b0b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1434 |
| raw mem_writes | 7282 |
| stmts after lifting | 4237 |
| constant-only writes before fold | 2127 |
| constant-only writes after fold  | 2127 |
| byte-stores coalesced | 291 |
| stmts killed by DCE | 1461 |
| CSE duplicate RHS avoided | 98 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9ea5db0b580d91c2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xa58138fe62a0b0b2
```

## CSE common sub-expressions

```
    t1 = (v2852 + v2846)
    t2 = (v2912 - v2891)
    t3 = (v2922 + v2914)
    t4 = (v2945 + v2891)
    t5 = (v2899 - v3052)
    t6 = (v3075 + v3065)
    t7 = (v3090 + v3082)
    t8 = (v3492 + v3065)
    t9 = (v3556 + v3548)
   t10 = (v3658 ^ v3654)
   t11 = (v3660 * v3654)
   t12 = (v3671 >> 0x3c)
   t13 = (v3680 >> 0x3a)
   t14 = zext<?>(v3693)
   t15 = (v3686 >> (zext<64>(extract<7:0>(v3673)) & 0x3f))
   t16 = (v3696 ^ v3667)
   t17 = (v3703 * v3654)
   t18 = (v3716 ^ v3714)
   t19 = (v3720 * v3714)
   t20 = (v3731 >> 0x3c)
   t21 = (v3740 >> 0x3a)
   t22 = zext<?>(v3751)
   t23 = (v3744 >> (zext<64>(extract<7:0>(v3733)) & 0x3f))
   t24 = (v3754 ^ v3727)
   t25 = (v3770 ^ v3768)
   t26 = (v3772 * v3768)
   t27 = (v3783 >> 0x3c)
   t28 = (v3792 >> 0x3a)
   t29 = zext<?>(v3803)
   t30 = (v3796 >> (zext<64>(extract<7:0>(v3785)) & 0x3f))
   t31 = (v3761 * v3714)
   t32 = (v3806 ^ v3779)
   t33 = (v3817 * v3768)
   t34 = (v3813 ^ v3710)
   t35 = (v3878 + v3860)
   t36 = (v3824 ^ v3710)
   t37 = concat(0x0, ((v3910 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3914)
   t39 = (v3926 ^ v3924)
   t40 = (v3928 * v3924)
   t41 = (v3939 >> 0x3c)
   t42 = (v3948 >> 0x3a)
   t43 = zext<?>(v3959)
   t44 = (v3952 >> (zext<64>(extract<7:0>(v3941)) & 0x3f))
   t45 = (v3962 ^ v3935)
   t46 = (v3969 * v3924)
   t47 = (v3976 ^ v3710)
   t48 = concat(0x0, ((v4002 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4006)
   t50 = (v4018 ^ v4016)
   t51 = (v4020 * v4016)
   t52 = (v4031 >> 0x3c)
   t53 = (v4040 >> 0x3a)
   t54 = zext<?>(v4051)
   t55 = (v4044 >> (zext<64>(extract<7:0>(v4033)) & 0x3f))
   t56 = (v4054 ^ v4027)
   t57 = (v4061 * v4016)
   t58 = (v4068 ^ v3710)
   t59 = concat(extract<63:8>(v4079), (((v4002 == 1) ? 0x1 : 0x0) & ((v3910 == 1) ? 0x1 : 0x0)))
   t60 = concat(0x0, ((v4103 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4107)
   t62 = (v4121 ^ v4117)
   t63 = (v4123 * v4117)
   t64 = (v4134 >> 0x3c)
   t65 = (v4143 >> 0x3a)
   t66 = zext<?>(v4154)
   t67 = (v4147 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
   t68 = (v4157 ^ v4130)
   t69 = (v4164 * v4117)
   t70 = (v4177 ^ v4175)
   t71 = (v4181 * v4175)
   t72 = (v4192 >> 0x3c)
   t73 = (v4201 >> 0x3a)
   t74 = zext<?>(v4212)
   t75 = (v4205 >> (zext<64>(extract<7:0>(v4194)) & 0x3f))
   t76 = (v4215 ^ v4188)
   t77 = (v4222 * v4175)
   t78 = zext<?>(v4234)
   t79 = zext<?>(v4237)
   t80 = (v3880 * v4238)
   t81 = (v4229 ^ v4171)
   t82 = (v4267 ^ v4260)
   t83 = concat(0x0, ((v4281 == 1) ? 0x1 : 0x0))
   t84 = (v4298 ^ v4296)
   t85 = (v4300 * v4296)
   t86 = (v4311 >> 0x3c)
   t87 = (v4320 >> 0x3a)
   t88 = zext<?>(v4331)
   t89 = (v4324 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t90 = (v4334 ^ v4307)
   t91 = (v4341 * v4296)
   t92 = (v4348 ^ v4171)
   t93 = (v4359 ^ v4352)
   t94 = concat(0x0, ((v4373 == 1) ? 0x1 : 0x0))
   t95 = (v4392 ^ v4388)
   t96 = (v4394 * v4388)
   t97 = (v4405 >> 0x3c)
   t98 = (v4414 >> 0x3a)
   t99 = zext<?>(v4425)
  t100 = (v4418 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
  t101 = (v4428 ^ v4401)
  t102 = (v4435 * v4388)
  t103 = (v4442 ^ v4171)
  t104 = (v4453 ^ v4446)
  t105 = concat(0x0, ((v4467 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v4484)
  t107 = (v4494 ^ v4492)
  t108 = (v4496 * v4492)
  t109 = (v4507 >> 0x3c)
  t110 = (v4516 >> 0x3a)
  t111 = zext<?>(v4527)
  t112 = (v4520 >> (zext<64>(extract<7:0>(v4509)) & 0x3f))
  t113 = zext<?>(v4537)
  t114 = (v4530 ^ v4503)
  t115 = (v4556 * v4492)
  t116 = (v4563 ^ v4171)
  t117 = (v4585 - v4256)
  t118 = (v4595 + v4587)
  t119 = (v4609 ^ v4605)
  t120 = (v4611 * v4605)
  t121 = (v4622 >> 0x3c)
  t122 = (v4631 >> 0x3a)
  t123 = zext<?>(v4642)
  t124 = (v4635 >> (zext<64>(extract<7:0>(v4624)) & 0x3f))
  t125 = (v4645 ^ v4618)
  t126 = (v4652 * v4605)
  t127 = (v4665 ^ v4663)
  t128 = (v4667 * v4663)
  t129 = (v4678 >> 0x3c)
  t130 = (v4687 >> 0x3a)
  t131 = zext<?>(v4698)
  t132 = (v4691 >> (zext<64>(extract<7:0>(v4680)) & 0x3f))
  t133 = (v4701 ^ v4674)
  t134 = (v4708 * v4663)
  t135 = (v4659 ^ v4715)
  t136 = (v4726 ^ v4719)
  t137 = (v4737 ^ v4735)
  t138 = (v4739 * v4735)
  t139 = (v4750 >> 0x3c)
  t140 = (v4759 >> 0x3a)
  t141 = zext<?>(v4770)
  t142 = (v4763 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
  t143 = (v4773 ^ v4746)
  t144 = (v4780 * v4735)
  t145 = (v4787 ^ v4715)
  t146 = (v4798 ^ v4791)
  t147 = (v4597 * v4538)
  t148 = (v4800 | v4728)
  t149 = concat(0x0, ((v4823 == 1) ? 0x1 : 0x0))
  t150 = (v4829 ^ v4827)
  t151 = (v4831 * v4827)
  t152 = (v4842 >> 0x3c)
  t153 = (v4851 >> 0x3a)
  t154 = zext<?>(v4862)
  t155 = (v4855 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
  t156 = (v4865 ^ v4838)
  t157 = (v4872 * v4827)
  t158 = (v4879 ^ v4715)
  t159 = concat(0x0, ((v4898 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v4904)
  t161 = (v4927 ^ v4925)
  t162 = (v4929 * v4925)
  t163 = (v4940 >> 0x3c)
  t164 = (v4949 >> 0x3a)
  t165 = zext<?>(v4966)
  t166 = (v4959 >> (zext<64>(extract<7:0>(v4942)) & 0x3f))
  t167 = (v4969 ^ v4951)
  t168 = (v4976 * v4925)
  t169 = (v4983 ^ v4715)
  t170 = (v4807 + v4256)
  t171 = (v4987 - v4994)
  t172 = (v5056 + v5002)
  t173 = (v5058 * v4912)
  t174 = (v5088 - v4994)
  t175 = (v5109 - v5084)
  t176 = (v5119 + v5111)
  t177 = (v5169 - v4994)
  t178 = (v5171 + v5154)
  t179 = (v5179 - v5084)
  t180 = (v5214 + v5206)
  t181 = (v5101 + v5270)
  t182 = (v5285 - v5084)
  t183 = (v5317 + v5309)
  t184 = (v5331 ^ v5327)
  t185 = (v5333 * v5327)
  t186 = (v5344 >> 0x3c)
  t187 = (v5372 >> 0x20)
  t188 = zext<?>(v5383)
  t189 = (v5376 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
  t190 = (v5084 + v4994)
  t191 = (v5403 ^ v5401)
  t192 = (v5407 * v5401)
  t193 = (v5418 >> 0x3c)
  t194 = (v5427 >> 0x20)
  t195 = zext<?>(v5438)
  t196 = (v5431 >> (zext<64>(extract<7:0>(v5420)) & 0x3f))
  t197 = (v5386 ^ v5340)
  t198 = (v5448 * v5327)
  t199 = (v5441 ^ v5414)
  t200 = (v5459 * v5401)
  t201 = (v5466 ^ v5455)
  t202 = (v5479 ^ v5477)
  t203 = (v5481 * v5477)
  t204 = (v5492 >> 0x3c)
  t205 = (v5501 >> 0x20)
  t206 = zext<?>(v5512)
  t207 = (v5505 >> (zext<64>(extract<7:0>(v5494)) & 0x3f))
  t208 = (v5522 ^ v5470)
  t209 = (v5515 ^ v5488)
  t210 = (v5531 * v5477)
  t211 = (v5538 ^ v5455)
  t212 = (v5549 ^ v5542)
  t213 = (v5642 - v5634)
  t214 = (v5551 | v5524)
  t215 = concat(0xe6d196d55696e9, ((v5661 == 1) ? 0x1 : 0x0))
  t216 = (v5667 ^ v5665)
  t217 = (v5671 * v5665)
  t218 = (v5682 >> 0x3c)
  t219 = (v5691 >> 0x20)
  t220 = zext<?>(v5702)
  t221 = (v5695 >> (zext<64>(extract<7:0>(v5684)) & 0x3f))
  t222 = (v5705 ^ v5678)
  t223 = (v5746 * v5665)
  t224 = concat(0x0, (0x1 & ((v5661 == 1) ? 0x1 : 0x0)))
  t225 = (v5753 ^ v5455)
  t226 = concat(0x0, ((v5779 == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v5786)
  t228 = zext<?>(v5789)
  t229 = (v5669 ^ v5799)
  t230 = (v5801 * v5799)
  t231 = (v5812 >> 0x3c)
  t232 = (v5821 >> 0x20)
  t233 = zext<?>(v5832)
  t234 = (v5825 >> (zext<64>(extract<7:0>(v5814)) & 0x3f))
  t235 = (v5835 ^ v5808)
  t236 = (v5842 * v5799)
  t237 = (v5849 ^ v5455)
  t238 = (v5853 - v5393)
  t239 = (v5884 - v5652)
  t240 = (v5900 + v5892)
  t241 = (v5634 + v2792)
  t242 = (v5910 + v5652)
  t243 = (v5926 + v5918)
  t244 = (v5902 * v5797)
  t245 = (v5928 + v5949)
  t246 = -(v5976)
  t247 = (v5936 | v5604)
  t248 = (v5978 * v5986)
  t249 = (v5993 + v5976)
  t250 = (v6005 * v6007)
  t251 = (v6013 + v6009)
  t252 = (v6015 * v4238)
  t253 = (v6027 * v6007)
  t254 = (v6029 - v6023)
  t255 = (v6041 + v6033)
  t256 = (v6043 * v4538)
  t257 = (v6051 + v6023)
  t258 = (v6065 * v6063)
  t259 = (v6067 - v6055)
  t260 = (v6079 + v6071)
  t261 = (v6089 * v6007)
  t262 = (v6007 * v6100)
  t263 = (v6096 - v6055)
  t264 = (v6159 + v6152)
  t265 = (v6122 * v6175)
  t266 = (v6124 - v6177)
  t267 = (v6132 - v6177)
  t268 = (v6140 - v6177)
  t269 = (v6167 - v6177)
  t270 = (v6277 + v6269)
  t271 = (v6055 + v6102)
  t272 = (v6287 + v6177)
  t273 = (v6327 + v6319)
  t274 = (v6279 * v5986)
  t275 = (v6329 + v6348)
  t276 = (v6360 | v4276)
  t277 = (v6362 | v4462)
  t278 = concat(0x0, ((v6381 == 0) ? 0x1 : 0x0))
  t279 = concat(extract<63:8>(v6376), 0x1)
  t280 = concat(extract<63:8>(v6352), 0x1)
  t281 = concat(extract<63:8>(v6352), (0x1 | ((v6381 == 0) ? 0x1 : 0x0)))
  t282 = concat(extract<63:8>(v6376), (0x1 | (0x1 | ((v6381 == 0) ? 0x1 : 0x0))))
  t283 = zext<?>(v6447)
  t284 = zext<?>(v6472)
  t285 = zext<?>(v6475)
  t286 = (v6476 | v5986)
  t287 = (v6490 * v6483)
  t288 = (v6496 + v6492)
  t289 = (v6498 * v2831)
  t290 = (v6560 * v6562)
  t291 = (v7050 * v7052)
  t292 = (v7069 * v7052)
  t293 = (v7086 * v7052)
  t294 = (v7092 * v7071)
  t295 = (v7088 + v7094)
  t296 = (v7106 * v6620)
  t297 = (v7123 * v7052)
  t298 = (v7094 - v7108)
  t299 = (v7125 + v7129)
  t300 = (v7145 * v6455)
  t301 = (v7129 - v7147)
  t302 = (v7052 * v7170)
  t303 = (v7172 + v7162)
  t304 = (v7214 + v7216)
  t305 = (v7218 * v6961)
  t306 = (v7216 - v7226)
  t307 = (v7249 + v7241)
  t308 = (v7251 * v6455)
  t309 = (v7241 - v7259)
  t310 = (v7326 * v7328)
  t311 = (v7330 - v7334)
  t312 = (v7336 + v7344)
  t313 = (v7346 * v4238)
  t314 = (v7352 * v7328)
  t315 = (v7334 + v7348)
  t316 = (v7354 - v7358)
  t317 = (v7371 + v7344)
  t318 = (v7379 * v4538)
  t319 = (v7344 - v7381)
  t320 = (v7336 + v7385)
  t321 = (v7371 + v7385)
  t322 = (v7385 + v2957)
  t323 = (v7409 - v7334)
  t324 = (v7393 - v7348)
  t325 = (v7417 - v7348)
  t326 = (v7348 + v7381)
  t327 = (v7381 + v7358)
  t328 = -(v7441)
  t329 = (v7457 * v7308)
  t330 = (v7425 - v7465)
  t331 = (v7401 - v7465)
  t332 = (v7433 - v7465)
  t333 = (v7449 + v7465)
  t334 = (v7551 + v7543)
  t335 = (v7535 * v5986)
  t336 = (v7553 + v7561)
  t337 = (v8059 * v8061)
  t338 = (v8063 + v7054)
  t339 = (v8067 + v8075)
  t340 = (v8085 + v8075)
  t341 = (v7098 - v8091)
  t342 = (v8077 + v8089)
  t343 = (v7137 - v8089)
  t344 = (v8185 * v8032)
  t345 = (v8201 ^ v8197)
  t346 = (v8203 * v8197)
  t347 = (v8214 >> 0x3c)
  t348 = (v8223 >> 0x3a)
  t349 = zext<?>(v8236)
  t350 = (v8229 >> (zext<64>(extract<7:0>(v8216)) & 0x3f))
  t351 = (v8193 + v8177)
  t352 = (v8239 ^ v8210)
  t353 = (v8267 * v8197)
  t354 = (v8280 ^ v8278)
  t355 = (v8282 * v8278)
  t356 = (v8293 >> 0x3c)
  t357 = (v8302 >> 0x3a)
  t358 = zext<?>(v8313)
  t359 = (v8306 >> (zext<64>(extract<7:0>(v8295)) & 0x3f))
  t360 = (v8316 ^ v8289)
  t361 = (v8323 * v8278)
  t362 = (v8330 ^ v8274)
  t363 = (v8341 ^ v8334)
  t364 = (v8350 * v8343)
  t365 = (v8352 - v8199)
  t366 = (v8364 + v8356)
  t367 = (v8374 * v8366)
  t368 = (v8380 * v8199)
  t369 = (v8382 - v8376)
  t370 = (v8394 * v8396)
  t371 = (v8376 + v8199)
  t372 = (v8376 + v8398)
  t373 = (v8366 - v8404)
  t374 = (v8420 - v8404)
  t375 = -(v8404)
  t376 = (v8430 * v7308)
  t377 = (v8398 + v8438)
  t378 = (v8402 + v8442)
  t379 = (v8386 - v8442)
  t380 = (v8466 - v8199)
  t381 = (v8412 - v8438)
  t382 = (v8468 - v8438)
  t383 = (v8532 * v8032)
  t384 = (v8540 + v8524)
  t385 = zext<?>(v8563)
  t386 = zext<?>(v8566)
  t387 = (v8578 + v4567)
  t388 = zext<?>(v8616)
  t389 = zext<?>(v8619)
  t390 = zext<?>(v8627)
  t391 = zext<?>(v8632)
  t392 = zext<?>(v8641)
  t393 = zext<?>(v8644)
  t394 = zext<?>(v8653)
  t395 = zext<?>(v8658)
  t396 = zext<?>(v8736)
  t397 = zext<?>(v8751)
  t398 = zext<?>(v8770)
  t399 = (v8793 + v5270)
  t400 = (v8795 + v8732)
  t401 = zext<?>(v8811)
  t402 = zext<?>(v8814)
  t403 = (v8880 + v2792)
  t404 = (v8897 + v8882)
  t405 = zext<?>(v8909)
  t406 = zext<?>(v8912)
  t407 = zext<?>(v8921)
  t408 = zext<?>(v8926)
  t409 = (v8586 >> 0x20)
  t410 = zext<?>(v8942)
  t411 = zext<?>(v8951)
  t412 = zext<?>(v8963)
  t413 = zext<?>(v8972)
  t414 = (v8985 + v8907)
  t415 = (v8987 + v5154)
  t416 = zext<?>(v9003)
  t417 = zext<?>(v9006)
  t418 = (v8803 >> 0x20)
  t419 = zext<?>(v9022)
  t420 = zext<?>(v9031)
  t421 = zext<?>(v9034)
  t422 = zext<?>(v9043)
  t423 = (v8899 >> 0x20)
  t424 = (v8995 >> 0x20)
  t425 = zext<?>(v9129)
  t426 = zext<?>(v9142)
  t427 = (v9160 * v9162)
  t428 = (v9162 + v9172)
  t429 = (v9200 + v9192)
  t430 = (v9224 + v9214)
  t431 = (v9214 - v9234)
  t432 = (v9248 + v9246)
  t433 = (v9250 * v5797)
  t434 = (v9164 + v2932)
  t435 = (v9262 + v7226)
  t436 = (v9270 + v7259)
  t437 = (v9302 + v9234)
  t438 = (v9310 + v9258)
  t439 = (v9326 + v9318)
  t440 = (v9328 + v5953)
  t441 = zext<?>(v10150)
  t442 = zext<?>(v10227)
  t443 = zext<?>(v10304)
  t444 = zext<?>(v10457)
  t445 = zext<?>(v10686)
  t446 = zext<?>(v10725)
  t447 = zext<?>(v10802)
  t448 = zext<?>(v10917)
  t449 = zext<?>(v10956)
  t450 = zext<?>(v10995)
  t451 = (0x20 + v11164)
  t452 = ((v11277 == 1) ? v11279 : v11270)
  t453 = concat(extract<63:8>(v11196), ((v11277 == 1) ? 0x1 : 0x0))
  t454 = concat(0x140400b, ((v11277 == 1) ? 0x1 : 0x0))
  t455 = (v11151 ^ v11317)
  t456 = ((v11331 == 0) ? v11283 : v11317)
  t457 = ((v11331 == 0) ? v11337 : v11335)
  t458 = ((v11331 == 0) ? v11354 : v11352)
  t459 = ((v11331 == 0) ? v11354 : v11358)
  t460 = ((v11331 == 1) ? v11164 : v11209)
  t461 = ((v11331 == 1) ? v11319 : v11211)
  t462 = ((v11331 == 0) ? v11213 : v11370)
  t463 = ((v11390 == 0) ? v11362 : v11319)
  t464 = ((v11390 == 0) ? v11166 : v11374)
  t465 = ((v11390 == 0) ? v11179 : v11213)
  t466 = ((v11390 == 0) ? v11196 : v11378)
  t467 = ((v11412 == 0) ? v11151 : v11400)
  t468 = ((v11421 == 0) ? v11425 : v11423)
  t469 = (v11734 * v11732)
  t470 = (v11740 >> 0x20)
  t471 = (v11749 >> 0x3c)
  t472 = (v11742 >> (zext<64>(extract<7:0>(v11751)) & 0x3f))
  t473 = (v11758 ^ v11736)
  t474 = (v11767 * v11732)
  t475 = (v11774 ^ v11728)
  t476 = (v11730 << 0x30)
  t477 = (v11785 | v11624)
  t478 = (v11799 * v11778)
  t479 = -(v11801)
  t480 = (v11817 * v11778)
  t481 = (v11823 ^ v11728)
  t482 = (v11825 ^ v11819)
  t483 = (v11839 * v11778)
  t484 = (v11845 - v11841)
  t485 = extract<63:56>(v2048)
  t486 = extract<55:48>(v2048)
  t487 = extract<47:40>(v2048)
  t488 = extract<39:32>(v2048)
  t489 = extract<31:24>(v2048)
  t490 = extract<23:16>(v2048)
  t491 = extract<15:8>(v2048)
  t492 = extract<63:56>(v2050)
  t493 = extract<55:48>(v2050)
  t494 = extract<47:40>(v2050)
  t495 = extract<39:32>(v2050)
  t496 = extract<31:24>(v2050)
  t497 = extract<23:16>(v2050)
  t498 = extract<15:8>(v2050)
  t499 = extract<63:56>(v2054)
  t500 = extract<55:48>(v2054)
  t501 = extract<47:40>(v2054)
  t502 = extract<39:32>(v2054)
  t503 = extract<31:24>(v2054)
  t504 = extract<23:16>(v2054)
  t505 = extract<15:8>(v2054)
  t506 = extract<63:56>(v2058)
  t507 = extract<55:48>(v2058)
  t508 = extract<47:40>(v2058)
  t509 = extract<39:32>(v2058)
  t510 = extract<31:24>(v2058)
  t511 = extract<23:16>(v2058)
  t512 = extract<15:8>(v2058)
  t513 = extract<63:56>(v2056)
  t514 = extract<55:48>(v2056)
  t515 = extract<47:40>(v2056)
  t516 = extract<39:32>(v2056)
  t517 = extract<31:24>(v2056)
  t518 = extract<23:16>(v2056)
  t519 = extract<15:8>(v2056)
  t520 = extract<63:56>(v2051)
  t521 = extract<55:48>(v2051)
  t522 = extract<47:40>(v2051)
  t523 = extract<39:32>(v2051)
  t524 = extract<31:24>(v2051)
  t525 = extract<23:16>(v2051)
  t526 = extract<15:8>(v2051)
  t527 = extract<63:56>(v2053)
  t528 = extract<55:48>(v2053)
  t529 = extract<47:40>(v2053)
  t530 = extract<39:32>(v2053)
  t531 = extract<31:24>(v2053)
  t532 = extract<23:16>(v2053)
  t533 = extract<15:8>(v2053)
  t534 = extract<63:56>(v2055)
  t535 = extract<55:48>(v2055)
  t536 = extract<47:40>(v2055)
  t537 = extract<39:32>(v2055)
  t538 = extract<31:24>(v2055)
  t539 = extract<23:16>(v2055)
  t540 = extract<15:8>(v2055)
  t541 = extract<63:56>(v2057)
  t542 = extract<55:48>(v2057)
  t543 = extract<47:40>(v2057)
  t544 = extract<39:32>(v2057)
  t545 = extract<31:24>(v2057)
  t546 = extract<23:16>(v2057)
  t547 = extract<15:8>(v2057)
  t548 = extract<63:56>(v2403)
  t549 = extract<55:48>(v2403)
  t550 = extract<47:40>(v2403)
  t551 = extract<39:32>(v2403)
  t552 = extract<31:24>(v2403)
  t553 = extract<23:16>(v2403)
  t554 = extract<15:8>(v2403)
  t555 = extract<63:56>(v2059)
  t556 = extract<55:48>(v2059)
  t557 = extract<47:40>(v2059)
  t558 = extract<39:32>(v2059)
  t559 = extract<31:24>(v2059)
  t560 = extract<23:16>(v2059)
  t561 = extract<15:8>(v2059)
  t562 = extract<63:56>(v2049)
  t563 = extract<55:48>(v2049)
  t564 = extract<47:40>(v2049)
  t565 = extract<39:32>(v2049)
  t566 = extract<31:24>(v2049)
  t567 = extract<23:16>(v2049)
  t568 = extract<15:8>(v2049)
  t569 = extract<63:56>(v2805)
  t570 = extract<55:48>(v2805)
  t571 = extract<47:40>(v2805)
  t572 = extract<39:32>(v2805)
  t573 = extract<31:24>(v2805)
  t574 = extract<23:16>(v2805)
  t575 = extract<15:8>(v2805)
  t576 = extract<63:56>(v2831)
  t577 = extract<55:48>(v2831)
  t578 = extract<47:40>(v2831)
  t579 = extract<39:32>(v2831)
  t580 = extract<31:24>(v2831)
  t581 = extract<23:16>(v2831)
  t582 = extract<15:8>(v2831)
  t583 = extract<63:56>(v2846)
  t584 = extract<55:48>(v2846)
  t585 = extract<47:40>(v2846)
  t586 = extract<39:32>(v2846)
  t587 = extract<31:24>(v2846)
  t588 = extract<23:16>(v2846)
  t589 = extract<15:8>(v2846)
  t590 = extract<63:56>(v2957)
  t591 = extract<55:48>(v2957)
  t592 = extract<47:40>(v2957)
  t593 = extract<39:32>(v2957)
  t594 = extract<31:24>(v2957)
  t595 = extract<23:16>(v2957)
  t596 = extract<15:8>(v2957)
  t597 = extract<63:56>(v2983)
  t598 = extract<55:48>(v2983)
  t599 = extract<47:40>(v2983)
  t600 = extract<39:32>(v2983)
  t601 = extract<31:24>(v2983)
  t602 = extract<23:16>(v2983)
  t603 = extract<15:8>(v2983)
  t604 = extract<63:56>(v3022)
  t605 = extract<55:48>(v3022)
  t606 = extract<47:40>(v3022)
  t607 = extract<39:32>(v3022)
  t608 = extract<31:24>(v3022)
  t609 = extract<23:16>(v3022)
  t610 = extract<15:8>(v3022)
  t611 = extract<63:56>(v3035)
  t612 = extract<55:48>(v3035)
  t613 = extract<47:40>(v3035)
  t614 = extract<39:32>(v3035)
  t615 = extract<31:24>(v3035)
  t616 = extract<23:16>(v3035)
  t617 = extract<15:8>(v3035)
  t618 = extract<31:0>(v3673)
  t619 = extract<31:0>(v3733)
  t620 = extract<31:0>(v3785)
  t621 = extract<63:56>(v3830)
  t622 = extract<55:48>(v3830)
  t623 = extract<47:40>(v3830)
  t624 = extract<39:32>(v3830)
  t625 = extract<31:24>(v3830)
  t626 = extract<23:16>(v3830)
  t627 = extract<15:8>(v3830)
  t628 = extract<63:56>(v3860)
  t629 = extract<55:48>(v3860)
  t630 = extract<47:40>(v3860)
  t631 = extract<39:32>(v3860)
  t632 = extract<31:24>(v3860)
  t633 = extract<23:16>(v3860)
  t634 = extract<15:8>(v3860)
  t635 = (v3888 - v3895)
  t636 = extract<31:0>(v3912)
  t637 = ((v3910 == 1) ? 0x1 : 0x0)
  t638 = extract<31:0>(v3941)
  t639 = (v3980 - v3987)
  t640 = extract<31:0>(v4004)
  t641 = ((v4002 == 1) ? 0x1 : 0x0)
  t642 = extract<31:0>(v4033)
  t643 = (v4072 - v4088)
  t644 = extract<31:0>(v4105)
  t645 = ((v4103 == 1) ? 0x1 : 0x0)
  t646 = extract<31:0>(v4136)
  t647 = extract<31:0>(v4194)
  t648 = (((v4002 == 1) ? 0x1 : 0x0) & ((v3910 == 1) ? 0x1 : 0x0))
  t649 = zext<?>(v4233)
  t650 = (v4234 & v4107)
  t651 = extract<63:56>(v4238)
  t652 = extract<55:48>(v4238)
  t653 = extract<47:40>(v4238)
  t654 = extract<39:32>(v4238)
  t655 = extract<31:24>(v4237)
  t656 = extract<23:16>(v4237)
  t657 = extract<15:8>(v4237)
  t658 = extract<63:56>(v4276)
  t659 = extract<55:48>(v4276)
  t660 = extract<47:40>(v4276)
  t661 = extract<39:32>(v4276)
  t662 = extract<31:24>(v4276)
  t663 = extract<23:16>(v4276)
  t664 = extract<15:8>(v4276)
  t665 = extract<31:0>(v4313)
  t666 = extract<63:56>(v4368)
  t667 = extract<55:48>(v4368)
  t668 = extract<47:40>(v4368)
  t669 = extract<39:32>(v4368)
  t670 = extract<31:24>(v4368)
  t671 = extract<23:16>(v4368)
  t672 = extract<15:8>(v4368)
  t673 = extract<31:0>(v4407)
  t674 = extract<63:56>(v4462)
  t675 = extract<55:48>(v4462)
  t676 = extract<47:40>(v4462)
  t677 = extract<39:32>(v4462)
  t678 = extract<31:24>(v4462)
  t679 = extract<23:16>(v4462)
  t680 = extract<15:8>(v4462)
  t681 = (extract<31:0>(v4386) & extract<31:0>(v4294))
  t682 = extract<31:0>(v4509)
  t683 = (extract<31:0>(v4482) & v4484)
  t684 = extract<63:56>(v4538)
  t685 = extract<55:48>(v4538)
  t686 = extract<47:40>(v4538)
  t687 = extract<39:32>(v4538)
  t688 = extract<31:24>(v4537)
  t689 = extract<23:16>(v4537)
  t690 = extract<15:8>(v4537)
  t691 = extract<63:56>(v4567)
  t692 = extract<55:48>(v4567)
  t693 = extract<47:40>(v4567)
  t694 = extract<39:32>(v4567)
  t695 = extract<31:24>(v4567)
  t696 = extract<23:16>(v4567)
  t697 = extract<15:8>(v4567)
  t698 = extract<31:0>(v4624)
  t699 = extract<31:0>(v4680)
  t700 = extract<31:0>(v4752)
  t701 = extract<31:0>(v4844)
  t702 = (v4883 - v4890)
  t703 = (extract<31:0>(v4902) & extract<31:0>(v4825))
  t704 = extract<63:56>(v4905)
  t705 = extract<55:48>(v4905)
  t706 = extract<47:40>(v4905)
  t707 = extract<39:32>(v4905)
  t708 = extract<31:24>(v4904)
  t709 = extract<23:16>(v4904)
  t710 = extract<15:8>(v4904)
  t711 = extract<31:0>(v4942)
  t712 = extract<63:56>(v5270)
  t713 = extract<55:48>(v5270)
  t714 = extract<47:40>(v5270)
  t715 = extract<39:32>(v5270)
  t716 = extract<31:24>(v5270)
  t717 = extract<23:16>(v5270)
  t718 = extract<15:8>(v5270)
  t719 = extract<31:0>(v5346)
  t720 = extract<31:0>(v5420)
  t721 = extract<31:0>(v5494)
  t722 = extract<31:0>(v5684)
  t723 = (v5764 - v5771)
  t724 = (0x1 & ((v5661 == 1) ? 0x1 : 0x0))
  t725 = zext<?>(v5785)
  t726 = (extract<31:0>(v5783) & v5786)
  t727 = extract<31:0>(v5814)
  t728 = extract<63:56>(v5797)
  t729 = extract<55:48>(v5797)
  t730 = extract<47:40>(v5797)
  t731 = extract<39:32>(v5797)
  t732 = extract<31:24>(v5789)
  t733 = extract<23:16>(v5789)
  t734 = extract<15:8>(v5789)
  t735 = extract<63:56>(v5953)
  t736 = extract<55:48>(v5953)
  t737 = extract<47:40>(v5953)
  t738 = extract<39:32>(v5953)
  t739 = extract<31:24>(v5953)
  t740 = extract<23:16>(v5953)
  t741 = extract<15:8>(v5953)
  t742 = extract<63:56>(v5986)
  t743 = extract<55:48>(v5986)
  t744 = extract<47:40>(v5986)
  t745 = extract<39:32>(v5986)
  t746 = extract<31:24>(v5986)
  t747 = extract<23:16>(v5986)
  t748 = extract<15:8>(v5986)
  t749 = extract<63:56>(v6385)
  t750 = extract<55:48>(v6385)
  t751 = extract<47:40>(v6385)
  t752 = extract<39:32>(v6385)
  t753 = extract<31:24>(v6385)
  t754 = extract<23:16>(v6385)
  t755 = extract<15:8>(v6385)
  t756 = extract<63:56>(v5997)
  t757 = extract<55:48>(v5997)
  t758 = extract<47:40>(v5997)
  t759 = extract<39:32>(v5997)
  t760 = extract<31:24>(v5997)
  t761 = extract<23:16>(v5997)
  t762 = extract<15:8>(v5997)
  t763 = extract<63:56>(v6352)
  t764 = extract<55:48>(v6352)
  t765 = extract<47:40>(v6352)
  t766 = extract<39:32>(v6352)
  t767 = extract<31:24>(v6352)
  t768 = extract<23:16>(v6352)
  t769 = extract<15:8>(v6352)
  t770 = (extract<31:0>(v6420) | v4904)
  t771 = (0x1 | (0x1 | ((v6381 == 0) ? 0x1 : 0x0)))
  t772 = zext<?>(v6471)
  t773 = (v6472 & v6447)
  t774 = extract<63:56>(v6506)
  t775 = extract<55:48>(v6506)
  t776 = extract<47:40>(v6506)
  t777 = extract<39:32>(v6506)
  t778 = extract<31:24>(v6506)
  t779 = extract<23:16>(v6506)
  t780 = extract<15:8>(v6506)
  t781 = extract<63:56>(v6564)
  t782 = extract<55:48>(v6564)
  t783 = extract<47:40>(v6564)
  t784 = extract<39:32>(v6564)
  t785 = extract<31:24>(v6564)
  t786 = extract<23:16>(v6564)
  t787 = extract<15:8>(v6564)
  t788 = extract<63:56>(v7054)
  t789 = extract<55:48>(v7054)
  t790 = extract<47:40>(v7054)
  t791 = extract<39:32>(v7054)
  t792 = extract<31:24>(v7054)
  t793 = extract<23:16>(v7054)
  t794 = extract<15:8>(v7054)
  t795 = extract<63:56>(v7071)
  t796 = extract<55:48>(v7071)
  t797 = extract<47:40>(v7071)
  t798 = extract<39:32>(v7071)
  t799 = extract<31:24>(v7071)
  t800 = extract<23:16>(v7071)
  t801 = extract<15:8>(v7071)
  t802 = extract<63:56>(v7108)
  t803 = extract<55:48>(v7108)
  t804 = extract<47:40>(v7108)
  t805 = extract<39:32>(v7108)
  t806 = extract<31:24>(v7108)
  t807 = extract<23:16>(v7108)
  t808 = extract<15:8>(v7108)
  t809 = extract<63:56>(v7147)
  t810 = extract<55:48>(v7147)
  t811 = extract<47:40>(v7147)
  t812 = extract<39:32>(v7147)
  t813 = extract<31:24>(v7147)
  t814 = extract<23:16>(v7147)
  t815 = extract<15:8>(v7147)
  t816 = extract<63:56>(v7176)
  t817 = extract<55:48>(v7176)
  t818 = extract<47:40>(v7176)
  t819 = extract<39:32>(v7176)
  t820 = extract<31:24>(v7176)
  t821 = extract<23:16>(v7176)
  t822 = extract<15:8>(v7176)
  t823 = extract<63:56>(v7226)
  t824 = extract<55:48>(v7226)
  t825 = extract<47:40>(v7226)
  t826 = extract<39:32>(v7226)
  t827 = extract<31:24>(v7226)
  t828 = extract<23:16>(v7226)
  t829 = extract<15:8>(v7226)
  t830 = extract<63:56>(v7259)
  t831 = extract<55:48>(v7259)
  t832 = extract<47:40>(v7259)
  t833 = extract<39:32>(v7259)
  t834 = extract<31:24>(v7259)
  t835 = extract<23:16>(v7259)
  t836 = extract<15:8>(v7259)
  t837 = extract<63:56>(v7274)
  t838 = extract<55:48>(v7274)
  t839 = extract<47:40>(v7274)
  t840 = extract<39:32>(v7274)
  t841 = extract<31:24>(v7274)
  t842 = extract<23:16>(v7274)
  t843 = extract<15:8>(v7274)
  t844 = extract<63:56>(v7308)
  t845 = extract<55:48>(v7308)
  t846 = extract<47:40>(v7308)
  t847 = extract<39:32>(v7308)
  t848 = extract<63:56>(v7358)
  t849 = extract<55:48>(v7358)
  t850 = extract<47:40>(v7358)
  t851 = extract<39:32>(v7358)
  t852 = extract<31:24>(v7358)
  t853 = extract<23:16>(v7358)
  t854 = extract<15:8>(v7358)
  t855 = extract<63:56>(v7565)
  t856 = extract<55:48>(v7565)
  t857 = extract<47:40>(v7565)
  t858 = extract<39:32>(v7565)
  t859 = extract<31:24>(v7565)
  t860 = extract<23:16>(v7565)
  t861 = extract<15:8>(v7565)
  t862 = extract<31:0>(v8216)
  t863 = extract<63:56>(v8246)
  t864 = extract<55:48>(v8246)
  t865 = extract<47:40>(v8246)
  t866 = extract<39:32>(v8246)
  t867 = extract<31:24>(v8246)
  t868 = extract<23:16>(v8246)
  t869 = extract<15:8>(v8246)
  t870 = extract<31:0>(v8295)
  t871 = extract<63:56>(v8544)
  t872 = extract<55:48>(v8544)
  t873 = extract<47:40>(v8544)
  t874 = extract<39:32>(v8544)
  t875 = extract<31:24>(v8544)
  t876 = extract<23:16>(v8544)
  t877 = extract<15:8>(v8544)
  t878 = (v8563 & extract<31:0>(v3912))
  t879 = (v8566 & v8616)
  t880 = (0x164688a8 * v8619)
  t881 = (v8627 + 0xbb6da9fd)
  t882 = extract<31:0>(v8586)
  t883 = (v8641 - v8632)
  t884 = (v8644 * v4537)
  t885 = (v8653 + v8632)
  t886 = (0x950a0331 - v8658)
  t887 = -(v8658)
  t888 = (v8751 + 0xd1b432a5)
  t889 = extract<31:0>(v8803)
  t890 = (v8811 - v8658)
  t891 = extract<31:24>(v8658)
  t892 = extract<23:16>(v8658)
  t893 = extract<15:8>(v8658)
  t894 = extract<31:0>(v8899)
  t895 = (v8909 - 0xd2bf69e4)
  t896 = (v8912 * v8619)
  t897 = (v8921 + 0xd2bf69e4)
  t898 = (extract<31:0>(v8935) - v8926)
  t899 = (v8942 * v4537)
  t900 = (0x6a95c45 - v8926)
  t901 = (v8963 - v8951)
  t902 = extract<31:0>(v8995)
  t903 = (v9003 - v8926)
  t904 = (extract<31:0>(v9015) - v8926)
  t905 = extract<31:0>((v8927 + v8952))
  t906 = (v9006 - v8951)
  t907 = (v9022 - v8951)
  t908 = extract<31:24>((v8927 + v8952))
  t909 = extract<23:16>((v8927 + v8952))
  t910 = extract<15:8>((v8927 + v8952))
  t911 = extract<7:0>((v8927 + v8952))
  t912 = (extract<31:0>(v9122) - extract<31:0>(v9115))
  t913 = extract<31:0>(v9115)
  t914 = extract<31:24>(v9115)
  t915 = extract<23:16>(v9115)
  t916 = extract<15:8>(v9115)
  t917 = extract<63:56>(v9370)
  t918 = extract<55:48>(v9370)
  t919 = extract<47:40>(v9370)
  t920 = extract<39:32>(v9370)
  t921 = extract<31:24>(v9370)
  t922 = extract<23:16>(v9370)
  t923 = extract<15:8>(v9370)
  t924 = extract<63:56>(v9376)
  t925 = extract<55:48>(v9376)
  t926 = extract<47:40>(v9376)
  t927 = extract<39:32>(v9376)
  t928 = extract<31:24>(v9376)
  t929 = extract<23:16>(v9376)
  t930 = extract<15:8>(v9376)
  t931 = extract<63:56>(v9382)
  t932 = extract<55:48>(v9382)
  t933 = extract<47:40>(v9382)
  t934 = extract<39:32>(v9382)
  t935 = extract<31:24>(v9382)
  t936 = extract<23:16>(v9382)
  t937 = extract<15:8>(v9382)
  t938 = extract<63:56>(v9390)
  t939 = extract<55:48>(v9390)
  t940 = extract<47:40>(v9390)
  t941 = extract<39:32>(v9390)
  t942 = extract<31:24>(v9390)
  t943 = extract<23:16>(v9390)
  t944 = extract<15:8>(v9390)
  t945 = extract<63:56>(v9420)
  t946 = extract<55:48>(v9420)
  t947 = extract<47:40>(v9420)
  t948 = extract<39:32>(v9420)
  t949 = extract<31:24>(v9420)
  t950 = extract<23:16>(v9420)
  t951 = extract<15:8>(v9420)
  t952 = extract<63:56>(v9400)
  t953 = extract<55:48>(v9400)
  t954 = extract<47:40>(v9400)
  t955 = extract<39:32>(v9400)
  t956 = extract<31:24>(v9400)
  t957 = extract<23:16>(v9400)
  t958 = extract<15:8>(v9400)
  t959 = extract<63:56>(v9404)
  t960 = extract<55:48>(v9404)
  t961 = extract<47:40>(v9404)
  t962 = extract<39:32>(v9404)
  t963 = extract<31:24>(v9404)
  t964 = extract<23:16>(v9404)
  t965 = extract<15:8>(v9404)
  t966 = extract<63:56>(v9406)
  t967 = extract<55:48>(v9406)
  t968 = extract<47:40>(v9406)
  t969 = extract<39:32>(v9406)
  t970 = extract<31:24>(v9406)
  t971 = extract<23:16>(v9406)
  t972 = extract<15:8>(v9406)
  t973 = extract<63:56>(v9412)
  t974 = extract<55:48>(v9412)
  t975 = extract<47:40>(v9412)
  t976 = extract<39:32>(v9412)
  t977 = extract<31:24>(v9412)
  t978 = extract<23:16>(v9412)
  t979 = extract<15:8>(v9412)
  t980 = extract<63:56>(v9792)
  t981 = extract<55:48>(v9792)
  t982 = extract<47:40>(v9792)
  t983 = extract<39:32>(v9792)
  t984 = extract<31:24>(v9792)
  t985 = extract<23:16>(v9792)
  t986 = extract<15:8>(v9792)
  t987 = extract<63:56>(v9422)
  t988 = extract<55:48>(v9422)
  t989 = extract<47:40>(v9422)
  t990 = extract<39:32>(v9422)
  t991 = extract<31:24>(v9422)
  t992 = extract<23:16>(v9422)
  t993 = extract<15:8>(v9422)
  t994 = extract<63:56>(v9426)
  t995 = extract<55:48>(v9426)
  t996 = extract<47:40>(v9426)
  t997 = extract<39:32>(v9426)
  t998 = extract<31:24>(v9426)
  t999 = extract<23:16>(v9426)
  t1000 = extract<15:8>(v9426)
  t1001 = concat(v9483, v9484, v9485, v9486, v9487, v9488, v9489, v9490, v9464, v9465, v9466, v9467, v9468, v9469, v9470, v9471)
  t1002 = concat(v9513, v9514, v9515, v9516, v9517, v9518, v9519, v9520, v9494, v9495, v9496, v9497, v9498, v9499, v9500, v9501)
  t1003 = concat(v9554, v9555, v9556, v9557, v9558, v9559, v9560, v9561, v9543, v9544, v9545, v9546, v9547, v9548, v9549, v9550)
  t1004 = concat(v9660, v9661, v9662, v9663, v9664, v9665, v9666, v9667, v9622, v9623, v9624, v9625, v9626, v9627, v9628, v9629)
  t1005 = concat(v9850, v9851, v9852, v9853, v9854, v9855, v9856, v9857, v9839, v9840, v9841, v9842, v9843, v9844, v9845, v9846)
  t1006 = concat(v9872, v9873, v9874, v9875, v9876, v9877, v9878, v9879, v9861, v9862, v9863, v9864, v9865, v9866, v9867, v9868)
  t1007 = concat(v9913, v9914, v9915, v9916, v9917, v9918, v9919, v9920, v9894, v9895, v9896, v9897, v9898, v9899, v9900, v9901)
  t1008 = concat(v9973, v9974, v9975, v9976, v9977, v9978, v9979, v9980, v9954, v9955, v9956, v9957, v9958, v9959, v9960, v9961)
  t1009 = concat(v10003, v10004, v10005, v10006, v10007, v10008, v10009, v10010, v9984, v9985, v9986, v9987, v9988, v9989, v9990, v9991)
  t1010 = concat(v10014, v10015, v10016, v10017, v10018, v10019, v10020, v10021, v9995, v9996, v9997, v9998, v9999, v10000, v10001, v10002)
  t1011 = extract<63:56>(v11151)
  t1012 = extract<55:48>(v11151)
  t1013 = extract<47:40>(v11151)
  t1014 = extract<39:32>(v11151)
  t1015 = extract<31:24>(v11151)
  t1016 = extract<23:16>(v11151)
  t1017 = extract<15:8>(v11151)
  t1018 = extract<63:56>(v11166)
  t1019 = extract<55:48>(v11166)
  t1020 = extract<47:40>(v11166)
  t1021 = extract<39:32>(v11166)
  t1022 = extract<31:24>(v11166)
  t1023 = extract<23:16>(v11166)
  t1024 = extract<15:8>(v11166)
  t1025 = extract<63:56>(v11179)
  t1026 = extract<55:48>(v11179)
  t1027 = extract<47:40>(v11179)
  t1028 = extract<39:32>(v11179)
  t1029 = extract<31:24>(v11179)
  t1030 = extract<23:16>(v11179)
  t1031 = extract<15:8>(v11179)
  t1032 = extract<63:56>(v11196)
  t1033 = extract<55:48>(v11196)
  t1034 = extract<47:40>(v11196)
  t1035 = extract<39:32>(v11196)
  t1036 = extract<31:24>(v11196)
  t1037 = extract<23:16>(v11196)
  t1038 = extract<15:8>(v11196)
  t1039 = extract<63:56>(v11211)
  t1040 = extract<55:48>(v11211)
  t1041 = extract<47:40>(v11211)
  t1042 = extract<39:32>(v11211)
  t1043 = extract<31:24>(v11211)
  t1044 = extract<23:16>(v11211)
  t1045 = extract<15:8>(v11211)
  t1046 = extract<63:56>(v11209)
  t1047 = extract<55:48>(v11209)
  t1048 = extract<47:40>(v11209)
  t1049 = extract<39:32>(v11209)
  t1050 = extract<31:24>(v11209)
  t1051 = extract<23:16>(v11209)
  t1052 = extract<15:8>(v11209)
  t1053 = ((v11277 == 1) ? 0x1 : 0x0)
  t1054 = extract<63:56>(v11339)
  t1055 = extract<55:48>(v11339)
  t1056 = extract<47:40>(v11339)
  t1057 = extract<39:32>(v11339)
  t1058 = extract<31:24>(v11339)
  t1059 = extract<23:16>(v11339)
  t1060 = extract<15:8>(v11339)
  t1061 = extract<63:56>(v11414)
  t1062 = extract<55:48>(v11414)
  t1063 = extract<47:40>(v11414)
  t1064 = extract<39:32>(v11414)
  t1065 = extract<31:24>(v11414)
  t1066 = extract<23:16>(v11414)
  t1067 = extract<15:8>(v11414)
  t1068 = extract<63:56>(v11392)
  t1069 = extract<55:48>(v11392)
  t1070 = extract<47:40>(v11392)
  t1071 = extract<39:32>(v11392)
  t1072 = extract<31:24>(v11392)
  t1073 = extract<23:16>(v11392)
  t1074 = extract<15:8>(v11392)
  t1075 = extract<63:56>(v11394)
  t1076 = extract<55:48>(v11394)
  t1077 = extract<47:40>(v11394)
  t1078 = extract<39:32>(v11394)
  t1079 = extract<31:24>(v11394)
  t1080 = extract<23:16>(v11394)
  t1081 = extract<15:8>(v11394)
  t1082 = extract<63:56>(v11396)
  t1083 = extract<55:48>(v11396)
  t1084 = extract<47:40>(v11396)
  t1085 = extract<39:32>(v11396)
  t1086 = extract<31:24>(v11396)
  t1087 = extract<23:16>(v11396)
  t1088 = extract<15:8>(v11396)
  t1089 = extract<63:56>(v11398)
  t1090 = extract<55:48>(v11398)
  t1091 = extract<47:40>(v11398)
  t1092 = extract<39:32>(v11398)
  t1093 = extract<31:24>(v11398)
  t1094 = extract<23:16>(v11398)
  t1095 = extract<15:8>(v11398)
  t1096 = extract<63:56>(v11333)
  t1097 = extract<55:48>(v11333)
  t1098 = extract<47:40>(v11333)
  t1099 = extract<39:32>(v11333)
  t1100 = extract<31:24>(v11333)
  t1101 = extract<23:16>(v11333)
  t1102 = extract<15:8>(v11333)
  t1103 = extract<63:56>(v11364)
  t1104 = extract<55:48>(v11364)
  t1105 = extract<47:40>(v11364)
  t1106 = extract<39:32>(v11364)
  t1107 = extract<31:24>(v11364)
  t1108 = extract<23:16>(v11364)
  t1109 = extract<15:8>(v11364)
  t1110 = extract<63:56>(v11368)
  t1111 = extract<55:48>(v11368)
  t1112 = extract<47:40>(v11368)
  t1113 = extract<39:32>(v11368)
  t1114 = extract<31:24>(v11368)
  t1115 = extract<23:16>(v11368)
  t1116 = extract<15:8>(v11368)
  t1117 = extract<63:56>(v11372)
  t1118 = extract<55:48>(v11372)
  t1119 = extract<47:40>(v11372)
  t1120 = extract<39:32>(v11372)
  t1121 = extract<31:24>(v11372)
  t1122 = extract<23:16>(v11372)
  t1123 = extract<15:8>(v11372)
  t1124 = extract<63:56>(v11606)
  t1125 = extract<55:48>(v11606)
  t1126 = extract<47:40>(v11606)
  t1127 = extract<39:32>(v11606)
  t1128 = extract<31:24>(v11606)
  t1129 = extract<23:16>(v11606)
  t1130 = extract<15:8>(v11606)
  t1131 = extract<63:56>(v11614)
  t1132 = extract<55:48>(v11614)
  t1133 = extract<47:40>(v11614)
  t1134 = extract<39:32>(v11614)
  t1135 = extract<31:24>(v11614)
  t1136 = extract<23:16>(v11614)
  t1137 = extract<15:8>(v11614)
  t1138 = extract<63:56>(v11646)
  t1139 = extract<55:48>(v11646)
  t1140 = extract<47:40>(v11646)
  t1141 = extract<39:32>(v11646)
  t1142 = extract<31:24>(v11646)
  t1143 = extract<23:16>(v11646)
  t1144 = extract<15:8>(v11646)
  t1145 = extract<63:56>(v11644)
  t1146 = extract<55:48>(v11644)
  t1147 = extract<47:40>(v11644)
  t1148 = extract<39:32>(v11644)
  t1149 = extract<31:24>(v11644)
  t1150 = extract<23:16>(v11644)
  t1151 = extract<15:8>(v11644)
  t1152 = extract<7:0>(v11792)
  t1153 = (0x2 * extract<7:0>(v11792))
  t1154 = (0x3 * extract<7:0>(v11792))
  t1155 = (0x4 * extract<7:0>(v11792))
  t1156 = (0x5 * extract<7:0>(v11792))
  t1157 = (0x6 * extract<7:0>(v11792))
  t1158 = (0x7 * extract<7:0>(v11792))
  t1159 = (0x8 * extract<7:0>(v11792))
  t1160 = (0x9 * extract<7:0>(v11792))
  t1161 = (0xa * extract<7:0>(v11792))
  t1162 = (0xb * extract<7:0>(v11792))
  t1163 = (0xc * extract<7:0>(v11792))
  t1164 = (0xd * extract<7:0>(v11792))
  t1165 = (0xe * extract<7:0>(v11792))
  t1166 = (0xf * extract<7:0>(v11792))
  t1167 = (0x10 * extract<7:0>(v11792))
  t1168 = (0x11 * extract<7:0>(v11792))
  t1169 = (0x12 * extract<7:0>(v11792))
  t1170 = (0x13 * extract<7:0>(v11792))
  t1171 = (0x14 * extract<7:0>(v11792))
  t1172 = (0x15 * extract<7:0>(v11792))
  t1173 = (0x16 * extract<7:0>(v11792))
  t1174 = (0x17 * extract<7:0>(v11792))
  t1175 = (0x18 * extract<7:0>(v11792))
  t1176 = (0x19 * extract<7:0>(v11792))
  t1177 = (0x1a * extract<7:0>(v11792))
  t1178 = (0x1b * extract<7:0>(v11792))
  t1179 = (0x1c * extract<7:0>(v11792))
  t1180 = (0x1d * extract<7:0>(v11792))
  t1181 = (0x1e * extract<7:0>(v11792))
  t1182 = (0x1f * extract<7:0>(v11792))
  t1183 = (0x20 * extract<7:0>(v11792))
  t1184 = (0x21 * extract<7:0>(v11792))
  t1185 = (0x22 * extract<7:0>(v11792))
  t1186 = (0x23 * extract<7:0>(v11792))
  t1187 = (0x24 * extract<7:0>(v11792))
  t1188 = (0x25 * extract<7:0>(v11792))
  t1189 = (0x26 * extract<7:0>(v11792))
  t1190 = (0x27 * extract<7:0>(v11792))
  t1191 = (0x28 * extract<7:0>(v11792))
  t1192 = (0x29 * extract<7:0>(v11792))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419aa334: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141528fcf: mov rbp, rsp
    rbp = v2770;

    // 0x141528fd9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141528fe4: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141528ffc: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141529008: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141529010: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141529018: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141529041: mov r10, r9
    r10 = v2876;

    // 0x141529048: add rcx, rdi
    rcx = t1;

    // 0x14152904b: mov r9, rdi
    r9 = v2846;

    // 0x14152905c: sub rdx, rcx
    rdx = t2;

    // 0x141529069: add rsi, rdx
    rsi = t3;

    // 0x14152906c: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14152907b: imul rsi, r10
    rsi = v2924;

    // 0x14152907f: add rsi, rcx
    rsi = t4;

    // 0x141529082: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141529091: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1415290a0: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1415290ca: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1415290d9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141529101: sub r9, rcx
    r9 = t5;

    // 0x141529111: add rcx, r9
    rcx = t6;

    // 0x14152911e: add rbx, rcx
    rbx = t7;

    // 0x14152912b: mov rsi, rdx
    rsi = v3050;

    // 0x14152912e: mov r10, rdx
    r10 = v3050;

    // 0x141529131: xor rsi, r14
    rsi = v3100;

    // 0x141529138: mov rdx, rsi
    rdx = v3113;

    // 0x14152914a: mov r15, rsi
    r15 = v3113;

    // 0x141529157: xor r15, rsi
    r15 = v3113;

    // 0x141529168: mov r13, r10
    r13 = v3104;

    // 0x14152916b: xor r13, r12
    r13 = v3181;

    // 0x141529172: mov rdx, r13
    rdx = v3192;

    // 0x141529179: mov r11, r13
    r11 = v3192;

    // 0x14152918a: xor r11, r13
    r11 = v3192;

    // 0x1415291bf: mov r15, r10
    r15 = v3104;

    // 0x1415291c6: xor r15, r14
    r15 = v3279;

    // 0x1415291cd: mov rdx, r15
    rdx = v3301;

    // 0x1415291d4: mov r12, r15
    r12 = v3301;

    // 0x141529217: mov r15, r10
    r15 = v3104;

    // 0x14152921a: xor r15, r14
    r15 = v3384;

    // 0x141529221: mov rdx, r15
    rdx = v3395;

    // 0x141529228: mov r12, r15
    r12 = v3395;

    // 0x141529235: xor r12, r15
    r12 = v3395;

    // 0x14152926f: add rcx, r9
    rcx = t8;

    // 0x141529283: sub rcx, rbx
    rcx = v3499;

    // 0x141529290: add rdx, rcx
    rdx = t9;

    // 0x141529293: mov r13, rdx
    r13 = v3558;

    // 0x1415292f3: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3035;

    // 0x1415292fa: mov rbx, rsi
    rbx = v3656;

    // 0x1415292fd: xor rbx, r9
    rbx = t10;

    // 0x141529300: imul rbx, r9
    rbx = t11;

    // 0x141529304: mov rdx, rbx
    rdx = v3667;

    // 0x141529307: shr rdx, 0x3c
    rdx = t12;

    // 0x14152930b: mov rax, rbx
    rax = v3667;

    // 0x141529313: shr rax, cl
    rax = t13;

    // 0x141529316: mov ecx, edx
    rcx = t14;

    // 0x141529318: shr rax, cl
    rax = t15;

    // 0x14152931b: xor rax, rbx
    rax = t16;

    // 0x14152931e: imul rax, r9
    rax = t17;

    // 0x14152932c: mov rbx, rsi
    rbx = v3656;

    // 0x14152932f: mov r12, rsi
    r12 = v3656;

    // 0x141529332: xor rbx, r9
    rbx = t18;

    // 0x141529335: imul rbx, r9
    rbx = t19;

    // 0x141529339: mov rdx, rbx
    rdx = v3727;

    // 0x14152933c: shr rdx, 0x3c
    rdx = t20;

    // 0x141529340: mov rsi, rbx
    rsi = v3727;

    // 0x141529345: shr rsi, cl
    rsi = t21;

    // 0x141529348: mov ecx, edx
    rcx = t22;

    // 0x14152934a: shr rsi, cl
    rsi = t23;

    // 0x14152934d: xor rsi, rbx
    rsi = t24;

    // 0x14152935a: mov r14, r12
    r14 = v3718;

    // 0x14152935d: xor r14, rbx
    r14 = t25;

    // 0x141529360: imul r14, rbx
    r14 = t26;

    // 0x141529364: mov rdx, r14
    rdx = v3779;

    // 0x141529367: shr rdx, 0x3c
    rdx = t27;

    // 0x14152936b: mov r15, r14
    r15 = v3779;

    // 0x141529370: shr r15, cl
    r15 = t28;

    // 0x141529373: mov ecx, edx
    rcx = t29;

    // 0x141529375: shr r15, cl
    r15 = t30;

    // 0x141529378: imul rsi, r9
    rsi = t31;

    // 0x14152937c: xor r15, r14
    r15 = t32;

    // 0x14152937f: imul r15, rbx
    r15 = t33;

    // 0x141529383: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2876;

    // 0x141529387: imul r13, rcx
    r13 = v3566;

    // 0x141529392: imul r10, rcx
    r10 = v3608;

    // 0x14152939d: xor rsi, rax
    rsi = t34;

    // 0x1415293b1: add r13, rsi
    r13 = t35;

    // 0x1415293b4: xor r15, rax
    r15 = t36;

    // 0x1415293c6: sete dl
    rdx = t37;

    // 0x1415293c9: mov esi, edx
    rsi = t38;

    // 0x1415293db: mov rbx, r12
    rbx = v3718;

    // 0x1415293de: xor rbx, r9
    rbx = t39;

    // 0x1415293e1: imul rbx, r9
    rbx = t40;

    // 0x1415293e5: mov rdx, rbx
    rdx = v3935;

    // 0x1415293e8: shr rdx, 0x3c
    rdx = t41;

    // 0x1415293ec: mov r14, rbx
    r14 = v3935;

    // 0x1415293f1: shr r14, cl
    r14 = t42;

    // 0x1415293f4: mov ecx, edx
    rcx = t43;

    // 0x1415293f6: shr r14, cl
    r14 = t44;

    // 0x1415293f9: xor r14, rbx
    r14 = t45;

    // 0x1415293fc: imul r14, r9
    r14 = t46;

    // 0x141529400: xor r14, rax
    r14 = t47;

    // 0x141529412: sete dl
    rdx = t48;

    // 0x141529415: mov r15d, edx
    r15 = t49;

    // 0x141529428: mov rbx, r12
    rbx = v3718;

    // 0x14152942b: xor rbx, r9
    rbx = t50;

    // 0x14152942e: imul rbx, r9
    rbx = t51;

    // 0x141529432: mov rdx, rbx
    rdx = v4027;

    // 0x141529435: shr rdx, 0x3c
    rdx = t52;

    // 0x141529439: mov r14, rbx
    r14 = v4027;

    // 0x14152943e: shr r14, cl
    r14 = t53;

    // 0x141529441: mov ecx, edx
    rcx = t54;

    // 0x141529443: shr r14, cl
    r14 = t55;

    // 0x141529446: xor r14, rbx
    r14 = t56;

    // 0x141529449: imul r14, r9
    r14 = t57;

    // 0x14152944d: xor r14, rax
    r14 = t58;

    // 0x141529450: mov ebx, r15d
    rbx = t49;

    // 0x141529453: and bl, sil
    rbx = t59;

    // 0x141529465: sete cl
    rcx = t60;

    // 0x141529468: mov edi, ecx
    rdi = t61;

    // 0x14152947a: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2957;

    // 0x141529481: mov r14, rsi
    r14 = v4119;

    // 0x141529484: xor r14, r9
    r14 = t62;

    // 0x141529487: imul r14, r9
    r14 = t63;

    // 0x14152948b: mov rdx, r14
    rdx = v4130;

    // 0x14152948e: shr rdx, 0x3c
    rdx = t64;

    // 0x141529492: mov rax, r14
    rax = v4130;

    // 0x141529498: shr rax, cl
    rax = t65;

    // 0x14152949b: mov ecx, edx
    rcx = t66;

    // 0x14152949d: shr rax, cl
    rax = t67;

    // 0x1415294a0: xor rax, r14
    rax = t68;

    // 0x1415294a3: imul rax, r9
    rax = t69;

    // 0x1415294b1: mov r14, rsi
    r14 = v4119;

    // 0x1415294b4: mov r12, rsi
    r12 = v4119;

    // 0x1415294b7: xor r14, r9
    r14 = t70;

    // 0x1415294ba: imul r14, r9
    r14 = t71;

    // 0x1415294be: mov rdx, r14
    rdx = v4188;

    // 0x1415294c1: shr rdx, 0x3c
    rdx = t72;

    // 0x1415294c5: mov r15, r14
    r15 = v4188;

    // 0x1415294cb: shr r15, cl
    r15 = t73;

    // 0x1415294ce: mov ecx, edx
    rcx = t74;

    // 0x1415294d0: shr r15, cl
    r15 = t75;

    // 0x1415294d3: xor r15, r14
    r15 = t76;

    // 0x1415294d6: imul r15, r9
    r15 = t77;

    // 0x1415294da: movzx ecx, bl
    rcx = t78;

    // 0x1415294dd: and ecx, edi
    rcx = t79;

    // 0x1415294e3: imul r13, rcx
    r13 = t80;

    // 0x1415294e7: xor r15, rax
    r15 = t81;

    // 0x1415294f6: xor rcx, r15
    rcx = t82;

    // 0x141529500: sete sil
    rsi = t83;

    // 0x14152950e: mov r14, r12
    r14 = v4179;

    // 0x141529511: xor r14, rbx
    r14 = t84;

    // 0x141529514: imul r14, rbx
    r14 = t85;

    // 0x141529518: mov rdx, r14
    rdx = v4307;

    // 0x14152951b: shr rdx, 0x3c
    rdx = t86;

    // 0x14152951f: mov r15, r14
    r15 = v4307;

    // 0x141529525: shr r15, cl
    r15 = t87;

    // 0x141529528: mov ecx, edx
    rcx = t88;

    // 0x14152952a: shr r15, cl
    r15 = t89;

    // 0x14152952d: xor r15, r14
    r15 = t90;

    // 0x141529530: imul r15, rbx
    r15 = t91;

    // 0x141529534: xor r15, rax
    r15 = t92;

    // 0x141529544: xor rcx, r15
    rcx = t93;

    // 0x14152954e: sete r14b
    r14 = t94;

    // 0x14152955c: mov rdi, r12
    rdi = v4179;

    // 0x14152955f: mov rdx, r12
    rdx = v4179;

    // 0x141529562: xor rdx, r15
    rdx = t95;

    // 0x141529565: imul rdx, r15
    rdx = t96;

    // 0x141529569: mov r9, rdx
    r9 = v4401;

    // 0x14152956c: shr r9, 0x3c
    r9 = t97;

    // 0x141529570: mov r12, rdx
    r12 = v4401;

    // 0x141529576: shr r12, cl
    r12 = t98;

    // 0x141529579: mov ecx, r9d
    rcx = t99;

    // 0x14152957c: shr r12, cl
    r12 = t100;

    // 0x14152957f: xor r12, rdx
    r12 = t101;

    // 0x141529582: imul r12, r15
    r12 = t102;

    // 0x141529586: xor r12, rax
    r12 = t103;

    // 0x141529595: xor rdx, r12
    rdx = t104;

    // 0x14152959f: sete cl
    rcx = t105;

    // 0x1415295a2: mov rbx, rcx
    rbx = v4480;

    // 0x1415295a5: and r14d, esi
    r14 = t106;

    // 0x1415295b2: mov r9, rdi
    r9 = v4390;

    // 0x1415295b5: xor r9, rsi
    r9 = t107;

    // 0x1415295b8: imul r9, rsi
    r9 = t108;

    // 0x1415295bc: mov rdx, r9
    rdx = v4503;

    // 0x1415295bf: shr rdx, 0x3c
    rdx = t109;

    // 0x1415295c3: mov rdi, r9
    rdi = v4503;

    // 0x1415295c9: shr rdi, cl
    rdi = t110;

    // 0x1415295cc: mov ecx, edx
    rcx = t111;

    // 0x1415295ce: shr rdi, cl
    rdi = t112;

    // 0x1415295d1: and ebx, r14d
    rbx = t113;

    // 0x1415295d8: xor rdi, r9
    rdi = t114;

    // 0x1415295db: imul rdi, rsi
    rdi = t115;

    // 0x1415295df: xor rdi, rax
    rdi = t116;

    // 0x1415295e9: mov rcx, rdi
    rcx = v4567;

    // 0x1415295ec: sub rcx, r13
    rcx = t117;

    // 0x1415295f9: add rax, rcx
    rax = t118;

    // 0x141529606: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2983;

    // 0x14152960a: mov r9, rdi
    r9 = v4607;

    // 0x14152960d: xor r9, rsi
    r9 = t119;

    // 0x141529610: imul r9, rsi
    r9 = t120;

    // 0x141529614: mov rdx, r9
    rdx = v4618;

    // 0x141529617: shr rdx, 0x3c
    rdx = t121;

    // 0x14152961b: mov r14, r9
    r14 = v4618;

    // 0x141529621: shr r14, cl
    r14 = t122;

    // 0x141529624: mov ecx, edx
    rcx = t123;

    // 0x141529626: shr r14, cl
    r14 = t124;

    // 0x141529629: xor r14, r9
    r14 = t125;

    // 0x14152962c: imul r14, rsi
    r14 = t126;

    // 0x14152963a: mov r15, rdi
    r15 = v4607;

    // 0x14152963d: xor r15, rsi
    r15 = t127;

    // 0x141529640: imul r15, rsi
    r15 = t128;

    // 0x141529644: mov rdx, r15
    rdx = v4674;

    // 0x141529647: shr rdx, 0x3c
    rdx = t129;

    // 0x14152964b: mov r9, r15
    r9 = v4674;

    // 0x141529651: shr r9, cl
    r9 = t130;

    // 0x141529654: mov ecx, edx
    rcx = t131;

    // 0x141529656: shr r9, cl
    r9 = t132;

    // 0x141529659: xor r9, r15
    r9 = t133;

    // 0x14152965c: imul r9, rsi
    r9 = t134;

    // 0x141529660: xor r14, r9
    r14 = t135;

    // 0x14152966d: xor r15, r14
    r15 = t136;

    // 0x14152967a: mov r14, rdi
    r14 = v4607;

    // 0x14152967d: xor r14, rsi
    r14 = t137;

    // 0x141529680: imul r14, rsi
    r14 = t138;

    // 0x141529684: mov rdx, r14
    rdx = v4746;

    // 0x141529687: shr rdx, 0x3c
    rdx = t139;

    // 0x14152968b: mov r12, r14
    r12 = v4746;

    // 0x141529691: shr r12, cl
    r12 = t140;

    // 0x141529694: mov ecx, edx
    rcx = t141;

    // 0x141529696: shr r12, cl
    r12 = t142;

    // 0x141529699: xor r12, r14
    r12 = t143;

    // 0x14152969c: imul r12, rsi
    r12 = t144;

    // 0x1415296a0: xor r12, r9
    r12 = t145;

    // 0x1415296ad: xor rcx, r12
    rcx = t146;

    // 0x1415296b0: imul rax, rbx
    rax = t147;

    // 0x1415296b7: or rcx, r15
    rcx = t148;

    // 0x1415296ba: sete r14b
    r14 = t149;

    // 0x1415296c8: mov r15, rdi
    r15 = v4607;

    // 0x1415296cb: xor r15, rsi
    r15 = t150;

    // 0x1415296ce: imul r15, rsi
    r15 = t151;

    // 0x1415296d2: mov rdx, r15
    rdx = v4838;

    // 0x1415296d5: shr rdx, 0x3c
    rdx = t152;

    // 0x1415296d9: mov r12, r15
    r12 = v4838;

    // 0x1415296df: shr r12, cl
    r12 = t153;

    // 0x1415296e2: mov ecx, edx
    rcx = t154;

    // 0x1415296e4: shr r12, cl
    r12 = t155;

    // 0x1415296e7: xor r12, r15
    r12 = t156;

    // 0x1415296ea: imul r12, rsi
    r12 = t157;

    // 0x1415296ee: xor r12, r9
    r12 = t158;

    // 0x141529703: sete cl
    rcx = t159;

    // 0x141529706: and ecx, r14d
    rcx = t160;

    // 0x141529709: mov r10, rcx
    r10 = v4905;

    // 0x14152971d: mov rcx, rdi
    rcx = v4607;

    // 0x141529720: xor rcx, rsi
    rcx = t161;

    // 0x141529723: imul rcx, rsi
    rcx = t162;

    // 0x141529727: mov rdx, rcx
    rdx = v4936;

    // 0x14152972a: shr rdx, 0x3c
    rdx = t163;

    // 0x14152972e: mov r15, rcx
    r15 = v4936;

    // 0x141529731: mov rdi, rcx
    rdi = v4936;

    // 0x14152973b: shr r15, cl
    r15 = t164;

    // 0x14152973e: mov ecx, edx
    rcx = t165;

    // 0x141529740: shr r15, cl
    r15 = t166;

    // 0x141529743: xor r15, rdi
    r15 = t167;

    // 0x141529746: imul r15, rsi
    r15 = t168;

    // 0x14152974a: xor r15, r9
    r15 = t169;

    // 0x14152974d: add rax, r13
    rax = t170;

    // 0x141529750: sub r15, rax
    r15 = t171;

    // 0x14152975d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3104;

    // 0x141529761: xor rcx, rsi
    rcx = v5010;

    // 0x141529768: mov rdx, rcx
    rdx = v5021;

    // 0x14152976f: mov rdi, rcx
    rdi = v5021;

    // 0x141529772: mov r9, rcx
    r9 = v5021;

    // 0x14152978a: add r14, r15
    r14 = t172;

    // 0x14152978d: xor rdi, r9
    rdi = v5036;

    // 0x141529797: imul r14, r10
    r14 = t173;

    // 0x14152979b: mov rdx, rdi
    rdx = v5077;

    // 0x1415297a5: sub rdx, rax
    rdx = t174;

    // 0x1415297a8: mov rcx, rdx
    rcx = v5101;

    // 0x1415297ab: sub rcx, r14
    rcx = t175;

    // 0x1415297b8: add rsi, rcx
    rsi = t176;

    // 0x1415297c0: mov r8, rsi
    r8 = v5129;

    // 0x1415297c3: mov r10, qword ptr [rbp - 0x68]
    r10 = v2848;

    // 0x1415297e0: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3860;

    // 0x1415297e7: sub rsi, rax
    rsi = t177;

    // 0x1415297ea: add rsi, rdi
    rsi = t178;

    // 0x1415297ed: sub rsi, r14
    rsi = t179;

    // 0x1415297f4: sub rsi, r8
    rsi = v5187;

    // 0x141529801: add rdi, rsi
    rdi = t180;

    // 0x141529804: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4238;

    // 0x14152981c: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4567;

    // 0x14152982d: add rdx, rsi
    rdx = t181;

    // 0x141529830: sub rdx, r14
    rdx = t182;

    // 0x141529833: sub rdx, r8
    rdx = v5293;

    // 0x141529836: sub rdx, rdi
    rdx = v5301;

    // 0x141529843: add r8, rdx
    r8 = t183;

    // 0x141529850: mov r12, qword ptr [rbp - 0x70]
    r12 = v2831;

    // 0x141529854: mov r13, r12
    r13 = v5329;

    // 0x141529857: xor r13, r11
    r13 = t184;

    // 0x14152985a: imul r13, r11
    r13 = t185;

    // 0x14152985e: mov rsi, r13
    rsi = v5340;

    // 0x141529861: shr rsi, 0x3c
    rsi = t186;

    // 0x141529868: mov rdi, r10
    rdi = v5135;

    // 0x141529871: mov r15, r13
    r15 = v5340;

    // 0x141529876: shr r15, cl
    r15 = t187;

    // 0x141529879: mov ecx, esi
    rcx = t188;

    // 0x14152987b: shr r15, cl
    r15 = t189;

    // 0x14152987e: add r14, rax
    r14 = t190;

    // 0x14152988b: mov rsi, r12
    rsi = v5329;

    // 0x14152988e: mov r9, r12
    r9 = v5329;

    // 0x141529891: xor rsi, r10
    rsi = t191;

    // 0x141529894: imul rsi, r10
    rsi = t192;

    // 0x141529898: mov r12, rsi
    r12 = v5414;

    // 0x14152989b: shr r12, 0x3c
    r12 = t193;

    // 0x14152989f: mov rax, rsi
    rax = v5414;

    // 0x1415298a4: shr rax, cl
    rax = t194;

    // 0x1415298a7: mov ecx, r12d
    rcx = t195;

    // 0x1415298aa: shr rax, cl
    rax = t196;

    // 0x1415298ad: xor r15, r13
    r15 = t197;

    // 0x1415298b0: imul r15, r11
    r15 = t198;

    // 0x1415298b4: xor rax, rsi
    rax = t199;

    // 0x1415298b7: imul rax, r10
    rax = t200;

    // 0x1415298bb: xor rax, r15
    rax = t201;

    // 0x1415298c8: mov r11, r9
    r11 = v5405;

    // 0x1415298cb: xor r11, r10
    r11 = t202;

    // 0x1415298ce: imul r11, r10
    r11 = t203;

    // 0x1415298d2: mov rsi, r11
    rsi = v5488;

    // 0x1415298d5: shr rsi, 0x3c
    rsi = t204;

    // 0x1415298d9: mov r12, r11
    r12 = v5488;

    // 0x1415298de: shr r12, cl
    r12 = t205;

    // 0x1415298e1: mov ecx, esi
    rcx = t206;

    // 0x1415298e3: shr r12, cl
    r12 = t207;

    // 0x1415298f0: xor rcx, rax
    rcx = t208;

    // 0x1415298f3: xor r12, r11
    r12 = t209;

    // 0x1415298f6: imul r12, r10
    r12 = t210;

    // 0x1415298fa: xor r12, r15
    r12 = t211;

    // 0x141529907: xor rax, r12
    rax = t212;

    // 0x14152990a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4538;

    // 0x141529921: mov r11, qword ptr [rbp - 0x50]
    r11 = v2876;

    // 0x14152992f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5133;

    // 0x141529933: lea r12, [r14 + rdi]
    r12 = v5393;

    // 0x141529937: add r12, qword ptr [rbp - 0x60]
    r12 = v5624;

    // 0x14152993b: add r12, r8
    r12 = v5626;

    // 0x141529948: sub r13, r12
    r13 = t213;

    // 0x14152994b: imul r13, rsi
    r13 = v5644;

    // 0x14152994f: or rax, rcx
    rax = t214;

    // 0x141529952: sete r10b
    r10 = t215;

    // 0x141529960: mov rax, r9
    rax = v5405;

    // 0x141529963: mov rdi, r9
    rdi = v5405;

    // 0x141529966: xor rax, r8
    rax = t216;

    // 0x141529969: imul rax, r8
    rax = t217;

    // 0x14152996d: mov rbx, rax
    rbx = v5678;

    // 0x141529970: shr rbx, 0x3c
    rbx = t218;

    // 0x141529974: mov rsi, rax
    rsi = v5678;

    // 0x141529979: shr rsi, cl
    rsi = t219;

    // 0x14152997c: mov ecx, ebx
    rcx = t220;

    // 0x14152997e: shr rsi, cl
    rsi = t221;

    // 0x141529981: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3052;

    // 0x141529985: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3830;

    // 0x14152999b: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3635;

    // 0x1415299a2: mov r9, qword ptr [rbp - 0x90]
    r9 = v3845;

    // 0x1415299ad: xor rsi, rax
    rsi = t222;

    // 0x1415299b0: imul rsi, r8
    rsi = t223;

    // 0x1415299b4: and r11b, r10b
    r11 = t224;

    // 0x1415299b7: xor rsi, r15
    rsi = t225;

    // 0x1415299cc: sete cl
    rcx = t226;

    // 0x1415299cf: movzx eax, r11b
    rax = t227;

    // 0x1415299d3: and ecx, eax
    rcx = t228;

    // 0x1415299d5: mov r8, rcx
    r8 = v5790;

    // 0x1415299e2: xor rdi, rax
    rdi = t229;

    // 0x1415299e5: imul rdi, rax
    rdi = t230;

    // 0x1415299e9: mov rsi, rdi
    rsi = v5808;

    // 0x1415299ec: shr rsi, 0x3c
    rsi = t231;

    // 0x1415299f0: mov r11, rdi
    r11 = v5808;

    // 0x1415299f5: shr r11, cl
    r11 = t232;

    // 0x1415299f8: mov ecx, esi
    rcx = t233;

    // 0x1415299fa: shr r11, cl
    r11 = t234;

    // 0x1415299fd: xor r11, rdi
    r11 = t235;

    // 0x141529a00: imul r11, rax
    r11 = t236;

    // 0x141529a04: xor r11, r15
    r11 = t237;

    // 0x141529a07: sub r11, r14
    r11 = t238;

    // 0x141529a0a: sub r11, qword ptr [rbp - 0x40]
    r11 = v5860;

    // 0x141529a0e: sub r11, qword ptr [rbp - 0x60]
    r11 = v5868;

    // 0x141529a12: sub r11, qword ptr [rbp - 0x80]
    r11 = v5876;

    // 0x141529a16: sub r11, r13
    r11 = t239;

    // 0x141529a23: add rax, r11
    rax = t240;

    // 0x141529a26: add r12, qword ptr [rbp - 0x110]
    r12 = t241;

    // 0x141529a2d: add r12, r13
    r12 = t242;

    // 0x141529a3a: add rcx, r12
    rcx = t243;

    // 0x141529a3d: mov r13, r8
    r13 = v5797;

    // 0x141529a47: imul rax, r8
    rax = t244;

    // 0x141529a4b: add rcx, rax
    rcx = t245;

    // 0x141529a52: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5716;

    // 0x141529a56: mov r15, rcx
    r15 = v5972;

    // 0x141529a59: mov rax, qword ptr [rbp - 0xc8]
    rax = v2805;

    // 0x141529a60: sub r15, rax
    r15 = t246;

    // 0x141529a63: or r13, qword ptr [rbp - 0x130]
    r13 = t247;

    // 0x141529a6a: imul r15, r13
    r15 = t248;

    // 0x141529a6e: add r15, rax
    r15 = t249;

    // 0x141529a7b: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2846;

    // 0x141529a82: imul rax, r14
    rax = t250;

    // 0x141529a90: add rsi, rax
    rsi = t251;

    // 0x141529a93: imul rsi, qword ptr [rbp - 0x38]
    rsi = t252;

    // 0x141529aa2: imul rax, r14
    rax = t253;

    // 0x141529aa6: sub rax, rsi
    rax = t254;

    // 0x141529ab3: add rdx, rax
    rdx = t255;

    // 0x141529ab6: imul rdx, qword ptr [rbp - 0x30]
    rdx = t256;

    // 0x141529abb: add rdx, rsi
    rdx = t257;

    // 0x141529ac8: mov rax, r14
    rax = v6007;

    // 0x141529acb: imul rax, rsi
    rax = t258;

    // 0x141529acf: sub rax, rdx
    rax = t259;

    // 0x141529adc: add rdi, rax
    rdi = t260;

    // 0x141529ae2: imul rsi, r14
    rsi = t261;

    // 0x141529af0: imul r14, r8
    r14 = t262;

    // 0x141529b14: lea rax, [rdi + rcx]
    rax = v6081;

    // 0x141529b18: add r8, rdi
    r8 = v6081;

    // 0x141529b1b: add r9, rdi
    r9 = v6081;

    // 0x141529b1e: add r11, rdi
    r11 = v6081;

    // 0x141529b2b: mov r12, qword ptr [rbp - 0x68]
    r12 = v2848;

    // 0x141529b32: sub rsi, rdx
    rsi = t263;

    // 0x141529b35: add rsi, rdi
    rsi = t264;

    // 0x141529b38: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4905;

    // 0x141529b3f: imul rax, rcx
    rax = t265;

    // 0x141529b43: sub r8, rax
    r8 = t266;

    // 0x141529b46: mov r10, qword ptr [rbp - 0x48]
    r10 = v3509;

    // 0x141529b4e: sub r9, rax
    r9 = t267;

    // 0x141529b51: sub r9, r8
    r9 = v6195;

    // 0x141529b54: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5235;

    // 0x141529b5c: sub r11, rax
    r11 = t268;

    // 0x141529b5f: sub r11, r8
    r11 = v6217;

    // 0x141529b62: sub r11, r9
    r11 = v6225;

    // 0x141529b6a: sub rsi, rax
    rsi = t269;

    // 0x141529b6d: sub rsi, r8
    rsi = v6245;

    // 0x141529b70: sub rsi, r9
    rsi = v6253;

    // 0x141529b73: sub rsi, r11
    rsi = v6261;

    // 0x141529b80: add rdi, rsi
    rdi = t270;

    // 0x141529b83: add rdx, r14
    rdx = t271;

    // 0x141529b86: add rdx, rax
    rdx = t272;

    // 0x141529b89: add rdx, r8
    rdx = v6295;

    // 0x141529b8c: add rdx, r9
    rdx = v6303;

    // 0x141529b8f: add rdx, r11
    rdx = v6311;

    // 0x141529b9c: add rax, rdx
    rax = t273;

    // 0x141529ba3: imul rdi, r13
    rdi = t274;

    // 0x141529ba7: add rax, rdi
    rax = t275;

    // 0x141529baa: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4368;

    // 0x141529bb1: or rsi, qword ptr [rbp - 0xb0]
    rsi = t276;

    // 0x141529bba: or rsi, qword ptr [rbp - 0xa0]
    rsi = t277;

    // 0x141529bc1: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x141529bc5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5953;

    // 0x141529bd4: setne dl
    rdx = t278;

    // 0x141529bd7: mov sil, byte ptr [rbp - 0xc0]
    rsi = t279;

    // 0x141529bde: or sil, byte ptr [rbp - 0xd0]
    rsi = t279;

    // 0x141529be5: mov al, byte ptr [rbp - 0xd8]
    rax = t280;

    // 0x141529beb: or al, dl
    rax = t281;

    // 0x141529bed: or sil, al
    rsi = t282;

    // 0x141529bf0: or edx, ecx
    rdx = t283;

    // 0x141529bf2: mov r15, rcx
    r15 = v6175;

    // 0x141529bf5: or edx, r10d
    rdx = t283;

    // 0x141529bf8: or edx, ebx
    rdx = t283;

    // 0x141529bfa: movzx eax, sil
    rax = t284;

    // 0x141529bfe: and eax, edx
    rax = t285;

    // 0x141529c00: or rax, r13
    rax = t286;

    // 0x141529c0d: imul rcx, rax
    rcx = t287;

    // 0x141529c1b: add rax, rcx
    rax = t288;

    // 0x141529c1e: imul rax, qword ptr [rbp - 0x70]
    rax = t289;

    // 0x141529c48: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2970;

    // 0x141529c61: mov rax, qword ptr [rbp - 0x38]
    rax = v4238;

    // 0x141529c65: imul rdx, rax
    rdx = t290;

    // 0x141529c6d: mov rdx, rax
    rdx = v6562;

    // 0x141529c70: mov rbx, rax
    rbx = v6562;

    // 0x141529c9a: add r14, rax
    r14 = v6606;

    // 0x141529c9d: mov rdx, r14
    rdx = v6610;

    // 0x141529ca0: mov r13, qword ptr [rbp - 0x30]
    r13 = v4538;

    // 0x141529cbd: sub rax, rdx
    rax = v6606;

    // 0x141529cc0: add r8, rax
    r8 = v6643;

    // 0x141529cc3: mov rdx, r8
    rdx = v6651;

    // 0x141529cd1: sub rax, rdx
    rax = v6643;

    // 0x141529ce2: add rcx, rax
    rcx = v6676;

    // 0x141529d01: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2996;

    // 0x141529d13: mov rdi, rbx
    rdi = v6581;

    // 0x141529d3d: add r11, rax
    r11 = v6768;

    // 0x141529d40: mov rdi, r11
    rdi = v6772;

    // 0x141529d5c: sub rax, rdi
    rax = v6768;

    // 0x141529d5f: add r12, rax
    r12 = v6803;

    // 0x141529d62: mov rsi, r12
    rsi = v6811;

    // 0x141529d70: sub rax, rsi
    rax = v6803;

    // 0x141529d81: add rcx, rax
    rcx = v6836;

    // 0x141529d96: mov rdi, r10
    rdi = v6189;

    // 0x141529da3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3009;

    // 0x141529db5: mov r9, rbx
    r9 = v6581;

    // 0x141529db8: mov rdx, rbx
    rdx = v6581;

    // 0x141529de2: add r10, rax
    r10 = v6932;

    // 0x141529de5: mov rdx, r10
    rdx = v6936;

    // 0x141529df3: mov rsi, r13
    rsi = v6620;

    // 0x141529e04: sub rax, rdx
    rax = v6932;

    // 0x141529e07: add rbx, rax
    rbx = v6969;

    // 0x141529e0a: mov rdx, rbx
    rdx = v6977;

    // 0x141529e18: sub rax, rdx
    rax = v6969;

    // 0x141529e29: add rcx, rax
    rcx = v7002;

    // 0x141529e48: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3022;

    // 0x141529e4f: imul rax, rcx
    rax = t291;

    // 0x141529e5a: mov rdx, r9
    rdx = v6905;

    // 0x141529e5d: imul rdx, rcx
    rdx = t292;

    // 0x141529e6f: imul r9, rcx
    r9 = t293;

    // 0x141529e7d: imul rax, rdx
    rax = t294;

    // 0x141529e81: add r9, rax
    r9 = t295;

    // 0x141529e84: mov rdx, r9
    rdx = v7098;

    // 0x141529e87: imul rdx, r13
    rdx = t296;

    // 0x141529e9c: imul r13, rcx
    r13 = t297;

    // 0x141529ea0: sub rax, rdx
    rax = t298;

    // 0x141529ea3: add r13, rax
    r13 = t299;

    // 0x141529ea6: mov rdx, r13
    rdx = v7137;

    // 0x141529ea9: imul rdx, r15
    rdx = t300;

    // 0x141529eb4: sub rax, rdx
    rax = t301;

    // 0x141529ec1: imul rcx, rdx
    rcx = t302;

    // 0x141529ec5: add rcx, rax
    rcx = t303;

    // 0x141529ecf: mov rcx, rax
    rcx = v7162;

    // 0x141529ed2: mov rax, rdi
    rax = v6884;

    // 0x141529eea: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6564;

    // 0x141529eee: add rcx, rdi
    rcx = t304;

    // 0x141529ef1: imul rcx, rsi
    rcx = t305;

    // 0x141529ef9: sub rdi, rcx
    rdi = t306;

    // 0x141529f06: add rdx, rdi
    rdx = t307;

    // 0x141529f09: imul rdx, r15
    rdx = t308;

    // 0x141529f11: sub rdi, rdx
    rdi = t309;

    // 0x141529f23: or rax, r15
    rax = v6455;

    // 0x141529f34: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2957;

    // 0x141529f3b: imul rcx, rsi
    rcx = t310;

    // 0x141529f3f: mov r15, qword ptr [rbp - 0xd0]
    r15 = v6523;

    // 0x141529f46: sub rcx, r15
    rcx = t311;

    // 0x141529f53: lea rdi, [rcx + rax]
    rdi = t312;

    // 0x141529f57: imul rdi, qword ptr [rbp - 0x38]
    rdi = t313;

    // 0x141529f66: imul rdx, rsi
    rdx = t314;

    // 0x141529f6a: lea rsi, [r15 + rdi]
    rsi = t315;

    // 0x141529f75: sub rdx, rsi
    rdx = t316;

    // 0x141529f78: lea rsi, [rdx + rax]
    rsi = t317;

    // 0x141529f7c: imul rsi, qword ptr [rbp - 0x30]
    rsi = t318;

    // 0x141529f81: sub rax, rsi
    rax = t319;

    // 0x141529f84: add rcx, rax
    rcx = t320;

    // 0x141529f87: add rdx, rax
    rdx = t321;

    // 0x141529f8a: add rax, qword ptr [rbp - 0xf0]
    rax = t322;

    // 0x141529f91: sub rax, r15
    rax = t323;

    // 0x141529f94: sub rcx, rdi
    rcx = t324;

    // 0x141529f97: sub rax, rdi
    rax = t325;

    // 0x141529f9a: add rdi, rsi
    rdi = t326;

    // 0x141529f9d: add rsi, qword ptr [rbp - 0x88]
    rsi = t327;

    // 0x141529fa4: neg rdi
    rdi = t328;

    // 0x141529fa7: imul rdi, qword ptr [rbp - 0x48]
    rdi = t329;

    // 0x141529fac: sub rcx, rdi
    rcx = t330;

    // 0x141529faf: sub rdx, rdi
    rdx = t331;

    // 0x141529fb2: sub rax, rdi
    rax = t332;

    // 0x141529fb5: add rsi, rdi
    rsi = t333;

    // 0x141529fbd: sub rdx, rcx
    rdx = v7477;

    // 0x141529fc0: sub rax, rcx
    rax = v7485;

    // 0x141529fc3: add rsi, rcx
    rsi = v7493;

    // 0x141529fc6: mov r15, qword ptr [rbp - 0x28]
    r15 = v5567;

    // 0x141529fce: sub rax, rdx
    rax = v7513;

    // 0x141529fd1: add rsi, rdx
    rsi = v7521;

    // 0x141529fde: add rcx, rsi
    rcx = t334;

    // 0x141529fe1: imul rax, qword ptr [rbp - 0x40]
    rax = t335;

    // 0x141529fe6: add rcx, rax
    rcx = t336;

    // 0x141529fe9: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x141529ff4: mov rax, qword ptr [rbp - 0xb0]
    rax = v6583;

    // 0x14152a009: add rax, qword ptr [rbp - 0x70]
    rax = v6545;

    // 0x14152a00d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6622;

    // 0x14152a014: add rax, rdx
    rax = v7602;

    // 0x14152a017: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v6661;

    // 0x14152a01e: mov rcx, qword ptr [rbp - 0x180]
    rcx = v6709;

    // 0x14152a029: add rsi, rdx
    rsi = v7602;

    // 0x14152a02c: sub r14, rsi
    r14 = v6610;

    // 0x14152a02f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6690;

    // 0x14152a036: sub rdx, rcx
    rdx = v7634;

    // 0x14152a039: sub r14, rcx
    r14 = v7626;

    // 0x14152a03c: add rax, rdi
    rax = v7616;

    // 0x14152a03f: sub r8, rdi
    r8 = v6651;

    // 0x14152a042: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5235;

    // 0x14152a04a: add rax, rdx
    rax = v7670;

    // 0x14152a04d: sub r14, rdx
    r14 = v7644;

    // 0x14152a050: sub r8, rdx
    r8 = v7660;

    // 0x14152a057: add rax, r14
    rax = v7698;

    // 0x14152a05a: sub r8, r14
    r8 = v7690;

    // 0x14152a05d: mov r15, qword ptr [rbp - 0x40]
    r15 = v5986;

    // 0x14152a065: add r8, rax
    r8 = v7702;

    // 0x14152a068: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x14152a073: mov rax, qword ptr [rbp - 0xa8]
    rax = v6745;

    // 0x14152a088: add rax, qword ptr [rbp - 0xc8]
    rax = v6728;

    // 0x14152a08f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6782;

    // 0x14152a096: add rax, rdx
    rax = v7761;

    // 0x14152a099: mov rdi, qword ptr [rbp - 0x198]
    rdi = v6821;

    // 0x14152a0a0: mov r8, qword ptr [rbp - 0x170]
    r8 = v6869;

    // 0x14152a0ab: add rdi, rdx
    rdi = v7761;

    // 0x14152a0ae: sub r11, rdi
    r11 = v6772;

    // 0x14152a0b1: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6850;

    // 0x14152a0b8: sub rdx, r8
    rdx = v7793;

    // 0x14152a0bb: sub r11, r8
    r11 = v7785;

    // 0x14152a0be: add rax, rcx
    rax = v7775;

    // 0x14152a0c1: sub r12, rcx
    r12 = v6811;

    // 0x14152a0c8: add rax, rdx
    rax = v7827;

    // 0x14152a0cb: sub r11, rdx
    r11 = v7803;

    // 0x14152a0ce: sub r12, rdx
    r12 = v7819;

    // 0x14152a0d1: mov r8, qword ptr [rbp - 0x28]
    r8 = v5567;

    // 0x14152a0d9: add rax, r11
    rax = v7857;

    // 0x14152a0dc: sub r12, r11
    r12 = v7847;

    // 0x14152a0e3: add r12, rax
    r12 = v7861;

    // 0x14152a0ed: mov rax, qword ptr [rbp - 0x98]
    rax = v6909;

    // 0x14152a102: add rax, qword ptr [rbp - 0xc0]
    rax = v6890;

    // 0x14152a109: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v6946;

    // 0x14152a110: add rax, rdx
    rax = v7916;

    // 0x14152a113: mov rdi, qword ptr [rbp - 0x188]
    rdi = v6987;

    // 0x14152a11a: mov r11, qword ptr [rbp - 0x168]
    r11 = v7035;

    // 0x14152a125: add rdi, rdx
    rdi = v7916;

    // 0x14152a128: sub r10, rdi
    r10 = v6936;

    // 0x14152a12b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7016;

    // 0x14152a132: sub rdx, r11
    rdx = v7948;

    // 0x14152a135: sub r10, r11
    r10 = v7940;

    // 0x14152a138: add rax, rcx
    rax = v7930;

    // 0x14152a13b: sub rbx, rcx
    rbx = v6977;

    // 0x14152a142: add rax, rdx
    rax = v7982;

    // 0x14152a145: sub r10, rdx
    r10 = v7958;

    // 0x14152a148: sub rbx, rdx
    rbx = v7974;

    // 0x14152a14b: mov rdi, r8
    rdi = v7855;

    // 0x14152a152: add rax, r10
    rax = v8012;

    // 0x14152a155: sub rbx, r10
    rbx = v8002;

    // 0x14152a158: mov r10, r15
    r10 = v7718;

    // 0x14152a15f: add rbx, rax
    rbx = v8016;

    // 0x14152a169: mov r11, r14
    r11 = v7732;

    // 0x14152a16c: mov rax, qword ptr [rbp - 0x80]
    rax = v7071;

    // 0x14152a17a: imul rax, rcx
    rax = t337;

    // 0x14152a17e: add rax, qword ptr [rbp - 0xb8]
    rax = t338;

    // 0x14152a185: mov rdx, qword ptr [rbp - 0x190]
    rdx = v7108;

    // 0x14152a18c: add rax, rdx
    rax = t339;

    // 0x14152a18f: mov r8, qword ptr [rbp - 0x178]
    r8 = v7147;

    // 0x14152a196: mov rbx, qword ptr [rbp - 0x160]
    rbx = v7199;

    // 0x14152a19d: lea rcx, [r8 + rbx]
    rcx = v8085;

    // 0x14152a1a1: add r8, rdx
    r8 = t340;

    // 0x14152a1a4: sub r9, r8
    r9 = t341;

    // 0x14152a1a7: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7176;

    // 0x14152a1ae: sub rdx, rbx
    rdx = v8107;

    // 0x14152a1b1: sub r9, rbx
    r9 = v8099;

    // 0x14152a1b4: add rax, rcx
    rax = t342;

    // 0x14152a1b7: sub r13, rcx
    r13 = t343;

    // 0x14152a1be: mov r15, rsi
    r15 = v7668;

    // 0x14152a1c1: add rax, rdx
    rax = v8125;

    // 0x14152a1c4: sub r9, rdx
    r9 = v8117;

    // 0x14152a1c7: sub r13, rdx
    r13 = v8133;

    // 0x14152a1ce: mov r14, rdi
    r14 = v8010;

    // 0x14152a1d1: add rax, r9
    rax = v8147;

    // 0x14152a1d4: sub r13, r9
    r13 = v8163;

    // 0x14152a1d7: imul r13, r10
    r13 = t344;

    // 0x14152a1e5: mov r9, qword ptr [rbp - 0x140]
    r9 = v3035;

    // 0x14152a1ec: mov rdi, r9
    rdi = v8199;

    // 0x14152a1ef: xor rdi, rsi
    rdi = t345;

    // 0x14152a1f2: imul rdi, rsi
    rdi = t346;

    // 0x14152a1f6: mov rdx, rdi
    rdx = v8210;

    // 0x14152a1f9: shr rdx, 0x3c
    rdx = t347;

    // 0x14152a1fd: mov r8, rdi
    r8 = v8210;

    // 0x14152a205: shr r8, cl
    r8 = t348;

    // 0x14152a208: mov ecx, edx
    rcx = t349;

    // 0x14152a20a: shr r8, cl
    r8 = t350;

    // 0x14152a20d: add r13, rax
    r13 = t351;

    // 0x14152a217: mov r12, r11
    r12 = v8057;

    // 0x14152a21a: xor r8, rdi
    r8 = t352;

    // 0x14152a21d: imul r8, rsi
    r8 = t353;

    // 0x14152a22b: mov rsi, r9
    rsi = v8199;

    // 0x14152a22e: xor rsi, rax
    rsi = t354;

    // 0x14152a231: imul rsi, rax
    rsi = t355;

    // 0x14152a235: mov rdx, rsi
    rdx = v8289;

    // 0x14152a238: shr rdx, 0x3c
    rdx = t356;

    // 0x14152a23c: mov rdi, rsi
    rdi = v8289;

    // 0x14152a241: shr rdi, cl
    rdi = t357;

    // 0x14152a244: mov ecx, edx
    rcx = t358;

    // 0x14152a246: shr rdi, cl
    rdi = t359;

    // 0x14152a249: xor rdi, rsi
    rdi = t360;

    // 0x14152a24c: imul rdi, rax
    rdi = t361;

    // 0x14152a250: xor rdi, r8
    rdi = t362;

    // 0x14152a25d: xor rax, rdi
    rax = t363;

    // 0x14152a26a: imul rcx, rax
    rcx = t364;

    // 0x14152a26e: sub rcx, r9
    rcx = t365;

    // 0x14152a27b: add rax, rcx
    rax = t366;

    // 0x14152a27e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4238;

    // 0x14152a282: imul rcx, rax
    rcx = t367;

    // 0x14152a290: imul rdx, r9
    rdx = t368;

    // 0x14152a294: sub rdx, rcx
    rdx = t369;

    // 0x14152a297: mov rsi, rdx
    rsi = v8386;

    // 0x14152a29a: mov r11, qword ptr [rbp - 0x30]
    r11 = v4538;

    // 0x14152a29e: imul rsi, r11
    rsi = t370;

    // 0x14152a2a2: lea rdi, [rcx + r9]
    rdi = t371;

    // 0x14152a2a6: add rcx, rsi
    rcx = t372;

    // 0x14152a2a9: sub rax, rcx
    rax = t373;

    // 0x14152a2ac: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v2818;

    // 0x14152a2b3: sub r8, rcx
    r8 = t374;

    // 0x14152a2b6: neg rcx
    rcx = t375;

    // 0x14152a2b9: imul rcx, qword ptr [rbp - 0x48]
    rcx = t376;

    // 0x14152a2be: add rsi, rcx
    rsi = t377;

    // 0x14152a2c1: add rdi, rsi
    rdi = t378;

    // 0x14152a2c4: sub rdx, rsi
    rdx = t379;

    // 0x14152a2c7: mov rsi, r8
    rsi = v8422;

    // 0x14152a2ca: sub rsi, r9
    rsi = t380;

    // 0x14152a2cd: sub rax, rcx
    rax = t381;

    // 0x14152a2d0: sub rsi, rcx
    rsi = t382;

    // 0x14152a2d7: add rdi, rax
    rdi = v8450;

    // 0x14152a2da: sub rdx, rax
    rdx = v8458;

    // 0x14152a2dd: sub rsi, rax
    rsi = v8484;

    // 0x14152a2e4: add rdi, rdx
    rdi = v8496;

    // 0x14152a2e7: sub rsi, rdx
    rsi = v8512;

    // 0x14152a2ea: imul rsi, r10
    rsi = t383;

    // 0x14152a2ee: add rsi, rdi
    rsi = t384;

    // 0x14152a2f9: mov ebx, dword ptr [rbp - 0x11c]
    rbx = t385;

    // 0x14152a2ff: and ebx, dword ptr [rbp - 0x118]
    rbx = t386;

    // 0x14152a30f: mov r10, qword ptr [rbp - 0x110]
    r10 = v2792;

    // 0x14152a319: add rax, qword ptr [rbp - 0x138]
    rax = t387;

    // 0x14152a334: mov esi, ebx
    rsi = t386;

    // 0x14152a336: mov r9d, dword ptr [rbp - 0x114]
    r9 = t388;

    // 0x14152a33d: and esi, r9d
    rsi = t389;

    // 0x14152a340: imul ecx, esi
    rcx = t390;

    // 0x14152a343: add ecx, edx
    rcx = t391;

    // 0x14152a345: mov r8d, eax
    r8 = t392;

    // 0x14152a348: sub r8d, ecx
    r8 = t393;

    // 0x14152a34b: imul r8d, r11d
    r8 = t394;

    // 0x14152a34f: add r8d, ecx
    r8 = t395;

    // 0x14152a377: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v5077;

    // 0x14152a38e: mov r13, rdi
    r13 = v8714;

    // 0x14152a394: sub r9d, r8d
    r9 = t396;

    // 0x14152a39b: mov r10d, r8d
    r10 = t395;

    // 0x14152a39e: neg r10d
    r10 = t397;

    // 0x14152a3a1: sub r10d, r9d
    r10 = t397;

    // 0x14152a3a9: add r10d, edi
    r10 = t398;

    // 0x14152a3bc: add rdi, qword ptr [rbp - 0x1b0]
    rdi = t399;

    // 0x14152a3c3: add rdi, r13
    rdi = t400;

    // 0x14152a3c6: mov r11d, edi
    r11 = t401;

    // 0x14152a3c9: sub r11d, r8d
    r11 = t402;

    // 0x14152a3cc: add r8d, r9d
    r8 = t395;

    // 0x14152a3cf: sub r11d, r9d
    r11 = t402;

    // 0x14152a3d6: add r8d, r10d
    r8 = t395;

    // 0x14152a3d9: sub r11d, r10d
    r11 = t402;

    // 0x14152a3e0: add r11d, r8d
    r11 = t395;

    // 0x14152a3e3: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x14152a3ee: mov r9, qword ptr [rbp - 0x148]
    r9 = v3860;

    // 0x14152a3f5: add r9, qword ptr [rbp - 0x110]
    r9 = t403;

    // 0x14152a40a: add r8, r9
    r8 = t404;

    // 0x14152a40d: mov r10, r9
    r10 = v8882;

    // 0x14152a410: mov r9d, r8d
    r9 = t405;

    // 0x14152a413: sub r9d, edx
    r9 = t406;

    // 0x14152a416: imul r9d, esi
    r9 = t407;

    // 0x14152a41a: add r9d, edx
    r9 = t408;

    // 0x14152a41d: shr rax, 0x20
    rax = t409;

    // 0x14152a421: sub eax, r9d
    rax = t410;

    // 0x14152a424: imul eax, dword ptr [rbp - 0x30]
    rax = t411;

    // 0x14152a42c: sub ecx, r9d
    rcx = t412;

    // 0x14152a42f: sub ecx, eax
    rcx = t413;

    // 0x14152a43e: add rdx, r10
    rdx = t414;

    // 0x14152a441: add rdx, qword ptr [rbp - 0x1c0]
    rdx = t415;

    // 0x14152a448: mov esi, edx
    rsi = t416;

    // 0x14152a44a: sub esi, r9d
    rsi = t417;

    // 0x14152a44d: shr rdi, 0x20
    rdi = t418;

    // 0x14152a451: sub edi, r9d
    rdi = t419;

    // 0x14152a454: lea ebx, [r9 + rax]
    rbx = t420;

    // 0x14152a458: sub esi, eax
    rsi = t421;

    // 0x14152a45a: sub edi, eax
    rdi = t422;

    // 0x14152a45c: add ebx, ecx
    rbx = t420;

    // 0x14152a45e: sub esi, ecx
    rsi = t421;

    // 0x14152a460: sub edi, ecx
    rdi = t422;

    // 0x14152a466: add ebx, esi
    rbx = t420;

    // 0x14152a468: sub edi, esi
    rdi = t422;

    // 0x14152a46e: add edi, ebx
    rdi = t420;

    // 0x14152a477: shr r8, 0x20
    r8 = t423;

    // 0x14152a47b: shr rdx, 0x20
    rdx = t424;

    // 0x14152a47f: sub edx, r8d
    rdx = t425;

    // 0x14152a486: add edx, r8d
    rdx = t426;

    // 0x14152a490: mov r12, r13
    r12 = v8871;

    // 0x14152a493: mov rax, qword ptr [rbp - 0x38]
    rax = v4238;

    // 0x14152a4a1: imul rax, rcx
    rax = t427;

    // 0x14152a4a5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7274;

    // 0x14152a4a9: mov r9, qword ptr [rbp - 0xd8]
    r9 = v7293;

    // 0x14152a4b0: sub rsi, r9
    rsi = v9168;

    // 0x14152a4b3: add rcx, rsi
    rcx = t428;

    // 0x14152a4bb: sub rsi, rcx
    rsi = v9172;

    // 0x14152a4c8: add rdx, rsi
    rdx = t429;

    // 0x14152a4d0: sub rsi, rdx
    rsi = v9192;

    // 0x14152a4d3: mov r8, rdx
    r8 = v9210;

    // 0x14152a4e0: add rdx, rsi
    rdx = t430;

    // 0x14152a4e3: imul rdx, qword ptr [rbp - 0x130]
    rdx = v9226;

    // 0x14152a4eb: sub rsi, rdx
    rsi = t431;

    // 0x14152a4ee: mov rdi, rsi
    rdi = v9238;

    // 0x14152a4fb: add rsi, rdi
    rsi = t432;

    // 0x14152a4fe: imul rsi, qword ptr [rbp - 0xe0]
    rsi = t433;

    // 0x14152a506: add rax, qword ptr [rbp - 0x150]
    rax = t434;

    // 0x14152a50d: add rax, qword ptr [rbp - 0x68]
    rax = t435;

    // 0x14152a511: add rax, qword ptr [rbp - 0x60]
    rax = t436;

    // 0x14152a515: add rax, r9
    rax = v9278;

    // 0x14152a518: add rax, rcx
    rax = v9286;

    // 0x14152a51b: add rax, r8
    rax = v9294;

    // 0x14152a51e: add rax, rdx
    rax = t437;

    // 0x14152a521: add rax, rsi
    rax = t438;

    // 0x14152a52e: add rcx, rax
    rcx = t439;

    // 0x14152a531: add rcx, qword ptr [rbp - 0x50]
    rcx = t440;

    // 0x14152a53c: pop rbp
    rbp = v2057;

    // 0x1404089e0: mov rsp, r12
    rsp = v9158;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5997;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6352;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6506;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7565;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7724;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7881;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8038;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8246;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8544;

    // 0x14038d2f8: pop rax
    rax = v9402;

    // 0x14038d313: pop rax
    rax = v9670;

    // 0x14038d3d5: pop rbx
    rbx = v9420;

    // 0x14038d3d6: pop rax
    rax = v9717;

    // 0x14017b895: mov rax, qword ptr [r12 + 0xb8]
    rax = v9779;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v10095;

    // 0x14038efcd: mov rsp, r12
    rsp = v10062;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t441;
    zmm0 = t442;
    zmm0 = t443;
    zmm0 = t444;
    zmm0 = t445;
    zmm0 = t446;
    zmm0 = t447;
    zmm0 = t448;
    zmm0 = t449;
    zmm0 = t450;

    // 0x14038f004: mov r12, rsp
    r12 = v10135;

    // 0x141407120: mov rbp, rsp
    rbp = v11129;

    // 0x141407127: mov r8, qword ptr [r12]
    r8 = v9370;

    // 0x14140712f: mov r10, qword ptr [r12 + 0x28]
    r10 = v9376;

    // 0x141407134: mov rcx, qword ptr [r12 + 0x48]
    rcx = v9382;

    // 0x14140713d: mov rax, qword ptr [r12 + 0x80]
    rax = v9390;

    // 0x141407159: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v9400;

    // 0x141407165: mov r14, qword ptr [r12 + 0x148]
    r14 = v9792;

    // 0x14140716d: mov r13, qword ptr [r12 + 0x150]
    r13 = v9422;

    // 0x141407175: mov r11, qword ptr [r12 + 0x168]
    r11 = v9426;

    // 0x141407195: lea rax, [r10 + 0x20]
    rax = t451;

    // 0x1414071a0: cmove rax, rcx
    rax = t452;

    // 0x1414071b2: sete dl
    rdx = t453;

    // 0x1414071bc: or bl, dl
    rbx = t454;

    // 0x1414071c8: xor r8, r15
    r8 = t455;

    // 0x1414071cd: cmovne r15, rcx
    r15 = t456;

    // 0x1414071df: cmovne rcx, rax
    rcx = t457;

    // 0x1414071f2: cmovne rax, rdx
    rax = t458;

    // 0x1414071fd: cmovne rcx, rdx
    rcx = t459;

    // 0x141407201: mov rdi, r10
    rdi = v11164;

    // 0x141407204: cmove r14, r10
    r14 = t460;

    // 0x14140720b: cmove r13, r8
    r13 = t461;

    // 0x141407212: cmovne r10, r11
    r10 = t462;

    // 0x141407220: mov rcx, rax
    rcx = v11366;

    // 0x141407228: cmovne r8, rdi
    r8 = t463;

    // 0x14140722c: cmovne rdx, qword ptr [rbp - 0x20]
    rdx = t464;

    // 0x141407231: cmovne r11, qword ptr [rbp - 0x28]
    r11 = t465;

    // 0x141407236: cmovne rcx, qword ptr [rbp - 0x30]
    rcx = t466;

    // 0x141407241: cmovne rax, qword ptr [rbp - 0x18]
    rax = t467;

    // 0x141407250: cmovne rbx, rdi
    rbx = t468;

    // 0x1414072a8: mov rax, qword ptr [rbp - 0x10]
    rax = v11339;

    // 0x1414072b0: pop rbp
    rbp = v9412;

    // 0x14040cf83: mov rsp, r12
    rsp = v11110;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11414;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11392;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v11394;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11396;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v11398;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v11333;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9404;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9406;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9412;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11364;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v11368;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v11372;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11600;

    // 0x14014ff7b: mov rax, rcx
    rax = v11594;

    // 0x14014ff88: mov r10, rsi
    r10 = v11728;

    // 0x14014ff8b: imul r10, r8
    r10 = t469;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11736;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t470;

    // 0x14014ff96: mov rcx, r10
    rcx = v11736;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t471;

    // 0x14014ff9d: shr rbx, cl
    rbx = t472;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11650;

    // 0x14014ffa3: xor rbx, r10
    rbx = t473;

    // 0x14014ffa6: imul rbx, r8
    rbx = t474;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t475;

    // 0x14014ffad: shl rax, 0x30
    rax = t476;

    // 0x14014ffb1: or rax, r9
    rax = t477;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t478;

    // 0x14014ffc9: neg rcx
    rcx = t479;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t480;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t481;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t482;

    // 0x14014fff8: imul rdx, rbx
    rdx = t483;

    // 0x140150003: sub r9, rdx
    r9 = t484;

    // 0x140150006: mov rdx, rax
    rdx = v11792;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t485;
    *(uint8_t*)0x7fff001fee4e = t486;
    *(uint8_t*)0x7fff001fee4d = t487;
    *(uint8_t*)0x7fff001fee4c = t488;
    *(uint8_t*)0x7fff001fee4b = t489;
    *(uint8_t*)0x7fff001fee4a = t490;
    *(uint8_t*)0x7fff001fee49 = t491;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t492;
    *(uint8_t*)0x7fff001fee76 = t493;
    *(uint8_t*)0x7fff001fee75 = t494;
    *(uint8_t*)0x7fff001fee74 = t495;
    *(uint8_t*)0x7fff001fee73 = t496;
    *(uint8_t*)0x7fff001fee72 = t497;
    *(uint8_t*)0x7fff001fee71 = t498;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t499;
    *(uint8_t*)0x7fff001fee96 = t500;
    *(uint8_t*)0x7fff001fee95 = t501;
    *(uint8_t*)0x7fff001fee94 = t502;
    *(uint8_t*)0x7fff001fee93 = t503;
    *(uint8_t*)0x7fff001fee92 = t504;
    *(uint8_t*)0x7fff001fee91 = t505;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t506;
    *(uint8_t*)0x7fff001feece = t507;
    *(uint8_t*)0x7fff001feecd = t508;
    *(uint8_t*)0x7fff001feecc = t509;
    *(uint8_t*)0x7fff001feecb = t510;
    *(uint8_t*)0x7fff001feeca = t511;
    *(uint8_t*)0x7fff001feec9 = t512;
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
    *(uint8_t*)0x7fff001fee27 = t513;
    *(uint8_t*)0x7fff001fee26 = t514;
    *(uint8_t*)0x7fff001fee25 = t515;
    *(uint8_t*)0x7fff001fee24 = t516;
    *(uint8_t*)0x7fff001fee23 = t517;
    *(uint8_t*)0x7fff001fee22 = t518;
    *(uint8_t*)0x7fff001fee21 = t519;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t520;
    *(uint8_t*)0x7fff001fef2e = t521;
    *(uint8_t*)0x7fff001fef2d = t522;
    *(uint8_t*)0x7fff001fef2c = t523;
    *(uint8_t*)0x7fff001fef2b = t524;
    *(uint8_t*)0x7fff001fef2a = t525;
    *(uint8_t*)0x7fff001fef29 = t526;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t527;
    *(uint8_t*)0x7fff001fef3e = t528;
    *(uint8_t*)0x7fff001fef3d = t529;
    *(uint8_t*)0x7fff001fef3c = t530;
    *(uint8_t*)0x7fff001fef3b = t531;
    *(uint8_t*)0x7fff001fef3a = t532;
    *(uint8_t*)0x7fff001fef39 = t533;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t534;
    *(uint8_t*)0x7fff001fef46 = t535;
    *(uint8_t*)0x7fff001fef45 = t536;
    *(uint8_t*)0x7fff001fef44 = t537;
    *(uint8_t*)0x7fff001fef43 = t538;
    *(uint8_t*)0x7fff001fef42 = t539;
    *(uint8_t*)0x7fff001fef41 = t540;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t541;
    *(uint8_t*)0x7fff001fef66 = t542;
    *(uint8_t*)0x7fff001fef65 = t543;
    *(uint8_t*)0x7fff001fef64 = t544;
    *(uint8_t*)0x7fff001fef63 = t545;
    *(uint8_t*)0x7fff001fef62 = t546;
    *(uint8_t*)0x7fff001fef61 = t547;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t548;
    *(uint8_t*)0x7fff001fef96 = t549;
    *(uint8_t*)0x7fff001fef95 = t550;
    *(uint8_t*)0x7fff001fef94 = t551;
    *(uint8_t*)0x7fff001fef93 = t552;
    *(uint8_t*)0x7fff001fef92 = t553;
    *(uint8_t*)0x7fff001fef91 = t554;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t555;
    *(uint8_t*)0x7fff001fef9e = t556;
    *(uint8_t*)0x7fff001fef9d = t557;
    *(uint8_t*)0x7fff001fef9c = t558;
    *(uint8_t*)0x7fff001fef9b = t559;
    *(uint8_t*)0x7fff001fef9a = t560;
    *(uint8_t*)0x7fff001fef99 = t561;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t562;
    *(uint8_t*)0x7fff001fefb6 = t563;
    *(uint8_t*)0x7fff001fefb5 = t564;
    *(uint8_t*)0x7fff001fefb4 = t565;
    *(uint8_t*)0x7fff001fefb3 = t566;
    *(uint8_t*)0x7fff001fefb2 = t567;
    *(uint8_t*)0x7fff001fefb1 = t568;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046d738: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419aa345: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419aa356: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141528fce: push rbp
    *(uint8_t*)0x7fff001fee37 = t541;
    *(uint8_t*)0x7fff001fee36 = t542;
    *(uint8_t*)0x7fff001fee35 = t543;
    *(uint8_t*)0x7fff001fee34 = t544;
    *(uint8_t*)0x7fff001fee33 = t545;
    *(uint8_t*)0x7fff001fee32 = t546;
    *(uint8_t*)0x7fff001fee31 = t547;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141528fdd: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xb4;
    *(uint8_t*)0x7fff001fed26 = 0xf3;
    *(uint8_t*)0x7fff001fed25 = 0x50;
    *(uint8_t*)0x7fff001fed24 = 0x8a;
    *(uint8_t*)0x7fff001fed23 = 0xd;
    *(uint8_t*)0x7fff001fed22 = 0xec;
    *(uint8_t*)0x7fff001fed21 = 0xe;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x141528fe9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t569;
    *(uint8_t*)0x7fff001fed6e = t570;
    *(uint8_t*)0x7fff001fed6d = t571;
    *(uint8_t*)0x7fff001fed6c = t572;
    *(uint8_t*)0x7fff001fed6b = t573;
    *(uint8_t*)0x7fff001fed6a = t574;
    *(uint8_t*)0x7fff001fed69 = t575;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x141528ff5: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x60;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x4;
    *(uint64_t*)0x7fff001fec68 = v2818;

    // 0x141529004: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t576;
    *(uint8_t*)0x7fff001fedc6 = t577;
    *(uint8_t*)0x7fff001fedc5 = t578;
    *(uint8_t*)0x7fff001fedc4 = t579;
    *(uint8_t*)0x7fff001fedc3 = t580;
    *(uint8_t*)0x7fff001fedc2 = t581;
    *(uint8_t*)0x7fff001fedc1 = t582;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x14152903a: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x282c4852a2d50aea;

    // 0x141529044: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2876;

    // 0x14152904e: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t583;
    *(uint8_t*)0x7fff001fed7e = t584;
    *(uint8_t*)0x7fff001fed7d = t585;
    *(uint8_t*)0x7fff001fed7c = t586;
    *(uint8_t*)0x7fff001fed7b = t587;
    *(uint8_t*)0x7fff001fed7a = t588;
    *(uint8_t*)0x7fff001fed79 = t589;
    *(uint64_t*)0x7fff001fed78 = v2846;

    // 0x141529074: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v2932;

    // 0x14152908a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t590;
    *(uint8_t*)0x7fff001fed46 = t591;
    *(uint8_t*)0x7fff001fed45 = t592;
    *(uint8_t*)0x7fff001fed44 = t593;
    *(uint8_t*)0x7fff001fed43 = t594;
    *(uint8_t*)0x7fff001fed42 = t595;
    *(uint8_t*)0x7fff001fed41 = t596;
    *(uint64_t*)0x7fff001fed40 = v2957;

    // 0x141529099: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2970;

    // 0x1415290a8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t597;
    *(uint8_t*)0x7fff001fee16 = t598;
    *(uint8_t*)0x7fff001fee15 = t599;
    *(uint8_t*)0x7fff001fee14 = t600;
    *(uint8_t*)0x7fff001fee13 = t601;
    *(uint8_t*)0x7fff001fee12 = t602;
    *(uint8_t*)0x7fff001fee11 = t603;
    *(uint64_t*)0x7fff001fee10 = v2983;

    // 0x1415290b4: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v2996;

    // 0x1415290c3: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3009;

    // 0x1415290d2: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t604;
    *(uint8_t*)0x7fff001fed2e = t605;
    *(uint8_t*)0x7fff001fed2d = t606;
    *(uint8_t*)0x7fff001fed2c = t607;
    *(uint8_t*)0x7fff001fed2b = t608;
    *(uint8_t*)0x7fff001fed2a = t609;
    *(uint8_t*)0x7fff001fed29 = t610;
    *(uint64_t*)0x7fff001fed28 = v3022;

    // 0x1415290e1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t611;
    *(uint8_t*)0x7fff001fecf6 = t612;
    *(uint8_t*)0x7fff001fecf5 = t613;
    *(uint8_t*)0x7fff001fecf4 = t614;
    *(uint8_t*)0x7fff001fecf3 = t615;
    *(uint8_t*)0x7fff001fecf2 = t616;
    *(uint8_t*)0x7fff001fecf1 = t617;
    *(uint64_t*)0x7fff001fecf0 = v3035;

    // 0x1415290fd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3052;

    // 0x14152915a: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1415291a0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x42e0084eea75540f;

    // 0x1415291a8: mov dword ptr [rbp - 0x120], edx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1415291c2: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3104;

    // 0x1415291f7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xcc6b1658e2c78fe8;

    // 0x141529200: mov dword ptr [rbp - 0x124], edx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x14152923f: mov dword ptr [rbp - 0x54], r13d
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x141529252: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc8e45bc8ba2f249;

    // 0x141529258: mov dword ptr [rbp - 0x14], edx
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x141529277: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3509;

    // 0x14152927f: add qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3052;

    // 0x1415292a0: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v2848;

    // 0x1415292e2: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3635;

    // 0x141529316: mov ecx, edx
    *(bytes<0>*)<sym> = t618;

    // 0x141529348: mov ecx, edx
    *(bytes<0>*)<sym> = t619;

    // 0x141529373: mov ecx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x14152938b: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t621;
    *(uint8_t*)0x7fff001fed9e = t622;
    *(uint8_t*)0x7fff001fed9d = t623;
    *(uint8_t*)0x7fff001fed9c = t624;
    *(uint8_t*)0x7fff001fed9b = t625;
    *(uint8_t*)0x7fff001fed9a = t626;
    *(uint8_t*)0x7fff001fed99 = t627;
    *(uint64_t*)0x7fff001fed98 = v3830;

    // 0x141529396: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3845;

    // 0x1415293a0: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t628;
    *(uint8_t*)0x7fff001fecee = t629;
    *(uint8_t*)0x7fff001feced = t630;
    *(uint8_t*)0x7fff001fecec = t631;
    *(uint8_t*)0x7fff001feceb = t632;
    *(uint8_t*)0x7fff001fecea = t633;
    *(uint8_t*)0x7fff001fece9 = t634;
    *(uint64_t*)0x7fff001fece8 = v3860;

    // 0x1415293c3: cmp r15, rcx
    *(bytes<0>*)<sym> = t635;

    // 0x1415293c9: mov esi, edx
    *(bytes<0>*)<sym> = t636;

    // 0x1415293cb: mov dword ptr [rbp - 0x118], edx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = t637;
    *(uint32_t*)0x7fff001fed18 = t636;

    // 0x1415293f4: mov ecx, edx
    *(bytes<0>*)<sym> = t638;

    // 0x14152940f: cmp r14, rcx
    *(bytes<0>*)<sym> = t639;

    // 0x141529415: mov r15d, edx
    *(bytes<0>*)<sym> = t640;

    // 0x141529418: mov dword ptr [rbp - 0x11c], edx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = t641;
    *(uint32_t*)0x7fff001fed14 = t640;

    // 0x141529441: mov ecx, edx
    *(bytes<0>*)<sym> = t642;

    // 0x141529462: cmp r14, rax
    *(bytes<0>*)<sym> = t643;

    // 0x141529468: mov edi, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x14152946a: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = t645;
    *(uint32_t*)0x7fff001fed1c = t644;

    // 0x14152949b: mov ecx, edx
    *(bytes<0>*)<sym> = t646;

    // 0x1415294ce: mov ecx, edx
    *(bytes<0>*)<sym> = t647;

    // 0x1415294da: movzx ecx, bl
    *(bytes<0>*)<sym> = t648;
    *(bytes<0>*)<sym> = t649;

    // 0x1415294dd: and ecx, edi
    *(bytes<0>*)<sym> = t650;

    // 0x1415294df: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t651;
    *(uint8_t*)0x7fff001fedfe = t652;
    *(uint8_t*)0x7fff001fedfd = t653;
    *(uint8_t*)0x7fff001fedfc = t654;
    *(uint8_t*)0x7fff001fedfb = t655;
    *(uint8_t*)0x7fff001fedfa = t656;
    *(uint8_t*)0x7fff001fedf9 = t657;
    *(uint64_t*)0x7fff001fedf8 = v4238;

    // 0x1415294f9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t658;
    *(uint8_t*)0x7fff001fed86 = t659;
    *(uint8_t*)0x7fff001fed85 = t660;
    *(uint8_t*)0x7fff001fed84 = t661;
    *(uint8_t*)0x7fff001fed83 = t662;
    *(uint8_t*)0x7fff001fed82 = t663;
    *(uint8_t*)0x7fff001fed81 = t664;
    *(uint64_t*)0x7fff001fed80 = v4276;

    // 0x141529528: mov ecx, edx
    *(bytes<0>*)<sym> = t665;

    // 0x141529547: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t666;
    *(uint8_t*)0x7fff001fed8e = t667;
    *(uint8_t*)0x7fff001fed8d = t668;
    *(uint8_t*)0x7fff001fed8c = t669;
    *(uint8_t*)0x7fff001fed8b = t670;
    *(uint8_t*)0x7fff001fed8a = t671;
    *(uint8_t*)0x7fff001fed89 = t672;
    *(uint64_t*)0x7fff001fed88 = v4368;

    // 0x141529579: mov ecx, r9d
    *(bytes<0>*)<sym> = t673;

    // 0x141529598: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t674;
    *(uint8_t*)0x7fff001fed96 = t675;
    *(uint8_t*)0x7fff001fed95 = t676;
    *(uint8_t*)0x7fff001fed94 = t677;
    *(uint8_t*)0x7fff001fed93 = t678;
    *(uint8_t*)0x7fff001fed92 = t679;
    *(uint8_t*)0x7fff001fed91 = t680;
    *(uint64_t*)0x7fff001fed90 = v4462;

    // 0x1415295a5: and r14d, esi
    *(bytes<0>*)<sym> = t681;

    // 0x1415295cc: mov ecx, edx
    *(bytes<0>*)<sym> = t682;

    // 0x1415295d1: and ebx, r14d
    *(bytes<0>*)<sym> = t683;

    // 0x1415295d4: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t684;
    *(uint8_t*)0x7fff001fee06 = t685;
    *(uint8_t*)0x7fff001fee05 = t686;
    *(uint8_t*)0x7fff001fee04 = t687;
    *(uint8_t*)0x7fff001fee03 = t688;
    *(uint8_t*)0x7fff001fee02 = t689;
    *(uint8_t*)0x7fff001fee01 = t690;
    *(uint64_t*)0x7fff001fee00 = v4538;

    // 0x1415295e2: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t691;
    *(uint8_t*)0x7fff001fecfe = t692;
    *(uint8_t*)0x7fff001fecfd = t693;
    *(uint8_t*)0x7fff001fecfc = t694;
    *(uint8_t*)0x7fff001fecfb = t695;
    *(uint8_t*)0x7fff001fecfa = t696;
    *(uint8_t*)0x7fff001fecf9 = t697;
    *(uint64_t*)0x7fff001fecf8 = v4567;

    // 0x141529624: mov ecx, edx
    *(bytes<0>*)<sym> = t698;

    // 0x141529654: mov ecx, edx
    *(bytes<0>*)<sym> = t699;

    // 0x141529694: mov ecx, edx
    *(bytes<0>*)<sym> = t700;

    // 0x1415296e2: mov ecx, edx
    *(bytes<0>*)<sym> = t701;

    // 0x1415296fb: cmp r12, rcx
    *(bytes<0>*)<sym> = t702;

    // 0x141529706: and ecx, r14d
    *(bytes<0>*)<sym> = t703;

    // 0x14152970c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t704;
    *(uint8_t*)0x7fff001fedae = t705;
    *(uint8_t*)0x7fff001fedad = t706;
    *(uint8_t*)0x7fff001fedac = t707;
    *(uint8_t*)0x7fff001fedab = t708;
    *(uint8_t*)0x7fff001fedaa = t709;
    *(uint8_t*)0x7fff001feda9 = t710;
    *(uint64_t*)0x7fff001feda8 = v4905;

    // 0x14152973e: mov ecx, edx
    *(bytes<0>*)<sym> = t711;

    // 0x14152979e: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0xca;
    *(uint8_t*)0x7fff001fec7e = 0x8e;
    *(uint8_t*)0x7fff001fec7d = 0x39;
    *(uint8_t*)0x7fff001fec7c = 0xc8;
    *(uint8_t*)0x7fff001fec7b = 0xfa;
    *(uint8_t*)0x7fff001fec7a = 0xcc;
    *(uint8_t*)0x7fff001fec79 = 0x42;
    *(uint64_t*)0x7fff001fec78 = v5077;

    // 0x1415297d9: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x47;
    *(uint8_t*)0x7fff001fec76 = 0x1c;
    *(uint8_t*)0x7fff001fec75 = 0xe4;
    *(uint8_t*)0x7fff001fec74 = 0x7d;
    *(uint8_t*)0x7fff001fec73 = 0x66;
    *(uint8_t*)0x7fff001fec72 = 0x21;
    *(uint8_t*)0x7fff001fec71 = 0x7;
    *(uint64_t*)0x7fff001fec70 = v5154;

    // 0x1415297f0: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5133;

    // 0x141529810: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5235;

    // 0x141529818: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5253;

    // 0x141529826: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t712;
    *(uint8_t*)0x7fff001fec86 = t713;
    *(uint8_t*)0x7fff001fec85 = t714;
    *(uint8_t*)0x7fff001fec84 = t715;
    *(uint8_t*)0x7fff001fec83 = t716;
    *(uint8_t*)0x7fff001fec82 = t717;
    *(uint8_t*)0x7fff001fec81 = t718;
    *(uint64_t*)0x7fff001fec80 = v5270;

    // 0x141529879: mov ecx, esi
    *(bytes<0>*)<sym> = t719;

    // 0x1415298a7: mov ecx, r12d
    *(bytes<0>*)<sym> = t720;

    // 0x1415298e1: mov ecx, esi
    *(bytes<0>*)<sym> = t721;

    // 0x141529913: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5567;

    // 0x14152991b: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5585;

    // 0x141529928: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5604;

    // 0x14152997c: mov ecx, ebx
    *(bytes<0>*)<sym> = t722;

    // 0x141529990: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5716;

    // 0x1415299a9: mov qword ptr [r9 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v5731;

    // 0x1415299c4: cmp rsi, rax
    *(bytes<0>*)<sym> = t723;

    // 0x1415299cf: movzx eax, r11b
    *(bytes<0>*)<sym> = t724;
    *(bytes<0>*)<sym> = t725;

    // 0x1415299d3: and ecx, eax
    *(bytes<0>*)<sym> = t726;

    // 0x1415299f8: mov ecx, esi
    *(bytes<0>*)<sym> = t727;

    // 0x141529a40: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t728;
    *(uint8_t*)0x7fff001fed56 = t729;
    *(uint8_t*)0x7fff001fed55 = t730;
    *(uint8_t*)0x7fff001fed54 = t731;
    *(uint8_t*)0x7fff001fed53 = t732;
    *(uint8_t*)0x7fff001fed52 = t733;
    *(uint8_t*)0x7fff001fed51 = t734;
    *(uint64_t*)0x7fff001fed50 = v5797;

    // 0x141529a4e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t735;
    *(uint8_t*)0x7fff001fede6 = t736;
    *(uint8_t*)0x7fff001fede5 = t737;
    *(uint8_t*)0x7fff001fede4 = t738;
    *(uint8_t*)0x7fff001fede3 = t739;
    *(uint8_t*)0x7fff001fede2 = t740;
    *(uint8_t*)0x7fff001fede1 = t741;
    *(uint64_t*)0x7fff001fede0 = v5953;

    // 0x141529b9f: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t742;
    *(uint8_t*)0x7fff001fedf6 = t743;
    *(uint8_t*)0x7fff001fedf5 = t744;
    *(uint8_t*)0x7fff001fedf4 = t745;
    *(uint8_t*)0x7fff001fedf3 = t746;
    *(uint8_t*)0x7fff001fedf2 = t747;
    *(uint8_t*)0x7fff001fedf1 = t748;
    *(uint64_t*)0x7fff001fedf0 = v5986;

    // 0x141529bc9: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = t749;
    *(uint8_t*)0x7fff001fee46 = t750;
    *(uint8_t*)0x7fff001fee45 = t751;
    *(uint8_t*)0x7fff001fee44 = t752;
    *(uint8_t*)0x7fff001fee43 = t753;
    *(uint8_t*)0x7fff001fee42 = t754;
    *(uint8_t*)0x7fff001fee41 = t755;
    *(uint64_t*)0x7fff001fee40 = v6385;

    // 0x141529bcc: mov qword ptr [r8 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t756;
    *(uint8_t*)0x7fff001fee4e = t757;
    *(uint8_t*)0x7fff001fee4d = t758;
    *(uint8_t*)0x7fff001fee4c = t759;
    *(uint8_t*)0x7fff001fee4b = t760;
    *(uint8_t*)0x7fff001fee4a = t761;
    *(uint8_t*)0x7fff001fee49 = t762;
    *(uint64_t*)0x7fff001fee48 = v5997;

    // 0x141529bd0: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t763;
    *(uint8_t*)0x7fff001fee76 = t764;
    *(uint8_t*)0x7fff001fee75 = t765;
    *(uint8_t*)0x7fff001fee74 = t766;
    *(uint8_t*)0x7fff001fee73 = t767;
    *(uint8_t*)0x7fff001fee72 = t768;
    *(uint8_t*)0x7fff001fee71 = t769;
    *(uint64_t*)0x7fff001fee70 = v6352;

    // 0x141529bf0: or edx, ecx
    *(bytes<0>*)<sym> = t770;

    // 0x141529bfa: movzx eax, sil
    *(bytes<0>*)<sym> = t771;
    *(bytes<0>*)<sym> = t772;

    // 0x141529bfe: and eax, edx
    *(bytes<0>*)<sym> = t773;

    // 0x141529c23: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t774;
    *(uint8_t*)0x7fff001feece = t775;
    *(uint8_t*)0x7fff001feecd = t776;
    *(uint8_t*)0x7fff001feecc = t777;
    *(uint8_t*)0x7fff001feecb = t778;
    *(uint8_t*)0x7fff001feeca = t779;
    *(uint8_t*)0x7fff001feec9 = t780;
    *(uint64_t*)0x7fff001feec8 = v6506;

    // 0x141529c37: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc7;
    *(uint8_t*)0x7fff001fed66 = 0xd8;
    *(uint8_t*)0x7fff001fed65 = 0xc8;
    *(uint8_t*)0x7fff001fed64 = 0x7f;
    *(uint8_t*)0x7fff001fed63 = 0xc6;
    *(uint8_t*)0x7fff001fed62 = 0xe9;
    *(uint8_t*)0x7fff001fed61 = 0x58;
    *(uint64_t*)0x7fff001fed60 = v6523;

    // 0x141529c53: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6545;

    // 0x141529c69: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t781;
    *(uint8_t*)0x7fff001fee26 = t782;
    *(uint8_t*)0x7fff001fee25 = t783;
    *(uint8_t*)0x7fff001fee24 = t784;
    *(uint8_t*)0x7fff001fee23 = t785;
    *(uint8_t*)0x7fff001fee22 = t786;
    *(uint8_t*)0x7fff001fee21 = t787;
    *(uint64_t*)0x7fff001fee20 = v6564;

    // 0x141529c77: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6583;

    // 0x141529ca8: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v6622;

    // 0x141529cca: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6661;

    // 0x141529ce5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6690;

    // 0x141529cf0: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6709;

    // 0x141529d0c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6728;

    // 0x141529d1a: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6745;

    // 0x141529d47: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v6782;

    // 0x141529d69: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6821;

    // 0x141529d84: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6850;

    // 0x141529d8f: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6869;

    // 0x141529dae: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6890;

    // 0x141529dbf: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v6909;

    // 0x141529dec: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v6946;

    // 0x141529e11: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6987;

    // 0x141529e2c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7016;

    // 0x141529e37: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7035;

    // 0x141529e53: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t788;
    *(uint8_t*)0x7fff001fed7e = t789;
    *(uint8_t*)0x7fff001fed7d = t790;
    *(uint8_t*)0x7fff001fed7c = t791;
    *(uint8_t*)0x7fff001fed7b = t792;
    *(uint8_t*)0x7fff001fed7a = t793;
    *(uint8_t*)0x7fff001fed79 = t794;
    *(uint64_t*)0x7fff001fed78 = v7054;

    // 0x141529e61: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t795;
    *(uint8_t*)0x7fff001fedb6 = t796;
    *(uint8_t*)0x7fff001fedb5 = t797;
    *(uint8_t*)0x7fff001fedb4 = t798;
    *(uint8_t*)0x7fff001fedb3 = t799;
    *(uint8_t*)0x7fff001fedb2 = t800;
    *(uint8_t*)0x7fff001fedb1 = t801;
    *(uint64_t*)0x7fff001fedb0 = v7071;

    // 0x141529e8b: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t802;
    *(uint8_t*)0x7fff001feca6 = t803;
    *(uint8_t*)0x7fff001feca5 = t804;
    *(uint8_t*)0x7fff001feca4 = t805;
    *(uint8_t*)0x7fff001feca3 = t806;
    *(uint8_t*)0x7fff001feca2 = t807;
    *(uint8_t*)0x7fff001feca1 = t808;
    *(uint64_t*)0x7fff001feca0 = v7108;

    // 0x141529ead: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t809;
    *(uint8_t*)0x7fff001fecbe = t810;
    *(uint8_t*)0x7fff001fecbd = t811;
    *(uint8_t*)0x7fff001fecbc = t812;
    *(uint8_t*)0x7fff001fecbb = t813;
    *(uint8_t*)0x7fff001fecba = t814;
    *(uint8_t*)0x7fff001fecb9 = t815;
    *(uint64_t*)0x7fff001fecb8 = v7147;

    // 0x141529ec8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t816;
    *(uint8_t*)0x7fff001fed2e = t817;
    *(uint8_t*)0x7fff001fed2d = t818;
    *(uint8_t*)0x7fff001fed2c = t819;
    *(uint8_t*)0x7fff001fed2b = t820;
    *(uint8_t*)0x7fff001fed2a = t821;
    *(uint8_t*)0x7fff001fed29 = t822;
    *(uint64_t*)0x7fff001fed28 = v7176;

    // 0x141529ed9: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7199;

    // 0x141529ef5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t823;
    *(uint8_t*)0x7fff001fedce = t824;
    *(uint8_t*)0x7fff001fedcd = t825;
    *(uint8_t*)0x7fff001fedcc = t826;
    *(uint8_t*)0x7fff001fedcb = t827;
    *(uint8_t*)0x7fff001fedca = t828;
    *(uint8_t*)0x7fff001fedc9 = t829;
    *(uint64_t*)0x7fff001fedc8 = v7226;

    // 0x141529f0d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t830;
    *(uint8_t*)0x7fff001fedd6 = t831;
    *(uint8_t*)0x7fff001fedd5 = t832;
    *(uint8_t*)0x7fff001fedd4 = t833;
    *(uint8_t*)0x7fff001fedd3 = t834;
    *(uint8_t*)0x7fff001fedd2 = t835;
    *(uint8_t*)0x7fff001fedd1 = t836;
    *(uint64_t*)0x7fff001fedd0 = v7259;

    // 0x141529f14: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t837;
    *(uint8_t*)0x7fff001fee26 = t838;
    *(uint8_t*)0x7fff001fee25 = t839;
    *(uint8_t*)0x7fff001fee24 = t840;
    *(uint8_t*)0x7fff001fee23 = t841;
    *(uint8_t*)0x7fff001fee22 = t842;
    *(uint8_t*)0x7fff001fee21 = t843;
    *(uint64_t*)0x7fff001fee20 = v7274;

    // 0x141529f1c: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7293;

    // 0x141529f26: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t844;
    *(uint8_t*)0x7fff001fedee = t845;
    *(uint8_t*)0x7fff001feded = t846;
    *(uint8_t*)0x7fff001fedec = t847;
    *(uint8_t*)0x7fff001fedeb = t708;
    *(uint8_t*)0x7fff001fedea = t709;
    *(uint8_t*)0x7fff001fede9 = t710;
    *(uint64_t*)0x7fff001fede8 = v7308;

    // 0x141529f6e: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t848;
    *(uint8_t*)0x7fff001fedae = t849;
    *(uint8_t*)0x7fff001fedad = t850;
    *(uint8_t*)0x7fff001fedac = t851;
    *(uint8_t*)0x7fff001fedab = t852;
    *(uint8_t*)0x7fff001fedaa = t853;
    *(uint8_t*)0x7fff001feda9 = t854;
    *(uint64_t*)0x7fff001feda8 = v7358;

    // 0x141529fed: mov qword ptr [rax + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t855;
    *(uint8_t*)0x7fff001fef2e = t856;
    *(uint8_t*)0x7fff001fef2d = t857;
    *(uint8_t*)0x7fff001fef2c = t858;
    *(uint8_t*)0x7fff001fef2b = t859;
    *(uint8_t*)0x7fff001fef2a = t860;
    *(uint8_t*)0x7fff001fef29 = t861;
    *(uint64_t*)0x7fff001fef28 = v7565;

    // 0x14152a06c: mov qword ptr [r14 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v7724;

    // 0x14152a0e6: mov qword ptr [r14 + 0x108], r12
    *(uint64_t*)0x7fff001fef48 = v7881;

    // 0x14152a162: mov qword ptr [r14 + 0x128], rbx
    *(uint64_t*)0x7fff001fef68 = v8038;

    // 0x14152a208: mov ecx, edx
    *(bytes<0>*)<sym> = t862;

    // 0x14152a210: mov qword ptr [r11 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t863;
    *(uint8_t*)0x7fff001fef96 = t864;
    *(uint8_t*)0x7fff001fef95 = t865;
    *(uint8_t*)0x7fff001fef94 = t866;
    *(uint8_t*)0x7fff001fef93 = t867;
    *(uint8_t*)0x7fff001fef92 = t868;
    *(uint8_t*)0x7fff001fef91 = t869;
    *(uint64_t*)0x7fff001fef90 = v8246;

    // 0x14152a244: mov ecx, edx
    *(bytes<0>*)<sym> = t870;

    // 0x14152a2f1: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t871;
    *(uint8_t*)0x7fff001fefb6 = t872;
    *(uint8_t*)0x7fff001fefb5 = t873;
    *(uint8_t*)0x7fff001fefb4 = t874;
    *(uint8_t*)0x7fff001fefb3 = t875;
    *(uint8_t*)0x7fff001fefb2 = t876;
    *(uint8_t*)0x7fff001fefb1 = t877;
    *(uint64_t*)0x7fff001fefb0 = v8544;

    // 0x14152a2f9: mov ebx, dword ptr [rbp - 0x11c]
    *(bytes<0>*)<sym> = t640;

    // 0x14152a2ff: and ebx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t878;

    // 0x14152a336: mov r9d, dword ptr [rbp - 0x114]
    *(bytes<0>*)<sym> = t644;

    // 0x14152a33d: and esi, r9d
    *(bytes<0>*)<sym> = t879;

    // 0x14152a340: imul ecx, esi
    *(bytes<0>*)<sym> = t880;

    // 0x14152a343: add ecx, edx
    *(bytes<0>*)<sym> = t881;

    // 0x14152a345: mov r8d, eax
    *(bytes<0>*)<sym> = t882;

    // 0x14152a348: sub r8d, ecx
    *(bytes<0>*)<sym> = t883;

    // 0x14152a34b: imul r8d, r11d
    *(bytes<0>*)<sym> = t884;

    // 0x14152a34f: add r8d, ecx
    *(bytes<0>*)<sym> = t885;

    // 0x14152a394: sub r9d, r8d
    *(bytes<0>*)<sym> = t886;

    // 0x14152a39e: neg r10d
    *(bytes<0>*)<sym> = t887;

    // 0x14152a3a9: add r10d, edi
    *(bytes<0>*)<sym> = t888;

    // 0x14152a3c6: mov r11d, edi
    *(bytes<0>*)<sym> = t889;

    // 0x14152a3c9: sub r11d, r8d
    *(bytes<0>*)<sym> = t890;

    // 0x14152a3e7: mov dword ptr [r13 + 0x198], r11d
    *(uint8_t*)0x7fff001fefdb = t891;
    *(uint8_t*)0x7fff001fefda = t892;
    *(uint8_t*)0x7fff001fefd9 = t893;
    *(uint32_t*)0x7fff001fefd8 = v8658;

    // 0x14152a410: mov r9d, r8d
    *(bytes<0>*)<sym> = t894;

    // 0x14152a413: sub r9d, edx
    *(bytes<0>*)<sym> = t895;

    // 0x14152a416: imul r9d, esi
    *(bytes<0>*)<sym> = t896;

    // 0x14152a41a: add r9d, edx
    *(bytes<0>*)<sym> = t897;

    // 0x14152a421: sub eax, r9d
    *(bytes<0>*)<sym> = t898;

    // 0x14152a424: imul eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t899;

    // 0x14152a42c: sub ecx, r9d
    *(bytes<0>*)<sym> = t900;

    // 0x14152a42f: sub ecx, eax
    *(bytes<0>*)<sym> = t901;

    // 0x14152a448: mov esi, edx
    *(bytes<0>*)<sym> = t902;

    // 0x14152a44a: sub esi, r9d
    *(bytes<0>*)<sym> = t903;

    // 0x14152a451: sub edi, r9d
    *(bytes<0>*)<sym> = t904;

    // 0x14152a454: lea ebx, [r9 + rax]
    *(bytes<0>*)<sym> = t905;

    // 0x14152a458: sub esi, eax
    *(bytes<0>*)<sym> = t906;

    // 0x14152a45a: sub edi, eax
    *(bytes<0>*)<sym> = t907;

    // 0x14152a470: mov dword ptr [r13 + 0x19c], edi
    *(uint8_t*)0x7fff001fefdf = t908;
    *(uint8_t*)0x7fff001fefde = t909;
    *(uint8_t*)0x7fff001fefdd = t910;
    *(uint8_t*)0x7fff001fefdc = t911;
    *(uint32_t*)0x7fff001fefdc = v9031;

    // 0x14152a47f: sub edx, r8d
    *(bytes<0>*)<sym> = t912;

    // 0x14152a486: add edx, r8d
    *(bytes<0>*)<sym> = t913;

    // 0x14152a489: mov dword ptr [r13 + 0x1a0], edx
    *(uint8_t*)0x7fff001fefe3 = t914;
    *(uint8_t*)0x7fff001fefe2 = t915;
    *(uint8_t*)0x7fff001fefe1 = t916;
    *(uint32_t*)0x7fff001fefe0 = v9142;

    // 0x1404089f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x1404089f4;

    // 0x1403cfba7: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403cfbac;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t917;
    *(uint8_t*)0x7fff001fee3e = t918;
    *(uint8_t*)0x7fff001fee3d = t919;
    *(uint8_t*)0x7fff001fee3c = t920;
    *(uint8_t*)0x7fff001fee3b = t921;
    *(uint8_t*)0x7fff001fee3a = t922;
    *(uint8_t*)0x7fff001fee39 = t923;
    *(uint64_t*)0x7fff001fee38 = v9370;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t924;
    *(uint8_t*)0x7fff001fee66 = t925;
    *(uint8_t*)0x7fff001fee65 = t926;
    *(uint8_t*)0x7fff001fee64 = t927;
    *(uint8_t*)0x7fff001fee63 = t928;
    *(uint8_t*)0x7fff001fee62 = t929;
    *(uint8_t*)0x7fff001fee61 = t930;
    *(uint64_t*)0x7fff001fee60 = v9376;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v9380;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t931;
    *(uint8_t*)0x7fff001fee86 = t932;
    *(uint8_t*)0x7fff001fee85 = t933;
    *(uint8_t*)0x7fff001fee84 = t934;
    *(uint8_t*)0x7fff001fee83 = t935;
    *(uint8_t*)0x7fff001fee82 = t936;
    *(uint8_t*)0x7fff001fee81 = t937;
    *(uint64_t*)0x7fff001fee80 = v9382;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t938;
    *(uint8_t*)0x7fff001feebe = t939;
    *(uint8_t*)0x7fff001feebd = t940;
    *(uint8_t*)0x7fff001feebc = t941;
    *(uint8_t*)0x7fff001feebb = t942;
    *(uint8_t*)0x7fff001feeba = t943;
    *(uint8_t*)0x7fff001feeb9 = t944;
    *(uint64_t*)0x7fff001feeb8 = v9390;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v9402;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9656;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v9670;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9704;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9717;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t945;
    *(uint8_t*)0x7fff001fee1e = t946;
    *(uint8_t*)0x7fff001fee1d = t947;
    *(uint8_t*)0x7fff001fee1c = t948;
    *(uint8_t*)0x7fff001fee1b = t949;
    *(uint8_t*)0x7fff001fee1a = t950;
    *(uint8_t*)0x7fff001fee19 = t951;
    *(uint64_t*)0x7fff001fee18 = v9420;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9779;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t952;
    *(uint8_t*)0x7fff001fef1e = t953;
    *(uint8_t*)0x7fff001fef1d = t954;
    *(uint8_t*)0x7fff001fef1c = t955;
    *(uint8_t*)0x7fff001fef1b = t956;
    *(uint8_t*)0x7fff001fef1a = t957;
    *(uint8_t*)0x7fff001fef19 = t958;
    *(uint64_t*)0x7fff001fef18 = v9400;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v9795;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t959;
    *(uint8_t*)0x7fff001fef2e = t960;
    *(uint8_t*)0x7fff001fef2d = t961;
    *(uint8_t*)0x7fff001fef2c = t962;
    *(uint8_t*)0x7fff001fef2b = t963;
    *(uint8_t*)0x7fff001fef2a = t964;
    *(uint8_t*)0x7fff001fef29 = t965;
    *(uint64_t*)0x7fff001fef28 = v9404;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t966;
    *(uint8_t*)0x7fff001fef36 = t967;
    *(uint8_t*)0x7fff001fef35 = t968;
    *(uint8_t*)0x7fff001fef34 = t969;
    *(uint8_t*)0x7fff001fef33 = t970;
    *(uint8_t*)0x7fff001fef32 = t971;
    *(uint8_t*)0x7fff001fef31 = t972;
    *(uint64_t*)0x7fff001fef30 = v9406;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v9408;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t973;
    *(uint8_t*)0x7fff001fef56 = t974;
    *(uint8_t*)0x7fff001fef55 = t975;
    *(uint8_t*)0x7fff001fef54 = t976;
    *(uint8_t*)0x7fff001fef53 = t977;
    *(uint8_t*)0x7fff001fef52 = t978;
    *(uint8_t*)0x7fff001fef51 = t979;
    *(uint64_t*)0x7fff001fef50 = v9412;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v9414;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t980;
    *(uint8_t*)0x7fff001fef86 = t981;
    *(uint8_t*)0x7fff001fef85 = t982;
    *(uint8_t*)0x7fff001fef84 = t983;
    *(uint8_t*)0x7fff001fef83 = t984;
    *(uint8_t*)0x7fff001fef82 = t985;
    *(uint8_t*)0x7fff001fef81 = t986;
    *(uint64_t*)0x7fff001fef80 = v9792;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t987;
    *(uint8_t*)0x7fff001fef8e = t988;
    *(uint8_t*)0x7fff001fef8d = t989;
    *(uint8_t*)0x7fff001fef8c = t990;
    *(uint8_t*)0x7fff001fef8b = t991;
    *(uint8_t*)0x7fff001fef8a = t992;
    *(uint8_t*)0x7fff001fef89 = t993;
    *(uint64_t*)0x7fff001fef88 = v9422;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t994;
    *(uint8_t*)0x7fff001fefa6 = t995;
    *(uint8_t*)0x7fff001fefa5 = t996;
    *(uint8_t*)0x7fff001fefa4 = t997;
    *(uint8_t*)0x7fff001fefa3 = t998;
    *(uint8_t*)0x7fff001fefa2 = t999;
    *(uint8_t*)0x7fff001fefa1 = t1000;
    *(uint64_t*)0x7fff001fefa0 = v9426;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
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

    // 0x14017b89d: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x14017b8b0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v10095;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v10117;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1001;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9483;
    *(uint8_t*)0x7fff001fedde = v9484;
    *(uint8_t*)0x7fff001feddd = v9485;
    *(uint8_t*)0x7fff001feddc = v9486;
    *(uint8_t*)0x7fff001feddb = v9487;
    *(uint8_t*)0x7fff001fedda = v9488;
    *(uint8_t*)0x7fff001fedd9 = v9489;
    *(uint8_t*)0x7fff001fedd8 = v9490;
    *(uint8_t*)0x7fff001fedd7 = v9464;
    *(uint8_t*)0x7fff001fedd6 = v9465;
    *(uint8_t*)0x7fff001fedd5 = v9466;
    *(uint8_t*)0x7fff001fedd4 = v9467;
    *(uint8_t*)0x7fff001fedd3 = v9468;
    *(uint8_t*)0x7fff001fedd2 = v9469;
    *(uint8_t*)0x7fff001fedd1 = v9470;
    *(uint128_t*)0x7fff001fedd0 = v10150;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1002;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v9513;
    *(uint8_t*)0x7fff001fedfe = v9514;
    *(uint8_t*)0x7fff001fedfd = v9515;
    *(uint8_t*)0x7fff001fedfc = v9516;
    *(uint8_t*)0x7fff001fedfb = v9517;
    *(uint8_t*)0x7fff001fedfa = v9518;
    *(uint8_t*)0x7fff001fedf9 = v9519;
    *(uint8_t*)0x7fff001fedf7 = v9494;
    *(uint8_t*)0x7fff001fedf6 = v9495;
    *(uint8_t*)0x7fff001fedf5 = v9496;
    *(uint8_t*)0x7fff001fedf4 = v9497;
    *(uint8_t*)0x7fff001fedf3 = v9498;
    *(uint8_t*)0x7fff001fedf2 = v9499;
    *(uint8_t*)0x7fff001fedf1 = v9500;
    *(uint128_t*)0x7fff001fedf0 = v10227;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1003;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v9554;
    *(uint8_t*)0x7fff001fee1e = v9555;
    *(uint8_t*)0x7fff001fee1d = v9556;
    *(uint8_t*)0x7fff001fee1c = v9557;
    *(uint8_t*)0x7fff001fee1b = v9558;
    *(uint8_t*)0x7fff001fee1a = v9559;
    *(uint8_t*)0x7fff001fee19 = v9560;
    *(uint8_t*)0x7fff001fee17 = v9543;
    *(uint8_t*)0x7fff001fee16 = v9544;
    *(uint8_t*)0x7fff001fee15 = v9545;
    *(uint8_t*)0x7fff001fee14 = v9546;
    *(uint8_t*)0x7fff001fee13 = v9547;
    *(uint8_t*)0x7fff001fee12 = v9548;
    *(uint8_t*)0x7fff001fee11 = v9549;
    *(uint128_t*)0x7fff001fee10 = v10304;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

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
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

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
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1004;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v9660;
    *(uint8_t*)0x7fff001fee5e = v9661;
    *(uint8_t*)0x7fff001fee5d = v9662;
    *(uint8_t*)0x7fff001fee5c = v9663;
    *(uint8_t*)0x7fff001fee5b = v9664;
    *(uint8_t*)0x7fff001fee5a = v9665;
    *(uint8_t*)0x7fff001fee59 = v9666;
    *(uint8_t*)0x7fff001fee58 = v9667;
    *(uint8_t*)0x7fff001fee57 = v9622;
    *(uint8_t*)0x7fff001fee56 = v9623;
    *(uint8_t*)0x7fff001fee55 = v9624;
    *(uint8_t*)0x7fff001fee54 = v9625;
    *(uint8_t*)0x7fff001fee53 = v9626;
    *(uint8_t*)0x7fff001fee52 = v9627;
    *(uint8_t*)0x7fff001fee51 = v9628;
    *(uint128_t*)0x7fff001fee50 = v10457;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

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
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x3d;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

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
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1005;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9850;
    *(uint8_t*)0x7fff001feebe = v9851;
    *(uint8_t*)0x7fff001feebd = v9852;
    *(uint8_t*)0x7fff001feebc = v9853;
    *(uint8_t*)0x7fff001feebb = v9854;
    *(uint8_t*)0x7fff001feeba = v9855;
    *(uint8_t*)0x7fff001feeb9 = v9856;
    *(uint8_t*)0x7fff001feeb7 = v9839;
    *(uint8_t*)0x7fff001feeb6 = v9840;
    *(uint8_t*)0x7fff001feeb5 = v9841;
    *(uint8_t*)0x7fff001feeb4 = v9842;
    *(uint8_t*)0x7fff001feeb3 = v9843;
    *(uint8_t*)0x7fff001feeb2 = v9844;
    *(uint8_t*)0x7fff001feeb1 = v9845;
    *(uint128_t*)0x7fff001feeb0 = v10686;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1006;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v9872;
    *(uint8_t*)0x7fff001feece = v9873;
    *(uint8_t*)0x7fff001feecd = v9874;
    *(uint8_t*)0x7fff001feecc = v9875;
    *(uint8_t*)0x7fff001feecb = v9876;
    *(uint8_t*)0x7fff001feeca = v9877;
    *(uint8_t*)0x7fff001feec9 = v9878;
    *(uint8_t*)0x7fff001feec7 = v9861;
    *(uint8_t*)0x7fff001feec6 = v9862;
    *(uint8_t*)0x7fff001feec5 = v9863;
    *(uint8_t*)0x7fff001feec4 = v9864;
    *(uint8_t*)0x7fff001feec3 = v9865;
    *(uint8_t*)0x7fff001feec2 = v9866;
    *(uint8_t*)0x7fff001feec1 = v9867;
    *(uint128_t*)0x7fff001feec0 = v10725;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1007;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9913;
    *(uint8_t*)0x7fff001feeee = v9914;
    *(uint8_t*)0x7fff001feeed = v9915;
    *(uint8_t*)0x7fff001feeec = v9916;
    *(uint8_t*)0x7fff001feeeb = v9917;
    *(uint8_t*)0x7fff001feeea = v9918;
    *(uint8_t*)0x7fff001feee9 = v9919;
    *(uint8_t*)0x7fff001feee7 = v9894;
    *(uint8_t*)0x7fff001feee6 = v9895;
    *(uint8_t*)0x7fff001feee5 = v9896;
    *(uint8_t*)0x7fff001feee4 = v9897;
    *(uint8_t*)0x7fff001feee3 = v9898;
    *(uint8_t*)0x7fff001feee2 = v9899;
    *(uint8_t*)0x7fff001feee1 = v9900;
    *(uint128_t*)0x7fff001feee0 = v10802;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1008;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v9973;
    *(uint8_t*)0x7fff001fef1e = v9974;
    *(uint8_t*)0x7fff001fef1d = v9975;
    *(uint8_t*)0x7fff001fef1c = v9976;
    *(uint8_t*)0x7fff001fef1b = v9977;
    *(uint8_t*)0x7fff001fef1a = v9978;
    *(uint8_t*)0x7fff001fef19 = v9979;
    *(uint8_t*)0x7fff001fef17 = v9954;
    *(uint8_t*)0x7fff001fef16 = v9955;
    *(uint8_t*)0x7fff001fef15 = v9956;
    *(uint8_t*)0x7fff001fef14 = v9957;
    *(uint8_t*)0x7fff001fef13 = v9958;
    *(uint8_t*)0x7fff001fef12 = v9959;
    *(uint8_t*)0x7fff001fef11 = v9960;
    *(uint128_t*)0x7fff001fef10 = v10917;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1009;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v10003;
    *(uint8_t*)0x7fff001fef2e = v10004;
    *(uint8_t*)0x7fff001fef2d = v10005;
    *(uint8_t*)0x7fff001fef2c = v10006;
    *(uint8_t*)0x7fff001fef2b = v10007;
    *(uint8_t*)0x7fff001fef2a = v10008;
    *(uint8_t*)0x7fff001fef29 = v10009;
    *(uint8_t*)0x7fff001fef27 = v9984;
    *(uint8_t*)0x7fff001fef26 = v9985;
    *(uint8_t*)0x7fff001fef25 = v9986;
    *(uint8_t*)0x7fff001fef24 = v9987;
    *(uint8_t*)0x7fff001fef23 = v9988;
    *(uint8_t*)0x7fff001fef22 = v9989;
    *(uint8_t*)0x7fff001fef21 = v9990;
    *(uint128_t*)0x7fff001fef20 = v10956;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1010;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v10014;
    *(uint8_t*)0x7fff001fef3e = v10015;
    *(uint8_t*)0x7fff001fef3d = v10016;
    *(uint8_t*)0x7fff001fef3c = v10017;
    *(uint8_t*)0x7fff001fef3b = v10018;
    *(uint8_t*)0x7fff001fef3a = v10019;
    *(uint8_t*)0x7fff001fef39 = v10020;
    *(uint8_t*)0x7fff001fef37 = v9995;
    *(uint8_t*)0x7fff001fef36 = v9996;
    *(uint8_t*)0x7fff001fef35 = v9997;
    *(uint8_t*)0x7fff001fef34 = v9998;
    *(uint8_t*)0x7fff001fef33 = v9999;
    *(uint8_t*)0x7fff001fef32 = v10000;
    *(uint8_t*)0x7fff001fef31 = v10001;
    *(uint128_t*)0x7fff001fef30 = v10995;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140711f: push rbp
    *(uint8_t*)0x7fff001fedc7 = t973;
    *(uint8_t*)0x7fff001fedc6 = t974;
    *(uint8_t*)0x7fff001fedc5 = t975;
    *(uint8_t*)0x7fff001fedc4 = t976;
    *(uint8_t*)0x7fff001fedc3 = t977;
    *(uint8_t*)0x7fff001fedc2 = t978;
    *(uint8_t*)0x7fff001fedc1 = t979;
    *(uint64_t*)0x7fff001fedc0 = v9412;

    // 0x14140712b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedaf = t1011;
    *(uint8_t*)0x7fff001fedae = t1012;
    *(uint8_t*)0x7fff001fedad = t1013;
    *(uint8_t*)0x7fff001fedac = t1014;
    *(uint8_t*)0x7fff001fedab = t1015;
    *(uint8_t*)0x7fff001fedaa = t1016;
    *(uint8_t*)0x7fff001feda9 = t1017;
    *(uint64_t*)0x7fff001feda8 = v11151;

    // 0x141407139: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feda7 = t1018;
    *(uint8_t*)0x7fff001feda6 = t1019;
    *(uint8_t*)0x7fff001feda5 = t1020;
    *(uint8_t*)0x7fff001feda4 = t1021;
    *(uint8_t*)0x7fff001feda3 = t1022;
    *(uint8_t*)0x7fff001feda2 = t1023;
    *(uint8_t*)0x7fff001feda1 = t1024;
    *(uint64_t*)0x7fff001feda0 = v11166;

    // 0x141407145: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed9f = t1025;
    *(uint8_t*)0x7fff001fed9e = t1026;
    *(uint8_t*)0x7fff001fed9d = t1027;
    *(uint8_t*)0x7fff001fed9c = t1028;
    *(uint8_t*)0x7fff001fed9b = t1029;
    *(uint8_t*)0x7fff001fed9a = t1030;
    *(uint8_t*)0x7fff001fed99 = t1031;
    *(uint64_t*)0x7fff001fed98 = v11179;

    // 0x141407161: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fed97 = t1032;
    *(uint8_t*)0x7fff001fed96 = t1033;
    *(uint8_t*)0x7fff001fed95 = t1034;
    *(uint8_t*)0x7fff001fed94 = t1035;
    *(uint8_t*)0x7fff001fed93 = t1036;
    *(uint8_t*)0x7fff001fed92 = t1037;
    *(uint8_t*)0x7fff001fed91 = t1038;
    *(uint64_t*)0x7fff001fed90 = v11196;

    // 0x14140717d: mov qword ptr [rsi - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t1018;
    *(uint8_t*)0x7fff001feff6 = t1019;
    *(uint8_t*)0x7fff001feff5 = t1020;
    *(uint8_t*)0x7fff001feff4 = t1021;
    *(uint8_t*)0x7fff001feff3 = t1022;
    *(uint8_t*)0x7fff001feff2 = t1023;
    *(uint8_t*)0x7fff001feff1 = t1024;
    *(uint64_t*)0x7fff001feff0 = v11166;

    // 0x141407181: mov qword ptr [rsi - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t1025;
    *(uint8_t*)0x7fff001fefee = t1026;
    *(uint8_t*)0x7fff001fefed = t1027;
    *(uint8_t*)0x7fff001fefec = t1028;
    *(uint8_t*)0x7fff001fefeb = t1029;
    *(uint8_t*)0x7fff001fefea = t1030;
    *(uint8_t*)0x7fff001fefe9 = t1031;
    *(uint64_t*)0x7fff001fefe8 = v11179;

    // 0x141407185: mov qword ptr [rsi - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t1039;
    *(uint8_t*)0x7fff001fefe6 = t1040;
    *(uint8_t*)0x7fff001fefe5 = t1041;
    *(uint8_t*)0x7fff001fefe4 = t1042;
    *(uint8_t*)0x7fff001fefe3 = t1043;
    *(uint8_t*)0x7fff001fefe2 = t1044;
    *(uint8_t*)0x7fff001fefe1 = t1045;
    *(uint64_t*)0x7fff001fefe0 = v11211;

    // 0x141407189: mov qword ptr [rsi - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t1046;
    *(uint8_t*)0x7fff001fefde = t1047;
    *(uint8_t*)0x7fff001fefdd = t1048;
    *(uint8_t*)0x7fff001fefdc = t1049;
    *(uint8_t*)0x7fff001fefdb = t1050;
    *(uint8_t*)0x7fff001fefda = t1051;
    *(uint8_t*)0x7fff001fefd9 = t1052;
    *(uint64_t*)0x7fff001fefd8 = v11209;

    // 0x14140718d: mov qword ptr [rsi - 0x28], 0xeacf907
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0xf9;
    *(uint64_t*)0x7fff001fefd0 = 0xeacf907;

    // 0x141407199: test r11, r11
    *(bytes<0>*)<sym> = v11213;

    // 0x1414071a8: mov qword ptr [r9 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v11283;

    // 0x1414071b5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414071cb: test bl, bl
    *(bytes<0>*)<sym> = t1053;

    // 0x1414071e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = t1054;
    *(uint8_t*)0x7fff001fedb6 = t1055;
    *(uint8_t*)0x7fff001fedb5 = t1056;
    *(uint8_t*)0x7fff001fedb4 = t1057;
    *(uint8_t*)0x7fff001fedb3 = t1058;
    *(uint8_t*)0x7fff001fedb2 = t1059;
    *(uint8_t*)0x7fff001fedb1 = t1060;
    *(uint64_t*)0x7fff001fedb0 = v11339;

    // 0x141407226: test bl, bl
    *(bytes<0>*)<sym> = t1053;

    // 0x14140723f: test bl, bl
    *(bytes<0>*)<sym> = t1053;

    // 0x141407246: test bl, bl
    *(bytes<0>*)<sym> = t1053;

    // 0x14140725b: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v11429;

    // 0x14140725e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fedd7 = t1061;
    *(uint8_t*)0x7fff001fedd6 = t1062;
    *(uint8_t*)0x7fff001fedd5 = t1063;
    *(uint8_t*)0x7fff001fedd4 = t1064;
    *(uint8_t*)0x7fff001fedd3 = t1065;
    *(uint8_t*)0x7fff001fedd2 = t1066;
    *(uint8_t*)0x7fff001fedd1 = t1067;
    *(uint64_t*)0x7fff001fedd0 = v11414;

    // 0x141407262: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedff = t1068;
    *(uint8_t*)0x7fff001fedfe = t1069;
    *(uint8_t*)0x7fff001fedfd = t1070;
    *(uint8_t*)0x7fff001fedfc = t1071;
    *(uint8_t*)0x7fff001fedfb = t1072;
    *(uint8_t*)0x7fff001fedfa = t1073;
    *(uint8_t*)0x7fff001fedf9 = t1074;
    *(uint64_t*)0x7fff001fedf8 = v11392;

    // 0x141407267: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = t1075;
    *(uint8_t*)0x7fff001fee1e = t1076;
    *(uint8_t*)0x7fff001fee1d = t1077;
    *(uint8_t*)0x7fff001fee1c = t1078;
    *(uint8_t*)0x7fff001fee1b = t1079;
    *(uint8_t*)0x7fff001fee1a = t1080;
    *(uint8_t*)0x7fff001fee19 = t1081;
    *(uint64_t*)0x7fff001fee18 = v11394;

    // 0x14140726c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee57 = t1082;
    *(uint8_t*)0x7fff001fee56 = t1083;
    *(uint8_t*)0x7fff001fee55 = t1084;
    *(uint8_t*)0x7fff001fee54 = t1085;
    *(uint8_t*)0x7fff001fee53 = t1086;
    *(uint8_t*)0x7fff001fee52 = t1087;
    *(uint8_t*)0x7fff001fee51 = t1088;
    *(uint64_t*)0x7fff001fee50 = v11396;

    // 0x141407278: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v11492;

    // 0x141407280: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeb7 = t1089;
    *(uint8_t*)0x7fff001feeb6 = t1090;
    *(uint8_t*)0x7fff001feeb5 = t1091;
    *(uint8_t*)0x7fff001feeb4 = t1092;
    *(uint8_t*)0x7fff001feeb3 = t1093;
    *(uint8_t*)0x7fff001feeb2 = t1094;
    *(uint8_t*)0x7fff001feeb1 = t1095;
    *(uint64_t*)0x7fff001feeb0 = v11398;

    // 0x141407288: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001feebf = t1096;
    *(uint8_t*)0x7fff001feebe = t1097;
    *(uint8_t*)0x7fff001feebd = t1098;
    *(uint8_t*)0x7fff001feebc = t1099;
    *(uint8_t*)0x7fff001feebb = t1100;
    *(uint8_t*)0x7fff001feeba = t1101;
    *(uint8_t*)0x7fff001feeb9 = t1102;
    *(uint64_t*)0x7fff001feeb8 = v11333;

    // 0x141407290: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fef1f = t1103;
    *(uint8_t*)0x7fff001fef1e = t1104;
    *(uint8_t*)0x7fff001fef1d = t1105;
    *(uint8_t*)0x7fff001fef1c = t1106;
    *(uint8_t*)0x7fff001fef1b = t1107;
    *(uint8_t*)0x7fff001fef1a = t1108;
    *(uint8_t*)0x7fff001fef19 = t1109;
    *(uint64_t*)0x7fff001fef18 = v11364;

    // 0x141407298: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef27 = t1110;
    *(uint8_t*)0x7fff001fef26 = t1111;
    *(uint8_t*)0x7fff001fef25 = t1112;
    *(uint8_t*)0x7fff001fef24 = t1113;
    *(uint8_t*)0x7fff001fef23 = t1114;
    *(uint8_t*)0x7fff001fef22 = t1115;
    *(uint8_t*)0x7fff001fef21 = t1116;
    *(uint64_t*)0x7fff001fef20 = v11368;

    // 0x1414072a0: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fef3f = t1117;
    *(uint8_t*)0x7fff001fef3e = t1118;
    *(uint8_t*)0x7fff001fef3d = t1119;
    *(uint8_t*)0x7fff001fef3c = t1120;
    *(uint8_t*)0x7fff001fef3b = t1121;
    *(uint8_t*)0x7fff001fef3a = t1122;
    *(uint8_t*)0x7fff001fef39 = t1123;
    *(uint64_t*)0x7fff001fef38 = v11372;

    // 0x14040cf86: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = 0x14040cf8b;

    // 0x14040cf93: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x40;
    *(uint8_t*)0x7fff001fef89 = 0xcf;
    *(uint64_t*)0x7fff001fef88 = 0x14040cf97;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = t1124;
    *(uint8_t*)0x7fff001fef86 = t1125;
    *(uint8_t*)0x7fff001fef85 = t1126;
    *(uint8_t*)0x7fff001fef84 = t1127;
    *(uint8_t*)0x7fff001fef83 = t1128;
    *(uint8_t*)0x7fff001fef82 = t1129;
    *(uint8_t*)0x7fff001fef81 = t1130;
    *(uint64_t*)0x7fff001fef80 = v11606;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = t1131;
    *(uint8_t*)0x7fff001fef7e = t1132;
    *(uint8_t*)0x7fff001fef7d = t1133;
    *(uint8_t*)0x7fff001fef7c = t1134;
    *(uint8_t*)0x7fff001fef7b = t1135;
    *(uint8_t*)0x7fff001fef7a = t1136;
    *(uint8_t*)0x7fff001fef79 = t1137;
    *(uint64_t*)0x7fff001fef78 = v11614;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t1138;
    *(uint8_t*)0x7fff001fef76 = t1139;
    *(uint8_t*)0x7fff001fef75 = t1140;
    *(uint8_t*)0x7fff001fef74 = t1141;
    *(uint8_t*)0x7fff001fef73 = t1142;
    *(uint8_t*)0x7fff001fef72 = t1143;
    *(uint8_t*)0x7fff001fef71 = t1144;
    *(uint64_t*)0x7fff001fef70 = v11646;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t1145;
    *(uint8_t*)0x7fff001fef6e = t1146;
    *(uint8_t*)0x7fff001fef6d = t1147;
    *(uint8_t*)0x7fff001fef6c = t1148;
    *(uint8_t*)0x7fff001fef6b = t1149;
    *(uint8_t*)0x7fff001fef6a = t1150;
    *(uint8_t*)0x7fff001fef69 = t1151;
    *(uint64_t*)0x7fff001fef68 = v11644;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0xa58138fe62a09ee2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0xa58138fe62a09ee4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0xa58138fe62a09ee6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0xa58138fe62a09ee8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0xa58138fe62a09eea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0xa58138fe62a09eec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0xa58138fe62a09eee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0xa58138fe62a09ef0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0xa58138fe62a09ef2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0xa58138fe62a09ef4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0xa58138fe62a09ef6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0xa58138fe62a09ef8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0xa58138fe62a09efa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0xa58138fe62a09efc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0xa58138fe62a09efe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0xa58138fe62a09f00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0xa58138fe62a09f02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0xa58138fe62a09f04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0xa58138fe62a09f06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0xa58138fe62a09f08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;

    // 0xa58138fe62a09f0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1172;
    *(uint8_t*)0x0 = t1172;

    // 0xa58138fe62a09f0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1173;
    *(uint8_t*)0x0 = t1173;

    // 0xa58138fe62a09f0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1174;
    *(uint8_t*)0x0 = t1174;

    // 0xa58138fe62a09f10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1175;
    *(uint8_t*)0x0 = t1175;

    // 0xa58138fe62a09f12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1176;
    *(uint8_t*)0x0 = t1176;

    // 0xa58138fe62a09f14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1177;
    *(uint8_t*)0x0 = t1177;

    // 0xa58138fe62a09f16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1178;
    *(uint8_t*)0x0 = t1178;

    // 0xa58138fe62a09f18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1179;
    *(uint8_t*)0x0 = t1179;

    // 0xa58138fe62a09f1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1180;
    *(uint8_t*)0x0 = t1180;

    // 0xa58138fe62a09f1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1181;
    *(uint8_t*)0x0 = t1181;

    // 0xa58138fe62a09f1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1182;
    *(uint8_t*)0x0 = t1182;

    // 0xa58138fe62a09f20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1183;
    *(uint8_t*)0x0 = t1183;

    // 0xa58138fe62a09f22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1184;
    *(uint8_t*)0x0 = t1184;

    // 0xa58138fe62a09f24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1185;
    *(uint8_t*)0x0 = t1185;

    // 0xa58138fe62a09f26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1186;
    *(uint8_t*)0x0 = t1186;

    // 0xa58138fe62a09f28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1187;
    *(uint8_t*)0x0 = t1187;

    // 0xa58138fe62a09f2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1188;
    *(uint8_t*)0x0 = t1188;

    // 0xa58138fe62a09f2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1189;
    *(uint8_t*)0x0 = t1189;

    // 0xa58138fe62a09f2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1190;
    *(uint8_t*)0x0 = t1190;

    // 0xa58138fe62a09f30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1191;
    *(uint8_t*)0x0 = t1191;

    // 0xa58138fe62a09f32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1192;
    *(uint8_t*)0x0 = t1192;
```
