# Devirtualized pseudocode — chain driver_140487088

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140487088` |
| seed | `0xc2ff73b79590714c` |
| insns_emulated | `3901` |
| expected_insns | `1243` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cedb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1157 |
| raw mem_writes | 6517 |
| stmts after lifting | 2565 |
| constant-only writes before fold | 1145 |
| constant-only writes after fold  | 1145 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 575 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cedd
```

## CSE common sub-expressions

```
    t1 = (v2874 - v2857)
    t2 = zext<?>(v3290)
    t3 = zext<?>(v3293)
    t4 = (v2857 >> 0x19)
    t5 = concat(0x0, ((v3319 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3327)
    t7 = (v3330 << 0x19)
    t8 = (v3294 | v3332)
    t9 = (v3346 >> 0x32)
   t10 = concat(0x0, ((v3367 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3371)
   t12 = zext<?>(v3379)
   t13 = (v3380 << 0x32)
   t14 = (v3339 & v3238)
   t15 = (v3395 - v3402)
   t16 = (v3404 + v3388)
   t17 = zext<?>(v3435)
   t18 = zext<?>(v3444)
   t19 = zext<?>(v3454)
   t20 = zext<?>(v3463)
   t21 = concat(0x0, (((~(v3489) & ~(v3493)) == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, ((v3509 == 0) ? 0x1 : 0x0))
   t23 = zext<?>(v3513)
   t24 = zext<?>(v3522)
   t25 = zext<?>(v3525)
   t26 = zext<?>(v3534)
   t27 = (v3535 << 0x19)
   t28 = (v3464 | v3545)
   t29 = zext<?>(v3561)
   t30 = zext<?>(v3570)
   t31 = zext<?>(v3578)
   t32 = concat(0x0, ((v3616 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3620)
   t34 = concat(0x0, (((~(v3637) & ~(v3641)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v3645)
   t36 = concat(0x0, ((v3672 == 0) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v3672 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3678)
   t39 = zext<?>(v3686)
   t40 = zext<?>(v3694)
   t41 = zext<?>(v3703)
   t42 = zext<?>(v3712)
   t43 = (v3713 << 0x32)
   t44 = (v3552 & v3238)
   t45 = (v3728 | v3721)
   t46 = (v3744 ^ v3742)
   t47 = (v3746 * v3742)
   t48 = (v3757 >> 0x3c)
   t49 = (v3766 >> 0x20)
   t50 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t51 = (v3784 ^ v3782)
   t52 = (v3788 * v3782)
   t53 = (v3799 >> 0x3c)
   t54 = (v3808 >> 0x20)
   t55 = (v3810 >> (zext<64>(extract<7:0>(v3801)) & 0x3f))
   t56 = (v3775 ^ v3753)
   t57 = (v3824 * v3742)
   t58 = (v3817 ^ v3795)
   t59 = (v3835 * v3782)
   t60 = (v3831 ^ v3842)
   t61 = concat(0x0, ((v3877 == 0) ? 0x1 : 0x0))
   t62 = concat(0x0, ((v3877 == 1) ? 0x1 : 0x0))
   t63 = (v3896 ^ v3894)
   t64 = (v3911 * v3894)
   t65 = (v3922 >> 0x3c)
   t66 = (v3931 >> 0x20)
   t67 = (v3933 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
   t68 = (v3940 ^ v3918)
   t69 = (v3947 * v3894)
   t70 = (v3954 ^ v3853)
   t71 = concat(0x0, ((v4000 == 0) ? 0x1 : 0x0))
   t72 = concat(0x0, ((v4000 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4017)
   t74 = (v4022 ^ v4020)
   t75 = (v4024 * v4020)
   t76 = (v4035 >> 0x3c)
   t77 = (v4044 >> 0x20)
   t78 = (v4046 >> (zext<64>(extract<7:0>(v4037)) & 0x3f))
   t79 = zext<?>(v4060)
   t80 = (v4053 ^ v4031)
   t81 = (v4075 * v4020)
   t82 = (v4082 ^ v3965)
   t83 = concat(0x0, ((v4108 == 0) ? 0x1 : 0x0))
   t84 = concat(0x0, ((v4108 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4138)
   t86 = (v3412 * v4139)
   t87 = (v4164 - v4146)
   t88 = (v4146 + v3402)
   t89 = (v4203 * v4139)
   t90 = (v4156 - v4211)
   t91 = (v4211 + v3402)
   t92 = zext<?>(v4239)
   t93 = (v4112 | v3879)
   t94 = (v4267 | v4002)
   t95 = zext<?>(v4292)
   t96 = concat(0x0, (((~(v4327) & ~(v4331)) == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v4335)
   t98 = zext<?>(v4338)
   t99 = (v4347 << 0x19)
  t100 = (v4293 | v4357)
  t101 = zext<?>(v4371)
  t102 = concat(0x0, (((~(v4395) & ~(v4399)) == 1) ? 0x1 : 0x0))
  t103 = concat(0x0, ((v4415 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v4419)
  t105 = zext<?>(v4427)
  t106 = zext<?>(v4435)
  t107 = zext<?>(v4444)
  t108 = (v4445 << 0x32)
  t109 = (v4364 & v4460)
  t110 = (v4462 | v4453)
  t111 = (v4478 ^ v4476)
  t112 = (v4480 * v4476)
  t113 = (v4491 >> 0x3c)
  t114 = (v4500 >> 0x20)
  t115 = (v4502 >> (zext<64>(extract<7:0>(v4493)) & 0x3f))
  t116 = (v4509 ^ v4487)
  t117 = (v4516 * v4476)
  t118 = (v4529 ^ v4527)
  t119 = (v4531 * v4527)
  t120 = (v4542 >> 0x3c)
  t121 = (v4551 >> 0x20)
  t122 = (v4553 >> (zext<64>(extract<7:0>(v4544)) & 0x3f))
  t123 = (v4560 ^ v4538)
  t124 = (v4567 * v4527)
  t125 = (v4523 ^ v4574)
  t126 = concat(0x0, ((v4609 == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, ((v4609 == 0) ? 0x1 : 0x0))
  t128 = (v4639 ^ v4637)
  t129 = (v4652 * v4637)
  t130 = (v4663 >> 0x3c)
  t131 = (v4672 >> 0x20)
  t132 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
  t133 = (v4681 ^ v4659)
  t134 = (v4688 * v4637)
  t135 = (v4274 | v4624)
  t136 = (v4695 ^ v4585)
  t137 = concat(0x0, ((v4748 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, ((v4748 == 0) ? 0x1 : 0x0))
  t139 = (v4763 ^ v4761)
  t140 = (v4765 * v4761)
  t141 = (v4776 >> 0x3c)
  t142 = (v4785 >> 0x20)
  t143 = (v4787 >> (zext<64>(extract<7:0>(v4778)) & 0x3f))
  t144 = (v4794 ^ v4772)
  t145 = (v4801 * v4761)
  t146 = (v4808 ^ v4713)
  t147 = concat(0x0, ((v4834 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, ((v4834 == 0) ? 0x1 : 0x0))
  t149 = (v4847 | v4759)
  t150 = (v4699 | v4849)
  t151 = (v4878 * v4867)
  t152 = (v4876 + v4886)
  t153 = (v4909 - v4886)
  t154 = (v4950 * v4867)
  t155 = (v4966 - v4952)
  t156 = (v4982 + v4952)
  t157 = (v4990 + v4998)
  t158 = (v5056 * v4867)
  t159 = (v5098 - v5058)
  t160 = (v5040 * v4867)
  t161 = (v5048 - v5133)
  t162 = (v5149 + v5133)
  t163 = (v5157 + v5145)
  t164 = (v5204 * v4867)
  t165 = (v5226 + v5212)
  t166 = (v5251 - v5259)
  t167 = (v5271 + v5263)
  t168 = (v5281 + v5259)
  t169 = (0xffffffffffffff20 + v5285)
  t170 = (v5371 + v2795)
  t171 = -(v5285)
  t172 = (v5910 ^ v5906)
  t173 = (v5912 * v5906)
  t174 = (v5923 >> 0x3c)
  t175 = (v5932 >> 0x20)
  t176 = (v5934 >> (zext<64>(extract<7:0>(v5925)) & 0x3f))
  t177 = (v5950 ^ v5948)
  t178 = (v5952 * v5948)
  t179 = (v5963 >> 0x3c)
  t180 = (v5972 >> 0x20)
  t181 = (v5974 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
  t182 = (v5941 ^ v5919)
  t183 = (v5988 * v5906)
  t184 = (v5981 ^ v5959)
  t185 = (v5999 * v5948)
  t186 = (v6006 ^ v5995)
  t187 = (v6017 + v6010)
  t188 = (v6029 ^ v6027)
  t189 = (v6031 * v6027)
  t190 = (v6042 >> 0x3c)
  t191 = (v6051 >> 0x20)
  t192 = (v6053 >> (zext<64>(extract<7:0>(v6044)) & 0x3f))
  t193 = (v6060 ^ v6038)
  t194 = (v6067 * v6027)
  t195 = (v6074 ^ v5995)
  t196 = (v6085 ^ v6078)
  t197 = (v6096 ^ v6094)
  t198 = (v6098 * v6094)
  t199 = (v6109 >> 0x3c)
  t200 = (v6118 >> 0x20)
  t201 = (v6120 >> (zext<64>(extract<7:0>(v6111)) & 0x3f))
  t202 = (v6127 ^ v6105)
  t203 = (v6134 * v6094)
  t204 = (v6141 ^ v5995)
  t205 = (v6152 ^ v6145)
  t206 = (v6154 | v6087)
  t207 = concat(0x0, ((v6173 == 1) ? 0x1 : 0x0))
  t208 = (v6179 ^ v6177)
  t209 = (v6181 * v6177)
  t210 = (v6192 >> 0x3c)
  t211 = (v6201 >> 0x20)
  t212 = (v6203 >> (zext<64>(extract<7:0>(v6194)) & 0x3f))
  t213 = (v6210 ^ v6188)
  t214 = (v6234 * v6177)
  t215 = (v6241 ^ v5995)
  t216 = concat(0x0, ((v6267 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v6305)
  t218 = (v6306 * v6019)
  t219 = (v6341 - v6313)
  t220 = (v6351 + v6313)
  t221 = (v6365 ^ v6363)
  t222 = (v6367 * v6363)
  t223 = (v6378 >> 0x3c)
  t224 = (v6387 >> 0x20)
  t225 = (v6389 >> (zext<64>(extract<7:0>(v6380)) & 0x3f))
  t226 = (v6396 ^ v6374)
  t227 = (v6412 ^ v6410)
  t228 = (v6414 * v6410)
  t229 = (v6425 >> 0x3c)
  t230 = (v6434 >> 0x20)
  t231 = (v6436 >> (zext<64>(extract<7:0>(v6427)) & 0x3f))
  t232 = (v6403 * v6363)
  t233 = (v6450 ^ v3853)
  t234 = (v6443 ^ v6421)
  t235 = (v6461 * v6410)
  t236 = (v6468 ^ v4585)
  t237 = (v6454 - v6355)
  t238 = (v6487 + v6479)
  t239 = (v6489 + v6497)
  t240 = zext<?>(v6830)
  t241 = zext<?>(v6838)
  t242 = zext<?>(v6846)
  t243 = zext<?>(v6854)
  t244 = zext<?>(v6857)
  t245 = zext<?>(v6867)
  t246 = zext<?>(v6875)
  t247 = (v6900 ^ v6896)
  t248 = (v6902 * v6896)
  t249 = (v6913 >> 0x3c)
  t250 = (v6922 >> 0x20)
  t251 = (v6924 >> (zext<64>(extract<7:0>(v6915)) & 0x3f))
  t252 = (v6940 ^ v6938)
  t253 = (v6942 * v6938)
  t254 = (v6953 >> 0x3c)
  t255 = (v6962 >> 0x20)
  t256 = (v6964 >> (zext<64>(extract<7:0>(v6955)) & 0x3f))
  t257 = (v6931 ^ v6909)
  t258 = (v6978 * v6896)
  t259 = (v6971 ^ v6949)
  t260 = (v6989 * v6938)
  t261 = (v6985 ^ v6996)
  t262 = (v7007 ^ v7000)
  t263 = (v7018 ^ v7016)
  t264 = (v7020 * v7016)
  t265 = (v7031 >> 0x3c)
  t266 = (v7040 >> 0x20)
  t267 = (v7042 >> (zext<64>(extract<7:0>(v7033)) & 0x3f))
  t268 = (v7049 ^ v7027)
  t269 = (v7056 * v7016)
  t270 = (v7063 ^ v6996)
  t271 = (v7074 ^ v7067)
  t272 = (v6501 * v6883)
  t273 = (v6355 + v7083)
  t274 = (v7100 - v7098)
  t275 = -(v7098)
  t276 = (v7076 | v7009)
  t277 = concat(extract<63:8>(v7009), ((v7140 == 1) ? 0x1 : 0x0))
  t278 = concat(extract<63:8>(v7009), (((v7140 == 1) ? 0x1 : 0x0) & 0x1))
  t279 = (v7153 ^ v7151)
  t280 = (v7155 * v7151)
  t281 = (v7166 >> 0x3c)
  t282 = (v7175 >> 0x20)
  t283 = (v7177 >> (zext<64>(extract<7:0>(v7168)) & 0x3f))
  t284 = (v7184 ^ v7162)
  t285 = (v7191 * v7151)
  t286 = (v7198 ^ v6996)
  t287 = concat(0x0, ((v7217 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v7224)
  t289 = zext<?>(v7227)
  t290 = (v7250 ^ v7248)
  t291 = (v7252 * v7248)
  t292 = (v7263 >> 0x3c)
  t293 = (v7272 >> 0x20)
  t294 = (v7274 >> (zext<64>(extract<7:0>(v7265)) & 0x3f))
  t295 = (v7281 ^ v7259)
  t296 = (v7288 * v7248)
  t297 = (v7295 ^ v6996)
  t298 = (v7317 - v6355)
  t299 = (v7319 - v7083)
  t300 = (v7327 - v7131)
  t301 = (v7343 + v7335)
  t302 = (v7345 * v7235)
  t303 = (v7353 + v7131)
  t304 = (v7110 - v7357)
  t305 = (v7382 ^ v7378)
  t306 = (v7384 * v7378)
  t307 = (v7395 >> 0x3c)
  t308 = (v7404 >> 0x20)
  t309 = (v7406 >> (zext<64>(extract<7:0>(v7397)) & 0x3f))
  t310 = (v7420 + v7370)
  t311 = (v7413 ^ v7391)
  t312 = (v7430 * v7378)
  t313 = (v7443 ^ v7441)
  t314 = (v7445 * v7441)
  t315 = (v7456 >> 0x3c)
  t316 = (v7465 >> 0x20)
  t317 = (v7467 >> (zext<64>(extract<7:0>(v7458)) & 0x3f))
  t318 = (v7474 ^ v7452)
  t319 = (v7481 * v7441)
  t320 = (v7488 ^ v7437)
  t321 = (v7501 ^ v7499)
  t322 = (v7503 * v7499)
  t323 = (v7514 >> 0x3c)
  t324 = (v7523 >> 0x20)
  t325 = (v7525 >> (zext<64>(extract<7:0>(v7516)) & 0x3f))
  t326 = (v7539 ^ v7492)
  t327 = (v7532 ^ v7510)
  t328 = (v7548 * v7499)
  t329 = (v7555 ^ v7437)
  t330 = (v7566 ^ v7559)
  t331 = (v7568 | v7541)
  t332 = concat(extract<63:8>(v7235), ((v7597 == 1) ? 0x1 : 0x0))
  t333 = (v7380 ^ v7601)
  t334 = (v7605 * v7601)
  t335 = (v7616 >> 0x3c)
  t336 = (v7625 >> 0x20)
  t337 = (v7627 >> (zext<64>(extract<7:0>(v7618)) & 0x3f))
  t338 = concat(extract<63:8>(v7235), 0x0)
  t339 = (v7634 ^ v7612)
  t340 = (v7648 * v7601)
  t341 = (v7655 ^ v7437)
  t342 = concat(0x0, ((v7681 == 1) ? 0x1 : 0x0))
  t343 = (v7603 ^ v7687)
  t344 = (v7689 * v7687)
  t345 = (v7700 >> 0x3c)
  t346 = (v7709 >> 0x20)
  t347 = (v7711 >> (zext<64>(extract<7:0>(v7702)) & 0x3f))
  t348 = (v7718 ^ v7696)
  t349 = (v7734 * v7687)
  t350 = (v7741 ^ v7437)
  t351 = (v7752 - v6355)
  t352 = (v7754 - v7083)
  t353 = (v7762 - v7131)
  t354 = (v7770 - v7353)
  t355 = (v7794 + v7786)
  t356 = (v6355 + v2805)
  t357 = (v7804 + v7083)
  t358 = (v7812 + v7357)
  t359 = (v7836 + v7828)
  t360 = (v7873 - v7880)
  t361 = (v7890 + v7882)
  t362 = (v7880 + v7900)
  t363 = -(v7904)
  t364 = (v7942 * v6876)
  t365 = (v7954 - v7904)
  t366 = (v7940 + v7950)
  t367 = (v7956 - v7950)
  t368 = (v7950 + v7900)
  t369 = (v7964 + v7990)
  t370 = (v7980 + v7990)
  t371 = -(v8002)
  t372 = (v8063 * v8045)
  t373 = (v8071 + v7994)
  t374 = (v8101 - v8099)
  t375 = (v8137 | v8043)
  t376 = (v8146 | v3879)
  t377 = (v8153 | v4110)
  t378 = (v8160 | v4002)
  t379 = (v8174 | v4624)
  t380 = (v8181 | v4849)
  t381 = (v8206 * v8188)
  t382 = (v8208 + v8099)
  t383 = zext<?>(v8237)
  t384 = zext<?>(v8245)
  t385 = zext<?>(v8258)
  t386 = zext<?>(v8263)
  t387 = zext<?>(v8271)
  t388 = (v8286 >> 0x19)
  t389 = zext<?>(v8295)
  t390 = zext<?>(v8298)
  t391 = zext<?>(v8317)
  t392 = zext<?>(v8320)
  t393 = concat(0x0, (((~(v8354) & ~(v8358)) == 1) ? 0x1 : 0x0))
  t394 = zext<?>(v8372)
  t395 = zext<?>(v8388)
  t396 = zext<?>(v8397)
  t397 = (v8389 << 0x19)
  t398 = (v8235 >> 0x32)
  t399 = zext<?>(v8435)
  t400 = concat(0x0, (((~(v8507) & ~(v8511)) == 1) ? 0x1 : 0x0))
  t401 = zext<?>(v8554)
  t402 = zext<?>(v8563)
  t403 = concat(0x0, ((v8584 == 1) ? 0x1 : 0x0))
  t404 = zext<?>(v8588)
  t405 = zext<?>(v8596)
  t406 = zext<?>(v8604)
  t407 = zext<?>(v8613)
  t408 = zext<?>(v8630)
  t409 = (v8412 & v8639)
  t410 = (v8631 << 0x32)
  t411 = (v8641 | v8648)
  t412 = (v8662 - v8655)
  t413 = (v8664 * v8672)
  t414 = (v8674 + v8655)
  t415 = (v8715 | v8722)
  t416 = (v8733 | v8740)
  t417 = (v8765 * v8740)
  t418 = (v8740 | v8713)
  t419 = (v8830 * v8045)
  t420 = (v8838 + v8822)
  t421 = (v8861 - v8863)
  t422 = (v8742 * v8865)
  t423 = (v8873 + v8863)
  t424 = (v8900 * v8672)
  t425 = (v8933 - v8931)
  t426 = (v8943 + v8935)
  t427 = (v8945 * v8722)
  t428 = (v8966 + v8962)
  t429 = (v8978 - v8970)
  t430 = (v8994 + v8986)
  t431 = (v8962 + v8968)
  t432 = (v9016 + v9024)
  t433 = (v9026 + 0x9d215)
  t434 = (v9053 + v7745)
  t435 = (v9100 - v8773)
  t436 = (v9110 + v9102)
  t437 = (v9102 - v9120)
  t438 = (v9132 + v9124)
  t439 = (v9134 * v8722)
  t440 = (v9124 - v9142)
  t441 = (v9156 + v9154)
  t442 = (v9170 + v8773)
  t443 = (v9178 + v9120)
  t444 = (v9186 + v9142)
  t445 = (v9210 + v9202)
  t446 = (v9212 + v7850)
  t447 = extract<63:56>(v2048)
  t448 = extract<55:48>(v2048)
  t449 = extract<47:40>(v2048)
  t450 = extract<39:32>(v2048)
  t451 = extract<31:24>(v2048)
  t452 = extract<23:16>(v2048)
  t453 = extract<15:8>(v2048)
  t454 = extract<63:56>(v2050)
  t455 = extract<55:48>(v2050)
  t456 = extract<47:40>(v2050)
  t457 = extract<39:32>(v2050)
  t458 = extract<31:24>(v2050)
  t459 = extract<23:16>(v2050)
  t460 = extract<15:8>(v2050)
  t461 = extract<63:56>(v2054)
  t462 = extract<55:48>(v2054)
  t463 = extract<47:40>(v2054)
  t464 = extract<39:32>(v2054)
  t465 = extract<31:24>(v2054)
  t466 = extract<23:16>(v2054)
  t467 = extract<15:8>(v2054)
  t468 = extract<63:56>(v2058)
  t469 = extract<55:48>(v2058)
  t470 = extract<47:40>(v2058)
  t471 = extract<39:32>(v2058)
  t472 = extract<31:24>(v2058)
  t473 = extract<23:16>(v2058)
  t474 = extract<15:8>(v2058)
  t475 = extract<63:56>(v2056)
  t476 = extract<55:48>(v2056)
  t477 = extract<47:40>(v2056)
  t478 = extract<39:32>(v2056)
  t479 = extract<31:24>(v2056)
  t480 = extract<23:16>(v2056)
  t481 = extract<15:8>(v2056)
  t482 = extract<63:56>(v2051)
  t483 = extract<55:48>(v2051)
  t484 = extract<47:40>(v2051)
  t485 = extract<39:32>(v2051)
  t486 = extract<31:24>(v2051)
  t487 = extract<23:16>(v2051)
  t488 = extract<15:8>(v2051)
  t489 = extract<63:56>(v2053)
  t490 = extract<55:48>(v2053)
  t491 = extract<47:40>(v2053)
  t492 = extract<39:32>(v2053)
  t493 = extract<31:24>(v2053)
  t494 = extract<23:16>(v2053)
  t495 = extract<15:8>(v2053)
  t496 = extract<63:56>(v2055)
  t497 = extract<55:48>(v2055)
  t498 = extract<47:40>(v2055)
  t499 = extract<39:32>(v2055)
  t500 = extract<31:24>(v2055)
  t501 = extract<23:16>(v2055)
  t502 = extract<15:8>(v2055)
  t503 = extract<63:56>(v2057)
  t504 = extract<55:48>(v2057)
  t505 = extract<47:40>(v2057)
  t506 = extract<39:32>(v2057)
  t507 = extract<31:24>(v2057)
  t508 = extract<23:16>(v2057)
  t509 = extract<15:8>(v2057)
  t510 = extract<63:56>(v2403)
  t511 = extract<55:48>(v2403)
  t512 = extract<47:40>(v2403)
  t513 = extract<39:32>(v2403)
  t514 = extract<31:24>(v2403)
  t515 = extract<23:16>(v2403)
  t516 = extract<15:8>(v2403)
  t517 = extract<63:56>(v2059)
  t518 = extract<55:48>(v2059)
  t519 = extract<47:40>(v2059)
  t520 = extract<39:32>(v2059)
  t521 = extract<31:24>(v2059)
  t522 = extract<23:16>(v2059)
  t523 = extract<15:8>(v2059)
  t524 = extract<63:56>(v2049)
  t525 = extract<55:48>(v2049)
  t526 = extract<47:40>(v2049)
  t527 = extract<39:32>(v2049)
  t528 = extract<31:24>(v2049)
  t529 = extract<23:16>(v2049)
  t530 = extract<15:8>(v2049)
  t531 = extract<63:56>(v2818)
  t532 = extract<55:48>(v2818)
  t533 = extract<47:40>(v2818)
  t534 = extract<39:32>(v2818)
  t535 = extract<31:24>(v2818)
  t536 = extract<23:16>(v2818)
  t537 = extract<15:8>(v2818)
  t538 = extract<63:56>(v2831)
  t539 = extract<55:48>(v2831)
  t540 = extract<47:40>(v2831)
  t541 = extract<39:32>(v2831)
  t542 = extract<31:24>(v2831)
  t543 = extract<23:16>(v2831)
  t544 = extract<15:8>(v2831)
  t545 = extract<63:56>(v2844)
  t546 = extract<55:48>(v2844)
  t547 = extract<47:40>(v2844)
  t548 = extract<39:32>(v2844)
  t549 = extract<31:24>(v2844)
  t550 = extract<23:16>(v2844)
  t551 = extract<15:8>(v2844)
  t552 = extract<63:56>(v3021)
  t553 = extract<55:48>(v3021)
  t554 = extract<47:40>(v3021)
  t555 = extract<39:32>(v3021)
  t556 = extract<31:24>(v3021)
  t557 = extract<23:16>(v3021)
  t558 = extract<15:8>(v3021)
  t559 = extract<63:56>(v3047)
  t560 = extract<55:48>(v3047)
  t561 = extract<47:40>(v3047)
  t562 = extract<39:32>(v3047)
  t563 = extract<31:24>(v3047)
  t564 = extract<23:16>(v3047)
  t565 = extract<15:8>(v3047)
  t566 = extract<63:56>(v3060)
  t567 = extract<55:48>(v3060)
  t568 = extract<47:40>(v3060)
  t569 = extract<39:32>(v3060)
  t570 = extract<31:24>(v3060)
  t571 = extract<23:16>(v3060)
  t572 = extract<15:8>(v3060)
  t573 = extract<63:56>(v3073)
  t574 = extract<55:48>(v3073)
  t575 = extract<47:40>(v3073)
  t576 = extract<39:32>(v3073)
  t577 = extract<31:24>(v3073)
  t578 = extract<23:16>(v3073)
  t579 = extract<15:8>(v3073)
  t580 = extract<63:56>(v3086)
  t581 = extract<55:48>(v3086)
  t582 = extract<47:40>(v3086)
  t583 = extract<39:32>(v3086)
  t584 = extract<31:24>(v3086)
  t585 = extract<23:16>(v3086)
  t586 = extract<15:8>(v3086)
  t587 = extract<31:0>((0x8 + v2857))
  t588 = (v3290 & 0x1ffffff)
  t589 = (v3293 - 0x8)
  t590 = extract<31:0>((v3325 + v3303))
  t591 = (v3327 & 0x1ffffff)
  t592 = (extract<31:0>(v3369) & extract<31:0>(v3325))
  t593 = (v3371 + extract<31:0>(v3348))
  t594 = extract<63:56>(v3301)
  t595 = extract<55:48>(v3301)
  t596 = extract<47:40>(v3301)
  t597 = extract<39:32>(v3301)
  t598 = extract<31:24>(v3301)
  t599 = extract<23:16>(v3301)
  t600 = extract<15:8>(v3301)
  t601 = -(extract<31:0>(v3301))
  t602 = (v3435 & 0x1ffffff)
  t603 = -(extract<31:0>(v3422))
  t604 = (v3454 & 0x1ffffff)
  t605 = (v3444 - v3463)
  t606 = (extract<31:0>(v3303) + extract<31:0>(v3511))
  t607 = extract<31:0>(v3495)
  t608 = -(v3513)
  t609 = (v3525 + extract<31:0>(v3495))
  t610 = (v3561 & 0x1ffffff)
  t611 = (v3534 & 0x1ffffff)
  t612 = (v3522 & 0x1ffffff)
  t613 = (extract<31:0>(v3618) & extract<31:0>(v3495))
  t614 = (v3570 - v3578)
  t615 = (extract<31:0>(v3643) | v3620)
  t616 = (extract<31:0>(v3676) & extract<31:0>(v3511))
  t617 = (v3678 | extract<31:0>(v3674))
  t618 = (v3686 + extract<31:0>(v3348))
  t619 = -(v3694)
  t620 = (v3703 + v3645)
  t621 = (v3846 - v3855)
  t622 = extract<63:56>(v3786)
  t623 = extract<55:48>(v3786)
  t624 = extract<47:40>(v3786)
  t625 = extract<39:32>(v3786)
  t626 = extract<31:24>(v3786)
  t627 = extract<23:16>(v3786)
  t628 = extract<15:8>(v3786)
  t629 = extract<63:56>(v3853)
  t630 = extract<55:48>(v3853)
  t631 = extract<47:40>(v3853)
  t632 = extract<39:32>(v3853)
  t633 = extract<31:24>(v3853)
  t634 = extract<23:16>(v3853)
  t635 = extract<15:8>(v3853)
  t636 = (v3958 - v3978)
  t637 = extract<31:0>(v4015)
  t638 = (v4017 & extract<31:0>(v3892))
  t639 = extract<31:24>(v4060)
  t640 = extract<23:16>(v4060)
  t641 = extract<15:8>(v4060)
  t642 = extract<7:0>(v4060)
  t643 = (v4086 - v4093)
  t644 = extract<31:0>(v4127)
  t645 = (v4060 & extract<31:0>(v4127))
  t646 = (v4239 & 0x1ffffff)
  t647 = -(v4292)
  t648 = extract<31:0>(v4333)
  t649 = (v4335 - v3513)
  t650 = (v4338 & 0x1ffffff)
  t651 = -(v4371)
  t652 = (extract<31:0>(v4417) & extract<31:0>(v4333))
  t653 = (v4419 | extract<31:0>(v4401))
  t654 = (v4435 + v4427)
  t655 = (v4578 - v4587)
  t656 = extract<63:56>(v4469)
  t657 = extract<55:48>(v4469)
  t658 = extract<47:40>(v4469)
  t659 = extract<39:32>(v4469)
  t660 = extract<31:24>(v4469)
  t661 = extract<23:16>(v4469)
  t662 = extract<15:8>(v4469)
  t663 = extract<63:56>(v4585)
  t664 = extract<55:48>(v4585)
  t665 = extract<47:40>(v4585)
  t666 = extract<39:32>(v4585)
  t667 = extract<31:24>(v4585)
  t668 = extract<23:16>(v4585)
  t669 = extract<15:8>(v4585)
  t670 = (v4706 - v4726)
  t671 = ((v4748 == 1) ? 0x1 : 0x0)
  t672 = extract<31:0>(v4750)
  t673 = (v4812 - v4819)
  t674 = ((v4834 == 1) ? 0x1 : 0x0)
  t675 = extract<31:0>(v4836)
  t676 = extract<63:56>(v4849)
  t677 = extract<55:48>(v4849)
  t678 = extract<47:40>(v4849)
  t679 = extract<39:32>(v4849)
  t680 = extract<31:24>(v4849)
  t681 = extract<23:16>(v4849)
  t682 = extract<15:8>(v4849)
  t683 = extract<63:56>(v4890)
  t684 = extract<55:48>(v4890)
  t685 = extract<47:40>(v4890)
  t686 = extract<39:32>(v4890)
  t687 = extract<31:24>(v4890)
  t688 = extract<23:16>(v4890)
  t689 = extract<15:8>(v4890)
  t690 = extract<63:56>(v5002)
  t691 = extract<55:48>(v5002)
  t692 = extract<47:40>(v5002)
  t693 = extract<39:32>(v5002)
  t694 = extract<31:24>(v5002)
  t695 = extract<23:16>(v5002)
  t696 = extract<15:8>(v5002)
  t697 = extract<63:56>(v5058)
  t698 = extract<55:48>(v5058)
  t699 = extract<47:40>(v5058)
  t700 = extract<39:32>(v5058)
  t701 = extract<31:24>(v5058)
  t702 = extract<23:16>(v5058)
  t703 = extract<15:8>(v5058)
  t704 = extract<63:56>(v5118)
  t705 = extract<55:48>(v5118)
  t706 = extract<47:40>(v5118)
  t707 = extract<39:32>(v5118)
  t708 = extract<31:24>(v5118)
  t709 = extract<23:16>(v5118)
  t710 = extract<15:8>(v5118)
  t711 = extract<63:56>(v5165)
  t712 = extract<55:48>(v5165)
  t713 = extract<47:40>(v5165)
  t714 = extract<39:32>(v5165)
  t715 = extract<31:24>(v5165)
  t716 = extract<23:16>(v5165)
  t717 = extract<15:8>(v5165)
  t718 = extract<63:56>(v5373)
  t719 = extract<55:48>(v5373)
  t720 = extract<47:40>(v5373)
  t721 = extract<39:32>(v5373)
  t722 = extract<31:24>(v5373)
  t723 = extract<23:16>(v5373)
  t724 = extract<15:8>(v5373)
  t725 = (v6245 - v6252)
  t726 = (extract<31:0>(v6303) & extract<31:0>(v6175))
  t727 = (v4060 & 0x1)
  t728 = (v6830 & extract<31:0>(v4127))
  t729 = (v6838 & 0x1)
  t730 = (v6854 & v6846)
  t731 = (extract<31:0>(v6865) & extract<31:0>(v4750))
  t732 = (v6867 & v6857)
  t733 = extract<63:56>(v6876)
  t734 = extract<55:48>(v6876)
  t735 = extract<47:40>(v6876)
  t736 = extract<39:32>(v6876)
  t737 = extract<31:24>(v6875)
  t738 = extract<23:16>(v6875)
  t739 = extract<15:8>(v6875)
  t740 = (v7202 - v7209)
  t741 = (((v7140 == 1) ? 0x1 : 0x0) & 0x1)
  t742 = zext<?>(v7223)
  t743 = (extract<31:0>(v7221) & v7224)
  t744 = extract<63:56>(v7228)
  t745 = extract<55:48>(v7228)
  t746 = extract<47:40>(v7228)
  t747 = extract<39:32>(v7228)
  t748 = extract<31:24>(v7227)
  t749 = extract<23:16>(v7227)
  t750 = extract<15:8>(v7227)
  t751 = extract<63:56>(v7299)
  t752 = extract<55:48>(v7299)
  t753 = extract<47:40>(v7299)
  t754 = extract<39:32>(v7299)
  t755 = extract<31:24>(v7299)
  t756 = extract<23:16>(v7299)
  t757 = extract<15:8>(v7299)
  t758 = extract<63:56>(v7357)
  t759 = extract<55:48>(v7357)
  t760 = extract<47:40>(v7357)
  t761 = extract<39:32>(v7357)
  t762 = extract<31:24>(v7357)
  t763 = extract<23:16>(v7357)
  t764 = extract<15:8>(v7357)
  t765 = (v7659 - v7666)
  t766 = extract<63:56>(v7850)
  t767 = extract<55:48>(v7850)
  t768 = extract<47:40>(v7850)
  t769 = extract<39:32>(v7850)
  t770 = extract<31:24>(v7850)
  t771 = extract<23:16>(v7850)
  t772 = extract<15:8>(v7850)
  t773 = extract<63:56>(v8045)
  t774 = extract<55:48>(v8045)
  t775 = extract<47:40>(v8045)
  t776 = extract<39:32>(v8045)
  t777 = extract<63:56>(v8188)
  t778 = extract<55:48>(v8188)
  t779 = extract<47:40>(v8188)
  t780 = extract<39:32>(v8188)
  t781 = extract<31:24>(v8188)
  t782 = extract<23:16>(v8188)
  t783 = extract<15:8>(v8188)
  t784 = extract<63:56>(v8212)
  t785 = extract<55:48>(v8212)
  t786 = extract<47:40>(v8212)
  t787 = extract<39:32>(v8212)
  t788 = extract<31:24>(v8212)
  t789 = extract<23:16>(v8212)
  t790 = extract<15:8>(v8212)
  t791 = extract<31:0>(v8235)
  t792 = (v8258 & 0x1ffffff)
  t793 = (v8245 & 0x1ffffff)
  t794 = extract<31:0>(v8288)
  t795 = (v8295 & 0x1ffffff)
  t796 = -(v8271)
  t797 = (v8317 & 0x1ffffff)
  t798 = -(extract<31:0>(v8360))
  t799 = (0x1ffffff & v8388)
  t800 = extract<31:0>(v8419)
  t801 = (v8397 - v8372)
  t802 = extract<63:56>(v8515)
  t803 = extract<55:48>(v8515)
  t804 = extract<47:40>(v8515)
  t805 = extract<39:32>(v8515)
  t806 = extract<31:24>(v8515)
  t807 = extract<23:16>(v8515)
  t808 = extract<15:8>(v8515)
  t809 = extract<63:56>(v8075)
  t810 = extract<55:48>(v8075)
  t811 = extract<47:40>(v8075)
  t812 = extract<39:32>(v8075)
  t813 = extract<31:24>(v8075)
  t814 = extract<23:16>(v8075)
  t815 = extract<15:8>(v8075)
  t816 = extract<63:56>(v8539)
  t817 = extract<55:48>(v8539)
  t818 = extract<47:40>(v8539)
  t819 = extract<39:32>(v8539)
  t820 = extract<31:24>(v8539)
  t821 = extract<23:16>(v8539)
  t822 = extract<15:8>(v8539)
  t823 = (v8320 + extract<31:0>(v8360))
  t824 = -(v8554)
  t825 = (v8563 & 0x1ffffff)
  t826 = (extract<31:0>(v8586) & extract<31:0>(v8360))
  t827 = (v8588 | extract<31:0>(v8552))
  t828 = (v8596 + v8435)
  t829 = (v8613 - v8604)
  t830 = extract<63:56>(v8678)
  t831 = extract<55:48>(v8678)
  t832 = extract<47:40>(v8678)
  t833 = extract<39:32>(v8678)
  t834 = extract<31:24>(v8678)
  t835 = extract<23:16>(v8678)
  t836 = extract<15:8>(v8678)
  t837 = extract<63:56>(v8842)
  t838 = extract<55:48>(v8842)
  t839 = extract<47:40>(v8842)
  t840 = extract<39:32>(v8842)
  t841 = extract<31:24>(v8842)
  t842 = extract<23:16>(v8842)
  t843 = extract<15:8>(v8842)
  t844 = extract<63:56>(v8877)
  t845 = extract<55:48>(v8877)
  t846 = extract<47:40>(v8877)
  t847 = extract<39:32>(v8877)
  t848 = extract<31:24>(v8877)
  t849 = extract<23:16>(v8877)
  t850 = extract<15:8>(v8877)
  t851 = extract<63:56>(v8912)
  t852 = extract<55:48>(v8912)
  t853 = extract<47:40>(v8912)
  t854 = extract<39:32>(v8912)
  t855 = extract<31:24>(v8912)
  t856 = extract<23:16>(v8912)
  t857 = extract<15:8>(v8912)
  t858 = extract<63:56>(v9034)
  t859 = extract<55:48>(v9034)
  t860 = extract<47:40>(v9034)
  t861 = extract<39:32>(v9034)
  t862 = extract<31:24>(v9034)
  t863 = extract<23:16>(v9034)
  t864 = extract<15:8>(v9034)
  t865 = extract<7:0>(v9288)
  t866 = (0x2 * extract<7:0>(v9288))
  t867 = (0x3 * extract<7:0>(v9288))
  t868 = (0x4 * extract<7:0>(v9288))
  t869 = (0x5 * extract<7:0>(v9288))
  t870 = (0x6 * extract<7:0>(v9288))
  t871 = (0x7 * extract<7:0>(v9288))
  t872 = (0x8 * extract<7:0>(v9288))
  t873 = (0x9 * extract<7:0>(v9288))
  t874 = (0xa * extract<7:0>(v9288))
  t875 = (0xb * extract<7:0>(v9288))
  t876 = (0xc * extract<7:0>(v9288))
  t877 = (0xd * extract<7:0>(v9288))
  t878 = (0xe * extract<7:0>(v9288))
  t879 = (0xf * extract<7:0>(v9288))
  t880 = (0x10 * extract<7:0>(v9288))
  t881 = (0x11 * extract<7:0>(v9288))
  t882 = (0x12 * extract<7:0>(v9288))
  t883 = (0x13 * extract<7:0>(v9288))
  t884 = (0x14 * extract<7:0>(v9288))
  t885 = (0x15 * extract<7:0>(v9288))
  t886 = (0x16 * extract<7:0>(v9288))
  t887 = (0x17 * extract<7:0>(v9288))
  t888 = (0x18 * extract<7:0>(v9288))
  t889 = (0x19 * extract<7:0>(v9288))
  t890 = (0x1a * extract<7:0>(v9288))
  t891 = (0x1b * extract<7:0>(v9288))
  t892 = (0x1c * extract<7:0>(v9288))
  t893 = (0x1d * extract<7:0>(v9288))
  t894 = (0x1e * extract<7:0>(v9288))
  t895 = (0x1f * extract<7:0>(v9288))
  t896 = (0x20 * extract<7:0>(v9288))
  t897 = (0x21 * extract<7:0>(v9288))
  t898 = (0x22 * extract<7:0>(v9288))
  t899 = (0x23 * extract<7:0>(v9288))
  t900 = (0x24 * extract<7:0>(v9288))
  t901 = (0x25 * extract<7:0>(v9288))
  t902 = (0x26 * extract<7:0>(v9288))
  t903 = (0x27 * extract<7:0>(v9288))
  t904 = (0x28 * extract<7:0>(v9288))
  t905 = (0x29 * extract<7:0>(v9288))
  t906 = (0x2a * extract<7:0>(v9288))
  t907 = (0x2b * extract<7:0>(v9288))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424dc05f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14138f2cd: mov rbp, rsp
    rbp = v2783;

    // 0x14138f2d7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14138f2e2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14138f2eb: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14138f2f7: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14138f303: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x14138f30b: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x14138f31e: mov rax, rcx
    rax = v2872;

    // 0x14138f321: mov r9, rcx
    r9 = v2872;

    // 0x14138f324: sub rax, r10
    rax = t1;

    // 0x14138f372: or rcx, rdi
    rcx = v2903;

    // 0x14138f375: imul rax, rcx
    rax = v2878;

    // 0x14138f379: mov r11, rcx
    r11 = v2971;

    // 0x14138f380: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14138f38c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14138f398: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14138f3a7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14138f3b6: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14138f3c5: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14138f3d4: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14138f3e0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14138f3ef: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x14138f410: mov rcx, rdi
    rcx = v3112;

    // 0x14138f413: mov r8, rdi
    r8 = v3112;

    // 0x14138f430: or rdx, rcx
    rdx = v3127;

    // 0x14138f435: mov rcx, r8
    rcx = v3136;

    // 0x14138f456: or rdx, rax
    rdx = v3240;

    // 0x14138f459: mov r8, r9
    r8 = v2876;

    // 0x14138f467: imul r8, r11
    r8 = v3256;

    // 0x14138f46b: lea edi, [r10 + 8]
    rdi = t2;

    // 0x14138f46f: and edi, esi
    rdi = t3;

    // 0x14138f471: mov r14, r10
    r14 = v2857;

    // 0x14138f474: shr r10, 0x19
    r10 = t4;

    // 0x14138f47d: setb al
    rax = t5;

    // 0x14138f480: lea r9d, [rax + r10]
    r9 = t6;

    // 0x14138f484: mov rcx, r9
    rcx = v3328;

    // 0x14138f487: shl rcx, 0x19
    rcx = t7;

    // 0x14138f48b: or rdi, rcx
    rdi = t8;

    // 0x14138f48e: mov rcx, r14
    rcx = v3301;

    // 0x14138f491: shr rcx, 0x32
    rcx = t9;

    // 0x14138f49f: sete r11b
    r11 = t10;

    // 0x14138f4a3: and r11d, eax
    r11 = t11;

    // 0x14138f4a6: add r11d, ecx
    r11 = t12;

    // 0x14138f4a9: shl r11, 0x32
    r11 = t13;

    // 0x14138f4ad: and rdi, r13
    rdi = t14;

    // 0x14138f4b7: sub rdi, rax
    rdi = t15;

    // 0x14138f4ba: add rdi, r11
    rdi = t16;

    // 0x14138f4c1: mov r9, r14
    r9 = v3301;

    // 0x14138f4c8: neg r14d
    r14 = t17;

    // 0x14138f4cb: and r14d, esi
    r14 = t18;

    // 0x14138f4d1: sub edx, r9d
    rdx = t19;

    // 0x14138f4d4: and edx, esi
    rdx = t20;

    // 0x14138f4d6: mov r11, r8
    r11 = v3420;

    // 0x14138f4e2: seta bl
    rbx = t21;

    // 0x14138f4eb: setne r9b
    r9 = t22;

    // 0x14138f4ef: add r10d, r9d
    r10 = t23;

    // 0x14138f4f2: lea r14d, [rbx + r11]
    r14 = t24;

    // 0x14138f4f6: sub r11d, r10d
    r11 = t25;

    // 0x14138f4f9: add r11d, ebx
    r11 = t26;

    // 0x14138f4fc: mov r15d, r11d
    r15 = t26;

    // 0x14138f4ff: shl r11, 0x19
    r11 = t27;

    // 0x14138f503: or rdx, r11
    rdx = t28;

    // 0x14138f506: mov r11d, r10d
    r11 = t23;

    // 0x14138f509: neg r11d
    r11 = t29;

    // 0x14138f50c: and r11d, esi
    r11 = t30;

    // 0x14138f50f: and r15d, esi
    r15 = t31;

    // 0x14138f527: sete r12b
    r12 = t32;

    // 0x14138f52b: and r12d, ebx
    r12 = t33;

    // 0x14138f534: seta r14b
    r14 = t34;

    // 0x14138f538: or r14d, r12d
    r14 = t35;

    // 0x14138f543: setne r15b
    r15 = t36;

    // 0x14138f547: sete bl
    rbx = t37;

    // 0x14138f54a: and ebx, r9d
    rbx = t38;

    // 0x14138f54d: or ebx, r15d
    rbx = t39;

    // 0x14138f550: add ebx, ecx
    rbx = t40;

    // 0x14138f552: sub r8d, ebx
    r8 = t41;

    // 0x14138f555: add r8d, r14d
    r8 = t42;

    // 0x14138f558: shl r8, 0x32
    r8 = t43;

    // 0x14138f55c: and rdx, r13
    rdx = t44;

    // 0x14138f55f: or rdx, r8
    rdx = t45;

    // 0x14138f56c: mov r11, rdx
    r11 = v3735;

    // 0x14138f56f: xor r11, r8
    r11 = t46;

    // 0x14138f572: imul r11, r8
    r11 = t47;

    // 0x14138f576: mov rcx, r11
    rcx = v3753;

    // 0x14138f579: shr rcx, 0x3c
    rcx = t48;

    // 0x14138f57d: mov r9, r11
    r9 = v3753;

    // 0x14138f580: shr r9, 0x20
    r9 = t49;

    // 0x14138f584: shr r9, cl
    r9 = t50;

    // 0x14138f591: mov r15, rdx
    r15 = v3735;

    // 0x14138f594: mov r12, rdx
    r12 = v3735;

    // 0x14138f597: xor r15, r14
    r15 = t51;

    // 0x14138f59a: imul r15, r14
    r15 = t52;

    // 0x14138f59e: mov rcx, r15
    rcx = v3795;

    // 0x14138f5a1: shr rcx, 0x3c
    rcx = t53;

    // 0x14138f5a5: mov rdx, r15
    rdx = v3795;

    // 0x14138f5a8: shr rdx, 0x20
    rdx = t54;

    // 0x14138f5ac: shr rdx, cl
    rdx = t55;

    // 0x14138f5af: xor r9, r11
    r9 = t56;

    // 0x14138f5b2: imul r9, r8
    r9 = t57;

    // 0x14138f5b6: xor rdx, r15
    rdx = t58;

    // 0x14138f5b9: imul rdx, r14
    rdx = t59;

    // 0x14138f5bd: xor r9, rdx
    r9 = t60;

    // 0x14138f5c0: mov r15, rdx
    r15 = v3842;

    // 0x14138f5d5: setne dl
    rdx = t61;

    // 0x14138f5df: sete r8b
    r8 = t62;

    // 0x14138f5ed: mov r11, r12
    r11 = v3786;

    // 0x14138f5f0: mov r13, r12
    r13 = v3786;

    // 0x14138f5fa: xor r11, r9
    r11 = t63;

    // 0x14138f5fd: imul r11, r9
    r11 = t64;

    // 0x14138f601: mov rcx, r11
    rcx = v3918;

    // 0x14138f604: shr rcx, 0x3c
    rcx = t65;

    // 0x14138f608: mov r14, r11
    r14 = v3918;

    // 0x14138f60b: shr r14, 0x20
    r14 = t66;

    // 0x14138f60f: shr r14, cl
    r14 = t67;

    // 0x14138f612: xor r14, r11
    r14 = t68;

    // 0x14138f615: imul r14, r9
    r14 = t69;

    // 0x14138f619: xor r14, r15
    r14 = t70;

    // 0x14138f61c: mov r12, r15
    r12 = v3853;

    // 0x14138f635: setne dl
    rdx = t71;

    // 0x14138f63f: sete r11b
    r11 = t72;

    // 0x14138f643: mov r15d, r11d
    r15 = t73;

    // 0x14138f650: mov r11, r13
    r11 = v3898;

    // 0x14138f653: xor r11, r9
    r11 = t74;

    // 0x14138f656: imul r11, r9
    r11 = t75;

    // 0x14138f65a: mov rcx, r11
    rcx = v4031;

    // 0x14138f65d: shr rcx, 0x3c
    rcx = t76;

    // 0x14138f661: mov r14, r11
    r14 = v4031;

    // 0x14138f664: shr r14, 0x20
    r14 = t77;

    // 0x14138f668: shr r14, cl
    r14 = t78;

    // 0x14138f66b: and r15d, r8d
    r15 = t79;

    // 0x14138f675: xor r14, r11
    r14 = t80;

    // 0x14138f678: imul r14, r9
    r14 = t81;

    // 0x14138f67c: xor r14, r12
    r14 = t82;

    // 0x14138f68f: setne r8b
    r8 = t83;

    // 0x14138f693: mov r13, r8
    r13 = v4110;

    // 0x14138f6a3: sete r8b
    r8 = t84;

    // 0x14138f6ab: mov ecx, r15d
    rcx = t79;

    // 0x14138f6ae: and ecx, r8d
    rcx = t85;

    // 0x14138f6b1: imul rdi, rcx
    rdi = t86;

    // 0x14138f6bc: mov r8, r11
    r8 = v4150;

    // 0x14138f6bf: mov r12, rax
    r12 = v3402;

    // 0x14138f6c5: mov r9, r8
    r9 = v4156;

    // 0x14138f6c8: sub r9, rdi
    r9 = t87;

    // 0x14138f6cb: add rdi, rax
    rdi = t88;

    // 0x14138f6ce: mov r14, qword ptr [rbp - 0x48]
    r14 = v2971;

    // 0x14138f6d2: imul r9, r14
    r9 = v4166;

    // 0x14138f6da: mov rdi, r9
    rdi = v4188;

    // 0x14138f6e4: imul rdi, rcx
    rdi = t89;

    // 0x14138f6e8: sub r8, rdi
    r8 = t90;

    // 0x14138f6eb: add rdi, rax
    rdi = t91;

    // 0x14138f6ee: imul r8, r14
    r8 = v4215;

    // 0x14138f6f9: sub r15d, dword ptr [rbp - 0x28]
    r15 = t92;

    // 0x14138f6fd: sub rax, r9
    rax = v3402;

    // 0x14138f704: or r13, qword ptr [rbp - 0xb8]
    r13 = t93;

    // 0x14138f70b: or r13, rdx
    r13 = t94;

    // 0x14138f717: and r15d, eax
    r15 = t95;

    // 0x14138f71a: mov r8, rcx
    r8 = v4235;

    // 0x14138f72c: seta sil
    rsi = t96;

    // 0x14138f730: mov edi, esi
    rdi = t97;

    // 0x14138f732: sub edi, r10d
    rdi = t98;

    // 0x14138f735: add r8d, edi
    r8 = t98;

    // 0x14138f738: mov r10d, r8d
    r10 = t98;

    // 0x14138f73b: shl r8, 0x19
    r8 = t99;

    // 0x14138f73f: or r15, r8
    r15 = t100;

    // 0x14138f742: and r10d, eax
    r10 = t101;

    // 0x14138f74f: seta r8b
    r8 = t102;

    // 0x14138f75c: sete r9b
    r9 = t103;

    // 0x14138f760: and r9d, esi
    r9 = t104;

    // 0x14138f763: or r9d, r8d
    r9 = t105;

    // 0x14138f766: sub ecx, ebx
    rcx = t106;

    // 0x14138f768: add ecx, r9d
    rcx = t107;

    // 0x14138f76b: shl rcx, 0x32
    rcx = t108;

    // 0x14138f779: and r15, rdx
    r15 = t109;

    // 0x14138f77c: or r15, rcx
    r15 = t110;

    // 0x14138f789: mov r8, r15
    r8 = v4469;

    // 0x14138f78c: xor r8, rdi
    r8 = t111;

    // 0x14138f78f: imul r8, rdi
    r8 = t112;

    // 0x14138f793: mov rcx, r8
    rcx = v4487;

    // 0x14138f796: shr rcx, 0x3c
    rcx = t113;

    // 0x14138f79a: mov rsi, r8
    rsi = v4487;

    // 0x14138f79d: shr rsi, 0x20
    rsi = t114;

    // 0x14138f7a1: shr rsi, cl
    rsi = t115;

    // 0x14138f7a4: xor rsi, r8
    rsi = t116;

    // 0x14138f7a7: imul rsi, rdi
    rsi = t117;

    // 0x14138f7b5: mov r8, r15
    r8 = v4469;

    // 0x14138f7b8: xor r8, rdi
    r8 = t118;

    // 0x14138f7bb: imul r8, rdi
    r8 = t119;

    // 0x14138f7bf: mov rcx, r8
    rcx = v4538;

    // 0x14138f7c2: shr rcx, 0x3c
    rcx = t120;

    // 0x14138f7c6: mov rdx, r8
    rdx = v4538;

    // 0x14138f7c9: shr rdx, 0x20
    rdx = t121;

    // 0x14138f7cd: shr rdx, cl
    rdx = t122;

    // 0x14138f7d0: xor rdx, r8
    rdx = t123;

    // 0x14138f7d3: imul rdx, rdi
    rdx = t124;

    // 0x14138f7d7: xor rsi, rdx
    rsi = t125;

    // 0x14138f7da: mov r9, rdx
    r9 = v4574;

    // 0x14138f7ee: sete dil
    rdi = t126;

    // 0x14138f7f6: setne dl
    rdx = t127;

    // 0x14138f80a: mov rdi, r15
    rdi = v4469;

    // 0x14138f814: xor rdi, rsi
    rdi = t128;

    // 0x14138f817: imul rdi, rsi
    rdi = t129;

    // 0x14138f81b: mov rcx, rdi
    rcx = v4659;

    // 0x14138f81e: shr rcx, 0x3c
    rcx = t130;

    // 0x14138f822: mov r8, rdi
    r8 = v4659;

    // 0x14138f825: shr r8, 0x20
    r8 = t131;

    // 0x14138f829: shr r8, cl
    r8 = t132;

    // 0x14138f82c: xor r8, rdi
    r8 = t133;

    // 0x14138f82f: imul r8, rsi
    r8 = t134;

    // 0x14138f833: or r13, rdx
    r13 = t135;

    // 0x14138f836: xor r8, r9
    r8 = t136;

    // 0x14138f839: mov r10, r9
    r10 = v4585;

    // 0x14138f854: sete dl
    rdx = t137;

    // 0x14138f85d: setne sil
    rsi = t138;

    // 0x14138f86b: mov r8, r15
    r8 = v4469;

    // 0x14138f86e: xor r8, rdi
    r8 = t139;

    // 0x14138f871: imul r8, rdi
    r8 = t140;

    // 0x14138f875: mov rcx, r8
    rcx = v4772;

    // 0x14138f878: shr rcx, 0x3c
    rcx = t141;

    // 0x14138f87c: mov r9, r8
    r9 = v4772;

    // 0x14138f87f: shr r9, 0x20
    r9 = t142;

    // 0x14138f883: shr r9, cl
    r9 = t143;

    // 0x14138f886: xor r9, r8
    r9 = t144;

    // 0x14138f889: imul r9, rdi
    r9 = t145;

    // 0x14138f88d: xor r9, r10
    r9 = t146;

    // 0x14138f89f: sete dl
    rdx = t147;

    // 0x14138f8ad: setne cl
    rcx = t148;

    // 0x14138f8b0: or rcx, rsi
    rcx = t149;

    // 0x14138f8ba: or r13, rcx
    r13 = t150;

    // 0x14138f8bd: mov rcx, r12
    rcx = v4154;

    // 0x14138f8c0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3247;

    // 0x14138f8c7: imul rcx, r13
    rcx = t151;

    // 0x14138f8cb: add rdx, rcx
    rdx = t152;

    // 0x14138f8d2: mov r9, qword ptr [rbp - 0x20]
    r9 = v3256;

    // 0x14138f8d6: sub r9, rcx
    r9 = t153;

    // 0x14138f8e3: mov r10, qword ptr [rbp - 0x40]
    r10 = v2859;

    // 0x14138f8ea: mov r15, qword ptr [rbp - 0x80]
    r15 = v3008;

    // 0x14138f902: imul rsi, r13
    rsi = t154;

    // 0x14138f906: mov rdi, r11
    rdi = v4150;

    // 0x14138f90f: sub rcx, rsi
    rcx = t155;

    // 0x14138f915: add rbx, rsi
    rbx = t156;

    // 0x14138f918: imul rcx, r14
    rcx = v4974;

    // 0x14138f91c: add rbx, rcx
    rbx = t157;

    // 0x14138f943: mov rax, qword ptr [rbp - 8]
    rax = v4248;

    // 0x14138f947: imul rax, r13
    rax = t158;

    // 0x14138f95c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2995;

    // 0x14138f967: mov rsi, r11
    rsi = v4150;

    // 0x14138f96a: mov r11, qword ptr [rbp - 0x30]
    r11 = v4188;

    // 0x14138f96e: sub rsi, r11
    rsi = v5094;

    // 0x14138f971: sub rsi, rax
    rsi = t159;

    // 0x14138f974: imul rsi, r14
    rsi = v5106;

    // 0x14138f978: imul r9, r14
    r9 = v4911;

    // 0x14138f980: imul r12, r13
    r12 = t160;

    // 0x14138f984: sub rcx, r12
    rcx = t161;

    // 0x14138f987: imul rcx, r14
    rcx = v5137;

    // 0x14138f98e: add rdx, r12
    rdx = t162;

    // 0x14138f991: add rdx, rcx
    rdx = t163;

    // 0x14138f9b5: imul rcx, r13
    rcx = t164;

    // 0x14138f9c9: add rax, rcx
    rax = t165;

    // 0x14138f9dc: imul rax, qword ptr [rbp - 0x38]
    rax = v5234;

    // 0x14138f9e1: sub rcx, rax
    rcx = t166;

    // 0x14138f9ee: add r13, rcx
    r13 = t167;

    // 0x14138f9f1: imul r13, qword ptr [rbp - 0x10]
    r13 = v5273;

    // 0x14138f9f6: add r13, rax
    r13 = t168;

    // 0x14138f9f9: mov rbx, qword ptr [rbp - 8]
    rbx = v5058;

    // 0x14138f9fd: add rbx, r11
    rbx = v5293;

    // 0x14138fa0f: mov r9, r10
    r9 = v4921;

    // 0x14138fa15: mov r10, rcx
    r10 = v5322;

    // 0x14138fa1c: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3034;

    // 0x14138fa23: mov rcx, r8
    rcx = v5337;

    // 0x14138fa34: mov rax, rcx
    rax = v5341;

    // 0x14138fa3a: mov rdi, rax
    rdi = v5352;

    // 0x14138fa45: lea rax, [r13 - 0xe0]
    rax = t169;

    // 0x14138fa4d: add rax, rbp
    rax = t170;

    // 0x14138fa54: neg r13
    r13 = t171;

    // 0x14138fa82: mov r9, rdx
    r9 = v5425;

    // 0x14138fa85: mov r14, rax
    r14 = v5424;

    // 0x14138fa88: add r14, rdi
    r14 = v5357;

    // 0x14138fa8e: mov rax, qword ptr [rbp - 0xc8]
    rax = v3112;

    // 0x14138fac2: mov r12, r14
    r12 = v5433;

    // 0x14138fac9: mov rdi, r14
    rdi = v5433;

    // 0x14138fb0d: mov rax, r14
    rax = v5433;

    // 0x14138fb88: mov rax, rcx
    rax = v5838;

    // 0x14138fba8: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5876;

    // 0x14138fbba: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3060;

    // 0x14138fbc1: mov rdi, rbx
    rdi = v5908;

    // 0x14138fbc4: xor rdi, rsi
    rdi = t172;

    // 0x14138fbc7: imul rdi, rsi
    rdi = t173;

    // 0x14138fbcb: mov rcx, rdi
    rcx = v5919;

    // 0x14138fbce: shr rcx, 0x3c
    rcx = t174;

    // 0x14138fbd2: mov rdx, rdi
    rdx = v5919;

    // 0x14138fbd5: shr rdx, 0x20
    rdx = t175;

    // 0x14138fbd9: shr rdx, cl
    rdx = t176;

    // 0x14138fbe6: mov r9, rbx
    r9 = v5908;

    // 0x14138fbe9: xor r9, r8
    r9 = t177;

    // 0x14138fbec: imul r9, r8
    r9 = t178;

    // 0x14138fbf0: mov rcx, r9
    rcx = v5959;

    // 0x14138fbf3: shr rcx, 0x3c
    rcx = t179;

    // 0x14138fbf7: mov r10, r9
    r10 = v5959;

    // 0x14138fbfa: shr r10, 0x20
    r10 = t180;

    // 0x14138fbfe: shr r10, cl
    r10 = t181;

    // 0x14138fc01: xor rdx, rdi
    rdx = t182;

    // 0x14138fc04: imul rdx, rsi
    rdx = t183;

    // 0x14138fc08: xor r10, r9
    r10 = t184;

    // 0x14138fc0b: imul r10, r8
    r10 = t185;

    // 0x14138fc0f: xor r10, rdx
    r10 = t186;

    // 0x14138fc1c: add rsi, r10
    rsi = t187;

    // 0x14138fc29: mov r8, rbx
    r8 = v5908;

    // 0x14138fc2c: xor r8, rdi
    r8 = t188;

    // 0x14138fc2f: imul r8, rdi
    r8 = t189;

    // 0x14138fc33: mov rcx, r8
    rcx = v6038;

    // 0x14138fc36: shr rcx, 0x3c
    rcx = t190;

    // 0x14138fc3a: mov r9, r8
    r9 = v6038;

    // 0x14138fc3d: shr r9, 0x20
    r9 = t191;

    // 0x14138fc41: shr r9, cl
    r9 = t192;

    // 0x14138fc44: xor r9, r8
    r9 = t193;

    // 0x14138fc47: imul r9, rdi
    r9 = t194;

    // 0x14138fc4b: xor r9, rdx
    r9 = t195;

    // 0x14138fc58: xor r8, r9
    r8 = t196;

    // 0x14138fc65: mov r9, rbx
    r9 = v5908;

    // 0x14138fc68: xor r9, rdi
    r9 = t197;

    // 0x14138fc6b: imul r9, rdi
    r9 = t198;

    // 0x14138fc6f: mov rcx, r9
    rcx = v6105;

    // 0x14138fc72: shr rcx, 0x3c
    rcx = t199;

    // 0x14138fc76: mov r10, r9
    r10 = v6105;

    // 0x14138fc79: shr r10, 0x20
    r10 = t200;

    // 0x14138fc7d: shr r10, cl
    r10 = t201;

    // 0x14138fc80: xor r10, r9
    r10 = t202;

    // 0x14138fc83: imul r10, rdi
    r10 = t203;

    // 0x14138fc87: xor r10, rdx
    r10 = t204;

    // 0x14138fc94: xor rcx, r10
    rcx = t205;

    // 0x14138fc99: or rcx, r8
    rcx = t206;

    // 0x14138fc9c: sete dil
    rdi = t207;

    // 0x14138fcaa: mov r9, rbx
    r9 = v5908;

    // 0x14138fcad: xor r9, r8
    r9 = t208;

    // 0x14138fcb0: imul r9, r8
    r9 = t209;

    // 0x14138fcb4: mov rcx, r9
    rcx = v6188;

    // 0x14138fcb7: shr rcx, 0x3c
    rcx = t210;

    // 0x14138fcbb: mov r10, r9
    r10 = v6188;

    // 0x14138fcbe: shr r10, 0x20
    r10 = t211;

    // 0x14138fcc2: shr r10, cl
    r10 = t212;

    // 0x14138fcc5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4890;

    // 0x14138fcc9: mov r15, qword ptr [rbp - 0x30]
    r15 = v4188;

    // 0x14138fccd: mov r11, qword ptr [rbp - 0x20]
    r11 = v5118;

    // 0x14138fcd5: xor r10, r9
    r10 = t213;

    // 0x14138fcd8: imul r10, r8
    r10 = t214;

    // 0x14138fcdc: xor r10, rdx
    r10 = t215;

    // 0x14138fcf8: mov r8, qword ptr [rbp - 0x60]
    r8 = v5002;

    // 0x14138fcfc: mov rcx, qword ptr [rcx + r8]
    rcx = v6219;

    // 0x14138fd11: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5165;

    // 0x14138fd18: mov rcx, qword ptr [rcx + r8]
    rcx = v6219;

    // 0x14138fd20: sete dl
    rdx = t216;

    // 0x14138fd23: and edx, edi
    rdx = t217;

    // 0x14138fd25: imul rdx, rsi
    rdx = t218;

    // 0x14138fd29: mov r12, qword ptr [rbp - 0x40]
    r12 = v2859;

    // 0x14138fd30: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2933;

    // 0x14138fd44: sub r10, rdx
    r10 = t219;

    // 0x14138fd47: imul r10, rcx
    r10 = v6343;

    // 0x14138fd4b: add r10, rdx
    r10 = t220;

    // 0x14138fd58: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3786;

    // 0x14138fd5f: xor rdi, rsi
    rdi = t221;

    // 0x14138fd62: imul rdi, rsi
    rdi = t222;

    // 0x14138fd66: mov rcx, rdi
    rcx = v6374;

    // 0x14138fd69: shr rcx, 0x3c
    rcx = t223;

    // 0x14138fd6d: mov rdx, rdi
    rdx = v6374;

    // 0x14138fd70: shr rdx, 0x20
    rdx = t224;

    // 0x14138fd74: shr rdx, cl
    rdx = t225;

    // 0x14138fd77: xor rdx, rdi
    rdx = t226;

    // 0x14138fd84: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4469;

    // 0x14138fd8b: xor r9, rdi
    r9 = t227;

    // 0x14138fd8e: imul r9, rdi
    r9 = t228;

    // 0x14138fd92: mov rcx, r9
    rcx = v6421;

    // 0x14138fd95: shr rcx, 0x3c
    rcx = t229;

    // 0x14138fd99: mov r8, r9
    r8 = v6421;

    // 0x14138fd9c: shr r8, 0x20
    r8 = t230;

    // 0x14138fda0: shr r8, cl
    r8 = t231;

    // 0x14138fda3: imul rdx, rsi
    rdx = t232;

    // 0x14138fda7: xor rdx, qword ptr [rbp - 0x50]
    rdx = t233;

    // 0x14138fdab: xor r8, r9
    r8 = t234;

    // 0x14138fdae: imul r8, rdi
    r8 = t235;

    // 0x14138fdb2: xor r8, qword ptr [rbp - 0xf8]
    r8 = t236;

    // 0x14138fdb9: sub rdx, r10
    rdx = t237;

    // 0x14138fdc6: add r11, rdx
    r11 = t238;

    // 0x14138fdcc: add r11, r8
    r11 = t239;

    // 0x14138fdd9: mov rdx, r15
    rdx = v6219;

    // 0x14138fddc: xor rdx, rsi
    rdx = v6509;

    // 0x14138fde3: mov rcx, rdx
    rcx = v6520;

    // 0x14138fdea: mov rdi, rdx
    rdi = v6520;

    // 0x14138fe01: mov r9, r15
    r9 = v6219;

    // 0x14138fe04: xor r9, r8
    r9 = v6556;

    // 0x14138fe0b: mov rcx, r9
    rcx = v6567;

    // 0x14138fe12: mov rdx, r9
    rdx = v6567;

    // 0x14138fe4a: mov r9, r15
    r9 = v6219;

    // 0x14138fe4d: xor r9, r8
    r9 = v6647;

    // 0x14138fe54: mov rcx, r9
    rcx = v6658;

    // 0x14138fe5b: mov rdi, r9
    rdi = v6658;

    // 0x14138fe65: mov rcx, qword ptr [rbp - 8]
    rcx = v5373;

    // 0x14138fe82: mov r9, r15
    r9 = v6219;

    // 0x14138fe85: xor r9, rax
    r9 = v6718;

    // 0x14138fe8c: mov rcx, r9
    rcx = v6729;

    // 0x14138fe93: mov r8, r9
    r8 = v6729;

    // 0x14138fed0: mov ecx, dword ptr [rbp - 0x9c]
    rcx = t79;

    // 0x14138fed6: and ecx, ebx
    rcx = t240;

    // 0x14138fed8: and ecx, dword ptr [rbp - 0x58]
    rcx = t241;

    // 0x14138fedb: and ecx, eax
    rcx = t242;

    // 0x14138fedd: mov edx, dword ptr [rbp - 0x94]
    rdx = t243;

    // 0x14138fee3: and edx, ecx
    rdx = t244;

    // 0x14138fee5: mov rax, qword ptr [rbp - 0x28]
    rax = v4611;

    // 0x14138fee9: and eax, dword ptr [rbp - 0x98]
    rax = t245;

    // 0x14138feef: and eax, edx
    rax = t246;

    // 0x14138fef1: mov r15, rax
    r15 = v6876;

    // 0x14138ff02: mov r14, qword ptr [rbp - 0x70]
    r14 = v3073;

    // 0x14138ff06: mov rdi, r14
    rdi = v6898;

    // 0x14138ff09: xor rdi, rdx
    rdi = t247;

    // 0x14138ff0c: imul rdi, rdx
    rdi = t248;

    // 0x14138ff10: mov rcx, rdi
    rcx = v6909;

    // 0x14138ff13: shr rcx, 0x3c
    rcx = t249;

    // 0x14138ff17: mov rsi, rdi
    rsi = v6909;

    // 0x14138ff1a: shr rsi, 0x20
    rsi = t250;

    // 0x14138ff1e: shr rsi, cl
    rsi = t251;

    // 0x14138ff2b: mov r9, r14
    r9 = v6898;

    // 0x14138ff2e: xor r9, r8
    r9 = t252;

    // 0x14138ff31: imul r9, r8
    r9 = t253;

    // 0x14138ff35: mov rcx, r9
    rcx = v6949;

    // 0x14138ff38: shr rcx, 0x3c
    rcx = t254;

    // 0x14138ff3c: mov rax, r9
    rax = v6949;

    // 0x14138ff3f: shr rax, 0x20
    rax = t255;

    // 0x14138ff43: shr rax, cl
    rax = t256;

    // 0x14138ff46: xor rsi, rdi
    rsi = t257;

    // 0x14138ff49: imul rsi, rdx
    rsi = t258;

    // 0x14138ff4d: xor rax, r9
    rax = t259;

    // 0x14138ff50: imul rax, r8
    rax = t260;

    // 0x14138ff54: xor rsi, rax
    rsi = t261;

    // 0x14138ff61: xor rdx, rsi
    rdx = t262;

    // 0x14138ff6e: mov rdi, r14
    rdi = v6898;

    // 0x14138ff71: xor rdi, rsi
    rdi = t263;

    // 0x14138ff74: imul rdi, rsi
    rdi = t264;

    // 0x14138ff78: mov rcx, rdi
    rcx = v7027;

    // 0x14138ff7b: shr rcx, 0x3c
    rcx = t265;

    // 0x14138ff7f: mov r8, rdi
    r8 = v7027;

    // 0x14138ff82: shr r8, 0x20
    r8 = t266;

    // 0x14138ff86: shr r8, cl
    r8 = t267;

    // 0x14138ff89: xor r8, rdi
    r8 = t268;

    // 0x14138ff8c: imul r8, rsi
    r8 = t269;

    // 0x14138ff90: xor r8, rax
    r8 = t270;

    // 0x14138ff9d: xor rcx, r8
    rcx = t271;

    // 0x14138ffa0: imul r11, r15
    r11 = t272;

    // 0x14138ffa7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2903;

    // 0x14138ffae: lea r8, [r10 + r11]
    r8 = t273;

    // 0x14138ffbc: sub r13, r8
    r13 = t274;

    // 0x14138ffbf: neg r8
    r8 = t275;

    // 0x14138ffca: imul r13, rsi
    r13 = v7102;

    // 0x14138ffce: or rcx, rdx
    rcx = t276;

    // 0x14138ffd1: sete dl
    rdx = t277;

    // 0x14138ffd4: and dl, dil
    rdx = t278;

    // 0x14138ffe1: mov rdi, r14
    rdi = v6898;

    // 0x14138ffe4: xor rdi, rsi
    rdi = t279;

    // 0x14138ffe7: imul rdi, rsi
    rdi = t280;

    // 0x14138ffeb: mov rcx, rdi
    rcx = v7162;

    // 0x14138ffee: shr rcx, 0x3c
    rcx = t281;

    // 0x14138fff2: mov r9, rdi
    r9 = v7162;

    // 0x14138fff5: shr r9, 0x20
    r9 = t282;

    // 0x14138fff9: shr r9, cl
    r9 = t283;

    // 0x14138fffc: xor r9, rdi
    r9 = t284;

    // 0x14138ffff: imul r9, rsi
    r9 = t285;

    // 0x141390003: xor r9, rax
    r9 = t286;

    // 0x141390018: sete sil
    rsi = t287;

    // 0x14139001c: movzx ecx, dl
    rcx = t288;

    // 0x14139001f: and esi, ecx
    rsi = t289;

    // 0x141390021: mov rbx, rsi
    rbx = v7228;

    // 0x141390032: mov rsi, r14
    rsi = v6898;

    // 0x141390035: xor rsi, rdx
    rsi = t290;

    // 0x141390038: imul rsi, rdx
    rsi = t291;

    // 0x14139003c: mov rcx, rsi
    rcx = v7259;

    // 0x14139003f: shr rcx, 0x3c
    rcx = t292;

    // 0x141390043: mov rdi, rsi
    rdi = v7259;

    // 0x141390046: shr rdi, 0x20
    rdi = t293;

    // 0x14139004a: shr rdi, cl
    rdi = t294;

    // 0x14139004d: xor rdi, rsi
    rdi = t295;

    // 0x141390050: imul rdi, rdx
    rdi = t296;

    // 0x141390054: xor rdi, rax
    rdi = t297;

    // 0x14139005b: mov rax, rdi
    rax = v7299;

    // 0x14139005e: sub rax, r10
    rax = t298;

    // 0x141390061: sub rax, r11
    rax = t299;

    // 0x141390064: sub rax, r13
    rax = t300;

    // 0x141390071: add r9, rax
    r9 = t301;

    // 0x141390074: imul r9, rbx
    r9 = t302;

    // 0x141390078: lea rax, [r9 + r13]
    rax = t303;

    // 0x141390080: sub r8, rax
    r8 = t304;

    // 0x14139008d: mov rax, qword ptr [rbp - 0xc0]
    rax = v3086;

    // 0x141390094: mov r14, rax
    r14 = v7380;

    // 0x141390097: xor r14, rdx
    r14 = t305;

    // 0x14139009a: imul r14, rdx
    r14 = t306;

    // 0x14139009e: mov rcx, r14
    rcx = v7391;

    // 0x1413900a1: shr rcx, 0x3c
    rcx = t307;

    // 0x1413900a5: mov rsi, r14
    rsi = v7391;

    // 0x1413900a8: shr rsi, 0x20
    rsi = t308;

    // 0x1413900ac: shr rsi, cl
    rsi = t309;

    // 0x1413900b9: add rdi, r8
    rdi = t310;

    // 0x1413900bc: xor rsi, r14
    rsi = t311;

    // 0x1413900bf: imul rsi, rdx
    rsi = t312;

    // 0x1413900cd: mov r14, rax
    r14 = v7380;

    // 0x1413900d0: xor r14, r8
    r14 = t313;

    // 0x1413900d3: imul r14, r8
    r14 = t314;

    // 0x1413900d7: mov rcx, r14
    rcx = v7452;

    // 0x1413900da: shr rcx, 0x3c
    rcx = t315;

    // 0x1413900de: mov rdx, r14
    rdx = v7452;

    // 0x1413900e1: shr rdx, 0x20
    rdx = t316;

    // 0x1413900e5: shr rdx, cl
    rdx = t317;

    // 0x1413900e8: xor rdx, r14
    rdx = t318;

    // 0x1413900eb: imul rdx, r8
    rdx = t319;

    // 0x1413900ef: xor rdx, rsi
    rdx = t320;

    // 0x1413900fc: mov r14, rax
    r14 = v7380;

    // 0x1413900ff: xor r14, r8
    r14 = t321;

    // 0x141390102: imul r14, r8
    r14 = t322;

    // 0x141390106: mov rcx, r14
    rcx = v7510;

    // 0x141390109: shr rcx, 0x3c
    rcx = t323;

    // 0x14139010d: mov r15, r14
    r15 = v7510;

    // 0x141390110: shr r15, 0x20
    r15 = t324;

    // 0x141390114: shr r15, cl
    r15 = t325;

    // 0x141390121: xor rcx, rdx
    rcx = t326;

    // 0x141390124: xor r15, r14
    r15 = t327;

    // 0x141390127: imul r15, r8
    r15 = t328;

    // 0x14139012b: xor r15, rsi
    r15 = t329;

    // 0x141390138: xor rdx, r15
    rdx = t330;

    // 0x14139013e: mov r12, qword ptr [rbp - 0x48]
    r12 = v5322;

    // 0x14139014d: or rdx, rcx
    rdx = t331;

    // 0x141390150: sete bl
    rbx = t332;

    // 0x14139015d: mov rdx, rax
    rdx = v7380;

    // 0x141390160: xor rax, r14
    rax = t333;

    // 0x141390163: imul rax, r14
    rax = t334;

    // 0x141390167: mov rcx, rax
    rcx = v7612;

    // 0x14139016a: shr rcx, 0x3c
    rcx = t335;

    // 0x14139016e: mov r15, rax
    r15 = v7612;

    // 0x141390171: shr r15, 0x20
    r15 = t336;

    // 0x141390175: shr r15, cl
    r15 = t337;

    // 0x141390178: and bl, r12b
    rbx = t338;

    // 0x14139017b: xor r15, rax
    r15 = t339;

    // 0x14139017e: imul r15, r14
    r15 = t340;

    // 0x141390182: xor r15, rsi
    r15 = t341;

    // 0x141390194: sete cl
    rcx = t342;

    // 0x141390197: mov r14, rcx
    r14 = v7683;

    // 0x1413901a4: xor rdx, rax
    rdx = t343;

    // 0x1413901a7: imul rdx, rax
    rdx = t344;

    // 0x1413901ab: mov rcx, rdx
    rcx = v7696;

    // 0x1413901ae: shr rcx, 0x3c
    rcx = t345;

    // 0x1413901b2: mov r12, rdx
    r12 = v7696;

    // 0x1413901b5: shr r12, 0x20
    r12 = t346;

    // 0x1413901b9: shr r12, cl
    r12 = t347;

    // 0x1413901c2: xor r12, rdx
    r12 = t348;

    // 0x1413901c5: imul r12, rax
    r12 = t349;

    // 0x1413901c9: xor r12, rsi
    r12 = t350;

    // 0x1413901cc: mov rax, r12
    rax = v7745;

    // 0x1413901cf: sub rax, r10
    rax = t351;

    // 0x1413901d2: sub rax, r11
    rax = t352;

    // 0x1413901d5: sub rax, r13
    rax = t353;

    // 0x1413901d8: sub rax, r9
    rax = t354;

    // 0x1413901db: sub rax, rdi
    rax = v7778;

    // 0x1413901e8: add rcx, rax
    rcx = t355;

    // 0x1413901eb: add r10, qword ptr [rbp - 0xd8]
    r10 = t356;

    // 0x1413901f2: add r10, r11
    r10 = t357;

    // 0x1413901f5: add r10, qword ptr [rbp - 0x10]
    r10 = t358;

    // 0x1413901f9: add r10, rdi
    r10 = v7820;

    // 0x141390206: add rax, r10
    rax = t359;

    // 0x14139020d: add rax, rcx
    rax = v7838;

    // 0x14139021e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2859;

    // 0x141390225: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2818;

    // 0x141390229: sub rcx, rsi
    rcx = t360;

    // 0x141390236: add rax, rcx
    rax = t361;

    // 0x141390239: imul rax, qword ptr [rbp - 0x20]
    rax = v7892;

    // 0x14139023e: add rsi, rax
    rsi = t362;

    // 0x141390249: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6273;

    // 0x141390250: mov r13, rdi
    r13 = v7929;

    // 0x141390256: mov rdx, rsi
    rdx = v7904;

    // 0x141390259: sub r13, rsi
    r13 = t363;

    // 0x14139025c: imul r13, qword ptr [rbp - 0x28]
    r13 = t364;

    // 0x141390261: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3047;

    // 0x141390268: sub rcx, rsi
    rcx = t365;

    // 0x14139026b: add rdx, r13
    rdx = t366;

    // 0x14139026e: sub rcx, r13
    rcx = t367;

    // 0x141390271: add r13, rax
    r13 = t368;

    // 0x141390274: mov rax, qword ptr [rbp - 0x18]
    rax = v7118;

    // 0x141390278: imul rcx, rax
    rcx = v7972;

    // 0x14139027c: add rdx, rcx
    rdx = t369;

    // 0x14139027f: add r13, rcx
    r13 = t370;

    // 0x141390282: mov rcx, r14
    rcx = v7727;

    // 0x141390289: or rcx, r8
    rcx = v7586;

    // 0x141390290: mov r9, rcx
    r9 = v8023;

    // 0x141390293: mov rsi, qword ptr [rbp - 8]
    rsi = v7228;

    // 0x141390297: or r9, rsi
    r9 = v8043;

    // 0x14139029e: neg r13
    r13 = t371;

    // 0x1413902a1: imul r13, r9
    r13 = t372;

    // 0x1413902a5: add r13, rdx
    r13 = t373;

    // 0x1413902a8: mov r15, qword ptr [rbp - 0x88]
    r15 = v2958;

    // 0x1413902af: or r15, rax
    r15 = v7988;

    // 0x1413902b2: or r15, r8
    r15 = v8085;

    // 0x1413902b5: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2844;

    // 0x1413902bc: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2831;

    // 0x1413902c3: sub rdx, rcx
    rdx = t374;

    // 0x1413902d0: mov r8, qword ptr [rbp - 0x50]
    r8 = v6634;

    // 0x1413902d7: mov r9, r15
    r9 = v8092;

    // 0x1413902da: or r9, rsi
    r9 = t375;

    // 0x1413902dd: or r9, r14
    r9 = v8139;

    // 0x1413902e0: or r9, qword ptr [rbp - 0xb8]
    r9 = t376;

    // 0x1413902e7: or r9, qword ptr [rbp - 0x120]
    r9 = t377;

    // 0x1413902ee: or r9, qword ptr [rbp - 0x128]
    r9 = t378;

    // 0x1413902f5: or r9, r8
    r9 = v8167;

    // 0x1413902f8: or r9, qword ptr [rbp - 0x118]
    r9 = t379;

    // 0x1413902ff: or r9, qword ptr [rbp - 0x110]
    r9 = t380;

    // 0x14139030d: mov rax, rdx
    rax = v8103;

    // 0x141390310: imul rax, r9
    rax = t381;

    // 0x141390314: add rax, rcx
    rax = t382;

    // 0x14139031e: mov r15, rdi
    r15 = v7929;

    // 0x141390324: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3060;

    // 0x14139032b: or ecx, r14d
    rcx = t383;

    // 0x14139032e: lea eax, [rdi + r14]
    rax = t384;

    // 0x141390332: mov edx, eax
    rdx = t384;

    // 0x141390336: mov edi, r14d
    rdi = t385;

    // 0x14139033e: and edi, ecx
    rdi = t386;

    // 0x141390340: and edx, ecx
    rdx = t387;

    // 0x141390344: mov rsi, r14
    rsi = v8235;

    // 0x141390347: shr rsi, 0x19
    rsi = t388;

    // 0x14139034b: mov r11d, esi
    r11 = t389;

    // 0x14139034e: and r11d, ecx
    r11 = t390;

    // 0x141390356: mov r10, r15
    r10 = v8231;

    // 0x14139035d: lea r9d, [r10 + rsi]
    r9 = t391;

    // 0x141390361: or esi, r10d
    rsi = t392;

    // 0x141390370: seta r8b
    r8 = t393;

    // 0x141390374: add r9d, ecx
    r9 = t391;

    // 0x141390377: mov edx, r9d
    rdx = t391;

    // 0x14139037a: and edx, ebx
    rdx = t394;

    // 0x14139037f: sub r9d, r8d
    r9 = t395;

    // 0x141390382: and ebx, r9d
    rbx = t396;

    // 0x141390385: shl r9, 0x19
    r9 = t397;

    // 0x141390389: or rax, r9
    rax = v8405;

    // 0x14139038c: shr r14, 0x32
    r14 = t398;

    // 0x141390397: or edi, r14d
    rdi = t399;

    // 0x1413903bf: mov r9, qword ptr [rbp - 0x130]
    r9 = v2673;

    // 0x1413903c6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7850;

    // 0x1413903d1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8212;

    // 0x1413903dc: seta cl
    rcx = t400;

    // 0x1413903df: add esi, r8d
    rsi = t401;

    // 0x1413903e2: neg esi
    rsi = t402;

    // 0x1413903ec: sete dl
    rdx = t403;

    // 0x1413903ef: and edx, r8d
    rdx = t404;

    // 0x1413903f2: or edx, ecx
    rdx = t405;

    // 0x1413903f4: add edx, edi
    rdx = t406;

    // 0x1413903f6: add r15d, r14d
    r15 = t407;

    // 0x1413903f9: add r15d, r11d
    r15 = t407;

    // 0x1413903fc: sub r15d, edx
    r15 = t408;

    // 0x141390409: and rax, rcx
    rax = t409;

    // 0x14139040c: shl r15, 0x32
    r15 = t410;

    // 0x141390410: or rax, r15
    rax = t411;

    // 0x141390413: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3021;

    // 0x14139041a: sub rcx, rax
    rcx = t412;

    // 0x14139041d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8188;

    // 0x141390424: imul rcx, rbx
    rcx = t413;

    // 0x141390428: add rcx, rax
    rcx = t414;

    // 0x141390432: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3112;

    // 0x141390439: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3034;

    // 0x141390440: sub rdx, rdi
    rdx = v8697;

    // 0x141390443: mov r15, qword ptr [rbp - 0x18]
    r15 = v7118;

    // 0x141390447: mov rax, r15
    rax = v8709;

    // 0x14139044a: mov r11, qword ptr [rbp - 0x20]
    r11 = v6323;

    // 0x141390451: mov r13, qword ptr [rbp - 8]
    r13 = v7228;

    // 0x141390455: or rax, r13
    rax = t415;

    // 0x141390458: mov r14, qword ptr [rbp - 0x58]
    r14 = v8023;

    // 0x14139045c: or rax, r14
    rax = v8724;

    // 0x14139045f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6876;

    // 0x141390463: or rax, rcx
    rax = t416;

    // 0x141390477: imul r10, r11
    r10 = v8751;

    // 0x141390488: imul rsi, rcx
    rsi = t417;

    // 0x14139048c: or rcx, r11
    rcx = t418;

    // 0x141390493: mov rdx, rdi
    rdx = v8699;

    // 0x141390496: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5838;

    // 0x14139049a: sub rdi, rdx
    rdi = v8790;

    // 0x14139049d: sub rdi, rcx
    rdi = v8792;

    // 0x1413904a0: imul rdi, r15
    rdi = v8800;

    // 0x1413904a4: add rdi, rcx
    rdi = v8808;

    // 0x1413904a7: mov rcx, rdx
    rcx = v8788;

    // 0x1413904aa: add rcx, rdi
    rcx = v8812;

    // 0x1413904b0: imul rdi, qword ptr [rbp - 0x78]
    rdi = t419;

    // 0x1413904b5: add rdi, rcx
    rdi = t420;

    // 0x1413904bf: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3047;

    // 0x1413904c6: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3099;

    // 0x1413904cd: sub rcx, rdx
    rcx = t421;

    // 0x1413904d0: imul rax, rcx
    rax = t422;

    // 0x1413904d4: add rax, rdx
    rax = t423;

    // 0x1413904de: mov rax, qword ptr [rbp - 0xc0]
    rax = v3086;

    // 0x1413904e5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6290;

    // 0x1413904e9: sub rax, rcx
    rax = v8896;

    // 0x1413904ec: imul rax, rbx
    rax = t424;

    // 0x1413904f0: add rax, rcx
    rax = v8908;

    // 0x1413904fa: mov r8, qword ptr [rbp - 0x80]
    r8 = v3008;

    // 0x1413904fe: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7299;

    // 0x141390502: sub rcx, r8
    rcx = t425;

    // 0x14139050f: add rax, rcx
    rax = t426;

    // 0x141390520: imul rax, r13
    rax = t427;

    // 0x141390524: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2805;

    // 0x14139052f: add rdi, rax
    rdi = t428;

    // 0x141390535: sub rcx, rdi
    rcx = t429;

    // 0x141390542: add rdi, rcx
    rdi = t430;

    // 0x141390549: add rax, rdx
    rax = t431;

    // 0x14139054c: add rax, rdi
    rax = v9008;

    // 0x141390559: add rax, rcx
    rax = t432;

    // 0x14139055c: add rax, 0x9d215
    rax = t433;

    // 0x141390573: add rax, r12
    rax = t434;

    // 0x14139057e: add rdx, rax
    rdx = v9067;

    // 0x141390592: imul rax, r11
    rax = v9094;

    // 0x141390596: mov rdi, r10
    rdi = v8759;

    // 0x141390599: sub rdi, rsi
    rdi = t435;

    // 0x1413905a6: add rcx, rdi
    rcx = t436;

    // 0x1413905a9: imul rcx, r15
    rcx = v9112;

    // 0x1413905ad: sub rdi, rcx
    rdi = t437;

    // 0x1413905ba: add rdx, rdi
    rdx = t438;

    // 0x1413905bd: imul rdx, r13
    rdx = t439;

    // 0x1413905c1: sub rdi, rdx
    rdi = t440;

    // 0x1413905c4: mov r10, rdi
    r10 = v9146;

    // 0x1413905d1: add rdi, r10
    rdi = t441;

    // 0x1413905db: add rax, rsi
    rax = t442;

    // 0x1413905de: add rax, rcx
    rax = t443;

    // 0x1413905e1: add rax, rdx
    rax = t444;

    // 0x1413905e4: add rax, rdi
    rax = v9194;

    // 0x1413905f1: add rcx, rax
    rcx = t445;

    // 0x1413905f4: add rcx, qword ptr [rbp - 0x10]
    rcx = t446;

    // 0x1413905f8: mov r12, r9
    r12 = v8513;

    // 0x141390602: pop rbp
    rbp = v2057;

    // 0x1404875fd: mov rsp, r12
    rsp = v9228;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8075;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8539;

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
    r9 = v8678;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8842;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8877;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8912;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048760d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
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
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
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
    *(uint8_t*)0x7fff001fee97 = t461;
    *(uint8_t*)0x7fff001fee96 = t462;
    *(uint8_t*)0x7fff001fee95 = t463;
    *(uint8_t*)0x7fff001fee94 = t464;
    *(uint8_t*)0x7fff001fee93 = t465;
    *(uint8_t*)0x7fff001fee92 = t466;
    *(uint8_t*)0x7fff001fee91 = t467;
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
    *(uint8_t*)0x7fff001feecf = t468;
    *(uint8_t*)0x7fff001feece = t469;
    *(uint8_t*)0x7fff001feecd = t470;
    *(uint8_t*)0x7fff001feecc = t471;
    *(uint8_t*)0x7fff001feecb = t472;
    *(uint8_t*)0x7fff001feeca = t473;
    *(uint8_t*)0x7fff001feec9 = t474;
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
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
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
    *(uint8_t*)0x7fff001fef2f = t482;
    *(uint8_t*)0x7fff001fef2e = t483;
    *(uint8_t*)0x7fff001fef2d = t484;
    *(uint8_t*)0x7fff001fef2c = t485;
    *(uint8_t*)0x7fff001fef2b = t486;
    *(uint8_t*)0x7fff001fef2a = t487;
    *(uint8_t*)0x7fff001fef29 = t488;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t489;
    *(uint8_t*)0x7fff001fef3e = t490;
    *(uint8_t*)0x7fff001fef3d = t491;
    *(uint8_t*)0x7fff001fef3c = t492;
    *(uint8_t*)0x7fff001fef3b = t493;
    *(uint8_t*)0x7fff001fef3a = t494;
    *(uint8_t*)0x7fff001fef39 = t495;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t496;
    *(uint8_t*)0x7fff001fef46 = t497;
    *(uint8_t*)0x7fff001fef45 = t498;
    *(uint8_t*)0x7fff001fef44 = t499;
    *(uint8_t*)0x7fff001fef43 = t500;
    *(uint8_t*)0x7fff001fef42 = t501;
    *(uint8_t*)0x7fff001fef41 = t502;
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
    *(uint8_t*)0x7fff001fef67 = t503;
    *(uint8_t*)0x7fff001fef66 = t504;
    *(uint8_t*)0x7fff001fef65 = t505;
    *(uint8_t*)0x7fff001fef64 = t506;
    *(uint8_t*)0x7fff001fef63 = t507;
    *(uint8_t*)0x7fff001fef62 = t508;
    *(uint8_t*)0x7fff001fef61 = t509;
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
    *(uint8_t*)0x7fff001fef97 = t510;
    *(uint8_t*)0x7fff001fef96 = t511;
    *(uint8_t*)0x7fff001fef95 = t512;
    *(uint8_t*)0x7fff001fef94 = t513;
    *(uint8_t*)0x7fff001fef93 = t514;
    *(uint8_t*)0x7fff001fef92 = t515;
    *(uint8_t*)0x7fff001fef91 = t516;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t517;
    *(uint8_t*)0x7fff001fef9e = t518;
    *(uint8_t*)0x7fff001fef9d = t519;
    *(uint8_t*)0x7fff001fef9c = t520;
    *(uint8_t*)0x7fff001fef9b = t521;
    *(uint8_t*)0x7fff001fef9a = t522;
    *(uint8_t*)0x7fff001fef99 = t523;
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
    *(uint8_t*)0x7fff001fefb7 = t524;
    *(uint8_t*)0x7fff001fefb6 = t525;
    *(uint8_t*)0x7fff001fefb5 = t526;
    *(uint8_t*)0x7fff001fefb4 = t527;
    *(uint8_t*)0x7fff001fefb3 = t528;
    *(uint8_t*)0x7fff001fefb2 = t529;
    *(uint8_t*)0x7fff001fefb1 = t530;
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

    // 0x14048709f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424dc070: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424dc07e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1424dc093: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14138f2cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t503;
    *(uint8_t*)0x7fff001fee36 = t504;
    *(uint8_t*)0x7fff001fee35 = t505;
    *(uint8_t*)0x7fff001fee34 = t506;
    *(uint8_t*)0x7fff001fee33 = t507;
    *(uint8_t*)0x7fff001fee32 = t508;
    *(uint8_t*)0x7fff001fee31 = t509;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14138f2db: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x7e;
    *(uint8_t*)0x7fff001fed5e = 0x40;
    *(uint8_t*)0x7fff001fed5d = 0xde;
    *(uint8_t*)0x7fff001fed5c = 0x70;
    *(uint8_t*)0x7fff001fed5b = 0xc0;
    *(uint8_t*)0x7fff001fed5a = 0x85;
    *(uint8_t*)0x7fff001fed59 = 0x33;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x14138f2e7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t531;
    *(uint8_t*)0x7fff001fedbe = t532;
    *(uint8_t*)0x7fff001fedbd = t533;
    *(uint8_t*)0x7fff001fedbc = t534;
    *(uint8_t*)0x7fff001fedbb = t535;
    *(uint8_t*)0x7fff001fedba = t536;
    *(uint8_t*)0x7fff001fedb9 = t537;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x14138f2f0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t538;
    *(uint8_t*)0x7fff001feda6 = t539;
    *(uint8_t*)0x7fff001feda5 = t540;
    *(uint8_t*)0x7fff001feda4 = t541;
    *(uint8_t*)0x7fff001feda3 = t542;
    *(uint8_t*)0x7fff001feda2 = t543;
    *(uint8_t*)0x7fff001feda1 = t544;
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x14138f2fc: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t545;
    *(uint8_t*)0x7fff001fecfe = t546;
    *(uint8_t*)0x7fff001fecfd = t547;
    *(uint8_t*)0x7fff001fecfc = t548;
    *(uint8_t*)0x7fff001fecfb = t549;
    *(uint8_t*)0x7fff001fecfa = t550;
    *(uint8_t*)0x7fff001fecf9 = t551;
    *(uint64_t*)0x7fff001fecf8 = v2844;

    // 0x14138f313: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xd4;
    *(uint8_t*)0x7fff001fedf6 = 0x88;
    *(uint8_t*)0x7fff001fedf5 = 0xd5;
    *(uint8_t*)0x7fff001fedf4 = 0x4b;
    *(uint8_t*)0x7fff001fedf3 = 0x5c;
    *(uint8_t*)0x7fff001fedf2 = 0x5b;
    *(uint8_t*)0x7fff001fedf1 = 0x94;
    *(uint64_t*)0x7fff001fedf0 = v2859;

    // 0x14138f333: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4ea9a093e7457584;

    // 0x14138f33a: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2903;

    // 0x14138f34b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x89e99f1864cc83c6;

    // 0x14138f352: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2933;

    // 0x14138f360: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x89e99f1864cc83c5;

    // 0x14138f36b: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2958;

    // 0x14138f37c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2971;

    // 0x14138f388: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2995;

    // 0x14138f394: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3008;

    // 0x14138f3a0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t552;
    *(uint8_t*)0x7fff001fecf6 = t553;
    *(uint8_t*)0x7fff001fecf5 = t554;
    *(uint8_t*)0x7fff001fecf4 = t555;
    *(uint8_t*)0x7fff001fecf3 = t556;
    *(uint8_t*)0x7fff001fecf2 = t557;
    *(uint8_t*)0x7fff001fecf1 = t558;
    *(uint64_t*)0x7fff001fecf0 = v3021;

    // 0x14138f3af: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3034;

    // 0x14138f3be: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t559;
    *(uint8_t*)0x7fff001fed66 = t560;
    *(uint8_t*)0x7fff001fed65 = t561;
    *(uint8_t*)0x7fff001fed64 = t562;
    *(uint8_t*)0x7fff001fed63 = t563;
    *(uint8_t*)0x7fff001fed62 = t564;
    *(uint8_t*)0x7fff001fed61 = t565;
    *(uint64_t*)0x7fff001fed60 = v3047;

    // 0x14138f3cd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t566;
    *(uint8_t*)0x7fff001fed8e = t567;
    *(uint8_t*)0x7fff001fed8d = t568;
    *(uint8_t*)0x7fff001fed8c = t569;
    *(uint8_t*)0x7fff001fed8b = t570;
    *(uint8_t*)0x7fff001fed8a = t571;
    *(uint8_t*)0x7fff001fed89 = t572;
    *(uint64_t*)0x7fff001fed88 = v3060;

    // 0x14138f3dc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t573;
    *(uint8_t*)0x7fff001fedc6 = t574;
    *(uint8_t*)0x7fff001fedc5 = t575;
    *(uint8_t*)0x7fff001fedc4 = t576;
    *(uint8_t*)0x7fff001fedc3 = t577;
    *(uint8_t*)0x7fff001fedc2 = t578;
    *(uint8_t*)0x7fff001fedc1 = t579;
    *(uint64_t*)0x7fff001fedc0 = v3073;

    // 0x14138f3e8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t580;
    *(uint8_t*)0x7fff001fed76 = t581;
    *(uint8_t*)0x7fff001fed75 = t582;
    *(uint8_t*)0x7fff001fed74 = t583;
    *(uint8_t*)0x7fff001fed73 = t584;
    *(uint8_t*)0x7fff001fed72 = t585;
    *(uint8_t*)0x7fff001fed71 = t586;
    *(uint64_t*)0x7fff001fed70 = v3086;

    // 0x14138f3f7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x5;
    *(uint8_t*)0x7fff001fecee = 0xd9;
    *(uint8_t*)0x7fff001feced = 0x8;
    *(uint8_t*)0x7fff001fecec = 0x7f;
    *(uint8_t*)0x7fff001feceb = 0x83;
    *(uint8_t*)0x7fff001fecea = 0x42;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v3099;

    // 0x14138f416: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3112;

    // 0x14138f425: cmp edx, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x14138f43c: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14138f45f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3256;

    // 0x14138f463: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3247;

    // 0x14138f46b: lea edi, [r10 + 8]
    *(bytes<0>*)<sym> = t587;

    // 0x14138f46f: and edi, esi
    *(bytes<0>*)<sym> = t588;

    // 0x14138f47a: cmp edi, 8
    *(bytes<0>*)<sym> = t589;

    // 0x14138f480: lea r9d, [rax + r10]
    *(bytes<0>*)<sym> = t590;

    // 0x14138f498: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t591;

    // 0x14138f4a3: and r11d, eax
    *(bytes<0>*)<sym> = t592;

    // 0x14138f4a6: add r11d, ecx
    *(bytes<0>*)<sym> = t593;

    // 0x14138f4c4: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t594;
    *(uint8_t*)0x7fff001fee0e = t595;
    *(uint8_t*)0x7fff001fee0d = t596;
    *(uint8_t*)0x7fff001fee0c = t597;
    *(uint8_t*)0x7fff001fee0b = t598;
    *(uint8_t*)0x7fff001fee0a = t599;
    *(uint8_t*)0x7fff001fee09 = t600;
    *(uint64_t*)0x7fff001fee08 = v3301;

    // 0x14138f4c8: neg r14d
    *(bytes<0>*)<sym> = t601;

    // 0x14138f4cb: and r14d, esi
    *(bytes<0>*)<sym> = t602;

    // 0x14138f4d1: sub edx, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x14138f4d4: and edx, esi
    *(bytes<0>*)<sym> = t604;

    // 0x14138f4df: cmp r14d, edx
    *(bytes<0>*)<sym> = t605;

    // 0x14138f4e8: test r14d, r14d
    *(bytes<0>*)<sym> = v3444;

    // 0x14138f4ef: add r10d, r9d
    *(bytes<0>*)<sym> = t606;

    // 0x14138f4f2: lea r14d, [rbx + r11]
    *(bytes<0>*)<sym> = t607;

    // 0x14138f4f6: sub r11d, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x14138f4f9: add r11d, ebx
    *(bytes<0>*)<sym> = t609;

    // 0x14138f509: neg r11d
    *(bytes<0>*)<sym> = t608;

    // 0x14138f50c: and r11d, esi
    *(bytes<0>*)<sym> = t610;

    // 0x14138f50f: and r15d, esi
    *(bytes<0>*)<sym> = t611;

    // 0x14138f516: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x14138f520: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t612;

    // 0x14138f52b: and r12d, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x14138f531: cmp r11d, r15d
    *(bytes<0>*)<sym> = t614;

    // 0x14138f538: or r14d, r12d
    *(bytes<0>*)<sym> = t615;

    // 0x14138f540: test r11d, r11d
    *(bytes<0>*)<sym> = v3570;

    // 0x14138f54a: and ebx, r9d
    *(bytes<0>*)<sym> = t616;

    // 0x14138f54d: or ebx, r15d
    *(bytes<0>*)<sym> = t617;

    // 0x14138f550: add ebx, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x14138f552: sub r8d, ebx
    *(bytes<0>*)<sym> = t619;

    // 0x14138f555: add r8d, r14d
    *(bytes<0>*)<sym> = t620;

    // 0x14138f5d2: cmp r9, rcx
    *(bytes<0>*)<sym> = t621;

    // 0x14138f5d8: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3879;

    // 0x14138f5f3: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t622;
    *(uint8_t*)0x7fff001fed2e = t623;
    *(uint8_t*)0x7fff001fed2d = t624;
    *(uint8_t*)0x7fff001fed2c = t625;
    *(uint8_t*)0x7fff001fed2b = t626;
    *(uint8_t*)0x7fff001fed2a = t627;
    *(uint8_t*)0x7fff001fed29 = t628;
    *(uint64_t*)0x7fff001fed28 = v3786;

    // 0x14138f61f: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t629;
    *(uint8_t*)0x7fff001fede6 = t630;
    *(uint8_t*)0x7fff001fede5 = t631;
    *(uint8_t*)0x7fff001fede4 = t632;
    *(uint8_t*)0x7fff001fede3 = t633;
    *(uint8_t*)0x7fff001fede2 = t634;
    *(uint8_t*)0x7fff001fede1 = t635;
    *(uint64_t*)0x7fff001fede0 = v3853;

    // 0x14138f632: cmp r14, rcx
    *(bytes<0>*)<sym> = t636;

    // 0x14138f638: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4002;

    // 0x14138f643: mov r15d, r11d
    *(bytes<0>*)<sym> = t637;

    // 0x14138f66b: and r15d, r8d
    *(bytes<0>*)<sym> = t638;

    // 0x14138f66e: mov dword ptr [rbp - 0x9c], r15d
    *(uint8_t*)0x7fff001fed97 = t639;
    *(uint8_t*)0x7fff001fed96 = t640;
    *(uint8_t*)0x7fff001fed95 = t641;
    *(uint8_t*)0x7fff001fed94 = t642;
    *(uint32_t*)0x7fff001fed94 = v4060;

    // 0x14138f68c: cmp r14, rcx
    *(bytes<0>*)<sym> = t643;

    // 0x14138f696: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4110;

    // 0x14138f6a7: mov dword ptr [rbp - 0x58], r8d
    *(uint32_t*)0x7fff001fedd8 = t644;

    // 0x14138f6ae: and ecx, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x14138f6dd: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4188;

    // 0x14138f6f9: sub r15d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t601;

    // 0x14138f700: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4248;

    // 0x14138f717: and r15d, eax
    *(bytes<0>*)<sym> = t646;

    // 0x14138f729: cmp edi, r15d
    *(bytes<0>*)<sym> = t647;

    // 0x14138f730: mov edi, esi
    *(bytes<0>*)<sym> = t648;

    // 0x14138f732: sub edi, r10d
    *(bytes<0>*)<sym> = t649;

    // 0x14138f742: and r10d, eax
    *(bytes<0>*)<sym> = t650;

    // 0x14138f74c: cmp r9d, r10d
    *(bytes<0>*)<sym> = t651;

    // 0x14138f756: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t650;

    // 0x14138f760: and r9d, esi
    *(bytes<0>*)<sym> = t652;

    // 0x14138f763: or r9d, r8d
    *(bytes<0>*)<sym> = t653;

    // 0x14138f766: sub ecx, ebx
    *(bytes<0>*)<sym> = t619;

    // 0x14138f768: add ecx, r9d
    *(bytes<0>*)<sym> = t654;

    // 0x14138f7eb: cmp rsi, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x14138f7f2: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4611;

    // 0x14138f7f9: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4624;

    // 0x14138f80d: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t656;
    *(uint8_t*)0x7fff001fed4e = t657;
    *(uint8_t*)0x7fff001fed4d = t658;
    *(uint8_t*)0x7fff001fed4c = t659;
    *(uint8_t*)0x7fff001fed4b = t660;
    *(uint8_t*)0x7fff001fed4a = t661;
    *(uint8_t*)0x7fff001fed49 = t662;
    *(uint64_t*)0x7fff001fed48 = v4469;

    // 0x14138f83c: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t663;
    *(uint8_t*)0x7fff001fed3e = t664;
    *(uint8_t*)0x7fff001fed3d = t665;
    *(uint8_t*)0x7fff001fed3c = t666;
    *(uint8_t*)0x7fff001fed3b = t667;
    *(uint8_t*)0x7fff001fed3a = t668;
    *(uint8_t*)0x7fff001fed39 = t669;
    *(uint64_t*)0x7fff001fed38 = v4585;

    // 0x14138f851: cmp r8, rcx
    *(bytes<0>*)<sym> = t670;

    // 0x14138f857: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t671;
    *(uint32_t*)0x7fff001fed98 = t672;

    // 0x14138f89c: cmp r9, rcx
    *(bytes<0>*)<sym> = t673;

    // 0x14138f8a2: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t674;
    *(uint32_t*)0x7fff001fed9c = t675;

    // 0x14138f8b3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t676;
    *(uint8_t*)0x7fff001fed26 = t677;
    *(uint8_t*)0x7fff001fed25 = t678;
    *(uint8_t*)0x7fff001fed24 = t679;
    *(uint8_t*)0x7fff001fed23 = t680;
    *(uint8_t*)0x7fff001fed22 = t681;
    *(uint8_t*)0x7fff001fed21 = t682;
    *(uint64_t*)0x7fff001fed20 = v4849;

    // 0x14138f8ce: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t683;
    *(uint8_t*)0x7fff001fee1e = t684;
    *(uint8_t*)0x7fff001fee1d = t685;
    *(uint8_t*)0x7fff001fee1c = t686;
    *(uint8_t*)0x7fff001fee1b = t687;
    *(uint8_t*)0x7fff001fee1a = t688;
    *(uint8_t*)0x7fff001fee19 = t689;
    *(uint64_t*)0x7fff001fee18 = v4890;

    // 0x14138f91f: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t690;
    *(uint8_t*)0x7fff001fedd6 = t691;
    *(uint8_t*)0x7fff001fedd5 = t692;
    *(uint8_t*)0x7fff001fedd4 = t693;
    *(uint8_t*)0x7fff001fedd3 = t694;
    *(uint8_t*)0x7fff001fedd2 = t695;
    *(uint8_t*)0x7fff001fedd1 = t696;
    *(uint64_t*)0x7fff001fedd0 = v5002;

    // 0x14138f94b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t697;
    *(uint8_t*)0x7fff001fee2e = t698;
    *(uint8_t*)0x7fff001fee2d = t699;
    *(uint8_t*)0x7fff001fee2c = t700;
    *(uint8_t*)0x7fff001fee2b = t701;
    *(uint8_t*)0x7fff001fee2a = t702;
    *(uint8_t*)0x7fff001fee29 = t703;
    *(uint64_t*)0x7fff001fee28 = v5058;

    // 0x14138f97c: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t704;
    *(uint8_t*)0x7fff001fee16 = t705;
    *(uint8_t*)0x7fff001fee15 = t706;
    *(uint8_t*)0x7fff001fee14 = t707;
    *(uint8_t*)0x7fff001fee13 = t708;
    *(uint8_t*)0x7fff001fee12 = t709;
    *(uint8_t*)0x7fff001fee11 = t710;
    *(uint64_t*)0x7fff001fee10 = v5118;

    // 0x14138f994: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t711;
    *(uint8_t*)0x7fff001fed46 = t712;
    *(uint8_t*)0x7fff001fed45 = t713;
    *(uint8_t*)0x7fff001fed44 = t714;
    *(uint8_t*)0x7fff001fed43 = t715;
    *(uint8_t*)0x7fff001fed42 = t716;
    *(uint8_t*)0x7fff001fed41 = t717;
    *(uint64_t*)0x7fff001fed40 = v5165;

    // 0x14138fa0c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfa4652c4e583c9ee;

    // 0x14138fa18: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5322;

    // 0x14138fa50: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t718;
    *(uint8_t*)0x7fff001fee2e = t719;
    *(uint8_t*)0x7fff001fee2d = t720;
    *(uint8_t*)0x7fff001fee2c = t721;
    *(uint8_t*)0x7fff001fee2b = t722;
    *(uint8_t*)0x7fff001fee2a = t723;
    *(uint8_t*)0x7fff001fee29 = t724;
    *(uint64_t*)0x7fff001fee28 = v5373;

    // 0x14138fa95: mov qword ptr [rsi + rbx], rax
    *(uint64_t*)0x7fff001fed50 = v5449;

    // 0x14138fad9: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14138fae1: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14138fb29: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14138fb32: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14138fb45: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14138fb51: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14138fb80: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xb4;
    *(uint8_t*)0x7fff001fedce = 0x73;
    *(uint8_t*)0x7fff001fedcd = 0xee;
    *(uint8_t*)0x7fff001fedcc = 0x7a;
    *(uint8_t*)0x7fff001fedcb = 0xc7;
    *(uint8_t*)0x7fff001fedca = 0xc8;
    *(uint8_t*)0x7fff001fedc9 = 0xba;
    *(uint64_t*)0x7fff001fedc8 = v5838;

    // 0x14138fcd1: mov qword ptr [r11 + rcx], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6219;

    // 0x14138fceb: cmp r10, rcx
    *(bytes<0>*)<sym> = t725;

    // 0x14138fd00: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6273;

    // 0x14138fd1c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6290;

    // 0x14138fd23: and edx, edi
    *(bytes<0>*)<sym> = t726;

    // 0x14138fd36: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6323;

    // 0x14138fe3c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6634;

    // 0x14138fe69: mov qword ptr [r13 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5898;

    // 0x14138fec4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x1c;
    *(uint8_t*)0x7fff001fee06 = 0xda;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xfe;
    *(uint8_t*)0x7fff001fee03 = 0xf3;
    *(uint8_t*)0x7fff001fee02 = 0xf5;
    *(uint8_t*)0x7fff001fee01 = 0x57;
    *(uint64_t*)0x7fff001fee00 = v6794;

    // 0x14138fed6: and ecx, ebx
    *(bytes<0>*)<sym> = t727;

    // 0x14138fed8: and ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t728;

    // 0x14138fedb: and ecx, eax
    *(bytes<0>*)<sym> = t729;

    // 0x14138fedd: mov edx, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t675;

    // 0x14138fee3: and edx, ecx
    *(bytes<0>*)<sym> = t730;

    // 0x14138fee9: and eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t731;

    // 0x14138feef: and eax, edx
    *(bytes<0>*)<sym> = t732;

    // 0x14138fef4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t733;
    *(uint8_t*)0x7fff001fee0e = t734;
    *(uint8_t*)0x7fff001fee0d = t735;
    *(uint8_t*)0x7fff001fee0c = t736;
    *(uint8_t*)0x7fff001fee0b = t737;
    *(uint8_t*)0x7fff001fee0a = t738;
    *(uint8_t*)0x7fff001fee09 = t739;
    *(uint64_t*)0x7fff001fee08 = v6876;

    // 0x14138ffc6: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7118;

    // 0x141390010: cmp r9, rcx
    *(bytes<0>*)<sym> = t740;

    // 0x14139001c: movzx ecx, dl
    *(bytes<0>*)<sym> = t741;
    *(bytes<0>*)<sym> = t742;

    // 0x14139001f: and esi, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x141390024: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t744;
    *(uint8_t*)0x7fff001fee2e = t745;
    *(uint8_t*)0x7fff001fee2d = t746;
    *(uint8_t*)0x7fff001fee2c = t747;
    *(uint8_t*)0x7fff001fee2b = t748;
    *(uint8_t*)0x7fff001fee2a = t749;
    *(uint8_t*)0x7fff001fee29 = t750;
    *(uint64_t*)0x7fff001fee28 = v7228;

    // 0x141390057: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t751;
    *(uint8_t*)0x7fff001fedfe = t752;
    *(uint8_t*)0x7fff001fedfd = t753;
    *(uint8_t*)0x7fff001fedfc = t754;
    *(uint8_t*)0x7fff001fedfb = t755;
    *(uint8_t*)0x7fff001fedfa = t756;
    *(uint8_t*)0x7fff001fedf9 = t757;
    *(uint64_t*)0x7fff001fedf8 = v7299;

    // 0x14139007c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t758;
    *(uint8_t*)0x7fff001fee26 = t759;
    *(uint8_t*)0x7fff001fee25 = t760;
    *(uint8_t*)0x7fff001fee24 = t761;
    *(uint8_t*)0x7fff001fee23 = t762;
    *(uint8_t*)0x7fff001fee22 = t763;
    *(uint8_t*)0x7fff001fee21 = t764;
    *(uint64_t*)0x7fff001fee20 = v7357;

    // 0x141390191: cmp r15, rax
    *(bytes<0>*)<sym> = t765;

    // 0x141390210: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t766;
    *(uint8_t*)0x7fff001fee26 = t767;
    *(uint8_t*)0x7fff001fee25 = t768;
    *(uint8_t*)0x7fff001fee24 = t769;
    *(uint8_t*)0x7fff001fee23 = t770;
    *(uint8_t*)0x7fff001fee22 = t771;
    *(uint8_t*)0x7fff001fee21 = t772;
    *(uint64_t*)0x7fff001fee20 = v7850;

    // 0x141390285: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7727;

    // 0x14139028c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8023;

    // 0x14139029a: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t773;
    *(uint8_t*)0x7fff001fedbe = t774;
    *(uint8_t*)0x7fff001fedbd = t775;
    *(uint8_t*)0x7fff001fedbc = t776;
    *(uint8_t*)0x7fff001fedbb = t748;
    *(uint8_t*)0x7fff001fedba = t749;
    *(uint8_t*)0x7fff001fedb9 = t750;
    *(uint64_t*)0x7fff001fedb8 = v8045;

    // 0x1413902c8: cmp qword ptr [rbp - 0x30], 0
    *(bytes<0>*)<sym> = v6794;

    // 0x141390306: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t777;
    *(uint8_t*)0x7fff001fedae = t778;
    *(uint8_t*)0x7fff001fedad = t779;
    *(uint8_t*)0x7fff001fedac = t780;
    *(uint8_t*)0x7fff001fedab = t781;
    *(uint8_t*)0x7fff001fedaa = t782;
    *(uint8_t*)0x7fff001feda9 = t783;
    *(uint64_t*)0x7fff001feda8 = v8188;

    // 0x141390317: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t784;
    *(uint8_t*)0x7fff001feda6 = t785;
    *(uint8_t*)0x7fff001feda5 = t786;
    *(uint8_t*)0x7fff001feda4 = t787;
    *(uint8_t*)0x7fff001feda3 = t788;
    *(uint8_t*)0x7fff001feda2 = t789;
    *(uint8_t*)0x7fff001feda1 = t790;
    *(uint64_t*)0x7fff001feda0 = v8212;

    // 0x14139032b: or ecx, r14d
    *(bytes<0>*)<sym> = t791;

    // 0x14139032e: lea eax, [rdi + r14]
    *(bytes<0>*)<sym> = t791;

    // 0x141390336: mov edi, r14d
    *(bytes<0>*)<sym> = t791;

    // 0x14139033e: and edi, ecx
    *(bytes<0>*)<sym> = t792;

    // 0x141390340: and edx, ecx
    *(bytes<0>*)<sym> = t793;

    // 0x14139034b: mov r11d, esi
    *(bytes<0>*)<sym> = t794;

    // 0x14139034e: and r11d, ecx
    *(bytes<0>*)<sym> = t795;

    // 0x14139035d: lea r9d, [r10 + rsi]
    *(bytes<0>*)<sym> = t794;

    // 0x141390361: or esi, r10d
    *(bytes<0>*)<sym> = t794;

    // 0x141390366: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14139036e: cmp eax, edx
    *(bytes<0>*)<sym> = t796;

    // 0x14139037a: and edx, ebx
    *(bytes<0>*)<sym> = t797;

    // 0x14139037f: sub r9d, r8d
    *(bytes<0>*)<sym> = t798;

    // 0x141390382: and ebx, r9d
    *(bytes<0>*)<sym> = t799;

    // 0x141390397: or edi, r14d
    *(bytes<0>*)<sym> = t800;

    // 0x14139039d: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413903aa: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413903bd: cmp ebx, edx
    *(bytes<0>*)<sym> = t801;

    // 0x1413903ca: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = t802;
    *(uint8_t*)0x7fff001fee46 = t803;
    *(uint8_t*)0x7fff001fee45 = t804;
    *(uint8_t*)0x7fff001fee44 = t805;
    *(uint8_t*)0x7fff001fee43 = t806;
    *(uint8_t*)0x7fff001fee42 = t807;
    *(uint8_t*)0x7fff001fee41 = t808;
    *(uint64_t*)0x7fff001fee40 = v8515;

    // 0x1413903cd: mov qword ptr [r9 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t809;
    *(uint8_t*)0x7fff001fee4e = t810;
    *(uint8_t*)0x7fff001fee4d = t811;
    *(uint8_t*)0x7fff001fee4c = t812;
    *(uint8_t*)0x7fff001fee4b = t813;
    *(uint8_t*)0x7fff001fee4a = t814;
    *(uint8_t*)0x7fff001fee49 = t815;
    *(uint64_t*)0x7fff001fee48 = v8075;

    // 0x1413903d8: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t816;
    *(uint8_t*)0x7fff001fee76 = t817;
    *(uint8_t*)0x7fff001fee75 = t818;
    *(uint8_t*)0x7fff001fee74 = t819;
    *(uint8_t*)0x7fff001fee73 = t820;
    *(uint8_t*)0x7fff001fee72 = t821;
    *(uint8_t*)0x7fff001fee71 = t822;
    *(uint64_t*)0x7fff001fee70 = v8539;

    // 0x1413903df: add esi, r8d
    *(bytes<0>*)<sym> = t823;

    // 0x1413903e2: neg esi
    *(bytes<0>*)<sym> = t824;

    // 0x1413903e6: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t825;

    // 0x1413903ef: and edx, r8d
    *(bytes<0>*)<sym> = t826;

    // 0x1413903f2: or edx, ecx
    *(bytes<0>*)<sym> = t827;

    // 0x1413903f4: add edx, edi
    *(bytes<0>*)<sym> = t828;

    // 0x1413903f6: add r15d, r14d
    *(bytes<0>*)<sym> = t800;

    // 0x1413903fc: sub r15d, edx
    *(bytes<0>*)<sym> = t829;

    // 0x14139042b: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t830;
    *(uint8_t*)0x7fff001fef2e = t831;
    *(uint8_t*)0x7fff001fef2d = t832;
    *(uint8_t*)0x7fff001fef2c = t833;
    *(uint8_t*)0x7fff001fef2b = t834;
    *(uint8_t*)0x7fff001fef2a = t835;
    *(uint8_t*)0x7fff001fef29 = t836;
    *(uint64_t*)0x7fff001fef28 = v8678;

    // 0x1413904b8: mov qword ptr [r9 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t837;
    *(uint8_t*)0x7fff001fef36 = t838;
    *(uint8_t*)0x7fff001fef35 = t839;
    *(uint8_t*)0x7fff001fef34 = t840;
    *(uint8_t*)0x7fff001fef33 = t841;
    *(uint8_t*)0x7fff001fef32 = t842;
    *(uint8_t*)0x7fff001fef31 = t843;
    *(uint64_t*)0x7fff001fef30 = v8842;

    // 0x1413904d7: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t844;
    *(uint8_t*)0x7fff001fef46 = t845;
    *(uint8_t*)0x7fff001fef45 = t846;
    *(uint8_t*)0x7fff001fef44 = t847;
    *(uint8_t*)0x7fff001fef43 = t848;
    *(uint8_t*)0x7fff001fef42 = t849;
    *(uint8_t*)0x7fff001fef41 = t850;
    *(uint64_t*)0x7fff001fef40 = v8877;

    // 0x1413904f3: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t851;
    *(uint8_t*)0x7fff001fefb6 = t852;
    *(uint8_t*)0x7fff001fefb5 = t853;
    *(uint8_t*)0x7fff001fefb4 = t854;
    *(uint8_t*)0x7fff001fefb3 = t855;
    *(uint8_t*)0x7fff001fefb2 = t856;
    *(uint8_t*)0x7fff001fefb1 = t857;
    *(uint64_t*)0x7fff001fefb0 = v8912;

    // 0x141390562: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t858;
    *(uint8_t*)0x7fff001fefde = t859;
    *(uint8_t*)0x7fff001fefdd = t860;
    *(uint8_t*)0x7fff001fefdc = t861;
    *(uint8_t*)0x7fff001fefdb = t862;
    *(uint8_t*)0x7fff001fefda = t863;
    *(uint8_t*)0x7fff001fefd9 = t864;
    *(uint64_t*)0x7fff001fefd8 = v9034;

    // 0x141390581: mov qword ptr [r9 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3d;
    *(uint8_t*)0x7fff001fefe1 = 0x68;
    *(uint64_t*)0x7fff001fefe0 = v9075;

    // 0x140487600: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x140487605;

    // 0x14048760d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x140487611;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t865;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t865;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t866;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t866;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t867;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t867;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t868;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t868;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t869;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t869;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t870;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t870;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t871;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t871;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t872;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t872;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t873;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t873;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t874;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t874;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t875;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t875;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t876;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t876;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t877;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t877;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t878;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t878;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t879;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t879;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t880;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t880;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t881;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t881;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t882;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t882;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t883;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t883;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t884;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t884;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t885;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t885;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t886;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t886;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t887;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t887;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t888;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t888;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t889;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t889;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t890;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t890;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t891;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t891;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t892;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t892;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t893;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t893;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t894;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t894;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t895;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t895;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t896;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t896;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t897;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t897;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t898;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t898;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t899;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t899;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t900;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t900;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t901;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t901;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t902;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t902;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t903;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t903;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t904;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t904;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t905;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t905;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t906;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t906;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t907;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t907;
```
