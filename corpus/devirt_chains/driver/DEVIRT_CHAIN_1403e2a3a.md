# Devirtualized pseudocode — chain driver_1403e2a3a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e2a3a` |
| seed | `0xd17ef750e247b342` |
| insns_emulated | `3759` |
| expected_insns | `1155` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18019e1e3c56de43` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1119 |
| raw mem_writes | 6476 |
| stmts after lifting | 2681 |
| constant-only writes before fold | 1206 |
| constant-only writes after fold  | 1206 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 675 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0x18019e1e3c56cabd
   rcx = 0xe99ef570709fa4c5
   rdx = 0xe55f6b84286a4000
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0x18019e1e3c56de45
```

## CSE common sub-expressions

```
    t1 = (v2842 ^ v2840)
    t2 = (v2846 * v2840)
    t3 = (v2857 >> 0x3c)
    t4 = (v2866 >> 0x20)
    t5 = (v2868 >> (zext<64>(extract<7:0>(v2859)) & 0x3f))
    t6 = (v2875 ^ v2853)
    t7 = (v2891 ^ v2889)
    t8 = (v2893 * v2889)
    t9 = (v2904 >> 0x3c)
   t10 = (v2913 >> 0x20)
   t11 = (v2915 >> (zext<64>(extract<7:0>(v2906)) & 0x3f))
   t12 = (v2882 * v2840)
   t13 = (v2922 ^ v2900)
   t14 = (v2933 * v2889)
   t15 = (v2929 ^ v2940)
   t16 = (v2951 ^ v2944)
   t17 = concat(0x0, ((v2965 == 0) ? 0x1 : 0x0))
   t18 = (v2982 ^ v2980)
   t19 = (v2995 * v2980)
   t20 = (v3006 >> 0x3c)
   t21 = (v3015 >> 0x20)
   t22 = (v3017 >> (zext<64>(extract<7:0>(v3008)) & 0x3f))
   t23 = (v3024 ^ v3002)
   t24 = (v3031 * v2980)
   t25 = (v3038 ^ v2940)
   t26 = (v3060 ^ v3042)
   t27 = concat(0x0, ((v3074 == 0) ? 0x1 : 0x0))
   t28 = (v3069 | v2960)
   t29 = concat(0x0, ((v3101 == 1) ? 0x1 : 0x0))
   t30 = (v3107 ^ v3105)
   t31 = (v3109 * v3105)
   t32 = (v3120 >> 0x3c)
   t33 = (v3129 >> 0x20)
   t34 = (v3131 >> (zext<64>(extract<7:0>(v3122)) & 0x3f))
   t35 = (v3138 ^ v3116)
   t36 = (v3145 * v3105)
   t37 = (v3152 ^ v2940)
   t38 = concat(0x0, ((v3178 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3178 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3197)
   t41 = (v3227 * v3198)
   t42 = (v3336 - v3229)
   t43 = (v3229 + v2800)
   t44 = (v3402 - v3757)
   t45 = (v3777 - v3352)
   t46 = (v3793 + v3785)
   t47 = (v3757 + v2794)
   t48 = (v3803 + v3352)
   t49 = (v3811 + v3819)
   t50 = (v3846 ^ v3844)
   t51 = (v3850 * v3844)
   t52 = (v3861 >> 0x3c)
   t53 = (v3870 >> 0x20)
   t54 = (v3872 >> (zext<64>(extract<7:0>(v3863)) & 0x3f))
   t55 = (v3888 ^ v3886)
   t56 = (v3890 * v3886)
   t57 = (v3901 >> 0x3c)
   t58 = (v3910 >> 0x20)
   t59 = (v3912 >> (zext<64>(extract<7:0>(v3903)) & 0x3f))
   t60 = (v3879 ^ v3857)
   t61 = (v3926 * v3844)
   t62 = (v3919 ^ v3897)
   t63 = (v3937 * v3886)
   t64 = (v3944 ^ v3933)
   t65 = (v3979 ^ v3972)
   t66 = concat(0x0, ((v3993 == 0) ? 0x1 : 0x0))
   t67 = (v4012 ^ v3997)
   t68 = (v4014 * v3997)
   t69 = (v4025 >> 0x3c)
   t70 = (v4034 >> 0x20)
   t71 = (v4036 >> (zext<64>(extract<7:0>(v4027)) & 0x3f))
   t72 = (v4043 ^ v4021)
   t73 = (v4050 * v3997)
   t74 = (v4057 ^ v3933)
   t75 = (v4079 ^ v4061)
   t76 = concat(0x0, ((v4093 == 0) ? 0x1 : 0x0))
   t77 = (v4088 | v3988)
   t78 = concat(extract<63:8>(v4097), ((v4102 == 1) ? 0x1 : 0x0))
   t79 = (v3999 ^ v4106)
   t80 = (v4108 * v4106)
   t81 = (v4119 >> 0x3c)
   t82 = (v4128 >> 0x20)
   t83 = (v4130 >> (zext<64>(extract<7:0>(v4121)) & 0x3f))
   t84 = (v4137 ^ v4115)
   t85 = (v4144 * v4106)
   t86 = concat(0x0, (0x1 & ((v4102 == 1) ? 0x1 : 0x0)))
   t87 = (v4151 ^ v3933)
   t88 = concat(0x0, ((v4186 == 0) ? 0x1 : 0x0))
   t89 = concat(0x0, ((v4186 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4195)
   t91 = zext<?>(v4198)
   t92 = (v4531 | v2967)
   t93 = (v4540 | v4533)
   t94 = (v4611 | v4593)
   t95 = (v4613 | v4199)
   t96 = (v4647 * v4634)
   t97 = (v4653 + v4649)
   t98 = (v4665 | v4188)
   t99 = (v4672 | v3995)
  t100 = (v4679 | v4688)
  t101 = (v4713 * v4706)
  t102 = (v4719 + v4715)
  t103 = (v4740 * v4706)
  t104 = (v4746 + v4742)
  t105 = (v4790 * v3198)
  t106 = (v4792 - v4800)
  t107 = (v4800 + v4771)
  t108 = (v4818 - v4849)
  t109 = (v4865 - v4812)
  t110 = (v4881 + v4873)
  t111 = (v4849 + v2794)
  t112 = (v4891 + v4812)
  t113 = (v4899 + v4907)
  t114 = (v5004 ^ v5002)
  t115 = (v5008 * v5002)
  t116 = (v5019 >> 0x3c)
  t117 = (v5028 >> 0x20)
  t118 = (v5030 >> (zext<64>(extract<7:0>(v5021)) & 0x3f))
  t119 = (v5046 ^ v5044)
  t120 = (v5048 * v5044)
  t121 = (v5059 >> 0x3c)
  t122 = (v5068 >> 0x20)
  t123 = (v5070 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
  t124 = (v5037 ^ v5015)
  t125 = (v5084 * v5002)
  t126 = (v5077 ^ v5055)
  t127 = (v5095 * v5044)
  t128 = (v5108 ^ v5106)
  t129 = (v5110 * v5106)
  t130 = (v5121 >> 0x3c)
  t131 = (v5130 >> 0x20)
  t132 = (v5132 >> (zext<64>(extract<7:0>(v5123)) & 0x3f))
  t133 = (v5139 ^ v5117)
  t134 = (v5146 * v5106)
  t135 = (v4663 * v2053)
  t136 = (v5202 + v5194)
  t137 = (v5194 + v2403)
  t138 = (v5276 ^ v5091)
  t139 = (v5296 + v5278)
  t140 = (v5153 ^ v5091)
  t141 = (v5313 ^ v5306)
  t142 = concat(0x0, ((v5327 == 0) ? 0x1 : 0x0))
  t143 = (v5344 ^ v5342)
  t144 = (v5357 * v5342)
  t145 = (v5368 >> 0x3c)
  t146 = (v5377 >> 0x20)
  t147 = (v5379 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
  t148 = (v5386 ^ v5364)
  t149 = (v5393 * v5342)
  t150 = (v5400 ^ v5091)
  t151 = (v5411 ^ v5404)
  t152 = concat(0x0, ((v5425 == 0) ? 0x1 : 0x0))
  t153 = (v5420 | v5322)
  t154 = concat(0x0, ((v5452 == 1) ? 0x1 : 0x0))
  t155 = (v5006 ^ v5551)
  t156 = (v5553 * v5551)
  t157 = (v5564 >> 0x3c)
  t158 = (v5573 >> 0x20)
  t159 = (v5575 >> (zext<64>(extract<7:0>(v5566)) & 0x3f))
  t160 = (v5582 ^ v5560)
  t161 = (v5602 * v5551)
  t162 = (v5609 ^ v5091)
  t163 = concat(0x0, ((v5635 == 0) ? 0x1 : 0x0))
  t164 = concat(0x0, ((v5635 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v5654)
  t166 = (v5677 ^ v5673)
  t167 = (v5681 * v5673)
  t168 = (v5692 >> 0x3c)
  t169 = (v5701 >> 0x20)
  t170 = (v5703 >> (zext<64>(extract<7:0>(v5694)) & 0x3f))
  t171 = (v5710 ^ v5688)
  t172 = (v5717 * v5673)
  t173 = (v5724 ^ v2940)
  t174 = (v5298 * v5655)
  t175 = (v5750 - v5746)
  t176 = (v5760 + v5752)
  t177 = (v5762 * v3198)
  t178 = (v5770 + v5746)
  t179 = (v5784 ^ v5782)
  t180 = (v5786 * v5782)
  t181 = (v5797 >> 0x3c)
  t182 = (v5806 >> 0x20)
  t183 = (v5808 >> (zext<64>(extract<7:0>(v5799)) & 0x3f))
  t184 = (v5815 ^ v5793)
  t185 = (v5822 * v5782)
  t186 = (v5829 ^ v3933)
  t187 = (v5851 - v5774)
  t188 = (v5865 - v5774)
  t189 = (v5867 - v5861)
  t190 = (v5883 + v5875)
  t191 = (v5885 * v4199)
  t192 = (v5861 + v5893)
  t193 = (v5899 - v5897)
  t194 = (v5901 - v5774)
  t195 = (v5994 - v5774)
  t196 = (v5996 - v5861)
  t197 = (v6004 - v5893)
  t198 = (v6012 - v5990)
  t199 = (v6028 + v6020)
  t200 = (v6089 - v5774)
  t201 = (v6096 - v5861)
  t202 = (v6104 - v5893)
  t203 = (v6112 - v5990)
  t204 = (v6140 + v6132)
  t205 = (v5774 + v5454)
  t206 = (v6150 + v5897)
  t207 = (v6158 + v5990)
  t208 = (v6182 + v6174)
  t209 = zext<?>(v6213)
  t210 = zext<?>(v6216)
  t211 = (v6247 * v6249)
  t212 = (v6251 - v6217)
  t213 = (v6266 * v6274)
  t214 = (v6276 + v6217)
  t215 = (v6249 - v6280)
  t216 = (v6296 * v6298)
  t217 = (v6304 - v6280)
  t218 = (v6306 - v6300)
  t219 = (v6300 + v6324)
  t220 = (v6288 - v6328)
  t221 = (v6328 + v6280)
  t222 = (v6374 - v6280)
  t223 = (v6376 - v6300)
  t224 = (v6384 - v6324)
  t225 = (v6400 * v6402)
  t226 = (v6366 + v6404)
  t227 = (v6392 - v6404)
  t228 = (v6330 - v6404)
  t229 = (v6408 + v6432)
  t230 = (v6444 - v6432)
  t231 = zext<?>(v6496)
  t232 = zext<?>(v6499)
  t233 = (v6507 >> 0x19)
  t234 = concat(0x0, ((v6525 == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v6533)
  t236 = (v6542 << 0x19)
  t237 = (v6500 | v6544)
  t238 = (v6558 >> 0x32)
  t239 = concat(0x0, ((v6579 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v6583)
  t241 = zext<?>(v6591)
  t242 = (v6600 & v6551)
  t243 = (v6592 << 0x32)
  t244 = (v6602 | v6609)
  t245 = (v6623 - v6616)
  t246 = (v6633 | v6274)
  t247 = (v6635 | v6322)
  t248 = (v6655 | v6402)
  t249 = (v6662 * v6625)
  t250 = zext<?>(v6688)
  t251 = zext<?>(v6691)
  t252 = zext<?>(v6699)
  t253 = zext<?>(v6702)
  t254 = (v6710 >> 0x16)
  t255 = zext<?>(v6719)
  t256 = zext<?>(v6722)
  t257 = zext<?>(v6738)
  t258 = zext<?>(v6747)
  t259 = (v6739 << 0x16)
  t260 = (v6703 | v6755)
  t261 = (v6769 >> 0x2c)
  t262 = zext<?>(v6816)
  t263 = (v6825 & v6762)
  t264 = (v6817 << 0x2c)
  t265 = (v6827 | v6834)
  t266 = (v6841 - v6616)
  t267 = (v6848 - v6680)
  t268 = (v6875 - v6680)
  t269 = (v6680 + v6616)
  t270 = (v6885 + v6895)
  t271 = (v6877 - v6895)
  t272 = (v7012 ^ v7008)
  t273 = (v7014 * v7008)
  t274 = (v7025 >> 0x3c)
  t275 = (v7034 >> 0x20)
  t276 = (v7036 >> (zext<64>(extract<7:0>(v7027)) & 0x3f))
  t277 = (v7043 ^ v7021)
  t278 = (v7061 * v7008)
  t279 = (v7074 ^ v7072)
  t280 = (v7076 * v7072)
  t281 = (v7087 >> 0x3c)
  t282 = (v7096 >> 0x20)
  t283 = (v7098 >> (zext<64>(extract<7:0>(v7089)) & 0x3f))
  t284 = (v7105 ^ v7083)
  t285 = (v7112 * v7072)
  t286 = (v7119 ^ v7068)
  t287 = (v7130 ^ v7123)
  t288 = (v7139 * v7132)
  t289 = (v7145 - v6616)
  t290 = (v7158 * v6653)
  t291 = (v7177 + v6616)
  t292 = (v7141 - v7181)
  t293 = (v7202 + v7194)
  t294 = (v7212 | v4593)
  t295 = (v7221 | v6322)
  t296 = (v7225 | v5427)
  t297 = (v7232 | v7239)
  t298 = (v7241 | v5637)
  t299 = (v7284 - v7282)
  t300 = (v7294 + v7286)
  t301 = (v7296 * v7239)
  t302 = (v7282 + v7323)
  t303 = (v7338 + v7340)
  t304 = (v7355 - v7342)
  t305 = (v7315 + v7357)
  t306 = (v7373 - v7338)
  t307 = (v7375 - v7385)
  t308 = (v7397 + v7389)
  t309 = (v7204 * v7239)
  t310 = (v7413 * v6653)
  t311 = (v7419 + v7415)
  t312 = (v7421 * v7411)
  t313 = (v7446 | v7453)
  t314 = (v7509 | v7453)
  t315 = (v7399 * v7453)
  t316 = (v7415 - v7433)
  t317 = (v7546 + v7538)
  t318 = (v7538 - v7556)
  t319 = (v7579 + v7571)
  t320 = (v7581 * v7453)
  t321 = (v7453 | v7383)
  t322 = (v7611 + v7407)
  t323 = (v7407 + v7177)
  t324 = (v7753 - v7621)
  t325 = (v7763 - v7621)
  t326 = (v7749 - v7621)
  t327 = (v7773 - v6616)
  t328 = (v7604 * v7755)
  t329 = (v7765 - v7789)
  t330 = (v7781 - v7789)
  t331 = (v7789 + v7803)
  t332 = (v7807 - v7803)
  t333 = (v7825 + v7817)
  t334 = (v7835 + v7815)
  t335 = (v7845 - v7815)
  t336 = (v7902 - v7904)
  t337 = (v7462 * v7906)
  t338 = (v7914 + v7904)
  t339 = zext<?>(v7962)
  t340 = zext<?>(v7970)
  t341 = (v7980 * v7950)
  t342 = (v8122 * v8113)
  t343 = (v8124 + v8105)
  t344 = (v8113 * v5257)
  t345 = (v8173 + v8105)
  t346 = (v8209 - v8207)
  t347 = (v8211 - v8200)
  t348 = (v8229 + v8227)
  t349 = (v7960 * v8231)
  t350 = (v8252 - v8248)
  t351 = (v8268 + v8260)
  t352 = (v8231 - v8248)
  t353 = (v8282 - v8278)
  t354 = (v8302 + v8248)
  t355 = (v8310 + v8278)
  t356 = (v8326 + v8318)
  t357 = (v8355 + v7385)
  t358 = (v8357 + v8365)
  t359 = (v8377 - v8375)
  t360 = (v8387 + v8389)
  t361 = (v8391 + v7323)
  t362 = (v8399 + v7385)
  t363 = (v8407 + v8365)
  t364 = (v8425 + v8423)
  t365 = (v8458 * v5655)
  t366 = (v8460 + v8464)
  t367 = (v7571 - v8567)
  t368 = (v8577 + v8569)
  t369 = (v8569 - v8587)
  t370 = (v8599 + v8591)
  t371 = (v8621 + v8613)
  t372 = (v8466 + v7429)
  t373 = (v8635 + v7556)
  t374 = (v8643 + v8567)
  t375 = (v8651 + v8587)
  t376 = (v8683 + v8675)
  t377 = (v8685 + v6228)
  t378 = (v8917 * v8915)
  t379 = (v8923 >> 0x20)
  t380 = (v8932 >> 0x3c)
  t381 = (v8925 >> (zext<64>(extract<7:0>(v8934)) & 0x3f))
  t382 = (v8941 ^ v8919)
  t383 = (v8950 * v8915)
  t384 = (v8957 ^ v8757)
  t385 = (v8983 * v8961)
  t386 = (v8989 ^ v8985)
  t387 = (v8991 * v8913)
  t388 = (v9002 * v8961)
  t389 = (v9008 ^ v8757)
  t390 = (v9010 ^ v9004)
  t391 = (v8948 * v8961)
  t392 = (v9028 - v9024)
  t393 = extract<63:56>(v2048)
  t394 = extract<55:48>(v2048)
  t395 = extract<47:40>(v2048)
  t396 = extract<39:32>(v2048)
  t397 = extract<31:24>(v2048)
  t398 = extract<23:16>(v2048)
  t399 = extract<15:8>(v2048)
  t400 = extract<63:56>(v2050)
  t401 = extract<55:48>(v2050)
  t402 = extract<47:40>(v2050)
  t403 = extract<39:32>(v2050)
  t404 = extract<31:24>(v2050)
  t405 = extract<23:16>(v2050)
  t406 = extract<15:8>(v2050)
  t407 = extract<63:56>(v2054)
  t408 = extract<55:48>(v2054)
  t409 = extract<47:40>(v2054)
  t410 = extract<39:32>(v2054)
  t411 = extract<31:24>(v2054)
  t412 = extract<23:16>(v2054)
  t413 = extract<15:8>(v2054)
  t414 = extract<63:56>(v2058)
  t415 = extract<55:48>(v2058)
  t416 = extract<47:40>(v2058)
  t417 = extract<39:32>(v2058)
  t418 = extract<31:24>(v2058)
  t419 = extract<23:16>(v2058)
  t420 = extract<15:8>(v2058)
  t421 = extract<63:56>(v2056)
  t422 = extract<55:48>(v2056)
  t423 = extract<47:40>(v2056)
  t424 = extract<39:32>(v2056)
  t425 = extract<31:24>(v2056)
  t426 = extract<23:16>(v2056)
  t427 = extract<15:8>(v2056)
  t428 = extract<63:56>(v2051)
  t429 = extract<55:48>(v2051)
  t430 = extract<47:40>(v2051)
  t431 = extract<39:32>(v2051)
  t432 = extract<31:24>(v2051)
  t433 = extract<23:16>(v2051)
  t434 = extract<15:8>(v2051)
  t435 = extract<63:56>(v2053)
  t436 = extract<55:48>(v2053)
  t437 = extract<47:40>(v2053)
  t438 = extract<39:32>(v2053)
  t439 = extract<31:24>(v2053)
  t440 = extract<23:16>(v2053)
  t441 = extract<15:8>(v2053)
  t442 = extract<63:56>(v2055)
  t443 = extract<55:48>(v2055)
  t444 = extract<47:40>(v2055)
  t445 = extract<39:32>(v2055)
  t446 = extract<31:24>(v2055)
  t447 = extract<23:16>(v2055)
  t448 = extract<15:8>(v2055)
  t449 = extract<63:56>(v2057)
  t450 = extract<55:48>(v2057)
  t451 = extract<47:40>(v2057)
  t452 = extract<39:32>(v2057)
  t453 = extract<31:24>(v2057)
  t454 = extract<23:16>(v2057)
  t455 = extract<15:8>(v2057)
  t456 = extract<63:56>(v2403)
  t457 = extract<55:48>(v2403)
  t458 = extract<47:40>(v2403)
  t459 = extract<39:32>(v2403)
  t460 = extract<31:24>(v2403)
  t461 = extract<23:16>(v2403)
  t462 = extract<15:8>(v2403)
  t463 = extract<63:56>(v2059)
  t464 = extract<55:48>(v2059)
  t465 = extract<47:40>(v2059)
  t466 = extract<39:32>(v2059)
  t467 = extract<31:24>(v2059)
  t468 = extract<23:16>(v2059)
  t469 = extract<15:8>(v2059)
  t470 = extract<63:56>(v2049)
  t471 = extract<55:48>(v2049)
  t472 = extract<47:40>(v2049)
  t473 = extract<39:32>(v2049)
  t474 = extract<31:24>(v2049)
  t475 = extract<23:16>(v2049)
  t476 = extract<15:8>(v2049)
  t477 = extract<63:56>(v2844)
  t478 = extract<55:48>(v2844)
  t479 = extract<47:40>(v2844)
  t480 = extract<39:32>(v2844)
  t481 = extract<31:24>(v2844)
  t482 = extract<23:16>(v2844)
  t483 = extract<15:8>(v2844)
  t484 = extract<63:56>(v2940)
  t485 = extract<55:48>(v2940)
  t486 = extract<47:40>(v2940)
  t487 = extract<39:32>(v2940)
  t488 = extract<31:24>(v2940)
  t489 = extract<23:16>(v2940)
  t490 = extract<15:8>(v2940)
  t491 = (v3156 - v3163)
  t492 = (extract<31:0>(v3195) & extract<31:0>(v3103))
  t493 = extract<63:56>(v3198)
  t494 = extract<55:48>(v3198)
  t495 = extract<47:40>(v3198)
  t496 = extract<39:32>(v3198)
  t497 = extract<31:24>(v3197)
  t498 = extract<23:16>(v3197)
  t499 = extract<15:8>(v3197)
  t500 = extract<63:56>(v3823)
  t501 = extract<55:48>(v3823)
  t502 = extract<47:40>(v3823)
  t503 = extract<39:32>(v3823)
  t504 = extract<31:24>(v3823)
  t505 = extract<23:16>(v3823)
  t506 = extract<15:8>(v3823)
  t507 = extract<63:56>(v3848)
  t508 = extract<55:48>(v3848)
  t509 = extract<47:40>(v3848)
  t510 = extract<39:32>(v3848)
  t511 = extract<31:24>(v3848)
  t512 = extract<23:16>(v3848)
  t513 = extract<15:8>(v3848)
  t514 = extract<63:56>(v3933)
  t515 = extract<55:48>(v3933)
  t516 = extract<47:40>(v3933)
  t517 = extract<39:32>(v3933)
  t518 = extract<31:24>(v3933)
  t519 = extract<23:16>(v3933)
  t520 = extract<15:8>(v3933)
  t521 = (v4164 - v4171)
  t522 = (0x1 & ((v4102 == 1) ? 0x1 : 0x0))
  t523 = zext<?>(v4194)
  t524 = (extract<31:0>(v4192) & v4195)
  t525 = extract<63:56>(v4199)
  t526 = extract<55:48>(v4199)
  t527 = extract<47:40>(v4199)
  t528 = extract<39:32>(v4199)
  t529 = extract<31:24>(v4198)
  t530 = extract<23:16>(v4198)
  t531 = extract<15:8>(v4198)
  t532 = extract<63:56>(v4721)
  t533 = extract<55:48>(v4721)
  t534 = extract<47:40>(v4721)
  t535 = extract<39:32>(v4721)
  t536 = extract<31:24>(v4721)
  t537 = extract<23:16>(v4721)
  t538 = extract<15:8>(v4721)
  t539 = extract<63:56>(v4748)
  t540 = extract<55:48>(v4748)
  t541 = extract<47:40>(v4748)
  t542 = extract<39:32>(v4748)
  t543 = extract<31:24>(v4748)
  t544 = extract<23:16>(v4748)
  t545 = extract<15:8>(v4748)
  t546 = extract<63:56>(v5157)
  t547 = extract<55:48>(v5157)
  t548 = extract<47:40>(v5157)
  t549 = extract<39:32>(v5157)
  t550 = extract<31:24>(v5157)
  t551 = extract<23:16>(v5157)
  t552 = extract<15:8>(v5157)
  t553 = extract<63:56>(v5204)
  t554 = extract<55:48>(v5204)
  t555 = extract<47:40>(v5204)
  t556 = extract<39:32>(v5204)
  t557 = extract<31:24>(v5204)
  t558 = extract<23:16>(v5204)
  t559 = extract<15:8>(v5204)
  t560 = extract<63:56>(v5257)
  t561 = extract<55:48>(v5257)
  t562 = extract<47:40>(v5257)
  t563 = extract<39:32>(v5257)
  t564 = extract<31:24>(v5257)
  t565 = extract<23:16>(v5257)
  t566 = extract<15:8>(v5257)
  t567 = extract<63:56>(v5278)
  t568 = extract<55:48>(v5278)
  t569 = extract<47:40>(v5278)
  t570 = extract<39:32>(v5278)
  t571 = extract<31:24>(v5278)
  t572 = extract<23:16>(v5278)
  t573 = extract<15:8>(v5278)
  t574 = extract<63:56>(v5006)
  t575 = extract<55:48>(v5006)
  t576 = extract<47:40>(v5006)
  t577 = extract<39:32>(v5006)
  t578 = extract<31:24>(v5006)
  t579 = extract<23:16>(v5006)
  t580 = extract<15:8>(v5006)
  t581 = extract<63:56>(v5467)
  t582 = extract<55:48>(v5467)
  t583 = extract<47:40>(v5467)
  t584 = extract<39:32>(v5467)
  t585 = extract<31:24>(v5467)
  t586 = extract<23:16>(v5467)
  t587 = extract<15:8>(v5467)
  t588 = extract<63:56>(v5480)
  t589 = extract<55:48>(v5480)
  t590 = extract<47:40>(v5480)
  t591 = extract<39:32>(v5480)
  t592 = extract<31:24>(v5480)
  t593 = extract<23:16>(v5480)
  t594 = extract<15:8>(v5480)
  t595 = extract<63:56>(v5493)
  t596 = extract<55:48>(v5493)
  t597 = extract<47:40>(v5493)
  t598 = extract<39:32>(v5493)
  t599 = extract<31:24>(v5493)
  t600 = extract<23:16>(v5493)
  t601 = extract<15:8>(v5493)
  t602 = extract<63:56>(v5519)
  t603 = extract<55:48>(v5519)
  t604 = extract<47:40>(v5519)
  t605 = extract<39:32>(v5519)
  t606 = extract<31:24>(v5519)
  t607 = extract<23:16>(v5519)
  t608 = extract<15:8>(v5519)
  t609 = (v5613 - v5620)
  t610 = (extract<31:0>(v5652) & extract<31:0>(v5549))
  t611 = extract<63:56>(v5655)
  t612 = extract<55:48>(v5655)
  t613 = extract<47:40>(v5655)
  t614 = extract<39:32>(v5655)
  t615 = extract<31:24>(v5654)
  t616 = extract<23:16>(v5654)
  t617 = extract<15:8>(v5654)
  t618 = extract<63:56>(v5728)
  t619 = extract<55:48>(v5728)
  t620 = extract<47:40>(v5728)
  t621 = extract<39:32>(v5728)
  t622 = extract<31:24>(v5728)
  t623 = extract<23:16>(v5728)
  t624 = extract<15:8>(v5728)
  t625 = extract<63:56>(v5833)
  t626 = extract<55:48>(v5833)
  t627 = extract<47:40>(v5833)
  t628 = extract<39:32>(v5833)
  t629 = extract<31:24>(v5833)
  t630 = extract<23:16>(v5833)
  t631 = extract<15:8>(v5833)
  t632 = extract<31:0>(v5679)
  t633 = (v6213 >> 0x15)
  t634 = extract<63:56>(v6228)
  t635 = extract<55:48>(v6228)
  t636 = extract<47:40>(v6228)
  t637 = extract<39:32>(v6228)
  t638 = extract<31:24>(v6228)
  t639 = extract<23:16>(v6228)
  t640 = extract<15:8>(v6228)
  t641 = extract<63:56>(v6217)
  t642 = extract<55:48>(v6217)
  t643 = extract<47:40>(v6217)
  t644 = extract<39:32>(v6217)
  t645 = extract<31:24>(v6216)
  t646 = extract<23:16>(v6216)
  t647 = extract<15:8>(v6216)
  t648 = extract<63:56>(v6460)
  t649 = extract<55:48>(v6460)
  t650 = extract<47:40>(v6460)
  t651 = extract<39:32>(v6460)
  t652 = extract<31:24>(v6460)
  t653 = extract<23:16>(v6460)
  t654 = extract<15:8>(v6460)
  t655 = extract<31:0>((v6494 + v6492))
  t656 = (v6496 & 0x1ffffff)
  t657 = (v6499 - 0x424)
  t658 = (extract<31:0>(v6509) + extract<31:0>(v6531))
  t659 = (v6533 & 0x1ffffff)
  t660 = (extract<31:0>(v6581) & extract<31:0>(v6531))
  t661 = (v6583 + extract<31:0>(v6560))
  t662 = extract<63:56>(v6635)
  t663 = extract<55:48>(v6635)
  t664 = extract<47:40>(v6635)
  t665 = extract<39:32>(v6635)
  t666 = extract<31:24>(v6635)
  t667 = extract<23:16>(v6635)
  t668 = extract<15:8>(v6635)
  t669 = extract<63:56>(v6662)
  t670 = extract<55:48>(v6662)
  t671 = extract<47:40>(v6662)
  t672 = extract<39:32>(v6662)
  t673 = extract<31:24>(v6662)
  t674 = extract<23:16>(v6662)
  t675 = extract<15:8>(v6662)
  t676 = extract<31:0>(v6494)
  t677 = (v6688 & 0x3fffff)
  t678 = extract<31:0>((0x1c + v6494))
  t679 = (v6699 & 0x3fffff)
  t680 = extract<31:0>(v6712)
  t681 = (v6719 & 0x3fffff)
  t682 = (v6702 - v6691)
  t683 = (extract<31:0>(v6712) + zext<?>(v6732))
  t684 = (0x3fffff & v6738)
  t685 = (v6747 - v6722)
  t686 = extract<63:56>(v6788)
  t687 = extract<55:48>(v6788)
  t688 = extract<47:40>(v6788)
  t689 = extract<39:32>(v6788)
  t690 = extract<31:24>(v6788)
  t691 = extract<23:16>(v6788)
  t692 = extract<15:8>(v6788)
  t693 = extract<63:56>(v6801)
  t694 = extract<55:48>(v6801)
  t695 = extract<47:40>(v6801)
  t696 = extract<39:32>(v6801)
  t697 = extract<31:24>(v6801)
  t698 = extract<23:16>(v6801)
  t699 = extract<15:8>(v6801)
  t700 = (extract<31:0>(v6771) + zext<?>(v6780))
  t701 = extract<63:56>(v6848)
  t702 = extract<55:48>(v6848)
  t703 = extract<47:40>(v6848)
  t704 = extract<39:32>(v6848)
  t705 = extract<31:24>(v6848)
  t706 = extract<23:16>(v6848)
  t707 = extract<15:8>(v6848)
  t708 = extract<63:56>(v6919)
  t709 = extract<55:48>(v6919)
  t710 = extract<47:40>(v6919)
  t711 = extract<39:32>(v6919)
  t712 = extract<31:24>(v6919)
  t713 = extract<23:16>(v6919)
  t714 = extract<15:8>(v6919)
  t715 = extract<63:56>(v6616)
  t716 = extract<55:48>(v6616)
  t717 = extract<47:40>(v6616)
  t718 = extract<39:32>(v6616)
  t719 = extract<31:24>(v6616)
  t720 = extract<23:16>(v6616)
  t721 = extract<15:8>(v6616)
  t722 = extract<63:56>(v7158)
  t723 = extract<55:48>(v7158)
  t724 = extract<47:40>(v7158)
  t725 = extract<39:32>(v7158)
  t726 = extract<31:24>(v7158)
  t727 = extract<23:16>(v7158)
  t728 = extract<15:8>(v7158)
  t729 = extract<63:56>(v7181)
  t730 = extract<55:48>(v7181)
  t731 = extract<47:40>(v7181)
  t732 = extract<39:32>(v7181)
  t733 = extract<31:24>(v7181)
  t734 = extract<23:16>(v7181)
  t735 = extract<15:8>(v7181)
  t736 = extract<63:56>(v7323)
  t737 = extract<55:48>(v7323)
  t738 = extract<47:40>(v7323)
  t739 = extract<39:32>(v7323)
  t740 = extract<31:24>(v7323)
  t741 = extract<23:16>(v7323)
  t742 = extract<15:8>(v7323)
  t743 = extract<63:56>(v7342)
  t744 = extract<55:48>(v7342)
  t745 = extract<47:40>(v7342)
  t746 = extract<39:32>(v7342)
  t747 = extract<31:24>(v7342)
  t748 = extract<23:16>(v7342)
  t749 = extract<15:8>(v7342)
  t750 = extract<63:56>(v7429)
  t751 = extract<55:48>(v7429)
  t752 = extract<47:40>(v7429)
  t753 = extract<39:32>(v7429)
  t754 = extract<31:24>(v7429)
  t755 = extract<23:16>(v7429)
  t756 = extract<15:8>(v7429)
  t757 = extract<63:56>(v7523)
  t758 = extract<55:48>(v7523)
  t759 = extract<47:40>(v7523)
  t760 = extract<39:32>(v7523)
  t761 = extract<31:24>(v7523)
  t762 = extract<23:16>(v7523)
  t763 = extract<15:8>(v7523)
  t764 = extract<63:56>(v7556)
  t765 = extract<55:48>(v7556)
  t766 = extract<47:40>(v7556)
  t767 = extract<39:32>(v7556)
  t768 = extract<31:24>(v7556)
  t769 = extract<23:16>(v7556)
  t770 = extract<15:8>(v7556)
  t771 = extract<63:56>(v7589)
  t772 = extract<55:48>(v7589)
  t773 = extract<47:40>(v7589)
  t774 = extract<39:32>(v7589)
  t775 = extract<31:24>(v7589)
  t776 = extract<23:16>(v7589)
  t777 = extract<15:8>(v7589)
  t778 = extract<63:56>(v7881)
  t779 = extract<55:48>(v7881)
  t780 = extract<47:40>(v7881)
  t781 = extract<39:32>(v7881)
  t782 = extract<31:24>(v7881)
  t783 = extract<23:16>(v7881)
  t784 = extract<15:8>(v7881)
  t785 = extract<63:56>(v7918)
  t786 = extract<55:48>(v7918)
  t787 = extract<47:40>(v7918)
  t788 = extract<39:32>(v7918)
  t789 = extract<31:24>(v7918)
  t790 = extract<23:16>(v7918)
  t791 = extract<15:8>(v7918)
  t792 = (0x7e & extract<31:0>(v7960))
  t793 = (v7962 & 0x1)
  t794 = extract<63:56>(v7991)
  t795 = extract<55:48>(v7991)
  t796 = extract<47:40>(v7991)
  t797 = extract<39:32>(v7991)
  t798 = extract<31:24>(v7991)
  t799 = extract<23:16>(v7991)
  t800 = extract<15:8>(v7991)
  t801 = extract<63:56>(v8090)
  t802 = extract<55:48>(v8090)
  t803 = extract<47:40>(v8090)
  t804 = extract<39:32>(v8090)
  t805 = extract<31:24>(v8090)
  t806 = extract<23:16>(v8090)
  t807 = extract<15:8>(v8090)
  t808 = extract<63:56>(v8128)
  t809 = extract<55:48>(v8128)
  t810 = extract<47:40>(v8128)
  t811 = extract<39:32>(v8128)
  t812 = extract<31:24>(v8128)
  t813 = extract<23:16>(v8128)
  t814 = extract<15:8>(v8128)
  t815 = extract<63:56>(v8177)
  t816 = extract<55:48>(v8177)
  t817 = extract<47:40>(v8177)
  t818 = extract<39:32>(v8177)
  t819 = extract<31:24>(v8177)
  t820 = extract<23:16>(v8177)
  t821 = extract<15:8>(v8177)
  t822 = extract<63:56>(v8336)
  t823 = extract<55:48>(v8336)
  t824 = extract<47:40>(v8336)
  t825 = extract<39:32>(v8336)
  t826 = extract<31:24>(v8336)
  t827 = extract<23:16>(v8336)
  t828 = extract<15:8>(v8336)
  t829 = extract<63:56>(v8439)
  t830 = extract<55:48>(v8439)
  t831 = extract<47:40>(v8439)
  t832 = extract<39:32>(v8439)
  t833 = extract<31:24>(v8439)
  t834 = extract<23:16>(v8439)
  t835 = extract<15:8>(v8439)
  t836 = extract<63:56>(v8763)
  t837 = extract<55:48>(v8763)
  t838 = extract<47:40>(v8763)
  t839 = extract<39:32>(v8763)
  t840 = extract<31:24>(v8763)
  t841 = extract<23:16>(v8763)
  t842 = extract<15:8>(v8763)
  t843 = extract<63:56>(v8739)
  t844 = extract<55:48>(v8739)
  t845 = extract<47:40>(v8739)
  t846 = extract<39:32>(v8739)
  t847 = extract<31:24>(v8739)
  t848 = extract<23:16>(v8739)
  t849 = extract<15:8>(v8739)
  t850 = extract<63:56>(v8761)
  t851 = extract<55:48>(v8761)
  t852 = extract<47:40>(v8761)
  t853 = extract<39:32>(v8761)
  t854 = extract<31:24>(v8761)
  t855 = extract<23:16>(v8761)
  t856 = extract<15:8>(v8761)
  t857 = extract<63:56>(v8747)
  t858 = extract<55:48>(v8747)
  t859 = extract<47:40>(v8747)
  t860 = extract<39:32>(v8747)
  t861 = extract<31:24>(v8747)
  t862 = extract<23:16>(v8747)
  t863 = extract<15:8>(v8747)
  t864 = extract<63:56>(v8779)
  t865 = extract<55:48>(v8779)
  t866 = extract<47:40>(v8779)
  t867 = extract<39:32>(v8779)
  t868 = extract<31:24>(v8779)
  t869 = extract<23:16>(v8779)
  t870 = extract<15:8>(v8779)
  t871 = extract<63:56>(v8769)
  t872 = extract<55:48>(v8769)
  t873 = extract<47:40>(v8769)
  t874 = extract<39:32>(v8769)
  t875 = extract<31:24>(v8769)
  t876 = extract<23:16>(v8769)
  t877 = extract<15:8>(v8769)
  t878 = extract<63:56>(v8777)
  t879 = extract<55:48>(v8777)
  t880 = extract<47:40>(v8777)
  t881 = extract<39:32>(v8777)
  t882 = extract<31:24>(v8777)
  t883 = extract<23:16>(v8777)
  t884 = extract<15:8>(v8777)
  t885 = extract<7:0>(v9030)
  t886 = (0x2 * extract<7:0>(v9030))
  t887 = (0x3 * extract<7:0>(v9030))
  t888 = (0x4 * extract<7:0>(v9030))
  t889 = (0x5 * extract<7:0>(v9030))
  t890 = (0x6 * extract<7:0>(v9030))
  t891 = (0x7 * extract<7:0>(v9030))
  t892 = (0x8 * extract<7:0>(v9030))
  t893 = (0x9 * extract<7:0>(v9030))
  t894 = (0xa * extract<7:0>(v9030))
  t895 = (0xb * extract<7:0>(v9030))
  t896 = (0xc * extract<7:0>(v9030))
  t897 = (0xd * extract<7:0>(v9030))
  t898 = (0xe * extract<7:0>(v9030))
  t899 = (0xf * extract<7:0>(v9030))
  t900 = (0x10 * extract<7:0>(v9030))
  t901 = (0x11 * extract<7:0>(v9030))
  t902 = (0x12 * extract<7:0>(v9030))
  t903 = (0x13 * extract<7:0>(v9030))
  t904 = (0x14 * extract<7:0>(v9030))
  t905 = (0x15 * extract<7:0>(v9030))
  t906 = (0x16 * extract<7:0>(v9030))
  t907 = (0x17 * extract<7:0>(v9030))
  t908 = (0x18 * extract<7:0>(v9030))
  t909 = (0x19 * extract<7:0>(v9030))
  t910 = (0x1a * extract<7:0>(v9030))
  t911 = (0x1b * extract<7:0>(v9030))
  t912 = (0x1c * extract<7:0>(v9030))
  t913 = (0x1d * extract<7:0>(v9030))
  t914 = (0x1e * extract<7:0>(v9030))
  t915 = (0x1f * extract<7:0>(v9030))
  t916 = (0x20 * extract<7:0>(v9030))
  t917 = (0x21 * extract<7:0>(v9030))
  t918 = (0x22 * extract<7:0>(v9030))
  t919 = (0x23 * extract<7:0>(v9030))
  t920 = (0x24 * extract<7:0>(v9030))
  t921 = (0x25 * extract<7:0>(v9030))
  t922 = (0x26 * extract<7:0>(v9030))
  t923 = (0x27 * extract<7:0>(v9030))
  t924 = (0x28 * extract<7:0>(v9030))
  t925 = (0x29 * extract<7:0>(v9030))
  t926 = (0x2a * extract<7:0>(v9030))
  t927 = (0x2b * extract<7:0>(v9030))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141303d08: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417c9770: mov rbp, rsp
    rbp = v2770;

    // 0x1417c977a: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1417c9782: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1417c978a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1417c97ad: mov r13, rdx
    r13 = v2820;

    // 0x1417c97c7: mov rsi, rcx
    rsi = v2792;

    // 0x1417c97ca: mov r9, rcx
    r9 = v2792;

    // 0x1417c97cd: xor rsi, rdx
    rsi = t1;

    // 0x1417c97d0: imul rsi, rdx
    rsi = t2;

    // 0x1417c97d4: mov rcx, rsi
    rcx = v2853;

    // 0x1417c97d7: shr rcx, 0x3c
    rcx = t3;

    // 0x1417c97db: mov rax, rsi
    rax = v2853;

    // 0x1417c97de: shr rax, 0x20
    rax = t4;

    // 0x1417c97e2: shr rax, cl
    rax = t5;

    // 0x1417c97e5: xor rax, rsi
    rax = t6;

    // 0x1417c97f2: mov rdi, r9
    rdi = v2844;

    // 0x1417c97f5: xor rdi, rsi
    rdi = t7;

    // 0x1417c97f8: imul rdi, rsi
    rdi = t8;

    // 0x1417c97fc: mov rcx, rdi
    rcx = v2900;

    // 0x1417c97ff: shr rcx, 0x3c
    rcx = t9;

    // 0x1417c9803: mov r11, rdi
    r11 = v2900;

    // 0x1417c9806: shr r11, 0x20
    r11 = t10;

    // 0x1417c980a: shr r11, cl
    r11 = t11;

    // 0x1417c980d: imul rax, rdx
    rax = t12;

    // 0x1417c9811: xor r11, rdi
    r11 = t13;

    // 0x1417c9814: imul r11, rsi
    r11 = t14;

    // 0x1417c9818: xor rax, r11
    rax = t15;

    // 0x1417c9827: xor rsi, rax
    rsi = t16;

    // 0x1417c982a: setne cl
    rcx = t17;

    // 0x1417c983b: mov rdx, r9
    rdx = v2844;

    // 0x1417c9845: xor rdx, rax
    rdx = t18;

    // 0x1417c9848: imul rdx, rax
    rdx = t19;

    // 0x1417c984c: mov rcx, rdx
    rcx = v3002;

    // 0x1417c984f: shr rcx, 0x3c
    rcx = t20;

    // 0x1417c9853: mov rdi, rdx
    rdi = v3002;

    // 0x1417c9856: shr rdi, 0x20
    rdi = t21;

    // 0x1417c985a: shr rdi, cl
    rdi = t22;

    // 0x1417c985d: xor rdi, rdx
    rdi = t23;

    // 0x1417c9860: imul rdi, rax
    rdi = t24;

    // 0x1417c9864: xor rdi, r11
    rdi = t25;

    // 0x1417c9877: xor rax, rdi
    rax = t26;

    // 0x1417c987a: setne cl
    rcx = t27;

    // 0x1417c9883: or rax, rsi
    rax = t28;

    // 0x1417c9886: sete dl
    rdx = t29;

    // 0x1417c9893: mov rsi, r9
    rsi = v2844;

    // 0x1417c9896: xor rsi, rax
    rsi = t30;

    // 0x1417c9899: imul rsi, rax
    rsi = t31;

    // 0x1417c989d: mov rcx, rsi
    rcx = v3116;

    // 0x1417c98a0: shr rcx, 0x3c
    rcx = t32;

    // 0x1417c98a4: mov rdi, rsi
    rdi = v3116;

    // 0x1417c98a7: shr rdi, 0x20
    rdi = t33;

    // 0x1417c98ab: shr rdi, cl
    rdi = t34;

    // 0x1417c98ae: xor rdi, rsi
    rdi = t35;

    // 0x1417c98b1: imul rdi, rax
    rdi = t36;

    // 0x1417c98b5: xor rdi, r11
    rdi = t37;

    // 0x1417c98c7: setne cl
    rcx = t38;

    // 0x1417c98d3: sete al
    rax = t39;

    // 0x1417c98d6: and eax, edx
    rax = t40;

    // 0x1417c98e4: imul r9, rax
    r9 = t41;

    // 0x1417c9930: sub r8, r9
    r8 = t42;

    // 0x1417c9933: imul r8, rcx
    r8 = v3344;

    // 0x1417c996d: mov rax, r13
    rax = v2828;

    // 0x1417c9982: mov rbx, r12
    rbx = v2673;

    // 0x1417c998c: mov r12, rcx
    r12 = v3419;

    // 0x1417c998f: mov rdx, rcx
    rdx = v3419;

    // 0x1417c9999: mov rcx, r12
    rcx = v3447;

    // 0x1417c99a0: mov r11, r12
    r11 = v3447;

    // 0x1417c99c8: mov r12, rdx
    r12 = v3438;

    // 0x1417c99cb: mov r14, rdx
    r14 = v3438;

    // 0x1417c99d5: mov rcx, r14
    rcx = v3510;

    // 0x1417c99dc: mov rdx, r14
    rdx = v3510;

    // 0x1417c99e3: shr rdx, cl
    rdx = v3525;

    // 0x1417c9a07: mov r14, r12
    r14 = v3499;

    // 0x1417c9a0a: mov r13, r12
    r13 = v3499;

    // 0x1417c9a18: mov rcx, r14
    rcx = v3590;

    // 0x1417c9a1f: mov r12, r14
    r12 = v3590;

    // 0x1417c9a5b: mov r14, r13
    r14 = v3570;

    // 0x1417c9a65: mov rcx, r14
    rcx = v3684;

    // 0x1417c9a6c: mov r13, r14
    r13 = v3684;

    // 0x1417c9a97: add r9, qword ptr [rbp - 0x50]
    r9 = t43;

    // 0x1417c9a9f: sub rsi, r9
    rsi = t44;

    // 0x1417c9aa2: add rsi, rdi
    rsi = v3769;

    // 0x1417c9aa5: sub rsi, r8
    rsi = t45;

    // 0x1417c9ab2: add rax, rsi
    rax = t46;

    // 0x1417c9ab5: add r9, r10
    r9 = t47;

    // 0x1417c9ab8: add r9, r8
    r9 = t48;

    // 0x1417c9abb: imul rax, r15
    rax = v3795;

    // 0x1417c9abf: add r9, rax
    r9 = t49;

    // 0x1417c9ac6: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2057;

    // 0x1417c9ad7: mov rax, rcx
    rax = v3842;

    // 0x1417c9ada: mov rdx, rcx
    rdx = v3842;

    // 0x1417c9add: xor rax, r8
    rax = t50;

    // 0x1417c9ae0: imul rax, r8
    rax = t51;

    // 0x1417c9ae4: mov rcx, rax
    rcx = v3857;

    // 0x1417c9ae7: shr rcx, 0x3c
    rcx = t52;

    // 0x1417c9aeb: mov rsi, rax
    rsi = v3857;

    // 0x1417c9aee: shr rsi, 0x20
    rsi = t53;

    // 0x1417c9af2: shr rsi, cl
    rsi = t54;

    // 0x1417c9aff: mov r14, rdx
    r14 = v3848;

    // 0x1417c9b02: xor r14, r11
    r14 = t55;

    // 0x1417c9b05: imul r14, r11
    r14 = t56;

    // 0x1417c9b09: mov rcx, r14
    rcx = v3897;

    // 0x1417c9b0c: shr rcx, 0x3c
    rcx = t57;

    // 0x1417c9b10: mov r15, r14
    r15 = v3897;

    // 0x1417c9b13: shr r15, 0x20
    r15 = t58;

    // 0x1417c9b17: shr r15, cl
    r15 = t59;

    // 0x1417c9b1a: xor rsi, rax
    rsi = t60;

    // 0x1417c9b1d: imul rsi, r8
    rsi = t61;

    // 0x1417c9b21: xor r15, r14
    r15 = t62;

    // 0x1417c9b24: imul r15, r11
    r15 = t63;

    // 0x1417c9b28: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2796;

    // 0x1417c9b2e: mov r9, qword ptr [rbp - 0x18]
    r9 = v3291;

    // 0x1417c9b3c: xor r15, rsi
    r15 = t64;

    // 0x1417c9b4b: xor r11, r15
    r11 = t65;

    // 0x1417c9b4e: setne dil
    rdi = t66;

    // 0x1417c9b5c: mov r13, rdx
    r13 = v3848;

    // 0x1417c9b66: mov r8, rdx
    r8 = v3848;

    // 0x1417c9b69: xor r8, rax
    r8 = t67;

    // 0x1417c9b6c: imul r8, rax
    r8 = t68;

    // 0x1417c9b70: mov rcx, r8
    rcx = v4021;

    // 0x1417c9b73: shr rcx, 0x3c
    rcx = t69;

    // 0x1417c9b77: mov r15, r8
    r15 = v4021;

    // 0x1417c9b7a: shr r15, 0x20
    r15 = t70;

    // 0x1417c9b7e: shr r15, cl
    r15 = t71;

    // 0x1417c9b81: xor r15, r8
    r15 = t72;

    // 0x1417c9b84: imul r15, rax
    r15 = t73;

    // 0x1417c9b88: xor r15, rsi
    r15 = t74;

    // 0x1417c9b9f: xor rax, r15
    rax = t75;

    // 0x1417c9ba2: setne r8b
    r8 = t76;

    // 0x1417c9ba6: or rax, r11
    rax = t77;

    // 0x1417c9ba9: sete al
    rax = t78;

    // 0x1417c9bb6: xor r13, r11
    r13 = t79;

    // 0x1417c9bb9: imul r13, r11
    r13 = t80;

    // 0x1417c9bbd: mov rcx, r13
    rcx = v4115;

    // 0x1417c9bc0: shr rcx, 0x3c
    rcx = t81;

    // 0x1417c9bc4: mov r15, r13
    r15 = v4115;

    // 0x1417c9bc7: shr r15, 0x20
    r15 = t82;

    // 0x1417c9bcb: shr r15, cl
    r15 = t83;

    // 0x1417c9bce: xor r15, r13
    r15 = t84;

    // 0x1417c9bd1: imul r15, r11
    r15 = t85;

    // 0x1417c9bd8: and cl, al
    rcx = t86;

    // 0x1417c9bda: xor r15, rsi
    r15 = t87;

    // 0x1417c9bed: setne r13b
    r13 = t88;

    // 0x1417c9bf7: sete r14b
    r14 = t89;

    // 0x1417c9bfb: movzx eax, cl
    rax = t90;

    // 0x1417c9bfe: and r14d, eax
    r14 = t91;

    // 0x1417c9c12: mov r10, qword ptr [rbp - 0x58]
    r10 = v3499;

    // 0x1417c9c16: mov r15, r10
    r15 = v4219;

    // 0x1417c9c20: mov rcx, r15
    rcx = v4230;

    // 0x1417c9c27: mov r11, r15
    r11 = v4230;

    // 0x1417c9c3e: mov r15, r10
    r15 = v4219;

    // 0x1417c9c41: mov rsi, r10
    rsi = v4219;

    // 0x1417c9c4b: mov rcx, r15
    rcx = v4279;

    // 0x1417c9c52: mov r10, r15
    r10 = v4279;

    // 0x1417c9c74: mov rdx, rsi
    rdx = v4270;

    // 0x1417c9c7e: mov rcx, rdx
    rcx = v4341;

    // 0x1417c9c85: mov r15, rdx
    r15 = v4341;

    // 0x1417c9cc0: mov rdx, rsi
    rdx = v4270;

    // 0x1417c9cca: mov rcx, rdx
    rcx = v4424;

    // 0x1417c9cd1: mov r15, rdx
    r15 = v4424;

    // 0x1417c9cf2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3387;

    // 0x1417c9cfa: mov r9, rbx
    r9 = v3948;

    // 0x1417c9d02: mov r15, rdx
    r15 = v4495;

    // 0x1417c9d11: mov rax, qword ptr [rbp - 0x48]
    rax = v3180;

    // 0x1417c9d15: or rax, qword ptr [rbp - 0x28]
    rax = t92;

    // 0x1417c9d19: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3076;

    // 0x1417c9d1d: or rbx, rax
    rbx = t93;

    // 0x1417c9d26: mov r11, rdx
    r11 = v4549;

    // 0x1417c9d29: or r11, r15
    r11 = v4502;

    // 0x1417c9d2f: mov rcx, rax
    rcx = v4576;

    // 0x1417c9d32: mov rdx, rax
    rdx = v4576;

    // 0x1417c9d47: mov rax, rbx
    rax = v4542;

    // 0x1417c9d4a: or rax, rcx
    rax = t94;

    // 0x1417c9d4d: or rax, r14
    rax = t95;

    // 0x1417c9d50: or rax, r11
    rax = v4620;

    // 0x1417c9d53: mov rcx, rax
    rcx = v4627;

    // 0x1417c9d67: imul rax, rcx
    rax = t96;

    // 0x1417c9d75: add rcx, rax
    rcx = t97;

    // 0x1417c9d78: mov r15, rcx
    r15 = v4655;

    // 0x1417c9d7b: or r8, qword ptr [rbp - 0x70]
    r8 = v4095;

    // 0x1417c9d7f: or r8, r13
    r8 = t98;

    // 0x1417c9d82: or r8, rdi
    r8 = t99;

    // 0x1417c9d85: mov rax, r11
    rax = v4569;

    // 0x1417c9d88: or rax, rdx
    rax = v4580;

    // 0x1417c9d92: or r8, rax
    r8 = t100;

    // 0x1417c9d9f: imul rax, r8
    rax = t101;

    // 0x1417c9dad: add rcx, rax
    rcx = t102;

    // 0x1417c9dbe: imul rax, r8
    rax = t103;

    // 0x1417c9dcc: add rcx, rax
    rcx = t104;

    // 0x1417c9de0: mov rdi, r9
    rdi = v4491;

    // 0x1417c9df3: mov r8, qword ptr [rbp - 0x38]
    r8 = v2828;

    // 0x1417c9dff: imul r13, qword ptr [rbp - 0x30]
    r13 = t105;

    // 0x1417c9e04: sub rax, r13
    rax = t106;

    // 0x1417c9e07: imul rax, qword ptr [rbp - 0x18]
    rax = v4804;

    // 0x1417c9e1c: mov r9, r8
    r9 = v4825;

    // 0x1417c9e30: add r13, rcx
    r13 = t107;

    // 0x1417c9e33: sub rdx, r13
    rdx = t108;

    // 0x1417c9e36: add rdx, r8
    rdx = v4857;

    // 0x1417c9e39: sub rdx, rax
    rdx = t109;

    // 0x1417c9e46: add rcx, rdx
    rcx = t110;

    // 0x1417c9e49: add r13, qword ptr [rbp - 0x118]
    r13 = t111;

    // 0x1417c9e50: add r13, rax
    r13 = t112;

    // 0x1417c9e53: imul rcx, rsi
    rcx = v4883;

    // 0x1417c9e57: add r13, rcx
    r13 = t113;

    // 0x1417c9e84: imul rdx, rsi
    rdx = v4947;

    // 0x1417c9e88: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2673;

    // 0x1417c9e8f: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x1417c9eb0: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2054;

    // 0x1417c9ebe: mov rdx, rcx
    rdx = v5000;

    // 0x1417c9ec1: mov rbx, rcx
    rbx = v5000;

    // 0x1417c9ec4: xor rdx, rax
    rdx = t114;

    // 0x1417c9ec7: imul rdx, rax
    rdx = t115;

    // 0x1417c9ecb: mov rcx, rdx
    rcx = v5015;

    // 0x1417c9ece: shr rcx, 0x3c
    rcx = t116;

    // 0x1417c9ed2: mov r14, rdx
    r14 = v5015;

    // 0x1417c9ed5: shr r14, 0x20
    r14 = t117;

    // 0x1417c9ed9: shr r14, cl
    r14 = t118;

    // 0x1417c9ee6: mov r11, rbx
    r11 = v5006;

    // 0x1417c9ee9: xor r11, r9
    r11 = t119;

    // 0x1417c9eec: imul r11, r9
    r11 = t120;

    // 0x1417c9ef0: mov rcx, r11
    rcx = v5055;

    // 0x1417c9ef3: shr rcx, 0x3c
    rcx = t121;

    // 0x1417c9ef7: mov r12, r11
    r12 = v5055;

    // 0x1417c9efa: shr r12, 0x20
    r12 = t122;

    // 0x1417c9efe: shr r12, cl
    r12 = t123;

    // 0x1417c9f01: xor r14, rdx
    r14 = t124;

    // 0x1417c9f04: imul r14, rax
    r14 = t125;

    // 0x1417c9f08: xor r12, r11
    r12 = t126;

    // 0x1417c9f0b: imul r12, r9
    r12 = t127;

    // 0x1417c9f19: mov rdx, rbx
    rdx = v5006;

    // 0x1417c9f1c: xor rdx, rax
    rdx = t128;

    // 0x1417c9f1f: imul rdx, rax
    rdx = t129;

    // 0x1417c9f23: mov rcx, rdx
    rcx = v5117;

    // 0x1417c9f26: shr rcx, 0x3c
    rcx = t130;

    // 0x1417c9f2a: mov r9, rdx
    r9 = v5117;

    // 0x1417c9f2d: shr r9, 0x20
    r9 = t131;

    // 0x1417c9f31: shr r9, cl
    r9 = t132;

    // 0x1417c9f34: xor r9, rdx
    r9 = t133;

    // 0x1417c9f37: imul r9, rax
    r9 = t134;

    // 0x1417c9f3b: imul r15, qword ptr [rsi + 0xf8]
    r15 = t135;

    // 0x1417c9f6b: mov rax, qword ptr [rsi + 0x100]
    rax = v2055;

    // 0x1417c9f72: add rax, rcx
    rax = t136;

    // 0x1417c9f7c: mov rax, qword ptr [rbp - 0x48]
    rax = v4721;

    // 0x1417c9f8c: mov rax, qword ptr [rbp - 0xe8]
    rax = v4748;

    // 0x1417c9fa2: add rcx, qword ptr [rsi + 0x150]
    rcx = t137;

    // 0x1417c9fb0: mov rax, r12
    rax = v5102;

    // 0x1417c9fb3: xor rax, r14
    rax = t138;

    // 0x1417c9fc7: add r12, rax
    r12 = t139;

    // 0x1417c9fca: xor r9, r14
    r9 = t140;

    // 0x1417c9fd9: xor rax, r9
    rax = t141;

    // 0x1417c9fdc: setne cl
    rcx = t142;

    // 0x1417c9fed: mov r9, rbx
    r9 = v5006;

    // 0x1417c9ff4: xor r9, rdx
    r9 = t143;

    // 0x1417c9ff7: imul r9, rdx
    r9 = t144;

    // 0x1417c9ffb: mov rcx, r9
    rcx = v5364;

    // 0x1417c9ffe: shr rcx, 0x3c
    rcx = t145;

    // 0x1417ca002: mov r11, r9
    r11 = v5364;

    // 0x1417ca005: shr r11, 0x20
    r11 = t146;

    // 0x1417ca009: shr r11, cl
    r11 = t147;

    // 0x1417ca00c: xor r11, r9
    r11 = t148;

    // 0x1417ca00f: imul r11, rdx
    r11 = t149;

    // 0x1417ca013: xor r11, r14
    r11 = t150;

    // 0x1417ca022: xor rcx, r11
    rcx = t151;

    // 0x1417ca025: setne dl
    rdx = t152;

    // 0x1417ca032: or rcx, rax
    rcx = t153;

    // 0x1417ca035: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x1417ca03c: mov rcx, qword ptr [rsi + 8]
    rcx = v2048;

    // 0x1417ca044: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2050;

    // 0x1417ca04c: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x1417ca05a: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2406;

    // 0x1417ca068: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x1417ca080: mov rax, qword ptr [rbp - 0x60]
    rax = v3823;

    // 0x1417ca08f: sete r9b
    r9 = t154;

    // 0x1417ca09d: xor rbx, r11
    rbx = t155;

    // 0x1417ca0a0: imul rbx, r11
    rbx = t156;

    // 0x1417ca0a4: mov rcx, rbx
    rcx = v5560;

    // 0x1417ca0a7: shr rcx, 0x3c
    rcx = t157;

    // 0x1417ca0ab: mov r15, rbx
    r15 = v5560;

    // 0x1417ca0ae: shr r15, 0x20
    r15 = t158;

    // 0x1417ca0b2: shr r15, cl
    r15 = t159;

    // 0x1417ca0c3: xor r15, rbx
    r15 = t160;

    // 0x1417ca0c6: imul r15, r11
    r15 = t161;

    // 0x1417ca0ca: xor r15, r14
    r15 = t162;

    // 0x1417ca0dc: setne al
    rax = t163;

    // 0x1417ca0eb: sete al
    rax = t164;

    // 0x1417ca0ee: and eax, r9d
    rax = t165;

    // 0x1417ca0ff: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2844;

    // 0x1417ca106: mov r9, rcx
    r9 = v5675;

    // 0x1417ca109: mov r13, rcx
    r13 = v5675;

    // 0x1417ca10c: xor r9, r8
    r9 = t166;

    // 0x1417ca10f: imul r9, r8
    r9 = t167;

    // 0x1417ca113: mov rcx, r9
    rcx = v5688;

    // 0x1417ca116: shr rcx, 0x3c
    rcx = t168;

    // 0x1417ca11a: mov rdx, r9
    rdx = v5688;

    // 0x1417ca11d: shr rdx, 0x20
    rdx = t169;

    // 0x1417ca121: shr rdx, cl
    rdx = t170;

    // 0x1417ca124: xor rdx, r9
    rdx = t171;

    // 0x1417ca127: imul rdx, r8
    rdx = t172;

    // 0x1417ca12b: xor rdx, qword ptr [rbp - 0x68]
    rdx = t173;

    // 0x1417ca136: imul r12, rax
    r12 = t174;

    // 0x1417ca13a: mov rcx, rdx
    rcx = v5728;

    // 0x1417ca13d: sub rcx, r12
    rcx = t175;

    // 0x1417ca14a: add r8, rcx
    r8 = t176;

    // 0x1417ca14d: imul r8, qword ptr [rbp - 0x30]
    r8 = t177;

    // 0x1417ca152: add r8, r12
    r8 = t178;

    // 0x1417ca15f: mov rax, qword ptr [rbp - 0xb0]
    rax = v3848;

    // 0x1417ca166: xor rax, r9
    rax = t179;

    // 0x1417ca169: imul rax, r9
    rax = t180;

    // 0x1417ca16d: mov rcx, rax
    rcx = v5793;

    // 0x1417ca170: shr rcx, 0x3c
    rcx = t181;

    // 0x1417ca174: mov rdx, rax
    rdx = v5793;

    // 0x1417ca177: shr rdx, 0x20
    rdx = t182;

    // 0x1417ca17b: shr rdx, cl
    rdx = t183;

    // 0x1417ca17e: xor rdx, rax
    rdx = t184;

    // 0x1417ca181: imul rdx, r9
    rdx = t185;

    // 0x1417ca185: xor rdx, qword ptr [rbp - 0x90]
    rdx = t186;

    // 0x1417ca19d: sub r9, r8
    r9 = t187;

    // 0x1417ca1a0: imul r9, qword ptr [rbp - 0xd8]
    r9 = v5853;

    // 0x1417ca1a8: mov rcx, rdx
    rcx = v5833;

    // 0x1417ca1ab: sub rcx, r8
    rcx = t188;

    // 0x1417ca1ae: sub rcx, r9
    rcx = t189;

    // 0x1417ca1bb: add r11, rcx
    r11 = t190;

    // 0x1417ca1be: imul r11, qword ptr [rbp - 0xd0]
    r11 = t191;

    // 0x1417ca1c6: lea rsi, [r9 + r11]
    rsi = t192;

    // 0x1417ca1d4: sub rdi, rsi
    rdi = t193;

    // 0x1417ca1d7: sub rdi, r8
    rdi = t194;

    // 0x1417ca1e4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3499;

    // 0x1417ca1e8: mov r15, rdx
    r15 = v5919;

    // 0x1417ca1f2: mov rcx, r15
    rcx = v5930;

    // 0x1417ca1f9: mov rax, r15
    rax = v5930;

    // 0x1417ca218: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4576;

    // 0x1417ca21c: imul rdi, rbx
    rdi = v5909;

    // 0x1417ca220: mov rcx, rax
    rcx = v5970;

    // 0x1417ca223: sub rcx, r8
    rcx = t195;

    // 0x1417ca226: sub rcx, r9
    rcx = t196;

    // 0x1417ca229: sub rcx, r11
    rcx = t197;

    // 0x1417ca22c: sub rcx, rdi
    rcx = t198;

    // 0x1417ca239: add r14, rcx
    r14 = t199;

    // 0x1417ca246: mov rax, rdx
    rax = v5919;

    // 0x1417ca250: mov rcx, rax
    rcx = v6049;

    // 0x1417ca257: mov r12, rax
    r12 = v6049;

    // 0x1417ca26b: sub r12, r8
    r12 = t200;

    // 0x1417ca26e: sub r12, r9
    r12 = t201;

    // 0x1417ca271: sub r12, r11
    r12 = t202;

    // 0x1417ca279: sub r12, rdi
    r12 = t203;

    // 0x1417ca27c: sub r12, r14
    r12 = v6124;

    // 0x1417ca289: add r9, r12
    r9 = t204;

    // 0x1417ca28c: add r8, qword ptr [rbp - 0x18]
    r8 = t205;

    // 0x1417ca290: add r8, rsi
    r8 = t206;

    // 0x1417ca293: add r8, rdi
    r8 = t207;

    // 0x1417ca296: add r8, r14
    r8 = v6166;

    // 0x1417ca2a3: add rax, r8
    rax = t208;

    // 0x1417ca2a6: mov rsi, rax
    rsi = v6184;

    // 0x1417ca2a9: mov rax, qword ptr [rbp - 0x78]
    rax = v2796;

    // 0x1417ca2b5: mov edx, r13d
    rdx = t209;

    // 0x1417ca2b8: shr edx, cl
    rdx = t210;

    // 0x1417ca2bf: add rsi, r9
    rsi = v6192;

    // 0x1417ca2d0: mov r13, qword ptr [rbp - 0x10]
    r13 = v5467;

    // 0x1417ca2d4: imul r8, r13
    r8 = t211;

    // 0x1417ca2df: sub r8, rdx
    r8 = t212;

    // 0x1417ca2e2: mov r12, qword ptr [rbp - 0x60]
    r12 = v5655;

    // 0x1417ca2e6: imul r8, r12
    r8 = t213;

    // 0x1417ca2ea: add r8, rdx
    r8 = t214;

    // 0x1417ca2ed: sub r13, r8
    r13 = t215;

    // 0x1417ca2f0: mov r9, r13
    r9 = v6288;

    // 0x1417ca2f3: mov r14, qword ptr [rbp - 0x30]
    r14 = v3198;

    // 0x1417ca2f7: imul r9, r14
    r9 = t216;

    // 0x1417ca2fb: mov r10, qword ptr [rbp - 0x108]
    r10 = v5519;

    // 0x1417ca302: sub r10, r8
    r10 = t217;

    // 0x1417ca305: sub r10, r9
    r10 = t218;

    // 0x1417ca308: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3954;

    // 0x1417ca30f: imul r10, r15
    r10 = v6314;

    // 0x1417ca313: lea rdi, [r9 + r10]
    rdi = t219;

    // 0x1417ca317: sub r13, rdi
    r13 = t220;

    // 0x1417ca31c: mov rdx, rax
    rdx = v6194;

    // 0x1417ca325: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3499;

    // 0x1417ca32b: add rdi, r8
    rdi = t221;

    // 0x1417ca32e: mov rax, rsi
    rax = v6359;

    // 0x1417ca331: sub rax, r8
    rax = t222;

    // 0x1417ca334: sub rax, r9
    rax = t223;

    // 0x1417ca337: sub rax, r10
    rax = t224;

    // 0x1417ca33a: mov rcx, r13
    rcx = v6330;

    // 0x1417ca33d: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4199;

    // 0x1417ca344: imul rcx, r10
    rcx = t225;

    // 0x1417ca348: add rdi, rcx
    rdi = t226;

    // 0x1417ca34b: sub rax, rcx
    rax = t227;

    // 0x1417ca34e: sub r13, rcx
    r13 = t228;

    // 0x1417ca351: imul rax, rbx
    rax = v6416;

    // 0x1417ca355: add rdi, rax
    rdi = t229;

    // 0x1417ca358: mov rcx, r13
    rcx = v6424;

    // 0x1417ca35b: sub rcx, rax
    rcx = t230;

    // 0x1417ca35e: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4569;

    // 0x1417ca369: add rcx, rdi
    rcx = v6436;

    // 0x1417ca37c: mov r11, qword ptr [rbp - 0x38]
    r11 = v5006;

    // 0x1417ca380: lea ecx, [r11 + rax]
    rcx = t231;

    // 0x1417ca384: and ecx, 0x1ffffff
    rcx = t232;

    // 0x1417ca38a: mov rdi, r11
    rdi = v6494;

    // 0x1417ca38d: shr rdi, 0x19
    rdi = t233;

    // 0x1417ca396: setb r8b
    r8 = t234;

    // 0x1417ca39a: add edi, r8d
    rdi = t235;

    // 0x1417ca39d: mov rax, rdi
    rax = v6534;

    // 0x1417ca3a0: shl rax, 0x19
    rax = t236;

    // 0x1417ca3a4: or rcx, rax
    rcx = t237;

    // 0x1417ca3a7: mov rax, r11
    rax = v6494;

    // 0x1417ca3aa: shr rax, 0x32
    rax = t238;

    // 0x1417ca3b7: sete r9b
    r9 = t239;

    // 0x1417ca3bb: and r9d, r8d
    r9 = t240;

    // 0x1417ca3be: add r9d, eax
    r9 = t241;

    // 0x1417ca3cb: and r13, rcx
    r13 = t242;

    // 0x1417ca3ce: shl r9, 0x32
    r9 = t243;

    // 0x1417ca3d2: or r13, r9
    r13 = t244;

    // 0x1417ca3d5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5480;

    // 0x1417ca3d9: sub rdx, r13
    rdx = t245;

    // 0x1417ca3dc: mov rcx, r14
    rcx = v6298;

    // 0x1417ca3df: or rcx, r12
    rcx = t246;

    // 0x1417ca3e6: mov r14, r12
    r14 = v6274;

    // 0x1417ca3e9: or rcx, r15
    rcx = t247;

    // 0x1417ca3ec: or rcx, r10
    rcx = t248;

    // 0x1417ca3f6: imul rcx, rdx
    rcx = t249;

    // 0x1417ca3fa: mov r12, rdx
    r12 = v6625;

    // 0x1417ca402: mov r8d, r11d
    r8 = t250;

    // 0x1417ca405: and r8d, eax
    r8 = t251;

    // 0x1417ca408: lea edi, [r11 + 0x1c]
    rdi = t252;

    // 0x1417ca40c: and edi, eax
    rdi = t253;

    // 0x1417ca40e: mov r9, r11
    r9 = v6494;

    // 0x1417ca411: shr r9, 0x16
    r9 = t254;

    // 0x1417ca415: mov r10d, r9d
    r10 = t255;

    // 0x1417ca418: and r10d, eax
    r10 = t256;

    // 0x1417ca41e: adc r9d, 0
    r9 = t257;

    // 0x1417ca422: and eax, r9d
    rax = t258;

    // 0x1417ca425: shl r9, 0x16
    r9 = t259;

    // 0x1417ca429: or rdi, r9
    rdi = t260;

    // 0x1417ca42c: mov r8, r11
    r8 = v6494;

    // 0x1417ca42f: shr r8, 0x2c
    r8 = t261;

    // 0x1417ca436: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x1417ca43d: mov r9, qword ptr [rbp - 0x68]
    r9 = v6228;

    // 0x1417ca444: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6460;

    // 0x1417ca44c: mov rdx, rax
    rdx = v6786;

    // 0x1417ca44f: adc r8d, 0
    r8 = t262;

    // 0x1417ca45d: and rax, rdi
    rax = t263;

    // 0x1417ca460: shl r8, 0x2c
    r8 = t264;

    // 0x1417ca464: or rax, r8
    rax = t265;

    // 0x1417ca467: sub rax, r13
    rax = t266;

    // 0x1417ca46e: sub rax, rcx
    rax = t267;

    // 0x1417ca471: mov r8, r12
    r8 = v6684;

    // 0x1417ca474: sub r8, rcx
    r8 = t268;

    // 0x1417ca477: add rcx, r13
    rcx = t269;

    // 0x1417ca47a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4576;

    // 0x1417ca47e: imul rax, rdi
    rax = v6867;

    // 0x1417ca482: add rcx, rax
    rcx = t270;

    // 0x1417ca485: sub r8, rax
    r8 = t271;

    // 0x1417ca48c: add r8, rcx
    r8 = v6899;

    // 0x1417ca493: mov r10, rdx
    r10 = v6814;

    // 0x1417ca496: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3499;

    // 0x1417ca49d: imul rsi, rdi
    rsi = v6942;

    // 0x1417ca4b7: add rax, rsi
    rax = v6950;

    // 0x1417ca4c5: add rax, rcx
    rax = v6980;

    // 0x1417ca4d2: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2844;

    // 0x1417ca4d9: mov rdi, r8
    rdi = v7010;

    // 0x1417ca4dc: xor rdi, rsi
    rdi = t272;

    // 0x1417ca4df: imul rdi, rsi
    rdi = t273;

    // 0x1417ca4e3: mov rcx, rdi
    rcx = v7021;

    // 0x1417ca4e6: shr rcx, 0x3c
    rcx = t274;

    // 0x1417ca4ea: mov rdx, rdi
    rdx = v7021;

    // 0x1417ca4ed: shr rdx, 0x20
    rdx = t275;

    // 0x1417ca4f1: shr rdx, cl
    rdx = t276;

    // 0x1417ca4f8: xor rdx, rdi
    rdx = t277;

    // 0x1417ca4fb: imul rdx, rsi
    rdx = t278;

    // 0x1417ca509: mov rsi, r8
    rsi = v7010;

    // 0x1417ca50c: xor rsi, rax
    rsi = t279;

    // 0x1417ca50f: imul rsi, rax
    rsi = t280;

    // 0x1417ca513: mov rcx, rsi
    rcx = v7083;

    // 0x1417ca516: shr rcx, 0x3c
    rcx = t281;

    // 0x1417ca51a: mov rdi, rsi
    rdi = v7083;

    // 0x1417ca51d: shr rdi, 0x20
    rdi = t282;

    // 0x1417ca521: shr rdi, cl
    rdi = t283;

    // 0x1417ca524: xor rdi, rsi
    rdi = t284;

    // 0x1417ca527: imul rdi, rax
    rdi = t285;

    // 0x1417ca52b: xor rdi, rdx
    rdi = t286;

    // 0x1417ca538: xor rax, rdi
    rax = t287;

    // 0x1417ca545: imul rdx, rax
    rdx = t288;

    // 0x1417ca549: mov r10, r11
    r10 = v6494;

    // 0x1417ca553: sub r10, r13
    r10 = t289;

    // 0x1417ca55a: imul r10, r14
    r10 = t290;

    // 0x1417ca55e: lea rax, [r10 + r13]
    rax = t291;

    // 0x1417ca569: sub rdx, rax
    rdx = t292;

    // 0x1417ca576: add r12, rdx
    r12 = t293;

    // 0x1417ca579: mov r11, qword ptr [rbp - 0x80]
    r11 = v6635;

    // 0x1417ca57d: or r11, qword ptr [rbp - 0xb8]
    r11 = t294;

    // 0x1417ca584: mov r9, qword ptr [rbp - 0x40]
    r9 = v5329;

    // 0x1417ca588: mov rdi, r15
    rdi = v6322;

    // 0x1417ca58b: or r9, r15
    r9 = t295;

    // 0x1417ca58e: or r9, qword ptr [rbp - 0xa0]
    r9 = t296;

    // 0x1417ca595: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3198;

    // 0x1417ca599: or r9, rsi
    r9 = t297;

    // 0x1417ca59c: or r9, qword ptr [rbp - 0x98]
    r9 = t298;

    // 0x1417ca5b3: or r15, qword ptr [rbp - 0x70]
    r15 = v3250;

    // 0x1417ca5b7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5278;

    // 0x1417ca5be: mov rax, qword ptr [rbp - 0xa8]
    rax = v5728;

    // 0x1417ca5c5: sub rax, rdx
    rax = t299;

    // 0x1417ca5d2: add r8, rax
    r8 = t300;

    // 0x1417ca5f0: imul r8, rsi
    r8 = t301;

    // 0x1417ca5f8: lea rax, [rdx + r8]
    rax = t302;

    // 0x1417ca5fc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5454;

    // 0x1417ca600: lea r8, [rax + rdx]
    r8 = t303;

    // 0x1417ca60b: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4961;

    // 0x1417ca612: sub rdx, r8
    rdx = t304;

    // 0x1417ca615: add r13, rdx
    r13 = t305;

    // 0x1417ca618: mov r8, qword ptr [rbp - 0x88]
    r8 = v5833;

    // 0x1417ca61f: sub r8, rax
    r8 = t306;

    // 0x1417ca622: mov rdx, rdi
    rdx = v7223;

    // 0x1417ca625: imul r13, rdi
    r13 = v7365;

    // 0x1417ca629: sub r8, r13
    r8 = t307;

    // 0x1417ca636: add rcx, r8
    rcx = t308;

    // 0x1417ca639: imul r12, rsi
    r12 = t309;

    // 0x1417ca63d: mov rax, rsi
    rax = v7239;

    // 0x1417ca64a: imul rdi, r14
    rdi = t310;

    // 0x1417ca658: add rsi, rdi
    rsi = t311;

    // 0x1417ca65b: imul rsi, rax
    rsi = t312;

    // 0x1417ca65f: mov r14, rsi
    r14 = v7429;

    // 0x1417ca666: or r11, rbx
    r11 = v7214;

    // 0x1417ca669: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4199;

    // 0x1417ca670: or r11, rsi
    r11 = t313;

    // 0x1417ca673: mov rbx, r11
    rbx = v7455;

    // 0x1417ca676: mov rax, qword ptr [rbp - 0x100]
    rax = v5506;

    // 0x1417ca67d: mov r11, r9
    r11 = v7248;

    // 0x1417ca69c: mov r9, r11
    r9 = v7468;

    // 0x1417ca6a7: add r8, r11
    r8 = v7482;

    // 0x1417ca6ae: or r15, qword ptr [rbp - 0x20]
    r15 = v4576;

    // 0x1417ca6b2: or r15, rsi
    r15 = t314;

    // 0x1417ca6b5: imul rcx, rsi
    rcx = t315;

    // 0x1417ca6c0: sub rdi, r14
    rdi = t316;

    // 0x1417ca6cd: add rcx, rdi
    rcx = t317;

    // 0x1417ca6d0: imul rcx, rdx
    rcx = v7548;

    // 0x1417ca6db: sub rdi, rcx
    rdi = t318;

    // 0x1417ca6e8: add rcx, rdi
    rcx = t319;

    // 0x1417ca6eb: imul rcx, rsi
    rcx = t320;

    // 0x1417ca6f6: or rsi, rdx
    rsi = t321;

    // 0x1417ca6f9: mov r11, qword ptr [rbp - 0x120]
    r11 = v7181;

    // 0x1417ca700: add r11, r12
    r11 = t322;

    // 0x1417ca703: add r12, r10
    r12 = t323;

    // 0x1417ca710: mov r10, qword ptr [rbp - 0x58]
    r10 = v3499;

    // 0x1417ca714: mov rdx, r10
    rdx = v7631;

    // 0x1417ca71e: mov rcx, rdx
    rcx = v7642;

    // 0x1417ca725: mov rax, rdx
    rax = v7642;

    // 0x1417ca747: mov rdx, r10
    rdx = v7691;

    // 0x1417ca74a: mov rcx, r10
    rcx = v7691;

    // 0x1417ca77d: mov r10, qword ptr [rbp - 0x38]
    r10 = v7158;

    // 0x1417ca781: sub r10, r12
    r10 = t324;

    // 0x1417ca784: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6848;

    // 0x1417ca788: sub rdx, r12
    rdx = t325;

    // 0x1417ca78b: sub rcx, r12
    rcx = t326;

    // 0x1417ca78e: sub rcx, qword ptr [rbp - 0x128]
    rcx = t327;

    // 0x1417ca795: imul rsi, r10
    rsi = t328;

    // 0x1417ca799: sub rdx, rsi
    rdx = t329;

    // 0x1417ca79c: mov r14, qword ptr [rbp - 0x20]
    r14 = v4576;

    // 0x1417ca7a0: imul rdx, r14
    rdx = v7793;

    // 0x1417ca7a4: sub rcx, rsi
    rcx = t330;

    // 0x1417ca7a7: lea rax, [rsi + rdx]
    rax = t331;

    // 0x1417ca7ab: sub rcx, rdx
    rcx = t332;

    // 0x1417ca7b8: add rdx, rcx
    rdx = t333;

    // 0x1417ca7bb: mov rsi, r11
    rsi = v7613;

    // 0x1417ca7be: add rsi, rax
    rsi = t334;

    // 0x1417ca7c1: mov rcx, r10
    rcx = v7755;

    // 0x1417ca7c4: sub rcx, rax
    rcx = t335;

    // 0x1417ca7c7: mov r11, qword ptr [rbp - 0x50]
    r11 = v4495;

    // 0x1417ca7cf: add rsi, rdx
    rsi = v7837;

    // 0x1417ca7d2: sub rcx, rdx
    rcx = v7847;

    // 0x1417ca7da: add rcx, rsi
    rcx = v7861;

    // 0x1417ca7dd: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x1417ca7e9: mov rax, qword ptr [rbp - 0xe0]
    rax = v2844;

    // 0x1417ca7f0: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6217;

    // 0x1417ca7f7: sub rax, rcx
    rax = t336;

    // 0x1417ca7fa: imul rbx, rax
    rbx = t337;

    // 0x1417ca7fe: add rbx, rcx
    rbx = t338;

    // 0x1417ca809: mov rax, qword ptr [rbp - 0xb8]
    rax = v7255;

    // 0x1417ca813: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5493;

    // 0x1417ca81a: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5536;

    // 0x1417ca821: sub rcx, rsi
    rcx = v7946;

    // 0x1417ca827: mov r10, qword ptr [rbp - 0x90]
    r10 = v6662;

    // 0x1417ca82e: and eax, r10d
    rax = t339;

    // 0x1417ca831: and eax, 1
    rax = t340;

    // 0x1417ca834: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4569;

    // 0x1417ca83b: or rax, rdx
    rax = v7971;

    // 0x1417ca83e: imul rax, rcx
    rax = t341;

    // 0x1417ca842: add rax, rsi
    rax = v7987;

    // 0x1417ca85a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5506;

    // 0x1417ca873: add r9, rax
    r9 = v8021;

    // 0x1417ca87a: add rsi, qword ptr [rbp - 0x40]
    rsi = v7482;

    // 0x1417ca87e: add r9, r8
    r9 = v7505;

    // 0x1417ca881: sub rsi, r8
    rsi = v8043;

    // 0x1417ca88c: add rsi, r9
    rsi = v8051;

    // 0x1417ca897: mov rax, qword ptr [rbp - 0x150]
    rax = v5157;

    // 0x1417ca8b7: or r15, rdx
    r15 = v7516;

    // 0x1417ca8ba: mov r9, rdx
    r9 = v7978;

    // 0x1417ca8bd: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5204;

    // 0x1417ca8c4: imul rcx, r15
    rcx = t342;

    // 0x1417ca8c8: add rcx, rax
    rcx = t343;

    // 0x1417ca8d3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5225;

    // 0x1417ca8df: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5242;

    // 0x1417ca8ee: imul r15, qword ptr [rbp - 0x158]
    r15 = t344;

    // 0x1417ca8f6: add r15, rax
    r15 = t345;

    // 0x1417ca90b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2796;

    // 0x1417ca912: mov r8, qword ptr [rbp - 0x118]
    r8 = v2794;

    // 0x1417ca919: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5519;

    // 0x1417ca920: sub rcx, r8
    rcx = t346;

    // 0x1417ca923: sub rcx, rax
    rcx = t347;

    // 0x1417ca926: mov rdx, rcx
    rdx = v8219;

    // 0x1417ca933: add rcx, rdx
    rcx = t348;

    // 0x1417ca943: imul r10, rcx
    r10 = t349;

    // 0x1417ca94a: sub rdx, r10
    rdx = t350;

    // 0x1417ca957: add rsi, rdx
    rsi = t351;

    // 0x1417ca95a: imul rsi, r14
    rsi = v8270;

    // 0x1417ca95e: sub rcx, r10
    rcx = t352;

    // 0x1417ca961: sub rcx, rsi
    rcx = t353;

    // 0x1417ca96b: add rax, r10
    rax = t354;

    // 0x1417ca96e: add rax, rsi
    rax = t355;

    // 0x1417ca97b: add rdx, rax
    rdx = t356;

    // 0x1417ca97e: add rdx, rcx
    rdx = v8328;

    // 0x1417ca989: mov rax, qword ptr [rbp - 0xa8]
    rax = v7342;

    // 0x1417ca990: add rax, r13
    rax = t357;

    // 0x1417ca993: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7523;

    // 0x1417ca99a: add rax, rdx
    rax = t358;

    // 0x1417ca99d: mov rcx, rax
    rcx = v8367;

    // 0x1417ca9aa: sub rax, rcx
    rax = t359;

    // 0x1417ca9ad: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5278;

    // 0x1417ca9b4: mov r9, qword ptr [rbp - 0x18]
    r9 = v5454;

    // 0x1417ca9b8: add rcx, r9
    rcx = t360;

    // 0x1417ca9bb: add rcx, qword ptr [rbp - 0x70]
    rcx = t361;

    // 0x1417ca9bf: add rcx, r13
    rcx = t362;

    // 0x1417ca9c2: add rcx, rdx
    rcx = t363;

    // 0x1417ca9c5: mov rdx, rcx
    rdx = v8415;

    // 0x1417ca9d2: add rcx, rdx
    rcx = t364;

    // 0x1417ca9d9: add rcx, rax
    rcx = v8427;

    // 0x1417ca9ee: imul rcx, qword ptr [rbp - 0x60]
    rcx = t365;

    // 0x1417ca9f3: mov rax, qword ptr [rbp - 0x110]
    rax = v4961;

    // 0x1417ca9fa: add rcx, rax
    rcx = t366;

    // 0x1417caa1e: add rsi, rdx
    rsi = v8494;

    // 0x1417caa57: mov r9, qword ptr [rbp - 0x98]
    r9 = v7589;

    // 0x1417caa5e: sub rdi, r9
    rdi = t367;

    // 0x1417caa6b: add rax, rdi
    rax = t368;

    // 0x1417caa6e: imul rax, r14
    rax = v8579;

    // 0x1417caa72: sub rdi, rax
    rdi = t369;

    // 0x1417caa7f: add rdx, rdi
    rdx = t370;

    // 0x1417caa86: sub rdi, rdx
    rdi = v8591;

    // 0x1417caa93: add rsi, rdi
    rsi = t371;

    // 0x1417caa9b: add rcx, qword ptr [rbp - 0x30]
    rcx = t372;

    // 0x1417caa9f: add rcx, qword ptr [rbp - 0xa0]
    rcx = t373;

    // 0x1417caaa6: add rcx, r9
    rcx = t374;

    // 0x1417caaa9: add rcx, rax
    rcx = t375;

    // 0x1417caaac: add rcx, rdx
    rcx = v8659;

    // 0x1417caaaf: add rcx, rsi
    rcx = v8667;

    // 0x1417caabc: add rax, rcx
    rax = t376;

    // 0x1417caabf: add rax, qword ptr [rbp - 0x68]
    rax = t377;

    // 0x1417caaca: pop rbp
    rbp = v2057;

    // 0x14043468a: mov rsp, r12
    rsp = v7889;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6801;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6919;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7000;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7881;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7918;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7991;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8071;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8090;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8128;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8147;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8160;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8177;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8336;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003c5bf: mov r14, r8
    r14 = v8733;

    // 0x14003c5c2: mov rsi, rdx
    rsi = v8783;

    // 0x14003c5c5: mov r15, rcx
    r15 = v8727;

    // 0x14003c5d2: mov rdx, r9
    rdx = v8757;

    // 0x14003c5d5: imul rdx, rax
    rdx = t378;

    // 0x14003c5d9: mov rdi, rdx
    rdi = v8919;

    // 0x14003c5dc: shr rdi, 0x20
    rdi = t379;

    // 0x14003c5e0: mov rcx, rdx
    rcx = v8919;

    // 0x14003c5e3: shr rcx, 0x3c
    rcx = t380;

    // 0x14003c5e7: shr rdi, cl
    rdi = t381;

    // 0x14003c5f4: xor rdi, rdx
    rdi = t382;

    // 0x14003c5f7: imul rdi, rax
    rdi = t383;

    // 0x14003c5fb: xor rdi, r9
    rdi = t384;

    // 0x14003c60f: imul rax, rdi
    rax = t385;

    // 0x14003c61d: xor rdx, rax
    rdx = t386;

    // 0x14003c620: imul rdx, r15
    rdx = t387;

    // 0x14003c62e: imul rax, rdi
    rax = t388;

    // 0x14003c63c: xor rbp, r9
    rbp = t389;

    // 0x14003c63f: xor rbp, rax
    rbp = t390;

    // 0x14003c642: imul r12, rdi
    r12 = t391;

    // 0x14003c64d: sub rax, r12
    rax = t392;

    // 0x14003c650: mov rcx, rbp
    rcx = v9017;

    // 0x14003c653: mov r8, rsi
    r8 = v8911;

    // 0x14003c656: call rax
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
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
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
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
    *(uint8_t*)0x7fff001fee97 = t407;
    *(uint8_t*)0x7fff001fee96 = t408;
    *(uint8_t*)0x7fff001fee95 = t409;
    *(uint8_t*)0x7fff001fee94 = t410;
    *(uint8_t*)0x7fff001fee93 = t411;
    *(uint8_t*)0x7fff001fee92 = t412;
    *(uint8_t*)0x7fff001fee91 = t413;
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
    *(uint8_t*)0x7fff001feecf = t414;
    *(uint8_t*)0x7fff001feece = t415;
    *(uint8_t*)0x7fff001feecd = t416;
    *(uint8_t*)0x7fff001feecc = t417;
    *(uint8_t*)0x7fff001feecb = t418;
    *(uint8_t*)0x7fff001feeca = t419;
    *(uint8_t*)0x7fff001feec9 = t420;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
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
    *(uint8_t*)0x7fff001fef2f = t428;
    *(uint8_t*)0x7fff001fef2e = t429;
    *(uint8_t*)0x7fff001fef2d = t430;
    *(uint8_t*)0x7fff001fef2c = t431;
    *(uint8_t*)0x7fff001fef2b = t432;
    *(uint8_t*)0x7fff001fef2a = t433;
    *(uint8_t*)0x7fff001fef29 = t434;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t435;
    *(uint8_t*)0x7fff001fef3e = t436;
    *(uint8_t*)0x7fff001fef3d = t437;
    *(uint8_t*)0x7fff001fef3c = t438;
    *(uint8_t*)0x7fff001fef3b = t439;
    *(uint8_t*)0x7fff001fef3a = t440;
    *(uint8_t*)0x7fff001fef39 = t441;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t442;
    *(uint8_t*)0x7fff001fef46 = t443;
    *(uint8_t*)0x7fff001fef45 = t444;
    *(uint8_t*)0x7fff001fef44 = t445;
    *(uint8_t*)0x7fff001fef43 = t446;
    *(uint8_t*)0x7fff001fef42 = t447;
    *(uint8_t*)0x7fff001fef41 = t448;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t456;
    *(uint8_t*)0x7fff001fef96 = t457;
    *(uint8_t*)0x7fff001fef95 = t458;
    *(uint8_t*)0x7fff001fef94 = t459;
    *(uint8_t*)0x7fff001fef93 = t460;
    *(uint8_t*)0x7fff001fef92 = t461;
    *(uint8_t*)0x7fff001fef91 = t462;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t463;
    *(uint8_t*)0x7fff001fef9e = t464;
    *(uint8_t*)0x7fff001fef9d = t465;
    *(uint8_t*)0x7fff001fef9c = t466;
    *(uint8_t*)0x7fff001fef9b = t467;
    *(uint8_t*)0x7fff001fef9a = t468;
    *(uint8_t*)0x7fff001fef99 = t469;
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
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e2a51: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141303d19: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141303d2a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417c976f: push rbp
    *(uint8_t*)0x7fff001fee37 = t449;
    *(uint8_t*)0x7fff001fee36 = t450;
    *(uint8_t*)0x7fff001fee35 = t451;
    *(uint8_t*)0x7fff001fee34 = t452;
    *(uint8_t*)0x7fff001fee33 = t453;
    *(uint8_t*)0x7fff001fee32 = t454;
    *(uint8_t*)0x7fff001fee31 = t455;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417c979f: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2800;

    // 0x1417c982d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2967;

    // 0x1417c983e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t477;
    *(uint8_t*)0x7fff001fed56 = t478;
    *(uint8_t*)0x7fff001fed55 = t479;
    *(uint8_t*)0x7fff001fed54 = t480;
    *(uint8_t*)0x7fff001fed53 = t481;
    *(uint8_t*)0x7fff001fed52 = t482;
    *(uint8_t*)0x7fff001fed51 = t483;
    *(uint64_t*)0x7fff001fed50 = v2844;

    // 0x1417c9867: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t484;
    *(uint8_t*)0x7fff001fedce = t485;
    *(uint8_t*)0x7fff001fedcd = t486;
    *(uint8_t*)0x7fff001fedcc = t487;
    *(uint8_t*)0x7fff001fedcb = t488;
    *(uint8_t*)0x7fff001fedca = t489;
    *(uint8_t*)0x7fff001fedc9 = t490;
    *(uint64_t*)0x7fff001fedc8 = v2940;

    // 0x1417c987d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3076;

    // 0x1417c98c4: cmp rdi, rax
    *(bytes<0>*)<sym> = t491;

    // 0x1417c98ca: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3180;

    // 0x1417c98d6: and eax, edx
    *(bytes<0>*)<sym> = t492;

    // 0x1417c98d8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t493;
    *(uint8_t*)0x7fff001fee06 = t494;
    *(uint8_t*)0x7fff001fee05 = t495;
    *(uint8_t*)0x7fff001fee04 = t496;
    *(uint8_t*)0x7fff001fee03 = t497;
    *(uint8_t*)0x7fff001fee02 = t498;
    *(uint8_t*)0x7fff001fee01 = t499;
    *(uint64_t*)0x7fff001fee00 = v3198;

    // 0x1417c98dc: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2828;

    // 0x1417c98f4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x941732cfe3345113;

    // 0x1417c98fa: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3250;

    // 0x1417c990a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x941732cfe3345114;

    // 0x1417c990d: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0xf2;
    *(uint8_t*)0x7fff001fedbe = 0x3a;
    *(uint8_t*)0x7fff001fedbd = 0xa5;
    *(uint8_t*)0x7fff001fedbc = 0x18;
    *(uint8_t*)0x7fff001fedbb = 0x9d;
    *(uint8_t*)0x7fff001fedba = 0x90;
    *(uint8_t*)0x7fff001fedb9 = 0xd6;
    *(uint64_t*)0x7fff001fedb8 = v2796;

    // 0x1417c9914: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3291;

    // 0x1417c991f: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2794;

    // 0x1417c9929: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3317;

    // 0x1417c9941: cmp r14, rax
    *(bytes<0>*)<sym> = 0x150d0efe927ed9d7;

    // 0x1417c9944: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1417c9955: cmp r14, rax
    *(bytes<0>*)<sym> = 0x150d0efe927ed9d8;

    // 0x1417c995c: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3387;

    // 0x1417c9985: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1417c9a0d: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3499;

    // 0x1417c9a33: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3546;

    // 0x1417c9a8d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2871e02a205e0160;

    // 0x1417c9ac2: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t500;
    *(uint8_t*)0x7fff001fedd6 = t501;
    *(uint8_t*)0x7fff001fedd5 = t502;
    *(uint8_t*)0x7fff001fedd4 = t503;
    *(uint8_t*)0x7fff001fedd3 = t504;
    *(uint8_t*)0x7fff001fedd2 = t505;
    *(uint8_t*)0x7fff001fedd1 = t506;
    *(uint64_t*)0x7fff001fedd0 = v3823;

    // 0x1417c9b35: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3954;

    // 0x1417c9b5f: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t507;
    *(uint8_t*)0x7fff001fed86 = t508;
    *(uint8_t*)0x7fff001fed85 = t509;
    *(uint8_t*)0x7fff001fed84 = t510;
    *(uint8_t*)0x7fff001fed83 = t511;
    *(uint8_t*)0x7fff001fed82 = t512;
    *(uint8_t*)0x7fff001fed81 = t513;
    *(uint64_t*)0x7fff001fed80 = v3848;

    // 0x1417c9b8b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t514;
    *(uint8_t*)0x7fff001feda6 = t515;
    *(uint8_t*)0x7fff001feda5 = t516;
    *(uint8_t*)0x7fff001feda4 = t517;
    *(uint8_t*)0x7fff001feda3 = t518;
    *(uint8_t*)0x7fff001feda2 = t519;
    *(uint8_t*)0x7fff001feda1 = t520;
    *(uint64_t*)0x7fff001feda0 = v3933;

    // 0x1417c9bea: cmp r15, rax
    *(bytes<0>*)<sym> = t521;

    // 0x1417c9bfb: movzx eax, cl
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x1417c9bfe: and r14d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1417c9c01: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t525;
    *(uint8_t*)0x7fff001fed66 = t526;
    *(uint8_t*)0x7fff001fed65 = t527;
    *(uint8_t*)0x7fff001fed64 = t528;
    *(uint8_t*)0x7fff001fed63 = t529;
    *(uint8_t*)0x7fff001fed62 = t530;
    *(uint8_t*)0x7fff001fed61 = t531;
    *(uint64_t*)0x7fff001fed60 = v4199;

    // 0x1417c9d05: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4495;

    // 0x1417c9d22: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4549;

    // 0x1417c9d35: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4576;

    // 0x1417c9d40: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4593;

    // 0x1417c9d56: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4569;

    // 0x1417c9d8b: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4688;

    // 0x1417c9db0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t532;
    *(uint8_t*)0x7fff001fedee = t533;
    *(uint8_t*)0x7fff001feded = t534;
    *(uint8_t*)0x7fff001fedec = t535;
    *(uint8_t*)0x7fff001fedeb = t536;
    *(uint8_t*)0x7fff001fedea = t537;
    *(uint8_t*)0x7fff001fede9 = t538;
    *(uint64_t*)0x7fff001fede8 = v4721;

    // 0x1417c9dcf: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t539;
    *(uint8_t*)0x7fff001fed4e = t540;
    *(uint8_t*)0x7fff001fed4d = t541;
    *(uint8_t*)0x7fff001fed4c = t542;
    *(uint8_t*)0x7fff001fed4b = t543;
    *(uint8_t*)0x7fff001fed4a = t544;
    *(uint8_t*)0x7fff001fed49 = t545;
    *(uint64_t*)0x7fff001fed48 = v4748;

    // 0x1417c9e96: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v4961;

    // 0x1417c9f43: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = t546;
    *(uint8_t*)0x7fff001fece6 = t547;
    *(uint8_t*)0x7fff001fece5 = t548;
    *(uint8_t*)0x7fff001fece4 = t549;
    *(uint8_t*)0x7fff001fece3 = t550;
    *(uint8_t*)0x7fff001fece2 = t551;
    *(uint8_t*)0x7fff001fece1 = t552;
    *(uint64_t*)0x7fff001fece0 = v5157;

    // 0x1417c9f57: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xf6;
    *(uint8_t*)0x7fff001fecee = 0xfe;
    *(uint8_t*)0x7fff001feced = 0xd9;
    *(uint8_t*)0x7fff001fecec = 0x86;
    *(uint8_t*)0x7fff001feceb = 0x2d;
    *(uint8_t*)0x7fff001fecea = 0x1c;
    *(uint8_t*)0x7fff001fece9 = 0x80;
    *(uint64_t*)0x7fff001fece8 = v5174;

    // 0x1417c9f75: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t553;
    *(uint8_t*)0x7fff001fecf6 = t554;
    *(uint8_t*)0x7fff001fecf5 = t555;
    *(uint8_t*)0x7fff001fecf4 = t556;
    *(uint8_t*)0x7fff001fecf3 = t557;
    *(uint8_t*)0x7fff001fecf2 = t558;
    *(uint8_t*)0x7fff001fecf1 = t559;
    *(uint64_t*)0x7fff001fecf0 = v5204;

    // 0x1417c9f88: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5225;

    // 0x1417c9f9b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5242;

    // 0x1417c9fa9: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t560;
    *(uint8_t*)0x7fff001fecde = t561;
    *(uint8_t*)0x7fff001fecdd = t562;
    *(uint8_t*)0x7fff001fecdc = t563;
    *(uint8_t*)0x7fff001fecdb = t564;
    *(uint8_t*)0x7fff001fecda = t565;
    *(uint8_t*)0x7fff001fecd9 = t566;
    *(uint64_t*)0x7fff001fecd8 = v5257;

    // 0x1417c9fb6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t567;
    *(uint8_t*)0x7fff001fed3e = t568;
    *(uint8_t*)0x7fff001fed3d = t569;
    *(uint8_t*)0x7fff001fed3c = t570;
    *(uint8_t*)0x7fff001fed3b = t571;
    *(uint8_t*)0x7fff001fed3a = t572;
    *(uint8_t*)0x7fff001fed39 = t573;
    *(uint64_t*)0x7fff001fed38 = v5278;

    // 0x1417c9fdf: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5329;

    // 0x1417c9ff0: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t574;
    *(uint8_t*)0x7fff001fedfe = t575;
    *(uint8_t*)0x7fff001fedfd = t576;
    *(uint8_t*)0x7fff001fedfc = t577;
    *(uint8_t*)0x7fff001fedfb = t578;
    *(uint8_t*)0x7fff001fedfa = t579;
    *(uint8_t*)0x7fff001fedf9 = t580;
    *(uint64_t*)0x7fff001fedf8 = v5006;

    // 0x1417ca028: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5427;

    // 0x1417ca038: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x45;
    *(uint8_t*)0x7fff001fee1e = 0x8d;
    *(uint8_t*)0x7fff001fee1d = 0x50;
    *(uint8_t*)0x7fff001fee1c = 0x34;
    *(uint8_t*)0x7fff001fee1b = 0xce;
    *(uint8_t*)0x7fff001fee1a = 0x3e;
    *(uint8_t*)0x7fff001fee19 = 0x23;
    *(uint64_t*)0x7fff001fee18 = v5454;

    // 0x1417ca040: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t581;
    *(uint8_t*)0x7fff001fee26 = t582;
    *(uint8_t*)0x7fff001fee25 = t583;
    *(uint8_t*)0x7fff001fee24 = t584;
    *(uint8_t*)0x7fff001fee23 = t585;
    *(uint8_t*)0x7fff001fee22 = t586;
    *(uint8_t*)0x7fff001fee21 = t587;
    *(uint64_t*)0x7fff001fee20 = v5467;

    // 0x1417ca048: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t588;
    *(uint8_t*)0x7fff001fedb6 = t589;
    *(uint8_t*)0x7fff001fedb5 = t590;
    *(uint8_t*)0x7fff001fedb4 = t591;
    *(uint8_t*)0x7fff001fedb3 = t592;
    *(uint8_t*)0x7fff001fedb2 = t593;
    *(uint8_t*)0x7fff001fedb1 = t594;
    *(uint64_t*)0x7fff001fedb0 = v5480;

    // 0x1417ca053: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t595;
    *(uint8_t*)0x7fff001fecfe = t596;
    *(uint8_t*)0x7fff001fecfd = t597;
    *(uint8_t*)0x7fff001fecfc = t598;
    *(uint8_t*)0x7fff001fecfb = t599;
    *(uint8_t*)0x7fff001fecfa = t600;
    *(uint8_t*)0x7fff001fecf9 = t601;
    *(uint64_t*)0x7fff001fecf8 = v5493;

    // 0x1417ca061: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5506;

    // 0x1417ca06f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t602;
    *(uint8_t*)0x7fff001fed2e = t603;
    *(uint8_t*)0x7fff001fed2d = t604;
    *(uint8_t*)0x7fff001fed2c = t605;
    *(uint8_t*)0x7fff001fed2b = t606;
    *(uint8_t*)0x7fff001fed2a = t607;
    *(uint8_t*)0x7fff001fed29 = t608;
    *(uint64_t*)0x7fff001fed28 = v5519;

    // 0x1417ca088: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5536;

    // 0x1417ca0bf: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v4992;

    // 0x1417ca0d9: cmp r15, rcx
    *(bytes<0>*)<sym> = t609;

    // 0x1417ca0df: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5637;

    // 0x1417ca0ee: and eax, r9d
    *(bytes<0>*)<sym> = t610;

    // 0x1417ca0f1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t611;
    *(uint8_t*)0x7fff001fedd6 = t612;
    *(uint8_t*)0x7fff001fedd5 = t613;
    *(uint8_t*)0x7fff001fedd4 = t614;
    *(uint8_t*)0x7fff001fedd3 = t615;
    *(uint8_t*)0x7fff001fedd2 = t616;
    *(uint8_t*)0x7fff001fedd1 = t617;
    *(uint64_t*)0x7fff001fedd0 = v5655;

    // 0x1417ca12f: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t618;
    *(uint8_t*)0x7fff001fed8e = t619;
    *(uint8_t*)0x7fff001fed8d = t620;
    *(uint8_t*)0x7fff001fed8c = t621;
    *(uint8_t*)0x7fff001fed8b = t622;
    *(uint8_t*)0x7fff001fed8a = t623;
    *(uint8_t*)0x7fff001fed89 = t624;
    *(uint64_t*)0x7fff001fed88 = v5728;

    // 0x1417ca18c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t625;
    *(uint8_t*)0x7fff001fedae = t626;
    *(uint8_t*)0x7fff001fedad = t627;
    *(uint8_t*)0x7fff001fedac = t628;
    *(uint8_t*)0x7fff001fedab = t629;
    *(uint8_t*)0x7fff001fedaa = t630;
    *(uint8_t*)0x7fff001feda9 = t631;
    *(uint64_t*)0x7fff001feda8 = v5833;

    // 0x1417ca211: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x55;
    *(uint8_t*)0x7fff001fed76 = 0x71;
    *(uint8_t*)0x7fff001fed75 = 0x4b;
    *(uint8_t*)0x7fff001fed74 = 0xcd;
    *(uint8_t*)0x7fff001fed73 = 0xd6;
    *(uint8_t*)0x7fff001fed72 = 0x79;
    *(uint8_t*)0x7fff001fed71 = 0x94;
    *(uint64_t*)0x7fff001fed70 = v5970;

    // 0x1417ca2b5: mov edx, r13d
    *(bytes<0>*)<sym> = t632;

    // 0x1417ca2b8: shr edx, cl
    *(bytes<0>*)<sym> = t633;

    // 0x1417ca2c2: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t634;
    *(uint8_t*)0x7fff001fedce = t635;
    *(uint8_t*)0x7fff001fedcd = t636;
    *(uint8_t*)0x7fff001fedcc = t637;
    *(uint8_t*)0x7fff001fedcb = t638;
    *(uint8_t*)0x7fff001fedca = t639;
    *(uint8_t*)0x7fff001fedc9 = t640;
    *(uint64_t*)0x7fff001fedc8 = v6228;

    // 0x1417ca2d8: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t641;
    *(uint8_t*)0x7fff001fed86 = t642;
    *(uint8_t*)0x7fff001fed85 = t643;
    *(uint8_t*)0x7fff001fed84 = t644;
    *(uint8_t*)0x7fff001fed83 = t645;
    *(uint8_t*)0x7fff001fed82 = t646;
    *(uint8_t*)0x7fff001fed81 = t647;
    *(uint64_t*)0x7fff001fed80 = v6217;

    // 0x1417ca36c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t648;
    *(uint8_t*)0x7fff001fee26 = t649;
    *(uint8_t*)0x7fff001fee25 = t650;
    *(uint8_t*)0x7fff001fee24 = t651;
    *(uint8_t*)0x7fff001fee23 = t652;
    *(uint8_t*)0x7fff001fee22 = t653;
    *(uint8_t*)0x7fff001fee21 = t654;
    *(uint64_t*)0x7fff001fee20 = v6460;

    // 0x1417ca374: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x7e;

    // 0x1417ca380: lea ecx, [r11 + rax]
    *(bytes<0>*)<sym> = t655;

    // 0x1417ca384: and ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t656;

    // 0x1417ca394: cmp ecx, eax
    *(bytes<0>*)<sym> = t657;

    // 0x1417ca39a: add edi, r8d
    *(bytes<0>*)<sym> = t658;

    // 0x1417ca3b1: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t659;

    // 0x1417ca3bb: and r9d, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x1417ca3be: add r9d, eax
    *(bytes<0>*)<sym> = t661;

    // 0x1417ca3e2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t662;
    *(uint8_t*)0x7fff001fedb6 = t663;
    *(uint8_t*)0x7fff001fedb5 = t664;
    *(uint8_t*)0x7fff001fedb4 = t665;
    *(uint8_t*)0x7fff001fedb3 = t666;
    *(uint8_t*)0x7fff001fedb2 = t667;
    *(uint8_t*)0x7fff001fedb1 = t668;
    *(uint64_t*)0x7fff001fedb0 = v6635;

    // 0x1417ca3ef: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t669;
    *(uint8_t*)0x7fff001feda6 = t670;
    *(uint8_t*)0x7fff001feda5 = t671;
    *(uint8_t*)0x7fff001feda4 = t672;
    *(uint8_t*)0x7fff001feda3 = t673;
    *(uint8_t*)0x7fff001feda2 = t674;
    *(uint8_t*)0x7fff001feda1 = t675;
    *(uint64_t*)0x7fff001feda0 = v6662;

    // 0x1417ca402: mov r8d, r11d
    *(bytes<0>*)<sym> = t676;

    // 0x1417ca405: and r8d, eax
    *(bytes<0>*)<sym> = t677;

    // 0x1417ca408: lea edi, [r11 + 0x1c]
    *(bytes<0>*)<sym> = t678;

    // 0x1417ca40c: and edi, eax
    *(bytes<0>*)<sym> = t679;

    // 0x1417ca415: mov r10d, r9d
    *(bytes<0>*)<sym> = t680;

    // 0x1417ca418: and r10d, eax
    *(bytes<0>*)<sym> = t681;

    // 0x1417ca41b: cmp edi, r8d
    *(bytes<0>*)<sym> = t682;

    // 0x1417ca41e: adc r9d, 0
    *(bytes<0>*)<sym> = t683;

    // 0x1417ca422: and eax, r9d
    *(bytes<0>*)<sym> = t684;

    // 0x1417ca433: cmp eax, r10d
    *(bytes<0>*)<sym> = t685;

    // 0x1417ca441: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t686;
    *(uint8_t*)0x7fff001fee46 = t687;
    *(uint8_t*)0x7fff001fee45 = t688;
    *(uint8_t*)0x7fff001fee44 = t689;
    *(uint8_t*)0x7fff001fee43 = t690;
    *(uint8_t*)0x7fff001fee42 = t691;
    *(uint8_t*)0x7fff001fee41 = t692;
    *(uint64_t*)0x7fff001fee40 = v6788;

    // 0x1417ca448: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t693;
    *(uint8_t*)0x7fff001fee4e = t694;
    *(uint8_t*)0x7fff001fee4d = t695;
    *(uint8_t*)0x7fff001fee4c = t696;
    *(uint8_t*)0x7fff001fee4b = t697;
    *(uint8_t*)0x7fff001fee4a = t698;
    *(uint8_t*)0x7fff001fee49 = t699;
    *(uint64_t*)0x7fff001fee48 = v6801;

    // 0x1417ca44f: adc r8d, 0
    *(bytes<0>*)<sym> = t700;

    // 0x1417ca46a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t701;
    *(uint8_t*)0x7fff001fee26 = t702;
    *(uint8_t*)0x7fff001fee25 = t703;
    *(uint8_t*)0x7fff001fee24 = t704;
    *(uint8_t*)0x7fff001fee23 = t705;
    *(uint8_t*)0x7fff001fee22 = t706;
    *(uint8_t*)0x7fff001fee21 = t707;
    *(uint64_t*)0x7fff001fee20 = v6848;

    // 0x1417ca48f: mov qword ptr [rdx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t708;
    *(uint8_t*)0x7fff001fee76 = t709;
    *(uint8_t*)0x7fff001fee75 = t710;
    *(uint8_t*)0x7fff001fee74 = t711;
    *(uint8_t*)0x7fff001fee73 = t712;
    *(uint8_t*)0x7fff001fee72 = t713;
    *(uint8_t*)0x7fff001fee71 = t714;
    *(uint64_t*)0x7fff001fee70 = v6919;

    // 0x1417ca4f4: mov qword ptr [r10 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x2;
    *(uint64_t*)0x7fff001fee88 = v7000;

    // 0x1417ca54c: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = t715;
    *(uint8_t*)0x7fff001fed0e = t716;
    *(uint8_t*)0x7fff001fed0d = t717;
    *(uint8_t*)0x7fff001fed0c = t718;
    *(uint8_t*)0x7fff001fed0b = t719;
    *(uint8_t*)0x7fff001fed0a = t720;
    *(uint8_t*)0x7fff001fed09 = t721;
    *(uint64_t*)0x7fff001fed08 = v6616;

    // 0x1417ca556: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t722;
    *(uint8_t*)0x7fff001fedfe = t723;
    *(uint8_t*)0x7fff001fedfd = t724;
    *(uint8_t*)0x7fff001fedfc = t725;
    *(uint8_t*)0x7fff001fedfb = t726;
    *(uint8_t*)0x7fff001fedfa = t727;
    *(uint8_t*)0x7fff001fedf9 = t728;
    *(uint64_t*)0x7fff001fedf8 = v7158;

    // 0x1417ca562: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t729;
    *(uint8_t*)0x7fff001fed16 = t730;
    *(uint8_t*)0x7fff001fed15 = t731;
    *(uint8_t*)0x7fff001fed14 = t732;
    *(uint8_t*)0x7fff001fed13 = t733;
    *(uint8_t*)0x7fff001fed12 = t734;
    *(uint8_t*)0x7fff001fed11 = t735;
    *(uint64_t*)0x7fff001fed10 = v7181;

    // 0x1417ca5a8: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7255;

    // 0x1417ca5f4: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t736;
    *(uint8_t*)0x7fff001fedc6 = t737;
    *(uint8_t*)0x7fff001fedc5 = t738;
    *(uint8_t*)0x7fff001fedc4 = t739;
    *(uint8_t*)0x7fff001fedc3 = t740;
    *(uint8_t*)0x7fff001fedc2 = t741;
    *(uint8_t*)0x7fff001fedc1 = t742;
    *(uint64_t*)0x7fff001fedc0 = v7323;

    // 0x1417ca604: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t743;
    *(uint8_t*)0x7fff001fed8e = t744;
    *(uint8_t*)0x7fff001fed8d = t745;
    *(uint8_t*)0x7fff001fed8c = t746;
    *(uint8_t*)0x7fff001fed8b = t747;
    *(uint8_t*)0x7fff001fed8a = t748;
    *(uint8_t*)0x7fff001fed89 = t749;
    *(uint64_t*)0x7fff001fed88 = v7342;

    // 0x1417ca662: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t750;
    *(uint8_t*)0x7fff001fee06 = t751;
    *(uint8_t*)0x7fff001fee05 = t752;
    *(uint8_t*)0x7fff001fee04 = t753;
    *(uint8_t*)0x7fff001fee03 = t754;
    *(uint8_t*)0x7fff001fee02 = t755;
    *(uint8_t*)0x7fff001fee01 = t756;
    *(uint64_t*)0x7fff001fee00 = v7429;

    // 0x1417ca6a3: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7482;

    // 0x1417ca6b9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t757;
    *(uint8_t*)0x7fff001fedae = t758;
    *(uint8_t*)0x7fff001fedad = t759;
    *(uint8_t*)0x7fff001fedac = t760;
    *(uint8_t*)0x7fff001fedab = t761;
    *(uint8_t*)0x7fff001fedaa = t762;
    *(uint8_t*)0x7fff001feda9 = t763;
    *(uint64_t*)0x7fff001feda8 = v7523;

    // 0x1417ca6d4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t764;
    *(uint8_t*)0x7fff001fed96 = t765;
    *(uint8_t*)0x7fff001fed95 = t766;
    *(uint8_t*)0x7fff001fed94 = t767;
    *(uint8_t*)0x7fff001fed93 = t768;
    *(uint8_t*)0x7fff001fed92 = t769;
    *(uint8_t*)0x7fff001fed91 = t770;
    *(uint64_t*)0x7fff001fed90 = v7556;

    // 0x1417ca6ef: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t771;
    *(uint8_t*)0x7fff001fed9e = t772;
    *(uint8_t*)0x7fff001fed9d = t773;
    *(uint8_t*)0x7fff001fed9c = t774;
    *(uint8_t*)0x7fff001fed9b = t775;
    *(uint8_t*)0x7fff001fed9a = t776;
    *(uint8_t*)0x7fff001fed99 = t777;
    *(uint64_t*)0x7fff001fed98 = v7589;

    // 0x1417ca7e4: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t778;
    *(uint8_t*)0x7fff001fee96 = t779;
    *(uint8_t*)0x7fff001fee95 = t780;
    *(uint8_t*)0x7fff001fee94 = t781;
    *(uint8_t*)0x7fff001fee93 = t782;
    *(uint8_t*)0x7fff001fee92 = t783;
    *(uint8_t*)0x7fff001fee91 = t784;
    *(uint64_t*)0x7fff001fee90 = v7881;

    // 0x1417ca801: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t785;
    *(uint8_t*)0x7fff001feece = t786;
    *(uint8_t*)0x7fff001feecd = t787;
    *(uint8_t*)0x7fff001feecc = t788;
    *(uint8_t*)0x7fff001feecb = t789;
    *(uint8_t*)0x7fff001feeca = t790;
    *(uint8_t*)0x7fff001feec9 = t791;
    *(uint64_t*)0x7fff001feec8 = v7918;

    // 0x1417ca82e: and eax, r10d
    *(bytes<0>*)<sym> = t792;

    // 0x1417ca831: and eax, 1
    *(bytes<0>*)<sym> = t793;

    // 0x1417ca845: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t794;
    *(uint8_t*)0x7fff001fef2e = t795;
    *(uint8_t*)0x7fff001fef2d = t796;
    *(uint8_t*)0x7fff001fef2c = t797;
    *(uint8_t*)0x7fff001fef2b = t798;
    *(uint8_t*)0x7fff001fef2a = t799;
    *(uint8_t*)0x7fff001fef29 = t800;
    *(uint64_t*)0x7fff001fef28 = v7991;

    // 0x1417ca88f: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8071;

    // 0x1417ca89e: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t801;
    *(uint8_t*)0x7fff001fef3e = t802;
    *(uint8_t*)0x7fff001fef3d = t803;
    *(uint8_t*)0x7fff001fef3c = t804;
    *(uint8_t*)0x7fff001fef3b = t805;
    *(uint8_t*)0x7fff001fef3a = t806;
    *(uint8_t*)0x7fff001fef39 = t807;
    *(uint64_t*)0x7fff001fef38 = v8090;

    // 0x1417ca8cb: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t808;
    *(uint8_t*)0x7fff001fef46 = t809;
    *(uint8_t*)0x7fff001fef45 = t810;
    *(uint8_t*)0x7fff001fef44 = t811;
    *(uint8_t*)0x7fff001fef43 = t812;
    *(uint8_t*)0x7fff001fef42 = t813;
    *(uint8_t*)0x7fff001fef41 = t814;
    *(uint64_t*)0x7fff001fef40 = v8128;

    // 0x1417ca8d7: mov qword ptr [r12 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8147;

    // 0x1417ca8e6: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8160;

    // 0x1417ca8f9: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t815;
    *(uint8_t*)0x7fff001fef96 = t816;
    *(uint8_t*)0x7fff001fef95 = t817;
    *(uint8_t*)0x7fff001fef94 = t818;
    *(uint8_t*)0x7fff001fef93 = t819;
    *(uint8_t*)0x7fff001fef92 = t820;
    *(uint8_t*)0x7fff001fef91 = t821;
    *(uint64_t*)0x7fff001fef90 = v8177;

    // 0x1417ca981: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t822;
    *(uint8_t*)0x7fff001fefb6 = t823;
    *(uint8_t*)0x7fff001fefb5 = t824;
    *(uint8_t*)0x7fff001fefb4 = t825;
    *(uint8_t*)0x7fff001fefb3 = t826;
    *(uint8_t*)0x7fff001fefb2 = t827;
    *(uint8_t*)0x7fff001fefb1 = t828;
    *(uint64_t*)0x7fff001fefb0 = v8336;

    // 0x1417ca9dc: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t829;
    *(uint8_t*)0x7fff001fefde = t830;
    *(uint8_t*)0x7fff001fefdd = t831;
    *(uint8_t*)0x7fff001fefdc = t832;
    *(uint8_t*)0x7fff001fefdb = t833;
    *(uint8_t*)0x7fff001fefda = t834;
    *(uint8_t*)0x7fff001fefd9 = t835;
    *(uint64_t*)0x7fff001fefd8 = v8439;

    // 0x1417caa21: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v8506;

    // 0x1417caa33: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8525;

    // 0x1417caa4f: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8548;

    // 0x14043468d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x140434692;

    // 0x14043469a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x14043469e;

    // 0x14003c5af: push r15
    *(uint8_t*)0x7fff001feff7 = t836;
    *(uint8_t*)0x7fff001feff6 = t837;
    *(uint8_t*)0x7fff001feff5 = t838;
    *(uint8_t*)0x7fff001feff4 = t839;
    *(uint8_t*)0x7fff001feff3 = t840;
    *(uint8_t*)0x7fff001feff2 = t841;
    *(uint8_t*)0x7fff001feff1 = t842;
    *(uint64_t*)0x7fff001feff0 = v8763;

    // 0x14003c5b1: push r14
    *(uint8_t*)0x7fff001fefef = t843;
    *(uint8_t*)0x7fff001fefee = t844;
    *(uint8_t*)0x7fff001fefed = t845;
    *(uint8_t*)0x7fff001fefec = t846;
    *(uint8_t*)0x7fff001fefeb = t847;
    *(uint8_t*)0x7fff001fefea = t848;
    *(uint8_t*)0x7fff001fefe9 = t849;
    *(uint64_t*)0x7fff001fefe8 = v8739;

    // 0x14003c5b3: push r13
    *(uint8_t*)0x7fff001fefe7 = t850;
    *(uint8_t*)0x7fff001fefe6 = t851;
    *(uint8_t*)0x7fff001fefe5 = t852;
    *(uint8_t*)0x7fff001fefe4 = t853;
    *(uint8_t*)0x7fff001fefe3 = t854;
    *(uint8_t*)0x7fff001fefe2 = t855;
    *(uint8_t*)0x7fff001fefe1 = t856;
    *(uint64_t*)0x7fff001fefe0 = v8761;

    // 0x14003c5b5: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x2;
    *(uint64_t*)0x7fff001fefd8 = v8737;

    // 0x14003c5b7: push rsi
    *(uint8_t*)0x7fff001fefd7 = t857;
    *(uint8_t*)0x7fff001fefd6 = t858;
    *(uint8_t*)0x7fff001fefd5 = t859;
    *(uint8_t*)0x7fff001fefd4 = t860;
    *(uint8_t*)0x7fff001fefd3 = t861;
    *(uint8_t*)0x7fff001fefd2 = t862;
    *(uint8_t*)0x7fff001fefd1 = t863;
    *(uint64_t*)0x7fff001fefd0 = v8747;

    // 0x14003c5b8: push rdi
    *(uint8_t*)0x7fff001fefcf = t864;
    *(uint8_t*)0x7fff001fefce = t865;
    *(uint8_t*)0x7fff001fefcd = t866;
    *(uint8_t*)0x7fff001fefcc = t867;
    *(uint8_t*)0x7fff001fefcb = t868;
    *(uint8_t*)0x7fff001fefca = t869;
    *(uint8_t*)0x7fff001fefc9 = t870;
    *(uint64_t*)0x7fff001fefc8 = v8779;

    // 0x14003c5b9: push rbp
    *(uint8_t*)0x7fff001fefc7 = t871;
    *(uint8_t*)0x7fff001fefc6 = t872;
    *(uint8_t*)0x7fff001fefc5 = t873;
    *(uint8_t*)0x7fff001fefc4 = t874;
    *(uint8_t*)0x7fff001fefc3 = t875;
    *(uint8_t*)0x7fff001fefc2 = t876;
    *(uint8_t*)0x7fff001fefc1 = t877;
    *(uint64_t*)0x7fff001fefc0 = v8769;

    // 0x14003c5ba: push rbx
    *(uint8_t*)0x7fff001fefbf = t878;
    *(uint8_t*)0x7fff001fefbe = t879;
    *(uint8_t*)0x7fff001fefbd = t880;
    *(uint8_t*)0x7fff001fefbc = t881;
    *(uint8_t*)0x7fff001fefbb = t882;
    *(uint8_t*)0x7fff001fefba = t883;
    *(uint8_t*)0x7fff001fefb9 = t884;
    *(uint64_t*)0x7fff001fefb8 = v8777;

    // 0x14003c600: mov byte ptr [rsi], al
    *(uint8_t*)0x7fff001ff028 = 0x0;

    // 0x14003c602: mov byte ptr [rsi + 0x1f], al
    *(uint8_t*)0x7fff001ff047 = 0x0;

    // 0x14003c656: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x3;
    *(uint8_t*)0x7fff001fef39 = 0xc6;
    *(uint64_t*)0x7fff001fef38 = 0x14003c658;

    // 0x18019e1e3c56cabd: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t885;
    *(uint8_t*)0x18019e1e3c56cabd = t885;

    // 0x18019e1e3c56cabf: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t886;
    *(uint8_t*)0x18019e1e3c56cabd = t886;

    // 0x18019e1e3c56cac1: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t887;
    *(uint8_t*)0x18019e1e3c56cabd = t887;

    // 0x18019e1e3c56cac3: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t888;
    *(uint8_t*)0x18019e1e3c56cabd = t888;

    // 0x18019e1e3c56cac5: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t889;
    *(uint8_t*)0x18019e1e3c56cabd = t889;

    // 0x18019e1e3c56cac7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t890;
    *(uint8_t*)0x18019e1e3c56cabd = t890;

    // 0x18019e1e3c56cac9: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t891;
    *(uint8_t*)0x18019e1e3c56cabd = t891;

    // 0x18019e1e3c56cacb: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t892;
    *(uint8_t*)0x18019e1e3c56cabd = t892;

    // 0x18019e1e3c56cacd: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t893;
    *(uint8_t*)0x18019e1e3c56cabd = t893;

    // 0x18019e1e3c56cacf: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t894;
    *(uint8_t*)0x18019e1e3c56cabd = t894;

    // 0x18019e1e3c56cad1: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t895;
    *(uint8_t*)0x18019e1e3c56cabd = t895;

    // 0x18019e1e3c56cad3: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t896;
    *(uint8_t*)0x18019e1e3c56cabd = t896;

    // 0x18019e1e3c56cad5: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t897;
    *(uint8_t*)0x18019e1e3c56cabd = t897;

    // 0x18019e1e3c56cad7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t898;
    *(uint8_t*)0x18019e1e3c56cabd = t898;

    // 0x18019e1e3c56cad9: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t899;
    *(uint8_t*)0x18019e1e3c56cabd = t899;

    // 0x18019e1e3c56cadb: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t900;
    *(uint8_t*)0x18019e1e3c56cabd = t900;

    // 0x18019e1e3c56cadd: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t901;
    *(uint8_t*)0x18019e1e3c56cabd = t901;

    // 0x18019e1e3c56cadf: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t902;
    *(uint8_t*)0x18019e1e3c56cabd = t902;

    // 0x18019e1e3c56cae1: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t903;
    *(uint8_t*)0x18019e1e3c56cabd = t903;

    // 0x18019e1e3c56cae3: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t904;
    *(uint8_t*)0x18019e1e3c56cabd = t904;

    // 0x18019e1e3c56cae5: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t905;
    *(uint8_t*)0x18019e1e3c56cabd = t905;

    // 0x18019e1e3c56cae7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t906;
    *(uint8_t*)0x18019e1e3c56cabd = t906;

    // 0x18019e1e3c56cae9: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t907;
    *(uint8_t*)0x18019e1e3c56cabd = t907;

    // 0x18019e1e3c56caeb: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t908;
    *(uint8_t*)0x18019e1e3c56cabd = t908;

    // 0x18019e1e3c56caed: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t909;
    *(uint8_t*)0x18019e1e3c56cabd = t909;

    // 0x18019e1e3c56caef: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t910;
    *(uint8_t*)0x18019e1e3c56cabd = t910;

    // 0x18019e1e3c56caf1: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t911;
    *(uint8_t*)0x18019e1e3c56cabd = t911;

    // 0x18019e1e3c56caf3: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t912;
    *(uint8_t*)0x18019e1e3c56cabd = t912;

    // 0x18019e1e3c56caf5: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t913;
    *(uint8_t*)0x18019e1e3c56cabd = t913;

    // 0x18019e1e3c56caf7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t914;
    *(uint8_t*)0x18019e1e3c56cabd = t914;

    // 0x18019e1e3c56caf9: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t915;
    *(uint8_t*)0x18019e1e3c56cabd = t915;

    // 0x18019e1e3c56cafb: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t916;
    *(uint8_t*)0x18019e1e3c56cabd = t916;

    // 0x18019e1e3c56cafd: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t917;
    *(uint8_t*)0x18019e1e3c56cabd = t917;

    // 0x18019e1e3c56caff: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t918;
    *(uint8_t*)0x18019e1e3c56cabd = t918;

    // 0x18019e1e3c56cb01: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t919;
    *(uint8_t*)0x18019e1e3c56cabd = t919;

    // 0x18019e1e3c56cb03: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t920;
    *(uint8_t*)0x18019e1e3c56cabd = t920;

    // 0x18019e1e3c56cb05: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t921;
    *(uint8_t*)0x18019e1e3c56cabd = t921;

    // 0x18019e1e3c56cb07: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t922;
    *(uint8_t*)0x18019e1e3c56cabd = t922;

    // 0x18019e1e3c56cb09: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t923;
    *(uint8_t*)0x18019e1e3c56cabd = t923;

    // 0x18019e1e3c56cb0b: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t924;
    *(uint8_t*)0x18019e1e3c56cabd = t924;

    // 0x18019e1e3c56cb0d: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t925;
    *(uint8_t*)0x18019e1e3c56cabd = t925;

    // 0x18019e1e3c56cb0f: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t926;
    *(uint8_t*)0x18019e1e3c56cabd = t926;

    // 0x18019e1e3c56cb11: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t927;
    *(uint8_t*)0x18019e1e3c56cabd = t927;
```
