# Devirtualized pseudocode — chain bdll_1803d4c2b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d4c2b` |
| seed | `0xdc1ab8709bfcd500` |
| insns_emulated | `3919` |
| expected_insns | `588` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x803ab25bd785ee88` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1252 |
| raw mem_writes | 6770 |
| stmts after lifting | 3056 |
| constant-only writes before fold | 1462 |
| constant-only writes after fold  | 1462 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 1032 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x7486b713cc32d272
   rcx = 0xc2601627303390f5
   rdx = 0x2400000000000000
   r12 = 0x697a9d5e9e64b93e
   r13 = 0x88996c83279146aa
   rsp = 0x7fff001fef78
   rip = 0x803ab25bd785ee8a
```

## CSE common sub-expressions

```
    t1 = (v3267 ^ v3265)
    t2 = (v3269 * v3265)
    t3 = (v3280 >> 0x3c)
    t4 = (v3289 >> 0x20)
    t5 = (v3291 >> (zext<64>(extract<7:0>(v3282)) & 0x3f))
    t6 = (v3298 ^ v3276)
    t7 = (v3305 * v3265)
    t8 = (v3318 ^ v3316)
    t9 = (v3320 * v3316)
   t10 = (v3331 >> 0x3c)
   t11 = (v3340 >> 0x20)
   t12 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
   t13 = (v3349 ^ v3327)
   t14 = (v3356 * v3316)
   t15 = (v3312 ^ v3363)
   t16 = (v3374 ^ v3367)
   t17 = (v3398 ^ v3396)
   t18 = (v3400 * v3396)
   t19 = (v3411 >> 0x3c)
   t20 = (v3420 >> 0x20)
   t21 = (v3422 >> (zext<64>(extract<7:0>(v3413)) & 0x3f))
   t22 = (v3429 ^ v3407)
   t23 = (v3436 * v3396)
   t24 = (v3443 ^ v3363)
   t25 = (v3456 ^ v3454)
   t26 = (v3458 * v3454)
   t27 = (v3469 >> 0x3c)
   t28 = (v3478 >> 0x20)
   t29 = (v3480 >> (zext<64>(extract<7:0>(v3471)) & 0x3f))
   t30 = (v3494 ^ v3447)
   t31 = (v3487 ^ v3465)
   t32 = (v3516 * v3454)
   t33 = (v3523 ^ v3363)
   t34 = (v3534 ^ v3527)
   t35 = (v3588 | v3383)
   t36 = (v3590 | v3536)
   t37 = concat(0x0, ((v3609 == 1) ? 0x1 : 0x0))
   t38 = (v3617 ^ v3615)
   t39 = (v3619 * v3615)
   t40 = (v3630 >> 0x3c)
   t41 = (v3639 >> 0x20)
   t42 = (v3641 >> (zext<64>(extract<7:0>(v3632)) & 0x3f))
   t43 = zext<?>(v3657)
   t44 = (v3648 ^ v3626)
   t45 = (v3676 * v3615)
   t46 = (v3683 ^ v3363)
   t47 = (v3713 - v3705)
   t48 = (v3723 + v3715)
   t49 = (v3725 * v3658)
   t50 = concat(extract<63:8>(v3363), 0x1)
   t51 = (v3733 + v3705)
   t52 = (v3763 ^ v3761)
   t53 = (v3765 * v3761)
   t54 = (v3776 >> 0x3c)
   t55 = (v3785 >> 0x20)
   t56 = (v3787 >> (zext<64>(extract<7:0>(v3778)) & 0x3f))
   t57 = (v3803 ^ v3801)
   t58 = (v3805 * v3801)
   t59 = (v3816 >> 0x3c)
   t60 = (v3825 >> 0x20)
   t61 = (v3827 >> (zext<64>(extract<7:0>(v3818)) & 0x3f))
   t62 = (v3794 ^ v3772)
   t63 = (v3841 * v3761)
   t64 = (v3834 ^ v3812)
   t65 = (v3852 * v3801)
   t66 = (v3848 ^ v3859)
   t67 = (v3870 ^ v3863)
   t68 = (v3881 ^ v3879)
   t69 = (v3883 * v3879)
   t70 = (v3894 >> 0x3c)
   t71 = (v3903 >> 0x20)
   t72 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t73 = (v3912 ^ v3890)
   t74 = (v3919 * v3879)
   t75 = (v3926 ^ v3859)
   t76 = (v3937 ^ v3930)
   t77 = (v3955 - v3751)
   t78 = (v3939 | v3872)
   t79 = concat(extract<63:8>(v3872), ((v3987 == 1) ? 0x1 : 0x0))
   t80 = (v3993 ^ v3991)
   t81 = (v3995 * v3991)
   t82 = (v4006 >> 0x3c)
   t83 = (v4015 >> 0x20)
   t84 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t85 = (v4024 ^ v4002)
   t86 = (v4031 * v3991)
   t87 = concat(extract<63:8>(v3872), (((v3987 == 1) ? 0x1 : 0x0) & 0x1))
   t88 = (v4038 ^ v3859)
   t89 = concat(0x0, ((v4071 == 1) ? 0x1 : 0x0))
   t90 = (v3759 ^ v4077)
   t91 = (v4079 * v4077)
   t92 = (v4090 >> 0x3c)
   t93 = (v4099 >> 0x20)
   t94 = (v4101 >> (zext<64>(extract<7:0>(v4092)) & 0x3f))
   t95 = zext<?>(v4116)
   t96 = zext<?>(v4119)
   t97 = (v4108 ^ v4086)
   t98 = (v4138 * v4077)
   t99 = (v4145 ^ v3859)
  t100 = (v4167 - v3751)
  t101 = (v4169 - v3978)
  t102 = (v4185 + v4177)
  t103 = (v4187 * v4120)
  t104 = (v4231 ^ v4229)
  t105 = (v4233 * v4229)
  t106 = (v4244 >> 0x3c)
  t107 = (v4253 >> 0x20)
  t108 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
  t109 = (v4262 ^ v4240)
  t110 = (v4278 ^ v4276)
  t111 = (v4280 * v4276)
  t112 = (v4291 >> 0x3c)
  t113 = (v4300 >> 0x20)
  t114 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
  t115 = (v4269 * v4229)
  t116 = (v4309 ^ v4287)
  t117 = (v4320 * v4276)
  t118 = (v4316 ^ v4327)
  t119 = (v4340 ^ v4338)
  t120 = (v4342 * v4338)
  t121 = (v4353 >> 0x3c)
  t122 = (v4362 >> 0x20)
  t123 = (v4364 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
  t124 = (v4378 ^ v4331)
  t125 = (v4371 ^ v4349)
  t126 = (v4387 * v4338)
  t127 = (v4394 ^ v4327)
  t128 = (v4405 ^ v4398)
  t129 = (v4407 | v4380)
  t130 = (v4423 ^ v4421)
  t131 = (v4425 * v4421)
  t132 = (v4436 >> 0x3c)
  t133 = (v4445 >> 0x20)
  t134 = (v4447 >> (zext<64>(extract<7:0>(v4438)) & 0x3f))
  t135 = (v4454 ^ v4432)
  t136 = (v4461 * v4421)
  t137 = (v4468 ^ v4327)
  t138 = (v4479 ^ v4472)
  t139 = (v4195 + v3978)
  t140 = (v4497 + v3751)
  t141 = (v4507 - v4499)
  t142 = (v4481 | v4414)
  t143 = concat(0x0, ((v4535 == 1) ? 0x1 : 0x0))
  t144 = (v4541 ^ v4539)
  t145 = (v4543 * v4539)
  t146 = (v4554 >> 0x3c)
  t147 = (v4563 >> 0x20)
  t148 = (v4565 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
  t149 = zext<?>(v4579)
  t150 = (v4572 ^ v4550)
  t151 = (v4587 * v4539)
  t152 = (v4594 ^ v4327)
  t153 = (v4598 - v3751)
  t154 = (v4605 - v3978)
  t155 = (v4613 - v4195)
  t156 = (v4621 - v4519)
  t157 = (v4637 + v4629)
  t158 = (v4499 + v4647)
  t159 = (v4660 + v4519)
  t160 = (v4676 + v4668)
  t161 = (v4639 * v4580)
  t162 = (v4678 + v4686)
  t163 = (v4732 | v3658)
  t164 = (v4734 | v4723)
  t165 = (v4711 ^ v4748)
  t166 = (v4757 - v4750)
  t167 = (v4771 * v4759)
  t168 = (v4580 | v4517)
  t169 = (v4791 - v4750)
  t170 = (v4750 + v4778)
  t171 = (v4798 - v4778)
  t172 = (v4822 + v4814)
  t173 = (v4824 * v4782)
  t174 = (v4832 + v4806)
  t175 = (v4904 - v3051)
  t176 = (v4857 - v4918)
  t177 = (v4926 * v4741)
  t178 = (v4896 ^ v4748)
  t179 = (v4938 - v4918)
  t180 = (v4945 - v4934)
  t181 = (v4934 + v4918)
  t182 = (v4953 * v4782)
  t183 = (v4961 + v4969)
  t184 = (v4992 ^ v4748)
  t185 = (v5025 * v4741)
  t186 = (v5037 - v5033)
  t187 = (v5045 * v4782)
  t188 = (v5053 + v5061)
  t189 = (v4861 - v5077)
  t190 = (v5092 + v5084)
  t191 = (v5102 | v3376)
  t192 = (v5104 | v3496)
  t193 = concat(extract<63:8>(v5124), ((v5129 == 0) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v5124), (((v5129 == 0) ? 0x1 : 0x0) & 0xa8))
  t195 = (v5158 | v4719)
  t196 = zext<?>(v5170)
  t197 = (v5171 | v4730)
  t198 = (v5173 | v5160)
  t199 = (v5180 * v5094)
  t200 = (v5193 + v5187)
  t201 = (v5238 | v5240)
  t202 = (v5257 * v5242)
  t203 = (v5242 | v4730)
  t204 = (v5271 | v5160)
  t205 = (v5278 | v5231)
  t206 = (v4748 - v4994)
  t207 = (v5285 * v5292)
  t208 = (v5300 + v4994)
  t209 = (v5323 + v3687)
  t210 = (v5325 * v5240)
  t211 = (v5333 + v5346)
  t212 = (v5339 - v5348)
  t213 = (v5364 + v5356)
  t214 = (v5374 + v5348)
  t215 = (v5167 | v5269)
  t216 = (v5366 * v5384)
  t217 = (v5376 + v5391)
  t218 = (v5414 + v4149)
  t219 = (v5416 * v5269)
  t220 = (v5442 + v5424)
  t221 = -(v5265)
  t222 = (v5483 + v5475)
  t223 = (v5485 * v5384)
  t224 = (v5475 - v5493)
  t225 = (v5505 + v5497)
  t226 = (v5507 * v4782)
  t227 = (v5519 + v5265)
  t228 = (v5527 + v5493)
  t229 = (v5535 + v5515)
  t230 = (v5551 + v5543)
  t231 = (v5553 + v4690)
  t232 = zext<?>(v5717)
  t233 = (v5726 * v5724)
  t234 = (v5732 >> 0x20)
  t235 = (v5741 >> 0x3c)
  t236 = (v5734 >> (zext<64>(extract<7:0>(v5743)) & 0x3f))
  t237 = (v5750 ^ v5728)
  t238 = (v5757 * v5724)
  t239 = (v5764 ^ v5722)
  t240 = (v5777 * v5768)
  t241 = (v5783 ^ v5779)
  t242 = (v6555 ^ v6553)
  t243 = (v6559 * v6553)
  t244 = (v6570 >> 0x3c)
  t245 = (v6579 >> 0x20)
  t246 = (v6581 >> (zext<64>(extract<7:0>(v6572)) & 0x3f))
  t247 = (v6588 ^ v6566)
  t248 = (v6595 * v6553)
  t249 = (v6608 ^ v6606)
  t250 = (v6610 * v6606)
  t251 = (v6621 >> 0x3c)
  t252 = (v6630 >> 0x20)
  t253 = (v6632 >> (zext<64>(extract<7:0>(v6623)) & 0x3f))
  t254 = (v6639 ^ v6617)
  t255 = (v6646 * v6606)
  t256 = (v6602 ^ v6653)
  t257 = (v6557 ^ v6666)
  t258 = (v6670 * v6666)
  t259 = (v6681 >> 0x3c)
  t260 = (v6690 >> 0x20)
  t261 = (v6692 >> (zext<64>(extract<7:0>(v6683)) & 0x3f))
  t262 = (v6664 + v6657)
  t263 = (v6699 ^ v6677)
  t264 = (v6714 * v6666)
  t265 = (v6721 ^ v6653)
  t266 = (v6732 ^ v6725)
  t267 = concat(0x0, ((v6746 == 0) ? 0x1 : 0x0))
  t268 = (v6763 ^ v6761)
  t269 = (v6776 * v6761)
  t270 = (v6787 >> 0x3c)
  t271 = (v6796 >> 0x20)
  t272 = (v6798 >> (zext<64>(extract<7:0>(v6789)) & 0x3f))
  t273 = (v6805 ^ v6783)
  t274 = (v6814 * v6761)
  t275 = (v6821 ^ v6653)
  t276 = (v6832 ^ v6825)
  t277 = concat(0x0, ((v6846 == 0) ? 0x1 : 0x0))
  t278 = (v6841 | v6741)
  t279 = concat(0x0, ((v6873 == 1) ? 0x1 : 0x0))
  t280 = (v6879 ^ v6877)
  t281 = (v6881 * v6877)
  t282 = (v6892 >> 0x3c)
  t283 = (v6901 >> 0x20)
  t284 = (v6903 >> (zext<64>(extract<7:0>(v6894)) & 0x3f))
  t285 = (v6910 ^ v6888)
  t286 = (v6919 * v6877)
  t287 = (v6926 ^ v6653)
  t288 = concat(0x0, ((v6952 == 0) ? 0x1 : 0x0))
  t289 = concat(0x0, ((v6952 == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v6971)
  t291 = (v6706 * v6972)
  t292 = (v7029 ^ v7027)
  t293 = (v7031 * v7027)
  t294 = (v7042 >> 0x3c)
  t295 = (v7051 >> 0x20)
  t296 = (v7053 >> (zext<64>(extract<7:0>(v7044)) & 0x3f))
  t297 = (v7060 ^ v7038)
  t298 = (v7067 * v7027)
  t299 = (v7080 ^ v7078)
  t300 = (v7082 * v7078)
  t301 = (v7093 >> 0x3c)
  t302 = (v7102 >> 0x20)
  t303 = (v7104 >> (zext<64>(extract<7:0>(v7095)) & 0x3f))
  t304 = (v7111 ^ v7089)
  t305 = (v7118 * v7078)
  t306 = (v7074 ^ v7125)
  t307 = (v7136 ^ v7129)
  t308 = (v7160 ^ v7158)
  t309 = (v7162 * v7158)
  t310 = (v7173 >> 0x3c)
  t311 = (v7182 >> 0x20)
  t312 = (v7184 >> (zext<64>(extract<7:0>(v7175)) & 0x3f))
  t313 = (v7191 ^ v7169)
  t314 = (v7198 * v7158)
  t315 = (v7205 ^ v7125)
  t316 = (v7218 ^ v7216)
  t317 = (v7220 * v7216)
  t318 = (v7231 >> 0x3c)
  t319 = (v7240 >> 0x20)
  t320 = (v7242 >> (zext<64>(extract<7:0>(v7233)) & 0x3f))
  t321 = (v7256 ^ v7209)
  t322 = (v7249 ^ v7227)
  t323 = (v7278 * v7216)
  t324 = (v7285 ^ v7125)
  t325 = (v7296 ^ v7289)
  t326 = (v7336 - v6990)
  t327 = (v7350 | v7145)
  t328 = (v7352 | v7298)
  t329 = concat(0x0, ((v7371 == 1) ? 0x1 : 0x0))
  t330 = (v7379 ^ v7377)
  t331 = (v7381 * v7377)
  t332 = (v7392 >> 0x3c)
  t333 = (v7401 >> 0x20)
  t334 = (v7403 >> (zext<64>(extract<7:0>(v7394)) & 0x3f))
  t335 = (v7410 ^ v7388)
  t336 = (v7437 * v7377)
  t337 = (v7444 ^ v7125)
  t338 = (v7474 - v7466)
  t339 = (v7484 + v7476)
  t340 = concat(extract<63:8>(v7125), 0x0)
  t341 = (v7524 ^ v7522)
  t342 = (v7526 * v7522)
  t343 = (v7537 >> 0x3c)
  t344 = (v7546 >> 0x20)
  t345 = (v7548 >> (zext<64>(extract<7:0>(v7539)) & 0x3f))
  t346 = (v7564 ^ v7562)
  t347 = (v7566 * v7562)
  t348 = (v7577 >> 0x3c)
  t349 = (v7586 >> 0x20)
  t350 = (v7588 >> (zext<64>(extract<7:0>(v7579)) & 0x3f))
  t351 = (v7555 ^ v7533)
  t352 = (v7602 * v7522)
  t353 = (v7595 ^ v7573)
  t354 = (v7613 * v7562)
  t355 = (v7609 ^ v7620)
  t356 = (v7631 ^ v7624)
  t357 = (v7642 ^ v7640)
  t358 = (v7644 * v7640)
  t359 = (v7655 >> 0x3c)
  t360 = (v7664 >> 0x20)
  t361 = (v7666 >> (zext<64>(extract<7:0>(v7657)) & 0x3f))
  t362 = (v7673 ^ v7651)
  t363 = (v7680 * v7640)
  t364 = (v7687 ^ v7620)
  t365 = (v7698 ^ v7691)
  t366 = (v7716 - v7512)
  t367 = (v7700 | v7633)
  t368 = concat(extract<63:8>(v7633), ((v7748 == 1) ? 0x1 : 0x0))
  t369 = (v7754 ^ v7752)
  t370 = (v7756 * v7752)
  t371 = (v7767 >> 0x3c)
  t372 = (v7776 >> 0x20)
  t373 = (v7778 >> (zext<64>(extract<7:0>(v7769)) & 0x3f))
  t374 = (v7785 ^ v7763)
  t375 = (v7792 * v7752)
  t376 = concat(extract<63:8>(v7633), 0x0)
  t377 = (v7799 ^ v7620)
  t378 = concat(0x0, ((v7832 == 1) ? 0x1 : 0x0))
  t379 = (v7520 ^ v7838)
  t380 = (v7840 * v7838)
  t381 = (v7851 >> 0x3c)
  t382 = (v7860 >> 0x20)
  t383 = (v7862 >> (zext<64>(extract<7:0>(v7853)) & 0x3f))
  t384 = (v7869 ^ v7847)
  t385 = (v7896 * v7838)
  t386 = (v7903 ^ v7620)
  t387 = (v7925 - v7512)
  t388 = (v7943 + v7935)
  t389 = (v7989 ^ v7987)
  t390 = (v7991 * v7987)
  t391 = (v8002 >> 0x3c)
  t392 = (v8011 >> 0x20)
  t393 = (v8013 >> (zext<64>(extract<7:0>(v8004)) & 0x3f))
  t394 = (v8020 ^ v7998)
  t395 = (v8036 ^ v8034)
  t396 = (v8038 * v8034)
  t397 = (v8049 >> 0x3c)
  t398 = (v8058 >> 0x20)
  t399 = (v8060 >> (zext<64>(extract<7:0>(v8051)) & 0x3f))
  t400 = (v8027 * v7987)
  t401 = (v8067 ^ v8045)
  t402 = (v8078 * v8034)
  t403 = (v8074 ^ v8085)
  t404 = (v8098 ^ v8096)
  t405 = (v8100 * v8096)
  t406 = (v8111 >> 0x3c)
  t407 = (v8120 >> 0x20)
  t408 = (v8122 >> (zext<64>(extract<7:0>(v8113)) & 0x3f))
  t409 = (v8136 ^ v8089)
  t410 = (v8129 ^ v8107)
  t411 = (v8145 * v8096)
  t412 = (v8152 ^ v8085)
  t413 = (v8163 ^ v8156)
  t414 = (v8165 | v8138)
  t415 = (v8181 ^ v8179)
  t416 = (v8183 * v8179)
  t417 = (v8194 >> 0x3c)
  t418 = (v8203 >> 0x20)
  t419 = (v8205 >> (zext<64>(extract<7:0>(v8196)) & 0x3f))
  t420 = (v8212 ^ v8190)
  t421 = (v8219 * v8179)
  t422 = (v8226 ^ v8085)
  t423 = (v8237 ^ v8230)
  t424 = (v8265 - v8257)
  t425 = (v8239 | v8172)
  t426 = concat(0x0, ((v8293 == 1) ? 0x1 : 0x0))
  t427 = (v8299 ^ v8297)
  t428 = (v8301 * v8297)
  t429 = (v8312 >> 0x3c)
  t430 = (v8321 >> 0x20)
  t431 = (v8323 >> (zext<64>(extract<7:0>(v8314)) & 0x3f))
  t432 = (v8330 ^ v8308)
  t433 = (v8344 * v8297)
  t434 = (v8351 ^ v8085)
  t435 = (v8355 - v7512)
  t436 = (v8394 + v8386)
  t437 = (v8257 + v8404)
  t438 = (v8433 + v8425)
  t439 = (v8468 ^ v8505)
  t440 = -(v8507)
  t441 = (v8528 * v8516)
  t442 = (v8548 - v8507)
  t443 = (v8507 + v8535)
  t444 = (v8555 - v8535)
  t445 = (v8579 + v8571)
  t446 = (v8661 - v6812)
  t447 = (v8663 * v8526)
  t448 = (v8671 + v6812)
  t449 = (v8614 - v8675)
  t450 = (v8653 ^ v8505)
  t451 = (v8695 - v8675)
  t452 = (v8749 ^ v8505)
  t453 = (v8758 - v8760)
  t454 = (v8762 * v8526)
  t455 = (v8770 + v8760)
  t456 = (v8616 - v8774)
  t457 = (v6812 - v8774)
  t458 = (v8618 - v8834)
  t459 = (v8849 + v8841)
  t460 = (v8859 | v7138)
  t461 = (v8861 | v7258)
  t462 = concat(extract<63:8>(v8881), ((v8886 == 0) ? 0x1 : 0x0))
  t463 = concat(extract<63:8>(v8881), (((v8886 == 0) ? 0x1 : 0x0) | 0x1))
  t464 = concat(extract<63:8>(v8881), ((((v8886 == 0) ? 0x1 : 0x0) | 0x1) & 0x5f))
  t465 = zext<?>(v8927)
  t466 = (v8937 * v8851)
  t467 = (v8950 + v8944)
  t468 = (v8977 | v6954)
  t469 = (v8986 | v8979)
  t470 = (v9006 * v8526)
  t471 = (v9012 + v9008)
  t472 = (v8505 - v8751)
  t473 = (v9042 * v9049)
  t474 = (v9057 + v8751)
  t475 = (v9080 + v7448)
  t476 = (v9171 + v7907)
  t477 = (v9226 * v8526)
  t478 = (v9240 + v9232)
  t479 = (v9262 + v9254)
  t480 = (v9228 + v9187)
  t481 = (v9308 + v9300)
  t482 = (v9310 + v8447)
  t483 = (v9358 * v9538)
  t484 = (v9544 >> 0x20)
  t485 = (v9553 >> 0x3c)
  t486 = (v9546 >> (zext<64>(extract<7:0>(v9555)) & 0x3f))
  t487 = (v9562 ^ v9540)
  t488 = (v9573 * v9538)
  t489 = (v9580 ^ v9534)
  t490 = (v9571 * v9584)
  t491 = (v9629 ^ v9569)
  t492 = (v9640 | v9633)
  t493 = (v9649 * v9584)
  t494 = (v9655 ^ v9651)
  t495 = (v9664 * v9584)
  t496 = (v9670 ^ v9666)
  t497 = (v9657 + v9672)
  t498 = zext<?>(v9701)
  t499 = (v9699 << (zext<64>(extract<7:0>(v9672)) & 0x3f))
  t500 = (v9711 * v9584)
  t501 = (v9717 ^ v9534)
  t502 = (v9719 ^ v9713)
  t503 = (v9733 * v9584)
  t504 = (v9750 - v9735)
  t505 = extract<63:56>(v2059)
  t506 = extract<55:48>(v2059)
  t507 = extract<47:40>(v2059)
  t508 = extract<39:32>(v2059)
  t509 = extract<31:24>(v2059)
  t510 = extract<23:16>(v2059)
  t511 = extract<15:8>(v2059)
  t512 = extract<63:56>(v2050)
  t513 = extract<55:48>(v2050)
  t514 = extract<47:40>(v2050)
  t515 = extract<39:32>(v2050)
  t516 = extract<31:24>(v2050)
  t517 = extract<23:16>(v2050)
  t518 = extract<15:8>(v2050)
  t519 = extract<63:56>(v2056)
  t520 = extract<55:48>(v2056)
  t521 = extract<47:40>(v2056)
  t522 = extract<39:32>(v2056)
  t523 = extract<31:24>(v2056)
  t524 = extract<23:16>(v2056)
  t525 = extract<15:8>(v2056)
  t526 = extract<63:56>(v2048)
  t527 = extract<55:48>(v2048)
  t528 = extract<47:40>(v2048)
  t529 = extract<39:32>(v2048)
  t530 = extract<31:24>(v2048)
  t531 = extract<23:16>(v2048)
  t532 = extract<15:8>(v2048)
  t533 = extract<63:56>(v2049)
  t534 = extract<55:48>(v2049)
  t535 = extract<47:40>(v2049)
  t536 = extract<39:32>(v2049)
  t537 = extract<31:24>(v2049)
  t538 = extract<23:16>(v2049)
  t539 = extract<15:8>(v2049)
  t540 = extract<63:56>(v2055)
  t541 = extract<55:48>(v2055)
  t542 = extract<47:40>(v2055)
  t543 = extract<39:32>(v2055)
  t544 = extract<31:24>(v2055)
  t545 = extract<23:16>(v2055)
  t546 = extract<15:8>(v2055)
  t547 = extract<63:56>(v2054)
  t548 = extract<55:48>(v2054)
  t549 = extract<47:40>(v2054)
  t550 = extract<39:32>(v2054)
  t551 = extract<31:24>(v2054)
  t552 = extract<23:16>(v2054)
  t553 = extract<15:8>(v2054)
  t554 = extract<63:56>(v2051)
  t555 = extract<55:48>(v2051)
  t556 = extract<47:40>(v2051)
  t557 = extract<39:32>(v2051)
  t558 = extract<31:24>(v2051)
  t559 = extract<23:16>(v2051)
  t560 = extract<15:8>(v2051)
  t561 = extract<63:56>(v2247)
  t562 = extract<55:48>(v2247)
  t563 = extract<47:40>(v2247)
  t564 = extract<39:32>(v2247)
  t565 = extract<31:24>(v2247)
  t566 = extract<23:16>(v2247)
  t567 = extract<15:8>(v2247)
  t568 = extract<63:56>(v2058)
  t569 = extract<55:48>(v2058)
  t570 = extract<47:40>(v2058)
  t571 = extract<39:32>(v2058)
  t572 = extract<31:24>(v2058)
  t573 = extract<23:16>(v2058)
  t574 = extract<15:8>(v2058)
  t575 = extract<63:56>(v2053)
  t576 = extract<55:48>(v2053)
  t577 = extract<47:40>(v2053)
  t578 = extract<39:32>(v2053)
  t579 = extract<31:24>(v2053)
  t580 = extract<23:16>(v2053)
  t581 = extract<15:8>(v2053)
  t582 = extract<63:56>(v2057)
  t583 = extract<55:48>(v2057)
  t584 = extract<47:40>(v2057)
  t585 = extract<39:32>(v2057)
  t586 = extract<31:24>(v2057)
  t587 = extract<23:16>(v2057)
  t588 = extract<15:8>(v2057)
  t589 = extract<63:56>(v3376)
  t590 = extract<55:48>(v3376)
  t591 = extract<47:40>(v3376)
  t592 = extract<39:32>(v3376)
  t593 = extract<31:24>(v3376)
  t594 = extract<23:16>(v3376)
  t595 = extract<15:8>(v3376)
  t596 = extract<63:56>(v3496)
  t597 = extract<55:48>(v3496)
  t598 = extract<47:40>(v3496)
  t599 = extract<39:32>(v3496)
  t600 = extract<31:24>(v3496)
  t601 = extract<23:16>(v3496)
  t602 = extract<15:8>(v3496)
  t603 = extract<63:56>(v3536)
  t604 = extract<55:48>(v3536)
  t605 = extract<47:40>(v3536)
  t606 = extract<39:32>(v3536)
  t607 = extract<31:24>(v3536)
  t608 = extract<23:16>(v3536)
  t609 = extract<15:8>(v3536)
  t610 = (extract<31:0>(v3655) & 0x1)
  t611 = extract<63:56>(v3658)
  t612 = extract<55:48>(v3658)
  t613 = extract<47:40>(v3658)
  t614 = extract<39:32>(v3658)
  t615 = extract<31:24>(v3657)
  t616 = extract<23:16>(v3657)
  t617 = extract<15:8>(v3657)
  t618 = extract<63:56>(v3687)
  t619 = extract<55:48>(v3687)
  t620 = extract<47:40>(v3687)
  t621 = extract<39:32>(v3687)
  t622 = extract<31:24>(v3687)
  t623 = extract<23:16>(v3687)
  t624 = extract<15:8>(v3687)
  t625 = (v4049 - v4056)
  t626 = (((v3987 == 1) ? 0x1 : 0x0) & 0x1)
  t627 = zext<?>(v4115)
  t628 = (extract<31:0>(v4075) & v4116)
  t629 = extract<63:56>(v4120)
  t630 = extract<55:48>(v4120)
  t631 = extract<47:40>(v4120)
  t632 = extract<39:32>(v4120)
  t633 = extract<31:24>(v4119)
  t634 = extract<23:16>(v4119)
  t635 = extract<15:8>(v4119)
  t636 = extract<63:56>(v4149)
  t637 = extract<55:48>(v4149)
  t638 = extract<47:40>(v4149)
  t639 = extract<39:32>(v4149)
  t640 = extract<31:24>(v4149)
  t641 = extract<23:16>(v4149)
  t642 = extract<15:8>(v4149)
  t643 = (0x1 & extract<31:0>(v4537))
  t644 = extract<63:56>(v4690)
  t645 = extract<55:48>(v4690)
  t646 = extract<47:40>(v4690)
  t647 = extract<39:32>(v4690)
  t648 = extract<31:24>(v4690)
  t649 = extract<23:16>(v4690)
  t650 = extract<15:8>(v4690)
  t651 = extract<63:56>(v4836)
  t652 = extract<55:48>(v4836)
  t653 = extract<47:40>(v4836)
  t654 = extract<39:32>(v4836)
  t655 = extract<31:24>(v4836)
  t656 = extract<23:16>(v4836)
  t657 = extract<15:8>(v4836)
  t658 = extract<63:56>(v4973)
  t659 = extract<55:48>(v4973)
  t660 = extract<47:40>(v4973)
  t661 = extract<39:32>(v4973)
  t662 = extract<31:24>(v4973)
  t663 = extract<23:16>(v4973)
  t664 = extract<15:8>(v4973)
  t665 = extract<63:56>(v5065)
  t666 = extract<55:48>(v5065)
  t667 = extract<47:40>(v5065)
  t668 = extract<39:32>(v5065)
  t669 = extract<31:24>(v5065)
  t670 = extract<23:16>(v5065)
  t671 = extract<15:8>(v5065)
  t672 = (((v5129 == 0) ? 0x1 : 0x0) & 0xa8)
  t673 = zext<?>(v5169)
  t674 = extract<63:56>(v5201)
  t675 = extract<55:48>(v5201)
  t676 = extract<47:40>(v5201)
  t677 = extract<39:32>(v5201)
  t678 = extract<31:24>(v5201)
  t679 = extract<23:16>(v5201)
  t680 = extract<15:8>(v5201)
  t681 = extract<63:56>(v5304)
  t682 = extract<55:48>(v5304)
  t683 = extract<47:40>(v5304)
  t684 = extract<39:32>(v5304)
  t685 = extract<31:24>(v5304)
  t686 = extract<23:16>(v5304)
  t687 = extract<15:8>(v5304)
  t688 = extract<63:56>(v5395)
  t689 = extract<55:48>(v5395)
  t690 = extract<47:40>(v5395)
  t691 = extract<39:32>(v5395)
  t692 = extract<31:24>(v5395)
  t693 = extract<23:16>(v5395)
  t694 = extract<15:8>(v5395)
  t695 = extract<63:56>(v5450)
  t696 = extract<55:48>(v5450)
  t697 = extract<47:40>(v5450)
  t698 = extract<39:32>(v5450)
  t699 = extract<31:24>(v5450)
  t700 = extract<23:16>(v5450)
  t701 = extract<15:8>(v5450)
  t702 = extract<63:56>(v5637)
  t703 = extract<55:48>(v5637)
  t704 = extract<47:40>(v5637)
  t705 = extract<39:32>(v5637)
  t706 = extract<31:24>(v5637)
  t707 = extract<23:16>(v5637)
  t708 = extract<15:8>(v5637)
  t709 = extract<63:56>(v5595)
  t710 = extract<55:48>(v5595)
  t711 = extract<47:40>(v5595)
  t712 = extract<39:32>(v5595)
  t713 = extract<31:24>(v5595)
  t714 = extract<23:16>(v5595)
  t715 = extract<15:8>(v5595)
  t716 = extract<63:56>(v5629)
  t717 = extract<55:48>(v5629)
  t718 = extract<47:40>(v5629)
  t719 = extract<39:32>(v5629)
  t720 = extract<31:24>(v5629)
  t721 = extract<23:16>(v5629)
  t722 = extract<15:8>(v5629)
  t723 = extract<31:0>(v5601)
  t724 = extract<63:56>(v5813)
  t725 = extract<55:48>(v5813)
  t726 = extract<47:40>(v5813)
  t727 = extract<39:32>(v5813)
  t728 = extract<31:24>(v5813)
  t729 = extract<23:16>(v5813)
  t730 = extract<15:8>(v5813)
  t731 = extract<63:56>(v5800)
  t732 = extract<55:48>(v5800)
  t733 = extract<47:40>(v5800)
  t734 = extract<39:32>(v5800)
  t735 = extract<31:24>(v5800)
  t736 = extract<23:16>(v5800)
  t737 = extract<15:8>(v5800)
  t738 = extract<63:56>(v5884)
  t739 = extract<55:48>(v5884)
  t740 = extract<47:40>(v5884)
  t741 = extract<39:32>(v5884)
  t742 = extract<31:24>(v5884)
  t743 = extract<23:16>(v5884)
  t744 = extract<15:8>(v5884)
  t745 = extract<63:56>(v5810)
  t746 = extract<55:48>(v5810)
  t747 = extract<47:40>(v5810)
  t748 = extract<39:32>(v5810)
  t749 = extract<31:24>(v5810)
  t750 = extract<23:16>(v5810)
  t751 = extract<15:8>(v5810)
  t752 = extract<63:56>(v5743)
  t753 = extract<55:48>(v5743)
  t754 = extract<47:40>(v5743)
  t755 = extract<39:32>(v5743)
  t756 = extract<31:24>(v5743)
  t757 = extract<23:16>(v5743)
  t758 = extract<15:8>(v5743)
  t759 = extract<63:56>(v5722)
  t760 = extract<55:48>(v5722)
  t761 = extract<47:40>(v5722)
  t762 = extract<39:32>(v5722)
  t763 = extract<31:24>(v5722)
  t764 = extract<23:16>(v5722)
  t765 = extract<15:8>(v5722)
  t766 = extract<63:56>(v5617)
  t767 = extract<55:48>(v5617)
  t768 = extract<47:40>(v5617)
  t769 = extract<39:32>(v5617)
  t770 = extract<31:24>(v5617)
  t771 = extract<23:16>(v5617)
  t772 = extract<15:8>(v5617)
  t773 = extract<63:56>(v5621)
  t774 = extract<55:48>(v5621)
  t775 = extract<47:40>(v5621)
  t776 = extract<39:32>(v5621)
  t777 = extract<31:24>(v5621)
  t778 = extract<23:16>(v5621)
  t779 = extract<15:8>(v5621)
  t780 = extract<63:56>(v6011)
  t781 = extract<55:48>(v6011)
  t782 = extract<47:40>(v6011)
  t783 = extract<39:32>(v6011)
  t784 = extract<31:24>(v6011)
  t785 = extract<23:16>(v6011)
  t786 = extract<15:8>(v6011)
  t787 = extract<63:56>(v5718)
  t788 = extract<55:48>(v5718)
  t789 = extract<47:40>(v5718)
  t790 = extract<39:32>(v5718)
  t791 = extract<31:24>(v5601)
  t792 = extract<23:16>(v5601)
  t793 = extract<15:8>(v5601)
  t794 = extract<63:56>(v6008)
  t795 = extract<55:48>(v6008)
  t796 = extract<47:40>(v6008)
  t797 = extract<39:32>(v6008)
  t798 = extract<31:24>(v6008)
  t799 = extract<23:16>(v6008)
  t800 = extract<15:8>(v6008)
  t801 = extract<63:56>(v5816)
  t802 = extract<55:48>(v5816)
  t803 = extract<47:40>(v5816)
  t804 = extract<39:32>(v5816)
  t805 = extract<31:24>(v5816)
  t806 = extract<23:16>(v5816)
  t807 = extract<15:8>(v5816)
  t808 = extract<63:56>(v5641)
  t809 = extract<55:48>(v5641)
  t810 = extract<47:40>(v5641)
  t811 = extract<39:32>(v5641)
  t812 = extract<31:24>(v5641)
  t813 = extract<23:16>(v5641)
  t814 = extract<15:8>(v5641)
  t815 = extract<63:56>(v6172)
  t816 = extract<55:48>(v6172)
  t817 = extract<47:40>(v6172)
  t818 = extract<39:32>(v6172)
  t819 = extract<31:24>(v6172)
  t820 = extract<23:16>(v6172)
  t821 = extract<15:8>(v6172)
  t822 = extract<63:56>(v5651)
  t823 = extract<55:48>(v5651)
  t824 = extract<47:40>(v5651)
  t825 = extract<39:32>(v5651)
  t826 = extract<31:24>(v5651)
  t827 = extract<23:16>(v5651)
  t828 = extract<15:8>(v5651)
  t829 = extract<63:56>(v6668)
  t830 = extract<55:48>(v6668)
  t831 = extract<47:40>(v6668)
  t832 = extract<39:32>(v6668)
  t833 = extract<31:24>(v6668)
  t834 = extract<23:16>(v6668)
  t835 = extract<15:8>(v6668)
  t836 = (v6930 - v6937)
  t837 = (extract<31:0>(v6969) & extract<31:0>(v6875))
  t838 = extract<63:56>(v6972)
  t839 = extract<55:48>(v6972)
  t840 = extract<47:40>(v6972)
  t841 = extract<39:32>(v6972)
  t842 = extract<31:24>(v6971)
  t843 = extract<23:16>(v6971)
  t844 = extract<15:8>(v6971)
  t845 = extract<63:56>(v7138)
  t846 = extract<55:48>(v7138)
  t847 = extract<47:40>(v7138)
  t848 = extract<39:32>(v7138)
  t849 = extract<31:24>(v7138)
  t850 = extract<23:16>(v7138)
  t851 = extract<15:8>(v7138)
  t852 = extract<63:56>(v7258)
  t853 = extract<55:48>(v7258)
  t854 = extract<47:40>(v7258)
  t855 = extract<39:32>(v7258)
  t856 = extract<31:24>(v7258)
  t857 = extract<23:16>(v7258)
  t858 = extract<15:8>(v7258)
  t859 = extract<63:56>(v7298)
  t860 = extract<55:48>(v7298)
  t861 = extract<47:40>(v7298)
  t862 = extract<39:32>(v7298)
  t863 = extract<31:24>(v7298)
  t864 = extract<23:16>(v7298)
  t865 = extract<15:8>(v7298)
  t866 = extract<63:56>(v7448)
  t867 = extract<55:48>(v7448)
  t868 = extract<47:40>(v7448)
  t869 = extract<39:32>(v7448)
  t870 = extract<31:24>(v7448)
  t871 = extract<23:16>(v7448)
  t872 = extract<15:8>(v7448)
  t873 = (v7810 - v7817)
  t874 = extract<63:56>(v7907)
  t875 = extract<55:48>(v7907)
  t876 = extract<47:40>(v7907)
  t877 = extract<39:32>(v7907)
  t878 = extract<31:24>(v7907)
  t879 = extract<23:16>(v7907)
  t880 = extract<15:8>(v7907)
  t881 = extract<63:56>(v8447)
  t882 = extract<55:48>(v8447)
  t883 = extract<47:40>(v8447)
  t884 = extract<39:32>(v8447)
  t885 = extract<31:24>(v8447)
  t886 = extract<23:16>(v8447)
  t887 = extract<15:8>(v8447)
  t888 = extract<63:56>(v8593)
  t889 = extract<55:48>(v8593)
  t890 = extract<47:40>(v8593)
  t891 = extract<39:32>(v8593)
  t892 = extract<31:24>(v8593)
  t893 = extract<23:16>(v8593)
  t894 = extract<15:8>(v8593)
  t895 = extract<63:56>(v8730)
  t896 = extract<55:48>(v8730)
  t897 = extract<47:40>(v8730)
  t898 = extract<39:32>(v8730)
  t899 = extract<31:24>(v8730)
  t900 = extract<23:16>(v8730)
  t901 = extract<15:8>(v8730)
  t902 = extract<63:56>(v8822)
  t903 = extract<55:48>(v8822)
  t904 = extract<47:40>(v8822)
  t905 = extract<39:32>(v8822)
  t906 = extract<31:24>(v8822)
  t907 = extract<23:16>(v8822)
  t908 = extract<15:8>(v8822)
  t909 = ((((v8886 == 0) ? 0x1 : 0x0) | 0x1) & 0x5f)
  t910 = zext<?>(v8926)
  t911 = extract<63:56>(v8958)
  t912 = extract<55:48>(v8958)
  t913 = extract<47:40>(v8958)
  t914 = extract<39:32>(v8958)
  t915 = extract<31:24>(v8958)
  t916 = extract<23:16>(v8958)
  t917 = extract<15:8>(v8958)
  t918 = extract<63:56>(v9061)
  t919 = extract<55:48>(v9061)
  t920 = extract<47:40>(v9061)
  t921 = extract<39:32>(v9061)
  t922 = extract<31:24>(v9061)
  t923 = extract<23:16>(v9061)
  t924 = extract<15:8>(v9061)
  t925 = extract<63:56>(v9374)
  t926 = extract<55:48>(v9374)
  t927 = extract<47:40>(v9374)
  t928 = extract<39:32>(v9374)
  t929 = extract<31:24>(v9374)
  t930 = extract<23:16>(v9374)
  t931 = extract<15:8>(v9374)
  t932 = extract<63:56>(v9378)
  t933 = extract<55:48>(v9378)
  t934 = extract<47:40>(v9378)
  t935 = extract<39:32>(v9378)
  t936 = extract<31:24>(v9378)
  t937 = extract<23:16>(v9378)
  t938 = extract<15:8>(v9378)
  t939 = extract<63:56>(v9398)
  t940 = extract<55:48>(v9398)
  t941 = extract<47:40>(v9398)
  t942 = extract<39:32>(v9398)
  t943 = extract<31:24>(v9398)
  t944 = extract<23:16>(v9398)
  t945 = extract<15:8>(v9398)
  t946 = extract<63:56>(v9394)
  t947 = extract<55:48>(v9394)
  t948 = extract<47:40>(v9394)
  t949 = extract<39:32>(v9394)
  t950 = extract<31:24>(v9394)
  t951 = extract<23:16>(v9394)
  t952 = extract<15:8>(v9394)
  t953 = extract<63:56>(v9352)
  t954 = extract<55:48>(v9352)
  t955 = extract<47:40>(v9352)
  t956 = extract<39:32>(v9352)
  t957 = extract<31:24>(v9352)
  t958 = extract<23:16>(v9352)
  t959 = extract<15:8>(v9352)
  t960 = extract<63:56>(v9408)
  t961 = extract<55:48>(v9408)
  t962 = extract<47:40>(v9408)
  t963 = extract<39:32>(v9408)
  t964 = extract<31:24>(v9408)
  t965 = extract<23:16>(v9408)
  t966 = extract<15:8>(v9408)
  t967 = extract<63:56>(v9386)
  t968 = extract<55:48>(v9386)
  t969 = extract<47:40>(v9386)
  t970 = extract<39:32>(v9386)
  t971 = extract<31:24>(v9386)
  t972 = extract<23:16>(v9386)
  t973 = extract<15:8>(v9386)
  t974 = (v9642 - v9657)
  t975 = extract<63:56>(v9368)
  t976 = extract<55:48>(v9368)
  t977 = extract<47:40>(v9368)
  t978 = extract<39:32>(v9368)
  t979 = extract<31:24>(v9368)
  t980 = extract<23:16>(v9368)
  t981 = extract<15:8>(v9368)
  t982 = extract<31:0>(v9672)
  t983 = extract<63:56>(v9672)
  t984 = extract<55:48>(v9672)
  t985 = extract<47:40>(v9672)
  t986 = extract<39:32>(v9672)
  t987 = extract<31:24>(v9672)
  t988 = extract<23:16>(v9672)
  t989 = extract<15:8>(v9672)
  t990 = extract<7:0>(v9735)
  t991 = (0x2 * extract<7:0>(v9735))
  t992 = (0x3 * extract<7:0>(v9735))
  t993 = (0x4 * extract<7:0>(v9735))
  t994 = (0x5 * extract<7:0>(v9735))
  t995 = (0x6 * extract<7:0>(v9735))
  t996 = (0x7 * extract<7:0>(v9735))
  t997 = (0x8 * extract<7:0>(v9735))
  t998 = (0x9 * extract<7:0>(v9735))
  t999 = (0xa * extract<7:0>(v9735))
  t1000 = (0xb * extract<7:0>(v9735))
  t1001 = (0xc * extract<7:0>(v9735))
  t1002 = (0xd * extract<7:0>(v9735))
  t1003 = (0xe * extract<7:0>(v9735))
  t1004 = (0xf * extract<7:0>(v9735))
  t1005 = (0x10 * extract<7:0>(v9735))
  t1006 = (0x11 * extract<7:0>(v9735))
  t1007 = (0x12 * extract<7:0>(v9735))
  t1008 = (0x13 * extract<7:0>(v9735))
  t1009 = (0x14 * extract<7:0>(v9735))
  t1010 = (0x15 * extract<7:0>(v9735))
  t1011 = (0x16 * extract<7:0>(v9735))
  t1012 = (0x17 * extract<7:0>(v9735))
  t1013 = (0x18 * extract<7:0>(v9735))
  t1014 = (0x19 * extract<7:0>(v9735))
  t1015 = (0x1a * extract<7:0>(v9735))
  t1016 = (0x1b * extract<7:0>(v9735))
  t1017 = (0x1c * extract<7:0>(v9735))
  t1018 = (0x1d * extract<7:0>(v9735))
  t1019 = (0x1e * extract<7:0>(v9735))
  t1020 = (0x1f * extract<7:0>(v9735))
  t1021 = (0x20 * extract<7:0>(v9735))
  t1022 = (0x21 * extract<7:0>(v9735))
  t1023 = (0x22 * extract<7:0>(v9735))
  t1024 = (0x23 * extract<7:0>(v9735))
  t1025 = (0x24 * extract<7:0>(v9735))
  t1026 = (0x25 * extract<7:0>(v9735))
  t1027 = (0x26 * extract<7:0>(v9735))
  t1028 = (0x27 * extract<7:0>(v9735))
  t1029 = (0x28 * extract<7:0>(v9735))
  t1030 = (0x29 * extract<7:0>(v9735))
  t1031 = (0x2a * extract<7:0>(v9735))
  t1032 = (0x2b * extract<7:0>(v9735))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812e1038: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f00261: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180f00273: mov rdx, rcx
    rdx = v2790;

    // 0x180f00276: mov r8, rcx
    r8 = v2790;

    // 0x180f00279: xor rdx, rax
    rdx = v2792;

    // 0x180f00280: mov rcx, rdx
    rcx = v2805;

    // 0x180f00287: mov rsi, rdx
    rsi = v2805;

    // 0x180f002a2: mov rdi, r8
    rdi = v2796;

    // 0x180f002a5: xor rdi, rax
    rdi = v2845;

    // 0x180f002ac: mov rcx, rdi
    rcx = v2856;

    // 0x180f002b3: mov rdx, rdi
    rdx = v2856;

    // 0x180f002db: mov r10, r8
    r10 = v2796;

    // 0x180f002de: xor r8, rdi
    r8 = v2905;

    // 0x180f002e5: mov rcx, r8
    rcx = v2916;

    // 0x180f002ec: mov r9, r8
    r9 = v2916;

    // 0x180f00327: mov r8, r10
    r8 = v2907;

    // 0x180f0032f: xor r8, rsi
    r8 = v3000;

    // 0x180f00336: mov rcx, r8
    rcx = v3022;

    // 0x180f0033d: mov r9, r8
    r9 = v3022;

    // 0x180f00347: mov rbp, qword ptr [r12 + 8]
    rbp = v2059;

    // 0x180f00384: mov r8, r10
    r8 = v2907;

    // 0x180f00387: xor r8, rdi
    r8 = v3116;

    // 0x180f0038e: mov rcx, r8
    rcx = v3127;

    // 0x180f00395: mov r9, r8
    r9 = v3127;

    // 0x180f0039f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180f00409: mov r8, rbp
    r8 = v3051;

    // 0x180f0040c: xor r8, rsi
    r8 = t1;

    // 0x180f0040f: imul r8, rsi
    r8 = t2;

    // 0x180f00413: mov rcx, r8
    rcx = v3276;

    // 0x180f00416: shr rcx, 0x3c
    rcx = t3;

    // 0x180f0041a: mov rdi, r8
    rdi = v3276;

    // 0x180f0041d: shr rdi, 0x20
    rdi = t4;

    // 0x180f00421: shr rdi, cl
    rdi = t5;

    // 0x180f00424: xor rdi, r8
    rdi = t6;

    // 0x180f00427: imul rdi, rsi
    rdi = t7;

    // 0x180f00435: mov r9, rbp
    r9 = v3051;

    // 0x180f00438: xor r9, r8
    r9 = t8;

    // 0x180f0043b: imul r9, r8
    r9 = t9;

    // 0x180f0043f: mov rcx, r9
    rcx = v3327;

    // 0x180f00442: shr rcx, 0x3c
    rcx = t10;

    // 0x180f00446: mov rsi, r9
    rsi = v3327;

    // 0x180f00449: shr rsi, 0x20
    rsi = t11;

    // 0x180f0044d: shr rsi, cl
    rsi = t12;

    // 0x180f00450: xor rsi, r9
    rsi = t13;

    // 0x180f00453: imul rsi, r8
    rsi = t14;

    // 0x180f00457: xor rdi, rsi
    rdi = t15;

    // 0x180f00464: xor rcx, rdi
    rcx = t16;

    // 0x180f00467: mov r11, rcx
    r11 = v3376;

    // 0x180f00479: mov r8, rbp
    r8 = v3051;

    // 0x180f0047c: xor r8, rdi
    r8 = t17;

    // 0x180f0047f: imul r8, rdi
    r8 = t18;

    // 0x180f00483: mov rcx, r8
    rcx = v3407;

    // 0x180f00486: shr rcx, 0x3c
    rcx = t19;

    // 0x180f0048a: mov r9, r8
    r9 = v3407;

    // 0x180f0048d: shr r9, 0x20
    r9 = t20;

    // 0x180f00491: shr r9, cl
    r9 = t21;

    // 0x180f00494: xor r9, r8
    r9 = t22;

    // 0x180f00497: imul r9, rdi
    r9 = t23;

    // 0x180f0049b: xor r9, rsi
    r9 = t24;

    // 0x180f004a8: mov r8, rbp
    r8 = v3051;

    // 0x180f004ab: xor r8, rdi
    r8 = t25;

    // 0x180f004ae: imul r8, rdi
    r8 = t26;

    // 0x180f004b2: mov rcx, r8
    rcx = v3465;

    // 0x180f004b5: shr rcx, 0x3c
    rcx = t27;

    // 0x180f004b9: mov r10, r8
    r10 = v3465;

    // 0x180f004bc: shr r10, 0x20
    r10 = t28;

    // 0x180f004c0: shr r10, cl
    r10 = t29;

    // 0x180f004cd: xor rcx, r9
    rcx = t30;

    // 0x180f004d0: mov r9, rcx
    r9 = v3496;

    // 0x180f004d8: xor r10, r8
    r10 = t31;

    // 0x180f004db: imul r10, rdi
    r10 = t32;

    // 0x180f004df: xor r10, rsi
    r10 = t33;

    // 0x180f004ec: xor rbx, r10
    rbx = t34;

    // 0x180f00508: sub rdi, rax
    rdi = v3574;

    // 0x180f0050b: imul rdi, rcx
    rdi = v3576;

    // 0x180f0050f: mov rcx, r9
    rcx = v3503;

    // 0x180f00512: or rcx, r11
    rcx = t35;

    // 0x180f00518: or rcx, rbx
    rcx = t36;

    // 0x180f0051b: sete r8b
    r8 = t37;

    // 0x180f0051f: mov r10, r8
    r10 = v3611;

    // 0x180f0052c: mov r9, rbp
    r9 = v3051;

    // 0x180f0052f: xor r9, r8
    r9 = t38;

    // 0x180f00532: imul r9, r8
    r9 = t39;

    // 0x180f00536: mov rcx, r9
    rcx = v3626;

    // 0x180f00539: shr rcx, 0x3c
    rcx = t40;

    // 0x180f0053d: mov r11, r9
    r11 = v3626;

    // 0x180f00540: shr r11, 0x20
    r11 = t41;

    // 0x180f00544: shr r11, cl
    r11 = t42;

    // 0x180f00547: mov rcx, r10
    rcx = v3613;

    // 0x180f0054a: and ecx, edx
    rcx = t43;

    // 0x180f00551: xor r11, r9
    r11 = t44;

    // 0x180f00554: imul r11, r8
    r11 = t45;

    // 0x180f00558: xor r11, rsi
    r11 = t46;

    // 0x180f00560: add rdi, rax
    rdi = v3584;

    // 0x180f00563: mov rax, r11
    rax = v3687;

    // 0x180f00566: sub rax, rdi
    rax = t47;

    // 0x180f00573: add r10, rax
    r10 = t48;

    // 0x180f00576: imul r10, rcx
    r10 = t49;

    // 0x180f00584: mov rbx, r14
    rbx = v3156;

    // 0x180f0058a: seta sil
    rsi = t50;

    // 0x180f0058e: add r10, rdi
    r10 = t51;

    // 0x180f00591: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180f005a3: mov r9, rdx
    r9 = v3759;

    // 0x180f005a6: xor r9, rdi
    r9 = t52;

    // 0x180f005a9: imul r9, rdi
    r9 = t53;

    // 0x180f005ad: mov rcx, r9
    rcx = v3772;

    // 0x180f005b0: shr rcx, 0x3c
    rcx = t54;

    // 0x180f005b4: mov rax, r9
    rax = v3772;

    // 0x180f005b7: shr rax, 0x20
    rax = t55;

    // 0x180f005bb: shr rax, cl
    rax = t56;

    // 0x180f005c8: mov r14, rdx
    r14 = v3759;

    // 0x180f005cb: xor r14, r11
    r14 = t57;

    // 0x180f005ce: imul r14, r11
    r14 = t58;

    // 0x180f005d2: mov rcx, r14
    rcx = v3812;

    // 0x180f005d5: shr rcx, 0x3c
    rcx = t59;

    // 0x180f005d9: mov r8, r14
    r8 = v3812;

    // 0x180f005dc: shr r8, 0x20
    r8 = t60;

    // 0x180f005e0: shr r8, cl
    r8 = t61;

    // 0x180f005e3: xor rax, r9
    rax = t62;

    // 0x180f005e6: imul rax, rdi
    rax = t63;

    // 0x180f005ea: xor r8, r14
    r8 = t64;

    // 0x180f005ed: imul r8, r11
    r8 = t65;

    // 0x180f005f1: xor rax, r8
    rax = t66;

    // 0x180f005fe: xor rdi, rax
    rdi = t67;

    // 0x180f0060b: mov r9, rdx
    r9 = v3759;

    // 0x180f0060e: xor r9, rax
    r9 = t68;

    // 0x180f00611: imul r9, rax
    r9 = t69;

    // 0x180f00615: mov rcx, r9
    rcx = v3890;

    // 0x180f00618: shr rcx, 0x3c
    rcx = t70;

    // 0x180f0061c: mov r11, r9
    r11 = v3890;

    // 0x180f0061f: shr r11, 0x20
    r11 = t71;

    // 0x180f00623: shr r11, cl
    r11 = t72;

    // 0x180f00626: xor r11, r9
    r11 = t73;

    // 0x180f00629: imul r11, rax
    r11 = t74;

    // 0x180f0062d: xor r11, r8
    r11 = t75;

    // 0x180f0063a: xor rax, r11
    rax = t76;

    // 0x180f0064c: sub r13, r10
    r13 = t77;

    // 0x180f00657: imul r13, rcx
    r13 = v3957;

    // 0x180f0065b: or rax, rdi
    rax = t78;

    // 0x180f0065e: sete dil
    rdi = t79;

    // 0x180f0066c: mov r9, rdx
    r9 = v3759;

    // 0x180f0066f: xor r9, rax
    r9 = t80;

    // 0x180f00672: imul r9, rax
    r9 = t81;

    // 0x180f00676: mov rcx, r9
    rcx = v4002;

    // 0x180f00679: shr rcx, 0x3c
    rcx = t82;

    // 0x180f0067d: mov r11, r9
    r11 = v4002;

    // 0x180f00680: shr r11, 0x20
    r11 = t83;

    // 0x180f00684: shr r11, cl
    r11 = t84;

    // 0x180f00687: xor r11, r9
    r11 = t85;

    // 0x180f0068a: imul r11, rax
    r11 = t86;

    // 0x180f0068e: and dil, sil
    rdi = t87;

    // 0x180f00691: xor r11, r8
    r11 = t88;

    // 0x180f006a3: sete cl
    rcx = t89;

    // 0x180f006a6: mov rsi, rcx
    rsi = v4073;

    // 0x180f006b3: xor rdx, rax
    rdx = t90;

    // 0x180f006b6: imul rdx, rax
    rdx = t91;

    // 0x180f006ba: mov rcx, rdx
    rcx = v4086;

    // 0x180f006bd: shr rcx, 0x3c
    rcx = t92;

    // 0x180f006c1: mov r9, rdx
    r9 = v4086;

    // 0x180f006c4: shr r9, 0x20
    r9 = t93;

    // 0x180f006c8: shr r9, cl
    r9 = t94;

    // 0x180f006cb: movzx ecx, dil
    rcx = t95;

    // 0x180f006cf: and esi, ecx
    rsi = t96;

    // 0x180f006d6: xor r9, rdx
    r9 = t97;

    // 0x180f006d9: imul r9, rax
    r9 = t98;

    // 0x180f006dd: xor r9, r8
    r9 = t99;

    // 0x180f006e5: mov rax, r9
    rax = v4149;

    // 0x180f006e8: sub rax, r10
    rax = t100;

    // 0x180f006eb: sub rax, r13
    rax = t101;

    // 0x180f006f8: add r8, rax
    r8 = t102;

    // 0x180f006fb: imul r8, rsi
    r8 = t103;

    // 0x180f00722: mov rdi, rbp
    rdi = v3051;

    // 0x180f00725: xor rdi, rax
    rdi = t104;

    // 0x180f00728: imul rdi, rax
    rdi = t105;

    // 0x180f0072c: mov rcx, rdi
    rcx = v4240;

    // 0x180f0072f: shr rcx, 0x3c
    rcx = t106;

    // 0x180f00733: mov rsi, rdi
    rsi = v4240;

    // 0x180f00736: shr rsi, 0x20
    rsi = t107;

    // 0x180f0073a: shr rsi, cl
    rsi = t108;

    // 0x180f0073d: xor rsi, rdi
    rsi = t109;

    // 0x180f0074a: mov r11, rbp
    r11 = v3051;

    // 0x180f0074d: xor r11, rdi
    r11 = t110;

    // 0x180f00750: imul r11, rdi
    r11 = t111;

    // 0x180f00754: mov rcx, r11
    rcx = v4287;

    // 0x180f00757: shr rcx, 0x3c
    rcx = t112;

    // 0x180f0075b: mov r9, r11
    r9 = v4287;

    // 0x180f0075e: shr r9, 0x20
    r9 = t113;

    // 0x180f00762: shr r9, cl
    r9 = t114;

    // 0x180f00765: imul rsi, rax
    rsi = t115;

    // 0x180f00769: xor r9, r11
    r9 = t116;

    // 0x180f0076c: imul r9, rdi
    r9 = t117;

    // 0x180f00770: xor rsi, r9
    rsi = t118;

    // 0x180f0077d: mov rdi, rbp
    rdi = v3051;

    // 0x180f00780: xor rdi, rax
    rdi = t119;

    // 0x180f00783: imul rdi, rax
    rdi = t120;

    // 0x180f00787: mov rcx, rdi
    rcx = v4349;

    // 0x180f0078a: shr rcx, 0x3c
    rcx = t121;

    // 0x180f0078e: mov r11, rdi
    r11 = v4349;

    // 0x180f00791: shr r11, 0x20
    r11 = t122;

    // 0x180f00795: shr r11, cl
    r11 = t123;

    // 0x180f007a2: xor rcx, rsi
    rcx = t124;

    // 0x180f007a5: xor r11, rdi
    r11 = t125;

    // 0x180f007a8: imul r11, rax
    r11 = t126;

    // 0x180f007ac: xor r11, r9
    r11 = t127;

    // 0x180f007b9: xor rax, r11
    rax = t128;

    // 0x180f007bc: or rax, rcx
    rax = t129;

    // 0x180f007c9: mov rdi, rbp
    rdi = v3051;

    // 0x180f007cc: xor rdi, rsi
    rdi = t130;

    // 0x180f007cf: imul rdi, rsi
    rdi = t131;

    // 0x180f007d3: mov rcx, rdi
    rcx = v4432;

    // 0x180f007d6: shr rcx, 0x3c
    rcx = t132;

    // 0x180f007da: mov r11, rdi
    r11 = v4432;

    // 0x180f007dd: shr r11, 0x20
    r11 = t133;

    // 0x180f007e1: shr r11, cl
    r11 = t134;

    // 0x180f007e4: xor r11, rdi
    r11 = t135;

    // 0x180f007e7: imul r11, rsi
    r11 = t136;

    // 0x180f007eb: xor r11, r9
    r11 = t137;

    // 0x180f007f8: xor rcx, r11
    rcx = t138;

    // 0x180f00800: lea rsi, [r8 + r13]
    rsi = t139;

    // 0x180f00804: add rsi, r10
    rsi = t140;

    // 0x180f00811: sub r11, rsi
    r11 = t141;

    // 0x180f00818: imul r11, rdi
    r11 = v4509;

    // 0x180f0081e: or rcx, rax
    rcx = t142;

    // 0x180f00821: sete dl
    rdx = t143;

    // 0x180f0082e: mov r15, rbp
    r15 = v3051;

    // 0x180f00831: xor r15, rax
    r15 = t144;

    // 0x180f00834: imul r15, rax
    r15 = t145;

    // 0x180f00838: mov rcx, r15
    rcx = v4550;

    // 0x180f0083b: shr rcx, 0x3c
    rcx = t146;

    // 0x180f0083f: mov rbx, r15
    rbx = v4550;

    // 0x180f00842: shr rbx, 0x20
    rbx = t147;

    // 0x180f00846: shr rbx, cl
    rbx = t148;

    // 0x180f00849: and r14d, edx
    r14 = t149;

    // 0x180f0084c: xor rbx, r15
    rbx = t150;

    // 0x180f0084f: imul rbx, rax
    rbx = t151;

    // 0x180f00853: xor rbx, r9
    rbx = t152;

    // 0x180f00856: sub rbx, r10
    rbx = t153;

    // 0x180f00859: sub rbx, r13
    rbx = t154;

    // 0x180f0085c: sub rbx, r8
    rbx = t155;

    // 0x180f0085f: sub rbx, r11
    rbx = t156;

    // 0x180f0086c: add rax, rbx
    rax = t157;

    // 0x180f0086f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180f00878: add rsi, rcx
    rsi = t158;

    // 0x180f0087b: add rsi, r11
    rsi = t159;

    // 0x180f00888: add r13, rsi
    r13 = t160;

    // 0x180f0088b: imul rax, r14
    rax = t161;

    // 0x180f0088f: add r13, rax
    r13 = t162;

    // 0x180f0089c: mov rbx, qword ptr [rsp + 8]
    rbx = v3739;

    // 0x180f008b1: mov r8, qword ptr [rsp + 0x30]
    r8 = v3965;

    // 0x180f008b6: mov rax, r8
    rax = v4719;

    // 0x180f008be: mov r9, qword ptr [rsp + 0x20]
    r9 = v4120;

    // 0x180f008c3: mov r11, r9
    r11 = v4730;

    // 0x180f008c6: or r11, qword ptr [rsp + 0x18]
    r11 = t163;

    // 0x180f008cb: or r11, rax
    r11 = t164;

    // 0x180f008ce: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180f008d6: xor rcx, rsi
    rcx = t165;

    // 0x180f008d9: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f008de: sub rax, rcx
    rax = t166;

    // 0x180f008e1: mov rdx, r11
    rdx = v4741;

    // 0x180f008e4: mov r15, qword ptr [rsp + 0x60]
    r15 = v3210;

    // 0x180f008e9: or rdx, r15
    rdx = v4767;

    // 0x180f008ec: imul rdx, rax
    rdx = t167;

    // 0x180f008f0: or r14, rdi
    r14 = t168;

    // 0x180f00900: sub rax, rcx
    rax = t169;

    // 0x180f00903: add rcx, rdx
    rcx = t170;

    // 0x180f00906: sub rax, rdx
    rax = t171;

    // 0x180f00913: add rdx, rax
    rdx = t172;

    // 0x180f00916: imul rdx, r14
    rdx = t173;

    // 0x180f0091a: add rdx, rcx
    rdx = t174;

    // 0x180f0091d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180f00927: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180f0092c: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180f00934: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180f0095f: mov rdx, rax
    rdx = v4861;

    // 0x180f00962: sub rdx, rbp
    rdx = t175;

    // 0x180f00969: add rdx, rbp
    rdx = v3051;

    // 0x180f0096c: sub rcx, rdx
    rcx = t176;

    // 0x180f0096f: imul rcx, r11
    rcx = t177;

    // 0x180f00973: xor r10, rsi
    r10 = t178;

    // 0x180f00976: sub r10, rdx
    r10 = t179;

    // 0x180f00979: sub r10, rcx
    r10 = t180;

    // 0x180f0097c: add rcx, rdx
    rcx = t181;

    // 0x180f0097f: imul r10, r14
    r10 = t182;

    // 0x180f00983: add rcx, r10
    rcx = t183;

    // 0x180f00993: xor rcx, rsi
    rcx = t184;

    // 0x180f00996: mov rdx, rcx
    rdx = v4994;

    // 0x180f00999: mov r10, qword ptr [rsp + 0x70]
    r10 = v2907;

    // 0x180f0099e: sub rdx, r10
    rdx = v5001;

    // 0x180f009a5: add rdx, r10
    rdx = v5003;

    // 0x180f009a8: sub rdi, rdx
    rdi = v4859;

    // 0x180f009ab: imul rdi, r11
    rdi = t185;

    // 0x180f009af: sub rbp, rdx
    rbp = v3051;

    // 0x180f009b2: sub rbp, rdi
    rbp = t186;

    // 0x180f009b5: add rdi, rdx
    rdi = v5033;

    // 0x180f009b8: imul rbp, r14
    rbp = t187;

    // 0x180f009bc: add rdi, rbp
    rdi = t188;

    // 0x180f009c9: mov r10, rbx
    r10 = v4700;

    // 0x180f009cf: sub rax, r11
    rax = t189;

    // 0x180f009dc: add rdx, rax
    rdx = t190;

    // 0x180f009df: mov rbx, qword ptr [rsp + 0x48]
    rbx = v3536;

    // 0x180f009e4: or rbx, qword ptr [rsp + 0x50]
    rbx = t191;

    // 0x180f009f6: or rbx, qword ptr [rsp + 0x58]
    rbx = t192;

    // 0x180f00a03: setne bl
    rbx = t193;

    // 0x180f00a06: or bl, r10b
    rbx = t193;

    // 0x180f00a09: and bl, al
    rbx = t194;

    // 0x180f00a0b: mov r10, r14
    r10 = v4782;

    // 0x180f00a0e: or r10, r8
    r10 = t195;

    // 0x180f00a11: mov rbp, r8
    rbp = v4719;

    // 0x180f00a14: movzx eax, bl
    rax = t196;

    // 0x180f00a17: or rax, r9
    rax = t197;

    // 0x180f00a1a: or rax, r10
    rax = t198;

    // 0x180f00a1d: imul rax, rdx
    rax = t199;

    // 0x180f00a2e: add rdx, rax
    rdx = t200;

    // 0x180f00a39: mov rax, qword ptr [rsp + 0x88]
    rax = v2987;

    // 0x180f00a46: mov r11, qword ptr [rsp + 0x80]
    r11 = v3087;

    // 0x180f00a51: mov rdx, qword ptr [rsp + 0x10]
    rdx = v3556;

    // 0x180f00a56: mov rbx, qword ptr [rsp + 0x18]
    rbx = v3658;

    // 0x180f00a5b: or rdx, rbx
    rdx = t201;

    // 0x180f00a76: add r8, rdi
    r8 = v5255;

    // 0x180f00a79: imul r8, rdx
    r8 = t202;

    // 0x180f00a7d: mov rax, r9
    rax = v4730;

    // 0x180f00a80: or rdx, r9
    rdx = t203;

    // 0x180f00a83: or rdx, r10
    rdx = t204;

    // 0x180f00a86: or rdx, r11
    rdx = t205;

    // 0x180f00a89: sub rsi, rcx
    rsi = t206;

    // 0x180f00a8c: imul rdx, rsi
    rdx = t207;

    // 0x180f00a90: add rdx, rcx
    rdx = t208;

    // 0x180f00aa5: add rcx, qword ptr [rsp + 0x68]
    rcx = t209;

    // 0x180f00aaa: imul rcx, rbx
    rcx = t210;

    // 0x180f00abd: mov r9, qword ptr [rsp + 0x38]
    r9 = v4647;

    // 0x180f00ac2: add rcx, r9
    rcx = t211;

    // 0x180f00ac5: sub rdx, rcx
    rdx = t212;

    // 0x180f00ad2: add rsi, rdx
    rsi = t213;

    // 0x180f00adf: add rdx, rcx
    rdx = t214;

    // 0x180f00ae2: or rbp, rax
    rbp = t215;

    // 0x180f00ae5: imul rsi, rbp
    rsi = t216;

    // 0x180f00ae9: add rdx, rsi
    rdx = t217;

    // 0x180f00afe: add rcx, qword ptr [rsp + 0x40]
    rcx = t218;

    // 0x180f00b03: imul rcx, rax
    rcx = t219;

    // 0x180f00b07: mov rax, r9
    rax = v5346;

    // 0x180f00b0a: mov r9, qword ptr [rsp + 0x28]
    r9 = v4844;

    // 0x180f00b1f: add rdx, rcx
    rdx = t220;

    // 0x180f00b38: sub rdi, r8
    rdi = t221;

    // 0x180f00b45: add rdx, rdi
    rdx = t222;

    // 0x180f00b48: imul rdx, rbp
    rdx = t223;

    // 0x180f00b4c: sub rdi, rdx
    rdi = t224;

    // 0x180f00b59: add rsi, rdi
    rsi = t225;

    // 0x180f00b5c: imul rsi, r14
    rsi = t226;

    // 0x180f00b60: add rcx, r9
    rcx = v5430;

    // 0x180f00b63: add rcx, r8
    rcx = t227;

    // 0x180f00b66: add rcx, rdx
    rcx = t228;

    // 0x180f00b69: add rcx, rsi
    rcx = t229;

    // 0x180f00b76: add rax, rcx
    rax = t230;

    // 0x180f00b79: add rax, r13
    rax = t231;

    // 0x180f00b83: pop rbp
    rbp = v2057;

    // 0x1803e6477: mov rsp, r12
    rsp = v2673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4836;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4973;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5065;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5201;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5304;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180011987: mov r9d, r8d
    r9 = t232;

    // 0x18001198a: mov rsi, rdx
    rsi = v5611;

    // 0x18001198d: mov rdx, rcx
    rdx = v5609;

    // 0x18001199a: mov r8, rcx
    r8 = v5609;

    // 0x18001199d: imul r8, rax
    r8 = t233;

    // 0x1800119a1: mov rbx, r8
    rbx = v5728;

    // 0x1800119a4: shr rbx, 0x20
    rbx = t234;

    // 0x1800119a8: mov rcx, r8
    rcx = v5728;

    // 0x1800119ab: shr rcx, 0x3c
    rcx = t235;

    // 0x1800119af: shr rbx, cl
    rbx = t236;

    // 0x1800119b2: xor rbx, r8
    rbx = t237;

    // 0x1800119b5: imul rbx, rax
    rbx = t238;

    // 0x1800119b9: xor rbx, rdx
    rbx = t239;

    // 0x1800119ca: imul rax, rbx
    rax = t240;

    // 0x1800119d8: xor rdi, rax
    rdi = t241;

    // 0x180011a66: mov rax, rdi
    rax = v5785;

    // 0x180011a6d: pop rbx
    rbx = v5629;

    // 0x180011a6e: pop rdi
    rdi = v5595;

    // 0x180011a6f: pop rsi
    rsi = v5637;

    // 0x180390143: pop rax
    rax = v5800;

    // 0x18039025e: pop rbx
    rbx = v5810;

    // 0x18039025f: pop rax
    rax = v5884;

    // 0x1803901b4: pop rax
    rax = v6011;

    // 0x180a10348: mov rax, qword ptr [r12]
    rax = v6438;

    // 0x180f00261: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6172;

    // 0x180f00273: mov rdx, rcx
    rdx = v6551;

    // 0x180f00276: mov r8, rcx
    r8 = v6551;

    // 0x180f00279: xor rdx, rax
    rdx = t242;

    // 0x180f0027c: imul rdx, rax
    rdx = t243;

    // 0x180f00280: mov rcx, rdx
    rcx = v6566;

    // 0x180f00283: shr rcx, 0x3c
    rcx = t244;

    // 0x180f00287: mov rsi, rdx
    rsi = v6566;

    // 0x180f0028a: shr rsi, 0x20
    rsi = t245;

    // 0x180f0028e: shr rsi, cl
    rsi = t246;

    // 0x180f00291: xor rsi, rdx
    rsi = t247;

    // 0x180f00294: imul rsi, rax
    rsi = t248;

    // 0x180f002a2: mov rdi, r8
    rdi = v6557;

    // 0x180f002a5: xor rdi, rax
    rdi = t249;

    // 0x180f002a8: imul rdi, rax
    rdi = t250;

    // 0x180f002ac: mov rcx, rdi
    rcx = v6617;

    // 0x180f002af: shr rcx, 0x3c
    rcx = t251;

    // 0x180f002b3: mov rdx, rdi
    rdx = v6617;

    // 0x180f002b6: shr rdx, 0x20
    rdx = t252;

    // 0x180f002ba: shr rdx, cl
    rdx = t253;

    // 0x180f002bd: xor rdx, rdi
    rdx = t254;

    // 0x180f002c0: imul rdx, rax
    rdx = t255;

    // 0x180f002c4: xor rsi, rdx
    rsi = t256;

    // 0x180f002db: mov r10, r8
    r10 = v6557;

    // 0x180f002de: xor r8, rdi
    r8 = t257;

    // 0x180f002e1: imul r8, rdi
    r8 = t258;

    // 0x180f002e5: mov rcx, r8
    rcx = v6677;

    // 0x180f002e8: shr rcx, 0x3c
    rcx = t259;

    // 0x180f002ec: mov r9, r8
    r9 = v6677;

    // 0x180f002ef: shr r9, 0x20
    r9 = t260;

    // 0x180f002f3: shr r9, cl
    r9 = t261;

    // 0x180f002f6: add rax, rsi
    rax = t262;

    // 0x180f002f9: xor r9, r8
    r9 = t263;

    // 0x180f002fc: imul r9, rdi
    r9 = t264;

    // 0x180f00300: xor r9, rdx
    r9 = t265;

    // 0x180f0030f: xor rdi, r9
    rdi = t266;

    // 0x180f00312: setne cl
    rcx = t267;

    // 0x180f00327: mov r8, r10
    r8 = v6668;

    // 0x180f0032f: xor r8, rsi
    r8 = t268;

    // 0x180f00332: imul r8, rsi
    r8 = t269;

    // 0x180f00336: mov rcx, r8
    rcx = v6783;

    // 0x180f00339: shr rcx, 0x3c
    rcx = t270;

    // 0x180f0033d: mov r9, r8
    r9 = v6783;

    // 0x180f00340: shr r9, 0x20
    r9 = t271;

    // 0x180f00344: shr r9, cl
    r9 = t272;

    // 0x180f00347: mov rbp, qword ptr [r12 + 8]
    rbp = v5813;

    // 0x180f0034c: xor r9, r8
    r9 = t273;

    // 0x180f0034f: imul r9, rsi
    r9 = t274;

    // 0x180f00353: xor r9, rdx
    r9 = t275;

    // 0x180f00362: xor rcx, r9
    rcx = t276;

    // 0x180f00365: setne sil
    rsi = t277;

    // 0x180f00373: or rcx, rdi
    rcx = t278;

    // 0x180f00376: sete sil
    rsi = t279;

    // 0x180f00384: mov r8, r10
    r8 = v6668;

    // 0x180f00387: xor r8, rdi
    r8 = t280;

    // 0x180f0038a: imul r8, rdi
    r8 = t281;

    // 0x180f0038e: mov rcx, r8
    rcx = v6888;

    // 0x180f00391: shr rcx, 0x3c
    rcx = t282;

    // 0x180f00395: mov r9, r8
    r9 = v6888;

    // 0x180f00398: shr r9, 0x20
    r9 = t283;

    // 0x180f0039c: shr r9, cl
    r9 = t284;

    // 0x180f0039f: mov r14, qword ptr [r12 + 0x198]
    r14 = v6492;

    // 0x180f003a7: xor r9, r8
    r9 = t285;

    // 0x180f003aa: imul r9, rdi
    r9 = t286;

    // 0x180f003ae: xor r9, rdx
    r9 = t287;

    // 0x180f003c0: setne dl
    rdx = t288;

    // 0x180f003cd: sete cl
    rcx = t289;

    // 0x180f003d0: and ecx, esi
    rcx = t290;

    // 0x180f003d7: imul rax, rcx
    rax = t291;

    // 0x180f00409: mov r8, rbp
    r8 = v6812;

    // 0x180f0040c: xor r8, rsi
    r8 = t292;

    // 0x180f0040f: imul r8, rsi
    r8 = t293;

    // 0x180f00413: mov rcx, r8
    rcx = v7038;

    // 0x180f00416: shr rcx, 0x3c
    rcx = t294;

    // 0x180f0041a: mov rdi, r8
    rdi = v7038;

    // 0x180f0041d: shr rdi, 0x20
    rdi = t295;

    // 0x180f00421: shr rdi, cl
    rdi = t296;

    // 0x180f00424: xor rdi, r8
    rdi = t297;

    // 0x180f00427: imul rdi, rsi
    rdi = t298;

    // 0x180f00435: mov r9, rbp
    r9 = v6812;

    // 0x180f00438: xor r9, r8
    r9 = t299;

    // 0x180f0043b: imul r9, r8
    r9 = t300;

    // 0x180f0043f: mov rcx, r9
    rcx = v7089;

    // 0x180f00442: shr rcx, 0x3c
    rcx = t301;

    // 0x180f00446: mov rsi, r9
    rsi = v7089;

    // 0x180f00449: shr rsi, 0x20
    rsi = t302;

    // 0x180f0044d: shr rsi, cl
    rsi = t303;

    // 0x180f00450: xor rsi, r9
    rsi = t304;

    // 0x180f00453: imul rsi, r8
    rsi = t305;

    // 0x180f00457: xor rdi, rsi
    rdi = t306;

    // 0x180f00464: xor rcx, rdi
    rcx = t307;

    // 0x180f00467: mov r11, rcx
    r11 = v7138;

    // 0x180f00479: mov r8, rbp
    r8 = v6812;

    // 0x180f0047c: xor r8, rdi
    r8 = t308;

    // 0x180f0047f: imul r8, rdi
    r8 = t309;

    // 0x180f00483: mov rcx, r8
    rcx = v7169;

    // 0x180f00486: shr rcx, 0x3c
    rcx = t310;

    // 0x180f0048a: mov r9, r8
    r9 = v7169;

    // 0x180f0048d: shr r9, 0x20
    r9 = t311;

    // 0x180f00491: shr r9, cl
    r9 = t312;

    // 0x180f00494: xor r9, r8
    r9 = t313;

    // 0x180f00497: imul r9, rdi
    r9 = t314;

    // 0x180f0049b: xor r9, rsi
    r9 = t315;

    // 0x180f004a8: mov r8, rbp
    r8 = v6812;

    // 0x180f004ab: xor r8, rdi
    r8 = t316;

    // 0x180f004ae: imul r8, rdi
    r8 = t317;

    // 0x180f004b2: mov rcx, r8
    rcx = v7227;

    // 0x180f004b5: shr rcx, 0x3c
    rcx = t318;

    // 0x180f004b9: mov r10, r8
    r10 = v7227;

    // 0x180f004bc: shr r10, 0x20
    r10 = t319;

    // 0x180f004c0: shr r10, cl
    r10 = t320;

    // 0x180f004cd: xor rcx, r9
    rcx = t321;

    // 0x180f004d0: mov r9, rcx
    r9 = v7258;

    // 0x180f004d8: xor r10, r8
    r10 = t322;

    // 0x180f004db: imul r10, rdi
    r10 = t323;

    // 0x180f004df: xor r10, rsi
    r10 = t324;

    // 0x180f004ec: xor rbx, r10
    rbx = t325;

    // 0x180f00508: sub rdi, rax
    rdi = t326;

    // 0x180f0050f: mov rcx, r9
    rcx = v7265;

    // 0x180f00512: or rcx, r11
    rcx = t327;

    // 0x180f00518: or rcx, rbx
    rcx = t328;

    // 0x180f0051b: sete r8b
    r8 = t329;

    // 0x180f0051f: mov r10, r8
    r10 = v7373;

    // 0x180f0052c: mov r9, rbp
    r9 = v6812;

    // 0x180f0052f: xor r9, r8
    r9 = t330;

    // 0x180f00532: imul r9, r8
    r9 = t331;

    // 0x180f00536: mov rcx, r9
    rcx = v7388;

    // 0x180f00539: shr rcx, 0x3c
    rcx = t332;

    // 0x180f0053d: mov r11, r9
    r11 = v7388;

    // 0x180f00540: shr r11, 0x20
    r11 = t333;

    // 0x180f00544: shr r11, cl
    r11 = t334;

    // 0x180f00547: mov rcx, r10
    rcx = v7375;

    // 0x180f00551: xor r11, r9
    r11 = t335;

    // 0x180f00554: imul r11, r8
    r11 = t336;

    // 0x180f00558: xor r11, rsi
    r11 = t337;

    // 0x180f00560: add rdi, rax
    rdi = v6990;

    // 0x180f00563: mov rax, r11
    rax = v7448;

    // 0x180f00566: sub rax, rdi
    rax = t338;

    // 0x180f00573: add r10, rax
    r10 = t339;

    // 0x180f00584: mov rbx, r14
    rbx = v6917;

    // 0x180f0058a: seta sil
    rsi = t340;

    // 0x180f0058e: add r10, rdi
    r10 = v7466;

    // 0x180f00591: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v5718;

    // 0x180f005a3: mov r9, rdx
    r9 = v7520;

    // 0x180f005a6: xor r9, rdi
    r9 = t341;

    // 0x180f005a9: imul r9, rdi
    r9 = t342;

    // 0x180f005ad: mov rcx, r9
    rcx = v7533;

    // 0x180f005b0: shr rcx, 0x3c
    rcx = t343;

    // 0x180f005b4: mov rax, r9
    rax = v7533;

    // 0x180f005b7: shr rax, 0x20
    rax = t344;

    // 0x180f005bb: shr rax, cl
    rax = t345;

    // 0x180f005c8: mov r14, rdx
    r14 = v7520;

    // 0x180f005cb: xor r14, r11
    r14 = t346;

    // 0x180f005ce: imul r14, r11
    r14 = t347;

    // 0x180f005d2: mov rcx, r14
    rcx = v7573;

    // 0x180f005d5: shr rcx, 0x3c
    rcx = t348;

    // 0x180f005d9: mov r8, r14
    r8 = v7573;

    // 0x180f005dc: shr r8, 0x20
    r8 = t349;

    // 0x180f005e0: shr r8, cl
    r8 = t350;

    // 0x180f005e3: xor rax, r9
    rax = t351;

    // 0x180f005e6: imul rax, rdi
    rax = t352;

    // 0x180f005ea: xor r8, r14
    r8 = t353;

    // 0x180f005ed: imul r8, r11
    r8 = t354;

    // 0x180f005f1: xor rax, r8
    rax = t355;

    // 0x180f005fe: xor rdi, rax
    rdi = t356;

    // 0x180f0060b: mov r9, rdx
    r9 = v7520;

    // 0x180f0060e: xor r9, rax
    r9 = t357;

    // 0x180f00611: imul r9, rax
    r9 = t358;

    // 0x180f00615: mov rcx, r9
    rcx = v7651;

    // 0x180f00618: shr rcx, 0x3c
    rcx = t359;

    // 0x180f0061c: mov r11, r9
    r11 = v7651;

    // 0x180f0061f: shr r11, 0x20
    r11 = t360;

    // 0x180f00623: shr r11, cl
    r11 = t361;

    // 0x180f00626: xor r11, r9
    r11 = t362;

    // 0x180f00629: imul r11, rax
    r11 = t363;

    // 0x180f0062d: xor r11, r8
    r11 = t364;

    // 0x180f0063a: xor rax, r11
    rax = t365;

    // 0x180f0064c: sub r13, r10
    r13 = t366;

    // 0x180f0065b: or rax, rdi
    rax = t367;

    // 0x180f0065e: sete dil
    rdi = t368;

    // 0x180f0066c: mov r9, rdx
    r9 = v7520;

    // 0x180f0066f: xor r9, rax
    r9 = t369;

    // 0x180f00672: imul r9, rax
    r9 = t370;

    // 0x180f00676: mov rcx, r9
    rcx = v7763;

    // 0x180f00679: shr rcx, 0x3c
    rcx = t371;

    // 0x180f0067d: mov r11, r9
    r11 = v7763;

    // 0x180f00680: shr r11, 0x20
    r11 = t372;

    // 0x180f00684: shr r11, cl
    r11 = t373;

    // 0x180f00687: xor r11, r9
    r11 = t374;

    // 0x180f0068a: imul r11, rax
    r11 = t375;

    // 0x180f0068e: and dil, sil
    rdi = t376;

    // 0x180f00691: xor r11, r8
    r11 = t377;

    // 0x180f006a3: sete cl
    rcx = t378;

    // 0x180f006a6: mov rsi, rcx
    rsi = v7834;

    // 0x180f006b3: xor rdx, rax
    rdx = t379;

    // 0x180f006b6: imul rdx, rax
    rdx = t380;

    // 0x180f006ba: mov rcx, rdx
    rcx = v7847;

    // 0x180f006bd: shr rcx, 0x3c
    rcx = t381;

    // 0x180f006c1: mov r9, rdx
    r9 = v7847;

    // 0x180f006c4: shr r9, 0x20
    r9 = t382;

    // 0x180f006c8: shr r9, cl
    r9 = t383;

    // 0x180f006d6: xor r9, rdx
    r9 = t384;

    // 0x180f006d9: imul r9, rax
    r9 = t385;

    // 0x180f006dd: xor r9, r8
    r9 = t386;

    // 0x180f006e5: mov rax, r9
    rax = v7907;

    // 0x180f006e8: sub rax, r10
    rax = t387;

    // 0x180f006eb: sub rax, r13
    rax = v7927;

    // 0x180f006f8: add r8, rax
    r8 = t388;

    // 0x180f00722: mov rdi, rbp
    rdi = v6812;

    // 0x180f00725: xor rdi, rax
    rdi = t389;

    // 0x180f00728: imul rdi, rax
    rdi = t390;

    // 0x180f0072c: mov rcx, rdi
    rcx = v7998;

    // 0x180f0072f: shr rcx, 0x3c
    rcx = t391;

    // 0x180f00733: mov rsi, rdi
    rsi = v7998;

    // 0x180f00736: shr rsi, 0x20
    rsi = t392;

    // 0x180f0073a: shr rsi, cl
    rsi = t393;

    // 0x180f0073d: xor rsi, rdi
    rsi = t394;

    // 0x180f0074a: mov r11, rbp
    r11 = v6812;

    // 0x180f0074d: xor r11, rdi
    r11 = t395;

    // 0x180f00750: imul r11, rdi
    r11 = t396;

    // 0x180f00754: mov rcx, r11
    rcx = v8045;

    // 0x180f00757: shr rcx, 0x3c
    rcx = t397;

    // 0x180f0075b: mov r9, r11
    r9 = v8045;

    // 0x180f0075e: shr r9, 0x20
    r9 = t398;

    // 0x180f00762: shr r9, cl
    r9 = t399;

    // 0x180f00765: imul rsi, rax
    rsi = t400;

    // 0x180f00769: xor r9, r11
    r9 = t401;

    // 0x180f0076c: imul r9, rdi
    r9 = t402;

    // 0x180f00770: xor rsi, r9
    rsi = t403;

    // 0x180f0077d: mov rdi, rbp
    rdi = v6812;

    // 0x180f00780: xor rdi, rax
    rdi = t404;

    // 0x180f00783: imul rdi, rax
    rdi = t405;

    // 0x180f00787: mov rcx, rdi
    rcx = v8107;

    // 0x180f0078a: shr rcx, 0x3c
    rcx = t406;

    // 0x180f0078e: mov r11, rdi
    r11 = v8107;

    // 0x180f00791: shr r11, 0x20
    r11 = t407;

    // 0x180f00795: shr r11, cl
    r11 = t408;

    // 0x180f007a2: xor rcx, rsi
    rcx = t409;

    // 0x180f007a5: xor r11, rdi
    r11 = t410;

    // 0x180f007a8: imul r11, rax
    r11 = t411;

    // 0x180f007ac: xor r11, r9
    r11 = t412;

    // 0x180f007b9: xor rax, r11
    rax = t413;

    // 0x180f007bc: or rax, rcx
    rax = t414;

    // 0x180f007c9: mov rdi, rbp
    rdi = v6812;

    // 0x180f007cc: xor rdi, rsi
    rdi = t415;

    // 0x180f007cf: imul rdi, rsi
    rdi = t416;

    // 0x180f007d3: mov rcx, rdi
    rcx = v8190;

    // 0x180f007d6: shr rcx, 0x3c
    rcx = t417;

    // 0x180f007da: mov r11, rdi
    r11 = v8190;

    // 0x180f007dd: shr r11, 0x20
    r11 = t418;

    // 0x180f007e1: shr r11, cl
    r11 = t419;

    // 0x180f007e4: xor r11, rdi
    r11 = t420;

    // 0x180f007e7: imul r11, rsi
    r11 = t421;

    // 0x180f007eb: xor r11, r9
    r11 = t422;

    // 0x180f007f8: xor rcx, r11
    rcx = t423;

    // 0x180f00804: add rsi, r10
    rsi = v7512;

    // 0x180f00811: sub r11, rsi
    r11 = t424;

    // 0x180f0081e: or rcx, rax
    rcx = t425;

    // 0x180f00821: sete dl
    rdx = t426;

    // 0x180f0082e: mov r15, rbp
    r15 = v6812;

    // 0x180f00831: xor r15, rax
    r15 = t427;

    // 0x180f00834: imul r15, rax
    r15 = t428;

    // 0x180f00838: mov rcx, r15
    rcx = v8308;

    // 0x180f0083b: shr rcx, 0x3c
    rcx = t429;

    // 0x180f0083f: mov rbx, r15
    rbx = v8308;

    // 0x180f00842: shr rbx, 0x20
    rbx = t430;

    // 0x180f00846: shr rbx, cl
    rbx = t431;

    // 0x180f0084c: xor rbx, r15
    rbx = t432;

    // 0x180f0084f: imul rbx, rax
    rbx = t433;

    // 0x180f00853: xor rbx, r9
    rbx = t434;

    // 0x180f00856: sub rbx, r10
    rbx = t435;

    // 0x180f00859: sub rbx, r13
    rbx = v8362;

    // 0x180f0085c: sub rbx, r8
    rbx = v8370;

    // 0x180f0085f: sub rbx, r11
    rbx = v8378;

    // 0x180f0086c: add rax, rbx
    rax = t436;

    // 0x180f0086f: mov rcx, qword ptr [r12]
    rcx = v6471;

    // 0x180f00878: add rsi, rcx
    rsi = t437;

    // 0x180f0087b: add rsi, r11
    rsi = v8417;

    // 0x180f00888: add r13, rsi
    r13 = t438;

    // 0x180f0088f: add r13, rax
    r13 = v8435;

    // 0x180f0089c: mov rbx, qword ptr [rsp + 8]
    rbx = v7500;

    // 0x180f008b1: mov r8, qword ptr [rsp + 0x30]
    r8 = v7726;

    // 0x180f008b6: mov rax, r8
    rax = v8476;

    // 0x180f008b9: or rax, qword ptr [rsp + 0x10]
    rax = v7318;

    // 0x180f008be: mov r9, qword ptr [rsp + 0x20]
    r9 = v7878;

    // 0x180f008c3: mov r11, r9
    r11 = v8487;

    // 0x180f008c6: or r11, qword ptr [rsp + 0x18]
    r11 = v7419;

    // 0x180f008cb: or r11, rax
    r11 = v8480;

    // 0x180f008ce: mov rsi, qword ptr [r12 + 0x120]
    rsi = v5816;

    // 0x180f008d6: xor rcx, rsi
    rcx = t439;

    // 0x180f008d9: mov rax, qword ptr [r12 + 0x38]
    rax = v5775;

    // 0x180f008de: sub rax, rcx
    rax = t440;

    // 0x180f008e1: mov rdx, r11
    rdx = v8498;

    // 0x180f008e4: mov r15, qword ptr [rsp + 0x60]
    r15 = v6972;

    // 0x180f008e9: or rdx, r15
    rdx = v8526;

    // 0x180f008ec: imul rdx, rax
    rdx = t441;

    // 0x180f008f0: or r14, rdi
    r14 = v8275;

    // 0x180f00900: sub rax, rcx
    rax = t442;

    // 0x180f00903: add rcx, rdx
    rcx = t443;

    // 0x180f00906: sub rax, rdx
    rax = t444;

    // 0x180f00913: add rdx, rax
    rdx = t445;

    // 0x180f0091a: add rdx, rcx
    rdx = v8563;

    // 0x180f0091d: mov rax, qword ptr [r12 + 0x50]
    rax = v5995;

    // 0x180f00927: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5743;

    // 0x180f0092c: mov rdi, qword ptr [r12 + 0x80]
    rdi = v5722;

    // 0x180f00934: mov rax, qword ptr [r12 + 0xf0]
    rax = v6008;

    // 0x180f0095f: mov rdx, rax
    rdx = v8618;

    // 0x180f00962: sub rdx, rbp
    rdx = t446;

    // 0x180f00965: imul rdx, r15
    rdx = t447;

    // 0x180f00969: add rdx, rbp
    rdx = t448;

    // 0x180f0096c: sub rcx, rdx
    rcx = t449;

    // 0x180f00973: xor r10, rsi
    r10 = t450;

    // 0x180f00976: sub r10, rdx
    r10 = t451;

    // 0x180f00979: sub r10, rcx
    r10 = v8702;

    // 0x180f0097c: add rcx, rdx
    rcx = v8675;

    // 0x180f00983: add rcx, r10
    rcx = v8718;

    // 0x180f0098b: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v5631;

    // 0x180f00993: xor rcx, rsi
    rcx = t452;

    // 0x180f00996: mov rdx, rcx
    rdx = v8751;

    // 0x180f00999: mov r10, qword ptr [rsp + 0x70]
    r10 = v6668;

    // 0x180f0099e: sub rdx, r10
    rdx = t453;

    // 0x180f009a1: imul rdx, r15
    rdx = t454;

    // 0x180f009a5: add rdx, r10
    rdx = t455;

    // 0x180f009a8: sub rdi, rdx
    rdi = t456;

    // 0x180f009af: sub rbp, rdx
    rbp = t457;

    // 0x180f009b2: sub rbp, rdi
    rbp = v8794;

    // 0x180f009b5: add rdi, rdx
    rdi = v8774;

    // 0x180f009bc: add rdi, rbp
    rdi = v8810;

    // 0x180f009c9: mov r10, rbx
    r10 = v8457;

    // 0x180f009cf: sub rax, r11
    rax = t458;

    // 0x180f009dc: add rdx, rax
    rdx = t459;

    // 0x180f009df: mov rbx, qword ptr [rsp + 0x48]
    rbx = v7298;

    // 0x180f009e4: or rbx, qword ptr [rsp + 0x50]
    rbx = t460;

    // 0x180f009f6: or rbx, qword ptr [rsp + 0x58]
    rbx = t461;

    // 0x180f00a03: setne bl
    rbx = t462;

    // 0x180f00a06: or bl, r10b
    rbx = t463;

    // 0x180f00a09: and bl, al
    rbx = t464;

    // 0x180f00a0b: mov r10, r14
    r10 = v8539;

    // 0x180f00a0e: or r10, r8
    r10 = v8476;

    // 0x180f00a11: mov rbp, r8
    rbp = v8476;

    // 0x180f00a14: movzx eax, bl
    rax = t465;

    // 0x180f00a17: or rax, r9
    rax = v8928;

    // 0x180f00a1a: or rax, r10
    rax = v8930;

    // 0x180f00a1d: imul rax, rdx
    rax = t466;

    // 0x180f00a2e: add rdx, rax
    rdx = t467;

    // 0x180f00a39: mov rax, qword ptr [rsp + 0x88]
    rax = v6748;

    // 0x180f00a41: or rax, qword ptr [rsp + 0x78]
    rax = t468;

    // 0x180f00a46: mov r11, qword ptr [rsp + 0x80]
    r11 = v6848;

    // 0x180f00a4e: or r11, rax
    r11 = t469;

    // 0x180f00a51: mov rdx, qword ptr [rsp + 0x10]
    rdx = v7318;

    // 0x180f00a56: mov rbx, qword ptr [rsp + 0x18]
    rbx = v7419;

    // 0x180f00a5b: or rdx, rbx
    rdx = v8997;

    // 0x180f00a68: imul rdi, r15
    rdi = t470;

    // 0x180f00a76: add r8, rdi
    r8 = t471;

    // 0x180f00a7d: mov rax, r9
    rax = v8487;

    // 0x180f00a80: or rdx, r9
    rdx = v8487;

    // 0x180f00a83: or rdx, r10
    rdx = v8917;

    // 0x180f00a86: or rdx, r11
    rdx = v8988;

    // 0x180f00a89: sub rsi, rcx
    rsi = t472;

    // 0x180f00a8c: imul rdx, rsi
    rdx = t473;

    // 0x180f00a90: add rdx, rcx
    rdx = t474;

    // 0x180f00aa5: add rcx, qword ptr [rsp + 0x68]
    rcx = t475;

    // 0x180f00abd: mov r9, qword ptr [rsp + 0x38]
    r9 = v8404;

    // 0x180f00ac2: add rcx, r9
    rcx = v9103;

    // 0x180f00ae2: or rbp, rax
    rbp = v9026;

    // 0x180f00ae9: add rdx, rsi
    rdx = v9133;

    // 0x180f00afe: add rcx, qword ptr [rsp + 0x40]
    rcx = t476;

    // 0x180f00b07: mov rax, r9
    rax = v9103;

    // 0x180f00b0a: mov r9, qword ptr [rsp + 0x28]
    r9 = v8601;

    // 0x180f00b1f: add rdx, rcx
    rdx = v9199;

    // 0x180f00b34: imul rcx, r15
    rcx = t477;

    // 0x180f00b38: sub rdi, r8
    rdi = v9008;

    // 0x180f00b45: add rdx, rdi
    rdx = t478;

    // 0x180f00b4c: sub rdi, rdx
    rdi = v9232;

    // 0x180f00b59: add rsi, rdi
    rsi = t479;

    // 0x180f00b60: add rcx, r9
    rcx = t480;

    // 0x180f00b63: add rcx, r8
    rcx = v9276;

    // 0x180f00b66: add rcx, rdx
    rcx = v9284;

    // 0x180f00b69: add rcx, rsi
    rcx = v9292;

    // 0x180f00b76: add rax, rcx
    rax = t481;

    // 0x180f00b79: add rax, r13
    rax = t482;

    // 0x180f00b83: pop rbp
    rbp = v5651;

    // 0x1803dc443: mov rsp, r12
    rsp = v6434;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5813;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8593;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8730;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8822;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v5613;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5617;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5621;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5718;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8958;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5631;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9061;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5641;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6172;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5651;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5655;

    // 0x18001253c: mov rbx, r8
    rbx = v9358;

    // 0x18001253f: mov rsi, rcx
    rsi = v9366;

    // 0x18001254c: imul r8, r9
    r8 = t483;

    // 0x180012550: mov r13, r8
    r13 = v9540;

    // 0x180012553: shr r13, 0x20
    r13 = t484;

    // 0x180012557: mov rcx, r8
    rcx = v9540;

    // 0x18001255a: shr rcx, 0x3c
    rcx = t485;

    // 0x18001255e: shr r13, cl
    r13 = t486;

    // 0x180012575: xor r13, r8
    r13 = t487;

    // 0x180012578: imul r13, r9
    r13 = t488;

    // 0x18001257c: xor r13, rbx
    r13 = t489;

    // 0x18001257f: mov r14, qword ptr [rsi + 0x10]
    r14 = 0x0;

    // 0x180012583: mov rbp, rdx
    rbp = v9368;

    // 0x180012586: sub rbp, r14
    rbp = v9593;

    // 0x180012599: movabs r15, 0x491ff6fd054bf856
    r15 = 0x491ff6fd054bf856;

    // 0x1800125a7: mov rcx, r8
    rcx = v9608;

    // 0x1800125aa: sub rcx, r14
    rcx = v9610;

    // 0x1800125b6: imul r12, r13
    r12 = t490;

    // 0x1800125ba: xor r12, rax
    r12 = t491;

    // 0x1800125bd: mov rax, rdx
    rax = v9368;

    // 0x1800125c0: or rax, r12
    rax = t492;

    // 0x1800125cd: imul rcx, r13
    rcx = t493;

    // 0x1800125db: xor rdi, rcx
    rdi = t494;

    // 0x1800125e8: imul rcx, r13
    rcx = t495;

    // 0x1800125f6: xor r9, rcx
    r9 = t496;

    // 0x180012624: lea rdx, [rdi + r9]
    rdx = t497;

    // 0x180012628: mov ecx, r9d
    rcx = t498;

    // 0x18001262b: shl rdx, cl
    rdx = t499;

    // 0x180012638: imul rax, r13
    rax = t500;

    // 0x180012646: xor rcx, rbx
    rcx = t501;

    // 0x180012649: xor rcx, rax
    rcx = t502;

    // 0x180012656: imul rax, r13
    rax = t503;

    // 0x180012666: sub r8, rax
    r8 = t504;

    // 0x18001266e: call r8
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t505;
    *(uint8_t*)0x7fff001fee4e = t506;
    *(uint8_t*)0x7fff001fee4d = t507;
    *(uint8_t*)0x7fff001fee4c = t508;
    *(uint8_t*)0x7fff001fee4b = t509;
    *(uint8_t*)0x7fff001fee4a = t510;
    *(uint8_t*)0x7fff001fee49 = t511;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t512;
    *(uint8_t*)0x7fff001fee7e = t513;
    *(uint8_t*)0x7fff001fee7d = t514;
    *(uint8_t*)0x7fff001fee7c = t515;
    *(uint8_t*)0x7fff001fee7b = t516;
    *(uint8_t*)0x7fff001fee7a = t517;
    *(uint8_t*)0x7fff001fee79 = t518;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t519;
    *(uint8_t*)0x7fff001fee26 = t520;
    *(uint8_t*)0x7fff001fee25 = t521;
    *(uint8_t*)0x7fff001fee24 = t522;
    *(uint8_t*)0x7fff001fee23 = t523;
    *(uint8_t*)0x7fff001fee22 = t524;
    *(uint8_t*)0x7fff001fee21 = t525;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t526;
    *(uint8_t*)0x7fff001feebe = t527;
    *(uint8_t*)0x7fff001feebd = t528;
    *(uint8_t*)0x7fff001feebc = t529;
    *(uint8_t*)0x7fff001feebb = t530;
    *(uint8_t*)0x7fff001feeba = t531;
    *(uint8_t*)0x7fff001feeb9 = t532;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t533;
    *(uint8_t*)0x7fff001feec6 = t534;
    *(uint8_t*)0x7fff001feec5 = t535;
    *(uint8_t*)0x7fff001feec4 = t536;
    *(uint8_t*)0x7fff001feec3 = t537;
    *(uint8_t*)0x7fff001feec2 = t538;
    *(uint8_t*)0x7fff001feec1 = t539;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t540;
    *(uint8_t*)0x7fff001feee6 = t541;
    *(uint8_t*)0x7fff001feee5 = t542;
    *(uint8_t*)0x7fff001feee4 = t543;
    *(uint8_t*)0x7fff001feee3 = t544;
    *(uint8_t*)0x7fff001feee2 = t545;
    *(uint8_t*)0x7fff001feee1 = t546;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t547;
    *(uint8_t*)0x7fff001feefe = t548;
    *(uint8_t*)0x7fff001feefd = t549;
    *(uint8_t*)0x7fff001feefc = t550;
    *(uint8_t*)0x7fff001feefb = t551;
    *(uint8_t*)0x7fff001feefa = t552;
    *(uint8_t*)0x7fff001feef9 = t553;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t554;
    *(uint8_t*)0x7fff001fef0e = t555;
    *(uint8_t*)0x7fff001fef0d = t556;
    *(uint8_t*)0x7fff001fef0c = t557;
    *(uint8_t*)0x7fff001fef0b = t558;
    *(uint8_t*)0x7fff001fef0a = t559;
    *(uint8_t*)0x7fff001fef09 = t560;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t561;
    *(uint8_t*)0x7fff001fef36 = t562;
    *(uint8_t*)0x7fff001fef35 = t563;
    *(uint8_t*)0x7fff001fef34 = t564;
    *(uint8_t*)0x7fff001fef33 = t565;
    *(uint8_t*)0x7fff001fef32 = t566;
    *(uint8_t*)0x7fff001fef31 = t567;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t568;
    *(uint8_t*)0x7fff001fef66 = t569;
    *(uint8_t*)0x7fff001fef65 = t570;
    *(uint8_t*)0x7fff001fef64 = t571;
    *(uint8_t*)0x7fff001fef63 = t572;
    *(uint8_t*)0x7fff001fef62 = t573;
    *(uint8_t*)0x7fff001fef61 = t574;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t575;
    *(uint8_t*)0x7fff001fef7e = t576;
    *(uint8_t*)0x7fff001fef7d = t577;
    *(uint8_t*)0x7fff001fef7c = t578;
    *(uint8_t*)0x7fff001fef7b = t579;
    *(uint8_t*)0x7fff001fef7a = t580;
    *(uint8_t*)0x7fff001fef79 = t581;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t582;
    *(uint8_t*)0x7fff001fefbe = t583;
    *(uint8_t*)0x7fff001fefbd = t584;
    *(uint8_t*)0x7fff001fefbc = t585;
    *(uint8_t*)0x7fff001fefbb = t586;
    *(uint8_t*)0x7fff001fefba = t587;
    *(uint8_t*)0x7fff001fefb9 = t588;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803d4c42: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812e1049: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812e105a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f00259: push rbp
    *(uint8_t*)0x7fff001fee37 = t582;
    *(uint8_t*)0x7fff001fee36 = t583;
    *(uint8_t*)0x7fff001fee35 = t584;
    *(uint8_t*)0x7fff001fee34 = t585;
    *(uint8_t*)0x7fff001fee33 = t586;
    *(uint8_t*)0x7fff001fee32 = t587;
    *(uint8_t*)0x7fff001fee31 = t588;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f00315: mov qword ptr [rsp + 0x88], rcx
    *(uint64_t*)0x7fff001fee28 = v2987;

    // 0x180f0032a: mov qword ptr [rsp + 0x70], r10
    *(uint64_t*)0x7fff001fee10 = v2907;

    // 0x180f00369: mov qword ptr [rsp + 0x80], rsi
    *(uint64_t*)0x7fff001fee20 = v3087;

    // 0x180f003bd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb9e7befb77bb7bd6;

    // 0x180f003c3: mov qword ptr [rsp + 0x78], rdx
    *(uint64_t*)0x7fff001fee18 = v3193;

    // 0x180f003d2: mov qword ptr [rsp + 0x60], rcx
    *(uint64_t*)0x7fff001fee00 = v3210;

    // 0x180f003e5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xac11ecdee84d0bed;

    // 0x180f003f9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xac11ecdee84d0bee;

    // 0x180f0046a: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fedf7 = t589;
    *(uint8_t*)0x7fff001fedf6 = t590;
    *(uint8_t*)0x7fff001fedf5 = t591;
    *(uint8_t*)0x7fff001fedf4 = t592;
    *(uint8_t*)0x7fff001fedf3 = t593;
    *(uint8_t*)0x7fff001fedf2 = t594;
    *(uint8_t*)0x7fff001fedf1 = t595;
    *(uint64_t*)0x7fff001fedf0 = v3376;

    // 0x180f004d3: mov qword ptr [rsp + 0x58], rcx
    *(uint8_t*)0x7fff001fedff = t596;
    *(uint8_t*)0x7fff001fedfe = t597;
    *(uint8_t*)0x7fff001fedfd = t598;
    *(uint8_t*)0x7fff001fedfc = t599;
    *(uint8_t*)0x7fff001fedfb = t600;
    *(uint8_t*)0x7fff001fedfa = t601;
    *(uint8_t*)0x7fff001fedf9 = t602;
    *(uint64_t*)0x7fff001fedf8 = v3496;

    // 0x180f004ef: mov qword ptr [rsp + 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t603;
    *(uint8_t*)0x7fff001fedee = t604;
    *(uint8_t*)0x7fff001feded = t605;
    *(uint8_t*)0x7fff001fedec = t606;
    *(uint8_t*)0x7fff001fedeb = t607;
    *(uint8_t*)0x7fff001fedea = t608;
    *(uint8_t*)0x7fff001fede9 = t609;
    *(uint64_t*)0x7fff001fede8 = v3536;

    // 0x180f004f9: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fedb0 = v3556;

    // 0x180f0054a: and ecx, edx
    *(bytes<0>*)<sym> = t610;

    // 0x180f0054c: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fedbf = t611;
    *(uint8_t*)0x7fff001fedbe = t612;
    *(uint8_t*)0x7fff001fedbd = t613;
    *(uint8_t*)0x7fff001fedbc = t614;
    *(uint8_t*)0x7fff001fedbb = t615;
    *(uint8_t*)0x7fff001fedba = t616;
    *(uint8_t*)0x7fff001fedb9 = t617;
    *(uint64_t*)0x7fff001fedb8 = v3658;

    // 0x180f0055b: mov qword ptr [rsp + 0x68], r11
    *(uint8_t*)0x7fff001fee0f = t618;
    *(uint8_t*)0x7fff001fee0e = t619;
    *(uint8_t*)0x7fff001fee0d = t620;
    *(uint8_t*)0x7fff001fee0c = t621;
    *(uint8_t*)0x7fff001fee0b = t622;
    *(uint8_t*)0x7fff001fee0a = t623;
    *(uint8_t*)0x7fff001fee09 = t624;
    *(uint64_t*)0x7fff001fee08 = v3687;

    // 0x180f00587: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6fc2cebd4aa2ab24;

    // 0x180f00652: mov qword ptr [rsp + 0x30], rcx
    *(uint64_t*)0x7fff001fedd0 = v3965;

    // 0x180f006a0: cmp r11, rax
    *(bytes<0>*)<sym> = t625;

    // 0x180f006cb: movzx ecx, dil
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x180f006cf: and esi, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x180f006d1: mov qword ptr [rsp + 0x20], rsi
    *(uint8_t*)0x7fff001fedc7 = t629;
    *(uint8_t*)0x7fff001fedc6 = t630;
    *(uint8_t*)0x7fff001fedc5 = t631;
    *(uint8_t*)0x7fff001fedc4 = t632;
    *(uint8_t*)0x7fff001fedc3 = t633;
    *(uint8_t*)0x7fff001fedc2 = t634;
    *(uint8_t*)0x7fff001fedc1 = t635;
    *(uint64_t*)0x7fff001fedc0 = v4120;

    // 0x180f006e0: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fede7 = t636;
    *(uint8_t*)0x7fff001fede6 = t637;
    *(uint8_t*)0x7fff001fede5 = t638;
    *(uint8_t*)0x7fff001fede4 = t639;
    *(uint8_t*)0x7fff001fede3 = t640;
    *(uint8_t*)0x7fff001fede2 = t641;
    *(uint8_t*)0x7fff001fede1 = t642;
    *(uint64_t*)0x7fff001fede0 = v4149;

    // 0x180f0070c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x179a02338fc2a574;

    // 0x180f0070f: mov qword ptr [rsp + 8], rbx
    *(uint64_t*)0x7fff001feda8 = v3739;

    // 0x180f00849: and r14d, edx
    *(bytes<0>*)<sym> = t643;

    // 0x180f00873: mov qword ptr [rsp + 0x38], rcx
    *(uint64_t*)0x7fff001fedd8 = v4647;

    // 0x180f00922: mov qword ptr [rsp + 0x28], rax
    *(uint64_t*)0x7fff001fedc8 = v4844;

    // 0x180f0093c: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t644;
    *(uint8_t*)0x7fff001fee46 = t645;
    *(uint8_t*)0x7fff001fee45 = t646;
    *(uint8_t*)0x7fff001fee44 = t647;
    *(uint8_t*)0x7fff001fee43 = t648;
    *(uint8_t*)0x7fff001fee42 = t649;
    *(uint8_t*)0x7fff001fee41 = t650;
    *(uint64_t*)0x7fff001fee40 = v4690;

    // 0x180f00940: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t651;
    *(uint8_t*)0x7fff001fee7e = t652;
    *(uint8_t*)0x7fff001fee7d = t653;
    *(uint8_t*)0x7fff001fee7c = t654;
    *(uint8_t*)0x7fff001fee7b = t655;
    *(uint8_t*)0x7fff001fee7a = t656;
    *(uint8_t*)0x7fff001fee79 = t657;
    *(uint64_t*)0x7fff001fee78 = v4836;

    // 0x180f00986: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t658;
    *(uint8_t*)0x7fff001feebe = t659;
    *(uint8_t*)0x7fff001feebd = t660;
    *(uint8_t*)0x7fff001feebc = t661;
    *(uint8_t*)0x7fff001feebb = t662;
    *(uint8_t*)0x7fff001feeba = t663;
    *(uint8_t*)0x7fff001feeb9 = t664;
    *(uint64_t*)0x7fff001feeb8 = v4973;

    // 0x180f009fb: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t665;
    *(uint8_t*)0x7fff001feec6 = t666;
    *(uint8_t*)0x7fff001feec5 = t667;
    *(uint8_t*)0x7fff001feec4 = t668;
    *(uint8_t*)0x7fff001feec3 = t669;
    *(uint8_t*)0x7fff001feec2 = t670;
    *(uint8_t*)0x7fff001feec1 = t671;
    *(uint64_t*)0x7fff001feec0 = v5065;

    // 0x180f00a14: movzx eax, bl
    *(bytes<0>*)<sym> = t672;
    *(bytes<0>*)<sym> = t673;

    // 0x180f00a31: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t674;
    *(uint8_t*)0x7fff001fef36 = t675;
    *(uint8_t*)0x7fff001fef35 = t676;
    *(uint8_t*)0x7fff001fef34 = t677;
    *(uint8_t*)0x7fff001fef33 = t678;
    *(uint8_t*)0x7fff001fef32 = t679;
    *(uint8_t*)0x7fff001fef31 = t680;
    *(uint64_t*)0x7fff001fef30 = v5201;

    // 0x180f00a93: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t681;
    *(uint8_t*)0x7fff001fef66 = t682;
    *(uint8_t*)0x7fff001fef65 = t683;
    *(uint8_t*)0x7fff001fef64 = t684;
    *(uint8_t*)0x7fff001fef63 = t685;
    *(uint8_t*)0x7fff001fef62 = t686;
    *(uint8_t*)0x7fff001fef61 = t687;
    *(uint64_t*)0x7fff001fef60 = v5304;

    // 0x180f00aec: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t688;
    *(uint8_t*)0x7fff001fefde = t689;
    *(uint8_t*)0x7fff001fefdd = t690;
    *(uint8_t*)0x7fff001fefdc = t691;
    *(uint8_t*)0x7fff001fefdb = t692;
    *(uint8_t*)0x7fff001fefda = t693;
    *(uint8_t*)0x7fff001fefd9 = t694;
    *(uint64_t*)0x7fff001fefd8 = v5395;

    // 0x180f00b22: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t695;
    *(uint8_t*)0x7fff001fefe6 = t696;
    *(uint8_t*)0x7fff001fefe5 = t697;
    *(uint8_t*)0x7fff001fefe4 = t698;
    *(uint8_t*)0x7fff001fefe3 = t699;
    *(uint8_t*)0x7fff001fefe2 = t700;
    *(uint8_t*)0x7fff001fefe1 = t701;
    *(uint64_t*)0x7fff001fefe0 = v5450;

    // 0x180011980: push rsi
    *(uint8_t*)0x7fff001feff7 = t702;
    *(uint8_t*)0x7fff001feff6 = t703;
    *(uint8_t*)0x7fff001feff5 = t704;
    *(uint8_t*)0x7fff001feff4 = t705;
    *(uint8_t*)0x7fff001feff3 = t706;
    *(uint8_t*)0x7fff001feff2 = t707;
    *(uint8_t*)0x7fff001feff1 = t708;
    *(uint64_t*)0x7fff001feff0 = v5637;

    // 0x180011981: push rdi
    *(uint8_t*)0x7fff001fefef = t709;
    *(uint8_t*)0x7fff001fefee = t710;
    *(uint8_t*)0x7fff001fefed = t711;
    *(uint8_t*)0x7fff001fefec = t712;
    *(uint8_t*)0x7fff001fefeb = t713;
    *(uint8_t*)0x7fff001fefea = t714;
    *(uint8_t*)0x7fff001fefe9 = t715;
    *(uint64_t*)0x7fff001fefe8 = v5595;

    // 0x180011982: push rbx
    *(uint8_t*)0x7fff001fefe7 = t716;
    *(uint8_t*)0x7fff001fefe6 = t717;
    *(uint8_t*)0x7fff001fefe5 = t718;
    *(uint8_t*)0x7fff001fefe4 = t719;
    *(uint8_t*)0x7fff001fefe3 = t720;
    *(uint8_t*)0x7fff001fefe2 = t721;
    *(uint8_t*)0x7fff001fefe1 = t722;
    *(uint64_t*)0x7fff001fefe0 = v5629;

    // 0x180011987: mov r9d, r8d
    *(bytes<0>*)<sym> = t723;

    // 0x1800119db: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t724;
    *(uint8_t*)0x7fff001fee4e = t725;
    *(uint8_t*)0x7fff001fee4d = t726;
    *(uint8_t*)0x7fff001fee4c = t727;
    *(uint8_t*)0x7fff001fee4b = t728;
    *(uint8_t*)0x7fff001fee4a = t729;
    *(uint8_t*)0x7fff001fee49 = t730;
    *(uint64_t*)0x7fff001fee48 = v5813;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t731;
    *(uint8_t*)0x7fff001fee36 = t732;
    *(uint8_t*)0x7fff001fee35 = t733;
    *(uint8_t*)0x7fff001fee34 = t734;
    *(uint8_t*)0x7fff001fee33 = t735;
    *(uint8_t*)0x7fff001fee32 = t736;
    *(uint8_t*)0x7fff001fee31 = t737;
    *(uint64_t*)0x7fff001fee30 = v5800;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v5870;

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
    *(uint64_t*)0x7fff001fee78 = v5775;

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
    *(uint8_t*)0x7fff001fee2f = t738;
    *(uint8_t*)0x7fff001fee2e = t739;
    *(uint8_t*)0x7fff001fee2d = t740;
    *(uint8_t*)0x7fff001fee2c = t741;
    *(uint8_t*)0x7fff001fee2b = t742;
    *(uint8_t*)0x7fff001fee2a = t743;
    *(uint8_t*)0x7fff001fee29 = t744;
    *(uint64_t*)0x7fff001fee28 = v5884;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t745;
    *(uint8_t*)0x7fff001fee26 = t746;
    *(uint8_t*)0x7fff001fee25 = t747;
    *(uint8_t*)0x7fff001fee24 = t748;
    *(uint8_t*)0x7fff001fee23 = t749;
    *(uint8_t*)0x7fff001fee22 = t750;
    *(uint8_t*)0x7fff001fee21 = t751;
    *(uint64_t*)0x7fff001fee20 = v5810;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v5995;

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
    *(uint8_t*)0x7fff001feebf = t752;
    *(uint8_t*)0x7fff001feebe = t753;
    *(uint8_t*)0x7fff001feebd = t754;
    *(uint8_t*)0x7fff001feebc = t755;
    *(uint8_t*)0x7fff001feebb = t756;
    *(uint8_t*)0x7fff001feeba = t757;
    *(uint8_t*)0x7fff001feeb9 = t758;
    *(uint64_t*)0x7fff001feeb8 = v5743;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t759;
    *(uint8_t*)0x7fff001feec6 = t760;
    *(uint8_t*)0x7fff001feec5 = t761;
    *(uint8_t*)0x7fff001feec4 = t762;
    *(uint8_t*)0x7fff001feec3 = t763;
    *(uint8_t*)0x7fff001feec2 = t764;
    *(uint8_t*)0x7fff001feec1 = t765;
    *(uint64_t*)0x7fff001feec0 = v5722;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5613;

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
    *(uint8_t*)0x7fff001feee7 = t766;
    *(uint8_t*)0x7fff001feee6 = t767;
    *(uint8_t*)0x7fff001feee5 = t768;
    *(uint8_t*)0x7fff001feee4 = t769;
    *(uint8_t*)0x7fff001feee3 = t770;
    *(uint8_t*)0x7fff001feee2 = t771;
    *(uint8_t*)0x7fff001feee1 = t772;
    *(uint64_t*)0x7fff001feee0 = v5617;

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
    *(uint8_t*)0x7fff001feeff = t773;
    *(uint8_t*)0x7fff001feefe = t774;
    *(uint8_t*)0x7fff001feefd = t775;
    *(uint8_t*)0x7fff001feefc = t776;
    *(uint8_t*)0x7fff001feefb = t777;
    *(uint8_t*)0x7fff001feefa = t778;
    *(uint8_t*)0x7fff001feef9 = t779;
    *(uint64_t*)0x7fff001feef8 = v5621;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t780;
    *(uint8_t*)0x7fff001fee36 = t781;
    *(uint8_t*)0x7fff001fee35 = t782;
    *(uint8_t*)0x7fff001fee34 = t783;
    *(uint8_t*)0x7fff001fee33 = t784;
    *(uint8_t*)0x7fff001fee32 = t785;
    *(uint8_t*)0x7fff001fee31 = t786;
    *(uint64_t*)0x7fff001fee30 = v6011;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6159;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t787;
    *(uint8_t*)0x7fff001fef0e = t788;
    *(uint8_t*)0x7fff001fef0d = t789;
    *(uint8_t*)0x7fff001fef0c = t790;
    *(uint8_t*)0x7fff001fef0b = t791;
    *(uint8_t*)0x7fff001fef0a = t792;
    *(uint8_t*)0x7fff001fef09 = t793;
    *(uint64_t*)0x7fff001fef08 = v5718;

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
    *(uint8_t*)0x7fff001fef37 = t794;
    *(uint8_t*)0x7fff001fef36 = t795;
    *(uint8_t*)0x7fff001fef35 = t796;
    *(uint8_t*)0x7fff001fef34 = t797;
    *(uint8_t*)0x7fff001fef33 = t798;
    *(uint8_t*)0x7fff001fef32 = t799;
    *(uint8_t*)0x7fff001fef31 = t800;
    *(uint64_t*)0x7fff001fef30 = v6008;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5631;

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
    *(uint8_t*)0x7fff001fef67 = t801;
    *(uint8_t*)0x7fff001fef66 = t802;
    *(uint8_t*)0x7fff001fef65 = t803;
    *(uint8_t*)0x7fff001fef64 = t804;
    *(uint8_t*)0x7fff001fef63 = t805;
    *(uint8_t*)0x7fff001fef62 = t806;
    *(uint8_t*)0x7fff001fef61 = t807;
    *(uint64_t*)0x7fff001fef60 = v5816;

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
    *(uint8_t*)0x7fff001fef7f = t808;
    *(uint8_t*)0x7fff001fef7e = t809;
    *(uint8_t*)0x7fff001fef7d = t810;
    *(uint8_t*)0x7fff001fef7c = t811;
    *(uint8_t*)0x7fff001fef7b = t812;
    *(uint8_t*)0x7fff001fef7a = t813;
    *(uint8_t*)0x7fff001fef79 = t814;
    *(uint64_t*)0x7fff001fef78 = v5641;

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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = t815;
    *(uint8_t*)0x7fff001fefb6 = t816;
    *(uint8_t*)0x7fff001fefb5 = t817;
    *(uint8_t*)0x7fff001fefb4 = t818;
    *(uint8_t*)0x7fff001fefb3 = t819;
    *(uint8_t*)0x7fff001fefb2 = t820;
    *(uint8_t*)0x7fff001fefb1 = t821;
    *(uint64_t*)0x7fff001fefb0 = v6172;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t822;
    *(uint8_t*)0x7fff001fefbe = t823;
    *(uint8_t*)0x7fff001fefbd = t824;
    *(uint8_t*)0x7fff001fefbc = t825;
    *(uint8_t*)0x7fff001fefbb = t826;
    *(uint8_t*)0x7fff001fefba = t827;
    *(uint8_t*)0x7fff001fefb9 = t828;
    *(uint64_t*)0x7fff001fefb8 = v5651;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v5655;

    // 0x1803e64a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6438;

    // 0x180a10359: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6471;

    // 0x180a1036a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6492;

    // 0x180f00259: push rbp
    *(uint8_t*)0x7fff001fee37 = t822;
    *(uint8_t*)0x7fff001fee36 = t823;
    *(uint8_t*)0x7fff001fee35 = t824;
    *(uint8_t*)0x7fff001fee34 = t825;
    *(uint8_t*)0x7fff001fee33 = t826;
    *(uint8_t*)0x7fff001fee32 = t827;
    *(uint8_t*)0x7fff001fee31 = t828;
    *(uint64_t*)0x7fff001fee30 = v5651;

    // 0x180f00315: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6748;

    // 0x180f0032a: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fee17 = t829;
    *(uint8_t*)0x7fff001fee16 = t830;
    *(uint8_t*)0x7fff001fee15 = t831;
    *(uint8_t*)0x7fff001fee14 = t832;
    *(uint8_t*)0x7fff001fee13 = t833;
    *(uint8_t*)0x7fff001fee12 = t834;
    *(uint8_t*)0x7fff001fee11 = t835;
    *(uint64_t*)0x7fff001fee10 = v6668;

    // 0x180f00369: mov qword ptr [rsp + 0x80], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6848;

    // 0x180f003bd: cmp r9, rcx
    *(bytes<0>*)<sym> = t836;

    // 0x180f003c3: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6954;

    // 0x180f003d0: and ecx, esi
    *(bytes<0>*)<sym> = t837;

    // 0x180f003d2: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fee07 = t838;
    *(uint8_t*)0x7fff001fee06 = t839;
    *(uint8_t*)0x7fff001fee05 = t840;
    *(uint8_t*)0x7fff001fee04 = t841;
    *(uint8_t*)0x7fff001fee03 = t842;
    *(uint8_t*)0x7fff001fee02 = t843;
    *(uint8_t*)0x7fff001fee01 = t844;
    *(uint64_t*)0x7fff001fee00 = v6972;

    // 0x180f003e5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeaaca0f3d3fa6e37;

    // 0x180f003e8: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001feda7 = 0x1;

    // 0x180f003f9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeaaca0f3d3fa6e38;

    // 0x180f0046a: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fedf7 = t845;
    *(uint8_t*)0x7fff001fedf6 = t846;
    *(uint8_t*)0x7fff001fedf5 = t847;
    *(uint8_t*)0x7fff001fedf4 = t848;
    *(uint8_t*)0x7fff001fedf3 = t849;
    *(uint8_t*)0x7fff001fedf2 = t850;
    *(uint8_t*)0x7fff001fedf1 = t851;
    *(uint64_t*)0x7fff001fedf0 = v7138;

    // 0x180f004d3: mov qword ptr [rsp + 0x58], rcx
    *(uint8_t*)0x7fff001fedff = t852;
    *(uint8_t*)0x7fff001fedfe = t853;
    *(uint8_t*)0x7fff001fedfd = t854;
    *(uint8_t*)0x7fff001fedfc = t855;
    *(uint8_t*)0x7fff001fedfb = t856;
    *(uint8_t*)0x7fff001fedfa = t857;
    *(uint8_t*)0x7fff001fedf9 = t858;
    *(uint64_t*)0x7fff001fedf8 = v7258;

    // 0x180f004ef: mov qword ptr [rsp + 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t859;
    *(uint8_t*)0x7fff001fedee = t860;
    *(uint8_t*)0x7fff001feded = t861;
    *(uint8_t*)0x7fff001fedec = t862;
    *(uint8_t*)0x7fff001fedeb = t863;
    *(uint8_t*)0x7fff001fedea = t864;
    *(uint8_t*)0x7fff001fede9 = t865;
    *(uint64_t*)0x7fff001fede8 = v7298;

    // 0x180f004f9: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7318;

    // 0x180f0054c: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7419;

    // 0x180f0055b: mov qword ptr [rsp + 0x68], r11
    *(uint8_t*)0x7fff001fee0f = t866;
    *(uint8_t*)0x7fff001fee0e = t867;
    *(uint8_t*)0x7fff001fee0d = t868;
    *(uint8_t*)0x7fff001fee0c = t869;
    *(uint8_t*)0x7fff001fee0b = t870;
    *(uint8_t*)0x7fff001fee0a = t871;
    *(uint8_t*)0x7fff001fee09 = t872;
    *(uint64_t*)0x7fff001fee08 = v7448;

    // 0x180f00587: cmp r14, rax
    *(bytes<0>*)<sym> = 0xae5d82d236500d6e;

    // 0x180f00652: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7726;

    // 0x180f006a0: cmp r11, rax
    *(bytes<0>*)<sym> = t873;

    // 0x180f006d1: mov qword ptr [rsp + 0x20], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7878;

    // 0x180f006e0: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fede7 = t874;
    *(uint8_t*)0x7fff001fede6 = t875;
    *(uint8_t*)0x7fff001fede5 = t876;
    *(uint8_t*)0x7fff001fede4 = t877;
    *(uint8_t*)0x7fff001fede3 = t878;
    *(uint8_t*)0x7fff001fede2 = t879;
    *(uint8_t*)0x7fff001fede1 = t880;
    *(uint64_t*)0x7fff001fede0 = v7907;

    // 0x180f0070c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5634b6487b7007be;

    // 0x180f0070f: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001fedaf = 0x10;
    *(uint8_t*)0x7fff001fedae = 0x15;
    *(uint8_t*)0x7fff001fedad = 0x1c;
    *(uint8_t*)0x7fff001fedac = 0xe0;
    *(uint8_t*)0x7fff001fedab = 0xa6;
    *(uint8_t*)0x7fff001fedaa = 0xc1;
    *(uint8_t*)0x7fff001feda9 = 0x93;
    *(uint64_t*)0x7fff001feda8 = v7500;

    // 0x180f00873: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001feddf = 0x2c;
    *(uint8_t*)0x7fff001fedde = 0xe8;
    *(uint8_t*)0x7fff001feddd = 0xf;
    *(uint8_t*)0x7fff001feddc = 0xb;
    *(uint8_t*)0x7fff001feddb = 0x3d;
    *(uint8_t*)0x7fff001fedda = 0xda;
    *(uint8_t*)0x7fff001fedd9 = 0x1d;
    *(uint64_t*)0x7fff001fedd8 = v8404;

    // 0x180f00922: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v8601;

    // 0x180f0093c: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t881;
    *(uint8_t*)0x7fff001fee46 = t882;
    *(uint8_t*)0x7fff001fee45 = t883;
    *(uint8_t*)0x7fff001fee44 = t884;
    *(uint8_t*)0x7fff001fee43 = t885;
    *(uint8_t*)0x7fff001fee42 = t886;
    *(uint8_t*)0x7fff001fee41 = t887;
    *(uint64_t*)0x7fff001fee40 = v8447;

    // 0x180f00940: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t888;
    *(uint8_t*)0x7fff001fee7e = t889;
    *(uint8_t*)0x7fff001fee7d = t890;
    *(uint8_t*)0x7fff001fee7c = t891;
    *(uint8_t*)0x7fff001fee7b = t892;
    *(uint8_t*)0x7fff001fee7a = t893;
    *(uint8_t*)0x7fff001fee79 = t894;
    *(uint64_t*)0x7fff001fee78 = v8593;

    // 0x180f00986: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t895;
    *(uint8_t*)0x7fff001feebe = t896;
    *(uint8_t*)0x7fff001feebd = t897;
    *(uint8_t*)0x7fff001feebc = t898;
    *(uint8_t*)0x7fff001feebb = t899;
    *(uint8_t*)0x7fff001feeba = t900;
    *(uint8_t*)0x7fff001feeb9 = t901;
    *(uint64_t*)0x7fff001feeb8 = v8730;

    // 0x180f009fb: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t902;
    *(uint8_t*)0x7fff001feec6 = t903;
    *(uint8_t*)0x7fff001feec5 = t904;
    *(uint8_t*)0x7fff001feec4 = t905;
    *(uint8_t*)0x7fff001feec3 = t906;
    *(uint8_t*)0x7fff001feec2 = t907;
    *(uint8_t*)0x7fff001feec1 = t908;
    *(uint64_t*)0x7fff001feec0 = v8822;

    // 0x180f00a14: movzx eax, bl
    *(bytes<0>*)<sym> = t909;
    *(bytes<0>*)<sym> = t910;

    // 0x180f00a31: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t911;
    *(uint8_t*)0x7fff001fef36 = t912;
    *(uint8_t*)0x7fff001fef35 = t913;
    *(uint8_t*)0x7fff001fef34 = t914;
    *(uint8_t*)0x7fff001fef33 = t915;
    *(uint8_t*)0x7fff001fef32 = t916;
    *(uint8_t*)0x7fff001fef31 = t917;
    *(uint64_t*)0x7fff001fef30 = v8958;

    // 0x180f00a93: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t918;
    *(uint8_t*)0x7fff001fef66 = t919;
    *(uint8_t*)0x7fff001fef65 = t920;
    *(uint8_t*)0x7fff001fef64 = t921;
    *(uint8_t*)0x7fff001fef63 = t922;
    *(uint8_t*)0x7fff001fef62 = t923;
    *(uint8_t*)0x7fff001fef61 = t924;
    *(uint64_t*)0x7fff001fef60 = v9061;

    // 0x180f00aec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9152;

    // 0x180f00b22: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9207;

    // 0x1803dc446: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x1803dc44b;

    // 0x1803dc453: call 0x18001252c
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x1803dc458;

    // 0x18001252c: push r15
    *(uint8_t*)0x7fff001feff7 = t925;
    *(uint8_t*)0x7fff001feff6 = t926;
    *(uint8_t*)0x7fff001feff5 = t927;
    *(uint8_t*)0x7fff001feff4 = t928;
    *(uint8_t*)0x7fff001feff3 = t929;
    *(uint8_t*)0x7fff001feff2 = t930;
    *(uint8_t*)0x7fff001feff1 = t931;
    *(uint64_t*)0x7fff001feff0 = v9374;

    // 0x18001252e: push r14
    *(uint8_t*)0x7fff001fefef = t932;
    *(uint8_t*)0x7fff001fefee = t933;
    *(uint8_t*)0x7fff001fefed = t934;
    *(uint8_t*)0x7fff001fefec = t935;
    *(uint8_t*)0x7fff001fefeb = t936;
    *(uint8_t*)0x7fff001fefea = t937;
    *(uint8_t*)0x7fff001fefe9 = t938;
    *(uint64_t*)0x7fff001fefe8 = v9378;

    // 0x180012530: push r13
    *(uint8_t*)0x7fff001fefe7 = t939;
    *(uint8_t*)0x7fff001fefe6 = t940;
    *(uint8_t*)0x7fff001fefe5 = t941;
    *(uint8_t*)0x7fff001fefe4 = t942;
    *(uint8_t*)0x7fff001fefe3 = t943;
    *(uint8_t*)0x7fff001fefe2 = t944;
    *(uint8_t*)0x7fff001fefe1 = t945;
    *(uint64_t*)0x7fff001fefe0 = v9398;

    // 0x180012532: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9388;

    // 0x180012534: push rsi
    *(uint8_t*)0x7fff001fefd7 = t946;
    *(uint8_t*)0x7fff001fefd6 = t947;
    *(uint8_t*)0x7fff001fefd5 = t948;
    *(uint8_t*)0x7fff001fefd4 = t949;
    *(uint8_t*)0x7fff001fefd3 = t950;
    *(uint8_t*)0x7fff001fefd2 = t951;
    *(uint8_t*)0x7fff001fefd1 = t952;
    *(uint64_t*)0x7fff001fefd0 = v9394;

    // 0x180012535: push rdi
    *(uint8_t*)0x7fff001fefcf = t953;
    *(uint8_t*)0x7fff001fefce = t954;
    *(uint8_t*)0x7fff001fefcd = t955;
    *(uint8_t*)0x7fff001fefcc = t956;
    *(uint8_t*)0x7fff001fefcb = t957;
    *(uint8_t*)0x7fff001fefca = t958;
    *(uint8_t*)0x7fff001fefc9 = t959;
    *(uint64_t*)0x7fff001fefc8 = v9352;

    // 0x180012536: push rbp
    *(uint8_t*)0x7fff001fefc7 = t960;
    *(uint8_t*)0x7fff001fefc6 = t961;
    *(uint8_t*)0x7fff001fefc5 = t962;
    *(uint8_t*)0x7fff001fefc4 = t963;
    *(uint8_t*)0x7fff001fefc3 = t964;
    *(uint8_t*)0x7fff001fefc2 = t965;
    *(uint8_t*)0x7fff001fefc1 = t966;
    *(uint64_t*)0x7fff001fefc0 = v9408;

    // 0x180012537: push rbx
    *(uint8_t*)0x7fff001fefbf = t967;
    *(uint8_t*)0x7fff001fefbe = t968;
    *(uint8_t*)0x7fff001fefbd = t969;
    *(uint8_t*)0x7fff001fefbc = t970;
    *(uint8_t*)0x7fff001fefbb = t971;
    *(uint8_t*)0x7fff001fefba = t972;
    *(uint8_t*)0x7fff001fefb9 = t973;
    *(uint64_t*)0x7fff001fefb8 = v9386;

    // 0x1800125ad: cmp rbp, rcx
    *(bytes<0>*)<sym> = v9595;

    // 0x1800125f9: cmp rax, rdi
    *(bytes<0>*)<sym> = t974;

    // 0x1800125fc: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fefaf = t975;
    *(uint8_t*)0x7fff001fefae = t976;
    *(uint8_t*)0x7fff001fefad = t977;
    *(uint8_t*)0x7fff001fefac = t978;
    *(uint8_t*)0x7fff001fefab = t979;
    *(uint8_t*)0x7fff001fefaa = t980;
    *(uint8_t*)0x7fff001fefa9 = t981;
    *(uint64_t*)0x7fff001fefa8 = v9368;

    // 0x180012628: mov ecx, r9d
    *(bytes<0>*)<sym> = t982;

    // 0x18001265a: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9608;

    // 0x180012669: mov qword ptr [rsp + 0x20], r9
    *(uint8_t*)0x7fff001fefa7 = t983;
    *(uint8_t*)0x7fff001fefa6 = t984;
    *(uint8_t*)0x7fff001fefa5 = t985;
    *(uint8_t*)0x7fff001fefa4 = t986;
    *(uint8_t*)0x7fff001fefa3 = t987;
    *(uint8_t*)0x7fff001fefa2 = t988;
    *(uint8_t*)0x7fff001fefa1 = t989;
    *(uint64_t*)0x7fff001fefa0 = v9672;

    // 0x18001266e: call r8
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x1;
    *(uint8_t*)0x7fff001fef79 = 0x26;
    *(uint64_t*)0x7fff001fef78 = 0x180012671;

    // 0x803ab25bd785dace: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t990;
    *(uint8_t*)0x7486b713cc32d272 = t990;

    // 0x803ab25bd785dad0: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t991;
    *(uint8_t*)0x7486b713cc32d272 = t991;

    // 0x803ab25bd785dad2: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t992;
    *(uint8_t*)0x7486b713cc32d272 = t992;

    // 0x803ab25bd785dad4: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t993;
    *(uint8_t*)0x7486b713cc32d272 = t993;

    // 0x803ab25bd785dad6: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t994;
    *(uint8_t*)0x7486b713cc32d272 = t994;

    // 0x803ab25bd785dad8: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t995;
    *(uint8_t*)0x7486b713cc32d272 = t995;

    // 0x803ab25bd785dada: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t996;
    *(uint8_t*)0x7486b713cc32d272 = t996;

    // 0x803ab25bd785dadc: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t997;
    *(uint8_t*)0x7486b713cc32d272 = t997;

    // 0x803ab25bd785dade: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t998;
    *(uint8_t*)0x7486b713cc32d272 = t998;

    // 0x803ab25bd785dae0: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t999;
    *(uint8_t*)0x7486b713cc32d272 = t999;

    // 0x803ab25bd785dae2: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1000;
    *(uint8_t*)0x7486b713cc32d272 = t1000;

    // 0x803ab25bd785dae4: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1001;
    *(uint8_t*)0x7486b713cc32d272 = t1001;

    // 0x803ab25bd785dae6: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1002;
    *(uint8_t*)0x7486b713cc32d272 = t1002;

    // 0x803ab25bd785dae8: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1003;
    *(uint8_t*)0x7486b713cc32d272 = t1003;

    // 0x803ab25bd785daea: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1004;
    *(uint8_t*)0x7486b713cc32d272 = t1004;

    // 0x803ab25bd785daec: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1005;
    *(uint8_t*)0x7486b713cc32d272 = t1005;

    // 0x803ab25bd785daee: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1006;
    *(uint8_t*)0x7486b713cc32d272 = t1006;

    // 0x803ab25bd785daf0: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1007;
    *(uint8_t*)0x7486b713cc32d272 = t1007;

    // 0x803ab25bd785daf2: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1008;
    *(uint8_t*)0x7486b713cc32d272 = t1008;

    // 0x803ab25bd785daf4: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1009;
    *(uint8_t*)0x7486b713cc32d272 = t1009;

    // 0x803ab25bd785daf6: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1010;
    *(uint8_t*)0x7486b713cc32d272 = t1010;

    // 0x803ab25bd785daf8: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1011;
    *(uint8_t*)0x7486b713cc32d272 = t1011;

    // 0x803ab25bd785dafa: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1012;
    *(uint8_t*)0x7486b713cc32d272 = t1012;

    // 0x803ab25bd785dafc: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1013;
    *(uint8_t*)0x7486b713cc32d272 = t1013;

    // 0x803ab25bd785dafe: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1014;
    *(uint8_t*)0x7486b713cc32d272 = t1014;

    // 0x803ab25bd785db00: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1015;
    *(uint8_t*)0x7486b713cc32d272 = t1015;

    // 0x803ab25bd785db02: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1016;
    *(uint8_t*)0x7486b713cc32d272 = t1016;

    // 0x803ab25bd785db04: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1017;
    *(uint8_t*)0x7486b713cc32d272 = t1017;

    // 0x803ab25bd785db06: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1018;
    *(uint8_t*)0x7486b713cc32d272 = t1018;

    // 0x803ab25bd785db08: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1019;
    *(uint8_t*)0x7486b713cc32d272 = t1019;

    // 0x803ab25bd785db0a: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1020;
    *(uint8_t*)0x7486b713cc32d272 = t1020;

    // 0x803ab25bd785db0c: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1021;
    *(uint8_t*)0x7486b713cc32d272 = t1021;

    // 0x803ab25bd785db0e: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1022;
    *(uint8_t*)0x7486b713cc32d272 = t1022;

    // 0x803ab25bd785db10: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1023;
    *(uint8_t*)0x7486b713cc32d272 = t1023;

    // 0x803ab25bd785db12: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1024;
    *(uint8_t*)0x7486b713cc32d272 = t1024;

    // 0x803ab25bd785db14: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1025;
    *(uint8_t*)0x7486b713cc32d272 = t1025;

    // 0x803ab25bd785db16: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1026;
    *(uint8_t*)0x7486b713cc32d272 = t1026;

    // 0x803ab25bd785db18: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1027;
    *(uint8_t*)0x7486b713cc32d272 = t1027;

    // 0x803ab25bd785db1a: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1028;
    *(uint8_t*)0x7486b713cc32d272 = t1028;

    // 0x803ab25bd785db1c: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1029;
    *(uint8_t*)0x7486b713cc32d272 = t1029;

    // 0x803ab25bd785db1e: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1030;
    *(uint8_t*)0x7486b713cc32d272 = t1030;

    // 0x803ab25bd785db20: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1031;
    *(uint8_t*)0x7486b713cc32d272 = t1031;

    // 0x803ab25bd785db22: add byte ptr [rax], al
    *(uint8_t*)0x7486b713cc32d272 = t1032;
    *(uint8_t*)0x7486b713cc32d272 = t1032;
```
