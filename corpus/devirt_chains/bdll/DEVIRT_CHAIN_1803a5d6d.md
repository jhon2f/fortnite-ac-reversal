# Devirtualized pseudocode — chain bdll_1803a5d6d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a5d6d` |
| seed | `0x50c910fe8a9e1586` |
| insns_emulated | `3509` |
| expected_insns | `978` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa16708e1671df9af` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 976 |
| raw mem_writes | 6097 |
| stmts after lifting | 2349 |
| constant-only writes before fold | 1065 |
| constant-only writes after fold  | 1065 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 520 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0xa16708e1671de6e7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x92fefbfbd57bda75
   rsp = 0x7fff001fef68
   rip = 0xa16708e1671df9b1
```

## CSE common sub-expressions

```
    t1 = (v2800 & v2798)
    t2 = (0xc0 + v2792)
    t3 = (v2809 & v2798)
    t4 = (v2818 >> 0x23)
    t5 = zext<?>(v2835)
    t6 = zext<?>(v2838)
    t7 = (v2839 << 0x23)
    t8 = (v2847 | v2811)
    t9 = (v3118 - v2854)
   t10 = (v2792 + v3274)
   t11 = (v3276 & v2798)
   t12 = zext<?>(v3293)
   t13 = (v3294 << 0x23)
   t14 = (v3436 | v3278)
   t15 = (v3450 - v3443)
   t16 = (v3496 - v3369)
   t17 = (v3506 - v3489)
   t18 = (v3516 + v3508)
   t19 = (v3489 + v3369)
   t20 = (v3530 + v3526)
   t21 = (v3498 - v3572)
   t22 = (v3587 + v3579)
   t23 = (v3572 + v3369)
   t24 = (v3601 + v3597)
   t25 = zext<?>(v3796)
   t26 = zext<?>(v3799)
   t27 = zext<?>(v3809)
   t28 = zext<?>(v3812)
   t29 = (v3820 >> 0x18)
   t30 = zext<?>(v3829)
   t31 = zext<?>(v3832)
   t32 = concat(0x0, ((v3856 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3864)
   t34 = (v3867 << 0x18)
   t35 = (v3813 | v3869)
   t36 = (v3883 >> 0x30)
   t37 = concat(0x0, ((v3904 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3908)
   t39 = zext<?>(v3916)
   t40 = (v3917 << 0x30)
   t41 = (v3876 & v3932)
   t42 = (v3934 | v3925)
   t43 = (v3950 - v3941)
   t44 = zext<?>(v4019)
   t45 = zext<?>(v4024)
   t46 = zext<?>(v4040)
   t47 = zext<?>(v4043)
   t48 = (v4044 << 0x18)
   t49 = (v4025 | v4054)
   t50 = zext<?>(v4068)
   t51 = zext<?>(v4088)
   t52 = concat(extract<63:16>(v4089), (extract<15:0>(v3885) + zext<?>(v4082)))
   t53 = zext<?>(v4100)
   t54 = (v4101 << 0x30)
   t55 = (v4061 & v4110)
   t56 = (v4112 | v4103)
   t57 = (v4126 - v4119)
   t58 = zext<?>(v4146)
   t59 = zext<?>(v4149)
   t60 = (v4157 >> 0x18)
   t61 = concat(0x0, ((v4177 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4185)
   t63 = (v4194 << 0x18)
   t64 = (v4150 | v4196)
   t65 = (v4210 >> 0x30)
   t66 = concat(0x0, ((v4231 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v4235)
   t68 = zext<?>(v4243)
   t69 = (v4244 << 0x30)
   t70 = (v4203 & v4110)
   t71 = (v4259 | v4252)
   t72 = (v4286 - v4266)
   t73 = zext<?>(v4311)
   t74 = zext<?>(v4316)
   t75 = zext<?>(v4332)
   t76 = (v4333 << 0x18)
   t77 = (v4317 | v4343)
   t78 = zext<?>(v4357)
   t79 = concat(extract<63:16>(v3885), (extract<15:0>(v3885) + zext<?>(v4367)))
   t80 = zext<?>(v4382)
   t81 = (v4383 << 0x30)
   t82 = (v4350 & v4110)
   t83 = (v4392 | v4385)
   t84 = (v4284 - v4399)
   t85 = (v5005 ^ v5003)
   t86 = (v5007 * v5003)
   t87 = (v5018 >> 0x3c)
   t88 = (v5027 >> 0x20)
   t89 = (v5029 >> (zext<64>(extract<7:0>(v5020)) & 0x3f))
   t90 = (v5036 ^ v5014)
   t91 = (v5052 ^ v5050)
   t92 = (v5054 * v5050)
   t93 = (v5065 >> 0x3c)
   t94 = (v5074 >> 0x20)
   t95 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
   t96 = (v5043 * v5003)
   t97 = (v5083 ^ v5061)
   t98 = (v5094 * v5050)
   t99 = (v5090 ^ v5101)
  t100 = (v5165 ^ v5158)
  t101 = concat(0x0, ((v5179 == 0) ? 0x1 : 0x0))
  t102 = (v5196 ^ v5194)
  t103 = (v5198 * v5194)
  t104 = (v5209 >> 0x3c)
  t105 = (v5218 >> 0x20)
  t106 = (v5220 >> (zext<64>(extract<7:0>(v5211)) & 0x3f))
  t107 = (v5227 ^ v5205)
  t108 = (v5234 * v5194)
  t109 = (v5241 ^ v5101)
  t110 = (v5252 ^ v5245)
  t111 = concat(0x0, ((v5266 == 0) ? 0x1 : 0x0))
  t112 = (v5283 ^ v5281)
  t113 = (v5285 * v5281)
  t114 = (v5296 >> 0x3c)
  t115 = (v5305 >> 0x20)
  t116 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
  t117 = (v5314 ^ v5292)
  t118 = (v5321 * v5281)
  t119 = (v5328 ^ v5101)
  t120 = (v5339 ^ v5332)
  t121 = concat(0x0, ((v5353 == 0) ? 0x1 : 0x0))
  t122 = (v5261 | v5174)
  t123 = (v5368 | v5348)
  t124 = concat(0x0, ((v5387 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v5393)
  t126 = (v5414 ^ v5412)
  t127 = (v5416 * v5412)
  t128 = (v5427 >> 0x3c)
  t129 = (v5436 >> 0x20)
  t130 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
  t131 = (v5445 ^ v5423)
  t132 = (v5452 * v5412)
  t133 = (v5459 ^ v5101)
  t134 = (v5481 - v4995)
  t135 = (v5483 - v5154)
  t136 = (v5499 + v5491)
  t137 = (v5501 * v5394)
  t138 = (v5552 ^ v5550)
  t139 = (v5554 * v5550)
  t140 = (v5565 >> 0x3c)
  t141 = (v5574 >> 0x20)
  t142 = (v5576 >> (zext<64>(extract<7:0>(v5567)) & 0x3f))
  t143 = (v5592 ^ v5590)
  t144 = (v5594 * v5590)
  t145 = (v5605 >> 0x3c)
  t146 = (v5614 >> 0x20)
  t147 = (v5616 >> (zext<64>(extract<7:0>(v5607)) & 0x3f))
  t148 = (v5583 ^ v5561)
  t149 = (v5630 * v5550)
  t150 = (v5623 ^ v5601)
  t151 = (v5641 * v5590)
  t152 = (v5648 ^ v5637)
  t153 = (v5659 ^ v5652)
  t154 = (v5670 ^ v5668)
  t155 = (v5672 * v5668)
  t156 = (v5683 >> 0x3c)
  t157 = (v5692 >> 0x20)
  t158 = (v5694 >> (zext<64>(extract<7:0>(v5685)) & 0x3f))
  t159 = (v5701 ^ v5679)
  t160 = (v5708 * v5668)
  t161 = (v5715 ^ v5637)
  t162 = (v5726 ^ v5719)
  t163 = (v5737 ^ v5735)
  t164 = (v5739 * v5735)
  t165 = (v5750 >> 0x3c)
  t166 = (v5759 >> 0x20)
  t167 = (v5761 >> (zext<64>(extract<7:0>(v5752)) & 0x3f))
  t168 = (v5728 | v5661)
  t169 = (v5768 ^ v5746)
  t170 = (v5782 * v5735)
  t171 = (v5789 ^ v5637)
  t172 = (v5800 ^ v5793)
  t173 = (v5154 + v5509)
  t174 = (v5818 + v4995)
  t175 = (v5828 - v5820)
  t176 = (v5802 | v5775)
  t177 = concat(0x0, ((v5858 == 1) ? 0x1 : 0x0))
  t178 = (v2792 ^ v5862)
  t179 = (v5864 * v5862)
  t180 = (v5875 >> 0x3c)
  t181 = (v5884 >> 0x20)
  t182 = (v5886 >> (zext<64>(extract<7:0>(v5877)) & 0x3f))
  t183 = zext<?>(v5900)
  t184 = (v5893 ^ v5871)
  t185 = (v5919 * v5862)
  t186 = (v5926 ^ v5637)
  t187 = (v5937 - v4995)
  t188 = (v5939 - v5154)
  t189 = (v5947 - v5509)
  t190 = (v5955 - v5840)
  t191 = (v5971 + v5963)
  t192 = (v5820 + v3304)
  t193 = (v5981 + v5840)
  t194 = (v5973 * v5901)
  t195 = (v5989 + v5997)
  t196 = zext<?>(v6022)
  t197 = zext<?>(v6025)
  t198 = zext<?>(v6033)
  t199 = zext<?>(v6042)
  t200 = zext<?>(v6047)
  t201 = zext<?>(v6055)
  t202 = zext<?>(v6064)
  t203 = zext<?>(v6067)
  t204 = zext<?>(v6076)
  t205 = (v6086 >> 0x18)
  t206 = (v6095 >> 0x17)
  t207 = zext<?>(v6104)
  t208 = concat(0x0, ((v6121 == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, (((~(v6138) & ~(v6142)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v6146)
  t211 = zext<?>(v6157)
  t212 = zext<?>(v6162)
  t213 = zext<?>(v6170)
  t214 = zext<?>(v6179)
  t215 = zext<?>(v6188)
  t216 = (v6180 << 0x18)
  t217 = (v6077 | v6196)
  t218 = (v6210 >> 0x30)
  t219 = (v6219 >> 0x2f)
  t220 = zext<?>(v6228)
  t221 = concat(0x0, ((v6248 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v6252)
  t223 = concat(0x0, ((v6269 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v6277)
  t225 = concat(0x0, (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v6302)
  t227 = zext<?>(v6311)
  t228 = concat(0x0, ((v6332 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v6336)
  t230 = zext<?>(v6344)
  t231 = zext<?>(v6352)
  t232 = zext<?>(v6360)
  t233 = zext<?>(v6369)
  t234 = (v6203 & v6378)
  t235 = zext<?>(v6387)
  t236 = (v6388 << 0x30)
  t237 = (v6380 | v6396)
  t238 = (v6463 | v5141)
  t239 = (v6472 | v5844)
  t240 = (v6523 * v6525)
  t241 = (v6525 - v6403)
  t242 = (v6531 * v6505)
  t243 = (v6527 - v6403)
  t244 = (v6543 - v6539)
  t245 = (v6551 * v6559)
  t246 = (v6561 + v6539)
  t247 = (v6565 + v6403)
  t248 = (v6585 & v6581)
  t249 = (v6587 - v6594)
  t250 = (v6621 + v6594)
  t251 = (v6633 - v6625)
  t252 = (v6635 * v6465)
  t253 = (v6647 - v6625)
  t254 = (v6649 - v6643)
  t255 = (v6643 + v6625)
  t256 = (v6673 | v5844)
  t257 = (v6657 * v6675)
  t258 = (v6665 + v6693)
  t259 = (v6725 - v6727)
  t260 = (v6729 + v6718)
  t261 = (v6745 + v6737)
  t262 = (v6755 + v6727)
  t263 = (v6769 & v6767)
  t264 = (v6771 + v6771)
  t265 = (v6767 + v6020)
  t266 = (v6786 - v6778)
  t267 = (v6806 & v6804)
  t268 = (v6794 & v6804)
  t269 = (v6796 & v6804)
  t270 = (v6829 - v6759)
  t271 = (v6831 * v6465)
  t272 = (v6854 >> 0x25)
  t273 = (v6863 >> 0x24)
  t274 = zext<?>(v6872)
  t275 = concat(0x0, (((~(v6889) & ~(v6893)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v6907)
  t277 = (0x32f61 + (v6923 + v6925))
  t278 = zext<?>(v6966)
  t279 = zext<?>(v6975)
  t280 = zext<?>(v6984)
  t281 = (v6985 << 0x25)
  t282 = (v6993 | v6822)
  t283 = concat(extract<63:8>(v6908), 0x0)
  t284 = concat(extract<63:8>(v6908), 0x3c)
  t285 = (v6020 - v7000)
  t286 = (v7034 * v7027)
  t287 = (v7046 * v7000)
  t288 = (v7042 + v7000)
  t289 = (v7000 - v6759)
  t290 = (v7060 - v7068)
  t291 = (v7048 - v6759)
  t292 = (v7078 - v7068)
  t293 = (v7068 + v6759)
  t294 = (v7086 - v7104)
  t295 = (v7094 + v7104)
  t296 = (v7108 * v7025)
  t297 = (v7116 + v7124)
  t298 = (v7158 * v7160)
  t299 = (v7160 - v7166)
  t300 = (v7168 * v6505)
  t301 = (v7162 - v7166)
  t302 = (v7166 + v7176)
  t303 = (v7180 - v7176)
  t304 = (v7196 * v7025)
  t305 = (v7204 + v7188)
  t306 = (v7322 * v7025)
  t307 = (v7330 + v7312)
  t308 = (v7353 | v5355)
  t309 = (v7362 | v7355)
  t310 = (v7371 | v6675)
  t311 = (v7387 * v7385)
  t312 = (v7393 + v7389)
  t313 = (v7395 * v3412)
  t314 = (v7470 - v7446)
  t315 = (v7472 - v7466)
  t316 = (v7490 + v7488)
  t317 = (v7492 * v7500)
  t318 = (v5930 - v7446)
  t319 = (v7506 - v7466)
  t320 = (v7514 - v7502)
  t321 = (v7530 + v7522)
  t322 = (v7548 + v7502)
  t323 = (v7564 + v7556)
  t324 = (v7532 * v7025)
  t325 = (v7566 + v7574)
  t326 = (v7669 * v7500)
  t327 = (v7659 - v7677)
  t328 = (v7689 + v7681)
  t329 = (v7681 - v7699)
  t330 = (v7703 + v7711)
  t331 = (v7713 * v7025)
  t332 = (v7741 + v7677)
  t333 = (v7749 + v7699)
  t334 = (v7757 + v7721)
  t335 = (v7773 + v7765)
  t336 = (v7775 + v6927)
  t337 = (v8019 * v8017)
  t338 = (v8025 >> 0x20)
  t339 = (v8034 >> 0x3c)
  t340 = (v8027 >> (zext<64>(extract<7:0>(v8036)) & 0x3f))
  t341 = (v8043 ^ v8021)
  t342 = (v8054 * v8017)
  t343 = (v8063 ^ v8001)
  t344 = (v8061 * v8067)
  t345 = (v8052 ^ v8001)
  t346 = (v8097 ^ v8093)
  t347 = (v8050 * v8067)
  t348 = (v8009 ^ v8001)
  t349 = (v8115 ^ v8111)
  t350 = (v8007 * v8067)
  t351 = (v8129 ^ v8005)
  t352 = (v8015 * v8067)
  t353 = -(v8140)
  t354 = (v8156 * v8067)
  t355 = -(v8158)
  t356 = (v8174 * v8067)
  t357 = -(v8176)
  t358 = (v8013 * v8067)
  t359 = -(v8192)
  t360 = (v8011 * v8067)
  t361 = (v8212 - v8208)
  t362 = extract<63:56>(v2059)
  t363 = extract<55:48>(v2059)
  t364 = extract<47:40>(v2059)
  t365 = extract<39:32>(v2059)
  t366 = extract<31:24>(v2059)
  t367 = extract<23:16>(v2059)
  t368 = extract<15:8>(v2059)
  t369 = extract<63:56>(v2050)
  t370 = extract<55:48>(v2050)
  t371 = extract<47:40>(v2050)
  t372 = extract<39:32>(v2050)
  t373 = extract<31:24>(v2050)
  t374 = extract<23:16>(v2050)
  t375 = extract<15:8>(v2050)
  t376 = extract<63:56>(v2056)
  t377 = extract<55:48>(v2056)
  t378 = extract<47:40>(v2056)
  t379 = extract<39:32>(v2056)
  t380 = extract<31:24>(v2056)
  t381 = extract<23:16>(v2056)
  t382 = extract<15:8>(v2056)
  t383 = extract<63:56>(v2048)
  t384 = extract<55:48>(v2048)
  t385 = extract<47:40>(v2048)
  t386 = extract<39:32>(v2048)
  t387 = extract<31:24>(v2048)
  t388 = extract<23:16>(v2048)
  t389 = extract<15:8>(v2048)
  t390 = extract<63:56>(v2049)
  t391 = extract<55:48>(v2049)
  t392 = extract<47:40>(v2049)
  t393 = extract<39:32>(v2049)
  t394 = extract<31:24>(v2049)
  t395 = extract<23:16>(v2049)
  t396 = extract<15:8>(v2049)
  t397 = extract<63:56>(v2055)
  t398 = extract<55:48>(v2055)
  t399 = extract<47:40>(v2055)
  t400 = extract<39:32>(v2055)
  t401 = extract<31:24>(v2055)
  t402 = extract<23:16>(v2055)
  t403 = extract<15:8>(v2055)
  t404 = extract<63:56>(v2054)
  t405 = extract<55:48>(v2054)
  t406 = extract<47:40>(v2054)
  t407 = extract<39:32>(v2054)
  t408 = extract<31:24>(v2054)
  t409 = extract<23:16>(v2054)
  t410 = extract<15:8>(v2054)
  t411 = extract<63:56>(v2051)
  t412 = extract<55:48>(v2051)
  t413 = extract<47:40>(v2051)
  t414 = extract<39:32>(v2051)
  t415 = extract<31:24>(v2051)
  t416 = extract<23:16>(v2051)
  t417 = extract<15:8>(v2051)
  t418 = extract<63:56>(v2247)
  t419 = extract<55:48>(v2247)
  t420 = extract<47:40>(v2247)
  t421 = extract<39:32>(v2247)
  t422 = extract<31:24>(v2247)
  t423 = extract<23:16>(v2247)
  t424 = extract<15:8>(v2247)
  t425 = extract<63:56>(v2058)
  t426 = extract<55:48>(v2058)
  t427 = extract<47:40>(v2058)
  t428 = extract<39:32>(v2058)
  t429 = extract<31:24>(v2058)
  t430 = extract<23:16>(v2058)
  t431 = extract<15:8>(v2058)
  t432 = extract<63:56>(v2053)
  t433 = extract<55:48>(v2053)
  t434 = extract<47:40>(v2053)
  t435 = extract<39:32>(v2053)
  t436 = extract<31:24>(v2053)
  t437 = extract<23:16>(v2053)
  t438 = extract<15:8>(v2053)
  t439 = extract<63:56>(v2057)
  t440 = extract<55:48>(v2057)
  t441 = extract<47:40>(v2057)
  t442 = extract<39:32>(v2057)
  t443 = extract<31:24>(v2057)
  t444 = extract<23:16>(v2057)
  t445 = extract<15:8>(v2057)
  t446 = (v2811 - v2802)
  t447 = extract<31:0>(v2820)
  t448 = (v2835 + zext<?>(v2829))
  t449 = (v3278 - v3274)
  t450 = (extract<31:0>(v2820) + zext<?>(v3287))
  t451 = extract<63:56>(v3317)
  t452 = extract<55:48>(v3317)
  t453 = extract<47:40>(v3317)
  t454 = extract<39:32>(v3317)
  t455 = extract<31:24>(v3317)
  t456 = extract<23:16>(v3317)
  t457 = extract<15:8>(v3317)
  t458 = extract<63:56>(v3330)
  t459 = extract<55:48>(v3330)
  t460 = extract<47:40>(v3330)
  t461 = extract<39:32>(v3330)
  t462 = extract<31:24>(v3330)
  t463 = extract<23:16>(v3330)
  t464 = extract<15:8>(v3330)
  t465 = extract<63:56>(v3343)
  t466 = extract<55:48>(v3343)
  t467 = extract<47:40>(v3343)
  t468 = extract<39:32>(v3343)
  t469 = extract<31:24>(v3343)
  t470 = extract<23:16>(v3343)
  t471 = extract<15:8>(v3343)
  t472 = extract<63:56>(v3356)
  t473 = extract<55:48>(v3356)
  t474 = extract<47:40>(v3356)
  t475 = extract<39:32>(v3356)
  t476 = extract<31:24>(v3356)
  t477 = extract<23:16>(v3356)
  t478 = extract<15:8>(v3356)
  t479 = extract<63:56>(v3373)
  t480 = extract<55:48>(v3373)
  t481 = extract<47:40>(v3373)
  t482 = extract<39:32>(v3373)
  t483 = extract<31:24>(v3373)
  t484 = extract<23:16>(v3373)
  t485 = extract<15:8>(v3373)
  t486 = extract<63:56>(v3399)
  t487 = extract<55:48>(v3399)
  t488 = extract<47:40>(v3399)
  t489 = extract<39:32>(v3399)
  t490 = extract<31:24>(v3399)
  t491 = extract<23:16>(v3399)
  t492 = extract<15:8>(v3399)
  t493 = extract<63:56>(v3412)
  t494 = extract<55:48>(v3412)
  t495 = extract<47:40>(v3412)
  t496 = extract<39:32>(v3412)
  t497 = extract<31:24>(v3412)
  t498 = extract<23:16>(v3412)
  t499 = extract<15:8>(v3412)
  t500 = extract<63:56>(v3369)
  t501 = extract<55:48>(v3369)
  t502 = extract<47:40>(v3369)
  t503 = extract<39:32>(v3369)
  t504 = extract<31:24>(v3369)
  t505 = extract<23:16>(v3369)
  t506 = extract<15:8>(v3369)
  t507 = extract<31:0>(v2792)
  t508 = (v3796 & 0xffffff)
  t509 = extract<31:0>((v2792 + v3807))
  t510 = (v3809 & 0xffffff)
  t511 = extract<31:0>(v3822)
  t512 = (v3829 & 0xffffff)
  t513 = extract<31:24>(v3832)
  t514 = extract<23:16>(v3832)
  t515 = extract<15:8>(v3832)
  t516 = (v3812 - 0xa0)
  t517 = extract<31:0>((v3862 + v3822))
  t518 = (v3864 & 0xffffff)
  t519 = (extract<31:0>(v3906) & extract<31:0>(v3862))
  t520 = (v3908 + extract<31:0>(v3885))
  t521 = extract<31:0>((0xa9 + v2792))
  t522 = (v4019 & 0xffffff)
  t523 = (v4024 - v3799)
  t524 = (v4040 + zext<?>(v4034))
  t525 = (v4043 & 0xffffff)
  t526 = (v4068 - v3832)
  t527 = extract<31:0>(v3885)
  t528 = (extract<15:0>(v3885) + zext<?>(v4082))
  t529 = zext<?>(v4099)
  t530 = extract<31:0>((0x7 + v4144))
  t531 = (v4146 & 0xffffff)
  t532 = (v4149 - 0x7)
  t533 = (extract<31:0>(v4161) + extract<31:0>(v4183))
  t534 = (v4185 & 0xffffff)
  t535 = (extract<31:0>(v4233) & extract<31:0>(v4183))
  t536 = (v4235 + extract<31:0>(v4212))
  t537 = extract<63:56>(v4266)
  t538 = extract<55:48>(v4266)
  t539 = extract<47:40>(v4266)
  t540 = extract<39:32>(v4266)
  t541 = extract<31:24>(v4266)
  t542 = extract<23:16>(v4266)
  t543 = extract<15:8>(v4266)
  t544 = extract<63:56>(v4296)
  t545 = extract<55:48>(v4296)
  t546 = extract<47:40>(v4296)
  t547 = extract<39:32>(v4296)
  t548 = extract<31:24>(v4296)
  t549 = extract<23:16>(v4296)
  t550 = extract<15:8>(v4296)
  t551 = extract<31:0>((0xa8 + v2792))
  t552 = (v4311 & 0xffffff)
  t553 = (v4316 - v3799)
  t554 = (extract<31:0>(v3822) + zext<?>(v4326))
  t555 = (v4332 & 0xffffff)
  t556 = (v4357 - v3832)
  t557 = (extract<15:0>(v3885) + zext<?>(v4367))
  t558 = zext<?>(v4381)
  t559 = extract<63:56>(v4399)
  t560 = extract<55:48>(v4399)
  t561 = extract<47:40>(v4399)
  t562 = extract<39:32>(v4399)
  t563 = extract<31:24>(v4399)
  t564 = extract<23:16>(v4399)
  t565 = extract<15:8>(v4399)
  t566 = extract<63:56>(v4465)
  t567 = extract<55:48>(v4465)
  t568 = extract<47:40>(v4465)
  t569 = extract<39:32>(v4465)
  t570 = extract<31:24>(v4465)
  t571 = extract<23:16>(v4465)
  t572 = extract<15:8>(v4465)
  t573 = (0x1 & extract<31:0>(v5389))
  t574 = extract<63:56>(v5394)
  t575 = extract<55:48>(v5394)
  t576 = extract<47:40>(v5394)
  t577 = extract<39:32>(v5394)
  t578 = extract<31:24>(v5393)
  t579 = extract<23:16>(v5393)
  t580 = extract<15:8>(v5393)
  t581 = extract<63:56>(v5463)
  t582 = extract<55:48>(v5463)
  t583 = extract<47:40>(v5463)
  t584 = extract<39:32>(v5463)
  t585 = extract<31:24>(v5463)
  t586 = extract<23:16>(v5463)
  t587 = extract<15:8>(v5463)
  t588 = (0x1 & extract<31:0>(v5860))
  t589 = extract<63:56>(v5901)
  t590 = extract<55:48>(v5901)
  t591 = extract<47:40>(v5901)
  t592 = extract<39:32>(v5901)
  t593 = extract<31:24>(v5900)
  t594 = extract<23:16>(v5900)
  t595 = extract<15:8>(v5900)
  t596 = extract<63:56>(v6001)
  t597 = extract<55:48>(v6001)
  t598 = extract<47:40>(v6001)
  t599 = extract<39:32>(v6001)
  t600 = extract<31:24>(v6001)
  t601 = extract<23:16>(v6001)
  t602 = extract<15:8>(v6001)
  t603 = extract<31:0>(v6020)
  t604 = (v6022 & 0x7270d2)
  t605 = (v6025 + v6025)
  t606 = extract<31:0>((0xfffffffffff270d2 + v6020))
  t607 = (v6042 & 0xffffff)
  t608 = -(v6033)
  t609 = extract<31:0>((v6020 + v6056))
  t610 = (v6064 + 0xfff270d2)
  t611 = (v6067 & 0xffffff)
  t612 = (extract<31:0>(v6097) & 0xff9253cf)
  t613 = (v6047 - 0xf270d2)
  t614 = (v6076 - v6047)
  t615 = (extract<31:0>(v6088) + extract<31:0>(v6127))
  t616 = extract<31:0>((v6147 + v6155))
  t617 = (v6157 & 0xffffff)
  t618 = (v6157 - v6104)
  t619 = (v6170 - extract<31:0>(v6144))
  t620 = (0xffffff & v6179)
  t621 = (extract<31:0>(v6221) & 0x17a4)
  t622 = (v6146 & 0xffffff)
  t623 = (extract<31:0>(v6250) & extract<31:0>(v6127))
  t624 = (v6162 - 0x4929e7)
  t625 = (extract<31:0>(v6275) | v6252)
  t626 = (v6188 - v6162)
  t627 = (v6104 + extract<31:0>(v6144))
  t628 = -(v6302)
  t629 = (v6311 & 0xffffff)
  t630 = (extract<31:0>(v6334) & extract<31:0>(v6144))
  t631 = (v6336 | extract<31:0>(v6300))
  t632 = (v6344 | v6228)
  t633 = (v6277 + extract<31:0>(v6212))
  t634 = (v6360 - v6352)
  t635 = (v6369 + 0xffff8bd2)
  t636 = extract<63:56>(v6505)
  t637 = extract<55:48>(v6505)
  t638 = extract<47:40>(v6505)
  t639 = extract<39:32>(v6505)
  t640 = extract<31:24>(v6505)
  t641 = extract<23:16>(v6505)
  t642 = extract<15:8>(v6505)
  t643 = extract<63:56>(v6675)
  t644 = extract<55:48>(v6675)
  t645 = extract<47:40>(v6675)
  t646 = extract<39:32>(v6675)
  t647 = extract<31:24>(v6675)
  t648 = extract<23:16>(v6675)
  t649 = extract<15:8>(v6675)
  t650 = extract<63:56>(v6697)
  t651 = extract<55:48>(v6697)
  t652 = extract<47:40>(v6697)
  t653 = extract<39:32>(v6697)
  t654 = extract<31:24>(v6697)
  t655 = extract<23:16>(v6697)
  t656 = extract<15:8>(v6697)
  t657 = extract<63:56>(v6839)
  t658 = extract<55:48>(v6839)
  t659 = extract<47:40>(v6839)
  t660 = extract<39:32>(v6839)
  t661 = extract<31:24>(v6839)
  t662 = extract<23:16>(v6839)
  t663 = extract<15:8>(v6839)
  t664 = (extract<31:0>(v6865) & 0x563d81a)
  t665 = (v6822 - v6815)
  t666 = (extract<31:0>(v6895) | v6872)
  t667 = (v6815 - v6808)
  t668 = extract<63:56>(v6927)
  t669 = extract<55:48>(v6927)
  t670 = extract<47:40>(v6927)
  t671 = extract<39:32>(v6927)
  t672 = extract<31:24>(v6927)
  t673 = extract<23:16>(v6927)
  t674 = extract<15:8>(v6927)
  t675 = extract<63:56>(v6573)
  t676 = extract<55:48>(v6573)
  t677 = extract<47:40>(v6573)
  t678 = extract<39:32>(v6573)
  t679 = extract<31:24>(v6573)
  t680 = extract<23:16>(v6573)
  t681 = extract<15:8>(v6573)
  t682 = extract<63:56>(v6953)
  t683 = extract<55:48>(v6953)
  t684 = extract<47:40>(v6953)
  t685 = extract<39:32>(v6953)
  t686 = extract<31:24>(v6953)
  t687 = extract<23:16>(v6953)
  t688 = extract<15:8>(v6953)
  t689 = (extract<31:0>(v6856) + zext<?>(v6917))
  t690 = (v6966 - v6907)
  t691 = (v6975 + 0x2b1ec0d)
  t692 = extract<63:56>(v7128)
  t693 = extract<55:48>(v7128)
  t694 = extract<47:40>(v7128)
  t695 = extract<39:32>(v7128)
  t696 = extract<31:24>(v7128)
  t697 = extract<23:16>(v7128)
  t698 = extract<15:8>(v7128)
  t699 = extract<63:56>(v7052)
  t700 = extract<55:48>(v7052)
  t701 = extract<47:40>(v7052)
  t702 = extract<39:32>(v7052)
  t703 = extract<31:24>(v7052)
  t704 = extract<23:16>(v7052)
  t705 = extract<15:8>(v7052)
  t706 = extract<63:56>(v7208)
  t707 = extract<55:48>(v7208)
  t708 = extract<47:40>(v7208)
  t709 = extract<39:32>(v7208)
  t710 = extract<31:24>(v7208)
  t711 = extract<23:16>(v7208)
  t712 = extract<15:8>(v7208)
  t713 = extract<63:56>(v7334)
  t714 = extract<55:48>(v7334)
  t715 = extract<47:40>(v7334)
  t716 = extract<39:32>(v7334)
  t717 = extract<31:24>(v7334)
  t718 = extract<23:16>(v7334)
  t719 = extract<15:8>(v7334)
  t720 = extract<63:56>(v7403)
  t721 = extract<55:48>(v7403)
  t722 = extract<47:40>(v7403)
  t723 = extract<39:32>(v7403)
  t724 = extract<31:24>(v7403)
  t725 = extract<23:16>(v7403)
  t726 = extract<15:8>(v7403)
  t727 = extract<63:56>(v7578)
  t728 = extract<55:48>(v7578)
  t729 = extract<47:40>(v7578)
  t730 = extract<39:32>(v7578)
  t731 = extract<31:24>(v7578)
  t732 = extract<23:16>(v7578)
  t733 = extract<15:8>(v7578)
  t734 = extract<63:56>(v7841)
  t735 = extract<55:48>(v7841)
  t736 = extract<47:40>(v7841)
  t737 = extract<39:32>(v7841)
  t738 = extract<31:24>(v7841)
  t739 = extract<23:16>(v7841)
  t740 = extract<15:8>(v7841)
  t741 = extract<63:56>(v7845)
  t742 = extract<55:48>(v7845)
  t743 = extract<47:40>(v7845)
  t744 = extract<39:32>(v7845)
  t745 = extract<31:24>(v7845)
  t746 = extract<23:16>(v7845)
  t747 = extract<15:8>(v7845)
  t748 = extract<63:56>(v7865)
  t749 = extract<55:48>(v7865)
  t750 = extract<47:40>(v7865)
  t751 = extract<39:32>(v7865)
  t752 = extract<31:24>(v7865)
  t753 = extract<23:16>(v7865)
  t754 = extract<15:8>(v7865)
  t755 = extract<63:56>(v7861)
  t756 = extract<55:48>(v7861)
  t757 = extract<47:40>(v7861)
  t758 = extract<39:32>(v7861)
  t759 = extract<31:24>(v7861)
  t760 = extract<23:16>(v7861)
  t761 = extract<15:8>(v7861)
  t762 = extract<63:56>(v7819)
  t763 = extract<55:48>(v7819)
  t764 = extract<47:40>(v7819)
  t765 = extract<39:32>(v7819)
  t766 = extract<31:24>(v7819)
  t767 = extract<23:16>(v7819)
  t768 = extract<15:8>(v7819)
  t769 = extract<63:56>(v7875)
  t770 = extract<55:48>(v7875)
  t771 = extract<47:40>(v7875)
  t772 = extract<39:32>(v7875)
  t773 = extract<31:24>(v7875)
  t774 = extract<23:16>(v7875)
  t775 = extract<15:8>(v7875)
  t776 = extract<63:56>(v7853)
  t777 = extract<55:48>(v7853)
  t778 = extract<47:40>(v7853)
  t779 = extract<39:32>(v7853)
  t780 = extract<31:24>(v7853)
  t781 = extract<23:16>(v7853)
  t782 = extract<15:8>(v7853)
  t783 = extract<63:56>(v8003)
  t784 = extract<55:48>(v8003)
  t785 = extract<47:40>(v8003)
  t786 = extract<39:32>(v8003)
  t787 = extract<31:24>(v8003)
  t788 = extract<23:16>(v8003)
  t789 = extract<15:8>(v8003)
  t790 = extract<7:0>(v8214)
  t791 = (0x2 * extract<7:0>(v8214))
  t792 = (0x3 * extract<7:0>(v8214))
  t793 = (0x4 * extract<7:0>(v8214))
  t794 = (0x5 * extract<7:0>(v8214))
  t795 = (0x6 * extract<7:0>(v8214))
  t796 = (0x7 * extract<7:0>(v8214))
  t797 = (0x8 * extract<7:0>(v8214))
  t798 = (0x9 * extract<7:0>(v8214))
  t799 = (0xa * extract<7:0>(v8214))
  t800 = (0xb * extract<7:0>(v8214))
  t801 = (0xc * extract<7:0>(v8214))
  t802 = (0xd * extract<7:0>(v8214))
  t803 = (0xe * extract<7:0>(v8214))
  t804 = (0xf * extract<7:0>(v8214))
  t805 = (0x10 * extract<7:0>(v8214))
  t806 = (0x11 * extract<7:0>(v8214))
  t807 = (0x12 * extract<7:0>(v8214))
  t808 = (0x13 * extract<7:0>(v8214))
  t809 = (0x14 * extract<7:0>(v8214))
  t810 = (0x15 * extract<7:0>(v8214))
  t811 = (0x16 * extract<7:0>(v8214))
  t812 = (0x17 * extract<7:0>(v8214))
  t813 = (0x18 * extract<7:0>(v8214))
  t814 = (0x19 * extract<7:0>(v8214))
  t815 = (0x1a * extract<7:0>(v8214))
  t816 = (0x1b * extract<7:0>(v8214))
  t817 = (0x1c * extract<7:0>(v8214))
  t818 = (0x1d * extract<7:0>(v8214))
  t819 = (0x1e * extract<7:0>(v8214))
  t820 = (0x1f * extract<7:0>(v8214))
  t821 = (0x20 * extract<7:0>(v8214))
  t822 = (0x21 * extract<7:0>(v8214))
  t823 = (0x22 * extract<7:0>(v8214))
  t824 = (0x23 * extract<7:0>(v8214))
  t825 = (0x24 * extract<7:0>(v8214))
  t826 = (0x25 * extract<7:0>(v8214))
  t827 = (0x26 * extract<7:0>(v8214))
  t828 = (0x27 * extract<7:0>(v8214))
  t829 = (0x28 * extract<7:0>(v8214))
  t830 = (0x29 * extract<7:0>(v8214))
  t831 = (0x2a * extract<7:0>(v8214))
  t832 = (0x2b * extract<7:0>(v8214))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181383641: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ba1fe3: mov rbp, rsp
    rbp = v2770;

    // 0x180ba1fed: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x180ba1ff2: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x180ba1ffa: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180ba200c: mov rax, r10
    rax = v2792;

    // 0x180ba200f: and rax, r9
    rax = t1;

    // 0x180ba2012: lea rcx, [r10 + 0xc0]
    rcx = t2;

    // 0x180ba2019: and rcx, r9
    rcx = t3;

    // 0x180ba201c: mov rdx, r10
    rdx = v2792;

    // 0x180ba201f: shr rdx, 0x23
    rdx = t4;

    // 0x180ba2026: mov r8d, edx
    r8 = t5;

    // 0x180ba2029: adc r8d, 0
    r8 = t6;

    // 0x180ba202d: shl r8, 0x23
    r8 = t7;

    // 0x180ba2031: or r8, rcx
    r8 = t8;

    // 0x180ba2069: mov r11, rbx
    r11 = v2794;

    // 0x180ba206c: xor r11, rdi
    r11 = v2916;

    // 0x180ba2073: mov rcx, r11
    rcx = v2927;

    // 0x180ba207a: mov rsi, r11
    rsi = v2927;

    // 0x180ba2095: mov r11, rbx
    r11 = v2794;

    // 0x180ba2098: mov r14, rbx
    r14 = v2794;

    // 0x180ba209b: xor r11, rdi
    r11 = v2967;

    // 0x180ba20a2: mov rcx, r11
    rcx = v2980;

    // 0x180ba20a9: mov rbx, r11
    rbx = v2980;

    // 0x180ba20d4: mov rbx, r14
    rbx = v2971;

    // 0x180ba20d7: mov r15, r14
    r15 = v2971;

    // 0x180ba20de: xor rbx, rdi
    rbx = v3036;

    // 0x180ba20e5: mov rcx, rbx
    rcx = v3060;

    // 0x180ba20ec: mov r14, rbx
    r14 = v3060;

    // 0x180ba2114: mov rdi, r13
    rdi = v3116;

    // 0x180ba2117: sub rdi, r8
    rdi = t9;

    // 0x180ba211a: imul rdi, rax
    rdi = v3120;

    // 0x180ba2130: mov r14, r15
    r14 = v3040;

    // 0x180ba2133: xor r14, r11
    r14 = v3148;

    // 0x180ba213a: mov rcx, r14
    rcx = v3159;

    // 0x180ba2141: mov r15, r14
    r15 = v3159;

    // 0x180ba2188: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180ba2199: lea r11, [r10 + rcx]
    r11 = t10;

    // 0x180ba219d: and r11, r9
    r11 = t11;

    // 0x180ba21a3: adc edx, 0
    rdx = t12;

    // 0x180ba21af: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180ba21ba: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180ba21c6: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180ba21cf: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180ba21db: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180ba21e7: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180ba21ef: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180ba21f7: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180ba2212: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180ba2221: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x180ba2234: shl rdx, 0x23
    rdx = t13;

    // 0x180ba2238: or rdx, r11
    rdx = t14;

    // 0x180ba223b: mov rcx, r13
    rcx = v3116;

    // 0x180ba223e: sub rcx, rdx
    rcx = t15;

    // 0x180ba2241: mov r11, qword ptr [rbp - 0x10]
    r11 = v2903;

    // 0x180ba2245: imul rcx, r11
    rcx = v3452;

    // 0x180ba2257: mov r12, qword ptr [rbp - 0x38]
    r12 = v2796;

    // 0x180ba225e: mov rdx, r13
    rdx = v3116;

    // 0x180ba2261: sub rdx, rax
    rdx = t16;

    // 0x180ba2264: mov rdi, rdx
    rdi = v3498;

    // 0x180ba2267: sub rdi, rcx
    rdi = t17;

    // 0x180ba2274: add r8, rdi
    r8 = t18;

    // 0x180ba2277: imul r8, r11
    r8 = v3518;

    // 0x180ba227b: add rcx, rax
    rcx = t19;

    // 0x180ba2285: add rcx, r8
    rcx = t20;

    // 0x180ba22a3: sub rdx, rcx
    rdx = t21;

    // 0x180ba22b0: add rdi, rdx
    rdi = t22;

    // 0x180ba22b3: imul rdi, r11
    rdi = v3589;

    // 0x180ba22b7: add rcx, rax
    rcx = t23;

    // 0x180ba22ba: add rcx, rdi
    rcx = t24;

    // 0x180ba22d8: mov rdi, r13
    rdi = v3116;

    // 0x180ba22de: mov rdx, rdi
    rdx = v3649;

    // 0x180ba232a: imul r8, rdx
    r8 = v3669;

    // 0x180ba2354: mov r8d, r10d
    r8 = t25;

    // 0x180ba2357: and r8d, r14d
    r8 = t26;

    // 0x180ba2360: lea r11d, [r10 + r9]
    r11 = t27;

    // 0x180ba2364: and r11d, r14d
    r11 = t28;

    // 0x180ba2367: mov rcx, r10
    rcx = v2792;

    // 0x180ba236a: shr rcx, 0x18
    rcx = t29;

    // 0x180ba236e: mov r15d, ecx
    r15 = t30;

    // 0x180ba2371: and r15d, r14d
    r15 = t31;

    // 0x180ba237e: setb r14b
    r14 = t32;

    // 0x180ba2382: lea r15d, [r14 + rcx]
    r15 = t33;

    // 0x180ba2386: mov r9, r15
    r9 = v3865;

    // 0x180ba2389: shl r9, 0x18
    r9 = t34;

    // 0x180ba238d: or r11, r9
    r11 = t35;

    // 0x180ba2390: mov r9, r10
    r9 = v2792;

    // 0x180ba2393: shr r9, 0x30
    r9 = t36;

    // 0x180ba23a1: sete r13b
    r13 = t37;

    // 0x180ba23a5: and r13d, r14d
    r13 = t38;

    // 0x180ba23a8: add r13d, r9d
    r13 = t39;

    // 0x180ba23ab: shl r13, 0x30
    r13 = t40;

    // 0x180ba23b9: and r11, r14
    r11 = t41;

    // 0x180ba23bc: or r11, r13
    r11 = t42;

    // 0x180ba23c6: mov r14, r13
    r14 = v3948;

    // 0x180ba23c9: sub r14, r11
    r14 = t43;

    // 0x180ba23cc: imul r14, rdx
    r14 = v3952;

    // 0x180ba23f1: imul r14, rdx
    r14 = v3987;

    // 0x180ba2409: lea r11d, [r10 + 0xa9]
    r11 = t44;

    // 0x180ba2415: and r11d, eax
    r11 = t45;

    // 0x180ba241b: mov r14d, ecx
    r14 = t46;

    // 0x180ba241e: adc r14d, 0
    r14 = t47;

    // 0x180ba2422: mov r15d, r14d
    r15 = t47;

    // 0x180ba2425: shl r14, 0x18
    r14 = t48;

    // 0x180ba2429: or r11, r14
    r11 = t49;

    // 0x180ba242c: and r15d, eax
    r15 = t50;

    // 0x180ba2434: mov eax, dword ptr [rbp - 0x28]
    rax = t31;

    // 0x180ba243a: mov r14d, r9d
    r14 = t51;

    // 0x180ba243d: adc r14w, 0
    r14 = t52;

    // 0x180ba2442: movzx r14d, r14w
    r14 = t53;

    // 0x180ba2446: shl r14, 0x30
    r14 = t54;

    // 0x180ba2454: and r11, r12
    r11 = t55;

    // 0x180ba2457: or r11, r14
    r11 = t56;

    // 0x180ba245a: mov r14, r13
    r14 = v3948;

    // 0x180ba245d: sub r14, r11
    r14 = t57;

    // 0x180ba2460: imul r14, rdx
    r14 = v4128;

    // 0x180ba2468: mov r11, qword ptr [rbp - 0x70]
    r11 = v3356;

    // 0x180ba246c: lea r13d, [r11 + 7]
    r13 = t58;

    // 0x180ba2470: and r13d, ebx
    r13 = t59;

    // 0x180ba2473: mov rdi, r11
    rdi = v4144;

    // 0x180ba2476: mov rbx, r11
    rbx = v4144;

    // 0x180ba2479: shr rdi, 0x18
    rdi = t60;

    // 0x180ba2484: setb r11b
    r11 = t61;

    // 0x180ba2488: add edi, r11d
    rdi = t62;

    // 0x180ba248b: mov r14, rdi
    r14 = v4186;

    // 0x180ba248e: shl r14, 0x18
    r14 = t63;

    // 0x180ba2492: or r13, r14
    r13 = t64;

    // 0x180ba2495: mov r14, rbx
    r14 = v4159;

    // 0x180ba2498: shr r14, 0x30
    r14 = t65;

    // 0x180ba24a5: sete r15b
    r15 = t66;

    // 0x180ba24a9: and r15d, r11d
    r15 = t67;

    // 0x180ba24ac: add r15d, r14d
    r15 = t68;

    // 0x180ba24af: shl r15, 0x30
    r15 = t69;

    // 0x180ba24b3: and r13, r12
    r13 = t70;

    // 0x180ba24b6: or r13, r15
    r13 = t71;

    // 0x180ba24c4: mov rdi, r11
    rdi = v4284;

    // 0x180ba24c7: sub rdi, r13
    rdi = t72;

    // 0x180ba24ca: imul rdi, rdx
    rdi = v4288;

    // 0x180ba24d2: lea ebx, [r10 + 0xa8]
    rbx = t73;

    // 0x180ba24df: and ebx, r15d
    rbx = t74;

    // 0x180ba24e5: adc ecx, 0
    rcx = t75;

    // 0x180ba24e8: mov edi, ecx
    rdi = t75;

    // 0x180ba24ea: shl rcx, 0x18
    rcx = t76;

    // 0x180ba24ee: or rbx, rcx
    rbx = t77;

    // 0x180ba24f1: and edi, r15d
    rdi = t78;

    // 0x180ba24f6: adc r9w, 0
    r9 = t79;

    // 0x180ba24fb: movzx ecx, r9w
    rcx = t80;

    // 0x180ba24ff: shl rcx, 0x30
    rcx = t81;

    // 0x180ba2503: and rbx, r12
    rbx = t82;

    // 0x180ba2506: or rbx, rcx
    rbx = t83;

    // 0x180ba2510: sub r11, rbx
    r11 = t84;

    // 0x180ba251d: mov r8, qword ptr [rbp - 0x80]
    r8 = v2971;

    // 0x180ba2521: xor r8, rdi
    r8 = v4425;

    // 0x180ba2528: mov rcx, r8
    rcx = v4436;

    // 0x180ba252f: mov r9, r8
    r9 = v4436;

    // 0x180ba2539: imul r11, rdx
    r11 = v4417;

    // 0x180ba254e: mov rbx, r9
    rbx = v4491;

    // 0x180ba2562: mov rax, qword ptr [rbp - 0x20]
    rax = v3781;

    // 0x180ba2566: mov rdi, rax
    rdi = v4513;

    // 0x180ba2569: xor rdi, rsi
    rdi = v4511;

    // 0x180ba2570: mov rcx, rdi
    rcx = v4524;

    // 0x180ba2577: mov rdx, rdi
    rdx = v4524;

    // 0x180ba258b: mov r9, rax
    r9 = v4513;

    // 0x180ba258e: xor r9, r8
    r9 = v4553;

    // 0x180ba2595: mov rcx, r9
    rcx = v4564;

    // 0x180ba259c: mov r11, r9
    r11 = v4564;

    // 0x180ba25ce: mov r11, rax
    r11 = v4513;

    // 0x180ba25d1: mov rdi, rax
    rdi = v4513;

    // 0x180ba25d4: xor rdi, rsi
    rdi = v4631;

    // 0x180ba25db: mov rcx, rdi
    rcx = v4644;

    // 0x180ba25e2: mov r9, rdi
    r9 = v4644;

    // 0x180ba2603: mov r9, rax
    r9 = v4693;

    // 0x180ba261b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2903;

    // 0x180ba2621: mov r14, qword ptr [rbp - 0x38]
    r14 = v2796;

    // 0x180ba2632: sub rsi, rdi
    rsi = v4729;

    // 0x180ba263c: imul rsi, rax
    rsi = v4731;

    // 0x180ba265b: mov r9, r11
    r9 = v4633;

    // 0x180ba265e: mov rbx, r11
    rbx = v4633;

    // 0x180ba2661: xor r9, rax
    r9 = v4783;

    // 0x180ba2668: mov rcx, r9
    rcx = v4796;

    // 0x180ba266f: mov r11, r9
    r11 = v4796;

    // 0x180ba269c: mov r11, rax
    r11 = v4870;

    // 0x180ba26a9: mov r9, rbx
    r9 = v4787;

    // 0x180ba26ac: xor r9, rax
    r9 = v4874;

    // 0x180ba26b3: mov rcx, r9
    rcx = v4885;

    // 0x180ba26ba: mov rbx, r9
    rbx = v4885;

    // 0x180ba26e0: add rsi, rdi
    rsi = v4752;

    // 0x180ba26e3: mov rax, rbx
    rax = v4945;

    // 0x180ba26fa: add rdi, rsi
    rdi = v4963;

    // 0x180ba2707: mov rax, r10
    rax = v2792;

    // 0x180ba270a: xor rax, rdx
    rax = t85;

    // 0x180ba270d: imul rax, rdx
    rax = t86;

    // 0x180ba2711: mov rcx, rax
    rcx = v5014;

    // 0x180ba2714: shr rcx, 0x3c
    rcx = t87;

    // 0x180ba2718: mov rsi, rax
    rsi = v5014;

    // 0x180ba271b: shr rsi, 0x20
    rsi = t88;

    // 0x180ba271f: shr rsi, cl
    rsi = t89;

    // 0x180ba2722: xor rsi, rax
    rsi = t90;

    // 0x180ba272f: mov r9, r10
    r9 = v2792;

    // 0x180ba2732: xor r9, r8
    r9 = t91;

    // 0x180ba2735: imul r9, r8
    r9 = t92;

    // 0x180ba2739: mov rcx, r9
    rcx = v5061;

    // 0x180ba273c: shr rcx, 0x3c
    rcx = t93;

    // 0x180ba2740: mov rax, r9
    rax = v5061;

    // 0x180ba2743: shr rax, 0x20
    rax = t94;

    // 0x180ba2747: shr rax, cl
    rax = t95;

    // 0x180ba274a: imul rsi, rdx
    rsi = t96;

    // 0x180ba274e: xor rax, r9
    rax = t97;

    // 0x180ba2751: imul rax, r8
    rax = t98;

    // 0x180ba2755: mov rdx, r14
    rdx = v4720;

    // 0x180ba2762: mov r15, qword ptr [rbp - 0x40]
    r15 = v3724;

    // 0x180ba277d: imul r9, rcx
    r9 = v5133;

    // 0x180ba2781: xor rsi, rax
    rsi = t99;

    // 0x180ba2790: xor rdx, rsi
    rdx = t100;

    // 0x180ba2793: setne cl
    rcx = t101;

    // 0x180ba27a7: mov r8, r10
    r8 = v2792;

    // 0x180ba27aa: xor r8, rsi
    r8 = t102;

    // 0x180ba27ad: imul r8, rsi
    r8 = t103;

    // 0x180ba27b1: mov rcx, r8
    rcx = v5205;

    // 0x180ba27b4: shr rcx, 0x3c
    rcx = t104;

    // 0x180ba27b8: mov r11, r8
    r11 = v5205;

    // 0x180ba27bb: shr r11, 0x20
    r11 = t105;

    // 0x180ba27bf: shr r11, cl
    r11 = t106;

    // 0x180ba27c2: xor r11, r8
    r11 = t107;

    // 0x180ba27c5: imul r11, rsi
    r11 = t108;

    // 0x180ba27c9: xor r11, rax
    r11 = t109;

    // 0x180ba27d8: xor rsi, r11
    rsi = t110;

    // 0x180ba27db: setne cl
    rcx = t111;

    // 0x180ba27ef: mov r11, r10
    r11 = v2792;

    // 0x180ba27f2: xor r11, r8
    r11 = t112;

    // 0x180ba27f5: imul r11, r8
    r11 = t113;

    // 0x180ba27f9: mov rcx, r11
    rcx = v5292;

    // 0x180ba27fc: shr rcx, 0x3c
    rcx = t114;

    // 0x180ba2800: mov rbx, r11
    rbx = v5292;

    // 0x180ba2803: shr rbx, 0x20
    rbx = t115;

    // 0x180ba2807: shr rbx, cl
    rbx = t116;

    // 0x180ba280a: xor rbx, r11
    rbx = t117;

    // 0x180ba280d: imul rbx, r8
    rbx = t118;

    // 0x180ba2811: xor rbx, rax
    rbx = t119;

    // 0x180ba2821: xor rcx, rbx
    rcx = t120;

    // 0x180ba2824: setne r8b
    r8 = t121;

    // 0x180ba282f: or rsi, rdx
    rsi = t122;

    // 0x180ba2834: or rsi, rcx
    rsi = t123;

    // 0x180ba2837: sete dl
    rdx = t124;

    // 0x180ba283a: mov r8, r15
    r8 = v5122;

    // 0x180ba283d: and r8d, edx
    r8 = t125;

    // 0x180ba284e: mov rsi, r10
    rsi = v2792;

    // 0x180ba2851: xor rsi, rdx
    rsi = t126;

    // 0x180ba2854: imul rsi, rdx
    rsi = t127;

    // 0x180ba2858: mov rcx, rsi
    rcx = v5423;

    // 0x180ba285b: shr rcx, 0x3c
    rcx = t128;

    // 0x180ba285f: mov r11, rsi
    r11 = v5423;

    // 0x180ba2862: shr r11, 0x20
    r11 = t129;

    // 0x180ba2866: shr r11, cl
    r11 = t130;

    // 0x180ba2869: xor r11, rsi
    r11 = t131;

    // 0x180ba286c: imul r11, rdx
    r11 = t132;

    // 0x180ba2870: xor r11, rax
    r11 = t133;

    // 0x180ba287a: mov rax, r11
    rax = v5463;

    // 0x180ba287d: sub rax, rdi
    rax = t134;

    // 0x180ba2880: sub rax, r9
    rax = t135;

    // 0x180ba288d: add rdx, rax
    rdx = t136;

    // 0x180ba2890: imul rdx, r8
    rdx = t137;

    // 0x180ba28b4: mov rbx, r14
    rbx = v4720;

    // 0x180ba28ba: mov r12, rcx
    r12 = v5546;

    // 0x180ba28c7: mov r8, r10
    r8 = v2792;

    // 0x180ba28ca: xor r8, rsi
    r8 = t138;

    // 0x180ba28cd: imul r8, rsi
    r8 = t139;

    // 0x180ba28d1: mov rcx, r8
    rcx = v5561;

    // 0x180ba28d4: shr rcx, 0x3c
    rcx = t140;

    // 0x180ba28d8: mov rax, r8
    rax = v5561;

    // 0x180ba28db: shr rax, 0x20
    rax = t141;

    // 0x180ba28df: shr rax, cl
    rax = t142;

    // 0x180ba28ec: mov r14, r10
    r14 = v2792;

    // 0x180ba28ef: xor r14, r11
    r14 = t143;

    // 0x180ba28f2: imul r14, r11
    r14 = t144;

    // 0x180ba28f6: mov rcx, r14
    rcx = v5601;

    // 0x180ba28f9: shr rcx, 0x3c
    rcx = t145;

    // 0x180ba28fd: mov r13, r14
    r13 = v5601;

    // 0x180ba2900: shr r13, 0x20
    r13 = t146;

    // 0x180ba2904: shr r13, cl
    r13 = t147;

    // 0x180ba2907: xor rax, r8
    rax = t148;

    // 0x180ba290a: imul rax, rsi
    rax = t149;

    // 0x180ba290e: xor r13, r14
    r13 = t150;

    // 0x180ba2911: imul r13, r11
    r13 = t151;

    // 0x180ba2915: xor r13, rax
    r13 = t152;

    // 0x180ba2922: xor r8, r13
    r8 = t153;

    // 0x180ba292f: mov r11, r10
    r11 = v2792;

    // 0x180ba2932: xor r11, rsi
    r11 = t154;

    // 0x180ba2935: imul r11, rsi
    r11 = t155;

    // 0x180ba2939: mov rcx, r11
    rcx = v5679;

    // 0x180ba293c: shr rcx, 0x3c
    rcx = t156;

    // 0x180ba2940: mov r14, r11
    r14 = v5679;

    // 0x180ba2943: shr r14, 0x20
    r14 = t157;

    // 0x180ba2947: shr r14, cl
    r14 = t158;

    // 0x180ba294a: xor r14, r11
    r14 = t159;

    // 0x180ba294d: imul r14, rsi
    r14 = t160;

    // 0x180ba2951: xor r14, rax
    r14 = t161;

    // 0x180ba295e: xor rsi, r14
    rsi = t162;

    // 0x180ba296b: mov r14, r10
    r14 = v2792;

    // 0x180ba296e: xor r14, r11
    r14 = t163;

    // 0x180ba2971: imul r14, r11
    r14 = t164;

    // 0x180ba2975: mov rcx, r14
    rcx = v5746;

    // 0x180ba2978: shr rcx, 0x3c
    rcx = t165;

    // 0x180ba297c: mov r13, r14
    r13 = v5746;

    // 0x180ba297f: shr r13, 0x20
    r13 = t166;

    // 0x180ba2983: shr r13, cl
    r13 = t167;

    // 0x180ba2986: or rsi, r8
    rsi = t168;

    // 0x180ba2989: xor r13, r14
    r13 = t169;

    // 0x180ba298c: imul r13, r11
    r13 = t170;

    // 0x180ba2990: xor r13, rax
    r13 = t171;

    // 0x180ba299d: xor rcx, r13
    rcx = t172;

    // 0x180ba29a6: lea rbx, [r9 + rdx]
    rbx = t173;

    // 0x180ba29aa: add rbx, rdi
    rbx = t174;

    // 0x180ba29b7: sub r13, rbx
    r13 = t175;

    // 0x180ba29be: imul r13, r8
    r13 = v5830;

    // 0x180ba29c2: mov r15, r8
    r15 = v5838;

    // 0x180ba29c8: or rcx, rsi
    rcx = t176;

    // 0x180ba29cb: sete r14b
    r14 = t177;

    // 0x180ba29d9: xor r10, rsi
    r10 = t178;

    // 0x180ba29dc: imul r10, rsi
    r10 = t179;

    // 0x180ba29e0: mov rcx, r10
    rcx = v5871;

    // 0x180ba29e3: shr rcx, 0x3c
    rcx = t180;

    // 0x180ba29e7: mov r11, r10
    r11 = v5871;

    // 0x180ba29ea: shr r11, 0x20
    r11 = t181;

    // 0x180ba29ee: shr r11, cl
    r11 = t182;

    // 0x180ba29f1: and r12d, r14d
    r12 = t183;

    // 0x180ba29f8: xor r11, r10
    r11 = t184;

    // 0x180ba29fb: imul r11, rsi
    r11 = t185;

    // 0x180ba29ff: xor r11, rax
    r11 = t186;

    // 0x180ba2a02: mov rax, r11
    rax = v5930;

    // 0x180ba2a05: sub rax, rdi
    rax = t187;

    // 0x180ba2a08: sub rax, r9
    rax = t188;

    // 0x180ba2a0b: sub rax, rdx
    rax = t189;

    // 0x180ba2a0e: sub rax, r13
    rax = t190;

    // 0x180ba2a1b: add rcx, rax
    rcx = t191;

    // 0x180ba2a1e: add rbx, qword ptr [rbp - 0x88]
    rbx = t192;

    // 0x180ba2a25: add rbx, r13
    rbx = t193;

    // 0x180ba2a28: imul rcx, r12
    rcx = t194;

    // 0x180ba2a2c: add rbx, rcx
    rbx = t195;

    // 0x180ba2a36: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3369;

    // 0x180ba2a3d: mov eax, r8d
    rax = t196;

    // 0x180ba2a40: and eax, 0x7270d2
    rax = t197;

    // 0x180ba2a45: add eax, eax
    rax = t198;

    // 0x180ba2a47: lea ecx, [r8 - 0xd8f2e]
    rcx = t199;

    // 0x180ba2a53: and ecx, esi
    rcx = t200;

    // 0x180ba2a55: neg eax
    rax = t201;

    // 0x180ba2a57: lea edx, [r8 + rax]
    rdx = t202;

    // 0x180ba2a5b: add edx, 0xfff270d2
    rdx = t203;

    // 0x180ba2a61: and edx, esi
    rdx = t204;

    // 0x180ba2a68: mov rdi, r8
    rdi = v6020;

    // 0x180ba2a6b: shr rdi, 0x18
    rdi = t205;

    // 0x180ba2a6f: mov r12, r8
    r12 = v6020;

    // 0x180ba2a72: shr r12, 0x17
    r12 = t206;

    // 0x180ba2a76: and r12d, 0xff9253cf
    r12 = t207;

    // 0x180ba2a86: setb r9b
    r9 = t208;

    // 0x180ba2a8e: seta sil
    rsi = t209;

    // 0x180ba2a92: add edi, r9d
    rdi = t210;

    // 0x180ba2a9b: lea r10d, [rdi + r14]
    r10 = t211;

    // 0x180ba2a9f: mov ecx, r10d
    rcx = t211;

    // 0x180ba2aa2: and ecx, ebx
    rcx = t212;

    // 0x180ba2aa4: sub r10d, r12d
    r10 = t213;

    // 0x180ba2aa7: sub r10d, esi
    r10 = t214;

    // 0x180ba2aaa: and ebx, r10d
    rbx = t215;

    // 0x180ba2aad: shl r10, 0x18
    r10 = t216;

    // 0x180ba2ab1: or rdx, r10
    rdx = t217;

    // 0x180ba2ab4: mov r10, r8
    r10 = v6020;

    // 0x180ba2ab7: shr r10, 0x30
    r10 = t218;

    // 0x180ba2abb: mov r13, r8
    r13 = v6020;

    // 0x180ba2abe: shr r13, 0x2f
    r13 = t219;

    // 0x180ba2ac2: and r13d, 0x17a4
    r13 = t220;

    // 0x180ba2ad1: sete al
    rax = t221;

    // 0x180ba2ad4: and eax, r9d
    rax = t222;

    // 0x180ba2adc: setb dil
    rdi = t223;

    // 0x180ba2ae0: or edi, eax
    rdi = t224;

    // 0x180ba2ae6: seta al
    rax = t225;

    // 0x180ba2ae9: add r12d, esi
    r12 = t226;

    // 0x180ba2aec: neg r12d
    r12 = t227;

    // 0x180ba2af8: sete cl
    rcx = t228;

    // 0x180ba2afb: and ecx, esi
    rcx = t229;

    // 0x180ba2afd: or ecx, eax
    rcx = t230;

    // 0x180ba2aff: or ecx, r13d
    rcx = t231;

    // 0x180ba2b02: add edi, r10d
    rdi = t232;

    // 0x180ba2b05: sub edi, ecx
    rdi = t233;

    // 0x180ba2b11: and rdx, rax
    rdx = t234;

    // 0x180ba2b14: add edi, 0xffff8bd2
    rdi = t235;

    // 0x180ba2b1a: shl rdi, 0x30
    rdi = t236;

    // 0x180ba2b1e: or rdx, rdi
    rdx = t237;

    // 0x180ba2b2a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4852;

    // 0x180ba2b38: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4266;

    // 0x180ba2b3c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4296;

    // 0x180ba2b50: mov r9, qword ptr [rbp - 0x40]
    r9 = v5394;

    // 0x180ba2b54: or r9, qword ptr [rbp - 0x68]
    r9 = t238;

    // 0x180ba2b58: mov rsi, r9
    rsi = v6465;

    // 0x180ba2b62: or rsi, r15
    rsi = t239;

    // 0x180ba2b6c: or rsi, rax
    rsi = v6485;

    // 0x180ba2b7d: mov rax, qword ptr [rbp - 0x110]
    rax = v3317;

    // 0x180ba2b84: imul r13, rax
    r13 = t240;

    // 0x180ba2b88: sub rax, rdx
    rax = t241;

    // 0x180ba2b8b: imul rax, rsi
    rax = t242;

    // 0x180ba2b8f: sub r13, rdx
    r13 = t243;

    // 0x180ba2b92: sub r13, rax
    r13 = t244;

    // 0x180ba2b95: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5901;

    // 0x180ba2b99: imul r13, rdi
    r13 = t245;

    // 0x180ba2b9d: add r13, rax
    r13 = t246;

    // 0x180ba2ba0: add r13, rdx
    r13 = t247;

    // 0x180ba2baa: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3330;

    // 0x180ba2bae: mov rcx, rsi
    rcx = v6583;

    // 0x180ba2bb1: and rcx, rax
    rcx = t248;

    // 0x180ba2bb4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3386;

    // 0x180ba2bb8: sub rcx, rdx
    rcx = t249;

    // 0x180ba2bbb: add rcx, qword ptr [rbp - 0x20]
    rcx = v6596;

    // 0x180ba2bbf: mov rax, qword ptr [rbp - 0x10]
    rax = v4916;

    // 0x180ba2bc3: or rax, qword ptr [rbp - 0x28]
    rax = v4739;

    // 0x180ba2bc7: imul rcx, rax
    rcx = v6604;

    // 0x180ba2bcb: add rcx, rdx
    rcx = t250;

    // 0x180ba2bce: mov rdx, rsi
    rdx = v6583;

    // 0x180ba2bd1: sub rdx, rcx
    rdx = t251;

    // 0x180ba2bd4: imul rdx, r9
    rdx = t252;

    // 0x180ba2bd8: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3399;

    // 0x180ba2bdf: sub rsi, rcx
    rsi = t253;

    // 0x180ba2be2: sub rsi, rdx
    rsi = t254;

    // 0x180ba2be5: add rdx, rcx
    rdx = t255;

    // 0x180ba2be8: mov rcx, rdi
    rcx = v6559;

    // 0x180ba2beb: or rcx, r15
    rcx = t256;

    // 0x180ba2bf2: imul rsi, rcx
    rsi = t257;

    // 0x180ba2bf6: add rdx, rsi
    rdx = t258;

    // 0x180ba2c0b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3371;

    // 0x180ba2c12: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3356;

    // 0x180ba2c16: sub rdx, rsi
    rdx = t259;

    // 0x180ba2c19: add rdx, rcx
    rdx = t260;

    // 0x180ba2c26: add rdi, rdx
    rdi = t261;

    // 0x180ba2c29: imul rdi, rax
    rdi = v6747;

    // 0x180ba2c2d: add rdi, rsi
    rdi = t262;

    // 0x180ba2c3a: mov rsi, r8
    rsi = v6020;

    // 0x180ba2c3d: and rsi, rdx
    rsi = t263;

    // 0x180ba2c40: add rsi, rsi
    rsi = t264;

    // 0x180ba2c43: add rdx, r8
    rdx = t265;

    // 0x180ba2c46: mov rcx, rdx
    rcx = v6786;

    // 0x180ba2c49: sub rdx, rsi
    rdx = t266;

    // 0x180ba2c56: mov r12, r8
    r12 = v6020;

    // 0x180ba2c59: and r12, rsi
    r12 = t267;

    // 0x180ba2c5c: and rcx, rsi
    rcx = t268;

    // 0x180ba2c5f: and rdx, rsi
    rdx = t269;

    // 0x180ba2c62: mov rax, qword ptr [rbp - 0x58]
    rax = v3343;

    // 0x180ba2c66: sub rax, rdi
    rax = t270;

    // 0x180ba2c69: imul rax, r9
    rax = t271;

    // 0x180ba2c71: mov r14, r8
    r14 = v6020;

    // 0x180ba2c74: shr r14, 0x25
    r14 = t272;

    // 0x180ba2c78: mov rsi, r8
    rsi = v6020;

    // 0x180ba2c7b: shr rsi, 0x24
    rsi = t273;

    // 0x180ba2c7f: and esi, 0x563d81a
    rsi = t274;

    // 0x180ba2c8a: seta al
    rax = t275;

    // 0x180ba2c8d: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4399;

    // 0x180ba2c94: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4465;

    // 0x180ba2c9b: mov r15, qword ptr [rbp - 0x18]
    r15 = v6434;

    // 0x180ba2ca3: or eax, esi
    rax = t276;

    // 0x180ba2cb2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6001;

    // 0x180ba2cb9: lea rsi, [r12 + rcx + 0x32f61]
    rsi = t277;

    // 0x180ba2cc1: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2673;

    // 0x180ba2ccf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6697;

    // 0x180ba2cd7: adc r14d, 0
    r14 = t278;

    // 0x180ba2cdb: sub r14d, eax
    r14 = t279;

    // 0x180ba2cde: add r14d, 0x2b1ec0d
    r14 = t280;

    // 0x180ba2ce5: shl r14, 0x25
    r14 = t281;

    // 0x180ba2ce9: or r14, rdx
    r14 = t282;

    // 0x180ba2cec: mov al, byte ptr [rbp - 2]
    rax = t283;

    // 0x180ba2cef: or al, byte ptr [rbp - 1]
    rax = t284;

    // 0x180ba2cf8: mov r10, qword ptr [rbp - 0x60]
    r10 = v5901;

    // 0x180ba2cfc: or rax, r10
    rax = v7025;

    // 0x180ba2cff: sub r8, r14
    r8 = t285;

    // 0x180ba2d02: imul r8, rax
    r8 = t286;

    // 0x180ba2d10: imul rax, r14
    rax = t287;

    // 0x180ba2d14: add r8, r14
    r8 = t288;

    // 0x180ba2d17: sub r14, rdi
    r14 = t289;

    // 0x180ba2d1a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6839;

    // 0x180ba2d1e: sub r14, rcx
    r14 = t290;

    // 0x180ba2d21: sub rax, rdi
    rax = t291;

    // 0x180ba2d24: sub rax, rcx
    rax = t292;

    // 0x180ba2d27: add rcx, rdi
    rcx = t293;

    // 0x180ba2d2a: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5844;

    // 0x180ba2d31: imul r14, rdi
    r14 = v7070;

    // 0x180ba2d35: sub rax, r14
    rax = t294;

    // 0x180ba2d38: add rcx, r14
    rcx = t295;

    // 0x180ba2d3b: imul rax, r10
    rax = t296;

    // 0x180ba2d3f: add rcx, rax
    rcx = t297;

    // 0x180ba2d5a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3373;

    // 0x180ba2d61: imul rax, rcx
    rax = t298;

    // 0x180ba2d65: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3386;

    // 0x180ba2d69: sub rcx, rdx
    rcx = t299;

    // 0x180ba2d6c: imul rcx, qword ptr [rbp - 0x48]
    rcx = t300;

    // 0x180ba2d71: sub rax, rdx
    rax = t301;

    // 0x180ba2d74: add rdx, rcx
    rdx = t302;

    // 0x180ba2d77: sub rax, rcx
    rax = t303;

    // 0x180ba2d7a: imul rax, r10
    rax = t304;

    // 0x180ba2d7e: add rax, rdx
    rax = t305;

    // 0x180ba2d92: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2971;

    // 0x180ba2da4: add rax, qword ptr [rbp - 0x18]
    rax = v6434;

    // 0x180ba2da8: or r9, qword ptr [rbp - 0x30]
    r9 = v6465;

    // 0x180ba2dac: sub rcx, rax
    rcx = v7229;

    // 0x180ba2dc1: add r9, rax
    r9 = v7244;

    // 0x180ba2dc4: sub rcx, r9
    rcx = v7273;

    // 0x180ba2dd4: imul rax, rdi
    rax = v7298;

    // 0x180ba2dd8: mov r14, rdi
    r14 = v7102;

    // 0x180ba2ddb: add rax, r9
    rax = v7306;

    // 0x180ba2deb: imul rcx, r10
    rcx = t306;

    // 0x180ba2def: add rcx, rax
    rcx = t307;

    // 0x180ba2df9: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5268;

    // 0x180ba2e00: or rcx, qword ptr [rbp - 0xb8]
    rcx = t308;

    // 0x180ba2e07: mov rax, qword ptr [rbp - 0xd8]
    rax = v5181;

    // 0x180ba2e0e: or rax, rcx
    rax = t309;

    // 0x180ba2e11: or rax, qword ptr [rbp - 0x128]
    rax = v7364;

    // 0x180ba2e18: or rax, qword ptr [rbp - 0x20]
    rax = t310;

    // 0x180ba2e1c: mov rcx, rax
    rcx = v7378;

    // 0x180ba2e29: imul rax, rcx
    rax = t311;

    // 0x180ba2e37: add rcx, rax
    rcx = t312;

    // 0x180ba2e3a: imul rcx, qword ptr [rbp - 0x130]
    rcx = t313;

    // 0x180ba2e49: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4491;

    // 0x180ba2e50: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4945;

    // 0x180ba2e67: mov r8, qword ptr [rbp - 0x10]
    r8 = v4916;

    // 0x180ba2e6f: add rax, rcx
    rax = v7418;

    // 0x180ba2e7f: mov r9, qword ptr [rbp - 0x68]
    r9 = v5141;

    // 0x180ba2e83: imul rcx, r9
    rcx = v7456;

    // 0x180ba2e87: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5463;

    // 0x180ba2e8e: sub rdx, rax
    rdx = t314;

    // 0x180ba2e91: sub rdx, rcx
    rdx = t315;

    // 0x180ba2e94: mov rdi, rdx
    rdi = v7480;

    // 0x180ba2ea1: add rdx, rdi
    rdx = t316;

    // 0x180ba2ea4: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5394;

    // 0x180ba2ea8: imul rdx, rbx
    rdx = t317;

    // 0x180ba2eac: sub r11, rax
    r11 = t318;

    // 0x180ba2eaf: sub r11, rcx
    r11 = t319;

    // 0x180ba2eb2: sub r11, rdx
    r11 = t320;

    // 0x180ba2ebf: add rdi, r11
    rdi = t321;

    // 0x180ba2ecc: add rax, rdx
    rax = t322;

    // 0x180ba2ed9: add rcx, rax
    rcx = t323;

    // 0x180ba2edc: imul rdi, r10
    rdi = t324;

    // 0x180ba2ee0: add rcx, rdi
    rcx = t325;

    // 0x180ba2f06: add rax, rcx
    rax = v7603;

    // 0x180ba2f09: imul rax, qword ptr [rbp - 0x28]
    rax = v7605;

    // 0x180ba2f18: sub rcx, r12
    rcx = v7617;

    // 0x180ba2f28: imul rdi, r9
    rdi = v7647;

    // 0x180ba2f3c: imul rdx, rbx
    rdx = t326;

    // 0x180ba2f40: sub rcx, rdx
    rcx = t327;

    // 0x180ba2f4d: add r8, rcx
    r8 = t328;

    // 0x180ba2f50: imul r8, r14
    r8 = v7691;

    // 0x180ba2f54: sub rcx, r8
    rcx = t329;

    // 0x180ba2f61: add rcx, r9
    rcx = t330;

    // 0x180ba2f64: imul rcx, r10
    rcx = t331;

    // 0x180ba2f6f: add rax, r12
    rax = v7725;

    // 0x180ba2f75: add rax, rdx
    rax = t332;

    // 0x180ba2f78: add rax, r8
    rax = t333;

    // 0x180ba2f7b: add rax, rcx
    rax = t334;

    // 0x180ba2f88: add rcx, rax
    rcx = t335;

    // 0x180ba2f8b: add rcx, rsi
    rcx = t336;

    // 0x180ba2f8e: mov r12, r15
    r12 = v6929;

    // 0x180ba2f98: pop rbp
    rbp = v2057;

    // 0x1803c9018: mov rsp, r12
    rsp = v7791;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6573;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6953;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7128;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7052;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7208;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v7334;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7403;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v7835;

    // 0x180185c2c: mov r8, rcx
    r8 = v7833;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v8001;

    // 0x180185c78: imul rax, rdx
    rax = t337;

    // 0x180185c7c: mov rbp, rax
    rbp = v8021;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t338;

    // 0x180185c83: mov rcx, rax
    rcx = v8021;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t339;

    // 0x180185c8a: shr rbp, cl
    rbp = t340;

    // 0x180185ca1: xor rbp, rax
    rbp = t341;

    // 0x180185cae: imul rbp, rdx
    rbp = t342;

    // 0x180185cb2: xor rbp, r15
    rbp = t343;

    // 0x180185e2a: imul rax, rbp
    rax = t344;

    // 0x180185e2e: xor r14, r15
    r14 = t345;

    // 0x180185e31: xor r14, rax
    r14 = t346;

    // 0x180185e34: imul rsi, rbp
    rsi = t347;

    // 0x180185e38: xor rbx, r15
    rbx = t348;

    // 0x180185e3b: xor rbx, rsi
    rbx = t349;

    // 0x180185e3e: imul rdi, rbp
    rdi = t350;

    // 0x180185e42: xor rdi, r10
    rdi = t351;

    // 0x180185e45: imul r12, rbp
    r12 = t352;

    // 0x180185e50: neg r12
    r12 = t353;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t354;

    // 0x180185e6c: neg rax
    rax = t355;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t356;

    // 0x180185e88: neg rax
    rax = t357;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t358;

    // 0x180185e9a: neg r13
    r13 = t359;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t360;

    // 0x180185eac: sub rax, r9
    rax = t361;

    // 0x180185eaf: mov r8, r14
    r8 = v8104;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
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
    *(uint8_t*)0x7fff001fee7f = t369;
    *(uint8_t*)0x7fff001fee7e = t370;
    *(uint8_t*)0x7fff001fee7d = t371;
    *(uint8_t*)0x7fff001fee7c = t372;
    *(uint8_t*)0x7fff001fee7b = t373;
    *(uint8_t*)0x7fff001fee7a = t374;
    *(uint8_t*)0x7fff001fee79 = t375;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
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
    *(uint8_t*)0x7fff001feebf = t383;
    *(uint8_t*)0x7fff001feebe = t384;
    *(uint8_t*)0x7fff001feebd = t385;
    *(uint8_t*)0x7fff001feebc = t386;
    *(uint8_t*)0x7fff001feebb = t387;
    *(uint8_t*)0x7fff001feeba = t388;
    *(uint8_t*)0x7fff001feeb9 = t389;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t390;
    *(uint8_t*)0x7fff001feec6 = t391;
    *(uint8_t*)0x7fff001feec5 = t392;
    *(uint8_t*)0x7fff001feec4 = t393;
    *(uint8_t*)0x7fff001feec3 = t394;
    *(uint8_t*)0x7fff001feec2 = t395;
    *(uint8_t*)0x7fff001feec1 = t396;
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
    *(uint8_t*)0x7fff001feee7 = t397;
    *(uint8_t*)0x7fff001feee6 = t398;
    *(uint8_t*)0x7fff001feee5 = t399;
    *(uint8_t*)0x7fff001feee4 = t400;
    *(uint8_t*)0x7fff001feee3 = t401;
    *(uint8_t*)0x7fff001feee2 = t402;
    *(uint8_t*)0x7fff001feee1 = t403;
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
    *(uint8_t*)0x7fff001feeff = t404;
    *(uint8_t*)0x7fff001feefe = t405;
    *(uint8_t*)0x7fff001feefd = t406;
    *(uint8_t*)0x7fff001feefc = t407;
    *(uint8_t*)0x7fff001feefb = t408;
    *(uint8_t*)0x7fff001feefa = t409;
    *(uint8_t*)0x7fff001feef9 = t410;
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
    *(uint8_t*)0x7fff001fef0f = t411;
    *(uint8_t*)0x7fff001fef0e = t412;
    *(uint8_t*)0x7fff001fef0d = t413;
    *(uint8_t*)0x7fff001fef0c = t414;
    *(uint8_t*)0x7fff001fef0b = t415;
    *(uint8_t*)0x7fff001fef0a = t416;
    *(uint8_t*)0x7fff001fef09 = t417;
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
    *(uint8_t*)0x7fff001fef37 = t418;
    *(uint8_t*)0x7fff001fef36 = t419;
    *(uint8_t*)0x7fff001fef35 = t420;
    *(uint8_t*)0x7fff001fef34 = t421;
    *(uint8_t*)0x7fff001fef33 = t422;
    *(uint8_t*)0x7fff001fef32 = t423;
    *(uint8_t*)0x7fff001fef31 = t424;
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
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t432;
    *(uint8_t*)0x7fff001fef7e = t433;
    *(uint8_t*)0x7fff001fef7d = t434;
    *(uint8_t*)0x7fff001fef7c = t435;
    *(uint8_t*)0x7fff001fef7b = t436;
    *(uint8_t*)0x7fff001fef7a = t437;
    *(uint8_t*)0x7fff001fef79 = t438;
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
    *(uint8_t*)0x7fff001fefbf = t439;
    *(uint8_t*)0x7fff001fefbe = t440;
    *(uint8_t*)0x7fff001fefbd = t441;
    *(uint8_t*)0x7fff001fefbc = t442;
    *(uint8_t*)0x7fff001fefbb = t443;
    *(uint8_t*)0x7fff001fefba = t444;
    *(uint8_t*)0x7fff001fefb9 = t445;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a5d84: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181383652: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181383663: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ba1fe2: push rbp
    *(uint8_t*)0x7fff001fee37 = t439;
    *(uint8_t*)0x7fff001fee36 = t440;
    *(uint8_t*)0x7fff001fee35 = t441;
    *(uint8_t*)0x7fff001fee34 = t442;
    *(uint8_t*)0x7fff001fee33 = t443;
    *(uint8_t*)0x7fff001fee32 = t444;
    *(uint8_t*)0x7fff001fee31 = t445;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ba2023: cmp rcx, rax
    *(bytes<0>*)<sym> = t446;

    // 0x180ba2026: mov r8d, edx
    *(bytes<0>*)<sym> = t447;

    // 0x180ba2029: adc r8d, 0
    *(bytes<0>*)<sym> = t448;

    // 0x180ba203e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xf7;
    *(uint8_t*)0x7fff001fedfe = 0x97;
    *(uint8_t*)0x7fff001fedfd = 0xc9;
    *(uint8_t*)0x7fff001fedfc = 0xe1;
    *(uint8_t*)0x7fff001fedfb = 0x5f;
    *(uint8_t*)0x7fff001fedfa = 0x18;
    *(uint8_t*)0x7fff001fedf9 = 0xb5;
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x180ba2042: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa6d44cb9f519f925;

    // 0x180ba2055: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa6d44cb9f519f926;

    // 0x180ba205b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2903;

    // 0x180ba20da: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2971;

    // 0x180ba215f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xba82d009e6159244;

    // 0x180ba216c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3220;

    // 0x180ba2181: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x180ba218d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v3255;

    // 0x180ba21a0: cmp r11, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x180ba21a3: adc edx, 0
    *(bytes<0>*)<sym> = t450;

    // 0x180ba21b3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xf2;
    *(uint8_t*)0x7fff001fedae = 0xeb;
    *(uint8_t*)0x7fff001fedad = 0xd0;
    *(uint8_t*)0x7fff001fedac = 0x96;
    *(uint8_t*)0x7fff001fedab = 0xb8;
    *(uint8_t*)0x7fff001fedaa = 0x32;
    *(uint8_t*)0x7fff001feda9 = 0x88;
    *(uint64_t*)0x7fff001feda8 = v3304;

    // 0x180ba21bf: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t451;
    *(uint8_t*)0x7fff001fed26 = t452;
    *(uint8_t*)0x7fff001fed25 = t453;
    *(uint8_t*)0x7fff001fed24 = t454;
    *(uint8_t*)0x7fff001fed23 = t455;
    *(uint8_t*)0x7fff001fed22 = t456;
    *(uint8_t*)0x7fff001fed21 = t457;
    *(uint64_t*)0x7fff001fed20 = v3317;

    // 0x180ba21cb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t458;
    *(uint8_t*)0x7fff001fede6 = t459;
    *(uint8_t*)0x7fff001fede5 = t460;
    *(uint8_t*)0x7fff001fede4 = t461;
    *(uint8_t*)0x7fff001fede3 = t462;
    *(uint8_t*)0x7fff001fede2 = t463;
    *(uint8_t*)0x7fff001fede1 = t464;
    *(uint64_t*)0x7fff001fede0 = v3330;

    // 0x180ba21d7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t465;
    *(uint8_t*)0x7fff001fedde = t466;
    *(uint8_t*)0x7fff001feddd = t467;
    *(uint8_t*)0x7fff001feddc = t468;
    *(uint8_t*)0x7fff001feddb = t469;
    *(uint8_t*)0x7fff001fedda = t470;
    *(uint8_t*)0x7fff001fedd9 = t471;
    *(uint64_t*)0x7fff001fedd8 = v3343;

    // 0x180ba21e3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t472;
    *(uint8_t*)0x7fff001fedc6 = t473;
    *(uint8_t*)0x7fff001fedc5 = t474;
    *(uint8_t*)0x7fff001fedc4 = t475;
    *(uint8_t*)0x7fff001fedc3 = t476;
    *(uint8_t*)0x7fff001fedc2 = t477;
    *(uint8_t*)0x7fff001fedc1 = t478;
    *(uint64_t*)0x7fff001fedc0 = v3356;

    // 0x180ba21ff: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t479;
    *(uint8_t*)0x7fff001fed16 = t480;
    *(uint8_t*)0x7fff001fed15 = t481;
    *(uint8_t*)0x7fff001fed14 = t482;
    *(uint8_t*)0x7fff001fed13 = t483;
    *(uint8_t*)0x7fff001fed12 = t484;
    *(uint8_t*)0x7fff001fed11 = t485;
    *(uint64_t*)0x7fff001fed10 = v3373;

    // 0x180ba220e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3386;

    // 0x180ba221a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t486;
    *(uint8_t*)0x7fff001fed1e = t487;
    *(uint8_t*)0x7fff001fed1d = t488;
    *(uint8_t*)0x7fff001fed1c = t489;
    *(uint8_t*)0x7fff001fed1b = t490;
    *(uint8_t*)0x7fff001fed1a = t491;
    *(uint8_t*)0x7fff001fed19 = t492;
    *(uint64_t*)0x7fff001fed18 = v3399;

    // 0x180ba2229: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001fece7 = t493;
    *(uint8_t*)0x7fff001fece6 = t494;
    *(uint8_t*)0x7fff001fece5 = t495;
    *(uint8_t*)0x7fff001fece4 = t496;
    *(uint8_t*)0x7fff001fece3 = t497;
    *(uint8_t*)0x7fff001fece2 = t498;
    *(uint8_t*)0x7fff001fece1 = t499;
    *(uint64_t*)0x7fff001fece0 = v3412;

    // 0x180ba222d: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t493;
    *(uint8_t*)0x7fff001fed06 = t494;
    *(uint8_t*)0x7fff001fed05 = t495;
    *(uint8_t*)0x7fff001fed04 = t496;
    *(uint8_t*)0x7fff001fed03 = t497;
    *(uint8_t*)0x7fff001fed02 = t498;
    *(uint8_t*)0x7fff001fed01 = t499;
    *(uint64_t*)0x7fff001fed00 = v3412;

    // 0x180ba227e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t500;
    *(uint8_t*)0x7fff001fed56 = t501;
    *(uint8_t*)0x7fff001fed55 = t502;
    *(uint8_t*)0x7fff001fed54 = t503;
    *(uint8_t*)0x7fff001fed53 = t504;
    *(uint8_t*)0x7fff001fed52 = t505;
    *(uint8_t*)0x7fff001fed51 = t506;
    *(uint64_t*)0x7fff001fed50 = v3369;

    // 0x180ba2292: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001fece7 = t493;
    *(uint8_t*)0x7fff001fece6 = t494;
    *(uint8_t*)0x7fff001fece5 = t495;
    *(uint8_t*)0x7fff001fece4 = t496;
    *(uint8_t*)0x7fff001fece3 = t497;
    *(uint8_t*)0x7fff001fece2 = t498;
    *(uint8_t*)0x7fff001fece1 = t499;
    *(uint64_t*)0x7fff001fece0 = v3412;

    // 0x180ba22c7: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x180ba22fe: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x29e0fec7374847d7;

    // 0x180ba2305: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3694;

    // 0x180ba2318: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x29e0fec7374847d8;

    // 0x180ba231e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3724;

    // 0x180ba2331: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3371;

    // 0x180ba234a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3781;

    // 0x180ba2354: mov r8d, r10d
    *(bytes<0>*)<sym> = t507;

    // 0x180ba2357: and r8d, r14d
    *(bytes<0>*)<sym> = t508;

    // 0x180ba2360: lea r11d, [r10 + r9]
    *(bytes<0>*)<sym> = t509;

    // 0x180ba2364: and r11d, r14d
    *(bytes<0>*)<sym> = t510;

    // 0x180ba236e: mov r15d, ecx
    *(bytes<0>*)<sym> = t511;

    // 0x180ba2371: and r15d, r14d
    *(bytes<0>*)<sym> = t512;

    // 0x180ba2374: mov dword ptr [rbp - 0x28], r15d
    *(uint8_t*)0x7fff001fee0b = t513;
    *(uint8_t*)0x7fff001fee0a = t514;
    *(uint8_t*)0x7fff001fee09 = t515;
    *(uint32_t*)0x7fff001fee08 = v3832;

    // 0x180ba237b: cmp r11d, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x180ba2382: lea r15d, [r14 + rcx]
    *(bytes<0>*)<sym> = t517;

    // 0x180ba239a: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t518;

    // 0x180ba23a5: and r13d, r14d
    *(bytes<0>*)<sym> = t519;

    // 0x180ba23a8: add r13d, r9d
    *(bytes<0>*)<sym> = t520;

    // 0x180ba2409: lea r11d, [r10 + 0xa9]
    *(bytes<0>*)<sym> = t521;

    // 0x180ba2415: and r11d, eax
    *(bytes<0>*)<sym> = t522;

    // 0x180ba2418: cmp r11d, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x180ba241b: mov r14d, ecx
    *(bytes<0>*)<sym> = t511;

    // 0x180ba241e: adc r14d, 0
    *(bytes<0>*)<sym> = t524;

    // 0x180ba242c: and r15d, eax
    *(bytes<0>*)<sym> = t525;

    // 0x180ba2437: cmp r15d, eax
    *(bytes<0>*)<sym> = t526;

    // 0x180ba243a: mov r14d, r9d
    *(bytes<0>*)<sym> = t527;

    // 0x180ba2442: movzx r14d, r14w
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x180ba246c: lea r13d, [r11 + 7]
    *(bytes<0>*)<sym> = t530;

    // 0x180ba2470: and r13d, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x180ba2480: cmp r13d, 7
    *(bytes<0>*)<sym> = t532;

    // 0x180ba2488: add edi, r11d
    *(bytes<0>*)<sym> = t533;

    // 0x180ba249f: test edi, 0xffffff
    *(bytes<0>*)<sym> = t534;

    // 0x180ba24a9: and r15d, r11d
    *(bytes<0>*)<sym> = t535;

    // 0x180ba24ac: add r15d, r14d
    *(bytes<0>*)<sym> = t536;

    // 0x180ba24b9: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t537;
    *(uint8_t*)0x7fff001fee1e = t538;
    *(uint8_t*)0x7fff001fee1d = t539;
    *(uint8_t*)0x7fff001fee1c = t540;
    *(uint8_t*)0x7fff001fee1b = t541;
    *(uint8_t*)0x7fff001fee1a = t542;
    *(uint8_t*)0x7fff001fee19 = t543;
    *(uint64_t*)0x7fff001fee18 = v4266;

    // 0x180ba24ce: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t544;
    *(uint8_t*)0x7fff001fedee = t545;
    *(uint8_t*)0x7fff001feded = t546;
    *(uint8_t*)0x7fff001fedec = t547;
    *(uint8_t*)0x7fff001fedeb = t548;
    *(uint8_t*)0x7fff001fedea = t549;
    *(uint8_t*)0x7fff001fede9 = t550;
    *(uint64_t*)0x7fff001fede8 = v4296;

    // 0x180ba24d2: lea ebx, [r10 + 0xa8]
    *(bytes<0>*)<sym> = t551;

    // 0x180ba24df: and ebx, r15d
    *(bytes<0>*)<sym> = t552;

    // 0x180ba24e2: cmp ebx, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x180ba24e5: adc ecx, 0
    *(bytes<0>*)<sym> = t554;

    // 0x180ba24f1: and edi, r15d
    *(bytes<0>*)<sym> = t555;

    // 0x180ba24f4: cmp edi, eax
    *(bytes<0>*)<sym> = t556;

    // 0x180ba24fb: movzx ecx, r9w
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x180ba2509: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t559;
    *(uint8_t*)0x7fff001fed3e = t560;
    *(uint8_t*)0x7fff001fed3d = t561;
    *(uint8_t*)0x7fff001fed3c = t562;
    *(uint8_t*)0x7fff001fed3b = t563;
    *(uint8_t*)0x7fff001fed3a = t564;
    *(uint8_t*)0x7fff001fed39 = t565;
    *(uint64_t*)0x7fff001fed38 = v4399;

    // 0x180ba253d: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t566;
    *(uint8_t*)0x7fff001fed4e = t567;
    *(uint8_t*)0x7fff001fed4d = t568;
    *(uint8_t*)0x7fff001fed4c = t569;
    *(uint8_t*)0x7fff001fed4b = t570;
    *(uint8_t*)0x7fff001fed4a = t571;
    *(uint8_t*)0x7fff001fed49 = t572;
    *(uint64_t*)0x7fff001fed48 = v4465;

    // 0x180ba2551: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x1f;
    *(uint8_t*)0x7fff001fed2e = 0xe5;
    *(uint8_t*)0x7fff001fed2d = 0x90;
    *(uint8_t*)0x7fff001fed2c = 0xb6;
    *(uint8_t*)0x7fff001fed2b = 0xa6;
    *(uint8_t*)0x7fff001fed2a = 0x19;
    *(uint8_t*)0x7fff001fed29 = 0x59;
    *(uint64_t*)0x7fff001fed28 = v4491;

    // 0x180ba2638: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4739;

    // 0x180ba2643: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xf4;
    *(uint8_t*)0x7fff001fed86 = 0xf6;
    *(uint8_t*)0x7fff001fed85 = 0xed;
    *(uint8_t*)0x7fff001fed84 = 0x3a;
    *(uint8_t*)0x7fff001fed83 = 0xef;
    *(uint8_t*)0x7fff001fed82 = 0x7f;
    *(uint8_t*)0x7fff001fed81 = 0xdf;
    *(uint64_t*)0x7fff001fed80 = v4756;

    // 0x180ba2692: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x62;
    *(uint8_t*)0x7fff001fed8e = 0x7;
    *(uint8_t*)0x7fff001fed8d = 0x46;
    *(uint8_t*)0x7fff001fed8c = 0x9f;
    *(uint8_t*)0x7fff001fed8b = 0x38;
    *(uint8_t*)0x7fff001fed8a = 0x35;
    *(uint8_t*)0x7fff001fed89 = 0x11;
    *(uint64_t*)0x7fff001fed88 = v4852;

    // 0x180ba26cb: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4916;

    // 0x180ba26d9: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x98;
    *(uint8_t*)0x7fff001fed46 = 0xaa;
    *(uint8_t*)0x7fff001fed45 = 0x54;
    *(uint8_t*)0x7fff001fed44 = 0xc6;
    *(uint8_t*)0x7fff001fed43 = 0xf2;
    *(uint8_t*)0x7fff001fed42 = 0x87;
    *(uint8_t*)0x7fff001fed41 = 0x75;
    *(uint64_t*)0x7fff001fed40 = v4945;

    // 0x180ba275d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x3c;

    // 0x180ba2779: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5141;

    // 0x180ba2796: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5181;

    // 0x180ba27de: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5268;

    // 0x180ba2828: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5355;

    // 0x180ba283d: and r8d, edx
    *(bytes<0>*)<sym> = t573;

    // 0x180ba2840: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t574;
    *(uint8_t*)0x7fff001fedf6 = t575;
    *(uint8_t*)0x7fff001fedf5 = t576;
    *(uint8_t*)0x7fff001fedf4 = t577;
    *(uint8_t*)0x7fff001fedf3 = t578;
    *(uint8_t*)0x7fff001fedf2 = t579;
    *(uint8_t*)0x7fff001fedf1 = t580;
    *(uint64_t*)0x7fff001fedf0 = v5394;

    // 0x180ba2873: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t581;
    *(uint8_t*)0x7fff001fed76 = t582;
    *(uint8_t*)0x7fff001fed75 = t583;
    *(uint8_t*)0x7fff001fed74 = t584;
    *(uint8_t*)0x7fff001fed73 = t585;
    *(uint8_t*)0x7fff001fed72 = t586;
    *(uint8_t*)0x7fff001fed71 = t587;
    *(uint64_t*)0x7fff001fed70 = v5463;

    // 0x180ba289e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x59eb4e826cd21cd;

    // 0x180ba28a1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180ba28b1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x59eb4e826cd21ce;

    // 0x180ba29f1: and r12d, r14d
    *(bytes<0>*)<sym> = t588;

    // 0x180ba29f4: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t589;
    *(uint8_t*)0x7fff001fedd6 = t590;
    *(uint8_t*)0x7fff001fedd5 = t591;
    *(uint8_t*)0x7fff001fedd4 = t592;
    *(uint8_t*)0x7fff001fedd3 = t593;
    *(uint8_t*)0x7fff001fedd2 = t594;
    *(uint8_t*)0x7fff001fedd1 = t595;
    *(uint64_t*)0x7fff001fedd0 = v5901;

    // 0x180ba2a2f: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t596;
    *(uint8_t*)0x7fff001fed96 = t597;
    *(uint8_t*)0x7fff001fed95 = t598;
    *(uint8_t*)0x7fff001fed94 = t599;
    *(uint8_t*)0x7fff001fed93 = t600;
    *(uint8_t*)0x7fff001fed92 = t601;
    *(uint8_t*)0x7fff001fed91 = t602;
    *(uint64_t*)0x7fff001fed90 = v6001;

    // 0x180ba2a3d: mov eax, r8d
    *(bytes<0>*)<sym> = t603;

    // 0x180ba2a40: and eax, 0x7270d2
    *(bytes<0>*)<sym> = t604;

    // 0x180ba2a45: add eax, eax
    *(bytes<0>*)<sym> = t605;

    // 0x180ba2a47: lea ecx, [r8 - 0xd8f2e]
    *(bytes<0>*)<sym> = t606;

    // 0x180ba2a53: and ecx, esi
    *(bytes<0>*)<sym> = t607;

    // 0x180ba2a55: neg eax
    *(bytes<0>*)<sym> = t608;

    // 0x180ba2a57: lea edx, [r8 + rax]
    *(bytes<0>*)<sym> = t609;

    // 0x180ba2a5b: add edx, 0xfff270d2
    *(bytes<0>*)<sym> = t610;

    // 0x180ba2a61: and edx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x180ba2a76: and r12d, 0xff9253cf
    *(bytes<0>*)<sym> = t612;

    // 0x180ba2a80: cmp ecx, 0xf270d2
    *(bytes<0>*)<sym> = t613;

    // 0x180ba2a8c: cmp edx, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x180ba2a92: add edi, r9d
    *(bytes<0>*)<sym> = t615;

    // 0x180ba2a9b: lea r10d, [rdi + r14]
    *(bytes<0>*)<sym> = t616;

    // 0x180ba2aa2: and ecx, ebx
    *(bytes<0>*)<sym> = t617;

    // 0x180ba2aa4: sub r10d, r12d
    *(bytes<0>*)<sym> = t618;

    // 0x180ba2aa7: sub r10d, esi
    *(bytes<0>*)<sym> = t619;

    // 0x180ba2aaa: and ebx, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x180ba2ac2: and r13d, 0x17a4
    *(bytes<0>*)<sym> = t621;

    // 0x180ba2acb: test edi, 0xffffff
    *(bytes<0>*)<sym> = t622;

    // 0x180ba2ad4: and eax, r9d
    *(bytes<0>*)<sym> = t623;

    // 0x180ba2ad9: cmp ecx, r14d
    *(bytes<0>*)<sym> = t624;

    // 0x180ba2ae0: or edi, eax
    *(bytes<0>*)<sym> = t625;

    // 0x180ba2ae4: cmp ebx, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x180ba2ae9: add r12d, esi
    *(bytes<0>*)<sym> = t627;

    // 0x180ba2aec: neg r12d
    *(bytes<0>*)<sym> = t628;

    // 0x180ba2af1: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t629;

    // 0x180ba2afb: and ecx, esi
    *(bytes<0>*)<sym> = t630;

    // 0x180ba2afd: or ecx, eax
    *(bytes<0>*)<sym> = t631;

    // 0x180ba2aff: or ecx, r13d
    *(bytes<0>*)<sym> = t632;

    // 0x180ba2b02: add edi, r10d
    *(bytes<0>*)<sym> = t633;

    // 0x180ba2b05: sub edi, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x180ba2b14: add edi, 0xffff8bd2
    *(bytes<0>*)<sym> = t635;

    // 0x180ba2b44: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6434;

    // 0x180ba2b5b: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5844;

    // 0x180ba2b68: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6492;

    // 0x180ba2b6f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t636;
    *(uint8_t*)0x7fff001fedee = t637;
    *(uint8_t*)0x7fff001feded = t638;
    *(uint8_t*)0x7fff001fedec = t639;
    *(uint8_t*)0x7fff001fedeb = t640;
    *(uint8_t*)0x7fff001fedea = t641;
    *(uint8_t*)0x7fff001fede9 = t642;
    *(uint64_t*)0x7fff001fede8 = v6505;

    // 0x180ba2bee: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t643;
    *(uint8_t*)0x7fff001fee16 = t644;
    *(uint8_t*)0x7fff001fee15 = t645;
    *(uint8_t*)0x7fff001fee14 = t646;
    *(uint8_t*)0x7fff001fee13 = t647;
    *(uint8_t*)0x7fff001fee12 = t648;
    *(uint8_t*)0x7fff001fee11 = t649;
    *(uint64_t*)0x7fff001fee10 = v6675;

    // 0x180ba2bf9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t650;
    *(uint8_t*)0x7fff001fede6 = t651;
    *(uint8_t*)0x7fff001fede5 = t652;
    *(uint8_t*)0x7fff001fede4 = t653;
    *(uint8_t*)0x7fff001fede3 = t654;
    *(uint8_t*)0x7fff001fede2 = t655;
    *(uint8_t*)0x7fff001fede1 = t656;
    *(uint64_t*)0x7fff001fede0 = v6697;

    // 0x180ba2c6d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t657;
    *(uint8_t*)0x7fff001fedde = t658;
    *(uint8_t*)0x7fff001feddd = t659;
    *(uint8_t*)0x7fff001feddc = t660;
    *(uint8_t*)0x7fff001feddb = t661;
    *(uint8_t*)0x7fff001fedda = t662;
    *(uint8_t*)0x7fff001fedd9 = t663;
    *(uint64_t*)0x7fff001fedd8 = v6839;

    // 0x180ba2c7f: and esi, 0x563d81a
    *(bytes<0>*)<sym> = t664;

    // 0x180ba2c87: cmp rdx, rcx
    *(bytes<0>*)<sym> = t665;

    // 0x180ba2ca3: or eax, esi
    *(bytes<0>*)<sym> = t666;

    // 0x180ba2ca5: cmp rcx, r12
    *(bytes<0>*)<sym> = t667;

    // 0x180ba2cc8: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = t668;
    *(uint8_t*)0x7fff001fee46 = t669;
    *(uint8_t*)0x7fff001fee45 = t670;
    *(uint8_t*)0x7fff001fee44 = t671;
    *(uint8_t*)0x7fff001fee43 = t672;
    *(uint8_t*)0x7fff001fee42 = t673;
    *(uint8_t*)0x7fff001fee41 = t674;
    *(uint64_t*)0x7fff001fee40 = v6927;

    // 0x180ba2ccb: mov qword ptr [r15 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t675;
    *(uint8_t*)0x7fff001fee7e = t676;
    *(uint8_t*)0x7fff001fee7d = t677;
    *(uint8_t*)0x7fff001fee7c = t678;
    *(uint8_t*)0x7fff001fee7b = t679;
    *(uint8_t*)0x7fff001fee7a = t680;
    *(uint8_t*)0x7fff001fee79 = t681;
    *(uint64_t*)0x7fff001fee78 = v6573;

    // 0x180ba2cd3: mov qword ptr [r15 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t682;
    *(uint8_t*)0x7fff001feebe = t683;
    *(uint8_t*)0x7fff001feebd = t684;
    *(uint8_t*)0x7fff001feebc = t685;
    *(uint8_t*)0x7fff001feebb = t686;
    *(uint8_t*)0x7fff001feeba = t687;
    *(uint8_t*)0x7fff001feeb9 = t688;
    *(uint64_t*)0x7fff001feeb8 = v6953;

    // 0x180ba2cd7: adc r14d, 0
    *(bytes<0>*)<sym> = t689;

    // 0x180ba2cdb: sub r14d, eax
    *(bytes<0>*)<sym> = t690;

    // 0x180ba2cde: add r14d, 0x2b1ec0d
    *(bytes<0>*)<sym> = t691;

    // 0x180ba2d42: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t692;
    *(uint8_t*)0x7fff001feec6 = t693;
    *(uint8_t*)0x7fff001feec5 = t694;
    *(uint8_t*)0x7fff001feec4 = t695;
    *(uint8_t*)0x7fff001feec3 = t696;
    *(uint8_t*)0x7fff001feec2 = t697;
    *(uint8_t*)0x7fff001feec1 = t698;
    *(uint64_t*)0x7fff001feec0 = v7128;

    // 0x180ba2d49: mov qword ptr [r15 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t699;
    *(uint8_t*)0x7fff001feefe = t700;
    *(uint8_t*)0x7fff001feefd = t701;
    *(uint8_t*)0x7fff001feefc = t702;
    *(uint8_t*)0x7fff001feefb = t703;
    *(uint8_t*)0x7fff001feefa = t704;
    *(uint8_t*)0x7fff001feef9 = t705;
    *(uint64_t*)0x7fff001feef8 = v7052;

    // 0x180ba2d81: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t706;
    *(uint8_t*)0x7fff001fef0e = t707;
    *(uint8_t*)0x7fff001fef0d = t708;
    *(uint8_t*)0x7fff001fef0c = t709;
    *(uint8_t*)0x7fff001fef0b = t710;
    *(uint8_t*)0x7fff001fef0a = t711;
    *(uint8_t*)0x7fff001fef09 = t712;
    *(uint64_t*)0x7fff001fef08 = v7208;

    // 0x180ba2df2: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t713;
    *(uint8_t*)0x7fff001fefb6 = t714;
    *(uint8_t*)0x7fff001fefb5 = t715;
    *(uint8_t*)0x7fff001fefb4 = t716;
    *(uint8_t*)0x7fff001fefb3 = t717;
    *(uint8_t*)0x7fff001fefb2 = t718;
    *(uint8_t*)0x7fff001fefb1 = t719;
    *(uint64_t*)0x7fff001fefb0 = v7334;

    // 0x180ba2e42: mov qword ptr [r15 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t720;
    *(uint8_t*)0x7fff001fefbe = t721;
    *(uint8_t*)0x7fff001fefbd = t722;
    *(uint8_t*)0x7fff001fefbc = t723;
    *(uint8_t*)0x7fff001fefbb = t724;
    *(uint8_t*)0x7fff001fefba = t725;
    *(uint8_t*)0x7fff001fefb9 = t726;
    *(uint64_t*)0x7fff001fefb8 = v7403;

    // 0x180ba2ee3: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t727;
    *(uint8_t*)0x7fff001fefde = t728;
    *(uint8_t*)0x7fff001fefdd = t729;
    *(uint8_t*)0x7fff001fefdc = t730;
    *(uint8_t*)0x7fff001fefdb = t731;
    *(uint8_t*)0x7fff001fefda = t732;
    *(uint8_t*)0x7fff001fefd9 = t733;
    *(uint64_t*)0x7fff001fefd8 = v7578;

    // 0x1803c901b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x1803c9020;

    // 0x1803c9028: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x1803c902d;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t734;
    *(uint8_t*)0x7fff001feff6 = t735;
    *(uint8_t*)0x7fff001feff5 = t736;
    *(uint8_t*)0x7fff001feff4 = t737;
    *(uint8_t*)0x7fff001feff3 = t738;
    *(uint8_t*)0x7fff001feff2 = t739;
    *(uint8_t*)0x7fff001feff1 = t740;
    *(uint64_t*)0x7fff001feff0 = v7841;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t741;
    *(uint8_t*)0x7fff001fefee = t742;
    *(uint8_t*)0x7fff001fefed = t743;
    *(uint8_t*)0x7fff001fefec = t744;
    *(uint8_t*)0x7fff001fefeb = t745;
    *(uint8_t*)0x7fff001fefea = t746;
    *(uint8_t*)0x7fff001fefe9 = t747;
    *(uint64_t*)0x7fff001fefe8 = v7845;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t748;
    *(uint8_t*)0x7fff001fefe6 = t749;
    *(uint8_t*)0x7fff001fefe5 = t750;
    *(uint8_t*)0x7fff001fefe4 = t751;
    *(uint8_t*)0x7fff001fefe3 = t752;
    *(uint8_t*)0x7fff001fefe2 = t753;
    *(uint8_t*)0x7fff001fefe1 = t754;
    *(uint64_t*)0x7fff001fefe0 = v7865;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7855;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t755;
    *(uint8_t*)0x7fff001fefd6 = t756;
    *(uint8_t*)0x7fff001fefd5 = t757;
    *(uint8_t*)0x7fff001fefd4 = t758;
    *(uint8_t*)0x7fff001fefd3 = t759;
    *(uint8_t*)0x7fff001fefd2 = t760;
    *(uint8_t*)0x7fff001fefd1 = t761;
    *(uint64_t*)0x7fff001fefd0 = v7861;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t762;
    *(uint8_t*)0x7fff001fefce = t763;
    *(uint8_t*)0x7fff001fefcd = t764;
    *(uint8_t*)0x7fff001fefcc = t765;
    *(uint8_t*)0x7fff001fefcb = t766;
    *(uint8_t*)0x7fff001fefca = t767;
    *(uint8_t*)0x7fff001fefc9 = t768;
    *(uint64_t*)0x7fff001fefc8 = v7819;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t769;
    *(uint8_t*)0x7fff001fefc6 = t770;
    *(uint8_t*)0x7fff001fefc5 = t771;
    *(uint8_t*)0x7fff001fefc4 = t772;
    *(uint8_t*)0x7fff001fefc3 = t773;
    *(uint8_t*)0x7fff001fefc2 = t774;
    *(uint8_t*)0x7fff001fefc1 = t775;
    *(uint64_t*)0x7fff001fefc0 = v7875;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t776;
    *(uint8_t*)0x7fff001fefbe = t777;
    *(uint8_t*)0x7fff001fefbd = t778;
    *(uint8_t*)0x7fff001fefbc = t779;
    *(uint8_t*)0x7fff001fefbb = t780;
    *(uint8_t*)0x7fff001fefba = t781;
    *(uint8_t*)0x7fff001fefb9 = t782;
    *(uint64_t*)0x7fff001fefb8 = v7853;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v8003;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t783;
    *(uint8_t*)0x7fff001fef9e = t784;
    *(uint8_t*)0x7fff001fef9d = t785;
    *(uint8_t*)0x7fff001fef9c = t786;
    *(uint8_t*)0x7fff001fef9b = t787;
    *(uint8_t*)0x7fff001fef9a = t788;
    *(uint8_t*)0x7fff001fef99 = t789;
    *(uint64_t*)0x7fff001fef98 = v8003;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa16708e1671de6e7: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t790;
    *(uint8_t*)0xa16708e1671de6e7 = t790;

    // 0xa16708e1671de6e9: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t791;
    *(uint8_t*)0xa16708e1671de6e7 = t791;

    // 0xa16708e1671de6eb: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t792;
    *(uint8_t*)0xa16708e1671de6e7 = t792;

    // 0xa16708e1671de6ed: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t793;
    *(uint8_t*)0xa16708e1671de6e7 = t793;

    // 0xa16708e1671de6ef: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t794;
    *(uint8_t*)0xa16708e1671de6e7 = t794;

    // 0xa16708e1671de6f1: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t795;
    *(uint8_t*)0xa16708e1671de6e7 = t795;

    // 0xa16708e1671de6f3: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t796;
    *(uint8_t*)0xa16708e1671de6e7 = t796;

    // 0xa16708e1671de6f5: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t797;
    *(uint8_t*)0xa16708e1671de6e7 = t797;

    // 0xa16708e1671de6f7: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t798;
    *(uint8_t*)0xa16708e1671de6e7 = t798;

    // 0xa16708e1671de6f9: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t799;
    *(uint8_t*)0xa16708e1671de6e7 = t799;

    // 0xa16708e1671de6fb: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t800;
    *(uint8_t*)0xa16708e1671de6e7 = t800;

    // 0xa16708e1671de6fd: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t801;
    *(uint8_t*)0xa16708e1671de6e7 = t801;

    // 0xa16708e1671de6ff: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t802;
    *(uint8_t*)0xa16708e1671de6e7 = t802;

    // 0xa16708e1671de701: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t803;
    *(uint8_t*)0xa16708e1671de6e7 = t803;

    // 0xa16708e1671de703: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t804;
    *(uint8_t*)0xa16708e1671de6e7 = t804;

    // 0xa16708e1671de705: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t805;
    *(uint8_t*)0xa16708e1671de6e7 = t805;

    // 0xa16708e1671de707: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t806;
    *(uint8_t*)0xa16708e1671de6e7 = t806;

    // 0xa16708e1671de709: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t807;
    *(uint8_t*)0xa16708e1671de6e7 = t807;

    // 0xa16708e1671de70b: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t808;
    *(uint8_t*)0xa16708e1671de6e7 = t808;

    // 0xa16708e1671de70d: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t809;
    *(uint8_t*)0xa16708e1671de6e7 = t809;

    // 0xa16708e1671de70f: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t810;
    *(uint8_t*)0xa16708e1671de6e7 = t810;

    // 0xa16708e1671de711: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t811;
    *(uint8_t*)0xa16708e1671de6e7 = t811;

    // 0xa16708e1671de713: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t812;
    *(uint8_t*)0xa16708e1671de6e7 = t812;

    // 0xa16708e1671de715: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t813;
    *(uint8_t*)0xa16708e1671de6e7 = t813;

    // 0xa16708e1671de717: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t814;
    *(uint8_t*)0xa16708e1671de6e7 = t814;

    // 0xa16708e1671de719: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t815;
    *(uint8_t*)0xa16708e1671de6e7 = t815;

    // 0xa16708e1671de71b: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t816;
    *(uint8_t*)0xa16708e1671de6e7 = t816;

    // 0xa16708e1671de71d: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t817;
    *(uint8_t*)0xa16708e1671de6e7 = t817;

    // 0xa16708e1671de71f: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t818;
    *(uint8_t*)0xa16708e1671de6e7 = t818;

    // 0xa16708e1671de721: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t819;
    *(uint8_t*)0xa16708e1671de6e7 = t819;

    // 0xa16708e1671de723: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t820;
    *(uint8_t*)0xa16708e1671de6e7 = t820;

    // 0xa16708e1671de725: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t821;
    *(uint8_t*)0xa16708e1671de6e7 = t821;

    // 0xa16708e1671de727: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t822;
    *(uint8_t*)0xa16708e1671de6e7 = t822;

    // 0xa16708e1671de729: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t823;
    *(uint8_t*)0xa16708e1671de6e7 = t823;

    // 0xa16708e1671de72b: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t824;
    *(uint8_t*)0xa16708e1671de6e7 = t824;

    // 0xa16708e1671de72d: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t825;
    *(uint8_t*)0xa16708e1671de6e7 = t825;

    // 0xa16708e1671de72f: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t826;
    *(uint8_t*)0xa16708e1671de6e7 = t826;

    // 0xa16708e1671de731: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t827;
    *(uint8_t*)0xa16708e1671de6e7 = t827;

    // 0xa16708e1671de733: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t828;
    *(uint8_t*)0xa16708e1671de6e7 = t828;

    // 0xa16708e1671de735: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t829;
    *(uint8_t*)0xa16708e1671de6e7 = t829;

    // 0xa16708e1671de737: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t830;
    *(uint8_t*)0xa16708e1671de6e7 = t830;

    // 0xa16708e1671de739: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t831;
    *(uint8_t*)0xa16708e1671de6e7 = t831;

    // 0xa16708e1671de73b: add byte ptr [rax], al
    *(uint8_t*)0xa16708e1671de6e7 = t832;
    *(uint8_t*)0xa16708e1671de6e7 = t832;
```
