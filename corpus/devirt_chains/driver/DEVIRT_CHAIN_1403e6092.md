# Devirtualized pseudocode — chain driver_1403e6092

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e6092` |
| seed | `0x3a09cd6a2cefa6e5` |
| insns_emulated | `3732` |
| expected_insns | `1203` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f238b8cb548525f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1138 |
| raw mem_writes | 6181 |
| stmts after lifting | 2469 |
| constant-only writes before fold | 1204 |
| constant-only writes after fold  | 1204 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 642 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x8f238b8cb5483f19
   rcx = 0x0
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8f238b8cb5485261
```

## CSE common sub-expressions

```
    t1 = (v2861 * v2818)
    t2 = (v2906 * v2818)
    t3 = (v2908 + v2795)
    t4 = (v2912 + 0xfffffffffffffec0)
    t5 = (v2914 - v2869)
    t6 = (v2930 + v2922)
    t7 = (v2869 + v2863)
    t8 = (v2957 + v2953)
    t9 = (v3681 + v3593)
   t10 = (v3794 & v3781)
   t11 = zext<?>(v3803)
   t12 = zext<?>(v3806)
   t13 = zext<?>(v3815)
   t14 = (v3832 >> 0x26)
   t15 = (v3848 & v3781)
   t16 = (v3824 - v3681)
   t17 = (v3874 & v3857)
   t18 = zext<?>(v3891)
   t19 = zext<?>(v3908)
   t20 = (v3859 + v3925)
   t21 = (v3927 & v3857)
   t22 = zext<?>(v3952)
   t23 = zext<?>(v3961)
   t24 = zext<?>(v3969)
   t25 = (v3593 >> 0x26)
   t26 = zext<?>(v3992)
   t27 = (v3917 << 0x26)
   t28 = (v4001 | v3876)
   t29 = zext<?>(v4015)
   t30 = zext<?>(v4023)
   t31 = concat(extract<63:8>(v4031), (extract<7:0>(v4023) & extract<7:0>(v3969)))
   t32 = (v4042 ^ v4040)
   t33 = (v4044 * v4040)
   t34 = (v4055 >> 0x3c)
   t35 = (v4064 >> 0x20)
   t36 = (v4066 >> (zext<64>(extract<7:0>(v4057)) & 0x3f))
   t37 = concat(extract<63:8>(v4031), ((extract<7:0>(v4023) & extract<7:0>(v3969)) ^ extract<7:0>(v3969)))
   t38 = (v4073 ^ v4051)
   t39 = (v4087 * v4040)
   t40 = (v4100 ^ v4098)
   t41 = (v4102 * v4098)
   t42 = (v4113 >> 0x3c)
   t43 = (v4122 >> 0x20)
   t44 = (v4124 >> (zext<64>(extract<7:0>(v4115)) & 0x3f))
   t45 = (v4131 ^ v4109)
   t46 = (v4138 * v4098)
   t47 = (v4145 ^ v4094)
   t48 = (v4156 ^ v4149)
   t49 = (v4167 ^ v4165)
   t50 = (v4169 * v4165)
   t51 = (v4180 >> 0x3c)
   t52 = (v4189 >> 0x20)
   t53 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t54 = (v4198 ^ v4176)
   t55 = (v4205 * v4165)
   t56 = (v4212 ^ v4094)
   t57 = (v4223 ^ v4216)
   t58 = (v4008 ^ v4232)
   t59 = (v4234 * v4232)
   t60 = (v4245 >> 0x3c)
   t61 = (v4254 >> 0x20)
   t62 = (v4256 >> (zext<64>(extract<7:0>(v4247)) & 0x3f))
   t63 = (v4225 | v4158)
   t64 = (v4263 ^ v4241)
   t65 = (v4277 * v4232)
   t66 = (v4284 ^ v4094)
   t67 = (v4295 ^ v4288)
   t68 = (v4297 | v4270)
   t69 = concat(extract<63:8>(v4031), ~(((extract<7:0>(v4023) & extract<7:0>(v3969)) ^ extract<7:0>(v3969))))
   t70 = concat(extract<63:8>(v4304), ((v4309 == 0) ? 0x1 : 0x0))
   t71 = concat(extract<63:8>(v4304), (((v4309 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4023) & extract<7:0>(v3969)) ^ extract<7:0>(v3969)))))
   t72 = concat(extract<63:8>(v4024), (extract<7:0>(v4023) & (((v4309 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4023) & extract<7:0>(v3969)) ^ extract<7:0>(v3969))))))
   t73 = concat(extract<63:8>(v4024), ((extract<7:0>(v4023) & (((v4309 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4023) & extract<7:0>(v3969)) ^ extract<7:0>(v3969))))) ^ (((v4309 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4023) & extract<7:0>(v3969)) ^ extract<7:0>(v3969))))))
   t74 = zext<?>(v4337)
   t75 = zext<?>(v4340)
   t76 = zext<?>(v4347)
   t77 = zext<?>(v4356)
   t78 = zext<?>(v4413)
   t79 = zext<?>(v4422)
   t80 = zext<?>(v4457)
   t81 = (v5786 ^ v5782)
   t82 = (v5788 * v5782)
   t83 = (v5799 >> 0x3c)
   t84 = (v5808 >> 0x20)
   t85 = (v5810 >> (zext<64>(extract<7:0>(v5801)) & 0x3f))
   t86 = (v5826 ^ v5824)
   t87 = (v5830 * v5824)
   t88 = (v5841 >> 0x3c)
   t89 = (v5850 >> 0x20)
   t90 = (v5852 >> (zext<64>(extract<7:0>(v5843)) & 0x3f))
   t91 = (v5817 ^ v5795)
   t92 = (v5866 * v5782)
   t93 = (v5859 ^ v5837)
   t94 = (v5877 * v5824)
   t95 = (v5873 ^ v5884)
   t96 = (v5895 ^ v5888)
   t97 = (v5906 ^ v5904)
   t98 = (v5908 * v5904)
   t99 = (v5919 >> 0x3c)
  t100 = (v5928 >> 0x20)
  t101 = (v5930 >> (zext<64>(extract<7:0>(v5921)) & 0x3f))
  t102 = (v5937 ^ v5915)
  t103 = (v5944 * v5904)
  t104 = (v5951 ^ v5884)
  t105 = (v5962 ^ v5955)
  t106 = (v5973 ^ v5971)
  t107 = (v5975 * v5971)
  t108 = (v5986 >> 0x3c)
  t109 = (v5995 >> 0x20)
  t110 = (v5997 >> (zext<64>(extract<7:0>(v5988)) & 0x3f))
  t111 = (v5964 | v5897)
  t112 = (v6004 ^ v5982)
  t113 = (v6018 * v5971)
  t114 = (v6025 ^ v5884)
  t115 = (v6036 ^ v6029)
  t116 = (v6038 | v6011)
  t117 = concat(0x0, ((v6088 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6111)
  t119 = (v6134 ^ v6132)
  t120 = (v6136 * v6132)
  t121 = (v6147 >> 0x3c)
  t122 = (v6156 >> 0x20)
  t123 = (v6158 >> (zext<64>(extract<7:0>(v6149)) & 0x3f))
  t124 = (v6165 ^ v6143)
  t125 = (v6172 * v6132)
  t126 = (v6179 ^ v5884)
  t127 = (v6201 - v5774)
  t128 = (v6203 - v6079)
  t129 = (v6219 + v6211)
  t130 = (v6221 * v6119)
  t131 = (v6229 + v6079)
  t132 = (v6235 + v6243)
  t133 = (v6318 ^ v6314)
  t134 = (v6320 * v6314)
  t135 = (v6331 >> 0x3c)
  t136 = (v6340 >> 0x20)
  t137 = (v6342 >> (zext<64>(extract<7:0>(v6333)) & 0x3f))
  t138 = (v6349 ^ v6327)
  t139 = (v6388 * v6314)
  t140 = (v6401 ^ v6399)
  t141 = (v6405 * v6399)
  t142 = (v6416 >> 0x3c)
  t143 = (v6425 >> 0x20)
  t144 = (v6427 >> (zext<64>(extract<7:0>(v6418)) & 0x3f))
  t145 = (v6434 ^ v6412)
  t146 = (v6441 * v6399)
  t147 = (v6448 ^ v6395)
  t148 = (v6316 ^ v6459)
  t149 = (v6461 * v6459)
  t150 = (v6472 >> 0x3c)
  t151 = (v6481 >> 0x20)
  t152 = (v6483 >> (zext<64>(extract<7:0>(v6474)) & 0x3f))
  t153 = (v6497 ^ v6452)
  t154 = (v6490 ^ v6468)
  t155 = (v6519 * v6459)
  t156 = (v6526 ^ v6395)
  t157 = (v6539 ^ v6537)
  t158 = (v6541 * v6537)
  t159 = (v6552 >> 0x3c)
  t160 = (v6561 >> 0x20)
  t161 = (v6563 >> (zext<64>(extract<7:0>(v6554)) & 0x3f))
  t162 = (v6577 ^ v6530)
  t163 = (v6570 ^ v6548)
  t164 = (v6599 * v6537)
  t165 = (v6606 ^ v6395)
  t166 = (v6617 ^ v6610)
  t167 = (v6243 + v5774)
  t168 = (v6658 - v6650)
  t169 = (v6685 | v6506)
  t170 = (v6687 | v6626)
  t171 = concat(0x0, ((v6706 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v6710)
  t173 = (v6403 ^ v6729)
  t174 = (v6731 * v6729)
  t175 = (v6742 >> 0x3c)
  t176 = (v6751 >> 0x20)
  t177 = (v6753 >> (zext<64>(extract<7:0>(v6744)) & 0x3f))
  t178 = (v6760 ^ v6738)
  t179 = (v6767 * v6729)
  t180 = (v6774 ^ v6395)
  t181 = (v6778 - v5774)
  t182 = (v6785 - v6079)
  t183 = (v6793 - v6245)
  t184 = (v6801 - v6681)
  t185 = (v6817 + v6809)
  t186 = (v6819 * v6711)
  t187 = (v6681 + v6827)
  t188 = (v6833 + v6831)
  t189 = (v6650 + v6831)
  t190 = (v6851 - v6843)
  t191 = (v6865 ^ v6861)
  t192 = (v6867 * v6861)
  t193 = (v6878 >> 0x3c)
  t194 = (v6887 >> 0x20)
  t195 = (v6889 >> (zext<64>(extract<7:0>(v6880)) & 0x3f))
  t196 = (v6896 ^ v6874)
  t197 = (v6912 ^ v6910)
  t198 = (v6914 * v6910)
  t199 = (v6925 >> 0x3c)
  t200 = (v6934 >> 0x20)
  t201 = (v6936 >> (zext<64>(extract<7:0>(v6927)) & 0x3f))
  t202 = (v6903 * v6861)
  t203 = (v6943 ^ v6921)
  t204 = (v6954 * v6910)
  t205 = (v6950 ^ v6961)
  t206 = (v6974 ^ v6972)
  t207 = (v6976 * v6972)
  t208 = (v6987 >> 0x3c)
  t209 = (v6996 >> 0x20)
  t210 = (v6998 >> (zext<64>(extract<7:0>(v6989)) & 0x3f))
  t211 = (v7012 ^ v6965)
  t212 = (v7005 ^ v6983)
  t213 = (v7021 * v6972)
  t214 = (v7028 ^ v6961)
  t215 = (v7039 ^ v7032)
  t216 = (v6835 + v7074)
  t217 = (v7041 | v7014)
  t218 = concat(extract<63:8>(v7086), ((v7091 == 1) ? 0x1 : 0x0))
  t219 = concat(extract<63:8>(v7086), (((v7091 == 1) ? 0x1 : 0x0) & 0x1))
  t220 = (v7104 ^ v7102)
  t221 = (v7106 * v7102)
  t222 = (v7117 >> 0x3c)
  t223 = (v7126 >> 0x20)
  t224 = (v7128 >> (zext<64>(extract<7:0>(v7119)) & 0x3f))
  t225 = (v7135 ^ v7113)
  t226 = (v7142 * v7102)
  t227 = (v7149 ^ v6961)
  t228 = concat(0x0, ((v7168 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7175)
  t230 = zext<?>(v7178)
  t231 = (v6863 ^ v7186)
  t232 = (v7188 * v7186)
  t233 = (v7199 >> 0x3c)
  t234 = (v7208 >> 0x20)
  t235 = (v7210 >> (zext<64>(extract<7:0>(v7201)) & 0x3f))
  t236 = (v7217 ^ v7195)
  t237 = (v7224 * v7186)
  t238 = (v7231 ^ v6961)
  t239 = (v7253 - v5774)
  t240 = (v7255 - v6079)
  t241 = (v7263 - v6229)
  t242 = (v7271 - v6681)
  t243 = (v7279 - v6827)
  t244 = (v7287 - v7074)
  t245 = (v7303 + v7295)
  t246 = (v7305 * v7179)
  t247 = (v7341 + v7078)
  t248 = (v7368 - v7370)
  t249 = (v7392 * v7370)
  t250 = (v7366 - v7388)
  t251 = (v7372 + v3014)
  t252 = (v7406 - v7388)
  t253 = (v7388 + v7370)
  t254 = (v7430 + v7398)
  t255 = (v7479 | v6711)
  t256 = (v7472 | v7481)
  t257 = (v7506 * v7499)
  t258 = (v7454 - v7508)
  t259 = (v7446 - v7508)
  t260 = (v7462 + v7508)
  t261 = (v7520 - v7538)
  t262 = (v7528 + v7538)
  t263 = (v7558 + v7550)
  t264 = (v7542 * v7179)
  t265 = (v7560 + v7568)
  t266 = (v7580 & v7582)
  t267 = (v7584 + v7584)
  t268 = (v7599 + v7582)
  t269 = (v7601 - v7591)
  t270 = (v7619 & v7621)
  t271 = (v7609 & v7621)
  t272 = (v7637 >> 0x26)
  t273 = (v7646 >> 0x25)
  t274 = zext<?>(v7655)
  t275 = zext<?>(v7671)
  t276 = (v7611 & v7621)
  t277 = zext<?>(v7695)
  t278 = zext<?>(v7704)
  t279 = (v7705 << 0x26)
  t280 = (v7713 | v7680)
  t281 = (v7582 - v7720)
  t282 = (v7776 * v7747)
  t283 = (v7784 - v7720)
  t284 = (v7720 + v7778)
  t285 = (v7786 - v7778)
  t286 = (v7747 - v7778)
  t287 = (v7794 + v7820)
  t288 = (v7810 - v7820)
  t289 = (v7832 * v7179)
  t290 = (v7840 + v7824)
  t291 = (v7852 | v6499)
  t292 = (v7782 - v7867)
  t293 = (v7877 | v7818)
  t294 = concat(extract<63:8>(v7656), 0x0)
  t295 = (v7854 | v6579)
  t296 = concat(extract<63:8>(v7572), ((v7900 == 0) ? 0x1 : 0x0))
  t297 = concat(extract<63:8>(v7572), (((v7900 == 0) ? 0x1 : 0x0) & 0x2c))
  t298 = zext<?>(v7954)
  t299 = (v7955 | v7879)
  t300 = (v7957 * v7869)
  t301 = (v7964 + v7867)
  t302 = (v8060 * v8052)
  t303 = (v8068 - v8062)
  t304 = (v8052 - v8062)
  t305 = (v8076 + v8094)
  t306 = (v8086 - v8094)
  t307 = (v8106 * v7179)
  t308 = (v8125 + v8098)
  t309 = (v8179 * v8171)
  t310 = (v8152 + v8181)
  t311 = (v8193 - v8185)
  t312 = (v8195 + v8169)
  t313 = (v8171 - v8181)
  t314 = (v8211 - v8219)
  t315 = (v8219 + v8185)
  t316 = (v8239 + v8231)
  t317 = (v8223 * v7179)
  t318 = (v8241 + v8249)
  t319 = (v8272 - v3185)
  t320 = (v8282 + v8274)
  t321 = (v7769 * v8307)
  t322 = (v8339 - v8326)
  t323 = (v8355 + v8347)
  t324 = (v8383 + v8367)
  t325 = (v8385 - v8379)
  t326 = (v8401 + v8393)
  t327 = (v8403 * v8411)
  t328 = (v8411 | v8377)
  t329 = (v8467 * v8417)
  t330 = (v8479 | v8481)
  t331 = (v8457 - v8475)
  t332 = (v8498 + v8490)
  t333 = (v8500 * v8483)
  t334 = (v8490 - v8508)
  t335 = (v8524 + v8516)
  t336 = (v8552 | v8561)
  t337 = (v8563 | v7481)
  t338 = (v8584 * v8284)
  t339 = (v8591 + v3206)
  t340 = (v8626 - v8326)
  t341 = (v8618 + v8512)
  t342 = (v8628 - v8512)
  t343 = (v8644 * v8561)
  t344 = (v8652 + v8636)
  t345 = (v8718 * v8417)
  t346 = (v8730 + v8677)
  t347 = (v8740 - v8726)
  t348 = (v8758 + v8756)
  t349 = (v8776 + v8768)
  t350 = (v8760 * v8561)
  t351 = (v8778 + v8786)
  t352 = (v8819 + v8413)
  t353 = (v8516 - v8534)
  t354 = (v8854 + v8862)
  t355 = (v8864 * v8561)
  t356 = (v8884 + v8475)
  t357 = (v8892 + v8508)
  t358 = (v8900 + v8534)
  t359 = (v8908 + v8872)
  t360 = (v8924 + v8916)
  t361 = (v8926 + v7345)
  t362 = extract<63:56>(v2048)
  t363 = extract<55:48>(v2048)
  t364 = extract<47:40>(v2048)
  t365 = extract<39:32>(v2048)
  t366 = extract<31:24>(v2048)
  t367 = extract<23:16>(v2048)
  t368 = extract<15:8>(v2048)
  t369 = extract<63:56>(v2050)
  t370 = extract<55:48>(v2050)
  t371 = extract<47:40>(v2050)
  t372 = extract<39:32>(v2050)
  t373 = extract<31:24>(v2050)
  t374 = extract<23:16>(v2050)
  t375 = extract<15:8>(v2050)
  t376 = extract<63:56>(v2054)
  t377 = extract<55:48>(v2054)
  t378 = extract<47:40>(v2054)
  t379 = extract<39:32>(v2054)
  t380 = extract<31:24>(v2054)
  t381 = extract<23:16>(v2054)
  t382 = extract<15:8>(v2054)
  t383 = extract<63:56>(v2058)
  t384 = extract<55:48>(v2058)
  t385 = extract<47:40>(v2058)
  t386 = extract<39:32>(v2058)
  t387 = extract<31:24>(v2058)
  t388 = extract<23:16>(v2058)
  t389 = extract<15:8>(v2058)
  t390 = extract<63:56>(v2056)
  t391 = extract<55:48>(v2056)
  t392 = extract<47:40>(v2056)
  t393 = extract<39:32>(v2056)
  t394 = extract<31:24>(v2056)
  t395 = extract<23:16>(v2056)
  t396 = extract<15:8>(v2056)
  t397 = extract<63:56>(v2051)
  t398 = extract<55:48>(v2051)
  t399 = extract<47:40>(v2051)
  t400 = extract<39:32>(v2051)
  t401 = extract<31:24>(v2051)
  t402 = extract<23:16>(v2051)
  t403 = extract<15:8>(v2051)
  t404 = extract<63:56>(v2053)
  t405 = extract<55:48>(v2053)
  t406 = extract<47:40>(v2053)
  t407 = extract<39:32>(v2053)
  t408 = extract<31:24>(v2053)
  t409 = extract<23:16>(v2053)
  t410 = extract<15:8>(v2053)
  t411 = extract<63:56>(v2055)
  t412 = extract<55:48>(v2055)
  t413 = extract<47:40>(v2055)
  t414 = extract<39:32>(v2055)
  t415 = extract<31:24>(v2055)
  t416 = extract<23:16>(v2055)
  t417 = extract<15:8>(v2055)
  t418 = extract<63:56>(v2057)
  t419 = extract<55:48>(v2057)
  t420 = extract<47:40>(v2057)
  t421 = extract<39:32>(v2057)
  t422 = extract<31:24>(v2057)
  t423 = extract<23:16>(v2057)
  t424 = extract<15:8>(v2057)
  t425 = extract<63:56>(v2403)
  t426 = extract<55:48>(v2403)
  t427 = extract<47:40>(v2403)
  t428 = extract<39:32>(v2403)
  t429 = extract<31:24>(v2403)
  t430 = extract<23:16>(v2403)
  t431 = extract<15:8>(v2403)
  t432 = extract<63:56>(v2059)
  t433 = extract<55:48>(v2059)
  t434 = extract<47:40>(v2059)
  t435 = extract<39:32>(v2059)
  t436 = extract<31:24>(v2059)
  t437 = extract<23:16>(v2059)
  t438 = extract<15:8>(v2059)
  t439 = extract<63:56>(v2049)
  t440 = extract<55:48>(v2049)
  t441 = extract<47:40>(v2049)
  t442 = extract<39:32>(v2049)
  t443 = extract<31:24>(v2049)
  t444 = extract<23:16>(v2049)
  t445 = extract<15:8>(v2049)
  t446 = extract<63:56>(v2818)
  t447 = extract<55:48>(v2818)
  t448 = extract<47:40>(v2818)
  t449 = extract<39:32>(v2818)
  t450 = extract<31:24>(v2818)
  t451 = extract<23:16>(v2818)
  t452 = extract<15:8>(v2818)
  t453 = extract<63:56>(v2831)
  t454 = extract<55:48>(v2831)
  t455 = extract<47:40>(v2831)
  t456 = extract<39:32>(v2831)
  t457 = extract<31:24>(v2831)
  t458 = extract<23:16>(v2831)
  t459 = extract<15:8>(v2831)
  t460 = extract<63:56>(v2844)
  t461 = extract<55:48>(v2844)
  t462 = extract<47:40>(v2844)
  t463 = extract<39:32>(v2844)
  t464 = extract<31:24>(v2844)
  t465 = extract<23:16>(v2844)
  t466 = extract<15:8>(v2844)
  t467 = extract<63:56>(v2986)
  t468 = extract<55:48>(v2986)
  t469 = extract<47:40>(v2986)
  t470 = extract<39:32>(v2986)
  t471 = extract<31:24>(v2986)
  t472 = extract<23:16>(v2986)
  t473 = extract<15:8>(v2986)
  t474 = extract<63:56>(v3014)
  t475 = extract<55:48>(v3014)
  t476 = extract<47:40>(v3014)
  t477 = extract<39:32>(v3014)
  t478 = extract<31:24>(v3014)
  t479 = extract<23:16>(v3014)
  t480 = extract<15:8>(v3014)
  t481 = extract<63:56>(v3027)
  t482 = extract<55:48>(v3027)
  t483 = extract<47:40>(v3027)
  t484 = extract<39:32>(v3027)
  t485 = extract<31:24>(v3027)
  t486 = extract<23:16>(v3027)
  t487 = extract<15:8>(v3027)
  t488 = extract<63:56>(v3040)
  t489 = extract<55:48>(v3040)
  t490 = extract<47:40>(v3040)
  t491 = extract<39:32>(v3040)
  t492 = extract<31:24>(v3040)
  t493 = extract<23:16>(v3040)
  t494 = extract<15:8>(v3040)
  t495 = extract<31:0>(v3792)
  t496 = (v3803 - 0x801081d9)
  t497 = (v3806 + 0xffffbae9)
  t498 = (v3876 - v3850)
  t499 = (extract<31:0>(v3834) + zext<?>(v3885))
  t500 = (v3891 + 0xffffffff)
  t501 = (v3935 - v3925)
  t502 = (v3908 + zext<?>(v3944))
  t503 = (v3952 >> 0x19)
  t504 = (v3961 & 0x1)
  t505 = (v3796 - v3785)
  t506 = (extract<31:0>(v3977) + zext<?>(v3986))
  t507 = (v3992 >> 0x19)
  t508 = (v4015 & 0x1)
  t509 = ((extract<7:0>(v4023) & (((v4309 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4023) & extract<7:0>(v3969)) ^ extract<7:0>(v3969))))) ^ (((v4309 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4023) & extract<7:0>(v3969)) ^ extract<7:0>(v3969)))))
  t510 = zext<?>(v4336)
  t511 = (v3815 * v4337)
  t512 = (0x801081d9 + v4340)
  t513 = (v4347 + 0x4517)
  t514 = extract<15:8>(v4356)
  t515 = extract<15:0>(v4356)
  t516 = (extract<31:0>(v3792) + 0x70004)
  t517 = (v4413 * v4337)
  t518 = (v4422 + 0xfffffffe)
  t519 = extract<15:8>(v4457)
  t520 = extract<15:0>(v4457)
  t521 = (extract<31:0>(v6109) & 0x1)
  t522 = extract<63:56>(v6112)
  t523 = extract<55:48>(v6112)
  t524 = extract<47:40>(v6112)
  t525 = extract<39:32>(v6112)
  t526 = extract<31:24>(v6111)
  t527 = extract<23:16>(v6111)
  t528 = extract<15:8>(v6111)
  t529 = extract<63:56>(v6183)
  t530 = extract<55:48>(v6183)
  t531 = extract<47:40>(v6183)
  t532 = extract<39:32>(v6183)
  t533 = extract<31:24>(v6183)
  t534 = extract<23:16>(v6183)
  t535 = extract<15:8>(v6183)
  t536 = extract<63:56>(v6229)
  t537 = extract<55:48>(v6229)
  t538 = extract<47:40>(v6229)
  t539 = extract<39:32>(v6229)
  t540 = extract<31:24>(v6229)
  t541 = extract<23:16>(v6229)
  t542 = extract<15:8>(v6229)
  t543 = extract<63:56>(v6258)
  t544 = extract<55:48>(v6258)
  t545 = extract<47:40>(v6258)
  t546 = extract<39:32>(v6258)
  t547 = extract<31:24>(v6258)
  t548 = extract<23:16>(v6258)
  t549 = extract<15:8>(v6258)
  t550 = extract<63:56>(v6499)
  t551 = extract<55:48>(v6499)
  t552 = extract<47:40>(v6499)
  t553 = extract<39:32>(v6499)
  t554 = extract<31:24>(v6499)
  t555 = extract<23:16>(v6499)
  t556 = extract<15:8>(v6499)
  t557 = extract<63:56>(v6579)
  t558 = extract<55:48>(v6579)
  t559 = extract<47:40>(v6579)
  t560 = extract<39:32>(v6579)
  t561 = extract<31:24>(v6579)
  t562 = extract<23:16>(v6579)
  t563 = extract<15:8>(v6579)
  t564 = extract<63:56>(v6619)
  t565 = extract<55:48>(v6619)
  t566 = extract<47:40>(v6619)
  t567 = extract<39:32>(v6619)
  t568 = extract<31:24>(v6619)
  t569 = extract<23:16>(v6619)
  t570 = extract<15:8>(v6619)
  t571 = (0x1 & extract<31:0>(v6708))
  t572 = extract<63:56>(v6711)
  t573 = extract<55:48>(v6711)
  t574 = extract<47:40>(v6711)
  t575 = extract<39:32>(v6711)
  t576 = extract<31:24>(v6710)
  t577 = extract<23:16>(v6710)
  t578 = extract<15:8>(v6710)
  t579 = (v7153 - v7160)
  t580 = (((v7091 == 1) ? 0x1 : 0x0) & 0x1)
  t581 = zext<?>(v7174)
  t582 = (extract<31:0>(v7172) & v7175)
  t583 = extract<63:56>(v7235)
  t584 = extract<55:48>(v7235)
  t585 = extract<47:40>(v7235)
  t586 = extract<39:32>(v7235)
  t587 = extract<31:24>(v7235)
  t588 = extract<23:16>(v7235)
  t589 = extract<15:8>(v7235)
  t590 = extract<63:56>(v7345)
  t591 = extract<55:48>(v7345)
  t592 = extract<47:40>(v7345)
  t593 = extract<39:32>(v7345)
  t594 = extract<31:24>(v7345)
  t595 = extract<23:16>(v7345)
  t596 = extract<15:8>(v7345)
  t597 = extract<63:56>(v7481)
  t598 = extract<55:48>(v7481)
  t599 = extract<47:40>(v7481)
  t600 = extract<39:32>(v7481)
  t601 = extract<31:24>(v7481)
  t602 = extract<23:16>(v7481)
  t603 = extract<15:8>(v7481)
  t604 = (extract<31:0>(v7648) & 0x227d19b)
  t605 = (v7630 - v7623)
  t606 = (extract<31:0>(v7639) + zext<?>(v7665))
  t607 = (v7630 - v7680)
  t608 = (v7671 - (v7655 + zext<?>(v7689)))
  t609 = (v7695 + 0x113e8cd)
  t610 = extract<63:56>(v7353)
  t611 = extract<55:48>(v7353)
  t612 = extract<47:40>(v7353)
  t613 = extract<39:32>(v7353)
  t614 = extract<31:24>(v7353)
  t615 = extract<23:16>(v7353)
  t616 = extract<15:8>(v7353)
  t617 = extract<63:56>(v7572)
  t618 = extract<55:48>(v7572)
  t619 = extract<47:40>(v7572)
  t620 = extract<39:32>(v7572)
  t621 = extract<31:24>(v7572)
  t622 = extract<23:16>(v7572)
  t623 = extract<15:8>(v7572)
  t624 = extract<63:56>(v7844)
  t625 = extract<55:48>(v7844)
  t626 = extract<47:40>(v7844)
  t627 = extract<39:32>(v7844)
  t628 = extract<31:24>(v7844)
  t629 = extract<23:16>(v7844)
  t630 = extract<15:8>(v7844)
  t631 = (((v7900 == 0) ? 0x1 : 0x0) & 0x2c)
  t632 = zext<?>(v7953)
  t633 = extract<63:56>(v7968)
  t634 = extract<55:48>(v7968)
  t635 = extract<47:40>(v7968)
  t636 = extract<39:32>(v7968)
  t637 = extract<31:24>(v7968)
  t638 = extract<23:16>(v7968)
  t639 = extract<15:8>(v7968)
  t640 = extract<63:56>(v7179)
  t641 = extract<55:48>(v7179)
  t642 = extract<47:40>(v7179)
  t643 = extract<39:32>(v7179)
  t644 = extract<31:24>(v7178)
  t645 = extract<23:16>(v7178)
  t646 = extract<15:8>(v7178)
  t647 = extract<63:56>(v8129)
  t648 = extract<55:48>(v8129)
  t649 = extract<47:40>(v8129)
  t650 = extract<39:32>(v8129)
  t651 = extract<31:24>(v8129)
  t652 = extract<23:16>(v8129)
  t653 = extract<15:8>(v8129)
  t654 = extract<63:56>(v8253)
  t655 = extract<55:48>(v8253)
  t656 = extract<47:40>(v8253)
  t657 = extract<39:32>(v8253)
  t658 = extract<31:24>(v8253)
  t659 = extract<23:16>(v8253)
  t660 = extract<15:8>(v8253)
  t661 = extract<63:56>(v8284)
  t662 = extract<55:48>(v8284)
  t663 = extract<47:40>(v8284)
  t664 = extract<39:32>(v8284)
  t665 = extract<31:24>(v8284)
  t666 = extract<23:16>(v8284)
  t667 = extract<15:8>(v8284)
  t668 = extract<63:56>(v8307)
  t669 = extract<55:48>(v8307)
  t670 = extract<47:40>(v8307)
  t671 = extract<39:32>(v8307)
  t672 = extract<31:24>(v8307)
  t673 = extract<23:16>(v8307)
  t674 = extract<15:8>(v8307)
  t675 = extract<63:56>(v8595)
  t676 = extract<55:48>(v8595)
  t677 = extract<47:40>(v8595)
  t678 = extract<39:32>(v8595)
  t679 = extract<31:24>(v8595)
  t680 = extract<23:16>(v8595)
  t681 = extract<15:8>(v8595)
  t682 = extract<63:56>(v8656)
  t683 = extract<55:48>(v8656)
  t684 = extract<47:40>(v8656)
  t685 = extract<39:32>(v8656)
  t686 = extract<31:24>(v8656)
  t687 = extract<23:16>(v8656)
  t688 = extract<15:8>(v8656)
  t689 = extract<63:56>(v8790)
  t690 = extract<55:48>(v8790)
  t691 = extract<47:40>(v8790)
  t692 = extract<39:32>(v8790)
  t693 = extract<31:24>(v8790)
  t694 = extract<23:16>(v8790)
  t695 = extract<15:8>(v8790)
  t696 = extract<63:56>(v8827)
  t697 = extract<55:48>(v8827)
  t698 = extract<47:40>(v8827)
  t699 = extract<39:32>(v8827)
  t700 = extract<31:24>(v8827)
  t701 = extract<23:16>(v8827)
  t702 = extract<15:8>(v8827)
  t703 = extract<7:0>(v9000)
  t704 = (0x2 * extract<7:0>(v9000))
  t705 = (0x3 * extract<7:0>(v9000))
  t706 = (0x4 * extract<7:0>(v9000))
  t707 = (0x5 * extract<7:0>(v9000))
  t708 = (0x6 * extract<7:0>(v9000))
  t709 = (0x7 * extract<7:0>(v9000))
  t710 = (0x8 * extract<7:0>(v9000))
  t711 = (0x9 * extract<7:0>(v9000))
  t712 = (0xa * extract<7:0>(v9000))
  t713 = (0xb * extract<7:0>(v9000))
  t714 = (0xc * extract<7:0>(v9000))
  t715 = (0xd * extract<7:0>(v9000))
  t716 = (0xe * extract<7:0>(v9000))
  t717 = (0xf * extract<7:0>(v9000))
  t718 = (0x10 * extract<7:0>(v9000))
  t719 = (0x11 * extract<7:0>(v9000))
  t720 = (0x12 * extract<7:0>(v9000))
  t721 = (0x13 * extract<7:0>(v9000))
  t722 = (0x14 * extract<7:0>(v9000))
  t723 = (0x15 * extract<7:0>(v9000))
  t724 = (0x16 * extract<7:0>(v9000))
  t725 = (0x17 * extract<7:0>(v9000))
  t726 = (0x18 * extract<7:0>(v9000))
  t727 = (0x19 * extract<7:0>(v9000))
  t728 = (0x1a * extract<7:0>(v9000))
  t729 = (0x1b * extract<7:0>(v9000))
  t730 = (0x1c * extract<7:0>(v9000))
  t731 = (0x1d * extract<7:0>(v9000))
  t732 = (0x1e * extract<7:0>(v9000))
  t733 = (0x1f * extract<7:0>(v9000))
  t734 = (0x20 * extract<7:0>(v9000))
  t735 = (0x21 * extract<7:0>(v9000))
  t736 = (0x22 * extract<7:0>(v9000))
  t737 = (0x23 * extract<7:0>(v9000))
  t738 = (0x24 * extract<7:0>(v9000))
  t739 = (0x25 * extract<7:0>(v9000))
  t740 = (0x26 * extract<7:0>(v9000))
  t741 = (0x27 * extract<7:0>(v9000))
  t742 = (0x28 * extract<7:0>(v9000))
  t743 = (0x29 * extract<7:0>(v9000))
  t744 = (0x2a * extract<7:0>(v9000))
  t745 = (0x2b * extract<7:0>(v9000))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023170e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a3178b: mov rbp, rsp
    rbp = v2783;

    // 0x140a31795: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a317a0: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140a317ac: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140a317b8: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140a317c7: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x140a317dd: imul rdi, rdx
    rdi = t1;

    // 0x140a31810: imul r14, rdx
    r14 = t2;

    // 0x140a31814: lea rcx, [r14 + rbp]
    rcx = t3;

    // 0x140a31818: add rcx, -0x140
    rcx = t4;

    // 0x140a3181f: sub rcx, rax
    rcx = t5;

    // 0x140a3182c: add rdx, rcx
    rdx = t6;

    // 0x140a3182f: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140a3183b: imul rdx, r8
    rdx = v2932;

    // 0x140a3183f: add rax, rdi
    rax = t7;

    // 0x140a31842: add rax, rdx
    rax = t8;

    // 0x140a31845: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140a31851: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140a31860: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x140a31874: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140a31880: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140a3188f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140a3189e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140a318c5: mov r8, rax
    r8 = v3068;

    // 0x140a318c8: mov rsi, rax
    rsi = v3068;

    // 0x140a318cb: xor r8, rdx
    r8 = v3070;

    // 0x140a318d2: mov rcx, r8
    rcx = v3083;

    // 0x140a318d9: mov rax, r8
    rax = v3083;

    // 0x140a318f0: mov r9, rsi
    r9 = v3074;

    // 0x140a318f3: mov r10, rsi
    r10 = v3074;

    // 0x140a318f6: xor r9, r8
    r9 = v3119;

    // 0x140a318fd: mov rcx, r9
    rcx = v3132;

    // 0x140a31904: mov rsi, r9
    rsi = v3132;

    // 0x140a3190b: shr rsi, cl
    rsi = v3147;

    // 0x140a3194b: mov r13, rcx
    r13 = v3206;

    // 0x140a31977: mov r8, r10
    r8 = v3123;

    // 0x140a3197a: xor r8, rax
    r8 = v3273;

    // 0x140a31981: mov rcx, r8
    rcx = v3284;

    // 0x140a31988: mov r9, r8
    r9 = v3284;

    // 0x140a319bb: or rcx, rdx
    rcx = v3253;

    // 0x140a319cb: mov r8, r10
    r8 = v3123;

    // 0x140a319ce: xor r8, rdx
    r8 = v3387;

    // 0x140a319d5: mov rcx, r8
    rcx = v3398;

    // 0x140a319dc: mov r9, r8
    r9 = v3398;

    // 0x140a31a44: mov r8, r10
    r8 = v3123;

    // 0x140a31a47: xor r8, rdx
    r8 = v3527;

    // 0x140a31a4e: mov rcx, r8
    rcx = v3549;

    // 0x140a31a55: mov rax, r8
    rax = v3549;

    // 0x140a31a6a: add r9, rdi
    r9 = v2863;

    // 0x140a31a7e: mov rdi, r10
    rdi = v3123;

    // 0x140a31a81: xor rdi, rdx
    rdi = v3612;

    // 0x140a31a88: mov rcx, rdi
    rcx = v3623;

    // 0x140a31a8f: mov r8, rdi
    r8 = v3623;

    // 0x140a31aca: mov rdx, r13
    rdx = v3229;

    // 0x140a31acd: imul rdx, rsi
    rdx = v3699;

    // 0x140a31ae9: mov r12, r13
    r12 = v3709;

    // 0x140a31af6: imul r12, qword ptr [rbp - 8]
    r12 = v3730;

    // 0x140a31b12: mov r8, rcx
    r8 = v3681;

    // 0x140a31b18: lea r15, [rcx + r9]
    r15 = t9;

    // 0x140a31b1c: mov r10, r15
    r10 = v3792;

    // 0x140a31b1f: and r10, r11
    r10 = t10;

    // 0x140a31b22: mov edi, r15d
    rdi = t11;

    // 0x140a31b25: sub edi, edx
    rdi = t12;

    // 0x140a31b27: add edi, 0xffffbae9
    rdi = t13;

    // 0x140a31b2d: add r14, rbx
    r14 = v2908;

    // 0x140a31b30: mov rbx, r14
    rbx = v3824;

    // 0x140a31b33: shr rbx, 0x26
    rbx = t14;

    // 0x140a31b3a: mov rsi, r14
    rsi = v3824;

    // 0x140a31b3d: and rsi, r11
    rsi = t15;

    // 0x140a31b40: mov rdx, r11
    rdx = v3781;

    // 0x140a31b43: sub r14, rcx
    r14 = t16;

    // 0x140a31b4a: mov r11, r14
    r11 = v3859;

    // 0x140a31b4d: and r11, rdx
    r11 = t17;

    // 0x140a31b53: adc ebx, 0
    rbx = t18;

    // 0x140a31b5a: adc ebx, -1
    rbx = t19;

    // 0x140a31b5d: sub ebx, ecx
    rbx = t19;

    // 0x140a31b64: add r14, rax
    r14 = t20;

    // 0x140a31b67: and r14, rdx
    r14 = t21;

    // 0x140a31b6d: mov eax, ebx
    rax = t19;

    // 0x140a31b6f: adc eax, 0
    rax = t22;

    // 0x140a31b72: shr eax, 0x19
    rax = t23;

    // 0x140a31b75: and eax, 1
    rax = t24;

    // 0x140a31b78: shr r9, 0x26
    r9 = t25;

    // 0x140a31b7f: adc r9d, ecx
    r9 = t26;

    // 0x140a31b82: shl rbx, 0x26
    rbx = t27;

    // 0x140a31b86: or rbx, r11
    rbx = t28;

    // 0x140a31b89: shr r9d, 0x19
    r9 = t29;

    // 0x140a31b8d: and r9d, 1
    r9 = t30;

    // 0x140a31b91: mov esi, r9d
    rsi = t30;

    // 0x140a31b94: and sil, al
    rsi = t31;

    // 0x140a31ba1: mov r10, rbx
    r10 = v4008;

    // 0x140a31ba4: xor r10, r8
    r10 = t32;

    // 0x140a31ba7: imul r10, r8
    r10 = t33;

    // 0x140a31bab: mov rcx, r10
    rcx = v4051;

    // 0x140a31bae: shr rcx, 0x3c
    rcx = t34;

    // 0x140a31bb2: mov r11, r10
    r11 = v4051;

    // 0x140a31bb5: shr r11, 0x20
    r11 = t35;

    // 0x140a31bb9: shr r11, cl
    r11 = t36;

    // 0x140a31bbc: xor sil, al
    rsi = t37;

    // 0x140a31bbf: xor r11, r10
    r11 = t38;

    // 0x140a31bc2: imul r11, r8
    r11 = t39;

    // 0x140a31bd0: mov r8, rbx
    r8 = v4008;

    // 0x140a31bd3: xor r8, rax
    r8 = t40;

    // 0x140a31bd6: imul r8, rax
    r8 = t41;

    // 0x140a31bda: mov rcx, r8
    rcx = v4109;

    // 0x140a31bdd: shr rcx, 0x3c
    rcx = t42;

    // 0x140a31be1: mov r10, r8
    r10 = v4109;

    // 0x140a31be4: shr r10, 0x20
    r10 = t43;

    // 0x140a31be8: shr r10, cl
    r10 = t44;

    // 0x140a31beb: xor r10, r8
    r10 = t45;

    // 0x140a31bee: imul r10, rax
    r10 = t46;

    // 0x140a31bf2: xor r10, r11
    r10 = t47;

    // 0x140a31bff: xor rax, r10
    rax = t48;

    // 0x140a31c0c: mov r10, rbx
    r10 = v4008;

    // 0x140a31c0f: xor r10, r8
    r10 = t49;

    // 0x140a31c12: imul r10, r8
    r10 = t50;

    // 0x140a31c16: mov rcx, r10
    rcx = v4176;

    // 0x140a31c19: shr rcx, 0x3c
    rcx = t51;

    // 0x140a31c1d: mov r14, r10
    r14 = v4176;

    // 0x140a31c20: shr r14, 0x20
    r14 = t52;

    // 0x140a31c24: shr r14, cl
    r14 = t53;

    // 0x140a31c27: xor r14, r10
    r14 = t54;

    // 0x140a31c2a: imul r14, r8
    r14 = t55;

    // 0x140a31c2e: xor r14, r11
    r14 = t56;

    // 0x140a31c3b: xor r8, r14
    r8 = t57;

    // 0x140a31c48: xor rbx, r10
    rbx = t58;

    // 0x140a31c4b: imul rbx, r10
    rbx = t59;

    // 0x140a31c4f: mov rcx, rbx
    rcx = v4241;

    // 0x140a31c52: shr rcx, 0x3c
    rcx = t60;

    // 0x140a31c56: mov r14, rbx
    r14 = v4241;

    // 0x140a31c59: shr r14, 0x20
    r14 = t61;

    // 0x140a31c5d: shr r14, cl
    r14 = t62;

    // 0x140a31c60: or r8, rax
    r8 = t63;

    // 0x140a31c63: xor r14, rbx
    r14 = t64;

    // 0x140a31c66: imul r14, r10
    r14 = t65;

    // 0x140a31c6a: xor r14, r11
    r14 = t66;

    // 0x140a31c77: xor rax, r14
    rax = t67;

    // 0x140a31c7a: or rax, r8
    rax = t68;

    // 0x140a31c7d: not sil
    rsi = t69;

    // 0x140a31c80: setne al
    rax = t70;

    // 0x140a31c83: and al, sil
    rax = t71;

    // 0x140a31c86: and r9b, al
    r9 = t72;

    // 0x140a31c89: xor r9b, al
    r9 = t73;

    // 0x140a31c8c: movzx eax, r9b
    rax = t74;

    // 0x140a31c90: imul edi, eax
    rdi = t75;

    // 0x140a31c93: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3763;

    // 0x140a31c97: add ecx, edi
    rcx = t76;

    // 0x140a31c99: add ecx, 0x4517
    rcx = t77;

    // 0x140a31c9f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3738;

    // 0x140a31ca8: mov r8, qword ptr [rbp - 0x10]
    r8 = v2940;

    // 0x140a31cc0: mov r10, qword ptr [rbp - 0x20]
    r10 = v2857;

    // 0x140a31cd7: add r15d, 0x70004
    r15 = t78;

    // 0x140a31cde: imul r15d, eax
    r15 = t79;

    // 0x140a31ce2: mov r9, qword ptr [rbp - 0x28]
    r9 = v3479;

    // 0x140a31ce6: imul rsi, r9
    rsi = v4405;

    // 0x140a31cea: mov rax, r13
    rax = v3709;

    // 0x140a31cf3: mov r11, qword ptr [rbp - 8]
    r11 = v2893;

    // 0x140a31cf7: imul rax, r11
    rax = v4435;

    // 0x140a31cfb: add r15d, -2
    r15 = t80;

    // 0x140a31d21: mov rax, qword ptr [rbp - 0x60]
    rax = v2973;

    // 0x140a31d45: mov rbx, rdx
    rbx = v4527;

    // 0x140a31d65: mov rdi, rax
    rdi = v4556;

    // 0x140a31d85: mov rcx, r9
    rcx = v4427;

    // 0x140a31d88: imul rsi, r9
    rsi = v4490;

    // 0x140a31d8c: mov r9, r13
    r9 = v3709;

    // 0x140a31d95: mov rdx, r11
    rdx = v4451;

    // 0x140a31d98: imul r9, r11
    r9 = v4601;

    // 0x140a31d9c: imul rbx, rcx
    rbx = v4535;

    // 0x140a31da0: mov r11, r13
    r11 = v3709;

    // 0x140a31dad: imul r11, rdx
    r11 = v4629;

    // 0x140a31db5: imul rdi, rcx
    rdi = v4564;

    // 0x140a31db9: mov r11, r13
    r11 = v3709;

    // 0x140a31dc9: imul r11, rdx
    r11 = v4677;

    // 0x140a31dd1: imul rax, rcx
    rax = v4585;

    // 0x140a31dd5: mov rcx, r14
    rcx = v4374;

    // 0x140a31dde: imul r13, rdx
    r13 = v4733;

    // 0x140a31e2b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2999;

    // 0x140a31e32: mov rax, rdx
    rax = v4850;

    // 0x140a31e38: mov r14, rdx
    r14 = v4850;

    // 0x140a31e3b: mov r12, rdx
    r12 = v4850;

    // 0x140a31e4c: mov rcx, r11
    rcx = v4879;

    // 0x140a31e5a: add rcx, r10
    rcx = v4892;

    // 0x140a31e64: mov rdx, r15
    rdx = v4904;

    // 0x140a31e6b: add rdx, rcx
    rdx = v4896;

    // 0x140a31e88: mov r13, rdx
    r13 = v4917;

    // 0x140a31e8e: add r13, r13
    r13 = v4945;

    // 0x140a31e91: add rdx, r8
    rdx = v4941;

    // 0x140a31e94: mov rbx, rdx
    rbx = v4960;

    // 0x140a31e97: sub rdx, r13
    rdx = v4960;

    // 0x140a31eae: mov r13, r12
    r13 = v4863;

    // 0x140a31eb1: mov r14, r12
    r14 = v4863;

    // 0x140a31ecc: mov r8, qword ptr [rbp - 0x18]
    r8 = v4781;

    // 0x140a31ed0: mov rax, qword ptr [rbp - 0x10]
    rax = v4829;

    // 0x140a31ed4: imul rax, r8
    rax = v5049;

    // 0x140a31ef7: mov r12, rdi
    r12 = v4934;

    // 0x140a31f63: mov rcx, r12
    rcx = v5246;

    // 0x140a31f83: imul rsi, r8
    rsi = v5284;

    // 0x140a31f94: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3123;

    // 0x140a31f98: xor rdi, rax
    rdi = v5314;

    // 0x140a31f9f: mov rcx, rdi
    rcx = v5325;

    // 0x140a31fa6: mov rsi, rdi
    rsi = v5325;

    // 0x140a31fd2: mov r11, qword ptr [rbp - 0x50]
    r11 = v3001;

    // 0x140a31fd6: mov r8, r11
    r8 = v5384;

    // 0x140a31fd9: xor r8, rsi
    r8 = v5382;

    // 0x140a31fe0: mov rcx, r8
    rcx = v5395;

    // 0x140a31fe7: mov rdi, r8
    rdi = v5395;

    // 0x140a31fee: shr rdi, cl
    rdi = v5410;

    // 0x140a31ffb: mov r10, r11
    r10 = v5384;

    // 0x140a31ffe: xor r10, r9
    r10 = v5424;

    // 0x140a32005: mov rcx, r10
    rcx = v5435;

    // 0x140a3200c: mov rbx, r10
    rbx = v5435;

    // 0x140a3203e: mov r9, r11
    r9 = v5384;

    // 0x140a32041: xor r9, rsi
    r9 = v5502;

    // 0x140a32048: mov rcx, r9
    rcx = v5513;

    // 0x140a3204f: mov r10, r9
    r10 = v5513;

    // 0x140a32070: imul rax, qword ptr [rbp - 0x28]
    rax = v5374;

    // 0x140a32088: mov r9, r11
    r9 = v5384;

    // 0x140a3208b: xor r9, r8
    r9 = v5589;

    // 0x140a32092: mov rcx, r9
    rcx = v5600;

    // 0x140a32099: mov r10, r9
    r10 = v5600;

    // 0x140a320c4: mov r8, rcx
    r8 = v5661;

    // 0x140a320d5: mov r10, r11
    r10 = v5384;

    // 0x140a320d8: xor r10, rsi
    r10 = v5681;

    // 0x140a320df: mov rcx, r10
    rcx = v5692;

    // 0x140a320e6: mov r9, r10
    r9 = v5692;

    // 0x140a32101: mov rcx, r9
    rcx = v5732;

    // 0x140a32118: add r12, rax
    r12 = v5569;

    // 0x140a32125: mov rax, qword ptr [rbp - 0xa8]
    rax = v2831;

    // 0x140a3212c: mov r8, rax
    r8 = v5784;

    // 0x140a3212f: xor r8, rsi
    r8 = t81;

    // 0x140a32132: imul r8, rsi
    r8 = t82;

    // 0x140a32136: mov rcx, r8
    rcx = v5795;

    // 0x140a32139: shr rcx, 0x3c
    rcx = t83;

    // 0x140a3213d: mov rdi, r8
    rdi = v5795;

    // 0x140a32140: shr rdi, 0x20
    rdi = t84;

    // 0x140a32144: shr rdi, cl
    rdi = t85;

    // 0x140a32151: mov rbx, rax
    rbx = v5784;

    // 0x140a32154: mov r10, rax
    r10 = v5784;

    // 0x140a32157: xor rbx, r9
    rbx = t86;

    // 0x140a3215a: imul rbx, r9
    rbx = t87;

    // 0x140a3215e: mov rcx, rbx
    rcx = v5837;

    // 0x140a32161: shr rcx, 0x3c
    rcx = t88;

    // 0x140a32165: mov rax, rbx
    rax = v5837;

    // 0x140a32168: shr rax, 0x20
    rax = t89;

    // 0x140a3216c: shr rax, cl
    rax = t90;

    // 0x140a3216f: xor rdi, r8
    rdi = t91;

    // 0x140a32172: imul rdi, rsi
    rdi = t92;

    // 0x140a32176: xor rax, rbx
    rax = t93;

    // 0x140a32179: imul rax, r9
    rax = t94;

    // 0x140a3217d: xor rdi, rax
    rdi = t95;

    // 0x140a3218a: xor rsi, rdi
    rsi = t96;

    // 0x140a32197: mov r8, r10
    r8 = v5828;

    // 0x140a3219a: xor r8, rdi
    r8 = t97;

    // 0x140a3219d: imul r8, rdi
    r8 = t98;

    // 0x140a321a1: mov rcx, r8
    rcx = v5915;

    // 0x140a321a4: shr rcx, 0x3c
    rcx = t99;

    // 0x140a321a8: mov r9, r8
    r9 = v5915;

    // 0x140a321ab: shr r9, 0x20
    r9 = t100;

    // 0x140a321af: shr r9, cl
    r9 = t101;

    // 0x140a321b2: xor r9, r8
    r9 = t102;

    // 0x140a321b5: imul r9, rdi
    r9 = t103;

    // 0x140a321b9: xor r9, rax
    r9 = t104;

    // 0x140a321c6: xor rdi, r9
    rdi = t105;

    // 0x140a321d3: mov r9, r10
    r9 = v5828;

    // 0x140a321d6: xor r9, r8
    r9 = t106;

    // 0x140a321d9: imul r9, r8
    r9 = t107;

    // 0x140a321dd: mov rcx, r9
    rcx = v5982;

    // 0x140a321e0: shr rcx, 0x3c
    rcx = t108;

    // 0x140a321e4: mov rbx, r9
    rbx = v5982;

    // 0x140a321e7: shr rbx, 0x20
    rbx = t109;

    // 0x140a321eb: shr rbx, cl
    rbx = t110;

    // 0x140a321ee: or rdi, rsi
    rdi = t111;

    // 0x140a321f1: xor rbx, r9
    rbx = t112;

    // 0x140a321f4: imul rbx, r8
    rbx = t113;

    // 0x140a321f8: xor rbx, rax
    rbx = t114;

    // 0x140a32205: xor rcx, rbx
    rcx = t115;

    // 0x140a32208: mov r11, qword ptr [rbp - 0x20]
    r11 = v2857;

    // 0x140a3220f: mov r8, qword ptr [rbp - 8]
    r8 = v2893;

    // 0x140a32227: imul r13, rsi
    r13 = v6071;

    // 0x140a3222b: or rcx, rdi
    rcx = t116;

    // 0x140a3222e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4637;

    // 0x140a32232: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4656;

    // 0x140a32236: mov rcx, qword ptr [rsi + rcx]
    rcx = v5001;

    // 0x140a32243: sete cl
    rcx = t117;

    // 0x140a32246: and ecx, r8d
    rcx = t118;

    // 0x140a32249: mov r8, rcx
    r8 = v6112;

    // 0x140a3225a: mov rdi, r10
    rdi = v5828;

    // 0x140a3225d: xor rdi, rsi
    rdi = t119;

    // 0x140a32260: imul rdi, rsi
    rdi = t120;

    // 0x140a32264: mov rcx, rdi
    rcx = v6143;

    // 0x140a32267: shr rcx, 0x3c
    rcx = t121;

    // 0x140a3226b: mov r9, rdi
    r9 = v6143;

    // 0x140a3226e: shr r9, 0x20
    r9 = t122;

    // 0x140a32272: shr r9, cl
    r9 = t123;

    // 0x140a32275: xor r9, rdi
    r9 = t124;

    // 0x140a32278: imul r9, rsi
    r9 = t125;

    // 0x140a3227c: xor r9, rax
    r9 = t126;

    // 0x140a32286: mov rax, r9
    rax = v6183;

    // 0x140a32289: sub rax, r12
    rax = t127;

    // 0x140a3228c: sub rax, r13
    rax = t128;

    // 0x140a32299: add rcx, rax
    rcx = t129;

    // 0x140a3229c: imul rcx, r8
    rcx = t130;

    // 0x140a322a0: mov rax, qword ptr [rbp - 0xd8]
    rax = v2805;

    // 0x140a322aa: lea rsi, [rcx + r13]
    rsi = t131;

    // 0x140a322ae: mov r14, rcx
    r14 = v6229;

    // 0x140a322b8: add rax, rsi
    rax = t132;

    // 0x140a322df: mov rbx, r11
    rbx = v6045;

    // 0x140a322e6: mov r10, rdi
    r10 = v6310;

    // 0x140a322f3: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2844;

    // 0x140a322fa: mov r8, r9
    r8 = v6316;

    // 0x140a322fd: xor r8, rdi
    r8 = t133;

    // 0x140a32300: imul r8, rdi
    r8 = t134;

    // 0x140a32304: mov rcx, r8
    rcx = v6327;

    // 0x140a32307: shr rcx, 0x3c
    rcx = t135;

    // 0x140a3230b: mov rax, r8
    rax = v6327;

    // 0x140a3230e: shr rax, 0x20
    rax = t136;

    // 0x140a32312: shr rax, cl
    rax = t137;

    // 0x140a32315: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4685;

    // 0x140a3231c: mov r15, qword ptr [rbp - 0x78]
    r15 = v4704;

    // 0x140a32320: mov rcx, qword ptr [r15 + rcx]
    rcx = v5001;

    // 0x140a32328: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4745;

    // 0x140a3232c: mov r11, qword ptr [rbp - 0x10]
    r11 = v5051;

    // 0x140a32334: xor rax, r8
    rax = t138;

    // 0x140a32337: imul rax, rdi
    rax = t139;

    // 0x140a32345: mov r8, r9
    r8 = v6316;

    // 0x140a32348: mov r11, r9
    r11 = v6316;

    // 0x140a3234b: xor r8, rdx
    r8 = t140;

    // 0x140a3234e: imul r8, rdx
    r8 = t141;

    // 0x140a32352: mov rcx, r8
    rcx = v6412;

    // 0x140a32355: shr rcx, 0x3c
    rcx = t142;

    // 0x140a32359: mov rdi, r8
    rdi = v6412;

    // 0x140a3235c: shr rdi, 0x20
    rdi = t143;

    // 0x140a32360: shr rdi, cl
    rdi = t144;

    // 0x140a32363: xor rdi, r8
    rdi = t145;

    // 0x140a32366: imul rdi, rdx
    rdi = t146;

    // 0x140a3236a: xor rdi, rax
    rdi = t147;

    // 0x140a32377: xor r9, r8
    r9 = t148;

    // 0x140a3237a: imul r9, r8
    r9 = t149;

    // 0x140a3237e: mov rcx, r9
    rcx = v6468;

    // 0x140a32381: shr rcx, 0x3c
    rcx = t150;

    // 0x140a32385: mov rdx, r9
    rdx = v6468;

    // 0x140a32388: shr rdx, 0x20
    rdx = t151;

    // 0x140a3238c: shr rdx, cl
    rdx = t152;

    // 0x140a32399: xor rcx, rdi
    rcx = t153;

    // 0x140a3239c: mov r15, rcx
    r15 = v6499;

    // 0x140a323a3: xor rdx, r9
    rdx = t154;

    // 0x140a323a6: imul rdx, r8
    rdx = t155;

    // 0x140a323aa: xor rdx, rax
    rdx = t156;

    // 0x140a323b7: mov r8, r11
    r8 = v6403;

    // 0x140a323ba: xor r8, rdi
    r8 = t157;

    // 0x140a323bd: imul r8, rdi
    r8 = t158;

    // 0x140a323c1: mov rcx, r8
    rcx = v6548;

    // 0x140a323c4: shr rcx, 0x3c
    rcx = t159;

    // 0x140a323c8: mov r9, r8
    r9 = v6548;

    // 0x140a323cb: shr r9, 0x20
    r9 = t160;

    // 0x140a323cf: shr r9, cl
    r9 = t161;

    // 0x140a323dc: xor rcx, rdx
    rcx = t162;

    // 0x140a323df: mov rdx, rcx
    rdx = v6579;

    // 0x140a323e9: xor r9, r8
    r9 = t163;

    // 0x140a323ec: imul r9, rdi
    r9 = t164;

    // 0x140a323f0: xor r9, rax
    r9 = t165;

    // 0x140a323fd: xor rcx, r9
    rcx = t166;

    // 0x140a32400: mov r8, rcx
    r8 = v6619;

    // 0x140a32409: mov rdi, r10
    rdi = v6312;

    // 0x140a3240f: add rsi, r12
    rsi = t167;

    // 0x140a3241c: sub rbx, rsi
    rbx = t168;

    // 0x140a32426: imul rbx, rcx
    rbx = v6660;

    // 0x140a3242a: mov rcx, rdx
    rcx = v6586;

    // 0x140a3242d: or rcx, r15
    rcx = t169;

    // 0x140a32432: or rcx, r8
    rcx = t170;

    // 0x140a32435: sete dl
    rdx = t171;

    // 0x140a32438: and edi, edx
    rdi = t172;

    // 0x140a32448: xor r11, rdx
    r11 = t173;

    // 0x140a3244b: imul r11, rdx
    r11 = t174;

    // 0x140a3244f: mov rcx, r11
    rcx = v6738;

    // 0x140a32452: shr rcx, 0x3c
    rcx = t175;

    // 0x140a32456: mov r9, r11
    r9 = v6738;

    // 0x140a32459: shr r9, 0x20
    r9 = t176;

    // 0x140a3245d: shr r9, cl
    r9 = t177;

    // 0x140a32460: xor r9, r11
    r9 = t178;

    // 0x140a32463: imul r9, rdx
    r9 = t179;

    // 0x140a32467: xor r9, rax
    r9 = t180;

    // 0x140a3246a: sub r9, r12
    r9 = t181;

    // 0x140a3246d: sub r9, r13
    r9 = t182;

    // 0x140a32470: sub r9, r14
    r9 = t183;

    // 0x140a32473: sub r9, rbx
    r9 = t184;

    // 0x140a32480: add r11, r9
    r11 = t185;

    // 0x140a32483: imul r11, rdi
    r11 = t186;

    // 0x140a32487: lea rax, [rbx + r11]
    rax = t187;

    // 0x140a3248b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6258;

    // 0x140a3248f: add rdi, rax
    rdi = t188;

    // 0x140a32492: add rsi, rax
    rsi = t189;

    // 0x140a3249f: sub r8, rsi
    r8 = t190;

    // 0x140a324ac: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3027;

    // 0x140a324b3: mov rax, r14
    rax = v6863;

    // 0x140a324b6: xor rax, r9
    rax = t191;

    // 0x140a324b9: imul rax, r9
    rax = t192;

    // 0x140a324bd: mov rcx, rax
    rcx = v6874;

    // 0x140a324c0: shr rcx, 0x3c
    rcx = t193;

    // 0x140a324c4: mov rsi, rax
    rsi = v6874;

    // 0x140a324c7: shr rsi, 0x20
    rsi = t194;

    // 0x140a324cb: shr rsi, cl
    rsi = t195;

    // 0x140a324ce: xor rsi, rax
    rsi = t196;

    // 0x140a324db: mov rax, r14
    rax = v6863;

    // 0x140a324de: xor rax, r15
    rax = t197;

    // 0x140a324e1: imul rax, r15
    rax = t198;

    // 0x140a324e5: mov rcx, rax
    rcx = v6921;

    // 0x140a324e8: shr rcx, 0x3c
    rcx = t199;

    // 0x140a324ec: mov rdx, rax
    rdx = v6921;

    // 0x140a324ef: shr rdx, 0x20
    rdx = t200;

    // 0x140a324f3: shr rdx, cl
    rdx = t201;

    // 0x140a324f6: imul rsi, r9
    rsi = t202;

    // 0x140a324fa: xor rdx, rax
    rdx = t203;

    // 0x140a324fd: imul rdx, r15
    rdx = t204;

    // 0x140a32501: xor rsi, rdx
    rsi = t205;

    // 0x140a3250e: mov r9, r14
    r9 = v6863;

    // 0x140a32511: xor r9, rax
    r9 = t206;

    // 0x140a32514: imul r9, rax
    r9 = t207;

    // 0x140a32518: mov rcx, r9
    rcx = v6983;

    // 0x140a3251b: shr rcx, 0x3c
    rcx = t208;

    // 0x140a3251f: mov r15, r9
    r15 = v6983;

    // 0x140a32522: shr r15, 0x20
    r15 = t209;

    // 0x140a32526: shr r15, cl
    r15 = t210;

    // 0x140a32533: xor rcx, rsi
    rcx = t211;

    // 0x140a32536: xor r15, r9
    r15 = t212;

    // 0x140a32539: imul r15, rax
    r15 = t213;

    // 0x140a3253d: xor r15, rdx
    r15 = t214;

    // 0x140a3254a: xor rax, r15
    rax = t215;

    // 0x140a3254d: mov r9, qword ptr [rbp - 0x18]
    r9 = v4781;

    // 0x140a32554: mov r10, qword ptr [rbp - 0x20]
    r10 = v2857;

    // 0x140a32566: imul r8, rsi
    r8 = v6853;

    // 0x140a3256a: add rdi, r8
    rdi = t216;

    // 0x140a3256d: or rax, rcx
    rax = t217;

    // 0x140a32570: sete al
    rax = t218;

    // 0x140a32573: and al, r9b
    rax = t219;

    // 0x140a32580: mov r15, r14
    r15 = v6863;

    // 0x140a32583: xor r15, rsi
    r15 = t220;

    // 0x140a32586: imul r15, rsi
    r15 = t221;

    // 0x140a3258a: mov rcx, r15
    rcx = v7113;

    // 0x140a3258d: shr rcx, 0x3c
    rcx = t222;

    // 0x140a32591: mov r9, r15
    r9 = v7113;

    // 0x140a32594: shr r9, 0x20
    r9 = t223;

    // 0x140a32598: shr r9, cl
    r9 = t224;

    // 0x140a3259b: xor r9, r15
    r9 = t225;

    // 0x140a3259e: imul r9, rsi
    r9 = t226;

    // 0x140a325a2: xor r9, rdx
    r9 = t227;

    // 0x140a325b8: sete r15b
    r15 = t228;

    // 0x140a325bc: movzx eax, al
    rax = t229;

    // 0x140a325bf: and r15d, eax
    r15 = t230;

    // 0x140a325cc: xor r14, rax
    r14 = t231;

    // 0x140a325cf: imul r14, rax
    r14 = t232;

    // 0x140a325d3: mov rcx, r14
    rcx = v7195;

    // 0x140a325d6: shr rcx, 0x3c
    rcx = t233;

    // 0x140a325da: mov r9, r14
    r9 = v7195;

    // 0x140a325dd: shr r9, 0x20
    r9 = t234;

    // 0x140a325e1: shr r9, cl
    r9 = t235;

    // 0x140a325e4: xor r9, r14
    r9 = t236;

    // 0x140a325e7: imul r9, rax
    r9 = t237;

    // 0x140a325eb: xor r9, rdx
    r9 = t238;

    // 0x140a325f2: mov rax, r9
    rax = v7235;

    // 0x140a325f5: sub rax, r12
    rax = t239;

    // 0x140a325f8: sub rax, r13
    rax = t240;

    // 0x140a325fb: sub rax, qword ptr [rbp - 0xf0]
    rax = t241;

    // 0x140a32602: sub rax, rbx
    rax = t242;

    // 0x140a32605: sub rax, r11
    rax = t243;

    // 0x140a32608: sub rax, r8
    rax = t244;

    // 0x140a32615: add rsi, rax
    rsi = t245;

    // 0x140a3261b: mov r12, r10
    r12 = v7052;

    // 0x140a32624: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6094;

    // 0x140a3262b: imul rsi, r15
    rsi = t246;

    // 0x140a3262f: add rsi, rdi
    rsi = t247;

    // 0x140a32632: mov r14, rsi
    r14 = v7345;

    // 0x140a32643: mov rax, rcx
    rax = v7366;

    // 0x140a32646: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2818;

    // 0x140a3264d: sub rax, rsi
    rax = t248;

    // 0x140a32650: add rdx, rax
    rdx = v7372;

    // 0x140a32653: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7380;

    // 0x140a32662: imul rdi, rsi
    rdi = t249;

    // 0x140a32666: sub rcx, rdx
    rcx = t250;

    // 0x140a32669: add rax, qword ptr [rbp - 0x58]
    rax = t251;

    // 0x140a3266d: sub rax, rdx
    rax = t252;

    // 0x140a32670: add rdx, rsi
    rdx = t253;

    // 0x140a32673: mov rsi, rdi
    rsi = v7394;

    // 0x140a32676: add rsi, rcx
    rsi = t254;

    // 0x140a32679: mov r9, qword ptr [rbp - 0x38]
    r9 = v5661;

    // 0x140a32681: sub rcx, rsi
    rcx = v7398;

    // 0x140a32684: sub rax, rsi
    rax = v7414;

    // 0x140a32687: add rdx, rsi
    rdx = v7422;

    // 0x140a3268a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6051;

    // 0x140a32692: mov rdi, qword ptr [rbp - 8]
    rdi = v6112;

    // 0x140a32696: or rdi, qword ptr [rbp - 0x40]
    rdi = t255;

    // 0x140a326a1: or rsi, rdi
    rsi = t256;

    // 0x140a326a4: mov rdi, rcx
    rdi = v7446;

    // 0x140a326a7: imul rdi, rsi
    rdi = t257;

    // 0x140a326ab: sub rax, rdi
    rax = t258;

    // 0x140a326ae: sub rcx, rdi
    rcx = t259;

    // 0x140a326b1: add rdx, rdi
    rdx = t260;

    // 0x140a326b4: mov r11, qword ptr [rbp - 0xe8]
    r11 = v7061;

    // 0x140a326bb: imul rax, r11
    rax = v7512;

    // 0x140a326bf: sub rcx, rax
    rcx = t261;

    // 0x140a326c2: add rdx, rax
    rdx = t262;

    // 0x140a326cf: add rax, rdx
    rax = t263;

    // 0x140a326d2: imul rcx, r15
    rcx = t264;

    // 0x140a326d6: add rax, rcx
    rax = t265;

    // 0x140a326e3: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2831;

    // 0x140a326ea: and rcx, rbx
    rcx = t266;

    // 0x140a326ed: add rcx, rcx
    rcx = t267;

    // 0x140a326fa: add rdx, rbx
    rdx = t268;

    // 0x140a326fd: mov rdi, rdx
    rdi = v7601;

    // 0x140a32700: sub rdx, rcx
    rdx = t269;

    // 0x140a32703: mov r8, rbx
    r8 = v7582;

    // 0x140a32710: and r8, r13
    r8 = t270;

    // 0x140a32713: and rdi, r13
    rdi = t271;

    // 0x140a32716: mov rcx, rbx
    rcx = v7582;

    // 0x140a32719: shr rcx, 0x26
    rcx = t272;

    // 0x140a3271d: mov r10, rbx
    r10 = v7582;

    // 0x140a32720: shr r10, 0x25
    r10 = t273;

    // 0x140a32724: and r10d, 0x227d19b
    r10 = t274;

    // 0x140a3272e: adc ecx, 0
    rcx = t275;

    // 0x140a32731: and rdx, r13
    rdx = t276;

    // 0x140a32737: sbb ecx, r10d
    rcx = t277;

    // 0x140a3273a: add ecx, 0x113e8cd
    rcx = t278;

    // 0x140a32740: shl rcx, 0x26
    rcx = t279;

    // 0x140a32744: or rcx, rdx
    rcx = t280;

    // 0x140a32747: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3462;

    // 0x140a3274e: or rdx, qword ptr [rbp - 0x118]
    rdx = v3260;

    // 0x140a3275c: sub rbx, rcx
    rbx = t281;

    // 0x140a3275f: or rsi, r9
    rsi = v7499;

    // 0x140a32762: or rsi, qword ptr [rbp - 0xd0]
    rsi = v7755;

    // 0x140a32769: or rsi, rdx
    rsi = v7762;

    // 0x140a3276c: mov rdx, rsi
    rdx = v7769;

    // 0x140a3276f: imul rdx, rbx
    rdx = t282;

    // 0x140a32773: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2844;

    // 0x140a3277a: mov rdi, r9
    rdi = v7782;

    // 0x140a3277d: sub rdi, rcx
    rdi = t283;

    // 0x140a32780: add rcx, rdx
    rcx = t284;

    // 0x140a32783: sub rdi, rdx
    rdi = t285;

    // 0x140a32786: sub rbx, rdx
    rbx = t286;

    // 0x140a32789: mov r13, r11
    r13 = v7536;

    // 0x140a3278c: imul rdi, r11
    rdi = v7802;

    // 0x140a32790: add rcx, rdi
    rcx = t287;

    // 0x140a32793: sub rbx, rdi
    rbx = t288;

    // 0x140a32796: imul rbx, r15
    rbx = t289;

    // 0x140a3279a: add rbx, rcx
    rbx = t290;

    // 0x140a3279d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6619;

    // 0x140a327a1: or rdi, qword ptr [rbp - 0x78]
    rdi = t291;

    // 0x140a327a5: mov r11, r12
    r11 = v7315;

    // 0x140a327ad: mov r8, qword ptr [rbp - 0x120]
    r8 = v3053;

    // 0x140a327b4: sub r9, r8
    r9 = t292;

    // 0x140a327b7: mov rdx, r15
    rdx = v7179;

    // 0x140a327ba: or rdx, r13
    rdx = t293;

    // 0x140a327bd: mov r10b, byte ptr [rbp - 0x80]
    r10 = t294;

    // 0x140a327c4: or rdi, qword ptr [rbp - 0x88]
    rdi = t295;

    // 0x140a327cb: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2673;

    // 0x140a327dd: setne al
    rax = t296;

    // 0x140a327e0: or al, r10b
    rax = t296;

    // 0x140a327e3: and al, cl
    rax = t297;

    // 0x140a327e5: movzx eax, al
    rax = t298;

    // 0x140a327e8: or rax, rdx
    rax = t299;

    // 0x140a327eb: imul rax, r9
    rax = t300;

    // 0x140a327ef: add rax, r8
    rax = t301;

    // 0x140a327f9: mov r9, rdi
    r9 = v7902;

    // 0x140a327fc: mov r8, qword ptr [rbp - 0x30]
    r8 = v6094;

    // 0x140a32800: mov rax, r8
    rax = v7989;

    // 0x140a32825: or r8, rax
    r8 = v8036;

    // 0x140a32828: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2986;

    // 0x140a3282f: sub rdx, r8
    rdx = v8050;

    // 0x140a32832: mov rax, rsi
    rax = v7769;

    // 0x140a32835: imul rax, rdx
    rax = t302;

    // 0x140a32839: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3027;

    // 0x140a32840: sub rdi, r8
    rdi = v8066;

    // 0x140a32843: lea rcx, [rax + r8]
    rcx = v8062;

    // 0x140a32847: sub rdi, rax
    rdi = t303;

    // 0x140a3284a: sub rdx, rax
    rdx = t304;

    // 0x140a3284d: imul rdi, r13
    rdi = v8078;

    // 0x140a32851: add rcx, rdi
    rcx = t305;

    // 0x140a32854: sub rdx, rdi
    rdx = t306;

    // 0x140a3285e: imul rdx, r15
    rdx = t307;

    // 0x140a32862: add rdx, rcx
    rdx = t308;

    // 0x140a3286c: mov r10, r9
    r10 = v7987;

    // 0x140a3287c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2999;

    // 0x140a32893: mov rdx, rsi
    rdx = v7769;

    // 0x140a32896: imul rdx, rdi
    rdx = t309;

    // 0x140a3289a: add rax, rdx
    rax = t310;

    // 0x140a3289d: mov r9, qword ptr [rbp - 0x100]
    r9 = v5246;

    // 0x140a328a4: sub r9, rax
    r9 = t311;

    // 0x140a328a7: add r9, rcx
    r9 = t312;

    // 0x140a328aa: sub rdi, rdx
    rdi = t313;

    // 0x140a328ad: imul r9, r13
    r9 = v8203;

    // 0x140a328b1: sub rdi, r9
    rdi = t314;

    // 0x140a328b4: add r9, rax
    r9 = t315;

    // 0x140a328c1: add rax, r9
    rax = t316;

    // 0x140a328c4: imul rdi, r15
    rdi = t317;

    // 0x140a328c8: add rax, rdi
    rax = t318;

    // 0x140a328d2: mov rax, qword ptr [rbp - 0x58]
    rax = v3014;

    // 0x140a328d6: sub rax, qword ptr [rbp - 0x128]
    rax = t319;

    // 0x140a328e7: add rcx, rax
    rcx = t320;

    // 0x140a328ee: mov rax, qword ptr [rbp - 0xa0]
    rax = v3040;

    // 0x140a328f5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6360;

    // 0x140a328f9: sub rax, rcx
    rax = v8303;

    // 0x140a32903: imul rsi, rax
    rsi = t321;

    // 0x140a32914: sub rax, rcx
    rax = v8332;

    // 0x140a32917: sub rax, rsi
    rax = t322;

    // 0x140a32924: add r8, rax
    r8 = t323;

    // 0x140a32931: mov rax, qword ptr [rbp - 0x60]
    rax = v2973;

    // 0x140a32938: mov r12, qword ptr [rbp - 0x50]
    r12 = v6051;

    // 0x140a3293c: imul r9, r12
    r9 = v8369;

    // 0x140a32940: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6183;

    // 0x140a32947: add rcx, rax
    rcx = t324;

    // 0x140a3294a: sub rcx, r9
    rcx = t325;

    // 0x140a32957: add r15, rcx
    r15 = t326;

    // 0x140a3295a: mov rbx, qword ptr [rbp - 8]
    rbx = v6112;

    // 0x140a3295e: imul r15, rbx
    r15 = t327;

    // 0x140a32962: or rbx, r12
    rbx = t328;

    // 0x140a3296f: imul r10, qword ptr [rbp - 0x28]
    r10 = v8424;

    // 0x140a32981: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5661;

    // 0x140a3298d: sub r10, rax
    r10 = v8426;

    // 0x140a3299d: imul r14, rbx
    r14 = t329;

    // 0x140a329a1: mov rax, qword ptr [rbp - 0x40]
    rax = v6711;

    // 0x140a329a5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6668;

    // 0x140a329a9: or rax, rdx
    rax = t330;

    // 0x140a329ac: sub r10, r14
    r10 = t331;

    // 0x140a329b9: add r11, r10
    r11 = t332;

    // 0x140a329bc: imul r11, rax
    r11 = t333;

    // 0x140a329c0: imul r8, r13
    r8 = v8357;

    // 0x140a329c4: sub r10, r11
    r10 = t334;

    // 0x140a329d1: add rdi, r10
    rdi = t335;

    // 0x140a329d4: imul rdi, r13
    rdi = v8526;

    // 0x140a329de: or r13, rcx
    r13 = v8545;

    // 0x140a329e1: mov rdx, rcx
    rdx = v8440;

    // 0x140a329e4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7179;

    // 0x140a329eb: or r13, rcx
    r13 = t336;

    // 0x140a329ee: or r13, qword ptr [rbp - 0x90]
    r13 = t337;

    // 0x140a329f5: or r13, qword ptr [rbp - 0xd0]
    r13 = v8570;

    // 0x140a329fc: or r13, qword ptr [rbp - 0x98]
    r13 = v8577;

    // 0x140a32a03: imul r13, qword ptr [rbp - 0x58]
    r13 = t338;

    // 0x140a32a08: add r13, qword ptr [rbp - 0x138]
    r13 = t339;

    // 0x140a32a0f: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x140a32a1d: mov r12, qword ptr [rbp - 0x48]
    r12 = v6360;

    // 0x140a32a21: add r12, rsi
    r12 = v8326;

    // 0x140a32a24: mov r13, qword ptr [rbp - 0xa0]
    r13 = v8307;

    // 0x140a32a2b: sub r13, rsi
    r13 = t340;

    // 0x140a32a2e: add r12, r8
    r12 = t341;

    // 0x140a32a31: sub r13, r8
    r13 = t342;

    // 0x140a32a34: imul r13, rcx
    r13 = t343;

    // 0x140a32a38: add r13, r12
    r13 = t344;

    // 0x140a32a4c: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2805;

    // 0x140a32a6f: sub r8, rsi
    r8 = v8701;

    // 0x140a32a7f: imul r12, rbx
    r12 = t345;

    // 0x140a32a83: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7235;

    // 0x140a32a87: add rdx, r13
    rdx = t346;

    // 0x140a32a8a: sub rdx, rsi
    rdx = v8732;

    // 0x140a32a8d: sub rdx, r12
    rdx = t347;

    // 0x140a32a90: mov r8, rdx
    r8 = v8748;

    // 0x140a32a9d: add rdx, r8
    rdx = t348;

    // 0x140a32aa0: add r12, rsi
    r12 = v8726;

    // 0x140a32aad: add rsi, r12
    rsi = t349;

    // 0x140a32ab0: imul rdx, rcx
    rdx = t350;

    // 0x140a32ab4: add rsi, rdx
    rsi = t351;

    // 0x140a32ace: add rdx, r15
    rdx = t352;

    // 0x140a32ad8: mov r12, rax
    r12 = v8603;

    // 0x140a32ae5: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8848;

    // 0x140a32aea: sub r10, rdi
    r10 = t353;

    // 0x140a32af7: add r10, rax
    r10 = t354;

    // 0x140a32afa: imul r10, rcx
    r10 = t355;

    // 0x140a32b02: add rdx, qword ptr [rbp - 8]
    rdx = v8876;

    // 0x140a32b06: add rdx, r14
    rdx = t356;

    // 0x140a32b09: add rdx, r11
    rdx = t357;

    // 0x140a32b0c: add rdx, rdi
    rdx = t358;

    // 0x140a32b0f: add rdx, r10
    rdx = t359;

    // 0x140a32b1c: add rax, rdx
    rax = t360;

    // 0x140a32b1f: add rax, qword ptr [rbp - 0x68]
    rax = t361;

    // 0x140a32b2a: pop rbp
    rbp = v2057;

    // 0x1403bc546: mov rsp, r12
    rsp = v8846;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7572;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7844;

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
    rsi = v7968;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8129;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8253;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v8595;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8656;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bc556: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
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
    *(uint8_t*)0x7fff001fee77 = t369;
    *(uint8_t*)0x7fff001fee76 = t370;
    *(uint8_t*)0x7fff001fee75 = t371;
    *(uint8_t*)0x7fff001fee74 = t372;
    *(uint8_t*)0x7fff001fee73 = t373;
    *(uint8_t*)0x7fff001fee72 = t374;
    *(uint8_t*)0x7fff001fee71 = t375;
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
    *(uint8_t*)0x7fff001fee97 = t376;
    *(uint8_t*)0x7fff001fee96 = t377;
    *(uint8_t*)0x7fff001fee95 = t378;
    *(uint8_t*)0x7fff001fee94 = t379;
    *(uint8_t*)0x7fff001fee93 = t380;
    *(uint8_t*)0x7fff001fee92 = t381;
    *(uint8_t*)0x7fff001fee91 = t382;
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
    *(uint8_t*)0x7fff001feecf = t383;
    *(uint8_t*)0x7fff001feece = t384;
    *(uint8_t*)0x7fff001feecd = t385;
    *(uint8_t*)0x7fff001feecc = t386;
    *(uint8_t*)0x7fff001feecb = t387;
    *(uint8_t*)0x7fff001feeca = t388;
    *(uint8_t*)0x7fff001feec9 = t389;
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
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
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
    *(uint8_t*)0x7fff001fef2f = t397;
    *(uint8_t*)0x7fff001fef2e = t398;
    *(uint8_t*)0x7fff001fef2d = t399;
    *(uint8_t*)0x7fff001fef2c = t400;
    *(uint8_t*)0x7fff001fef2b = t401;
    *(uint8_t*)0x7fff001fef2a = t402;
    *(uint8_t*)0x7fff001fef29 = t403;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t404;
    *(uint8_t*)0x7fff001fef3e = t405;
    *(uint8_t*)0x7fff001fef3d = t406;
    *(uint8_t*)0x7fff001fef3c = t407;
    *(uint8_t*)0x7fff001fef3b = t408;
    *(uint8_t*)0x7fff001fef3a = t409;
    *(uint8_t*)0x7fff001fef39 = t410;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t411;
    *(uint8_t*)0x7fff001fef46 = t412;
    *(uint8_t*)0x7fff001fef45 = t413;
    *(uint8_t*)0x7fff001fef44 = t414;
    *(uint8_t*)0x7fff001fef43 = t415;
    *(uint8_t*)0x7fff001fef42 = t416;
    *(uint8_t*)0x7fff001fef41 = t417;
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
    *(uint8_t*)0x7fff001fef67 = t418;
    *(uint8_t*)0x7fff001fef66 = t419;
    *(uint8_t*)0x7fff001fef65 = t420;
    *(uint8_t*)0x7fff001fef64 = t421;
    *(uint8_t*)0x7fff001fef63 = t422;
    *(uint8_t*)0x7fff001fef62 = t423;
    *(uint8_t*)0x7fff001fef61 = t424;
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
    *(uint8_t*)0x7fff001fef97 = t425;
    *(uint8_t*)0x7fff001fef96 = t426;
    *(uint8_t*)0x7fff001fef95 = t427;
    *(uint8_t*)0x7fff001fef94 = t428;
    *(uint8_t*)0x7fff001fef93 = t429;
    *(uint8_t*)0x7fff001fef92 = t430;
    *(uint8_t*)0x7fff001fef91 = t431;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t432;
    *(uint8_t*)0x7fff001fef9e = t433;
    *(uint8_t*)0x7fff001fef9d = t434;
    *(uint8_t*)0x7fff001fef9c = t435;
    *(uint8_t*)0x7fff001fef9b = t436;
    *(uint8_t*)0x7fff001fef9a = t437;
    *(uint8_t*)0x7fff001fef99 = t438;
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
    *(uint8_t*)0x7fff001fefb7 = t439;
    *(uint8_t*)0x7fff001fefb6 = t440;
    *(uint8_t*)0x7fff001fefb5 = t441;
    *(uint8_t*)0x7fff001fefb4 = t442;
    *(uint8_t*)0x7fff001fefb3 = t443;
    *(uint8_t*)0x7fff001fefb2 = t444;
    *(uint8_t*)0x7fff001fefb1 = t445;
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

    // 0x1403e60a9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023171f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023172d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140231742: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140a3178a: push rbp
    *(uint8_t*)0x7fff001fee37 = t418;
    *(uint8_t*)0x7fff001fee36 = t419;
    *(uint8_t*)0x7fff001fee35 = t420;
    *(uint8_t*)0x7fff001fee34 = t421;
    *(uint8_t*)0x7fff001fee33 = t422;
    *(uint8_t*)0x7fff001fee32 = t423;
    *(uint8_t*)0x7fff001fee31 = t424;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a31799: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xfc;
    *(uint8_t*)0x7fff001fed5e = 0xfa;
    *(uint8_t*)0x7fff001fed5d = 0xec;
    *(uint8_t*)0x7fff001fed5c = 0xad;
    *(uint8_t*)0x7fff001fed5b = 0xf4;
    *(uint8_t*)0x7fff001fed5a = 0xa2;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x140a317a5: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t446;
    *(uint8_t*)0x7fff001feda6 = t447;
    *(uint8_t*)0x7fff001feda5 = t448;
    *(uint8_t*)0x7fff001feda4 = t449;
    *(uint8_t*)0x7fff001feda3 = t450;
    *(uint8_t*)0x7fff001feda2 = t451;
    *(uint8_t*)0x7fff001feda1 = t452;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x140a317b1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t453;
    *(uint8_t*)0x7fff001fed8e = t454;
    *(uint8_t*)0x7fff001fed8d = t455;
    *(uint8_t*)0x7fff001fed8c = t456;
    *(uint8_t*)0x7fff001fed8b = t457;
    *(uint8_t*)0x7fff001fed8a = t458;
    *(uint8_t*)0x7fff001fed89 = t459;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x140a317c0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t460;
    *(uint8_t*)0x7fff001fed7e = t461;
    *(uint8_t*)0x7fff001fed7d = t462;
    *(uint8_t*)0x7fff001fed7c = t463;
    *(uint8_t*)0x7fff001fed7b = t464;
    *(uint8_t*)0x7fff001fed7a = t465;
    *(uint8_t*)0x7fff001fed79 = t466;
    *(uint64_t*)0x7fff001fed78 = v2844;

    // 0x140a317fb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbec74299940ed372;

    // 0x140a31802: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2893;

    // 0x140a31837: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2940;

    // 0x140a3184d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2973;

    // 0x140a31859: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t467;
    *(uint8_t*)0x7fff001fed06 = t468;
    *(uint8_t*)0x7fff001fed05 = t469;
    *(uint8_t*)0x7fff001fed04 = t470;
    *(uint8_t*)0x7fff001fed03 = t471;
    *(uint8_t*)0x7fff001fed02 = t472;
    *(uint8_t*)0x7fff001fed01 = t473;
    *(uint64_t*)0x7fff001fed00 = v2986;

    // 0x140a31870: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3001;

    // 0x140a3187c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t474;
    *(uint8_t*)0x7fff001fedde = t475;
    *(uint8_t*)0x7fff001feddd = t476;
    *(uint8_t*)0x7fff001feddc = t477;
    *(uint8_t*)0x7fff001feddb = t478;
    *(uint8_t*)0x7fff001fedda = t479;
    *(uint8_t*)0x7fff001fedd9 = t480;
    *(uint64_t*)0x7fff001fedd8 = v3014;

    // 0x140a31888: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t481;
    *(uint8_t*)0x7fff001fed76 = t482;
    *(uint8_t*)0x7fff001fed75 = t483;
    *(uint8_t*)0x7fff001fed74 = t484;
    *(uint8_t*)0x7fff001fed73 = t485;
    *(uint8_t*)0x7fff001fed72 = t486;
    *(uint8_t*)0x7fff001fed71 = t487;
    *(uint64_t*)0x7fff001fed70 = v3027;

    // 0x140a31897: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t488;
    *(uint8_t*)0x7fff001fed96 = t489;
    *(uint8_t*)0x7fff001fed95 = t490;
    *(uint8_t*)0x7fff001fed94 = t491;
    *(uint8_t*)0x7fff001fed93 = t492;
    *(uint8_t*)0x7fff001fed92 = t493;
    *(uint8_t*)0x7fff001fed91 = t494;
    *(uint64_t*)0x7fff001fed90 = v3040;

    // 0x140a318a6: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xc1;
    *(uint8_t*)0x7fff001fed16 = 0xd3;
    *(uint8_t*)0x7fff001fed15 = 0x15;
    *(uint8_t*)0x7fff001fed14 = 0x92;
    *(uint8_t*)0x7fff001fed13 = 0xea;
    *(uint8_t*)0x7fff001fed12 = 0xaf;
    *(uint8_t*)0x7fff001fed11 = 0xda;
    *(uint64_t*)0x7fff001fed10 = v3053;

    // 0x140a31929: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xc7;
    *(uint8_t*)0x7fff001fed0e = 0x1c;
    *(uint8_t*)0x7fff001fed0d = 0x24;
    *(uint8_t*)0x7fff001fed0c = 0xa2;
    *(uint8_t*)0x7fff001fed0b = 0x70;
    *(uint8_t*)0x7fff001fed0a = 0x28;
    *(uint8_t*)0x7fff001fed09 = 0x6f;
    *(uint64_t*)0x7fff001fed08 = v3185;

    // 0x140a3193d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xaf;
    *(uint8_t*)0x7fff001fecfe = 0x12;
    *(uint8_t*)0x7fff001fecfd = 0x1e;
    *(uint8_t*)0x7fff001fecfc = 0xdd;
    *(uint8_t*)0x7fff001fecfb = 0x17;
    *(uint8_t*)0x7fff001fecfa = 0xd7;
    *(uint8_t*)0x7fff001fecf9 = 0x2a;
    *(uint64_t*)0x7fff001fecf8 = v3206;

    // 0x140a31966: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3260;

    // 0x140a3199c: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3172;

    // 0x140a319b2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3358;

    // 0x140a319fc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a31a02: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3462;

    // 0x140a31a14: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3479;

    // 0x140a31a22: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0xf7;
    *(uint8_t*)0x7fff001fee16 = 0xc0;
    *(uint8_t*)0x7fff001fee15 = 0x9d;
    *(uint8_t*)0x7fff001fee14 = 0xa2;
    *(uint8_t*)0x7fff001fee13 = 0x7f;
    *(uint8_t*)0x7fff001fee12 = 0xef;
    *(uint8_t*)0x7fff001fee11 = 0x2f;
    *(uint64_t*)0x7fff001fee10 = v2857;

    // 0x140a31a40: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3123;

    // 0x140a31a5f: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2999;

    // 0x140a31ae2: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x140a31af2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3738;

    // 0x140a31b04: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3763;

    // 0x140a31b22: mov edi, r15d
    *(bytes<0>*)<sym> = t495;

    // 0x140a31b25: sub edi, edx
    *(bytes<0>*)<sym> = t496;

    // 0x140a31b27: add edi, 0xffffbae9
    *(bytes<0>*)<sym> = t497;

    // 0x140a31b50: cmp r11, rsi
    *(bytes<0>*)<sym> = t498;

    // 0x140a31b53: adc ebx, 0
    *(bytes<0>*)<sym> = t499;

    // 0x140a31b56: cmp rax, 1
    *(bytes<0>*)<sym> = 0x3ffffffffd;

    // 0x140a31b5a: adc ebx, -1
    *(bytes<0>*)<sym> = t500;

    // 0x140a31b6a: cmp r14, rax
    *(bytes<0>*)<sym> = t501;

    // 0x140a31b6f: adc eax, 0
    *(bytes<0>*)<sym> = t502;

    // 0x140a31b72: shr eax, 0x19
    *(bytes<0>*)<sym> = t503;

    // 0x140a31b75: and eax, 1
    *(bytes<0>*)<sym> = t504;

    // 0x140a31b7c: cmp r10, r8
    *(bytes<0>*)<sym> = t505;

    // 0x140a31b7f: adc r9d, ecx
    *(bytes<0>*)<sym> = t506;

    // 0x140a31b89: shr r9d, 0x19
    *(bytes<0>*)<sym> = t507;

    // 0x140a31b8d: and r9d, 1
    *(bytes<0>*)<sym> = t508;

    // 0x140a31c8c: movzx eax, r9b
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x140a31c90: imul edi, eax
    *(bytes<0>*)<sym> = t511;

    // 0x140a31c97: add ecx, edi
    *(bytes<0>*)<sym> = t512;

    // 0x140a31c99: add ecx, 0x4517
    *(bytes<0>*)<sym> = t513;

    // 0x140a31ca3: mov word ptr [r12 + rdx], cx
    *(uint8_t*)0x7fff001fecf1 = t514;
    *(uint16_t*)0x7fff001fecf0 = t515;

    // 0x140a31cd7: add r15d, 0x70004
    *(bytes<0>*)<sym> = t516;

    // 0x140a31cde: imul r15d, eax
    *(bytes<0>*)<sym> = t517;

    // 0x140a31cfb: add r15d, -2
    *(bytes<0>*)<sym> = t518;

    // 0x140a31cff: mov word ptr [rax + rsi], r15w
    *(uint8_t*)0x7fff001fecf1 = t519;
    *(uint16_t*)0x7fff001fecf0 = t520;

    // 0x140a31da9: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v4637;

    // 0x140a31db1: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xc7;
    *(uint8_t*)0x7fff001fedb6 = 0xf;
    *(uint8_t*)0x7fff001fedb5 = 0x1f;
    *(uint8_t*)0x7fff001fedb4 = 0x5f;
    *(uint8_t*)0x7fff001fedb3 = 0xe8;
    *(uint8_t*)0x7fff001fedb2 = 0x15;
    *(uint8_t*)0x7fff001fedb1 = 0xde;
    *(uint64_t*)0x7fff001fedb0 = v4656;

    // 0x140a31dc2: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4685;

    // 0x140a31dcd: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4704;

    // 0x140a31de5: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4745;

    // 0x140a31df5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x249e845cd47ba00a;

    // 0x140a31dfb: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4781;

    // 0x140a31e22: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4829;

    // 0x140a31ed8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5051;

    // 0x140a31f01: cmp r10, rcx
    *(bytes<0>*)<sym> = v4892;

    // 0x140a31f08: mov qword ptr [r9 + rsi], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5001;

    // 0x140a31f0c: cmp rdi, rcx
    *(bytes<0>*)<sym> = v4934;

    // 0x140a31f1d: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a31f41: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a31f58: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x8f;
    *(uint8_t*)0x7fff001fed36 = 0x23;
    *(uint8_t*)0x7fff001fed35 = 0x8b;
    *(uint8_t*)0x7fff001fed34 = 0x8c;
    *(uint8_t*)0x7fff001fed33 = 0xb5;
    *(uint8_t*)0x7fff001fed32 = 0x48;
    *(uint8_t*)0x7fff001fed31 = 0x3f;
    *(uint64_t*)0x7fff001fed30 = v5246;

    // 0x140a320b7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2973f6afb0e354a0;

    // 0x140a320c7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5661;

    // 0x140a320fa: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x6a;
    *(uint8_t*)0x7fff001fed26 = 0xc4;
    *(uint8_t*)0x7fff001fed25 = 0x27;
    *(uint8_t*)0x7fff001fed24 = 0x95;
    *(uint8_t*)0x7fff001fed23 = 0x77;
    *(uint8_t*)0x7fff001fed22 = 0x24;
    *(uint8_t*)0x7fff001fed21 = 0x8f;
    *(uint64_t*)0x7fff001fed20 = v5732;

    // 0x140a32216: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6051;

    // 0x140a3223a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6094;

    // 0x140a32246: and ecx, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x140a3224c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t522;
    *(uint8_t*)0x7fff001fee2e = t523;
    *(uint8_t*)0x7fff001fee2d = t524;
    *(uint8_t*)0x7fff001fee2c = t525;
    *(uint8_t*)0x7fff001fee2b = t526;
    *(uint8_t*)0x7fff001fee2a = t527;
    *(uint8_t*)0x7fff001fee29 = t528;
    *(uint64_t*)0x7fff001fee28 = v6112;

    // 0x140a3227f: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t529;
    *(uint8_t*)0x7fff001fed2e = t530;
    *(uint8_t*)0x7fff001fed2d = t531;
    *(uint8_t*)0x7fff001fed2c = t532;
    *(uint8_t*)0x7fff001fed2b = t533;
    *(uint8_t*)0x7fff001fed2a = t534;
    *(uint8_t*)0x7fff001fed29 = t535;
    *(uint64_t*)0x7fff001fed28 = v6183;

    // 0x140a322b1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t536;
    *(uint8_t*)0x7fff001fed46 = t537;
    *(uint8_t*)0x7fff001fed45 = t538;
    *(uint8_t*)0x7fff001fed44 = t539;
    *(uint8_t*)0x7fff001fed43 = t540;
    *(uint8_t*)0x7fff001fed42 = t541;
    *(uint8_t*)0x7fff001fed41 = t542;
    *(uint64_t*)0x7fff001fed40 = v6229;

    // 0x140a322bb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t543;
    *(uint8_t*)0x7fff001fedce = t544;
    *(uint8_t*)0x7fff001fedcd = t545;
    *(uint8_t*)0x7fff001fedcc = t546;
    *(uint8_t*)0x7fff001fedcb = t547;
    *(uint8_t*)0x7fff001fedca = t548;
    *(uint8_t*)0x7fff001fedc9 = t549;
    *(uint64_t*)0x7fff001fedc8 = v6258;

    // 0x140a322c9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x315a2af55ff82343;

    // 0x140a322dc: cmp r11, rax
    *(bytes<0>*)<sym> = 0x315a2af55ff82344;

    // 0x140a32324: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6360;

    // 0x140a32330: mov qword ptr [r11 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x8f;
    *(uint8_t*)0x7fff001ff00e = 0x23;
    *(uint8_t*)0x7fff001ff00d = 0x8b;
    *(uint8_t*)0x7fff001ff00c = 0x8c;
    *(uint8_t*)0x7fff001ff00b = 0xb5;
    *(uint8_t*)0x7fff001ff00a = 0x48;
    *(uint8_t*)0x7fff001ff009 = 0x3f;
    *(uint64_t*)0x7fff001ff008 = v5306;

    // 0x140a3239f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t550;
    *(uint8_t*)0x7fff001fedbe = t551;
    *(uint8_t*)0x7fff001fedbd = t552;
    *(uint8_t*)0x7fff001fedbc = t553;
    *(uint8_t*)0x7fff001fedbb = t554;
    *(uint8_t*)0x7fff001fedba = t555;
    *(uint8_t*)0x7fff001fedb9 = t556;
    *(uint64_t*)0x7fff001fedb8 = v6499;

    // 0x140a323e2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t557;
    *(uint8_t*)0x7fff001fedae = t558;
    *(uint8_t*)0x7fff001fedad = t559;
    *(uint8_t*)0x7fff001fedac = t560;
    *(uint8_t*)0x7fff001fedab = t561;
    *(uint8_t*)0x7fff001fedaa = t562;
    *(uint8_t*)0x7fff001feda9 = t563;
    *(uint64_t*)0x7fff001feda8 = v6579;

    // 0x140a32403: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t564;
    *(uint8_t*)0x7fff001fedc6 = t565;
    *(uint8_t*)0x7fff001fedc5 = t566;
    *(uint8_t*)0x7fff001fedc4 = t567;
    *(uint8_t*)0x7fff001fedc3 = t568;
    *(uint8_t*)0x7fff001fedc2 = t569;
    *(uint8_t*)0x7fff001fedc1 = t570;
    *(uint64_t*)0x7fff001fedc0 = v6619;

    // 0x140a32422: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6668;

    // 0x140a32438: and edi, edx
    *(bytes<0>*)<sym> = t571;

    // 0x140a3243a: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t572;
    *(uint8_t*)0x7fff001fedf6 = t573;
    *(uint8_t*)0x7fff001fedf5 = t574;
    *(uint8_t*)0x7fff001fedf4 = t575;
    *(uint8_t*)0x7fff001fedf3 = t576;
    *(uint8_t*)0x7fff001fedf2 = t577;
    *(uint8_t*)0x7fff001fedf1 = t578;
    *(uint64_t*)0x7fff001fedf0 = v6711;

    // 0x140a3255f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7061;

    // 0x140a325af: cmp r9, rcx
    *(bytes<0>*)<sym> = t579;

    // 0x140a325bc: movzx eax, al
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x140a325bf: and r15d, eax
    *(bytes<0>*)<sym> = t582;

    // 0x140a325ee: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t583;
    *(uint8_t*)0x7fff001fee1e = t584;
    *(uint8_t*)0x7fff001fee1d = t585;
    *(uint8_t*)0x7fff001fee1c = t586;
    *(uint8_t*)0x7fff001fee1b = t587;
    *(uint8_t*)0x7fff001fee1a = t588;
    *(uint8_t*)0x7fff001fee19 = t589;
    *(uint64_t*)0x7fff001fee18 = v7235;

    // 0x140a32635: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t590;
    *(uint8_t*)0x7fff001fedce = t591;
    *(uint8_t*)0x7fff001fedcd = t592;
    *(uint8_t*)0x7fff001fedcc = t593;
    *(uint8_t*)0x7fff001fedcb = t594;
    *(uint8_t*)0x7fff001fedca = t595;
    *(uint8_t*)0x7fff001fedc9 = t596;
    *(uint64_t*)0x7fff001fedc8 = v7345;

    // 0x140a3269a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t597;
    *(uint8_t*)0x7fff001feda6 = t598;
    *(uint8_t*)0x7fff001feda5 = t599;
    *(uint8_t*)0x7fff001feda4 = t600;
    *(uint8_t*)0x7fff001feda3 = t601;
    *(uint8_t*)0x7fff001feda2 = t602;
    *(uint8_t*)0x7fff001feda1 = t603;
    *(uint64_t*)0x7fff001feda0 = v7481;

    // 0x140a32724: and r10d, 0x227d19b
    *(bytes<0>*)<sym> = t604;

    // 0x140a3272b: cmp rdi, r8
    *(bytes<0>*)<sym> = t605;

    // 0x140a3272e: adc ecx, 0
    *(bytes<0>*)<sym> = t606;

    // 0x140a32734: cmp rdi, rdx
    *(bytes<0>*)<sym> = t607;

    // 0x140a32737: sbb ecx, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x140a3273a: add ecx, 0x113e8cd
    *(bytes<0>*)<sym> = t609;

    // 0x140a32755: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7729;

    // 0x140a327d2: mov qword ptr [rdi], r14
    *(uint8_t*)0x7fff001fee47 = t610;
    *(uint8_t*)0x7fff001fee46 = t611;
    *(uint8_t*)0x7fff001fee45 = t612;
    *(uint8_t*)0x7fff001fee44 = t613;
    *(uint8_t*)0x7fff001fee43 = t614;
    *(uint8_t*)0x7fff001fee42 = t615;
    *(uint8_t*)0x7fff001fee41 = t616;
    *(uint64_t*)0x7fff001fee40 = v7353;

    // 0x140a327d5: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t617;
    *(uint8_t*)0x7fff001fee4e = t618;
    *(uint8_t*)0x7fff001fee4d = t619;
    *(uint8_t*)0x7fff001fee4c = t620;
    *(uint8_t*)0x7fff001fee4b = t621;
    *(uint8_t*)0x7fff001fee4a = t622;
    *(uint8_t*)0x7fff001fee49 = t623;
    *(uint64_t*)0x7fff001fee48 = v7572;

    // 0x140a327d9: mov qword ptr [rdi + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t624;
    *(uint8_t*)0x7fff001fee76 = t625;
    *(uint8_t*)0x7fff001fee75 = t626;
    *(uint8_t*)0x7fff001fee74 = t627;
    *(uint8_t*)0x7fff001fee73 = t628;
    *(uint8_t*)0x7fff001fee72 = t629;
    *(uint8_t*)0x7fff001fee71 = t630;
    *(uint64_t*)0x7fff001fee70 = v7844;

    // 0x140a327e5: movzx eax, al
    *(bytes<0>*)<sym> = t631;
    *(bytes<0>*)<sym> = t632;

    // 0x140a327f2: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t633;
    *(uint8_t*)0x7fff001feece = t634;
    *(uint8_t*)0x7fff001feecd = t635;
    *(uint8_t*)0x7fff001feecc = t636;
    *(uint8_t*)0x7fff001feecb = t637;
    *(uint8_t*)0x7fff001feeca = t638;
    *(uint8_t*)0x7fff001feec9 = t639;
    *(uint64_t*)0x7fff001feec8 = v7968;

    // 0x140a32857: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t640;
    *(uint8_t*)0x7fff001fed3e = t641;
    *(uint8_t*)0x7fff001fed3d = t642;
    *(uint8_t*)0x7fff001fed3c = t643;
    *(uint8_t*)0x7fff001fed3b = t644;
    *(uint8_t*)0x7fff001fed3a = t645;
    *(uint8_t*)0x7fff001fed39 = t646;
    *(uint64_t*)0x7fff001fed38 = v7179;

    // 0x140a32865: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t647;
    *(uint8_t*)0x7fff001fef2e = t648;
    *(uint8_t*)0x7fff001fef2d = t649;
    *(uint8_t*)0x7fff001fef2c = t650;
    *(uint8_t*)0x7fff001fef2b = t651;
    *(uint8_t*)0x7fff001fef2a = t652;
    *(uint8_t*)0x7fff001fef29 = t653;
    *(uint64_t*)0x7fff001fef28 = v8129;

    // 0x140a328cb: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t654;
    *(uint8_t*)0x7fff001fef36 = t655;
    *(uint8_t*)0x7fff001fef35 = t656;
    *(uint8_t*)0x7fff001fef34 = t657;
    *(uint8_t*)0x7fff001fef33 = t658;
    *(uint8_t*)0x7fff001fef32 = t659;
    *(uint8_t*)0x7fff001fef31 = t660;
    *(uint64_t*)0x7fff001fef30 = v8253;

    // 0x140a328ea: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t661;
    *(uint8_t*)0x7fff001fedde = t662;
    *(uint8_t*)0x7fff001feddd = t663;
    *(uint8_t*)0x7fff001feddc = t664;
    *(uint8_t*)0x7fff001feddb = t665;
    *(uint8_t*)0x7fff001fedda = t666;
    *(uint8_t*)0x7fff001fedd9 = t667;
    *(uint64_t*)0x7fff001fedd8 = v8284;

    // 0x140a328fc: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t668;
    *(uint8_t*)0x7fff001fed96 = t669;
    *(uint8_t*)0x7fff001fed95 = t670;
    *(uint8_t*)0x7fff001fed94 = t671;
    *(uint8_t*)0x7fff001fed93 = t672;
    *(uint8_t*)0x7fff001fed92 = t673;
    *(uint8_t*)0x7fff001fed91 = t674;
    *(uint64_t*)0x7fff001fed90 = v8307;

    // 0x140a32989: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8442;

    // 0x140a32a16: mov qword ptr [rax + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t675;
    *(uint8_t*)0x7fff001fef96 = t676;
    *(uint8_t*)0x7fff001fef95 = t677;
    *(uint8_t*)0x7fff001fef94 = t678;
    *(uint8_t*)0x7fff001fef93 = t679;
    *(uint8_t*)0x7fff001fef92 = t680;
    *(uint8_t*)0x7fff001fef91 = t681;
    *(uint64_t*)0x7fff001fef90 = v8595;

    // 0x140a32a3b: mov qword ptr [rax + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t682;
    *(uint8_t*)0x7fff001fefb6 = t683;
    *(uint8_t*)0x7fff001fefb5 = t684;
    *(uint8_t*)0x7fff001fefb4 = t685;
    *(uint8_t*)0x7fff001fefb3 = t686;
    *(uint8_t*)0x7fff001fefb2 = t687;
    *(uint8_t*)0x7fff001fefb1 = t688;
    *(uint64_t*)0x7fff001fefb0 = v8656;

    // 0x140a32ab7: mov qword ptr [rax + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t689;
    *(uint8_t*)0x7fff001fefde = t690;
    *(uint8_t*)0x7fff001fefdd = t691;
    *(uint8_t*)0x7fff001fefdc = t692;
    *(uint8_t*)0x7fff001fefdb = t693;
    *(uint8_t*)0x7fff001fefda = t694;
    *(uint8_t*)0x7fff001fefd9 = t695;
    *(uint64_t*)0x7fff001fefd8 = v8790;

    // 0x140a32ad1: mov qword ptr [rax + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t696;
    *(uint8_t*)0x7fff001fefe6 = t697;
    *(uint8_t*)0x7fff001fefe5 = t698;
    *(uint8_t*)0x7fff001fefe4 = t699;
    *(uint8_t*)0x7fff001fefe3 = t700;
    *(uint8_t*)0x7fff001fefe2 = t701;
    *(uint8_t*)0x7fff001fefe1 = t702;
    *(uint64_t*)0x7fff001fefe0 = v8827;

    // 0x1403bc549: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x1403bc54e;

    // 0x1403bc556: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x1403bc55a;

    // 0x8f238b8cb5483f19: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t703;
    *(uint8_t*)0x8f238b8cb5483f19 = t703;

    // 0x8f238b8cb5483f1b: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t704;
    *(uint8_t*)0x8f238b8cb5483f19 = t704;

    // 0x8f238b8cb5483f1d: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t705;
    *(uint8_t*)0x8f238b8cb5483f19 = t705;

    // 0x8f238b8cb5483f1f: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t706;
    *(uint8_t*)0x8f238b8cb5483f19 = t706;

    // 0x8f238b8cb5483f21: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t707;
    *(uint8_t*)0x8f238b8cb5483f19 = t707;

    // 0x8f238b8cb5483f23: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t708;
    *(uint8_t*)0x8f238b8cb5483f19 = t708;

    // 0x8f238b8cb5483f25: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t709;
    *(uint8_t*)0x8f238b8cb5483f19 = t709;

    // 0x8f238b8cb5483f27: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t710;
    *(uint8_t*)0x8f238b8cb5483f19 = t710;

    // 0x8f238b8cb5483f29: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t711;
    *(uint8_t*)0x8f238b8cb5483f19 = t711;

    // 0x8f238b8cb5483f2b: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t712;
    *(uint8_t*)0x8f238b8cb5483f19 = t712;

    // 0x8f238b8cb5483f2d: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t713;
    *(uint8_t*)0x8f238b8cb5483f19 = t713;

    // 0x8f238b8cb5483f2f: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t714;
    *(uint8_t*)0x8f238b8cb5483f19 = t714;

    // 0x8f238b8cb5483f31: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t715;
    *(uint8_t*)0x8f238b8cb5483f19 = t715;

    // 0x8f238b8cb5483f33: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t716;
    *(uint8_t*)0x8f238b8cb5483f19 = t716;

    // 0x8f238b8cb5483f35: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t717;
    *(uint8_t*)0x8f238b8cb5483f19 = t717;

    // 0x8f238b8cb5483f37: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t718;
    *(uint8_t*)0x8f238b8cb5483f19 = t718;

    // 0x8f238b8cb5483f39: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t719;
    *(uint8_t*)0x8f238b8cb5483f19 = t719;

    // 0x8f238b8cb5483f3b: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t720;
    *(uint8_t*)0x8f238b8cb5483f19 = t720;

    // 0x8f238b8cb5483f3d: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t721;
    *(uint8_t*)0x8f238b8cb5483f19 = t721;

    // 0x8f238b8cb5483f3f: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t722;
    *(uint8_t*)0x8f238b8cb5483f19 = t722;

    // 0x8f238b8cb5483f41: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t723;
    *(uint8_t*)0x8f238b8cb5483f19 = t723;

    // 0x8f238b8cb5483f43: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t724;
    *(uint8_t*)0x8f238b8cb5483f19 = t724;

    // 0x8f238b8cb5483f45: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t725;
    *(uint8_t*)0x8f238b8cb5483f19 = t725;

    // 0x8f238b8cb5483f47: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t726;
    *(uint8_t*)0x8f238b8cb5483f19 = t726;

    // 0x8f238b8cb5483f49: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t727;
    *(uint8_t*)0x8f238b8cb5483f19 = t727;

    // 0x8f238b8cb5483f4b: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t728;
    *(uint8_t*)0x8f238b8cb5483f19 = t728;

    // 0x8f238b8cb5483f4d: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t729;
    *(uint8_t*)0x8f238b8cb5483f19 = t729;

    // 0x8f238b8cb5483f4f: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t730;
    *(uint8_t*)0x8f238b8cb5483f19 = t730;

    // 0x8f238b8cb5483f51: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t731;
    *(uint8_t*)0x8f238b8cb5483f19 = t731;

    // 0x8f238b8cb5483f53: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t732;
    *(uint8_t*)0x8f238b8cb5483f19 = t732;

    // 0x8f238b8cb5483f55: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t733;
    *(uint8_t*)0x8f238b8cb5483f19 = t733;

    // 0x8f238b8cb5483f57: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t734;
    *(uint8_t*)0x8f238b8cb5483f19 = t734;

    // 0x8f238b8cb5483f59: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t735;
    *(uint8_t*)0x8f238b8cb5483f19 = t735;

    // 0x8f238b8cb5483f5b: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t736;
    *(uint8_t*)0x8f238b8cb5483f19 = t736;

    // 0x8f238b8cb5483f5d: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t737;
    *(uint8_t*)0x8f238b8cb5483f19 = t737;

    // 0x8f238b8cb5483f5f: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t738;
    *(uint8_t*)0x8f238b8cb5483f19 = t738;

    // 0x8f238b8cb5483f61: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t739;
    *(uint8_t*)0x8f238b8cb5483f19 = t739;

    // 0x8f238b8cb5483f63: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t740;
    *(uint8_t*)0x8f238b8cb5483f19 = t740;

    // 0x8f238b8cb5483f65: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t741;
    *(uint8_t*)0x8f238b8cb5483f19 = t741;

    // 0x8f238b8cb5483f67: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t742;
    *(uint8_t*)0x8f238b8cb5483f19 = t742;

    // 0x8f238b8cb5483f69: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t743;
    *(uint8_t*)0x8f238b8cb5483f19 = t743;

    // 0x8f238b8cb5483f6b: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t744;
    *(uint8_t*)0x8f238b8cb5483f19 = t744;

    // 0x8f238b8cb5483f6d: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = t745;
    *(uint8_t*)0x8f238b8cb5483f19 = t745;
```
