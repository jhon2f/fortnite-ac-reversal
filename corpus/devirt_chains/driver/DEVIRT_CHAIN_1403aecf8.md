# Devirtualized pseudocode — chain driver_1403aecf8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aecf8` |
| seed | `0xcb738f47edd84b9d` |
| insns_emulated | `1444` |
| expected_insns | `1280` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1274 |
| raw mem_writes | 1613 |
| stmts after lifting | 2887 |
| constant-only writes before fold | 1546 |
| constant-only writes after fold  | 1546 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 824 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2842 - v2792)
    t2 = (v2846 - v2798)
    t3 = (v2862 + v2854)
    t4 = (v2910 - v2874)
    t5 = (v2926 + v2918)
    t6 = (v2864 - v2874)
    t7 = (v2798 + v2792)
    t8 = (v3010 + v2874)
    t9 = (v3002 - v2936)
   t10 = (v3018 + v2936)
   t11 = (v3161 * v3148)
   t12 = zext<?>(v3182)
   t13 = zext<?>(v3197)
   t14 = (v3215 * v3213)
   t15 = (v3232 + v3217)
   t16 = (v2792 - v2844)
   t17 = (v3464 + v3457)
   t18 = (v3472 - v3480)
   t19 = (v3492 + v3484)
   t20 = (v3502 + v3480)
   t21 = (v3525 - v3523)
   t22 = (v3538 - v3516)
   t23 = (v3554 + v3546)
   t24 = (v3574 + v3582)
   t25 = (v3953 ^ v3951)
   t26 = (v3955 * v3951)
   t27 = (v3966 >> 0x3c)
   t28 = (v3975 >> 0x20)
   t29 = (v3977 >> (zext<64>(extract<7:0>(v3968)) & 0x3f))
   t30 = (v4004 ^ v4002)
   t31 = (v4006 * v4002)
   t32 = (v4017 >> 0x3c)
   t33 = (v4026 >> 0x20)
   t34 = (v4028 >> (zext<64>(extract<7:0>(v4019)) & 0x3f))
   t35 = (v3984 ^ v3962)
   t36 = (v4042 * v3951)
   t37 = (v4035 ^ v4013)
   t38 = (v4053 * v4002)
   t39 = (v4068 ^ v4064)
   t40 = (v4070 * v4064)
   t41 = (v4081 >> 0x3c)
   t42 = (v4090 >> 0x20)
   t43 = (v4092 >> (zext<64>(extract<7:0>(v4083)) & 0x3f))
   t44 = (v4099 ^ v4077)
   t45 = (v4106 * v4064)
   t46 = (v4113 ^ v4049)
   t47 = (v4126 ^ v4124)
   t48 = (v4139 * v4124)
   t49 = (v4150 >> 0x3c)
   t50 = (v4159 >> 0x20)
   t51 = (v4161 >> (zext<64>(extract<7:0>(v4152)) & 0x3f))
   t52 = (v4175 ^ v4117)
   t53 = (v4168 ^ v4146)
   t54 = (v4184 * v4124)
   t55 = (v4191 ^ v4049)
   t56 = (v4202 ^ v4195)
   t57 = (v3506 + v2782)
   t58 = (v4211 + 0xfffffffffffffe50)
   t59 = -(v3506)
   t60 = (v4060 ^ v4049)
   t61 = (v4277 + v4259)
   t62 = (v4204 | v4177)
   t63 = concat(0x0, ((v4299 == 1) ? 0x1 : 0x0))
   t64 = (v4066 ^ v4303)
   t65 = (v4305 * v4303)
   t66 = (v4316 >> 0x3c)
   t67 = (v4325 >> 0x20)
   t68 = (v4327 >> (zext<64>(extract<7:0>(v4318)) & 0x3f))
   t69 = (v4334 ^ v4312)
   t70 = (v4341 * v4303)
   t71 = (v4348 ^ v4049)
   t72 = concat(0x0, ((v4367 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4373)
   t74 = (v4279 * v4381)
   t75 = (v4513 - v4498)
   t76 = (v4536 + v4498)
   t77 = (v4993 - v4985)
   t78 = (v5003 + v4995)
   t79 = (v5160 - v5037)
   t80 = (v5539 - v5037)
   t81 = (v5541 - v5549)
   t82 = (v5563 ^ v5559)
   t83 = (v5565 * v5559)
   t84 = (v5576 >> 0x3c)
   t85 = (v5585 >> 0x20)
   t86 = (v5587 >> (zext<64>(extract<7:0>(v5578)) & 0x3f))
   t87 = (v5601 + v5551)
   t88 = (v5594 ^ v5572)
   t89 = (v5611 * v5559)
   t90 = (v5624 ^ v5622)
   t91 = (v5628 * v5622)
   t92 = (v5639 >> 0x3c)
   t93 = (v5648 >> 0x20)
   t94 = (v5650 >> (zext<64>(extract<7:0>(v5641)) & 0x3f))
   t95 = (v5657 ^ v5635)
   t96 = (v5664 * v5622)
   t97 = (v5671 ^ v5618)
   t98 = (v5686 ^ v5679)
   t99 = concat(0x0, ((v5700 == 1) ? 0x1 : 0x0))
  t100 = (v5717 ^ v5715)
  t101 = (v5721 * v5715)
  t102 = (v5732 >> 0x3c)
  t103 = (v5741 >> 0x20)
  t104 = (v5743 >> (zext<64>(extract<7:0>(v5734)) & 0x3f))
  t105 = (v5750 ^ v5728)
  t106 = (v5778 * v5715)
  t107 = (v5785 ^ v5618)
  t108 = (v5796 ^ v5789)
  t109 = (v5807 ^ v5805)
  t110 = (v5809 * v5805)
  t111 = (v5820 >> 0x3c)
  t112 = (v5829 >> 0x20)
  t113 = (v5831 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
  t114 = (v5838 ^ v5816)
  t115 = (v5845 * v5805)
  t116 = (v5852 ^ v5618)
  t117 = (v5863 ^ v5856)
  t118 = (v5865 | v5798)
  t119 = (v5695 | v5872)
  t120 = concat(0x0, ((v5902 == 0) ? 0x1 : 0x0))
  t121 = zext<?>(v5906)
  t122 = (v6042 + v5037)
  t123 = (v6052 - v6044)
  t124 = concat(extract<63:8>(v5907), 0x0)
  t125 = zext<?>(v6241)
  t126 = concat(extract<63:8>(v6242), 0x0)
  t127 = (v6360 - v5037)
  t128 = (v6362 - v5183)
  t129 = (v6394 + v6386)
  t130 = (v6044 + v4605)
  t131 = (v6420 + v6412)
  t132 = (v6482 * v6484)
  t133 = (v6486 - v6475)
  t134 = (v6490 + v6498)
  t135 = (v6500 * v4374)
  t136 = (v6508 + v6475)
  t137 = (v6520 - v6512)
  t138 = (v6534 - v6512)
  t139 = (v6536 - v6530)
  t140 = (v6544 + v6498)
  t141 = zext<?>(v6590)
  t142 = zext<?>(v6593)
  t143 = zext<?>(v6603)
  t144 = zext<?>(v6606)
  t145 = zext<?>(v6614)
  t146 = zext<?>(v6623)
  t147 = zext<?>(v6626)
  t148 = zext<?>(v6634)
  t149 = zext<?>(v6643)
  t150 = zext<?>(v6652)
  t151 = zext<?>(v6661)
  t152 = (v6669 >> 0x1a)
  t153 = zext<?>(v6678)
  t154 = zext<?>(v6681)
  t155 = (v6696 >> 0x19)
  t156 = zext<?>(v6705)
  t157 = zext<?>(v6713)
  t158 = zext<?>(v6716)
  t159 = concat(0x0, (((~(v6734) & ~(v6738)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6767)
  t161 = (v6588 >> 0x34)
  t162 = (v6776 >> 0x33)
  t163 = zext<?>(v6792)
  t164 = zext<?>(v6800)
  t165 = zext<?>(v6811)
  t166 = zext<?>(v6820)
  t167 = zext<?>(v6831)
  t168 = (v6821 << 0x1a)
  t169 = (v6839 | v6740)
  t170 = zext<?>(v6853)
  t171 = zext<?>(v6862)
  t172 = concat(0x0, (((~(v6890) & ~(v6894)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v6898)
  t174 = zext<?>(v6906)
  t175 = concat(0x0, ((v6927 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v6931)
  t177 = zext<?>(v6939)
  t178 = concat(0x0, ((v6956 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v6964)
  t180 = concat(0x0, ((v6985 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v6989)
  t182 = zext<?>(v6999)
  t183 = zext<?>(v7008)
  t184 = concat(0x0, ((v7025 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v7033)
  t186 = zext<?>(v7041)
  t187 = concat(extract<63:16>(v6801), ((extract<15:0>(v6800) + 0x272) + zext<?>(v7054)))
  t188 = zext<?>(v7068)
  t189 = (v7069 << 0x34)
  t190 = (v6846 & v7084)
  t191 = (v7086 + v7077)
  t192 = zext<?>(v7101)
  t193 = zext<?>(v7110)
  t194 = zext<?>(v7119)
  t195 = zext<?>(v7128)
  t196 = (v7120 << 0x1a)
  t197 = (v7136 + v6662)
  t198 = (v7151 - v6512)
  t199 = (v7093 + v7153)
  t200 = (v7172 - v6530)
  t201 = (v7212 - v7204)
  t202 = concat(0x0, (((~(v7239) & ~(v7243)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v7247)
  t204 = zext<?>(v7255)
  t205 = (v7143 & v7264)
  t206 = zext<?>(v7273)
  t207 = (v7274 << 0x34)
  t208 = (v7266 | v7282)
  t209 = (v7296 * v7289)
  t210 = (v7298 + v7153)
  t211 = (v7302 - v6530)
  t212 = (v7318 - v7200)
  t213 = (v6530 + v6512)
  t214 = (v7334 + v7204)
  t215 = (v7396 + v7388)
  t216 = (v7531 * v7533)
  t217 = (v7539 & v7541)
  t218 = (v7543 + v7543)
  t219 = (v7535 + v7541)
  t220 = (v7558 - v7550)
  t221 = (v7570 >> 0x25)
  t222 = (v7579 >> 0x25)
  t223 = zext<?>(v7588)
  t224 = (v7598 & v7596)
  t225 = (v7560 & v7596)
  t226 = (v7614 >> 0x26)
  t227 = (v7623 >> 0x26)
  t228 = zext<?>(v7640)
  t229 = (v7562 & v7596)
  t230 = zext<?>(v7664)
  t231 = (v7665 << 0x26)
  t232 = (v7686 | v7649)
  t233 = (v7535 - v7693)
  t234 = (v7700 * v7708)
  t235 = (v7533 - v7693)
  t236 = (v7714 - v7710)
  t237 = (v7710 + v7693)
  t238 = (v7738 + v7730)
  t239 = (v7761 * v7289)
  t240 = concat(0x0, ((v7780 == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v7786)
  t242 = (v7787 | v2959)
  t243 = (v7801 * v7289)
  t244 = (v7803 + v7541)
  t245 = (v7807 * v7817)
  t246 = (v7824 + v7763)
  t247 = (v7882 * v3148)
  t248 = (v7893 - v7693)
  t249 = (v7504 | v7708)
  t250 = (v7907 * v7895)
  t251 = (v7914 + v7693)
  t252 = (v7903 + v3163)
  t253 = (v8257 & 0xffffffffffffff00)
  t254 = (v8266 + v8259)
  t255 = (v8270 * v8268)
  t256 = (v8272 - v8255)
  t257 = (v8424 | v8259)
  t258 = (v8433 * v8426)
  t259 = (v8435 - v8332)
  t260 = zext<?>(v8616)
  t261 = concat(extract<63:8>(v8617), 0x0)
  t262 = (v8845 * v8847)
  t263 = (v8853 * v8847)
  t264 = (v8847 | v8859)
  t265 = (v8861 * v8868)
  t266 = (v8874 - v8870)
  t267 = (v8884 + v8876)
  t268 = (v8868 - v8870)
  t269 = (v8900 - v8896)
  t270 = (v8876 - v8896)
  t271 = (v8916 + v5918)
  t272 = (v8870 + v3163)
  t273 = (v8950 + v8896)
  t274 = (v8993 - v8995)
  t275 = (v9005 + v8995)
  t276 = (v9017 - v9009)
  t277 = (v9027 + v9019)
  t278 = (v8849 + v9041)
  t279 = (v9041 - v9009)
  t280 = (v9051 + v5521)
  t281 = (v9075 + v9067)
  t282 = (v9099 - v9091)
  t283 = -(v9091)
  t284 = (v9125 - v9123)
  t285 = (v9141 + v9133)
  t286 = (v9009 + v9123)
  t287 = (v9185 + v9177)
  t288 = (v9249 + v8855)
  t289 = (v8855 - v9259)
  t290 = (v9271 + v9263)
  t291 = (v9263 - v9281)
  t292 = (v9293 + v9285)
  t293 = (v9315 + v9307)
  t294 = (v9337 + v9329)
  t295 = (v9043 + v9259)
  t296 = (v9351 + v9281)
  t297 = (v9391 + v9383)
  t298 = (v9393 + v6454)
  t299 = (v9585 * v9583)
  t300 = (v9591 >> 0x20)
  t301 = (v9600 >> 0x3c)
  t302 = (v9609 >> (zext<64>(extract<7:0>(v9602)) & 0x3f))
  t303 = (v9611 ^ v9587)
  t304 = (v9626 * v9583)
  t305 = (v9633 ^ v9581)
  t306 = (v9593 >> (zext<64>(extract<7:0>(v9602)) & 0x3f))
  t307 = (v9644 ^ v9587)
  t308 = (v9651 * v9583)
  t309 = (v9658 ^ v9581)
  t310 = (v9669 * v9662)
  t311 = (v9675 ^ v9671)
  t312 = (v9701 * v9637)
  t313 = -(v9703)
  t314 = (v9734 * v9662)
  t315 = (v9740 ^ v9736)
  t316 = (v9749 * v9637)
  t317 = -(v9751)
  t318 = (v9677 + v9491)
  t319 = (v9786 * v9662)
  t320 = (v9792 ^ v9788)
  t321 = concat(extract<63:8>(v9801), 0x0)
  t322 = concat(extract<63:8>(v9801), 0x8)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2050)
  t331 = extract<55:48>(v2050)
  t332 = extract<47:40>(v2050)
  t333 = extract<39:32>(v2050)
  t334 = extract<31:24>(v2050)
  t335 = extract<23:16>(v2050)
  t336 = extract<15:8>(v2050)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v2403)
  t387 = extract<55:48>(v2403)
  t388 = extract<47:40>(v2403)
  t389 = extract<39:32>(v2403)
  t390 = extract<31:24>(v2403)
  t391 = extract<23:16>(v2403)
  t392 = extract<15:8>(v2403)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v3048)
  t408 = extract<55:48>(v3048)
  t409 = extract<47:40>(v3048)
  t410 = extract<39:32>(v3048)
  t411 = extract<31:24>(v3048)
  t412 = extract<23:16>(v3048)
  t413 = extract<15:8>(v3048)
  t414 = extract<63:56>(v3148)
  t415 = extract<55:48>(v3148)
  t416 = extract<47:40>(v3148)
  t417 = extract<39:32>(v3148)
  t418 = extract<31:24>(v3148)
  t419 = extract<23:16>(v3148)
  t420 = extract<15:8>(v3148)
  t421 = -(extract<31:0>(v3163))
  t422 = (v3182 + extract<31:0>(v3163))
  t423 = extract<31:24>(v3197)
  t424 = extract<23:16>(v3197)
  t425 = extract<15:8>(v3197)
  t426 = extract<63:56>(v3217)
  t427 = extract<55:48>(v3217)
  t428 = extract<47:40>(v3217)
  t429 = extract<39:32>(v3217)
  t430 = extract<31:24>(v3217)
  t431 = extract<23:16>(v3217)
  t432 = extract<15:8>(v3217)
  t433 = extract<63:56>(v3234)
  t434 = extract<55:48>(v3234)
  t435 = extract<47:40>(v3234)
  t436 = extract<39:32>(v3234)
  t437 = extract<31:24>(v3234)
  t438 = extract<23:16>(v3234)
  t439 = extract<15:8>(v3234)
  t440 = extract<63:56>(v3525)
  t441 = extract<55:48>(v3525)
  t442 = extract<47:40>(v3525)
  t443 = extract<39:32>(v3525)
  t444 = extract<31:24>(v3525)
  t445 = extract<23:16>(v3525)
  t446 = extract<15:8>(v3525)
  t447 = extract<63:56>(v3586)
  t448 = extract<55:48>(v3586)
  t449 = extract<47:40>(v3586)
  t450 = extract<39:32>(v3586)
  t451 = extract<31:24>(v3586)
  t452 = extract<23:16>(v3586)
  t453 = extract<15:8>(v3586)
  t454 = extract<63:56>(v3163)
  t455 = extract<55:48>(v3163)
  t456 = extract<47:40>(v3163)
  t457 = extract<39:32>(v3163)
  t458 = extract<31:24>(v3163)
  t459 = extract<23:16>(v3163)
  t460 = extract<15:8>(v3163)
  t461 = extract<63:56>(v4213)
  t462 = extract<55:48>(v4213)
  t463 = extract<47:40>(v4213)
  t464 = extract<39:32>(v4213)
  t465 = extract<31:24>(v4213)
  t466 = extract<23:16>(v4213)
  t467 = extract<15:8>(v4213)
  t468 = extract<63:56>(v4259)
  t469 = extract<55:48>(v4259)
  t470 = extract<47:40>(v4259)
  t471 = extract<39:32>(v4259)
  t472 = extract<31:24>(v4259)
  t473 = extract<23:16>(v4259)
  t474 = extract<15:8>(v4259)
  t475 = (v4352 - v4359)
  t476 = (extract<31:0>(v4371) & extract<31:0>(v4301))
  t477 = extract<63:56>(v4374)
  t478 = extract<55:48>(v4374)
  t479 = extract<47:40>(v4374)
  t480 = extract<39:32>(v4374)
  t481 = extract<31:24>(v4373)
  t482 = extract<23:16>(v4373)
  t483 = extract<15:8>(v4373)
  t484 = extract<63:56>(v4618)
  t485 = extract<55:48>(v4618)
  t486 = extract<47:40>(v4618)
  t487 = extract<39:32>(v4618)
  t488 = extract<31:24>(v4618)
  t489 = extract<23:16>(v4618)
  t490 = extract<15:8>(v4618)
  t491 = extract<63:56>(v4631)
  t492 = extract<55:48>(v4631)
  t493 = extract<47:40>(v4631)
  t494 = extract<39:32>(v4631)
  t495 = extract<31:24>(v4631)
  t496 = extract<23:16>(v4631)
  t497 = extract<15:8>(v4631)
  t498 = extract<63:56>(v4644)
  t499 = extract<55:48>(v4644)
  t500 = extract<47:40>(v4644)
  t501 = extract<39:32>(v4644)
  t502 = extract<31:24>(v4644)
  t503 = extract<23:16>(v4644)
  t504 = extract<15:8>(v4644)
  t505 = extract<63:56>(v4657)
  t506 = extract<55:48>(v4657)
  t507 = extract<47:40>(v4657)
  t508 = extract<39:32>(v4657)
  t509 = extract<31:24>(v4657)
  t510 = extract<23:16>(v4657)
  t511 = extract<15:8>(v4657)
  t512 = extract<63:56>(v4670)
  t513 = extract<55:48>(v4670)
  t514 = extract<47:40>(v4670)
  t515 = extract<39:32>(v4670)
  t516 = extract<31:24>(v4670)
  t517 = extract<23:16>(v4670)
  t518 = extract<15:8>(v4670)
  t519 = extract<63:56>(v4683)
  t520 = extract<55:48>(v4683)
  t521 = extract<47:40>(v4683)
  t522 = extract<39:32>(v4683)
  t523 = extract<31:24>(v4683)
  t524 = extract<23:16>(v4683)
  t525 = extract<15:8>(v4683)
  t526 = extract<7:0>(v3197)
  t527 = extract<63:56>(v5183)
  t528 = extract<55:48>(v5183)
  t529 = extract<47:40>(v5183)
  t530 = extract<39:32>(v5183)
  t531 = extract<31:24>(v5183)
  t532 = extract<23:16>(v5183)
  t533 = extract<15:8>(v5183)
  t534 = extract<63:56>(v5290)
  t535 = extract<55:48>(v5290)
  t536 = extract<47:40>(v5290)
  t537 = extract<39:32>(v5290)
  t538 = extract<31:24>(v5290)
  t539 = extract<23:16>(v5290)
  t540 = extract<15:8>(v5290)
  t541 = extract<63:56>(v5872)
  t542 = extract<55:48>(v5872)
  t543 = extract<47:40>(v5872)
  t544 = extract<39:32>(v5872)
  t545 = extract<31:24>(v5872)
  t546 = extract<23:16>(v5872)
  t547 = extract<15:8>(v5872)
  t548 = extract<31:0>(v5904)
  t549 = ((v5902 == 0) ? 0x1 : 0x0)
  t550 = extract<31:0>(v6083)
  t551 = extract<63:56>(v6454)
  t552 = extract<55:48>(v6454)
  t553 = extract<47:40>(v6454)
  t554 = extract<39:32>(v6454)
  t555 = extract<31:24>(v6454)
  t556 = extract<23:16>(v6454)
  t557 = extract<15:8>(v6454)
  t558 = extract<63:56>(v6552)
  t559 = extract<55:48>(v6552)
  t560 = extract<47:40>(v6552)
  t561 = extract<39:32>(v6552)
  t562 = extract<31:24>(v6552)
  t563 = extract<23:16>(v6552)
  t564 = extract<15:8>(v6552)
  t565 = extract<31:0>(v6588)
  t566 = (v6590 & 0x3ffffff)
  t567 = (v6603 & 0x81f663)
  t568 = (v6606 + v6606)
  t569 = extract<31:0>((v6588 + v6601))
  t570 = (v6623 & 0x3ffffff)
  t571 = -(v6614)
  t572 = (v6634 + extract<31:0>(v6588))
  t573 = (v6643 + 0x81f663)
  t574 = (v6652 & 0x3ffffff)
  t575 = extract<31:0>(v6671)
  t576 = (v6678 & 0x3ffffff)
  t577 = extract<31:24>(v6681)
  t578 = extract<23:16>(v6681)
  t579 = extract<15:8>(v6681)
  t580 = (extract<31:0>(v6698) & 0x1bff416)
  t581 = (v6713 - v6705)
  t582 = (v6661 - v6626)
  t583 = extract<63:56>(v6662)
  t584 = extract<55:48>(v6662)
  t585 = extract<47:40>(v6662)
  t586 = extract<39:32>(v6662)
  t587 = extract<31:24>(v6661)
  t588 = extract<23:16>(v6661)
  t589 = extract<15:8>(v6661)
  t590 = (v6626 - v6593)
  t591 = (0xdffa0b + zext<?>(v6757))
  t592 = (extract<31:0>(v6785) & 0x4e4)
  t593 = (extract<31:0>(v6778) - v6792)
  t594 = (v6767 + v6716)
  t595 = (v6811 - extract<31:0>(v6753))
  t596 = (v6820 & 0x3ffffff)
  t597 = (v6767 + extract<31:0>(v6671))
  t598 = (v6853 & 0x3ffffff)
  t599 = extract<63:56>(v6863)
  t600 = extract<55:48>(v6863)
  t601 = extract<47:40>(v6863)
  t602 = extract<39:32>(v6863)
  t603 = extract<31:24>(v6862)
  t604 = extract<23:16>(v6862)
  t605 = extract<15:8>(v6862)
  t606 = (v6831 - v6862)
  t607 = (v6705 | extract<31:0>(v6753))
  t608 = -(v6898)
  t609 = (v6906 & 0x3ffffff)
  t610 = (extract<31:0>(v6929) & extract<31:0>(v6753))
  t611 = (extract<31:0>(v6896) | v6931)
  t612 = (v6626 - 0x81f663)
  t613 = (extract<31:0>(v6671) + extract<31:0>(v6962))
  t614 = (v6964 & 0x3ffffff)
  t615 = (extract<31:0>(v6987) & extract<31:0>(v6962))
  t616 = (v6964 + 0xdffa0b)
  t617 = (v6999 & 0x3ffffff)
  t618 = (v7008 - 0xdffa0b)
  t619 = (extract<31:0>(v7031) | v6989)
  t620 = (v7033 + v6800)
  t621 = (v6862 - v6681)
  t622 = (extract<31:0>(v7060) - v6939)
  t623 = (v6716 + extract<31:0>(v6962))
  t624 = (v7101 - extract<31:0>(v6753))
  t625 = (v7110 + 0xdffa0b)
  t626 = (0x3ffffff & v7119)
  t627 = extract<63:56>(v7153)
  t628 = extract<55:48>(v7153)
  t629 = extract<47:40>(v7153)
  t630 = extract<39:32>(v7153)
  t631 = extract<31:24>(v7153)
  t632 = extract<23:16>(v7153)
  t633 = extract<15:8>(v7153)
  t634 = (v7128 - v7008)
  t635 = (extract<31:0>(v7245) | v6931)
  t636 = (v7041 - v7247)
  t637 = (v7255 + 0x272)
  t638 = extract<63:56>(v7422)
  t639 = extract<55:48>(v7422)
  t640 = extract<47:40>(v7422)
  t641 = extract<39:32>(v7422)
  t642 = extract<31:24>(v7422)
  t643 = extract<23:16>(v7422)
  t644 = extract<15:8>(v7422)
  t645 = extract<63:56>(v7412)
  t646 = extract<55:48>(v7412)
  t647 = extract<47:40>(v7412)
  t648 = extract<39:32>(v7412)
  t649 = extract<31:24>(v7412)
  t650 = extract<23:16>(v7412)
  t651 = extract<15:8>(v7412)
  t652 = (extract<31:0>(v7572) & extract<31:0>(v7581))
  t653 = (v7607 - v7600)
  t654 = ((extract<31:0>(v7625) + extract<31:0>(v7616)) + zext<?>(v7634))
  t655 = (v7607 - v7649)
  t656 = (v7640 - (v7588 + zext<?>(v7658)))
  t657 = extract<63:56>(v7527)
  t658 = extract<55:48>(v7527)
  t659 = extract<47:40>(v7527)
  t660 = extract<39:32>(v7527)
  t661 = extract<31:24>(v7527)
  t662 = extract<23:16>(v7527)
  t663 = extract<15:8>(v7527)
  t664 = extract<63:56>(v7742)
  t665 = extract<55:48>(v7742)
  t666 = extract<47:40>(v7742)
  t667 = extract<39:32>(v7742)
  t668 = extract<31:24>(v7742)
  t669 = extract<23:16>(v7742)
  t670 = extract<15:8>(v7742)
  t671 = (extract<31:0>(v7784) & extract<31:0>(v7782))
  t672 = extract<63:56>(v7828)
  t673 = extract<55:48>(v7828)
  t674 = extract<47:40>(v7828)
  t675 = extract<39:32>(v7828)
  t676 = extract<31:24>(v7828)
  t677 = extract<23:16>(v7828)
  t678 = extract<15:8>(v7828)
  t679 = extract<63:56>(v7918)
  t680 = extract<55:48>(v7918)
  t681 = extract<47:40>(v7918)
  t682 = extract<39:32>(v7918)
  t683 = extract<31:24>(v7918)
  t684 = extract<23:16>(v7918)
  t685 = extract<15:8>(v7918)
  t686 = extract<63:56>(v8219)
  t687 = extract<55:48>(v8219)
  t688 = extract<47:40>(v8219)
  t689 = extract<39:32>(v8219)
  t690 = extract<31:24>(v8219)
  t691 = extract<23:16>(v8219)
  t692 = extract<15:8>(v8219)
  t693 = extract<63:56>(v8451)
  t694 = extract<55:48>(v8451)
  t695 = extract<47:40>(v8451)
  t696 = extract<39:32>(v8451)
  t697 = extract<31:24>(v8451)
  t698 = extract<23:16>(v8451)
  t699 = extract<15:8>(v8451)
  t700 = extract<63:56>(v8489)
  t701 = extract<55:48>(v8489)
  t702 = extract<47:40>(v8489)
  t703 = extract<39:32>(v8489)
  t704 = extract<31:24>(v8489)
  t705 = extract<23:16>(v8489)
  t706 = extract<15:8>(v8489)
  t707 = extract<63:56>(v8974)
  t708 = extract<55:48>(v8974)
  t709 = extract<47:40>(v8974)
  t710 = extract<39:32>(v8974)
  t711 = extract<31:24>(v8974)
  t712 = extract<23:16>(v8974)
  t713 = extract<15:8>(v8974)
  t714 = extract<63:56>(v9201)
  t715 = extract<55:48>(v9201)
  t716 = extract<47:40>(v9201)
  t717 = extract<39:32>(v9201)
  t718 = extract<31:24>(v9201)
  t719 = extract<23:16>(v9201)
  t720 = extract<15:8>(v9201)
  t721 = extract<63:56>(v9471)
  t722 = extract<55:48>(v9471)
  t723 = extract<47:40>(v9471)
  t724 = extract<39:32>(v9471)
  t725 = extract<31:24>(v9471)
  t726 = extract<23:16>(v9471)
  t727 = extract<15:8>(v9471)
  t728 = extract<63:56>(v9447)
  t729 = extract<55:48>(v9447)
  t730 = extract<47:40>(v9447)
  t731 = extract<39:32>(v9447)
  t732 = extract<31:24>(v9447)
  t733 = extract<23:16>(v9447)
  t734 = extract<15:8>(v9447)
  t735 = extract<63:56>(v9455)
  t736 = extract<55:48>(v9455)
  t737 = extract<47:40>(v9455)
  t738 = extract<39:32>(v9455)
  t739 = extract<31:24>(v9455)
  t740 = extract<23:16>(v9455)
  t741 = extract<15:8>(v9455)
  t742 = extract<63:56>(v9487)
  t743 = extract<55:48>(v9487)
  t744 = extract<47:40>(v9487)
  t745 = extract<39:32>(v9487)
  t746 = extract<31:24>(v9487)
  t747 = extract<23:16>(v9487)
  t748 = extract<15:8>(v9487)
  t749 = extract<63:56>(v9485)
  t750 = extract<55:48>(v9485)
  t751 = extract<47:40>(v9485)
  t752 = extract<39:32>(v9485)
  t753 = extract<31:24>(v9485)
  t754 = extract<23:16>(v9485)
  t755 = extract<15:8>(v9485)
  t756 = extract<63:56>(-(v9742))
  t757 = extract<55:48>(-(v9742))
  t758 = extract<47:40>(-(v9742))
  t759 = extract<39:32>(-(v9742))
  t760 = extract<31:24>(-(v9742))
  t761 = extract<23:16>(-(v9742))
  t762 = extract<15:8>(-(v9742))
  t763 = -(v9742)
  t764 = (v9801 - 0x40)
  t765 = (v9801 - 0x320)
  t766 = extract<63:56>(v9782)
  t767 = extract<55:48>(v9782)
  t768 = extract<47:40>(v9782)
  t769 = extract<39:32>(v9782)
  t770 = extract<31:24>(v9782)
  t771 = extract<23:16>(v9782)
  t772 = extract<15:8>(v9782)
  t773 = extract<63:56>(v9801)
  t774 = extract<55:48>(v9801)
  t775 = extract<47:40>(v9801)
  t776 = extract<39:32>(v9801)
  t777 = extract<31:24>(v9801)
  t778 = extract<23:16>(v9801)
  t779 = extract<15:8>(v9801)
  t780 = extract<63:56>(v9809)
  t781 = extract<55:48>(v9809)
  t782 = extract<47:40>(v9809)
  t783 = extract<39:32>(v9809)
  t784 = extract<31:24>(v9809)
  t785 = extract<23:16>(v9809)
  t786 = extract<15:8>(v9809)
  t787 = extract<63:56>(v9830)
  t788 = extract<55:48>(v9830)
  t789 = extract<47:40>(v9830)
  t790 = extract<39:32>(v9830)
  t791 = extract<31:24>(v9830)
  t792 = extract<23:16>(v9830)
  t793 = extract<15:8>(v9830)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141770b55: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142112108: mov rbp, rsp
    rbp = v2770;

    // 0x142112112: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14211211a: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14211215e: mov rdx, rax
    rdx = v2840;

    // 0x142112161: mov r13, rax
    r13 = v2840;

    // 0x142112164: sub rdx, rcx
    rdx = t1;

    // 0x142112167: sub rdx, rbx
    rdx = t2;

    // 0x142112174: add rax, rdx
    rax = t3;

    // 0x142112177: mov rdx, rax
    rdx = v2864;

    // 0x14211217a: imul rdx, rsi
    rdx = v2872;

    // 0x14211217e: mov r14, rsi
    r14 = v2838;

    // 0x142112194: mov r8, rdi
    r8 = v2897;

    // 0x1421121a7: sub rdi, rdx
    rdi = t4;

    // 0x1421121b4: add rsi, rdi
    rsi = t5;

    // 0x1421121b7: imul rsi, r8
    rsi = v2928;

    // 0x1421121bb: mov r9, r8
    r9 = v2899;

    // 0x1421121f1: sub rax, rdx
    rax = t6;

    // 0x1421121f4: add rbx, rcx
    rbx = t7;

    // 0x1421121f7: add rbx, rdx
    rbx = t8;

    // 0x1421121fa: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x142112202: sub rax, rsi
    rax = t9;

    // 0x142112209: add rbx, rsi
    rbx = t10;

    // 0x14211220c: add rbx, rax
    rbx = v3040;

    // 0x142112220: mov r8, r13
    r8 = v2844;

    // 0x142112226: mov rax, r8
    rax = v3078;

    // 0x142112242: imul rdx, rsi
    rdx = v3098;

    // 0x142112250: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x142112269: imul rax, r10
    rax = t11;

    // 0x14211226d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14211227e: sub ebx, eax
    rbx = t12;

    // 0x142112280: imul ebx, r9d
    rbx = t12;

    // 0x142112284: mov rdi, r9
    rdi = v2940;

    // 0x142112287: add ebx, eax
    rbx = t13;

    // 0x142112296: mov rdx, r10
    rdx = v3148;

    // 0x142112299: imul rdx, r9
    rdx = t14;

    // 0x1421122a4: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1421122ac: add r9, rdx
    r9 = t15;

    // 0x1421122fb: mov r9, r8
    r9 = v3078;

    // 0x14211230e: imul r10, rsi
    r10 = v3336;

    // 0x142112347: mov r10, r15
    r10 = v3026;

    // 0x14211234a: mov rbx, r15
    rbx = v3026;

    // 0x142112374: sub rcx, r13
    rcx = t16;

    // 0x142112377: add rcx, rsi
    rcx = t17;

    // 0x14211237a: imul r9, r14
    r9 = v3447;

    // 0x14211237e: sub rcx, r9
    rcx = t18;

    // 0x14211238b: add r15, rcx
    r15 = t19;

    // 0x14211238e: imul r15, rdi
    r15 = v3494;

    // 0x142112392: add r15, r9
    r15 = t20;

    // 0x1421123a2: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1421123aa: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1421123b9: sub rsi, rdx
    rsi = t21;

    // 0x1421123bc: sub rsi, rcx
    rsi = t22;

    // 0x1421123c9: add r9, rsi
    r9 = t23;

    // 0x1421123dc: imul r9, rdi
    r9 = v3556;

    // 0x1421123e0: add rsi, r9
    rsi = t24;

    // 0x1421123f1: mov rsi, r11
    rsi = v2794;

    // 0x14211241b: imul r9, r14
    r9 = v3635;

    // 0x14211243f: imul r11, rdi
    r11 = v3685;

    // 0x142112463: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2989;

    // 0x14211246b: add r9, rcx
    r9 = v3742;

    // 0x1421124a1: imul r11, r14
    r11 = v3815;

    // 0x1421124dc: imul r14, rdi
    r14 = v3865;

    // 0x142112504: mov rdi, rdx
    rdi = v3941;

    // 0x142112511: mov r14, rax
    r14 = v3163;

    // 0x142112514: xor r14, r11
    r14 = t25;

    // 0x142112517: imul r14, r11
    r14 = t26;

    // 0x14211251b: mov rcx, r14
    rcx = v3962;

    // 0x14211251e: shr rcx, 0x3c
    rcx = t27;

    // 0x142112522: mov r10, r14
    r10 = v3962;

    // 0x142112525: shr r10, 0x20
    r10 = t28;

    // 0x142112529: shr r10, cl
    r10 = t29;

    // 0x14211253a: mov r13, rax
    r13 = v3163;

    // 0x14211253d: xor r13, r12
    r13 = t30;

    // 0x142112540: imul r13, r12
    r13 = t31;

    // 0x142112544: mov rcx, r13
    rcx = v4013;

    // 0x142112547: shr rcx, 0x3c
    rcx = t32;

    // 0x14211254b: mov rdx, r13
    rdx = v4013;

    // 0x14211254e: shr rdx, 0x20
    rdx = t33;

    // 0x142112552: shr rdx, cl
    rdx = t34;

    // 0x142112555: xor r10, r14
    r10 = t35;

    // 0x142112558: imul r10, r11
    r10 = t36;

    // 0x14211255c: xor rdx, r13
    rdx = t37;

    // 0x14211255f: imul rdx, r12
    rdx = t38;

    // 0x14211256d: mov rsi, rax
    rsi = v3163;

    // 0x142112570: mov r12, rax
    r12 = v3163;

    // 0x142112573: xor r12, r14
    r12 = t39;

    // 0x142112576: imul r12, r14
    r12 = t40;

    // 0x14211257a: mov rcx, r12
    rcx = v4077;

    // 0x14211257d: shr rcx, 0x3c
    rcx = t41;

    // 0x142112581: mov r11, r12
    r11 = v4077;

    // 0x142112584: shr r11, 0x20
    r11 = t42;

    // 0x142112588: shr r11, cl
    r11 = t43;

    // 0x14211258b: xor r11, r12
    r11 = t44;

    // 0x14211258e: imul r11, r14
    r11 = t45;

    // 0x142112592: xor r11, r10
    r11 = t46;

    // 0x14211259f: mov r12, rax
    r12 = v3163;

    // 0x1421125a9: xor r12, r14
    r12 = t47;

    // 0x1421125ac: imul r12, r14
    r12 = t48;

    // 0x1421125b0: mov rcx, r12
    rcx = v4146;

    // 0x1421125b3: shr rcx, 0x3c
    rcx = t49;

    // 0x1421125b7: mov r13, r12
    r13 = v4146;

    // 0x1421125ba: shr r13, 0x20
    r13 = t50;

    // 0x1421125be: shr r13, cl
    r13 = t51;

    // 0x1421125cb: xor rcx, r11
    rcx = t52;

    // 0x1421125ce: xor r13, r12
    r13 = t53;

    // 0x1421125d1: imul r13, r14
    r13 = t54;

    // 0x1421125d5: xor r13, r10
    r13 = t55;

    // 0x1421125e2: xor r12, r13
    r12 = t56;

    // 0x1421125e5: lea rax, [r15 + rbp]
    rax = t57;

    // 0x1421125e9: add rax, -0x1b0
    rax = t58;

    // 0x1421125f3: neg r15
    r15 = t59;

    // 0x142112602: xor rdx, r10
    rdx = t60;

    // 0x142112616: add r14, rdx
    r14 = t61;

    // 0x14211261c: or r12, rcx
    r12 = t62;

    // 0x14211261f: sete r11b
    r11 = t63;

    // 0x14211262d: xor rsi, r12
    rsi = t64;

    // 0x142112630: imul rsi, r12
    rsi = t65;

    // 0x142112634: mov rcx, rsi
    rcx = v4312;

    // 0x142112637: shr rcx, 0x3c
    rcx = t66;

    // 0x14211263b: mov r13, rsi
    r13 = v4312;

    // 0x14211263e: shr r13, 0x20
    r13 = t67;

    // 0x142112642: shr r13, cl
    r13 = t68;

    // 0x142112645: xor r13, rsi
    r13 = t69;

    // 0x142112648: imul r13, r12
    r13 = t70;

    // 0x14211264c: xor r13, r10
    r13 = t71;

    // 0x142112661: sete al
    rax = t72;

    // 0x142112664: and eax, r11d
    rax = t73;

    // 0x142112667: mov rsi, rax
    rsi = v4374;

    // 0x14211267b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3167;

    // 0x142112682: mov r13, r8
    r13 = v4396;

    // 0x142112685: xor r13, r10
    r13 = v4394;

    // 0x14211268c: mov rcx, r13
    rcx = v4407;

    // 0x142112693: mov r12, r13
    r12 = v4407;

    // 0x1421126a7: mov r11, r8
    r11 = v4396;

    // 0x1421126aa: xor r11, rdx
    r11 = v4436;

    // 0x1421126b1: mov rcx, r11
    rcx = v4447;

    // 0x1421126b8: mov rax, r11
    rax = v4447;

    // 0x1421126d0: imul r14, rsi
    r14 = t74;

    // 0x1421126d4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2878;

    // 0x1421126ea: sub r10, r14
    r10 = t75;

    // 0x1421126f7: imul r10, rcx
    r10 = v4515;

    // 0x14211271b: mov r11, r8
    r11 = v4396;

    // 0x14211271e: xor r11, rdx
    r11 = v4563;

    // 0x142112725: mov rcx, r11
    rcx = v4574;

    // 0x14211272c: mov r12, r11
    r12 = v4574;

    // 0x142112736: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x14211273a: mov r13, qword ptr [rcx]
    r13 = v2710;

    // 0x142112744: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x14211274c: mov r13, qword ptr [rcx + 0x30]
    r13 = v2050;

    // 0x142112757: mov r13, qword ptr [rcx + 0x50]
    r13 = v2054;

    // 0x142112762: mov rdi, qword ptr [rcx + 0x88]
    rdi = v2058;

    // 0x14211276d: mov r13, qword ptr [rcx + 0xe8]
    r13 = v2051;

    // 0x14211277b: mov r13, qword ptr [rcx + 0x120]
    r13 = v2057;

    // 0x1421127af: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3048;

    // 0x1421127b3: mov r13d, dword ptr [rbp - 0x10]
    r13 = t13;

    // 0x1421127ea: mov r12, rdx
    r12 = v4776;

    // 0x1421127fe: mov rdi, r8
    rdi = v4396;

    // 0x142112801: xor rdi, rdx
    rdi = v4791;

    // 0x142112808: mov rcx, rdi
    rcx = v4802;

    // 0x14211280f: mov r11, rdi
    r11 = v4802;

    // 0x142112823: mov r13, qword ptr [rbp - 0x48]
    r13 = v3129;

    // 0x142112863: mov r11, r8
    r11 = v4396;

    // 0x142112866: xor r11, rdi
    r11 = v4916;

    // 0x14211286d: mov rcx, r11
    rcx = v4927;

    // 0x142112874: mov rsi, r11
    rsi = v4927;

    // 0x14211288f: add r10, r14
    r10 = t76;

    // 0x142112892: mov rax, rsi
    rax = v4967;

    // 0x142112895: sub rax, r10
    rax = t77;

    // 0x1421128a2: add r13, rax
    r13 = t78;

    // 0x1421128b2: add r13, r10
    r13 = v4985;

    // 0x1421128bf: mov r11, r8
    r11 = v4396;

    // 0x1421128c2: xor r11, rdx
    r11 = v5045;

    // 0x1421128c9: mov rcx, r11
    rcx = v5056;

    // 0x1421128d0: mov r10, r11
    r10 = v5056;

    // 0x1421128e4: mov rbx, r8
    rbx = v4396;

    // 0x1421128e7: mov r12, r8
    r12 = v4396;

    // 0x1421128ea: xor rbx, rax
    rbx = v5085;

    // 0x1421128f1: mov rcx, rbx
    rcx = v5098;

    // 0x1421128f8: mov r14, rbx
    r14 = v5098;

    // 0x142112910: mov rax, qword ptr [rbp - 0x68]
    rax = v3607;

    // 0x142112914: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3195;

    // 0x142112928: sub rcx, r13
    rcx = t79;

    // 0x142112932: imul rcx, rax
    rcx = v5162;

    // 0x142112961: mov r11, r12
    r11 = v5089;

    // 0x142112964: xor r11, rax
    r11 = v5233;

    // 0x14211296b: mov rcx, r11
    rcx = v5244;

    // 0x142112972: mov rbx, r11
    rbx = v5244;

    // 0x142112986: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3356;

    // 0x14211298a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3386;

    // 0x142112992: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3586;

    // 0x142112996: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4213;

    // 0x1421129d3: mov r11, r12
    r11 = v5089;

    // 0x1421129d6: xor r11, rsi
    r11 = v5360;

    // 0x1421129dd: mov rcx, r11
    rcx = v5371;

    // 0x1421129e4: mov rbx, r11
    rbx = v5371;

    // 0x142112a19: mov rbx, rcx
    rbx = v5441;

    // 0x142112a26: mov r11, r12
    r11 = v5089;

    // 0x142112a29: xor r11, rsi
    r11 = v5450;

    // 0x142112a30: mov rcx, r11
    rcx = v5461;

    // 0x142112a37: mov r14, r11
    r14 = v5461;

    // 0x142112a43: mov rdx, rbx
    rdx = v5490;

    // 0x142112a58: mov r10, r14
    r10 = v5521;

    // 0x142112a5b: sub r10, r13
    r10 = t80;

    // 0x142112a5e: mov r12, qword ptr [rbp - 0x10]
    r12 = v5183;

    // 0x142112a62: sub r10, r12
    r10 = t81;

    // 0x142112a6f: mov rax, qword ptr [rbp - 0x28]
    rax = v4657;

    // 0x142112a73: mov rbx, rax
    rbx = v5561;

    // 0x142112a76: xor rbx, r11
    rbx = t82;

    // 0x142112a79: imul rbx, r11
    rbx = t83;

    // 0x142112a7d: mov rcx, rbx
    rcx = v5572;

    // 0x142112a80: shr rcx, 0x3c
    rcx = t84;

    // 0x142112a84: mov rsi, rbx
    rsi = v5572;

    // 0x142112a87: shr rsi, 0x20
    rsi = t85;

    // 0x142112a8b: shr rsi, cl
    rsi = t86;

    // 0x142112a98: add rdi, r10
    rdi = t87;

    // 0x142112a9b: xor rsi, rbx
    rsi = t88;

    // 0x142112a9e: imul rsi, r11
    rsi = t89;

    // 0x142112aac: mov r11, rax
    r11 = v5561;

    // 0x142112aaf: mov r8, rax
    r8 = v5561;

    // 0x142112ab2: xor r11, r10
    r11 = t90;

    // 0x142112ab5: imul r11, r10
    r11 = t91;

    // 0x142112ab9: mov rcx, r11
    rcx = v5635;

    // 0x142112abc: shr rcx, 0x3c
    rcx = t92;

    // 0x142112ac0: mov rbx, r11
    rbx = v5635;

    // 0x142112ac3: shr rbx, 0x20
    rbx = t93;

    // 0x142112ac7: shr rbx, cl
    rbx = t94;

    // 0x142112aca: xor rbx, r11
    rbx = t95;

    // 0x142112acd: imul rbx, r10
    rbx = t96;

    // 0x142112ad5: xor rbx, rsi
    rbx = t97;

    // 0x142112ae4: xor r10, rbx
    r10 = t98;

    // 0x142112ae7: sete al
    rax = t99;

    // 0x142112afb: mov rbx, r8
    rbx = v5626;

    // 0x142112afe: mov rdx, r8
    rdx = v5626;

    // 0x142112b01: xor rbx, r11
    rbx = t100;

    // 0x142112b04: imul rbx, r11
    rbx = t101;

    // 0x142112b08: mov rcx, rbx
    rcx = v5728;

    // 0x142112b0b: shr rcx, 0x3c
    rcx = t102;

    // 0x142112b0f: mov r14, rbx
    r14 = v5728;

    // 0x142112b12: shr r14, 0x20
    r14 = t103;

    // 0x142112b16: shr r14, cl
    r14 = t104;

    // 0x142112b23: mov rax, qword ptr [rbp - 0x60]
    rax = v3903;

    // 0x142112b32: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4244;

    // 0x142112b36: mov r15, qword ptr [rcx + rax]
    r15 = v5277;

    // 0x142112b3a: xor r14, rbx
    r14 = t105;

    // 0x142112b3d: imul r14, r11
    r14 = t106;

    // 0x142112b41: xor r14, rsi
    r14 = t107;

    // 0x142112b4e: xor r8, r14
    r8 = t108;

    // 0x142112b5b: mov r11, rdx
    r11 = v5719;

    // 0x142112b5e: xor r11, r9
    r11 = t109;

    // 0x142112b61: imul r11, r9
    r11 = t110;

    // 0x142112b65: mov rcx, r11
    rcx = v5816;

    // 0x142112b68: shr rcx, 0x3c
    rcx = t111;

    // 0x142112b6c: mov rbx, r11
    rbx = v5816;

    // 0x142112b6f: shr rbx, 0x20
    rbx = t112;

    // 0x142112b73: shr rbx, cl
    rbx = t113;

    // 0x142112b76: xor rbx, r11
    rbx = t114;

    // 0x142112b79: imul rbx, r9
    rbx = t115;

    // 0x142112b7d: xor rbx, rsi
    rbx = t116;

    // 0x142112b8a: xor rax, rbx
    rax = t117;

    // 0x142112b8d: or rax, r8
    rax = t118;

    // 0x142112b99: or r10, rax
    r10 = t119;

    // 0x142112b9c: setne cl
    rcx = t120;

    // 0x142112b9f: mov eax, ecx
    rax = t121;

    // 0x142112bb1: mov rdx, r15
    rdx = v5776;

    // 0x142112bb4: mov r8, r15
    r8 = v5776;

    // 0x142112bbe: mov rcx, r8
    rcx = v5929;

    // 0x142112bc5: mov r10, r8
    r10 = v5929;

    // 0x142112be0: mov r8, r15
    r8 = v5776;

    // 0x142112bea: mov rcx, r8
    rcx = v5980;

    // 0x142112bf1: mov r9, r8
    r9 = v5980;

    // 0x142112c02: mov r15, qword ptr [rbp - 0x80]
    r15 = v2989;

    // 0x142112c0f: lea rsi, [r12 + rdi]
    rsi = v5549;

    // 0x142112c13: add rsi, r13
    rsi = t122;

    // 0x142112c20: sub r8, rsi
    r8 = t123;

    // 0x142112c37: sete al
    rax = t124;

    // 0x142112c47: mov r11, rdx
    r11 = v5918;

    // 0x142112c51: mov rcx, r11
    rcx = v6100;

    // 0x142112c58: mov rbx, r11
    rbx = v6100;

    // 0x142112c80: mov r12, r10
    r12 = v6164;

    // 0x142112c94: mov r11, rdx
    r11 = v5918;

    // 0x142112ca2: mov rcx, r11
    rcx = v6201;

    // 0x142112ca9: mov r14, r11
    r14 = v6201;

    // 0x142112cba: mov ebx, eax
    rbx = t125;

    // 0x142112cbc: and bl, r12b
    rbx = t126;

    // 0x142112cbf: and bl, r15b
    rbx = t126;

    // 0x142112cf1: mov rcx, rdx
    rcx = v6302;

    // 0x142112cf8: mov r14, rdx
    r14 = v6302;

    // 0x142112d13: mov rcx, r14
    rcx = v6342;

    // 0x142112d16: sub rcx, r13
    rcx = t127;

    // 0x142112d19: sub rcx, qword ptr [rbp - 0x10]
    rcx = t128;

    // 0x142112d1d: sub rcx, rdi
    rcx = v6370;

    // 0x142112d20: sub rcx, r8
    rcx = v6378;

    // 0x142112d2d: add rax, rcx
    rax = t129;

    // 0x142112d30: add rsi, qword ptr [rbp - 0xc8]
    rsi = t130;

    // 0x142112d37: add rsi, r8
    rsi = v6404;

    // 0x142112d44: add rcx, rsi
    rcx = t131;

    // 0x142112d55: add rcx, rax
    rcx = v6422;

    // 0x142112d74: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4618;

    // 0x142112d78: imul r14, rcx
    r14 = t132;

    // 0x142112d7c: sub r14, rax
    r14 = t133;

    // 0x142112d89: add r14, rdx
    r14 = t134;

    // 0x142112d8c: imul r14, qword ptr [rbp - 0x90]
    r14 = t135;

    // 0x142112d94: add r14, rax
    r14 = t136;

    // 0x142112da1: sub r10, r14
    r10 = t137;

    // 0x142112da4: imul r10, qword ptr [rbp - 0x88]
    r10 = v6522;

    // 0x142112dac: mov rax, rcx
    rax = v6484;

    // 0x142112daf: sub rax, r14
    rax = t138;

    // 0x142112db2: sub rax, r10
    rax = t139;

    // 0x142112db5: add rax, rdx
    rax = t140;

    // 0x142112dcb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4657;

    // 0x142112dcf: mov eax, esi
    rax = t141;

    // 0x142112dd1: and eax, r15d
    rax = t142;

    // 0x142112dda: mov ecx, esi
    rcx = t143;

    // 0x142112ddc: and ecx, r12d
    rcx = t144;

    // 0x142112ddf: add ecx, ecx
    rcx = t145;

    // 0x142112de1: lea r9d, [rsi + r12]
    r9 = t146;

    // 0x142112de5: and r9d, r15d
    r9 = t147;

    // 0x142112de8: neg ecx
    rcx = t148;

    // 0x142112dea: add ecx, esi
    rcx = t149;

    // 0x142112dec: add ecx, 0x81f663
    rcx = t150;

    // 0x142112df2: and ecx, r15d
    rcx = t151;

    // 0x142112df5: mov r11, rsi
    r11 = v6588;

    // 0x142112df8: shr r11, 0x1a
    r11 = t152;

    // 0x142112dfc: mov edx, r11d
    rdx = t153;

    // 0x142112dff: and edx, r15d
    rdx = t154;

    // 0x142112e05: mov rdx, rsi
    rdx = v6588;

    // 0x142112e08: shr rdx, 0x19
    rdx = t155;

    // 0x142112e0c: and edx, 0x1bff416
    rdx = t156;

    // 0x142112e12: mov r8d, r11d
    r8 = t157;

    // 0x142112e15: sub r8d, edx
    r8 = t158;

    // 0x142112e1e: mov rdi, rcx
    rdi = v6662;

    // 0x142112e28: seta r13b
    r13 = t159;

    // 0x142112e39: adc ecx, eax
    rcx = t160;

    // 0x142112e3b: mov rax, rsi
    rax = v6588;

    // 0x142112e3e: shr rsi, 0x34
    rsi = t161;

    // 0x142112e42: shr rax, 0x33
    rax = t162;

    // 0x142112e46: and eax, 0x4e4
    rax = t163;

    // 0x142112e4b: sub esi, eax
    rsi = t164;

    // 0x142112e4d: mov rax, rcx
    rax = v6768;

    // 0x142112e50: add ecx, r8d
    rcx = t165;

    // 0x142112e53: sub ecx, r13d
    rcx = t166;

    // 0x142112e56: mov ebx, ecx
    rbx = t166;

    // 0x142112e58: and ebx, r15d
    rbx = t167;

    // 0x142112e5b: shl rcx, 0x1a
    rcx = t168;

    // 0x142112e5f: or rcx, rdi
    rcx = t169;

    // 0x142112e62: add eax, r11d
    rax = t170;

    // 0x142112e65: and eax, r15d
    rax = t171;

    // 0x142112e73: seta dil
    rdi = t172;

    // 0x142112e77: or edx, r13d
    rdx = t173;

    // 0x142112e7a: neg edx
    rdx = t174;

    // 0x142112e84: sete bl
    rbx = t175;

    // 0x142112e87: and ebx, r13d
    rbx = t176;

    // 0x142112e8a: or edi, ebx
    rdi = t177;

    // 0x142112e91: setb dl
    rdx = t178;

    // 0x142112e94: add r11d, edx
    r11 = t179;

    // 0x142112ea0: sete al
    rax = t180;

    // 0x142112ea3: and eax, edx
    rax = t181;

    // 0x142112eab: add r11d, r12d
    r11 = t182;

    // 0x142112eae: and r11d, r15d
    r11 = t183;

    // 0x142112eb7: setb r9b
    r9 = t184;

    // 0x142112ebb: or r9d, eax
    r9 = t185;

    // 0x142112ebe: add r9d, esi
    r9 = t186;

    // 0x142112ec1: mov rax, qword ptr [rbp - 0xf0]
    rax = v6863;

    // 0x142112ecb: adc si, 0x272
    rsi = t187;

    // 0x142112ed0: sub esi, edi
    rsi = t188;

    // 0x142112ed2: shl rsi, 0x34
    rsi = t189;

    // 0x142112ee0: and rcx, rax
    rcx = t190;

    // 0x142112ee3: add rcx, rsi
    rcx = t191;

    // 0x142112ee6: add r8d, edx
    r8 = t192;

    // 0x142112ee9: sub r8d, r13d
    r8 = t193;

    // 0x142112eec: add r8d, r12d
    r8 = t194;

    // 0x142112eef: and r15d, r8d
    r15 = t195;

    // 0x142112ef2: shl r8, 0x1a
    r8 = t196;

    // 0x142112ef6: add r8, qword ptr [rbp - 0xf8]
    r8 = t197;

    // 0x142112f07: sub rax, r14
    rax = t198;

    // 0x142112f0e: add rcx, rax
    rcx = t199;

    // 0x142112f11: sub rcx, r10
    rcx = t200;

    // 0x142112f14: mov rax, qword ptr [rbp - 0x18]
    rax = v6571;

    // 0x142112f18: sub rcx, rax
    rcx = v7180;

    // 0x142112f1b: mov r12, qword ptr [rbp - 0x48]
    r12 = v5170;

    // 0x142112f1f: imul rcx, r12
    rcx = v7190;

    // 0x142112f23: add rax, rcx
    rax = v7200;

    // 0x142112f26: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6552;

    // 0x142112f2a: sub rdx, rax
    rdx = t201;

    // 0x142112f2d: mov rdi, rdx
    rdi = v7214;

    // 0x142112f30: mov r13, qword ptr [rbp - 0x38]
    r13 = v5490;

    // 0x142112f3d: seta sil
    rsi = t202;

    // 0x142112f41: or esi, ebx
    rsi = t203;

    // 0x142112f43: sub r9d, esi
    r9 = t204;

    // 0x142112f50: and r8, rsi
    r8 = t205;

    // 0x142112f53: add r9d, 0x272
    r9 = t206;

    // 0x142112f5a: shl r9, 0x34
    r9 = t207;

    // 0x142112f5e: or r8, r9
    r8 = t208;

    // 0x142112f6b: imul rsi, r8
    rsi = t209;

    // 0x142112f6f: add rsi, qword ptr [rbp - 0x70]
    rsi = t210;

    // 0x142112f73: sub rsi, r10
    rsi = t211;

    // 0x142112f76: sub rsi, qword ptr [rbp - 0x18]
    rsi = v7310;

    // 0x142112f7a: sub rsi, rcx
    rsi = t212;

    // 0x142112f7d: add r10, r14
    r10 = t213;

    // 0x142112f80: add r10, rax
    r10 = t214;

    // 0x142112f83: sub rsi, rdi
    rsi = v7326;

    // 0x142112f86: sub rdx, rdi
    rdx = v7214;

    // 0x142112f89: add r10, rdi
    r10 = v7342;

    // 0x142112f8c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6024;

    // 0x142112f94: sub rdx, rsi
    rdx = v7358;

    // 0x142112f97: add r10, rsi
    r10 = v7366;

    // 0x142112fa4: add rax, r10
    rax = t215;

    // 0x142112fa7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6432;

    // 0x142112faf: add rax, rdx
    rax = v7398;

    // 0x142112fb2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2673;

    // 0x142112fb6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6454;

    // 0x142112fc1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5015;

    // 0x142112fc5: or rdx, qword ptr [rbp - 0x88]
    rdx = v4523;

    // 0x142112fd0: mov rax, r12
    rax = v7198;

    // 0x142112fd3: or rax, r13
    rax = v7466;

    // 0x142112fd9: mov rdx, rsi
    rdx = v7406;

    // 0x142112fdc: mov r13, rsi
    r13 = v7406;

    // 0x142112fdf: or rdx, rcx
    rdx = v7374;

    // 0x142112fe6: or rax, rdx
    rax = v7475;

    // 0x142112ff3: imul rcx, rax
    rcx = v7511;

    // 0x142113004: imul rdi, qword ptr [rbp - 0x110]
    rdi = v4631;

    // 0x142113016: mov r12, qword ptr [rbp - 0x118]
    r12 = v4644;

    // 0x14211301d: imul rcx, r12
    rcx = t216;

    // 0x142113021: mov rdx, rcx
    rdx = v7535;

    // 0x142113024: mov r15, qword ptr [rbp - 0x28]
    r15 = v4657;

    // 0x142113028: and rdx, r15
    rdx = t217;

    // 0x14211302b: add rdx, rdx
    rdx = t218;

    // 0x14211302e: lea rsi, [rcx + r15]
    rsi = t219;

    // 0x142113032: mov r9, rsi
    r9 = v7558;

    // 0x142113035: sub rsi, rdx
    rsi = t220;

    // 0x142113038: mov r10, r15
    r10 = v7541;

    // 0x14211303b: shr r10, 0x25
    r10 = t221;

    // 0x14211303f: mov rdx, rcx
    rdx = v7535;

    // 0x142113042: shr rdx, 0x25
    rdx = t222;

    // 0x142113046: and r10d, edx
    r10 = t223;

    // 0x142113053: mov rbx, rcx
    rbx = v7535;

    // 0x142113056: and rbx, r11
    rbx = t224;

    // 0x142113059: and r9, r11
    r9 = t225;

    // 0x14211305c: mov r14, r15
    r14 = v7541;

    // 0x14211305f: shr r14, 0x26
    r14 = t226;

    // 0x142113063: mov rdx, rcx
    rdx = v7535;

    // 0x142113066: shr rdx, 0x26
    rdx = t227;

    // 0x14211306d: adc edx, r14d
    rdx = t228;

    // 0x142113070: and rsi, r11
    rsi = t229;

    // 0x142113076: sbb edx, r10d
    rdx = t230;

    // 0x142113079: mov r11, qword ptr [rbp - 0x50]
    r11 = v2673;

    // 0x142113081: shl rdx, 0x26
    rdx = t231;

    // 0x142113085: or rdx, rsi
    rdx = t232;

    // 0x142113088: sub rcx, rdx
    rcx = t233;

    // 0x14211308b: mov r10, qword ptr [rbp - 0x90]
    r10 = v4374;

    // 0x142113092: imul rcx, r10
    rcx = t234;

    // 0x142113096: sub r12, rdx
    r12 = t235;

    // 0x142113099: sub r12, rcx
    r12 = t236;

    // 0x14211309c: add rcx, rdx
    rcx = t237;

    // 0x14211309f: imul r12, rax
    r12 = v7722;

    // 0x1421130a3: add r12, rcx
    r12 = t238;

    // 0x1421130b4: imul rcx, r8
    rcx = t239;

    // 0x1421130c2: sete sil
    rsi = t240;

    // 0x1421130c6: mov r9, qword ptr [rbp - 0x108]
    r9 = v5702;

    // 0x1421130cd: and r9d, esi
    r9 = t241;

    // 0x1421130d0: or r9, qword ptr [rbp - 0x168]
    r9 = t242;

    // 0x1421130e1: imul rsi, r8
    rsi = t243;

    // 0x1421130e5: add rsi, r15
    rsi = t244;

    // 0x1421130e8: mov r15, r13
    r15 = v7484;

    // 0x1421130eb: or r9, r13
    r9 = v7794;

    // 0x1421130ee: imul rsi, r9
    rsi = t245;

    // 0x1421130f2: add rsi, rcx
    rsi = t246;

    // 0x1421130f5: mov r8, r11
    r8 = v7673;

    // 0x142113109: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3026;

    // 0x142113118: add rcx, rsi
    rcx = v7851;

    // 0x14211312f: imul r11, qword ptr [rbp - 0x170]
    r11 = t247;

    // 0x142113137: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4670;

    // 0x14211313e: sub rcx, rdx
    rcx = t248;

    // 0x142113141: imul r11, rax
    r11 = v7889;

    // 0x142113145: or rax, r10
    rax = t249;

    // 0x142113148: imul rax, rcx
    rax = t250;

    // 0x14211314c: add rax, rdx
    rax = t251;

    // 0x142113160: mov r13, qword ptr [rbp - 0x68]
    r13 = v3607;

    // 0x142113186: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3523;

    // 0x14211319b: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3167;

    // 0x1421131a2: lea rcx, [rbx + rsi]
    rcx = v7977;

    // 0x1421131b3: mov r8, qword ptr [rbp - 0x20]
    r8 = v5015;

    // 0x1421131b7: or r8, rax
    r8 = v7993;

    // 0x1421131ba: mov rax, qword ptr [rbp - 0x48]
    rax = v5170;

    // 0x1421131be: mov r9, rax
    r9 = v8020;

    // 0x1421131c1: mov r12, qword ptr [rbp - 0x30]
    r12 = v6024;

    // 0x1421131c5: or r9, r12
    r9 = v8022;

    // 0x1421131c8: or r9, r8
    r9 = v8026;

    // 0x1421131cf: sub rdi, r8
    rdi = v7973;

    // 0x1421131d5: imul rdx, rax
    rdx = v8052;

    // 0x1421131d9: sub rcx, r8
    rcx = v7983;

    // 0x1421131ed: add r10, rdi
    r10 = v8044;

    // 0x1421131f0: mov rdi, rcx
    rdi = v8072;

    // 0x1421131f3: mov rax, qword ptr [rbp - 0x38]
    rax = v5490;

    // 0x1421131fe: sub r10, rdi
    r10 = v8102;

    // 0x142113212: add r8, rsi
    r8 = v8128;

    // 0x142113218: sub rcx, rdi
    rcx = v8072;

    // 0x14211321b: add r8, rdi
    r8 = v8140;

    // 0x142113222: sub rcx, r10
    rcx = v8148;

    // 0x142113225: add r8, r10
    r8 = v8156;

    // 0x142113239: add rdx, rcx
    rdx = v8186;

    // 0x14211323c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x142113247: add r11, qword ptr [rbp - 0xd8]
    r11 = t252;

    // 0x14211325e: mov r8, qword ptr [rbp - 0x138]
    r8 = v4683;

    // 0x142113265: mov rsi, r8
    rsi = v8255;

    // 0x142113268: and rsi, 0xffffffffffffff00
    rsi = t253;

    // 0x142113272: lea rcx, [rdi + rsi]
    rcx = t254;

    // 0x142113280: imul rdx, rcx
    rdx = t255;

    // 0x142113284: sub rdx, r8
    rdx = t256;

    // 0x142113287: mov rbx, r8
    rbx = v8255;

    // 0x142113298: mov r14, qword ptr [rbp - 0x60]
    r14 = v5918;

    // 0x14211329c: mov r10, r14
    r10 = v8292;

    // 0x1421132a6: mov rcx, r10
    rcx = v8303;

    // 0x1421132ad: mov r11, r10
    r11 = v8303;

    // 0x1421132b7: add rdx, rbx
    rdx = v8284;

    // 0x1421132ce: mov r10, r14
    r10 = v8292;

    // 0x1421132d8: mov rcx, r10
    rcx = v8369;

    // 0x1421132df: mov r11, r10
    r11 = v8369;

    // 0x1421132fb: or rcx, rsi
    rcx = t257;

    // 0x142113308: imul rsi, rcx
    rsi = t258;

    // 0x14211330c: sub rsi, rdx
    rsi = t259;

    // 0x142113313: add rsi, rdx
    rsi = v8332;

    // 0x142113316: or r9, rax
    r9 = v8033;

    // 0x142113319: or r9, r15
    r9 = v8459;

    // 0x142113326: imul rcx, r9
    rcx = v8473;

    // 0x142113337: imul r8, qword ptr [rbp - 0x178]
    r8 = v3525;

    // 0x14211335d: mov rcx, r9
    rcx = v8495;

    // 0x142113360: mov rbx, qword ptr [rbp - 0x150]
    rbx = v4709;

    // 0x142113367: add rcx, rbx
    rcx = v8513;

    // 0x14211336a: mov r11, r10
    r11 = v8505;

    // 0x14211336d: mov r14, qword ptr [rbp - 0x158]
    r14 = v4696;

    // 0x142113377: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3195;

    // 0x142113381: or r13, qword ptr [rbp - 0x28]
    r13 = v8539;

    // 0x1421133b2: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4776;

    // 0x1421133bb: or rdi, rax
    rdi = v8573;

    // 0x1421133be: mov r12, qword ptr [rbp - 0x80]
    r12 = v2989;

    // 0x1421133c2: mov eax, dword ptr [rbp - 0x98]
    rax = t260;

    // 0x1421133c8: and al, r12b
    rax = t261;

    // 0x1421133ce: or rax, r13
    rax = v8546;

    // 0x1421133d1: or rax, rdi
    rax = v8628;

    // 0x1421133d8: mul rcx
    rax = v8517;

    // 0x1421133db: mov rdi, rax
    rdi = v8646;

    // 0x1421133de: mov rcx, rdx
    rcx = v8647;

    // 0x1421133e1: add rcx, r11
    rcx = v8642;

    // 0x1421133f3: mov r15, qword ptr [rbp - 0x120]
    r15 = v6164;

    // 0x142113407: mov rax, rbx
    rax = v8515;

    // 0x14211341b: add rdx, r11
    rdx = v8694;

    // 0x142113422: add r14, rdx
    r14 = v8705;

    // 0x142113425: add rax, r9
    rax = v8495;

    // 0x14211342e: sbb r14, rcx
    r14 = v8733;

    // 0x142113439: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3275;

    // 0x14211344a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x142113456: add rdx, rax
    rdx = v8761;

    // 0x14211347e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4374;

    // 0x142113485: imul rax, rdx
    rax = t262;

    // 0x142113493: imul rcx, rdx
    rcx = t263;

    // 0x142113497: mov r14, qword ptr [rbp - 0x18]
    r14 = v7448;

    // 0x14211349b: or rdx, r14
    rdx = t264;

    // 0x14211349e: mov r8, qword ptr [rbp - 0x198]
    r8 = v3234;

    // 0x1421134a5: imul rdx, r8
    rdx = t265;

    // 0x1421134a9: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3217;

    // 0x1421134b0: sub rdi, rdx
    rdi = t266;

    // 0x1421134b3: mov r9, qword ptr [rbp - 0x190]
    r9 = v3773;

    // 0x1421134ba: add r9, rdi
    r9 = t267;

    // 0x1421134bd: mov r15, qword ptr [rbp - 0x48]
    r15 = v5170;

    // 0x1421134c1: imul r9, r15
    r9 = v8886;

    // 0x1421134c5: sub r8, rdx
    r8 = t268;

    // 0x1421134c8: sub r8, r9
    r8 = t269;

    // 0x1421134cb: sub rdi, r9
    rdi = t270;

    // 0x1421134ce: add rdi, qword ptr [rbp - 0x60]
    rdi = t271;

    // 0x1421134d2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5490;

    // 0x1421134da: sub rdi, r8
    rdi = v8924;

    // 0x1421134e2: add rdx, qword ptr [rbp - 0xd8]
    rdx = t272;

    // 0x1421134e9: add rdx, r9
    rdx = t273;

    // 0x1421134ec: add rdx, r8
    rdx = v8958;

    // 0x1421134ef: add rdx, rdi
    rdx = v8966;

    // 0x142113504: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4259;

    // 0x14211350b: sub rdx, rsi
    rdx = t274;

    // 0x14211350e: imul rdx, qword ptr [rbp - 0x88]
    rdx = v8997;

    // 0x142113516: add rdx, rsi
    rdx = t275;

    // 0x142113519: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4967;

    // 0x142113520: sub rdi, rdx
    rdi = t276;

    // 0x14211352d: add rsi, rdi
    rsi = t277;

    // 0x142113535: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3523;

    // 0x14211353c: add rax, rdi
    rax = t278;

    // 0x14211353f: sub rdi, rdx
    rdi = t279;

    // 0x142113542: add rdi, qword ptr [rbp - 0x78]
    rdi = t280;

    // 0x142113546: sub rdi, rsi
    rdi = v9059;

    // 0x142113553: add r8, rdi
    r8 = t281;

    // 0x14211355a: lea rdi, [rdx + rsi]
    rdi = v9009;

    // 0x14211355e: add rdi, r8
    rdi = v9089;

    // 0x14211356b: sub r9, rdi
    r9 = t282;

    // 0x14211356e: mov r13, qword ptr [rbp - 0x30]
    r13 = v6024;

    // 0x142113576: neg rdi
    rdi = t283;

    // 0x142113579: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4605;

    // 0x142113580: sub rdi, r9
    rdi = v9115;

    // 0x142113583: sub rdi, r11
    rdi = t284;

    // 0x142113590: add r10, rdi
    r10 = t285;

    // 0x142113593: add rdx, r11
    rdx = t286;

    // 0x142113596: mov rdi, r11
    rdi = v9123;

    // 0x142113599: add rdx, rsi
    rdx = v9151;

    // 0x14211359c: add rdx, r8
    rdx = v9161;

    // 0x14211359f: add rdx, r9
    rdx = v9169;

    // 0x1421135ac: add rsi, rdx
    rsi = t287;

    // 0x1421135af: mov r11, qword ptr [rbp - 0x58]
    r11 = v6432;

    // 0x1421135b7: add rsi, r10
    rsi = v9187;

    // 0x1421135e8: add rdx, rcx
    rdx = t288;

    // 0x1421135eb: imul rdx, r14
    rdx = v9251;

    // 0x1421135ef: sub rcx, rdx
    rcx = t289;

    // 0x1421135fc: add rsi, rcx
    rsi = t290;

    // 0x1421135ff: imul rsi, r15
    rsi = v9273;

    // 0x142113603: sub rcx, rsi
    rcx = t291;

    // 0x142113610: add rdi, rcx
    rdi = t292;

    // 0x142113617: sub rcx, rdi
    rcx = v9285;

    // 0x142113624: add r8, rcx
    r8 = t293;

    // 0x14211362b: sub rcx, r8
    rcx = v9307;

    // 0x142113638: add r9, rcx
    r9 = t294;

    // 0x14211363f: add rax, rdx
    rax = t295;

    // 0x142113642: add rax, rsi
    rax = t296;

    // 0x142113645: add rax, rdi
    rax = v9359;

    // 0x142113648: add rax, r8
    rax = v9367;

    // 0x14211364b: add rax, r9
    rax = v9375;

    // 0x142113658: add rcx, rax
    rcx = t297;

    // 0x14211365b: add rcx, qword ptr [rbp - 0x10]
    rcx = t298;

    // 0x142113666: pop rbp
    rbp = v2057;

    // 0x1403b29d6: mov rsp, r12
    rsp = v8783;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7412;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7527;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7742;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7828;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7918;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8198;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8219;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8451;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8489;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8974;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v9435;

    // 0x1401b0df3: mov r8, rcx
    r8 = v9435;

    // 0x1401b0df6: imul r8, rax
    r8 = t299;

    // 0x1401b0dfa: mov r14, r8
    r14 = v9587;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t300;

    // 0x1401b0e01: mov rcx, r8
    rcx = v9587;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t301;

    // 0x1401b0e08: mov r15, r14
    r15 = v9593;

    // 0x1401b0e0b: shr r15, cl
    r15 = t302;

    // 0x1401b0e17: xor r15, r8
    r15 = t303;

    // 0x1401b0e1a: imul r15, rax
    r15 = t304;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t305;

    // 0x1401b0e21: shr r14, cl
    r14 = t306;

    // 0x1401b0e24: xor r14, r8
    r14 = t307;

    // 0x1401b0e27: imul r14, rax
    r14 = t308;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t309;

    // 0x1401b0e38: imul rcx, r14
    rcx = t310;

    // 0x1401b0e46: xor rax, rcx
    rax = t311;

    // 0x1401b0e51: sub r8, rcx
    r8 = v9686;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t312;

    // 0x1401b0e69: neg rcx
    rcx = t313;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t314;

    // 0x1401b0e89: xor r8, rcx
    r8 = t315;

    // 0x1401b0e96: imul rcx, r15
    rcx = t316;

    // 0x1401b0ea1: neg rcx
    rcx = t317;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t318;

    // 0x1401b0eba: imul rcx, r14
    rcx = t319;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t320;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v9794;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v9782;

    // 0x14027c200: mov rax, rcx
    rax = v9809;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t321;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t322;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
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
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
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
    *(uint8_t*)0x7fff001fee97 = t337;
    *(uint8_t*)0x7fff001fee96 = t338;
    *(uint8_t*)0x7fff001fee95 = t339;
    *(uint8_t*)0x7fff001fee94 = t340;
    *(uint8_t*)0x7fff001fee93 = t341;
    *(uint8_t*)0x7fff001fee92 = t342;
    *(uint8_t*)0x7fff001fee91 = t343;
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
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t365;
    *(uint8_t*)0x7fff001fef3e = t366;
    *(uint8_t*)0x7fff001fef3d = t367;
    *(uint8_t*)0x7fff001fef3c = t368;
    *(uint8_t*)0x7fff001fef3b = t369;
    *(uint8_t*)0x7fff001fef3a = t370;
    *(uint8_t*)0x7fff001fef39 = t371;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t372;
    *(uint8_t*)0x7fff001fef46 = t373;
    *(uint8_t*)0x7fff001fef45 = t374;
    *(uint8_t*)0x7fff001fef44 = t375;
    *(uint8_t*)0x7fff001fef43 = t376;
    *(uint8_t*)0x7fff001fef42 = t377;
    *(uint8_t*)0x7fff001fef41 = t378;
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
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403aed0f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141770b66: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141770b77: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142112107: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142112139: cmp r11, rax
    *(bytes<0>*)<sym> = 0x301518432f2a7903;

    // 0x142112140: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142112150: cmp r11, rax
    *(bytes<0>*)<sym> = 0x301518432f2a7904;

    // 0x14211218d: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x2b921d780974cea2;

    // 0x1421121cb: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xf5b06bff65956637;

    // 0x1421121d2: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2959;

    // 0x1421121e6: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xf5b06bff65956638;

    // 0x1421121ed: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2989;

    // 0x14211220f: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t407;
    *(uint8_t*)0x7fff001fee16 = t408;
    *(uint8_t*)0x7fff001fee15 = t409;
    *(uint8_t*)0x7fff001fee14 = t410;
    *(uint8_t*)0x7fff001fee13 = t411;
    *(uint8_t*)0x7fff001fee12 = t412;
    *(uint8_t*)0x7fff001fee11 = t413;
    *(uint64_t*)0x7fff001fee10 = v3048;

    // 0x14211224c: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3129;

    // 0x142112258: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t414;
    *(uint8_t*)0x7fff001fecc6 = t415;
    *(uint8_t*)0x7fff001fecc5 = t416;
    *(uint8_t*)0x7fff001fecc4 = t417;
    *(uint8_t*)0x7fff001fecc3 = t418;
    *(uint8_t*)0x7fff001fecc2 = t419;
    *(uint8_t*)0x7fff001fecc1 = t420;
    *(uint64_t*)0x7fff001fecc0 = v3148;

    // 0x142112275: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3167;

    // 0x14211227e: sub ebx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x142112287: add ebx, eax
    *(bytes<0>*)<sym> = t422;

    // 0x142112289: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001fee23 = t423;
    *(uint8_t*)0x7fff001fee22 = t424;
    *(uint8_t*)0x7fff001fee21 = t425;
    *(uint32_t*)0x7fff001fee20 = v3197;

    // 0x14211229d: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t426;
    *(uint8_t*)0x7fff001fec96 = t427;
    *(uint8_t*)0x7fff001fec95 = t428;
    *(uint8_t*)0x7fff001fec94 = t429;
    *(uint8_t*)0x7fff001fec93 = t430;
    *(uint8_t*)0x7fff001fec92 = t431;
    *(uint8_t*)0x7fff001fec91 = t432;
    *(uint64_t*)0x7fff001fec90 = v3217;

    // 0x1421122af: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = t433;
    *(uint8_t*)0x7fff001fec9e = t434;
    *(uint8_t*)0x7fff001fec9d = t435;
    *(uint8_t*)0x7fff001fec9c = t436;
    *(uint8_t*)0x7fff001fec9b = t437;
    *(uint8_t*)0x7fff001fec9a = t438;
    *(uint8_t*)0x7fff001fec99 = t439;
    *(uint64_t*)0x7fff001fec98 = v3234;

    // 0x1421122c3: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0xb4;
    *(uint8_t*)0x7fff001fecae = 0xa5;
    *(uint8_t*)0x7fff001fecad = 0x97;
    *(uint8_t*)0x7fff001fecac = 0xdf;
    *(uint8_t*)0x7fff001fecab = 0x12;
    *(uint8_t*)0x7fff001fecaa = 0xb6;
    *(uint8_t*)0x7fff001feca9 = 0xa0;
    *(uint64_t*)0x7fff001feca8 = v3255;

    // 0x1421122d7: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xdb;
    *(uint8_t*)0x7fff001fed4e = 0xe1;
    *(uint8_t*)0x7fff001fed4d = 0xc4;
    *(uint8_t*)0x7fff001fed4c = 0xba;
    *(uint8_t*)0x7fff001fed4b = 0x5e;
    *(uint8_t*)0x7fff001fed4a = 0x30;
    *(uint8_t*)0x7fff001fed49 = 0x2a;
    *(uint64_t*)0x7fff001fed48 = v3275;

    // 0x1421122e7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v3296;

    // 0x142112318: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3356;

    // 0x142112336: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3386;

    // 0x14211234d: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v3026;

    // 0x1421123b2: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t440;
    *(uint8_t*)0x7fff001fecbe = t441;
    *(uint8_t*)0x7fff001fecbd = t442;
    *(uint8_t*)0x7fff001fecbc = t443;
    *(uint8_t*)0x7fff001fecbb = t444;
    *(uint8_t*)0x7fff001fecba = t445;
    *(uint8_t*)0x7fff001fecb9 = t446;
    *(uint64_t*)0x7fff001fecb8 = v3525;

    // 0x1421123e3: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t447;
    *(uint8_t*)0x7fff001fedde = t448;
    *(uint8_t*)0x7fff001feddd = t449;
    *(uint8_t*)0x7fff001feddc = t450;
    *(uint8_t*)0x7fff001feddb = t451;
    *(uint8_t*)0x7fff001fedda = t452;
    *(uint8_t*)0x7fff001fedd9 = t453;
    *(uint64_t*)0x7fff001fedd8 = v3586;

    // 0x142112414: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2878;

    // 0x142112443: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3195;

    // 0x142112480: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v3773;

    // 0x142112487: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3523;

    // 0x1421124b2: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x5c;
    *(uint8_t*)0x7fff001fedce = 0x72;
    *(uint8_t*)0x7fff001fedcd = 0xee;
    *(uint8_t*)0x7fff001fedcc = 0x13;
    *(uint8_t*)0x7fff001fedcb = 0x5d;
    *(uint8_t*)0x7fff001fedca = 0x21;
    *(uint8_t*)0x7fff001fedc9 = 0x36;
    *(uint64_t*)0x7fff001fedc8 = v3607;

    // 0x1421124e3: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3903;

    // 0x14211252c: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1421125a2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t454;
    *(uint8_t*)0x7fff001fed5e = t455;
    *(uint8_t*)0x7fff001fed5d = t456;
    *(uint8_t*)0x7fff001fed5c = t457;
    *(uint8_t*)0x7fff001fed5b = t458;
    *(uint8_t*)0x7fff001fed5a = t459;
    *(uint8_t*)0x7fff001fed59 = t460;
    *(uint64_t*)0x7fff001fed58 = v3163;

    // 0x1421125ef: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t461;
    *(uint8_t*)0x7fff001fedbe = t462;
    *(uint8_t*)0x7fff001fedbd = t463;
    *(uint8_t*)0x7fff001fedbc = t464;
    *(uint8_t*)0x7fff001fedbb = t465;
    *(uint8_t*)0x7fff001fedba = t466;
    *(uint8_t*)0x7fff001fedb9 = t467;
    *(uint64_t*)0x7fff001fedb8 = v4213;

    // 0x1421125fe: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4244;

    // 0x142112605: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t468;
    *(uint8_t*)0x7fff001fecb6 = t469;
    *(uint8_t*)0x7fff001fecb5 = t470;
    *(uint8_t*)0x7fff001fecb4 = t471;
    *(uint8_t*)0x7fff001fecb3 = t472;
    *(uint8_t*)0x7fff001fecb2 = t473;
    *(uint8_t*)0x7fff001fecb1 = t474;
    *(uint64_t*)0x7fff001fecb0 = v4259;

    // 0x142112659: cmp r13, rax
    *(bytes<0>*)<sym> = t475;

    // 0x142112664: and eax, r11d
    *(bytes<0>*)<sym> = t476;

    // 0x14211266a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t477;
    *(uint8_t*)0x7fff001feda6 = t478;
    *(uint8_t*)0x7fff001feda5 = t479;
    *(uint8_t*)0x7fff001feda4 = t480;
    *(uint8_t*)0x7fff001feda3 = t481;
    *(uint8_t*)0x7fff001feda2 = t482;
    *(uint8_t*)0x7fff001feda1 = t483;
    *(uint64_t*)0x7fff001feda0 = v4374;

    // 0x1421126f0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4523;

    // 0x142112708: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3385f2928ffb58e9;

    // 0x14211270e: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14211273d: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x45;
    *(uint8_t*)0x7fff001fed6e = 0x54;
    *(uint8_t*)0x7fff001fed6d = 0x26;
    *(uint8_t*)0x7fff001fed6c = 0xc1;
    *(uint8_t*)0x7fff001fed6b = 0x70;
    *(uint8_t*)0x7fff001fed6a = 0x56;
    *(uint8_t*)0x7fff001fed69 = 0xcd;
    *(uint64_t*)0x7fff001fed68 = v4605;

    // 0x142112748: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t484;
    *(uint8_t*)0x7fff001fedf6 = t485;
    *(uint8_t*)0x7fff001fedf5 = t486;
    *(uint8_t*)0x7fff001fedf4 = t487;
    *(uint8_t*)0x7fff001fedf3 = t488;
    *(uint8_t*)0x7fff001fedf2 = t489;
    *(uint8_t*)0x7fff001fedf1 = t490;
    *(uint64_t*)0x7fff001fedf0 = v4618;

    // 0x142112750: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t491;
    *(uint8_t*)0x7fff001fed26 = t492;
    *(uint8_t*)0x7fff001fed25 = t493;
    *(uint8_t*)0x7fff001fed24 = t494;
    *(uint8_t*)0x7fff001fed23 = t495;
    *(uint8_t*)0x7fff001fed22 = t496;
    *(uint8_t*)0x7fff001fed21 = t497;
    *(uint64_t*)0x7fff001fed20 = v4631;

    // 0x14211275b: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t498;
    *(uint8_t*)0x7fff001fed1e = t499;
    *(uint8_t*)0x7fff001fed1d = t500;
    *(uint8_t*)0x7fff001fed1c = t501;
    *(uint8_t*)0x7fff001fed1b = t502;
    *(uint8_t*)0x7fff001fed1a = t503;
    *(uint8_t*)0x7fff001fed19 = t504;
    *(uint64_t*)0x7fff001fed18 = v4644;

    // 0x142112769: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t505;
    *(uint8_t*)0x7fff001fee0e = t506;
    *(uint8_t*)0x7fff001fee0d = t507;
    *(uint8_t*)0x7fff001fee0c = t508;
    *(uint8_t*)0x7fff001fee0b = t509;
    *(uint8_t*)0x7fff001fee0a = t510;
    *(uint8_t*)0x7fff001fee09 = t511;
    *(uint64_t*)0x7fff001fee08 = v4657;

    // 0x142112774: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = t512;
    *(uint8_t*)0x7fff001fed0e = t513;
    *(uint8_t*)0x7fff001fed0d = t514;
    *(uint8_t*)0x7fff001fed0c = t515;
    *(uint8_t*)0x7fff001fed0b = t516;
    *(uint8_t*)0x7fff001fed0a = t517;
    *(uint8_t*)0x7fff001fed09 = t518;
    *(uint64_t*)0x7fff001fed08 = v4670;

    // 0x142112782: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = t519;
    *(uint8_t*)0x7fff001fecfe = t520;
    *(uint8_t*)0x7fff001fecfd = t521;
    *(uint8_t*)0x7fff001fecfc = t522;
    *(uint8_t*)0x7fff001fecfb = t523;
    *(uint8_t*)0x7fff001fecfa = t524;
    *(uint8_t*)0x7fff001fecf9 = t525;
    *(uint64_t*)0x7fff001fecf8 = v4683;

    // 0x142112790: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4696;

    // 0x14211279e: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4709;

    // 0x1421127b7: mov dword ptr [rcx + rdi], r13d
    *(uint8_t*)0x117 = t423;
    *(uint8_t*)0x116 = t424;
    *(uint8_t*)0x115 = t425;
    *(uint8_t*)0x114 = t526;
    *(uint32_t*)0x114 = v3197;

    // 0x1421127d1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2b979b92ee411210;

    // 0x1421127ed: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4776;

    // 0x142112827: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffffdbe1c4ba5e302aea;

    // 0x14211284a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1deaf1325a0e3096;

    // 0x142112853: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x142112888: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x23;
    *(uint8_t*)0x7fff001fecd6 = 0xad;
    *(uint8_t*)0x7fff001fecd5 = 0x7b;
    *(uint8_t*)0x7fff001fecd4 = 0x2b;
    *(uint8_t*)0x7fff001fecd3 = 0x97;
    *(uint8_t*)0x7fff001fecd2 = 0xfe;
    *(uint8_t*)0x7fff001fecd1 = 0x6d;
    *(uint64_t*)0x7fff001fecd0 = v4967;

    // 0x1421128aa: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5015;

    // 0x14211292e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5170;

    // 0x142112936: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t527;
    *(uint8_t*)0x7fff001fee26 = t528;
    *(uint8_t*)0x7fff001fee25 = t529;
    *(uint8_t*)0x7fff001fee24 = t530;
    *(uint8_t*)0x7fff001fee23 = t531;
    *(uint8_t*)0x7fff001fee22 = t532;
    *(uint8_t*)0x7fff001fee21 = t533;
    *(uint64_t*)0x7fff001fee20 = v5183;

    // 0x142112949: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1d2623298458296e;

    // 0x142112951: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x14211298e: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fec87 = 0x63;
    *(uint8_t*)0x7fff001fec86 = 0xa6;
    *(uint8_t*)0x7fff001fec85 = 0x43;
    *(uint8_t*)0x7fff001fec84 = 0x44;
    *(uint8_t*)0x7fff001fec83 = 0x62;
    *(uint8_t*)0x7fff001fec82 = 0xf;
    *(uint8_t*)0x7fff001fec81 = 0x4d;
    *(uint64_t*)0x7fff001fec80 = v5277;

    // 0x14211299a: mov qword ptr [r15 + rdx], rcx
    *(uint8_t*)0x11f = t534;
    *(uint8_t*)0x11e = t535;
    *(uint8_t*)0x11d = t536;
    *(uint8_t*)0x11c = t537;
    *(uint8_t*)0x11b = t538;
    *(uint8_t*)0x11a = t539;
    *(uint8_t*)0x119 = t540;
    *(uint64_t*)0x118 = v5290;

    // 0x1421129b9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe7b8c7d27017d0dd;

    // 0x1421129c3: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x142112a02: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xce70d43535f0e9eb;

    // 0x142112a0e: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x142112a46: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5490;

    // 0x142112a54: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x14;
    *(uint8_t*)0x7fff001fedbe = 0x19;
    *(uint8_t*)0x7fff001fedbd = 0xfd;
    *(uint8_t*)0x7fff001fedbc = 0xe6;
    *(uint8_t*)0x7fff001fedbb = 0xe6;
    *(uint8_t*)0x7fff001fedba = 0x39;
    *(uint8_t*)0x7fff001fedb9 = 0x61;
    *(uint64_t*)0x7fff001fedb8 = v5521;

    // 0x142112aea: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5702;

    // 0x142112b27: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v5759;

    // 0x142112b90: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t541;
    *(uint8_t*)0x7fff001fed36 = t542;
    *(uint8_t*)0x7fff001fed35 = t543;
    *(uint8_t*)0x7fff001fed34 = t544;
    *(uint8_t*)0x7fff001fed33 = t545;
    *(uint8_t*)0x7fff001fed32 = t546;
    *(uint8_t*)0x7fff001fed31 = t547;
    *(uint64_t*)0x7fff001fed30 = v5872;

    // 0x142112b9f: mov eax, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x142112ba1: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t549;
    *(uint32_t*)0x7fff001fed98 = t548;

    // 0x142112c0b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6024;

    // 0x142112c34: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc2d81052fafa219d;

    // 0x142112c3a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142112c79: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x391368819a11adfc;

    // 0x142112c83: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6164;

    // 0x142112c97: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x63;
    *(uint8_t*)0x7fff001fedd6 = 0xa6;
    *(uint8_t*)0x7fff001fedd5 = 0x43;
    *(uint8_t*)0x7fff001fedd4 = 0x44;
    *(uint8_t*)0x7fff001fedd3 = 0x62;
    *(uint8_t*)0x7fff001fedd2 = 0xf;
    *(uint8_t*)0x7fff001fedd1 = 0x4d;
    *(uint64_t*)0x7fff001fedd0 = v5918;

    // 0x142112cba: mov ebx, eax
    *(bytes<0>*)<sym> = t550;

    // 0x142112cd1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe3232db16ac5dd9e;

    // 0x142112cda: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x142112d0c: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x93;
    *(uint8_t*)0x7fff001fed06 = 0x4;
    *(uint8_t*)0x7fff001fed05 = 0x13;
    *(uint8_t*)0x7fff001fed04 = 0x9b;
    *(uint8_t*)0x7fff001fed03 = 0x5d;
    *(uint8_t*)0x7fff001fed02 = 0x9b;
    *(uint8_t*)0x7fff001fed01 = 0x64;
    *(uint64_t*)0x7fff001fed00 = v6342;

    // 0x142112d4d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6432;

    // 0x142112d58: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t551;
    *(uint8_t*)0x7fff001fee26 = t552;
    *(uint8_t*)0x7fff001fee25 = t553;
    *(uint8_t*)0x7fff001fee24 = t554;
    *(uint8_t*)0x7fff001fee23 = t555;
    *(uint8_t*)0x7fff001fee22 = t556;
    *(uint8_t*)0x7fff001fee21 = t557;
    *(uint64_t*)0x7fff001fee20 = v6454;

    // 0x142112db8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t558;
    *(uint8_t*)0x7fff001fedf6 = t559;
    *(uint8_t*)0x7fff001fedf5 = t560;
    *(uint8_t*)0x7fff001fedf4 = t561;
    *(uint8_t*)0x7fff001fedf3 = t562;
    *(uint8_t*)0x7fff001fedf2 = t563;
    *(uint8_t*)0x7fff001fedf1 = t564;
    *(uint64_t*)0x7fff001fedf0 = v6552;

    // 0x142112dc1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6571;

    // 0x142112dcf: mov eax, esi
    *(bytes<0>*)<sym> = t565;

    // 0x142112dd1: and eax, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x142112dda: mov ecx, esi
    *(bytes<0>*)<sym> = t565;

    // 0x142112ddc: and ecx, r12d
    *(bytes<0>*)<sym> = t567;

    // 0x142112ddf: add ecx, ecx
    *(bytes<0>*)<sym> = t568;

    // 0x142112de1: lea r9d, [rsi + r12]
    *(bytes<0>*)<sym> = t569;

    // 0x142112de5: and r9d, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x142112de8: neg ecx
    *(bytes<0>*)<sym> = t571;

    // 0x142112dea: add ecx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x142112dec: add ecx, 0x81f663
    *(bytes<0>*)<sym> = t573;

    // 0x142112df2: and ecx, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x142112dfc: mov edx, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x142112dff: and edx, r15d
    *(bytes<0>*)<sym> = t576;

    // 0x142112e02: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = t577;
    *(uint8_t*)0x7fff001fedc2 = t578;
    *(uint8_t*)0x7fff001fedc1 = t579;
    *(uint32_t*)0x7fff001fedc0 = v6681;

    // 0x142112e0c: and edx, 0x1bff416
    *(bytes<0>*)<sym> = t580;

    // 0x142112e12: mov r8d, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x142112e15: sub r8d, edx
    *(bytes<0>*)<sym> = t581;

    // 0x142112e1b: cmp ecx, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x142112e21: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t583;
    *(uint8_t*)0x7fff001fed3e = t584;
    *(uint8_t*)0x7fff001fed3d = t585;
    *(uint8_t*)0x7fff001fed3c = t586;
    *(uint8_t*)0x7fff001fed3b = t587;
    *(uint8_t*)0x7fff001fed3a = t588;
    *(uint8_t*)0x7fff001fed39 = t589;
    *(uint64_t*)0x7fff001fed38 = v6662;

    // 0x142112e2c: cmp r9d, eax
    *(bytes<0>*)<sym> = t590;

    // 0x142112e39: adc ecx, eax
    *(bytes<0>*)<sym> = t591;

    // 0x142112e46: and eax, 0x4e4
    *(bytes<0>*)<sym> = t592;

    // 0x142112e4b: sub esi, eax
    *(bytes<0>*)<sym> = t593;

    // 0x142112e50: add ecx, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x142112e53: sub ecx, r13d
    *(bytes<0>*)<sym> = t595;

    // 0x142112e58: and ebx, r15d
    *(bytes<0>*)<sym> = t596;

    // 0x142112e62: add eax, r11d
    *(bytes<0>*)<sym> = t597;

    // 0x142112e65: and eax, r15d
    *(bytes<0>*)<sym> = t598;

    // 0x142112e68: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t599;
    *(uint8_t*)0x7fff001fed46 = t600;
    *(uint8_t*)0x7fff001fed45 = t601;
    *(uint8_t*)0x7fff001fed44 = t602;
    *(uint8_t*)0x7fff001fed43 = t603;
    *(uint8_t*)0x7fff001fed42 = t604;
    *(uint8_t*)0x7fff001fed41 = t605;
    *(uint64_t*)0x7fff001fed40 = v6863;

    // 0x142112e71: cmp ebx, eax
    *(bytes<0>*)<sym> = t606;

    // 0x142112e77: or edx, r13d
    *(bytes<0>*)<sym> = t607;

    // 0x142112e7a: neg edx
    *(bytes<0>*)<sym> = t608;

    // 0x142112e7e: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t609;

    // 0x142112e87: and ebx, r13d
    *(bytes<0>*)<sym> = t610;

    // 0x142112e8a: or edi, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x142112e8e: cmp r9d, r12d
    *(bytes<0>*)<sym> = t612;

    // 0x142112e94: add r11d, edx
    *(bytes<0>*)<sym> = t613;

    // 0x142112e99: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t614;

    // 0x142112ea3: and eax, edx
    *(bytes<0>*)<sym> = t615;

    // 0x142112eab: add r11d, r12d
    *(bytes<0>*)<sym> = t616;

    // 0x142112eae: and r11d, r15d
    *(bytes<0>*)<sym> = t617;

    // 0x142112eb4: cmp r11d, r12d
    *(bytes<0>*)<sym> = t618;

    // 0x142112ebb: or r9d, eax
    *(bytes<0>*)<sym> = t619;

    // 0x142112ebe: add r9d, esi
    *(bytes<0>*)<sym> = t620;

    // 0x142112ec8: cmp eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t621;

    // 0x142112ed0: sub esi, edi
    *(bytes<0>*)<sym> = t622;

    // 0x142112ee6: add r8d, edx
    *(bytes<0>*)<sym> = t623;

    // 0x142112ee9: sub r8d, r13d
    *(bytes<0>*)<sym> = t624;

    // 0x142112eec: add r8d, r12d
    *(bytes<0>*)<sym> = t625;

    // 0x142112eef: and r15d, r8d
    *(bytes<0>*)<sym> = t626;

    // 0x142112f0a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t627;
    *(uint8_t*)0x7fff001fedc6 = t628;
    *(uint8_t*)0x7fff001fedc5 = t629;
    *(uint8_t*)0x7fff001fedc4 = t630;
    *(uint8_t*)0x7fff001fedc3 = t631;
    *(uint8_t*)0x7fff001fedc2 = t632;
    *(uint8_t*)0x7fff001fedc1 = t633;
    *(uint64_t*)0x7fff001fedc0 = v7153;

    // 0x142112f3a: cmp r15d, r11d
    *(bytes<0>*)<sym> = t634;

    // 0x142112f41: or esi, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x142112f43: sub r9d, esi
    *(bytes<0>*)<sym> = t636;

    // 0x142112f53: add r9d, 0x272
    *(bytes<0>*)<sym> = t637;

    // 0x142112fba: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t638;
    *(uint8_t*)0x7fff001fee46 = t639;
    *(uint8_t*)0x7fff001fee45 = t640;
    *(uint8_t*)0x7fff001fee44 = t641;
    *(uint8_t*)0x7fff001fee43 = t642;
    *(uint8_t*)0x7fff001fee42 = t643;
    *(uint8_t*)0x7fff001fee41 = t644;
    *(uint64_t*)0x7fff001fee40 = v7422;

    // 0x142112fbd: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t645;
    *(uint8_t*)0x7fff001fee4e = t646;
    *(uint8_t*)0x7fff001fee4d = t647;
    *(uint8_t*)0x7fff001fee4c = t648;
    *(uint8_t*)0x7fff001fee4b = t649;
    *(uint8_t*)0x7fff001fee4a = t650;
    *(uint8_t*)0x7fff001fee49 = t651;
    *(uint64_t*)0x7fff001fee48 = v7412;

    // 0x142112fcc: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7448;

    // 0x142112fe2: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7486;

    // 0x142113046: and r10d, edx
    *(bytes<0>*)<sym> = t652;

    // 0x14211306a: cmp r9, rbx
    *(bytes<0>*)<sym> = t653;

    // 0x14211306d: adc edx, r14d
    *(bytes<0>*)<sym> = t654;

    // 0x142113073: cmp r9, rsi
    *(bytes<0>*)<sym> = t655;

    // 0x142113076: sbb edx, r10d
    *(bytes<0>*)<sym> = t656;

    // 0x14211307d: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t657;
    *(uint8_t*)0x7fff001fee76 = t658;
    *(uint8_t*)0x7fff001fee75 = t659;
    *(uint8_t*)0x7fff001fee74 = t660;
    *(uint8_t*)0x7fff001fee73 = t661;
    *(uint8_t*)0x7fff001fee72 = t662;
    *(uint8_t*)0x7fff001fee71 = t663;
    *(uint64_t*)0x7fff001fee70 = v7527;

    // 0x1421130a6: mov qword ptr [r11 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t664;
    *(uint8_t*)0x7fff001fee96 = t665;
    *(uint8_t*)0x7fff001fee95 = t666;
    *(uint8_t*)0x7fff001fee94 = t667;
    *(uint8_t*)0x7fff001fee93 = t668;
    *(uint8_t*)0x7fff001fee92 = t669;
    *(uint8_t*)0x7fff001fee91 = t670;
    *(uint64_t*)0x7fff001fee90 = v7742;

    // 0x1421130ba: cmp qword ptr [rbp - 0x100], 0
    *(bytes<0>*)<sym> = v5872;

    // 0x1421130cd: and r9d, esi
    *(bytes<0>*)<sym> = t671;

    // 0x1421130f8: mov qword ptr [r11 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t672;
    *(uint8_t*)0x7fff001feece = t673;
    *(uint8_t*)0x7fff001feecd = t674;
    *(uint8_t*)0x7fff001feecc = t675;
    *(uint8_t*)0x7fff001feecb = t676;
    *(uint8_t*)0x7fff001feeca = t677;
    *(uint8_t*)0x7fff001feec9 = t678;
    *(uint64_t*)0x7fff001feec8 = v7828;

    // 0x14211311b: mov qword ptr [r11 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7861;

    // 0x14211314f: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t679;
    *(uint8_t*)0x7fff001fef2e = t680;
    *(uint8_t*)0x7fff001fef2d = t681;
    *(uint8_t*)0x7fff001fef2c = t682;
    *(uint8_t*)0x7fff001fef2b = t683;
    *(uint8_t*)0x7fff001fef2a = t684;
    *(uint8_t*)0x7fff001fef29 = t685;
    *(uint64_t*)0x7fff001fef28 = v7918;

    // 0x1421131af: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7993;

    // 0x142113240: mov qword ptr [rcx + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v8198;

    // 0x14211324e: mov qword ptr [rcx + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t686;
    *(uint8_t*)0x7fff001fef3e = t687;
    *(uint8_t*)0x7fff001fef3d = t688;
    *(uint8_t*)0x7fff001fef3c = t689;
    *(uint8_t*)0x7fff001fef3b = t690;
    *(uint8_t*)0x7fff001fef3a = t691;
    *(uint8_t*)0x7fff001fef39 = t692;
    *(uint64_t*)0x7fff001fef38 = v8219;

    // 0x1421133c2: mov eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t548;

    // 0x14211344e: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t693;
    *(uint8_t*)0x7fff001fef66 = t694;
    *(uint8_t*)0x7fff001fef65 = t695;
    *(uint8_t*)0x7fff001fef64 = t696;
    *(uint8_t*)0x7fff001fef63 = t697;
    *(uint8_t*)0x7fff001fef62 = t698;
    *(uint8_t*)0x7fff001fef61 = t699;
    *(uint64_t*)0x7fff001fef60 = v8451;

    // 0x14211345c: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t700;
    *(uint8_t*)0x7fff001fef9e = t701;
    *(uint8_t*)0x7fff001fef9d = t702;
    *(uint8_t*)0x7fff001fef9c = t703;
    *(uint8_t*)0x7fff001fef9b = t704;
    *(uint8_t*)0x7fff001fef9a = t705;
    *(uint8_t*)0x7fff001fef99 = t706;
    *(uint64_t*)0x7fff001fef98 = v8489;

    // 0x142113464: mov qword ptr [r12 + 0x160], rdx
    *(uint64_t*)0x7fff001fefa0 = v8796;

    // 0x14211346c: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v8804;

    // 0x1421134f2: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t707;
    *(uint8_t*)0x7fff001fefb6 = t708;
    *(uint8_t*)0x7fff001fefb5 = t709;
    *(uint8_t*)0x7fff001fefb4 = t710;
    *(uint8_t*)0x7fff001fefb3 = t711;
    *(uint8_t*)0x7fff001fefb2 = t712;
    *(uint8_t*)0x7fff001fefb1 = t713;
    *(uint64_t*)0x7fff001fefb0 = v8974;

    // 0x1421135ba: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t714;
    *(uint8_t*)0x7fff001fefde = t715;
    *(uint8_t*)0x7fff001fefdd = t716;
    *(uint8_t*)0x7fff001fefdc = t717;
    *(uint8_t*)0x7fff001fefdb = t718;
    *(uint8_t*)0x7fff001fefda = t719;
    *(uint8_t*)0x7fff001fefd9 = t720;
    *(uint64_t*)0x7fff001fefd8 = v9201;

    // 0x1421135d6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9230;

    // 0x1403b29d9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1403b29de;

    // 0x1403b29e6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1403b29ea;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t721;
    *(uint8_t*)0x7fff001feff6 = t722;
    *(uint8_t*)0x7fff001feff5 = t723;
    *(uint8_t*)0x7fff001feff4 = t724;
    *(uint8_t*)0x7fff001feff3 = t725;
    *(uint8_t*)0x7fff001feff2 = t726;
    *(uint8_t*)0x7fff001feff1 = t727;
    *(uint64_t*)0x7fff001feff0 = v9471;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t728;
    *(uint8_t*)0x7fff001fefee = t729;
    *(uint8_t*)0x7fff001fefed = t730;
    *(uint8_t*)0x7fff001fefec = t731;
    *(uint8_t*)0x7fff001fefeb = t732;
    *(uint8_t*)0x7fff001fefea = t733;
    *(uint8_t*)0x7fff001fefe9 = t734;
    *(uint64_t*)0x7fff001fefe8 = v9447;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t735;
    *(uint8_t*)0x7fff001fefe6 = t736;
    *(uint8_t*)0x7fff001fefe5 = t737;
    *(uint8_t*)0x7fff001fefe4 = t738;
    *(uint8_t*)0x7fff001fefe3 = t739;
    *(uint8_t*)0x7fff001fefe2 = t740;
    *(uint8_t*)0x7fff001fefe1 = t741;
    *(uint64_t*)0x7fff001fefe0 = v9455;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t742;
    *(uint8_t*)0x7fff001fefde = t743;
    *(uint8_t*)0x7fff001fefdd = t744;
    *(uint8_t*)0x7fff001fefdc = t745;
    *(uint8_t*)0x7fff001fefdb = t746;
    *(uint8_t*)0x7fff001fefda = t747;
    *(uint8_t*)0x7fff001fefd9 = t748;
    *(uint64_t*)0x7fff001fefd8 = v9487;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t749;
    *(uint8_t*)0x7fff001fefd6 = t750;
    *(uint8_t*)0x7fff001fefd5 = t751;
    *(uint8_t*)0x7fff001fefd4 = t752;
    *(uint8_t*)0x7fff001fefd3 = t753;
    *(uint8_t*)0x7fff001fefd2 = t754;
    *(uint8_t*)0x7fff001fefd1 = t755;
    *(uint64_t*)0x7fff001fefd0 = v9485;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v9491;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0xe6cab7af940e9622 = 0x0;
    *(uint8_t*)0xe6cab7af940e9621 = 0x0;
    *(uint8_t*)0xe6cab7af940e9620 = 0x0;
    *(uint8_t*)0xe6cab7af940e961f = 0x0;
    *(uint8_t*)0xe6cab7af940e961e = 0x0;
    *(uint8_t*)0xe6cab7af940e961d = 0x0;
    *(uint8_t*)0xe6cab7af940e961c = 0x0;
    *(uint64_t*)0xe6cab7af940e961b = v9693;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0x4564dbac53ca5612 = t756;
    *(uint8_t*)0x4564dbac53ca5611 = t757;
    *(uint8_t*)0x4564dbac53ca5610 = t758;
    *(uint8_t*)0x4564dbac53ca560f = t759;
    *(uint8_t*)0x4564dbac53ca560e = t760;
    *(uint8_t*)0x4564dbac53ca560d = t761;
    *(uint8_t*)0x4564dbac53ca560c = t762;
    *(uint64_t*)0x4564dbac53ca560b = t763;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t764;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t765;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t766;
    *(uint8_t*)0x7fff001fefa6 = t767;
    *(uint8_t*)0x7fff001fefa5 = t768;
    *(uint8_t*)0x7fff001fefa4 = t769;
    *(uint8_t*)0x7fff001fefa3 = t770;
    *(uint8_t*)0x7fff001fefa2 = t771;
    *(uint8_t*)0x7fff001fefa1 = t772;
    *(uint64_t*)0x7fff001fefa0 = v9782;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v9834;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t773;
    *(uint8_t*)0x7fff001fef8e = t774;
    *(uint8_t*)0x7fff001fef8d = t775;
    *(uint8_t*)0x7fff001fef8c = t776;
    *(uint8_t*)0x7fff001fef8b = t777;
    *(uint8_t*)0x7fff001fef8a = t778;
    *(uint8_t*)0x7fff001fef89 = t779;
    *(uint64_t*)0x7fff001fef88 = v9801;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v9836;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t780;
    *(uint8_t*)0x7fff001fef7e = t781;
    *(uint8_t*)0x7fff001fef7d = t782;
    *(uint8_t*)0x7fff001fef7c = t783;
    *(uint8_t*)0x7fff001fef7b = t784;
    *(uint8_t*)0x7fff001fef7a = t785;
    *(uint8_t*)0x7fff001fef79 = t786;
    *(uint64_t*)0x7fff001fef78 = v9809;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t787;
    *(uint8_t*)0x7fff001fef76 = t788;
    *(uint8_t*)0x7fff001fef75 = t789;
    *(uint8_t*)0x7fff001fef74 = t790;
    *(uint8_t*)0x7fff001fef73 = t791;
    *(uint8_t*)0x7fff001fef72 = t792;
    *(uint8_t*)0x7fff001fef71 = t793;
    *(uint64_t*)0x7fff001fef70 = v9830;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9784;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
