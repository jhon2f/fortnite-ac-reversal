# Devirtualized pseudocode — chain driver_1403aafce

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aafce` |
| seed | `0x787b462968038499` |
| insns_emulated | `1065` |
| expected_insns | `1004` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140450082` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 908 |
| raw mem_writes | 1492 |
| stmts after lifting | 2400 |
| constant-only writes before fold | 1291 |
| constant-only writes after fold  | 1291 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 839 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff070
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3066 ^ v3064)
    t2 = (v3068 * v3064)
    t3 = (v3079 >> 0x3c)
    t4 = (v3088 >> 0x20)
    t5 = (v3090 >> (zext<64>(extract<7:0>(v3081)) & 0x3f))
    t6 = (v3106 ^ v3104)
    t7 = (v3108 * v3104)
    t8 = (v3119 >> 0x3c)
    t9 = (v3128 >> 0x20)
   t10 = (v3130 >> (zext<64>(extract<7:0>(v3121)) & 0x3f))
   t11 = (v3097 ^ v3075)
   t12 = (v3144 * v3064)
   t13 = (v3137 ^ v3115)
   t14 = (v3155 * v3104)
   t15 = (v3162 ^ v3151)
   t16 = (v3173 + v3166)
   t17 = (v3185 ^ v3183)
   t18 = (v3187 * v3183)
   t19 = (v3198 >> 0x3c)
   t20 = (v3207 >> 0x20)
   t21 = (v3209 >> (zext<64>(extract<7:0>(v3200)) & 0x3f))
   t22 = (v3216 ^ v3194)
   t23 = (v3223 * v3183)
   t24 = (v3230 ^ v3151)
   t25 = (v3241 ^ v3234)
   t26 = (v3252 ^ v3250)
   t27 = (v3265 * v3250)
   t28 = (v3276 >> 0x3c)
   t29 = (v3285 >> 0x20)
   t30 = (v3287 >> (zext<64>(extract<7:0>(v3278)) & 0x3f))
   t31 = (v3294 ^ v3272)
   t32 = (v3301 * v3250)
   t33 = (v3308 ^ v3151)
   t34 = (v3319 ^ v3312)
   t35 = (v3321 | v3243)
   t36 = concat(0x0, ((v3340 == 1) ? 0x1 : 0x0))
   t37 = (v3346 ^ v3344)
   t38 = (v3348 * v3344)
   t39 = (v3359 >> 0x3c)
   t40 = (v3368 >> 0x20)
   t41 = (v3370 >> (zext<64>(extract<7:0>(v3361)) & 0x3f))
   t42 = (v3377 ^ v3355)
   t43 = (v3384 * v3344)
   t44 = (v3391 ^ v3151)
   t45 = concat(0x0, ((v3417 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3463)
   t47 = (v3464 * v3175)
   t48 = (v3631 - v3471)
   t49 = (v3633 + 0xc2a2f)
   t50 = (v3862 - v3869)
   t51 = (v3885 + v3877)
   t52 = (v3946 ^ v3944)
   t53 = (v3948 * v3944)
   t54 = (v3959 >> 0x3c)
   t55 = (v3968 >> 0x20)
   t56 = (v3970 >> (zext<64>(extract<7:0>(v3961)) & 0x3f))
   t57 = (v3977 ^ v3955)
   t58 = (v3993 ^ v3991)
   t59 = (v3995 * v3991)
   t60 = (v4006 >> 0x3c)
   t61 = (v4015 >> 0x20)
   t62 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t63 = (v3984 * v3944)
   t64 = (v4024 ^ v4002)
   t65 = (v4035 * v3991)
   t66 = (v4042 ^ v4031)
   t67 = (v4055 ^ v4053)
   t68 = (v4057 * v4053)
   t69 = (v4068 >> 0x3c)
   t70 = (v4077 >> 0x20)
   t71 = (v4079 >> (zext<64>(extract<7:0>(v4070)) & 0x3f))
   t72 = (v4093 ^ v4046)
   t73 = (v4086 ^ v4064)
   t74 = (v4102 * v4053)
   t75 = (v4109 ^ v4031)
   t76 = (v4120 ^ v4113)
   t77 = (v4153 - v4151)
   t78 = (v4122 | v4095)
   t79 = concat(extract<63:8>(v4113), ((v4172 == 1) ? 0x1 : 0x0))
   t80 = (v4178 ^ v4176)
   t81 = (v4180 * v4176)
   t82 = (v4191 >> 0x3c)
   t83 = (v4200 >> 0x20)
   t84 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
   t85 = (v4209 ^ v4187)
   t86 = (v4285 * v4176)
   t87 = (v4292 ^ v4031)
   t88 = concat(0x0, ((v4325 == 1) ? 0x1 : 0x0))
   t89 = (v3942 ^ v4338)
   t90 = (v4340 * v4338)
   t91 = (v4351 >> 0x3c)
   t92 = (v4360 >> 0x20)
   t93 = (v4362 >> (zext<64>(extract<7:0>(v4353)) & 0x3f))
   t94 = (v4369 ^ v4347)
   t95 = (v4376 * v4338)
   t96 = (v4383 ^ v4031)
   t97 = (v4394 - v3869)
   t98 = (v4420 + v4412)
   t99 = (v4151 + v4430)
  t100 = (v4448 + v4440)
  t101 = (v4470 - v4472)
  t102 = concat(extract<63:8>(v4347), 0x1)
  t103 = (v4552 + v4472)
  t104 = (v4718 + v4387)
  t105 = (v4756 + v4748)
  t106 = (v4710 + v3471)
  t107 = (v4879 + v4462)
  t108 = zext<?>(v4995)
  t109 = zext<?>(v5056)
  t110 = zext<?>(v5147)
  t111 = zext<?>(v5208)
  t112 = zext<?>(v5239)
  t113 = zext<?>(v5270)
  t114 = zext<?>(v5451)
  t115 = zext<?>(v5542)
  t116 = zext<?>(v5603)
  t117 = zext<?>(v5694)
  t118 = (v5747 + v5745)
  t119 = (v5768 + v5745)
  t120 = (v5749 + 0x140003dc3)
  t121 = (v5797 + v5789)
  t122 = (v5839 ^ v5837)
  t123 = concat(0x0, (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0))
  t124 = (v5891 - v5841)
  t125 = (v5901 + v5893)
  t126 = (v5903 * v5879)
  t127 = (v5841 + v5835)
  t128 = (v5915 + v5911)
  t129 = (v5942 ^ v5837)
  t130 = (v5951 + v5944)
  t131 = (v5972 ^ v5837)
  t132 = (v5981 - v5974)
  t133 = (v5991 + v5983)
  t134 = (v5993 * v5879)
  t135 = (v5974 + v5835)
  t136 = (v6005 + v6001)
  t137 = (v6032 ^ v5837)
  t138 = (v5883 - v6034)
  t139 = (v6049 + v6041)
  t140 = (v6051 * v5879)
  t141 = (v6034 + v5835)
  t142 = (v6063 + v6059)
  t143 = (v6092 ^ v6090)
  t144 = (v6094 * v6090)
  t145 = (v6105 >> 0x3c)
  t146 = (v6114 >> 0x20)
  t147 = (v6116 >> (zext<64>(extract<7:0>(v6107)) & 0x3f))
  t148 = (v6132 ^ v6130)
  t149 = (v6134 * v6130)
  t150 = (v6145 >> 0x3c)
  t151 = (v6154 >> 0x20)
  t152 = (v6156 >> (zext<64>(extract<7:0>(v6147)) & 0x3f))
  t153 = (v6123 ^ v6101)
  t154 = (v6170 * v6090)
  t155 = (v6163 ^ v6141)
  t156 = (v6181 * v6130)
  t157 = (v6188 ^ v6177)
  t158 = (v6199 + v6192)
  t159 = (v6211 ^ v6209)
  t160 = (v6213 * v6209)
  t161 = (v6224 >> 0x3c)
  t162 = (v6233 >> 0x20)
  t163 = (v6235 >> (zext<64>(extract<7:0>(v6226)) & 0x3f))
  t164 = (v6242 ^ v6220)
  t165 = (v6249 * v6209)
  t166 = (v6256 ^ v6177)
  t167 = (v6267 ^ v6260)
  t168 = (v6278 ^ v6276)
  t169 = (v6291 * v6276)
  t170 = (v6302 >> 0x3c)
  t171 = (v6311 >> 0x20)
  t172 = (v6313 >> (zext<64>(extract<7:0>(v6304)) & 0x3f))
  t173 = (v6320 ^ v6298)
  t174 = (v6327 * v6276)
  t175 = (v6334 ^ v6177)
  t176 = (v6345 ^ v6338)
  t177 = (v6347 | v6269)
  t178 = concat(0x0, ((v6366 == 1) ? 0x1 : 0x0))
  t179 = (v6372 ^ v6370)
  t180 = (v6374 * v6370)
  t181 = (v6385 >> 0x3c)
  t182 = (v6394 >> 0x20)
  t183 = (v6396 >> (zext<64>(extract<7:0>(v6387)) & 0x3f))
  t184 = (v6403 ^ v6381)
  t185 = (v6410 * v6370)
  t186 = (v6417 ^ v6177)
  t187 = concat(0x0, ((v6443 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v6489)
  t189 = (v6490 * v6201)
  t190 = zext<?>(v6646)
  t191 = concat(extract<63:8>(v6647), ((((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6649)))
  t192 = (v6658 - v6497)
  t193 = (v6660 + 0xc2a2f)
  t194 = zext<?>(v6688)
  t195 = (v6679 * v6689)
  t196 = concat(extract<63:8>(v6647), 0x0)
  t197 = (v6702 + v6497)
  t198 = (v6891 - v6898)
  t199 = (v6914 + v6906)
  t200 = concat(0x0, (((~(v6952) & ~(v6956)) == 1) ? 0x1 : 0x0))
  t201 = (v6975 ^ v6973)
  t202 = (v6977 * v6973)
  t203 = (v6988 >> 0x3c)
  t204 = (v6997 >> 0x20)
  t205 = (v6999 >> (zext<64>(extract<7:0>(v6990)) & 0x3f))
  t206 = (v7006 ^ v6984)
  t207 = (v7022 ^ v7020)
  t208 = (v7024 * v7020)
  t209 = (v7035 >> 0x3c)
  t210 = (v7044 >> 0x20)
  t211 = (v7046 >> (zext<64>(extract<7:0>(v7037)) & 0x3f))
  t212 = (v7013 * v6973)
  t213 = (v7053 ^ v7031)
  t214 = (v7064 * v7020)
  t215 = (v7071 ^ v7060)
  t216 = (v7084 ^ v7082)
  t217 = (v7086 * v7082)
  t218 = (v7097 >> 0x3c)
  t219 = (v7106 >> 0x20)
  t220 = (v7108 >> (zext<64>(extract<7:0>(v7099)) & 0x3f))
  t221 = (v7122 ^ v7075)
  t222 = (v7115 ^ v7093)
  t223 = (v7131 * v7082)
  t224 = (v7138 ^ v7060)
  t225 = (v7149 ^ v7142)
  t226 = zext<?>(v7158)
  t227 = zext<?>(v7161)
  t228 = zext<?>(v7170)
  t229 = (v7186 - v7184)
  t230 = (v7188 * v7171)
  t231 = (v7151 | v7124)
  t232 = concat(extract<63:8>(v7142), ((v7205 == 1) ? 0x1 : 0x0))
  t233 = (v7211 ^ v7209)
  t234 = (v7213 * v7209)
  t235 = (v7224 >> 0x3c)
  t236 = (v7233 >> 0x20)
  t237 = (v7235 >> (zext<64>(extract<7:0>(v7226)) & 0x3f))
  t238 = (v7242 ^ v7220)
  t239 = (v7318 * v7209)
  t240 = concat(0x0, ((((~(v6952) & ~(v6956)) == 1) ? 0x1 : 0x0) & ((v7205 == 1) ? 0x1 : 0x0)))
  t241 = (v7325 ^ v7060)
  t242 = concat(0x0, ((v7358 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v7363)
  t244 = zext<?>(v7366)
  t245 = (v6971 ^ v7374)
  t246 = (v7376 * v7374)
  t247 = (v7387 >> 0x3c)
  t248 = (v7396 >> 0x20)
  t249 = (v7398 >> (zext<64>(extract<7:0>(v7389)) & 0x3f))
  t250 = (v7405 ^ v7383)
  t251 = (v7412 * v7374)
  t252 = (v7419 ^ v7060)
  t253 = (v7430 - v6898)
  t254 = (v7440 - v7196)
  t255 = (v7456 + v7448)
  t256 = (v7184 + v7466)
  t257 = (v7468 + v7196)
  t258 = (v7484 + v7476)
  t259 = (v7458 * v7367)
  t260 = (v7486 + v7494)
  t261 = (v7518 | v7171)
  t262 = zext<?>(v7529)
  t263 = concat(extract<63:8>(v7530), ~(extract<7:0>(v7527)))
  t264 = concat(extract<63:8>(v7383), ((v5852 == 1) ? 0x1 : 0x0))
  t265 = concat(extract<63:8>(v7530), (~(extract<7:0>(v7527)) | ((v5852 == 1) ? 0x1 : 0x0)))
  t266 = concat(extract<63:8>(v7560), 0x1)
  t267 = concat(extract<63:8>(v7560), (0x1 | ((v5852 == 1) ? 0x1 : 0x0)))
  t268 = concat(extract<63:8>(v7560), ((0x1 | ((v5852 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v7527)) | ((v5852 == 1) ? 0x1 : 0x0))))
  t269 = zext<?>(v7581)
  t270 = (v7582 | v7520)
  t271 = (v7584 * v7510)
  t272 = -(v7556)
  t273 = (v7635 | v7637)
  t274 = (v7648 * v7627)
  t275 = (v7655 + v7556)
  t276 = (v7678 ^ v7527)
  t277 = (v7680 - v7562)
  t278 = (v7695 + v7687)
  t279 = (v7697 * v7520)
  t280 = (v7705 + v7562)
  t281 = (v7728 ^ v7527)
  t282 = (v7466 + v7737)
  t283 = (v7747 + v7739)
  t284 = (v7739 - v7730)
  t285 = (v7765 + v7757)
  t286 = (v7767 * v7171)
  t287 = (v7757 + v7423)
  t288 = (v7779 - v7775)
  t289 = (v7795 + v7787)
  t290 = (v7797 * v7367)
  t291 = (v7775 + v7730)
  t292 = (v7817 + v7809)
  t293 = (v7819 + v7805)
  t294 = (v7749 + v6497)
  t295 = (v7874 * v7867)
  t296 = (v7867 * v7880)
  t297 = (v7886 + v7882)
  t298 = (v7888 * v7520)
  t299 = (v7876 + v7737)
  t300 = (v7900 + v7896)
  t301 = (v7916 + v7908)
  t302 = (v7918 + v7498)
  t303 = extract<63:56>(v2048)
  t304 = extract<55:48>(v2048)
  t305 = extract<47:40>(v2048)
  t306 = extract<39:32>(v2048)
  t307 = extract<31:24>(v2048)
  t308 = extract<23:16>(v2048)
  t309 = extract<15:8>(v2048)
  t310 = extract<63:56>(v2050)
  t311 = extract<55:48>(v2050)
  t312 = extract<47:40>(v2050)
  t313 = extract<39:32>(v2050)
  t314 = extract<31:24>(v2050)
  t315 = extract<23:16>(v2050)
  t316 = extract<15:8>(v2050)
  t317 = extract<63:56>(v2054)
  t318 = extract<55:48>(v2054)
  t319 = extract<47:40>(v2054)
  t320 = extract<39:32>(v2054)
  t321 = extract<31:24>(v2054)
  t322 = extract<23:16>(v2054)
  t323 = extract<15:8>(v2054)
  t324 = extract<63:56>(v2058)
  t325 = extract<55:48>(v2058)
  t326 = extract<47:40>(v2058)
  t327 = extract<39:32>(v2058)
  t328 = extract<31:24>(v2058)
  t329 = extract<23:16>(v2058)
  t330 = extract<15:8>(v2058)
  t331 = extract<63:56>(v2056)
  t332 = extract<55:48>(v2056)
  t333 = extract<47:40>(v2056)
  t334 = extract<39:32>(v2056)
  t335 = extract<31:24>(v2056)
  t336 = extract<23:16>(v2056)
  t337 = extract<15:8>(v2056)
  t338 = extract<63:56>(v2051)
  t339 = extract<55:48>(v2051)
  t340 = extract<47:40>(v2051)
  t341 = extract<39:32>(v2051)
  t342 = extract<31:24>(v2051)
  t343 = extract<23:16>(v2051)
  t344 = extract<15:8>(v2051)
  t345 = extract<63:56>(v2053)
  t346 = extract<55:48>(v2053)
  t347 = extract<47:40>(v2053)
  t348 = extract<39:32>(v2053)
  t349 = extract<31:24>(v2053)
  t350 = extract<23:16>(v2053)
  t351 = extract<15:8>(v2053)
  t352 = extract<63:56>(v2055)
  t353 = extract<55:48>(v2055)
  t354 = extract<47:40>(v2055)
  t355 = extract<39:32>(v2055)
  t356 = extract<31:24>(v2055)
  t357 = extract<23:16>(v2055)
  t358 = extract<15:8>(v2055)
  t359 = extract<63:56>(v2057)
  t360 = extract<55:48>(v2057)
  t361 = extract<47:40>(v2057)
  t362 = extract<39:32>(v2057)
  t363 = extract<31:24>(v2057)
  t364 = extract<23:16>(v2057)
  t365 = extract<15:8>(v2057)
  t366 = extract<63:56>(v2403)
  t367 = extract<55:48>(v2403)
  t368 = extract<47:40>(v2403)
  t369 = extract<39:32>(v2403)
  t370 = extract<31:24>(v2403)
  t371 = extract<23:16>(v2403)
  t372 = extract<15:8>(v2403)
  t373 = extract<63:56>(v2059)
  t374 = extract<55:48>(v2059)
  t375 = extract<47:40>(v2059)
  t376 = extract<39:32>(v2059)
  t377 = extract<31:24>(v2059)
  t378 = extract<23:16>(v2059)
  t379 = extract<15:8>(v2059)
  t380 = extract<63:56>(v2049)
  t381 = extract<55:48>(v2049)
  t382 = extract<47:40>(v2049)
  t383 = extract<39:32>(v2049)
  t384 = extract<31:24>(v2049)
  t385 = extract<23:16>(v2049)
  t386 = extract<15:8>(v2049)
  t387 = extract<63:56>(v2807)
  t388 = extract<55:48>(v2807)
  t389 = extract<47:40>(v2807)
  t390 = extract<39:32>(v2807)
  t391 = extract<31:24>(v2807)
  t392 = extract<23:16>(v2807)
  t393 = extract<15:8>(v2807)
  t394 = (v3395 - v3402)
  t395 = (extract<31:0>(v3421) & extract<31:0>(v3342))
  t396 = extract<63:56>(v3471)
  t397 = extract<55:48>(v3471)
  t398 = extract<47:40>(v3471)
  t399 = extract<39:32>(v3471)
  t400 = extract<31:24>(v3471)
  t401 = extract<23:16>(v3471)
  t402 = extract<15:8>(v3471)
  t403 = extract<63:56>(v4242)
  t404 = extract<55:48>(v4242)
  t405 = extract<47:40>(v4242)
  t406 = extract<39:32>(v4242)
  t407 = extract<31:24>(v4242)
  t408 = extract<23:16>(v4242)
  t409 = extract<15:8>(v4242)
  t410 = (v4303 - v4310)
  t411 = extract<63:56>(v4462)
  t412 = extract<55:48>(v4462)
  t413 = extract<47:40>(v4462)
  t414 = extract<39:32>(v4462)
  t415 = extract<31:24>(v4462)
  t416 = extract<23:16>(v4462)
  t417 = extract<15:8>(v4462)
  t418 = extract<63:56>(v4556)
  t419 = extract<55:48>(v4556)
  t420 = extract<47:40>(v4556)
  t421 = extract<39:32>(v4556)
  t422 = extract<31:24>(v4556)
  t423 = extract<23:16>(v4556)
  t424 = extract<15:8>(v4556)
  t425 = extract<63:56>(v4807)
  t426 = extract<55:48>(v4807)
  t427 = extract<47:40>(v4807)
  t428 = extract<39:32>(v4807)
  t429 = extract<31:24>(v4807)
  t430 = extract<23:16>(v4807)
  t431 = extract<15:8>(v4807)
  t432 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t433 = concat(v4629, v4630, v4631, v4632, v4633, v4634, v4635, v4636, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t434 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t435 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t436 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v2461, v2462, v2463, v2464, v2465, v2466, v2467, v2468)
  t437 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t438 = concat(v4576, v4577, v4578, v4579, v4580, v4581, v4582, v4583, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t439 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t440 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t441 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v4565, v4566, v4567, v4568, v4569, v4570, v4571, v4572)
  t442 = extract<63:56>(v5749)
  t443 = extract<55:48>(v5749)
  t444 = extract<47:40>(v5749)
  t445 = extract<39:32>(v5749)
  t446 = extract<31:24>(v5749)
  t447 = extract<23:16>(v5749)
  t448 = extract<15:8>(v5749)
  t449 = extract<63:56>(v5770)
  t450 = extract<55:48>(v5770)
  t451 = extract<47:40>(v5770)
  t452 = extract<39:32>(v5770)
  t453 = extract<31:24>(v5770)
  t454 = extract<23:16>(v5770)
  t455 = extract<15:8>(v5770)
  t456 = extract<63:56>(v4905)
  t457 = extract<55:48>(v4905)
  t458 = extract<47:40>(v4905)
  t459 = extract<39:32>(v4905)
  t460 = extract<31:24>(v4905)
  t461 = extract<23:16>(v4905)
  t462 = extract<15:8>(v4905)
  t463 = (v5837 - v5848)
  t464 = ((v5852 == 1) ? 0x1 : 0x0)
  t465 = (v5837 - v5862)
  t466 = extract<63:56>(v5923)
  t467 = extract<55:48>(v5923)
  t468 = extract<47:40>(v5923)
  t469 = extract<39:32>(v5923)
  t470 = extract<31:24>(v5923)
  t471 = extract<23:16>(v5923)
  t472 = extract<15:8>(v5923)
  t473 = extract<63:56>(v5953)
  t474 = extract<55:48>(v5953)
  t475 = extract<47:40>(v5953)
  t476 = extract<39:32>(v5953)
  t477 = extract<31:24>(v5953)
  t478 = extract<23:16>(v5953)
  t479 = extract<15:8>(v5953)
  t480 = extract<63:56>(v6013)
  t481 = extract<55:48>(v6013)
  t482 = extract<47:40>(v6013)
  t483 = extract<39:32>(v6013)
  t484 = extract<31:24>(v6013)
  t485 = extract<23:16>(v6013)
  t486 = extract<15:8>(v6013)
  t487 = extract<63:56>(v6071)
  t488 = extract<55:48>(v6071)
  t489 = extract<47:40>(v6071)
  t490 = extract<39:32>(v6071)
  t491 = extract<31:24>(v6071)
  t492 = extract<23:16>(v6071)
  t493 = extract<15:8>(v6071)
  t494 = extract<63:56>(v5833)
  t495 = extract<55:48>(v5833)
  t496 = extract<47:40>(v5833)
  t497 = extract<39:32>(v5833)
  t498 = extract<31:24>(v5833)
  t499 = extract<23:16>(v5833)
  t500 = extract<15:8>(v5833)
  t501 = (v6421 - v6428)
  t502 = (extract<31:0>(v6447) & extract<31:0>(v6368))
  t503 = extract<31:0>(v5879)
  t504 = extract<63:56>(v6497)
  t505 = extract<55:48>(v6497)
  t506 = extract<47:40>(v6497)
  t507 = extract<39:32>(v6497)
  t508 = extract<31:24>(v6497)
  t509 = extract<23:16>(v6497)
  t510 = extract<15:8>(v6497)
  t511 = ((((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6649))
  t512 = zext<?>(v6687)
  t513 = extract<63:56>(v6689)
  t514 = extract<55:48>(v6689)
  t515 = extract<47:40>(v6689)
  t516 = extract<39:32>(v6689)
  t517 = extract<31:24>(v6688)
  t518 = extract<23:16>(v6688)
  t519 = extract<15:8>(v6688)
  t520 = (v6649 - v6941)
  t521 = extract<63:56>(v6649)
  t522 = extract<55:48>(v6649)
  t523 = extract<47:40>(v6649)
  t524 = extract<39:32>(v6649)
  t525 = extract<31:24>(v6649)
  t526 = extract<23:16>(v6649)
  t527 = extract<15:8>(v6649)
  t528 = extract<31:0>(v6649)
  t529 = (v7158 & extract<31:0>(v6969))
  t530 = extract<7:0>(v7161)
  t531 = zext<?>(v7169)
  t532 = extract<63:56>(v7171)
  t533 = extract<55:48>(v7171)
  t534 = extract<47:40>(v7171)
  t535 = extract<39:32>(v7171)
  t536 = extract<31:24>(v7170)
  t537 = extract<23:16>(v7170)
  t538 = extract<15:8>(v7170)
  t539 = extract<63:56>(v7249)
  t540 = extract<55:48>(v7249)
  t541 = extract<47:40>(v7249)
  t542 = extract<39:32>(v7249)
  t543 = extract<31:24>(v7249)
  t544 = extract<23:16>(v7249)
  t545 = extract<15:8>(v7249)
  t546 = extract<63:56>(v7305)
  t547 = extract<55:48>(v7305)
  t548 = extract<47:40>(v7305)
  t549 = extract<39:32>(v7305)
  t550 = extract<31:24>(v7305)
  t551 = extract<23:16>(v7305)
  t552 = extract<15:8>(v7305)
  t553 = (v7336 - v7343)
  t554 = ((((~(v6952) & ~(v6956)) == 1) ? 0x1 : 0x0) & ((v7205 == 1) ? 0x1 : 0x0))
  t555 = zext<?>(v7362)
  t556 = (extract<31:0>(v7360) & v7363)
  t557 = extract<31:0>(v7527)
  t558 = ((0x1 | ((v5852 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v7527)) | ((v5852 == 1) ? 0x1 : 0x0)))
  t559 = zext<?>(v7580)
  t560 = extract<63:56>(v7498)
  t561 = extract<55:48>(v7498)
  t562 = extract<47:40>(v7498)
  t563 = extract<39:32>(v7498)
  t564 = extract<31:24>(v7498)
  t565 = extract<23:16>(v7498)
  t566 = extract<15:8>(v7498)
  t567 = extract<63:56>(v7595)
  t568 = extract<55:48>(v7595)
  t569 = extract<47:40>(v7595)
  t570 = extract<39:32>(v7595)
  t571 = extract<31:24>(v7595)
  t572 = extract<23:16>(v7595)
  t573 = extract<15:8>(v7595)
  t574 = extract<63:56>(v7659)
  t575 = extract<55:48>(v7659)
  t576 = extract<47:40>(v7659)
  t577 = extract<39:32>(v7659)
  t578 = extract<31:24>(v7659)
  t579 = extract<23:16>(v7659)
  t580 = extract<15:8>(v7659)
  t581 = extract<63:56>(v7709)
  t582 = extract<55:48>(v7709)
  t583 = extract<47:40>(v7709)
  t584 = extract<39:32>(v7709)
  t585 = extract<31:24>(v7709)
  t586 = extract<23:16>(v7709)
  t587 = extract<15:8>(v7709)
  t588 = extract<63:56>(v7827)
  t589 = extract<55:48>(v7827)
  t590 = extract<47:40>(v7827)
  t591 = extract<39:32>(v7827)
  t592 = extract<31:24>(v7827)
  t593 = extract<23:16>(v7827)
  t594 = extract<15:8>(v7827)
  t595 = extract<63:56>(v7846)
  t596 = extract<55:48>(v7846)
  t597 = extract<47:40>(v7846)
  t598 = extract<39:32>(v7846)
  t599 = extract<31:24>(v7846)
  t600 = extract<23:16>(v7846)
  t601 = extract<15:8>(v7846)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140231540: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b4d881: mov rbp, rsp
    rbp = v2783;

    // 0x142b4d88b: mov r13, r12
    r13 = v2673;

    // 0x142b4d88e: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x142b4d896: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142b4d89e: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x142b4d8e2: mov rdx, rcx
    rdx = v2857;

    // 0x142b4d8fc: add r8, rsi
    r8 = v2889;

    // 0x142b4d92e: mov rdx, rcx
    rdx = v2857;

    // 0x142b4d948: add r8, rsi
    r8 = v2979;

    // 0x142b4d976: add rsi, rdx
    rsi = v3037;

    // 0x142b4d98a: mov rsi, r10
    rsi = v2807;

    // 0x142b4d98d: xor rsi, rdx
    rsi = t1;

    // 0x142b4d990: imul rsi, rdx
    rsi = t2;

    // 0x142b4d994: mov rcx, rsi
    rcx = v3075;

    // 0x142b4d997: shr rcx, 0x3c
    rcx = t3;

    // 0x142b4d99b: mov rax, rsi
    rax = v3075;

    // 0x142b4d99e: shr rax, 0x20
    rax = t4;

    // 0x142b4d9a2: shr rax, cl
    rax = t5;

    // 0x142b4d9af: mov r8, r10
    r8 = v2807;

    // 0x142b4d9b2: xor r8, rdi
    r8 = t6;

    // 0x142b4d9b5: imul r8, rdi
    r8 = t7;

    // 0x142b4d9b9: mov rcx, r8
    rcx = v3115;

    // 0x142b4d9bc: shr rcx, 0x3c
    rcx = t8;

    // 0x142b4d9c0: mov r9, r8
    r9 = v3115;

    // 0x142b4d9c3: shr r9, 0x20
    r9 = t9;

    // 0x142b4d9c7: shr r9, cl
    r9 = t10;

    // 0x142b4d9ca: xor rax, rsi
    rax = t11;

    // 0x142b4d9cd: imul rax, rdx
    rax = t12;

    // 0x142b4d9d1: xor r9, r8
    r9 = t13;

    // 0x142b4d9d4: imul r9, rdi
    r9 = t14;

    // 0x142b4d9d8: xor r9, rax
    r9 = t15;

    // 0x142b4d9e5: add rsi, r9
    rsi = t16;

    // 0x142b4d9f2: mov rdi, r10
    rdi = v2807;

    // 0x142b4d9f5: xor rdi, rdx
    rdi = t17;

    // 0x142b4d9f8: imul rdi, rdx
    rdi = t18;

    // 0x142b4d9fc: mov rcx, rdi
    rcx = v3194;

    // 0x142b4d9ff: shr rcx, 0x3c
    rcx = t19;

    // 0x142b4da03: mov r8, rdi
    r8 = v3194;

    // 0x142b4da06: shr r8, 0x20
    r8 = t20;

    // 0x142b4da0a: shr r8, cl
    r8 = t21;

    // 0x142b4da0d: xor r8, rdi
    r8 = t22;

    // 0x142b4da10: imul r8, rdx
    r8 = t23;

    // 0x142b4da14: xor r8, rax
    r8 = t24;

    // 0x142b4da21: xor rdx, r8
    rdx = t25;

    // 0x142b4da2e: mov r8, r10
    r8 = v2807;

    // 0x142b4da35: xor r8, rdi
    r8 = t26;

    // 0x142b4da38: imul r8, rdi
    r8 = t27;

    // 0x142b4da3c: mov rcx, r8
    rcx = v3272;

    // 0x142b4da3f: shr rcx, 0x3c
    rcx = t28;

    // 0x142b4da43: mov r9, r8
    r9 = v3272;

    // 0x142b4da46: shr r9, 0x20
    r9 = t29;

    // 0x142b4da4a: shr r9, cl
    r9 = t30;

    // 0x142b4da4d: xor r9, r8
    r9 = t31;

    // 0x142b4da50: imul r9, rdi
    r9 = t32;

    // 0x142b4da54: xor r9, rax
    r9 = t33;

    // 0x142b4da61: xor rcx, r9
    rcx = t34;

    // 0x142b4da66: or rcx, rdx
    rcx = t35;

    // 0x142b4da69: sete dil
    rdi = t36;

    // 0x142b4da77: mov r8, r10
    r8 = v2807;

    // 0x142b4da7a: xor r8, rdx
    r8 = t37;

    // 0x142b4da7d: imul r8, rdx
    r8 = t38;

    // 0x142b4da81: mov rcx, r8
    rcx = v3355;

    // 0x142b4da84: shr rcx, 0x3c
    rcx = t39;

    // 0x142b4da88: mov r9, r8
    r9 = v3355;

    // 0x142b4da8b: shr r9, 0x20
    r9 = t40;

    // 0x142b4da8f: shr r9, cl
    r9 = t41;

    // 0x142b4da92: xor r9, r8
    r9 = t42;

    // 0x142b4da95: imul r9, rdx
    r9 = t43;

    // 0x142b4da99: xor r9, rax
    r9 = t44;

    // 0x142b4daac: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142b4dab4: sete r10b
    r10 = t45;

    // 0x142b4dac2: mov r9, rdx
    r9 = v3419;

    // 0x142b4dac5: xor r9, r8
    r9 = v3423;

    // 0x142b4dacc: mov rcx, r9
    rcx = v3434;

    // 0x142b4dad3: mov rax, r9
    rax = v3434;

    // 0x142b4dadd: and r10d, edi
    r10 = t46;

    // 0x142b4dae0: imul r10, rsi
    r10 = t47;

    // 0x142b4daf5: mov r8, rdx
    r8 = v3419;

    // 0x142b4daf8: xor r8, rdi
    r8 = v3486;

    // 0x142b4daff: mov rcx, r8
    rcx = v3497;

    // 0x142b4db06: mov rsi, r8
    rsi = v3497;

    // 0x142b4db24: mov r8, rdx
    r8 = v3419;

    // 0x142b4db27: xor r8, rdi
    r8 = v3544;

    // 0x142b4db2e: mov rcx, r8
    rcx = v3555;

    // 0x142b4db35: mov r9, r8
    r9 = v3555;

    // 0x142b4db66: mov r9, r11
    r9 = v2811;

    // 0x142b4db76: sub r11, r10
    r11 = t48;

    // 0x142b4db7d: add r11, 0xc2a2f
    r11 = t49;

    // 0x142b4dba3: mov rdi, rdx
    rdi = v3419;

    // 0x142b4dba6: xor rdi, rsi
    rdi = v3697;

    // 0x142b4dbad: mov rcx, rdi
    rcx = v3708;

    // 0x142b4dbb4: mov r8, rdi
    r8 = v3708;

    // 0x142b4dbe1: mov r8, rcx
    r8 = v3789;

    // 0x142b4dbee: xor rdx, rsi
    rdx = v3793;

    // 0x142b4dbf5: mov rcx, rdx
    rcx = v3802;

    // 0x142b4dbfc: mov rdi, rdx
    rdi = v3802;

    // 0x142b4dc1a: add r11, r10
    r11 = v3471;

    // 0x142b4dc1d: sub rdi, r11
    rdi = t50;

    // 0x142b4dc2a: add rax, rdi
    rax = t51;

    // 0x142b4dc31: mov r15, rax
    r15 = v3895;

    // 0x142b4dc4f: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x142b4dc5e: mov r8, r10
    r8 = v3942;

    // 0x142b4dc61: xor r8, rsi
    r8 = t52;

    // 0x142b4dc64: imul r8, rsi
    r8 = t53;

    // 0x142b4dc68: mov rcx, r8
    rcx = v3955;

    // 0x142b4dc6b: shr rcx, 0x3c
    rcx = t54;

    // 0x142b4dc6f: mov rax, r8
    rax = v3955;

    // 0x142b4dc72: shr rax, 0x20
    rax = t55;

    // 0x142b4dc76: shr rax, cl
    rax = t56;

    // 0x142b4dc79: xor rax, r8
    rax = t57;

    // 0x142b4dc86: mov r14, r10
    r14 = v3942;

    // 0x142b4dc89: xor r14, rbx
    r14 = t58;

    // 0x142b4dc8c: imul r14, rbx
    r14 = t59;

    // 0x142b4dc90: mov rcx, r14
    rcx = v4002;

    // 0x142b4dc93: shr rcx, 0x3c
    rcx = t60;

    // 0x142b4dc97: mov r8, r14
    r8 = v4002;

    // 0x142b4dc9a: shr r8, 0x20
    r8 = t61;

    // 0x142b4dc9e: shr r8, cl
    r8 = t62;

    // 0x142b4dca1: imul rax, rsi
    rax = t63;

    // 0x142b4dca5: xor r8, r14
    r8 = t64;

    // 0x142b4dca8: imul r8, rbx
    r8 = t65;

    // 0x142b4dcac: xor r8, rax
    r8 = t66;

    // 0x142b4dcb9: mov rbx, r10
    rbx = v3942;

    // 0x142b4dcbc: xor rbx, rsi
    rbx = t67;

    // 0x142b4dcbf: imul rbx, rsi
    rbx = t68;

    // 0x142b4dcc3: mov rcx, rbx
    rcx = v4064;

    // 0x142b4dcc6: shr rcx, 0x3c
    rcx = t69;

    // 0x142b4dcca: mov r14, rbx
    r14 = v4064;

    // 0x142b4dccd: shr r14, 0x20
    r14 = t70;

    // 0x142b4dcd1: shr r14, cl
    r14 = t71;

    // 0x142b4dcde: xor rcx, r8
    rcx = t72;

    // 0x142b4dce1: xor r14, rbx
    r14 = t73;

    // 0x142b4dce4: imul r14, rsi
    r14 = t74;

    // 0x142b4dce8: xor r14, rax
    r14 = t75;

    // 0x142b4dcf5: xor rbx, r14
    rbx = t76;

    // 0x142b4dd05: lea r8, [r11 + r15]
    r8 = v3869;

    // 0x142b4dd13: sub rsi, r8
    rsi = t77;

    // 0x142b4dd1a: or rbx, rcx
    rbx = t78;

    // 0x142b4dd1d: sete r14b
    r14 = t79;

    // 0x142b4dd2b: mov r9, r10
    r9 = v3942;

    // 0x142b4dd2e: xor r9, rbx
    r9 = t80;

    // 0x142b4dd31: imul r9, rbx
    r9 = t81;

    // 0x142b4dd35: mov rcx, r9
    rcx = v4187;

    // 0x142b4dd38: shr rcx, 0x3c
    rcx = t82;

    // 0x142b4dd3c: mov rdx, r9
    rdx = v4187;

    // 0x142b4dd3f: shr rdx, 0x20
    rdx = t83;

    // 0x142b4dd43: shr rdx, cl
    rdx = t84;

    // 0x142b4dd46: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142b4dd4e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142b4dd5a: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142b4dd66: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x142b4dd7c: mov r12, qword ptr [rbp - 0x80]
    r12 = v2897;

    // 0x142b4dd80: mov r15, qword ptr [rbp - 0x78]
    r15 = v2927;

    // 0x142b4dd88: xor rdx, r9
    rdx = t85;

    // 0x142b4dd8b: imul rdx, rbx
    rdx = t86;

    // 0x142b4dd92: xor rdx, rax
    rdx = t87;

    // 0x142b4dda5: sete r9b
    r9 = t88;

    // 0x142b4ddba: xor r10, rdx
    r10 = t89;

    // 0x142b4ddbd: imul r10, rdx
    r10 = t90;

    // 0x142b4ddc1: mov rcx, r10
    rcx = v4347;

    // 0x142b4ddc4: shr rcx, 0x3c
    rcx = t91;

    // 0x142b4ddc8: mov rdi, r10
    rdi = v4347;

    // 0x142b4ddcb: shr rdi, 0x20
    rdi = t92;

    // 0x142b4ddcf: shr rdi, cl
    rdi = t93;

    // 0x142b4ddd2: xor rdi, r10
    rdi = t94;

    // 0x142b4ddd5: imul rdi, rdx
    rdi = t95;

    // 0x142b4ddd9: xor rdi, rax
    rdi = t96;

    // 0x142b4dddc: mov rax, rdi
    rax = v4387;

    // 0x142b4dddf: sub rax, r11
    rax = t97;

    // 0x142b4dde2: sub rax, qword ptr [rbp - 0x28]
    rax = v4396;

    // 0x142b4dde6: sub rax, rsi
    rax = v4404;

    // 0x142b4ddf3: add rcx, rax
    rcx = t98;

    // 0x142b4ddf6: mov r14, qword ptr [rbp - 0x18]
    r14 = v4216;

    // 0x142b4ddfa: add r8, r14
    r8 = t99;

    // 0x142b4ddfd: add r8, rsi
    r8 = v4432;

    // 0x142b4de0a: add r12, r8
    r12 = t100;

    // 0x142b4de11: add r12, rcx
    r12 = v4450;

    // 0x142b4de14: mov r15, qword ptr [rbp - 0x70]
    r15 = v2807;

    // 0x142b4de18: mov rax, qword ptr [rbp - 0x20]
    rax = v4255;

    // 0x142b4de1c: sub r15, rax
    r15 = t101;

    // 0x142b4de1f: mov rcx, r9
    rcx = v4331;

    // 0x142b4de22: or rcx, qword ptr [rbp - 0x10]
    rcx = v4138;

    // 0x142b4de26: mov r11, qword ptr [rbp - 0x38]
    r11 = v3622;

    // 0x142b4de2f: mov r10b, byte ptr [rbp - 1]
    r10 = t102;

    // 0x142b4de36: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3771;

    // 0x142b4de48: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2987;

    // 0x142b4de5d: mov r8, qword ptr [rbp - 0x88]
    r8 = v3045;

    // 0x142b4de76: or r8, rcx
    r8 = v4543;

    // 0x142b4de79: imul r8, r15
    r8 = v4474;

    // 0x142b4de7d: add r8, rax
    r8 = t103;

    // 0x142b4de8b: mov r10, qword ptr [rbp - 0x30]
    r10 = v4242;

    // 0x142b4de8f: sub r10, rsi
    r10 = v4586;

    // 0x142b4de92: mov r8, rcx
    r8 = v4484;

    // 0x142b4de95: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3660;

    // 0x142b4de99: or r8, rbx
    r8 = v4598;

    // 0x142b4de9c: mov r15, qword ptr [rbp - 0x48]
    r15 = v3833;

    // 0x142b4dea0: or r8, r15
    r8 = v4607;

    // 0x142b4dea7: add r8, rsi
    r8 = v4519;

    // 0x142b4debe: sub rsi, rdx
    rsi = v4641;

    // 0x142b4ded2: add r8, rdx
    r8 = v4525;

    // 0x142b4dee9: mov r10, qword ptr [rbp - 0x40]
    r10 = v4229;

    // 0x142b4df12: add r14, rdi
    r14 = t104;

    // 0x142b4df15: sub r14, r8
    r14 = v4740;

    // 0x142b4df22: add rdi, r14
    rdi = t105;

    // 0x142b4df29: add r8, rdx
    r8 = v4691;

    // 0x142b4df39: add rdx, rdi
    rdx = v4780;

    // 0x142b4df43: add rsi, qword ptr [rbp - 0x68]
    rsi = t106;

    // 0x142b4df4e: mov rdi, r15
    rdi = v4607;

    // 0x142b4df51: or rdi, rbx
    rdi = v4598;

    // 0x142b4df7a: add rsi, rdi
    rsi = v4847;

    // 0x142b4df81: add rdx, r10
    rdx = v4698;

    // 0x142b4df84: add rdx, rsi
    rdx = v4861;

    // 0x142b4df94: add rcx, r12
    rcx = t107;

    // 0x142b4df97: mov r12, r13
    r12 = v2805;

    // 0x142b4dfa1: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v4788;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v4807;

    // 0x14038d65a: mov rsp, r12
    rsp = v4895;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t108;
    zmm0 = t109;
    zmm0 = t110;
    zmm0 = t111;
    zmm0 = t112;
    zmm0 = t113;
    zmm0 = t114;
    zmm0 = t115;
    zmm0 = t116;
    zmm0 = t117;

    // 0x14038d691: mov r12, rsp
    r12 = v5717;

    // 0x141ff1ce4: mov rax, qword ptr [r12]
    rax = v4462;

    // 0x141ff1cf2: add rcx, rax
    rcx = t118;

    // 0x141ff1d03: add rdx, rax
    rdx = t119;

    // 0x141ff1d0e: add rcx, qword ptr [r12 + 0xc0]
    rcx = t120;

    // 0x141ff1d20: add rax, rcx
    rax = t121;

    // 0x142b4d881: mov rbp, rsp
    rbp = v5809;

    // 0x142b4d88b: mov r13, r12
    r13 = v5726;

    // 0x142b4d88e: mov r10, qword ptr [r12 + 0x88]
    r10 = v4556;

    // 0x142b4d89e: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v5770;

    // 0x142b4d8b0: xor r8, r11
    r8 = t122;

    // 0x142b4d8d4: seta r15b
    r15 = t123;

    // 0x142b4d8e2: mov rdx, rcx
    rdx = v5883;

    // 0x142b4d8e5: sub rdx, r8
    rdx = t124;

    // 0x142b4d8f2: add rsi, rdx
    rsi = t125;

    // 0x142b4d8f5: imul rsi, r15
    rsi = t126;

    // 0x142b4d8f9: add r8, rax
    r8 = t127;

    // 0x142b4d8fc: add r8, rsi
    r8 = t128;

    // 0x142b4d90d: xor rdx, r11
    rdx = t129;

    // 0x142b4d91a: add rsi, rdx
    rsi = t130;

    // 0x142b4d92b: xor r8, r11
    r8 = t131;

    // 0x142b4d92e: mov rdx, rcx
    rdx = v5883;

    // 0x142b4d931: sub rdx, r8
    rdx = t132;

    // 0x142b4d93e: add rsi, rdx
    rsi = t133;

    // 0x142b4d941: imul rsi, r15
    rsi = t134;

    // 0x142b4d945: add r8, rax
    r8 = t135;

    // 0x142b4d948: add r8, rsi
    r8 = t136;

    // 0x142b4d95c: xor rsi, r11
    rsi = t137;

    // 0x142b4d95f: sub rcx, rsi
    rcx = t138;

    // 0x142b4d96c: add rdx, rcx
    rdx = t139;

    // 0x142b4d96f: imul rdx, r15
    rdx = t140;

    // 0x142b4d973: add rsi, rax
    rsi = t141;

    // 0x142b4d976: add rsi, rdx
    rsi = t142;

    // 0x142b4d98a: mov rsi, r10
    rsi = v5833;

    // 0x142b4d98d: xor rsi, rdx
    rsi = t143;

    // 0x142b4d990: imul rsi, rdx
    rsi = t144;

    // 0x142b4d994: mov rcx, rsi
    rcx = v6101;

    // 0x142b4d997: shr rcx, 0x3c
    rcx = t145;

    // 0x142b4d99b: mov rax, rsi
    rax = v6101;

    // 0x142b4d99e: shr rax, 0x20
    rax = t146;

    // 0x142b4d9a2: shr rax, cl
    rax = t147;

    // 0x142b4d9af: mov r8, r10
    r8 = v5833;

    // 0x142b4d9b2: xor r8, rdi
    r8 = t148;

    // 0x142b4d9b5: imul r8, rdi
    r8 = t149;

    // 0x142b4d9b9: mov rcx, r8
    rcx = v6141;

    // 0x142b4d9bc: shr rcx, 0x3c
    rcx = t150;

    // 0x142b4d9c0: mov r9, r8
    r9 = v6141;

    // 0x142b4d9c3: shr r9, 0x20
    r9 = t151;

    // 0x142b4d9c7: shr r9, cl
    r9 = t152;

    // 0x142b4d9ca: xor rax, rsi
    rax = t153;

    // 0x142b4d9cd: imul rax, rdx
    rax = t154;

    // 0x142b4d9d1: xor r9, r8
    r9 = t155;

    // 0x142b4d9d4: imul r9, rdi
    r9 = t156;

    // 0x142b4d9d8: xor r9, rax
    r9 = t157;

    // 0x142b4d9e5: add rsi, r9
    rsi = t158;

    // 0x142b4d9f2: mov rdi, r10
    rdi = v5833;

    // 0x142b4d9f5: xor rdi, rdx
    rdi = t159;

    // 0x142b4d9f8: imul rdi, rdx
    rdi = t160;

    // 0x142b4d9fc: mov rcx, rdi
    rcx = v6220;

    // 0x142b4d9ff: shr rcx, 0x3c
    rcx = t161;

    // 0x142b4da03: mov r8, rdi
    r8 = v6220;

    // 0x142b4da06: shr r8, 0x20
    r8 = t162;

    // 0x142b4da0a: shr r8, cl
    r8 = t163;

    // 0x142b4da0d: xor r8, rdi
    r8 = t164;

    // 0x142b4da10: imul r8, rdx
    r8 = t165;

    // 0x142b4da14: xor r8, rax
    r8 = t166;

    // 0x142b4da21: xor rdx, r8
    rdx = t167;

    // 0x142b4da2e: mov r8, r10
    r8 = v5833;

    // 0x142b4da35: xor r8, rdi
    r8 = t168;

    // 0x142b4da38: imul r8, rdi
    r8 = t169;

    // 0x142b4da3c: mov rcx, r8
    rcx = v6298;

    // 0x142b4da3f: shr rcx, 0x3c
    rcx = t170;

    // 0x142b4da43: mov r9, r8
    r9 = v6298;

    // 0x142b4da46: shr r9, 0x20
    r9 = t171;

    // 0x142b4da4a: shr r9, cl
    r9 = t172;

    // 0x142b4da4d: xor r9, r8
    r9 = t173;

    // 0x142b4da50: imul r9, rdi
    r9 = t174;

    // 0x142b4da54: xor r9, rax
    r9 = t175;

    // 0x142b4da61: xor rcx, r9
    rcx = t176;

    // 0x142b4da66: or rcx, rdx
    rcx = t177;

    // 0x142b4da69: sete dil
    rdi = t178;

    // 0x142b4da77: mov r8, r10
    r8 = v5833;

    // 0x142b4da7a: xor r8, rdx
    r8 = t179;

    // 0x142b4da7d: imul r8, rdx
    r8 = t180;

    // 0x142b4da81: mov rcx, r8
    rcx = v6381;

    // 0x142b4da84: shr rcx, 0x3c
    rcx = t181;

    // 0x142b4da88: mov r9, r8
    r9 = v6381;

    // 0x142b4da8b: shr r9, 0x20
    r9 = t182;

    // 0x142b4da8f: shr r9, cl
    r9 = t183;

    // 0x142b4da92: xor r9, r8
    r9 = t184;

    // 0x142b4da95: imul r9, rdx
    r9 = t185;

    // 0x142b4da99: xor r9, rax
    r9 = t186;

    // 0x142b4dab4: sete r10b
    r10 = t187;

    // 0x142b4dac2: mov r9, rdx
    r9 = v6445;

    // 0x142b4dac5: xor r9, r8
    r9 = v6449;

    // 0x142b4dacc: mov rcx, r9
    rcx = v6460;

    // 0x142b4dad3: mov rax, r9
    rax = v6460;

    // 0x142b4dadd: and r10d, edi
    r10 = t188;

    // 0x142b4dae0: imul r10, rsi
    r10 = t189;

    // 0x142b4daf5: mov r8, rdx
    r8 = v6445;

    // 0x142b4daf8: xor r8, rdi
    r8 = v6512;

    // 0x142b4daff: mov rcx, r8
    rcx = v6523;

    // 0x142b4db06: mov rsi, r8
    rsi = v6523;

    // 0x142b4db24: mov r8, rdx
    r8 = v6445;

    // 0x142b4db27: xor r8, rdi
    r8 = v6570;

    // 0x142b4db2e: mov rcx, r8
    rcx = v6581;

    // 0x142b4db35: mov r9, r8
    r9 = v6581;

    // 0x142b4db63: mov ebx, r15d
    rbx = t190;

    // 0x142b4db66: mov r9, r11
    r9 = v5837;

    // 0x142b4db69: and bl, r9b
    rbx = t191;

    // 0x142b4db76: sub r11, r10
    r11 = t192;

    // 0x142b4db7d: add r11, 0xc2a2f
    r11 = t193;

    // 0x142b4db84: movzx esi, bl
    rsi = t194;

    // 0x142b4db8b: imul r11, rsi
    r11 = t195;

    // 0x142b4db96: sete bl
    rbx = t196;

    // 0x142b4dba3: mov rdi, rdx
    rdi = v6445;

    // 0x142b4dba6: xor rdi, rsi
    rdi = v6726;

    // 0x142b4dbad: mov rcx, rdi
    rcx = v6737;

    // 0x142b4dbb4: mov r8, rdi
    r8 = v6737;

    // 0x142b4dbbe: and bl, r15b
    rbx = t196;

    // 0x142b4dbe1: mov r8, rcx
    r8 = v6818;

    // 0x142b4dbee: xor rdx, rsi
    rdx = v6822;

    // 0x142b4dbf5: mov rcx, rdx
    rcx = v6831;

    // 0x142b4dbfc: mov rdi, rdx
    rdi = v6831;

    // 0x142b4dc1a: add r11, r10
    r11 = t197;

    // 0x142b4dc1d: sub rdi, r11
    rdi = t198;

    // 0x142b4dc2a: add rax, rdi
    rax = t199;

    // 0x142b4dc31: mov r15, rax
    r15 = v6924;

    // 0x142b4dc4b: seta dil
    rdi = t200;

    // 0x142b4dc4f: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x142b4dc5e: mov r8, r10
    r8 = v6971;

    // 0x142b4dc61: xor r8, rsi
    r8 = t201;

    // 0x142b4dc64: imul r8, rsi
    r8 = t202;

    // 0x142b4dc68: mov rcx, r8
    rcx = v6984;

    // 0x142b4dc6b: shr rcx, 0x3c
    rcx = t203;

    // 0x142b4dc6f: mov rax, r8
    rax = v6984;

    // 0x142b4dc72: shr rax, 0x20
    rax = t204;

    // 0x142b4dc76: shr rax, cl
    rax = t205;

    // 0x142b4dc79: xor rax, r8
    rax = t206;

    // 0x142b4dc86: mov r14, r10
    r14 = v6971;

    // 0x142b4dc89: xor r14, rbx
    r14 = t207;

    // 0x142b4dc8c: imul r14, rbx
    r14 = t208;

    // 0x142b4dc90: mov rcx, r14
    rcx = v7031;

    // 0x142b4dc93: shr rcx, 0x3c
    rcx = t209;

    // 0x142b4dc97: mov r8, r14
    r8 = v7031;

    // 0x142b4dc9a: shr r8, 0x20
    r8 = t210;

    // 0x142b4dc9e: shr r8, cl
    r8 = t211;

    // 0x142b4dca1: imul rax, rsi
    rax = t212;

    // 0x142b4dca5: xor r8, r14
    r8 = t213;

    // 0x142b4dca8: imul r8, rbx
    r8 = t214;

    // 0x142b4dcac: xor r8, rax
    r8 = t215;

    // 0x142b4dcb9: mov rbx, r10
    rbx = v6971;

    // 0x142b4dcbc: xor rbx, rsi
    rbx = t216;

    // 0x142b4dcbf: imul rbx, rsi
    rbx = t217;

    // 0x142b4dcc3: mov rcx, rbx
    rcx = v7093;

    // 0x142b4dcc6: shr rcx, 0x3c
    rcx = t218;

    // 0x142b4dcca: mov r14, rbx
    r14 = v7093;

    // 0x142b4dccd: shr r14, 0x20
    r14 = t219;

    // 0x142b4dcd1: shr r14, cl
    r14 = t220;

    // 0x142b4dcde: xor rcx, r8
    rcx = t221;

    // 0x142b4dce1: xor r14, rbx
    r14 = t222;

    // 0x142b4dce4: imul r14, rsi
    r14 = t223;

    // 0x142b4dce8: xor r14, rax
    r14 = t224;

    // 0x142b4dcf5: xor rbx, r14
    rbx = t225;

    // 0x142b4dcf8: mov esi, r9d
    rsi = t226;

    // 0x142b4dcfb: and esi, edi
    rsi = t227;

    // 0x142b4dcfd: movzx edx, sil
    rdx = t228;

    // 0x142b4dd05: lea r8, [r11 + r15]
    r8 = v6898;

    // 0x142b4dd13: sub rsi, r8
    rsi = t229;

    // 0x142b4dd16: imul rsi, rdx
    rsi = t230;

    // 0x142b4dd1a: or rbx, rcx
    rbx = t231;

    // 0x142b4dd1d: sete r14b
    r14 = t232;

    // 0x142b4dd2b: mov r9, r10
    r9 = v6971;

    // 0x142b4dd2e: xor r9, rbx
    r9 = t233;

    // 0x142b4dd31: imul r9, rbx
    r9 = t234;

    // 0x142b4dd35: mov rcx, r9
    rcx = v7220;

    // 0x142b4dd38: shr rcx, 0x3c
    rcx = t235;

    // 0x142b4dd3c: mov rdx, r9
    rdx = v7220;

    // 0x142b4dd3f: shr rdx, 0x20
    rdx = t236;

    // 0x142b4dd43: shr rdx, cl
    rdx = t237;

    // 0x142b4dd46: mov rcx, qword ptr [r12]
    rcx = v5749;

    // 0x142b4dd7c: mov r12, qword ptr [rbp - 0x80]
    r12 = v5923;

    // 0x142b4dd80: mov r15, qword ptr [rbp - 0x78]
    r15 = v5953;

    // 0x142b4dd88: xor rdx, r9
    rdx = t238;

    // 0x142b4dd8b: imul rdx, rbx
    rdx = t239;

    // 0x142b4dd8f: and dil, r14b
    rdi = t240;

    // 0x142b4dd92: xor rdx, rax
    rdx = t241;

    // 0x142b4dda5: sete r9b
    r9 = t242;

    // 0x142b4dda9: movzx ecx, dil
    rcx = t243;

    // 0x142b4ddad: and r9d, ecx
    r9 = t244;

    // 0x142b4ddba: xor r10, rdx
    r10 = t245;

    // 0x142b4ddbd: imul r10, rdx
    r10 = t246;

    // 0x142b4ddc1: mov rcx, r10
    rcx = v7383;

    // 0x142b4ddc4: shr rcx, 0x3c
    rcx = t247;

    // 0x142b4ddc8: mov rdi, r10
    rdi = v7383;

    // 0x142b4ddcb: shr rdi, 0x20
    rdi = t248;

    // 0x142b4ddcf: shr rdi, cl
    rdi = t249;

    // 0x142b4ddd2: xor rdi, r10
    rdi = t250;

    // 0x142b4ddd5: imul rdi, rdx
    rdi = t251;

    // 0x142b4ddd9: xor rdi, rax
    rdi = t252;

    // 0x142b4dddc: mov rax, rdi
    rax = v7423;

    // 0x142b4dddf: sub rax, r11
    rax = t253;

    // 0x142b4dde2: sub rax, qword ptr [rbp - 0x28]
    rax = v7432;

    // 0x142b4dde6: sub rax, rsi
    rax = t254;

    // 0x142b4ddf3: add rcx, rax
    rcx = t255;

    // 0x142b4ddf6: mov r14, qword ptr [rbp - 0x18]
    r14 = v7249;

    // 0x142b4ddfa: add r8, r14
    r8 = t256;

    // 0x142b4ddfd: add r8, rsi
    r8 = t257;

    // 0x142b4de0a: add r12, r8
    r12 = t258;

    // 0x142b4de0d: imul rcx, r9
    rcx = t259;

    // 0x142b4de11: add r12, rcx
    r12 = t260;

    // 0x142b4de14: mov r15, qword ptr [rbp - 0x70]
    r15 = v5833;

    // 0x142b4de18: mov rax, qword ptr [rbp - 0x20]
    rax = v7288;

    // 0x142b4de1c: sub r15, rax
    r15 = v7506;

    // 0x142b4de1f: mov rcx, r9
    rcx = v7367;

    // 0x142b4de22: or rcx, qword ptr [rbp - 0x10]
    rcx = t261;

    // 0x142b4de26: mov r11, qword ptr [rbp - 0x38]
    r11 = v6649;

    // 0x142b4de2a: mov ebx, r11d
    rbx = t262;

    // 0x142b4de2d: not bl
    rbx = t263;

    // 0x142b4de2f: mov r10b, byte ptr [rbp - 1]
    r10 = t264;

    // 0x142b4de33: or bl, r10b
    rbx = t265;

    // 0x142b4de36: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6800;

    // 0x142b4de48: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6013;

    // 0x142b4de4f: mov rsi, qword ptr [rdx + rsi]
    rsi = v7305;

    // 0x142b4de5d: mov r8, qword ptr [rbp - 0x88]
    r8 = v6071;

    // 0x142b4de64: mov rdx, qword ptr [rdx + r8]
    rdx = v7305;

    // 0x142b4de68: setne r8b
    r8 = t266;

    // 0x142b4de6c: or r8b, r10b
    r8 = t267;

    // 0x142b4de6f: and r8b, bl
    r8 = t268;

    // 0x142b4de72: movzx r8d, r8b
    r8 = t269;

    // 0x142b4de76: or r8, rcx
    r8 = t270;

    // 0x142b4de79: imul r8, r15
    r8 = t271;

    // 0x142b4de7d: add r8, rax
    r8 = v7591;

    // 0x142b4de8b: mov r10, qword ptr [rbp - 0x30]
    r10 = v7275;

    // 0x142b4de8f: sub r10, rsi
    r10 = t272;

    // 0x142b4de92: mov r8, rcx
    r8 = v7520;

    // 0x142b4de95: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6689;

    // 0x142b4de99: or r8, rbx
    r8 = t273;

    // 0x142b4de9c: mov r15, qword ptr [rbp - 0x48]
    r15 = v6862;

    // 0x142b4dea0: or r8, r15
    r8 = v7639;

    // 0x142b4dea3: imul r8, r10
    r8 = t274;

    // 0x142b4dea7: add r8, rsi
    r8 = t275;

    // 0x142b4debb: xor rsi, r11
    rsi = t276;

    // 0x142b4debe: sub rsi, rdx
    rsi = t277;

    // 0x142b4decb: add r8, rsi
    r8 = t278;

    // 0x142b4dece: imul r8, rcx
    r8 = t279;

    // 0x142b4ded2: add r8, rdx
    r8 = t280;

    // 0x142b4dee6: xor rdx, r11
    rdx = t281;

    // 0x142b4dee9: mov r10, qword ptr [rbp - 0x40]
    r10 = v7262;

    // 0x142b4deed: add r14, r10
    r14 = t282;

    // 0x142b4defa: add rsi, r14
    rsi = t283;

    // 0x142b4defd: sub r14, rdx
    r14 = t284;

    // 0x142b4df0a: add r8, r14
    r8 = t285;

    // 0x142b4df0d: imul r8, qword ptr [rbp - 0x10]
    r8 = t286;

    // 0x142b4df12: add r14, rdi
    r14 = t287;

    // 0x142b4df15: sub r14, r8
    r14 = t288;

    // 0x142b4df22: add rdi, r14
    rdi = t289;

    // 0x142b4df25: imul rdi, r9
    rdi = t290;

    // 0x142b4df29: add r8, rdx
    r8 = t291;

    // 0x142b4df36: add rdx, r8
    rdx = t292;

    // 0x142b4df39: add rdx, rdi
    rdx = t293;

    // 0x142b4df43: add rsi, qword ptr [rbp - 0x68]
    rsi = t294;

    // 0x142b4df4e: mov rdi, r15
    rdi = v7646;

    // 0x142b4df51: or rdi, rbx
    rdi = v7637;

    // 0x142b4df5e: imul rdx, rdi
    rdx = t295;

    // 0x142b4df6c: imul rdi, rsi
    rdi = t296;

    // 0x142b4df7a: add rsi, rdi
    rsi = t297;

    // 0x142b4df7d: imul rsi, rcx
    rsi = t298;

    // 0x142b4df81: add rdx, r10
    rdx = t299;

    // 0x142b4df84: add rdx, rsi
    rdx = t300;

    // 0x142b4df91: add rcx, rdx
    rcx = t301;

    // 0x142b4df94: add rcx, r12
    rcx = t302;

    // 0x142b4df97: mov r12, r13
    r12 = v5831;

    // 0x142b4dfa1: pop rbp
    rbp = v4905;

    // 0x140450072: mov rsp, r12
    rsp = v7934;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v2048;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v7595;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7659;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140450082: ret
    rsp = 0x7fff001ff070;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t303;
    *(uint8_t*)0x7fff001fee4e = t304;
    *(uint8_t*)0x7fff001fee4d = t305;
    *(uint8_t*)0x7fff001fee4c = t306;
    *(uint8_t*)0x7fff001fee4b = t307;
    *(uint8_t*)0x7fff001fee4a = t308;
    *(uint8_t*)0x7fff001fee49 = t309;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t310;
    *(uint8_t*)0x7fff001fee76 = t311;
    *(uint8_t*)0x7fff001fee75 = t312;
    *(uint8_t*)0x7fff001fee74 = t313;
    *(uint8_t*)0x7fff001fee73 = t314;
    *(uint8_t*)0x7fff001fee72 = t315;
    *(uint8_t*)0x7fff001fee71 = t316;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t317;
    *(uint8_t*)0x7fff001fee96 = t318;
    *(uint8_t*)0x7fff001fee95 = t319;
    *(uint8_t*)0x7fff001fee94 = t320;
    *(uint8_t*)0x7fff001fee93 = t321;
    *(uint8_t*)0x7fff001fee92 = t322;
    *(uint8_t*)0x7fff001fee91 = t323;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t324;
    *(uint8_t*)0x7fff001feece = t325;
    *(uint8_t*)0x7fff001feecd = t326;
    *(uint8_t*)0x7fff001feecc = t327;
    *(uint8_t*)0x7fff001feecb = t328;
    *(uint8_t*)0x7fff001feeca = t329;
    *(uint8_t*)0x7fff001feec9 = t330;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t338;
    *(uint8_t*)0x7fff001fef2e = t339;
    *(uint8_t*)0x7fff001fef2d = t340;
    *(uint8_t*)0x7fff001fef2c = t341;
    *(uint8_t*)0x7fff001fef2b = t342;
    *(uint8_t*)0x7fff001fef2a = t343;
    *(uint8_t*)0x7fff001fef29 = t344;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t345;
    *(uint8_t*)0x7fff001fef3e = t346;
    *(uint8_t*)0x7fff001fef3d = t347;
    *(uint8_t*)0x7fff001fef3c = t348;
    *(uint8_t*)0x7fff001fef3b = t349;
    *(uint8_t*)0x7fff001fef3a = t350;
    *(uint8_t*)0x7fff001fef39 = t351;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t352;
    *(uint8_t*)0x7fff001fef46 = t353;
    *(uint8_t*)0x7fff001fef45 = t354;
    *(uint8_t*)0x7fff001fef44 = t355;
    *(uint8_t*)0x7fff001fef43 = t356;
    *(uint8_t*)0x7fff001fef42 = t357;
    *(uint8_t*)0x7fff001fef41 = t358;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t359;
    *(uint8_t*)0x7fff001fef66 = t360;
    *(uint8_t*)0x7fff001fef65 = t361;
    *(uint8_t*)0x7fff001fef64 = t362;
    *(uint8_t*)0x7fff001fef63 = t363;
    *(uint8_t*)0x7fff001fef62 = t364;
    *(uint8_t*)0x7fff001fef61 = t365;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t366;
    *(uint8_t*)0x7fff001fef96 = t367;
    *(uint8_t*)0x7fff001fef95 = t368;
    *(uint8_t*)0x7fff001fef94 = t369;
    *(uint8_t*)0x7fff001fef93 = t370;
    *(uint8_t*)0x7fff001fef92 = t371;
    *(uint8_t*)0x7fff001fef91 = t372;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t373;
    *(uint8_t*)0x7fff001fef9e = t374;
    *(uint8_t*)0x7fff001fef9d = t375;
    *(uint8_t*)0x7fff001fef9c = t376;
    *(uint8_t*)0x7fff001fef9b = t377;
    *(uint8_t*)0x7fff001fef9a = t378;
    *(uint8_t*)0x7fff001fef99 = t379;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t380;
    *(uint8_t*)0x7fff001fefb6 = t381;
    *(uint8_t*)0x7fff001fefb5 = t382;
    *(uint8_t*)0x7fff001fefb4 = t383;
    *(uint8_t*)0x7fff001fefb3 = t384;
    *(uint8_t*)0x7fff001fefb2 = t385;
    *(uint8_t*)0x7fff001fefb1 = t386;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403aafe5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140231551: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023155f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140231574: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142b4d880: push rbp
    *(uint8_t*)0x7fff001fee37 = t359;
    *(uint8_t*)0x7fff001fee36 = t360;
    *(uint8_t*)0x7fff001fee35 = t361;
    *(uint8_t*)0x7fff001fee34 = t362;
    *(uint8_t*)0x7fff001fee33 = t363;
    *(uint8_t*)0x7fff001fee32 = t364;
    *(uint8_t*)0x7fff001fee31 = t365;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b4d8bd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xabe030fe9ec73e83;

    // 0x142b4d8d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xabe030fe9ec73e84;

    // 0x142b4d8ff: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x2a;
    *(uint8_t*)0x7fff001fedb6 = 0xc4;
    *(uint8_t*)0x7fff001fedb5 = 0x2e;
    *(uint8_t*)0x7fff001fedb4 = 0xf4;
    *(uint8_t*)0x7fff001fedb3 = 0xa2;
    *(uint8_t*)0x7fff001fedb2 = 0x8b;
    *(uint8_t*)0x7fff001fedb1 = 0xc7;
    *(uint64_t*)0x7fff001fedb0 = v2897;

    // 0x142b4d91d: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2927;

    // 0x142b4d94b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xb3;
    *(uint8_t*)0x7fff001feda6 = 0x31;
    *(uint8_t*)0x7fff001feda5 = 0x69;
    *(uint8_t*)0x7fff001feda4 = 0xd8;
    *(uint8_t*)0x7fff001feda3 = 0xc5;
    *(uint8_t*)0x7fff001feda2 = 0x2;
    *(uint8_t*)0x7fff001feda1 = 0x8d;
    *(uint64_t*)0x7fff001feda0 = v2987;

    // 0x142b4d979: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x8d;
    *(uint8_t*)0x7fff001fedae = 0xb;
    *(uint8_t*)0x7fff001fedad = 0xfe;
    *(uint8_t*)0x7fff001fedac = 0xc0;
    *(uint8_t*)0x7fff001fedab = 0xcd;
    *(uint8_t*)0x7fff001fedaa = 0x55;
    *(uint8_t*)0x7fff001feda9 = 0x42;
    *(uint64_t*)0x7fff001feda8 = v3045;

    // 0x142b4da31: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t387;
    *(uint8_t*)0x7fff001fedc6 = t388;
    *(uint8_t*)0x7fff001fedc5 = t389;
    *(uint8_t*)0x7fff001fedc4 = t390;
    *(uint8_t*)0x7fff001fedc3 = t391;
    *(uint8_t*)0x7fff001fedc2 = t392;
    *(uint8_t*)0x7fff001fedc1 = t393;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x142b4daa9: cmp r9, rax
    *(bytes<0>*)<sym> = t394;

    // 0x142b4dadd: and r10d, edi
    *(bytes<0>*)<sym> = t395;

    // 0x142b4db79: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t396;
    *(uint8_t*)0x7fff001fedce = t397;
    *(uint8_t*)0x7fff001fedcd = t398;
    *(uint8_t*)0x7fff001fedcc = t399;
    *(uint8_t*)0x7fff001fedcb = t400;
    *(uint8_t*)0x7fff001fedca = t401;
    *(uint8_t*)0x7fff001fedc9 = t402;
    *(uint64_t*)0x7fff001fedc8 = v3471;

    // 0x142b4db87: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3660;

    // 0x142b4db92: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xee;
    *(uint8_t*)0x7fff001fedde = 0xb7;
    *(uint8_t*)0x7fff001feddd = 0xcf;
    *(uint8_t*)0x7fff001feddc = 0x7d;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xbb;
    *(uint8_t*)0x7fff001fedd9 = 0x63;
    *(uint64_t*)0x7fff001fedd8 = v3677;

    // 0x142b4dbda: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xe;
    *(uint8_t*)0x7fff001fede6 = 0xee;
    *(uint8_t*)0x7fff001fede5 = 0x22;
    *(uint8_t*)0x7fff001fede4 = 0xf3;
    *(uint8_t*)0x7fff001fede3 = 0xcd;
    *(uint8_t*)0x7fff001fede2 = 0x69;
    *(uint8_t*)0x7fff001fede1 = 0x42;
    *(uint64_t*)0x7fff001fede0 = v3771;

    // 0x142b4dc0c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3833;

    // 0x142b4dc34: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3895;

    // 0x142b4dc44: cmp r9, rax
    *(bytes<0>*)<sym> = 0x79c400171fa03654;

    // 0x142b4dc47: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3622;

    // 0x142b4dd01: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4138;

    // 0x142b4dd4a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4216;

    // 0x142b4dd56: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v4229;

    // 0x142b4dd62: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t403;
    *(uint8_t*)0x7fff001fee06 = t404;
    *(uint8_t*)0x7fff001fee05 = t405;
    *(uint8_t*)0x7fff001fee04 = t406;
    *(uint8_t*)0x7fff001fee03 = t407;
    *(uint8_t*)0x7fff001fee02 = t408;
    *(uint8_t*)0x7fff001fee01 = t409;
    *(uint64_t*)0x7fff001fee00 = v4242;

    // 0x142b4dd6e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4255;

    // 0x142b4dd84: mov qword ptr [rcx + r12], r15
    *(uint64_t*)0x7fff001ff050 = v4272;

    // 0x142b4dda2: cmp rdx, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x142b4de80: mov qword ptr [r13], r12
    *(uint8_t*)0x7fff001fee47 = t411;
    *(uint8_t*)0x7fff001fee46 = t412;
    *(uint8_t*)0x7fff001fee45 = t413;
    *(uint8_t*)0x7fff001fee44 = t414;
    *(uint8_t*)0x7fff001fee43 = t415;
    *(uint8_t*)0x7fff001fee42 = t416;
    *(uint8_t*)0x7fff001fee41 = t417;
    *(uint64_t*)0x7fff001fee40 = v4462;

    // 0x142b4de84: mov qword ptr [r13 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t418;
    *(uint8_t*)0x7fff001feece = t419;
    *(uint8_t*)0x7fff001feecd = t420;
    *(uint8_t*)0x7fff001feecc = t421;
    *(uint8_t*)0x7fff001feecb = t422;
    *(uint8_t*)0x7fff001feeca = t423;
    *(uint8_t*)0x7fff001feec9 = t424;
    *(uint64_t*)0x7fff001feec8 = v4556;

    // 0x142b4deaa: mov qword ptr [r13 + 0x158], r8
    *(uint64_t*)0x7fff001fef98 = v4620;

    // 0x142b4ded5: mov qword ptr [r13 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v4670;

    // 0x142b4df3c: mov qword ptr [r13 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v4788;

    // 0x142b4df47: mov qword ptr [r13 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t425;
    *(uint8_t*)0x7fff001fefee = t426;
    *(uint8_t*)0x7fff001fefed = t427;
    *(uint8_t*)0x7fff001fefec = t428;
    *(uint8_t*)0x7fff001fefeb = t429;
    *(uint8_t*)0x7fff001fefea = t430;
    *(uint8_t*)0x7fff001fefe9 = t431;
    *(uint64_t*)0x7fff001fefe8 = v4807;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v4909;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t432;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2644;
    *(uint8_t*)0x7fff001ff026 = v2645;
    *(uint8_t*)0x7fff001ff025 = v2646;
    *(uint8_t*)0x7fff001ff024 = v2647;
    *(uint8_t*)0x7fff001ff023 = v2648;
    *(uint8_t*)0x7fff001ff022 = v2649;
    *(uint8_t*)0x7fff001ff021 = v2650;
    *(uint8_t*)0x7fff001ff020 = v2651;
    *(uint8_t*)0x7fff001ff01f = v2625;
    *(uint8_t*)0x7fff001ff01e = v2626;
    *(uint8_t*)0x7fff001ff01d = v2627;
    *(uint8_t*)0x7fff001ff01c = v2628;
    *(uint8_t*)0x7fff001ff01b = v2629;
    *(uint8_t*)0x7fff001ff01a = v2630;
    *(uint8_t*)0x7fff001ff019 = v2631;
    *(uint128_t*)0x7fff001ff018 = v4995;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t433;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v4629;
    *(uint8_t*)0x7fff001ff006 = v4630;
    *(uint8_t*)0x7fff001ff005 = v4631;
    *(uint8_t*)0x7fff001ff004 = v4632;
    *(uint8_t*)0x7fff001ff003 = v4633;
    *(uint8_t*)0x7fff001ff002 = v4634;
    *(uint8_t*)0x7fff001ff001 = v4635;
    *(uint8_t*)0x7fff001fefff = v2584;
    *(uint8_t*)0x7fff001feffe = v2585;
    *(uint8_t*)0x7fff001feffd = v2586;
    *(uint8_t*)0x7fff001feffc = v2587;
    *(uint8_t*)0x7fff001feffb = v2588;
    *(uint8_t*)0x7fff001feffa = v2589;
    *(uint8_t*)0x7fff001feff9 = v2590;
    *(uint128_t*)0x7fff001feff8 = v5056;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t434;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2535;
    *(uint8_t*)0x7fff001fefd6 = v2536;
    *(uint8_t*)0x7fff001fefd5 = v2537;
    *(uint8_t*)0x7fff001fefd4 = v2538;
    *(uint8_t*)0x7fff001fefd3 = v2539;
    *(uint8_t*)0x7fff001fefd2 = v2540;
    *(uint8_t*)0x7fff001fefd1 = v2541;
    *(uint8_t*)0x7fff001fefd0 = v2542;
    *(uint8_t*)0x7fff001fefcf = v2524;
    *(uint8_t*)0x7fff001fefce = v2525;
    *(uint8_t*)0x7fff001fefcd = v2526;
    *(uint8_t*)0x7fff001fefcc = v2527;
    *(uint8_t*)0x7fff001fefcb = v2528;
    *(uint8_t*)0x7fff001fefca = v2529;
    *(uint8_t*)0x7fff001fefc9 = v2530;
    *(uint128_t*)0x7fff001fefc8 = v5147;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t435;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2494;
    *(uint8_t*)0x7fff001fefb6 = v2495;
    *(uint8_t*)0x7fff001fefb5 = v2496;
    *(uint8_t*)0x7fff001fefb4 = v2497;
    *(uint8_t*)0x7fff001fefb3 = v2498;
    *(uint8_t*)0x7fff001fefb2 = v2499;
    *(uint8_t*)0x7fff001fefb1 = v2500;
    *(uint8_t*)0x7fff001fefaf = v2483;
    *(uint8_t*)0x7fff001fefae = v2484;
    *(uint8_t*)0x7fff001fefad = v2485;
    *(uint8_t*)0x7fff001fefac = v2486;
    *(uint8_t*)0x7fff001fefab = v2487;
    *(uint8_t*)0x7fff001fefaa = v2488;
    *(uint8_t*)0x7fff001fefa9 = v2489;
    *(uint128_t*)0x7fff001fefa8 = v5208;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t436;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2472;
    *(uint8_t*)0x7fff001fefa6 = v2473;
    *(uint8_t*)0x7fff001fefa5 = v2474;
    *(uint8_t*)0x7fff001fefa4 = v2475;
    *(uint8_t*)0x7fff001fefa3 = v2476;
    *(uint8_t*)0x7fff001fefa2 = v2477;
    *(uint8_t*)0x7fff001fefa1 = v2478;
    *(uint8_t*)0x7fff001fef9f = v2461;
    *(uint8_t*)0x7fff001fef9e = v2462;
    *(uint8_t*)0x7fff001fef9d = v2463;
    *(uint8_t*)0x7fff001fef9c = v2464;
    *(uint8_t*)0x7fff001fef9b = v2465;
    *(uint8_t*)0x7fff001fef9a = v2466;
    *(uint8_t*)0x7fff001fef99 = v2467;
    *(uint128_t*)0x7fff001fef98 = v5239;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t437;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2450;
    *(uint8_t*)0x7fff001fef96 = v2451;
    *(uint8_t*)0x7fff001fef95 = v2452;
    *(uint8_t*)0x7fff001fef94 = v2453;
    *(uint8_t*)0x7fff001fef93 = v2454;
    *(uint8_t*)0x7fff001fef92 = v2455;
    *(uint8_t*)0x7fff001fef91 = v2456;
    *(uint8_t*)0x7fff001fef8f = v2431;
    *(uint8_t*)0x7fff001fef8e = v2432;
    *(uint8_t*)0x7fff001fef8d = v2433;
    *(uint8_t*)0x7fff001fef8c = v2434;
    *(uint8_t*)0x7fff001fef8b = v2435;
    *(uint8_t*)0x7fff001fef8a = v2436;
    *(uint8_t*)0x7fff001fef89 = v2437;
    *(uint128_t*)0x7fff001fef88 = v5270;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x3d;
    *(uint128_t*)0x7fff001fef68 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x7f;
    *(uint8_t*)0x7fff001fef54 = 0xff;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x1f;
    *(uint8_t*)0x7fff001fef51 = 0xf0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t438;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v4576;
    *(uint8_t*)0x7fff001fef36 = v4577;
    *(uint8_t*)0x7fff001fef35 = v4578;
    *(uint8_t*)0x7fff001fef34 = v4579;
    *(uint8_t*)0x7fff001fef33 = v4580;
    *(uint8_t*)0x7fff001fef32 = v4581;
    *(uint8_t*)0x7fff001fef31 = v4582;
    *(uint8_t*)0x7fff001fef2f = v2214;
    *(uint8_t*)0x7fff001fef2e = v2215;
    *(uint8_t*)0x7fff001fef2d = v2216;
    *(uint8_t*)0x7fff001fef2c = v2217;
    *(uint8_t*)0x7fff001fef2b = v2218;
    *(uint8_t*)0x7fff001fef2a = v2219;
    *(uint8_t*)0x7fff001fef29 = v2220;
    *(uint128_t*)0x7fff001fef28 = v5451;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t439;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2184;
    *(uint8_t*)0x7fff001fef06 = v2185;
    *(uint8_t*)0x7fff001fef05 = v2186;
    *(uint8_t*)0x7fff001fef04 = v2187;
    *(uint8_t*)0x7fff001fef03 = v2188;
    *(uint8_t*)0x7fff001fef02 = v2189;
    *(uint8_t*)0x7fff001fef01 = v2190;
    *(uint8_t*)0x7fff001feeff = v2165;
    *(uint8_t*)0x7fff001feefe = v2166;
    *(uint8_t*)0x7fff001feefd = v2167;
    *(uint8_t*)0x7fff001feefc = v2168;
    *(uint8_t*)0x7fff001feefb = v2169;
    *(uint8_t*)0x7fff001feefa = v2170;
    *(uint8_t*)0x7fff001feef9 = v2171;
    *(uint128_t*)0x7fff001feef8 = v5542;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x60;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x4;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t440;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2143;
    *(uint8_t*)0x7fff001feee6 = v2144;
    *(uint8_t*)0x7fff001feee5 = v2145;
    *(uint8_t*)0x7fff001feee4 = v2146;
    *(uint8_t*)0x7fff001feee3 = v2147;
    *(uint8_t*)0x7fff001feee2 = v2148;
    *(uint8_t*)0x7fff001feee1 = v2149;
    *(uint8_t*)0x7fff001feee0 = v2150;
    *(uint8_t*)0x7fff001feedf = v2124;
    *(uint8_t*)0x7fff001feede = v2125;
    *(uint8_t*)0x7fff001feedd = v2126;
    *(uint8_t*)0x7fff001feedc = v2127;
    *(uint8_t*)0x7fff001feedb = v2128;
    *(uint8_t*)0x7fff001feeda = v2129;
    *(uint8_t*)0x7fff001feed9 = v2130;
    *(uint128_t*)0x7fff001feed8 = v5603;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t441;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2075;
    *(uint8_t*)0x7fff001feeb6 = v2076;
    *(uint8_t*)0x7fff001feeb5 = v2077;
    *(uint8_t*)0x7fff001feeb4 = v2078;
    *(uint8_t*)0x7fff001feeb3 = v2079;
    *(uint8_t*)0x7fff001feeb2 = v2080;
    *(uint8_t*)0x7fff001feeb1 = v2081;
    *(uint8_t*)0x7fff001feeb0 = v2082;
    *(uint8_t*)0x7fff001feeaf = v4565;
    *(uint8_t*)0x7fff001feeae = v4566;
    *(uint8_t*)0x7fff001feead = v4567;
    *(uint8_t*)0x7fff001feeac = v4568;
    *(uint8_t*)0x7fff001feeab = v4569;
    *(uint8_t*)0x7fff001feeaa = v4570;
    *(uint8_t*)0x7fff001feea9 = v4571;
    *(uint128_t*)0x7fff001feea8 = v5694;

    // 0x141ff1cf5: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeaf = t442;
    *(uint8_t*)0x7fff001feeae = t443;
    *(uint8_t*)0x7fff001feead = t444;
    *(uint8_t*)0x7fff001feeac = t445;
    *(uint8_t*)0x7fff001feeab = t446;
    *(uint8_t*)0x7fff001feeaa = t447;
    *(uint8_t*)0x7fff001feea9 = t448;
    *(uint64_t*)0x7fff001feea8 = v5749;

    // 0x141ff1d06: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff04f = t449;
    *(uint8_t*)0x7fff001ff04e = t450;
    *(uint8_t*)0x7fff001ff04d = t451;
    *(uint8_t*)0x7fff001ff04c = t452;
    *(uint8_t*)0x7fff001ff04b = t453;
    *(uint8_t*)0x7fff001ff04a = t454;
    *(uint8_t*)0x7fff001ff049 = t455;
    *(uint64_t*)0x7fff001ff048 = v5770;

    // 0x142b4d880: push rbp
    *(uint8_t*)0x7fff001fee97 = t456;
    *(uint8_t*)0x7fff001fee96 = t457;
    *(uint8_t*)0x7fff001fee95 = t458;
    *(uint8_t*)0x7fff001fee94 = t459;
    *(uint8_t*)0x7fff001fee93 = t460;
    *(uint8_t*)0x7fff001fee92 = t461;
    *(uint8_t*)0x7fff001fee91 = t462;
    *(uint64_t*)0x7fff001fee90 = v4905;

    // 0x142b4d8bd: cmp r11, rcx
    *(bytes<0>*)<sym> = t463;

    // 0x142b4d8c0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee8f = t464;
    *(uint8_t*)0x7fff001fee8f = t464;

    // 0x142b4d8d1: cmp r11, rcx
    *(bytes<0>*)<sym> = t465;

    // 0x142b4d8ff: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fee17 = t466;
    *(uint8_t*)0x7fff001fee16 = t467;
    *(uint8_t*)0x7fff001fee15 = t468;
    *(uint8_t*)0x7fff001fee14 = t469;
    *(uint8_t*)0x7fff001fee13 = t470;
    *(uint8_t*)0x7fff001fee12 = t471;
    *(uint8_t*)0x7fff001fee11 = t472;
    *(uint64_t*)0x7fff001fee10 = v5923;

    // 0x142b4d91d: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fee1f = t473;
    *(uint8_t*)0x7fff001fee1e = t474;
    *(uint8_t*)0x7fff001fee1d = t475;
    *(uint8_t*)0x7fff001fee1c = t476;
    *(uint8_t*)0x7fff001fee1b = t477;
    *(uint8_t*)0x7fff001fee1a = t478;
    *(uint8_t*)0x7fff001fee19 = t479;
    *(uint64_t*)0x7fff001fee18 = v5953;

    // 0x142b4d94b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001fee07 = t480;
    *(uint8_t*)0x7fff001fee06 = t481;
    *(uint8_t*)0x7fff001fee05 = t482;
    *(uint8_t*)0x7fff001fee04 = t483;
    *(uint8_t*)0x7fff001fee03 = t484;
    *(uint8_t*)0x7fff001fee02 = t485;
    *(uint8_t*)0x7fff001fee01 = t486;
    *(uint64_t*)0x7fff001fee00 = v6013;

    // 0x142b4d979: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fee0f = t487;
    *(uint8_t*)0x7fff001fee0e = t488;
    *(uint8_t*)0x7fff001fee0d = t489;
    *(uint8_t*)0x7fff001fee0c = t490;
    *(uint8_t*)0x7fff001fee0b = t491;
    *(uint8_t*)0x7fff001fee0a = t492;
    *(uint8_t*)0x7fff001fee09 = t493;
    *(uint64_t*)0x7fff001fee08 = v6071;

    // 0x142b4da31: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fee27 = t494;
    *(uint8_t*)0x7fff001fee26 = t495;
    *(uint8_t*)0x7fff001fee25 = t496;
    *(uint8_t*)0x7fff001fee24 = t497;
    *(uint8_t*)0x7fff001fee23 = t498;
    *(uint8_t*)0x7fff001fee22 = t499;
    *(uint8_t*)0x7fff001fee21 = t500;
    *(uint64_t*)0x7fff001fee20 = v5833;

    // 0x142b4daa9: cmp r9, rax
    *(bytes<0>*)<sym> = t501;

    // 0x142b4dadd: and r10d, edi
    *(bytes<0>*)<sym> = t502;

    // 0x142b4db63: mov ebx, r15d
    *(bytes<0>*)<sym> = t503;

    // 0x142b4db79: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fee2f = t504;
    *(uint8_t*)0x7fff001fee2e = t505;
    *(uint8_t*)0x7fff001fee2d = t506;
    *(uint8_t*)0x7fff001fee2c = t507;
    *(uint8_t*)0x7fff001fee2b = t508;
    *(uint8_t*)0x7fff001fee2a = t509;
    *(uint8_t*)0x7fff001fee29 = t510;
    *(uint64_t*)0x7fff001fee28 = v6497;

    // 0x142b4db84: movzx esi, bl
    *(bytes<0>*)<sym> = t511;
    *(bytes<0>*)<sym> = t512;

    // 0x142b4db87: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fee37 = t513;
    *(uint8_t*)0x7fff001fee36 = t514;
    *(uint8_t*)0x7fff001fee35 = t515;
    *(uint8_t*)0x7fff001fee34 = t516;
    *(uint8_t*)0x7fff001fee33 = t517;
    *(uint8_t*)0x7fff001fee32 = t518;
    *(uint8_t*)0x7fff001fee31 = t519;
    *(uint64_t*)0x7fff001fee30 = v6689;

    // 0x142b4db92: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001fee3f = 0xee;
    *(uint8_t*)0x7fff001fee3e = 0xb7;
    *(uint8_t*)0x7fff001fee3d = 0xcf;
    *(uint8_t*)0x7fff001fee3c = 0x7d;
    *(uint8_t*)0x7fff001fee3b = 0xff;
    *(uint8_t*)0x7fff001fee3a = 0xbb;
    *(uint8_t*)0x7fff001fee39 = 0x63;
    *(uint64_t*)0x7fff001fee38 = v6706;

    // 0x142b4dbda: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fee47 = 0xe;
    *(uint8_t*)0x7fff001fee46 = 0xee;
    *(uint8_t*)0x7fff001fee45 = 0x22;
    *(uint8_t*)0x7fff001fee44 = 0xf3;
    *(uint8_t*)0x7fff001fee43 = 0xcd;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0x42;
    *(uint64_t*)0x7fff001fee40 = v6800;

    // 0x142b4dc0c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6862;

    // 0x142b4dc34: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v6924;

    // 0x142b4dc44: cmp r9, rax
    *(bytes<0>*)<sym> = t520;

    // 0x142b4dc47: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fee5f = t521;
    *(uint8_t*)0x7fff001fee5e = t522;
    *(uint8_t*)0x7fff001fee5d = t523;
    *(uint8_t*)0x7fff001fee5c = t524;
    *(uint8_t*)0x7fff001fee5b = t525;
    *(uint8_t*)0x7fff001fee5a = t526;
    *(uint8_t*)0x7fff001fee59 = t527;
    *(uint64_t*)0x7fff001fee58 = v6649;

    // 0x142b4dcf8: mov esi, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x142b4dcfb: and esi, edi
    *(bytes<0>*)<sym> = t529;

    // 0x142b4dcfd: movzx edx, sil
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x142b4dd01: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee87 = t532;
    *(uint8_t*)0x7fff001fee86 = t533;
    *(uint8_t*)0x7fff001fee85 = t534;
    *(uint8_t*)0x7fff001fee84 = t535;
    *(uint8_t*)0x7fff001fee83 = t536;
    *(uint8_t*)0x7fff001fee82 = t537;
    *(uint8_t*)0x7fff001fee81 = t538;
    *(uint64_t*)0x7fff001fee80 = v7171;

    // 0x142b4dd4a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee7f = t539;
    *(uint8_t*)0x7fff001fee7e = t540;
    *(uint8_t*)0x7fff001fee7d = t541;
    *(uint8_t*)0x7fff001fee7c = t542;
    *(uint8_t*)0x7fff001fee7b = t543;
    *(uint8_t*)0x7fff001fee7a = t544;
    *(uint8_t*)0x7fff001fee79 = t545;
    *(uint64_t*)0x7fff001fee78 = v7249;

    // 0x142b4dd56: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x1;
    *(uint8_t*)0x7fff001fee53 = 0x40;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x3d;
    *(uint64_t*)0x7fff001fee50 = v7262;

    // 0x142b4dd62: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v7275;

    // 0x142b4dd6e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7288;

    // 0x142b4dd84: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001fedff = t546;
    *(uint8_t*)0x7fff001fedfe = t547;
    *(uint8_t*)0x7fff001fedfd = t548;
    *(uint8_t*)0x7fff001fedfc = t549;
    *(uint8_t*)0x7fff001fedfb = t550;
    *(uint8_t*)0x7fff001fedfa = t551;
    *(uint8_t*)0x7fff001fedf9 = t552;
    *(uint64_t*)0x7fff001fedf8 = v7305;

    // 0x142b4dda2: cmp rdx, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x142b4dda9: movzx ecx, dil
    *(bytes<0>*)<sym> = t554;
    *(bytes<0>*)<sym> = t555;

    // 0x142b4ddad: and r9d, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x142b4de2a: mov ebx, r11d
    *(bytes<0>*)<sym> = t557;

    // 0x142b4de72: movzx r8d, r8b
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x142b4de80: mov qword ptr [r13], r12
    *(uint8_t*)0x7fff001feeaf = t560;
    *(uint8_t*)0x7fff001feeae = t561;
    *(uint8_t*)0x7fff001feead = t562;
    *(uint8_t*)0x7fff001feeac = t563;
    *(uint8_t*)0x7fff001feeab = t564;
    *(uint8_t*)0x7fff001feeaa = t565;
    *(uint8_t*)0x7fff001feea9 = t566;
    *(uint64_t*)0x7fff001feea8 = v7498;

    // 0x142b4de84: mov qword ptr [r13 + 0x88], r8
    *(uint8_t*)0x7fff001fef37 = t567;
    *(uint8_t*)0x7fff001fef36 = t568;
    *(uint8_t*)0x7fff001fef35 = t569;
    *(uint8_t*)0x7fff001fef34 = t570;
    *(uint8_t*)0x7fff001fef33 = t571;
    *(uint8_t*)0x7fff001fef32 = t572;
    *(uint8_t*)0x7fff001fef31 = t573;
    *(uint64_t*)0x7fff001fef30 = v7595;

    // 0x142b4deaa: mov qword ptr [r13 + 0x158], r8
    *(uint8_t*)0x7fff001ff007 = t574;
    *(uint8_t*)0x7fff001ff006 = t575;
    *(uint8_t*)0x7fff001ff005 = t576;
    *(uint8_t*)0x7fff001ff004 = t577;
    *(uint8_t*)0x7fff001ff003 = t578;
    *(uint8_t*)0x7fff001ff002 = t579;
    *(uint8_t*)0x7fff001ff001 = t580;
    *(uint64_t*)0x7fff001ff000 = v7659;

    // 0x142b4ded5: mov qword ptr [r13 + 0x198], r8
    *(uint8_t*)0x7fff001ff047 = t581;
    *(uint8_t*)0x7fff001ff046 = t582;
    *(uint8_t*)0x7fff001ff045 = t583;
    *(uint8_t*)0x7fff001ff044 = t584;
    *(uint8_t*)0x7fff001ff043 = t585;
    *(uint8_t*)0x7fff001ff042 = t586;
    *(uint8_t*)0x7fff001ff041 = t587;
    *(uint64_t*)0x7fff001ff040 = v7709;

    // 0x142b4df3c: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff04f = t588;
    *(uint8_t*)0x7fff001ff04e = t589;
    *(uint8_t*)0x7fff001ff04d = t590;
    *(uint8_t*)0x7fff001ff04c = t591;
    *(uint8_t*)0x7fff001ff04b = t592;
    *(uint8_t*)0x7fff001ff04a = t593;
    *(uint8_t*)0x7fff001ff049 = t594;
    *(uint64_t*)0x7fff001ff048 = v7827;

    // 0x142b4df47: mov qword ptr [r13 + 0x1a8], rsi
    *(uint8_t*)0x7fff001ff057 = t595;
    *(uint8_t*)0x7fff001ff056 = t596;
    *(uint8_t*)0x7fff001ff055 = t597;
    *(uint8_t*)0x7fff001ff054 = t598;
    *(uint8_t*)0x7fff001ff053 = t599;
    *(uint8_t*)0x7fff001ff052 = t600;
    *(uint8_t*)0x7fff001ff051 = t601;
    *(uint64_t*)0x7fff001ff050 = v7846;

    // 0x140450075: call 0x14038d18e
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x1;
    *(uint8_t*)0x7fff001feea3 = 0x40;
    *(uint8_t*)0x7fff001feea2 = 0x45;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = 0x14045007a;
```
