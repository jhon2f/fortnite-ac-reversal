# Devirtualized pseudocode — chain adll_18221e4dc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221e4dc` |
| seed | `0xf918288618e047be` |
| insns_emulated | `1455` |
| expected_insns | `1394` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18221a8f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1259 |
| raw mem_writes | 1733 |
| stmts after lifting | 2992 |
| constant-only writes before fold | 1564 |
| constant-only writes after fold  | 1564 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 1137 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3520)
    t2 = zext<?>(v3523)
    t3 = (v3531 >> 0x17)
    t4 = zext<?>(v3542)
    t5 = zext<?>(v3545)
    t6 = zext<?>(v3553)
    t7 = zext<?>(v3569)
    t8 = concat(0x0, ((v3590 == 0) ? 0x1 : 0x0))
    t9 = concat(0x0, (((~(v3603) & ~(v3607)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3611)
   t11 = zext<?>(v3620)
   t12 = zext<?>(v3625)
   t13 = zext<?>(v3633)
   t14 = zext<?>(v3642)
   t15 = zext<?>(v3651)
   t16 = (v3643 << 0x17)
   t17 = zext<?>(v3666)
   t18 = zext<?>(v3669)
   t19 = (v3670 | v3659)
   t20 = concat(0x0, ((v3696 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3700)
   t22 = concat(0x0, ((v3717 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3725)
   t24 = concat(0x0, (((~(v3742) & ~(v3746)) == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v3750)
   t26 = zext<?>(v3759)
   t27 = concat(0x0, ((v3780 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v3784)
   t29 = zext<?>(v3792)
   t30 = zext<?>(v3800)
   t31 = (v3809 & v3677)
   t32 = (v3801 << 0x2e)
   t33 = (v3811 | v3818)
   t34 = (v3847 ^ v3845)
   t35 = (v3851 * v3845)
   t36 = (v3862 >> 0x3c)
   t37 = (v3871 >> 0x20)
   t38 = (v3873 >> (zext<64>(extract<7:0>(v3864)) & 0x3f))
   t39 = (v3880 ^ v3858)
   t40 = (v3896 ^ v3894)
   t41 = (v3898 * v3894)
   t42 = (v3909 >> 0x3c)
   t43 = (v3918 >> 0x20)
   t44 = (v3920 >> (zext<64>(extract<7:0>(v3911)) & 0x3f))
   t45 = (v3887 * v3845)
   t46 = (v3927 ^ v3905)
   t47 = (v3938 * v3894)
   t48 = (v3934 ^ v3945)
   t49 = (v3958 ^ v3956)
   t50 = (v3962 * v3956)
   t51 = (v3973 >> 0x3c)
   t52 = (v3982 >> 0x20)
   t53 = (v3984 >> (zext<64>(extract<7:0>(v3975)) & 0x3f))
   t54 = (v3998 ^ v3949)
   t55 = (v3991 ^ v3969)
   t56 = (v4007 * v3956)
   t57 = (v4014 ^ v3945)
   t58 = (v4025 ^ v4018)
   t59 = (v4027 | v4000)
   t60 = concat(extract<63:8>(v4102), ((v4107 == 1) ? 0x1 : 0x0))
   t61 = (v4113 ^ v4111)
   t62 = (v4126 * v4111)
   t63 = (v4137 >> 0x3c)
   t64 = (v4146 >> 0x20)
   t65 = (v4148 >> (zext<64>(extract<7:0>(v4139)) & 0x3f))
   t66 = (v4155 ^ v4133)
   t67 = (v4162 * v4111)
   t68 = (v4169 ^ v3945)
   t69 = concat(0x0, ((v4195 == 1) ? 0x1 : 0x0))
   t70 = (v4225 ^ v4223)
   t71 = (v4227 * v4223)
   t72 = (v4238 >> 0x3c)
   t73 = (v4247 >> 0x20)
   t74 = (v4249 >> (zext<64>(extract<7:0>(v4240)) & 0x3f))
   t75 = (v4256 ^ v4234)
   t76 = (v4263 * v4223)
   t77 = (v4270 ^ v3945)
   t78 = (v4331 + v4283)
   t79 = (v4861 ^ v4859)
   t80 = (v4863 * v4859)
   t81 = (v4874 >> 0x3c)
   t82 = (v4883 >> 0x20)
   t83 = (v4885 >> (zext<64>(extract<7:0>(v4876)) & 0x3f))
   t84 = (v4892 ^ v4870)
   t85 = (v4909 * v4859)
   t86 = (v4922 ^ v4920)
   t87 = (v4924 * v4920)
   t88 = (v4935 >> 0x3c)
   t89 = (v4944 >> 0x20)
   t90 = (v4946 >> (zext<64>(extract<7:0>(v4937)) & 0x3f))
   t91 = (v4953 ^ v4931)
   t92 = (v4960 * v4920)
   t93 = (v4967 ^ v4916)
   t94 = (v4978 ^ v4971)
   t95 = (v4989 ^ v4987)
   t96 = (v4991 * v4987)
   t97 = (v5002 >> 0x3c)
   t98 = (v5011 >> 0x20)
   t99 = (v5013 >> (zext<64>(extract<7:0>(v5004)) & 0x3f))
  t100 = (v5020 ^ v4998)
  t101 = (v5027 * v4987)
  t102 = (v5034 ^ v4916)
  t103 = (v5045 ^ v5038)
  t104 = (v5047 | v4980)
  t105 = concat(0x4d729a, ((v5087 == 1) ? 0x1 : 0x0))
  t106 = (v5093 ^ v5091)
  t107 = (v5095 * v5091)
  t108 = (v5106 >> 0x3c)
  t109 = (v5115 >> 0x20)
  t110 = (v5117 >> (zext<64>(extract<7:0>(v5108)) & 0x3f))
  t111 = (v5124 ^ v5102)
  t112 = (v5148 * v5091)
  t113 = (v5155 ^ v4916)
  t114 = concat(0x0, ((v5188 == 1) ? 0x1 : 0x0))
  t115 = (v4602 ^ v5192)
  t116 = (v5194 * v5192)
  t117 = (v5205 >> 0x3c)
  t118 = (v5214 >> 0x20)
  t119 = (v5216 >> (zext<64>(extract<7:0>(v5207)) & 0x3f))
  t120 = (v5223 ^ v5201)
  t121 = (v5239 * v5192)
  t122 = (v5246 ^ v4916)
  t123 = (v5309 + v5301)
  t124 = (v5446 >> 0x29)
  t125 = (v5479 + v5471)
  t126 = (v5545 - v5547)
  t127 = (v5557 + v5547)
  t128 = (v5571 - v5448)
  t129 = (v5581 + v5448)
  t130 = (v5615 - v5404)
  t131 = (v5625 + v5617)
  t132 = (v5637 + v5645)
  t133 = -(v5448)
  t134 = (v5678 + v5448)
  t135 = zext<?>(v5979)
  t136 = zext<?>(v6040)
  t137 = zext<?>(v6131)
  t138 = zext<?>(v6192)
  t139 = zext<?>(v6313)
  t140 = zext<?>(v6524)
  t141 = zext<?>(v6555)
  t142 = zext<?>(v6616)
  t143 = zext<?>(v6647)
  t144 = zext<?>(v6708)
  t145 = concat(extract<63:8>(v5448), 0x1)
  t146 = (v7024 ^ v7022)
  t147 = (v7026 * v7022)
  t148 = (v7037 >> 0x3c)
  t149 = (v7046 >> 0x20)
  t150 = (v7048 >> (zext<64>(extract<7:0>(v7039)) & 0x3f))
  t151 = (v7075 ^ v7062)
  t152 = (v7077 * v7062)
  t153 = (v7088 >> 0x3c)
  t154 = (v7097 >> 0x20)
  t155 = (v7099 >> (zext<64>(extract<7:0>(v7090)) & 0x3f))
  t156 = (v7055 ^ v7033)
  t157 = (v7113 * v7022)
  t158 = (v7106 ^ v7084)
  t159 = (v7124 * v7062)
  t160 = (v7120 ^ v7131)
  t161 = (v7142 + v7135)
  t162 = (v7154 ^ v7152)
  t163 = (v7156 * v7152)
  t164 = (v7167 >> 0x3c)
  t165 = (v7176 >> 0x20)
  t166 = (v7178 >> (zext<64>(extract<7:0>(v7169)) & 0x3f))
  t167 = (v7185 ^ v7163)
  t168 = (v7192 * v7152)
  t169 = (v7199 ^ v7131)
  t170 = (v7210 ^ v7203)
  t171 = (v7221 ^ v7219)
  t172 = (v7223 * v7219)
  t173 = (v7234 >> 0x3c)
  t174 = (v7243 >> 0x20)
  t175 = (v7245 >> (zext<64>(extract<7:0>(v7236)) & 0x3f))
  t176 = (v7252 ^ v7230)
  t177 = (v7259 * v7219)
  t178 = (v7266 ^ v7131)
  t179 = (v7277 ^ v7270)
  t180 = (v7279 | v7212)
  t181 = concat(0x0, ((v7298 == 1) ? 0x1 : 0x0))
  t182 = (v7304 ^ v7302)
  t183 = (v7306 * v7302)
  t184 = (v7317 >> 0x3c)
  t185 = (v7326 >> 0x20)
  t186 = (v7328 >> (zext<64>(extract<7:0>(v7319)) & 0x3f))
  t187 = (v7335 ^ v7313)
  t188 = (v7342 * v7302)
  t189 = (v7349 ^ v7131)
  t190 = concat(0x0, ((v7368 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7374)
  t192 = (v7375 * v7144)
  t193 = (v7549 + v7386)
  t194 = zext<?>(v7574)
  t195 = zext<?>(v7577)
  t196 = (v7585 >> 0x17)
  t197 = zext<?>(v7596)
  t198 = zext<?>(v7599)
  t199 = zext<?>(v7607)
  t200 = zext<?>(v7623)
  t201 = concat(0x0, ((v7644 == 0) ? 0x1 : 0x0))
  t202 = concat(0x0, (((~(v7657) & ~(v7661)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v7665)
  t204 = zext<?>(v7674)
  t205 = zext<?>(v7679)
  t206 = zext<?>(v7687)
  t207 = zext<?>(v7696)
  t208 = zext<?>(v7705)
  t209 = (v7697 << 0x17)
  t210 = zext<?>(v7720)
  t211 = zext<?>(v7723)
  t212 = (v7724 | v7713)
  t213 = concat(0x0, ((v7750 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v7754)
  t215 = concat(0x0, ((v7771 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v7779)
  t217 = concat(0x0, (((~(v7796) & ~(v7800)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7804)
  t219 = zext<?>(v7813)
  t220 = concat(0x0, ((v7834 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v7838)
  t222 = zext<?>(v7846)
  t223 = zext<?>(v7854)
  t224 = (v7863 & v7731)
  t225 = (v7855 << 0x2e)
  t226 = (v7865 | v7872)
  t227 = (v7901 ^ v7899)
  t228 = (v7905 * v7899)
  t229 = (v7916 >> 0x3c)
  t230 = (v7925 >> 0x20)
  t231 = (v7927 >> (zext<64>(extract<7:0>(v7918)) & 0x3f))
  t232 = (v7934 ^ v7912)
  t233 = (v7950 ^ v7948)
  t234 = (v7952 * v7948)
  t235 = (v7963 >> 0x3c)
  t236 = (v7972 >> 0x20)
  t237 = (v7974 >> (zext<64>(extract<7:0>(v7965)) & 0x3f))
  t238 = (v7941 * v7899)
  t239 = (v7981 ^ v7959)
  t240 = (v7992 * v7948)
  t241 = (v7988 ^ v7999)
  t242 = (v8012 ^ v8010)
  t243 = (v8016 * v8010)
  t244 = (v8027 >> 0x3c)
  t245 = (v8036 >> 0x20)
  t246 = (v8038 >> (zext<64>(extract<7:0>(v8029)) & 0x3f))
  t247 = (v8052 ^ v8003)
  t248 = (v8045 ^ v8023)
  t249 = (v8061 * v8010)
  t250 = (v8068 ^ v7999)
  t251 = (v8079 ^ v8072)
  t252 = (v8110 - v7386)
  t253 = (v8123 + 0x431f)
  t254 = (v8081 | v8054)
  t255 = concat(extract<63:8>(v8156), ((v8161 == 1) ? 0x1 : 0x0))
  t256 = (v8167 ^ v8165)
  t257 = (v8180 * v8165)
  t258 = (v8191 >> 0x3c)
  t259 = (v8200 >> 0x20)
  t260 = (v8202 >> (zext<64>(extract<7:0>(v8193)) & 0x3f))
  t261 = (v8209 ^ v8187)
  t262 = (v8216 * v8165)
  t263 = concat(0x0, (0x1 & ((v8161 == 1) ? 0x1 : 0x0)))
  t264 = (v8223 ^ v7999)
  t265 = concat(0x0, ((v8249 == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v8256)
  t267 = zext<?>(v8259)
  t268 = (v8282 ^ v8280)
  t269 = (v8284 * v8280)
  t270 = (v8295 >> 0x3c)
  t271 = (v8304 >> 0x20)
  t272 = (v8306 >> (zext<64>(extract<7:0>(v8297)) & 0x3f))
  t273 = (v8313 ^ v8291)
  t274 = (v8320 * v8280)
  t275 = (v8327 ^ v7999)
  t276 = (v8143 + v7386)
  t277 = (v8331 - v8338)
  t278 = (v8350 ^ v8348)
  t279 = (v8352 * v8348)
  t280 = (v8363 >> 0x3c)
  t281 = (v8372 >> 0x20)
  t282 = (v8374 >> (zext<64>(extract<7:0>(v8365)) & 0x3f))
  t283 = (v8388 + v8340)
  t284 = (v8381 ^ v8359)
  t285 = (v8398 * v8348)
  t286 = (v8411 ^ v8409)
  t287 = (v8413 * v8409)
  t288 = (v8424 >> 0x3c)
  t289 = (v8433 >> 0x20)
  t290 = (v8435 >> (zext<64>(extract<7:0>(v8426)) & 0x3f))
  t291 = (v8442 ^ v8420)
  t292 = (v8449 * v8409)
  t293 = (v8456 ^ v8405)
  t294 = (v8469 ^ v8467)
  t295 = (v8471 * v8467)
  t296 = (v8482 >> 0x3c)
  t297 = (v8491 >> 0x20)
  t298 = (v8493 >> (zext<64>(extract<7:0>(v8484)) & 0x3f))
  t299 = (v8507 ^ v8460)
  t300 = (v8500 ^ v8478)
  t301 = (v8516 * v8467)
  t302 = (v8523 ^ v8405)
  t303 = (v8534 ^ v8527)
  t304 = (v8390 * v8267)
  t305 = (v8338 + v8543)
  t306 = (v8566 - v8558)
  t307 = (v8536 | v8509)
  t308 = concat(extract<63:8>(v8595), ((v8600 == 1) ? 0x1 : 0x0))
  t309 = (v8606 ^ v8604)
  t310 = (v8621 * v8604)
  t311 = (v8632 >> 0x3c)
  t312 = (v8641 >> 0x20)
  t313 = (v8643 >> (zext<64>(extract<7:0>(v8634)) & 0x3f))
  t314 = (v8650 ^ v8628)
  t315 = (v8704 * v8604)
  t316 = concat(extract<63:8>(v8595), (((v8600 == 1) ? 0x1 : 0x0) & 0x1))
  t317 = (v8711 ^ v8405)
  t318 = concat(0x0, ((v8737 == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v8744)
  t320 = zext<?>(v8747)
  t321 = (v8608 ^ v8768)
  t322 = (v8770 * v8768)
  t323 = (v8781 >> 0x3c)
  t324 = (v8790 >> 0x20)
  t325 = (v8792 >> (zext<64>(extract<7:0>(v8783)) & 0x3f))
  t326 = (v8799 ^ v8777)
  t327 = (v8806 * v8768)
  t328 = (v8813 ^ v8405)
  t329 = (v8817 - v8558)
  t330 = (v8824 - v8593)
  t331 = (v8853 + v8845)
  t332 = (v8855 * v8755)
  t333 = (v8832 + v8863)
  t334 = (v8558 + v8898)
  t335 = (v8921 ^ v8919)
  t336 = (v8923 * v8919)
  t337 = (v8934 >> 0x3c)
  t338 = (v8943 >> 0x20)
  t339 = (v8945 >> (zext<64>(extract<7:0>(v8936)) & 0x3f))
  t340 = (v8959 - v8911)
  t341 = (v8952 ^ v8930)
  t342 = (v8969 * v8919)
  t343 = (v8982 ^ v8980)
  t344 = (v8984 * v8980)
  t345 = (v8995 >> 0x3c)
  t346 = (v9004 >> 0x20)
  t347 = (v9006 >> (zext<64>(extract<7:0>(v8997)) & 0x3f))
  t348 = (v9013 ^ v8991)
  t349 = (v9020 * v8980)
  t350 = (v9027 ^ v8976)
  t351 = (v9038 ^ v9031)
  t352 = (v9049 ^ v9047)
  t353 = (v9051 * v9047)
  t354 = (v9062 >> 0x3c)
  t355 = (v9071 >> 0x20)
  t356 = (v9073 >> (zext<64>(extract<7:0>(v9064)) & 0x3f))
  t357 = (v9080 ^ v9058)
  t358 = (v9087 * v9047)
  t359 = (v9094 ^ v8976)
  t360 = (v9105 ^ v9098)
  t361 = (v9107 | v9040)
  t362 = concat(0xc3f070, ((v9147 == 1) ? 0x1 : 0x0))
  t363 = (v9153 ^ v9151)
  t364 = (v9155 * v9151)
  t365 = (v9166 >> 0x3c)
  t366 = (v9175 >> 0x20)
  t367 = (v9177 >> (zext<64>(extract<7:0>(v9168)) & 0x3f))
  t368 = (v9184 ^ v9162)
  t369 = (v9208 * v9151)
  t370 = (v9215 ^ v8976)
  t371 = concat(0x0, ((v9248 == 1) ? 0x1 : 0x0))
  t372 = (v8659 ^ v9252)
  t373 = (v9254 * v9252)
  t374 = (v9265 >> 0x3c)
  t375 = (v9274 >> 0x20)
  t376 = (v9276 >> (zext<64>(extract<7:0>(v9267)) & 0x3f))
  t377 = (v9283 ^ v9261)
  t378 = (v9299 * v9252)
  t379 = (v9306 ^ v8976)
  t380 = (v8543 + v8139)
  t381 = (v9310 - v9325)
  t382 = (v9335 - v9317)
  t383 = (v9337 - v8593)
  t384 = (v9345 - v8863)
  t385 = (v9369 + v9361)
  t386 = (v9317 + v7551)
  t387 = (v9379 + v8898)
  t388 = (v9403 + v9395)
  t389 = (v9506 >> 0x3)
  t390 = (v9515 - v9325)
  t391 = (v9539 + v9531)
  t392 = (v9573 | v9580)
  t393 = (v9589 | v9596)
  t394 = (v9605 - v9607)
  t395 = (v9609 * v9598)
  t396 = (v9617 + v9607)
  t397 = (v9631 - v9508)
  t398 = (v9633 * v9598)
  t399 = (v9641 + v9508)
  t400 = (v9675 - v9464)
  t401 = (v9685 + v9677)
  t402 = (v9687 * v9598)
  t403 = (v9697 + v9705)
  t404 = (v9728 - v9508)
  t405 = (v9730 * v9598)
  t406 = (v9738 + v9508)
  t407 = (v9812 + v9814)
  t408 = (v9834 + v9832)
  t409 = (v9863 | v8092)
  t410 = (v9596 | v8576)
  t411 = (v9879 * v9865)
  t412 = (v9865 * v9885)
  t413 = (v9891 + v9887)
  t414 = (v9893 * v9872)
  t415 = (v9887 - v9901)
  t416 = (v9913 + v9905)
  t417 = (v9881 + v9814)
  t418 = (v9927 + v9901)
  t419 = (v9951 + v9943)
  t420 = (v9953 + v9417)
  t421 = extract<63:56>(v2056)
  t422 = extract<55:48>(v2056)
  t423 = extract<47:40>(v2056)
  t424 = extract<39:32>(v2056)
  t425 = extract<31:24>(v2056)
  t426 = extract<23:16>(v2056)
  t427 = extract<15:8>(v2056)
  t428 = extract<63:56>(v2055)
  t429 = extract<55:48>(v2055)
  t430 = extract<47:40>(v2055)
  t431 = extract<39:32>(v2055)
  t432 = extract<31:24>(v2055)
  t433 = extract<23:16>(v2055)
  t434 = extract<15:8>(v2055)
  t435 = extract<63:56>(v2049)
  t436 = extract<55:48>(v2049)
  t437 = extract<47:40>(v2049)
  t438 = extract<39:32>(v2049)
  t439 = extract<31:24>(v2049)
  t440 = extract<23:16>(v2049)
  t441 = extract<15:8>(v2049)
  t442 = extract<63:56>(v2053)
  t443 = extract<55:48>(v2053)
  t444 = extract<47:40>(v2053)
  t445 = extract<39:32>(v2053)
  t446 = extract<31:24>(v2053)
  t447 = extract<23:16>(v2053)
  t448 = extract<15:8>(v2053)
  t449 = extract<63:56>(v2054)
  t450 = extract<55:48>(v2054)
  t451 = extract<47:40>(v2054)
  t452 = extract<39:32>(v2054)
  t453 = extract<31:24>(v2054)
  t454 = extract<23:16>(v2054)
  t455 = extract<15:8>(v2054)
  t456 = extract<63:56>(v2050)
  t457 = extract<55:48>(v2050)
  t458 = extract<47:40>(v2050)
  t459 = extract<39:32>(v2050)
  t460 = extract<31:24>(v2050)
  t461 = extract<23:16>(v2050)
  t462 = extract<15:8>(v2050)
  t463 = extract<63:56>(v2059)
  t464 = extract<55:48>(v2059)
  t465 = extract<47:40>(v2059)
  t466 = extract<39:32>(v2059)
  t467 = extract<31:24>(v2059)
  t468 = extract<23:16>(v2059)
  t469 = extract<15:8>(v2059)
  t470 = extract<63:56>(v2058)
  t471 = extract<55:48>(v2058)
  t472 = extract<47:40>(v2058)
  t473 = extract<39:32>(v2058)
  t474 = extract<31:24>(v2058)
  t475 = extract<23:16>(v2058)
  t476 = extract<15:8>(v2058)
  t477 = extract<63:56>(v2057)
  t478 = extract<55:48>(v2057)
  t479 = extract<47:40>(v2057)
  t480 = extract<39:32>(v2057)
  t481 = extract<31:24>(v2057)
  t482 = extract<23:16>(v2057)
  t483 = extract<15:8>(v2057)
  t484 = extract<63:56>(v2048)
  t485 = extract<55:48>(v2048)
  t486 = extract<47:40>(v2048)
  t487 = extract<39:32>(v2048)
  t488 = extract<31:24>(v2048)
  t489 = extract<23:16>(v2048)
  t490 = extract<15:8>(v2048)
  t491 = extract<63:56>(v2051)
  t492 = extract<55:48>(v2051)
  t493 = extract<47:40>(v2051)
  t494 = extract<39:32>(v2051)
  t495 = extract<31:24>(v2051)
  t496 = extract<23:16>(v2051)
  t497 = extract<15:8>(v2051)
  t498 = extract<31:0>(v3516)
  t499 = (v3520 & 0x7fffff)
  t500 = extract<31:0>(v3533)
  t501 = (v3542 | 0xffff)
  t502 = extract<31:0>((0xffffffffffffffff + v3516))
  t503 = extract<63:56>(v3516)
  t504 = extract<55:48>(v3516)
  t505 = extract<47:40>(v3516)
  t506 = extract<39:32>(v3516)
  t507 = extract<31:24>(v3516)
  t508 = extract<23:16>(v3516)
  t509 = extract<15:8>(v3516)
  t510 = (v3553 & 0x7fffff)
  t511 = (v3569 - 0x7fffff)
  t512 = (v3523 - v3569)
  t513 = (extract<31:0>(v3533) + extract<31:0>(v3592))
  t514 = extract<31:0>((v3612 + v3540))
  t515 = (v3620 & 0x7fffff)
  t516 = (v3620 - v3545)
  t517 = (v3633 - extract<31:0>(v3609))
  t518 = (0x7fffff & v3642)
  t519 = extract<31:0>(v3556)
  t520 = (v3666 & 0x7fffff)
  t521 = (v3611 & 0x7fffff)
  t522 = (extract<31:0>(v3698) & extract<31:0>(v3592))
  t523 = (v3625 - 0xffff)
  t524 = (extract<31:0>(v3723) | v3700)
  t525 = (v3651 - v3625)
  t526 = (v3545 + extract<31:0>(v3609))
  t527 = -(v3750)
  t528 = (v3759 & 0x7f0001)
  t529 = (extract<31:0>(v3782) & extract<31:0>(v3609))
  t530 = (v3784 | extract<31:0>(v3748))
  t531 = (v3725 - v3792)
  t532 = extract<63:56>(v3825)
  t533 = extract<55:48>(v3825)
  t534 = extract<47:40>(v3825)
  t535 = extract<39:32>(v3825)
  t536 = extract<31:24>(v3825)
  t537 = extract<23:16>(v3825)
  t538 = extract<15:8>(v3825)
  t539 = extract<63:56>(v3960)
  t540 = extract<55:48>(v3960)
  t541 = extract<47:40>(v3960)
  t542 = extract<39:32>(v3960)
  t543 = extract<31:24>(v3960)
  t544 = extract<23:16>(v3960)
  t545 = extract<15:8>(v3960)
  t546 = (v4180 - v4187)
  t547 = extract<63:56>(v4604)
  t548 = extract<55:48>(v4604)
  t549 = extract<47:40>(v4604)
  t550 = extract<39:32>(v4604)
  t551 = extract<31:24>(v4604)
  t552 = extract<23:16>(v4604)
  t553 = extract<15:8>(v4604)
  t554 = extract<63:56>(v5135)
  t555 = extract<55:48>(v5135)
  t556 = extract<47:40>(v5135)
  t557 = extract<39:32>(v5135)
  t558 = extract<31:24>(v5135)
  t559 = extract<23:16>(v5135)
  t560 = extract<15:8>(v5135)
  t561 = (v5166 - v5173)
  t562 = extract<63:56>(v5585)
  t563 = extract<55:48>(v5585)
  t564 = extract<47:40>(v5585)
  t565 = extract<39:32>(v5585)
  t566 = extract<31:24>(v5585)
  t567 = extract<23:16>(v5585)
  t568 = extract<15:8>(v5585)
  t569 = extract<63:56>(v5569)
  t570 = extract<55:48>(v5569)
  t571 = extract<47:40>(v5569)
  t572 = extract<39:32>(v5569)
  t573 = extract<31:24>(v5569)
  t574 = extract<23:16>(v5569)
  t575 = extract<15:8>(v5569)
  t576 = extract<63:56>(v5649)
  t577 = extract<55:48>(v5649)
  t578 = extract<47:40>(v5649)
  t579 = extract<39:32>(v5649)
  t580 = extract<31:24>(v5649)
  t581 = extract<23:16>(v5649)
  t582 = extract<15:8>(v5649)
  t583 = extract<63:56>(v5682)
  t584 = extract<55:48>(v5682)
  t585 = extract<47:40>(v5682)
  t586 = extract<39:32>(v5682)
  t587 = extract<31:24>(v5682)
  t588 = extract<23:16>(v5682)
  t589 = extract<15:8>(v5682)
  t590 = concat(v5691, v5692, v5693, v5694, v5695, v5696, v5697, v5698, v2588, v2589, v2590, v2591, v2592, v2593, v2594, v2595)
  t591 = concat(v5658, v5659, v5660, v5661, v5662, v5663, v5664, v5665, v5605, v5606, v5607, v5608, v5609, v5610, v5611, v5612)
  t592 = concat(v2462, v2463, v2464, v2465, v2466, v2467, v2468, v2469, v2443, v2444, v2445, v2446, v2447, v2448, v2449, v2450)
  t593 = concat(v2413, v2414, v2415, v2416, v2417, v2418, v2419, v2420, v2402, v2403, v2404, v2405, v2406, v2407, v2408, v2409)
  t594 = concat(v2334, v2335, v2336, v2337, v2338, v2339, v2340, v2341, v2315, v2316, v2317, v2318, v2319, v2320, v2321, v2322)
  t595 = concat(v5594, v5595, v5596, v5597, v5598, v5599, v5600, v5601, v2179, v2180, v2181, v2182, v2183, v2184, v2185, v2186)
  t596 = concat(v2187, v2188, v2189, v2190, v2191, v2192, v2193, v2194, v2168, v2169, v2170, v2171, v2172, v2173, v2174, v2175)
  t597 = concat(v2138, v2139, v2140, v2141, v2142, v2143, v2144, v2145, v2127, v2128, v2129, v2130, v2131, v2132, v2133, v2134)
  t598 = concat(v2116, v2117, v2118, v2119, v2120, v2121, v2122, v2123, v2097, v2098, v2099, v2100, v2101, v2102, v2103, v2104)
  t599 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5503, v5504, v5505, v5506, v5507, v5508, v5509, v5510)
  t600 = extract<63:56>(v5919)
  t601 = extract<55:48>(v5919)
  t602 = extract<47:40>(v5919)
  t603 = extract<39:32>(v5919)
  t604 = extract<31:24>(v5919)
  t605 = extract<23:16>(v5919)
  t606 = extract<15:8>(v5919)
  t607 = (v7353 - v7360)
  t608 = (extract<31:0>(v7372) & extract<31:0>(v7300))
  t609 = extract<63:56>(v7551)
  t610 = extract<55:48>(v7551)
  t611 = extract<47:40>(v7551)
  t612 = extract<39:32>(v7551)
  t613 = extract<31:24>(v7551)
  t614 = extract<23:16>(v7551)
  t615 = extract<15:8>(v7551)
  t616 = extract<31:0>(v7570)
  t617 = (v7574 & 0x7fffff)
  t618 = extract<31:0>(v7587)
  t619 = (v7596 | 0xffff)
  t620 = extract<31:0>((0xffffffffffffffff + v7570))
  t621 = extract<63:56>(v7570)
  t622 = extract<55:48>(v7570)
  t623 = extract<47:40>(v7570)
  t624 = extract<39:32>(v7570)
  t625 = extract<31:24>(v7570)
  t626 = extract<23:16>(v7570)
  t627 = extract<15:8>(v7570)
  t628 = (v7607 & 0x7fffff)
  t629 = (v7623 - 0x7fffff)
  t630 = (v7577 - v7623)
  t631 = (extract<31:0>(v7587) + extract<31:0>(v7646))
  t632 = extract<31:0>((v7666 + v7594))
  t633 = (v7674 & 0x7fffff)
  t634 = (v7674 - v7599)
  t635 = (v7687 - extract<31:0>(v7663))
  t636 = (0x7fffff & v7696)
  t637 = extract<31:0>(v7610)
  t638 = (v7720 & 0x7fffff)
  t639 = (v7665 & 0x7fffff)
  t640 = (extract<31:0>(v7752) & extract<31:0>(v7646))
  t641 = (v7679 - 0xffff)
  t642 = (extract<31:0>(v7777) | v7754)
  t643 = (v7705 - v7679)
  t644 = (v7599 + extract<31:0>(v7663))
  t645 = -(v7804)
  t646 = (v7813 & 0x7f0001)
  t647 = (extract<31:0>(v7836) & extract<31:0>(v7663))
  t648 = (v7838 | extract<31:0>(v7802))
  t649 = (v7779 - v7846)
  t650 = extract<63:56>(v7879)
  t651 = extract<55:48>(v7879)
  t652 = extract<47:40>(v7879)
  t653 = extract<39:32>(v7879)
  t654 = extract<31:24>(v7879)
  t655 = extract<23:16>(v7879)
  t656 = extract<15:8>(v7879)
  t657 = extract<63:56>(v7386)
  t658 = extract<55:48>(v7386)
  t659 = extract<47:40>(v7386)
  t660 = extract<39:32>(v7386)
  t661 = extract<31:24>(v7386)
  t662 = extract<23:16>(v7386)
  t663 = extract<15:8>(v7386)
  t664 = extract<63:56>(v8139)
  t665 = extract<55:48>(v8139)
  t666 = extract<47:40>(v8139)
  t667 = extract<39:32>(v8139)
  t668 = extract<31:24>(v8139)
  t669 = extract<23:16>(v8139)
  t670 = extract<15:8>(v8139)
  t671 = extract<63:56>(v8014)
  t672 = extract<55:48>(v8014)
  t673 = extract<47:40>(v8014)
  t674 = extract<39:32>(v8014)
  t675 = extract<31:24>(v8014)
  t676 = extract<23:16>(v8014)
  t677 = extract<15:8>(v8014)
  t678 = (v8234 - v8241)
  t679 = (0x1 & ((v8161 == 1) ? 0x1 : 0x0))
  t680 = zext<?>(v8255)
  t681 = (extract<31:0>(v8253) & v8256)
  t682 = extract<63:56>(v8260)
  t683 = extract<55:48>(v8260)
  t684 = extract<47:40>(v8260)
  t685 = extract<39:32>(v8260)
  t686 = extract<31:24>(v8259)
  t687 = extract<23:16>(v8259)
  t688 = extract<15:8>(v8259)
  t689 = extract<63:56>(v6904)
  t690 = extract<55:48>(v6904)
  t691 = extract<47:40>(v6904)
  t692 = extract<39:32>(v6904)
  t693 = extract<31:24>(v6904)
  t694 = extract<23:16>(v6904)
  t695 = extract<15:8>(v6904)
  t696 = extract<63:56>(v8661)
  t697 = extract<55:48>(v8661)
  t698 = extract<47:40>(v8661)
  t699 = extract<39:32>(v8661)
  t700 = extract<31:24>(v8661)
  t701 = extract<23:16>(v8661)
  t702 = extract<15:8>(v8661)
  t703 = (v8722 - v8729)
  t704 = (((v8600 == 1) ? 0x1 : 0x0) & 0x1)
  t705 = zext<?>(v8743)
  t706 = (extract<31:0>(v8741) & v8744)
  t707 = extract<63:56>(v8748)
  t708 = extract<55:48>(v8748)
  t709 = extract<47:40>(v8748)
  t710 = extract<39:32>(v8748)
  t711 = extract<31:24>(v8747)
  t712 = extract<23:16>(v8747)
  t713 = extract<15:8>(v8747)
  t714 = extract<63:56>(v8593)
  t715 = extract<55:48>(v8593)
  t716 = extract<47:40>(v8593)
  t717 = extract<39:32>(v8593)
  t718 = extract<31:24>(v8593)
  t719 = extract<23:16>(v8593)
  t720 = extract<15:8>(v8593)
  t721 = extract<63:56>(v8898)
  t722 = extract<55:48>(v8898)
  t723 = extract<47:40>(v8898)
  t724 = extract<39:32>(v8898)
  t725 = extract<31:24>(v8898)
  t726 = extract<23:16>(v8898)
  t727 = extract<15:8>(v8898)
  t728 = extract<63:56>(v9195)
  t729 = extract<55:48>(v9195)
  t730 = extract<47:40>(v9195)
  t731 = extract<39:32>(v9195)
  t732 = extract<31:24>(v9195)
  t733 = extract<23:16>(v9195)
  t734 = extract<15:8>(v9195)
  t735 = (v9226 - v9233)
  t736 = extract<63:56>(v9417)
  t737 = extract<55:48>(v9417)
  t738 = extract<47:40>(v9417)
  t739 = extract<39:32>(v9417)
  t740 = extract<31:24>(v9417)
  t741 = extract<23:16>(v9417)
  t742 = extract<15:8>(v9417)
  t743 = extract<63:56>(v9425)
  t744 = extract<55:48>(v9425)
  t745 = extract<47:40>(v9425)
  t746 = extract<39:32>(v9425)
  t747 = extract<31:24>(v9425)
  t748 = extract<23:16>(v9425)
  t749 = extract<15:8>(v9425)
  t750 = extract<63:56>(v9645)
  t751 = extract<55:48>(v9645)
  t752 = extract<47:40>(v9645)
  t753 = extract<39:32>(v9645)
  t754 = extract<31:24>(v9645)
  t755 = extract<23:16>(v9645)
  t756 = extract<15:8>(v9645)
  t757 = extract<63:56>(v9629)
  t758 = extract<55:48>(v9629)
  t759 = extract<47:40>(v9629)
  t760 = extract<39:32>(v9629)
  t761 = extract<31:24>(v9629)
  t762 = extract<23:16>(v9629)
  t763 = extract<15:8>(v9629)
  t764 = extract<63:56>(v9709)
  t765 = extract<55:48>(v9709)
  t766 = extract<47:40>(v9709)
  t767 = extract<39:32>(v9709)
  t768 = extract<31:24>(v9709)
  t769 = extract<23:16>(v9709)
  t770 = extract<15:8>(v9709)
  t771 = extract<63:56>(v9742)
  t772 = extract<55:48>(v9742)
  t773 = extract<47:40>(v9742)
  t774 = extract<39:32>(v9742)
  t775 = extract<31:24>(v9742)
  t776 = extract<23:16>(v9742)
  t777 = extract<15:8>(v9742)
  t778 = extract<63:56>(v9844)
  t779 = extract<55:48>(v9844)
  t780 = extract<47:40>(v9844)
  t781 = extract<39:32>(v9844)
  t782 = extract<31:24>(v9844)
  t783 = extract<23:16>(v9844)
  t784 = extract<15:8>(v9844)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822e799e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822a9dc7: mov rbp, rsp
    rbp = v2770;

    // 0x1822a9dd1: mov rdx, qword ptr [r12 + 0x148]
    rdx = v2484;

    // 0x1822a9dd9: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1822a9df8: mov rax, rsi
    rax = v2807;

    // 0x1822a9e20: mov r15, qword ptr [r12 + 0x188]
    r15 = v2598;

    // 0x1822a9e5f: imul rcx, rdi
    rcx = v2827;

    // 0x1822a9e95: mov rbx, r15
    rbx = v2851;

    // 0x1822a9e98: xor rbx, r9
    rbx = v2969;

    // 0x1822a9e9f: mov rcx, rbx
    rcx = v2980;

    // 0x1822a9ea6: mov r10, rbx
    r10 = v2980;

    // 0x1822a9ebe: mov r12, r15
    r12 = v2851;

    // 0x1822a9ec1: xor r12, r14
    r12 = v3009;

    // 0x1822a9ec8: mov rcx, r12
    rcx = v3031;

    // 0x1822a9ecf: mov r8, r12
    r8 = v3031;

    // 0x1822a9f01: mov rbx, r15
    rbx = v2851;

    // 0x1822a9f04: xor rbx, r10
    rbx = v3099;

    // 0x1822a9f0b: mov rcx, rbx
    rcx = v3110;

    // 0x1822a9f12: mov r14, rbx
    r14 = v3110;

    // 0x1822a9f3d: mov r14, r15
    r14 = v2851;

    // 0x1822a9f40: xor r14, rbx
    r14 = v3166;

    // 0x1822a9f47: mov rcx, r14
    rcx = v3177;

    // 0x1822a9f4e: mov r12, r14
    r12 = v3177;

    // 0x1822a9f81: mov r14, r15
    r14 = v2851;

    // 0x1822a9f84: xor r14, r10
    r14 = v3249;

    // 0x1822a9f8b: mov rcx, r14
    rcx = v3260;

    // 0x1822a9f92: mov r12, r14
    r12 = v3260;

    // 0x1822a9fc1: mov r13, rcx
    r13 = v3328;

    // 0x1822a9fd1: mov rcx, rsi
    rcx = v2807;

    // 0x1822a9fe4: imul r8, rdi
    r8 = v3355;

    // 0x1822aa037: imul rcx, rdi
    rcx = v3454;

    // 0x1822aa045: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2673;

    // 0x1822aa049: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x1822aa04c: add rcx, r13
    rcx = v3495;

    // 0x1822aa053: mov rsi, qword ptr [rbx + 0x160]
    rsi = v2048;

    // 0x1822aa05f: mov r8d, esi
    r8 = t1;

    // 0x1822aa062: and r8d, edx
    r8 = t2;

    // 0x1822aa065: mov r9, rsi
    r9 = v3516;

    // 0x1822aa068: shr r9, 0x17
    r9 = t3;

    // 0x1822aa071: mov ecx, r9d
    rcx = t4;

    // 0x1822aa074: or ecx, edi
    rcx = t5;

    // 0x1822aa076: lea r14d, [rsi - 1]
    r14 = t6;

    // 0x1822aa07a: mov r11, rsi
    r11 = v3516;

    // 0x1822aa084: and r14d, edx
    r14 = t7;

    // 0x1822aa08d: setne r10b
    r10 = t8;

    // 0x1822aa096: seta sil
    rsi = t9;

    // 0x1822aa09a: add r9d, r10d
    r9 = t10;

    // 0x1822aa09d: lea r12d, [r9 + rdi]
    r12 = t11;

    // 0x1822aa0a1: mov r14d, r12d
    r14 = t11;

    // 0x1822aa0a4: and r14d, edx
    r14 = t12;

    // 0x1822aa0a7: sub r12d, ecx
    r12 = t13;

    // 0x1822aa0aa: sub r12d, esi
    r12 = t14;

    // 0x1822aa0ad: and edx, r12d
    rdx = t15;

    // 0x1822aa0b0: shl r12, 0x17
    r12 = t16;

    // 0x1822aa0b4: mov r8d, r11d
    r8 = t17;

    // 0x1822aa0b7: and r8d, 0x7fffff
    r8 = t18;

    // 0x1822aa0be: or r8, r12
    r8 = t19;

    // 0x1822aa0cb: sete r12b
    r12 = t20;

    // 0x1822aa0cf: and r12d, r10d
    r12 = t21;

    // 0x1822aa0d8: setb r9b
    r9 = t22;

    // 0x1822aa0dc: or r9d, r12d
    r9 = t23;

    // 0x1822aa0e4: seta dil
    rdi = t24;

    // 0x1822aa0e8: add ecx, esi
    rcx = t25;

    // 0x1822aa0ea: neg ecx
    rcx = t26;

    // 0x1822aa0f4: sete dl
    rdx = t27;

    // 0x1822aa0f7: and edx, esi
    rdx = t28;

    // 0x1822aa0f9: or edx, edi
    rdx = t29;

    // 0x1822aa0fb: sub r9d, edx
    r9 = t30;

    // 0x1822aa108: and rcx, r8
    rcx = t31;

    // 0x1822aa10b: shl r9, 0x2e
    r9 = t32;

    // 0x1822aa10f: or rcx, r9
    rcx = t33;

    // 0x1822aa116: mov rcx, qword ptr [rbx + 0x68]
    rcx = v2050;

    // 0x1822aa124: mov rdx, rcx
    rdx = v3843;

    // 0x1822aa127: mov r10, rcx
    r10 = v3843;

    // 0x1822aa12a: xor rdx, rdi
    rdx = t34;

    // 0x1822aa12d: imul rdx, rdi
    rdx = t35;

    // 0x1822aa131: mov rcx, rdx
    rcx = v3858;

    // 0x1822aa134: shr rcx, 0x3c
    rcx = t36;

    // 0x1822aa138: mov rsi, rdx
    rsi = v3858;

    // 0x1822aa13b: shr rsi, 0x20
    rsi = t37;

    // 0x1822aa13f: shr rsi, cl
    rsi = t38;

    // 0x1822aa142: xor rsi, rdx
    rsi = t39;

    // 0x1822aa14f: mov r9, r10
    r9 = v3849;

    // 0x1822aa152: xor r9, r8
    r9 = t40;

    // 0x1822aa155: imul r9, r8
    r9 = t41;

    // 0x1822aa159: mov rcx, r9
    rcx = v3905;

    // 0x1822aa15c: shr rcx, 0x3c
    rcx = t42;

    // 0x1822aa160: mov rdx, r9
    rdx = v3905;

    // 0x1822aa163: shr rdx, 0x20
    rdx = t43;

    // 0x1822aa167: shr rdx, cl
    rdx = t44;

    // 0x1822aa16a: imul rsi, rdi
    rsi = t45;

    // 0x1822aa16e: xor rdx, r9
    rdx = t46;

    // 0x1822aa171: imul rdx, r8
    rdx = t47;

    // 0x1822aa175: xor rsi, rdx
    rsi = t48;

    // 0x1822aa182: mov r8, r10
    r8 = v3849;

    // 0x1822aa185: mov r11, r10
    r11 = v3849;

    // 0x1822aa188: xor r8, rdi
    r8 = t49;

    // 0x1822aa18b: imul r8, rdi
    r8 = t50;

    // 0x1822aa18f: mov rcx, r8
    rcx = v3969;

    // 0x1822aa192: shr rcx, 0x3c
    rcx = t51;

    // 0x1822aa196: mov r9, r8
    r9 = v3969;

    // 0x1822aa199: shr r9, 0x20
    r9 = t52;

    // 0x1822aa19d: shr r9, cl
    r9 = t53;

    // 0x1822aa1aa: xor rcx, rsi
    rcx = t54;

    // 0x1822aa1ad: xor r9, r8
    r9 = t55;

    // 0x1822aa1b0: imul r9, rdi
    r9 = t56;

    // 0x1822aa1b4: xor r9, rdx
    r9 = t57;

    // 0x1822aa1c1: xor rsi, r9
    rsi = t58;

    // 0x1822aa1c4: mov r12, qword ptr [rbp - 0x30]
    r12 = v2794;

    // 0x1822aa1e3: sub rdi, r13
    rdi = v4056;

    // 0x1822aa1f1: mov r10, rdi
    r10 = v4085;

    // 0x1822aa1f8: or rsi, rcx
    rsi = t59;

    // 0x1822aa1fb: sete sil
    rsi = t60;

    // 0x1822aa209: mov r8, r11
    r8 = v3960;

    // 0x1822aa213: xor r8, rdi
    r8 = t61;

    // 0x1822aa216: imul r8, rdi
    r8 = t62;

    // 0x1822aa21a: mov rcx, r8
    rcx = v4133;

    // 0x1822aa21d: shr rcx, 0x3c
    rcx = t63;

    // 0x1822aa221: mov r9, r8
    r9 = v4133;

    // 0x1822aa224: shr r9, 0x20
    r9 = t64;

    // 0x1822aa228: shr r9, cl
    r9 = t65;

    // 0x1822aa22b: xor r9, r8
    r9 = t66;

    // 0x1822aa22e: imul r9, rdi
    r9 = t67;

    // 0x1822aa235: xor r9, rdx
    r9 = t68;

    // 0x1822aa24a: sete cl
    rcx = t69;

    // 0x1822aa252: mov r8, rcx
    r8 = v4203;

    // 0x1822aa263: mov rdi, r11
    rdi = v3960;

    // 0x1822aa266: xor rdi, rax
    rdi = t70;

    // 0x1822aa269: imul rdi, rax
    rdi = t71;

    // 0x1822aa26d: mov rcx, rdi
    rcx = v4234;

    // 0x1822aa270: shr rcx, 0x3c
    rcx = t72;

    // 0x1822aa274: mov rsi, rdi
    rsi = v4234;

    // 0x1822aa277: shr rsi, 0x20
    rsi = t73;

    // 0x1822aa27b: shr rsi, cl
    rsi = t74;

    // 0x1822aa27e: xor rsi, rdi
    rsi = t75;

    // 0x1822aa281: imul rsi, rax
    rsi = t76;

    // 0x1822aa285: xor rsi, rdx
    rsi = t77;

    // 0x1822aa28c: sub rsi, r11
    rsi = v4274;

    // 0x1822aa299: mov r9, r15
    r9 = v2851;

    // 0x1822aa29c: xor r9, rdx
    r9 = v4291;

    // 0x1822aa2a3: mov rcx, r9
    rcx = v4302;

    // 0x1822aa2aa: mov rdi, r9
    rdi = v4302;

    // 0x1822aa2be: add r14, rsi
    r14 = t78;

    // 0x1822aa2d2: mov r9, r15
    r9 = v2851;

    // 0x1822aa2d5: xor r9, rsi
    r9 = v4352;

    // 0x1822aa2dc: mov rcx, r9
    rcx = v4363;

    // 0x1822aa2e3: mov rdx, r9
    rdx = v4363;

    // 0x1822aa301: mov r9, r15
    r9 = v2851;

    // 0x1822aa304: xor r9, rsi
    r9 = v4410;

    // 0x1822aa30b: mov rcx, r9
    rcx = v4421;

    // 0x1822aa312: mov r10, r9
    r10 = v4421;

    // 0x1822aa34c: add r11, r14
    r11 = v4486;

    // 0x1822aa359: sub r8, r11
    r8 = v4509;

    // 0x1822aa368: mov r13, r8
    r13 = v4532;

    // 0x1822aa37b: mov rax, r15
    rax = v2851;

    // 0x1822aa37e: mov r9, r15
    r9 = v2851;

    // 0x1822aa385: xor rax, r10
    rax = v4547;

    // 0x1822aa38c: mov rcx, rax
    rcx = v4571;

    // 0x1822aa393: mov r12, rax
    r12 = v4571;

    // 0x1822aa39d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2673;

    // 0x1822aa3a1: mov r8, qword ptr [rsi + 0x30]
    r8 = v2049;

    // 0x1822aa3a5: mov rcx, qword ptr [rsi + 0x168]
    rcx = v2051;

    // 0x1822aa3b0: mov rcx, qword ptr [rsi + 0x190]
    rcx = v2652;

    // 0x1822aa3c5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2920;

    // 0x1822aa3c9: mov r15, qword ptr [rbp - 0x18]
    r15 = v2950;

    // 0x1822aa3f7: mov rsi, rcx
    rsi = v4688;

    // 0x1822aa408: xor r9, rax
    r9 = v4708;

    // 0x1822aa40f: mov rcx, r9
    rcx = v4717;

    // 0x1822aa416: mov r12, r9
    r12 = v4717;

    // 0x1822aa42a: sub r12, r11
    r12 = v4757;

    // 0x1822aa42d: mov rdi, r13
    rdi = v4536;

    // 0x1822aa434: sub r12, r13
    r12 = v4764;

    // 0x1822aa452: mov r10, qword ptr [rbp - 0x30]
    r10 = v2794;

    // 0x1822aa467: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3375;

    // 0x1822aa46e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3416;

    // 0x1822aa481: add r11, rax
    r11 = v4838;

    // 0x1822aa48e: mov rbx, r8
    rbx = v4602;

    // 0x1822aa491: xor rbx, rax
    rbx = t79;

    // 0x1822aa494: imul rbx, rax
    rbx = t80;

    // 0x1822aa498: mov rcx, rbx
    rcx = v4870;

    // 0x1822aa49b: shr rcx, 0x3c
    rcx = t81;

    // 0x1822aa49f: mov rdx, rbx
    rdx = v4870;

    // 0x1822aa4a2: shr rdx, 0x20
    rdx = t82;

    // 0x1822aa4a6: shr rdx, cl
    rdx = t83;

    // 0x1822aa4b3: sub r9, r11
    r9 = v4899;

    // 0x1822aa4b6: xor rdx, rbx
    rdx = t84;

    // 0x1822aa4b9: imul rdx, rax
    rdx = t85;

    // 0x1822aa4c7: mov r11, r8
    r11 = v4602;

    // 0x1822aa4ca: xor r11, rax
    r11 = t86;

    // 0x1822aa4cd: imul r11, rax
    r11 = t87;

    // 0x1822aa4d1: mov rcx, r11
    rcx = v4931;

    // 0x1822aa4d4: shr rcx, 0x3c
    rcx = t88;

    // 0x1822aa4d8: mov rbx, r11
    rbx = v4931;

    // 0x1822aa4db: shr rbx, 0x20
    rbx = t89;

    // 0x1822aa4df: shr rbx, cl
    rbx = t90;

    // 0x1822aa4e2: xor rbx, r11
    rbx = t91;

    // 0x1822aa4e5: imul rbx, rax
    rbx = t92;

    // 0x1822aa4e9: xor rbx, rdx
    rbx = t93;

    // 0x1822aa4f6: xor rax, rbx
    rax = t94;

    // 0x1822aa503: mov rsi, r8
    rsi = v4602;

    // 0x1822aa506: xor rsi, r11
    rsi = t95;

    // 0x1822aa509: imul rsi, r11
    rsi = t96;

    // 0x1822aa50d: mov rcx, rsi
    rcx = v4998;

    // 0x1822aa510: shr rcx, 0x3c
    rcx = t97;

    // 0x1822aa514: mov rbx, rsi
    rbx = v4998;

    // 0x1822aa517: shr rbx, 0x20
    rbx = t98;

    // 0x1822aa51b: shr rbx, cl
    rbx = t99;

    // 0x1822aa51e: xor rbx, rsi
    rbx = t100;

    // 0x1822aa521: imul rbx, r11
    rbx = t101;

    // 0x1822aa525: xor rbx, rdx
    rbx = t102;

    // 0x1822aa532: xor rcx, rbx
    rcx = t103;

    // 0x1822aa549: or rcx, rax
    rcx = t104;

    // 0x1822aa54c: sete bl
    rbx = t105;

    // 0x1822aa559: mov rsi, r8
    rsi = v4602;

    // 0x1822aa55c: xor rsi, rax
    rsi = t106;

    // 0x1822aa55f: imul rsi, rax
    rsi = t107;

    // 0x1822aa563: mov rcx, rsi
    rcx = v5102;

    // 0x1822aa566: shr rcx, 0x3c
    rcx = t108;

    // 0x1822aa56a: mov r11, rsi
    r11 = v5102;

    // 0x1822aa56d: shr r11, 0x20
    r11 = t109;

    // 0x1822aa571: shr r11, cl
    r11 = t110;

    // 0x1822aa57e: mov r12, qword ptr [rbp - 0x10]
    r12 = v3474;

    // 0x1822aa582: mov r15, qword ptr [rbp - 0x80]
    r15 = v3825;

    // 0x1822aa58a: xor r11, rsi
    r11 = t111;

    // 0x1822aa58d: imul r11, rax
    r11 = t112;

    // 0x1822aa594: xor r11, rdx
    r11 = t113;

    // 0x1822aa5a7: sete r12b
    r12 = t114;

    // 0x1822aa5b5: xor r8, rsi
    r8 = t115;

    // 0x1822aa5b8: imul r8, rsi
    r8 = t116;

    // 0x1822aa5bc: mov rcx, r8
    rcx = v5201;

    // 0x1822aa5bf: shr rcx, 0x3c
    rcx = t117;

    // 0x1822aa5c3: mov rax, r8
    rax = v5201;

    // 0x1822aa5c6: shr rax, 0x20
    rax = t118;

    // 0x1822aa5ca: shr rax, cl
    rax = t119;

    // 0x1822aa5d3: xor rax, r8
    rax = t120;

    // 0x1822aa5d6: imul rax, rsi
    rax = t121;

    // 0x1822aa5da: xor rax, rdx
    rax = t122;

    // 0x1822aa5dd: add r14, qword ptr [rbp - 0x50]
    r14 = v4085;

    // 0x1822aa5e1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3332;

    // 0x1822aa5e5: sub rax, rbx
    rax = v5250;

    // 0x1822aa5e8: mov rcx, rax
    rcx = v5267;

    // 0x1822aa5eb: sub rcx, r14
    rcx = v5275;

    // 0x1822aa5ee: sub rcx, qword ptr [rbp - 0x48]
    rcx = v5277;

    // 0x1822aa5f2: sub rcx, r13
    rcx = v5285;

    // 0x1822aa5f5: sub rcx, r9
    rcx = v5293;

    // 0x1822aa602: add rsi, rcx
    rsi = t123;

    // 0x1822aa605: add r14, qword ptr [rbp - 0x40]
    r14 = v3497;

    // 0x1822aa609: add r14, qword ptr [rbp - 8]
    r14 = v5319;

    // 0x1822aa60d: add r14, r9
    r14 = v5327;

    // 0x1822aa621: add rcx, rsi
    rcx = v5345;

    // 0x1822aa624: mov r14, rcx
    r14 = v5357;

    // 0x1822aa62b: mov r8, r10
    r8 = v4809;

    // 0x1822aa639: or rsi, qword ptr [rbp - 0xb0]
    rsi = v2884;

    // 0x1822aa64a: mov rcx, r10
    rcx = v4809;

    // 0x1822aa670: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3516;

    // 0x1822aa677: mov r10, r11
    r10 = v5444;

    // 0x1822aa67a: shr r10, cl
    r10 = t124;

    // 0x1822aa684: sub rcx, rbx
    rcx = v5455;

    // 0x1822aa687: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5065;

    // 0x1822aa68f: sub rax, rcx
    rax = v5267;

    // 0x1822aa69c: add rbx, rax
    rbx = t125;

    // 0x1822aa6a3: or r12, rdx
    r12 = v5465;

    // 0x1822aa6a6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2673;

    // 0x1822aa6ad: or rsi, qword ptr [rbp - 0x38]
    rsi = v5393;

    // 0x1822aa6b1: mov r13, qword ptr [rbp - 0x70]
    r13 = v4203;

    // 0x1822aa6b5: or rsi, r13
    rsi = v5513;

    // 0x1822aa6b8: or rsi, r12
    rsi = v5522;

    // 0x1822aa6bb: mov r15, qword ptr [rbp - 0x20]
    r15 = v4688;

    // 0x1822aa6bf: or rsi, r15
    rsi = v5529;

    // 0x1822aa6c2: mov rax, r11
    rax = v5444;

    // 0x1822aa6c5: mov r14, qword ptr [rbp - 0x98]
    r14 = v3960;

    // 0x1822aa6cc: sub rax, r14
    rax = t126;

    // 0x1822aa6cf: imul rax, rsi
    rax = v5549;

    // 0x1822aa6d3: add rax, r14
    rax = t127;

    // 0x1822aa6d6: mov r11, rax
    r11 = v5561;

    // 0x1822aa6d9: mov rax, r14
    rax = v5547;

    // 0x1822aa6dc: sub rax, r10
    rax = t128;

    // 0x1822aa6df: imul rax, rsi
    rax = v5573;

    // 0x1822aa6e3: add rax, r10
    rax = t129;

    // 0x1822aa6f1: mov r11, qword ptr [rbp - 0x68]
    r11 = v4604;

    // 0x1822aa6f5: sub r11, rdi
    r11 = t130;

    // 0x1822aa702: add rax, r11
    rax = t131;

    // 0x1822aa712: imul rax, rsi
    rax = v5627;

    // 0x1822aa716: add r11, rax
    r11 = t132;

    // 0x1822aa720: mov rax, qword ptr [rbp - 0x60]
    rax = v2851;

    // 0x1822aa724: sub rax, r10
    rax = t133;

    // 0x1822aa727: imul rax, rsi
    rax = v5670;

    // 0x1822aa72b: add rax, r10
    rax = t134;

    // 0x1822aa756: add rsi, rax
    rsi = v5721;

    // 0x1822aa760: mov rax, qword ptr [rbp - 0x40]
    rax = v3497;

    // 0x1822aa764: mov r8, qword ptr [rbp - 0x78]
    r8 = v4617;

    // 0x1822aa76b: add rax, rcx
    rax = v5756;

    // 0x1822aa76e: mov rcx, rax
    rcx = v5764;

    // 0x1822aa77e: add rax, rbx
    rax = v5776;

    // 0x1822aa788: mov r9, r13
    r9 = v5520;

    // 0x1822aa78b: or r9, qword ptr [rbp - 0xa0]
    r9 = v4038;

    // 0x1822aa792: or r15, qword ptr [rbp - 0x38]
    r15 = v4519;

    // 0x1822aa7bc: add rcx, r9
    rcx = v5831;

    // 0x1822aa7c3: sub r9, rcx
    r9 = v5827;

    // 0x1822aa7d0: add rsi, r9
    rsi = v5853;

    // 0x1822aa7d7: add rax, r8
    rax = v5754;

    // 0x1822aa7da: add rax, rcx
    rax = v5867;

    // 0x1822aa7dd: add rax, rsi
    rax = v5875;

    // 0x1822aa7f1: mov r12, rdx
    r12 = v5500;

    // 0x1822aa7fb: pop rbp
    rbp = v2057;

    // 0x18221a1a8: mov rax, qword ptr [r12 + 0x198]
    rax = v5733;

    // 0x18221a1b0: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5784;

    // 0x18221a1bf: mov rsp, r12
    rsp = v5909;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t135;
    zmm0 = t136;
    zmm0 = t137;
    zmm0 = t138;
    zmm0 = t139;
    zmm0 = t140;
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;

    // 0x18221a1f6: mov r12, rsp
    r12 = v6731;

    // 0x1822a9dc7: mov rbp, rsp
    rbp = v6823;

    // 0x1822a9dd9: mov r11, qword ptr [r12 + 0x198]
    r11 = v6784;

    // 0x1822a9df8: mov rax, rsi
    rax = v6860;

    // 0x1822a9e18: seta r10b
    r10 = t145;

    // 0x1822a9e20: mov r15, qword ptr [r12 + 0x188]
    r15 = v5682;

    // 0x1822a9e5f: imul rcx, rdi
    rcx = v6880;

    // 0x1822a9e95: mov rbx, r15
    rbx = v6904;

    // 0x1822a9e98: xor rbx, r9
    rbx = t146;

    // 0x1822a9e9b: imul rbx, r9
    rbx = t147;

    // 0x1822a9e9f: mov rcx, rbx
    rcx = v7033;

    // 0x1822a9ea2: shr rcx, 0x3c
    rcx = t148;

    // 0x1822a9ea6: mov r10, rbx
    r10 = v7033;

    // 0x1822a9ea9: shr r10, 0x20
    r10 = t149;

    // 0x1822a9ead: shr r10, cl
    r10 = t150;

    // 0x1822a9ebe: mov r12, r15
    r12 = v6904;

    // 0x1822a9ec1: xor r12, r14
    r12 = t151;

    // 0x1822a9ec4: imul r12, r14
    r12 = t152;

    // 0x1822a9ec8: mov rcx, r12
    rcx = v7084;

    // 0x1822a9ecb: shr rcx, 0x3c
    rcx = t153;

    // 0x1822a9ecf: mov r8, r12
    r8 = v7084;

    // 0x1822a9ed2: shr r8, 0x20
    r8 = t154;

    // 0x1822a9ed6: shr r8, cl
    r8 = t155;

    // 0x1822a9ed9: xor r10, rbx
    r10 = t156;

    // 0x1822a9edc: imul r10, r9
    r10 = t157;

    // 0x1822a9ee0: xor r8, r12
    r8 = t158;

    // 0x1822a9ee3: imul r8, r14
    r8 = t159;

    // 0x1822a9ee7: xor r10, r8
    r10 = t160;

    // 0x1822a9ef4: add r9, r10
    r9 = t161;

    // 0x1822a9f01: mov rbx, r15
    rbx = v6904;

    // 0x1822a9f04: xor rbx, r10
    rbx = t162;

    // 0x1822a9f07: imul rbx, r10
    rbx = t163;

    // 0x1822a9f0b: mov rcx, rbx
    rcx = v7163;

    // 0x1822a9f0e: shr rcx, 0x3c
    rcx = t164;

    // 0x1822a9f12: mov r14, rbx
    r14 = v7163;

    // 0x1822a9f15: shr r14, 0x20
    r14 = t165;

    // 0x1822a9f19: shr r14, cl
    r14 = t166;

    // 0x1822a9f1c: xor r14, rbx
    r14 = t167;

    // 0x1822a9f1f: imul r14, r10
    r14 = t168;

    // 0x1822a9f23: xor r14, r8
    r14 = t169;

    // 0x1822a9f30: xor r10, r14
    r10 = t170;

    // 0x1822a9f3d: mov r14, r15
    r14 = v6904;

    // 0x1822a9f40: xor r14, rbx
    r14 = t171;

    // 0x1822a9f43: imul r14, rbx
    r14 = t172;

    // 0x1822a9f47: mov rcx, r14
    rcx = v7230;

    // 0x1822a9f4a: shr rcx, 0x3c
    rcx = t173;

    // 0x1822a9f4e: mov r12, r14
    r12 = v7230;

    // 0x1822a9f51: shr r12, 0x20
    r12 = t174;

    // 0x1822a9f55: shr r12, cl
    r12 = t175;

    // 0x1822a9f58: xor r12, r14
    r12 = t176;

    // 0x1822a9f5b: imul r12, rbx
    r12 = t177;

    // 0x1822a9f5f: xor r12, r8
    r12 = t178;

    // 0x1822a9f6c: xor rcx, r12
    rcx = t179;

    // 0x1822a9f71: or rcx, r10
    rcx = t180;

    // 0x1822a9f74: sete bl
    rbx = t181;

    // 0x1822a9f81: mov r14, r15
    r14 = v6904;

    // 0x1822a9f84: xor r14, r10
    r14 = t182;

    // 0x1822a9f87: imul r14, r10
    r14 = t183;

    // 0x1822a9f8b: mov rcx, r14
    rcx = v7313;

    // 0x1822a9f8e: shr rcx, 0x3c
    rcx = t184;

    // 0x1822a9f92: mov r12, r14
    r12 = v7313;

    // 0x1822a9f95: shr r12, 0x20
    r12 = t185;

    // 0x1822a9f99: shr r12, cl
    r12 = t186;

    // 0x1822a9f9c: xor r12, r14
    r12 = t187;

    // 0x1822a9f9f: imul r12, r10
    r12 = t188;

    // 0x1822a9fa3: xor r12, r8
    r12 = t189;

    // 0x1822a9fb8: sete cl
    rcx = t190;

    // 0x1822a9fbb: and ecx, ebx
    rcx = t191;

    // 0x1822a9fbd: imul rcx, r9
    rcx = t192;

    // 0x1822a9fc1: mov r13, rcx
    r13 = v7382;

    // 0x1822a9fd1: mov rcx, rsi
    rcx = v6860;

    // 0x1822a9fe4: imul r8, rdi
    r8 = v7409;

    // 0x1822aa037: imul rcx, rdi
    rcx = v7508;

    // 0x1822aa045: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6740;

    // 0x1822aa049: mov rcx, qword ptr [rbx]
    rcx = v6763;

    // 0x1822aa04c: add rcx, r13
    rcx = t193;

    // 0x1822aa053: mov rsi, qword ptr [rbx + 0x160]
    rsi = v5569;

    // 0x1822aa05f: mov r8d, esi
    r8 = t194;

    // 0x1822aa062: and r8d, edx
    r8 = t195;

    // 0x1822aa065: mov r9, rsi
    r9 = v7570;

    // 0x1822aa068: shr r9, 0x17
    r9 = t196;

    // 0x1822aa071: mov ecx, r9d
    rcx = t197;

    // 0x1822aa074: or ecx, edi
    rcx = t198;

    // 0x1822aa076: lea r14d, [rsi - 1]
    r14 = t199;

    // 0x1822aa07a: mov r11, rsi
    r11 = v7570;

    // 0x1822aa084: and r14d, edx
    r14 = t200;

    // 0x1822aa08d: setne r10b
    r10 = t201;

    // 0x1822aa096: seta sil
    rsi = t202;

    // 0x1822aa09a: add r9d, r10d
    r9 = t203;

    // 0x1822aa09d: lea r12d, [r9 + rdi]
    r12 = t204;

    // 0x1822aa0a1: mov r14d, r12d
    r14 = t204;

    // 0x1822aa0a4: and r14d, edx
    r14 = t205;

    // 0x1822aa0a7: sub r12d, ecx
    r12 = t206;

    // 0x1822aa0aa: sub r12d, esi
    r12 = t207;

    // 0x1822aa0ad: and edx, r12d
    rdx = t208;

    // 0x1822aa0b0: shl r12, 0x17
    r12 = t209;

    // 0x1822aa0b4: mov r8d, r11d
    r8 = t210;

    // 0x1822aa0b7: and r8d, 0x7fffff
    r8 = t211;

    // 0x1822aa0be: or r8, r12
    r8 = t212;

    // 0x1822aa0cb: sete r12b
    r12 = t213;

    // 0x1822aa0cf: and r12d, r10d
    r12 = t214;

    // 0x1822aa0d8: setb r9b
    r9 = t215;

    // 0x1822aa0dc: or r9d, r12d
    r9 = t216;

    // 0x1822aa0e4: seta dil
    rdi = t217;

    // 0x1822aa0e8: add ecx, esi
    rcx = t218;

    // 0x1822aa0ea: neg ecx
    rcx = t219;

    // 0x1822aa0f4: sete dl
    rdx = t220;

    // 0x1822aa0f7: and edx, esi
    rdx = t221;

    // 0x1822aa0f9: or edx, edi
    rdx = t222;

    // 0x1822aa0fb: sub r9d, edx
    r9 = t223;

    // 0x1822aa108: and rcx, r8
    rcx = t224;

    // 0x1822aa10b: shl r9, 0x2e
    r9 = t225;

    // 0x1822aa10f: or rcx, r9
    rcx = t226;

    // 0x1822aa116: mov rcx, qword ptr [rbx + 0x68]
    rcx = v5585;

    // 0x1822aa124: mov rdx, rcx
    rdx = v7897;

    // 0x1822aa127: mov r10, rcx
    r10 = v7897;

    // 0x1822aa12a: xor rdx, rdi
    rdx = t227;

    // 0x1822aa12d: imul rdx, rdi
    rdx = t228;

    // 0x1822aa131: mov rcx, rdx
    rcx = v7912;

    // 0x1822aa134: shr rcx, 0x3c
    rcx = t229;

    // 0x1822aa138: mov rsi, rdx
    rsi = v7912;

    // 0x1822aa13b: shr rsi, 0x20
    rsi = t230;

    // 0x1822aa13f: shr rsi, cl
    rsi = t231;

    // 0x1822aa142: xor rsi, rdx
    rsi = t232;

    // 0x1822aa14f: mov r9, r10
    r9 = v7903;

    // 0x1822aa152: xor r9, r8
    r9 = t233;

    // 0x1822aa155: imul r9, r8
    r9 = t234;

    // 0x1822aa159: mov rcx, r9
    rcx = v7959;

    // 0x1822aa15c: shr rcx, 0x3c
    rcx = t235;

    // 0x1822aa160: mov rdx, r9
    rdx = v7959;

    // 0x1822aa163: shr rdx, 0x20
    rdx = t236;

    // 0x1822aa167: shr rdx, cl
    rdx = t237;

    // 0x1822aa16a: imul rsi, rdi
    rsi = t238;

    // 0x1822aa16e: xor rdx, r9
    rdx = t239;

    // 0x1822aa171: imul rdx, r8
    rdx = t240;

    // 0x1822aa175: xor rsi, rdx
    rsi = t241;

    // 0x1822aa182: mov r8, r10
    r8 = v7903;

    // 0x1822aa185: mov r11, r10
    r11 = v7903;

    // 0x1822aa188: xor r8, rdi
    r8 = t242;

    // 0x1822aa18b: imul r8, rdi
    r8 = t243;

    // 0x1822aa18f: mov rcx, r8
    rcx = v8023;

    // 0x1822aa192: shr rcx, 0x3c
    rcx = t244;

    // 0x1822aa196: mov r9, r8
    r9 = v8023;

    // 0x1822aa199: shr r9, 0x20
    r9 = t245;

    // 0x1822aa19d: shr r9, cl
    r9 = t246;

    // 0x1822aa1aa: xor rcx, rsi
    rcx = t247;

    // 0x1822aa1ad: xor r9, r8
    r9 = t248;

    // 0x1822aa1b0: imul r9, rdi
    r9 = t249;

    // 0x1822aa1b4: xor r9, rdx
    r9 = t250;

    // 0x1822aa1c1: xor rsi, r9
    rsi = t251;

    // 0x1822aa1c4: mov r12, qword ptr [rbp - 0x30]
    r12 = v6847;

    // 0x1822aa1e3: sub rdi, r13
    rdi = t252;

    // 0x1822aa1e6: add rdi, 0x431f
    rdi = t253;

    // 0x1822aa1ed: imul rdi, r8
    rdi = v8131;

    // 0x1822aa1f1: mov r10, rdi
    r10 = v8139;

    // 0x1822aa1f8: or rsi, rcx
    rsi = t254;

    // 0x1822aa1fb: sete sil
    rsi = t255;

    // 0x1822aa209: mov r8, r11
    r8 = v8014;

    // 0x1822aa213: xor r8, rdi
    r8 = t256;

    // 0x1822aa216: imul r8, rdi
    r8 = t257;

    // 0x1822aa21a: mov rcx, r8
    rcx = v8187;

    // 0x1822aa21d: shr rcx, 0x3c
    rcx = t258;

    // 0x1822aa221: mov r9, r8
    r9 = v8187;

    // 0x1822aa224: shr r9, 0x20
    r9 = t259;

    // 0x1822aa228: shr r9, cl
    r9 = t260;

    // 0x1822aa22b: xor r9, r8
    r9 = t261;

    // 0x1822aa22e: imul r9, rdi
    r9 = t262;

    // 0x1822aa232: and al, sil
    rax = t263;

    // 0x1822aa235: xor r9, rdx
    r9 = t264;

    // 0x1822aa24a: sete cl
    rcx = t265;

    // 0x1822aa24d: movzx eax, al
    rax = t266;

    // 0x1822aa250: and ecx, eax
    rcx = t267;

    // 0x1822aa252: mov r8, rcx
    r8 = v8260;

    // 0x1822aa263: mov rdi, r11
    rdi = v8014;

    // 0x1822aa266: xor rdi, rax
    rdi = t268;

    // 0x1822aa269: imul rdi, rax
    rdi = t269;

    // 0x1822aa26d: mov rcx, rdi
    rcx = v8291;

    // 0x1822aa270: shr rcx, 0x3c
    rcx = t270;

    // 0x1822aa274: mov rsi, rdi
    rsi = v8291;

    // 0x1822aa277: shr rsi, 0x20
    rsi = t271;

    // 0x1822aa27b: shr rsi, cl
    rsi = t272;

    // 0x1822aa27e: xor rsi, rdi
    rsi = t273;

    // 0x1822aa281: imul rsi, rax
    rsi = t274;

    // 0x1822aa285: xor rsi, rdx
    rsi = t275;

    // 0x1822aa288: lea r11, [r10 + r13]
    r11 = t276;

    // 0x1822aa28c: sub rsi, r11
    rsi = t277;

    // 0x1822aa299: mov r9, r15
    r9 = v6904;

    // 0x1822aa29c: xor r9, rdx
    r9 = t278;

    // 0x1822aa29f: imul r9, rdx
    r9 = t279;

    // 0x1822aa2a3: mov rcx, r9
    rcx = v8359;

    // 0x1822aa2a6: shr rcx, 0x3c
    rcx = t280;

    // 0x1822aa2aa: mov rdi, r9
    rdi = v8359;

    // 0x1822aa2ad: shr rdi, 0x20
    rdi = t281;

    // 0x1822aa2b1: shr rdi, cl
    rdi = t282;

    // 0x1822aa2be: add r14, rsi
    r14 = t283;

    // 0x1822aa2c1: xor rdi, r9
    rdi = t284;

    // 0x1822aa2c4: imul rdi, rdx
    rdi = t285;

    // 0x1822aa2d2: mov r9, r15
    r9 = v6904;

    // 0x1822aa2d5: xor r9, rsi
    r9 = t286;

    // 0x1822aa2d8: imul r9, rsi
    r9 = t287;

    // 0x1822aa2dc: mov rcx, r9
    rcx = v8420;

    // 0x1822aa2df: shr rcx, 0x3c
    rcx = t288;

    // 0x1822aa2e3: mov rdx, r9
    rdx = v8420;

    // 0x1822aa2e6: shr rdx, 0x20
    rdx = t289;

    // 0x1822aa2ea: shr rdx, cl
    rdx = t290;

    // 0x1822aa2ed: xor rdx, r9
    rdx = t291;

    // 0x1822aa2f0: imul rdx, rsi
    rdx = t292;

    // 0x1822aa2f4: xor rdx, rdi
    rdx = t293;

    // 0x1822aa301: mov r9, r15
    r9 = v6904;

    // 0x1822aa304: xor r9, rsi
    r9 = t294;

    // 0x1822aa307: imul r9, rsi
    r9 = t295;

    // 0x1822aa30b: mov rcx, r9
    rcx = v8478;

    // 0x1822aa30e: shr rcx, 0x3c
    rcx = t296;

    // 0x1822aa312: mov r10, r9
    r10 = v8478;

    // 0x1822aa315: shr r10, 0x20
    r10 = t297;

    // 0x1822aa319: shr r10, cl
    r10 = t298;

    // 0x1822aa326: xor rcx, rdx
    rcx = t299;

    // 0x1822aa329: xor r10, r9
    r10 = t300;

    // 0x1822aa32c: imul r10, rsi
    r10 = t301;

    // 0x1822aa330: xor r10, rdi
    r10 = t302;

    // 0x1822aa33d: xor rdx, r10
    rdx = t303;

    // 0x1822aa340: imul r14, r8
    r14 = t304;

    // 0x1822aa34c: add r11, r14
    r11 = t305;

    // 0x1822aa359: sub r8, r11
    r8 = t306;

    // 0x1822aa364: imul r8, rax
    r8 = v8568;

    // 0x1822aa368: mov r13, r8
    r13 = v8589;

    // 0x1822aa36b: or rdx, rcx
    rdx = t307;

    // 0x1822aa36e: sete dl
    rdx = t308;

    // 0x1822aa37b: mov rax, r15
    rax = v6904;

    // 0x1822aa37e: mov r9, r15
    r9 = v6904;

    // 0x1822aa385: xor rax, r10
    rax = t309;

    // 0x1822aa388: imul rax, r10
    rax = t310;

    // 0x1822aa38c: mov rcx, rax
    rcx = v8628;

    // 0x1822aa38f: shr rcx, 0x3c
    rcx = t311;

    // 0x1822aa393: mov r12, rax
    r12 = v8628;

    // 0x1822aa396: shr r12, 0x20
    r12 = t312;

    // 0x1822aa39a: shr r12, cl
    r12 = t313;

    // 0x1822aa39d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6740;

    // 0x1822aa3a1: mov r8, qword ptr [rsi + 0x30]
    r8 = v2049;

    // 0x1822aa3a5: mov rcx, qword ptr [rsi + 0x168]
    rcx = v5649;

    // 0x1822aa3c5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6973;

    // 0x1822aa3c9: mov r15, qword ptr [rbp - 0x18]
    r15 = v7003;

    // 0x1822aa3d1: xor r12, rax
    r12 = t314;

    // 0x1822aa3d4: imul r12, r10
    r12 = t315;

    // 0x1822aa3d8: and dl, bl
    rdx = t316;

    // 0x1822aa3da: xor r12, rdi
    r12 = t317;

    // 0x1822aa3ef: sete cl
    rcx = t318;

    // 0x1822aa3f2: movzx eax, dl
    rax = t319;

    // 0x1822aa3f5: and ecx, eax
    rcx = t320;

    // 0x1822aa3f7: mov rsi, rcx
    rsi = v8748;

    // 0x1822aa408: xor r9, rax
    r9 = t321;

    // 0x1822aa40b: imul r9, rax
    r9 = t322;

    // 0x1822aa40f: mov rcx, r9
    rcx = v8777;

    // 0x1822aa412: shr rcx, 0x3c
    rcx = t323;

    // 0x1822aa416: mov r12, r9
    r12 = v8777;

    // 0x1822aa419: shr r12, 0x20
    r12 = t324;

    // 0x1822aa41d: shr r12, cl
    r12 = t325;

    // 0x1822aa420: xor r12, r9
    r12 = t326;

    // 0x1822aa423: imul r12, rax
    r12 = t327;

    // 0x1822aa427: xor r12, rdi
    r12 = t328;

    // 0x1822aa42a: sub r12, r11
    r12 = t329;

    // 0x1822aa42d: mov rdi, r13
    rdi = v8593;

    // 0x1822aa434: sub r12, r13
    r12 = t330;

    // 0x1822aa441: add r13, r12
    r13 = t331;

    // 0x1822aa444: imul r13, rsi
    r13 = t332;

    // 0x1822aa452: mov r10, qword ptr [rbp - 0x30]
    r10 = v6847;

    // 0x1822aa467: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7429;

    // 0x1822aa46e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7470;

    // 0x1822aa479: lea rax, [rdi + r13]
    rax = t333;

    // 0x1822aa481: add r11, rax
    r11 = t334;

    // 0x1822aa48e: mov rbx, r8
    rbx = v8659;

    // 0x1822aa491: xor rbx, rax
    rbx = t335;

    // 0x1822aa494: imul rbx, rax
    rbx = t336;

    // 0x1822aa498: mov rcx, rbx
    rcx = v8930;

    // 0x1822aa49b: shr rcx, 0x3c
    rcx = t337;

    // 0x1822aa49f: mov rdx, rbx
    rdx = v8930;

    // 0x1822aa4a2: shr rdx, 0x20
    rdx = t338;

    // 0x1822aa4a6: shr rdx, cl
    rdx = t339;

    // 0x1822aa4b3: sub r9, r11
    r9 = t340;

    // 0x1822aa4b6: xor rdx, rbx
    rdx = t341;

    // 0x1822aa4b9: imul rdx, rax
    rdx = t342;

    // 0x1822aa4c7: mov r11, r8
    r11 = v8659;

    // 0x1822aa4ca: xor r11, rax
    r11 = t343;

    // 0x1822aa4cd: imul r11, rax
    r11 = t344;

    // 0x1822aa4d1: mov rcx, r11
    rcx = v8991;

    // 0x1822aa4d4: shr rcx, 0x3c
    rcx = t345;

    // 0x1822aa4d8: mov rbx, r11
    rbx = v8991;

    // 0x1822aa4db: shr rbx, 0x20
    rbx = t346;

    // 0x1822aa4df: shr rbx, cl
    rbx = t347;

    // 0x1822aa4e2: xor rbx, r11
    rbx = t348;

    // 0x1822aa4e5: imul rbx, rax
    rbx = t349;

    // 0x1822aa4e9: xor rbx, rdx
    rbx = t350;

    // 0x1822aa4f6: xor rax, rbx
    rax = t351;

    // 0x1822aa503: mov rsi, r8
    rsi = v8659;

    // 0x1822aa506: xor rsi, r11
    rsi = t352;

    // 0x1822aa509: imul rsi, r11
    rsi = t353;

    // 0x1822aa50d: mov rcx, rsi
    rcx = v9058;

    // 0x1822aa510: shr rcx, 0x3c
    rcx = t354;

    // 0x1822aa514: mov rbx, rsi
    rbx = v9058;

    // 0x1822aa517: shr rbx, 0x20
    rbx = t355;

    // 0x1822aa51b: shr rbx, cl
    rbx = t356;

    // 0x1822aa51e: xor rbx, rsi
    rbx = t357;

    // 0x1822aa521: imul rbx, r11
    rbx = t358;

    // 0x1822aa525: xor rbx, rdx
    rbx = t359;

    // 0x1822aa532: xor rcx, rbx
    rcx = t360;

    // 0x1822aa549: or rcx, rax
    rcx = t361;

    // 0x1822aa54c: sete bl
    rbx = t362;

    // 0x1822aa559: mov rsi, r8
    rsi = v8659;

    // 0x1822aa55c: xor rsi, rax
    rsi = t363;

    // 0x1822aa55f: imul rsi, rax
    rsi = t364;

    // 0x1822aa563: mov rcx, rsi
    rcx = v9162;

    // 0x1822aa566: shr rcx, 0x3c
    rcx = t365;

    // 0x1822aa56a: mov r11, rsi
    r11 = v9162;

    // 0x1822aa56d: shr r11, 0x20
    r11 = t366;

    // 0x1822aa571: shr r11, cl
    r11 = t367;

    // 0x1822aa57e: mov r12, qword ptr [rbp - 0x10]
    r12 = v7528;

    // 0x1822aa582: mov r15, qword ptr [rbp - 0x80]
    r15 = v7879;

    // 0x1822aa58a: xor r11, rsi
    r11 = t368;

    // 0x1822aa58d: imul r11, rax
    r11 = t369;

    // 0x1822aa594: xor r11, rdx
    r11 = t370;

    // 0x1822aa5a7: sete r12b
    r12 = t371;

    // 0x1822aa5b5: xor r8, rsi
    r8 = t372;

    // 0x1822aa5b8: imul r8, rsi
    r8 = t373;

    // 0x1822aa5bc: mov rcx, r8
    rcx = v9261;

    // 0x1822aa5bf: shr rcx, 0x3c
    rcx = t374;

    // 0x1822aa5c3: mov rax, r8
    rax = v9261;

    // 0x1822aa5c6: shr rax, 0x20
    rax = t375;

    // 0x1822aa5ca: shr rax, cl
    rax = t376;

    // 0x1822aa5d3: xor rax, r8
    rax = t377;

    // 0x1822aa5d6: imul rax, rsi
    rax = t378;

    // 0x1822aa5da: xor rax, rdx
    rax = t379;

    // 0x1822aa5dd: add r14, qword ptr [rbp - 0x50]
    r14 = t380;

    // 0x1822aa5e1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7386;

    // 0x1822aa5e5: sub rax, rbx
    rax = t381;

    // 0x1822aa5e8: mov rcx, rax
    rcx = v9327;

    // 0x1822aa5eb: sub rcx, r14
    rcx = t382;

    // 0x1822aa5ee: sub rcx, qword ptr [rbp - 0x48]
    rcx = t383;

    // 0x1822aa5f2: sub rcx, r13
    rcx = t384;

    // 0x1822aa5f5: sub rcx, r9
    rcx = v9353;

    // 0x1822aa602: add rsi, rcx
    rsi = t385;

    // 0x1822aa605: add r14, qword ptr [rbp - 0x40]
    r14 = t386;

    // 0x1822aa609: add r14, qword ptr [rbp - 8]
    r14 = t387;

    // 0x1822aa60d: add r14, r9
    r14 = v9387;

    // 0x1822aa61a: add rcx, r14
    rcx = t388;

    // 0x1822aa621: add rcx, rsi
    rcx = v9405;

    // 0x1822aa624: mov r14, rcx
    r14 = v9417;

    // 0x1822aa62b: mov r8, r10
    r8 = v8869;

    // 0x1822aa639: or rsi, qword ptr [rbp - 0xb0]
    rsi = v6937;

    // 0x1822aa64a: mov rcx, r10
    rcx = v8869;

    // 0x1822aa670: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7570;

    // 0x1822aa677: mov r10, r11
    r10 = v9504;

    // 0x1822aa67a: shr r10, cl
    r10 = t389;

    // 0x1822aa684: sub rcx, rbx
    rcx = t390;

    // 0x1822aa687: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9125;

    // 0x1822aa68f: sub rax, rcx
    rax = v9327;

    // 0x1822aa69c: add rbx, rax
    rbx = t391;

    // 0x1822aa6a3: or r12, rdx
    r12 = v9525;

    // 0x1822aa6a6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6740;

    // 0x1822aa6ad: or rsi, qword ptr [rbp - 0x38]
    rsi = v8576;

    // 0x1822aa6b1: mov r13, qword ptr [rbp - 0x70]
    r13 = v8260;

    // 0x1822aa6b5: or rsi, r13
    rsi = t392;

    // 0x1822aa6b8: or rsi, r12
    rsi = v9582;

    // 0x1822aa6bb: mov r15, qword ptr [rbp - 0x20]
    r15 = v8748;

    // 0x1822aa6bf: or rsi, r15
    rsi = t393;

    // 0x1822aa6c2: mov rax, r11
    rax = v9504;

    // 0x1822aa6c5: mov r14, qword ptr [rbp - 0x98]
    r14 = v8014;

    // 0x1822aa6cc: sub rax, r14
    rax = t394;

    // 0x1822aa6cf: imul rax, rsi
    rax = t395;

    // 0x1822aa6d3: add rax, r14
    rax = t396;

    // 0x1822aa6d6: mov r11, rax
    r11 = v9621;

    // 0x1822aa6d9: mov rax, r14
    rax = v9607;

    // 0x1822aa6dc: sub rax, r10
    rax = t397;

    // 0x1822aa6df: imul rax, rsi
    rax = t398;

    // 0x1822aa6e3: add rax, r10
    rax = t399;

    // 0x1822aa6f1: mov r11, qword ptr [rbp - 0x68]
    r11 = v8661;

    // 0x1822aa6f5: sub r11, rdi
    r11 = t400;

    // 0x1822aa702: add rax, r11
    rax = t401;

    // 0x1822aa712: imul rax, rsi
    rax = t402;

    // 0x1822aa716: add r11, rax
    r11 = t403;

    // 0x1822aa720: mov rax, qword ptr [rbp - 0x60]
    rax = v6904;

    // 0x1822aa724: sub rax, r10
    rax = t404;

    // 0x1822aa727: imul rax, rsi
    rax = t405;

    // 0x1822aa72b: add rax, r10
    rax = t406;

    // 0x1822aa756: add rsi, rax
    rsi = v9781;

    // 0x1822aa760: mov rax, qword ptr [rbp - 0x40]
    rax = v7551;

    // 0x1822aa764: mov r8, qword ptr [rbp - 0x78]
    r8 = v8674;

    // 0x1822aa768: add rax, r8
    rax = t407;

    // 0x1822aa76b: add rax, rcx
    rax = v9816;

    // 0x1822aa76e: mov rcx, rax
    rcx = v9824;

    // 0x1822aa77b: add rax, rcx
    rax = t408;

    // 0x1822aa77e: add rax, rbx
    rax = v9836;

    // 0x1822aa788: mov r9, r13
    r9 = v9580;

    // 0x1822aa78b: or r9, qword ptr [rbp - 0xa0]
    r9 = t409;

    // 0x1822aa792: or r15, qword ptr [rbp - 0x38]
    r15 = t410;

    // 0x1822aa7a0: imul rax, r9
    rax = t411;

    // 0x1822aa7ae: imul r9, rcx
    r9 = t412;

    // 0x1822aa7bc: add rcx, r9
    rcx = t413;

    // 0x1822aa7bf: imul rcx, r15
    rcx = t414;

    // 0x1822aa7c3: sub r9, rcx
    r9 = t415;

    // 0x1822aa7d0: add rsi, r9
    rsi = t416;

    // 0x1822aa7d7: add rax, r8
    rax = t417;

    // 0x1822aa7da: add rax, rcx
    rax = t418;

    // 0x1822aa7dd: add rax, rsi
    rax = v9935;

    // 0x1822aa7ea: add rcx, rax
    rcx = t419;

    // 0x1822aa7ed: add rcx, qword ptr [rbp - 0x10]
    rcx = t420;

    // 0x1822aa7f1: mov r12, rdx
    r12 = v9560;

    // 0x1822aa7fb: pop rbp
    rbp = v5919;

    // 0x18221a8e0: mov rsp, r12
    rsp = v9969;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v2049;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v9645;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a24e: mov r10, qword ptr [rsp + 0x98]
    r10 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a29b: mov r11, qword ptr [rsp + 0x118]
    r11 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v9629;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v9709;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v9742;

    // 0x18221a8f0: ret
    rsp = 0x7fff001ff050;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t421;
    *(uint8_t*)0x7fff001fee4e = t422;
    *(uint8_t*)0x7fff001fee4d = t423;
    *(uint8_t*)0x7fff001fee4c = t424;
    *(uint8_t*)0x7fff001fee4b = t425;
    *(uint8_t*)0x7fff001fee4a = t426;
    *(uint8_t*)0x7fff001fee49 = t427;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t428;
    *(uint8_t*)0x7fff001fee6e = t429;
    *(uint8_t*)0x7fff001fee6d = t430;
    *(uint8_t*)0x7fff001fee6c = t431;
    *(uint8_t*)0x7fff001fee6b = t432;
    *(uint8_t*)0x7fff001fee6a = t433;
    *(uint8_t*)0x7fff001fee69 = t434;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t435;
    *(uint8_t*)0x7fff001fee76 = t436;
    *(uint8_t*)0x7fff001fee75 = t437;
    *(uint8_t*)0x7fff001fee74 = t438;
    *(uint8_t*)0x7fff001fee73 = t439;
    *(uint8_t*)0x7fff001fee72 = t440;
    *(uint8_t*)0x7fff001fee71 = t441;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t442;
    *(uint8_t*)0x7fff001fee7e = t443;
    *(uint8_t*)0x7fff001fee7d = t444;
    *(uint8_t*)0x7fff001fee7c = t445;
    *(uint8_t*)0x7fff001fee7b = t446;
    *(uint8_t*)0x7fff001fee7a = t447;
    *(uint8_t*)0x7fff001fee79 = t448;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t449;
    *(uint8_t*)0x7fff001fee96 = t450;
    *(uint8_t*)0x7fff001fee95 = t451;
    *(uint8_t*)0x7fff001fee94 = t452;
    *(uint8_t*)0x7fff001fee93 = t453;
    *(uint8_t*)0x7fff001fee92 = t454;
    *(uint8_t*)0x7fff001fee91 = t455;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t456;
    *(uint8_t*)0x7fff001feeae = t457;
    *(uint8_t*)0x7fff001feead = t458;
    *(uint8_t*)0x7fff001feeac = t459;
    *(uint8_t*)0x7fff001feeab = t460;
    *(uint8_t*)0x7fff001feeaa = t461;
    *(uint8_t*)0x7fff001feea9 = t462;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t463;
    *(uint8_t*)0x7fff001fef1e = t464;
    *(uint8_t*)0x7fff001fef1d = t465;
    *(uint8_t*)0x7fff001fef1c = t466;
    *(uint8_t*)0x7fff001fef1b = t467;
    *(uint8_t*)0x7fff001fef1a = t468;
    *(uint8_t*)0x7fff001fef19 = t469;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t470;
    *(uint8_t*)0x7fff001fef5e = t471;
    *(uint8_t*)0x7fff001fef5d = t472;
    *(uint8_t*)0x7fff001fef5c = t473;
    *(uint8_t*)0x7fff001fef5b = t474;
    *(uint8_t*)0x7fff001fef5a = t475;
    *(uint8_t*)0x7fff001fef59 = t476;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t477;
    *(uint8_t*)0x7fff001fef76 = t478;
    *(uint8_t*)0x7fff001fef75 = t479;
    *(uint8_t*)0x7fff001fef74 = t480;
    *(uint8_t*)0x7fff001fef73 = t481;
    *(uint8_t*)0x7fff001fef72 = t482;
    *(uint8_t*)0x7fff001fef71 = t483;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t484;
    *(uint8_t*)0x7fff001fefa6 = t485;
    *(uint8_t*)0x7fff001fefa5 = t486;
    *(uint8_t*)0x7fff001fefa4 = t487;
    *(uint8_t*)0x7fff001fefa3 = t488;
    *(uint8_t*)0x7fff001fefa2 = t489;
    *(uint8_t*)0x7fff001fefa1 = t490;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t491;
    *(uint8_t*)0x7fff001fefae = t492;
    *(uint8_t*)0x7fff001fefad = t493;
    *(uint8_t*)0x7fff001fefac = t494;
    *(uint8_t*)0x7fff001fefab = t495;
    *(uint8_t*)0x7fff001fefaa = t496;
    *(uint8_t*)0x7fff001fefa9 = t497;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221e4f3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822e79af: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822e79c0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822a9dc6: push rbp
    *(uint8_t*)0x7fff001fee37 = t477;
    *(uint8_t*)0x7fff001fee36 = t478;
    *(uint8_t*)0x7fff001fee35 = t479;
    *(uint8_t*)0x7fff001fee34 = t480;
    *(uint8_t*)0x7fff001fee33 = t481;
    *(uint8_t*)0x7fff001fee32 = t482;
    *(uint8_t*)0x7fff001fee31 = t483;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822a9e15: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa58e48ad8c8371c0;

    // 0x1822a9e34: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xe5e10025a532df98;

    // 0x1822a9e44: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xe5e10025a532df97;

    // 0x1822a9e50: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2884;

    // 0x1822a9e69: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2920;

    // 0x1822a9e87: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2950;

    // 0x1822a9eba: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x1822a9fb0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x277fa6197bd61cf5;

    // 0x1822a9fee: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x3b;
    *(uint8_t*)0x7fff001feda6 = 0x5a;
    *(uint8_t*)0x7fff001feda5 = 0xd0;
    *(uint8_t*)0x7fff001feda4 = 0xab;
    *(uint8_t*)0x7fff001feda3 = 0x81;
    *(uint8_t*)0x7fff001feda2 = 0x5f;
    *(uint8_t*)0x7fff001feda1 = 0x19;
    *(uint64_t*)0x7fff001feda0 = v3375;

    // 0x1822a9fff: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1822aa013: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xb2;
    *(uint8_t*)0x7fff001fedae = 0xb1;
    *(uint8_t*)0x7fff001fedad = 0x24;
    *(uint8_t*)0x7fff001fedac = 0x43;
    *(uint8_t*)0x7fff001fedab = 0xe0;
    *(uint8_t*)0x7fff001fedaa = 0x72;
    *(uint8_t*)0x7fff001feda9 = 0xf5;
    *(uint64_t*)0x7fff001feda8 = v3416;

    // 0x1822aa041: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3474;

    // 0x1822aa04f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3497;

    // 0x1822aa05f: mov r8d, esi
    *(bytes<0>*)<sym> = t498;

    // 0x1822aa062: and r8d, edx
    *(bytes<0>*)<sym> = t499;

    // 0x1822aa071: mov ecx, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x1822aa074: or ecx, edi
    *(bytes<0>*)<sym> = t501;

    // 0x1822aa076: lea r14d, [rsi - 1]
    *(bytes<0>*)<sym> = t502;

    // 0x1822aa07d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t503;
    *(uint8_t*)0x7fff001fed8e = t504;
    *(uint8_t*)0x7fff001fed8d = t505;
    *(uint8_t*)0x7fff001fed8c = t506;
    *(uint8_t*)0x7fff001fed8b = t507;
    *(uint8_t*)0x7fff001fed8a = t508;
    *(uint8_t*)0x7fff001fed89 = t509;
    *(uint64_t*)0x7fff001fed88 = v3516;

    // 0x1822aa084: and r14d, edx
    *(bytes<0>*)<sym> = t510;

    // 0x1822aa08a: cmp r14d, edx
    *(bytes<0>*)<sym> = t511;

    // 0x1822aa093: cmp r8d, r14d
    *(bytes<0>*)<sym> = t512;

    // 0x1822aa09a: add r9d, r10d
    *(bytes<0>*)<sym> = t513;

    // 0x1822aa09d: lea r12d, [r9 + rdi]
    *(bytes<0>*)<sym> = t514;

    // 0x1822aa0a4: and r14d, edx
    *(bytes<0>*)<sym> = t515;

    // 0x1822aa0a7: sub r12d, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x1822aa0aa: sub r12d, esi
    *(bytes<0>*)<sym> = t517;

    // 0x1822aa0ad: and edx, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x1822aa0b4: mov r8d, r11d
    *(bytes<0>*)<sym> = t519;

    // 0x1822aa0b7: and r8d, 0x7fffff
    *(bytes<0>*)<sym> = t520;

    // 0x1822aa0c4: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t521;

    // 0x1822aa0cf: and r12d, r10d
    *(bytes<0>*)<sym> = t522;

    // 0x1822aa0d5: cmp r14d, edi
    *(bytes<0>*)<sym> = t523;

    // 0x1822aa0dc: or r9d, r12d
    *(bytes<0>*)<sym> = t524;

    // 0x1822aa0e1: cmp edx, r14d
    *(bytes<0>*)<sym> = t525;

    // 0x1822aa0e8: add ecx, esi
    *(bytes<0>*)<sym> = t526;

    // 0x1822aa0ea: neg ecx
    *(bytes<0>*)<sym> = t527;

    // 0x1822aa0ee: test ecx, 0x7f0001
    *(bytes<0>*)<sym> = t528;

    // 0x1822aa0f7: and edx, esi
    *(bytes<0>*)<sym> = t529;

    // 0x1822aa0f9: or edx, edi
    *(bytes<0>*)<sym> = t530;

    // 0x1822aa0fb: sub r9d, edx
    *(bytes<0>*)<sym> = t531;

    // 0x1822aa112: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t532;
    *(uint8_t*)0x7fff001fedb6 = t533;
    *(uint8_t*)0x7fff001fedb5 = t534;
    *(uint8_t*)0x7fff001fedb4 = t535;
    *(uint8_t*)0x7fff001fedb3 = t536;
    *(uint8_t*)0x7fff001fedb2 = t537;
    *(uint8_t*)0x7fff001fedb1 = t538;
    *(uint64_t*)0x7fff001fedb0 = v3825;

    // 0x1822aa1ce: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4038;

    // 0x1822aa1df: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3332;

    // 0x1822aa1f4: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4085;

    // 0x1822aa20c: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t539;
    *(uint8_t*)0x7fff001fed9e = t540;
    *(uint8_t*)0x7fff001fed9d = t541;
    *(uint8_t*)0x7fff001fed9c = t542;
    *(uint8_t*)0x7fff001fed9b = t543;
    *(uint8_t*)0x7fff001fed9a = t544;
    *(uint8_t*)0x7fff001fed99 = t545;
    *(uint64_t*)0x7fff001fed98 = v3960;

    // 0x1822aa242: cmp r9, rcx
    *(bytes<0>*)<sym> = t546;

    // 0x1822aa255: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4203;

    // 0x1822aa360: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4519;

    // 0x1822aa381: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v2851;

    // 0x1822aa3ac: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t547;
    *(uint8_t*)0x7fff001fedce = t548;
    *(uint8_t*)0x7fff001fedcd = t549;
    *(uint8_t*)0x7fff001fedcc = t550;
    *(uint8_t*)0x7fff001fedcb = t551;
    *(uint8_t*)0x7fff001fedca = t552;
    *(uint8_t*)0x7fff001fedc9 = t553;
    *(uint64_t*)0x7fff001fedc8 = v4604;

    // 0x1822aa3b7: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4617;

    // 0x1822aa3cd: mov qword ptr [rcx + rsi], r15
    *(uint64_t*)0x7fff001fed78 = v4634;

    // 0x1822aa3e7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe46c16fa1e8b4401;

    // 0x1822aa3fa: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4688;

    // 0x1822aa430: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v4536;

    // 0x1822aa456: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7def6b9b6a8e7a74;

    // 0x1822aa475: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed78 = v4825;

    // 0x1822aa47d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4838;

    // 0x1822aa541: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5065;

    // 0x1822aa586: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001fed7f = t554;
    *(uint8_t*)0x7fff001fed7e = t555;
    *(uint8_t*)0x7fff001fed7d = t556;
    *(uint8_t*)0x7fff001fed7c = t557;
    *(uint8_t*)0x7fff001fed7b = t558;
    *(uint8_t*)0x7fff001fed7a = t559;
    *(uint8_t*)0x7fff001fed79 = t560;
    *(uint64_t*)0x7fff001fed78 = v5135;

    // 0x1822aa5a4: cmp r11, rax
    *(bytes<0>*)<sym> = t561;

    // 0x1822aa627: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5357;

    // 0x1822aa6aa: mov qword ptr [rdx], r14
    *(uint64_t*)0x7fff001fee40 = v5365;

    // 0x1822aa6e6: mov qword ptr [rdx + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = t562;
    *(uint8_t*)0x7fff001feeae = t563;
    *(uint8_t*)0x7fff001feead = t564;
    *(uint8_t*)0x7fff001feeac = t565;
    *(uint8_t*)0x7fff001feeab = t566;
    *(uint8_t*)0x7fff001feeaa = t567;
    *(uint8_t*)0x7fff001feea9 = t568;
    *(uint64_t*)0x7fff001feea8 = v5585;

    // 0x1822aa6ea: mov qword ptr [rdx + 0x160], r11
    *(uint8_t*)0x7fff001fefa7 = t569;
    *(uint8_t*)0x7fff001fefa6 = t570;
    *(uint8_t*)0x7fff001fefa5 = t571;
    *(uint8_t*)0x7fff001fefa4 = t572;
    *(uint8_t*)0x7fff001fefa3 = t573;
    *(uint8_t*)0x7fff001fefa2 = t574;
    *(uint8_t*)0x7fff001fefa1 = t575;
    *(uint64_t*)0x7fff001fefa0 = v5569;

    // 0x1822aa719: mov qword ptr [rdx + 0x168], r11
    *(uint8_t*)0x7fff001fefaf = t576;
    *(uint8_t*)0x7fff001fefae = t577;
    *(uint8_t*)0x7fff001fefad = t578;
    *(uint8_t*)0x7fff001fefac = t579;
    *(uint8_t*)0x7fff001fefab = t580;
    *(uint8_t*)0x7fff001fefaa = t581;
    *(uint8_t*)0x7fff001fefa9 = t582;
    *(uint64_t*)0x7fff001fefa8 = v5649;

    // 0x1822aa72e: mov qword ptr [rdx + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t583;
    *(uint8_t*)0x7fff001fefce = t584;
    *(uint8_t*)0x7fff001fefcd = t585;
    *(uint8_t*)0x7fff001fefcc = t586;
    *(uint8_t*)0x7fff001fefcb = t587;
    *(uint8_t*)0x7fff001fefca = t588;
    *(uint8_t*)0x7fff001fefc9 = t589;
    *(uint64_t*)0x7fff001fefc8 = v5682;

    // 0x1822aa759: mov qword ptr [rdx + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5733;

    // 0x1822aa781: mov qword ptr [rdx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5784;

    // 0x18221a1c6: test rax, rax
    *(bytes<0>*)<sym> = v5923;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x1;
    *(uint8_t*)0x7fff001ff01b = 0x7f;
    *(uint8_t*)0x7fff001ff01a = 0xff;
    *(uint8_t*)0x7fff001ff019 = 0xbd;
    *(uint128_t*)0x7fff001ff018 = 0x48000000017fffbd3d;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t590;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v5691;
    *(uint8_t*)0x7fff001ff016 = v5692;
    *(uint8_t*)0x7fff001ff015 = v5693;
    *(uint8_t*)0x7fff001ff014 = v5694;
    *(uint8_t*)0x7fff001ff013 = v5695;
    *(uint8_t*)0x7fff001ff012 = v5696;
    *(uint8_t*)0x7fff001ff011 = v5697;
    *(uint8_t*)0x7fff001ff00f = v2588;
    *(uint8_t*)0x7fff001ff00e = v2589;
    *(uint8_t*)0x7fff001ff00d = v2590;
    *(uint8_t*)0x7fff001ff00c = v2591;
    *(uint8_t*)0x7fff001ff00b = v2592;
    *(uint8_t*)0x7fff001ff00a = v2593;
    *(uint8_t*)0x7fff001ff009 = v2594;
    *(uint128_t*)0x7fff001ff008 = v5979;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t591;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v5658;
    *(uint8_t*)0x7fff001feff6 = v5659;
    *(uint8_t*)0x7fff001feff5 = v5660;
    *(uint8_t*)0x7fff001feff4 = v5661;
    *(uint8_t*)0x7fff001feff3 = v5662;
    *(uint8_t*)0x7fff001feff2 = v5663;
    *(uint8_t*)0x7fff001feff1 = v5664;
    *(uint8_t*)0x7fff001fefef = v5605;
    *(uint8_t*)0x7fff001fefee = v5606;
    *(uint8_t*)0x7fff001fefed = v5607;
    *(uint8_t*)0x7fff001fefec = v5608;
    *(uint8_t*)0x7fff001fefeb = v5609;
    *(uint8_t*)0x7fff001fefea = v5610;
    *(uint8_t*)0x7fff001fefe9 = v5611;
    *(uint128_t*)0x7fff001fefe8 = v6040;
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
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x7fff001ff0000000000000000000;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t592;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2462;
    *(uint8_t*)0x7fff001fefc6 = v2463;
    *(uint8_t*)0x7fff001fefc5 = v2464;
    *(uint8_t*)0x7fff001fefc4 = v2465;
    *(uint8_t*)0x7fff001fefc3 = v2466;
    *(uint8_t*)0x7fff001fefc2 = v2467;
    *(uint8_t*)0x7fff001fefc1 = v2468;
    *(uint8_t*)0x7fff001fefbf = v2443;
    *(uint8_t*)0x7fff001fefbe = v2444;
    *(uint8_t*)0x7fff001fefbd = v2445;
    *(uint8_t*)0x7fff001fefbc = v2446;
    *(uint8_t*)0x7fff001fefbb = v2447;
    *(uint8_t*)0x7fff001fefba = v2448;
    *(uint8_t*)0x7fff001fefb9 = v2449;
    *(uint128_t*)0x7fff001fefb8 = v6131;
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

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t593;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2413;
    *(uint8_t*)0x7fff001fefa6 = v2414;
    *(uint8_t*)0x7fff001fefa5 = v2415;
    *(uint8_t*)0x7fff001fefa4 = v2416;
    *(uint8_t*)0x7fff001fefa3 = v2417;
    *(uint8_t*)0x7fff001fefa2 = v2418;
    *(uint8_t*)0x7fff001fefa1 = v2419;
    *(uint8_t*)0x7fff001fef9f = v2402;
    *(uint8_t*)0x7fff001fef9e = v2403;
    *(uint8_t*)0x7fff001fef9d = v2404;
    *(uint8_t*)0x7fff001fef9c = v2405;
    *(uint8_t*)0x7fff001fef9b = v2406;
    *(uint8_t*)0x7fff001fef9a = v2407;
    *(uint8_t*)0x7fff001fef99 = v2408;
    *(uint128_t*)0x7fff001fef98 = v6192;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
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
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t594;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2334;
    *(uint8_t*)0x7fff001fef66 = v2335;
    *(uint8_t*)0x7fff001fef65 = v2336;
    *(uint8_t*)0x7fff001fef64 = v2337;
    *(uint8_t*)0x7fff001fef63 = v2338;
    *(uint8_t*)0x7fff001fef62 = v2339;
    *(uint8_t*)0x7fff001fef61 = v2340;
    *(uint8_t*)0x7fff001fef5f = v2315;
    *(uint8_t*)0x7fff001fef5e = v2316;
    *(uint8_t*)0x7fff001fef5d = v2317;
    *(uint8_t*)0x7fff001fef5c = v2318;
    *(uint8_t*)0x7fff001fef5b = v2319;
    *(uint8_t*)0x7fff001fef5a = v2320;
    *(uint8_t*)0x7fff001fef59 = v2321;
    *(uint128_t*)0x7fff001fef58 = v6313;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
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
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t595;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v5594;
    *(uint8_t*)0x7fff001feef6 = v5595;
    *(uint8_t*)0x7fff001feef5 = v5596;
    *(uint8_t*)0x7fff001feef4 = v5597;
    *(uint8_t*)0x7fff001feef3 = v5598;
    *(uint8_t*)0x7fff001feef2 = v5599;
    *(uint8_t*)0x7fff001feef1 = v5600;
    *(uint8_t*)0x7fff001feeef = v2179;
    *(uint8_t*)0x7fff001feeee = v2180;
    *(uint8_t*)0x7fff001feeed = v2181;
    *(uint8_t*)0x7fff001feeec = v2182;
    *(uint8_t*)0x7fff001feeeb = v2183;
    *(uint8_t*)0x7fff001feeea = v2184;
    *(uint8_t*)0x7fff001feee9 = v2185;
    *(uint128_t*)0x7fff001feee8 = v6524;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t596;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2187;
    *(uint8_t*)0x7fff001feee6 = v2188;
    *(uint8_t*)0x7fff001feee5 = v2189;
    *(uint8_t*)0x7fff001feee4 = v2190;
    *(uint8_t*)0x7fff001feee3 = v2191;
    *(uint8_t*)0x7fff001feee2 = v2192;
    *(uint8_t*)0x7fff001feee1 = v2193;
    *(uint8_t*)0x7fff001feee0 = v2194;
    *(uint8_t*)0x7fff001feedf = v2168;
    *(uint8_t*)0x7fff001feede = v2169;
    *(uint8_t*)0x7fff001feedd = v2170;
    *(uint8_t*)0x7fff001feedc = v2171;
    *(uint8_t*)0x7fff001feedb = v2172;
    *(uint8_t*)0x7fff001feeda = v2173;
    *(uint8_t*)0x7fff001feed9 = v2174;
    *(uint128_t*)0x7fff001feed8 = v6555;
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

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t597;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v2138;
    *(uint8_t*)0x7fff001feec6 = v2139;
    *(uint8_t*)0x7fff001feec5 = v2140;
    *(uint8_t*)0x7fff001feec4 = v2141;
    *(uint8_t*)0x7fff001feec3 = v2142;
    *(uint8_t*)0x7fff001feec2 = v2143;
    *(uint8_t*)0x7fff001feec1 = v2144;
    *(uint8_t*)0x7fff001feebf = v2127;
    *(uint8_t*)0x7fff001feebe = v2128;
    *(uint8_t*)0x7fff001feebd = v2129;
    *(uint8_t*)0x7fff001feebc = v2130;
    *(uint8_t*)0x7fff001feebb = v2131;
    *(uint8_t*)0x7fff001feeba = v2132;
    *(uint8_t*)0x7fff001feeb9 = v2133;
    *(uint128_t*)0x7fff001feeb8 = v6616;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t598;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2116;
    *(uint8_t*)0x7fff001feeb6 = v2117;
    *(uint8_t*)0x7fff001feeb5 = v2118;
    *(uint8_t*)0x7fff001feeb4 = v2119;
    *(uint8_t*)0x7fff001feeb3 = v2120;
    *(uint8_t*)0x7fff001feeb2 = v2121;
    *(uint8_t*)0x7fff001feeb1 = v2122;
    *(uint8_t*)0x7fff001feeaf = v2097;
    *(uint8_t*)0x7fff001feeae = v2098;
    *(uint8_t*)0x7fff001feead = v2099;
    *(uint8_t*)0x7fff001feeac = v2100;
    *(uint8_t*)0x7fff001feeab = v2101;
    *(uint8_t*)0x7fff001feeaa = v2102;
    *(uint8_t*)0x7fff001feea9 = v2103;
    *(uint128_t*)0x7fff001feea8 = v6647;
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
    *(uint8_t*)0x7fff001fee9d = 0x60;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x4;
    *(uint128_t*)0x7fff001fee98 = 0x600000000400;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t599;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v2075;
    *(uint8_t*)0x7fff001fee96 = v2076;
    *(uint8_t*)0x7fff001fee95 = v2077;
    *(uint8_t*)0x7fff001fee94 = v2078;
    *(uint8_t*)0x7fff001fee93 = v2079;
    *(uint8_t*)0x7fff001fee92 = v2080;
    *(uint8_t*)0x7fff001fee91 = v2081;
    *(uint8_t*)0x7fff001fee8f = v5503;
    *(uint8_t*)0x7fff001fee8e = v5504;
    *(uint8_t*)0x7fff001fee8d = v5505;
    *(uint8_t*)0x7fff001fee8c = v5506;
    *(uint8_t*)0x7fff001fee8b = v5507;
    *(uint8_t*)0x7fff001fee8a = v5508;
    *(uint8_t*)0x7fff001fee89 = v5509;
    *(uint128_t*)0x7fff001fee88 = v6708;

    // 0x1822949c9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee88 = v6763;

    // 0x1822949da: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff020 = v6784;

    // 0x1822a9dc6: push rbp
    *(uint8_t*)0x7fff001fee77 = t600;
    *(uint8_t*)0x7fff001fee76 = t601;
    *(uint8_t*)0x7fff001fee75 = t602;
    *(uint8_t*)0x7fff001fee74 = t603;
    *(uint8_t*)0x7fff001fee73 = t604;
    *(uint8_t*)0x7fff001fee72 = t605;
    *(uint8_t*)0x7fff001fee71 = t606;
    *(uint64_t*)0x7fff001fee70 = v5919;

    // 0x1822a9e15: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2301007a03014766;

    // 0x1822a9e34: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x6353b7f21bb0b53e;

    // 0x1822a9e44: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x6353b7f21bb0b53d;

    // 0x1822a9e50: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6937;

    // 0x1822a9e69: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee50 = v6973;

    // 0x1822a9e87: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee58 = v7003;

    // 0x1822a9eba: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xee;
    *(uint64_t*)0x7fff001fee48 = v6740;

    // 0x1822a9fb0: cmp r12, rcx
    *(bytes<0>*)<sym> = t607;

    // 0x1822a9fbb: and ecx, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x1822a9fee: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001fede7 = 0x3b;
    *(uint8_t*)0x7fff001fede6 = 0x5a;
    *(uint8_t*)0x7fff001fede5 = 0xd0;
    *(uint8_t*)0x7fff001fede4 = 0xab;
    *(uint8_t*)0x7fff001fede3 = 0x81;
    *(uint8_t*)0x7fff001fede2 = 0x5f;
    *(uint8_t*)0x7fff001fede1 = 0x19;
    *(uint64_t*)0x7fff001fede0 = v7429;

    // 0x1822a9fff: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee47 = 0xb8;
    *(uint8_t*)0x7fff001fee46 = 0x9c;
    *(uint8_t*)0x7fff001fee45 = 0x56;
    *(uint8_t*)0x7fff001fee44 = 0x6b;
    *(uint8_t*)0x7fff001fee43 = 0xc3;
    *(uint8_t*)0x7fff001fee42 = 0xf0;
    *(uint8_t*)0x7fff001fee41 = 0x70;
    *(uint64_t*)0x7fff001fee40 = v6847;

    // 0x1822aa013: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedef = 0x33;
    *(uint8_t*)0x7fff001fedee = 0x45;
    *(uint8_t*)0x7fff001feded = 0xeb;
    *(uint8_t*)0x7fff001fedec = 0x57;
    *(uint8_t*)0x7fff001fedeb = 0x5e;
    *(uint8_t*)0x7fff001fedea = 0xf5;
    *(uint8_t*)0x7fff001fede9 = 0x9f;
    *(uint64_t*)0x7fff001fede8 = v7470;

    // 0x1822aa041: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee60 = v7528;

    // 0x1822aa04f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee37 = t609;
    *(uint8_t*)0x7fff001fee36 = t610;
    *(uint8_t*)0x7fff001fee35 = t611;
    *(uint8_t*)0x7fff001fee34 = t612;
    *(uint8_t*)0x7fff001fee33 = t613;
    *(uint8_t*)0x7fff001fee32 = t614;
    *(uint8_t*)0x7fff001fee31 = t615;
    *(uint64_t*)0x7fff001fee30 = v7551;

    // 0x1822aa05f: mov r8d, esi
    *(bytes<0>*)<sym> = t616;

    // 0x1822aa062: and r8d, edx
    *(bytes<0>*)<sym> = t617;

    // 0x1822aa071: mov ecx, r9d
    *(bytes<0>*)<sym> = t618;

    // 0x1822aa074: or ecx, edi
    *(bytes<0>*)<sym> = t619;

    // 0x1822aa076: lea r14d, [rsi - 1]
    *(bytes<0>*)<sym> = t620;

    // 0x1822aa07d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fedcf = t621;
    *(uint8_t*)0x7fff001fedce = t622;
    *(uint8_t*)0x7fff001fedcd = t623;
    *(uint8_t*)0x7fff001fedcc = t624;
    *(uint8_t*)0x7fff001fedcb = t625;
    *(uint8_t*)0x7fff001fedca = t626;
    *(uint8_t*)0x7fff001fedc9 = t627;
    *(uint64_t*)0x7fff001fedc8 = v7570;

    // 0x1822aa084: and r14d, edx
    *(bytes<0>*)<sym> = t628;

    // 0x1822aa08a: cmp r14d, edx
    *(bytes<0>*)<sym> = t629;

    // 0x1822aa093: cmp r8d, r14d
    *(bytes<0>*)<sym> = t630;

    // 0x1822aa09a: add r9d, r10d
    *(bytes<0>*)<sym> = t631;

    // 0x1822aa09d: lea r12d, [r9 + rdi]
    *(bytes<0>*)<sym> = t632;

    // 0x1822aa0a4: and r14d, edx
    *(bytes<0>*)<sym> = t633;

    // 0x1822aa0a7: sub r12d, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x1822aa0aa: sub r12d, esi
    *(bytes<0>*)<sym> = t635;

    // 0x1822aa0ad: and edx, r12d
    *(bytes<0>*)<sym> = t636;

    // 0x1822aa0b4: mov r8d, r11d
    *(bytes<0>*)<sym> = t637;

    // 0x1822aa0b7: and r8d, 0x7fffff
    *(bytes<0>*)<sym> = t638;

    // 0x1822aa0c4: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t639;

    // 0x1822aa0cf: and r12d, r10d
    *(bytes<0>*)<sym> = t640;

    // 0x1822aa0d5: cmp r14d, edi
    *(bytes<0>*)<sym> = t641;

    // 0x1822aa0dc: or r9d, r12d
    *(bytes<0>*)<sym> = t642;

    // 0x1822aa0e1: cmp edx, r14d
    *(bytes<0>*)<sym> = t643;

    // 0x1822aa0e8: add ecx, esi
    *(bytes<0>*)<sym> = t644;

    // 0x1822aa0ea: neg ecx
    *(bytes<0>*)<sym> = t645;

    // 0x1822aa0ee: test ecx, 0x7f0001
    *(bytes<0>*)<sym> = t646;

    // 0x1822aa0f7: and edx, esi
    *(bytes<0>*)<sym> = t647;

    // 0x1822aa0f9: or edx, edi
    *(bytes<0>*)<sym> = t648;

    // 0x1822aa0fb: sub r9d, edx
    *(bytes<0>*)<sym> = t649;

    // 0x1822aa112: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedf7 = t650;
    *(uint8_t*)0x7fff001fedf6 = t651;
    *(uint8_t*)0x7fff001fedf5 = t652;
    *(uint8_t*)0x7fff001fedf4 = t653;
    *(uint8_t*)0x7fff001fedf3 = t654;
    *(uint8_t*)0x7fff001fedf2 = t655;
    *(uint8_t*)0x7fff001fedf1 = t656;
    *(uint64_t*)0x7fff001fedf0 = v7879;

    // 0x1822aa1ce: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8092;

    // 0x1822aa1df: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001fee1f = t657;
    *(uint8_t*)0x7fff001fee1e = t658;
    *(uint8_t*)0x7fff001fee1d = t659;
    *(uint8_t*)0x7fff001fee1c = t660;
    *(uint8_t*)0x7fff001fee1b = t661;
    *(uint8_t*)0x7fff001fee1a = t662;
    *(uint8_t*)0x7fff001fee19 = t663;
    *(uint64_t*)0x7fff001fee18 = v7386;

    // 0x1822aa1f4: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fee27 = t664;
    *(uint8_t*)0x7fff001fee26 = t665;
    *(uint8_t*)0x7fff001fee25 = t666;
    *(uint8_t*)0x7fff001fee24 = t667;
    *(uint8_t*)0x7fff001fee23 = t668;
    *(uint8_t*)0x7fff001fee22 = t669;
    *(uint8_t*)0x7fff001fee21 = t670;
    *(uint64_t*)0x7fff001fee20 = v8139;

    // 0x1822aa20c: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001feddf = t671;
    *(uint8_t*)0x7fff001fedde = t672;
    *(uint8_t*)0x7fff001feddd = t673;
    *(uint8_t*)0x7fff001feddc = t674;
    *(uint8_t*)0x7fff001feddb = t675;
    *(uint8_t*)0x7fff001fedda = t676;
    *(uint8_t*)0x7fff001fedd9 = t677;
    *(uint64_t*)0x7fff001fedd8 = v8014;

    // 0x1822aa242: cmp r9, rcx
    *(bytes<0>*)<sym> = t678;

    // 0x1822aa24d: movzx eax, al
    *(bytes<0>*)<sym> = t679;
    *(bytes<0>*)<sym> = t680;

    // 0x1822aa250: and ecx, eax
    *(bytes<0>*)<sym> = t681;

    // 0x1822aa255: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee07 = t682;
    *(uint8_t*)0x7fff001fee06 = t683;
    *(uint8_t*)0x7fff001fee05 = t684;
    *(uint8_t*)0x7fff001fee04 = t685;
    *(uint8_t*)0x7fff001fee03 = t686;
    *(uint8_t*)0x7fff001fee02 = t687;
    *(uint8_t*)0x7fff001fee01 = t688;
    *(uint64_t*)0x7fff001fee00 = v8260;

    // 0x1822aa360: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v8576;

    // 0x1822aa381: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fee17 = t689;
    *(uint8_t*)0x7fff001fee16 = t690;
    *(uint8_t*)0x7fff001fee15 = t691;
    *(uint8_t*)0x7fff001fee14 = t692;
    *(uint8_t*)0x7fff001fee13 = t693;
    *(uint8_t*)0x7fff001fee12 = t694;
    *(uint8_t*)0x7fff001fee11 = t695;
    *(uint64_t*)0x7fff001fee10 = v6904;

    // 0x1822aa3ac: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee0f = t696;
    *(uint8_t*)0x7fff001fee0e = t697;
    *(uint8_t*)0x7fff001fee0d = t698;
    *(uint8_t*)0x7fff001fee0c = t699;
    *(uint8_t*)0x7fff001fee0b = t700;
    *(uint8_t*)0x7fff001fee0a = t701;
    *(uint8_t*)0x7fff001fee09 = t702;
    *(uint64_t*)0x7fff001fee08 = v8661;

    // 0x1822aa3b7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xbd;
    *(uint64_t*)0x7fff001fedf8 = v8674;

    // 0x1822aa3cd: mov qword ptr [rcx + rsi], r15
    *(uint64_t*)0x7fff001fedb8 = v8691;

    // 0x1822aa3e7: cmp r12, rax
    *(bytes<0>*)<sym> = t703;

    // 0x1822aa3f2: movzx eax, dl
    *(bytes<0>*)<sym> = t704;
    *(bytes<0>*)<sym> = t705;

    // 0x1822aa3f5: and ecx, eax
    *(bytes<0>*)<sym> = t706;

    // 0x1822aa3fa: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee57 = t707;
    *(uint8_t*)0x7fff001fee56 = t708;
    *(uint8_t*)0x7fff001fee55 = t709;
    *(uint8_t*)0x7fff001fee54 = t710;
    *(uint8_t*)0x7fff001fee53 = t711;
    *(uint8_t*)0x7fff001fee52 = t712;
    *(uint8_t*)0x7fff001fee51 = t713;
    *(uint64_t*)0x7fff001fee50 = v8748;

    // 0x1822aa430: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fee2f = t714;
    *(uint8_t*)0x7fff001fee2e = t715;
    *(uint8_t*)0x7fff001fee2d = t716;
    *(uint8_t*)0x7fff001fee2c = t717;
    *(uint8_t*)0x7fff001fee2b = t718;
    *(uint8_t*)0x7fff001fee2a = t719;
    *(uint8_t*)0x7fff001fee29 = t720;
    *(uint64_t*)0x7fff001fee28 = v8593;

    // 0x1822aa456: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfb622367e10c501a;

    // 0x1822aa475: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fedb8 = v8885;

    // 0x1822aa47d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee6f = t721;
    *(uint8_t*)0x7fff001fee6e = t722;
    *(uint8_t*)0x7fff001fee6d = t723;
    *(uint8_t*)0x7fff001fee6c = t724;
    *(uint8_t*)0x7fff001fee6b = t725;
    *(uint8_t*)0x7fff001fee6a = t726;
    *(uint8_t*)0x7fff001fee69 = t727;
    *(uint64_t*)0x7fff001fee68 = v8898;

    // 0x1822aa541: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9125;

    // 0x1822aa586: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001fedbf = t728;
    *(uint8_t*)0x7fff001fedbe = t729;
    *(uint8_t*)0x7fff001fedbd = t730;
    *(uint8_t*)0x7fff001fedbc = t731;
    *(uint8_t*)0x7fff001fedbb = t732;
    *(uint8_t*)0x7fff001fedba = t733;
    *(uint8_t*)0x7fff001fedb9 = t734;
    *(uint64_t*)0x7fff001fedb8 = v9195;

    // 0x1822aa5a4: cmp r11, rax
    *(bytes<0>*)<sym> = t735;

    // 0x1822aa627: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee67 = t736;
    *(uint8_t*)0x7fff001fee66 = t737;
    *(uint8_t*)0x7fff001fee65 = t738;
    *(uint8_t*)0x7fff001fee64 = t739;
    *(uint8_t*)0x7fff001fee63 = t740;
    *(uint8_t*)0x7fff001fee62 = t741;
    *(uint8_t*)0x7fff001fee61 = t742;
    *(uint64_t*)0x7fff001fee60 = v9417;

    // 0x1822aa6aa: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee8f = t743;
    *(uint8_t*)0x7fff001fee8e = t744;
    *(uint8_t*)0x7fff001fee8d = t745;
    *(uint8_t*)0x7fff001fee8c = t746;
    *(uint8_t*)0x7fff001fee8b = t747;
    *(uint8_t*)0x7fff001fee8a = t748;
    *(uint8_t*)0x7fff001fee89 = t749;
    *(uint64_t*)0x7fff001fee88 = v9425;

    // 0x1822aa6e6: mov qword ptr [rdx + 0x68], rax
    *(uint8_t*)0x7fff001feef7 = t750;
    *(uint8_t*)0x7fff001feef6 = t751;
    *(uint8_t*)0x7fff001feef5 = t752;
    *(uint8_t*)0x7fff001feef4 = t753;
    *(uint8_t*)0x7fff001feef3 = t754;
    *(uint8_t*)0x7fff001feef2 = t755;
    *(uint8_t*)0x7fff001feef1 = t756;
    *(uint64_t*)0x7fff001feef0 = v9645;

    // 0x1822aa6ea: mov qword ptr [rdx + 0x160], r11
    *(uint8_t*)0x7fff001fefef = t757;
    *(uint8_t*)0x7fff001fefee = t758;
    *(uint8_t*)0x7fff001fefed = t759;
    *(uint8_t*)0x7fff001fefec = t760;
    *(uint8_t*)0x7fff001fefeb = t761;
    *(uint8_t*)0x7fff001fefea = t762;
    *(uint8_t*)0x7fff001fefe9 = t763;
    *(uint64_t*)0x7fff001fefe8 = v9629;

    // 0x1822aa719: mov qword ptr [rdx + 0x168], r11
    *(uint8_t*)0x7fff001feff7 = t764;
    *(uint8_t*)0x7fff001feff6 = t765;
    *(uint8_t*)0x7fff001feff5 = t766;
    *(uint8_t*)0x7fff001feff4 = t767;
    *(uint8_t*)0x7fff001feff3 = t768;
    *(uint8_t*)0x7fff001feff2 = t769;
    *(uint8_t*)0x7fff001feff1 = t770;
    *(uint64_t*)0x7fff001feff0 = v9709;

    // 0x1822aa72e: mov qword ptr [rdx + 0x188], rax
    *(uint8_t*)0x7fff001ff017 = t771;
    *(uint8_t*)0x7fff001ff016 = t772;
    *(uint8_t*)0x7fff001ff015 = t773;
    *(uint8_t*)0x7fff001ff014 = t774;
    *(uint8_t*)0x7fff001ff013 = t775;
    *(uint8_t*)0x7fff001ff012 = t776;
    *(uint8_t*)0x7fff001ff011 = t777;
    *(uint64_t*)0x7fff001ff010 = v9742;

    // 0x1822aa759: mov qword ptr [rdx + 0x198], rsi
    *(uint8_t*)0x7fff001ff027 = 0x80;
    *(uint8_t*)0x7fff001ff026 = 0x93;
    *(uint8_t*)0x7fff001ff025 = 0xb7;
    *(uint8_t*)0x7fff001ff024 = 0x14;
    *(uint8_t*)0x7fff001ff023 = 0x76;
    *(uint8_t*)0x7fff001ff022 = 0x7e;
    *(uint8_t*)0x7fff001ff021 = 0x5a;
    *(uint64_t*)0x7fff001ff020 = v9793;

    // 0x1822aa781: mov qword ptr [rdx + 0x1a0], rax
    *(uint8_t*)0x7fff001ff02f = t778;
    *(uint8_t*)0x7fff001ff02e = t779;
    *(uint8_t*)0x7fff001ff02d = t780;
    *(uint8_t*)0x7fff001ff02c = t781;
    *(uint8_t*)0x7fff001ff02b = t782;
    *(uint8_t*)0x7fff001ff02a = t783;
    *(uint8_t*)0x7fff001ff029 = t784;
    *(uint64_t*)0x7fff001ff028 = v9844;

    // 0x18221a8e3: call 0x18221a20d
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x82;
    *(uint8_t*)0x7fff001fee82 = 0x21;
    *(uint8_t*)0x7fff001fee81 = 0xa8;
    *(uint64_t*)0x7fff001fee80 = 0x18221a8e8;
```
