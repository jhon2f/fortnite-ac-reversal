# Devirtualized pseudocode — chain bdll_1803d123d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d123d` |
| seed | `0xc0c85bb5bd472227` |
| insns_emulated | `4000` |
| expected_insns | `1691` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x51d14521823b8563` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1618 |
| raw mem_writes | 6049 |
| stmts after lifting | 3324 |
| constant-only writes before fold | 1607 |
| constant-only writes after fold  | 1607 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 963 |
| CSE duplicate RHS avoided | 87 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.00 |

## Final register state (meta.final_regs)

```
   rax = 0x78d0d0bfd1d68d02
   rcx = 0xf2e4543e
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x92da001e120da5a6
   rsp = 0x7fff001fed88
   rip = 0x51d14521823b8565
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2792)
    t2 = (v2933 ^ v2058)
    t3 = (v2961 + v2247)
    t4 = (v2833 - v3142)
    t5 = (v3157 + v3149)
    t6 = (v3142 + v2792)
    t7 = (v3171 + v3167)
    t8 = (v3545 * v3026)
    t9 = (v3566 ^ v3564)
   t10 = (v3581 * v3564)
   t11 = (v3592 >> 0x3c)
   t12 = (v3601 >> 0x20)
   t13 = (v3603 >> (zext<64>(extract<7:0>(v3594)) & 0x3f))
   t14 = (v3568 ^ v3617)
   t15 = (v3619 * v3617)
   t16 = (v3630 >> 0x3c)
   t17 = (v3639 >> 0x20)
   t18 = (v3641 >> (zext<64>(extract<7:0>(v3632)) & 0x3f))
   t19 = (v3610 ^ v3588)
   t20 = (v3655 * v3564)
   t21 = (v3648 ^ v3626)
   t22 = (v3677 * v3617)
   t23 = (v3709 ^ v3662)
   t24 = (v3718 ^ v3711)
   t25 = (v3751 - v3720)
   t26 = (v3774 + v3766)
   t27 = (v3909 ^ v3738)
   t28 = (v3929 - v3911)
   t29 = (v3108 + v3784)
   t30 = (v4162 * v3551)
   t31 = (v4168 & v4164)
   t32 = (v4160 + v4164)
   t33 = (v4190 & v4192)
   t34 = (v4210 >> 0x25)
   t35 = zext<?>(v4238)
   t36 = (v4239 << 0x25)
   t37 = (v4194 - v3868)
   t38 = (v4254 + v4247)
   t39 = (v4494 - v4270)
   t40 = (v4509 + v4502)
   t41 = (v4527 + v4270)
   t42 = (v4531 + v2782)
   t43 = (v4539 + 0xffffffffffffff30)
   t44 = -(v4531)
   t45 = (v4164 + v4682)
   t46 = (v4684 & v4692)
   t47 = zext<?>(v4737)
   t48 = (v4738 << 0x25)
   t49 = (v4694 + v4755)
   t50 = (v4763 + v4746)
   t51 = (v4949 - v4779)
   t52 = (v3217 - v4779)
   t53 = (v4969 - v4703)
   t54 = (v4977 - v4965)
   t55 = (v4985 + v4993)
   t56 = (v5003 + v4779)
   t57 = (v5011 + v4965)
   t58 = (v5019 + v5027)
   t59 = (v5296 * v3026)
   t60 = (v5302 >> 0x4)
   t61 = zext<?>(v5313)
   t62 = zext<?>(v5316)
   t63 = zext<?>(v5324)
   t64 = (v5332 >> 0x11)
   t65 = zext<?>(v5341)
   t66 = zext<?>(v5349)
   t67 = zext<?>(v5357)
   t68 = zext<?>(v5360)
   t69 = zext<?>(v5368)
   t70 = zext<?>(v5371)
   t71 = zext<?>(v5379)
   t72 = zext<?>(v5382)
   t73 = zext<?>(v5390)
   t74 = zext<?>(v5398)
   t75 = zext<?>(v5406)
   t76 = zext<?>(v5409)
   t77 = zext<?>(v5417)
   t78 = zext<?>(v5425)
   t79 = zext<?>(v5433)
   t80 = zext<?>(v5436)
   t81 = zext<?>(v5446)
   t82 = zext<?>(v5454)
   t83 = zext<?>(v5457)
   t84 = (v5465 >> 0xb)
   t85 = zext<?>(v5474)
   t86 = concat(extract<63:8>(v5467), (extract<7:0>(v5467) ^ extract<7:0>(v5446)))
   t87 = zext<?>(v5484)
   t88 = (v5492 >> 0x10)
   t89 = zext<?>(v5501)
   t90 = zext<?>(v5509)
   t91 = zext<?>(v5517)
   t92 = zext<?>(v5525)
   t93 = zext<?>(v5533)
   t94 = zext<?>(v5541)
   t95 = zext<?>(v5549)
   t96 = zext<?>(v5552)
   t97 = zext<?>(v5560)
   t98 = zext<?>(v5568)
   t99 = zext<?>(v5576)
  t100 = zext<?>(v5584)
  t101 = zext<?>(v5592)
  t102 = zext<?>(v5601)
  t103 = zext<?>(v5604)
  t104 = zext<?>(v5612)
  t105 = zext<?>(v5620)
  t106 = zext<?>(v5623)
  t107 = zext<?>(v5631)
  t108 = zext<?>(v5640)
  t109 = zext<?>(v5647)
  t110 = zext<?>(v5656)
  t111 = zext<?>(v5677)
  t112 = zext<?>(v5680)
  t113 = zext<?>(v5688)
  t114 = zext<?>(v5696)
  t115 = zext<?>(v5704)
  t116 = zext<?>(v5712)
  t117 = zext<?>(v5715)
  t118 = zext<?>(v5723)
  t119 = zext<?>(v5731)
  t120 = zext<?>(v5734)
  t121 = zext<?>(v5742)
  t122 = zext<?>(v5759)
  t123 = zext<?>(v5769)
  t124 = zext<?>(v5777)
  t125 = zext<?>(v5785)
  t126 = concat(extract<63:16>(v5760), (extract<15:0>(v5759) + zext<?>(v5808)))
  t127 = concat(extract<63:16>(v5657), ((extract<15:0>(v5656) + 0xe0d) + zext<?>(v5824)))
  t128 = zext<?>(v5838)
  t129 = zext<?>(v5847)
  t130 = zext<?>(v5856)
  t131 = zext<?>(v5864)
  t132 = zext<?>(v5873)
  t133 = zext<?>(v5942)
  t134 = (v6024 ^ v6020)
  t135 = (v6026 * v6020)
  t136 = (v6037 >> 0x3c)
  t137 = (v6046 >> 0x20)
  t138 = (v6048 >> (zext<64>(extract<7:0>(v6039)) & 0x3f))
  t139 = (v6055 ^ v6033)
  t140 = (v6066 * v6020)
  t141 = (v6079 ^ v6077)
  t142 = (v6083 * v6077)
  t143 = (v6094 >> 0x3c)
  t144 = (v6103 >> 0x20)
  t145 = (v6105 >> (zext<64>(extract<7:0>(v6096)) & 0x3f))
  t146 = (v6112 ^ v6090)
  t147 = (v6119 * v6077)
  t148 = (v6073 ^ v6126)
  t149 = concat(extract<63:8>(v5943), ((v6175 == 1) ? 0x1 : 0x0))
  t150 = (v6185 ^ v6183)
  t151 = (v6187 * v6183)
  t152 = (v6198 >> 0x3c)
  t153 = (v6207 >> 0x20)
  t154 = (v6209 >> (zext<64>(extract<7:0>(v6200)) & 0x3f))
  t155 = (v6216 ^ v6194)
  t156 = (v6223 * v6183)
  t157 = (v6230 ^ v6126)
  t158 = concat(extract<63:8>(v6022), ((v6249 == 1) ? 0x1 : 0x0))
  t159 = (v6259 ^ v6257)
  t160 = (v6261 * v6257)
  t161 = (v6272 >> 0x3c)
  t162 = (v6281 >> 0x20)
  t163 = (v6283 >> (zext<64>(extract<7:0>(v6274)) & 0x3f))
  t164 = (v6290 ^ v6268)
  t165 = (v6297 * v6257)
  t166 = (v6304 ^ v6126)
  t167 = zext<?>(v6315)
  t168 = concat(extract<63:8>(v6316), (((v6249 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)))
  t169 = concat(0x0, ((v6340 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v6344)
  t171 = zext<?>(v6406)
  t172 = zext<?>(v6409)
  t173 = zext<?>(v6957)
  t174 = (v6152 * v6958)
  t175 = (v6980 - v6976)
  t176 = (v7044 ^ v7040)
  t177 = (v7046 * v7040)
  t178 = (v7057 >> 0x3c)
  t179 = (v7066 >> 0x20)
  t180 = (v7068 >> (zext<64>(extract<7:0>(v7059)) & 0x3f))
  t181 = (v7084 ^ v7082)
  t182 = (v7086 * v7082)
  t183 = (v7097 >> 0x3c)
  t184 = (v7106 >> 0x20)
  t185 = (v7108 >> (zext<64>(extract<7:0>(v7099)) & 0x3f))
  t186 = (v7075 ^ v7053)
  t187 = (v7122 * v7040)
  t188 = (v7115 ^ v7093)
  t189 = (v7133 * v7082)
  t190 = (v7140 ^ v7129)
  t191 = (v7151 ^ v7144)
  t192 = concat(extract<63:8>(v7093), ((v7158 == 1) ? 0x1 : 0x0))
  t193 = (v7179 ^ v7177)
  t194 = (v7181 * v7177)
  t195 = (v7192 >> 0x3c)
  t196 = (v7201 >> 0x20)
  t197 = (v7203 >> (zext<64>(extract<7:0>(v7194)) & 0x3f))
  t198 = (v7210 ^ v7188)
  t199 = (v7217 * v7177)
  t200 = (v7224 ^ v7129)
  t201 = (v7235 ^ v7228)
  t202 = concat(extract<63:8>(v7144), ((v7242 == 1) ? 0x1 : 0x0))
  t203 = (v7263 ^ v7261)
  t204 = (v7265 * v7261)
  t205 = (v7276 >> 0x3c)
  t206 = (v7285 >> 0x20)
  t207 = (v7287 >> (zext<64>(extract<7:0>(v7278)) & 0x3f))
  t208 = (v7294 ^ v7272)
  t209 = (v7301 * v7261)
  t210 = zext<?>(v7312)
  t211 = concat(extract<63:8>(v7313), (((v7242 == 1) ? 0x1 : 0x0) & ((v7158 == 1) ? 0x1 : 0x0)))
  t212 = (v7308 ^ v7129)
  t213 = (v7329 ^ v7322)
  t214 = concat(extract<63:8>(v7272), ((v7336 == 1) ? 0x1 : 0x0))
  t215 = (v7042 ^ v7355)
  t216 = (v7357 * v7355)
  t217 = (v7368 >> 0x3c)
  t218 = (v7377 >> 0x20)
  t219 = (v7379 >> (zext<64>(extract<7:0>(v7370)) & 0x3f))
  t220 = (v7386 ^ v7364)
  t221 = (v7393 * v7355)
  t222 = (v7400 ^ v7129)
  t223 = (v7014 + v6976)
  t224 = (v7404 - v7411)
  t225 = (v7427 + v7419)
  t226 = concat(extract<63:8>(v7313), ((((v7242 == 1) ? 0x1 : 0x0) & ((v7158 == 1) ? 0x1 : 0x0)) & ((v7336 == 1) ? 0x1 : 0x0)))
  t227 = zext<?>(v7452)
  t228 = zext<?>(v7455)
  t229 = (v7429 * v7456)
  t230 = (v7480 ^ v7478)
  t231 = (v7482 * v7478)
  t232 = (v7493 >> 0x3c)
  t233 = (v7502 >> 0x20)
  t234 = (v7504 >> (zext<64>(extract<7:0>(v7495)) & 0x3f))
  t235 = (v7474 + v7411)
  t236 = (v7511 ^ v7489)
  t237 = (v7526 * v7478)
  t238 = (v7539 ^ v7537)
  t239 = (v7541 * v7537)
  t240 = (v7552 >> 0x3c)
  t241 = (v7561 >> 0x20)
  t242 = (v7563 >> (zext<64>(extract<7:0>(v7554)) & 0x3f))
  t243 = (v7570 ^ v7548)
  t244 = (v7577 * v7537)
  t245 = (v7584 ^ v7533)
  t246 = (v7595 ^ v7588)
  t247 = (v7606 ^ v7604)
  t248 = (v7608 * v7604)
  t249 = (v7619 >> 0x3c)
  t250 = (v7628 >> 0x20)
  t251 = (v7630 >> (zext<64>(extract<7:0>(v7621)) & 0x3f))
  t252 = (v7637 ^ v7615)
  t253 = (v7644 * v7604)
  t254 = (v7651 ^ v7533)
  t255 = (v7664 ^ v7662)
  t256 = (v7666 * v7662)
  t257 = (v7677 >> 0x3c)
  t258 = (v7686 >> 0x20)
  t259 = (v7688 >> (zext<64>(extract<7:0>(v7679)) & 0x3f))
  t260 = (v7702 ^ v7655)
  t261 = (v7704 | v7597)
  t262 = (v7695 ^ v7673)
  t263 = (v7718 * v7662)
  t264 = (v7725 ^ v7533)
  t265 = (v7736 ^ v7729)
  t266 = (v7758 - v7518)
  t267 = (v7738 | v7711)
  t268 = (v8154 - v7518)
  t269 = (v8161 - v7785)
  t270 = (v8221 + v8171)
  t271 = concat(0xe2e165, ((v7792 == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v8308)
  t273 = zext<?>(v8311)
  t274 = (v8223 * v8312)
  t275 = (v8169 + v8330)
  t276 = (v8345 + v7518)
  t277 = (v8355 - v8347)
  t278 = (v8642 - v7518)
  t279 = (v8649 - v8169)
  t280 = (v8657 - v8330)
  t281 = (v8665 - v8378)
  t282 = (v8681 + v8673)
  t283 = (v8347 + v2987)
  t284 = (v8691 + v8378)
  t285 = (v3095 + v3931)
  t286 = (v8750 + v8748)
  t287 = (v8785 | v7237)
  t288 = (v8787 | v7153)
  t289 = concat(0x0, ((v8806 == 0) ? 0x1 : 0x0))
  t290 = zext<?>(v8867)
  t291 = (v8968 | v8868)
  t292 = (v8977 * v8752)
  t293 = (v9000 - v9007)
  t294 = (v9009 - v8994)
  t295 = (v9025 + v9017)
  t296 = (v9035 + v3000)
  t297 = (v9027 * v8312)
  t298 = (v9037 - v9045)
  t299 = (v9049 - v8994)
  t300 = (v9057 + v8748)
  t301 = (v9075 - v9045)
  t302 = (v9077 - v8994)
  t303 = (v9095 + v3054)
  t304 = (v9097 + v8994)
  t305 = (v9105 + v9045)
  t306 = (v9093 - v9121)
  t307 = (v9113 + v9121)
  t308 = (v9143 + v9141)
  t309 = (v9165 + v8731)
  t310 = (v9167 + 0x18c9a)
  t311 = zext<?>(v9386)
  t312 = zext<?>(v9389)
  t313 = (v9359 * v6958)
  t314 = (v9397 + v9342)
  t315 = zext<?>(v9409)
  t316 = zext<?>(v9436)
  t317 = zext<?>(v9444)
  t318 = zext<?>(v9471)
  t319 = zext<?>(v9479)
  t320 = zext<?>(v9487)
  t321 = (v9492 * v9488)
  t322 = (v9498 - v9401)
  t323 = (v9508 + v9500)
  t324 = (v9401 + v9518)
  t325 = (v9530 - v9522)
  t326 = (v9532 + v9540)
  t327 = (v9542 * v7456)
  t328 = (v9494 - v9522)
  t329 = (v9540 - v9544)
  t330 = (v9548 + v9556)
  t331 = (v9532 + v9556)
  t332 = (v9576 - v9572)
  t333 = (v9584 * v9592)
  t334 = (v9600 - v9522)
  t335 = (v9607 - v9544)
  t336 = (v9615 - v9572)
  t337 = (v9623 - v9594)
  t338 = (v9639 + v9631)
  t339 = (v9556 + v9500)
  t340 = (v9649 - v9518)
  t341 = (v9544 + v9522)
  t342 = (v9657 - v9572)
  t343 = (v9665 + v9572)
  t344 = (v9673 - v9594)
  t345 = (v9681 + v9594)
  t346 = (v9689 - v9707)
  t347 = (v9697 + v9707)
  t348 = (v9727 + v9719)
  t349 = (v9762 ^ v3711)
  t350 = (v9771 - v9764)
  t351 = (v9773 + v9781)
  t352 = (v9791 * v9783)
  t353 = (v9764 + v9793)
  t354 = (v9801 - v9808)
  t355 = (v9818 + v9810)
  t356 = (v9820 * v9592)
  t357 = (v9832 - v9828)
  t358 = (v9834 - v9764)
  t359 = (v9842 - v9793)
  t360 = (v9850 + v9781)
  t361 = (v9783 - v9828)
  t362 = (v9866 - v9793)
  t363 = (v9828 + v9808)
  t364 = (v9874 - v9890)
  t365 = (v9882 + v9890)
  t366 = (v9910 + v9902)
  t367 = (v9950 | v9592)
  t368 = (v9959 | v8868)
  t369 = (v9973 + v9975)
  t370 = (v9966 * v9977)
  t371 = (v9991 + v9999)
  t372 = (v9985 + v10001)
  t373 = (v10030 * v10028)
  t374 = (v9999 + v10032)
  t375 = (v10040 - v10047)
  t376 = (v10063 + v10055)
  t377 = (v10073 + v9975)
  t378 = (v10065 * v9592)
  t379 = (v10075 - v10083)
  t380 = (v10089 - v10032)
  t381 = (v10028 - v10083)
  t382 = (v10105 - v10032)
  t383 = (v10032 + v10001)
  t384 = (v10121 + v10083)
  t385 = (v10141 - v10137)
  t386 = (v10129 + v10137)
  t387 = zext<?>(v10177)
  t388 = zext<?>(v10187)
  t389 = zext<?>(v10190)
  t390 = zext<?>(v10198)
  t391 = zext<?>(v10211)
  t392 = zext<?>(v10227)
  t393 = zext<?>(v10237)
  t394 = zext<?>(v10242)
  t395 = zext<?>(v10267)
  t396 = zext<?>(v10274)
  t397 = zext<?>(v10284)
  t398 = zext<?>(v10298)
  t399 = (v10326 * v6958)
  t400 = (v10314 + v10334)
  t401 = (v10346 - v10338)
  t402 = (v10294 + v10348)
  t403 = (v10299 + v10348)
  t404 = -(v10338)
  t405 = (v10391 + v10374)
  t406 = (v10364 - v10407)
  t407 = (v10411 * v7456)
  t408 = (v10423 - v10407)
  t409 = (v10425 - v10419)
  t410 = (v10441 + v10433)
  t411 = (v10399 - v10407)
  t412 = (v10455 - v10419)
  t413 = (v10463 - v10451)
  t414 = (v10479 + v10471)
  t415 = (v10481 * v10087)
  t416 = (v10433 - v10451)
  t417 = (v10493 - v10489)
  t418 = (v10501 + v10324)
  t419 = (v10334 + v3357)
  t420 = (v10530 + v10407)
  t421 = (v10538 + v10419)
  t422 = (v10546 + v10451)
  t423 = (v10554 + v10489)
  t424 = (v10562 + v10526)
  t425 = zext<?>(v10642)
  t426 = (v10672 * v10643)
  t427 = concat(0x0, ((v7792 == 1) ? 0x1 : 0x0))
  t428 = zext<?>(v10802)
  t429 = zext<?>(v10805)
  t430 = zext<?>(v10813)
  t431 = concat(0x0, ((v7242 == 1) ? 0x1 : 0x0))
  t432 = concat(0x0, (((v7242 == 1) ? 0x1 : 0x0) & ((v7336 == 1) ? 0x1 : 0x0)))
  t433 = concat(0x0, ((((v7242 == 1) ? 0x1 : 0x0) & ((v7336 == 1) ? 0x1 : 0x0)) & ((v7158 == 1) ? 0x1 : 0x0)))
  t434 = zext<?>(v10845)
  t435 = zext<?>(v10848)
  t436 = zext<?>(v10856)
  t437 = (v10866 - v10707)
  t438 = (v10876 - zext<?>(v10886))
  t439 = (v10902 + v10892)
  t440 = ((v10894 + v10660) + zext<?>(v10906))
  t441 = (v10912 * v10857)
  t442 = (v10857 * v10904)
  t443 = extract<127:64>((zext<?>(v10857) * zext<?>(v10904)))
  t444 = (v10925 + v10920)
  t445 = (v10707 + v2878)
  t446 = (v2897 + zext<?>(v10939))
  t447 = (v10937 + v10924)
  t448 = ((v10945 + v10929) + zext<?>(v10955))
  t449 = zext<?>(v11031)
  t450 = concat(extract<63:8>(v11032), (((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)))
  t451 = concat(extract<63:8>(v11032), ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))
  t452 = zext<?>(v11048)
  t453 = concat(0x0, (0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0))))
  t454 = (v11080 + v2968)
  t455 = zext<?>(v11099)
  t456 = (v11126 - v11082)
  t457 = (v11100 * v11133)
  t458 = (v11176 + v11082)
  t459 = (v11169 - v11178)
  t460 = (v11200 - v11178)
  t461 = (v11207 - v11196)
  t462 = (v11196 + v11178)
  t463 = (v11223 + v11233)
  t464 = concat(0x0, (zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))
  t465 = zext<?>(v11249)
  t466 = concat(0x30f1b3, (0x76 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))))
  t467 = zext<?>(v11260)
  t468 = concat(extract<63:16>(v11261), zext<16>((0x76 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8)))))
  t469 = concat(0xb41c74, (0x68 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))))
  t470 = concat(0xc5c026, (0x36 + extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))))
  t471 = concat(0xb41c74, ((0x68 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))) - (0x76 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8)))))
  t472 = concat(0xc5c026, ((0x36 + extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))) + (0x76 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8)))))
  t473 = zext<?>(v11299)
  t474 = concat(extract<63:16>(v11300), zext<16>(((0x68 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))) - (0x76 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))))))
  t475 = concat(0xc5c026, (((0x36 + extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))) + (0x76 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8)))) + ((0x68 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))) - (0x76 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))))))
  t476 = concat(0xc5c026, (((extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8)) + (0x76 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8)))) + ((0x68 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))) - (0x76 - extract<7:0>((zext<16>((0x1 | ((((v6340 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0)) & ((v6249 == 1) ? 0x1 : 0x0)))) * 0x8))))) + 0xc1))
  t477 = (v11326 >> 0x30)
  t478 = (v11237 >> 0x20)
  t479 = (v11082 >> 0x38)
  t480 = (v11400 * v11402)
  t481 = (v11408 * v11402)
  t482 = (v11410 + v11414)
  t483 = (v11410 - v11418)
  t484 = (v11430 + v11422)
  t485 = (v11432 * v7456)
  t486 = (v11422 - v11440)
  t487 = (v11414 + v11444)
  t488 = (v11444 - v11460)
  t489 = (v11474 + v11464)
  t490 = (v11476 * v8312)
  t491 = (v11464 - v11484)
  t492 = (v11496 + v11488)
  t493 = (v11488 - v11506)
  t494 = (v11518 + v11510)
  t495 = (v11404 + v11369)
  t496 = (v11532 + v11418)
  t497 = (v11540 + v11440)
  t498 = (v11548 + v11472)
  t499 = (v11556 + v11484)
  t500 = (v11564 + v11506)
  t501 = (v11588 + v11580)
  t502 = (v11590 + v9169)
  t503 = zext<?>(v11690)
  t504 = zext<?>(v11805)
  t505 = (v11660 * v11808)
  t506 = (v11814 >> 0x20)
  t507 = (v11823 >> 0x3c)
  t508 = (v11816 >> (zext<64>(extract<7:0>(v11825)) & 0x3f))
  t509 = (v11832 ^ v11810)
  t510 = (v11841 * v11808)
  t511 = (v11848 ^ v11803)
  t512 = (v11859 * v11852)
  t513 = (v11865 ^ v11803)
  t514 = (v11867 ^ v11861)
  t515 = zext<?>(v11881)
  t516 = zext<?>(v11886)
  t517 = (v11894 * v11852)
  t518 = (v11900 - v11896)
  t519 = extract<63:56>(v2059)
  t520 = extract<55:48>(v2059)
  t521 = extract<47:40>(v2059)
  t522 = extract<39:32>(v2059)
  t523 = extract<31:24>(v2059)
  t524 = extract<23:16>(v2059)
  t525 = extract<15:8>(v2059)
  t526 = extract<63:56>(v2050)
  t527 = extract<55:48>(v2050)
  t528 = extract<47:40>(v2050)
  t529 = extract<39:32>(v2050)
  t530 = extract<31:24>(v2050)
  t531 = extract<23:16>(v2050)
  t532 = extract<15:8>(v2050)
  t533 = extract<63:56>(v2056)
  t534 = extract<55:48>(v2056)
  t535 = extract<47:40>(v2056)
  t536 = extract<39:32>(v2056)
  t537 = extract<31:24>(v2056)
  t538 = extract<23:16>(v2056)
  t539 = extract<15:8>(v2056)
  t540 = extract<63:56>(v2048)
  t541 = extract<55:48>(v2048)
  t542 = extract<47:40>(v2048)
  t543 = extract<39:32>(v2048)
  t544 = extract<31:24>(v2048)
  t545 = extract<23:16>(v2048)
  t546 = extract<15:8>(v2048)
  t547 = extract<63:56>(v2049)
  t548 = extract<55:48>(v2049)
  t549 = extract<47:40>(v2049)
  t550 = extract<39:32>(v2049)
  t551 = extract<31:24>(v2049)
  t552 = extract<23:16>(v2049)
  t553 = extract<15:8>(v2049)
  t554 = extract<63:56>(v2055)
  t555 = extract<55:48>(v2055)
  t556 = extract<47:40>(v2055)
  t557 = extract<39:32>(v2055)
  t558 = extract<31:24>(v2055)
  t559 = extract<23:16>(v2055)
  t560 = extract<15:8>(v2055)
  t561 = extract<63:56>(v2054)
  t562 = extract<55:48>(v2054)
  t563 = extract<47:40>(v2054)
  t564 = extract<39:32>(v2054)
  t565 = extract<31:24>(v2054)
  t566 = extract<23:16>(v2054)
  t567 = extract<15:8>(v2054)
  t568 = extract<63:56>(v2051)
  t569 = extract<55:48>(v2051)
  t570 = extract<47:40>(v2051)
  t571 = extract<39:32>(v2051)
  t572 = extract<31:24>(v2051)
  t573 = extract<23:16>(v2051)
  t574 = extract<15:8>(v2051)
  t575 = extract<63:56>(v2247)
  t576 = extract<55:48>(v2247)
  t577 = extract<47:40>(v2247)
  t578 = extract<39:32>(v2247)
  t579 = extract<31:24>(v2247)
  t580 = extract<23:16>(v2247)
  t581 = extract<15:8>(v2247)
  t582 = extract<63:56>(v2058)
  t583 = extract<55:48>(v2058)
  t584 = extract<47:40>(v2058)
  t585 = extract<39:32>(v2058)
  t586 = extract<31:24>(v2058)
  t587 = extract<23:16>(v2058)
  t588 = extract<15:8>(v2058)
  t589 = extract<63:56>(v2053)
  t590 = extract<55:48>(v2053)
  t591 = extract<47:40>(v2053)
  t592 = extract<39:32>(v2053)
  t593 = extract<31:24>(v2053)
  t594 = extract<23:16>(v2053)
  t595 = extract<15:8>(v2053)
  t596 = extract<63:56>(v2057)
  t597 = extract<55:48>(v2057)
  t598 = extract<47:40>(v2057)
  t599 = extract<39:32>(v2057)
  t600 = extract<31:24>(v2057)
  t601 = extract<23:16>(v2057)
  t602 = extract<15:8>(v2057)
  t603 = extract<63:56>(v2941)
  t604 = extract<55:48>(v2941)
  t605 = extract<47:40>(v2941)
  t606 = extract<39:32>(v2941)
  t607 = extract<31:24>(v2941)
  t608 = extract<23:16>(v2941)
  t609 = extract<15:8>(v2941)
  t610 = extract<63:56>(v2968)
  t611 = extract<55:48>(v2968)
  t612 = extract<47:40>(v2968)
  t613 = extract<39:32>(v2968)
  t614 = extract<31:24>(v2968)
  t615 = extract<23:16>(v2968)
  t616 = extract<15:8>(v2968)
  t617 = extract<63:56>(v3000)
  t618 = extract<55:48>(v3000)
  t619 = extract<47:40>(v3000)
  t620 = extract<39:32>(v3000)
  t621 = extract<31:24>(v3000)
  t622 = extract<23:16>(v3000)
  t623 = extract<15:8>(v3000)
  t624 = extract<63:56>(v3028)
  t625 = extract<55:48>(v3028)
  t626 = extract<47:40>(v3028)
  t627 = extract<39:32>(v3028)
  t628 = extract<31:24>(v3028)
  t629 = extract<23:16>(v3028)
  t630 = extract<15:8>(v3028)
  t631 = extract<63:56>(v3041)
  t632 = extract<55:48>(v3041)
  t633 = extract<47:40>(v3041)
  t634 = extract<39:32>(v3041)
  t635 = extract<31:24>(v3041)
  t636 = extract<23:16>(v3041)
  t637 = extract<15:8>(v3041)
  t638 = extract<63:56>(v3095)
  t639 = extract<55:48>(v3095)
  t640 = extract<47:40>(v3095)
  t641 = extract<39:32>(v3095)
  t642 = extract<31:24>(v3095)
  t643 = extract<23:16>(v3095)
  t644 = extract<15:8>(v3095)
  t645 = extract<63:56>(v2792)
  t646 = extract<55:48>(v2792)
  t647 = extract<47:40>(v2792)
  t648 = extract<39:32>(v2792)
  t649 = extract<31:24>(v2792)
  t650 = extract<23:16>(v2792)
  t651 = extract<15:8>(v2792)
  t652 = extract<63:56>(v3026)
  t653 = extract<55:48>(v3026)
  t654 = extract<47:40>(v3026)
  t655 = extract<39:32>(v3026)
  t656 = extract<31:24>(v3026)
  t657 = extract<23:16>(v3026)
  t658 = extract<15:8>(v3026)
  t659 = extract<63:56>(v3547)
  t660 = extract<55:48>(v3547)
  t661 = extract<47:40>(v3547)
  t662 = extract<39:32>(v3547)
  t663 = extract<31:24>(v3547)
  t664 = extract<23:16>(v3547)
  t665 = extract<15:8>(v3547)
  t666 = extract<63:56>(v3662)
  t667 = extract<55:48>(v3662)
  t668 = extract<47:40>(v3662)
  t669 = extract<39:32>(v3662)
  t670 = extract<31:24>(v3662)
  t671 = extract<23:16>(v3662)
  t672 = extract<15:8>(v3662)
  t673 = extract<63:56>(v3684)
  t674 = extract<55:48>(v3684)
  t675 = extract<47:40>(v3684)
  t676 = extract<39:32>(v3684)
  t677 = extract<31:24>(v3684)
  t678 = extract<23:16>(v3684)
  t679 = extract<15:8>(v3684)
  t680 = extract<63:56>(v3720)
  t681 = extract<55:48>(v3720)
  t682 = extract<47:40>(v3720)
  t683 = extract<39:32>(v3720)
  t684 = extract<31:24>(v3720)
  t685 = extract<23:16>(v3720)
  t686 = extract<15:8>(v3720)
  t687 = extract<63:56>(v3711)
  t688 = extract<55:48>(v3711)
  t689 = extract<47:40>(v3711)
  t690 = extract<39:32>(v3711)
  t691 = extract<31:24>(v3711)
  t692 = extract<23:16>(v3711)
  t693 = extract<15:8>(v3711)
  t694 = extract<63:56>(v3776)
  t695 = extract<55:48>(v3776)
  t696 = extract<47:40>(v3776)
  t697 = extract<39:32>(v3776)
  t698 = extract<31:24>(v3776)
  t699 = extract<23:16>(v3776)
  t700 = extract<15:8>(v3776)
  t701 = extract<63:56>(v3911)
  t702 = extract<55:48>(v3911)
  t703 = extract<47:40>(v3911)
  t704 = extract<39:32>(v3911)
  t705 = extract<31:24>(v3911)
  t706 = extract<23:16>(v3911)
  t707 = extract<15:8>(v3911)
  t708 = extract<63:56>(v3931)
  t709 = extract<55:48>(v3931)
  t710 = extract<47:40>(v3931)
  t711 = extract<39:32>(v3931)
  t712 = extract<31:24>(v3931)
  t713 = extract<23:16>(v3931)
  t714 = extract<15:8>(v3931)
  t715 = extract<63:56>((v3095 + v3931))
  t716 = extract<55:48>((v3095 + v3931))
  t717 = extract<47:40>((v3095 + v3931))
  t718 = extract<39:32>((v3095 + v3931))
  t719 = extract<31:24>((v3095 + v3931))
  t720 = extract<23:16>((v3095 + v3931))
  t721 = extract<15:8>((v3095 + v3931))
  t722 = extract<63:56>(v3967)
  t723 = extract<55:48>(v3967)
  t724 = extract<47:40>(v3967)
  t725 = extract<39:32>(v3967)
  t726 = extract<31:24>(v3967)
  t727 = extract<23:16>(v3967)
  t728 = extract<15:8>(v3967)
  t729 = extract<63:56>(v4170)
  t730 = extract<55:48>(v4170)
  t731 = extract<47:40>(v4170)
  t732 = extract<39:32>(v4170)
  t733 = extract<31:24>(v4170)
  t734 = extract<23:16>(v4170)
  t735 = extract<15:8>(v4170)
  t736 = extract<63:56>(v4212)
  t737 = extract<55:48>(v4212)
  t738 = extract<47:40>(v4212)
  t739 = extract<39:32>(v4212)
  t740 = extract<31:24>(v4212)
  t741 = extract<23:16>(v4212)
  t742 = extract<15:8>(v4212)
  t743 = (v4194 - v4177)
  t744 = ((0x18f571b + extract<31:0>(v4212)) + zext<?>(v4232))
  t745 = (v4694 - v4170)
  t746 = ((0x18f571b + extract<31:0>(v4212)) + zext<?>(v4731))
  t747 = extract<63:56>(v5031)
  t748 = extract<55:48>(v5031)
  t749 = extract<47:40>(v5031)
  t750 = extract<39:32>(v5031)
  t751 = extract<31:24>(v5031)
  t752 = extract<23:16>(v5031)
  t753 = extract<15:8>(v5031)
  t754 = extract<31:0>(v5304)
  t755 = (v5313 & 0x7fff)
  t756 = (v5316 ^ extract<31:0>(v5298))
  t757 = (0x7fff & extract<31:0>(v5334))
  t758 = (v5341 ^ v5324)
  t759 = extract<31:0>(v5298)
  t760 = (v5357 >> 0xc)
  t761 = extract<31:0>((v5298 + v5298))
  t762 = (v5368 ^ v5360)
  t763 = extract<31:0>(v5334)
  t764 = (v5379 ^ extract<31:0>(v5304))
  t765 = (v5371 ^ v5382)
  t766 = (v5382 ^ extract<31:0>(v5298))
  t767 = (v5406 << 0x10)
  t768 = (v5398 << 0x8)
  t769 = (v5417 ^ v5409)
  t770 = extract<31:0>((v5350 * 0x8))
  t771 = (v5425 ^ v5433)
  t772 = (extract<31:0>(v5298) >> 0x18)
  t773 = extract<31:0>(v5444)
  t774 = (v5454 >> 0x1d)
  t775 = extract<31:0>(v5467)
  t776 = (v5446 ^ v5457)
  t777 = (v5474 ^ extract<31:0>(v5494))
  t778 = (v5484 ^ v5501)
  t779 = (v5509 & 0x7)
  t780 = (v5436 | v5517)
  t781 = (extract<31:0>(v5494) & 0x7)
  t782 = (v5533 ^ v5457)
  t783 = (v5549 << 0xd)
  t784 = (v5552 ^ v5349)
  t785 = (extract<31:0>(v5334) ^ extract<31:0>(v5444))
  t786 = (v5568 ^ extract<31:0>(v5304))
  t787 = (v5576 << 0x5)
  t788 = (v5584 ^ v5560)
  t789 = (extract<7:0>(v5467) ^ extract<7:0>(v5446))
  t790 = zext<?>(v5600)
  t791 = (v5601 & 0x7)
  t792 = (v5604 ^ v5541)
  t793 = extract<31:0>((v5613 + (v5593 * 0x8)))
  t794 = (v5620 & 0xe0dd9240)
  t795 = (v5623 + v5623)
  t796 = extract<31:0>((v5526 + v5113))
  t797 = (v5640 - v5631)
  t798 = (v5390 ^ v5541)
  t799 = extract<63:56>(v5444)
  t800 = extract<55:48>(v5444)
  t801 = extract<47:40>(v5444)
  t802 = extract<39:32>(v5444)
  t803 = extract<31:24>(v5444)
  t804 = extract<23:16>(v5444)
  t805 = extract<15:8>(v5444)
  t806 = extract<31:0>(v5664)
  t807 = (v5677 >> 0x3)
  t808 = (v5680 ^ v5501)
  t809 = (extract<31:0>(v5444) >> 0xf)
  t810 = (v5696 & 0xf)
  t811 = extract<31:0>((v5664 * 0x4))
  t812 = (v5712 ^ v5704)
  t813 = (v5715 ^ v5688)
  t814 = (v5731 >> 0x1c)
  t815 = (v5734 ^ v5723)
  t816 = (v5742 & 0x1c1b)
  t817 = (v5525 & 0xfffff)
  t818 = (v5640 & 0xfffff)
  t819 = (v5647 & 0xfffff)
  t820 = (v5777 - v5785)
  t821 = (v5777 - v5769)
  t822 = (extract<31:0>(v5830) - extract<31:0>(v5814))
  t823 = (v5785 + 0x1f1c9240)
  t824 = (v5838 << 0x14)
  t825 = (v5847 + v5856)
  t826 = (v5864 - 0xa81f781f)
  t827 = (0x8902e5df + v5873)
  t828 = extract<31:24>(v5942)
  t829 = extract<23:16>(v5942)
  t830 = extract<15:8>(v5942)
  t831 = (v6160 - v6167)
  t832 = ((v6175 == 1) ? 0x1 : 0x0)
  t833 = (v6234 - v6241)
  t834 = ((v6249 == 1) ? 0x1 : 0x0)
  t835 = extract<31:0>(v6251)
  t836 = (v6308 - v6325)
  t837 = extract<31:0>(v6342)
  t838 = ((v6340 == 1) ? 0x1 : 0x0)
  t839 = (((v6249 == 1) ? 0x1 : 0x0) & ((v6175 == 1) ? 0x1 : 0x0))
  t840 = zext<?>(v6405)
  t841 = (v6406 & v6344)
  t842 = extract<31:24>(v6409)
  t843 = extract<23:16>(v6409)
  t844 = extract<15:8>(v6409)
  t845 = (0x1 | v6409)
  t846 = extract<63:56>(v6958)
  t847 = extract<55:48>(v6958)
  t848 = extract<47:40>(v6958)
  t849 = extract<39:32>(v6958)
  t850 = extract<31:24>(v6957)
  t851 = extract<23:16>(v6957)
  t852 = extract<15:8>(v6957)
  t853 = extract<63:56>(v7153)
  t854 = extract<55:48>(v7153)
  t855 = extract<47:40>(v7153)
  t856 = extract<39:32>(v7153)
  t857 = extract<31:24>(v7153)
  t858 = extract<23:16>(v7153)
  t859 = extract<15:8>(v7153)
  t860 = ((v7158 == 1) ? 0x1 : 0x0)
  t861 = extract<63:56>(v7237)
  t862 = extract<55:48>(v7237)
  t863 = extract<47:40>(v7237)
  t864 = extract<39:32>(v7237)
  t865 = extract<31:24>(v7237)
  t866 = extract<23:16>(v7237)
  t867 = extract<15:8>(v7237)
  t868 = extract<31:0>(v7255)
  t869 = extract<63:56>(v7331)
  t870 = extract<55:48>(v7331)
  t871 = extract<47:40>(v7331)
  t872 = extract<39:32>(v7331)
  t873 = extract<31:24>(v7331)
  t874 = extract<23:16>(v7331)
  t875 = extract<15:8>(v7331)
  t876 = ((v7336 == 1) ? 0x1 : 0x0)
  t877 = ((((v7242 == 1) ? 0x1 : 0x0) & ((v7158 == 1) ? 0x1 : 0x0)) & ((v7336 == 1) ? 0x1 : 0x0))
  t878 = zext<?>(v7451)
  t879 = (v7452 & 0x1)
  t880 = extract<63:56>(v7456)
  t881 = extract<55:48>(v7456)
  t882 = extract<47:40>(v7456)
  t883 = extract<39:32>(v7456)
  t884 = extract<31:24>(v7455)
  t885 = extract<23:16>(v7455)
  t886 = extract<15:8>(v7455)
  t887 = ((v7792 == 1) ? 0x1 : 0x0)
  t888 = zext<?>(v8307)
  t889 = (v8308 & 0x1)
  t890 = extract<63:56>(v8312)
  t891 = extract<55:48>(v8312)
  t892 = extract<47:40>(v8312)
  t893 = extract<39:32>(v8312)
  t894 = extract<31:24>(v8311)
  t895 = extract<23:16>(v8311)
  t896 = extract<15:8>(v8311)
  t897 = (extract<31:0>(v8810) & 0x1)
  t898 = extract<63:56>(v8868)
  t899 = extract<55:48>(v8868)
  t900 = extract<47:40>(v8868)
  t901 = extract<39:32>(v8868)
  t902 = extract<31:24>(v8867)
  t903 = extract<23:16>(v8867)
  t904 = extract<15:8>(v8867)
  t905 = extract<63:56>(v8970)
  t906 = extract<55:48>(v8970)
  t907 = extract<47:40>(v8970)
  t908 = extract<39:32>(v8970)
  t909 = extract<31:24>(v8970)
  t910 = extract<23:16>(v8970)
  t911 = extract<15:8>(v8970)
  t912 = extract<63:56>(v9169)
  t913 = extract<55:48>(v9169)
  t914 = extract<47:40>(v9169)
  t915 = extract<39:32>(v9169)
  t916 = extract<31:24>(v9169)
  t917 = extract<23:16>(v9169)
  t918 = extract<15:8>(v9169)
  t919 = extract<63:56>(v9157)
  t920 = extract<55:48>(v9157)
  t921 = extract<47:40>(v9157)
  t922 = extract<39:32>(v9157)
  t923 = extract<31:24>(v9157)
  t924 = extract<23:16>(v9157)
  t925 = extract<15:8>(v9157)
  t926 = extract<31:0>(v9384)
  t927 = (v9386 << 0x1d)
  t928 = (v9389 ^ extract<31:0>(v9384))
  t929 = (v9409 >> 0x1)
  t930 = (v9436 ^ v9409)
  t931 = (v9444 << 0x15)
  t932 = (v9471 ^ v9444)
  t933 = extract<63:56>(v9743)
  t934 = extract<55:48>(v9743)
  t935 = extract<47:40>(v9743)
  t936 = extract<39:32>(v9743)
  t937 = extract<31:24>(v9743)
  t938 = extract<23:16>(v9743)
  t939 = extract<15:8>(v9743)
  t940 = extract<63:56>(v9924)
  t941 = extract<55:48>(v9924)
  t942 = extract<47:40>(v9924)
  t943 = extract<39:32>(v9924)
  t944 = extract<31:24>(v9924)
  t945 = extract<23:16>(v9924)
  t946 = extract<15:8>(v9924)
  t947 = extract<63:56>(v10009)
  t948 = extract<55:48>(v10009)
  t949 = extract<47:40>(v10009)
  t950 = extract<39:32>(v10009)
  t951 = extract<31:24>(v10009)
  t952 = extract<23:16>(v10009)
  t953 = extract<15:8>(v10009)
  t954 = (extract<31:0>(v10175) ^ extract<31:0>(v3684))
  t955 = extract<31:0>((0x71 + v10185))
  t956 = (extract<31:0>(v10185) ^ 0xfc87aaef)
  t957 = (v10190 + 0x4fa78f4e)
  t958 = (v10177 ^ 0xe5198ad3)
  t959 = (v10211 + 0x147f9116)
  t960 = extract<7:0>((0x71 + v10185))
  t961 = zext<?>(v10236)
  t962 = (v10237 & 0x1f)
  t963 = (0x4cb5639d * v10242)
  t964 = (v10227 << (zext<?>(v10236) & 0x1f))
  t965 = (v10227 >> (zext<32>(extract<7:0>(v10267)) & 0x1f))
  t966 = (v10284 | v10274)
  t967 = extract<63:56>(v10173)
  t968 = extract<55:48>(v10173)
  t969 = extract<47:40>(v10173)
  t970 = extract<39:32>(v10173)
  t971 = extract<31:24>(v10173)
  t972 = extract<23:16>(v10173)
  t973 = extract<15:8>(v10173)
  t974 = zext<?>(v10801)
  t975 = (v10802 & 0x1)
  t976 = (v10805 | 0x1)
  t977 = ((((v7242 == 1) ? 0x1 : 0x0) & ((v7336 == 1) ? 0x1 : 0x0)) & ((v7158 == 1) ? 0x1 : 0x0))
  t978 = zext<?>(v10844)
  t979 = (v10845 & 0x1)
  t980 = (v10848 | v10813)
  t981 = extract<63:56>(v10570)
  t982 = extract<55:48>(v10570)
  t983 = extract<47:40>(v10570)
  t984 = extract<39:32>(v10570)
  t985 = extract<31:24>(v10570)
  t986 = extract<23:16>(v10570)
  t987 = extract<15:8>(v10570)
  t988 = extract<63:56>(v10961)
  t989 = extract<55:48>(v10961)
  t990 = extract<47:40>(v10961)
  t991 = extract<39:32>(v10961)
  t992 = extract<31:24>(v10961)
  t993 = extract<23:16>(v10961)
  t994 = extract<15:8>(v10961)
  t995 = extract<63:56>(v10953)
  t996 = extract<55:48>(v10953)
  t997 = extract<47:40>(v10953)
  t998 = extract<39:32>(v10953)
  t999 = extract<31:24>(v10953)
  t1000 = extract<23:16>(v10953)
  t1001 = extract<15:8>(v10953)
  t1002 = extract<31:0>(v11041)
  t1003 = extract<31:0>(v11245)
  t1004 = extract<31:0>(v11252)
  t1005 = extract<31:0>(v11283)
  t1006 = extract<7:0>(v11328)
  t1007 = extract<31:24>(v11237)
  t1008 = extract<23:16>(v11237)
  t1009 = extract<15:8>(v11237)
  t1010 = extract<7:0>(v11237)
  t1011 = extract<31:0>(v11237)
  t1012 = extract<15:8>(v11346)
  t1013 = extract<7:0>(v11346)
  t1014 = extract<15:0>(v11346)
  t1015 = concat(v10981, v10982, v10983, v10984, v10985, v10986, v10987, v10988, v10992, v10993, v10994, v10995, v10996, v10997, v10998, v10999)
  t1016 = extract<63:56>(v11654)
  t1017 = extract<55:48>(v11654)
  t1018 = extract<47:40>(v11654)
  t1019 = extract<39:32>(v11654)
  t1020 = extract<31:24>(v11654)
  t1021 = extract<23:16>(v11654)
  t1022 = extract<15:8>(v11654)
  t1023 = extract<63:56>(v11658)
  t1024 = extract<55:48>(v11658)
  t1025 = extract<47:40>(v11658)
  t1026 = extract<39:32>(v11658)
  t1027 = extract<31:24>(v11658)
  t1028 = extract<23:16>(v11658)
  t1029 = extract<15:8>(v11658)
  t1030 = extract<63:56>(v11678)
  t1031 = extract<55:48>(v11678)
  t1032 = extract<47:40>(v11678)
  t1033 = extract<39:32>(v11678)
  t1034 = extract<31:24>(v11678)
  t1035 = extract<23:16>(v11678)
  t1036 = extract<63:56>(v11674)
  t1037 = extract<55:48>(v11674)
  t1038 = extract<47:40>(v11674)
  t1039 = extract<39:32>(v11674)
  t1040 = extract<31:24>(v11674)
  t1041 = extract<23:16>(v11674)
  t1042 = extract<15:8>(v11674)
  t1043 = extract<63:56>(v11632)
  t1044 = extract<55:48>(v11632)
  t1045 = extract<47:40>(v11632)
  t1046 = extract<39:32>(v11632)
  t1047 = extract<31:24>(v11632)
  t1048 = extract<23:16>(v11632)
  t1049 = extract<15:8>(v11632)
  t1050 = extract<63:56>(v11666)
  t1051 = extract<55:48>(v11666)
  t1052 = extract<47:40>(v11666)
  t1053 = extract<39:32>(v11666)
  t1054 = extract<31:24>(v11666)
  t1055 = extract<23:16>(v11666)
  t1056 = extract<15:8>(v11666)
  t1057 = extract<31:0>(v11646)
  t1058 = (extract<31:0>(v11852) * 0xe5d38c97)
  t1059 = (v11881 ^ 0xd09128d4)
  t1060 = extract<7:0>(v11896)
  t1061 = (0x2 * extract<7:0>(v11896))
  t1062 = (0x3 * extract<7:0>(v11896))
  t1063 = (0x4 * extract<7:0>(v11896))
  t1064 = (0x5 * extract<7:0>(v11896))
  t1065 = (0x6 * extract<7:0>(v11896))
  t1066 = (0x7 * extract<7:0>(v11896))
  t1067 = (0x8 * extract<7:0>(v11896))
  t1068 = (0x9 * extract<7:0>(v11896))
  t1069 = (0xa * extract<7:0>(v11896))
  t1070 = (0xb * extract<7:0>(v11896))
  t1071 = (0xc * extract<7:0>(v11896))
  t1072 = (0xd * extract<7:0>(v11896))
  t1073 = (0xe * extract<7:0>(v11896))
  t1074 = (0xf * extract<7:0>(v11896))
  t1075 = (0x10 * extract<7:0>(v11896))
  t1076 = (0x11 * extract<7:0>(v11896))
  t1077 = (0x12 * extract<7:0>(v11896))
  t1078 = (0x13 * extract<7:0>(v11896))
  t1079 = (0x14 * extract<7:0>(v11896))
  t1080 = (0x15 * extract<7:0>(v11896))
  t1081 = (0x16 * extract<7:0>(v11896))
  t1082 = (0x17 * extract<7:0>(v11896))
  t1083 = (0x18 * extract<7:0>(v11896))
  t1084 = (0x19 * extract<7:0>(v11896))
  t1085 = (0x1a * extract<7:0>(v11896))
  t1086 = (0x1b * extract<7:0>(v11896))
  t1087 = (0x1c * extract<7:0>(v11896))
  t1088 = (0x1d * extract<7:0>(v11896))
  t1089 = (0x1e * extract<7:0>(v11896))
  t1090 = (0x1f * extract<7:0>(v11896))
  t1091 = (0x20 * extract<7:0>(v11896))
  t1092 = (0x21 * extract<7:0>(v11896))
  t1093 = (0x22 * extract<7:0>(v11896))
  t1094 = (0x23 * extract<7:0>(v11896))
  t1095 = (0x24 * extract<7:0>(v11896))
  t1096 = (0x25 * extract<7:0>(v11896))
  t1097 = (0x26 * extract<7:0>(v11896))
  t1098 = (0x27 * extract<7:0>(v11896))
  t1099 = (0x28 * extract<7:0>(v11896))
  t1100 = (0x29 * extract<7:0>(v11896))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810c73b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809abe9d: mov rbp, rsp
    rbp = v2770;

    // 0x1809abea7: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x1809abeaf: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1809abee4: mov rax, r14
    rax = v2829;

    // 0x1809abee7: sub rax, r9
    rax = t1;

    // 0x1809abeea: mov rcx, rdx
    rcx = v2827;

    // 0x1809abeed: mov r8, rdx
    r8 = v2827;

    // 0x1809abef0: imul rcx, rax
    rcx = v2833;

    // 0x1809abf51: xor rsi, qword ptr [r12 + 0x120]
    rsi = t2;

    // 0x1809abf6d: add rdx, qword ptr [r12 + 0xf0]
    rdx = t3;

    // 0x1809abf7c: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1809abf87: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1809abf93: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1809abf9f: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1809abfa4: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1809abfb3: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1809abfc2: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1809abfca: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1809abff4: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1809abffd: mov r10, qword ptr [r12 + 0xc8]
    r10 = v2051;

    // 0x1809ac01f: sub rax, rcx
    rax = t4;

    // 0x1809ac02c: add rdx, rax
    rdx = t5;

    // 0x1809ac02f: imul rdx, r8
    rdx = v3159;

    // 0x1809ac033: add rcx, r9
    rcx = t6;

    // 0x1809ac036: add rcx, rdx
    rcx = t7;

    // 0x1809ac058: mov rcx, r14
    rcx = v3217;

    // 0x1809ac06b: imul rdx, r8
    rdx = v3237;

    // 0x1809ac091: mov rcx, r14
    rcx = v3217;

    // 0x1809ac0a4: imul rdx, r8
    rdx = v3307;

    // 0x1809ac0f1: mov rcx, r14
    rcx = v3217;

    // 0x1809ac104: imul rdx, r8
    rdx = v3410;

    // 0x1809ac13b: mov rcx, r14
    rcx = v3217;

    // 0x1809ac14e: imul rdx, r8
    rdx = v3496;

    // 0x1809ac171: imul rcx, rsi
    rcx = t8;

    // 0x1809ac175: mov r9, rsi
    r9 = v3026;

    // 0x1809ac189: mov rdx, rcx
    rdx = v3547;

    // 0x1809ac18c: mov rdi, rcx
    rdi = v3547;

    // 0x1809ac193: xor rdx, rax
    rdx = t9;

    // 0x1809ac196: imul rdx, rax
    rdx = t10;

    // 0x1809ac19a: mov rcx, rdx
    rcx = v3588;

    // 0x1809ac19d: shr rcx, 0x3c
    rcx = t11;

    // 0x1809ac1a1: mov rbx, rdx
    rbx = v3588;

    // 0x1809ac1a4: shr rbx, 0x20
    rbx = t12;

    // 0x1809ac1a8: shr rbx, cl
    rbx = t13;

    // 0x1809ac1b5: xor rdi, rsi
    rdi = t14;

    // 0x1809ac1b8: imul rdi, rsi
    rdi = t15;

    // 0x1809ac1bc: mov rcx, rdi
    rcx = v3626;

    // 0x1809ac1bf: shr rcx, 0x3c
    rcx = t16;

    // 0x1809ac1c3: mov r15, rdi
    r15 = v3626;

    // 0x1809ac1c6: shr r15, 0x20
    r15 = t17;

    // 0x1809ac1ca: shr r15, cl
    r15 = t18;

    // 0x1809ac1cd: xor rbx, rdx
    rbx = t19;

    // 0x1809ac1d0: imul rbx, rax
    rbx = t20;

    // 0x1809ac1db: xor r15, rdi
    r15 = t21;

    // 0x1809ac1de: imul r15, rsi
    r15 = t22;

    // 0x1809ac1e9: mov rdx, r11
    rdx = v3054;

    // 0x1809ac1ef: mov rax, r15
    rax = v3684;

    // 0x1809ac1f2: xor rax, rbx
    rax = t23;

    // 0x1809ac1ff: xor rcx, rax
    rcx = t24;

    // 0x1809ac209: mov rsi, rax
    rsi = v3711;

    // 0x1809ac213: mov rax, rdx
    rax = v3701;

    // 0x1809ac216: mov rbx, rdx
    rbx = v3701;

    // 0x1809ac21d: sub rax, rcx
    rax = t25;

    // 0x1809ac22a: add rcx, rax
    rcx = t26;

    // 0x1809ac22d: mov rdi, rcx
    rdi = v3776;

    // 0x1809ac244: mov rcx, r14
    rcx = v3217;

    // 0x1809ac257: imul rdx, r8
    rdx = v3818;

    // 0x1809ac275: mov rcx, r11
    rcx = v3054;

    // 0x1809ac285: mov r15, rcx
    r15 = v3870;

    // 0x1809ac2a3: xor rdx, rsi
    rdx = t27;

    // 0x1809ac2ad: mov rsi, rbx
    rsi = v3753;

    // 0x1809ac2b0: sub rsi, rdx
    rsi = t28;

    // 0x1809ac2be: add r10, rdi
    r10 = t29;

    // 0x1809ac2c8: imul rcx, r8
    rcx = v3901;

    // 0x1809ac2cc: mov r10, r8
    r10 = v2843;

    // 0x1809ac2e6: mov rdi, rsi
    rdi = v4020;

    // 0x1809ac311: imul rsi, rdi
    rsi = v4073;

    // 0x1809ac338: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3357;

    // 0x1809ac350: imul rsi, rdx
    rsi = v4148;

    // 0x1809ac354: mov rdi, qword ptr [rsi + rax]
    rdi = v4125;

    // 0x1809ac362: imul r8, r9
    r8 = t30;

    // 0x1809ac370: and rax, r8
    rax = t31;

    // 0x1809ac373: mov rcx, rax
    rcx = v4170;

    // 0x1809ac37a: lea rsi, [rdi + r8]
    rsi = t32;

    // 0x1809ac388: and rsi, rax
    rsi = t33;

    // 0x1809ac38b: mov rax, rdi
    rax = v4160;

    // 0x1809ac392: mov rdx, r8
    rdx = v4164;

    // 0x1809ac395: shr rdx, 0x25
    rdx = t34;

    // 0x1809ac3a0: adc eax, edx
    rax = t35;

    // 0x1809ac3a2: shl rax, 0x25
    rax = t36;

    // 0x1809ac3a6: sub rsi, r11
    rsi = t37;

    // 0x1809ac3a9: add rsi, rax
    rsi = t38;

    // 0x1809ac3ac: imul rsi, r10
    rsi = v4262;

    // 0x1809ac3e0: mov r12, rdi
    r12 = v4160;

    // 0x1809ac3e7: mov r10, r11
    r10 = v4276;

    // 0x1809ac417: mov r15, r11
    r15 = v4276;

    // 0x1809ac456: sub rax, rsi
    rax = t39;

    // 0x1809ac459: add rax, rdx
    rax = t40;

    // 0x1809ac45c: mov r12, qword ptr [rbp - 0x70]
    r12 = v4020;

    // 0x1809ac460: imul rax, r12
    rax = v4517;

    // 0x1809ac464: add rax, rsi
    rax = t41;

    // 0x1809ac467: lea rcx, [rax + rbp]
    rcx = t42;

    // 0x1809ac46b: add rcx, -0xd0
    rcx = t43;

    // 0x1809ac472: neg rax
    rax = t44;

    // 0x1809ac475: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4110;

    // 0x1809ac479: imul rax, rbx
    rax = v4549;

    // 0x1809ac48e: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x1809ac495: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3870;

    // 0x1809ac4b9: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2843;

    // 0x1809ac4bd: imul rcx, rsi
    rcx = v4599;

    // 0x1809ac4d1: imul rdx, r12
    rdx = v4640;

    // 0x1809ac4e5: imul rdx, rbx
    rdx = v4670;

    // 0x1809ac4e9: mov rcx, qword ptr [rdx + rax]
    rcx = v4125;

    // 0x1809ac4ed: add r8, rcx
    r8 = t45;

    // 0x1809ac4fa: and r8, rax
    r8 = t46;

    // 0x1809ac50a: mov rax, qword ptr [rbp - 0x50]
    rax = v3701;

    // 0x1809ac511: mov rdx, rcx
    rdx = v4682;

    // 0x1809ac51c: adc edx, dword ptr [rbp - 0x30]
    rdx = t47;

    // 0x1809ac51f: shl rdx, 0x25
    rdx = t48;

    // 0x1809ac530: add r8, rax
    r8 = t49;

    // 0x1809ac533: add r8, rdx
    r8 = t50;

    // 0x1809ac536: imul r8, rsi
    r8 = v4771;

    // 0x1809ac541: mov rsi, rcx
    rsi = v4682;

    // 0x1809ac59e: sub r9, r8
    r9 = t51;

    // 0x1809ac5a1: imul r9, r12
    r9 = v4957;

    // 0x1809ac5a5: sub r14, r8
    r14 = t52;

    // 0x1809ac5a8: sub r14, rbx
    r14 = t53;

    // 0x1809ac5ab: sub r14, r9
    r14 = t54;

    // 0x1809ac5b8: add r14, rax
    r14 = t55;

    // 0x1809ac5c2: add rbx, r8
    rbx = t56;

    // 0x1809ac5c5: add rbx, r9
    rbx = t57;

    // 0x1809ac5c8: imul r14, qword ptr [rbp - 0x78]
    r14 = v4995;

    // 0x1809ac5cd: add rbx, r14
    rbx = t58;

    // 0x1809ac5d7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2794;

    // 0x1809ac60a: mov r13, qword ptr [rbp - 0x40]
    r13 = v4563;

    // 0x1809ac619: mov r8, rsi
    r8 = v5109;

    // 0x1809ac677: imul r10, qword ptr [rbp - 0xf0]
    r10 = t59;

    // 0x1809ac67f: mov rdx, r10
    rdx = v5298;

    // 0x1809ac682: shr rdx, 4
    rdx = t60;

    // 0x1809ac68b: mov ebx, edx
    rbx = t61;

    // 0x1809ac68d: and ebx, edi
    rbx = t62;

    // 0x1809ac68f: xor ebx, r10d
    rbx = t63;

    // 0x1809ac692: mov rsi, r10
    rsi = v5298;

    // 0x1809ac695: shr rsi, 0x11
    rsi = t64;

    // 0x1809ac699: and edi, esi
    rdi = t65;

    // 0x1809ac69b: xor edi, ebx
    rdi = t66;

    // 0x1809ac69d: mov r8d, r10d
    r8 = t67;

    // 0x1809ac6a0: shr r8d, 0xc
    r8 = t68;

    // 0x1809ac6a4: lea ebx, [r10 + r10]
    rbx = t69;

    // 0x1809ac6a8: xor ebx, r8d
    rbx = t70;

    // 0x1809ac6ab: mov r8d, esi
    r8 = t71;

    // 0x1809ac6ae: xor r8d, edx
    r8 = t72;

    // 0x1809ac6b1: xor ebx, r8d
    rbx = t73;

    // 0x1809ac6b4: xor r8d, r10d
    r8 = t74;

    // 0x1809ac6b7: mov r9d, r10d
    r9 = t75;

    // 0x1809ac6ba: shl r9d, 0x10
    r9 = t76;

    // 0x1809ac6be: shl r8d, 8
    r8 = t77;

    // 0x1809ac6c2: xor r8d, r9d
    r8 = t78;

    // 0x1809ac6c5: lea r9d, [rdi*8]
    r9 = t79;

    // 0x1809ac6cd: xor r8d, r9d
    r8 = t80;

    // 0x1809ac6d0: mov r9, r10
    r9 = v5298;

    // 0x1809ac6d3: shr r10d, 0x18
    r10 = t81;

    // 0x1809ac6d7: mov r14d, r9d
    r14 = t82;

    // 0x1809ac6da: shr r14d, 0x1d
    r14 = t83;

    // 0x1809ac6de: mov r15, r9
    r15 = v5444;

    // 0x1809ac6e1: shr r15, 0xb
    r15 = t84;

    // 0x1809ac6e5: mov eax, r15d
    rax = t85;

    // 0x1809ac6e8: xor r15b, r10b
    r15 = t86;

    // 0x1809ac6eb: xor r10d, r14d
    r10 = t87;

    // 0x1809ac6ee: mov r11, r9
    r11 = v5444;

    // 0x1809ac6f1: shr r11, 0x10
    r11 = t88;

    // 0x1809ac6f5: xor eax, r11d
    rax = t89;

    // 0x1809ac6f8: xor r10d, eax
    r10 = t90;

    // 0x1809ac6fb: and r10d, 7
    r10 = t91;

    // 0x1809ac6ff: or r8d, r10d
    r8 = t92;

    // 0x1809ac702: and r11d, 7
    r11 = t93;

    // 0x1809ac706: xor r11d, r14d
    r11 = t94;

    // 0x1809ac709: mov r10d, r9d
    r10 = t95;

    // 0x1809ac70c: shl r10d, 0xd
    r10 = t96;

    // 0x1809ac710: xor r10d, edi
    r10 = t97;

    // 0x1809ac713: xor esi, r9d
    rsi = t98;

    // 0x1809ac716: xor esi, edx
    rsi = t99;

    // 0x1809ac718: shl esi, 5
    rsi = t100;

    // 0x1809ac71b: xor esi, r10d
    rsi = t101;

    // 0x1809ac71e: movzx edx, r15b
    rdx = t102;

    // 0x1809ac722: and edx, 7
    rdx = t103;

    // 0x1809ac725: xor edx, r11d
    rdx = t104;

    // 0x1809ac728: lea edi, [rdx + rsi*8]
    rdi = t105;

    // 0x1809ac72b: and edi, r13d
    rdi = t106;

    // 0x1809ac72e: add edi, edi
    rdi = t107;

    // 0x1809ac730: lea edx, [r8 + r13]
    rdx = t108;

    // 0x1809ac734: mov r14, r13
    r14 = v5113;

    // 0x1809ac737: mov esi, edx
    rsi = t108;

    // 0x1809ac739: sub edx, edi
    rdx = t109;

    // 0x1809ac73b: xor ebx, r11d
    rbx = t110;

    // 0x1809ac73e: mov r11, r9
    r11 = v5444;

    // 0x1809ac748: mov edi, r11d
    rdi = t111;

    // 0x1809ac74b: shr edi, 3
    rdi = t112;

    // 0x1809ac74e: xor edi, eax
    rdi = t113;

    // 0x1809ac750: shr r9d, 0xf
    r9 = t114;

    // 0x1809ac754: and r9d, 0xf
    r9 = t115;

    // 0x1809ac758: lea r10d, [r11*4]
    r10 = t116;

    // 0x1809ac760: xor r10d, r9d
    r10 = t117;

    // 0x1809ac763: xor r10d, edi
    r10 = t118;

    // 0x1809ac766: mov edi, r11d
    rdi = t119;

    // 0x1809ac769: shr edi, 0x1c
    rdi = t120;

    // 0x1809ac76c: xor edi, r10d
    rdi = t121;

    // 0x1809ac776: and edi, r9d
    rdi = t122;

    // 0x1809ac77f: and r8d, r9d
    r8 = t123;

    // 0x1809ac782: and esi, r9d
    rsi = t124;

    // 0x1809ac785: and edx, r9d
    rdx = t125;

    // 0x1809ac796: adc di, 0
    rdi = t126;

    // 0x1809ac79d: adc bx, r9w
    rbx = t127;

    // 0x1809ac7a1: sub ebx, edi
    rbx = t128;

    // 0x1809ac7a3: add edx, ecx
    rdx = t129;

    // 0x1809ac7a5: shl ebx, 0x14
    rbx = t130;

    // 0x1809ac7a8: add edx, ebx
    rdx = t131;

    // 0x1809ac7aa: sub edx, r12d
    rdx = t132;

    // 0x1809ac7ad: mov rax, qword ptr [rbp - 0x18]
    rax = v3440;

    // 0x1809ac7bb: imul edx, dword ptr [rbp - 0x70]
    rdx = t132;

    // 0x1809ac7cd: mov rdi, rax
    rdi = v5898;

    // 0x1809ac7d0: mov r8, rax
    r8 = v5898;

    // 0x1809ac7d3: xor rdi, rsi
    rdi = v5900;

    // 0x1809ac7da: mov rcx, rdi
    rcx = v5913;

    // 0x1809ac7e1: mov rax, rdi
    rax = v5913;

    // 0x1809ac7eb: add ebx, edx
    rbx = t133;

    // 0x1809ac804: mov rsi, r8
    rsi = v5904;

    // 0x1809ac807: mov r11, r8
    r11 = v5904;

    // 0x1809ac80a: xor rsi, rdx
    rsi = v5969;

    // 0x1809ac811: mov rcx, rsi
    rcx = v5982;

    // 0x1809ac818: mov rdi, rsi
    rdi = v5982;

    // 0x1809ac825: mov r10, rdi
    r10 = v6011;

    // 0x1809ac832: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3000;

    // 0x1809ac839: mov r8, r9
    r8 = v6022;

    // 0x1809ac83c: xor r8, rdi
    r8 = t134;

    // 0x1809ac83f: imul r8, rdi
    r8 = t135;

    // 0x1809ac843: mov rcx, r8
    rcx = v6033;

    // 0x1809ac846: shr rcx, 0x3c
    rcx = t136;

    // 0x1809ac84a: mov rsi, r8
    rsi = v6033;

    // 0x1809ac84d: shr rsi, 0x20
    rsi = t137;

    // 0x1809ac851: shr rsi, cl
    rsi = t138;

    // 0x1809ac858: xor rsi, r8
    rsi = t139;

    // 0x1809ac85b: imul rsi, rdi
    rsi = t140;

    // 0x1809ac869: mov r8, r9
    r8 = v6022;

    // 0x1809ac86c: mov r13, r9
    r13 = v6022;

    // 0x1809ac86f: xor r8, rdi
    r8 = t141;

    // 0x1809ac872: imul r8, rdi
    r8 = t142;

    // 0x1809ac876: mov rcx, r8
    rcx = v6090;

    // 0x1809ac879: shr rcx, 0x3c
    rcx = t143;

    // 0x1809ac87d: mov rdx, r8
    rdx = v6090;

    // 0x1809ac880: shr rdx, 0x20
    rdx = t144;

    // 0x1809ac884: shr rdx, cl
    rdx = t145;

    // 0x1809ac887: xor rdx, r8
    rdx = t146;

    // 0x1809ac88a: imul rdx, rdi
    rdx = t147;

    // 0x1809ac88e: mov rcx, r10
    rcx = v6062;

    // 0x1809ac8a8: xor rsi, rdx
    rsi = t148;

    // 0x1809ac8b8: sete bl
    rbx = t149;

    // 0x1809ac8c8: mov rdi, r9
    rdi = v6022;

    // 0x1809ac8cb: xor rdi, rsi
    rdi = t150;

    // 0x1809ac8ce: imul rdi, rsi
    rdi = t151;

    // 0x1809ac8d2: mov rcx, rdi
    rcx = v6194;

    // 0x1809ac8d5: shr rcx, 0x3c
    rcx = t152;

    // 0x1809ac8d9: mov r8, rdi
    r8 = v6194;

    // 0x1809ac8dc: shr r8, 0x20
    r8 = t153;

    // 0x1809ac8e0: shr r8, cl
    r8 = t154;

    // 0x1809ac8e3: xor r8, rdi
    r8 = t155;

    // 0x1809ac8e6: imul r8, rsi
    r8 = t156;

    // 0x1809ac8ea: xor r8, rdx
    r8 = t157;

    // 0x1809ac8fa: sete r9b
    r9 = t158;

    // 0x1809ac90c: mov rdi, r13
    rdi = v6081;

    // 0x1809ac90f: xor rdi, rsi
    rdi = t159;

    // 0x1809ac912: imul rdi, rsi
    rdi = t160;

    // 0x1809ac916: mov rcx, rdi
    rcx = v6268;

    // 0x1809ac919: shr rcx, 0x3c
    rcx = t161;

    // 0x1809ac91d: mov r8, rdi
    r8 = v6268;

    // 0x1809ac920: shr r8, 0x20
    r8 = t162;

    // 0x1809ac924: shr r8, cl
    r8 = t163;

    // 0x1809ac927: xor r8, rdi
    r8 = t164;

    // 0x1809ac92a: imul r8, rsi
    r8 = t165;

    // 0x1809ac92e: xor r8, rdx
    r8 = t166;

    // 0x1809ac931: mov edx, r9d
    rdx = t167;

    // 0x1809ac934: and dl, bl
    rdx = t168;

    // 0x1809ac945: sete sil
    rsi = t169;

    // 0x1809ac949: mov ebx, esi
    rbx = t170;

    // 0x1809ac95b: mov rdi, r11
    rdi = v5973;

    // 0x1809ac95e: xor rdi, rsi
    rdi = v6354;

    // 0x1809ac965: mov rcx, rdi
    rcx = v6365;

    // 0x1809ac96c: mov r8, rdi
    r8 = v6365;

    // 0x1809ac97d: movzx ecx, dl
    rcx = t171;

    // 0x1809ac980: and ecx, ebx
    rcx = t172;

    // 0x1809ac982: mov ebx, ecx
    rbx = t172;

    // 0x1809ac9af: mov rsi, r11
    rsi = v5973;

    // 0x1809ac9b9: xor rsi, rdx
    rsi = v6461;

    // 0x1809ac9c0: mov rcx, rsi
    rcx = v6483;

    // 0x1809ac9c7: mov rdi, rsi
    rdi = v6483;

    // 0x1809ac9ed: mov r8, rdx
    r8 = v6547;

    // 0x1809ac9fe: mov rsi, r11
    rsi = v5973;

    // 0x1809aca01: xor rsi, rdx
    rsi = v6562;

    // 0x1809aca08: mov rcx, rsi
    rcx = v6573;

    // 0x1809aca0f: mov rdi, rsi
    rdi = v6573;

    // 0x1809aca4e: mov rdi, r14
    rdi = v5643;

    // 0x1809aca58: mov rcx, rdi
    rcx = v6668;

    // 0x1809aca5f: mov rsi, rdi
    rsi = v6668;

    // 0x1809aca7a: mov r8, r14
    r8 = v5643;

    // 0x1809aca84: mov rcx, r8
    rcx = v6719;

    // 0x1809aca8b: mov rdx, r8
    rdx = v6719;

    // 0x1809acaa9: mov r9, r14
    r9 = v5643;

    // 0x1809acab3: mov rcx, r9
    rcx = v6777;

    // 0x1809acaba: mov rdi, r9
    rdi = v6777;

    // 0x1809acad1: mov r12, rcx
    r12 = v6808;

    // 0x1809acaef: mov r9, r14
    r9 = v5643;

    // 0x1809acaf9: mov rcx, r9
    rcx = v6857;

    // 0x1809acb00: mov r8, r9
    r8 = v6857;

    // 0x1809acb17: mov rdi, rcx
    rdi = v6888;

    // 0x1809acb38: mov rdx, rcx
    rdx = v6928;

    // 0x1809acb48: or eax, ebx
    rax = t173;

    // 0x1809acb4e: imul r10, rax
    r10 = t174;

    // 0x1809acb5c: sub rax, r10
    rax = t175;

    // 0x1809acb5f: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x1809acb66: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2843;

    // 0x1809acb70: imul rax, rcx
    rax = v6982;

    // 0x1809acb74: mov rcx, rdi
    rcx = v6895;

    // 0x1809acb8f: mov r9, qword ptr [rbp - 0x48]
    r9 = v3547;

    // 0x1809acb93: mov rdi, r9
    rdi = v7042;

    // 0x1809acb96: xor rdi, rsi
    rdi = t176;

    // 0x1809acb99: imul rdi, rsi
    rdi = t177;

    // 0x1809acb9d: mov rcx, rdi
    rcx = v7053;

    // 0x1809acba0: shr rcx, 0x3c
    rcx = t178;

    // 0x1809acba4: mov rdx, rdi
    rdx = v7053;

    // 0x1809acba7: shr rdx, 0x20
    rdx = t179;

    // 0x1809acbab: shr rdx, cl
    rdx = t180;

    // 0x1809acbb8: mov r11, r9
    r11 = v7042;

    // 0x1809acbbb: xor r11, r8
    r11 = t181;

    // 0x1809acbbe: imul r11, r8
    r11 = t182;

    // 0x1809acbc2: mov rcx, r11
    rcx = v7093;

    // 0x1809acbc5: shr rcx, 0x3c
    rcx = t183;

    // 0x1809acbc9: mov r14, r11
    r14 = v7093;

    // 0x1809acbcc: shr r14, 0x20
    r14 = t184;

    // 0x1809acbd0: shr r14, cl
    r14 = t185;

    // 0x1809acbd3: xor rdx, rdi
    rdx = t186;

    // 0x1809acbd6: imul rdx, rsi
    rdx = t187;

    // 0x1809acbda: xor r14, r11
    r14 = t188;

    // 0x1809acbdd: imul r14, r8
    r14 = t189;

    // 0x1809acbe1: xor r14, rdx
    r14 = t190;

    // 0x1809acbee: xor rcx, r14
    rcx = t191;

    // 0x1809acbf8: sete r11b
    r11 = t192;

    // 0x1809acc0a: mov rdi, r9
    rdi = v7042;

    // 0x1809acc0d: xor rdi, rsi
    rdi = t193;

    // 0x1809acc10: imul rdi, rsi
    rdi = t194;

    // 0x1809acc14: mov rcx, rdi
    rcx = v7188;

    // 0x1809acc17: shr rcx, 0x3c
    rcx = t195;

    // 0x1809acc1b: mov r8, rdi
    r8 = v7188;

    // 0x1809acc1e: shr r8, 0x20
    r8 = t196;

    // 0x1809acc22: shr r8, cl
    r8 = t197;

    // 0x1809acc25: xor r8, rdi
    r8 = t198;

    // 0x1809acc28: imul r8, rsi
    r8 = t199;

    // 0x1809acc2c: xor r8, rdx
    r8 = t200;

    // 0x1809acc39: xor rcx, r8
    rcx = t201;

    // 0x1809acc43: sete r14b
    r14 = t202;

    // 0x1809acc55: mov rdi, r9
    rdi = v7042;

    // 0x1809acc58: xor rdi, rsi
    rdi = t203;

    // 0x1809acc5b: imul rdi, rsi
    rdi = t204;

    // 0x1809acc5f: mov rcx, rdi
    rcx = v7272;

    // 0x1809acc62: shr rcx, 0x3c
    rcx = t205;

    // 0x1809acc66: mov r8, rdi
    r8 = v7272;

    // 0x1809acc69: shr r8, 0x20
    r8 = t206;

    // 0x1809acc6d: shr r8, cl
    r8 = t207;

    // 0x1809acc70: xor r8, rdi
    r8 = t208;

    // 0x1809acc73: imul r8, rsi
    r8 = t209;

    // 0x1809acc77: mov esi, r14d
    rsi = t210;

    // 0x1809acc7a: and sil, r11b
    rsi = t211;

    // 0x1809acc7d: xor r8, rdx
    r8 = t212;

    // 0x1809acc8a: xor rcx, r8
    rcx = t213;

    // 0x1809acc94: sete dil
    rdi = t214;

    // 0x1809acca6: xor r9, r8
    r9 = t215;

    // 0x1809acca9: imul r9, r8
    r9 = t216;

    // 0x1809accad: mov rcx, r9
    rcx = v7364;

    // 0x1809accb0: shr rcx, 0x3c
    rcx = t217;

    // 0x1809accb4: mov r11, r9
    r11 = v7364;

    // 0x1809accb7: shr r11, 0x20
    r11 = t218;

    // 0x1809accbb: shr r11, cl
    r11 = t219;

    // 0x1809accbe: xor r11, r9
    r11 = t220;

    // 0x1809accc1: imul r11, r8
    r11 = t221;

    // 0x1809accc5: xor r11, rdx
    r11 = t222;

    // 0x1809accc8: add rax, r10
    rax = t223;

    // 0x1809acccb: sub r11, rax
    r11 = t224;

    // 0x1809accd8: add r10, r11
    r10 = t225;

    // 0x1809accdb: and sil, dil
    rsi = t226;

    // 0x1809accde: or sil, r12b
    rsi = t226;

    // 0x1809acce1: movzx ecx, sil
    rcx = t227;

    // 0x1809acce5: and ecx, ebx
    rcx = t228;

    // 0x1809acceb: imul r10, rcx
    r10 = t229;

    // 0x1809accf9: mov r8, r13
    r8 = v6081;

    // 0x1809accfc: xor r8, rsi
    r8 = t230;

    // 0x1809accff: imul r8, rsi
    r8 = t231;

    // 0x1809acd03: mov rcx, r8
    rcx = v7489;

    // 0x1809acd06: shr rcx, 0x3c
    rcx = t232;

    // 0x1809acd0a: mov rdx, r8
    rdx = v7489;

    // 0x1809acd0d: shr rdx, 0x20
    rdx = t233;

    // 0x1809acd11: shr rdx, cl
    rdx = t234;

    // 0x1809acd14: add r10, rax
    r10 = t235;

    // 0x1809acd17: xor rdx, r8
    rdx = t236;

    // 0x1809acd1a: imul rdx, rsi
    rdx = t237;

    // 0x1809acd28: mov rsi, r13
    rsi = v6081;

    // 0x1809acd2b: xor rsi, rax
    rsi = t238;

    // 0x1809acd2e: imul rsi, rax
    rsi = t239;

    // 0x1809acd32: mov rcx, rsi
    rcx = v7548;

    // 0x1809acd35: shr rcx, 0x3c
    rcx = t240;

    // 0x1809acd39: mov r8, rsi
    r8 = v7548;

    // 0x1809acd3c: shr r8, 0x20
    r8 = t241;

    // 0x1809acd40: shr r8, cl
    r8 = t242;

    // 0x1809acd43: xor r8, rsi
    r8 = t243;

    // 0x1809acd46: imul r8, rax
    r8 = t244;

    // 0x1809acd4a: xor r8, rdx
    r8 = t245;

    // 0x1809acd57: xor rax, r8
    rax = t246;

    // 0x1809acd64: mov r11, r13
    r11 = v6081;

    // 0x1809acd67: xor r11, r8
    r11 = t247;

    // 0x1809acd6a: imul r11, r8
    r11 = t248;

    // 0x1809acd6e: mov rcx, r11
    rcx = v7615;

    // 0x1809acd71: shr rcx, 0x3c
    rcx = t249;

    // 0x1809acd75: mov rsi, r11
    rsi = v7615;

    // 0x1809acd78: shr rsi, 0x20
    rsi = t250;

    // 0x1809acd7c: shr rsi, cl
    rsi = t251;

    // 0x1809acd7f: xor rsi, r11
    rsi = t252;

    // 0x1809acd82: imul rsi, r8
    rsi = t253;

    // 0x1809acd86: xor rsi, rdx
    rsi = t254;

    // 0x1809acd93: mov r11, r13
    r11 = v6081;

    // 0x1809acd96: xor r11, r8
    r11 = t255;

    // 0x1809acd99: imul r11, r8
    r11 = t256;

    // 0x1809acd9d: mov rcx, r11
    rcx = v7673;

    // 0x1809acda0: shr rcx, 0x3c
    rcx = t257;

    // 0x1809acda4: mov r14, r11
    r14 = v7673;

    // 0x1809acda7: shr r14, 0x20
    r14 = t258;

    // 0x1809acdab: shr r14, cl
    r14 = t259;

    // 0x1809acdb8: xor rcx, rsi
    rcx = t260;

    // 0x1809acdbb: or rcx, rax
    rcx = t261;

    // 0x1809acdbe: xor r14, r11
    r14 = t262;

    // 0x1809acdc1: imul r14, r8
    r14 = t263;

    // 0x1809acdc5: xor r14, rdx
    r14 = t264;

    // 0x1809acdd2: xor rax, r14
    rax = t265;

    // 0x1809acdd5: mov r9, r15
    r9 = v6990;

    // 0x1809acddb: mov r13, qword ptr [rbp - 0x70]
    r13 = v4020;

    // 0x1809acdec: sub rsi, r10
    rsi = t266;

    // 0x1809acdf6: imul rsi, rdx
    rsi = v7760;

    // 0x1809acdfa: mov r8, rsi
    r8 = v7781;

    // 0x1809acdfd: or rax, rcx
    rax = t267;

    // 0x1809ace0e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3056;

    // 0x1809ace20: mov rsi, rax
    rsi = v7802;

    // 0x1809ace23: mov rbx, rax
    rbx = v7802;

    // 0x1809ace26: xor rsi, rdx
    rsi = v7806;

    // 0x1809ace2d: mov rcx, rsi
    rcx = v7819;

    // 0x1809ace34: mov rax, rsi
    rax = v7819;

    // 0x1809ace48: mov r14, rbx
    r14 = v7810;

    // 0x1809ace4b: xor r14, r11
    r14 = v7848;

    // 0x1809ace52: mov rcx, r14
    rcx = v7859;

    // 0x1809ace59: mov r12, r14
    r12 = v7859;

    // 0x1809ace93: mov rsi, rbx
    rsi = v7810;

    // 0x1809ace96: xor rsi, rdx
    rsi = v7933;

    // 0x1809ace9d: mov rcx, rsi
    rcx = v7944;

    // 0x1809acea4: mov r11, rsi
    r11 = v7944;

    // 0x1809aced7: mov rsi, rbx
    rsi = v7810;

    // 0x1809aceda: mov r15, rbx
    r15 = v7810;

    // 0x1809acee4: xor rsi, rdx
    rsi = v8007;

    // 0x1809aceeb: mov rcx, rsi
    rcx = v8031;

    // 0x1809acef2: mov r11, rsi
    r11 = v8031;

    // 0x1809acf29: mov r11, r15
    r11 = v8011;

    // 0x1809acf2c: xor r11, rsi
    r11 = v8103;

    // 0x1809acf33: mov rcx, r11
    rcx = v8114;

    // 0x1809acf3a: mov r12, r11
    r12 = v8114;

    // 0x1809acf4e: sub r12, r10
    r12 = t268;

    // 0x1809acf51: mov r15, r8
    r15 = v7785;

    // 0x1809acf54: sub r12, r8
    r12 = t269;

    // 0x1809acf61: mov rsi, rdi
    rsi = v7800;

    // 0x1809acf64: mov r11, rdi
    r11 = v7800;

    // 0x1809acf67: xor r11, rax
    r11 = v8179;

    // 0x1809acf6e: mov rcx, r11
    rcx = v8192;

    // 0x1809acf75: mov r14, r11
    r14 = v8192;

    // 0x1809acf89: add r8, r12
    r8 = t270;

    // 0x1809acf9d: mov r11, rdi
    r11 = v7800;

    // 0x1809acfa0: xor r11, rax
    r11 = v8242;

    // 0x1809acfa7: mov rcx, r11
    rcx = v8253;

    // 0x1809acfae: mov r12, r11
    r12 = v8253;

    // 0x1809acfc1: or dl, byte ptr [rbp - 1]
    rdx = t271;

    // 0x1809acfc4: movzx eax, dl
    rax = t272;

    // 0x1809acfc7: and eax, r13d
    rax = t273;

    // 0x1809acfce: imul r8, rax
    r8 = t274;

    // 0x1809acfd5: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4110;

    // 0x1809acfdc: lea r13, [r15 + r8]
    r13 = t275;

    // 0x1809acfe0: add r13, r10
    r13 = t276;

    // 0x1809acfed: sub rdx, r13
    rdx = t277;

    // 0x1809acff7: imul rdx, rax
    rdx = v8357;

    // 0x1809ad022: mov rax, rsi
    rax = v8181;

    // 0x1809ad025: xor rax, r11
    rax = v8417;

    // 0x1809ad02c: mov rcx, rax
    rcx = v8428;

    // 0x1809ad033: mov r12, rax
    r12 = v8428;

    // 0x1809ad066: mov r12, rsi
    r12 = v8181;

    // 0x1809ad069: xor r12, rax
    r12 = v8491;

    // 0x1809ad070: mov rcx, r12
    rcx = v8502;

    // 0x1809ad077: mov r11, r12
    r11 = v8502;

    // 0x1809ad0b8: xor rsi, rdi
    rsi = v8593;

    // 0x1809ad0bf: mov rcx, rsi
    rcx = v8602;

    // 0x1809ad0c6: mov r11, rsi
    r11 = v8602;

    // 0x1809ad0da: sub r11, r10
    r11 = t278;

    // 0x1809ad0dd: sub r11, r15
    r11 = t279;

    // 0x1809ad0e0: sub r11, r8
    r11 = t280;

    // 0x1809ad0e3: sub r11, rdx
    r11 = t281;

    // 0x1809ad0f0: add rax, r11
    rax = t282;

    // 0x1809ad0f3: add r13, qword ptr [rbp - 0x110]
    r13 = t283;

    // 0x1809ad0fa: add r13, rdx
    r13 = t284;

    // 0x1809ad10b: add r13, rax
    r13 = v8699;

    // 0x1809ad10e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6928;

    // 0x1809ad126: mov r11, qword ptr [rbp - 0x68]
    r11 = t285;

    // 0x1809ad12a: add r11, rax
    r11 = t286;

    // 0x1809ad143: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7331;

    // 0x1809ad14a: or rcx, qword ptr [rbp - 0x120]
    rcx = t287;

    // 0x1809ad153: or rcx, qword ptr [rbp - 0x128]
    rcx = t288;

    // 0x1809ad15a: setne dl
    rdx = t289;

    // 0x1809ad15d: mov r8, rdx
    r8 = v8808;

    // 0x1809ad16a: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7810;

    // 0x1809ad171: mov r10, r15
    r10 = v8814;

    // 0x1809ad174: xor r10, rdx
    r10 = v8812;

    // 0x1809ad17b: mov rcx, r10
    rcx = v8825;

    // 0x1809ad182: mov rdi, r10
    rdi = v8825;

    // 0x1809ad196: mov r9, qword ptr [rbp - 0x90]
    r9 = v5031;

    // 0x1809ad19d: mov r14d, dword ptr [rbp - 0x88]
    r14 = t133;

    // 0x1809ad1a8: and r8d, esi
    r8 = t290;

    // 0x1809ad1c3: mov rsi, r15
    rsi = v8814;

    // 0x1809ad1c6: xor rsi, rdx
    rsi = v8897;

    // 0x1809ad1cd: mov rcx, rsi
    rcx = v8908;

    // 0x1809ad1d4: mov r9, rsi
    r9 = v8908;

    // 0x1809ad1f2: mov rdx, rdi
    rdx = v8966;

    // 0x1809ad1f5: or rdx, r8
    rdx = t291;

    // 0x1809ad1f8: mov rcx, rdx
    rcx = v8970;

    // 0x1809ad1fb: mov r12, rdx
    r12 = v8970;

    // 0x1809ad205: mov rsi, r11
    rsi = v8752;

    // 0x1809ad208: imul rcx, r11
    rcx = t292;

    // 0x1809ad219: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3911;

    // 0x1809ad220: sub rdx, rbx
    rdx = t293;

    // 0x1809ad223: sub rdx, rcx
    rdx = t294;

    // 0x1809ad230: add r10, rdx
    r10 = t295;

    // 0x1809ad233: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3931;

    // 0x1809ad23a: add rdx, qword ptr [rbp - 0xe0]
    rdx = t296;

    // 0x1809ad241: imul r10, qword ptr [rbp - 0x30]
    r10 = t297;

    // 0x1809ad246: sub rdx, r10
    rdx = t298;

    // 0x1809ad249: sub rdx, rcx
    rdx = t299;

    // 0x1809ad24c: add rdx, rax
    rdx = t300;

    // 0x1809ad24f: mov r11, rdx
    r11 = v9065;

    // 0x1809ad252: mov rax, rsi
    rax = v8992;

    // 0x1809ad255: sub rax, r10
    rax = t301;

    // 0x1809ad258: sub rax, rcx
    rax = t302;

    // 0x1809ad25b: mov rdx, rax
    rdx = v9085;

    // 0x1809ad25e: mov rax, rbx
    rax = v9007;

    // 0x1809ad261: add rax, qword ptr [rbp - 0xa0]
    rax = t303;

    // 0x1809ad268: add rax, rcx
    rax = t304;

    // 0x1809ad26b: add rax, r10
    rax = t305;

    // 0x1809ad26e: imul r11, qword ptr [rbp - 0x38]
    r11 = v9073;

    // 0x1809ad273: sub rdx, r11
    rdx = t306;

    // 0x1809ad276: add rax, r11
    rax = t307;

    // 0x1809ad279: mov rcx, rax
    rcx = v9133;

    // 0x1809ad286: add rax, rcx
    rax = t308;

    // 0x1809ad28e: add rax, rdx
    rax = v9145;

    // 0x1809ad29b: lea rdx, [rcx + r13]
    rdx = t309;

    // 0x1809ad29f: add rdx, 0x18c9a
    rdx = t310;

    // 0x1809ad2aa: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2673;

    // 0x1809ad2c2: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5973;

    // 0x1809ad2c9: mov rdx, rsi
    rdx = v9214;

    // 0x1809ad2cc: xor rdx, rax
    rdx = v9212;

    // 0x1809ad2d3: mov rcx, rdx
    rcx = v9225;

    // 0x1809ad2da: mov r8, rdx
    r8 = v9225;

    // 0x1809ad2f5: mov rdx, rsi
    rdx = v9214;

    // 0x1809ad2f8: xor rdx, rax
    rdx = v9265;

    // 0x1809ad2ff: mov rcx, rdx
    rcx = v9276;

    // 0x1809ad306: mov r13, rdx
    r13 = v9276;

    // 0x1809ad33f: mov rax, qword ptr [rbp - 0x20]
    rax = v2794;

    // 0x1809ad35e: mov r10, qword ptr [rbp - 0x150]
    r10 = v5444;

    // 0x1809ad365: mov r8d, r10d
    r8 = t311;

    // 0x1809ad368: shl r8d, cl
    r8 = t312;

    // 0x1809ad36b: imul rsi, qword ptr [rbp - 0x50]
    rsi = t313;

    // 0x1809ad370: add rsi, rdx
    rsi = t314;

    // 0x1809ad373: xor r8d, r10d
    r8 = t315;

    // 0x1809ad37e: mov edx, r8d
    rdx = t315;

    // 0x1809ad381: shr edx, cl
    rdx = t316;

    // 0x1809ad383: xor edx, r8d
    rdx = t317;

    // 0x1809ad38e: mov r8d, edx
    r8 = t317;

    // 0x1809ad391: shl r8d, cl
    r8 = t318;

    // 0x1809ad394: xor r8d, edx
    r8 = t319;

    // 0x1809ad397: rol r8d, 3
    r8 = t320;

    // 0x1809ad3a5: imul rdx, r8
    rdx = t321;

    // 0x1809ad3a9: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3026;

    // 0x1809ad3b0: sub rbx, rsi
    rbx = t322;

    // 0x1809ad3bd: add r15, rbx
    r15 = t323;

    // 0x1809ad3c0: imul r15, qword ptr [rbp - 0x40]
    r15 = v9510;

    // 0x1809ad3c5: add rsi, r15
    rsi = t324;

    // 0x1809ad3c8: mov r14, qword ptr [rbp - 0x100]
    r14 = v3041;

    // 0x1809ad3cf: sub r14, rsi
    r14 = t325;

    // 0x1809ad3dc: lea r11, [r14 + rcx]
    r11 = t326;

    // 0x1809ad3e0: imul r11, qword ptr [rbp - 0x48]
    r11 = t327;

    // 0x1809ad3e5: sub rdx, rsi
    rdx = t328;

    // 0x1809ad3e8: sub rcx, r11
    rcx = t329;

    // 0x1809ad3eb: add rdx, rcx
    rdx = t330;

    // 0x1809ad3ee: imul rdx, qword ptr [rbp - 0x18]
    rdx = v9564;

    // 0x1809ad3f3: add r14, rcx
    r14 = t331;

    // 0x1809ad3f6: sub r14, rdx
    r14 = t332;

    // 0x1809ad3f9: mov r10, qword ptr [rbp - 0x30]
    r10 = v8312;

    // 0x1809ad3fd: imul r14, r10
    r14 = t333;

    // 0x1809ad40e: sub r8, rsi
    r8 = t334;

    // 0x1809ad411: sub r8, r11
    r8 = t335;

    // 0x1809ad414: sub r8, rdx
    r8 = t336;

    // 0x1809ad417: sub r8, r14
    r8 = t337;

    // 0x1809ad424: add rax, r8
    rax = t338;

    // 0x1809ad427: add rcx, rbx
    rcx = t339;

    // 0x1809ad42a: sub rcx, r15
    rcx = t340;

    // 0x1809ad42d: add r11, rsi
    r11 = t341;

    // 0x1809ad430: sub rcx, rdx
    rcx = t342;

    // 0x1809ad433: add r11, rdx
    r11 = t343;

    // 0x1809ad436: sub rcx, r14
    rcx = t344;

    // 0x1809ad439: add r11, r14
    r11 = t345;

    // 0x1809ad43c: mov r15, qword ptr [rbp - 0x38]
    r15 = v8365;

    // 0x1809ad440: imul rax, r15
    rax = v9641;

    // 0x1809ad444: sub rcx, rax
    rcx = t346;

    // 0x1809ad447: add r11, rax
    r11 = t347;

    // 0x1809ad454: add rax, r11
    rax = t348;

    // 0x1809ad457: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8709;

    // 0x1809ad45f: add rax, rcx
    rax = v9729;

    // 0x1809ad470: xor rcx, qword ptr [rbp - 0xf8]
    rcx = t349;

    // 0x1809ad477: mov r14, qword ptr [rbp - 0x190]
    r14 = v3028;

    // 0x1809ad47e: sub r14, rcx
    r14 = t350;

    // 0x1809ad48b: add r14, rdx
    r14 = t351;

    // 0x1809ad48e: mov rsi, r12
    rsi = v8979;

    // 0x1809ad491: imul rsi, r14
    rsi = t352;

    // 0x1809ad49f: mov r12, qword ptr [rbp - 0x90]
    r12 = v8948;

    // 0x1809ad4a9: lea r11, [rcx + rsi]
    r11 = t353;

    // 0x1809ad4ad: sub r8, r11
    r8 = t354;

    // 0x1809ad4ba: add rax, r8
    rax = t355;

    // 0x1809ad4bd: imul rax, r10
    rax = t356;

    // 0x1809ad4c1: mov r8, qword ptr [rbp - 0x100]
    r8 = v3041;

    // 0x1809ad4c8: sub r8, rax
    r8 = t357;

    // 0x1809ad4cb: sub r8, rcx
    r8 = t358;

    // 0x1809ad4ce: sub r8, rsi
    r8 = t359;

    // 0x1809ad4d1: add r8, rdx
    r8 = t360;

    // 0x1809ad4d4: sub r14, rax
    r14 = t361;

    // 0x1809ad4d7: sub r14, rsi
    r14 = t362;

    // 0x1809ad4da: add rax, r11
    rax = t363;

    // 0x1809ad4dd: imul r8, r15
    r8 = v9858;

    // 0x1809ad4e1: sub r14, r8
    r14 = t364;

    // 0x1809ad4e4: add rax, r8
    rax = t365;

    // 0x1809ad4f1: add rcx, rax
    rcx = t366;

    // 0x1809ad4f8: add rcx, r14
    rcx = v9912;

    // 0x1809ad505: or rdi, rbx
    rdi = v9943;

    // 0x1809ad508: mov r11, rbx
    r11 = v9737;

    // 0x1809ad50b: or rdi, r10
    rdi = t367;

    // 0x1809ad50e: or rdi, qword ptr [rbp - 0x98]
    rdi = t368;

    // 0x1809ad515: mov rax, qword ptr [rbp - 0x1a8]
    rax = v2792;

    // 0x1809ad51c: mov r8, qword ptr [rbp - 0x178]
    r8 = v3776;

    // 0x1809ad523: add rax, r8
    rax = t369;

    // 0x1809ad526: imul rdi, rax
    rdi = t370;

    // 0x1809ad53b: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3720;

    // 0x1809ad542: add rax, rdx
    rax = t371;

    // 0x1809ad545: add rdi, rax
    rdi = t372;

    // 0x1809ad54f: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3967;

    // 0x1809ad556: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8970;

    // 0x1809ad55d: imul rdi, rsi
    rdi = t373;

    // 0x1809ad56b: mov r9, r12
    r9 = v9799;

    // 0x1809ad571: add rdx, rdi
    rdx = t374;

    // 0x1809ad574: sub rcx, rdx
    rcx = t375;

    // 0x1809ad581: add rdx, rcx
    rdx = t376;

    // 0x1809ad584: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v2941;

    // 0x1809ad58b: add rcx, r8
    rcx = t377;

    // 0x1809ad58e: imul rdx, r10
    rdx = t378;

    // 0x1809ad592: mov rbx, r10
    rbx = v9592;

    // 0x1809ad595: sub rcx, rdx
    rcx = t379;

    // 0x1809ad598: sub rcx, rdi
    rcx = t380;

    // 0x1809ad59b: sub rsi, rdx
    rsi = t381;

    // 0x1809ad59e: sub rsi, rdi
    rsi = t382;

    // 0x1809ad5a1: add rdi, rax
    rdi = t383;

    // 0x1809ad5a4: add rdi, rdx
    rdi = t384;

    // 0x1809ad5a7: imul rcx, r15
    rcx = v10097;

    // 0x1809ad5ab: mov rax, rsi
    rax = v10113;

    // 0x1809ad5ae: sub rax, rcx
    rax = t385;

    // 0x1809ad5b1: add rdi, rcx
    rdi = t386;

    // 0x1809ad5b8: mov r14, r11
    r14 = v9957;

    // 0x1809ad5bb: add rdi, rax
    rdi = v10151;

    // 0x1809ad5be: mov r12, rdi
    r12 = v10165;

    // 0x1809ad5c1: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3662;

    // 0x1809ad5c8: xor edx, dword ptr [rbp - 0x1a0]
    rdx = t387;

    // 0x1809ad5ce: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3711;

    // 0x1809ad5d5: lea eax, [rcx + 0x71]
    rax = t388;

    // 0x1809ad5d8: xor ecx, 0xfc87aaef
    rcx = t389;

    // 0x1809ad5de: add ecx, 0x4fa78f4e
    rcx = t390;

    // 0x1809ad5eb: xor edx, 0xe5198ad3
    rdx = t391;

    // 0x1809ad5f1: add edx, ecx
    rdx = t391;

    // 0x1809ad5f3: add edx, 0x147f9116
    rdx = t392;

    // 0x1809ad5f9: movzx ecx, al
    rcx = t393;

    // 0x1809ad5fc: mov esi, ecx
    rsi = t393;

    // 0x1809ad5fe: and esi, 0x1f
    rsi = t394;

    // 0x1809ad601: mov rax, qword ptr [rbp - 0x20]
    rax = v2794;

    // 0x1809ad60d: imul eax, esi
    rax = t395;

    // 0x1809ad610: mov esi, edx
    rsi = t392;

    // 0x1809ad612: shl esi, cl
    rsi = t396;

    // 0x1809ad614: mov ecx, eax
    rcx = t395;

    // 0x1809ad616: shr edx, cl
    rdx = t397;

    // 0x1809ad62a: or edx, esi
    rdx = t398;

    // 0x1809ad636: mov r11, qword ptr [rbp - 0x58]
    r11 = v3056;

    // 0x1809ad63e: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3337;

    // 0x1809ad655: imul rsi, qword ptr [rbp - 0x50]
    rsi = t399;

    // 0x1809ad65a: add r8, rsi
    r8 = t400;

    // 0x1809ad65d: mov rdi, rcx
    rdi = v10324;

    // 0x1809ad660: sub rdi, r8
    rdi = t401;

    // 0x1809ad663: add rax, rdi
    rax = t402;

    // 0x1809ad666: add rdx, rdi
    rdx = t403;

    // 0x1809ad676: sub r11, r8
    r11 = t404;

    // 0x1809ad679: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7810;

    // 0x1809ad680: sub r10, r8
    r10 = t404;

    // 0x1809ad683: add r10, rdi
    r10 = t405;

    // 0x1809ad686: imul rax, qword ptr [rbp - 0x40]
    rax = v10356;

    // 0x1809ad68b: sub rdx, rax
    rdx = t406;

    // 0x1809ad68e: imul rdx, qword ptr [rbp - 0x48]
    rdx = t407;

    // 0x1809ad693: mov r8, r11
    r8 = v10381;

    // 0x1809ad696: sub r8, rax
    r8 = t408;

    // 0x1809ad699: sub r8, rdx
    r8 = t409;

    // 0x1809ad6a6: add r11, r8
    r11 = t410;

    // 0x1809ad6a9: imul r11, qword ptr [rbp - 0x18]
    r11 = v10443;

    // 0x1809ad6ae: sub r10, rax
    r10 = t411;

    // 0x1809ad6b1: sub r10, rdx
    r10 = t412;

    // 0x1809ad6b4: sub r10, r11
    r10 = t413;

    // 0x1809ad6c1: add rdi, r10
    rdi = t414;

    // 0x1809ad6c4: imul rdi, rbx
    rdi = t415;

    // 0x1809ad6c8: sub r8, r11
    r8 = t416;

    // 0x1809ad6cb: sub r8, rdi
    r8 = t417;

    // 0x1809ad6ce: add r8, rcx
    r8 = t418;

    // 0x1809ad6d1: mov rcx, r14
    rcx = v10163;

    // 0x1809ad6d4: or rcx, r15
    rcx = v9705;

    // 0x1809ad6d7: imul r8, rcx
    r8 = v10509;

    // 0x1809ad6db: add rsi, qword ptr [rbp - 0x108]
    rsi = t419;

    // 0x1809ad6e2: add rsi, rax
    rsi = t420;

    // 0x1809ad6e5: add rsi, rdx
    rsi = t421;

    // 0x1809ad6e8: add rsi, r11
    rsi = t422;

    // 0x1809ad6eb: add rsi, rdi
    rsi = t423;

    // 0x1809ad6ee: add rsi, r8
    rsi = t424;

    // 0x1809ad708: mov rax, rcx
    rax = v10580;

    // 0x1809ad72c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6547;

    // 0x1809ad747: or edi, dword ptr [rbp - 0x10]
    rdi = t425;

    // 0x1809ad74a: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v2851;

    // 0x1809ad77b: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2673;

    // 0x1809ad78d: imul rcx, rdi
    rcx = t426;

    // 0x1809ad79a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4110;

    // 0x1809ad7b0: mov r9, qword ptr [rbp - 0x80]
    r9 = v2843;

    // 0x1809ad7b7: mov r10, qword ptr [rbp - 0x70]
    r10 = v4020;

    // 0x1809ad7c1: mov r14, qword ptr [rbp - 0x20]
    r14 = v2794;

    // 0x1809ad7d4: or al, byte ptr [rbp - 1]
    rax = t427;

    // 0x1809ad7d7: movzx edi, al
    rdi = t428;

    // 0x1809ad7da: and edi, r10d
    rdi = t429;

    // 0x1809ad7dd: or edi, r12d
    rdi = t430;

    // 0x1809ad7e0: mov al, byte ptr [rbp - 8]
    rax = t431;

    // 0x1809ad7e3: and al, byte ptr [rbp - 6]
    rax = t432;

    // 0x1809ad7e6: and al, byte ptr [rbp - 9]
    rax = t433;

    // 0x1809ad7e9: or al, byte ptr [rbp - 7]
    rax = t433;

    // 0x1809ad7ec: movzx eax, al
    rax = t434;

    // 0x1809ad7ef: and eax, r9d
    rax = t435;

    // 0x1809ad7f2: or eax, edi
    rax = t436;

    // 0x1809ad7f4: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3082;

    // 0x1809ad7fe: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v3069;

    // 0x1809ad808: sub rdi, rcx
    rdi = t437;

    // 0x1809ad80b: mov r11, rdi
    r11 = v10884;

    // 0x1809ad80e: sbb r10, r8
    r10 = t438;

    // 0x1809ad81b: add rdi, r11
    rdi = t439;

    // 0x1809ad81e: adc r10, rdx
    r10 = t440;

    // 0x1809ad821: imul r10, rax
    r10 = t441;

    // 0x1809ad825: mul rdi
    rax = t442;
    rdx = t443;

    // 0x1809ad828: add rdx, r10
    rdx = t444;

    // 0x1809ad82b: add rcx, qword ptr [rbp - 0x1d8]
    rcx = t445;

    // 0x1809ad832: adc r8, qword ptr [rbp - 0x1e0]
    r8 = t446;

    // 0x1809ad839: add rcx, rax
    rcx = t447;

    // 0x1809ad83c: adc r8, rdx
    r8 = t448;

    // 0x1809ad854: mov r12, rbx
    r12 = v10690;

    // 0x1809ad861: mov r11, qword ptr [rbp - 0x110]
    r11 = v2987;

    // 0x1809ad875: mov eax, dword ptr [rbp - 0xb4]
    rax = t449;

    // 0x1809ad87b: and al, byte ptr [rbp - 0xa]
    rax = t450;

    // 0x1809ad87e: and al, byte ptr [rbp - 0xb]
    rax = t451;

    // 0x1809ad881: mov esi, eax
    rsi = t452;

    // 0x1809ad889: mov r15, qword ptr [rbp - 0x60]
    r15 = v6547;

    // 0x1809ad890: or al, sil
    rax = t453;

    // 0x1809ad8a3: add rdi, qword ptr [rbp - 0x1e8]
    rdi = t454;

    // 0x1809ad8b0: or r15d, dword ptr [rbp - 0x10]
    r15 = t455;

    // 0x1809ad8c6: sub rcx, rdi
    rcx = t456;

    // 0x1809ad8c9: imul r15, rcx
    r15 = t457;

    // 0x1809ad8f3: mov r9, r15
    r9 = v11141;

    // 0x1809ad8f6: add r9, rdi
    r9 = t458;

    // 0x1809ad8f9: sub r8, r9
    r8 = t459;

    // 0x1809ad8fc: mov r15, qword ptr [rbp - 0x40]
    r15 = v6996;

    // 0x1809ad900: imul r8, r15
    r8 = v11186;

    // 0x1809ad908: sub r10, r9
    r10 = t460;

    // 0x1809ad90b: sub r10, r8
    r10 = t461;

    // 0x1809ad90e: add r8, r9
    r8 = t462;

    // 0x1809ad911: mov r9, qword ptr [rbp - 0x18]
    r9 = v7768;

    // 0x1809ad915: imul r10, r9
    r10 = v11215;

    // 0x1809ad919: add r8, r10
    r8 = t463;

    // 0x1809ad91c: mul bl
    rax = t464;

    // 0x1809ad91e: mov ebx, eax
    rbx = t465;

    // 0x1809ad920: sub dl, al
    rdx = t466;

    // 0x1809ad922: mov eax, edx
    rax = t467;

    // 0x1809ad924: mul r14b
    rax = t468;

    // 0x1809ad927: sub cl, bl
    rcx = t469;

    // 0x1809ad929: add sil, bl
    rsi = t470;

    // 0x1809ad92c: sub cl, al
    rcx = t471;

    // 0x1809ad92e: add sil, al
    rsi = t472;

    // 0x1809ad931: mov eax, ecx
    rax = t473;

    // 0x1809ad933: mul r9b
    rax = t474;

    // 0x1809ad936: add sil, al
    rsi = t475;

    // 0x1809ad939: add sil, 0x8b
    rsi = t476;

    // 0x1809ad945: mov rax, r8
    rax = v11237;

    // 0x1809ad948: shr rax, 0x30
    rax = t477;

    // 0x1809ad95c: shr r8, 0x20
    r8 = t478;

    // 0x1809ad969: shr rdi, 0x38
    rdi = t479;

    // 0x1809ad975: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v3013;

    // 0x1809ad99e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6958;

    // 0x1809ad9a2: imul rax, rcx
    rax = t480;

    // 0x1809ad9b0: imul rdx, rcx
    rdx = t481;

    // 0x1809ad9be: lea rcx, [rdx + rdi]
    rcx = t482;

    // 0x1809ad9c2: imul rcx, r15
    rcx = v11416;

    // 0x1809ad9c6: sub rdx, rcx
    rdx = t483;

    // 0x1809ad9d3: add rsi, rdx
    rsi = t484;

    // 0x1809ad9d6: imul rsi, qword ptr [rbp - 0x48]
    rsi = t485;

    // 0x1809ad9db: sub rdx, rsi
    rdx = t486;

    // 0x1809ad9de: add rdi, rdx
    rdi = t487;

    // 0x1809ad9e1: imul rdi, r9
    rdi = v11452;

    // 0x1809ad9e5: sub rdx, rdi
    rdx = t488;

    // 0x1809ad9e8: mov r11, rdi
    r11 = v11460;

    // 0x1809ad9f5: add rdi, rdx
    rdi = t489;

    // 0x1809ad9f8: imul rdi, qword ptr [rbp - 0x30]
    rdi = t490;

    // 0x1809ad9fd: sub rdx, rdi
    rdx = t491;

    // 0x1809ada0a: add r8, rdx
    r8 = t492;

    // 0x1809ada0d: imul r8, qword ptr [rbp - 0x38]
    r8 = v11498;

    // 0x1809ada12: sub rdx, r8
    rdx = t493;

    // 0x1809ada1f: add r9, rdx
    r9 = t494;

    // 0x1809ada27: add rax, r10
    rax = t495;

    // 0x1809ada2a: add rax, rcx
    rax = t496;

    // 0x1809ada2d: add rax, rsi
    rax = t497;

    // 0x1809ada30: add rax, r11
    rax = t498;

    // 0x1809ada33: add rax, rdi
    rax = t499;

    // 0x1809ada36: add rax, r8
    rax = t500;

    // 0x1809ada39: add rax, r9
    rax = v11572;

    // 0x1809ada46: add rcx, rax
    rcx = t501;

    // 0x1809ada49: add rcx, qword ptr [rbp - 0x68]
    rcx = t502;

    // 0x1809ada54: pop rbp
    rbp = v2057;

    // 0x1803e7aab: mov rsp, r12
    rsp = v11002;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9157;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9743;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9924;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10009;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10173;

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
    rax = v10570;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t503;

    // 0x18019740c: mov rsi, r9
    rsi = v11660;

    // 0x18019740f: mov ebx, ecx
    rbx = t504;

    // 0x18019741b: imul r9, rax
    r9 = t505;

    // 0x18019741f: mov r13, r9
    r13 = v11810;

    // 0x180197422: shr r13, 0x20
    r13 = t506;

    // 0x180197426: mov rcx, r9
    rcx = v11810;

    // 0x180197429: shr rcx, 0x3c
    rcx = t507;

    // 0x18019742d: shr r13, cl
    r13 = t508;

    // 0x180197430: mov rdi, rdx
    rdi = v11648;

    // 0x180197433: xor r13, r9
    r13 = t509;

    // 0x180197436: imul r13, rax
    r13 = t510;

    // 0x18019743a: xor r13, rsi
    r13 = t511;

    // 0x180197447: imul rax, r13
    rax = t512;

    // 0x180197455: xor r9, rsi
    r9 = t513;

    // 0x180197458: xor r9, rax
    r9 = t514;

    // 0x18019745b: imul ecx, r13d, 0xe5d38c97
    rcx = t515;

    // 0x180197462: xor ecx, 0xd09128d4
    rcx = t516;

    // 0x180197472: imul rax, r13
    rax = t517;

    // 0x18019747d: sub r10, rax
    r10 = t518;

    // 0x180197480: lea r15, [rsp + 0x20]
    r15 = 0x7fff001fedb0;

    // 0x180197485: mov rdx, r8
    rdx = v11638;

    // 0x180197488: mov r8, r15
    r8 = v11910;

    // 0x18019748b: call r10
    rsp = 0x7fff001fed88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t519;
    *(uint8_t*)0x7fff001fee4e = t520;
    *(uint8_t*)0x7fff001fee4d = t521;
    *(uint8_t*)0x7fff001fee4c = t522;
    *(uint8_t*)0x7fff001fee4b = t523;
    *(uint8_t*)0x7fff001fee4a = t524;
    *(uint8_t*)0x7fff001fee49 = t525;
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
    *(uint8_t*)0x7fff001fee7f = t526;
    *(uint8_t*)0x7fff001fee7e = t527;
    *(uint8_t*)0x7fff001fee7d = t528;
    *(uint8_t*)0x7fff001fee7c = t529;
    *(uint8_t*)0x7fff001fee7b = t530;
    *(uint8_t*)0x7fff001fee7a = t531;
    *(uint8_t*)0x7fff001fee79 = t532;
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
    *(uint8_t*)0x7fff001fee27 = t533;
    *(uint8_t*)0x7fff001fee26 = t534;
    *(uint8_t*)0x7fff001fee25 = t535;
    *(uint8_t*)0x7fff001fee24 = t536;
    *(uint8_t*)0x7fff001fee23 = t537;
    *(uint8_t*)0x7fff001fee22 = t538;
    *(uint8_t*)0x7fff001fee21 = t539;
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
    *(uint8_t*)0x7fff001feebf = t540;
    *(uint8_t*)0x7fff001feebe = t541;
    *(uint8_t*)0x7fff001feebd = t542;
    *(uint8_t*)0x7fff001feebc = t543;
    *(uint8_t*)0x7fff001feebb = t544;
    *(uint8_t*)0x7fff001feeba = t545;
    *(uint8_t*)0x7fff001feeb9 = t546;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t547;
    *(uint8_t*)0x7fff001feec6 = t548;
    *(uint8_t*)0x7fff001feec5 = t549;
    *(uint8_t*)0x7fff001feec4 = t550;
    *(uint8_t*)0x7fff001feec3 = t551;
    *(uint8_t*)0x7fff001feec2 = t552;
    *(uint8_t*)0x7fff001feec1 = t553;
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
    *(uint8_t*)0x7fff001feee7 = t554;
    *(uint8_t*)0x7fff001feee6 = t555;
    *(uint8_t*)0x7fff001feee5 = t556;
    *(uint8_t*)0x7fff001feee4 = t557;
    *(uint8_t*)0x7fff001feee3 = t558;
    *(uint8_t*)0x7fff001feee2 = t559;
    *(uint8_t*)0x7fff001feee1 = t560;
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
    *(uint8_t*)0x7fff001feeff = t561;
    *(uint8_t*)0x7fff001feefe = t562;
    *(uint8_t*)0x7fff001feefd = t563;
    *(uint8_t*)0x7fff001feefc = t564;
    *(uint8_t*)0x7fff001feefb = t565;
    *(uint8_t*)0x7fff001feefa = t566;
    *(uint8_t*)0x7fff001feef9 = t567;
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
    *(uint8_t*)0x7fff001fef0f = t568;
    *(uint8_t*)0x7fff001fef0e = t569;
    *(uint8_t*)0x7fff001fef0d = t570;
    *(uint8_t*)0x7fff001fef0c = t571;
    *(uint8_t*)0x7fff001fef0b = t572;
    *(uint8_t*)0x7fff001fef0a = t573;
    *(uint8_t*)0x7fff001fef09 = t574;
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
    *(uint8_t*)0x7fff001fef37 = t575;
    *(uint8_t*)0x7fff001fef36 = t576;
    *(uint8_t*)0x7fff001fef35 = t577;
    *(uint8_t*)0x7fff001fef34 = t578;
    *(uint8_t*)0x7fff001fef33 = t579;
    *(uint8_t*)0x7fff001fef32 = t580;
    *(uint8_t*)0x7fff001fef31 = t581;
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
    *(uint8_t*)0x7fff001fef67 = t582;
    *(uint8_t*)0x7fff001fef66 = t583;
    *(uint8_t*)0x7fff001fef65 = t584;
    *(uint8_t*)0x7fff001fef64 = t585;
    *(uint8_t*)0x7fff001fef63 = t586;
    *(uint8_t*)0x7fff001fef62 = t587;
    *(uint8_t*)0x7fff001fef61 = t588;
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
    *(uint8_t*)0x7fff001fef7f = t589;
    *(uint8_t*)0x7fff001fef7e = t590;
    *(uint8_t*)0x7fff001fef7d = t591;
    *(uint8_t*)0x7fff001fef7c = t592;
    *(uint8_t*)0x7fff001fef7b = t593;
    *(uint8_t*)0x7fff001fef7a = t594;
    *(uint8_t*)0x7fff001fef79 = t595;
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
    *(uint8_t*)0x7fff001fefbf = t596;
    *(uint8_t*)0x7fff001fefbe = t597;
    *(uint8_t*)0x7fff001fefbd = t598;
    *(uint8_t*)0x7fff001fefbc = t599;
    *(uint8_t*)0x7fff001fefbb = t600;
    *(uint8_t*)0x7fff001fefba = t601;
    *(uint8_t*)0x7fff001fefb9 = t602;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d1254: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810c73c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810c73d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809abe9c: push rbp
    *(uint8_t*)0x7fff001fee37 = t596;
    *(uint8_t*)0x7fff001fee36 = t597;
    *(uint8_t*)0x7fff001fee35 = t598;
    *(uint8_t*)0x7fff001fee34 = t599;
    *(uint8_t*)0x7fff001fee33 = t600;
    *(uint8_t*)0x7fff001fee32 = t601;
    *(uint8_t*)0x7fff001fee31 = t602;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809abec1: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcf149b4f9ad03fe9;

    // 0x1809abed7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcf149b4f9ad03fea;

    // 0x1809abf01: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x11;
    *(uint8_t*)0x7fff001fec66 = 0x8b;
    *(uint8_t*)0x7fff001fec65 = 0x49;
    *(uint8_t*)0x7fff001fec64 = 0x91;
    *(uint8_t*)0x7fff001fec63 = 0x2b;
    *(uint8_t*)0x7fff001fec62 = 0xef;
    *(uint8_t*)0x7fff001fec61 = 0x83;
    *(uint64_t*)0x7fff001fec60 = v2851;

    // 0x1809abf17: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x2d;
    *(uint8_t*)0x7fff001fec5e = 0xa7;
    *(uint8_t*)0x7fff001fec5d = 0x24;
    *(uint8_t*)0x7fff001fec5c = 0xa7;
    *(uint8_t*)0x7fff001fec5b = 0x27;
    *(uint8_t*)0x7fff001fec5a = 0x63;
    *(uint8_t*)0x7fff001fec59 = 0x72;
    *(uint64_t*)0x7fff001fec58 = v2878;

    // 0x1809abf22: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0xff;
    *(uint8_t*)0x7fff001fec56 = 0xff;
    *(uint8_t*)0x7fff001fec55 = 0xff;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0xff;
    *(uint8_t*)0x7fff001fec52 = 0xff;
    *(uint8_t*)0x7fff001fec51 = 0xff;
    *(uint64_t*)0x7fff001fec50 = v2897;

    // 0x1809abf59: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t603;
    *(uint8_t*)0x7fff001fec86 = t604;
    *(uint8_t*)0x7fff001fec85 = t605;
    *(uint8_t*)0x7fff001fec84 = t606;
    *(uint8_t*)0x7fff001fec83 = t607;
    *(uint8_t*)0x7fff001fec82 = t608;
    *(uint8_t*)0x7fff001fec81 = t609;
    *(uint64_t*)0x7fff001fec80 = v2941;

    // 0x1809abf75: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t610;
    *(uint8_t*)0x7fff001fec4e = t611;
    *(uint8_t*)0x7fff001fec4d = t612;
    *(uint8_t*)0x7fff001fec4c = t613;
    *(uint8_t*)0x7fff001fec4b = t614;
    *(uint8_t*)0x7fff001fec4a = t615;
    *(uint8_t*)0x7fff001fec49 = t616;
    *(uint64_t*)0x7fff001fec48 = v2968;

    // 0x1809abf80: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xbb;
    *(uint8_t*)0x7fff001fed26 = 0xa5;
    *(uint8_t*)0x7fff001fed25 = 0x5f;
    *(uint8_t*)0x7fff001fed24 = 0x57;
    *(uint8_t*)0x7fff001fed23 = 0x4b;
    *(uint8_t*)0x7fff001fed22 = 0x23;
    *(uint8_t*)0x7fff001fed21 = 0xde;
    *(uint64_t*)0x7fff001fed20 = v2987;

    // 0x1809abf8c: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t617;
    *(uint8_t*)0x7fff001fed56 = t618;
    *(uint8_t*)0x7fff001fed55 = t619;
    *(uint8_t*)0x7fff001fed54 = t620;
    *(uint8_t*)0x7fff001fed53 = t621;
    *(uint8_t*)0x7fff001fed52 = t622;
    *(uint8_t*)0x7fff001fed51 = t623;
    *(uint64_t*)0x7fff001fed50 = v3000;

    // 0x1809abf98: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x1;
    *(uint8_t*)0x7fff001fec43 = 0x7f;
    *(uint8_t*)0x7fff001fec42 = 0xff;
    *(uint8_t*)0x7fff001fec41 = 0xb6;
    *(uint64_t*)0x7fff001fec40 = v3013;

    // 0x1809abfac: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t624;
    *(uint8_t*)0x7fff001feca6 = t625;
    *(uint8_t*)0x7fff001feca5 = t626;
    *(uint8_t*)0x7fff001feca4 = t627;
    *(uint8_t*)0x7fff001feca3 = t628;
    *(uint8_t*)0x7fff001feca2 = t629;
    *(uint8_t*)0x7fff001feca1 = t630;
    *(uint64_t*)0x7fff001feca0 = v3028;

    // 0x1809abfbb: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t631;
    *(uint8_t*)0x7fff001fed36 = t632;
    *(uint8_t*)0x7fff001fed35 = t633;
    *(uint8_t*)0x7fff001fed34 = t634;
    *(uint8_t*)0x7fff001fed33 = t635;
    *(uint8_t*)0x7fff001fed32 = t636;
    *(uint8_t*)0x7fff001fed31 = t637;
    *(uint64_t*)0x7fff001fed30 = v3041;

    // 0x1809abfd2: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3056;

    // 0x1809abfde: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3069;

    // 0x1809abfed: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3082;

    // 0x1809abff9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t638;
    *(uint8_t*)0x7fff001fedce = t639;
    *(uint8_t*)0x7fff001fedcd = t640;
    *(uint8_t*)0x7fff001fedcc = t641;
    *(uint8_t*)0x7fff001fedcb = t642;
    *(uint8_t*)0x7fff001fedca = t643;
    *(uint8_t*)0x7fff001fedc9 = t644;
    *(uint64_t*)0x7fff001fedc8 = v3095;

    // 0x1809ac005: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t645;
    *(uint8_t*)0x7fff001fec8e = t646;
    *(uint8_t*)0x7fff001fec8d = t647;
    *(uint8_t*)0x7fff001fec8c = t648;
    *(uint8_t*)0x7fff001fec8b = t649;
    *(uint8_t*)0x7fff001fec8a = t650;
    *(uint8_t*)0x7fff001fec89 = t651;
    *(uint64_t*)0x7fff001fec88 = v2792;

    // 0x1809ac0bb: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x1f;
    *(uint8_t*)0x7fff001fec7e = 0xad;
    *(uint8_t*)0x7fff001fec7d = 0x2a;
    *(uint8_t*)0x7fff001fec7c = 0x75;
    *(uint8_t*)0x7fff001fec7b = 0x98;
    *(uint8_t*)0x7fff001fec7a = 0x38;
    *(uint8_t*)0x7fff001fec79 = 0xfe;
    *(uint64_t*)0x7fff001fec78 = v3337;

    // 0x1809ac0cf: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x31;
    *(uint8_t*)0x7fff001fed2e = 0xea;
    *(uint8_t*)0x7fff001fed2d = 0xe3;
    *(uint8_t*)0x7fff001fed2c = 0x66;
    *(uint8_t*)0x7fff001fed2b = 0xe0;
    *(uint8_t*)0x7fff001fed2a = 0xdd;
    *(uint8_t*)0x7fff001fed29 = 0x92;
    *(uint64_t*)0x7fff001fed28 = v3357;

    // 0x1809ac0e0: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed60 = v3357;

    // 0x1809ac117: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3440;

    // 0x1809ac162: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint8_t*)0x7fff001fed68 = 0xff;
    *(uint128_t*)0x7fff001fed60 = 0xffffffffffffffff2da724a727637240;

    // 0x1809ac178: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t652;
    *(uint8_t*)0x7fff001fed46 = t653;
    *(uint8_t*)0x7fff001fed45 = t654;
    *(uint8_t*)0x7fff001fed44 = t655;
    *(uint8_t*)0x7fff001fed43 = t656;
    *(uint8_t*)0x7fff001fed42 = t657;
    *(uint8_t*)0x7fff001fed41 = t658;
    *(uint64_t*)0x7fff001fed40 = v3026;

    // 0x1809ac18f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t659;
    *(uint8_t*)0x7fff001fedee = t660;
    *(uint8_t*)0x7fff001feded = t661;
    *(uint8_t*)0x7fff001fedec = t662;
    *(uint8_t*)0x7fff001fedeb = t663;
    *(uint8_t*)0x7fff001fedea = t664;
    *(uint8_t*)0x7fff001fede9 = t665;
    *(uint64_t*)0x7fff001fede8 = v3547;

    // 0x1809ac1d4: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = t666;
    *(uint8_t*)0x7fff001fec9e = t667;
    *(uint8_t*)0x7fff001fec9d = t668;
    *(uint8_t*)0x7fff001fec9c = t669;
    *(uint8_t*)0x7fff001fec9b = t670;
    *(uint8_t*)0x7fff001fec9a = t671;
    *(uint8_t*)0x7fff001fec99 = t672;
    *(uint64_t*)0x7fff001fec98 = v3662;

    // 0x1809ac1e2: mov qword ptr [rbp - 0x1a0], r15
    *(uint8_t*)0x7fff001fec97 = t673;
    *(uint8_t*)0x7fff001fec96 = t674;
    *(uint8_t*)0x7fff001fec95 = t675;
    *(uint8_t*)0x7fff001fec94 = t676;
    *(uint8_t*)0x7fff001fec93 = t677;
    *(uint8_t*)0x7fff001fec92 = t678;
    *(uint8_t*)0x7fff001fec91 = t679;
    *(uint64_t*)0x7fff001fec90 = v3684;

    // 0x1809ac202: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t680;
    *(uint8_t*)0x7fff001fecae = t681;
    *(uint8_t*)0x7fff001fecad = t682;
    *(uint8_t*)0x7fff001fecac = t683;
    *(uint8_t*)0x7fff001fecab = t684;
    *(uint8_t*)0x7fff001fecaa = t685;
    *(uint8_t*)0x7fff001feca9 = t686;
    *(uint64_t*)0x7fff001feca8 = v3720;

    // 0x1809ac20c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t687;
    *(uint8_t*)0x7fff001fed3e = t688;
    *(uint8_t*)0x7fff001fed3d = t689;
    *(uint8_t*)0x7fff001fed3c = t690;
    *(uint8_t*)0x7fff001fed3b = t691;
    *(uint8_t*)0x7fff001fed3a = t692;
    *(uint8_t*)0x7fff001fed39 = t693;
    *(uint64_t*)0x7fff001fed38 = v3711;

    // 0x1809ac219: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3701;

    // 0x1809ac230: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t694;
    *(uint8_t*)0x7fff001fecbe = t695;
    *(uint8_t*)0x7fff001fecbd = t696;
    *(uint8_t*)0x7fff001fecbc = t697;
    *(uint8_t*)0x7fff001fecbb = t698;
    *(uint8_t*)0x7fff001fecba = t699;
    *(uint8_t*)0x7fff001fecb9 = t700;
    *(uint64_t*)0x7fff001fecb8 = v3776;

    // 0x1809ac25b: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v3054;

    // 0x1809ac288: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3870;

    // 0x1809ac2a6: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t701;
    *(uint8_t*)0x7fff001fecd6 = t702;
    *(uint8_t*)0x7fff001fecd5 = t703;
    *(uint8_t*)0x7fff001fecd4 = t704;
    *(uint8_t*)0x7fff001fecd3 = t705;
    *(uint8_t*)0x7fff001fecd2 = t706;
    *(uint8_t*)0x7fff001fecd1 = t707;
    *(uint64_t*)0x7fff001fecd0 = v3911;

    // 0x1809ac2b3: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t708;
    *(uint8_t*)0x7fff001fecce = t709;
    *(uint8_t*)0x7fff001feccd = t710;
    *(uint8_t*)0x7fff001feccc = t711;
    *(uint8_t*)0x7fff001feccb = t712;
    *(uint8_t*)0x7fff001fecca = t713;
    *(uint8_t*)0x7fff001fecc9 = t714;
    *(uint64_t*)0x7fff001fecc8 = v3931;

    // 0x1809ac2ba: add qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t715;
    *(uint8_t*)0x7fff001fedce = t716;
    *(uint8_t*)0x7fff001fedcd = t717;
    *(uint8_t*)0x7fff001fedcc = t718;
    *(uint8_t*)0x7fff001fedcb = t719;
    *(uint8_t*)0x7fff001fedca = t720;
    *(uint8_t*)0x7fff001fedc9 = t721;
    *(uint64_t*)0x7fff001fedc8 = t285;

    // 0x1809ac2c1: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t722;
    *(uint8_t*)0x7fff001fecb6 = t723;
    *(uint8_t*)0x7fff001fecb5 = t724;
    *(uint8_t*)0x7fff001fecb4 = t725;
    *(uint8_t*)0x7fff001fecb3 = t726;
    *(uint8_t*)0x7fff001fecb2 = t727;
    *(uint8_t*)0x7fff001fecb1 = t728;
    *(uint64_t*)0x7fff001fecb0 = v3967;

    // 0x1809ac2cf: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2843;

    // 0x1809ac2df: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x63769feb8cf94f10;

    // 0x1809ac2e9: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4020;

    // 0x1809ac2fa: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0xe7;
    *(uint8_t*)0x7fff001fee16 = 0x74;
    *(uint8_t*)0x7fff001fee15 = 0x1a;
    *(uint8_t*)0x7fff001fee14 = 0xc0;
    *(uint8_t*)0x7fff001fee13 = 0xc5;
    *(uint8_t*)0x7fff001fee12 = 0xc0;
    *(uint8_t*)0x7fff001fee11 = 0x26;
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x1809ac324: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x28ddc83bee7337ec;

    // 0x1809ac32a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4110;

    // 0x1809ac33f: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fed67 = 0x31;
    *(uint8_t*)0x7fff001fed66 = 0xea;
    *(uint8_t*)0x7fff001fed65 = 0xe3;
    *(uint8_t*)0x7fff001fed64 = 0x66;
    *(uint64_t*)0x7fff001fed60 = v4125;

    // 0x1809ac376: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t729;
    *(uint8_t*)0x7fff001fedfe = t730;
    *(uint8_t*)0x7fff001fedfd = t731;
    *(uint8_t*)0x7fff001fedfc = t732;
    *(uint8_t*)0x7fff001fedfb = t733;
    *(uint8_t*)0x7fff001fedfa = t734;
    *(uint8_t*)0x7fff001fedf9 = t735;
    *(uint64_t*)0x7fff001fedf8 = v4170;

    // 0x1809ac399: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t736;
    *(uint8_t*)0x7fff001fee06 = t737;
    *(uint8_t*)0x7fff001fee05 = t738;
    *(uint8_t*)0x7fff001fee04 = t739;
    *(uint8_t*)0x7fff001fee03 = t740;
    *(uint8_t*)0x7fff001fee02 = t741;
    *(uint8_t*)0x7fff001fee01 = t742;
    *(uint64_t*)0x7fff001fee00 = v4212;

    // 0x1809ac39d: cmp rsi, rcx
    *(bytes<0>*)<sym> = t743;

    // 0x1809ac3a0: adc eax, edx
    *(bytes<0>*)<sym> = t744;

    // 0x1809ac3c9: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1809ac3d9: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1809ac3fa: cmp edx, eax
    *(bytes<0>*)<sym> = 0xff226dc0;

    // 0x1809ac423: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xfd472648;

    // 0x1809ac42b: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x2b8d9b8;

    // 0x1809ac480: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4563;

    // 0x1809ac518: cmp r8, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t745;

    // 0x1809ac51c: adc edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t746;

    // 0x1809ac54a: cmp dword ptr [rbp - 0x60], r9d
    *(bytes<0>*)<sym> = 0xff226dc0;

    // 0x1809ac569: cmp dword ptr [rbp - 0x10], r13d
    *(bytes<0>*)<sym> = 0xfd472648;

    // 0x1809ac574: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x2b8d9b8;

    // 0x1809ac5d0: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t747;
    *(uint8_t*)0x7fff001feda6 = t748;
    *(uint8_t*)0x7fff001feda5 = t749;
    *(uint8_t*)0x7fff001feda4 = t750;
    *(uint8_t*)0x7fff001feda3 = t751;
    *(uint8_t*)0x7fff001feda2 = t752;
    *(uint8_t*)0x7fff001feda1 = t753;
    *(uint64_t*)0x7fff001feda0 = v5031;

    // 0x1809ac5f5: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1809ac61c: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x69;
    *(uint8_t*)0x7fff001fecc2 = 0xdf;
    *(uint8_t*)0x7fff001fecc1 = 0x77;
    *(uint64_t*)0x7fff001fecc0 = v5109;

    // 0x1809ac64e: cmp esi, r12d
    *(bytes<0>*)<sym> = 0xfffe2400;

    // 0x1809ac655: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xfffd9240;

    // 0x1809ac68b: mov ebx, edx
    *(bytes<0>*)<sym> = t754;

    // 0x1809ac68d: and ebx, edi
    *(bytes<0>*)<sym> = t755;

    // 0x1809ac68f: xor ebx, r10d
    *(bytes<0>*)<sym> = t756;

    // 0x1809ac699: and edi, esi
    *(bytes<0>*)<sym> = t757;

    // 0x1809ac69b: xor edi, ebx
    *(bytes<0>*)<sym> = t758;

    // 0x1809ac69d: mov r8d, r10d
    *(bytes<0>*)<sym> = t759;

    // 0x1809ac6a0: shr r8d, 0xc
    *(bytes<0>*)<sym> = t760;

    // 0x1809ac6a4: lea ebx, [r10 + r10]
    *(bytes<0>*)<sym> = t761;

    // 0x1809ac6a8: xor ebx, r8d
    *(bytes<0>*)<sym> = t762;

    // 0x1809ac6ab: mov r8d, esi
    *(bytes<0>*)<sym> = t763;

    // 0x1809ac6ae: xor r8d, edx
    *(bytes<0>*)<sym> = t764;

    // 0x1809ac6b1: xor ebx, r8d
    *(bytes<0>*)<sym> = t765;

    // 0x1809ac6b4: xor r8d, r10d
    *(bytes<0>*)<sym> = t766;

    // 0x1809ac6b7: mov r9d, r10d
    *(bytes<0>*)<sym> = t759;

    // 0x1809ac6ba: shl r9d, 0x10
    *(bytes<0>*)<sym> = t767;

    // 0x1809ac6be: shl r8d, 8
    *(bytes<0>*)<sym> = t768;

    // 0x1809ac6c2: xor r8d, r9d
    *(bytes<0>*)<sym> = t769;

    // 0x1809ac6c5: lea r9d, [rdi*8]
    *(bytes<0>*)<sym> = t770;

    // 0x1809ac6cd: xor r8d, r9d
    *(bytes<0>*)<sym> = t771;

    // 0x1809ac6d3: shr r10d, 0x18
    *(bytes<0>*)<sym> = t772;

    // 0x1809ac6d7: mov r14d, r9d
    *(bytes<0>*)<sym> = t773;

    // 0x1809ac6da: shr r14d, 0x1d
    *(bytes<0>*)<sym> = t774;

    // 0x1809ac6e5: mov eax, r15d
    *(bytes<0>*)<sym> = t775;

    // 0x1809ac6eb: xor r10d, r14d
    *(bytes<0>*)<sym> = t776;

    // 0x1809ac6f5: xor eax, r11d
    *(bytes<0>*)<sym> = t777;

    // 0x1809ac6f8: xor r10d, eax
    *(bytes<0>*)<sym> = t778;

    // 0x1809ac6fb: and r10d, 7
    *(bytes<0>*)<sym> = t779;

    // 0x1809ac6ff: or r8d, r10d
    *(bytes<0>*)<sym> = t780;

    // 0x1809ac702: and r11d, 7
    *(bytes<0>*)<sym> = t781;

    // 0x1809ac706: xor r11d, r14d
    *(bytes<0>*)<sym> = t782;

    // 0x1809ac709: mov r10d, r9d
    *(bytes<0>*)<sym> = t773;

    // 0x1809ac70c: shl r10d, 0xd
    *(bytes<0>*)<sym> = t783;

    // 0x1809ac710: xor r10d, edi
    *(bytes<0>*)<sym> = t784;

    // 0x1809ac713: xor esi, r9d
    *(bytes<0>*)<sym> = t785;

    // 0x1809ac716: xor esi, edx
    *(bytes<0>*)<sym> = t786;

    // 0x1809ac718: shl esi, 5
    *(bytes<0>*)<sym> = t787;

    // 0x1809ac71b: xor esi, r10d
    *(bytes<0>*)<sym> = t788;

    // 0x1809ac71e: movzx edx, r15b
    *(bytes<0>*)<sym> = t789;
    *(bytes<0>*)<sym> = t790;

    // 0x1809ac722: and edx, 7
    *(bytes<0>*)<sym> = t791;

    // 0x1809ac725: xor edx, r11d
    *(bytes<0>*)<sym> = t792;

    // 0x1809ac728: lea edi, [rdx + rsi*8]
    *(bytes<0>*)<sym> = t793;

    // 0x1809ac72b: and edi, r13d
    *(bytes<0>*)<sym> = t794;

    // 0x1809ac72e: add edi, edi
    *(bytes<0>*)<sym> = t795;

    // 0x1809ac730: lea edx, [r8 + r13]
    *(bytes<0>*)<sym> = t796;

    // 0x1809ac739: sub edx, edi
    *(bytes<0>*)<sym> = t797;

    // 0x1809ac73b: xor ebx, r11d
    *(bytes<0>*)<sym> = t798;

    // 0x1809ac741: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t799;
    *(uint8_t*)0x7fff001fece6 = t800;
    *(uint8_t*)0x7fff001fece5 = t801;
    *(uint8_t*)0x7fff001fece4 = t802;
    *(uint8_t*)0x7fff001fece3 = t803;
    *(uint8_t*)0x7fff001fece2 = t804;
    *(uint8_t*)0x7fff001fece1 = t805;
    *(uint64_t*)0x7fff001fece0 = v5444;

    // 0x1809ac748: mov edi, r11d
    *(bytes<0>*)<sym> = t806;

    // 0x1809ac74b: shr edi, 3
    *(bytes<0>*)<sym> = t807;

    // 0x1809ac74e: xor edi, eax
    *(bytes<0>*)<sym> = t808;

    // 0x1809ac750: shr r9d, 0xf
    *(bytes<0>*)<sym> = t809;

    // 0x1809ac754: and r9d, 0xf
    *(bytes<0>*)<sym> = t810;

    // 0x1809ac758: lea r10d, [r11*4]
    *(bytes<0>*)<sym> = t811;

    // 0x1809ac760: xor r10d, r9d
    *(bytes<0>*)<sym> = t812;

    // 0x1809ac763: xor r10d, edi
    *(bytes<0>*)<sym> = t813;

    // 0x1809ac766: mov edi, r11d
    *(bytes<0>*)<sym> = t806;

    // 0x1809ac769: shr edi, 0x1c
    *(bytes<0>*)<sym> = t814;

    // 0x1809ac76c: xor edi, r10d
    *(bytes<0>*)<sym> = t815;

    // 0x1809ac776: and edi, r9d
    *(bytes<0>*)<sym> = t816;

    // 0x1809ac77f: and r8d, r9d
    *(bytes<0>*)<sym> = t817;

    // 0x1809ac782: and esi, r9d
    *(bytes<0>*)<sym> = t818;

    // 0x1809ac785: and edx, r9d
    *(bytes<0>*)<sym> = t819;

    // 0x1809ac794: cmp esi, edx
    *(bytes<0>*)<sym> = t820;

    // 0x1809ac79a: cmp esi, r8d
    *(bytes<0>*)<sym> = t821;

    // 0x1809ac7a1: sub ebx, edi
    *(bytes<0>*)<sym> = t822;

    // 0x1809ac7a3: add edx, ecx
    *(bytes<0>*)<sym> = t823;

    // 0x1809ac7a5: shl ebx, 0x14
    *(bytes<0>*)<sym> = t824;

    // 0x1809ac7a8: add edx, ebx
    *(bytes<0>*)<sym> = t825;

    // 0x1809ac7aa: sub edx, r12d
    *(bytes<0>*)<sym> = t826;

    // 0x1809ac7eb: add ebx, edx
    *(bytes<0>*)<sym> = t827;

    // 0x1809ac7ed: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = t828;
    *(uint8_t*)0x7fff001fedaa = t829;
    *(uint8_t*)0x7fff001feda9 = t830;
    *(uint32_t*)0x7fff001feda8 = v5942;

    // 0x1809ac894: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xde;
    *(uint8_t*)0x7fff001fecde = 0xf8;
    *(uint8_t*)0x7fff001fecdd = 0x97;
    *(uint8_t*)0x7fff001fecdc = 0x30;
    *(uint8_t*)0x7fff001fecdb = 0x12;
    *(uint8_t*)0x7fff001fecda = 0x46;
    *(uint8_t*)0x7fff001fecd9 = 0xbf;
    *(uint64_t*)0x7fff001fecd8 = v6132;

    // 0x1809ac8b5: cmp rsi, rcx
    *(bytes<0>*)<sym> = t831;

    // 0x1809ac8bb: mov byte ptr [rbp - 0xa], bl
    *(uint8_t*)0x7fff001fee26 = t832;
    *(uint8_t*)0x7fff001fee26 = t832;

    // 0x1809ac8f7: cmp r8, rcx
    *(bytes<0>*)<sym> = t833;

    // 0x1809ac8fe: mov byte ptr [rbp - 0xb], r9b
    *(uint8_t*)0x7fff001fee25 = t834;
    *(uint8_t*)0x7fff001fee25 = t834;

    // 0x1809ac931: mov edx, r9d
    *(bytes<0>*)<sym> = t835;

    // 0x1809ac942: cmp r8, rcx
    *(bytes<0>*)<sym> = t836;

    // 0x1809ac949: mov ebx, esi
    *(bytes<0>*)<sym> = t837;

    // 0x1809ac94b: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t838;
    *(uint32_t*)0x7fff001fed7c = t837;

    // 0x1809ac97d: movzx ecx, dl
    *(bytes<0>*)<sym> = t839;
    *(bytes<0>*)<sym> = t840;

    // 0x1809ac980: and ecx, ebx
    *(bytes<0>*)<sym> = t841;

    // 0x1809ac984: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t842;
    *(uint8_t*)0x7fff001fee22 = t843;
    *(uint8_t*)0x7fff001fee21 = t844;
    *(uint32_t*)0x7fff001fee20 = v6409;

    // 0x1809ac996: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ac99f: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x1;
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x1809ac9b2: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5973;

    // 0x1809ac9e7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ac9f0: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6547;

    // 0x1809aca35: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809aca3e: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x1809acad4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xa1;
    *(uint8_t*)0x7fff001fecf6 = 0x7a;
    *(uint8_t*)0x7fff001fecf5 = 0x18;
    *(uint8_t*)0x7fff001fecf4 = 0x8a;
    *(uint8_t*)0x7fff001fecf3 = 0x58;
    *(uint8_t*)0x7fff001fecf2 = 0x77;
    *(uint8_t*)0x7fff001fecf1 = 0xc2;
    *(uint64_t*)0x7fff001fecf0 = v6808;

    // 0x1809acb1a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xf4;
    *(uint8_t*)0x7fff001fecfe = 0xd5;
    *(uint8_t*)0x7fff001fecfd = 0x57;
    *(uint8_t*)0x7fff001fecfc = 0x67;
    *(uint8_t*)0x7fff001fecfb = 0x66;
    *(uint8_t*)0x7fff001fecfa = 0x53;
    *(uint8_t*)0x7fff001fecf9 = 0x43;
    *(uint64_t*)0x7fff001fecf8 = v6888;

    // 0x1809acb3b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xa7;
    *(uint8_t*)0x7fff001fed06 = 0x3;
    *(uint8_t*)0x7fff001fed05 = 0x2d;
    *(uint8_t*)0x7fff001fed04 = 0xcc;
    *(uint8_t*)0x7fff001fed03 = 0x2d;
    *(uint8_t*)0x7fff001fed02 = 0x65;
    *(uint8_t*)0x7fff001fed01 = 0xc6;
    *(uint64_t*)0x7fff001fed00 = v6928;

    // 0x1809acb48: or eax, ebx
    *(bytes<0>*)<sym> = t845;

    // 0x1809acb4a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t846;
    *(uint8_t*)0x7fff001fede6 = t847;
    *(uint8_t*)0x7fff001fede5 = t848;
    *(uint8_t*)0x7fff001fede4 = t849;
    *(uint8_t*)0x7fff001fede3 = t850;
    *(uint8_t*)0x7fff001fede2 = t851;
    *(uint8_t*)0x7fff001fede1 = t852;
    *(uint64_t*)0x7fff001fede0 = v6958;

    // 0x1809acb6c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6996;

    // 0x1809acb81: mov byte ptr [rbp - 7], r12b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1809acbf1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t853;
    *(uint8_t*)0x7fff001fed0e = t854;
    *(uint8_t*)0x7fff001fed0d = t855;
    *(uint8_t*)0x7fff001fed0c = t856;
    *(uint8_t*)0x7fff001fed0b = t857;
    *(uint8_t*)0x7fff001fed0a = t858;
    *(uint8_t*)0x7fff001fed09 = t859;
    *(uint64_t*)0x7fff001fed08 = v7153;

    // 0x1809acbfc: mov byte ptr [rbp - 9], r11b
    *(uint8_t*)0x7fff001fee27 = t860;
    *(uint8_t*)0x7fff001fee27 = t860;

    // 0x1809acc3c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t861;
    *(uint8_t*)0x7fff001fed16 = t862;
    *(uint8_t*)0x7fff001fed15 = t863;
    *(uint8_t*)0x7fff001fed14 = t864;
    *(uint8_t*)0x7fff001fed13 = t865;
    *(uint8_t*)0x7fff001fed12 = t866;
    *(uint8_t*)0x7fff001fed11 = t867;
    *(uint64_t*)0x7fff001fed10 = v7237;

    // 0x1809acc77: mov esi, r14d
    *(bytes<0>*)<sym> = t868;

    // 0x1809acc8d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t869;
    *(uint8_t*)0x7fff001fed1e = t870;
    *(uint8_t*)0x7fff001fed1d = t871;
    *(uint8_t*)0x7fff001fed1c = t872;
    *(uint8_t*)0x7fff001fed1b = t873;
    *(uint8_t*)0x7fff001fed1a = t874;
    *(uint8_t*)0x7fff001fed19 = t875;
    *(uint64_t*)0x7fff001fed18 = v7331;

    // 0x1809acc98: mov byte ptr [rbp - 6], dil
    *(uint8_t*)0x7fff001fee2a = t876;
    *(uint8_t*)0x7fff001fee2a = t876;

    // 0x1809acce1: movzx ecx, sil
    *(bytes<0>*)<sym> = t877;
    *(bytes<0>*)<sym> = t878;

    // 0x1809acce5: and ecx, ebx
    *(bytes<0>*)<sym> = t879;

    // 0x1809acce7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t880;
    *(uint8_t*)0x7fff001fedee = t881;
    *(uint8_t*)0x7fff001feded = t882;
    *(uint8_t*)0x7fff001fedec = t883;
    *(uint8_t*)0x7fff001fedeb = t884;
    *(uint8_t*)0x7fff001fedea = t885;
    *(uint8_t*)0x7fff001fede9 = t886;
    *(uint64_t*)0x7fff001fede8 = v7456;

    // 0x1809acdf2: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7768;

    // 0x1809ace00: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t887;
    *(uint8_t*)0x7fff001fee2f = t887;

    // 0x1809ace7e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf59c1a828e7f4563;

    // 0x1809ace85: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1809acec2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5472b375b3cee6f2;

    // 0x1809acec9: mov byte ptr [rbp - 5], r12b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1809acedd: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7810;

    // 0x1809acf16: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf0429daebf3cc69;

    // 0x1809acf1c: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1809acfc4: movzx eax, dl
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x1809acfc7: and eax, r13d
    *(bytes<0>*)<sym> = t889;

    // 0x1809acfca: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t890;
    *(uint8_t*)0x7fff001fee06 = t891;
    *(uint8_t*)0x7fff001fee05 = t892;
    *(uint8_t*)0x7fff001fee04 = t893;
    *(uint8_t*)0x7fff001fee03 = t894;
    *(uint8_t*)0x7fff001fee02 = t895;
    *(uint8_t*)0x7fff001fee01 = t896;
    *(uint64_t*)0x7fff001fee00 = v8312;

    // 0x1809acff3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8365;

    // 0x1809ad00a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbb108a9a2d018e4c;

    // 0x1809ad012: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1809ad051: cmp r12, rax
    *(bytes<0>*)<sym> = 0x850a5700671f7731;

    // 0x1809ad058: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1809ad0a0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4c5636b61289d50d;

    // 0x1809ad0a8: mov dword ptr [rbp - 0xa4], ecx
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1809ad103: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8709;

    // 0x1809ad1a4: mov dword ptr [rcx + r9], r14d
    *(uint8_t*)0x7fff001fed63 = t828;
    *(uint8_t*)0x7fff001fed62 = t829;
    *(uint8_t*)0x7fff001fed61 = t830;
    *(uint32_t*)0x7fff001fed60 = v5942;

    // 0x1809ad1a8: and r8d, esi
    *(bytes<0>*)<sym> = t897;

    // 0x1809ad1ab: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t898;
    *(uint8_t*)0x7fff001fed9e = t899;
    *(uint8_t*)0x7fff001fed9d = t900;
    *(uint8_t*)0x7fff001fed9c = t901;
    *(uint8_t*)0x7fff001fed9b = t902;
    *(uint8_t*)0x7fff001fed9a = t903;
    *(uint8_t*)0x7fff001fed99 = t904;
    *(uint64_t*)0x7fff001fed98 = v8868;

    // 0x1809ad1e8: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x58;
    *(uint8_t*)0x7fff001feda6 = 0x67;
    *(uint8_t*)0x7fff001feda5 = 0x3a;
    *(uint8_t*)0x7fff001feda4 = 0x7d;
    *(uint8_t*)0x7fff001feda3 = 0xdd;
    *(uint8_t*)0x7fff001feda2 = 0x65;
    *(uint8_t*)0x7fff001feda1 = 0xc;
    *(uint64_t*)0x7fff001feda0 = v8948;

    // 0x1809ad1fe: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t905;
    *(uint8_t*)0x7fff001fedae = t906;
    *(uint8_t*)0x7fff001fedad = t907;
    *(uint8_t*)0x7fff001fedac = t908;
    *(uint8_t*)0x7fff001fedab = t909;
    *(uint8_t*)0x7fff001fedaa = t910;
    *(uint8_t*)0x7fff001feda9 = t911;
    *(uint64_t*)0x7fff001feda8 = v8970;

    // 0x1809ad2a6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t912;
    *(uint8_t*)0x7fff001fedce = t913;
    *(uint8_t*)0x7fff001fedcd = t914;
    *(uint8_t*)0x7fff001fedcc = t915;
    *(uint8_t*)0x7fff001fedcb = t916;
    *(uint8_t*)0x7fff001fedca = t917;
    *(uint8_t*)0x7fff001fedc9 = t918;
    *(uint64_t*)0x7fff001fedc8 = v9169;

    // 0x1809ad2b1: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = t912;
    *(uint8_t*)0x7fff001fee46 = t913;
    *(uint8_t*)0x7fff001fee45 = t914;
    *(uint8_t*)0x7fff001fee44 = t915;
    *(uint8_t*)0x7fff001fee43 = t916;
    *(uint8_t*)0x7fff001fee42 = t917;
    *(uint8_t*)0x7fff001fee41 = t918;
    *(uint64_t*)0x7fff001fee40 = v9169;

    // 0x1809ad2b4: mov qword ptr [r9 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t919;
    *(uint8_t*)0x7fff001fee7e = t920;
    *(uint8_t*)0x7fff001fee7d = t921;
    *(uint8_t*)0x7fff001fee7c = t922;
    *(uint8_t*)0x7fff001fee7b = t923;
    *(uint8_t*)0x7fff001fee7a = t924;
    *(uint8_t*)0x7fff001fee79 = t925;
    *(uint64_t*)0x7fff001fee78 = v9157;

    // 0x1809ad365: mov r8d, r10d
    *(bytes<0>*)<sym> = t926;

    // 0x1809ad368: shl r8d, cl
    *(bytes<0>*)<sym> = t927;

    // 0x1809ad373: xor r8d, r10d
    *(bytes<0>*)<sym> = t928;

    // 0x1809ad381: shr edx, cl
    *(bytes<0>*)<sym> = t929;

    // 0x1809ad383: xor edx, r8d
    *(bytes<0>*)<sym> = t930;

    // 0x1809ad391: shl r8d, cl
    *(bytes<0>*)<sym> = t931;

    // 0x1809ad394: xor r8d, edx
    *(bytes<0>*)<sym> = t932;

    // 0x1809ad462: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t933;
    *(uint8_t*)0x7fff001feebe = t934;
    *(uint8_t*)0x7fff001feebd = t935;
    *(uint8_t*)0x7fff001feebc = t936;
    *(uint8_t*)0x7fff001feebb = t937;
    *(uint8_t*)0x7fff001feeba = t938;
    *(uint8_t*)0x7fff001feeb9 = t939;
    *(uint64_t*)0x7fff001feeb8 = v9743;

    // 0x1809ad4fb: mov qword ptr [r9 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t940;
    *(uint8_t*)0x7fff001feec6 = t941;
    *(uint8_t*)0x7fff001feec5 = t942;
    *(uint8_t*)0x7fff001feec4 = t943;
    *(uint8_t*)0x7fff001feec3 = t944;
    *(uint8_t*)0x7fff001feec2 = t945;
    *(uint8_t*)0x7fff001feec1 = t946;
    *(uint64_t*)0x7fff001feec0 = v9924;

    // 0x1809ad548: mov qword ptr [r9 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t947;
    *(uint8_t*)0x7fff001feee6 = t948;
    *(uint8_t*)0x7fff001feee5 = t949;
    *(uint8_t*)0x7fff001feee4 = t950;
    *(uint8_t*)0x7fff001feee3 = t951;
    *(uint8_t*)0x7fff001feee2 = t952;
    *(uint8_t*)0x7fff001feee1 = t953;
    *(uint64_t*)0x7fff001feee0 = v10009;

    // 0x1809ad5c8: xor edx, dword ptr [rbp - 0x1a0]
    *(bytes<0>*)<sym> = t954;

    // 0x1809ad5d5: lea eax, [rcx + 0x71]
    *(bytes<0>*)<sym> = t955;

    // 0x1809ad5d8: xor ecx, 0xfc87aaef
    *(bytes<0>*)<sym> = t956;

    // 0x1809ad5de: add ecx, 0x4fa78f4e
    *(bytes<0>*)<sym> = t957;

    // 0x1809ad5eb: xor edx, 0xe5198ad3
    *(bytes<0>*)<sym> = t958;

    // 0x1809ad5f3: add edx, 0x147f9116
    *(bytes<0>*)<sym> = t959;

    // 0x1809ad5f9: movzx ecx, al
    *(bytes<0>*)<sym> = t960;
    *(bytes<0>*)<sym> = t961;

    // 0x1809ad5fe: and esi, 0x1f
    *(bytes<0>*)<sym> = t962;

    // 0x1809ad60d: imul eax, esi
    *(bytes<0>*)<sym> = t963;

    // 0x1809ad612: shl esi, cl
    *(bytes<0>*)<sym> = t964;

    // 0x1809ad616: shr edx, cl
    *(bytes<0>*)<sym> = t965;

    // 0x1809ad62a: or edx, esi
    *(bytes<0>*)<sym> = t966;

    // 0x1809ad747: or edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t845;

    // 0x1809ad782: mov qword ptr [rbx + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t967;
    *(uint8_t*)0x7fff001fef0e = t968;
    *(uint8_t*)0x7fff001fef0d = t969;
    *(uint8_t*)0x7fff001fef0c = t970;
    *(uint8_t*)0x7fff001fef0b = t971;
    *(uint8_t*)0x7fff001fef0a = t972;
    *(uint8_t*)0x7fff001fef09 = t973;
    *(uint64_t*)0x7fff001fef08 = v10173;

    // 0x1809ad7d7: movzx edi, al
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t974;

    // 0x1809ad7da: and edi, r10d
    *(bytes<0>*)<sym> = t975;

    // 0x1809ad7dd: or edi, r12d
    *(bytes<0>*)<sym> = t976;

    // 0x1809ad7ec: movzx eax, al
    *(bytes<0>*)<sym> = t977;
    *(bytes<0>*)<sym> = t978;

    // 0x1809ad7ef: and eax, r9d
    *(bytes<0>*)<sym> = t979;

    // 0x1809ad7f2: or eax, edi
    *(bytes<0>*)<sym> = t980;

    // 0x1809ad83f: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t981;
    *(uint8_t*)0x7fff001fefb6 = t982;
    *(uint8_t*)0x7fff001fefb5 = t983;
    *(uint8_t*)0x7fff001fefb4 = t984;
    *(uint8_t*)0x7fff001fefb3 = t985;
    *(uint8_t*)0x7fff001fefb2 = t986;
    *(uint8_t*)0x7fff001fefb1 = t987;
    *(uint64_t*)0x7fff001fefb0 = v10570;

    // 0x1809ad846: mov qword ptr [rbx + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = t988;
    *(uint8_t*)0x7fff001fefce = t989;
    *(uint8_t*)0x7fff001fefcd = t990;
    *(uint8_t*)0x7fff001fefcc = t991;
    *(uint8_t*)0x7fff001fefcb = t992;
    *(uint8_t*)0x7fff001fefca = t993;
    *(uint8_t*)0x7fff001fefc9 = t994;
    *(uint64_t*)0x7fff001fefc8 = v10961;

    // 0x1809ad84d: mov qword ptr [rbx + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = t995;
    *(uint8_t*)0x7fff001fefc6 = t996;
    *(uint8_t*)0x7fff001fefc5 = t997;
    *(uint8_t*)0x7fff001fefc4 = t998;
    *(uint8_t*)0x7fff001fefc3 = t999;
    *(uint8_t*)0x7fff001fefc2 = t1000;
    *(uint8_t*)0x7fff001fefc1 = t1001;
    *(uint64_t*)0x7fff001fefc0 = v10953;

    // 0x1809ad875: mov eax, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t837;

    // 0x1809ad881: mov esi, eax
    *(bytes<0>*)<sym> = t1002;

    // 0x1809ad8b0: or r15d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t845;

    // 0x1809ad91e: mov ebx, eax
    *(bytes<0>*)<sym> = t1003;

    // 0x1809ad922: mov eax, edx
    *(bytes<0>*)<sym> = t1004;

    // 0x1809ad931: mov eax, ecx
    *(bytes<0>*)<sym> = t1005;

    // 0x1809ad94c: mov byte ptr [r12 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t1006;
    *(uint8_t*)0x7fff001fefdf = t1006;

    // 0x1809ad954: mov dword ptr [r12 + 0x199], r8d
    *(uint8_t*)0x7fff001fefdc = t1007;
    *(uint8_t*)0x7fff001fefdb = t1008;
    *(uint8_t*)0x7fff001fefda = t1009;
    *(uint8_t*)0x7fff001fefd9 = t1010;
    *(uint32_t*)0x7fff001fefd9 = t1011;

    // 0x1809ad960: mov word ptr [r12 + 0x19d], r8w
    *(uint8_t*)0x7fff001fefde = t1012;
    *(uint8_t*)0x7fff001fefdd = t1013;
    *(uint16_t*)0x7fff001fefdd = t1014;

    // 0x1809ad98c: mov qword ptr [r12 + 0x1a1], rax
    *(uint64_t*)0x7fff001fefe1 = v11381;

    // 0x1803e7aae: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x7a;
    *(uint64_t*)0x7fff001fee38 = 0x1803e7ab3;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t1015;

    // 0x1803e7abb: call 0x1801973fa
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x7a;
    *(uint64_t*)0x7fff001feff8 = 0x1803e7ac0;

    // 0x1801973fa: push r15
    *(uint8_t*)0x7fff001feff7 = t1016;
    *(uint8_t*)0x7fff001feff6 = t1017;
    *(uint8_t*)0x7fff001feff5 = t1018;
    *(uint8_t*)0x7fff001feff4 = t1019;
    *(uint8_t*)0x7fff001feff3 = t1020;
    *(uint8_t*)0x7fff001feff2 = t1021;
    *(uint8_t*)0x7fff001feff1 = t1022;
    *(uint64_t*)0x7fff001feff0 = v11654;

    // 0x1801973fc: push r14
    *(uint8_t*)0x7fff001fefef = t1023;
    *(uint8_t*)0x7fff001fefee = t1024;
    *(uint8_t*)0x7fff001fefed = t1025;
    *(uint8_t*)0x7fff001fefec = t1026;
    *(uint8_t*)0x7fff001fefeb = t1027;
    *(uint8_t*)0x7fff001fefea = t1028;
    *(uint8_t*)0x7fff001fefe9 = t1029;
    *(uint64_t*)0x7fff001fefe8 = v11658;

    // 0x1801973fe: push r13
    *(uint8_t*)0x7fff001fefe7 = t1030;
    *(uint8_t*)0x7fff001fefe6 = t1031;
    *(uint8_t*)0x7fff001fefe5 = t1032;
    *(uint8_t*)0x7fff001fefe4 = t1033;
    *(uint8_t*)0x7fff001fefe3 = t1034;
    *(uint8_t*)0x7fff001fefe2 = t1035;
    *(uint64_t*)0x7fff001fefe0 = v11678;

    // 0x180197400: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11668;

    // 0x180197402: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1036;
    *(uint8_t*)0x7fff001fefd6 = t1037;
    *(uint8_t*)0x7fff001fefd5 = t1038;
    *(uint8_t*)0x7fff001fefd4 = t1039;
    *(uint8_t*)0x7fff001fefd3 = t1040;
    *(uint8_t*)0x7fff001fefd2 = t1041;
    *(uint8_t*)0x7fff001fefd1 = t1042;
    *(uint64_t*)0x7fff001fefd0 = v11674;

    // 0x180197403: push rdi
    *(uint8_t*)0x7fff001fefcf = t1043;
    *(uint8_t*)0x7fff001fefce = t1044;
    *(uint8_t*)0x7fff001fefcd = t1045;
    *(uint8_t*)0x7fff001fefcc = t1046;
    *(uint8_t*)0x7fff001fefcb = t1047;
    *(uint8_t*)0x7fff001fefca = t1048;
    *(uint8_t*)0x7fff001fefc9 = t1049;
    *(uint64_t*)0x7fff001fefc8 = v11632;

    // 0x180197404: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1050;
    *(uint8_t*)0x7fff001fefc6 = t1051;
    *(uint8_t*)0x7fff001fefc5 = t1052;
    *(uint8_t*)0x7fff001fefc4 = t1053;
    *(uint8_t*)0x7fff001fefc3 = t1054;
    *(uint8_t*)0x7fff001fefc2 = t1055;
    *(uint8_t*)0x7fff001fefc1 = t1056;
    *(uint64_t*)0x7fff001fefc0 = v11666;

    // 0x18019740f: mov ebx, ecx
    *(bytes<0>*)<sym> = t1057;

    // 0x18019745b: imul ecx, r13d, 0xe5d38c97
    *(bytes<0>*)<sym> = t1058;

    // 0x180197462: xor ecx, 0xd09128d4
    *(bytes<0>*)<sym> = t1059;

    // 0x18019748b: call r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x80;
    *(uint8_t*)0x7fff001fed8a = 0x19;
    *(uint8_t*)0x7fff001fed89 = 0x74;
    *(uint64_t*)0x7fff001fed88 = 0x18019748e;

    // 0x51d14521823b741d: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1060;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1060;

    // 0x51d14521823b741f: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1061;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1061;

    // 0x51d14521823b7421: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1062;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1062;

    // 0x51d14521823b7423: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1063;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1063;

    // 0x51d14521823b7425: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1064;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1064;

    // 0x51d14521823b7427: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1065;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1065;

    // 0x51d14521823b7429: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1066;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1066;

    // 0x51d14521823b742b: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1067;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1067;

    // 0x51d14521823b742d: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1068;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1068;

    // 0x51d14521823b742f: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1069;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1069;

    // 0x51d14521823b7431: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1070;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1070;

    // 0x51d14521823b7433: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1071;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1071;

    // 0x51d14521823b7435: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1072;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1072;

    // 0x51d14521823b7437: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1073;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1073;

    // 0x51d14521823b7439: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1074;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1074;

    // 0x51d14521823b743b: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1075;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1075;

    // 0x51d14521823b743d: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1076;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1076;

    // 0x51d14521823b743f: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1077;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1077;

    // 0x51d14521823b7441: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1078;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1078;

    // 0x51d14521823b7443: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1079;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1079;

    // 0x51d14521823b7445: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1080;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1080;

    // 0x51d14521823b7447: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1081;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1081;

    // 0x51d14521823b7449: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1082;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1082;

    // 0x51d14521823b744b: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1083;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1083;

    // 0x51d14521823b744d: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1084;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1084;

    // 0x51d14521823b744f: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1085;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1085;

    // 0x51d14521823b7451: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1086;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1086;

    // 0x51d14521823b7453: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1087;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1087;

    // 0x51d14521823b7455: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1088;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1088;

    // 0x51d14521823b7457: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1089;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1089;

    // 0x51d14521823b7459: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1090;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1090;

    // 0x51d14521823b745b: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1091;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1091;

    // 0x51d14521823b745d: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1092;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1092;

    // 0x51d14521823b745f: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1093;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1093;

    // 0x51d14521823b7461: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1094;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1094;

    // 0x51d14521823b7463: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1095;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1095;

    // 0x51d14521823b7465: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1096;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1096;

    // 0x51d14521823b7467: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1097;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1097;

    // 0x51d14521823b7469: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1098;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1098;

    // 0x51d14521823b746b: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1099;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1099;

    // 0x51d14521823b746d: add byte ptr [rax], al
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1100;
    *(uint8_t*)0x78d0d0bfd1d68d02 = t1100;
```
