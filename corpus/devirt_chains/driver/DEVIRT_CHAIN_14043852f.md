# Devirtualized pseudocode — chain driver_14043852f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043852f` |
| seed | `0xb12d41c68faa4354` |
| insns_emulated | `3882` |
| expected_insns | `1205` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x900d979bcce0fcdb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1141 |
| raw mem_writes | 6646 |
| stmts after lifting | 2703 |
| constant-only writes before fold | 1237 |
| constant-only writes after fold  | 1237 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 673 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x900d979bcce0e8ab
   rcx = 0x56aa4cd9e637bc28
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x900d979bcce0fcdd
```

## CSE common sub-expressions

```
    t1 = (v3213 - v2867)
    t2 = (v3225 + v3215)
    t3 = (v3240 + v3232)
    t4 = (v3448 + v3250)
    t5 = (v3441 - v3450)
    t6 = (v3489 + v3215)
    t7 = (v3496 - v3250)
    t8 = (v3532 + v3524)
    t9 = zext<?>(v3552)
   t10 = zext<?>(v3560)
   t11 = zext<?>(v3615)
   t12 = zext<?>(v3618)
   t13 = zext<?>(v3626)
   t14 = (v3674 >> 0x19)
   t15 = zext<?>(v3683)
   t16 = zext<?>(v3686)
   t17 = zext<?>(v3694)
   t18 = zext<?>(v3697)
   t19 = concat(0x0, (((~(v3731) & ~(v3735)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3749)
   t21 = zext<?>(v3765)
   t22 = zext<?>(v3774)
   t23 = (v3766 << 0x19)
   t24 = (v3803 >> 0x32)
   t25 = zext<?>(v3814)
   t26 = concat(0x0, (((~(v3886) & ~(v3890)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3894)
   t28 = zext<?>(v3903)
   t29 = concat(0x0, ((v3924 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3928)
   t31 = zext<?>(v3936)
   t32 = zext<?>(v3944)
   t33 = zext<?>(v3953)
   t34 = zext<?>(v3970)
   t35 = (v3789 & v3979)
   t36 = (v3971 << 0x32)
   t37 = (v3981 | v3988)
   t38 = (v4004 ^ v4002)
   t39 = (v4006 * v4002)
   t40 = (v4017 >> 0x3c)
   t41 = (v4026 >> 0x20)
   t42 = (v4028 >> (zext<64>(extract<7:0>(v4019)) & 0x3f))
   t43 = (v4035 ^ v4013)
   t44 = (v4042 * v4002)
   t45 = (v4055 ^ v4053)
   t46 = (v4057 * v4053)
   t47 = (v4068 >> 0x3c)
   t48 = (v4077 >> 0x20)
   t49 = (v4079 >> (zext<64>(extract<7:0>(v4070)) & 0x3f))
   t50 = (v4086 ^ v4064)
   t51 = (v4093 * v4053)
   t52 = (v4049 ^ v4100)
   t53 = (v4111 ^ v4104)
   t54 = (v4122 ^ v4120)
   t55 = (v4124 * v4120)
   t56 = (v4135 >> 0x3c)
   t57 = (v4144 >> 0x20)
   t58 = (v4146 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t59 = (v4153 ^ v4131)
   t60 = (v4160 * v4120)
   t61 = (v4167 ^ v4100)
   t62 = (v4178 ^ v4171)
   t63 = (v4180 | v4113)
   t64 = concat(0x0, ((v4199 == 1) ? 0x1 : 0x0))
   t65 = (v4205 ^ v4203)
   t66 = (v4207 * v4203)
   t67 = (v4218 >> 0x3c)
   t68 = (v4227 >> 0x20)
   t69 = (v4229 >> (zext<64>(extract<7:0>(v4220)) & 0x3f))
   t70 = (v4236 ^ v4214)
   t71 = (v4243 * v4203)
   t72 = (v4250 ^ v4100)
   t73 = concat(0x0, ((v4269 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4275)
   t75 = (v4285 * v4276)
   t76 = (v4316 - v4287)
   t77 = (v4336 + v4287)
   t78 = (v4344 + v4332)
   t79 = (v4421 * v4291)
   t80 = (v4453 + v4461)
   t81 = (v5054 ^ v5050)
   t82 = (v5056 * v5050)
   t83 = (v5067 >> 0x3c)
   t84 = (v5076 >> 0x20)
   t85 = (v5078 >> (zext<64>(extract<7:0>(v5069)) & 0x3f))
   t86 = (v5085 ^ v5063)
   t87 = (v5112 * v5050)
   t88 = (v5125 ^ v5123)
   t89 = (v5129 * v5123)
   t90 = (v5140 >> 0x3c)
   t91 = (v5149 >> 0x20)
   t92 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
   t93 = (v5158 ^ v5136)
   t94 = (v5165 * v5123)
   t95 = (v5119 ^ v5172)
   t96 = (v5183 ^ v5176)
   t97 = (v5052 ^ v5192)
   t98 = (v5194 * v5192)
   t99 = (v5205 >> 0x3c)
  t100 = (v5214 >> 0x20)
  t101 = (v5216 >> (zext<64>(extract<7:0>(v5207)) & 0x3f))
  t102 = (v5223 ^ v5201)
  t103 = (v5230 * v5192)
  t104 = (v5237 ^ v5172)
  t105 = (v5250 ^ v5248)
  t106 = (v5254 * v5248)
  t107 = (v5265 >> 0x3c)
  t108 = (v5274 >> 0x20)
  t109 = (v5276 >> (zext<64>(extract<7:0>(v5267)) & 0x3f))
  t110 = (v5290 ^ v5241)
  t111 = (v5292 | v5185)
  t112 = (v5283 ^ v5261)
  t113 = (v5306 * v5248)
  t114 = (v5313 ^ v5172)
  t115 = (v5324 ^ v5317)
  t116 = (v5326 | v5299)
  t117 = concat(0x0, ((v5385 == 1) ? 0x1 : 0x0))
  t118 = (v5393 ^ v5391)
  t119 = (v5395 * v5391)
  t120 = (v5406 >> 0x3c)
  t121 = (v5415 >> 0x20)
  t122 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
  t123 = zext<?>(v5431)
  t124 = (v5424 ^ v5402)
  t125 = (v5450 * v5391)
  t126 = (v5457 ^ v5172)
  t127 = (v5487 - v5479)
  t128 = (v5497 + v5489)
  t129 = (v5499 * v5432)
  t130 = (v5507 + v5479)
  t131 = (v5523 ^ v5521)
  t132 = (v5525 * v5521)
  t133 = (v5536 >> 0x3c)
  t134 = (v5545 >> 0x20)
  t135 = (v5547 >> (zext<64>(extract<7:0>(v5538)) & 0x3f))
  t136 = (v5554 ^ v5532)
  t137 = (v5561 * v5521)
  t138 = (v5568 ^ v4100)
  t139 = (v5621 - v5519)
  t140 = (v5678 - v5670)
  t141 = (v5688 + v5680)
  t142 = -(v5670)
  t143 = (v5749 + v5730)
  t144 = (v5800 >> 0x34)
  t145 = (v5822 * v3080)
  t146 = (v5844 >> 0x34)
  t147 = (v5864 >> 0x1a)
  t148 = zext<?>(v5875)
  t149 = zext<?>(v5878)
  t150 = zext<?>(v5893)
  t151 = zext<?>(v5896)
  t152 = zext<?>(v5911)
  t153 = zext<?>(v5916)
  t154 = concat(0x0, ((v5937 == 0) ? 0x1 : 0x0))
  t155 = zext<?>(v5941)
  t156 = zext<?>(v5959)
  t157 = concat(0x0, ((v5987 == 0) ? 0x1 : 0x0))
  t158 = concat(0x0, ((v5987 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v5993)
  t160 = zext<?>(v6001)
  t161 = zext<?>(v6027)
  t162 = zext<?>(v6038)
  t163 = zext<?>(v6056)
  t164 = zext<?>(v6067)
  t165 = concat(0x0, (((~(v6084) & ~(v6088)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6107)
  t167 = zext<?>(v6116)
  t168 = concat(0x0, (((~(v6133) & ~(v6137)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v6141)
  t170 = zext<?>(v6144)
  t171 = concat(0x0, ((v6165 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v6169)
  t173 = zext<?>(v6177)
  t174 = (v6187 >> 0x1a)
  t175 = zext<?>(v6196)
  t176 = zext<?>(v6199)
  t177 = concat(0x0, ((v6220 == 0) ? 0x1 : 0x0))
  t178 = zext<?>(v6224)
  t179 = zext<?>(v6233)
  t180 = concat(0x0, (((~(v6250) & ~(v6254)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v6258)
  t182 = zext<?>(v6261)
  t183 = zext<?>(v6270)
  t184 = zext<?>(v6279)
  t185 = zext<?>(v6290)
  t186 = zext<?>(v6299)
  t187 = zext<?>(v6310)
  t188 = concat(0x0, (((~(v6327) & ~(v6331)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v6335)
  t190 = zext<?>(v6338)
  t191 = concat(0x0, ((v6359 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v6363)
  t193 = zext<?>(v6371)
  t194 = concat(0x0, ((v6398 == 0) ? 0x1 : 0x0))
  t195 = concat(0x0, ((v6398 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v6404)
  t197 = zext<?>(v6412)
  t198 = zext<?>(v6422)
  t199 = zext<?>(v6431)
  t200 = zext<?>(v6440)
  t201 = zext<?>(v6449)
  t202 = zext<?>(v6458)
  t203 = zext<?>(v6467)
  t204 = zext<?>(v6478)
  t205 = zext<?>(v6486)
  t206 = zext<?>(v6507)
  t207 = zext<?>(v6516)
  t208 = concat(0x0, (((~(v6544) & ~(v6548)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v6552)
  t210 = zext<?>(v6563)
  t211 = zext<?>(v6583)
  t212 = concat(0x0, (((~(v6600) & ~(v6604)) == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, ((v6620 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6624)
  t215 = zext<?>(v6632)
  t216 = zext<?>(v6640)
  t217 = (v6300 << 0x1a)
  t218 = (v6234 | v6649)
  t219 = (v6468 << 0x34)
  t220 = (v6656 & v6670)
  t221 = (v6672 | v6663)
  t222 = zext<?>(v6688)
  t223 = zext<?>(v6696)
  t224 = concat(extract<63:8>(v6697), extract<7:0>(v6696))
  t225 = concat(0x0, extract<7:0>(v6486))
  t226 = (v6722 ^ v6720)
  t227 = (v6724 * v6720)
  t228 = (v6735 >> 0x3c)
  t229 = (v6744 >> 0x20)
  t230 = (v6746 >> (zext<64>(extract<7:0>(v6737)) & 0x3f))
  t231 = concat(0x0, (extract<7:0>(v6486) & extract<7:0>(v6696)))
  t232 = concat(0x0, ((extract<7:0>(v6486) & extract<7:0>(v6696)) ^ extract<7:0>(v6486)))
  t233 = (v6753 ^ v6731)
  t234 = (v6774 * v6720)
  t235 = (v6787 ^ v6785)
  t236 = (v6789 * v6785)
  t237 = (v6800 >> 0x3c)
  t238 = (v6809 >> 0x20)
  t239 = (v6811 >> (zext<64>(extract<7:0>(v6802)) & 0x3f))
  t240 = (v6818 ^ v6796)
  t241 = (v6825 * v6785)
  t242 = (v6781 ^ v6832)
  t243 = (v6845 ^ v6843)
  t244 = (v6847 * v6843)
  t245 = (v6858 >> 0x3c)
  t246 = (v6867 >> 0x20)
  t247 = (v6869 >> (zext<64>(extract<7:0>(v6860)) & 0x3f))
  t248 = (v6883 ^ v6836)
  t249 = (v6876 ^ v6854)
  t250 = (v6892 * v6843)
  t251 = (v6899 ^ v6832)
  t252 = (v6679 ^ v6910)
  t253 = (v6912 * v6910)
  t254 = (v6923 >> 0x3c)
  t255 = (v6932 >> 0x20)
  t256 = (v6934 >> (zext<64>(extract<7:0>(v6925)) & 0x3f))
  t257 = (v6948 ^ v6903)
  t258 = (v6950 | v6885)
  t259 = (v6941 ^ v6919)
  t260 = (v6964 * v6910)
  t261 = (v6971 ^ v6832)
  t262 = (v6982 ^ v6975)
  t263 = (v6984 | v6957)
  t264 = concat(0x0, ~(((extract<7:0>(v6486) & extract<7:0>(v6696)) ^ extract<7:0>(v6486))))
  t265 = concat(extract<63:8>(v6957), ((v6996 == 0) ? 0x1 : 0x0))
  t266 = concat(extract<63:8>(v6957), (((v6996 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6486) & extract<7:0>(v6696)) ^ extract<7:0>(v6486)))))
  t267 = concat(0x0, (((v6996 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6486) & extract<7:0>(v6696)) ^ extract<7:0>(v6486)))))
  t268 = concat(0x0, ((((v6996 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6486) & extract<7:0>(v6696)) ^ extract<7:0>(v6486)))) & extract<7:0>(v6696)))
  t269 = concat(0x0, (((((v6996 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6486) & extract<7:0>(v6696)) ^ extract<7:0>(v6486)))) & extract<7:0>(v6696)) ^ (((v6996 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6486) & extract<7:0>(v6696)) ^ extract<7:0>(v6486))))))
  t270 = zext<?>(v7031)
  t271 = (v7055 + v7047)
  t272 = (v7065 + v2792)
  t273 = (v7101 + v7099)
  t274 = -(v7168)
  t275 = (v7184 - v7168)
  t276 = (v7168 + v7180)
  t277 = (v7186 - v7180)
  t278 = (v7210 - v7194)
  t279 = (v7220 * v7212)
  t280 = (v7194 + v7222)
  t281 = (v7202 - v7222)
  t282 = (v7212 - v7222)
  t283 = (v7824 - v7753)
  t284 = (v7834 * v7817)
  t285 = (v7753 + v7836)
  t286 = (v7840 - v7836)
  t287 = (v7826 - v7836)
  t288 = (v7917 - v3106)
  t289 = (v7919 + v7927)
  t290 = (v7929 - v7771)
  t291 = (v7957 * v7931)
  t292 = (v7979 * v7927)
  t293 = (v7981 + v7919)
  t294 = (v7817 * v8021)
  t295 = (v7786 + v8029)
  t296 = (v8019 - v8033)
  t297 = (v8060 + v8052)
  t298 = (v8021 - v8085)
  t299 = (v8112 << 0x1a)
  t300 = (v8121 | v8114)
  t301 = (v8123 & v8130)
  t302 = (v6641 << 0x34)
  t303 = (v8132 | v8139)
  t304 = (v8153 * v8146)
  t305 = (v8155 + v8052)
  t306 = (v8167 * v8146)
  t307 = (v8173 * v8146)
  t308 = (v8181 - v8179)
  t309 = (v8191 + v8183)
  t310 = (v8193 * v7953)
  t311 = (v8201 + v8179)
  t312 = -(v8213)
  t313 = (v8223 - v2792)
  t314 = (v8233 + v8225)
  t315 = (v8268 + v8260)
  t316 = (v8303 + v8295)
  t317 = (v8365 * v7953)
  t318 = (v8355 - v8373)
  t319 = (v8396 + v8388)
  t320 = (v8429 + v8421)
  t321 = (v8451 + v8443)
  t322 = (v8473 + v8465)
  t323 = (v7985 - v8483)
  t324 = (v8485 - v7964)
  t325 = (v8169 - v8571)
  t326 = (v8175 - v8571)
  t327 = (v8677 * v8679)
  t328 = (v8708 + v3106)
  t329 = (v8710 + v8483)
  t330 = (v8726 + v8718)
  t331 = (v8755 - v8679)
  t332 = (v8765 + v8679)
  t333 = (v8814 + v8806)
  t334 = (v8845 * v8843)
  t335 = (v8718 - v8907)
  t336 = (v8921 - v8907)
  t337 = (v8923 - v8917)
  t338 = (v8939 * v5432)
  t339 = (v8917 + v8941)
  t340 = (v8907 + v8945)
  t341 = -(v8945)
  t342 = (v8931 - v8941)
  t343 = (v8205 + v9020)
  t344 = (v9046 + v9038)
  t345 = (v9090 + v5572)
  t346 = (v9131 + v8373)
  t347 = (v9171 + v7128)
  t348 = (v9187 + v9179)
  t349 = (v9365 * v9363)
  t350 = (v9371 >> 0x20)
  t351 = (v9380 >> 0x3c)
  t352 = (v9373 >> (zext<64>(extract<7:0>(v9382)) & 0x3f))
  t353 = (v9389 ^ v9367)
  t354 = (v9396 * v9363)
  t355 = (v9403 ^ v9359)
  t356 = (v9427 * v9407)
  t357 = (v9433 ^ v9359)
  t358 = (v9435 ^ v9429)
  t359 = (v9407 * v9361)
  t360 = (v9453 - v9449)
  t361 = extract<63:56>(v2048)
  t362 = extract<55:48>(v2048)
  t363 = extract<47:40>(v2048)
  t364 = extract<39:32>(v2048)
  t365 = extract<31:24>(v2048)
  t366 = extract<23:16>(v2048)
  t367 = extract<15:8>(v2048)
  t368 = extract<63:56>(v2050)
  t369 = extract<55:48>(v2050)
  t370 = extract<47:40>(v2050)
  t371 = extract<39:32>(v2050)
  t372 = extract<31:24>(v2050)
  t373 = extract<23:16>(v2050)
  t374 = extract<15:8>(v2050)
  t375 = extract<63:56>(v2054)
  t376 = extract<55:48>(v2054)
  t377 = extract<47:40>(v2054)
  t378 = extract<39:32>(v2054)
  t379 = extract<31:24>(v2054)
  t380 = extract<23:16>(v2054)
  t381 = extract<15:8>(v2054)
  t382 = extract<63:56>(v2058)
  t383 = extract<55:48>(v2058)
  t384 = extract<47:40>(v2058)
  t385 = extract<39:32>(v2058)
  t386 = extract<31:24>(v2058)
  t387 = extract<23:16>(v2058)
  t388 = extract<15:8>(v2058)
  t389 = extract<63:56>(v2056)
  t390 = extract<55:48>(v2056)
  t391 = extract<47:40>(v2056)
  t392 = extract<39:32>(v2056)
  t393 = extract<31:24>(v2056)
  t394 = extract<23:16>(v2056)
  t395 = extract<15:8>(v2056)
  t396 = extract<63:56>(v2051)
  t397 = extract<55:48>(v2051)
  t398 = extract<47:40>(v2051)
  t399 = extract<39:32>(v2051)
  t400 = extract<31:24>(v2051)
  t401 = extract<23:16>(v2051)
  t402 = extract<15:8>(v2051)
  t403 = extract<63:56>(v2053)
  t404 = extract<55:48>(v2053)
  t405 = extract<47:40>(v2053)
  t406 = extract<39:32>(v2053)
  t407 = extract<31:24>(v2053)
  t408 = extract<23:16>(v2053)
  t409 = extract<15:8>(v2053)
  t410 = extract<63:56>(v2055)
  t411 = extract<55:48>(v2055)
  t412 = extract<47:40>(v2055)
  t413 = extract<39:32>(v2055)
  t414 = extract<31:24>(v2055)
  t415 = extract<23:16>(v2055)
  t416 = extract<15:8>(v2055)
  t417 = extract<63:56>(v2057)
  t418 = extract<55:48>(v2057)
  t419 = extract<47:40>(v2057)
  t420 = extract<39:32>(v2057)
  t421 = extract<31:24>(v2057)
  t422 = extract<23:16>(v2057)
  t423 = extract<15:8>(v2057)
  t424 = extract<63:56>(v2403)
  t425 = extract<55:48>(v2403)
  t426 = extract<47:40>(v2403)
  t427 = extract<39:32>(v2403)
  t428 = extract<31:24>(v2403)
  t429 = extract<23:16>(v2403)
  t430 = extract<15:8>(v2403)
  t431 = extract<63:56>(v2059)
  t432 = extract<55:48>(v2059)
  t433 = extract<47:40>(v2059)
  t434 = extract<39:32>(v2059)
  t435 = extract<31:24>(v2059)
  t436 = extract<23:16>(v2059)
  t437 = extract<15:8>(v2059)
  t438 = extract<63:56>(v2049)
  t439 = extract<55:48>(v2049)
  t440 = extract<47:40>(v2049)
  t441 = extract<39:32>(v2049)
  t442 = extract<31:24>(v2049)
  t443 = extract<23:16>(v2049)
  t444 = extract<15:8>(v2049)
  t445 = extract<63:56>(v2805)
  t446 = extract<55:48>(v2805)
  t447 = extract<47:40>(v2805)
  t448 = extract<39:32>(v2805)
  t449 = extract<31:24>(v2805)
  t450 = extract<23:16>(v2805)
  t451 = extract<15:8>(v2805)
  t452 = extract<63:56>(v2818)
  t453 = extract<55:48>(v2818)
  t454 = extract<47:40>(v2818)
  t455 = extract<39:32>(v2818)
  t456 = extract<31:24>(v2818)
  t457 = extract<23:16>(v2818)
  t458 = extract<15:8>(v2818)
  t459 = extract<63:56>(v3015)
  t460 = extract<55:48>(v3015)
  t461 = extract<47:40>(v3015)
  t462 = extract<39:32>(v3015)
  t463 = extract<31:24>(v3015)
  t464 = extract<23:16>(v3015)
  t465 = extract<15:8>(v3015)
  t466 = extract<63:56>(v3028)
  t467 = extract<55:48>(v3028)
  t468 = extract<47:40>(v3028)
  t469 = extract<39:32>(v3028)
  t470 = extract<31:24>(v3028)
  t471 = extract<23:16>(v3028)
  t472 = extract<15:8>(v3028)
  t473 = extract<63:56>(v3054)
  t474 = extract<55:48>(v3054)
  t475 = extract<47:40>(v3054)
  t476 = extract<39:32>(v3054)
  t477 = extract<31:24>(v3054)
  t478 = extract<23:16>(v3054)
  t479 = extract<15:8>(v3054)
  t480 = extract<63:56>(v3080)
  t481 = extract<55:48>(v3080)
  t482 = extract<47:40>(v3080)
  t483 = extract<39:32>(v3080)
  t484 = extract<31:24>(v3080)
  t485 = extract<23:16>(v3080)
  t486 = extract<15:8>(v3080)
  t487 = extract<63:56>(v3093)
  t488 = extract<55:48>(v3093)
  t489 = extract<47:40>(v3093)
  t490 = extract<39:32>(v3093)
  t491 = extract<31:24>(v3093)
  t492 = extract<23:16>(v3093)
  t493 = extract<15:8>(v3093)
  t494 = extract<63:56>(v3106)
  t495 = extract<55:48>(v3106)
  t496 = extract<47:40>(v3106)
  t497 = extract<39:32>(v3106)
  t498 = extract<31:24>(v3106)
  t499 = extract<23:16>(v3106)
  t500 = extract<15:8>(v3106)
  t501 = extract<63:56>(v3119)
  t502 = extract<55:48>(v3119)
  t503 = extract<47:40>(v3119)
  t504 = extract<39:32>(v3119)
  t505 = extract<31:24>(v3119)
  t506 = extract<23:16>(v3119)
  t507 = extract<15:8>(v3119)
  t508 = extract<63:56>(v3132)
  t509 = extract<55:48>(v3132)
  t510 = extract<47:40>(v3132)
  t511 = extract<39:32>(v3132)
  t512 = extract<31:24>(v3132)
  t513 = extract<23:16>(v3132)
  t514 = extract<15:8>(v3132)
  t515 = extract<31:0>(v3550)
  t516 = (v3615 & 0x1ffffff)
  t517 = (v3560 & 0x1ffffff)
  t518 = extract<31:0>(v3676)
  t519 = (v3683 & 0x1ffffff)
  t520 = -(v3626)
  t521 = (v3694 & 0x1ffffff)
  t522 = -(extract<31:0>(v3737))
  t523 = (0x1ffffff & v3765)
  t524 = extract<31:0>(v3805)
  t525 = (v3774 - v3749)
  t526 = (v3697 + extract<31:0>(v3737))
  t527 = -(v3894)
  t528 = (v3903 & 0x1ffffff)
  t529 = (extract<31:0>(v3926) & extract<31:0>(v3737))
  t530 = (v3928 | extract<31:0>(v3892))
  t531 = (v3936 + v3814)
  t532 = (v3953 - v3944)
  t533 = (v4254 - v4261)
  t534 = (extract<31:0>(v4273) & extract<31:0>(v4201))
  t535 = extract<63:56>(v4276)
  t536 = extract<55:48>(v4276)
  t537 = extract<47:40>(v4276)
  t538 = extract<39:32>(v4276)
  t539 = extract<31:24>(v4275)
  t540 = extract<23:16>(v4275)
  t541 = extract<15:8>(v4275)
  t542 = extract<63:56>(v3995)
  t543 = extract<55:48>(v3995)
  t544 = extract<47:40>(v3995)
  t545 = extract<39:32>(v3995)
  t546 = extract<31:24>(v3995)
  t547 = extract<23:16>(v3995)
  t548 = extract<15:8>(v3995)
  t549 = (extract<31:0>(v5389) & 0x1)
  t550 = extract<63:56>(v5432)
  t551 = extract<55:48>(v5432)
  t552 = extract<47:40>(v5432)
  t553 = extract<39:32>(v5432)
  t554 = extract<31:24>(v5431)
  t555 = extract<23:16>(v5431)
  t556 = extract<15:8>(v5431)
  t557 = extract<63:56>(v5461)
  t558 = extract<55:48>(v5461)
  t559 = extract<47:40>(v5461)
  t560 = extract<39:32>(v5461)
  t561 = extract<31:24>(v5461)
  t562 = extract<23:16>(v5461)
  t563 = extract<15:8>(v5461)
  t564 = extract<63:56>(v5572)
  t565 = extract<55:48>(v5572)
  t566 = extract<47:40>(v5572)
  t567 = extract<39:32>(v5572)
  t568 = extract<31:24>(v5572)
  t569 = extract<23:16>(v5572)
  t570 = extract<15:8>(v5572)
  t571 = extract<63:56>(v5519)
  t572 = extract<55:48>(v5519)
  t573 = extract<47:40>(v5519)
  t574 = extract<39:32>(v5519)
  t575 = extract<31:24>(v5519)
  t576 = extract<23:16>(v5519)
  t577 = extract<15:8>(v5519)
  t578 = extract<63:56>(v5730)
  t579 = extract<55:48>(v5730)
  t580 = extract<47:40>(v5730)
  t581 = extract<39:32>(v5730)
  t582 = extract<31:24>(v5730)
  t583 = extract<23:16>(v5730)
  t584 = extract<15:8>(v5730)
  t585 = extract<63:56>(v5802)
  t586 = extract<55:48>(v5802)
  t587 = extract<47:40>(v5802)
  t588 = extract<39:32>(v5802)
  t589 = extract<31:24>(v5802)
  t590 = extract<23:16>(v5802)
  t591 = extract<15:8>(v5802)
  t592 = extract<63:56>(v5829)
  t593 = extract<55:48>(v5829)
  t594 = extract<47:40>(v5829)
  t595 = extract<39:32>(v5829)
  t596 = extract<31:24>(v5829)
  t597 = extract<23:16>(v5829)
  t598 = extract<15:8>(v5829)
  t599 = extract<63:56>(v5846)
  t600 = extract<55:48>(v5846)
  t601 = extract<47:40>(v5846)
  t602 = extract<39:32>(v5846)
  t603 = extract<31:24>(v5846)
  t604 = extract<23:16>(v5846)
  t605 = extract<15:8>(v5846)
  t606 = extract<31:0>(v5866)
  t607 = (v5875 & 0x3ffffff)
  t608 = extract<31:24>(v5878)
  t609 = extract<23:16>(v5878)
  t610 = extract<15:8>(v5878)
  t611 = extract<7:0>(v5878)
  t612 = extract<31:0>(v5798)
  t613 = (v5893 & 0x3ffffff)
  t614 = extract<31:24>(v5896)
  t615 = extract<23:16>(v5896)
  t616 = extract<15:8>(v5896)
  t617 = extract<7:0>(v5896)
  t618 = -(v5911)
  t619 = (v5916 & 0x3ffffff)
  t620 = extract<31:0>((v5866 + v5939))
  t621 = extract<63:56>(v5866)
  t622 = extract<55:48>(v5866)
  t623 = extract<47:40>(v5866)
  t624 = extract<39:32>(v5866)
  t625 = extract<31:24>(v5866)
  t626 = extract<23:16>(v5866)
  t627 = extract<15:8>(v5866)
  t628 = -(v5941)
  t629 = (v5959 & 0x3ffffff)
  t630 = (extract<31:0>(v5991) & extract<31:0>(v5939))
  t631 = (v5993 | extract<31:0>(v5989))
  t632 = -(extract<31:0>(v5944))
  t633 = (v6027 - extract<31:0>(v5939))
  t634 = -(extract<31:0>(v5914))
  t635 = (v6056 & 0x3ffffff)
  t636 = -(v6067)
  t637 = (v6038 + extract<31:0>(v6090))
  t638 = (v6107 & 0x3ffffff)
  t639 = -(v6116)
  t640 = extract<31:0>(v6090)
  t641 = (v6141 - v5941)
  t642 = (v6144 & 0x3ffffff)
  t643 = (extract<31:0>(v6167) & extract<31:0>(v6090))
  t644 = (v6169 | extract<31:0>(v6139))
  t645 = extract<31:0>(v6185)
  t646 = -(v6196)
  t647 = (v6199 & 0x3ffffff)
  t648 = (v6056 - extract<31:0>(v6185))
  t649 = (v6224 & 0x3ffffff)
  t650 = (v6067 - v6233)
  t651 = extract<31:0>((v6189 + v6222))
  t652 = (extract<31:0>(v5939) + v6258)
  t653 = (v6027 - v6261)
  t654 = (v6270 + extract<31:0>(v6090))
  t655 = -(v6258)
  t656 = (v6279 + extract<31:0>(v6256))
  t657 = (v6299 & 0x3ffffff)
  t658 = (v6116 - v6310)
  t659 = extract<31:0>(v6256)
  t660 = (v6335 - v6258)
  t661 = (v6338 & 0x3ffffff)
  t662 = (extract<31:0>(v6361) & extract<31:0>(v6256))
  t663 = (v6363 | extract<31:0>(v6333))
  t664 = (v6290 & 0x3ffffff)
  t665 = (extract<31:0>(v6402) & extract<31:0>(v6222))
  t666 = (v6404 | extract<31:0>(v6400))
  t667 = (extract<31:0>(v6420) + extract<31:0>(v5802))
  t668 = (v6001 + v6422)
  t669 = (v6431 + v6412)
  t670 = -(v6440)
  t671 = (v6449 + v6177)
  t672 = (v6458 + v6371)
  t673 = (v6467 >> 0xb)
  t674 = (v6478 & 0x1)
  t675 = (extract<31:0>(v6505) + extract<31:0>(v6503))
  t676 = (v6507 & 0x3ffffff)
  t677 = extract<63:56>(v6517)
  t678 = extract<55:48>(v6517)
  t679 = extract<47:40>(v6517)
  t680 = extract<39:32>(v6517)
  t681 = extract<31:24>(v6516)
  t682 = extract<23:16>(v6516)
  t683 = extract<15:8>(v6516)
  t684 = (v5896 - v6516)
  t685 = (extract<31:0>(v6189) + extract<31:0>(v6550))
  t686 = (extract<31:0>(v6561) + v6552)
  t687 = extract<63:56>(v6564)
  t688 = extract<55:48>(v6564)
  t689 = extract<47:40>(v6564)
  t690 = extract<39:32>(v6564)
  t691 = extract<31:24>(v6563)
  t692 = extract<23:16>(v6563)
  t693 = extract<15:8>(v6563)
  t694 = (0x3ffffff & v6563)
  t695 = (v5878 - v6583)
  t696 = (v6552 & 0x3ffffff)
  t697 = (extract<31:0>(v6622) & extract<31:0>(v6550))
  t698 = (v6624 | extract<31:0>(v6606))
  t699 = (v6632 + v6422)
  t700 = (v6640 >> 0xb)
  t701 = (v6688 & 0x1)
  t702 = (((((v6996 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6486) & extract<7:0>(v6696)) ^ extract<7:0>(v6486)))) & extract<7:0>(v6696)) ^ (((v6996 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6486) & extract<7:0>(v6696)) ^ extract<7:0>(v6486)))))
  t703 = zext<?>(v7030)
  t704 = extract<63:56>(v7128)
  t705 = extract<55:48>(v7128)
  t706 = extract<47:40>(v7128)
  t707 = extract<39:32>(v7128)
  t708 = extract<31:24>(v7128)
  t709 = extract<23:16>(v7128)
  t710 = extract<15:8>(v7128)
  t711 = extract<63:56>(v7312)
  t712 = extract<55:48>(v7312)
  t713 = extract<47:40>(v7312)
  t714 = extract<39:32>(v7312)
  t715 = extract<31:24>(v7312)
  t716 = extract<23:16>(v7312)
  t717 = extract<15:8>(v7312)
  t718 = extract<63:56>(v7663)
  t719 = extract<55:48>(v7663)
  t720 = extract<47:40>(v7663)
  t721 = extract<39:32>(v7663)
  t722 = extract<31:24>(v7663)
  t723 = extract<23:16>(v7663)
  t724 = extract<15:8>(v7663)
  t725 = extract<63:56>(v7676)
  t726 = extract<55:48>(v7676)
  t727 = extract<47:40>(v7676)
  t728 = extract<39:32>(v7676)
  t729 = extract<31:24>(v7676)
  t730 = extract<23:16>(v7676)
  t731 = extract<15:8>(v7676)
  t732 = extract<63:56>(v7898)
  t733 = extract<55:48>(v7898)
  t734 = extract<47:40>(v7898)
  t735 = extract<39:32>(v7898)
  t736 = extract<31:24>(v7898)
  t737 = extract<23:16>(v7898)
  t738 = extract<15:8>(v7898)
  t739 = extract<63:56>(v7964)
  t740 = extract<55:48>(v7964)
  t741 = extract<47:40>(v7964)
  t742 = extract<39:32>(v7964)
  t743 = extract<31:24>(v7964)
  t744 = extract<23:16>(v7964)
  t745 = extract<15:8>(v7964)
  t746 = extract<63:56>(v8033)
  t747 = extract<55:48>(v8033)
  t748 = extract<47:40>(v8033)
  t749 = extract<39:32>(v8033)
  t750 = extract<31:24>(v8033)
  t751 = extract<23:16>(v8033)
  t752 = extract<15:8>(v8033)
  t753 = extract<63:56>(v8093)
  t754 = extract<55:48>(v8093)
  t755 = extract<47:40>(v8093)
  t756 = extract<39:32>(v8093)
  t757 = extract<31:24>(v8093)
  t758 = extract<23:16>(v8093)
  t759 = extract<15:8>(v8093)
  t760 = extract<63:56>(v8305)
  t761 = extract<55:48>(v8305)
  t762 = extract<47:40>(v8305)
  t763 = extract<39:32>(v8305)
  t764 = extract<31:24>(v8305)
  t765 = extract<23:16>(v8305)
  t766 = extract<15:8>(v8305)
  t767 = extract<63:56>(v8373)
  t768 = extract<55:48>(v8373)
  t769 = extract<47:40>(v8373)
  t770 = extract<39:32>(v8373)
  t771 = extract<31:24>(v8373)
  t772 = extract<23:16>(v8373)
  t773 = extract<15:8>(v8373)
  t774 = extract<63:56>(v8689)
  t775 = extract<55:48>(v8689)
  t776 = extract<47:40>(v8689)
  t777 = extract<39:32>(v8689)
  t778 = extract<31:24>(v8689)
  t779 = extract<23:16>(v8689)
  t780 = extract<15:8>(v8689)
  t781 = extract<63:56>(v8736)
  t782 = extract<55:48>(v8736)
  t783 = extract<47:40>(v8736)
  t784 = extract<39:32>(v8736)
  t785 = extract<31:24>(v8736)
  t786 = extract<23:16>(v8736)
  t787 = extract<15:8>(v8736)
  t788 = extract<63:56>(v8769)
  t789 = extract<55:48>(v8769)
  t790 = extract<47:40>(v8769)
  t791 = extract<39:32>(v8769)
  t792 = extract<31:24>(v8769)
  t793 = extract<23:16>(v8769)
  t794 = extract<15:8>(v8769)
  t795 = extract<63:56>(v8824)
  t796 = extract<55:48>(v8824)
  t797 = extract<47:40>(v8824)
  t798 = extract<39:32>(v8824)
  t799 = extract<31:24>(v8824)
  t800 = extract<23:16>(v8824)
  t801 = extract<15:8>(v8824)
  t802 = extract<63:56>(v8855)
  t803 = extract<55:48>(v8855)
  t804 = extract<47:40>(v8855)
  t805 = extract<39:32>(v8855)
  t806 = extract<31:24>(v8855)
  t807 = extract<23:16>(v8855)
  t808 = extract<15:8>(v8855)
  t809 = extract<63:56>(v8886)
  t810 = extract<55:48>(v8886)
  t811 = extract<47:40>(v8886)
  t812 = extract<39:32>(v8886)
  t813 = extract<31:24>(v8886)
  t814 = extract<23:16>(v8886)
  t815 = extract<15:8>(v8886)
  t816 = extract<63:56>(v9001)
  t817 = extract<55:48>(v9001)
  t818 = extract<47:40>(v9001)
  t819 = extract<39:32>(v9001)
  t820 = extract<31:24>(v9001)
  t821 = extract<23:16>(v9001)
  t822 = extract<15:8>(v9001)
  t823 = extract<63:56>(v9056)
  t824 = extract<55:48>(v9056)
  t825 = extract<47:40>(v9056)
  t826 = extract<39:32>(v9056)
  t827 = extract<31:24>(v9056)
  t828 = extract<23:16>(v9056)
  t829 = extract<15:8>(v9056)
  t830 = extract<63:56>(v9098)
  t831 = extract<55:48>(v9098)
  t832 = extract<47:40>(v9098)
  t833 = extract<39:32>(v9098)
  t834 = extract<31:24>(v9098)
  t835 = extract<23:16>(v9098)
  t836 = extract<15:8>(v9098)
  t837 = extract<63:56>(v9235)
  t838 = extract<55:48>(v9235)
  t839 = extract<47:40>(v9235)
  t840 = extract<39:32>(v9235)
  t841 = extract<31:24>(v9235)
  t842 = extract<23:16>(v9235)
  t843 = extract<15:8>(v9235)
  t844 = extract<63:56>(v9243)
  t845 = extract<55:48>(v9243)
  t846 = extract<47:40>(v9243)
  t847 = extract<39:32>(v9243)
  t848 = extract<31:24>(v9243)
  t849 = extract<23:16>(v9243)
  t850 = extract<15:8>(v9243)
  t851 = extract<63:56>(v9275)
  t852 = extract<55:48>(v9275)
  t853 = extract<47:40>(v9275)
  t854 = extract<39:32>(v9275)
  t855 = extract<31:24>(v9275)
  t856 = extract<23:16>(v9275)
  t857 = extract<15:8>(v9275)
  t858 = extract<63:56>(v9273)
  t859 = extract<55:48>(v9273)
  t860 = extract<47:40>(v9273)
  t861 = extract<39:32>(v9273)
  t862 = extract<31:24>(v9273)
  t863 = extract<23:16>(v9273)
  t864 = extract<15:8>(v9273)
  t865 = extract<63:56>(v9229)
  t866 = extract<55:48>(v9229)
  t867 = extract<47:40>(v9229)
  t868 = extract<39:32>(v9229)
  t869 = extract<31:24>(v9229)
  t870 = extract<23:16>(v9229)
  t871 = extract<15:8>(v9229)
  t872 = extract<7:0>(v9455)
  t873 = (0x2 * extract<7:0>(v9455))
  t874 = (0x3 * extract<7:0>(v9455))
  t875 = (0x4 * extract<7:0>(v9455))
  t876 = (0x5 * extract<7:0>(v9455))
  t877 = (0x6 * extract<7:0>(v9455))
  t878 = (0x7 * extract<7:0>(v9455))
  t879 = (0x8 * extract<7:0>(v9455))
  t880 = (0x9 * extract<7:0>(v9455))
  t881 = (0xa * extract<7:0>(v9455))
  t882 = (0xb * extract<7:0>(v9455))
  t883 = (0xc * extract<7:0>(v9455))
  t884 = (0xd * extract<7:0>(v9455))
  t885 = (0xe * extract<7:0>(v9455))
  t886 = (0xf * extract<7:0>(v9455))
  t887 = (0x10 * extract<7:0>(v9455))
  t888 = (0x11 * extract<7:0>(v9455))
  t889 = (0x12 * extract<7:0>(v9455))
  t890 = (0x13 * extract<7:0>(v9455))
  t891 = (0x14 * extract<7:0>(v9455))
  t892 = (0x15 * extract<7:0>(v9455))
  t893 = (0x16 * extract<7:0>(v9455))
  t894 = (0x17 * extract<7:0>(v9455))
  t895 = (0x18 * extract<7:0>(v9455))
  t896 = (0x19 * extract<7:0>(v9455))
  t897 = (0x1a * extract<7:0>(v9455))
  t898 = (0x1b * extract<7:0>(v9455))
  t899 = (0x1c * extract<7:0>(v9455))
  t900 = (0x1d * extract<7:0>(v9455))
  t901 = (0x1e * extract<7:0>(v9455))
  t902 = (0x1f * extract<7:0>(v9455))
  t903 = (0x20 * extract<7:0>(v9455))
  t904 = (0x21 * extract<7:0>(v9455))
  t905 = (0x22 * extract<7:0>(v9455))
  t906 = (0x23 * extract<7:0>(v9455))
  t907 = (0x24 * extract<7:0>(v9455))
  t908 = (0x25 * extract<7:0>(v9455))
  t909 = (0x26 * extract<7:0>(v9455))
  t910 = (0x27 * extract<7:0>(v9455))
  t911 = (0x28 * extract<7:0>(v9455))
  t912 = (0x29 * extract<7:0>(v9455))
  t913 = (0x2a * extract<7:0>(v9455))
  t914 = (0x2b * extract<7:0>(v9455))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140109c27: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b9ac59: mov rbp, rsp
    rbp = v2770;

    // 0x142b9ac63: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142b9ac6e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142b9ac77: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142b9ac83: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142b9ac92: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142b9acb1: mov rdx, rax
    rdx = v2863;

    // 0x142b9acb4: mov r10, rax
    r10 = v2863;

    // 0x142b9acda: mov rdi, rsi
    rdi = v2904;

    // 0x142b9acf0: mov r13, rsi
    r13 = v2925;

    // 0x142b9ad11: or rsi, rdi
    rsi = v2957;

    // 0x142b9ad18: mov r15, rdi
    r15 = v2906;

    // 0x142b9ad1f: imul rax, rsi
    rax = v2879;

    // 0x142b9ad2b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142b9ad37: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142b9ad46: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142b9ad52: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142b9ad61: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142b9ad6d: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142b9ad7c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142b9ad88: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142b9ad97: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142b9ada3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142b9adcb: mov rsi, r9
    rsi = v2844;

    // 0x142b9adea: mov r9, rcx
    r9 = v3198;

    // 0x142b9adf1: mov rax, rdx
    rax = v3106;

    // 0x142b9adf4: sub rax, r10
    rax = t1;

    // 0x142b9ae04: add rcx, rax
    rcx = t2;

    // 0x142b9ae11: add r10, rcx
    r10 = t3;

    // 0x142b9ae14: imul r10, r9
    r10 = v3242;

    // 0x142b9ae1e: mov rcx, r8
    rcx = v3013;

    // 0x142b9ae2d: mov r14, r8
    r14 = v3013;

    // 0x142b9ae5e: mov r8, r14
    r8 = v3276;

    // 0x142b9ae95: add rcx, r10
    rcx = t4;

    // 0x142b9ae98: sub r11, rcx
    r11 = t5;

    // 0x142b9ae9b: add r11, rdx
    r11 = v3458;

    // 0x142b9aea8: mov rbx, rsi
    rbx = v3158;

    // 0x142b9aeb2: add rdx, rax
    rdx = t6;

    // 0x142b9aeb5: sub rdx, r10
    rdx = t7;

    // 0x142b9aebc: add rcx, r11
    rcx = v3450;

    // 0x142b9aebf: sub rdx, r11
    rdx = v3504;

    // 0x142b9aecc: add rax, rdx
    rax = t8;

    // 0x142b9aed9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3093;

    // 0x142b9aedd: or ecx, esi
    rcx = t9;

    // 0x142b9aedf: lea r8d, [rax + rsi]
    r8 = t10;

    // 0x142b9aee3: mov rdx, rax
    rdx = v3546;

    // 0x142b9aee6: mov eax, r8d
    rax = t10;

    // 0x142b9af15: mov ecx, esi
    rcx = t11;

    // 0x142b9af17: and ecx, r9d
    rcx = t12;

    // 0x142b9af1a: and eax, r9d
    rax = t13;

    // 0x142b9af27: mov r12, rdx
    r12 = v3563;

    // 0x142b9af2a: mov r15, rdx
    r15 = v3563;

    // 0x142b9af35: mov r10, rsi
    r10 = v3550;

    // 0x142b9af38: shr r10, 0x19
    r10 = t14;

    // 0x142b9af3c: mov edi, r10d
    rdi = t15;

    // 0x142b9af3f: and edi, r9d
    rdi = t16;

    // 0x142b9af42: lea edx, [r12 + r10]
    rdx = t17;

    // 0x142b9af46: or r10d, r12d
    r10 = t18;

    // 0x142b9af58: seta r14b
    r14 = t19;

    // 0x142b9af5c: add edx, r13d
    rdx = t17;

    // 0x142b9af5f: mov ecx, edx
    rcx = t17;

    // 0x142b9af61: and ecx, r9d
    rcx = t20;

    // 0x142b9af67: sub edx, r14d
    rdx = t21;

    // 0x142b9af6a: and r9d, edx
    r9 = t22;

    // 0x142b9af6d: shl rdx, 0x19
    rdx = t23;

    // 0x142b9af71: or r8, rdx
    r8 = v3782;

    // 0x142b9af78: mov rdx, rsi
    rdx = v3550;

    // 0x142b9af7b: shr rdx, 0x32
    rdx = t24;

    // 0x142b9af82: or esi, edx
    rsi = t25;

    // 0x142b9afa5: seta al
    rax = t26;

    // 0x142b9afa8: add r10d, r14d
    r10 = t27;

    // 0x142b9afab: neg r10d
    r10 = t28;

    // 0x142b9afb7: sete cl
    rcx = t29;

    // 0x142b9afba: and ecx, r14d
    rcx = t30;

    // 0x142b9afbd: or ecx, eax
    rcx = t31;

    // 0x142b9afbf: add ecx, esi
    rcx = t32;

    // 0x142b9afc1: add r15d, edx
    r15 = t33;

    // 0x142b9afc4: add r15d, edi
    r15 = t33;

    // 0x142b9afc7: sub r15d, ecx
    r15 = t34;

    // 0x142b9afd4: and r8, rcx
    r8 = t35;

    // 0x142b9afd7: shl r15, 0x32
    r15 = t36;

    // 0x142b9afdb: or r8, r15
    r8 = t37;

    // 0x142b9afe8: mov rsi, r8
    rsi = v3995;

    // 0x142b9afeb: xor rsi, rdx
    rsi = t38;

    // 0x142b9afee: imul rsi, rdx
    rsi = t39;

    // 0x142b9aff2: mov rcx, rsi
    rcx = v4013;

    // 0x142b9aff5: shr rcx, 0x3c
    rcx = t40;

    // 0x142b9aff9: mov rax, rsi
    rax = v4013;

    // 0x142b9affc: shr rax, 0x20
    rax = t41;

    // 0x142b9b000: shr rax, cl
    rax = t42;

    // 0x142b9b003: xor rax, rsi
    rax = t43;

    // 0x142b9b006: imul rax, rdx
    rax = t44;

    // 0x142b9b014: mov rsi, r8
    rsi = v3995;

    // 0x142b9b017: xor rsi, rdx
    rsi = t45;

    // 0x142b9b01a: imul rsi, rdx
    rsi = t46;

    // 0x142b9b01e: mov rcx, rsi
    rcx = v4064;

    // 0x142b9b021: shr rcx, 0x3c
    rcx = t47;

    // 0x142b9b025: mov r14, rsi
    r14 = v4064;

    // 0x142b9b028: shr r14, 0x20
    r14 = t48;

    // 0x142b9b02c: shr r14, cl
    r14 = t49;

    // 0x142b9b02f: xor r14, rsi
    r14 = t50;

    // 0x142b9b032: imul r14, rdx
    r14 = t51;

    // 0x142b9b036: xor rax, r14
    rax = t52;

    // 0x142b9b043: xor rdx, rax
    rdx = t53;

    // 0x142b9b050: mov rsi, r8
    rsi = v3995;

    // 0x142b9b053: xor rsi, rax
    rsi = t54;

    // 0x142b9b056: imul rsi, rax
    rsi = t55;

    // 0x142b9b05a: mov rcx, rsi
    rcx = v4131;

    // 0x142b9b05d: shr rcx, 0x3c
    rcx = t56;

    // 0x142b9b061: mov rdi, rsi
    rdi = v4131;

    // 0x142b9b064: shr rdi, 0x20
    rdi = t57;

    // 0x142b9b068: shr rdi, cl
    rdi = t58;

    // 0x142b9b06b: xor rdi, rsi
    rdi = t59;

    // 0x142b9b06e: imul rdi, rax
    rdi = t60;

    // 0x142b9b072: xor rdi, r14
    rdi = t61;

    // 0x142b9b07f: xor rcx, rdi
    rcx = t62;

    // 0x142b9b084: or rcx, rdx
    rcx = t63;

    // 0x142b9b087: sete al
    rax = t64;

    // 0x142b9b094: mov rsi, r8
    rsi = v3995;

    // 0x142b9b097: xor rsi, rdx
    rsi = t65;

    // 0x142b9b09a: imul rsi, rdx
    rsi = t66;

    // 0x142b9b09e: mov rcx, rsi
    rcx = v4214;

    // 0x142b9b0a1: shr rcx, 0x3c
    rcx = t67;

    // 0x142b9b0a5: mov rdi, rsi
    rdi = v4214;

    // 0x142b9b0a8: shr rdi, 0x20
    rdi = t68;

    // 0x142b9b0ac: shr rdi, cl
    rdi = t69;

    // 0x142b9b0af: xor rdi, rsi
    rdi = t70;

    // 0x142b9b0b2: imul rdi, rdx
    rdi = t71;

    // 0x142b9b0b6: xor rdi, r14
    rdi = t72;

    // 0x142b9b0cb: sete cl
    rcx = t73;

    // 0x142b9b0ce: and ecx, eax
    rcx = t74;

    // 0x142b9b0d0: mov r15, qword ptr [rbp - 0x70]
    r15 = v3586;

    // 0x142b9b0d8: imul rax, rcx
    rax = t75;

    // 0x142b9b0dc: mov rdi, rcx
    rdi = v4276;

    // 0x142b9b0ea: mov r10, qword ptr [rbp - 0x40]
    r10 = v3041;

    // 0x142b9b0f4: sub rbx, rax
    rbx = t76;

    // 0x142b9b0f7: imul rbx, qword ptr [rbp - 0x58]
    rbx = v4324;

    // 0x142b9b0ff: add r11, rax
    r11 = t77;

    // 0x142b9b102: add r11, rbx
    r11 = t78;

    // 0x142b9b105: mov r13, r11
    r13 = v4352;

    // 0x142b9b112: mov rsi, qword ptr [rbp - 8]
    rsi = v3158;

    // 0x142b9b143: mov r11, r15
    r11 = v4283;

    // 0x142b9b156: mov r15, qword ptr [rbp - 0x10]
    r15 = v3198;

    // 0x142b9b15a: imul r12, r15
    r12 = v4392;

    // 0x142b9b171: imul rdx, rdi
    rdx = t79;

    // 0x142b9b175: add rax, rdx
    rax = t80;

    // 0x142b9b178: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2925;

    // 0x142b9b183: sub r9, rax
    r9 = v4479;

    // 0x142b9b196: add r12, rax
    r12 = v4505;

    // 0x142b9b19e: add r12, rcx
    r12 = v4513;

    // 0x142b9b1cb: imul rdx, r15
    rdx = v4561;

    // 0x142b9b20a: add rcx, rsi
    rcx = v4626;

    // 0x142b9b21e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3067;

    // 0x142b9b222: mov rdx, rsi
    rdx = v4659;

    // 0x142b9b225: xor rdx, rax
    rdx = v4657;

    // 0x142b9b22c: mov rcx, rdx
    rcx = v4670;

    // 0x142b9b233: mov rdi, rdx
    rdi = v4670;

    // 0x142b9b240: mov r10, rdi
    r10 = v4699;

    // 0x142b9b24d: mov rdi, rsi
    rdi = v4659;

    // 0x142b9b250: mov r9, rsi
    r9 = v4659;

    // 0x142b9b253: xor rdi, rdx
    rdi = v4708;

    // 0x142b9b25a: mov rcx, rdi
    rcx = v4721;

    // 0x142b9b261: mov rsi, rdi
    rsi = v4721;

    // 0x142b9b280: mov rdx, r9
    rdx = v4712;

    // 0x142b9b283: xor rdx, rax
    rdx = v4765;

    // 0x142b9b28a: mov rcx, rdx
    rcx = v4776;

    // 0x142b9b291: mov rdi, rdx
    rdi = v4776;

    // 0x142b9b2bc: mov rdi, r9
    rdi = v4712;

    // 0x142b9b2bf: mov r11, r9
    r11 = v4712;

    // 0x142b9b2c2: xor rdi, rdx
    rdi = v4832;

    // 0x142b9b2c9: mov rcx, rdi
    rcx = v4845;

    // 0x142b9b2d0: mov r9, rdi
    r9 = v4845;

    // 0x142b9b31b: mov r9, r11
    r9 = v4836;

    // 0x142b9b31e: xor r9, rax
    r9 = v4945;

    // 0x142b9b325: mov rcx, r9
    rcx = v4956;

    // 0x142b9b32c: mov r10, r9
    r10 = v4956;

    // 0x142b9b340: mov rbx, r8
    rbx = v3995;

    // 0x142b9b367: mov r10, rcx
    r10 = v5046;

    // 0x142b9b374: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3015;

    // 0x142b9b37b: mov rsi, r9
    rsi = v5052;

    // 0x142b9b37e: xor rsi, rax
    rsi = t81;

    // 0x142b9b381: imul rsi, rax
    rsi = t82;

    // 0x142b9b385: mov rcx, rsi
    rcx = v5063;

    // 0x142b9b388: shr rcx, 0x3c
    rcx = t83;

    // 0x142b9b38c: mov r8, rsi
    r8 = v5063;

    // 0x142b9b38f: shr r8, 0x20
    r8 = t84;

    // 0x142b9b393: shr r8, cl
    r8 = t85;

    // 0x142b9b399: mov r11, r10
    r11 = v5092;

    // 0x142b9b3a0: xor r8, rsi
    r8 = t86;

    // 0x142b9b3a3: imul r8, rax
    r8 = t87;

    // 0x142b9b3b1: mov rdi, r9
    rdi = v5052;

    // 0x142b9b3b4: mov r10, r9
    r10 = v5052;

    // 0x142b9b3b7: xor rdi, rsi
    rdi = t88;

    // 0x142b9b3ba: imul rdi, rsi
    rdi = t89;

    // 0x142b9b3be: mov rcx, rdi
    rcx = v5136;

    // 0x142b9b3c1: shr rcx, 0x3c
    rcx = t90;

    // 0x142b9b3c5: mov rax, rdi
    rax = v5136;

    // 0x142b9b3c8: shr rax, 0x20
    rax = t91;

    // 0x142b9b3cc: shr rax, cl
    rax = t92;

    // 0x142b9b3cf: xor rax, rdi
    rax = t93;

    // 0x142b9b3d2: imul rax, rsi
    rax = t94;

    // 0x142b9b3d6: xor r8, rax
    r8 = t95;

    // 0x142b9b3e3: xor rsi, r8
    rsi = t96;

    // 0x142b9b3f0: xor r9, r8
    r9 = t97;

    // 0x142b9b3f3: imul r9, r8
    r9 = t98;

    // 0x142b9b3f7: mov rcx, r9
    rcx = v5201;

    // 0x142b9b3fa: shr rcx, 0x3c
    rcx = t99;

    // 0x142b9b3fe: mov rdi, r9
    rdi = v5201;

    // 0x142b9b401: shr rdi, 0x20
    rdi = t100;

    // 0x142b9b405: shr rdi, cl
    rdi = t101;

    // 0x142b9b408: xor rdi, r9
    rdi = t102;

    // 0x142b9b40b: imul rdi, r8
    rdi = t103;

    // 0x142b9b40f: xor rdi, rax
    rdi = t104;

    // 0x142b9b41c: mov r9, r10
    r9 = v5127;

    // 0x142b9b41f: mov r13, r10
    r13 = v5127;

    // 0x142b9b422: xor r9, r8
    r9 = t105;

    // 0x142b9b425: imul r9, r8
    r9 = t106;

    // 0x142b9b429: mov rcx, r9
    rcx = v5261;

    // 0x142b9b42c: shr rcx, 0x3c
    rcx = t107;

    // 0x142b9b430: mov r10, r9
    r10 = v5261;

    // 0x142b9b433: shr r10, 0x20
    r10 = t108;

    // 0x142b9b437: shr r10, cl
    r10 = t109;

    // 0x142b9b444: xor rcx, rdi
    rcx = t110;

    // 0x142b9b447: or rcx, rsi
    rcx = t111;

    // 0x142b9b44a: xor r10, r9
    r10 = t112;

    // 0x142b9b44d: imul r10, r8
    r10 = t113;

    // 0x142b9b451: xor r10, rax
    r10 = t114;

    // 0x142b9b45e: xor rdi, r10
    rdi = t115;

    // 0x142b9b465: mov r11, qword ptr [rbp - 8]
    r11 = v3158;

    // 0x142b9b47d: sub rsi, rdx
    rsi = v5359;

    // 0x142b9b480: imul rsi, r8
    rsi = v5361;

    // 0x142b9b487: or rdi, rcx
    rdi = t116;

    // 0x142b9b48a: sete r8b
    r8 = t117;

    // 0x142b9b48e: mov r9, r8
    r9 = v5387;

    // 0x142b9b49b: mov r8, r13
    r8 = v5252;

    // 0x142b9b49e: xor r8, rdi
    r8 = t118;

    // 0x142b9b4a1: imul r8, rdi
    r8 = t119;

    // 0x142b9b4a5: mov rcx, r8
    rcx = v5402;

    // 0x142b9b4a8: shr rcx, 0x3c
    rcx = t120;

    // 0x142b9b4ac: mov r10, r8
    r10 = v5402;

    // 0x142b9b4af: shr r10, 0x20
    r10 = t121;

    // 0x142b9b4b3: shr r10, cl
    r10 = t122;

    // 0x142b9b4b6: and r9d, r15d
    r9 = t123;

    // 0x142b9b4bd: xor r10, r8
    r10 = t124;

    // 0x142b9b4c0: imul r10, rdi
    r10 = t125;

    // 0x142b9b4c4: xor r10, rax
    r10 = t126;

    // 0x142b9b4ce: add rsi, rdx
    rsi = v5369;

    // 0x142b9b4d1: mov rax, r10
    rax = v5461;

    // 0x142b9b4d4: sub rax, rsi
    rax = t127;

    // 0x142b9b4e1: add rcx, rax
    rcx = t128;

    // 0x142b9b4e4: imul rcx, r9
    rcx = t129;

    // 0x142b9b4e8: add rcx, rsi
    rcx = t130;

    // 0x142b9b4eb: mov rdi, rcx
    rdi = v5511;

    // 0x142b9b4f8: mov rdx, rbx
    rdx = v4987;

    // 0x142b9b4fb: xor rdx, rax
    rdx = t131;

    // 0x142b9b4fe: imul rdx, rax
    rdx = t132;

    // 0x142b9b502: mov rcx, rdx
    rcx = v5532;

    // 0x142b9b505: shr rcx, 0x3c
    rcx = t133;

    // 0x142b9b509: mov rsi, rdx
    rsi = v5532;

    // 0x142b9b50c: shr rsi, 0x20
    rsi = t134;

    // 0x142b9b510: shr rsi, cl
    rsi = t135;

    // 0x142b9b513: xor rsi, rdx
    rsi = t136;

    // 0x142b9b516: imul rsi, rax
    rsi = t137;

    // 0x142b9b51a: xor rsi, r14
    rsi = t138;

    // 0x142b9b524: mov r15, qword ptr [rbp - 0x48]
    r15 = v4276;

    // 0x142b9b528: mov rax, qword ptr [rbp - 0x30]
    rax = v2925;

    // 0x142b9b533: mov rcx, r11
    rcx = v5337;

    // 0x142b9b549: sub rdx, rdi
    rdx = t139;

    // 0x142b9b55e: add rdi, rdx
    rdi = v5519;

    // 0x142b9b561: mov rax, rsi
    rax = v5572;

    // 0x142b9b564: sub rax, rdi
    rax = t140;

    // 0x142b9b571: add rdx, rax
    rdx = t141;

    // 0x142b9b574: neg rdi
    rdi = t142;

    // 0x142b9b582: mov rax, qword ptr [rbp - 0x38]
    rax = v2906;

    // 0x142b9b588: sub rdi, rdx
    rdi = v5698;

    // 0x142b9b59c: add rcx, rdi
    rcx = t143;

    // 0x142b9b5b4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3563;

    // 0x142b9b5b8: mov r14, rsi
    r14 = v5787;

    // 0x142b9b5bf: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3093;

    // 0x142b9b5c3: mov rax, rcx
    rax = v5798;

    // 0x142b9b5c6: shr rax, 0x34
    rax = t144;

    // 0x142b9b5de: imul rax, qword ptr [rbp - 0xe0]
    rax = t145;

    // 0x142b9b5ea: mov rdx, rax
    rdx = v5829;

    // 0x142b9b5ed: shr rdx, 0x34
    rdx = t146;

    // 0x142b9b5f8: mov rdx, rcx
    rdx = v5798;

    // 0x142b9b5fb: shr rdx, 0x1a
    rdx = t147;

    // 0x142b9b605: mov eax, edx
    rax = t148;

    // 0x142b9b607: and eax, r11d
    rax = t149;

    // 0x142b9b610: mov eax, ecx
    rax = t150;

    // 0x142b9b612: and eax, r11d
    rax = t151;

    // 0x142b9b61b: mov eax, ecx
    rax = t152;

    // 0x142b9b61d: mov rdi, rcx
    rdi = v5798;

    // 0x142b9b620: neg eax
    rax = t153;

    // 0x142b9b62a: setne r15b
    r15 = t154;

    // 0x142b9b62e: lea eax, [rdx + r15]
    rax = t155;

    // 0x142b9b632: mov r8, rdx
    r8 = v5866;

    // 0x142b9b639: mov ecx, eax
    rcx = t155;

    // 0x142b9b63b: neg ecx
    rcx = t156;

    // 0x142b9b648: setne dl
    rdx = t157;

    // 0x142b9b64b: sete r9b
    r9 = t158;

    // 0x142b9b64f: and r9d, r15d
    r9 = t159;

    // 0x142b9b652: or r9d, edx
    r9 = t160;

    // 0x142b9b655: mov r13, rsi
    r13 = v5787;

    // 0x142b9b661: sub esi, r8d
    rsi = t161;

    // 0x142b9b664: mov ecx, esi
    rcx = t161;

    // 0x142b9b666: sub ecx, r15d
    rcx = t162;

    // 0x142b9b66f: sub r13d, edi
    r13 = t163;

    // 0x142b9b672: mov r8d, r13d
    r8 = t163;

    // 0x142b9b675: and r8d, r11d
    r8 = t164;

    // 0x142b9b67d: seta dl
    rdx = t165;

    // 0x142b9b68a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4638;

    // 0x142b9b695: add ecx, edx
    rcx = t166;

    // 0x142b9b697: and ecx, r11d
    rcx = t167;

    // 0x142b9b69f: seta r10b
    r10 = t168;

    // 0x142b9b6a3: mov r12d, edx
    r12 = t169;

    // 0x142b9b6a6: sub r12d, eax
    r12 = t170;

    // 0x142b9b6b2: sete bl
    rbx = t171;

    // 0x142b9b6b5: and ebx, edx
    rbx = t172;

    // 0x142b9b6b7: or ebx, r10d
    rbx = t173;

    // 0x142b9b6ba: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5829;

    // 0x142b9b6be: mov r12, rdi
    r12 = v6185;

    // 0x142b9b6c1: shr r12, 0x1a
    r12 = t174;

    // 0x142b9b6c5: mov eax, edi
    rax = t175;

    // 0x142b9b6c7: neg eax
    rax = t176;

    // 0x142b9b6d1: setne r10b
    r10 = t177;

    // 0x142b9b6d5: sub r13d, edi
    r13 = t178;

    // 0x142b9b6d8: and r13d, r11d
    r13 = t179;

    // 0x142b9b6e0: seta al
    rax = t180;

    // 0x142b9b6e3: lea r8d, [r12 + r10]
    r8 = t181;

    // 0x142b9b6e7: add r15d, r8d
    r15 = t182;

    // 0x142b9b6ea: sub esi, r15d
    rsi = t183;

    // 0x142b9b6ed: add esi, edx
    rsi = t184;

    // 0x142b9b6ef: mov edi, r8d
    rdi = t181;

    // 0x142b9b6f2: neg edi
    rdi = t185;

    // 0x142b9b6f4: add esi, eax
    rsi = t186;

    // 0x142b9b6f6: mov r15d, esi
    r15 = t186;

    // 0x142b9b6f9: and r15d, r11d
    r15 = t187;

    // 0x142b9b701: seta dl
    rdx = t188;

    // 0x142b9b704: mov r15d, eax
    r15 = t189;

    // 0x142b9b707: sub r15d, r8d
    r15 = t190;

    // 0x142b9b713: sete cl
    rcx = t191;

    // 0x142b9b716: and ecx, eax
    rcx = t192;

    // 0x142b9b718: or ecx, edx
    rcx = t193;

    // 0x142b9b724: setne al
    rax = t194;

    // 0x142b9b727: sete dl
    rdx = t195;

    // 0x142b9b72a: and edx, r10d
    rdx = t196;

    // 0x142b9b72d: or edx, eax
    rdx = t197;

    // 0x142b9b72f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5846;

    // 0x142b9b736: add edi, dword ptr [rbp - 0x100]
    rdi = t198;

    // 0x142b9b73c: add r9d, edi
    r9 = t199;

    // 0x142b9b73f: add r9d, edx
    r9 = t200;

    // 0x142b9b742: sub r14d, r9d
    r14 = t201;

    // 0x142b9b745: add r14d, ebx
    r14 = t202;

    // 0x142b9b748: add r14d, ecx
    r14 = t203;

    // 0x142b9b74b: mov ebx, r14d
    rbx = t203;

    // 0x142b9b74e: shr ebx, 0xb
    rbx = t204;

    // 0x142b9b751: and ebx, 1
    rbx = t205;

    // 0x142b9b754: mov r8, qword ptr [rbp - 0x28]
    r8 = v3563;

    // 0x142b9b75c: mov rax, qword ptr [rbp - 0x68]
    rax = v3093;

    // 0x142b9b760: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5829;

    // 0x142b9b764: add ecx, eax
    rcx = t206;

    // 0x142b9b766: and ecx, r11d
    rcx = t207;

    // 0x142b9b775: seta al
    rax = t208;

    // 0x142b9b778: add r12d, eax
    r12 = t209;

    // 0x142b9b77b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5866;

    // 0x142b9b77f: add ecx, r12d
    rcx = t210;

    // 0x142b9b786: and r11d, ecx
    r11 = t211;

    // 0x142b9b792: seta cl
    rcx = t212;

    // 0x142b9b79f: sete r15b
    r15 = t213;

    // 0x142b9b7a3: and r15d, eax
    r15 = t214;

    // 0x142b9b7a6: or r15d, ecx
    r15 = t215;

    // 0x142b9b7a9: add r15d, edi
    r15 = t216;

    // 0x142b9b7ac: shl rsi, 0x1a
    rsi = t217;

    // 0x142b9b7b0: or r13, rsi
    r13 = t218;

    // 0x142b9b7b3: shl r14, 0x34
    r14 = t219;

    // 0x142b9b7c1: and r13, rax
    r13 = t220;

    // 0x142b9b7c4: or r13, r14
    r13 = t221;

    // 0x142b9b7c7: mov eax, r15d
    rax = t216;

    // 0x142b9b7ca: shr eax, 0xb
    rax = t222;

    // 0x142b9b7cd: and eax, 1
    rax = t223;

    // 0x142b9b7d0: xor al, r8b
    rax = t224;

    // 0x142b9b7d6: xor dl, bl
    rdx = t225;

    // 0x142b9b7e2: mov r9, r13
    r9 = v6679;

    // 0x142b9b7e5: xor r9, rsi
    r9 = t226;

    // 0x142b9b7e8: imul r9, rsi
    r9 = t227;

    // 0x142b9b7ec: mov rcx, r9
    rcx = v6731;

    // 0x142b9b7ef: shr rcx, 0x3c
    rcx = t228;

    // 0x142b9b7f3: mov rdi, r9
    rdi = v6731;

    // 0x142b9b7f6: shr rdi, 0x20
    rdi = t229;

    // 0x142b9b7fa: shr rdi, cl
    rdi = t230;

    // 0x142b9b7fd: and dl, al
    rdx = t231;

    // 0x142b9b7ff: xor dl, bl
    rdx = t232;

    // 0x142b9b801: xor rdi, r9
    rdi = t233;

    // 0x142b9b804: imul rdi, rsi
    rdi = t234;

    // 0x142b9b812: mov r10, r13
    r10 = v6679;

    // 0x142b9b815: xor r10, r9
    r10 = t235;

    // 0x142b9b818: imul r10, r9
    r10 = t236;

    // 0x142b9b81c: mov rcx, r10
    rcx = v6796;

    // 0x142b9b81f: shr rcx, 0x3c
    rcx = t237;

    // 0x142b9b823: mov rsi, r10
    rsi = v6796;

    // 0x142b9b826: shr rsi, 0x20
    rsi = t238;

    // 0x142b9b82a: shr rsi, cl
    rsi = t239;

    // 0x142b9b82d: xor rsi, r10
    rsi = t240;

    // 0x142b9b830: imul rsi, r9
    rsi = t241;

    // 0x142b9b834: xor rdi, rsi
    rdi = t242;

    // 0x142b9b841: mov r11, r13
    r11 = v6679;

    // 0x142b9b844: xor r11, r10
    r11 = t243;

    // 0x142b9b847: imul r11, r10
    r11 = t244;

    // 0x142b9b84b: mov rcx, r11
    rcx = v6854;

    // 0x142b9b84e: shr rcx, 0x3c
    rcx = t245;

    // 0x142b9b852: mov r9, r11
    r9 = v6854;

    // 0x142b9b855: shr r9, 0x20
    r9 = t246;

    // 0x142b9b859: shr r9, cl
    r9 = t247;

    // 0x142b9b866: xor rbx, rdi
    rbx = t248;

    // 0x142b9b869: xor r9, r11
    r9 = t249;

    // 0x142b9b86c: imul r9, r10
    r9 = t250;

    // 0x142b9b870: xor r9, rsi
    r9 = t251;

    // 0x142b9b87d: xor r13, rdi
    r13 = t252;

    // 0x142b9b880: imul r13, rdi
    r13 = t253;

    // 0x142b9b884: mov rcx, r13
    rcx = v6919;

    // 0x142b9b887: shr rcx, 0x3c
    rcx = t254;

    // 0x142b9b88b: mov r10, r13
    r10 = v6919;

    // 0x142b9b88e: shr r10, 0x20
    r10 = t255;

    // 0x142b9b892: shr r10, cl
    r10 = t256;

    // 0x142b9b89f: xor rcx, r9
    rcx = t257;

    // 0x142b9b8a2: or rcx, rbx
    rcx = t258;

    // 0x142b9b8a5: xor r10, r13
    r10 = t259;

    // 0x142b9b8a8: imul r10, rdi
    r10 = t260;

    // 0x142b9b8ac: xor r10, rsi
    r10 = t261;

    // 0x142b9b8b9: xor rsi, r10
    rsi = t262;

    // 0x142b9b8bc: or rsi, rcx
    rsi = t263;

    // 0x142b9b8bf: not dl
    rdx = t264;

    // 0x142b9b8c1: setne cl
    rcx = t265;

    // 0x142b9b8c4: and cl, dl
    rcx = t266;

    // 0x142b9b8c6: xor r8b, cl
    r8 = t267;

    // 0x142b9b8c9: and r8b, al
    r8 = t268;

    // 0x142b9b8cc: xor r8b, cl
    r8 = t269;

    // 0x142b9b8cf: movzx eax, r8b
    rax = t270;

    // 0x142b9b8d6: mov rdx, rax
    rdx = v7034;

    // 0x142b9b8d9: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5772;

    // 0x142b9b8e0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5730;

    // 0x142b9b8e7: sub rcx, rsi
    rcx = v7045;

    // 0x142b9b8f4: add rax, rcx
    rax = t271;

    // 0x142b9b8f7: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5519;

    // 0x142b9b8fe: add rcx, qword ptr [rbp - 0xa8]
    rcx = t272;

    // 0x142b9b905: add rcx, qword ptr [rbp - 0x88]
    rcx = v7067;

    // 0x142b9b90c: add rcx, qword ptr [rbp - 0x118]
    rcx = v7075;

    // 0x142b9b913: add rcx, rsi
    rcx = v7083;

    // 0x142b9b916: mov rsi, rcx
    rsi = v7091;

    // 0x142b9b923: add rcx, rsi
    rcx = t273;

    // 0x142b9b92a: mov rdi, rdx
    rdi = v7041;

    // 0x142b9b934: add rcx, rax
    rcx = v7103;

    // 0x142b9b945: mov r14, qword ptr [rbp - 8]
    r14 = v3158;

    // 0x142b9b959: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3119;

    // 0x142b9b95d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3563;

    // 0x142b9b961: sub rdx, rcx
    rdx = t274;

    // 0x142b9b964: imul rdx, qword ptr [rbp - 0x40]
    rdx = v7172;

    // 0x142b9b969: mov rax, r8
    rax = v7160;

    // 0x142b9b96c: sub rax, rcx
    rax = t275;

    // 0x142b9b96f: add rcx, rdx
    rcx = t276;

    // 0x142b9b972: sub rax, rdx
    rax = t277;

    // 0x142b9b975: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2805;

    // 0x142b9b979: sub rsi, rcx
    rsi = t278;

    // 0x142b9b97c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5432;

    // 0x142b9b980: imul rdx, rsi
    rdx = t279;

    // 0x142b9b984: add rcx, rdx
    rcx = t280;

    // 0x142b9b987: sub rax, rdx
    rax = t281;

    // 0x142b9b98a: sub rsi, rdx
    rsi = t282;

    // 0x142b9b992: add rcx, rax
    rcx = v7226;

    // 0x142b9b995: sub rsi, rax
    rsi = v7242;

    // 0x142b9b998: mov rax, qword ptr [rbp - 0x48]
    rax = v5594;

    // 0x142b9b99c: or rax, qword ptr [rbp - 0xb8]
    rax = v5759;

    // 0x142b9b9a7: or rax, rdi
    rax = v7115;

    // 0x142b9b9b2: add rsi, rcx
    rsi = v7254;

    // 0x142b9b9b9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3067;

    // 0x142b9b9bd: mov rax, rcx
    rax = v7331;

    // 0x142b9b9ed: add rcx, rsi
    rcx = v7344;

    // 0x142b9ba15: mov r10, rcx
    r10 = v7363;

    // 0x142b9ba1c: mov rdi, rcx
    rdi = v7363;

    // 0x142b9ba5d: mov r12, rcx
    r12 = v7363;

    // 0x142b9baa3: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x142b9baaa: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7128;

    // 0x142b9bab1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7312;

    // 0x142b9bab9: mov rdx, rax
    rdx = v7661;

    // 0x142b9baf0: mov rax, qword ptr [rbp - 8]
    rax = v3158;

    // 0x142b9baf7: mov r14, rcx
    r14 = v7764;

    // 0x142b9bb16: mov r9, qword ptr [rbp - 0x80]
    r9 = v3168;

    // 0x142b9bb1a: or r9, rcx
    r9 = v7797;

    // 0x142b9bb1d: mov rax, r9
    rax = v7806;

    // 0x142b9bb20: mov r11, qword ptr [rbp - 0x58]
    r11 = v5432;

    // 0x142b9bb24: or rax, r11
    rax = v7815;

    // 0x142b9bb27: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2818;

    // 0x142b9bb2e: sub r10, rdi
    r10 = t283;

    // 0x142b9bb31: mov rsi, r10
    rsi = v7826;

    // 0x142b9bb34: imul rsi, rax
    rsi = t284;

    // 0x142b9bb3b: add rdi, rsi
    rdi = t285;

    // 0x142b9bb3e: sub r8, rsi
    r8 = t286;

    // 0x142b9bb41: sub r10, rsi
    r10 = t287;

    // 0x142b9bb44: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5642;

    // 0x142b9bb4c: add rdi, r8
    rdi = v7848;

    // 0x142b9bb4f: sub r10, r8
    r10 = v7864;

    // 0x142b9bb57: add r10, rdi
    r10 = v7878;

    // 0x142b9bb68: sub rsi, qword ptr [rbp - 0xd8]
    rsi = t288;

    // 0x142b9bb6f: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3028;

    // 0x142b9bb76: lea rdi, [rsi + r8]
    rdi = t289;

    // 0x142b9bb7a: sub rdi, r14
    rdi = t290;

    // 0x142b9bb7d: or r9, rbx
    r9 = v7872;

    // 0x142b9bb80: or r9, r11
    r9 = v7815;

    // 0x142b9bb83: mov r14, r11
    r14 = v7815;

    // 0x142b9bb86: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7272;

    // 0x142b9bb8a: or r9, rdx
    r9 = v7946;

    // 0x142b9bb8d: imul r9, rdi
    r9 = t291;

    // 0x142b9bb9f: imul r12, r8
    r12 = t292;

    // 0x142b9bba3: add r12, rsi
    r12 = t293;

    // 0x142b9bba6: mov r9, qword ptr [rbp - 0x98]
    r9 = v2957;

    // 0x142b9bbad: or r9, rcx
    r9 = v7993;

    // 0x142b9bbb0: or r9, rdx
    r9 = v7995;

    // 0x142b9bbb3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3067;

    // 0x142b9bbc7: imul rax, rsi
    rax = t294;

    // 0x142b9bbcb: add r13, rax
    r13 = t295;

    // 0x142b9bbd2: sub rcx, r13
    rcx = t296;

    // 0x142b9bbd5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3995;

    // 0x142b9bbd9: add rdx, rcx
    rdx = t297;

    // 0x142b9bbe4: add rax, rdx
    rax = v8029;

    // 0x142b9bbe7: sub rsi, rax
    rsi = t298;

    // 0x142b9bbee: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6564;

    // 0x142b9bbf2: shl rdx, 0x1a
    rdx = t299;

    // 0x142b9bbf6: mov rax, qword ptr [rbp - 0x20]
    rax = v6517;

    // 0x142b9bbfa: or rax, rdx
    rax = t300;

    // 0x142b9bc07: and rax, rdx
    rax = t301;

    // 0x142b9bc0a: shl r15, 0x34
    r15 = t302;

    // 0x142b9bc0e: or rax, r15
    rax = t303;

    // 0x142b9bc1b: imul r15, rax
    r15 = t304;

    // 0x142b9bc1f: add r15, rcx
    r15 = t305;

    // 0x142b9bc2c: imul rdi, rax
    rdi = t306;

    // 0x142b9bc3a: imul r10, rax
    r10 = t307;

    // 0x142b9bc3e: mov rax, qword ptr [rbp - 0x138]
    rax = v4901;

    // 0x142b9bc45: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5461;

    // 0x142b9bc4c: sub rcx, rax
    rcx = t308;

    // 0x142b9bc59: add r11, rcx
    r11 = t309;

    // 0x142b9bc5c: imul r11, r14
    r11 = t310;

    // 0x142b9bc60: add r11, rax
    r11 = t311;

    // 0x142b9bc63: mov rax, r11
    rax = v8205;

    // 0x142b9bc66: neg rax
    rax = t312;

    // 0x142b9bc69: mov rcx, rax
    rcx = v8215;

    // 0x142b9bc6c: sub rcx, qword ptr [rbp - 0xa8]
    rcx = t313;

    // 0x142b9bc7d: add rsi, rcx
    rsi = t314;

    // 0x142b9bc80: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5594;

    // 0x142b9bc8c: sub rax, rsi
    rax = v8215;

    // 0x142b9bc99: add rsi, rax
    rsi = t315;

    // 0x142b9bc9c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5759;

    // 0x142b9bcab: sub rax, rsi
    rax = v8260;

    // 0x142b9bcb8: add rsi, rax
    rsi = t316;

    // 0x142b9bcd8: add rsi, rax
    rsi = v8330;

    // 0x142b9bcdb: imul rsi, qword ptr [rbp - 0x40]
    rsi = v8332;

    // 0x142b9bcf7: imul rsi, r14
    rsi = t317;

    // 0x142b9bd02: sub rax, rsi
    rax = t318;

    // 0x142b9bd0f: add rsi, rax
    rsi = t319;

    // 0x142b9bd1a: sub rax, rsi
    rax = v8388;

    // 0x142b9bd27: add r13, rax
    r13 = t320;

    // 0x142b9bd2e: sub rax, r13
    rax = v8421;

    // 0x142b9bd3b: add r14, rax
    r14 = t321;

    // 0x142b9bd42: sub rax, r14
    rax = v8443;

    // 0x142b9bd4f: add r8, rax
    r8 = t322;

    // 0x142b9bd52: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7764;

    // 0x142b9bd59: sub r12, rbx
    r12 = t323;

    // 0x142b9bd5c: sub r12, qword ptr [rbp - 0x80]
    r12 = t324;

    // 0x142b9bd60: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7041;

    // 0x142b9bd6b: or r9, rsi
    r9 = v8002;

    // 0x142b9bd6e: mov rax, qword ptr [rbp - 0x18]
    rax = v8093;

    // 0x142b9bd76: sub r15, qword ptr [rbp - 0x78]
    r15 = v8159;

    // 0x142b9bd7a: sub r15, rdx
    r15 = v8520;

    // 0x142b9bd81: sub rax, rdx
    rax = v8514;

    // 0x142b9bd84: sub rax, r15
    rax = v8540;

    // 0x142b9bd8f: mov rax, qword ptr [rbp - 0x68]
    rax = v3093;

    // 0x142b9bd93: sub rdi, rax
    rdi = t325;

    // 0x142b9bd9e: sub r10, rax
    r10 = t326;

    // 0x142b9bda1: sub r10, rdi
    r10 = v8596;

    // 0x142b9bda8: mov rax, qword ptr [rbp - 8]
    rax = v8305;

    // 0x142b9bdb8: or rsi, rcx
    rsi = v8278;

    // 0x142b9bdc5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3013;

    // 0x142b9bdd4: add rax, rcx
    rax = v8646;

    // 0x142b9bdd7: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2673;

    // 0x142b9bdec: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3015;

    // 0x142b9bdf3: imul rax, rcx
    rax = t327;

    // 0x142b9bdfb: add rax, rcx
    rax = v8679;

    // 0x142b9be0c: add rax, qword ptr [rbp - 0xd8]
    rax = t328;

    // 0x142b9be13: add rax, rbx
    rax = t329;

    // 0x142b9be16: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7964;

    // 0x142b9be1a: add rbx, rax
    rbx = t330;

    // 0x142b9be1d: add rbx, r12
    rbx = v8728;

    // 0x142b9be27: mov r12, qword ptr [rbp - 0x148]
    r12 = v3054;

    // 0x142b9be2e: sub r12, rcx
    r12 = t331;

    // 0x142b9be31: imul r9, r12
    r9 = v8757;

    // 0x142b9be35: add r9, rcx
    r9 = t332;

    // 0x142b9be3f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8070;

    // 0x142b9be43: add rcx, qword ptr [rbp - 0x60]
    rcx = v8033;

    // 0x142b9be47: add rcx, rdx
    rcx = v8790;

    // 0x142b9be4a: add rcx, r15
    rcx = v8798;

    // 0x142b9be57: add rdx, rcx
    rdx = t333;

    // 0x142b9be5a: add rdx, qword ptr [rbp - 0x18]
    rdx = v8816;

    // 0x142b9be65: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3080;

    // 0x142b9be76: imul rcx, rdx
    rcx = t334;

    // 0x142b9be7e: add rcx, rdx
    rcx = v8843;

    // 0x142b9be88: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3093;

    // 0x142b9be8c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8581;

    // 0x142b9be90: add rcx, rdx
    rcx = v8874;

    // 0x142b9be93: add r10, rcx
    r10 = v8878;

    // 0x142b9be9d: mov r12, rdi
    r12 = v8664;

    // 0x142b9bea0: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3028;

    // 0x142b9bea7: sub rax, rdx
    rax = t335;

    // 0x142b9beaa: imul rax, qword ptr [rbp - 0x40]
    rax = v8909;

    // 0x142b9beaf: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3132;

    // 0x142b9beb6: sub rdi, rdx
    rdi = t336;

    // 0x142b9beb9: sub rdi, rax
    rdi = t337;

    // 0x142b9bebc: mov rcx, rdi
    rcx = v8931;

    // 0x142b9bebf: imul rcx, qword ptr [rbp - 0x58]
    rcx = t338;

    // 0x142b9bec4: add rax, rcx
    rax = t339;

    // 0x142b9bec7: add rdx, rax
    rdx = t340;

    // 0x142b9beca: neg rax
    rax = t341;

    // 0x142b9bed2: sub rdi, rcx
    rdi = t342;

    // 0x142b9bed5: add rdx, rax
    rdx = v8953;

    // 0x142b9bed8: sub rdi, rax
    rdi = v8973;

    // 0x142b9bee0: add rdi, rdx
    rdi = v8981;

    // 0x142b9beeb: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x142b9bef2: add r11, rcx
    r11 = t343;

    // 0x142b9bef5: add r11, qword ptr [rbp - 0x10]
    r11 = v9022;

    // 0x142b9bef9: add r11, qword ptr [rbp - 0x20]
    r11 = v9030;

    // 0x142b9bf07: add rax, r11
    rax = t344;

    // 0x142b9bf0a: add rax, qword ptr [rbp - 8]
    rax = v9048;

    // 0x142b9bf35: add rax, qword ptr [rbp - 0x130]
    rax = t345;

    // 0x142b9bf53: add rax, qword ptr [rbp - 0xe8]
    rax = v2831;

    // 0x142b9bf61: add rax, qword ptr [rbp - 0x98]
    rax = t346;

    // 0x142b9bf68: add rax, qword ptr [rbp - 0x50]
    rax = v9139;

    // 0x142b9bf6c: add rax, r13
    rax = v9147;

    // 0x142b9bf6f: add rax, r14
    rax = v9155;

    // 0x142b9bf72: add rax, r8
    rax = v9163;

    // 0x142b9bf75: add rax, qword ptr [rbp - 0x38]
    rax = t347;

    // 0x142b9bf83: add rcx, rax
    rcx = t348;

    // 0x142b9bf8d: pop rbp
    rbp = v2057;

    // 0x14043dda9: mov rsp, r12
    rsp = v8905;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7676;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7898;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8656;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8689;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8736;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8769;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8824;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8855;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8886;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v9001;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v9279;

    // 0x14001603c: mov rax, rcx
    rax = v9223;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v9223;

    // 0x140016056: imul r10, r9
    r10 = t349;

    // 0x14001605a: mov rbx, r10
    rbx = v9367;

    // 0x14001605d: shr rbx, 0x20
    rbx = t350;

    // 0x140016061: mov rcx, r10
    rcx = v9367;

    // 0x140016064: shr rcx, 0x3c
    rcx = t351;

    // 0x140016068: shr rbx, cl
    rbx = t352;

    // 0x14001606b: xor rbx, r10
    rbx = t353;

    // 0x14001606e: imul rbx, r9
    rbx = t354;

    // 0x140016072: xor rbx, rax
    rbx = t355;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t356;

    // 0x140016099: xor rdi, rax
    rdi = t357;

    // 0x14001609c: xor rdi, rcx
    rdi = t358;

    // 0x14001609f: imul rbx, rdx
    rbx = t359;

    // 0x1400160aa: sub rax, rbx
    rax = t360;

    // 0x1400160ad: mov rcx, rdi
    rcx = v9442;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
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
    *(uint8_t*)0x7fff001fee77 = t368;
    *(uint8_t*)0x7fff001fee76 = t369;
    *(uint8_t*)0x7fff001fee75 = t370;
    *(uint8_t*)0x7fff001fee74 = t371;
    *(uint8_t*)0x7fff001fee73 = t372;
    *(uint8_t*)0x7fff001fee72 = t373;
    *(uint8_t*)0x7fff001fee71 = t374;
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
    *(uint8_t*)0x7fff001fee97 = t375;
    *(uint8_t*)0x7fff001fee96 = t376;
    *(uint8_t*)0x7fff001fee95 = t377;
    *(uint8_t*)0x7fff001fee94 = t378;
    *(uint8_t*)0x7fff001fee93 = t379;
    *(uint8_t*)0x7fff001fee92 = t380;
    *(uint8_t*)0x7fff001fee91 = t381;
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
    *(uint8_t*)0x7fff001feecf = t382;
    *(uint8_t*)0x7fff001feece = t383;
    *(uint8_t*)0x7fff001feecd = t384;
    *(uint8_t*)0x7fff001feecc = t385;
    *(uint8_t*)0x7fff001feecb = t386;
    *(uint8_t*)0x7fff001feeca = t387;
    *(uint8_t*)0x7fff001feec9 = t388;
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
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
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
    *(uint8_t*)0x7fff001fef2f = t396;
    *(uint8_t*)0x7fff001fef2e = t397;
    *(uint8_t*)0x7fff001fef2d = t398;
    *(uint8_t*)0x7fff001fef2c = t399;
    *(uint8_t*)0x7fff001fef2b = t400;
    *(uint8_t*)0x7fff001fef2a = t401;
    *(uint8_t*)0x7fff001fef29 = t402;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t403;
    *(uint8_t*)0x7fff001fef3e = t404;
    *(uint8_t*)0x7fff001fef3d = t405;
    *(uint8_t*)0x7fff001fef3c = t406;
    *(uint8_t*)0x7fff001fef3b = t407;
    *(uint8_t*)0x7fff001fef3a = t408;
    *(uint8_t*)0x7fff001fef39 = t409;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t410;
    *(uint8_t*)0x7fff001fef46 = t411;
    *(uint8_t*)0x7fff001fef45 = t412;
    *(uint8_t*)0x7fff001fef44 = t413;
    *(uint8_t*)0x7fff001fef43 = t414;
    *(uint8_t*)0x7fff001fef42 = t415;
    *(uint8_t*)0x7fff001fef41 = t416;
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
    *(uint8_t*)0x7fff001fef67 = t417;
    *(uint8_t*)0x7fff001fef66 = t418;
    *(uint8_t*)0x7fff001fef65 = t419;
    *(uint8_t*)0x7fff001fef64 = t420;
    *(uint8_t*)0x7fff001fef63 = t421;
    *(uint8_t*)0x7fff001fef62 = t422;
    *(uint8_t*)0x7fff001fef61 = t423;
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
    *(uint8_t*)0x7fff001fef97 = t424;
    *(uint8_t*)0x7fff001fef96 = t425;
    *(uint8_t*)0x7fff001fef95 = t426;
    *(uint8_t*)0x7fff001fef94 = t427;
    *(uint8_t*)0x7fff001fef93 = t428;
    *(uint8_t*)0x7fff001fef92 = t429;
    *(uint8_t*)0x7fff001fef91 = t430;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t431;
    *(uint8_t*)0x7fff001fef9e = t432;
    *(uint8_t*)0x7fff001fef9d = t433;
    *(uint8_t*)0x7fff001fef9c = t434;
    *(uint8_t*)0x7fff001fef9b = t435;
    *(uint8_t*)0x7fff001fef9a = t436;
    *(uint8_t*)0x7fff001fef99 = t437;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t438;
    *(uint8_t*)0x7fff001fefb6 = t439;
    *(uint8_t*)0x7fff001fefb5 = t440;
    *(uint8_t*)0x7fff001fefb4 = t441;
    *(uint8_t*)0x7fff001fefb3 = t442;
    *(uint8_t*)0x7fff001fefb2 = t443;
    *(uint8_t*)0x7fff001fefb1 = t444;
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

    // 0x140438546: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140109c38: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140109c49: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b9ac58: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b9ac67: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xba;
    *(uint8_t*)0x7fff001fed8e = 0xb5;
    *(uint8_t*)0x7fff001fed8d = 0xdf;
    *(uint8_t*)0x7fff001fed8c = 0xaa;
    *(uint8_t*)0x7fff001fed8b = 0x62;
    *(uint8_t*)0x7fff001fed8a = 0x24;
    *(uint8_t*)0x7fff001fed89 = 0xcd;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x142b9ac73: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t445;
    *(uint8_t*)0x7fff001fedd6 = t446;
    *(uint8_t*)0x7fff001fedd5 = t447;
    *(uint8_t*)0x7fff001fedd4 = t448;
    *(uint8_t*)0x7fff001fedd3 = t449;
    *(uint8_t*)0x7fff001fedd2 = t450;
    *(uint8_t*)0x7fff001fedd1 = t451;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x142b9ac7c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t452;
    *(uint8_t*)0x7fff001fed96 = t453;
    *(uint8_t*)0x7fff001fed95 = t454;
    *(uint8_t*)0x7fff001fed94 = t455;
    *(uint8_t*)0x7fff001fed93 = t456;
    *(uint8_t*)0x7fff001fed92 = t457;
    *(uint8_t*)0x7fff001fed91 = t458;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x142b9ac8b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x142b9acd3: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xadb72bdb929a188e;

    // 0x142b9ace9: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe30ea36028b19a82;

    // 0x142b9acf3: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2925;

    // 0x142b9ad03: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe30ea36028b19a81;

    // 0x142b9ad0a: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v2957;

    // 0x142b9ad14: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2970;

    // 0x142b9ad1b: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2906;

    // 0x142b9ad30: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t459;
    *(uint8_t*)0x7fff001fed76 = t460;
    *(uint8_t*)0x7fff001fed75 = t461;
    *(uint8_t*)0x7fff001fed74 = t462;
    *(uint8_t*)0x7fff001fed73 = t463;
    *(uint8_t*)0x7fff001fed72 = t464;
    *(uint8_t*)0x7fff001fed71 = t465;
    *(uint64_t*)0x7fff001fed70 = v3015;

    // 0x142b9ad3f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t466;
    *(uint8_t*)0x7fff001fed66 = t467;
    *(uint8_t*)0x7fff001fed65 = t468;
    *(uint8_t*)0x7fff001fed64 = t469;
    *(uint8_t*)0x7fff001fed63 = t470;
    *(uint8_t*)0x7fff001fed62 = t471;
    *(uint8_t*)0x7fff001fed61 = t472;
    *(uint64_t*)0x7fff001fed60 = v3028;

    // 0x142b9ad4e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3041;

    // 0x142b9ad5a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t473;
    *(uint8_t*)0x7fff001fecee = t474;
    *(uint8_t*)0x7fff001feced = t475;
    *(uint8_t*)0x7fff001fecec = t476;
    *(uint8_t*)0x7fff001feceb = t477;
    *(uint8_t*)0x7fff001fecea = t478;
    *(uint8_t*)0x7fff001fece9 = t479;
    *(uint64_t*)0x7fff001fece8 = v3054;

    // 0x142b9ad69: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3067;

    // 0x142b9ad75: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t480;
    *(uint8_t*)0x7fff001fed56 = t481;
    *(uint8_t*)0x7fff001fed55 = t482;
    *(uint8_t*)0x7fff001fed54 = t483;
    *(uint8_t*)0x7fff001fed53 = t484;
    *(uint8_t*)0x7fff001fed52 = t485;
    *(uint8_t*)0x7fff001fed51 = t486;
    *(uint64_t*)0x7fff001fed50 = v3080;

    // 0x142b9ad84: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t487;
    *(uint8_t*)0x7fff001fedce = t488;
    *(uint8_t*)0x7fff001fedcd = t489;
    *(uint8_t*)0x7fff001fedcc = t490;
    *(uint8_t*)0x7fff001fedcb = t491;
    *(uint8_t*)0x7fff001fedca = t492;
    *(uint8_t*)0x7fff001fedc9 = t493;
    *(uint64_t*)0x7fff001fedc8 = v3093;

    // 0x142b9ad90: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t494;
    *(uint8_t*)0x7fff001fed5e = t495;
    *(uint8_t*)0x7fff001fed5d = t496;
    *(uint8_t*)0x7fff001fed5c = t497;
    *(uint8_t*)0x7fff001fed5b = t498;
    *(uint8_t*)0x7fff001fed5a = t499;
    *(uint8_t*)0x7fff001fed59 = t500;
    *(uint64_t*)0x7fff001fed58 = v3106;

    // 0x142b9ad9f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t501;
    *(uint8_t*)0x7fff001fede6 = t502;
    *(uint8_t*)0x7fff001fede5 = t503;
    *(uint8_t*)0x7fff001fede4 = t504;
    *(uint8_t*)0x7fff001fede3 = t505;
    *(uint8_t*)0x7fff001fede2 = t506;
    *(uint8_t*)0x7fff001fede1 = t507;
    *(uint64_t*)0x7fff001fede0 = v3119;

    // 0x142b9adab: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t508;
    *(uint8_t*)0x7fff001fece6 = t509;
    *(uint8_t*)0x7fff001fece5 = t510;
    *(uint8_t*)0x7fff001fece4 = t511;
    *(uint8_t*)0x7fff001fece3 = t512;
    *(uint8_t*)0x7fff001fece2 = t513;
    *(uint8_t*)0x7fff001fece1 = t514;
    *(uint64_t*)0x7fff001fece0 = v3132;

    // 0x142b9adce: cmp r9, rax
    *(bytes<0>*)<sym> = 0x67e416f0110b67;

    // 0x142b9add4: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3168;

    // 0x142b9ade4: cmp r9, rax
    *(bytes<0>*)<sym> = 0x67e416f0110b68;

    // 0x142b9aded: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3198;

    // 0x142b9ae30: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3013;

    // 0x142b9ae46: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9ae68: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9ae70: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9aeab: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3158;

    // 0x142b9aedd: or ecx, esi
    *(bytes<0>*)<sym> = t515;

    // 0x142b9aedf: lea r8d, [rax + rsi]
    *(bytes<0>*)<sym> = t515;

    // 0x142b9af04: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3586;

    // 0x142b9af15: mov ecx, esi
    *(bytes<0>*)<sym> = t515;

    // 0x142b9af17: and ecx, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x142b9af1a: and eax, r9d
    *(bytes<0>*)<sym> = t517;

    // 0x142b9af20: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x142b9af2d: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3563;

    // 0x142b9af3c: mov edi, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x142b9af3f: and edi, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x142b9af42: lea edx, [r12 + r10]
    *(bytes<0>*)<sym> = t518;

    // 0x142b9af46: or r10d, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x142b9af4c: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9af55: cmp r8d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x142b9af61: and ecx, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x142b9af67: sub edx, r14d
    *(bytes<0>*)<sym> = t522;

    // 0x142b9af6a: and r9d, edx
    *(bytes<0>*)<sym> = t523;

    // 0x142b9af82: or esi, edx
    *(bytes<0>*)<sym> = t524;

    // 0x142b9af86: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9af90: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9afa2: cmp r9d, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x142b9afa8: add r10d, r14d
    *(bytes<0>*)<sym> = t526;

    // 0x142b9afab: neg r10d
    *(bytes<0>*)<sym> = t527;

    // 0x142b9afb0: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t528;

    // 0x142b9afba: and ecx, r14d
    *(bytes<0>*)<sym> = t529;

    // 0x142b9afbd: or ecx, eax
    *(bytes<0>*)<sym> = t530;

    // 0x142b9afbf: add ecx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x142b9afc1: add r15d, edx
    *(bytes<0>*)<sym> = t524;

    // 0x142b9afc7: sub r15d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x142b9b0c3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t533;

    // 0x142b9b0ce: and ecx, eax
    *(bytes<0>*)<sym> = t534;

    // 0x142b9b0df: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t535;
    *(uint8_t*)0x7fff001fedee = t536;
    *(uint8_t*)0x7fff001feded = t537;
    *(uint8_t*)0x7fff001fedec = t538;
    *(uint8_t*)0x7fff001fedeb = t539;
    *(uint8_t*)0x7fff001fedea = t540;
    *(uint8_t*)0x7fff001fede9 = t541;
    *(uint64_t*)0x7fff001fede8 = v4276;

    // 0x142b9b20d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4638;

    // 0x142b9b2f4: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x6f;
    *(uint8_t*)0x7fff001fecfe = 0x2b;
    *(uint8_t*)0x7fff001fecfd = 0x95;
    *(uint8_t*)0x7fff001fecfc = 0xc1;
    *(uint8_t*)0x7fff001fecfb = 0x97;
    *(uint8_t*)0x7fff001fecfa = 0xb4;
    *(uint8_t*)0x7fff001fecf9 = 0xc;
    *(uint64_t*)0x7fff001fecf8 = v4901;

    // 0x142b9b343: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t542;
    *(uint8_t*)0x7fff001fedbe = t543;
    *(uint8_t*)0x7fff001fedbd = t544;
    *(uint8_t*)0x7fff001fedbc = t545;
    *(uint8_t*)0x7fff001fedbb = t546;
    *(uint8_t*)0x7fff001fedba = t547;
    *(uint8_t*)0x7fff001fedb9 = t548;
    *(uint64_t*)0x7fff001fedb8 = v3995;

    // 0x142b9b347: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001fed47 = t542;
    *(uint8_t*)0x7fff001fed46 = t543;
    *(uint8_t*)0x7fff001fed45 = t544;
    *(uint8_t*)0x7fff001fed44 = t545;
    *(uint8_t*)0x7fff001fed43 = t546;
    *(uint8_t*)0x7fff001fed42 = t547;
    *(uint8_t*)0x7fff001fed41 = t548;
    *(uint64_t*)0x7fff001fed40 = v3995;

    // 0x142b9b361: cmp r10, rax
    *(bytes<0>*)<sym> = 0x65d2ff9f6cbda89f;

    // 0x142b9b39c: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5092;

    // 0x142b9b46f: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5341;

    // 0x142b9b4b6: and r9d, r15d
    *(bytes<0>*)<sym> = t549;

    // 0x142b9b4b9: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t550;
    *(uint8_t*)0x7fff001fedde = t551;
    *(uint8_t*)0x7fff001feddd = t552;
    *(uint8_t*)0x7fff001feddc = t553;
    *(uint8_t*)0x7fff001feddb = t554;
    *(uint8_t*)0x7fff001fedda = t555;
    *(uint8_t*)0x7fff001fedd9 = t556;
    *(uint64_t*)0x7fff001fedd8 = v5432;

    // 0x142b9b4c7: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t557;
    *(uint8_t*)0x7fff001fed0e = t558;
    *(uint8_t*)0x7fff001fed0d = t559;
    *(uint8_t*)0x7fff001fed0c = t560;
    *(uint8_t*)0x7fff001fed0b = t561;
    *(uint8_t*)0x7fff001fed0a = t562;
    *(uint8_t*)0x7fff001fed09 = t563;
    *(uint64_t*)0x7fff001fed08 = v5461;

    // 0x142b9b51d: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t564;
    *(uint8_t*)0x7fff001fed06 = t565;
    *(uint8_t*)0x7fff001fed05 = t566;
    *(uint8_t*)0x7fff001fed04 = t567;
    *(uint8_t*)0x7fff001fed03 = t568;
    *(uint8_t*)0x7fff001fed02 = t569;
    *(uint8_t*)0x7fff001fed01 = t570;
    *(uint64_t*)0x7fff001fed00 = v5572;

    // 0x142b9b52f: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v5594;

    // 0x142b9b542: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t571;
    *(uint8_t*)0x7fff001fed16 = t572;
    *(uint8_t*)0x7fff001fed15 = t573;
    *(uint8_t*)0x7fff001fed14 = t574;
    *(uint8_t*)0x7fff001fed13 = t575;
    *(uint8_t*)0x7fff001fed12 = t576;
    *(uint8_t*)0x7fff001fed11 = t577;
    *(uint64_t*)0x7fff001fed10 = v5519;

    // 0x142b9b54f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5642;

    // 0x142b9b557: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5655;

    // 0x142b9b57b: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5706;

    // 0x142b9b58b: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t578;
    *(uint8_t*)0x7fff001fed26 = t579;
    *(uint8_t*)0x7fff001fed25 = t580;
    *(uint8_t*)0x7fff001fed24 = t581;
    *(uint8_t*)0x7fff001fed23 = t582;
    *(uint8_t*)0x7fff001fed22 = t583;
    *(uint8_t*)0x7fff001fed21 = t584;
    *(uint64_t*)0x7fff001fed20 = v5730;

    // 0x142b9b5a2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5759;

    // 0x142b9b5ad: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5772;

    // 0x142b9b5ca: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t585;
    *(uint8_t*)0x7fff001fed36 = t586;
    *(uint8_t*)0x7fff001fed35 = t587;
    *(uint8_t*)0x7fff001fed34 = t588;
    *(uint8_t*)0x7fff001fed33 = t589;
    *(uint8_t*)0x7fff001fed32 = t590;
    *(uint8_t*)0x7fff001fed31 = t591;
    *(uint64_t*)0x7fff001fed30 = v5802;

    // 0x142b9b5e6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t592;
    *(uint8_t*)0x7fff001fee16 = t593;
    *(uint8_t*)0x7fff001fee15 = t594;
    *(uint8_t*)0x7fff001fee14 = t595;
    *(uint8_t*)0x7fff001fee13 = t596;
    *(uint8_t*)0x7fff001fee12 = t597;
    *(uint8_t*)0x7fff001fee11 = t598;
    *(uint64_t*)0x7fff001fee10 = v5829;

    // 0x142b9b5f1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t599;
    *(uint8_t*)0x7fff001fed3e = t600;
    *(uint8_t*)0x7fff001fed3d = t601;
    *(uint8_t*)0x7fff001fed3c = t602;
    *(uint8_t*)0x7fff001fed3b = t603;
    *(uint8_t*)0x7fff001fed3a = t604;
    *(uint8_t*)0x7fff001fed39 = t605;
    *(uint64_t*)0x7fff001fed38 = v5846;

    // 0x142b9b605: mov eax, edx
    *(bytes<0>*)<sym> = t606;

    // 0x142b9b607: and eax, r11d
    *(bytes<0>*)<sym> = t607;

    // 0x142b9b60a: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = t608;
    *(uint8_t*)0x7fff001fed82 = t609;
    *(uint8_t*)0x7fff001fed81 = t610;
    *(uint8_t*)0x7fff001fed80 = t611;
    *(uint32_t*)0x7fff001fed80 = v5878;

    // 0x142b9b610: mov eax, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x142b9b612: and eax, r11d
    *(bytes<0>*)<sym> = t613;

    // 0x142b9b615: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = t614;
    *(uint8_t*)0x7fff001fed86 = t615;
    *(uint8_t*)0x7fff001fed85 = t616;
    *(uint8_t*)0x7fff001fed84 = t617;
    *(uint32_t*)0x7fff001fed84 = v5896;

    // 0x142b9b61b: mov eax, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x142b9b620: neg eax
    *(bytes<0>*)<sym> = t618;

    // 0x142b9b625: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t619;

    // 0x142b9b62e: lea eax, [rdx + r15]
    *(bytes<0>*)<sym> = t620;

    // 0x142b9b635: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t621;
    *(uint8_t*)0x7fff001fee26 = t622;
    *(uint8_t*)0x7fff001fee25 = t623;
    *(uint8_t*)0x7fff001fee24 = t624;
    *(uint8_t*)0x7fff001fee23 = t625;
    *(uint8_t*)0x7fff001fee22 = t626;
    *(uint8_t*)0x7fff001fee21 = t627;
    *(uint64_t*)0x7fff001fee20 = v5866;

    // 0x142b9b63b: neg ecx
    *(bytes<0>*)<sym> = t628;

    // 0x142b9b642: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t629;

    // 0x142b9b64f: and r9d, r15d
    *(bytes<0>*)<sym> = t630;

    // 0x142b9b652: or r9d, edx
    *(bytes<0>*)<sym> = t631;

    // 0x142b9b661: sub esi, r8d
    *(bytes<0>*)<sym> = t632;

    // 0x142b9b666: sub ecx, r15d
    *(bytes<0>*)<sym> = t633;

    // 0x142b9b66f: sub r13d, edi
    *(bytes<0>*)<sym> = t634;

    // 0x142b9b675: and r8d, r11d
    *(bytes<0>*)<sym> = t635;

    // 0x142b9b67a: cmp r10d, r8d
    *(bytes<0>*)<sym> = t636;

    // 0x142b9b691: mov qword ptr [r10 + r12], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6094;

    // 0x142b9b695: add ecx, edx
    *(bytes<0>*)<sym> = t637;

    // 0x142b9b697: and ecx, r11d
    *(bytes<0>*)<sym> = t638;

    // 0x142b9b69d: cmp ebx, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x142b9b6a3: mov r12d, edx
    *(bytes<0>*)<sym> = t640;

    // 0x142b9b6a6: sub r12d, eax
    *(bytes<0>*)<sym> = t641;

    // 0x142b9b6ab: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = t642;

    // 0x142b9b6b5: and ebx, edx
    *(bytes<0>*)<sym> = t643;

    // 0x142b9b6b7: or ebx, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x142b9b6c5: mov eax, edi
    *(bytes<0>*)<sym> = t645;

    // 0x142b9b6c7: neg eax
    *(bytes<0>*)<sym> = t646;

    // 0x142b9b6cc: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t647;

    // 0x142b9b6d5: sub r13d, edi
    *(bytes<0>*)<sym> = t648;

    // 0x142b9b6d8: and r13d, r11d
    *(bytes<0>*)<sym> = t649;

    // 0x142b9b6dd: cmp r8d, r13d
    *(bytes<0>*)<sym> = t650;

    // 0x142b9b6e3: lea r8d, [r12 + r10]
    *(bytes<0>*)<sym> = t651;

    // 0x142b9b6e7: add r15d, r8d
    *(bytes<0>*)<sym> = t652;

    // 0x142b9b6ea: sub esi, r15d
    *(bytes<0>*)<sym> = t653;

    // 0x142b9b6ed: add esi, edx
    *(bytes<0>*)<sym> = t654;

    // 0x142b9b6f2: neg edi
    *(bytes<0>*)<sym> = t655;

    // 0x142b9b6f4: add esi, eax
    *(bytes<0>*)<sym> = t656;

    // 0x142b9b6f9: and r15d, r11d
    *(bytes<0>*)<sym> = t657;

    // 0x142b9b6fe: cmp ecx, r15d
    *(bytes<0>*)<sym> = t658;

    // 0x142b9b704: mov r15d, eax
    *(bytes<0>*)<sym> = t659;

    // 0x142b9b707: sub r15d, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x142b9b70c: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t661;

    // 0x142b9b716: and ecx, eax
    *(bytes<0>*)<sym> = t662;

    // 0x142b9b718: or ecx, edx
    *(bytes<0>*)<sym> = t663;

    // 0x142b9b71e: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t664;

    // 0x142b9b72a: and edx, r10d
    *(bytes<0>*)<sym> = t665;

    // 0x142b9b72d: or edx, eax
    *(bytes<0>*)<sym> = t666;

    // 0x142b9b736: add edi, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t667;

    // 0x142b9b73c: add r9d, edi
    *(bytes<0>*)<sym> = t668;

    // 0x142b9b73f: add r9d, edx
    *(bytes<0>*)<sym> = t669;

    // 0x142b9b742: sub r14d, r9d
    *(bytes<0>*)<sym> = t670;

    // 0x142b9b745: add r14d, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x142b9b748: add r14d, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x142b9b74e: shr ebx, 0xb
    *(bytes<0>*)<sym> = t673;

    // 0x142b9b751: and ebx, 1
    *(bytes<0>*)<sym> = t674;

    // 0x142b9b764: add ecx, eax
    *(bytes<0>*)<sym> = t675;

    // 0x142b9b766: and ecx, r11d
    *(bytes<0>*)<sym> = t676;

    // 0x142b9b769: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t677;
    *(uint8_t*)0x7fff001fee16 = t678;
    *(uint8_t*)0x7fff001fee15 = t679;
    *(uint8_t*)0x7fff001fee14 = t680;
    *(uint8_t*)0x7fff001fee13 = t681;
    *(uint8_t*)0x7fff001fee12 = t682;
    *(uint8_t*)0x7fff001fee11 = t683;
    *(uint64_t*)0x7fff001fee10 = v6517;

    // 0x142b9b76f: cmp dword ptr [rbp - 0xac], ecx
    *(bytes<0>*)<sym> = t684;

    // 0x142b9b778: add r12d, eax
    *(bytes<0>*)<sym> = t685;

    // 0x142b9b77f: add ecx, r12d
    *(bytes<0>*)<sym> = t686;

    // 0x142b9b782: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t687;
    *(uint8_t*)0x7fff001fee26 = t688;
    *(uint8_t*)0x7fff001fee25 = t689;
    *(uint8_t*)0x7fff001fee24 = t690;
    *(uint8_t*)0x7fff001fee23 = t691;
    *(uint8_t*)0x7fff001fee22 = t692;
    *(uint8_t*)0x7fff001fee21 = t693;
    *(uint64_t*)0x7fff001fee20 = v6564;

    // 0x142b9b786: and r11d, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x142b9b78b: cmp dword ptr [rbp - 0xb0], r11d
    *(bytes<0>*)<sym> = t695;

    // 0x142b9b798: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = t696;

    // 0x142b9b7a3: and r15d, eax
    *(bytes<0>*)<sym> = t697;

    // 0x142b9b7a6: or r15d, ecx
    *(bytes<0>*)<sym> = t698;

    // 0x142b9b7a9: add r15d, edi
    *(bytes<0>*)<sym> = t699;

    // 0x142b9b7ca: shr eax, 0xb
    *(bytes<0>*)<sym> = t700;

    // 0x142b9b7cd: and eax, 1
    *(bytes<0>*)<sym> = t701;

    // 0x142b9b8cf: movzx eax, r8b
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x142b9b92d: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7041;

    // 0x142b9b937: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t704;
    *(uint8_t*)0x7fff001fedfe = t705;
    *(uint8_t*)0x7fff001fedfd = t706;
    *(uint8_t*)0x7fff001fedfc = t707;
    *(uint8_t*)0x7fff001fedfb = t708;
    *(uint8_t*)0x7fff001fedfa = t709;
    *(uint8_t*)0x7fff001fedf9 = t710;
    *(uint64_t*)0x7fff001fedf8 = v7128;

    // 0x142b9b9a3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7272;

    // 0x142b9b9aa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7290;

    // 0x142b9b9b5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t711;
    *(uint8_t*)0x7fff001fedd6 = t712;
    *(uint8_t*)0x7fff001fedd5 = t713;
    *(uint8_t*)0x7fff001fedd4 = t714;
    *(uint8_t*)0x7fff001fedd3 = t715;
    *(uint8_t*)0x7fff001fedd2 = t716;
    *(uint8_t*)0x7fff001fedd1 = t717;
    *(uint64_t*)0x7fff001fedd0 = v7312;

    // 0x142b9ba2b: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9ba34: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9ba76: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9ba7d: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9ba93: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9baa0: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b9baae: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t718;
    *(uint8_t*)0x7fff001fee46 = t719;
    *(uint8_t*)0x7fff001fee45 = t720;
    *(uint8_t*)0x7fff001fee44 = t721;
    *(uint8_t*)0x7fff001fee43 = t722;
    *(uint8_t*)0x7fff001fee42 = t723;
    *(uint8_t*)0x7fff001fee41 = t724;
    *(uint64_t*)0x7fff001fee40 = v7663;

    // 0x142b9bab5: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t725;
    *(uint8_t*)0x7fff001fee4e = t726;
    *(uint8_t*)0x7fff001fee4d = t727;
    *(uint8_t*)0x7fff001fee4c = t728;
    *(uint8_t*)0x7fff001fee4b = t729;
    *(uint8_t*)0x7fff001fee4a = t730;
    *(uint8_t*)0x7fff001fee49 = t731;
    *(uint64_t*)0x7fff001fee48 = v7676;

    // 0x142b9bafa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xfb;
    *(uint8_t*)0x7fff001fedae = 0xf9;
    *(uint8_t*)0x7fff001fedad = 0x33;
    *(uint8_t*)0x7fff001fedac = 0x78;
    *(uint8_t*)0x7fff001fedab = 0xdd;
    *(uint8_t*)0x7fff001fedaa = 0xcd;
    *(uint8_t*)0x7fff001feda9 = 0x91;
    *(uint64_t*)0x7fff001feda8 = v7764;

    // 0x142b9bb5a: mov qword ptr [rdx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t732;
    *(uint8_t*)0x7fff001fee76 = t733;
    *(uint8_t*)0x7fff001fee75 = t734;
    *(uint8_t*)0x7fff001fee74 = t735;
    *(uint8_t*)0x7fff001fee73 = t736;
    *(uint8_t*)0x7fff001fee72 = t737;
    *(uint8_t*)0x7fff001fee71 = t738;
    *(uint64_t*)0x7fff001fee70 = v7898;

    // 0x142b9bb91: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t739;
    *(uint8_t*)0x7fff001fedb6 = t740;
    *(uint8_t*)0x7fff001fedb5 = t741;
    *(uint8_t*)0x7fff001fedb4 = t742;
    *(uint8_t*)0x7fff001fedb3 = t743;
    *(uint8_t*)0x7fff001fedb2 = t744;
    *(uint8_t*)0x7fff001fedb1 = t745;
    *(uint64_t*)0x7fff001fedb0 = v7964;

    // 0x142b9bbce: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t746;
    *(uint8_t*)0x7fff001fedd6 = t747;
    *(uint8_t*)0x7fff001fedd5 = t748;
    *(uint8_t*)0x7fff001fedd4 = t749;
    *(uint8_t*)0x7fff001fedd3 = t750;
    *(uint8_t*)0x7fff001fedd2 = t751;
    *(uint8_t*)0x7fff001fedd1 = t752;
    *(uint64_t*)0x7fff001fedd0 = v8033;

    // 0x142b9bbe0: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8070;

    // 0x142b9bbea: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t753;
    *(uint8_t*)0x7fff001fee1e = t754;
    *(uint8_t*)0x7fff001fee1d = t755;
    *(uint8_t*)0x7fff001fee1c = t756;
    *(uint8_t*)0x7fff001fee1b = t757;
    *(uint8_t*)0x7fff001fee1a = t758;
    *(uint8_t*)0x7fff001fee19 = t759;
    *(uint64_t*)0x7fff001fee18 = v8093;

    // 0x142b9bc88: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8245;

    // 0x142b9bca7: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8280;

    // 0x142b9bcbb: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t760;
    *(uint8_t*)0x7fff001fee2e = t761;
    *(uint8_t*)0x7fff001fee2d = t762;
    *(uint8_t*)0x7fff001fee2c = t763;
    *(uint8_t*)0x7fff001fee2b = t764;
    *(uint8_t*)0x7fff001fee2a = t765;
    *(uint8_t*)0x7fff001fee29 = t766;
    *(uint64_t*)0x7fff001fee28 = v8305;

    // 0x142b9bce0: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x52;
    *(uint8_t*)0x7fff001fed96 = 0x27;
    *(uint8_t*)0x7fff001fed95 = 0x46;
    *(uint8_t*)0x7fff001fed94 = 0xa0;
    *(uint8_t*)0x7fff001fed93 = 0xfa;
    *(uint8_t*)0x7fff001fed92 = 0xb4;
    *(uint8_t*)0x7fff001fed91 = 0xbf;
    *(uint64_t*)0x7fff001fed90 = v8340;

    // 0x142b9bcfb: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t767;
    *(uint8_t*)0x7fff001fed9e = t768;
    *(uint8_t*)0x7fff001fed9d = t769;
    *(uint8_t*)0x7fff001fed9c = t770;
    *(uint8_t*)0x7fff001fed9b = t771;
    *(uint8_t*)0x7fff001fed9a = t772;
    *(uint8_t*)0x7fff001fed99 = t773;
    *(uint64_t*)0x7fff001fed98 = v8373;

    // 0x142b9bd16: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8406;

    // 0x142b9bd8b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8556;

    // 0x142b9bd9a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8581;

    // 0x142b9bdb0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8618;

    // 0x142b9bdde: mov qword ptr [rdi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8656;

    // 0x142b9bdfe: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t774;
    *(uint8_t*)0x7fff001fee96 = t775;
    *(uint8_t*)0x7fff001fee95 = t776;
    *(uint8_t*)0x7fff001fee94 = t777;
    *(uint8_t*)0x7fff001fee93 = t778;
    *(uint8_t*)0x7fff001fee92 = t779;
    *(uint8_t*)0x7fff001fee91 = t780;
    *(uint64_t*)0x7fff001fee90 = v8689;

    // 0x142b9be20: mov qword ptr [rdi + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t781;
    *(uint8_t*)0x7fff001feece = t782;
    *(uint8_t*)0x7fff001feecd = t783;
    *(uint8_t*)0x7fff001feecc = t784;
    *(uint8_t*)0x7fff001feecb = t785;
    *(uint8_t*)0x7fff001feeca = t786;
    *(uint8_t*)0x7fff001feec9 = t787;
    *(uint64_t*)0x7fff001feec8 = v8736;

    // 0x142b9be38: mov qword ptr [rdi + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t788;
    *(uint8_t*)0x7fff001fef2e = t789;
    *(uint8_t*)0x7fff001fef2d = t790;
    *(uint8_t*)0x7fff001fef2c = t791;
    *(uint8_t*)0x7fff001fef2b = t792;
    *(uint8_t*)0x7fff001fef2a = t793;
    *(uint8_t*)0x7fff001fef29 = t794;
    *(uint64_t*)0x7fff001fef28 = v8769;

    // 0x142b9be5e: mov qword ptr [rdi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t795;
    *(uint8_t*)0x7fff001fef36 = t796;
    *(uint8_t*)0x7fff001fef35 = t797;
    *(uint8_t*)0x7fff001fef34 = t798;
    *(uint8_t*)0x7fff001fef33 = t799;
    *(uint8_t*)0x7fff001fef32 = t800;
    *(uint8_t*)0x7fff001fef31 = t801;
    *(uint64_t*)0x7fff001fef30 = v8824;

    // 0x142b9be81: mov qword ptr [rdi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t802;
    *(uint8_t*)0x7fff001fef3e = t803;
    *(uint8_t*)0x7fff001fef3d = t804;
    *(uint8_t*)0x7fff001fef3c = t805;
    *(uint8_t*)0x7fff001fef3b = t806;
    *(uint8_t*)0x7fff001fef3a = t807;
    *(uint8_t*)0x7fff001fef39 = t808;
    *(uint64_t*)0x7fff001fef38 = v8855;

    // 0x142b9be96: mov qword ptr [rdi + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t809;
    *(uint8_t*)0x7fff001fef46 = t810;
    *(uint8_t*)0x7fff001fef45 = t811;
    *(uint8_t*)0x7fff001fef44 = t812;
    *(uint8_t*)0x7fff001fef43 = t813;
    *(uint8_t*)0x7fff001fef42 = t814;
    *(uint8_t*)0x7fff001fef41 = t815;
    *(uint64_t*)0x7fff001fef40 = v8886;

    // 0x142b9bee3: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t816;
    *(uint8_t*)0x7fff001fefb6 = t817;
    *(uint8_t*)0x7fff001fefb5 = t818;
    *(uint8_t*)0x7fff001fefb4 = t819;
    *(uint8_t*)0x7fff001fefb3 = t820;
    *(uint8_t*)0x7fff001fefb2 = t821;
    *(uint8_t*)0x7fff001fefb1 = t822;
    *(uint64_t*)0x7fff001fefb0 = v9001;

    // 0x142b9bf0e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t823;
    *(uint8_t*)0x7fff001fefde = t824;
    *(uint8_t*)0x7fff001fefdd = t825;
    *(uint8_t*)0x7fff001fefdc = t826;
    *(uint8_t*)0x7fff001fefdb = t827;
    *(uint8_t*)0x7fff001fefda = t828;
    *(uint8_t*)0x7fff001fefd9 = t829;
    *(uint64_t*)0x7fff001fefd8 = v9056;

    // 0x142b9bf20: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9075;

    // 0x142b9bf3c: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t830;
    *(uint8_t*)0x7fff001fefee = t831;
    *(uint8_t*)0x7fff001fefed = t832;
    *(uint8_t*)0x7fff001fefec = t833;
    *(uint8_t*)0x7fff001fefeb = t834;
    *(uint8_t*)0x7fff001fefea = t835;
    *(uint8_t*)0x7fff001fefe9 = t836;
    *(uint64_t*)0x7fff001fefe8 = v9098;

    // 0x14043ddac: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x14043ddb1;

    // 0x14043ddb9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x14043ddbd;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t837;
    *(uint8_t*)0x7fff001feff6 = t838;
    *(uint8_t*)0x7fff001feff5 = t839;
    *(uint8_t*)0x7fff001feff4 = t840;
    *(uint8_t*)0x7fff001feff3 = t841;
    *(uint8_t*)0x7fff001feff2 = t842;
    *(uint8_t*)0x7fff001feff1 = t843;
    *(uint64_t*)0x7fff001feff0 = v9235;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t844;
    *(uint8_t*)0x7fff001fefee = t845;
    *(uint8_t*)0x7fff001fefed = t846;
    *(uint8_t*)0x7fff001fefec = t847;
    *(uint8_t*)0x7fff001fefeb = t848;
    *(uint8_t*)0x7fff001fefea = t849;
    *(uint8_t*)0x7fff001fefe9 = t850;
    *(uint64_t*)0x7fff001fefe8 = v9243;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t851;
    *(uint8_t*)0x7fff001fefe6 = t852;
    *(uint8_t*)0x7fff001fefe5 = t853;
    *(uint8_t*)0x7fff001fefe4 = t854;
    *(uint8_t*)0x7fff001fefe3 = t855;
    *(uint8_t*)0x7fff001fefe2 = t856;
    *(uint8_t*)0x7fff001fefe1 = t857;
    *(uint64_t*)0x7fff001fefe0 = v9275;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t858;
    *(uint8_t*)0x7fff001fefde = t859;
    *(uint8_t*)0x7fff001fefdd = t860;
    *(uint8_t*)0x7fff001fefdc = t861;
    *(uint8_t*)0x7fff001fefdb = t862;
    *(uint8_t*)0x7fff001fefda = t863;
    *(uint8_t*)0x7fff001fefd9 = t864;
    *(uint64_t*)0x7fff001fefd8 = v9273;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x1b7 = t865;
    *(uint8_t*)0x1b6 = t866;
    *(uint8_t*)0x1b5 = t867;
    *(uint8_t*)0x1b4 = t868;
    *(uint8_t*)0x1b3 = t869;
    *(uint8_t*)0x1b2 = t870;
    *(uint8_t*)0x1b1 = t871;
    *(uint64_t*)0x1b0 = v9229;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x900d979bcce0e8ab: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t872;
    *(uint8_t*)0x900d979bcce0e8ab = t872;

    // 0x900d979bcce0e8ad: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t873;
    *(uint8_t*)0x900d979bcce0e8ab = t873;

    // 0x900d979bcce0e8af: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t874;
    *(uint8_t*)0x900d979bcce0e8ab = t874;

    // 0x900d979bcce0e8b1: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t875;
    *(uint8_t*)0x900d979bcce0e8ab = t875;

    // 0x900d979bcce0e8b3: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t876;
    *(uint8_t*)0x900d979bcce0e8ab = t876;

    // 0x900d979bcce0e8b5: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t877;
    *(uint8_t*)0x900d979bcce0e8ab = t877;

    // 0x900d979bcce0e8b7: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t878;
    *(uint8_t*)0x900d979bcce0e8ab = t878;

    // 0x900d979bcce0e8b9: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t879;
    *(uint8_t*)0x900d979bcce0e8ab = t879;

    // 0x900d979bcce0e8bb: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t880;
    *(uint8_t*)0x900d979bcce0e8ab = t880;

    // 0x900d979bcce0e8bd: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t881;
    *(uint8_t*)0x900d979bcce0e8ab = t881;

    // 0x900d979bcce0e8bf: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t882;
    *(uint8_t*)0x900d979bcce0e8ab = t882;

    // 0x900d979bcce0e8c1: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t883;
    *(uint8_t*)0x900d979bcce0e8ab = t883;

    // 0x900d979bcce0e8c3: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t884;
    *(uint8_t*)0x900d979bcce0e8ab = t884;

    // 0x900d979bcce0e8c5: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t885;
    *(uint8_t*)0x900d979bcce0e8ab = t885;

    // 0x900d979bcce0e8c7: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t886;
    *(uint8_t*)0x900d979bcce0e8ab = t886;

    // 0x900d979bcce0e8c9: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t887;
    *(uint8_t*)0x900d979bcce0e8ab = t887;

    // 0x900d979bcce0e8cb: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t888;
    *(uint8_t*)0x900d979bcce0e8ab = t888;

    // 0x900d979bcce0e8cd: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t889;
    *(uint8_t*)0x900d979bcce0e8ab = t889;

    // 0x900d979bcce0e8cf: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t890;
    *(uint8_t*)0x900d979bcce0e8ab = t890;

    // 0x900d979bcce0e8d1: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t891;
    *(uint8_t*)0x900d979bcce0e8ab = t891;

    // 0x900d979bcce0e8d3: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t892;
    *(uint8_t*)0x900d979bcce0e8ab = t892;

    // 0x900d979bcce0e8d5: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t893;
    *(uint8_t*)0x900d979bcce0e8ab = t893;

    // 0x900d979bcce0e8d7: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t894;
    *(uint8_t*)0x900d979bcce0e8ab = t894;

    // 0x900d979bcce0e8d9: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t895;
    *(uint8_t*)0x900d979bcce0e8ab = t895;

    // 0x900d979bcce0e8db: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t896;
    *(uint8_t*)0x900d979bcce0e8ab = t896;

    // 0x900d979bcce0e8dd: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t897;
    *(uint8_t*)0x900d979bcce0e8ab = t897;

    // 0x900d979bcce0e8df: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t898;
    *(uint8_t*)0x900d979bcce0e8ab = t898;

    // 0x900d979bcce0e8e1: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t899;
    *(uint8_t*)0x900d979bcce0e8ab = t899;

    // 0x900d979bcce0e8e3: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t900;
    *(uint8_t*)0x900d979bcce0e8ab = t900;

    // 0x900d979bcce0e8e5: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t901;
    *(uint8_t*)0x900d979bcce0e8ab = t901;

    // 0x900d979bcce0e8e7: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t902;
    *(uint8_t*)0x900d979bcce0e8ab = t902;

    // 0x900d979bcce0e8e9: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t903;
    *(uint8_t*)0x900d979bcce0e8ab = t903;

    // 0x900d979bcce0e8eb: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t904;
    *(uint8_t*)0x900d979bcce0e8ab = t904;

    // 0x900d979bcce0e8ed: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t905;
    *(uint8_t*)0x900d979bcce0e8ab = t905;

    // 0x900d979bcce0e8ef: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t906;
    *(uint8_t*)0x900d979bcce0e8ab = t906;

    // 0x900d979bcce0e8f1: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t907;
    *(uint8_t*)0x900d979bcce0e8ab = t907;

    // 0x900d979bcce0e8f3: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t908;
    *(uint8_t*)0x900d979bcce0e8ab = t908;

    // 0x900d979bcce0e8f5: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t909;
    *(uint8_t*)0x900d979bcce0e8ab = t909;

    // 0x900d979bcce0e8f7: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t910;
    *(uint8_t*)0x900d979bcce0e8ab = t910;

    // 0x900d979bcce0e8f9: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t911;
    *(uint8_t*)0x900d979bcce0e8ab = t911;

    // 0x900d979bcce0e8fb: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t912;
    *(uint8_t*)0x900d979bcce0e8ab = t912;

    // 0x900d979bcce0e8fd: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t913;
    *(uint8_t*)0x900d979bcce0e8ab = t913;

    // 0x900d979bcce0e8ff: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t914;
    *(uint8_t*)0x900d979bcce0e8ab = t914;
```
