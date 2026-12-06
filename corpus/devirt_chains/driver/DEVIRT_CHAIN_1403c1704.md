# Devirtualized pseudocode — chain driver_1403c1704

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c1704` |
| seed | `0x51d867a13c89884a` |
| insns_emulated | `3573` |
| expected_insns | `1151` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f9573531e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1074 |
| raw mem_writes | 6043 |
| stmts after lifting | 2481 |
| constant-only writes before fold | 977 |
| constant-only writes after fold  | 977 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 458 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.79 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f95735320
```

## CSE common sub-expressions

```
    t1 = (v2887 - v2857)
    t2 = (v3197 - v3195)
    t3 = zext<?>(v3218)
    t4 = zext<?>(v3227)
    t5 = zext<?>(v3232)
    t6 = zext<?>(v3241)
    t7 = (v3267 >> 0x18)
    t8 = concat(0x0, ((v3301 == 0) ? 0x1 : 0x0))
    t9 = concat(0x0, (((~(v3314) & ~(v3318)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3322)
   t11 = zext<?>(v3331)
   t12 = zext<?>(v3340)
   t13 = (v3341 << 0x18)
   t14 = (v3242 | v3351)
   t15 = zext<?>(v3367)
   t16 = zext<?>(v3376)
   t17 = (v3391 >> 0x30)
   t18 = concat(0x0, ((v3419 == 0) ? 0x1 : 0x0))
   t19 = concat(0x0, ((v3419 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3425)
   t21 = zext<?>(v3433)
   t22 = concat(0x0, (((~(v3450) & ~(v3454)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3458)
   t24 = zext<?>(v3461)
   t25 = concat(0x0, ((v3482 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v3486)
   t27 = zext<?>(v3494)
   t28 = zext<?>(v3502)
   t29 = zext<?>(v3511)
   t30 = zext<?>(v3520)
   t31 = (v3521 << 0x30)
   t32 = (v3358 & v3536)
   t33 = (v3538 | v3529)
   t34 = (v3554 ^ v3552)
   t35 = (v3556 * v3552)
   t36 = (v3567 >> 0x3c)
   t37 = (v3576 >> 0x20)
   t38 = (v3578 >> (zext<64>(extract<7:0>(v3569)) & 0x3f))
   t39 = (v3585 ^ v3563)
   t40 = (v3601 ^ v3599)
   t41 = (v3605 * v3599)
   t42 = (v3616 >> 0x3c)
   t43 = (v3625 >> 0x20)
   t44 = (v3627 >> (zext<64>(extract<7:0>(v3618)) & 0x3f))
   t45 = (v3592 * v3552)
   t46 = (v3634 ^ v3612)
   t47 = (v3645 * v3599)
   t48 = (v3641 ^ v3652)
   t49 = (v3663 ^ v3656)
   t50 = concat(0x0, ((v3677 == 0) ? 0x1 : 0x0))
   t51 = (v3705 ^ v3692)
   t52 = (v3707 * v3692)
   t53 = (v3718 >> 0x3c)
   t54 = (v3727 >> 0x20)
   t55 = (v3729 >> (zext<64>(extract<7:0>(v3720)) & 0x3f))
   t56 = (v3736 ^ v3714)
   t57 = (v3743 * v3692)
   t58 = (v3750 ^ v3652)
   t59 = (v3772 ^ v3754)
   t60 = concat(0x0, ((v3786 == 0) ? 0x1 : 0x0))
   t61 = (v3781 | v3672)
   t62 = concat(0x0, ((v3813 == 1) ? 0x1 : 0x0))
   t63 = (v3819 ^ v3817)
   t64 = (v3821 * v3817)
   t65 = (v3832 >> 0x3c)
   t66 = (v3841 >> 0x20)
   t67 = (v3843 >> (zext<64>(extract<7:0>(v3834)) & 0x3f))
   t68 = (v3850 ^ v3828)
   t69 = (v3857 * v3817)
   t70 = (v3864 ^ v3652)
   t71 = concat(0x0, ((v3890 == 0) ? 0x1 : 0x0))
   t72 = concat(0x0, ((v3890 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v3909)
   t74 = (v3199 * v3910)
   t75 = (v3935 - v3917)
   t76 = (v3917 + v3925)
   t77 = zext<?>(v3976)
   t78 = zext<?>(v3979)
   t79 = zext<?>(v3987)
   t80 = zext<?>(v3990)
   t81 = (v3998 >> 0x18)
   t82 = zext<?>(v4009)
   t83 = zext<?>(v4012)
   t84 = zext<?>(v4028)
   t85 = (v4029 << 0x18)
   t86 = (v3991 | v4039)
   t87 = zext<?>(v4053)
   t88 = (v4061 >> 0x30)
   t89 = concat(extract<63:16>(v4063), (extract<15:0>(v4063) + zext<?>(v4072)))
   t90 = zext<?>(v4087)
   t91 = (v4088 << 0x30)
   t92 = (v4046 & v3536)
   t93 = (v4097 - v3925)
   t94 = (v4104 + v4090)
   t95 = (v4112 * v3921)
   t96 = (v4124 - v4120)
   t97 = (v4120 + v3925)
   t98 = (v4256 * v3921)
   t99 = (v4273 - v4281)
  t100 = (v4293 + v4285)
  t101 = (v4307 * v3921)
  t102 = (v4330 - v4326)
  t103 = (v4326 + v4303)
  t104 = (v4148 - v4303)
  t105 = (v4363 * v3921)
  t106 = (v4386 - v4371)
  t107 = (v4371 + v4303)
  t108 = (v4192 * v3921)
  t109 = (v4412 - v4408)
  t110 = (v4408 + v4303)
  t111 = (v4219 * v3921)
  t112 = (v4460 - v4456)
  t113 = (v4456 + v4303)
  t114 = (v4303 + v4281)
  t115 = (v4504 + v4512)
  t116 = (v3937 - v4281)
  t117 = (v4581 - v4512)
  t118 = (v5142 ^ v5140)
  t119 = (v5144 * v5140)
  t120 = (v5155 >> 0x3c)
  t121 = (v5164 >> 0x20)
  t122 = (v5166 >> (zext<64>(extract<7:0>(v5157)) & 0x3f))
  t123 = (v5182 ^ v5180)
  t124 = (v5186 * v5180)
  t125 = (v5197 >> 0x3c)
  t126 = (v5206 >> 0x20)
  t127 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
  t128 = (v5173 ^ v5151)
  t129 = (v5222 * v5140)
  t130 = (v5215 ^ v5193)
  t131 = (v5233 * v5180)
  t132 = (v5240 ^ v5229)
  t133 = (v5251 + v5244)
  t134 = (v5263 ^ v5261)
  t135 = (v5265 * v5261)
  t136 = (v5276 >> 0x3c)
  t137 = (v5285 >> 0x20)
  t138 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
  t139 = (v5294 ^ v5272)
  t140 = (v5301 * v5261)
  t141 = (v5308 ^ v5229)
  t142 = (v5319 ^ v5312)
  t143 = (v5330 ^ v5328)
  t144 = (v5343 * v5328)
  t145 = (v5354 >> 0x3c)
  t146 = (v5363 >> 0x20)
  t147 = (v5365 >> (zext<64>(extract<7:0>(v5356)) & 0x3f))
  t148 = (v5372 ^ v5350)
  t149 = (v5379 * v5328)
  t150 = (v5386 ^ v5229)
  t151 = (v5397 ^ v5390)
  t152 = (v5399 | v5321)
  t153 = concat(0x0, ((v5418 == 1) ? 0x1 : 0x0))
  t154 = (v5435 ^ v5433)
  t155 = (v5437 * v5433)
  t156 = (v5448 >> 0x3c)
  t157 = (v5457 >> 0x20)
  t158 = (v5459 >> (zext<64>(extract<7:0>(v5450)) & 0x3f))
  t159 = (v5466 ^ v5444)
  t160 = (v5473 * v5433)
  t161 = (v5480 ^ v5229)
  t162 = (v5491 ^ v5484)
  t163 = concat(0x0, ((v5505 == 1) ? 0x1 : 0x0))
  t164 = (v5522 ^ v5520)
  t165 = (v5524 * v5520)
  t166 = (v5535 >> 0x3c)
  t167 = (v5544 >> 0x20)
  t168 = (v5546 >> (zext<64>(extract<7:0>(v5537)) & 0x3f))
  t169 = zext<?>(v5560)
  t170 = (v5553 ^ v5531)
  t171 = (v5579 * v5520)
  t172 = (v5586 ^ v3652)
  t173 = (v5253 * v5561)
  t174 = (v5590 - v5597)
  t175 = (v5609 + v5601)
  t176 = (v5621 ^ v5619)
  t177 = (v5623 * v5619)
  t178 = (v5634 >> 0x3c)
  t179 = (v5643 >> 0x20)
  t180 = (v5645 >> (zext<64>(extract<7:0>(v5636)) & 0x3f))
  t181 = (v5611 * v3921)
  t182 = (v5659 + v5597)
  t183 = (v5652 ^ v5630)
  t184 = (v5671 * v5619)
  t185 = (v5684 ^ v5682)
  t186 = (v5686 * v5682)
  t187 = (v5697 >> 0x3c)
  t188 = (v5706 >> 0x20)
  t189 = (v5708 >> (zext<64>(extract<7:0>(v5699)) & 0x3f))
  t190 = (v5715 ^ v5693)
  t191 = (v5722 * v5682)
  t192 = (v5678 ^ v5729)
  t193 = (v5742 ^ v5740)
  t194 = (v5744 * v5740)
  t195 = (v5755 >> 0x3c)
  t196 = (v5764 >> 0x20)
  t197 = (v5766 >> (zext<64>(extract<7:0>(v5757)) & 0x3f))
  t198 = (v5780 ^ v5733)
  t199 = (v5773 ^ v5751)
  t200 = (v5789 * v5740)
  t201 = (v5796 ^ v5729)
  t202 = (v5807 ^ v5800)
  t203 = (v5809 | v5782)
  t204 = (v5825 ^ v5823)
  t205 = (v5827 * v5823)
  t206 = (v5838 >> 0x3c)
  t207 = (v5847 >> 0x20)
  t208 = (v5849 >> (zext<64>(extract<7:0>(v5840)) & 0x3f))
  t209 = (v5856 ^ v5834)
  t210 = (v5863 * v5823)
  t211 = (v5870 ^ v5729)
  t212 = (v5881 ^ v5874)
  t213 = (v5914 - v5663)
  t214 = (v5883 | v5816)
  t215 = concat(0x0, ((v5940 == 1) ? 0x1 : 0x0))
  t216 = (v5946 ^ v5944)
  t217 = (v5948 * v5944)
  t218 = (v5959 >> 0x3c)
  t219 = (v5968 >> 0x20)
  t220 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
  t221 = zext<?>(v5984)
  t222 = (v5977 ^ v5955)
  t223 = (v5992 * v5944)
  t224 = (v5999 ^ v5729)
  t225 = (v6021 - v5663)
  t226 = (v6023 - v5924)
  t227 = (v6039 + v6031)
  t228 = (v6041 * v5985)
  t229 = (v5924 + v6049)
  t230 = (v6053 + v5663)
  t231 = (v6074 - v6066)
  t232 = (v6088 ^ v6084)
  t233 = (v6090 * v6084)
  t234 = (v6101 >> 0x3c)
  t235 = (v6110 >> 0x20)
  t236 = (v6112 >> (zext<64>(extract<7:0>(v6103)) & 0x3f))
  t237 = (v6119 ^ v6097)
  t238 = (v6135 ^ v6133)
  t239 = (v6137 * v6133)
  t240 = (v6148 >> 0x3c)
  t241 = (v6157 >> 0x20)
  t242 = (v6159 >> (zext<64>(extract<7:0>(v6150)) & 0x3f))
  t243 = (v6126 * v6084)
  t244 = (v6166 ^ v6144)
  t245 = (v6177 * v6133)
  t246 = (v6173 ^ v6184)
  t247 = (v6197 ^ v6195)
  t248 = (v6199 * v6195)
  t249 = (v6210 >> 0x3c)
  t250 = (v6219 >> 0x20)
  t251 = (v6221 >> (zext<64>(extract<7:0>(v6212)) & 0x3f))
  t252 = (v6235 ^ v6188)
  t253 = (v6228 ^ v6206)
  t254 = (v6244 * v6195)
  t255 = (v6251 ^ v6184)
  t256 = (v6262 ^ v6255)
  t257 = (v6264 | v6237)
  t258 = (v6280 ^ v6278)
  t259 = (v6282 * v6278)
  t260 = (v6293 >> 0x3c)
  t261 = (v6302 >> 0x20)
  t262 = (v6304 >> (zext<64>(extract<7:0>(v6295)) & 0x3f))
  t263 = (v6311 ^ v6289)
  t264 = (v6318 * v6278)
  t265 = (v6325 ^ v6184)
  t266 = (v6336 ^ v6329)
  t267 = (v6338 | v6271)
  t268 = concat(0x0, ((v6385 == 1) ? 0x1 : 0x0))
  t269 = (v6391 ^ v6389)
  t270 = (v6393 * v6389)
  t271 = (v6404 >> 0x3c)
  t272 = (v6413 >> 0x20)
  t273 = (v6415 >> (zext<64>(extract<7:0>(v6406)) & 0x3f))
  t274 = (v6422 ^ v6400)
  t275 = (v6429 * v6389)
  t276 = (v6436 ^ v6184)
  t277 = (v6458 - v5663)
  t278 = (v6460 - v5924)
  t279 = (v6468 - v6049)
  t280 = (v6492 + v6484)
  t281 = (v6545 >> 0x24)
  t282 = zext<?>(v6579)
  t283 = (v6549 & v6536)
  t284 = zext<?>(v6611)
  t285 = (v6612 << 0x24)
  t286 = (v6620 | v6596)
  t287 = (v6636 ^ v6634)
  t288 = (v6638 * v6634)
  t289 = (v6649 >> 0x3c)
  t290 = (v6658 >> 0x20)
  t291 = (v6660 >> (zext<64>(extract<7:0>(v6651)) & 0x3f))
  t292 = (v6667 ^ v6645)
  t293 = (v6674 * v6634)
  t294 = (v6687 ^ v6685)
  t295 = (v6689 * v6685)
  t296 = (v6700 >> 0x3c)
  t297 = (v6709 >> 0x20)
  t298 = (v6711 >> (zext<64>(extract<7:0>(v6702)) & 0x3f))
  t299 = (v6718 ^ v6696)
  t300 = (v6725 * v6685)
  t301 = (v6681 ^ v6732)
  t302 = (v6743 ^ v6736)
  t303 = (v6754 ^ v6752)
  t304 = (v6756 * v6752)
  t305 = (v6767 >> 0x3c)
  t306 = (v6776 >> 0x20)
  t307 = (v6778 >> (zext<64>(extract<7:0>(v6769)) & 0x3f))
  t308 = (v6785 ^ v6763)
  t309 = (v6792 * v6752)
  t310 = (v6799 ^ v6732)
  t311 = (v6810 ^ v6803)
  t312 = (v6812 | v6745)
  t313 = concat(extract<63:8>(v6803), ((v6824 == 1) ? 0x1 : 0x0))
  t314 = concat(extract<63:8>(v6803), 0x0)
  t315 = (v6837 ^ v6835)
  t316 = (v6839 * v6835)
  t317 = (v6850 >> 0x3c)
  t318 = (v6859 >> 0x20)
  t319 = (v6861 >> (zext<64>(extract<7:0>(v6852)) & 0x3f))
  t320 = (v6868 ^ v6846)
  t321 = (v6875 * v6835)
  t322 = (v6882 ^ v6732)
  t323 = concat(0x0, ((v6901 == 1) ? 0x1 : 0x0))
  t324 = (v6627 ^ v6918)
  t325 = (v6920 * v6918)
  t326 = (v6931 >> 0x3c)
  t327 = (v6940 >> 0x20)
  t328 = (v6942 >> (zext<64>(extract<7:0>(v6933)) & 0x3f))
  t329 = (v6949 ^ v6927)
  t330 = (v6956 * v6918)
  t331 = (v6963 ^ v6732)
  t332 = (v6985 - v5663)
  t333 = (v6987 - v5924)
  t334 = (v6995 - v6049)
  t335 = (v7027 + v7019)
  t336 = (v5663 + v2792)
  t337 = (v7037 + v6053)
  t338 = (v7069 + v7061)
  t339 = (v7115 - v7108)
  t340 = (v7117 + v7125)
  t341 = (v7127 * v5561)
  t342 = (v7125 - v7129)
  t343 = (v7133 + v7117)
  t344 = (v7168 >> 0x24)
  t345 = (v7141 - v7108)
  t346 = (v7170 + v7177)
  t347 = (v7185 * v3921)
  t348 = (v7177 + v7197)
  t349 = (v7199 - v7193)
  t350 = (v7143 - v7193)
  t351 = (v7272 - v7217)
  t352 = (v7280 * v7265)
  t353 = (v7129 + v7108)
  t354 = (v7292 + v7193)
  t355 = (v7300 + v7217)
  t356 = (v7316 + v7308)
  t357 = (v7318 + v7288)
  t358 = (v5985 | v7215)
  t359 = (v7370 | v7363)
  t360 = (v7379 | v3892)
  t361 = (v7381 | v7372)
  t362 = (v7408 - v7406)
  t363 = (v7429 * v7410)
  t364 = zext<?>(v7567)
  t365 = zext<?>(v7572)
  t366 = zext<?>(v7580)
  t367 = zext<?>(v7585)
  t368 = (v7436 + v7406)
  t369 = zext<?>(v7613)
  t370 = zext<?>(v7621)
  t371 = (v7631 >> 0x18)
  t372 = zext<?>(v7658)
  t373 = zext<?>(v7661)
  t374 = concat(0x0, (((~(v7678) & ~(v7682)) == 1) ? 0x1 : 0x0))
  t375 = concat(0x0, (((~(v7695) & ~(v7699)) == 1) ? 0x1 : 0x0))
  t376 = zext<?>(v7703)
  t377 = zext<?>(v7714)
  t378 = zext<?>(v7722)
  t379 = zext<?>(v7731)
  t380 = zext<?>(v7740)
  t381 = (v7732 << 0x18)
  t382 = (v7622 | v7748)
  t383 = (v7565 >> 0x30)
  t384 = zext<?>(v7776)
  t385 = concat(0x0, (((~(v7795) & ~(v7799)) == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v7803)
  t387 = concat(0x0, ((v7824 == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v7828)
  t389 = zext<?>(v7836)
  t390 = concat(0x0, (((~(v7853) & ~(v7857)) == 1) ? 0x1 : 0x0))
  t391 = zext<?>(v7878)
  t392 = zext<?>(v7887)
  t393 = concat(0x0, ((v7908 == 1) ? 0x1 : 0x0))
  t394 = zext<?>(v7912)
  t395 = zext<?>(v7920)
  t396 = zext<?>(v7928)
  t397 = zext<?>(v7937)
  t398 = zext<?>(v7946)
  t399 = zext<?>(v7955)
  t400 = (v7755 & v7964)
  t401 = (v7956 << 0x30)
  t402 = (v7966 | v7973)
  t403 = (v7987 * v7989)
  t404 = (v7989 - v7980)
  t405 = (v7995 * v8003)
  t406 = (v7991 - v7980)
  t407 = (v7980 + v8005)
  t408 = (v8009 - v8005)
  t409 = (v8066 | v5413)
  t410 = concat(0x0, ((v8073 == 0) ? 0x1 : 0x0))
  t411 = (v8164 | v8166)
  t412 = (v8191 * v7345)
  t413 = -(v8203)
  t414 = -(v8241)
  t415 = (v8347 * v8349)
  t416 = (v8378 * v8380)
  t417 = (v8380 - v8386)
  t418 = (v8388 * v8003)
  t419 = (v8382 - v8386)
  t420 = (v8386 + v8396)
  t421 = (v8400 - v8396)
  t422 = (v8449 - v8447)
  t423 = (v8459 + v8451)
  t424 = (v8461 * v5985)
  t425 = (v8473 - v8469)
  t426 = (v8483 + v8475)
  t427 = (v8497 + v6440)
  t428 = (v8499 + v8507)
  t429 = (v8507 + v6967)
  t430 = (v8545 + v8543)
  t431 = (v8557 + v8469)
  t432 = (v8589 + v8581)
  t433 = (v8622 * v8624)
  t434 = (v8630 * v8624)
  t435 = (v8636 + v8632)
  t436 = (v8638 * v8166)
  t437 = (v8632 - v8646)
  t438 = (v8658 + v8650)
  t439 = (v8650 - v8668)
  t440 = (v8680 + v8672)
  t441 = (v8682 * v7245)
  t442 = (v8672 - v8690)
  t443 = (v8702 + v8694)
  t444 = (v8626 + v8447)
  t445 = (v8716 + v8646)
  t446 = (v8724 + v8668)
  t447 = (v8732 + v8690)
  t448 = (v8756 + v8748)
  t449 = (v8758 + v8077)
  t450 = extract<63:56>(v2048)
  t451 = extract<55:48>(v2048)
  t452 = extract<47:40>(v2048)
  t453 = extract<39:32>(v2048)
  t454 = extract<31:24>(v2048)
  t455 = extract<23:16>(v2048)
  t456 = extract<15:8>(v2048)
  t457 = extract<63:56>(v2050)
  t458 = extract<55:48>(v2050)
  t459 = extract<47:40>(v2050)
  t460 = extract<39:32>(v2050)
  t461 = extract<31:24>(v2050)
  t462 = extract<23:16>(v2050)
  t463 = extract<15:8>(v2050)
  t464 = extract<63:56>(v2054)
  t465 = extract<55:48>(v2054)
  t466 = extract<47:40>(v2054)
  t467 = extract<39:32>(v2054)
  t468 = extract<31:24>(v2054)
  t469 = extract<23:16>(v2054)
  t470 = extract<15:8>(v2054)
  t471 = extract<63:56>(v2058)
  t472 = extract<55:48>(v2058)
  t473 = extract<47:40>(v2058)
  t474 = extract<39:32>(v2058)
  t475 = extract<31:24>(v2058)
  t476 = extract<23:16>(v2058)
  t477 = extract<15:8>(v2058)
  t478 = extract<63:56>(v2056)
  t479 = extract<55:48>(v2056)
  t480 = extract<47:40>(v2056)
  t481 = extract<39:32>(v2056)
  t482 = extract<31:24>(v2056)
  t483 = extract<23:16>(v2056)
  t484 = extract<15:8>(v2056)
  t485 = extract<63:56>(v2051)
  t486 = extract<55:48>(v2051)
  t487 = extract<47:40>(v2051)
  t488 = extract<39:32>(v2051)
  t489 = extract<31:24>(v2051)
  t490 = extract<23:16>(v2051)
  t491 = extract<15:8>(v2051)
  t492 = extract<63:56>(v2053)
  t493 = extract<55:48>(v2053)
  t494 = extract<47:40>(v2053)
  t495 = extract<39:32>(v2053)
  t496 = extract<31:24>(v2053)
  t497 = extract<23:16>(v2053)
  t498 = extract<15:8>(v2053)
  t499 = extract<63:56>(v2055)
  t500 = extract<55:48>(v2055)
  t501 = extract<47:40>(v2055)
  t502 = extract<39:32>(v2055)
  t503 = extract<31:24>(v2055)
  t504 = extract<23:16>(v2055)
  t505 = extract<15:8>(v2055)
  t506 = extract<63:56>(v2057)
  t507 = extract<55:48>(v2057)
  t508 = extract<47:40>(v2057)
  t509 = extract<39:32>(v2057)
  t510 = extract<31:24>(v2057)
  t511 = extract<23:16>(v2057)
  t512 = extract<15:8>(v2057)
  t513 = extract<63:56>(v2403)
  t514 = extract<55:48>(v2403)
  t515 = extract<47:40>(v2403)
  t516 = extract<39:32>(v2403)
  t517 = extract<31:24>(v2403)
  t518 = extract<23:16>(v2403)
  t519 = extract<15:8>(v2403)
  t520 = extract<63:56>(v2059)
  t521 = extract<55:48>(v2059)
  t522 = extract<47:40>(v2059)
  t523 = extract<39:32>(v2059)
  t524 = extract<31:24>(v2059)
  t525 = extract<23:16>(v2059)
  t526 = extract<15:8>(v2059)
  t527 = extract<63:56>(v2049)
  t528 = extract<55:48>(v2049)
  t529 = extract<47:40>(v2049)
  t530 = extract<39:32>(v2049)
  t531 = extract<31:24>(v2049)
  t532 = extract<23:16>(v2049)
  t533 = extract<15:8>(v2049)
  t534 = extract<63:56>(v2805)
  t535 = extract<55:48>(v2805)
  t536 = extract<47:40>(v2805)
  t537 = extract<39:32>(v2805)
  t538 = extract<31:24>(v2805)
  t539 = extract<23:16>(v2805)
  t540 = extract<15:8>(v2805)
  t541 = extract<63:56>(v2818)
  t542 = extract<55:48>(v2818)
  t543 = extract<47:40>(v2818)
  t544 = extract<39:32>(v2818)
  t545 = extract<31:24>(v2818)
  t546 = extract<23:16>(v2818)
  t547 = extract<15:8>(v2818)
  t548 = extract<63:56>(v2844)
  t549 = extract<55:48>(v2844)
  t550 = extract<47:40>(v2844)
  t551 = extract<39:32>(v2844)
  t552 = extract<31:24>(v2844)
  t553 = extract<23:16>(v2844)
  t554 = extract<15:8>(v2844)
  t555 = extract<63:56>(v2948)
  t556 = extract<55:48>(v2948)
  t557 = extract<47:40>(v2948)
  t558 = extract<39:32>(v2948)
  t559 = extract<31:24>(v2948)
  t560 = extract<23:16>(v2948)
  t561 = extract<15:8>(v2948)
  t562 = extract<63:56>(v2974)
  t563 = extract<55:48>(v2974)
  t564 = extract<47:40>(v2974)
  t565 = extract<39:32>(v2974)
  t566 = extract<31:24>(v2974)
  t567 = extract<23:16>(v2974)
  t568 = extract<15:8>(v2974)
  t569 = extract<63:56>(v2987)
  t570 = extract<55:48>(v2987)
  t571 = extract<47:40>(v2987)
  t572 = extract<39:32>(v2987)
  t573 = extract<31:24>(v2987)
  t574 = extract<23:16>(v2987)
  t575 = extract<15:8>(v2987)
  t576 = extract<63:56>(v3000)
  t577 = extract<55:48>(v3000)
  t578 = extract<47:40>(v3000)
  t579 = extract<39:32>(v3000)
  t580 = extract<31:24>(v3000)
  t581 = extract<23:16>(v3000)
  t582 = extract<15:8>(v3000)
  t583 = extract<63:56>(v3013)
  t584 = extract<55:48>(v3013)
  t585 = extract<47:40>(v3013)
  t586 = extract<39:32>(v3013)
  t587 = extract<31:24>(v3013)
  t588 = extract<23:16>(v3013)
  t589 = extract<15:8>(v3013)
  t590 = -(extract<31:0>(v2857))
  t591 = extract<31:0>(v2857)
  t592 = -(v3227)
  t593 = (v3218 & 0xffffff)
  t594 = extract<63:56>(v3230)
  t595 = extract<55:48>(v3230)
  t596 = extract<47:40>(v3230)
  t597 = extract<39:32>(v3230)
  t598 = extract<31:24>(v3230)
  t599 = extract<23:16>(v3230)
  t600 = extract<15:8>(v3230)
  t601 = (v3232 & 0xffffff)
  t602 = -(v3241)
  t603 = (extract<31:0>(v3282) + extract<31:0>(v3303))
  t604 = -(v3322)
  t605 = (v3331 + extract<31:0>(v3320))
  t606 = (v3340 & 0xffffff)
  t607 = (v3367 & 0xffffff)
  t608 = (extract<31:0>(v3423) & extract<31:0>(v3303))
  t609 = (v3425 | extract<31:0>(v3421))
  t610 = -(v3376)
  t611 = extract<31:0>(v3320)
  t612 = (v3458 - v3322)
  t613 = (v3461 & 0xffffff)
  t614 = (extract<31:0>(v3484) & extract<31:0>(v3320))
  t615 = (v3486 | extract<31:0>(v3456))
  t616 = (v3433 + extract<31:0>(v3393))
  t617 = -(v3502)
  t618 = (v3511 + v3494)
  t619 = extract<63:56>(v3603)
  t620 = extract<55:48>(v3603)
  t621 = extract<47:40>(v3603)
  t622 = extract<39:32>(v3603)
  t623 = extract<31:24>(v3603)
  t624 = extract<23:16>(v3603)
  t625 = extract<15:8>(v3603)
  t626 = extract<63:56>(v3652)
  t627 = extract<55:48>(v3652)
  t628 = extract<47:40>(v3652)
  t629 = extract<39:32>(v3652)
  t630 = extract<31:24>(v3652)
  t631 = extract<23:16>(v3652)
  t632 = extract<15:8>(v3652)
  t633 = (v3868 - v3875)
  t634 = (extract<31:0>(v3907) & extract<31:0>(v3815))
  t635 = extract<31:0>(v3974)
  t636 = (v3976 & 0xffffff)
  t637 = extract<31:0>((0x8 + v3974))
  t638 = (v3987 & 0xffffff)
  t639 = extract<31:0>(v4002)
  t640 = (v4009 & 0xffffff)
  t641 = (v3990 - v3979)
  t642 = (extract<31:0>(v4002) + zext<?>(v4022))
  t643 = (v4028 & 0xffffff)
  t644 = (v4053 - v4012)
  t645 = (extract<15:0>(v4063) + zext<?>(v4072))
  t646 = zext<?>(v4086)
  t647 = extract<63:56>(v4148)
  t648 = extract<55:48>(v4148)
  t649 = extract<47:40>(v4148)
  t650 = extract<39:32>(v4148)
  t651 = extract<31:24>(v4148)
  t652 = extract<23:16>(v4148)
  t653 = extract<15:8>(v4148)
  t654 = extract<63:56>(v3921)
  t655 = extract<55:48>(v3921)
  t656 = extract<47:40>(v3921)
  t657 = extract<39:32>(v3921)
  t658 = extract<31:24>(v3909)
  t659 = extract<23:16>(v3909)
  t660 = extract<15:8>(v3909)
  t661 = extract<63:56>(v4340)
  t662 = extract<55:48>(v4340)
  t663 = extract<47:40>(v4340)
  t664 = extract<39:32>(v4340)
  t665 = extract<31:24>(v4340)
  t666 = extract<23:16>(v4340)
  t667 = extract<15:8>(v4340)
  t668 = extract<63:56>(v4422)
  t669 = extract<55:48>(v4422)
  t670 = extract<47:40>(v4422)
  t671 = extract<39:32>(v4422)
  t672 = extract<31:24>(v4422)
  t673 = extract<23:16>(v4422)
  t674 = extract<15:8>(v4422)
  t675 = extract<63:56>(v4441)
  t676 = extract<55:48>(v4441)
  t677 = extract<47:40>(v4441)
  t678 = extract<39:32>(v4441)
  t679 = extract<31:24>(v4441)
  t680 = extract<23:16>(v4441)
  t681 = extract<15:8>(v4441)
  t682 = extract<63:56>(v4470)
  t683 = extract<55:48>(v4470)
  t684 = extract<47:40>(v4470)
  t685 = extract<39:32>(v4470)
  t686 = extract<31:24>(v4470)
  t687 = extract<23:16>(v4470)
  t688 = extract<15:8>(v4470)
  t689 = extract<63:56>(v4489)
  t690 = extract<55:48>(v4489)
  t691 = extract<47:40>(v4489)
  t692 = extract<39:32>(v4489)
  t693 = extract<31:24>(v4489)
  t694 = extract<23:16>(v4489)
  t695 = extract<15:8>(v4489)
  t696 = extract<63:56>(v4516)
  t697 = extract<55:48>(v4516)
  t698 = extract<47:40>(v4516)
  t699 = extract<39:32>(v4516)
  t700 = extract<31:24>(v4516)
  t701 = extract<23:16>(v4516)
  t702 = extract<15:8>(v4516)
  t703 = extract<63:56>(v4875)
  t704 = extract<55:48>(v4875)
  t705 = extract<47:40>(v4875)
  t706 = extract<39:32>(v4875)
  t707 = extract<31:24>(v4875)
  t708 = extract<23:16>(v4875)
  t709 = extract<15:8>(v4875)
  t710 = extract<63:56>(v5001)
  t711 = extract<55:48>(v5001)
  t712 = extract<47:40>(v5001)
  t713 = extract<39:32>(v5001)
  t714 = extract<31:24>(v5001)
  t715 = extract<23:16>(v5001)
  t716 = extract<15:8>(v5001)
  t717 = extract<63:56>(v5184)
  t718 = extract<55:48>(v5184)
  t719 = extract<47:40>(v5184)
  t720 = extract<39:32>(v5184)
  t721 = extract<31:24>(v5184)
  t722 = extract<23:16>(v5184)
  t723 = extract<15:8>(v5184)
  t724 = extract<63:56>(v5413)
  t725 = extract<55:48>(v5413)
  t726 = extract<47:40>(v5413)
  t727 = extract<39:32>(v5413)
  t728 = extract<31:24>(v5413)
  t729 = extract<23:16>(v5413)
  t730 = extract<15:8>(v5413)
  t731 = extract<63:56>(v5500)
  t732 = extract<55:48>(v5500)
  t733 = extract<47:40>(v5500)
  t734 = extract<39:32>(v5500)
  t735 = extract<31:24>(v5500)
  t736 = extract<23:16>(v5500)
  t737 = extract<15:8>(v5500)
  t738 = (extract<31:0>(v5518) & extract<31:0>(v5431))
  t739 = extract<63:56>(v5561)
  t740 = extract<55:48>(v5561)
  t741 = extract<47:40>(v5561)
  t742 = extract<39:32>(v5561)
  t743 = extract<31:24>(v5560)
  t744 = extract<23:16>(v5560)
  t745 = extract<15:8>(v5560)
  t746 = (extract<31:0>(v5942) & 0x1)
  t747 = extract<63:56>(v6003)
  t748 = extract<55:48>(v6003)
  t749 = extract<47:40>(v6003)
  t750 = extract<39:32>(v6003)
  t751 = extract<31:24>(v6003)
  t752 = extract<23:16>(v6003)
  t753 = extract<15:8>(v6003)
  t754 = extract<63:56>(v6053)
  t755 = extract<55:48>(v6053)
  t756 = extract<47:40>(v6053)
  t757 = extract<39:32>(v6053)
  t758 = extract<31:24>(v6053)
  t759 = extract<23:16>(v6053)
  t760 = extract<15:8>(v6053)
  t761 = extract<63:56>(v6440)
  t762 = extract<55:48>(v6440)
  t763 = extract<47:40>(v6440)
  t764 = extract<39:32>(v6440)
  t765 = extract<31:24>(v6440)
  t766 = extract<23:16>(v6440)
  t767 = extract<15:8>(v6440)
  t768 = ((extract<31:0>(v6557) + 0xffffffff) + 0x1)
  t769 = (v6579 + zext<?>(v6605))
  t770 = (v6886 - v6893)
  t771 = extract<63:56>(v6967)
  t772 = extract<55:48>(v6967)
  t773 = extract<47:40>(v6967)
  t774 = extract<39:32>(v6967)
  t775 = extract<31:24>(v6967)
  t776 = extract<23:16>(v6967)
  t777 = extract<15:8>(v6967)
  t778 = extract<63:56>(v7085)
  t779 = extract<55:48>(v7085)
  t780 = extract<47:40>(v7085)
  t781 = extract<39:32>(v7085)
  t782 = extract<31:24>(v7085)
  t783 = extract<23:16>(v7085)
  t784 = extract<15:8>(v7085)
  t785 = extract<63:56>(v5985)
  t786 = extract<55:48>(v5985)
  t787 = extract<47:40>(v5985)
  t788 = extract<39:32>(v5985)
  t789 = extract<31:24>(v5984)
  t790 = extract<23:16>(v5984)
  t791 = extract<15:8>(v5984)
  t792 = extract<63:56>(v7245)
  t793 = extract<55:48>(v7245)
  t794 = extract<47:40>(v7245)
  t795 = extract<39:32>(v7245)
  t796 = extract<63:56>(v7326)
  t797 = extract<55:48>(v7326)
  t798 = extract<47:40>(v7326)
  t799 = extract<39:32>(v7326)
  t800 = extract<31:24>(v7326)
  t801 = extract<23:16>(v7326)
  t802 = extract<15:8>(v7326)
  t803 = extract<63:56>(v7345)
  t804 = extract<55:48>(v7345)
  t805 = extract<47:40>(v7345)
  t806 = extract<39:32>(v7345)
  t807 = extract<31:24>(v7345)
  t808 = extract<23:16>(v7345)
  t809 = extract<15:8>(v7345)
  t810 = extract<63:56>(v7388)
  t811 = extract<55:48>(v7388)
  t812 = extract<47:40>(v7388)
  t813 = extract<39:32>(v7388)
  t814 = extract<31:24>(v7388)
  t815 = extract<23:16>(v7388)
  t816 = extract<15:8>(v7388)
  t817 = extract<63:56>(v7488)
  t818 = extract<55:48>(v7488)
  t819 = extract<47:40>(v7488)
  t820 = extract<39:32>(v7488)
  t821 = extract<31:24>(v7488)
  t822 = extract<23:16>(v7488)
  t823 = extract<15:8>(v7488)
  t824 = extract<63:56>(v7519)
  t825 = extract<55:48>(v7519)
  t826 = extract<47:40>(v7519)
  t827 = extract<39:32>(v7519)
  t828 = extract<31:24>(v7519)
  t829 = extract<23:16>(v7519)
  t830 = extract<15:8>(v7519)
  t831 = extract<31:0>(v7565)
  t832 = (v7567 | 0x400)
  t833 = extract<31:0>((v7565 + v7570))
  t834 = (v7580 - v7572)
  t835 = (v7580 & 0xffffff)
  t836 = (v7585 & 0xffffff)
  t837 = extract<31:0>((v7633 + v7642))
  t838 = (0x600000 | extract<31:0>(v7633))
  t839 = (0x400 - v7613)
  t840 = (v7621 - v7613)
  t841 = (v7658 + extract<31:0>(v7684))
  t842 = (v7703 & 0xffffff)
  t843 = (v7703 - v7661)
  t844 = (v7722 - extract<31:0>(v7701))
  t845 = (0xffffff & v7731)
  t846 = extract<31:0>(v7769)
  t847 = (0x600000 - v7714)
  t848 = (extract<31:0>(v7633) + extract<31:0>(v7684))
  t849 = (v7803 & 0xffffff)
  t850 = (extract<31:0>(v7826) & extract<31:0>(v7684))
  t851 = (v7828 | extract<31:0>(v7801))
  t852 = (v7740 - v7714)
  t853 = (v7661 + extract<31:0>(v7701))
  t854 = -(v7878)
  t855 = (v7887 & 0xffffff)
  t856 = (extract<31:0>(v7910) & extract<31:0>(v7701))
  t857 = (v7912 | extract<31:0>(v7859))
  t858 = (v7920 + v7776)
  t859 = (v7937 + v7836)
  t860 = (v7946 - v7928)
  t861 = extract<63:56>(v8077)
  t862 = extract<55:48>(v8077)
  t863 = extract<47:40>(v8077)
  t864 = extract<39:32>(v8077)
  t865 = extract<31:24>(v8077)
  t866 = extract<23:16>(v8077)
  t867 = extract<15:8>(v8077)
  t868 = extract<63:56>(v8090)
  t869 = extract<55:48>(v8090)
  t870 = extract<47:40>(v8090)
  t871 = extract<39:32>(v8090)
  t872 = extract<31:24>(v8090)
  t873 = extract<23:16>(v8090)
  t874 = extract<15:8>(v8090)
  t875 = extract<63:56>(v7594)
  t876 = extract<55:48>(v7594)
  t877 = extract<47:40>(v7594)
  t878 = extract<39:32>(v7594)
  t879 = extract<31:24>(v7594)
  t880 = extract<23:16>(v7594)
  t881 = extract<15:8>(v7594)
  t882 = extract<63:56>(v8114)
  t883 = extract<55:48>(v8114)
  t884 = extract<47:40>(v8114)
  t885 = extract<39:32>(v8114)
  t886 = extract<31:24>(v8114)
  t887 = extract<23:16>(v8114)
  t888 = extract<15:8>(v8114)
  t889 = extract<63:56>(v8127)
  t890 = extract<55:48>(v8127)
  t891 = extract<47:40>(v8127)
  t892 = extract<39:32>(v8127)
  t893 = extract<31:24>(v8127)
  t894 = extract<23:16>(v8127)
  t895 = extract<15:8>(v8127)
  t896 = extract<63:56>(v8039)
  t897 = extract<55:48>(v8039)
  t898 = extract<47:40>(v8039)
  t899 = extract<39:32>(v8039)
  t900 = extract<31:24>(v8039)
  t901 = extract<23:16>(v8039)
  t902 = extract<15:8>(v8039)
  t903 = extract<63:56>(v8297)
  t904 = extract<55:48>(v8297)
  t905 = extract<47:40>(v8297)
  t906 = extract<39:32>(v8297)
  t907 = extract<31:24>(v8297)
  t908 = extract<23:16>(v8297)
  t909 = extract<15:8>(v8297)
  t910 = extract<63:56>(v8332)
  t911 = extract<55:48>(v8332)
  t912 = extract<47:40>(v8332)
  t913 = extract<39:32>(v8332)
  t914 = extract<31:24>(v8332)
  t915 = extract<23:16>(v8332)
  t916 = extract<15:8>(v8332)
  t917 = extract<63:56>(v8359)
  t918 = extract<55:48>(v8359)
  t919 = extract<47:40>(v8359)
  t920 = extract<39:32>(v8359)
  t921 = extract<31:24>(v8359)
  t922 = extract<23:16>(v8359)
  t923 = extract<15:8>(v8359)
  t924 = extract<63:56>(v8428)
  t925 = extract<55:48>(v8428)
  t926 = extract<47:40>(v8428)
  t927 = extract<39:32>(v8428)
  t928 = extract<31:24>(v8428)
  t929 = extract<23:16>(v8428)
  t930 = extract<15:8>(v8428)
  t931 = extract<63:56>(v8603)
  t932 = extract<55:48>(v8603)
  t933 = extract<47:40>(v8603)
  t934 = extract<39:32>(v8603)
  t935 = extract<31:24>(v8603)
  t936 = extract<23:16>(v8603)
  t937 = extract<15:8>(v8603)
  t938 = extract<7:0>(v8834)
  t939 = (0x2 * extract<7:0>(v8834))
  t940 = (0x3 * extract<7:0>(v8834))
  t941 = (0x4 * extract<7:0>(v8834))
  t942 = (0x5 * extract<7:0>(v8834))
  t943 = (0x6 * extract<7:0>(v8834))
  t944 = (0x7 * extract<7:0>(v8834))
  t945 = (0x8 * extract<7:0>(v8834))
  t946 = (0x9 * extract<7:0>(v8834))
  t947 = (0xa * extract<7:0>(v8834))
  t948 = (0xb * extract<7:0>(v8834))
  t949 = (0xc * extract<7:0>(v8834))
  t950 = (0xd * extract<7:0>(v8834))
  t951 = (0xe * extract<7:0>(v8834))
  t952 = (0xf * extract<7:0>(v8834))
  t953 = (0x10 * extract<7:0>(v8834))
  t954 = (0x11 * extract<7:0>(v8834))
  t955 = (0x12 * extract<7:0>(v8834))
  t956 = (0x13 * extract<7:0>(v8834))
  t957 = (0x14 * extract<7:0>(v8834))
  t958 = (0x15 * extract<7:0>(v8834))
  t959 = (0x16 * extract<7:0>(v8834))
  t960 = (0x17 * extract<7:0>(v8834))
  t961 = (0x18 * extract<7:0>(v8834))
  t962 = (0x19 * extract<7:0>(v8834))
  t963 = (0x1a * extract<7:0>(v8834))
  t964 = (0x1b * extract<7:0>(v8834))
  t965 = (0x1c * extract<7:0>(v8834))
  t966 = (0x1d * extract<7:0>(v8834))
  t967 = (0x1e * extract<7:0>(v8834))
  t968 = (0x1f * extract<7:0>(v8834))
  t969 = (0x20 * extract<7:0>(v8834))
  t970 = (0x21 * extract<7:0>(v8834))
  t971 = (0x22 * extract<7:0>(v8834))
  t972 = (0x23 * extract<7:0>(v8834))
  t973 = (0x24 * extract<7:0>(v8834))
  t974 = (0x25 * extract<7:0>(v8834))
  t975 = (0x26 * extract<7:0>(v8834))
  t976 = (0x27 * extract<7:0>(v8834))
  t977 = (0x28 * extract<7:0>(v8834))
  t978 = (0x29 * extract<7:0>(v8834))
  t979 = (0x2a * extract<7:0>(v8834))
  t980 = (0x2b * extract<7:0>(v8834))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14009b9b9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419ca6e8: mov rbp, rsp
    rbp = v2770;

    // 0x1419ca6f2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1419ca6fd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1419ca709: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1419ca721: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1419ca72a: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1419ca732: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1419ca73e: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1419ca751: mov rax, rcx
    rax = v2885;

    // 0x1419ca754: mov r10, rcx
    r10 = v2885;

    // 0x1419ca757: sub rax, r8
    rax = t1;

    // 0x1419ca769: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1419ca77c: imul rax, rsi
    rax = v2891;

    // 0x1419ca780: mov r11, rsi
    r11 = v2929;

    // 0x1419ca787: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1419ca796: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1419ca7a5: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1419ca7b4: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1419ca7c3: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1419ca7d2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1419ca7f6: mov rcx, rdx
    rcx = v3026;

    // 0x1419ca7f9: mov rsi, rdx
    rsi = v3026;

    // 0x1419ca817: or rdi, rcx
    rdi = v3041;

    // 0x1419ca81d: mov rcx, rsi
    rcx = v3050;

    // 0x1419ca83e: or rdi, rax
    rdi = v3154;

    // 0x1419ca845: mov rax, r10
    rax = v2889;

    // 0x1419ca84b: imul rax, r11
    rax = v3181;

    // 0x1419ca85a: mov r11, r9
    r11 = v2844;

    // 0x1419ca85d: sub r11, rcx
    r11 = t2;

    // 0x1419ca868: sub edi, r8d
    rdi = t3;

    // 0x1419ca86b: mov edx, r8d
    rdx = t4;

    // 0x1419ca86e: mov r10, r8
    r10 = v2857;

    // 0x1419ca871: neg edx
    rdx = t5;

    // 0x1419ca873: and edi, r13d
    rdi = t6;

    // 0x1419ca876: mov r8, rax
    r8 = v3193;

    // 0x1419ca883: mov rcx, r10
    rcx = v3230;

    // 0x1419ca886: mov r15, r10
    r15 = v3230;

    // 0x1419ca88d: shr rcx, 0x18
    rcx = t7;

    // 0x1419ca899: setne bl
    rbx = t8;

    // 0x1419ca8a1: seta dl
    rdx = t9;

    // 0x1419ca8a4: add ecx, ebx
    rcx = t10;

    // 0x1419ca8a6: sub r8d, ecx
    r8 = t11;

    // 0x1419ca8a9: add r8d, edx
    r8 = t12;

    // 0x1419ca8ac: mov r10d, r8d
    r10 = t12;

    // 0x1419ca8af: shl r8, 0x18
    r8 = t13;

    // 0x1419ca8b3: or rdi, r8
    rdi = t14;

    // 0x1419ca8b6: mov r14d, ecx
    r14 = t10;

    // 0x1419ca8b9: neg r14d
    r14 = t15;

    // 0x1419ca8bc: and r10d, r13d
    r10 = t16;

    // 0x1419ca8c3: mov r8, r15
    r8 = v3269;

    // 0x1419ca8c6: shr r8, 0x30
    r8 = t17;

    // 0x1419ca8d7: setne r15b
    r15 = t18;

    // 0x1419ca8db: sete r9b
    r9 = t19;

    // 0x1419ca8df: and r9d, ebx
    r9 = t20;

    // 0x1419ca8e2: or r9d, r15d
    r9 = t21;

    // 0x1419ca8ea: seta bl
    rbx = t22;

    // 0x1419ca8ed: mov esi, edx
    rsi = t23;

    // 0x1419ca8ef: sub esi, ecx
    rsi = t24;

    // 0x1419ca8f9: sete cl
    rcx = t25;

    // 0x1419ca8fc: and ecx, edx
    rcx = t26;

    // 0x1419ca8fe: or ecx, ebx
    rcx = t27;

    // 0x1419ca900: add r9d, r8d
    r9 = t28;

    // 0x1419ca903: sub eax, r9d
    rax = t29;

    // 0x1419ca906: add eax, ecx
    rax = t30;

    // 0x1419ca908: shl rax, 0x30
    rax = t31;

    // 0x1419ca916: and rdi, r9
    rdi = t32;

    // 0x1419ca919: or rdi, rax
    rdi = t33;

    // 0x1419ca926: mov rsi, rdi
    rsi = v3545;

    // 0x1419ca929: xor rsi, rdx
    rsi = t34;

    // 0x1419ca92c: imul rsi, rdx
    rsi = t35;

    // 0x1419ca930: mov rcx, rsi
    rcx = v3563;

    // 0x1419ca933: shr rcx, 0x3c
    rcx = t36;

    // 0x1419ca937: mov rax, rsi
    rax = v3563;

    // 0x1419ca93a: shr rax, 0x20
    rax = t37;

    // 0x1419ca93e: shr rax, cl
    rax = t38;

    // 0x1419ca941: xor rax, rsi
    rax = t39;

    // 0x1419ca94e: mov r8, rdi
    r8 = v3545;

    // 0x1419ca951: mov r10, rdi
    r10 = v3545;

    // 0x1419ca954: xor r8, rsi
    r8 = t40;

    // 0x1419ca957: imul r8, rsi
    r8 = t41;

    // 0x1419ca95b: mov rcx, r8
    rcx = v3612;

    // 0x1419ca95e: shr rcx, 0x3c
    rcx = t42;

    // 0x1419ca962: mov rdi, r8
    rdi = v3612;

    // 0x1419ca965: shr rdi, 0x20
    rdi = t43;

    // 0x1419ca969: shr rdi, cl
    rdi = t44;

    // 0x1419ca96c: imul rax, rdx
    rax = t45;

    // 0x1419ca970: xor rdi, r8
    rdi = t46;

    // 0x1419ca973: imul rdi, rsi
    rdi = t47;

    // 0x1419ca977: xor rax, rdi
    rax = t48;

    // 0x1419ca986: xor rdx, rax
    rdx = t49;

    // 0x1419ca989: setne cl
    rcx = t50;

    // 0x1419ca9a1: mov rsi, r10
    rsi = v3603;

    // 0x1419ca9a4: xor rsi, rax
    rsi = t51;

    // 0x1419ca9a7: imul rsi, rax
    rsi = t52;

    // 0x1419ca9ab: mov rcx, rsi
    rcx = v3714;

    // 0x1419ca9ae: shr rcx, 0x3c
    rcx = t53;

    // 0x1419ca9b2: mov r8, rsi
    r8 = v3714;

    // 0x1419ca9b5: shr r8, 0x20
    r8 = t54;

    // 0x1419ca9b9: shr r8, cl
    r8 = t55;

    // 0x1419ca9bc: xor r8, rsi
    r8 = t56;

    // 0x1419ca9bf: imul r8, rax
    r8 = t57;

    // 0x1419ca9c3: xor r8, rdi
    r8 = t58;

    // 0x1419ca9d6: xor rcx, r8
    rcx = t59;

    // 0x1419ca9d9: setne al
    rax = t60;

    // 0x1419ca9e5: or rcx, rdx
    rcx = t61;

    // 0x1419ca9e8: sete al
    rax = t62;

    // 0x1419ca9f5: mov rsi, r10
    rsi = v3603;

    // 0x1419ca9f8: xor rsi, rdx
    rsi = t63;

    // 0x1419ca9fb: imul rsi, rdx
    rsi = t64;

    // 0x1419ca9ff: mov rcx, rsi
    rcx = v3828;

    // 0x1419caa02: shr rcx, 0x3c
    rcx = t65;

    // 0x1419caa06: mov r8, rsi
    r8 = v3828;

    // 0x1419caa09: shr r8, 0x20
    r8 = t66;

    // 0x1419caa0d: shr r8, cl
    r8 = t67;

    // 0x1419caa10: xor r8, rsi
    r8 = t68;

    // 0x1419caa13: imul r8, rdx
    r8 = t69;

    // 0x1419caa17: xor r8, rdi
    r8 = t70;

    // 0x1419caa29: setne dl
    rdx = t71;

    // 0x1419caa38: sete cl
    rcx = t72;

    // 0x1419caa3b: and ecx, eax
    rcx = t73;

    // 0x1419caa3d: imul r11, rcx
    r11 = t74;

    // 0x1419caa41: mov r8, rcx
    r8 = v3910;

    // 0x1419caa55: mov rax, rcx
    rax = v3927;

    // 0x1419caa58: mov rbx, rcx
    rbx = v3927;

    // 0x1419caa5b: sub rax, r11
    rax = t75;

    // 0x1419caa5e: add r11, r15
    r11 = t76;

    // 0x1419caa61: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2929;

    // 0x1419caa65: imul rax, rdi
    rax = v3939;

    // 0x1419caa69: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3026;

    // 0x1419caa74: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2844;

    // 0x1419caa78: mov ecx, esi
    rcx = t77;

    // 0x1419caa7a: and ecx, r13d
    rcx = t78;

    // 0x1419caa7d: lea eax, [rsi + 8]
    rax = t79;

    // 0x1419caa80: and eax, r13d
    rax = t80;

    // 0x1419caa83: mov rdx, rsi
    rdx = v3974;

    // 0x1419caa86: mov r11, rsi
    r11 = v3974;

    // 0x1419caa89: shr rdx, 0x18
    rdx = t81;

    // 0x1419caa8d: mov esi, edx
    rsi = t82;

    // 0x1419caa8f: and esi, r13d
    rsi = t83;

    // 0x1419caa94: adc edx, 0
    rdx = t84;

    // 0x1419caa97: mov ecx, edx
    rcx = t84;

    // 0x1419caa99: shl rdx, 0x18
    rdx = t85;

    // 0x1419caa9d: or rax, rdx
    rax = t86;

    // 0x1419caaa0: and ecx, r13d
    rcx = t87;

    // 0x1419caaa3: mov rdx, r11
    rdx = v4000;

    // 0x1419caaa6: shr rdx, 0x30
    rdx = t88;

    // 0x1419caaac: adc dx, 0
    rdx = t89;

    // 0x1419caab0: movzx ecx, dx
    rcx = t90;

    // 0x1419caab3: shl rcx, 0x30
    rcx = t91;

    // 0x1419caab7: and rax, r9
    rax = t92;

    // 0x1419caaba: sub rax, r15
    rax = t93;

    // 0x1419caabd: add rax, rcx
    rax = t94;

    // 0x1419caac0: imul rax, r8
    rax = t95;

    // 0x1419caac4: mov rcx, rbx
    rcx = v3937;

    // 0x1419caac7: sub rcx, rax
    rcx = t96;

    // 0x1419caaca: add rax, r15
    rax = t97;

    // 0x1419caacd: imul rcx, rdi
    rcx = v4126;

    // 0x1419caad1: mov r9, rdi
    r9 = v3955;

    // 0x1419caad4: mov r14, qword ptr [rbp - 0x50]
    r14 = v3230;

    // 0x1419caae6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2872;

    // 0x1419caaed: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2916;

    // 0x1419cab31: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2859;

    // 0x1419cab58: imul rax, r8
    rax = t98;

    // 0x1419cab5c: sub rsi, rax
    rsi = t99;

    // 0x1419cab69: add rcx, rsi
    rcx = t100;

    // 0x1419cab6c: mov r13, r15
    r13 = v3925;

    // 0x1419cab6f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3161;

    // 0x1419cab7d: imul rdx, r8
    rdx = t101;

    // 0x1419cab81: mov r15, rbx
    r15 = v3937;

    // 0x1419cab84: sub r15, rdx
    r15 = t102;

    // 0x1419cab87: add rdx, r13
    rdx = t103;

    // 0x1419cab8e: imul r15, r9
    r15 = v4332;

    // 0x1419cab92: sub r14, r13
    r14 = t104;

    // 0x1419cab95: imul r14, r8
    r14 = t105;

    // 0x1419caba0: mov r12, rbx
    r12 = v3937;

    // 0x1419caba3: sub r12, r14
    r12 = t106;

    // 0x1419caba6: add r14, r13
    r14 = t107;

    // 0x1419caba9: imul r12, r9
    r12 = v4388;

    // 0x1419cabad: imul r11, r8
    r11 = t108;

    // 0x1419cabb1: mov rsi, rbx
    rsi = v3937;

    // 0x1419cabb4: sub rsi, r11
    rsi = t109;

    // 0x1419cabb7: add r11, r13
    r11 = t110;

    // 0x1419cabbe: imul rsi, r9
    rsi = v4414;

    // 0x1419cabc6: imul r10, r8
    r10 = t111;

    // 0x1419cabca: mov rsi, rbx
    rsi = v3937;

    // 0x1419cabcd: sub rsi, r10
    rsi = t112;

    // 0x1419cabd0: add r10, r13
    r10 = t113;

    // 0x1419cabd7: imul rsi, r9
    rsi = v4462;

    // 0x1419cabdf: add r13, rax
    r13 = t114;

    // 0x1419cabe2: imul rcx, r9
    rcx = v4295;

    // 0x1419cabe6: add r13, rcx
    r13 = t115;

    // 0x1419cabfa: mov rsi, rdi
    rsi = v4163;

    // 0x1419cac1b: sub rbx, rax
    rbx = t116;

    // 0x1419cac1e: sub rbx, rcx
    rbx = t117;

    // 0x1419cac21: mov r10, rbx
    r10 = v4589;

    // 0x1419cac29: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2961;

    // 0x1419cac30: mov rsi, r11
    rsi = v4601;

    // 0x1419cac36: mov rdx, r11
    rdx = v4601;

    // 0x1419cac47: mov rdi, r8
    rdi = v4628;

    // 0x1419cac59: add rdi, rax
    rdi = v4641;

    // 0x1419cac63: mov rax, rcx
    rax = v4664;

    // 0x1419cac6a: add rax, rdi
    rax = v4656;

    // 0x1419cac6d: mov rsi, rdi
    rsi = v4656;

    // 0x1419cac8a: mov r13, rax
    r13 = v4677;

    // 0x1419cac90: add r13, r13
    r13 = v4707;

    // 0x1419cac93: add rax, rdi
    rax = v4703;

    // 0x1419cac96: mov r9, rax
    r9 = v4722;

    // 0x1419cac99: sub rax, r13
    rax = v4722;

    // 0x1419cacd6: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2916;

    // 0x1419cacdd: mov rdx, r10
    rdx = v4817;

    // 0x1419cacf7: mov rdi, rbx
    rdi = v4696;

    // 0x1419cad09: mov r11, qword ptr [rbp - 0x28]
    r11 = v2844;

    // 0x1419cad0d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4340;

    // 0x1419cad5b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4422;

    // 0x1419cad5f: mov r8, qword ptr [rbp - 0x80]
    r8 = v4441;

    // 0x1419cad63: mov rsi, qword ptr [r8 + rsi]
    rsi = v4875;

    // 0x1419cad6b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4470;

    // 0x1419cad6f: mov r8, qword ptr [rbp - 0x70]
    r8 = v4489;

    // 0x1419cad73: mov r9, qword ptr [r8 + rsi]
    r9 = v4875;

    // 0x1419cad8c: mov rax, qword ptr [rbp - 0xb8]
    rax = v4821;

    // 0x1419cadb6: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2929;

    // 0x1419cadba: imul rdx, rbx
    rdx = v5107;

    // 0x1419cadcf: mov rdx, r9
    rdx = v5018;

    // 0x1419cadd2: xor rdx, rax
    rdx = t118;

    // 0x1419cadd5: imul rdx, rax
    rdx = t119;

    // 0x1419cadd9: mov rcx, rdx
    rcx = v5151;

    // 0x1419caddc: shr rcx, 0x3c
    rcx = t120;

    // 0x1419cade0: mov r8, rdx
    r8 = v5151;

    // 0x1419cade3: shr r8, 0x20
    r8 = t121;

    // 0x1419cade7: shr r8, cl
    r8 = t122;

    // 0x1419cadf4: mov rdi, r9
    rdi = v5018;

    // 0x1419cadf7: mov r10, r9
    r10 = v5018;

    // 0x1419cadfa: xor rdi, rsi
    rdi = t123;

    // 0x1419cadfd: imul rdi, rsi
    rdi = t124;

    // 0x1419cae01: mov rcx, rdi
    rcx = v5193;

    // 0x1419cae04: shr rcx, 0x3c
    rcx = t125;

    // 0x1419cae08: mov r9, rdi
    r9 = v5193;

    // 0x1419cae0b: shr r9, 0x20
    r9 = t126;

    // 0x1419cae0f: shr r9, cl
    r9 = t127;

    // 0x1419cae12: xor r8, rdx
    r8 = t128;

    // 0x1419cae15: imul r8, rax
    r8 = t129;

    // 0x1419cae19: xor r9, rdi
    r9 = t130;

    // 0x1419cae1c: imul r9, rsi
    r9 = t131;

    // 0x1419cae20: xor r9, r8
    r9 = t132;

    // 0x1419cae2d: add rdi, r9
    rdi = t133;

    // 0x1419cae3a: mov rdx, r10
    rdx = v5184;

    // 0x1419cae3d: xor rdx, rax
    rdx = t134;

    // 0x1419cae40: imul rdx, rax
    rdx = t135;

    // 0x1419cae44: mov rcx, rdx
    rcx = v5272;

    // 0x1419cae47: shr rcx, 0x3c
    rcx = t136;

    // 0x1419cae4b: mov rsi, rdx
    rsi = v5272;

    // 0x1419cae4e: shr rsi, 0x20
    rsi = t137;

    // 0x1419cae52: shr rsi, cl
    rsi = t138;

    // 0x1419cae55: xor rsi, rdx
    rsi = t139;

    // 0x1419cae58: imul rsi, rax
    rsi = t140;

    // 0x1419cae5c: xor rsi, r8
    rsi = t141;

    // 0x1419cae69: xor rdx, rsi
    rdx = t142;

    // 0x1419cae76: mov rsi, r10
    rsi = v5184;

    // 0x1419cae7d: xor rsi, rax
    rsi = t143;

    // 0x1419cae80: imul rsi, rax
    rsi = t144;

    // 0x1419cae84: mov rcx, rsi
    rcx = v5350;

    // 0x1419cae87: shr rcx, 0x3c
    rcx = t145;

    // 0x1419cae8b: mov r9, rsi
    r9 = v5350;

    // 0x1419cae8e: shr r9, 0x20
    r9 = t146;

    // 0x1419cae92: shr r9, cl
    r9 = t147;

    // 0x1419cae95: xor r9, rsi
    r9 = t148;

    // 0x1419cae98: imul r9, rax
    r9 = t149;

    // 0x1419cae9c: xor r9, r8
    r9 = t150;

    // 0x1419caea9: xor rcx, r9
    rcx = t151;

    // 0x1419caeae: or rcx, rdx
    rcx = t152;

    // 0x1419caeb5: sete al
    rax = t153;

    // 0x1419caec2: mov rsi, r10
    rsi = v5184;

    // 0x1419caec5: xor rsi, rdx
    rsi = t154;

    // 0x1419caec8: imul rsi, rdx
    rsi = t155;

    // 0x1419caecc: mov rcx, rsi
    rcx = v5444;

    // 0x1419caecf: shr rcx, 0x3c
    rcx = t156;

    // 0x1419caed3: mov r9, rsi
    r9 = v5444;

    // 0x1419caed6: shr r9, 0x20
    r9 = t157;

    // 0x1419caeda: shr r9, cl
    r9 = t158;

    // 0x1419caedd: xor r9, rsi
    r9 = t159;

    // 0x1419caee0: imul r9, rdx
    r9 = t160;

    // 0x1419caee4: xor r9, r8
    r9 = t161;

    // 0x1419caef4: xor rcx, r9
    rcx = t162;

    // 0x1419caefe: sete r8b
    r8 = t163;

    // 0x1419caf0c: mov r9, qword ptr [rbp - 0x30]
    r9 = v3603;

    // 0x1419caf10: xor r9, rdx
    r9 = t164;

    // 0x1419caf13: imul r9, rdx
    r9 = t165;

    // 0x1419caf17: mov rcx, r9
    rcx = v5531;

    // 0x1419caf1a: shr rcx, 0x3c
    rcx = t166;

    // 0x1419caf1e: mov rsi, r9
    rsi = v5531;

    // 0x1419caf21: shr rsi, 0x20
    rsi = t167;

    // 0x1419caf25: shr rsi, cl
    rsi = t168;

    // 0x1419caf28: and r8d, eax
    r8 = t169;

    // 0x1419caf2f: xor rsi, r9
    rsi = t170;

    // 0x1419caf32: imul rsi, rdx
    rsi = t171;

    // 0x1419caf36: xor rsi, qword ptr [rbp - 0x38]
    rsi = t172;

    // 0x1419caf3a: imul rdi, r8
    rdi = t173;

    // 0x1419caf3e: sub rsi, rdi
    rsi = t174;

    // 0x1419caf4b: add rax, rsi
    rax = t175;

    // 0x1419caf58: mov r8, r11
    r8 = v4875;

    // 0x1419caf5b: xor r8, rsi
    r8 = t176;

    // 0x1419caf5e: imul r8, rsi
    r8 = t177;

    // 0x1419caf62: mov rcx, r8
    rcx = v5630;

    // 0x1419caf65: shr rcx, 0x3c
    rcx = t178;

    // 0x1419caf69: mov rdx, r8
    rdx = v5630;

    // 0x1419caf6c: shr rdx, 0x20
    rdx = t179;

    // 0x1419caf70: shr rdx, cl
    rdx = t180;

    // 0x1419caf73: imul rax, qword ptr [rbp - 0x98]
    rax = t181;

    // 0x1419caf7b: add rax, rdi
    rax = t182;

    // 0x1419caf7e: xor rdx, r8
    rdx = t183;

    // 0x1419caf81: imul rdx, rsi
    rdx = t184;

    // 0x1419caf8f: mov r8, r11
    r8 = v4875;

    // 0x1419caf92: xor r8, rdi
    r8 = t185;

    // 0x1419caf95: imul r8, rdi
    r8 = t186;

    // 0x1419caf99: mov rcx, r8
    rcx = v5693;

    // 0x1419caf9c: shr rcx, 0x3c
    rcx = t187;

    // 0x1419cafa0: mov rsi, r8
    rsi = v5693;

    // 0x1419cafa3: shr rsi, 0x20
    rsi = t188;

    // 0x1419cafa7: shr rsi, cl
    rsi = t189;

    // 0x1419cafaa: xor rsi, r8
    rsi = t190;

    // 0x1419cafad: imul rsi, rdi
    rsi = t191;

    // 0x1419cafb1: xor rdx, rsi
    rdx = t192;

    // 0x1419cafbe: mov r8, r11
    r8 = v4875;

    // 0x1419cafc1: xor r8, rdi
    r8 = t193;

    // 0x1419cafc4: imul r8, rdi
    r8 = t194;

    // 0x1419cafc8: mov rcx, r8
    rcx = v5751;

    // 0x1419cafcb: shr rcx, 0x3c
    rcx = t195;

    // 0x1419cafcf: mov r9, r8
    r9 = v5751;

    // 0x1419cafd2: shr r9, 0x20
    r9 = t196;

    // 0x1419cafd6: shr r9, cl
    r9 = t197;

    // 0x1419cafe3: xor rcx, rdx
    rcx = t198;

    // 0x1419cafe6: xor r9, r8
    r9 = t199;

    // 0x1419cafe9: imul r9, rdi
    r9 = t200;

    // 0x1419cafed: xor r9, rsi
    r9 = t201;

    // 0x1419caffa: xor rdx, r9
    rdx = t202;

    // 0x1419caffd: or rdx, rcx
    rdx = t203;

    // 0x1419cb00a: mov r8, r11
    r8 = v4875;

    // 0x1419cb00d: xor r8, rdi
    r8 = t204;

    // 0x1419cb010: imul r8, rdi
    r8 = t205;

    // 0x1419cb014: mov rcx, r8
    rcx = v5834;

    // 0x1419cb017: shr rcx, 0x3c
    rcx = t206;

    // 0x1419cb01b: mov r9, r8
    r9 = v5834;

    // 0x1419cb01e: shr r9, 0x20
    r9 = t207;

    // 0x1419cb022: shr r9, cl
    r9 = t208;

    // 0x1419cb025: xor r9, r8
    r9 = t209;

    // 0x1419cb028: imul r9, rdi
    r9 = t210;

    // 0x1419cb02c: xor r9, rsi
    r9 = t211;

    // 0x1419cb039: xor rcx, r9
    rcx = t212;

    // 0x1419cb03c: mov r15, qword ptr [rbp - 0x18]
    r15 = v2872;

    // 0x1419cb043: mov r10, rbx
    r10 = v5115;

    // 0x1419cb057: sub rdi, rax
    rdi = t213;

    // 0x1419cb05a: imul rdi, r8
    rdi = v5916;

    // 0x1419cb061: or rcx, rdx
    rcx = t214;

    // 0x1419cb064: sete r12b
    r12 = t215;

    // 0x1419cb072: mov r8, r11
    r8 = v4875;

    // 0x1419cb075: xor r8, rdx
    r8 = t216;

    // 0x1419cb078: imul r8, rdx
    r8 = t217;

    // 0x1419cb07c: mov rcx, r8
    rcx = v5955;

    // 0x1419cb07f: shr rcx, 0x3c
    rcx = t218;

    // 0x1419cb083: mov r9, r8
    r9 = v5955;

    // 0x1419cb086: shr r9, 0x20
    r9 = t219;

    // 0x1419cb08a: shr r9, cl
    r9 = t220;

    // 0x1419cb08d: and r12d, r10d
    r12 = t221;

    // 0x1419cb090: xor r9, r8
    r9 = t222;

    // 0x1419cb093: imul r9, rdx
    r9 = t223;

    // 0x1419cb097: xor r9, rsi
    r9 = t224;

    // 0x1419cb0a1: mov rcx, r9
    rcx = v6003;

    // 0x1419cb0a4: sub rcx, rax
    rcx = t225;

    // 0x1419cb0a7: sub rcx, rdi
    rcx = t226;

    // 0x1419cb0b4: add r9, rcx
    r9 = t227;

    // 0x1419cb0b7: imul r9, r12
    r9 = t228;

    // 0x1419cb0bb: lea rcx, [rdi + r9]
    rcx = t229;

    // 0x1419cb0c3: add rcx, rax
    rcx = t230;

    // 0x1419cb0d0: sub r10, rcx
    r10 = t231;

    // 0x1419cb0dd: mov r14, r11
    r14 = v4875;

    // 0x1419cb0e0: mov rdx, r11
    rdx = v4875;

    // 0x1419cb0e3: xor rdx, r8
    rdx = t232;

    // 0x1419cb0e6: imul rdx, r8
    rdx = t233;

    // 0x1419cb0ea: mov rcx, rdx
    rcx = v6097;

    // 0x1419cb0ed: shr rcx, 0x3c
    rcx = t234;

    // 0x1419cb0f1: mov rsi, rdx
    rsi = v6097;

    // 0x1419cb0f4: shr rsi, 0x20
    rsi = t235;

    // 0x1419cb0f8: shr rsi, cl
    rsi = t236;

    // 0x1419cb0fb: xor rsi, rdx
    rsi = t237;

    // 0x1419cb108: mov rbx, r14
    rbx = v6086;

    // 0x1419cb10b: xor rbx, r11
    rbx = t238;

    // 0x1419cb10e: imul rbx, r11
    rbx = t239;

    // 0x1419cb112: mov rcx, rbx
    rcx = v6144;

    // 0x1419cb115: shr rcx, 0x3c
    rcx = t240;

    // 0x1419cb119: mov rdx, rbx
    rdx = v6144;

    // 0x1419cb11c: shr rdx, 0x20
    rdx = t241;

    // 0x1419cb120: shr rdx, cl
    rdx = t242;

    // 0x1419cb123: imul rsi, r8
    rsi = t243;

    // 0x1419cb127: xor rdx, rbx
    rdx = t244;

    // 0x1419cb12a: imul rdx, r11
    rdx = t245;

    // 0x1419cb12e: xor rsi, rdx
    rsi = t246;

    // 0x1419cb13b: mov r11, r14
    r11 = v6086;

    // 0x1419cb13e: xor r11, r8
    r11 = t247;

    // 0x1419cb141: imul r11, r8
    r11 = t248;

    // 0x1419cb145: mov rcx, r11
    rcx = v6206;

    // 0x1419cb148: shr rcx, 0x3c
    rcx = t249;

    // 0x1419cb14c: mov rbx, r11
    rbx = v6206;

    // 0x1419cb14f: shr rbx, 0x20
    rbx = t250;

    // 0x1419cb153: shr rbx, cl
    rbx = t251;

    // 0x1419cb160: xor rcx, rsi
    rcx = t252;

    // 0x1419cb163: xor rbx, r11
    rbx = t253;

    // 0x1419cb166: imul rbx, r8
    rbx = t254;

    // 0x1419cb16a: xor rbx, rdx
    rbx = t255;

    // 0x1419cb177: xor rsi, rbx
    rsi = t256;

    // 0x1419cb17a: or rsi, rcx
    rsi = t257;

    // 0x1419cb187: mov r11, r14
    r11 = v6086;

    // 0x1419cb18a: xor r11, r8
    r11 = t258;

    // 0x1419cb18d: imul r11, r8
    r11 = t259;

    // 0x1419cb191: mov rcx, r11
    rcx = v6289;

    // 0x1419cb194: shr rcx, 0x3c
    rcx = t260;

    // 0x1419cb198: mov rbx, r11
    rbx = v6289;

    // 0x1419cb19b: shr rbx, 0x20
    rbx = t261;

    // 0x1419cb19f: shr rbx, cl
    rbx = t262;

    // 0x1419cb1a2: xor rbx, r11
    rbx = t263;

    // 0x1419cb1a5: imul rbx, r8
    rbx = t264;

    // 0x1419cb1a9: xor rbx, rdx
    rbx = t265;

    // 0x1419cb1b6: xor rcx, rbx
    rcx = t266;

    // 0x1419cb1bc: mov r15, qword ptr [rbp - 0x40]
    r15 = v4568;

    // 0x1419cb1d2: or rcx, rsi
    rcx = t267;

    // 0x1419cb1d5: sete r11b
    r11 = t268;

    // 0x1419cb1e3: mov r8, r14
    r8 = v6086;

    // 0x1419cb1e6: xor r8, rsi
    r8 = t269;

    // 0x1419cb1e9: imul r8, rsi
    r8 = t270;

    // 0x1419cb1ed: mov rcx, r8
    rcx = v6400;

    // 0x1419cb1f0: shr rcx, 0x3c
    rcx = t271;

    // 0x1419cb1f4: mov rbx, r8
    rbx = v6400;

    // 0x1419cb1f7: shr rbx, 0x20
    rbx = t272;

    // 0x1419cb1fb: shr rbx, cl
    rbx = t273;

    // 0x1419cb1fe: xor rbx, r8
    rbx = t274;

    // 0x1419cb201: imul rbx, rsi
    rbx = t275;

    // 0x1419cb205: xor rbx, rdx
    rbx = t276;

    // 0x1419cb20f: mov rcx, rbx
    rcx = v6440;

    // 0x1419cb212: sub rcx, rax
    rcx = t277;

    // 0x1419cb215: sub rcx, rdi
    rcx = t278;

    // 0x1419cb218: sub rcx, r9
    rcx = t279;

    // 0x1419cb21b: sub rcx, r10
    rcx = v6476;

    // 0x1419cb228: add rdx, rcx
    rdx = t280;

    // 0x1419cb236: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2961;

    // 0x1419cb23d: mov rcx, r11
    rcx = v6524;

    // 0x1419cb250: mov r14, qword ptr [rbp - 0x88]
    r14 = v3000;

    // 0x1419cb257: mov r8, r14
    r8 = v6545;

    // 0x1419cb25a: sub r8, r11
    r8 = v6547;

    // 0x1419cb25d: shr r14, 0x24
    r14 = t281;

    // 0x1419cb269: adc r14d, -1
    r14 = t282;

    // 0x1419cb26d: sub r14d, r11d
    r14 = t282;

    // 0x1419cb270: and r8, rsi
    r8 = t283;

    // 0x1419cb276: adc r14d, 0
    r14 = t284;

    // 0x1419cb27a: shl r14, 0x24
    r14 = t285;

    // 0x1419cb27e: or r14, r8
    r14 = t286;

    // 0x1419cb28b: mov r11, r14
    r11 = v6627;

    // 0x1419cb28e: xor r11, r8
    r11 = t287;

    // 0x1419cb291: imul r11, r8
    r11 = t288;

    // 0x1419cb295: mov rcx, r11
    rcx = v6645;

    // 0x1419cb298: shr rcx, 0x3c
    rcx = t289;

    // 0x1419cb29c: mov rsi, r11
    rsi = v6645;

    // 0x1419cb29f: shr rsi, 0x20
    rsi = t290;

    // 0x1419cb2a3: shr rsi, cl
    rsi = t291;

    // 0x1419cb2a6: xor rsi, r11
    rsi = t292;

    // 0x1419cb2a9: imul rsi, r8
    rsi = t293;

    // 0x1419cb2b7: mov r11, r14
    r11 = v6627;

    // 0x1419cb2ba: xor r11, r8
    r11 = t294;

    // 0x1419cb2bd: imul r11, r8
    r11 = t295;

    // 0x1419cb2c1: mov rcx, r11
    rcx = v6696;

    // 0x1419cb2c4: shr rcx, 0x3c
    rcx = t296;

    // 0x1419cb2c8: mov r13, r11
    r13 = v6696;

    // 0x1419cb2cb: shr r13, 0x20
    r13 = t297;

    // 0x1419cb2cf: shr r13, cl
    r13 = t298;

    // 0x1419cb2d2: xor r13, r11
    r13 = t299;

    // 0x1419cb2d5: imul r13, r8
    r13 = t300;

    // 0x1419cb2d9: xor rsi, r13
    rsi = t301;

    // 0x1419cb2e6: xor r8, rsi
    r8 = t302;

    // 0x1419cb2f3: mov r11, r14
    r11 = v6627;

    // 0x1419cb2f6: xor r11, rsi
    r11 = t303;

    // 0x1419cb2f9: imul r11, rsi
    r11 = t304;

    // 0x1419cb2fd: mov rcx, r11
    rcx = v6763;

    // 0x1419cb300: shr rcx, 0x3c
    rcx = t305;

    // 0x1419cb304: mov rbx, r11
    rbx = v6763;

    // 0x1419cb307: shr rbx, 0x20
    rbx = t306;

    // 0x1419cb30b: shr rbx, cl
    rbx = t307;

    // 0x1419cb30e: xor rbx, r11
    rbx = t308;

    // 0x1419cb311: imul rbx, rsi
    rbx = t309;

    // 0x1419cb315: xor rbx, r13
    rbx = t310;

    // 0x1419cb322: xor rcx, rbx
    rcx = t311;

    // 0x1419cb325: or rcx, r8
    rcx = t312;

    // 0x1419cb328: sete bl
    rbx = t313;

    // 0x1419cb32b: and bl, r15b
    rbx = t314;

    // 0x1419cb338: mov r8, r14
    r8 = v6627;

    // 0x1419cb33b: xor r8, rsi
    r8 = t315;

    // 0x1419cb33e: imul r8, rsi
    r8 = t316;

    // 0x1419cb342: mov rcx, r8
    rcx = v6846;

    // 0x1419cb345: shr rcx, 0x3c
    rcx = t317;

    // 0x1419cb349: mov r11, r8
    r11 = v6846;

    // 0x1419cb34c: shr r11, 0x20
    r11 = t318;

    // 0x1419cb350: shr r11, cl
    r11 = t319;

    // 0x1419cb353: xor r11, r8
    r11 = t320;

    // 0x1419cb356: imul r11, rsi
    r11 = t321;

    // 0x1419cb35a: xor r11, r13
    r11 = t322;

    // 0x1419cb36f: sete sil
    rsi = t323;

    // 0x1419cb378: mov r11, rsi
    r11 = v6909;

    // 0x1419cb385: xor r14, rsi
    r14 = t324;

    // 0x1419cb388: imul r14, rsi
    r14 = t325;

    // 0x1419cb38c: mov rcx, r14
    rcx = v6927;

    // 0x1419cb38f: shr rcx, 0x3c
    rcx = t326;

    // 0x1419cb393: mov r8, r14
    r8 = v6927;

    // 0x1419cb396: shr r8, 0x20
    r8 = t327;

    // 0x1419cb39a: shr r8, cl
    r8 = t328;

    // 0x1419cb39d: xor r8, r14
    r8 = t329;

    // 0x1419cb3a0: imul r8, rsi
    r8 = t330;

    // 0x1419cb3a4: xor r8, r13
    r8 = t331;

    // 0x1419cb3ab: mov rcx, r8
    rcx = v6967;

    // 0x1419cb3ae: sub rcx, rax
    rcx = t332;

    // 0x1419cb3b1: sub rcx, rdi
    rcx = t333;

    // 0x1419cb3b4: sub rcx, r9
    rcx = t334;

    // 0x1419cb3b7: sub rcx, r10
    rcx = v7003;

    // 0x1419cb3ba: sub rcx, rdx
    rcx = v7011;

    // 0x1419cb3c7: add rsi, rcx
    rsi = t335;

    // 0x1419cb3ca: add rax, qword ptr [rbp - 0xd0]
    rax = t336;

    // 0x1419cb3d1: add rax, qword ptr [rbp - 0x60]
    rax = t337;

    // 0x1419cb3d5: add rax, r10
    rax = v7045;

    // 0x1419cb3d8: add rax, rdx
    rax = v7053;

    // 0x1419cb3e5: add rcx, rax
    rcx = t338;

    // 0x1419cb3ec: mov r14, r11
    r14 = v6916;

    // 0x1419cb3ef: add rcx, rsi
    rcx = v7071;

    // 0x1419cb403: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2872;

    // 0x1419cb40a: mov rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x1419cb411: sub rax, r9
    rax = t339;

    // 0x1419cb41e: lea rdi, [rax + rdx]
    rdi = t340;

    // 0x1419cb422: imul rdi, qword ptr [rbp - 0x10]
    rdi = t341;

    // 0x1419cb427: sub rdx, rdi
    rdx = t342;

    // 0x1419cb42a: mov rsi, rdx
    rsi = v7133;

    // 0x1419cb42d: add rdx, rax
    rdx = t343;

    // 0x1419cb438: mov r8, qword ptr [rbp - 0x48]
    r8 = v5001;

    // 0x1419cb43c: shr r8, cl
    r8 = t344;

    // 0x1419cb43f: sub rsi, r9
    rsi = t345;

    // 0x1419cb442: add r8, rsi
    r8 = t346;

    // 0x1419cb445: imul r8, qword ptr [rbp - 0x98]
    r8 = t347;

    // 0x1419cb44d: mov r11, qword ptr [rbp - 0x50]
    r11 = v3230;

    // 0x1419cb451: add rsi, r11
    rsi = t348;

    // 0x1419cb454: sub rsi, r8
    rsi = t349;

    // 0x1419cb457: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5896;

    // 0x1419cb45b: imul rsi, rbx
    rsi = v7207;

    // 0x1419cb45f: mov r15, qword ptr [rbp - 0x30]
    r15 = v6502;

    // 0x1419cb463: mov rcx, r15
    rcx = v7221;

    // 0x1419cb466: or rcx, qword ptr [rbp - 0x20]
    rcx = v6356;

    // 0x1419cb46a: mov r13, rcx
    r13 = v7225;

    // 0x1419cb474: or r13, r12
    r13 = v5985;

    // 0x1419cb47b: mov r10, r14
    r10 = v7083;

    // 0x1419cb47e: or r10, r13
    r10 = v7245;

    // 0x1419cb481: sub rdx, r8
    rdx = t350;

    // 0x1419cb484: sub rdx, rsi
    rdx = t351;

    // 0x1419cb487: imul rdx, r10
    rdx = t352;

    // 0x1419cb48b: add rdi, r9
    rdi = t353;

    // 0x1419cb48e: add rdi, r8
    rdi = t354;

    // 0x1419cb491: add rdi, rsi
    rdi = t355;

    // 0x1419cb49e: add rsi, rdi
    rsi = t356;

    // 0x1419cb4a1: add rsi, rdx
    rsi = t357;

    // 0x1419cb4a8: or r12, rbx
    r12 = t358;

    // 0x1419cb4b2: or rcx, r12
    rcx = v7345;

    // 0x1419cb4b5: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3788;

    // 0x1419cb4bc: or rdx, rcx
    rdx = t359;

    // 0x1419cb4bf: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3679;

    // 0x1419cb4c6: or r13, qword ptr [rbp - 0x110]
    r13 = t360;

    // 0x1419cb4cd: or r13, rdx
    r13 = t361;

    // 0x1419cb4d7: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2974;

    // 0x1419cb4de: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2818;

    // 0x1419cb4e5: sub rsi, rdx
    rsi = t362;

    // 0x1419cb4ef: or r13, r14
    r13 = v7388;

    // 0x1419cb4f2: imul r13, rsi
    r13 = t363;

    // 0x1419cb503: or r12, r15
    r12 = v7451;

    // 0x1419cb506: or r12, r14
    r12 = v7458;

    // 0x1419cb513: imul rax, r12
    rax = v7472;

    // 0x1419cb524: imul rcx, qword ptr [rbp - 0x28]
    rcx = v2844;

    // 0x1419cb537: imul rax, r12
    rax = v7503;

    // 0x1419cb548: imul rcx, r11
    rcx = v7197;

    // 0x1419cb55a: imul rax, r12
    rax = v7534;

    // 0x1419cb56b: imul rcx, qword ptr [rbp - 0x58]
    rcx = v2859;

    // 0x1419cb574: mov r15, qword ptr [rbp - 0x48]
    r15 = v5001;

    // 0x1419cb578: mov ecx, r15d
    rcx = t364;

    // 0x1419cb57b: mov r14, qword ptr [rbp - 0x130]
    r14 = v2831;

    // 0x1419cb582: or ecx, r14d
    rcx = t365;

    // 0x1419cb585: lea eax, [r15 + r14]
    rax = t366;

    // 0x1419cb589: mov esi, eax
    rsi = t366;

    // 0x1419cb58b: sub eax, ecx
    rax = t367;

    // 0x1419cb58d: add r13, rdx
    r13 = t368;

    // 0x1419cb59a: and esi, ecx
    rsi = t369;

    // 0x1419cb59c: and eax, ecx
    rax = t370;

    // 0x1419cb5a4: mov rcx, r15
    rcx = v7565;

    // 0x1419cb5a7: shr rcx, 0x18
    rcx = t371;

    // 0x1419cb5ab: mov rbx, r14
    rbx = v7570;

    // 0x1419cb5b8: lea r8d, [rcx + rbx]
    r8 = t372;

    // 0x1419cb5bc: or ebx, ecx
    rbx = t373;

    // 0x1419cb5c3: seta r10b
    r10 = t374;

    // 0x1419cb5cb: seta dil
    rdi = t375;

    // 0x1419cb5cf: add r8d, r10d
    r8 = t376;

    // 0x1419cb5d2: mov esi, r8d
    rsi = t376;

    // 0x1419cb5d5: and esi, r11d
    rsi = t377;

    // 0x1419cb5d8: sub r8d, ebx
    r8 = t378;

    // 0x1419cb5db: sub r8d, edi
    r8 = t379;

    // 0x1419cb5de: and r11d, r8d
    r11 = t380;

    // 0x1419cb5e1: shl r8, 0x18
    r8 = t381;

    // 0x1419cb5e5: or rax, r8
    rax = t382;

    // 0x1419cb5ec: shr r15, 0x30
    r15 = t383;

    // 0x1419cb5f0: mov r8d, r15d
    r8 = t384;

    // 0x1419cb5f3: or r8d, r14d
    r8 = t384;

    // 0x1419cb5fb: seta dl
    rdx = t385;

    // 0x1419cb5fe: add ecx, r10d
    rcx = t386;

    // 0x1419cb60a: sete r9b
    r9 = t387;

    // 0x1419cb60e: and r9d, r10d
    r9 = t388;

    // 0x1419cb611: or r9d, edx
    r9 = t389;

    // 0x1419cb619: seta cl
    rcx = t390;

    // 0x1419cb61c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4516;

    // 0x1419cb623: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4793;

    // 0x1419cb62a: mov r10, qword ptr [rbp - 0x70]
    r10 = v5121;

    // 0x1419cb632: add ebx, edi
    rbx = t391;

    // 0x1419cb634: neg ebx
    rbx = t392;

    // 0x1419cb63e: sete dl
    rdx = t393;

    // 0x1419cb641: and edx, edi
    rdx = t394;

    // 0x1419cb643: or edx, ecx
    rdx = t395;

    // 0x1419cb645: add edx, r8d
    rdx = t396;

    // 0x1419cb648: add r15d, r14d
    r15 = t397;

    // 0x1419cb64b: add r15d, r9d
    r15 = t398;

    // 0x1419cb64e: sub r15d, edx
    r15 = t399;

    // 0x1419cb65b: and rax, rcx
    rax = t400;

    // 0x1419cb65e: shl r15, 0x30
    r15 = t401;

    // 0x1419cb662: or rax, r15
    rax = t402;

    // 0x1419cb66f: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2948;

    // 0x1419cb676: imul rcx, rdx
    rcx = t403;

    // 0x1419cb67a: sub rdx, rax
    rdx = t404;

    // 0x1419cb67d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7388;

    // 0x1419cb684: imul rdx, r9
    rdx = t405;

    // 0x1419cb688: sub rcx, rax
    rcx = t406;

    // 0x1419cb68b: add rax, rdx
    rax = t407;

    // 0x1419cb68e: sub rcx, rdx
    rcx = t408;

    // 0x1419cb691: mov r11, qword ptr [rbp - 0xd8]
    r11 = v7083;

    // 0x1419cb69c: add rcx, rax
    rcx = v8017;

    // 0x1419cb69f: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3026;

    // 0x1419cb6a6: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2961;

    // 0x1419cb6ad: sub rdx, rdi
    rdx = v8047;

    // 0x1419cb6b2: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5500;

    // 0x1419cb6b9: or rsi, qword ptr [rbp - 0x68]
    rsi = t409;

    // 0x1419cb6bd: mov r10, qword ptr [rbp - 0x120]
    r10 = v2673;

    // 0x1419cb6c4: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7085;

    // 0x1419cb6ce: mov r8, qword ptr [rbp - 0x60]
    r8 = v7326;

    // 0x1419cb6da: mov r8, qword ptr [rbp - 0x28]
    r8 = v7488;

    // 0x1419cb6e2: mov r8, qword ptr [rbp - 0x50]
    r8 = v7519;

    // 0x1419cb6ed: mov r8, qword ptr [rbp - 0x58]
    r8 = v7550;

    // 0x1419cb6ff: setne al
    rax = t410;

    // 0x1419cb702: mov r8, qword ptr [rbp - 0x98]
    r8 = v3921;

    // 0x1419cb709: or rax, r8
    rax = t411;

    // 0x1419cb710: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5051;

    // 0x1419cb714: mov rsi, rdi
    rsi = v8049;

    // 0x1419cb717: sub rdx, rdi
    rdx = v8179;

    // 0x1419cb71a: sub rdx, rax
    rdx = v8183;

    // 0x1419cb71d: imul rdx, qword ptr [rbp - 0x90]
    rdx = t412;

    // 0x1419cb725: add rdx, rax
    rdx = v8199;

    // 0x1419cb736: sub rax, rdx
    rax = t413;

    // 0x1419cb739: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6356;

    // 0x1419cb741: lea rcx, [rdx + rsi]
    rcx = v8203;

    // 0x1419cb745: add rcx, rax
    rcx = v8231;

    // 0x1419cb748: add rax, rdx
    rax = v8203;

    // 0x1419cb759: sub rdx, rax
    rdx = t414;

    // 0x1419cb75c: neg rax
    rax = t414;

    // 0x1419cb75f: mov r14, qword ptr [rbp - 0x30]
    r14 = v6502;

    // 0x1419cb767: add rcx, rax
    rcx = v8233;

    // 0x1419cb76a: sub rdx, rax
    rdx = v8255;

    // 0x1419cb771: add rdx, rcx
    rdx = v8277;

    // 0x1419cb785: imul rax, r12
    rax = v8316;

    // 0x1419cb796: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v2974;

    // 0x1419cb7af: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2987;

    // 0x1419cb7b6: imul rax, rcx
    rax = t415;

    // 0x1419cb7be: add rax, rcx
    rax = v8349;

    // 0x1419cb7d2: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3013;

    // 0x1419cb7d9: imul rax, rcx
    rax = t416;

    // 0x1419cb7dd: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5184;

    // 0x1419cb7e1: sub rcx, rdx
    rcx = t417;

    // 0x1419cb7e4: imul rcx, r9
    rcx = t418;

    // 0x1419cb7e8: sub rax, rdx
    rax = t419;

    // 0x1419cb7eb: add rdx, rcx
    rdx = t420;

    // 0x1419cb7ee: sub rax, rcx
    rax = t421;

    // 0x1419cb7f5: add rax, rdx
    rax = v8408;

    // 0x1419cb7ff: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2916;

    // 0x1419cb806: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6003;

    // 0x1419cb80d: sub rcx, r9
    rcx = t422;

    // 0x1419cb81a: add rax, rcx
    rax = t423;

    // 0x1419cb81d: imul rax, qword ptr [rbp - 0xe0]
    rax = t424;

    // 0x1419cb825: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4821;

    // 0x1419cb82c: sub rsi, rax
    rsi = t425;

    // 0x1419cb839: add rcx, rsi
    rcx = t426;

    // 0x1419cb84a: add rdx, qword ptr [rbp - 0xe8]
    rdx = t427;

    // 0x1419cb851: sub rsi, rcx
    rsi = v8475;

    // 0x1419cb854: add rdx, rsi
    rdx = t428;

    // 0x1419cb85b: add rsi, qword ptr [rbp - 0x40]
    rsi = t429;

    // 0x1419cb85f: sub rsi, rdx
    rsi = v8527;

    // 0x1419cb862: mov rdi, rsi
    rdi = v8535;

    // 0x1419cb86f: add rsi, rdi
    rsi = t430;

    // 0x1419cb872: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2792;

    // 0x1419cb87c: add rdi, rax
    rdi = t431;

    // 0x1419cb87f: add rdi, rcx
    rdi = v8565;

    // 0x1419cb882: add rdi, rdx
    rdi = v8573;

    // 0x1419cb88f: add rax, rdi
    rax = t432;

    // 0x1419cb896: add rax, rsi
    rax = v8591;

    // 0x1419cb8aa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5561;

    // 0x1419cb8ae: imul rax, rcx
    rax = t433;

    // 0x1419cb8bc: imul rdx, rcx
    rdx = t434;

    // 0x1419cb8ca: add rcx, rdx
    rcx = t435;

    // 0x1419cb8cd: imul rcx, r8
    rcx = t436;

    // 0x1419cb8d1: sub rdx, rcx
    rdx = t437;

    // 0x1419cb8de: add rsi, rdx
    rsi = t438;

    // 0x1419cb8e1: imul rsi, qword ptr [rbp - 0x38]
    rsi = v8660;

    // 0x1419cb8e6: sub rdx, rsi
    rdx = t439;

    // 0x1419cb8f3: add rdi, rdx
    rdi = t440;

    // 0x1419cb8f6: imul rdi, qword ptr [rbp - 0x18]
    rdi = t441;

    // 0x1419cb8fb: sub rdx, rdi
    rdx = t442;

    // 0x1419cb908: add r8, rdx
    r8 = t443;

    // 0x1419cb90f: add rax, r9
    rax = t444;

    // 0x1419cb912: add rax, rcx
    rax = t445;

    // 0x1419cb915: add rax, rsi
    rax = t446;

    // 0x1419cb918: add rax, rdi
    rax = t447;

    // 0x1419cb91b: add rax, r8
    rax = v8740;

    // 0x1419cb928: add rcx, rax
    rcx = t448;

    // 0x1419cb92b: add rcx, rbx
    rcx = t449;

    // 0x1419cb92e: mov r12, r10
    r12 = v8075;

    // 0x1419cb938: pop rbp
    rbp = v2057;

    // 0x1404429ce: mov rsp, r12
    rsp = v8774;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8090;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7594;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8114;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8127;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8039;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8297;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8332;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8359;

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
    rdx = v8428;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404429de: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t450;
    *(uint8_t*)0x7fff001fee4e = t451;
    *(uint8_t*)0x7fff001fee4d = t452;
    *(uint8_t*)0x7fff001fee4c = t453;
    *(uint8_t*)0x7fff001fee4b = t454;
    *(uint8_t*)0x7fff001fee4a = t455;
    *(uint8_t*)0x7fff001fee49 = t456;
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
    *(uint8_t*)0x7fff001fee77 = t457;
    *(uint8_t*)0x7fff001fee76 = t458;
    *(uint8_t*)0x7fff001fee75 = t459;
    *(uint8_t*)0x7fff001fee74 = t460;
    *(uint8_t*)0x7fff001fee73 = t461;
    *(uint8_t*)0x7fff001fee72 = t462;
    *(uint8_t*)0x7fff001fee71 = t463;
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
    *(uint8_t*)0x7fff001fee97 = t464;
    *(uint8_t*)0x7fff001fee96 = t465;
    *(uint8_t*)0x7fff001fee95 = t466;
    *(uint8_t*)0x7fff001fee94 = t467;
    *(uint8_t*)0x7fff001fee93 = t468;
    *(uint8_t*)0x7fff001fee92 = t469;
    *(uint8_t*)0x7fff001fee91 = t470;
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
    *(uint8_t*)0x7fff001feecf = t471;
    *(uint8_t*)0x7fff001feece = t472;
    *(uint8_t*)0x7fff001feecd = t473;
    *(uint8_t*)0x7fff001feecc = t474;
    *(uint8_t*)0x7fff001feecb = t475;
    *(uint8_t*)0x7fff001feeca = t476;
    *(uint8_t*)0x7fff001feec9 = t477;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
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
    *(uint8_t*)0x7fff001fef2f = t485;
    *(uint8_t*)0x7fff001fef2e = t486;
    *(uint8_t*)0x7fff001fef2d = t487;
    *(uint8_t*)0x7fff001fef2c = t488;
    *(uint8_t*)0x7fff001fef2b = t489;
    *(uint8_t*)0x7fff001fef2a = t490;
    *(uint8_t*)0x7fff001fef29 = t491;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t492;
    *(uint8_t*)0x7fff001fef3e = t493;
    *(uint8_t*)0x7fff001fef3d = t494;
    *(uint8_t*)0x7fff001fef3c = t495;
    *(uint8_t*)0x7fff001fef3b = t496;
    *(uint8_t*)0x7fff001fef3a = t497;
    *(uint8_t*)0x7fff001fef39 = t498;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t499;
    *(uint8_t*)0x7fff001fef46 = t500;
    *(uint8_t*)0x7fff001fef45 = t501;
    *(uint8_t*)0x7fff001fef44 = t502;
    *(uint8_t*)0x7fff001fef43 = t503;
    *(uint8_t*)0x7fff001fef42 = t504;
    *(uint8_t*)0x7fff001fef41 = t505;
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
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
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
    *(uint8_t*)0x7fff001fef97 = t513;
    *(uint8_t*)0x7fff001fef96 = t514;
    *(uint8_t*)0x7fff001fef95 = t515;
    *(uint8_t*)0x7fff001fef94 = t516;
    *(uint8_t*)0x7fff001fef93 = t517;
    *(uint8_t*)0x7fff001fef92 = t518;
    *(uint8_t*)0x7fff001fef91 = t519;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t520;
    *(uint8_t*)0x7fff001fef9e = t521;
    *(uint8_t*)0x7fff001fef9d = t522;
    *(uint8_t*)0x7fff001fef9c = t523;
    *(uint8_t*)0x7fff001fef9b = t524;
    *(uint8_t*)0x7fff001fef9a = t525;
    *(uint8_t*)0x7fff001fef99 = t526;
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
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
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

    // 0x1403c171b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14009b9ca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14009b9db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419ca6e7: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419ca6f6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x81;
    *(uint8_t*)0x7fff001fed66 = 0x75;
    *(uint8_t*)0x7fff001fed65 = 0x64;
    *(uint8_t*)0x7fff001fed64 = 0x82;
    *(uint8_t*)0x7fff001fed63 = 0x5e;
    *(uint8_t*)0x7fff001fed62 = 0xaa;
    *(uint8_t*)0x7fff001fed61 = 0x9d;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1419ca702: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t534;
    *(uint8_t*)0x7fff001feda6 = t535;
    *(uint8_t*)0x7fff001feda5 = t536;
    *(uint8_t*)0x7fff001feda4 = t537;
    *(uint8_t*)0x7fff001feda3 = t538;
    *(uint8_t*)0x7fff001feda2 = t539;
    *(uint8_t*)0x7fff001feda1 = t540;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1419ca70e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t541;
    *(uint8_t*)0x7fff001fed0e = t542;
    *(uint8_t*)0x7fff001fed0d = t543;
    *(uint8_t*)0x7fff001fed0c = t544;
    *(uint8_t*)0x7fff001fed0b = t545;
    *(uint8_t*)0x7fff001fed0a = t546;
    *(uint8_t*)0x7fff001fed09 = t547;
    *(uint64_t*)0x7fff001fed08 = v2818;

    // 0x1419ca71a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v2831;

    // 0x1419ca726: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t548;
    *(uint8_t*)0x7fff001fee0e = t549;
    *(uint8_t*)0x7fff001fee0d = t550;
    *(uint8_t*)0x7fff001fee0c = t551;
    *(uint8_t*)0x7fff001fee0b = t552;
    *(uint8_t*)0x7fff001fee0a = t553;
    *(uint8_t*)0x7fff001fee09 = t554;
    *(uint64_t*)0x7fff001fee08 = v2844;

    // 0x1419ca73a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2859;

    // 0x1419ca746: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2872;

    // 0x1419ca766: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x153da832a689020a;

    // 0x1419ca771: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2916;

    // 0x1419ca783: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2929;

    // 0x1419ca78f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t555;
    *(uint8_t*)0x7fff001fecfe = t556;
    *(uint8_t*)0x7fff001fecfd = t557;
    *(uint8_t*)0x7fff001fecfc = t558;
    *(uint8_t*)0x7fff001fecfb = t559;
    *(uint8_t*)0x7fff001fecfa = t560;
    *(uint8_t*)0x7fff001fecf9 = t561;
    *(uint64_t*)0x7fff001fecf8 = v2948;

    // 0x1419ca79e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2961;

    // 0x1419ca7ad: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t562;
    *(uint8_t*)0x7fff001fed76 = t563;
    *(uint8_t*)0x7fff001fed75 = t564;
    *(uint8_t*)0x7fff001fed74 = t565;
    *(uint8_t*)0x7fff001fed73 = t566;
    *(uint8_t*)0x7fff001fed72 = t567;
    *(uint8_t*)0x7fff001fed71 = t568;
    *(uint64_t*)0x7fff001fed70 = v2974;

    // 0x1419ca7bc: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t569;
    *(uint8_t*)0x7fff001fecf6 = t570;
    *(uint8_t*)0x7fff001fecf5 = t571;
    *(uint8_t*)0x7fff001fecf4 = t572;
    *(uint8_t*)0x7fff001fecf3 = t573;
    *(uint8_t*)0x7fff001fecf2 = t574;
    *(uint8_t*)0x7fff001fecf1 = t575;
    *(uint64_t*)0x7fff001fecf0 = v2987;

    // 0x1419ca7cb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t576;
    *(uint8_t*)0x7fff001fedae = t577;
    *(uint8_t*)0x7fff001fedad = t578;
    *(uint8_t*)0x7fff001fedac = t579;
    *(uint8_t*)0x7fff001fedab = t580;
    *(uint8_t*)0x7fff001fedaa = t581;
    *(uint8_t*)0x7fff001feda9 = t582;
    *(uint64_t*)0x7fff001feda8 = v3000;

    // 0x1419ca7da: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t583;
    *(uint8_t*)0x7fff001fecee = t584;
    *(uint8_t*)0x7fff001feced = t585;
    *(uint8_t*)0x7fff001fecec = t586;
    *(uint8_t*)0x7fff001feceb = t587;
    *(uint8_t*)0x7fff001fecea = t588;
    *(uint8_t*)0x7fff001fece9 = t589;
    *(uint64_t*)0x7fff001fece8 = v3013;

    // 0x1419ca7fc: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3026;

    // 0x1419ca80c: cmp edi, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x1419ca824: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419ca841: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3161;

    // 0x1419ca868: sub edi, r8d
    *(bytes<0>*)<sym> = t590;

    // 0x1419ca86b: mov edx, r8d
    *(bytes<0>*)<sym> = t591;

    // 0x1419ca871: neg edx
    *(bytes<0>*)<sym> = t592;

    // 0x1419ca873: and edi, r13d
    *(bytes<0>*)<sym> = t593;

    // 0x1419ca889: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t594;
    *(uint8_t*)0x7fff001fede6 = t595;
    *(uint8_t*)0x7fff001fede5 = t596;
    *(uint8_t*)0x7fff001fede4 = t597;
    *(uint8_t*)0x7fff001fede3 = t598;
    *(uint8_t*)0x7fff001fede2 = t599;
    *(uint8_t*)0x7fff001fede1 = t600;
    *(uint64_t*)0x7fff001fede0 = v3230;

    // 0x1419ca893: test edx, 0xffffff
    *(bytes<0>*)<sym> = t601;

    // 0x1419ca89e: cmp r9d, edi
    *(bytes<0>*)<sym> = t602;

    // 0x1419ca8a4: add ecx, ebx
    *(bytes<0>*)<sym> = t603;

    // 0x1419ca8a6: sub r8d, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x1419ca8a9: add r8d, edx
    *(bytes<0>*)<sym> = t605;

    // 0x1419ca8b9: neg r14d
    *(bytes<0>*)<sym> = t604;

    // 0x1419ca8bc: and r10d, r13d
    *(bytes<0>*)<sym> = t606;

    // 0x1419ca8d0: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t607;

    // 0x1419ca8df: and r9d, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x1419ca8e2: or r9d, r15d
    *(bytes<0>*)<sym> = t609;

    // 0x1419ca8e7: cmp esi, r10d
    *(bytes<0>*)<sym> = t610;

    // 0x1419ca8ed: mov esi, edx
    *(bytes<0>*)<sym> = t611;

    // 0x1419ca8ef: sub esi, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x1419ca8f3: test esi, 0xffffff
    *(bytes<0>*)<sym> = t613;

    // 0x1419ca8fc: and ecx, edx
    *(bytes<0>*)<sym> = t614;

    // 0x1419ca8fe: or ecx, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x1419ca900: add r9d, r8d
    *(bytes<0>*)<sym> = t616;

    // 0x1419ca903: sub eax, r9d
    *(bytes<0>*)<sym> = t617;

    // 0x1419ca906: add eax, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x1419ca98c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3679;

    // 0x1419ca99d: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t619;
    *(uint8_t*)0x7fff001fee06 = t620;
    *(uint8_t*)0x7fff001fee05 = t621;
    *(uint8_t*)0x7fff001fee04 = t622;
    *(uint8_t*)0x7fff001fee03 = t623;
    *(uint8_t*)0x7fff001fee02 = t624;
    *(uint8_t*)0x7fff001fee01 = t625;
    *(uint64_t*)0x7fff001fee00 = v3603;

    // 0x1419ca9c6: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t626;
    *(uint8_t*)0x7fff001fedfe = t627;
    *(uint8_t*)0x7fff001fedfd = t628;
    *(uint8_t*)0x7fff001fedfc = t629;
    *(uint8_t*)0x7fff001fedfb = t630;
    *(uint8_t*)0x7fff001fedfa = t631;
    *(uint8_t*)0x7fff001fedf9 = t632;
    *(uint64_t*)0x7fff001fedf8 = v3652;

    // 0x1419ca9dc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3788;

    // 0x1419caa26: cmp r8, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x1419caa2c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3892;

    // 0x1419caa3b: and ecx, eax
    *(bytes<0>*)<sym> = t634;

    // 0x1419caa70: mov qword ptr [rax + r11], rcx
    *(uint64_t*)0x7fff001fecd8 = v3961;

    // 0x1419caa78: mov ecx, esi
    *(bytes<0>*)<sym> = t635;

    // 0x1419caa7a: and ecx, r13d
    *(bytes<0>*)<sym> = t636;

    // 0x1419caa7d: lea eax, [rsi + 8]
    *(bytes<0>*)<sym> = t637;

    // 0x1419caa80: and eax, r13d
    *(bytes<0>*)<sym> = t638;

    // 0x1419caa8d: mov esi, edx
    *(bytes<0>*)<sym> = t639;

    // 0x1419caa8f: and esi, r13d
    *(bytes<0>*)<sym> = t640;

    // 0x1419caa92: cmp eax, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x1419caa94: adc edx, 0
    *(bytes<0>*)<sym> = t642;

    // 0x1419caaa0: and ecx, r13d
    *(bytes<0>*)<sym> = t643;

    // 0x1419caaaa: cmp ecx, esi
    *(bytes<0>*)<sym> = t644;

    // 0x1419caab0: movzx ecx, dx
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x1419caad8: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fecdf = t647;
    *(uint8_t*)0x7fff001fecde = t648;
    *(uint8_t*)0x7fff001fecdd = t649;
    *(uint8_t*)0x7fff001fecdc = t650;
    *(uint8_t*)0x7fff001fecdb = t651;
    *(uint8_t*)0x7fff001fecda = t652;
    *(uint8_t*)0x7fff001fecd9 = t653;
    *(uint64_t*)0x7fff001fecd8 = v4148;

    // 0x1419cab76: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t654;
    *(uint8_t*)0x7fff001fed9e = t655;
    *(uint8_t*)0x7fff001fed9d = t656;
    *(uint8_t*)0x7fff001fed9c = t657;
    *(uint8_t*)0x7fff001fed9b = t658;
    *(uint8_t*)0x7fff001fed9a = t659;
    *(uint8_t*)0x7fff001fed99 = t660;
    *(uint64_t*)0x7fff001fed98 = v3921;

    // 0x1419cab8a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t661;
    *(uint8_t*)0x7fff001fee26 = t662;
    *(uint8_t*)0x7fff001fee25 = t663;
    *(uint8_t*)0x7fff001fee24 = t664;
    *(uint8_t*)0x7fff001fee23 = t665;
    *(uint8_t*)0x7fff001fee22 = t666;
    *(uint8_t*)0x7fff001fee21 = t667;
    *(uint64_t*)0x7fff001fee20 = v4340;

    // 0x1419cab99: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x1419cabba: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t668;
    *(uint8_t*)0x7fff001fedee = t669;
    *(uint8_t*)0x7fff001feded = t670;
    *(uint8_t*)0x7fff001fedec = t671;
    *(uint8_t*)0x7fff001fedeb = t672;
    *(uint8_t*)0x7fff001fedea = t673;
    *(uint8_t*)0x7fff001fede9 = t674;
    *(uint64_t*)0x7fff001fede8 = v4422;

    // 0x1419cabc2: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t675;
    *(uint8_t*)0x7fff001fedb6 = t676;
    *(uint8_t*)0x7fff001fedb5 = t677;
    *(uint8_t*)0x7fff001fedb4 = t678;
    *(uint8_t*)0x7fff001fedb3 = t679;
    *(uint8_t*)0x7fff001fedb2 = t680;
    *(uint8_t*)0x7fff001fedb1 = t681;
    *(uint64_t*)0x7fff001fedb0 = v4441;

    // 0x1419cabd3: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t682;
    *(uint8_t*)0x7fff001fedbe = t683;
    *(uint8_t*)0x7fff001fedbd = t684;
    *(uint8_t*)0x7fff001fedbc = t685;
    *(uint8_t*)0x7fff001fedbb = t686;
    *(uint8_t*)0x7fff001fedba = t687;
    *(uint8_t*)0x7fff001fedb9 = t688;
    *(uint64_t*)0x7fff001fedb8 = v4470;

    // 0x1419cabdb: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t689;
    *(uint8_t*)0x7fff001fedc6 = t690;
    *(uint8_t*)0x7fff001fedc5 = t691;
    *(uint8_t*)0x7fff001fedc4 = t692;
    *(uint8_t*)0x7fff001fedc3 = t693;
    *(uint8_t*)0x7fff001fedc2 = t694;
    *(uint8_t*)0x7fff001fedc1 = t695;
    *(uint64_t*)0x7fff001fedc0 = v4489;

    // 0x1419cabe9: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t696;
    *(uint8_t*)0x7fff001fed2e = t697;
    *(uint8_t*)0x7fff001fed2d = t698;
    *(uint8_t*)0x7fff001fed2c = t699;
    *(uint8_t*)0x7fff001fed2b = t700;
    *(uint8_t*)0x7fff001fed2a = t701;
    *(uint8_t*)0x7fff001fed29 = t702;
    *(uint64_t*)0x7fff001fed28 = v4516;

    // 0x1419cabfd: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf0c7b46a7edeef11;

    // 0x1419cac00: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1419cac10: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf0c7b46a7edeef12;

    // 0x1419cac17: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4568;

    // 0x1419cac55: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4641;

    // 0x1419cacc1: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4793;

    // 0x1419cace3: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xfe;
    *(uint8_t*)0x7fff001fed7b = 0xbf;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xc2;
    *(uint64_t*)0x7fff001fed78 = v4821;

    // 0x1419cad01: cmp qword ptr [rbp - 0x68], rsi
    *(bytes<0>*)<sym> = v4641;

    // 0x1419cad11: mov qword ptr [r15 + rdx], r11
    *(uint8_t*)0x7fff001fecdf = t703;
    *(uint8_t*)0x7fff001fecde = t704;
    *(uint8_t*)0x7fff001fecdd = t705;
    *(uint8_t*)0x7fff001fecdc = t706;
    *(uint8_t*)0x7fff001fecdb = t707;
    *(uint8_t*)0x7fff001fecda = t708;
    *(uint8_t*)0x7fff001fecd9 = t709;
    *(uint64_t*)0x7fff001fecd8 = v4875;

    // 0x1419cad15: cmp rbx, rsi
    *(bytes<0>*)<sym> = v4696;

    // 0x1419cad1b: mov qword ptr [r12 + r14], r11
    *(uint8_t*)0x7fff001fecdf = t703;
    *(uint8_t*)0x7fff001fecde = t704;
    *(uint8_t*)0x7fff001fecdd = t705;
    *(uint8_t*)0x7fff001fecdc = t706;
    *(uint8_t*)0x7fff001fecdb = t707;
    *(uint8_t*)0x7fff001fecda = t708;
    *(uint8_t*)0x7fff001fecd9 = t709;
    *(uint64_t*)0x7fff001fecd8 = v4875;

    // 0x1419cad34: cmp rax, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419cad58: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419cad67: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t710;
    *(uint8_t*)0x7fff001fedee = t711;
    *(uint8_t*)0x7fff001feded = t712;
    *(uint8_t*)0x7fff001fedec = t713;
    *(uint8_t*)0x7fff001fedeb = t714;
    *(uint8_t*)0x7fff001fedea = t715;
    *(uint8_t*)0x7fff001fede9 = t716;
    *(uint64_t*)0x7fff001fede8 = v5001;

    // 0x1419cad88: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xe5;
    *(uint8_t*)0x7fff001fedb6 = 0xed;
    *(uint8_t*)0x7fff001fedb5 = 0x4c;
    *(uint8_t*)0x7fff001fedb4 = 0xf;
    *(uint8_t*)0x7fff001fedb3 = 0x95;
    *(uint8_t*)0x7fff001fedb2 = 0x73;
    *(uint8_t*)0x7fff001fedb1 = 0x40;
    *(uint64_t*)0x7fff001fedb0 = v5051;

    // 0x1419cadc1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe5;
    *(uint8_t*)0x7fff001fedc6 = 0xed;
    *(uint8_t*)0x7fff001fedc5 = 0x4c;
    *(uint8_t*)0x7fff001fedc4 = 0xf;
    *(uint8_t*)0x7fff001fedc3 = 0x95;
    *(uint8_t*)0x7fff001fedc2 = 0x73;
    *(uint8_t*)0x7fff001fedc1 = 0x40;
    *(uint64_t*)0x7fff001fedc0 = v5121;

    // 0x1419cae79: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t717;
    *(uint8_t*)0x7fff001fedbe = t718;
    *(uint8_t*)0x7fff001fedbd = t719;
    *(uint8_t*)0x7fff001fedbc = t720;
    *(uint8_t*)0x7fff001fedbb = t721;
    *(uint8_t*)0x7fff001fedba = t722;
    *(uint8_t*)0x7fff001fedb9 = t723;
    *(uint64_t*)0x7fff001fedb8 = v5184;

    // 0x1419caeb1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t724;
    *(uint8_t*)0x7fff001fedce = t725;
    *(uint8_t*)0x7fff001fedcd = t726;
    *(uint8_t*)0x7fff001fedcc = t727;
    *(uint8_t*)0x7fff001fedcb = t728;
    *(uint8_t*)0x7fff001fedca = t729;
    *(uint8_t*)0x7fff001fedc9 = t730;
    *(uint64_t*)0x7fff001fedc8 = v5413;

    // 0x1419caef7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t731;
    *(uint8_t*)0x7fff001fed3e = t732;
    *(uint8_t*)0x7fff001fed3d = t733;
    *(uint8_t*)0x7fff001fed3c = t734;
    *(uint8_t*)0x7fff001fed3b = t735;
    *(uint8_t*)0x7fff001fed3a = t736;
    *(uint8_t*)0x7fff001fed39 = t737;
    *(uint64_t*)0x7fff001fed38 = v5500;

    // 0x1419caf28: and r8d, eax
    *(bytes<0>*)<sym> = t738;

    // 0x1419caf2b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t739;
    *(uint8_t*)0x7fff001fee26 = t740;
    *(uint8_t*)0x7fff001fee25 = t741;
    *(uint8_t*)0x7fff001fee24 = t742;
    *(uint8_t*)0x7fff001fee23 = t743;
    *(uint8_t*)0x7fff001fee22 = t744;
    *(uint8_t*)0x7fff001fee21 = t745;
    *(uint64_t*)0x7fff001fee20 = v5561;

    // 0x1419cb049: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5896;

    // 0x1419cb08d: and r12d, r10d
    *(bytes<0>*)<sym> = t746;

    // 0x1419cb09a: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t747;
    *(uint8_t*)0x7fff001fed46 = t748;
    *(uint8_t*)0x7fff001fed45 = t749;
    *(uint8_t*)0x7fff001fed44 = t750;
    *(uint8_t*)0x7fff001fed43 = t751;
    *(uint8_t*)0x7fff001fed42 = t752;
    *(uint8_t*)0x7fff001fed41 = t753;
    *(uint64_t*)0x7fff001fed40 = v6003;

    // 0x1419cb0bf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t754;
    *(uint8_t*)0x7fff001fedd6 = t755;
    *(uint8_t*)0x7fff001fedd5 = t756;
    *(uint8_t*)0x7fff001fedd4 = t757;
    *(uint8_t*)0x7fff001fedd3 = t758;
    *(uint8_t*)0x7fff001fedd2 = t759;
    *(uint8_t*)0x7fff001fedd1 = t760;
    *(uint64_t*)0x7fff001fedd0 = v6053;

    // 0x1419cb1c7: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6356;

    // 0x1419cb208: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t761;
    *(uint8_t*)0x7fff001fed4e = t762;
    *(uint8_t*)0x7fff001fed4d = t763;
    *(uint8_t*)0x7fff001fed4c = t764;
    *(uint8_t*)0x7fff001fed4b = t765;
    *(uint8_t*)0x7fff001fed4a = t766;
    *(uint8_t*)0x7fff001fed49 = t767;
    *(uint64_t*)0x7fff001fed48 = v6440;

    // 0x1419cb22e: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6502;

    // 0x1419cb265: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1419cb269: adc r14d, -1
    *(bytes<0>*)<sym> = t768;

    // 0x1419cb273: cmp r8, rcx
    *(bytes<0>*)<sym> = v6596;

    // 0x1419cb276: adc r14d, 0
    *(bytes<0>*)<sym> = t769;

    // 0x1419cb367: cmp r11, rcx
    *(bytes<0>*)<sym> = t770;

    // 0x1419cb3a7: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t771;
    *(uint8_t*)0x7fff001fedf6 = t772;
    *(uint8_t*)0x7fff001fedf5 = t773;
    *(uint8_t*)0x7fff001fedf4 = t774;
    *(uint8_t*)0x7fff001fedf3 = t775;
    *(uint8_t*)0x7fff001fedf2 = t776;
    *(uint8_t*)0x7fff001fedf1 = t777;
    *(uint64_t*)0x7fff001fedf0 = v6967;

    // 0x1419cb3f2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t778;
    *(uint8_t*)0x7fff001fedae = t779;
    *(uint8_t*)0x7fff001fedad = t780;
    *(uint8_t*)0x7fff001fedac = t781;
    *(uint8_t*)0x7fff001fedab = t782;
    *(uint8_t*)0x7fff001fedaa = t783;
    *(uint8_t*)0x7fff001feda9 = t784;
    *(uint64_t*)0x7fff001feda8 = v7085;

    // 0x1419cb46d: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t785;
    *(uint8_t*)0x7fff001fed56 = t786;
    *(uint8_t*)0x7fff001fed55 = t787;
    *(uint8_t*)0x7fff001fed54 = t788;
    *(uint8_t*)0x7fff001fed53 = t789;
    *(uint8_t*)0x7fff001fed52 = t790;
    *(uint8_t*)0x7fff001fed51 = t791;
    *(uint64_t*)0x7fff001fed50 = v5985;

    // 0x1419cb477: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t792;
    *(uint8_t*)0x7fff001fee1e = t793;
    *(uint8_t*)0x7fff001fee1d = t794;
    *(uint8_t*)0x7fff001fee1c = t795;
    *(uint8_t*)0x7fff001fee1b = t789;
    *(uint8_t*)0x7fff001fee1a = t790;
    *(uint8_t*)0x7fff001fee19 = t791;
    *(uint64_t*)0x7fff001fee18 = v7245;

    // 0x1419cb4a4: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t796;
    *(uint8_t*)0x7fff001fedd6 = t797;
    *(uint8_t*)0x7fff001fedd5 = t798;
    *(uint8_t*)0x7fff001fedd4 = t799;
    *(uint8_t*)0x7fff001fedd3 = t800;
    *(uint8_t*)0x7fff001fedd2 = t801;
    *(uint8_t*)0x7fff001fedd1 = t802;
    *(uint64_t*)0x7fff001fedd0 = v7326;

    // 0x1419cb4ab: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t803;
    *(uint8_t*)0x7fff001feda6 = t804;
    *(uint8_t*)0x7fff001feda5 = t805;
    *(uint8_t*)0x7fff001feda4 = t806;
    *(uint8_t*)0x7fff001feda3 = t807;
    *(uint8_t*)0x7fff001feda2 = t808;
    *(uint8_t*)0x7fff001feda1 = t809;
    *(uint64_t*)0x7fff001feda0 = v7345;

    // 0x1419cb4d0: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t810;
    *(uint8_t*)0x7fff001fed86 = t811;
    *(uint8_t*)0x7fff001fed85 = t812;
    *(uint8_t*)0x7fff001fed84 = t813;
    *(uint8_t*)0x7fff001fed83 = t814;
    *(uint8_t*)0x7fff001fed82 = t815;
    *(uint8_t*)0x7fff001fed81 = t816;
    *(uint64_t*)0x7fff001fed80 = v7388;

    // 0x1419cb4e8: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7083;

    // 0x1419cb529: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t817;
    *(uint8_t*)0x7fff001fee0e = t818;
    *(uint8_t*)0x7fff001fee0d = t819;
    *(uint8_t*)0x7fff001fee0c = t820;
    *(uint8_t*)0x7fff001fee0b = t821;
    *(uint8_t*)0x7fff001fee0a = t822;
    *(uint8_t*)0x7fff001fee09 = t823;
    *(uint64_t*)0x7fff001fee08 = v7488;

    // 0x1419cb54c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t824;
    *(uint8_t*)0x7fff001fede6 = t825;
    *(uint8_t*)0x7fff001fede5 = t826;
    *(uint8_t*)0x7fff001fede4 = t827;
    *(uint8_t*)0x7fff001fede3 = t828;
    *(uint8_t*)0x7fff001fede2 = t829;
    *(uint8_t*)0x7fff001fede1 = t830;
    *(uint64_t*)0x7fff001fede0 = v7519;

    // 0x1419cb570: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v7550;

    // 0x1419cb578: mov ecx, r15d
    *(bytes<0>*)<sym> = t831;

    // 0x1419cb582: or ecx, r14d
    *(bytes<0>*)<sym> = t832;

    // 0x1419cb585: lea eax, [r15 + r14]
    *(bytes<0>*)<sym> = t833;

    // 0x1419cb58b: sub eax, ecx
    *(bytes<0>*)<sym> = t834;

    // 0x1419cb59a: and esi, ecx
    *(bytes<0>*)<sym> = t835;

    // 0x1419cb59c: and eax, ecx
    *(bytes<0>*)<sym> = t836;

    // 0x1419cb5b8: lea r8d, [rcx + rbx]
    *(bytes<0>*)<sym> = t837;

    // 0x1419cb5bc: or ebx, ecx
    *(bytes<0>*)<sym> = t838;

    // 0x1419cb5c1: cmp edi, esi
    *(bytes<0>*)<sym> = t839;

    // 0x1419cb5c9: cmp eax, esi
    *(bytes<0>*)<sym> = t840;

    // 0x1419cb5cf: add r8d, r10d
    *(bytes<0>*)<sym> = t841;

    // 0x1419cb5d5: and esi, r11d
    *(bytes<0>*)<sym> = t842;

    // 0x1419cb5d8: sub r8d, ebx
    *(bytes<0>*)<sym> = t843;

    // 0x1419cb5db: sub r8d, edi
    *(bytes<0>*)<sym> = t844;

    // 0x1419cb5de: and r11d, r8d
    *(bytes<0>*)<sym> = t845;

    // 0x1419cb5f0: mov r8d, r15d
    *(bytes<0>*)<sym> = t846;

    // 0x1419cb5f8: cmp r9d, esi
    *(bytes<0>*)<sym> = t847;

    // 0x1419cb5fe: add ecx, r10d
    *(bytes<0>*)<sym> = t848;

    // 0x1419cb604: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t849;

    // 0x1419cb60e: and r9d, r10d
    *(bytes<0>*)<sym> = t850;

    // 0x1419cb611: or r9d, edx
    *(bytes<0>*)<sym> = t851;

    // 0x1419cb616: cmp r11d, esi
    *(bytes<0>*)<sym> = t852;

    // 0x1419cb62e: mov qword ptr [rsi + rdx], r10
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v7865;

    // 0x1419cb632: add ebx, edi
    *(bytes<0>*)<sym> = t853;

    // 0x1419cb634: neg ebx
    *(bytes<0>*)<sym> = t854;

    // 0x1419cb638: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t855;

    // 0x1419cb641: and edx, edi
    *(bytes<0>*)<sym> = t856;

    // 0x1419cb643: or edx, ecx
    *(bytes<0>*)<sym> = t857;

    // 0x1419cb645: add edx, r8d
    *(bytes<0>*)<sym> = t858;

    // 0x1419cb648: add r15d, r14d
    *(bytes<0>*)<sym> = t846;

    // 0x1419cb64b: add r15d, r9d
    *(bytes<0>*)<sym> = t859;

    // 0x1419cb64e: sub r15d, edx
    *(bytes<0>*)<sym> = t860;

    // 0x1419cb6cb: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = t861;
    *(uint8_t*)0x7fff001fee46 = t862;
    *(uint8_t*)0x7fff001fee45 = t863;
    *(uint8_t*)0x7fff001fee44 = t864;
    *(uint8_t*)0x7fff001fee43 = t865;
    *(uint8_t*)0x7fff001fee42 = t866;
    *(uint8_t*)0x7fff001fee41 = t867;
    *(uint64_t*)0x7fff001fee40 = v8077;

    // 0x1419cb6d2: mov qword ptr [r10 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t868;
    *(uint8_t*)0x7fff001fee4e = t869;
    *(uint8_t*)0x7fff001fee4d = t870;
    *(uint8_t*)0x7fff001fee4c = t871;
    *(uint8_t*)0x7fff001fee4b = t872;
    *(uint8_t*)0x7fff001fee4a = t873;
    *(uint8_t*)0x7fff001fee49 = t874;
    *(uint64_t*)0x7fff001fee48 = v8090;

    // 0x1419cb6d6: mov qword ptr [r10 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t875;
    *(uint8_t*)0x7fff001fee76 = t876;
    *(uint8_t*)0x7fff001fee75 = t877;
    *(uint8_t*)0x7fff001fee74 = t878;
    *(uint8_t*)0x7fff001fee73 = t879;
    *(uint8_t*)0x7fff001fee72 = t880;
    *(uint8_t*)0x7fff001fee71 = t881;
    *(uint64_t*)0x7fff001fee70 = v7594;

    // 0x1419cb6de: mov qword ptr [r10 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t882;
    *(uint8_t*)0x7fff001fee96 = t883;
    *(uint8_t*)0x7fff001fee95 = t884;
    *(uint8_t*)0x7fff001fee94 = t885;
    *(uint8_t*)0x7fff001fee93 = t886;
    *(uint8_t*)0x7fff001fee92 = t887;
    *(uint8_t*)0x7fff001fee91 = t888;
    *(uint64_t*)0x7fff001fee90 = v8114;

    // 0x1419cb6e6: mov qword ptr [r10 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t889;
    *(uint8_t*)0x7fff001feece = t890;
    *(uint8_t*)0x7fff001feecd = t891;
    *(uint8_t*)0x7fff001feecc = t892;
    *(uint8_t*)0x7fff001feecb = t893;
    *(uint8_t*)0x7fff001feeca = t894;
    *(uint8_t*)0x7fff001feec9 = t895;
    *(uint64_t*)0x7fff001feec8 = v8127;

    // 0x1419cb6f1: mov qword ptr [r10 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8140;

    // 0x1419cb6f8: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t896;
    *(uint8_t*)0x7fff001fef2e = t897;
    *(uint8_t*)0x7fff001fef2d = t898;
    *(uint8_t*)0x7fff001fef2c = t899;
    *(uint8_t*)0x7fff001fef2b = t900;
    *(uint8_t*)0x7fff001fef2a = t901;
    *(uint8_t*)0x7fff001fef29 = t902;
    *(uint64_t*)0x7fff001fef28 = v8039;

    // 0x1419cb774: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t903;
    *(uint8_t*)0x7fff001fef36 = t904;
    *(uint8_t*)0x7fff001fef35 = t905;
    *(uint8_t*)0x7fff001fef34 = t906;
    *(uint8_t*)0x7fff001fef33 = t907;
    *(uint8_t*)0x7fff001fef32 = t908;
    *(uint8_t*)0x7fff001fef31 = t909;
    *(uint64_t*)0x7fff001fef30 = v8297;

    // 0x1419cb79e: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t910;
    *(uint8_t*)0x7fff001fef3e = t911;
    *(uint8_t*)0x7fff001fef3d = t912;
    *(uint8_t*)0x7fff001fef3c = t913;
    *(uint8_t*)0x7fff001fef3b = t914;
    *(uint8_t*)0x7fff001fef3a = t915;
    *(uint8_t*)0x7fff001fef39 = t916;
    *(uint64_t*)0x7fff001fef38 = v8332;

    // 0x1419cb7c1: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t917;
    *(uint8_t*)0x7fff001fef46 = t918;
    *(uint8_t*)0x7fff001fef45 = t919;
    *(uint8_t*)0x7fff001fef44 = t920;
    *(uint8_t*)0x7fff001fef43 = t921;
    *(uint8_t*)0x7fff001fef42 = t922;
    *(uint8_t*)0x7fff001fef41 = t923;
    *(uint64_t*)0x7fff001fef40 = v8359;

    // 0x1419cb7f8: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t924;
    *(uint8_t*)0x7fff001fefb6 = t925;
    *(uint8_t*)0x7fff001fefb5 = t926;
    *(uint8_t*)0x7fff001fefb4 = t927;
    *(uint8_t*)0x7fff001fefb3 = t928;
    *(uint8_t*)0x7fff001fefb2 = t929;
    *(uint8_t*)0x7fff001fefb1 = t930;
    *(uint64_t*)0x7fff001fefb0 = v8428;

    // 0x1419cb899: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t931;
    *(uint8_t*)0x7fff001fefde = t932;
    *(uint8_t*)0x7fff001fefdd = t933;
    *(uint8_t*)0x7fff001fefdc = t934;
    *(uint8_t*)0x7fff001fefdb = t935;
    *(uint8_t*)0x7fff001fefda = t936;
    *(uint8_t*)0x7fff001fefd9 = t937;
    *(uint64_t*)0x7fff001fefd8 = v8603;

    // 0x1404429d1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1404429d6;

    // 0x1404429de: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1404429e2;

    // 0xe5ed4c0f957340ae: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t938;
    *(uint8_t*)0xe5ed4c0f957340ae = t938;

    // 0xe5ed4c0f957340b0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t939;
    *(uint8_t*)0xe5ed4c0f957340ae = t939;

    // 0xe5ed4c0f957340b2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t940;
    *(uint8_t*)0xe5ed4c0f957340ae = t940;

    // 0xe5ed4c0f957340b4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t941;
    *(uint8_t*)0xe5ed4c0f957340ae = t941;

    // 0xe5ed4c0f957340b6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t942;
    *(uint8_t*)0xe5ed4c0f957340ae = t942;

    // 0xe5ed4c0f957340b8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t943;
    *(uint8_t*)0xe5ed4c0f957340ae = t943;

    // 0xe5ed4c0f957340ba: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t944;
    *(uint8_t*)0xe5ed4c0f957340ae = t944;

    // 0xe5ed4c0f957340bc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t945;
    *(uint8_t*)0xe5ed4c0f957340ae = t945;

    // 0xe5ed4c0f957340be: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t946;
    *(uint8_t*)0xe5ed4c0f957340ae = t946;

    // 0xe5ed4c0f957340c0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t947;
    *(uint8_t*)0xe5ed4c0f957340ae = t947;

    // 0xe5ed4c0f957340c2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t948;
    *(uint8_t*)0xe5ed4c0f957340ae = t948;

    // 0xe5ed4c0f957340c4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t949;
    *(uint8_t*)0xe5ed4c0f957340ae = t949;

    // 0xe5ed4c0f957340c6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t950;
    *(uint8_t*)0xe5ed4c0f957340ae = t950;

    // 0xe5ed4c0f957340c8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t951;
    *(uint8_t*)0xe5ed4c0f957340ae = t951;

    // 0xe5ed4c0f957340ca: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t952;
    *(uint8_t*)0xe5ed4c0f957340ae = t952;

    // 0xe5ed4c0f957340cc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t953;
    *(uint8_t*)0xe5ed4c0f957340ae = t953;

    // 0xe5ed4c0f957340ce: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t954;
    *(uint8_t*)0xe5ed4c0f957340ae = t954;

    // 0xe5ed4c0f957340d0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t955;
    *(uint8_t*)0xe5ed4c0f957340ae = t955;

    // 0xe5ed4c0f957340d2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t956;
    *(uint8_t*)0xe5ed4c0f957340ae = t956;

    // 0xe5ed4c0f957340d4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t957;
    *(uint8_t*)0xe5ed4c0f957340ae = t957;

    // 0xe5ed4c0f957340d6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t958;
    *(uint8_t*)0xe5ed4c0f957340ae = t958;

    // 0xe5ed4c0f957340d8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t959;
    *(uint8_t*)0xe5ed4c0f957340ae = t959;

    // 0xe5ed4c0f957340da: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t960;
    *(uint8_t*)0xe5ed4c0f957340ae = t960;

    // 0xe5ed4c0f957340dc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t961;
    *(uint8_t*)0xe5ed4c0f957340ae = t961;

    // 0xe5ed4c0f957340de: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t962;
    *(uint8_t*)0xe5ed4c0f957340ae = t962;

    // 0xe5ed4c0f957340e0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t963;
    *(uint8_t*)0xe5ed4c0f957340ae = t963;

    // 0xe5ed4c0f957340e2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t964;
    *(uint8_t*)0xe5ed4c0f957340ae = t964;

    // 0xe5ed4c0f957340e4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t965;
    *(uint8_t*)0xe5ed4c0f957340ae = t965;

    // 0xe5ed4c0f957340e6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t966;
    *(uint8_t*)0xe5ed4c0f957340ae = t966;

    // 0xe5ed4c0f957340e8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t967;
    *(uint8_t*)0xe5ed4c0f957340ae = t967;

    // 0xe5ed4c0f957340ea: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t968;
    *(uint8_t*)0xe5ed4c0f957340ae = t968;

    // 0xe5ed4c0f957340ec: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t969;
    *(uint8_t*)0xe5ed4c0f957340ae = t969;

    // 0xe5ed4c0f957340ee: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t970;
    *(uint8_t*)0xe5ed4c0f957340ae = t970;

    // 0xe5ed4c0f957340f0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t971;
    *(uint8_t*)0xe5ed4c0f957340ae = t971;

    // 0xe5ed4c0f957340f2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t972;
    *(uint8_t*)0xe5ed4c0f957340ae = t972;

    // 0xe5ed4c0f957340f4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t973;
    *(uint8_t*)0xe5ed4c0f957340ae = t973;

    // 0xe5ed4c0f957340f6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t974;
    *(uint8_t*)0xe5ed4c0f957340ae = t974;

    // 0xe5ed4c0f957340f8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t975;
    *(uint8_t*)0xe5ed4c0f957340ae = t975;

    // 0xe5ed4c0f957340fa: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t976;
    *(uint8_t*)0xe5ed4c0f957340ae = t976;

    // 0xe5ed4c0f957340fc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t977;
    *(uint8_t*)0xe5ed4c0f957340ae = t977;

    // 0xe5ed4c0f957340fe: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t978;
    *(uint8_t*)0xe5ed4c0f957340ae = t978;

    // 0xe5ed4c0f95734100: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t979;
    *(uint8_t*)0xe5ed4c0f957340ae = t979;

    // 0xe5ed4c0f95734102: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t980;
    *(uint8_t*)0xe5ed4c0f957340ae = t980;
```
