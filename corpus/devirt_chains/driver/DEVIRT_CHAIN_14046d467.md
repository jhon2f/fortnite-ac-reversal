# Devirtualized pseudocode — chain driver_14046d467

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046d467` |
| seed | `0x9fa84261fcac0b9e` |
| insns_emulated | `1720` |
| expected_insns | `1659` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403ae24d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1512 |
| raw mem_writes | 1841 |
| stmts after lifting | 3353 |
| constant-only writes before fold | 1539 |
| constant-only writes after fold  | 1539 |
| byte-stores coalesced | 186 |
| stmts killed by DCE | 1202 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2050), 0x0)
    t2 = (v3459 ^ v3457)
    t3 = (v3461 * v3457)
    t4 = (v3472 >> 0x3c)
    t5 = (v3481 >> 0x20)
    t6 = (v3483 >> (zext<64>(extract<7:0>(v3474)) & 0x3f))
    t7 = (v3490 ^ v3468)
    t8 = (v3508 * v3457)
    t9 = (v3521 ^ v3519)
   t10 = (v3523 * v3519)
   t11 = (v3534 >> 0x3c)
   t12 = (v3543 >> 0x20)
   t13 = (v3545 >> (zext<64>(extract<7:0>(v3536)) & 0x3f))
   t14 = (v3552 ^ v3530)
   t15 = (v3559 * v3519)
   t16 = (v3515 ^ v3566)
   t17 = (v3579 ^ v3577)
   t18 = (v3581 * v3577)
   t19 = (v3592 >> 0x3c)
   t20 = (v3601 >> 0x20)
   t21 = (v3603 >> (zext<64>(extract<7:0>(v3594)) & 0x3f))
   t22 = (v3617 ^ v3570)
   t23 = (v3610 ^ v3588)
   t24 = (v3626 * v3577)
   t25 = (v3633 ^ v3566)
   t26 = (v3644 ^ v3637)
   t27 = (v3646 | v3619)
   t28 = concat(extract<63:8>(v3708), ((v3713 == 1) ? 0x1 : 0x0))
   t29 = (v3719 ^ v3717)
   t30 = (v3721 * v3717)
   t31 = (v3732 >> 0x3c)
   t32 = (v3741 >> 0x20)
   t33 = (v3743 >> (zext<64>(extract<7:0>(v3734)) & 0x3f))
   t34 = (v3750 ^ v3728)
   t35 = (v3757 * v3717)
   t36 = (v3764 ^ v3566)
   t37 = concat(0x0, ((v3797 == 1) ? 0x1 : 0x0))
   t38 = (v3805 ^ v3803)
   t39 = (v3807 * v3803)
   t40 = (v3818 >> 0x3c)
   t41 = (v3827 >> 0x20)
   t42 = (v3829 >> (zext<64>(extract<7:0>(v3820)) & 0x3f))
   t43 = (v3836 ^ v3814)
   t44 = (v3863 * v3803)
   t45 = (v3870 ^ v3566)
   t46 = (v3902 + v3874)
   t47 = (v3946 ^ v3944)
   t48 = (v3948 * v3944)
   t49 = (v3959 >> 0x3c)
   t50 = (v3968 >> 0x20)
   t51 = (v3970 >> (zext<64>(extract<7:0>(v3961)) & 0x3f))
   t52 = (v3977 ^ v3955)
   t53 = (v3993 ^ v3991)
   t54 = (v3995 * v3991)
   t55 = (v4006 >> 0x3c)
   t56 = (v4015 >> 0x20)
   t57 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t58 = (v3984 * v3944)
   t59 = (v4024 ^ v4002)
   t60 = (v4035 * v3991)
   t61 = (v4042 ^ v4031)
   t62 = (v4055 ^ v4053)
   t63 = (v4057 * v4053)
   t64 = (v4068 >> 0x3c)
   t65 = (v4077 >> 0x20)
   t66 = (v4079 >> (zext<64>(extract<7:0>(v4070)) & 0x3f))
   t67 = (v4093 ^ v4046)
   t68 = (v4086 ^ v4064)
   t69 = (v4102 * v4053)
   t70 = (v4109 ^ v4031)
   t71 = (v4120 ^ v4113)
   t72 = (v4122 | v4095)
   t73 = concat(0xd927fc, ((v4171 == 1) ? 0x1 : 0x0))
   t74 = (v4177 ^ v4175)
   t75 = (v4179 * v4175)
   t76 = (v4190 >> 0x3c)
   t77 = (v4199 >> 0x20)
   t78 = (v4201 >> (zext<64>(extract<7:0>(v4192)) & 0x3f))
   t79 = (v4208 ^ v4186)
   t80 = (v4215 * v4175)
   t81 = (v4222 ^ v4031)
   t82 = concat(0x0, ((v4255 == 1) ? 0x1 : 0x0))
   t83 = (v3383 ^ v4259)
   t84 = (v4261 * v4259)
   t85 = (v4272 >> 0x3c)
   t86 = (v4281 >> 0x20)
   t87 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t88 = (v4290 ^ v4268)
   t89 = (v4306 * v4259)
   t90 = (v4313 ^ v4031)
   t91 = (v4348 + v4340)
   t92 = (v4464 + v4317)
   t93 = (v4502 + v4494)
   t94 = (v4805 + v3874)
   t95 = (v5600 ^ v5598)
   t96 = (v5602 * v5598)
   t97 = (v5613 >> 0x3c)
   t98 = (v5622 >> 0x20)
   t99 = (v5624 >> (zext<64>(extract<7:0>(v5615)) & 0x3f))
  t100 = (v5631 ^ v5609)
  t101 = (v5649 * v5598)
  t102 = (v5662 ^ v5660)
  t103 = (v5664 * v5660)
  t104 = (v5675 >> 0x3c)
  t105 = (v5684 >> 0x20)
  t106 = (v5686 >> (zext<64>(extract<7:0>(v5677)) & 0x3f))
  t107 = (v5693 ^ v5671)
  t108 = (v5700 * v5660)
  t109 = (v5656 ^ v5707)
  t110 = (v5720 ^ v5718)
  t111 = (v5722 * v5718)
  t112 = (v5733 >> 0x3c)
  t113 = (v5742 >> 0x20)
  t114 = (v5744 >> (zext<64>(extract<7:0>(v5735)) & 0x3f))
  t115 = (v5758 ^ v5711)
  t116 = (v5751 ^ v5729)
  t117 = (v5767 * v5718)
  t118 = (v5774 ^ v5707)
  t119 = (v5785 ^ v5778)
  t120 = (v5787 | v5760)
  t121 = concat(extract<63:8>(v5849), ((v5854 == 1) ? 0x1 : 0x0))
  t122 = (v5860 ^ v5858)
  t123 = (v5862 * v5858)
  t124 = (v5873 >> 0x3c)
  t125 = (v5882 >> 0x20)
  t126 = (v5884 >> (zext<64>(extract<7:0>(v5875)) & 0x3f))
  t127 = (v5891 ^ v5869)
  t128 = (v5898 * v5858)
  t129 = concat(0x0, (0x1 & ((v5854 == 1) ? 0x1 : 0x0)))
  t130 = (v5905 ^ v5707)
  t131 = concat(0x0, ((v5938 == 1) ? 0x1 : 0x0))
  t132 = (v5946 ^ v5944)
  t133 = (v5948 * v5944)
  t134 = (v5959 >> 0x3c)
  t135 = (v5968 >> 0x20)
  t136 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
  t137 = zext<?>(v5985)
  t138 = zext<?>(v5988)
  t139 = (v5977 ^ v5955)
  t140 = (v6007 * v5944)
  t141 = (v6014 ^ v5707)
  t142 = (v6046 + v6018)
  t143 = (v6048 + v6038)
  t144 = (v6056 * v5989)
  t145 = (v6068 - v6064)
  t146 = (v6078 + v6070)
  t147 = (v6090 ^ v6088)
  t148 = (v6092 * v6088)
  t149 = (v6103 >> 0x3c)
  t150 = (v6112 >> 0x20)
  t151 = (v6114 >> (zext<64>(extract<7:0>(v6105)) & 0x3f))
  t152 = (v6121 ^ v6099)
  t153 = (v6137 ^ v6135)
  t154 = (v6139 * v6135)
  t155 = (v6150 >> 0x3c)
  t156 = (v6159 >> 0x20)
  t157 = (v6161 >> (zext<64>(extract<7:0>(v6152)) & 0x3f))
  t158 = (v6128 * v6088)
  t159 = (v6168 ^ v6146)
  t160 = (v6179 * v6135)
  t161 = (v6186 ^ v6175)
  t162 = (v6199 ^ v6197)
  t163 = (v6201 * v6197)
  t164 = (v6212 >> 0x3c)
  t165 = (v6221 >> 0x20)
  t166 = (v6223 >> (zext<64>(extract<7:0>(v6214)) & 0x3f))
  t167 = (v6237 ^ v6190)
  t168 = (v6230 ^ v6208)
  t169 = (v6246 * v6197)
  t170 = (v6253 ^ v6175)
  t171 = (v6264 ^ v6257)
  t172 = (v6273 + v6064)
  t173 = concat(extract<63:8>(v5989), 0x0)
  t174 = (v6266 | v6239)
  t175 = concat(0x80c4c, ((v6315 == 1) ? 0x1 : 0x0))
  t176 = (v6321 ^ v6319)
  t177 = (v6323 * v6319)
  t178 = (v6334 >> 0x3c)
  t179 = (v6343 >> 0x20)
  t180 = (v6345 >> (zext<64>(extract<7:0>(v6336)) & 0x3f))
  t181 = (v6352 ^ v6330)
  t182 = (v6359 * v6319)
  t183 = (v6366 ^ v6175)
  t184 = concat(0x0, ((v6399 == 1) ? 0x1 : 0x0))
  t185 = (v5524 ^ v6403)
  t186 = (v6405 * v6403)
  t187 = (v6416 >> 0x3c)
  t188 = (v6425 >> 0x20)
  t189 = (v6427 >> (zext<64>(extract<7:0>(v6418)) & 0x3f))
  t190 = (v6434 ^ v6412)
  t191 = (v6450 * v6403)
  t192 = (v6457 ^ v6175)
  t193 = (v6038 + v6461)
  t194 = (v6468 - v6064)
  t195 = (v6492 + v6484)
  t196 = (v5796 | v5989)
  t197 = (v6535 * v6522)
  t198 = (v6541 * v6537)
  t199 = (v6543 + v6524)
  t200 = (v6608 + v6461)
  t201 = (v6646 + v6638)
  t202 = (v6675 * v6537)
  t203 = (v6677 + v6671)
  t204 = (v6735 * v6528)
  t205 = (v6747 * v6528)
  t206 = (v6755 * v6528)
  t207 = (v6845 - v6743)
  t208 = (v6861 + v6853)
  t209 = (v6743 + v5813)
  t210 = (v6879 + v6871)
  t211 = (v6949 + v6018)
  t212 = (v6951 * v5989)
  t213 = (v6967 + v6959)
  t214 = (v6994 + v6763)
  t215 = (v6749 + v5526)
  t216 = (v7016 + v6506)
  t217 = (v6963 + v7024)
  t218 = (v7032 + 0x8e1c2)
  t219 = zext<?>(v7080)
  t220 = zext<?>(v7141)
  t221 = zext<?>(v7202)
  t222 = zext<?>(v7293)
  t223 = zext<?>(v7354)
  t224 = zext<?>(v7385)
  t225 = zext<?>(v7416)
  t226 = zext<?>(v7537)
  t227 = zext<?>(v7598)
  t228 = zext<?>(v7689)
  t229 = zext<?>(v7750)
  t230 = zext<?>(v7841)
  t231 = (v7894 + v7892)
  t232 = (v7915 + v7892)
  t233 = (v7896 + 0x140003dc3)
  t234 = (v7944 + v7936)
  t235 = concat(0x0, (((~(v8058) & ~(v8062)) == 1) ? 0x1 : 0x0))
  t236 = (v8070 - v8068)
  t237 = (v8093 ^ v8045)
  t238 = (v8095 + v8085)
  t239 = (v8110 + v8102)
  t240 = (v8112 * v8066)
  t241 = (v8165 ^ v8045)
  t242 = (v8174 + v8167)
  t243 = (v8184 ^ v8045)
  t244 = (v8085 + v8186)
  t245 = (v8193 + v8195)
  t246 = (v8197 * v8137)
  t247 = (v8231 ^ v8045)
  t248 = (v8242 + v8233)
  t249 = (v8258 + v8250)
  t250 = (v8195 + v8072)
  t251 = (v8268 + v8186)
  t252 = (v8260 * v8137)
  t253 = concat(0x0, (((~(v8337) & ~(v8341)) == 1) ? 0x1 : 0x0))
  t254 = (v8356 ^ v8045)
  t255 = (v8358 + v8085)
  t256 = (v8373 + v8365)
  t257 = (v8385 ^ v8383)
  t258 = (v8387 * v8383)
  t259 = (v8398 >> 0x3c)
  t260 = (v8407 >> 0x20)
  t261 = (v8409 >> (zext<64>(extract<7:0>(v8400)) & 0x3f))
  t262 = (v8425 ^ v8423)
  t263 = (v8427 * v8423)
  t264 = (v8438 >> 0x3c)
  t265 = (v8447 >> 0x20)
  t266 = (v8449 >> (zext<64>(extract<7:0>(v8440)) & 0x3f))
  t267 = (v8416 ^ v8394)
  t268 = (v8463 * v8383)
  t269 = (v8456 ^ v8434)
  t270 = (v8474 * v8423)
  t271 = (v8481 ^ v8470)
  t272 = (v8492 ^ v8485)
  t273 = (v8503 ^ v8501)
  t274 = (v8505 * v8501)
  t275 = (v8516 >> 0x3c)
  t276 = (v8525 >> 0x20)
  t277 = (v8527 >> (zext<64>(extract<7:0>(v8518)) & 0x3f))
  t278 = (v8534 ^ v8512)
  t279 = (v8541 * v8501)
  t280 = (v8548 ^ v8470)
  t281 = (v8570 ^ v8552)
  t282 = (v8375 * v8343)
  t283 = (v8310 + v8579)
  t284 = (v8602 - v8017)
  t285 = (v8604 + 0x50)
  t286 = (v8572 | v8494)
  t287 = concat(0x0, ((v8632 == 1) ? 0x1 : 0x0))
  t288 = (v8638 ^ v8636)
  t289 = (v8640 * v8636)
  t290 = (v8651 >> 0x3c)
  t291 = (v8660 >> 0x20)
  t292 = (v8662 >> (zext<64>(extract<7:0>(v8653)) & 0x3f))
  t293 = (v8669 ^ v8647)
  t294 = (v8676 * v8636)
  t295 = (v8683 ^ v8470)
  t296 = concat(0x0, ((v8702 == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v8708)
  t298 = (v8085 - v8579)
  t299 = (v8612 * v8709)
  t300 = (v8727 + v8735)
  t301 = (v8739 + 0xffffffffffffffb0)
  t302 = (v8755 ^ v8045)
  t303 = (v8764 ^ v8045)
  t304 = (v8766 - v8757)
  t305 = (v8781 + v8773)
  t306 = (v8757 + v8019)
  t307 = (v8799 + v8791)
  t308 = (v8783 * v8809)
  t309 = (v8801 + v8811)
  t310 = (v8838 ^ v8834)
  t311 = (v8840 * v8834)
  t312 = (v8851 >> 0x3c)
  t313 = (v8860 >> 0x20)
  t314 = (v8862 >> (zext<64>(extract<7:0>(v8853)) & 0x3f))
  t315 = (v8869 ^ v8847)
  t316 = (v8885 ^ v8883)
  t317 = (v8887 * v8883)
  t318 = (v8898 >> 0x3c)
  t319 = (v8907 >> 0x20)
  t320 = (v8909 >> (zext<64>(extract<7:0>(v8900)) & 0x3f))
  t321 = (v8876 * v8834)
  t322 = (v8916 ^ v8894)
  t323 = (v8927 * v8883)
  t324 = (v8934 ^ v8923)
  t325 = (v8947 ^ v8945)
  t326 = (v8949 * v8945)
  t327 = (v8960 >> 0x3c)
  t328 = (v8969 >> 0x20)
  t329 = (v8971 >> (zext<64>(extract<7:0>(v8962)) & 0x3f))
  t330 = (v8985 + v8938)
  t331 = (v8978 ^ v8956)
  t332 = (v8995 * v8945)
  t333 = (v9002 ^ v8923)
  t334 = (v9013 ^ v9006)
  t335 = (v9024 ^ v9022)
  t336 = (v9026 * v9022)
  t337 = (v9037 >> 0x3c)
  t338 = (v9046 >> 0x20)
  t339 = (v9048 >> (zext<64>(extract<7:0>(v9039)) & 0x3f))
  t340 = (v9055 ^ v9033)
  t341 = (v9062 * v9022)
  t342 = (v9069 ^ v8923)
  t343 = (v9080 ^ v9073)
  t344 = (v8747 * v8809)
  t345 = (v9082 | v9015)
  t346 = concat(0x0, ((v9116 == 1) ? 0x1 : 0x0))
  t347 = (v9122 ^ v9120)
  t348 = (v9124 * v9120)
  t349 = (v9135 >> 0x3c)
  t350 = (v9144 >> 0x20)
  t351 = (v9146 >> (zext<64>(extract<7:0>(v9137)) & 0x3f))
  t352 = (v9153 ^ v9131)
  t353 = (v9160 * v9120)
  t354 = (v9167 ^ v8923)
  t355 = concat(0x0, ((v9193 == 1) ? 0x1 : 0x0))
  t356 = (v9201 ^ v9197)
  t357 = (v9203 * v9197)
  t358 = (v9214 >> 0x3c)
  t359 = (v9223 >> 0x20)
  t360 = (v9225 >> (zext<64>(extract<7:0>(v9216)) & 0x3f))
  t361 = zext<?>(v9239)
  t362 = (v9240 * v8987)
  t363 = (v9232 ^ v9210)
  t364 = (v9251 * v9197)
  t365 = (v9264 ^ v9262)
  t366 = (v9266 * v9262)
  t367 = (v9277 >> 0x3c)
  t368 = (v9286 >> 0x20)
  t369 = (v9288 >> (zext<64>(extract<7:0>(v9279)) & 0x3f))
  t370 = (v9295 ^ v9273)
  t371 = (v9302 * v9262)
  t372 = (v9309 ^ v9258)
  t373 = (v9322 ^ v9320)
  t374 = (v9324 * v9320)
  t375 = (v9335 >> 0x3c)
  t376 = (v9344 >> 0x20)
  t377 = (v9346 >> (zext<64>(extract<7:0>(v9337)) & 0x3f))
  t378 = (v9360 ^ v9313)
  t379 = (v9353 ^ v9331)
  t380 = (v9380 * v9320)
  t381 = (v9387 ^ v9258)
  t382 = (v9398 ^ v9391)
  t383 = zext<?>(v9431)
  t384 = zext<?>(v9436)
  t385 = (v9455 - v9247)
  t386 = (v9457 + 0xbf216)
  t387 = (v9465 * v9437)
  t388 = (v9477 | v9407)
  t389 = concat(extract<63:8>(v9479), ((v9484 == 1) ? 0x1 : 0x0))
  t390 = (v9490 ^ v9488)
  t391 = (v9492 * v9488)
  t392 = (v9503 >> 0x3c)
  t393 = (v9523 >> 0x20)
  t394 = (v9525 >> (zext<64>(extract<7:0>(v9505)) & 0x3f))
  t395 = (v9532 ^ v9499)
  t396 = (v9539 * v9488)
  t397 = concat(0x0, ((((~(v8337) & ~(v8341)) == 1) ? 0x1 : 0x0) & ((v9484 == 1) ? 0x1 : 0x0)))
  t398 = (v9546 ^ v9258)
  t399 = (v9566 ^ v9559)
  t400 = concat(0x0, ((v9573 == 1) ? 0x1 : 0x0))
  t401 = zext<?>(v9591)
  t402 = zext<?>(v9594)
  t403 = (v9617 ^ v9615)
  t404 = (v9619 * v9615)
  t405 = (v9630 >> 0x3c)
  t406 = (v9639 >> 0x20)
  t407 = (v9641 >> (zext<64>(extract<7:0>(v9632)) & 0x3f))
  t408 = (v9648 ^ v9626)
  t409 = (v9655 * v9615)
  t410 = (v9662 ^ v9258)
  t411 = (v9473 + v9247)
  t412 = (v9666 - v9673)
  t413 = (v9691 ^ v9689)
  t414 = (v9693 * v9689)
  t415 = (v9704 >> 0x3c)
  t416 = (v9713 >> 0x20)
  t417 = (v9715 >> (zext<64>(extract<7:0>(v9706)) & 0x3f))
  t418 = (v9729 + v9681)
  t419 = (v9722 ^ v9700)
  t420 = (v9739 * v9689)
  t421 = (v9752 ^ v9750)
  t422 = (v9754 * v9750)
  t423 = (v9765 >> 0x3c)
  t424 = (v9774 >> 0x20)
  t425 = (v9776 >> (zext<64>(extract<7:0>(v9767)) & 0x3f))
  t426 = (v9783 ^ v9761)
  t427 = (v9790 * v9750)
  t428 = (v9797 ^ v9746)
  t429 = (v9810 ^ v9808)
  t430 = (v9812 * v9808)
  t431 = (v9823 >> 0x3c)
  t432 = (v9832 >> 0x20)
  t433 = (v9834 >> (zext<64>(extract<7:0>(v9825)) & 0x3f))
  t434 = (v9848 ^ v9801)
  t435 = (v9841 ^ v9819)
  t436 = (v9857 * v9808)
  t437 = (v9864 ^ v9746)
  t438 = (v9875 ^ v9868)
  t439 = (v9731 * v9602)
  t440 = zext<?>(v9888)
  t441 = concat(extract<63:8>(v9889), (extract<7:0>(v8045) & (((~(v8058) & ~(v8062)) == 1) ? 0x1 : 0x0)))
  t442 = (v9673 + v9884)
  t443 = (v9902 - v9900)
  t444 = zext<?>(v9913)
  t445 = (v9904 * v9914)
  t446 = (v9877 | v9850)
  t447 = concat(extract<63:8>(v9931), ((v9936 == 1) ? 0x1 : 0x0))
  t448 = (v9942 ^ v9940)
  t449 = (v9944 * v9940)
  t450 = (v9955 >> 0x3c)
  t451 = (v9964 >> 0x20)
  t452 = (v9966 >> (zext<64>(extract<7:0>(v9957)) & 0x3f))
  t453 = (v9973 ^ v9951)
  t454 = (v9997 * v9940)
  t455 = concat(extract<63:8>(v9931), (((v9936 == 1) ? 0x1 : 0x0) & (((~(v8058) & ~(v8062)) == 1) ? 0x1 : 0x0)))
  t456 = (v10004 ^ v9746)
  t457 = concat(0x0, ((v10030 == 1) ? 0x1 : 0x0))
  t458 = zext<?>(v10037)
  t459 = zext<?>(v10040)
  t460 = (v10063 ^ v10050)
  t461 = (v10065 * v10050)
  t462 = (v10076 >> 0x3c)
  t463 = (v10085 >> 0x20)
  t464 = (v10087 >> (zext<64>(extract<7:0>(v10078)) & 0x3f))
  t465 = (v10094 ^ v10072)
  t466 = (v10101 * v10050)
  t467 = (v10108 ^ v9746)
  t468 = (v10130 - v9673)
  t469 = (v10132 - v9884)
  t470 = (v10140 - v9927)
  t471 = (v10156 + v10148)
  t472 = (v8139 ^ v10166)
  t473 = (v10168 * v10166)
  t474 = (v10179 >> 0x3c)
  t475 = (v10188 >> 0x20)
  t476 = (v10190 >> (zext<64>(extract<7:0>(v10181)) & 0x3f))
  t477 = zext<?>(v10206)
  t478 = (v10197 ^ v10175)
  t479 = (v10214 * v10166)
  t480 = (v10221 ^ v8470)
  t481 = (v10232 - v9673)
  t482 = (v10234 - v9884)
  t483 = (v10158 * v10048)
  t484 = (v10242 - v9927)
  t485 = (v10254 - v10250)
  t486 = (v10270 + v10262)
  t487 = (v9900 + v7978)
  t488 = (v10280 + v9927)
  t489 = (v10288 + v10250)
  t490 = (v10304 + v10296)
  t491 = (v10272 * v10207)
  t492 = (v10306 + v10314)
  t493 = (v10348 ^ v10350)
  t494 = (v10352 - v10359)
  t495 = (v10369 + v10361)
  t496 = (v10379 | v9437)
  t497 = (v10371 * v10381)
  t498 = (v10405 ^ v10350)
  t499 = (v10407 - v10359)
  t500 = (v10414 - v10388)
  t501 = (v10430 + v10422)
  t502 = (v10432 * v10440)
  t503 = (v10442 + v10388)
  t504 = (v10359 + v10446)
  t505 = (v10462 | v10207)
  t506 = -(v10446)
  t507 = (v10482 * v10475)
  t508 = (v10490 + v10454)
  t509 = (v10515 - v10517)
  t510 = (v10527 * v10519)
  t511 = (v10535 - v10517)
  t512 = (v10517 + v10529)
  t513 = (v10537 - v10529)
  t514 = (v10519 - v10529)
  t515 = (v10553 * v10440)
  t516 = (v10545 + v10569)
  t517 = (v10561 - v10569)
  t518 = (v10591 ^ v10589)
  t519 = (v10593 * v10589)
  t520 = (v10604 >> 0x3c)
  t521 = (v10613 >> 0x20)
  t522 = (v10615 >> (zext<64>(extract<7:0>(v10606)) & 0x3f))
  t523 = (v10581 * v10494)
  t524 = (v10629 + v10573)
  t525 = (v10622 ^ v10600)
  t526 = (v10641 * v10589)
  t527 = (v10654 ^ v10652)
  t528 = (v10656 * v10652)
  t529 = (v10667 >> 0x3c)
  t530 = (v10676 >> 0x20)
  t531 = (v10678 >> (zext<64>(extract<7:0>(v10669)) & 0x3f))
  t532 = (v10685 ^ v10663)
  t533 = (v10692 * v10652)
  t534 = (v10699 ^ v10648)
  t535 = (v10710 ^ v10703)
  t536 = (v10719 + v10712)
  t537 = (v10729 * v10731)
  t538 = (v10737 * v10733)
  t539 = (v10733 * v10743)
  t540 = (v10745 + v10731)
  t541 = (v10739 - v10731)
  t542 = (v10767 & v10765)
  t543 = (v10721 + v10731)
  t544 = (v10776 & v10765)
  t545 = (v10785 >> 0x28)
  t546 = (v10721 >> 0x28)
  t547 = zext<?>(v10809)
  t548 = (v10810 << 0x28)
  t549 = (v10818 | v10778)
  t550 = (v10832 * v10825)
  t551 = (v10839 + v10757)
  t552 = (v10843 * v10851)
  t553 = (v10853 + v10749)
  t554 = (v10869 * v9914)
  t555 = -(v10877)
  t556 = (v10889 * v10048)
  t557 = (v10897 + v10881)
  t558 = (v10909 ^ v10703)
  t559 = (v10918 + v10911)
  t560 = (v10928 & v10765)
  t561 = (v10731 + v10920)
  t562 = (v10937 & v10765)
  t563 = (v10920 >> 0x28)
  t564 = zext<?>(v10967)
  t565 = (v10968 << 0x28)
  t566 = (v10976 | v10945)
  t567 = (v10990 * v10983)
  t568 = (v10997 - v10901)
  t569 = (v11001 * v10851)
  t570 = (v11009 + v10901)
  t571 = (v11021 | v9362)
  t572 = zext<?>(v11032)
  t573 = concat(extract<63:8>(v11033), ~(extract<7:0>(v11030)))
  t574 = (v11039 - v11037)
  t575 = concat(extract<63:8>(v10749), ((v8316 == 1) ? 0x1 : 0x0))
  t576 = concat(extract<63:8>(v11033), (~(extract<7:0>(v11030)) | ((v8316 == 1) ? 0x1 : 0x0)))
  t577 = (v11023 | v9400)
  t578 = concat(extract<63:8>(v11067), ((v11063 == 0) ? 0x1 : 0x0))
  t579 = (v11126 * v11128)
  t580 = (v11128 * v11134)
  t581 = (v11140 + v11136)
  t582 = (v11142 * v11150)
  t583 = (v11136 - v11152)
  t584 = (v11166 + v11164)
  t585 = (v11168 * v11176)
  t586 = (v11176 | v11150)
  t587 = concat(extract<63:8>(v11067), (((v11063 == 0) ? 0x1 : 0x0) | ((v8316 == 1) ? 0x1 : 0x0)))
  t588 = concat(extract<63:8>(v11067), ((((v11063 == 0) ? 0x1 : 0x0) | ((v8316 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v11030)) | ((v8316 == 1) ? 0x1 : 0x0))))
  t589 = zext<?>(v11204)
  t590 = (v11182 | v11205)
  t591 = (v11207 * v11041)
  t592 = (v11214 + v11037)
  t593 = (v10225 - v11237)
  t594 = (v11247 + v11239)
  t595 = (v11249 * v10207)
  t596 = (v11237 + v7978)
  t597 = (v11271 + v11269)
  t598 = (v11273 + v11257)
  t599 = (v11130 + v8019)
  t600 = (v11300 + v11152)
  t601 = (v11308 + v11178)
  t602 = (v11324 + v11316)
  t603 = (v11326 + v10329)
  t604 = extract<63:56>(v2048)
  t605 = extract<55:48>(v2048)
  t606 = extract<47:40>(v2048)
  t607 = extract<39:32>(v2048)
  t608 = extract<31:24>(v2048)
  t609 = extract<23:16>(v2048)
  t610 = extract<15:8>(v2048)
  t611 = extract<63:56>(v2050)
  t612 = extract<55:48>(v2050)
  t613 = extract<47:40>(v2050)
  t614 = extract<39:32>(v2050)
  t615 = extract<31:24>(v2050)
  t616 = extract<23:16>(v2050)
  t617 = extract<15:8>(v2050)
  t618 = extract<63:56>(v2054)
  t619 = extract<55:48>(v2054)
  t620 = extract<47:40>(v2054)
  t621 = extract<39:32>(v2054)
  t622 = extract<31:24>(v2054)
  t623 = extract<23:16>(v2054)
  t624 = extract<15:8>(v2054)
  t625 = extract<63:56>(v2058)
  t626 = extract<55:48>(v2058)
  t627 = extract<47:40>(v2058)
  t628 = extract<39:32>(v2058)
  t629 = extract<31:24>(v2058)
  t630 = extract<23:16>(v2058)
  t631 = extract<15:8>(v2058)
  t632 = extract<63:56>(v2056)
  t633 = extract<55:48>(v2056)
  t634 = extract<47:40>(v2056)
  t635 = extract<39:32>(v2056)
  t636 = extract<31:24>(v2056)
  t637 = extract<23:16>(v2056)
  t638 = extract<15:8>(v2056)
  t639 = extract<63:56>(v2051)
  t640 = extract<55:48>(v2051)
  t641 = extract<47:40>(v2051)
  t642 = extract<39:32>(v2051)
  t643 = extract<31:24>(v2051)
  t644 = extract<23:16>(v2051)
  t645 = extract<15:8>(v2051)
  t646 = extract<63:56>(v2053)
  t647 = extract<55:48>(v2053)
  t648 = extract<47:40>(v2053)
  t649 = extract<39:32>(v2053)
  t650 = extract<31:24>(v2053)
  t651 = extract<23:16>(v2053)
  t652 = extract<15:8>(v2053)
  t653 = extract<63:56>(v2055)
  t654 = extract<55:48>(v2055)
  t655 = extract<47:40>(v2055)
  t656 = extract<39:32>(v2055)
  t657 = extract<31:24>(v2055)
  t658 = extract<23:16>(v2055)
  t659 = extract<15:8>(v2055)
  t660 = extract<63:56>(v2057)
  t661 = extract<55:48>(v2057)
  t662 = extract<47:40>(v2057)
  t663 = extract<39:32>(v2057)
  t664 = extract<31:24>(v2057)
  t665 = extract<23:16>(v2057)
  t666 = extract<15:8>(v2057)
  t667 = extract<63:56>(v2403)
  t668 = extract<55:48>(v2403)
  t669 = extract<47:40>(v2403)
  t670 = extract<39:32>(v2403)
  t671 = extract<31:24>(v2403)
  t672 = extract<23:16>(v2403)
  t673 = extract<15:8>(v2403)
  t674 = extract<63:56>(v2059)
  t675 = extract<55:48>(v2059)
  t676 = extract<47:40>(v2059)
  t677 = extract<39:32>(v2059)
  t678 = extract<31:24>(v2059)
  t679 = extract<23:16>(v2059)
  t680 = extract<15:8>(v2059)
  t681 = extract<63:56>(v2049)
  t682 = extract<55:48>(v2049)
  t683 = extract<47:40>(v2049)
  t684 = extract<39:32>(v2049)
  t685 = extract<31:24>(v2049)
  t686 = extract<23:16>(v2049)
  t687 = extract<15:8>(v2049)
  t688 = (v3775 - v3782)
  t689 = extract<63:56>(v3874)
  t690 = extract<55:48>(v3874)
  t691 = extract<47:40>(v3874)
  t692 = extract<39:32>(v3874)
  t693 = extract<31:24>(v3874)
  t694 = extract<23:16>(v3874)
  t695 = extract<15:8>(v3874)
  t696 = (v4233 - v4240)
  t697 = extract<63:56>(v4906)
  t698 = extract<55:48>(v4906)
  t699 = extract<47:40>(v4906)
  t700 = extract<39:32>(v4906)
  t701 = extract<31:24>(v4906)
  t702 = extract<23:16>(v4906)
  t703 = extract<15:8>(v4906)
  t704 = (v5916 - v5923)
  t705 = (0x1 & ((v5854 == 1) ? 0x1 : 0x0))
  t706 = zext<?>(v5984)
  t707 = (extract<31:0>(v5942) & v5985)
  t708 = extract<63:56>(v5989)
  t709 = extract<55:48>(v5989)
  t710 = extract<47:40>(v5989)
  t711 = extract<39:32>(v5989)
  t712 = extract<31:24>(v5988)
  t713 = extract<23:16>(v5988)
  t714 = extract<15:8>(v5988)
  t715 = extract<63:56>(v6018)
  t716 = extract<55:48>(v6018)
  t717 = extract<47:40>(v6018)
  t718 = extract<39:32>(v6018)
  t719 = extract<31:24>(v6018)
  t720 = extract<23:16>(v6018)
  t721 = extract<15:8>(v6018)
  t722 = (v6377 - v6384)
  t723 = extract<63:56>(v6506)
  t724 = extract<55:48>(v6506)
  t725 = extract<47:40>(v6506)
  t726 = extract<39:32>(v6506)
  t727 = extract<31:24>(v6506)
  t728 = extract<23:16>(v6506)
  t729 = extract<15:8>(v6506)
  t730 = extract<63:56>(v6693)
  t731 = extract<55:48>(v6693)
  t732 = extract<47:40>(v6693)
  t733 = extract<39:32>(v6693)
  t734 = extract<31:24>(v6693)
  t735 = extract<23:16>(v6693)
  t736 = extract<15:8>(v6693)
  t737 = extract<63:56>(v6893)
  t738 = extract<55:48>(v6893)
  t739 = extract<47:40>(v6893)
  t740 = extract<39:32>(v6893)
  t741 = extract<31:24>(v6893)
  t742 = extract<23:16>(v6893)
  t743 = extract<15:8>(v6893)
  t744 = extract<63:56>(v6975)
  t745 = extract<55:48>(v6975)
  t746 = extract<47:40>(v6975)
  t747 = extract<39:32>(v6975)
  t748 = extract<31:24>(v6975)
  t749 = extract<23:16>(v6975)
  t750 = extract<15:8>(v6975)
  t751 = concat(v6902, v6903, v6904, v6905, v6906, v6907, v6908, v6909, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t752 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t753 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t754 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t755 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t756 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v6826, v6827, v6828, v6829, v6830, v6831, v6832, v6833)
  t757 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t758 = concat(v6715, v6716, v6717, v6718, v6719, v6720, v6721, v6722, v2285, v2286, v2287, v2288, v2289, v2290, v2291, v2292)
  t759 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t760 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t761 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t762 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v6704, v6705, v6706, v6707, v6708, v6709, v6710, v6711)
  t763 = extract<63:56>(v7896)
  t764 = extract<55:48>(v7896)
  t765 = extract<47:40>(v7896)
  t766 = extract<39:32>(v7896)
  t767 = extract<31:24>(v7896)
  t768 = extract<23:16>(v7896)
  t769 = extract<15:8>(v7896)
  t770 = extract<63:56>(v7917)
  t771 = extract<55:48>(v7917)
  t772 = extract<47:40>(v7917)
  t773 = extract<39:32>(v7917)
  t774 = extract<31:24>(v7917)
  t775 = extract<23:16>(v7917)
  t776 = extract<15:8>(v7917)
  t777 = extract<63:56>(v7050)
  t778 = extract<55:48>(v7050)
  t779 = extract<47:40>(v7050)
  t780 = extract<39:32>(v7050)
  t781 = extract<31:24>(v7050)
  t782 = extract<23:16>(v7050)
  t783 = extract<15:8>(v7050)
  t784 = extract<63:56>(v7978)
  t785 = extract<55:48>(v7978)
  t786 = extract<47:40>(v7978)
  t787 = extract<39:32>(v7978)
  t788 = extract<31:24>(v7978)
  t789 = extract<23:16>(v7978)
  t790 = extract<15:8>(v7978)
  t791 = extract<63:56>(v7991)
  t792 = extract<55:48>(v7991)
  t793 = extract<47:40>(v7991)
  t794 = extract<39:32>(v7991)
  t795 = extract<31:24>(v7991)
  t796 = extract<23:16>(v7991)
  t797 = extract<15:8>(v7991)
  t798 = extract<63:56>(v8004)
  t799 = extract<55:48>(v8004)
  t800 = extract<47:40>(v8004)
  t801 = extract<39:32>(v8004)
  t802 = extract<31:24>(v8004)
  t803 = extract<23:16>(v8004)
  t804 = extract<15:8>(v8004)
  t805 = (v8045 - v8047)
  t806 = extract<63:56>(v8017)
  t807 = extract<55:48>(v8017)
  t808 = extract<47:40>(v8017)
  t809 = extract<39:32>(v8017)
  t810 = extract<31:24>(v8017)
  t811 = extract<23:16>(v8017)
  t812 = extract<15:8>(v8017)
  t813 = extract<63:56>(v8120)
  t814 = extract<55:48>(v8120)
  t815 = extract<47:40>(v8120)
  t816 = extract<39:32>(v8120)
  t817 = extract<31:24>(v8120)
  t818 = extract<23:16>(v8120)
  t819 = extract<15:8>(v8120)
  t820 = extract<63:56>(v8141)
  t821 = extract<55:48>(v8141)
  t822 = extract<47:40>(v8141)
  t823 = extract<39:32>(v8141)
  t824 = extract<31:24>(v8141)
  t825 = extract<23:16>(v8141)
  t826 = extract<15:8>(v8141)
  t827 = extract<63:56>(v8176)
  t828 = extract<55:48>(v8176)
  t829 = extract<47:40>(v8176)
  t830 = extract<39:32>(v8176)
  t831 = extract<31:24>(v8176)
  t832 = extract<23:16>(v8176)
  t833 = extract<15:8>(v8176)
  t834 = extract<63:56>(v8276)
  t835 = extract<55:48>(v8276)
  t836 = extract<47:40>(v8276)
  t837 = extract<39:32>(v8276)
  t838 = extract<31:24>(v8276)
  t839 = extract<23:16>(v8276)
  t840 = extract<15:8>(v8276)
  t841 = (v8045 - v8312)
  t842 = ((v8316 == 1) ? 0x1 : 0x0)
  t843 = (v8045 - v8326)
  t844 = extract<63:56>(v8470)
  t845 = extract<55:48>(v8470)
  t846 = extract<47:40>(v8470)
  t847 = extract<39:32>(v8470)
  t848 = extract<31:24>(v8470)
  t849 = extract<23:16>(v8470)
  t850 = extract<15:8>(v8470)
  t851 = extract<63:56>(v8583)
  t852 = extract<55:48>(v8583)
  t853 = extract<47:40>(v8583)
  t854 = extract<39:32>(v8583)
  t855 = extract<31:24>(v8583)
  t856 = extract<23:16>(v8583)
  t857 = extract<15:8>(v8583)
  t858 = (v8687 - v8694)
  t859 = (extract<31:0>(v8706) & extract<31:0>(v8634))
  t860 = extract<63:56>(v8709)
  t861 = extract<55:48>(v8709)
  t862 = extract<47:40>(v8709)
  t863 = extract<39:32>(v8709)
  t864 = extract<31:24>(v8708)
  t865 = extract<23:16>(v8708)
  t866 = extract<15:8>(v8708)
  t867 = extract<63:56>(v8815)
  t868 = extract<55:48>(v8815)
  t869 = extract<47:40>(v8815)
  t870 = extract<39:32>(v8815)
  t871 = extract<31:24>(v8815)
  t872 = extract<23:16>(v8815)
  t873 = extract<15:8>(v8815)
  t874 = extract<63:56>(v9089)
  t875 = extract<55:48>(v9089)
  t876 = extract<47:40>(v9089)
  t877 = extract<39:32>(v9089)
  t878 = extract<31:24>(v9089)
  t879 = extract<23:16>(v9089)
  t880 = extract<15:8>(v9089)
  t881 = (v9171 - v9178)
  t882 = (extract<31:0>(v9195) & extract<31:0>(v9118))
  t883 = extract<63:56>(v9362)
  t884 = extract<55:48>(v9362)
  t885 = extract<47:40>(v9362)
  t886 = extract<39:32>(v9362)
  t887 = extract<31:24>(v9362)
  t888 = extract<23:16>(v9362)
  t889 = extract<15:8>(v9362)
  t890 = extract<63:56>(v9400)
  t891 = extract<55:48>(v9400)
  t892 = extract<47:40>(v9400)
  t893 = extract<39:32>(v9400)
  t894 = extract<31:24>(v9400)
  t895 = extract<23:16>(v9400)
  t896 = extract<15:8>(v9400)
  t897 = extract<63:56>(v8045)
  t898 = extract<55:48>(v8045)
  t899 = extract<47:40>(v8045)
  t900 = extract<39:32>(v8045)
  t901 = extract<31:24>(v8045)
  t902 = extract<23:16>(v8045)
  t903 = extract<15:8>(v8045)
  t904 = extract<31:0>(v8045)
  t905 = (v9431 & extract<31:0>(v9434))
  t906 = extract<63:56>(v9437)
  t907 = extract<55:48>(v9437)
  t908 = extract<47:40>(v9437)
  t909 = extract<39:32>(v9437)
  t910 = extract<31:24>(v9436)
  t911 = extract<23:16>(v9436)
  t912 = extract<15:8>(v9436)
  t913 = extract<63:56>(v9568)
  t914 = extract<55:48>(v9568)
  t915 = extract<47:40>(v9568)
  t916 = extract<39:32>(v9568)
  t917 = extract<31:24>(v9568)
  t918 = extract<23:16>(v9568)
  t919 = extract<15:8>(v9568)
  t920 = ((((~(v8337) & ~(v8341)) == 1) ? 0x1 : 0x0) & ((v9484 == 1) ? 0x1 : 0x0))
  t921 = zext<?>(v9590)
  t922 = (extract<31:0>(v9588) & v9591)
  t923 = extract<63:56>(v9595)
  t924 = extract<55:48>(v9595)
  t925 = extract<47:40>(v9595)
  t926 = extract<39:32>(v9595)
  t927 = extract<31:24>(v9594)
  t928 = extract<23:16>(v9594)
  t929 = extract<15:8>(v9594)
  t930 = (extract<7:0>(v8045) & (((~(v8058) & ~(v8062)) == 1) ? 0x1 : 0x0))
  t931 = zext<?>(v9912)
  t932 = extract<63:56>(v9914)
  t933 = extract<55:48>(v9914)
  t934 = extract<47:40>(v9914)
  t935 = extract<39:32>(v9914)
  t936 = extract<31:24>(v9913)
  t937 = extract<23:16>(v9913)
  t938 = extract<15:8>(v9913)
  t939 = extract<63:56>(v9982)
  t940 = extract<55:48>(v9982)
  t941 = extract<47:40>(v9982)
  t942 = extract<39:32>(v9982)
  t943 = extract<31:24>(v9982)
  t944 = extract<23:16>(v9982)
  t945 = extract<15:8>(v9982)
  t946 = (v10015 - v10022)
  t947 = (((v9936 == 1) ? 0x1 : 0x0) & (((~(v8058) & ~(v8062)) == 1) ? 0x1 : 0x0))
  t948 = zext<?>(v10036)
  t949 = (extract<31:0>(v10034) & v10037)
  t950 = extract<63:56>(v8139)
  t951 = extract<55:48>(v8139)
  t952 = extract<47:40>(v8139)
  t953 = extract<39:32>(v8139)
  t954 = extract<31:24>(v8139)
  t955 = extract<23:16>(v8139)
  t956 = extract<15:8>(v8139)
  t957 = extract<63:56>(v10112)
  t958 = extract<55:48>(v10112)
  t959 = extract<47:40>(v10112)
  t960 = extract<39:32>(v10112)
  t961 = extract<31:24>(v10112)
  t962 = extract<23:16>(v10112)
  t963 = extract<15:8>(v10112)
  t964 = (v8708 & extract<31:0>(v9891))
  t965 = extract<63:56>(v10207)
  t966 = extract<55:48>(v10207)
  t967 = extract<47:40>(v10207)
  t968 = extract<39:32>(v10207)
  t969 = extract<31:24>(v10206)
  t970 = extract<23:16>(v10206)
  t971 = extract<15:8>(v10206)
  t972 = extract<63:56>(v10329)
  t973 = extract<55:48>(v10329)
  t974 = extract<47:40>(v10329)
  t975 = extract<39:32>(v10329)
  t976 = extract<31:24>(v10329)
  t977 = extract<23:16>(v10329)
  t978 = extract<15:8>(v10329)
  t979 = extract<63:56>(v10381)
  t980 = extract<55:48>(v10381)
  t981 = extract<47:40>(v10381)
  t982 = extract<39:32>(v10381)
  t983 = extract<31:24>(v10381)
  t984 = extract<23:16>(v10381)
  t985 = extract<15:8>(v10381)
  t986 = extract<63:56>(v10048)
  t987 = extract<55:48>(v10048)
  t988 = extract<47:40>(v10048)
  t989 = extract<39:32>(v10048)
  t990 = extract<31:24>(v10040)
  t991 = extract<23:16>(v10040)
  t992 = extract<15:8>(v10040)
  t993 = extract<63:56>(v10475)
  t994 = extract<55:48>(v10475)
  t995 = extract<47:40>(v10475)
  t996 = extract<39:32>(v10475)
  t997 = extract<31:24>(v10475)
  t998 = extract<23:16>(v10475)
  t999 = extract<15:8>(v10475)
  t1000 = (v10778 - v10769)
  t1001 = ((extract<31:0>(v10794) + extract<31:0>(v10787)) + zext<?>(v10803))
  t1002 = (v10945 - v10930)
  t1003 = ((extract<31:0>(v10952) + extract<31:0>(v10787)) + zext<?>(v10961))
  t1004 = extract<31:0>(v11030)
  t1005 = extract<63:56>(v11067)
  t1006 = extract<55:48>(v11067)
  t1007 = extract<47:40>(v11067)
  t1008 = extract<39:32>(v11067)
  t1009 = extract<31:24>(v11067)
  t1010 = extract<23:16>(v11067)
  t1011 = extract<15:8>(v11067)
  t1012 = extract<63:56>(v10507)
  t1013 = extract<55:48>(v10507)
  t1014 = extract<47:40>(v10507)
  t1015 = extract<39:32>(v10507)
  t1016 = extract<31:24>(v10507)
  t1017 = extract<23:16>(v10507)
  t1018 = extract<15:8>(v10507)
  t1019 = extract<63:56>(v10633)
  t1020 = extract<55:48>(v10633)
  t1021 = extract<47:40>(v10633)
  t1022 = extract<39:32>(v10633)
  t1023 = extract<31:24>(v10633)
  t1024 = extract<23:16>(v10633)
  t1025 = extract<15:8>(v10633)
  t1026 = extract<63:56>(v10857)
  t1027 = extract<55:48>(v10857)
  t1028 = extract<47:40>(v10857)
  t1029 = extract<39:32>(v10857)
  t1030 = extract<31:24>(v10857)
  t1031 = extract<23:16>(v10857)
  t1032 = extract<15:8>(v10857)
  t1033 = extract<63:56>(v11013)
  t1034 = extract<55:48>(v11013)
  t1035 = extract<47:40>(v11013)
  t1036 = extract<39:32>(v11013)
  t1037 = extract<31:24>(v11013)
  t1038 = extract<23:16>(v11013)
  t1039 = extract<15:8>(v11013)
  t1040 = ((((v11063 == 0) ? 0x1 : 0x0) | ((v8316 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v11030)) | ((v8316 == 1) ? 0x1 : 0x0)))
  t1041 = zext<?>(v11203)
  t1042 = extract<63:56>(v11218)
  t1043 = extract<55:48>(v11218)
  t1044 = extract<47:40>(v11218)
  t1045 = extract<39:32>(v11218)
  t1046 = extract<31:24>(v11218)
  t1047 = extract<23:16>(v11218)
  t1048 = extract<15:8>(v11218)
  t1049 = extract<63:56>(v11281)
  t1050 = extract<55:48>(v11281)
  t1051 = extract<47:40>(v11281)
  t1052 = extract<39:32>(v11281)
  t1053 = extract<31:24>(v11281)
  t1054 = extract<23:16>(v11281)
  t1055 = extract<15:8>(v11281)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413152fa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141eecc26: mov rbp, rsp
    rbp = v2770;

    // 0x141eecc2d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141eecc39: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141eecc53: mov rbx, rcx
    rbx = v2809;

    // 0x141eecc84: seta r8b
    r8 = t1;

    // 0x141eecc8c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x141eecce7: mov rsi, r8
    rsi = v2953;

    // 0x141eecced: imul rsi, rdi
    rsi = v2972;

    // 0x141eecd06: imul r8, rdi
    r8 = v3025;

    // 0x141eecd18: mov r9, r11
    r9 = v2881;

    // 0x141eecd1b: xor r11, rdi
    r11 = v3048;

    // 0x141eecd22: mov rcx, r11
    rcx = v3059;

    // 0x141eecd29: mov r8, r11
    r8 = v3059;

    // 0x141eecd3d: mov r14, r9
    r14 = v3050;

    // 0x141eecd40: mov r15, r9
    r15 = v3050;

    // 0x141eecd43: xor r14, rbx
    r14 = v3088;

    // 0x141eecd4a: mov rcx, r14
    rcx = v3101;

    // 0x141eecd51: mov r9, r14
    r9 = v3101;

    // 0x141eecd58: shr r9, cl
    r9 = v3116;

    // 0x141eecd83: mov r11, r15
    r11 = v3092;

    // 0x141eecd86: xor r11, r8
    r11 = v3169;

    // 0x141eecd8d: mov rcx, r11
    rcx = v3180;

    // 0x141eecd94: mov rbx, r11
    rbx = v3180;

    // 0x141eecdbf: mov rbx, r15
    rbx = v3092;

    // 0x141eecdc6: xor rbx, r11
    rbx = v3236;

    // 0x141eecdcd: mov rcx, rbx
    rcx = v3258;

    // 0x141eecdd4: mov r14, rbx
    r14 = v3258;

    // 0x141eece07: mov r14, r15
    r14 = v3092;

    // 0x141eece0a: xor r14, r8
    r14 = v3330;

    // 0x141eece11: mov rcx, r14
    rcx = v3341;

    // 0x141eece18: mov r13, r14
    r13 = v3341;

    // 0x141eece22: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x141eece2a: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x141eece2f: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141eece6b: mov rsi, r15
    rsi = v3383;

    // 0x141eece6e: xor rsi, rax
    rsi = t2;

    // 0x141eece71: imul rsi, rax
    rsi = t3;

    // 0x141eece75: mov rcx, rsi
    rcx = v3468;

    // 0x141eece78: shr rcx, 0x3c
    rcx = t4;

    // 0x141eece7c: mov rdx, rsi
    rdx = v3468;

    // 0x141eece7f: shr rdx, 0x20
    rdx = t5;

    // 0x141eece83: shr rdx, cl
    rdx = t6;

    // 0x141eece8d: xor rdx, rsi
    rdx = t7;

    // 0x141eece90: imul rdx, rax
    rdx = t8;

    // 0x141eece9e: mov rdi, r15
    rdi = v3383;

    // 0x141eecea1: xor rdi, rsi
    rdi = t9;

    // 0x141eecea4: imul rdi, rsi
    rdi = t10;

    // 0x141eecea8: mov rcx, rdi
    rcx = v3530;

    // 0x141eeceab: shr rcx, 0x3c
    rcx = t11;

    // 0x141eeceaf: mov rax, rdi
    rax = v3530;

    // 0x141eeceb2: shr rax, 0x20
    rax = t12;

    // 0x141eeceb6: shr rax, cl
    rax = t13;

    // 0x141eeceb9: xor rax, rdi
    rax = t14;

    // 0x141eecebc: imul rax, rsi
    rax = t15;

    // 0x141eecec0: xor rdx, rax
    rdx = t16;

    // 0x141eececd: mov rdi, r15
    rdi = v3383;

    // 0x141eeced0: xor rdi, rsi
    rdi = t17;

    // 0x141eeced3: imul rdi, rsi
    rdi = t18;

    // 0x141eeced7: mov rcx, rdi
    rcx = v3588;

    // 0x141eeceda: shr rcx, 0x3c
    rcx = t19;

    // 0x141eecede: mov r9, rdi
    r9 = v3588;

    // 0x141eecee1: shr r9, 0x20
    r9 = t20;

    // 0x141eecee5: shr r9, cl
    r9 = t21;

    // 0x141eecef2: xor rcx, rdx
    rcx = t22;

    // 0x141eecef5: xor r9, rdi
    r9 = t23;

    // 0x141eecef8: imul r9, rsi
    r9 = t24;

    // 0x141eecefc: xor r9, rax
    r9 = t25;

    // 0x141eecf09: xor rdx, r9
    rdx = t26;

    // 0x141eecf0c: mov r13, qword ptr [rbp - 0x20]
    r13 = v2805;

    // 0x141eecf1d: sub rbx, r8
    rbx = v3662;

    // 0x141eecf20: lea r12, [r8 + r11]
    r12 = v3370;

    // 0x141eecf33: or rdx, rcx
    rdx = t27;

    // 0x141eecf36: sete dl
    rdx = t28;

    // 0x141eecf43: mov rdi, r15
    rdi = v3383;

    // 0x141eecf46: xor rdi, rsi
    rdi = t29;

    // 0x141eecf49: imul rdi, rsi
    rdi = t30;

    // 0x141eecf4d: mov rcx, rdi
    rcx = v3728;

    // 0x141eecf50: shr rcx, 0x3c
    rcx = t31;

    // 0x141eecf54: mov r9, rdi
    r9 = v3728;

    // 0x141eecf57: shr r9, 0x20
    r9 = t32;

    // 0x141eecf5b: shr r9, cl
    r9 = t33;

    // 0x141eecf5e: xor r9, rdi
    r9 = t34;

    // 0x141eecf61: imul r9, rsi
    r9 = t35;

    // 0x141eecf68: xor r9, rax
    r9 = t36;

    // 0x141eecf7a: sete dl
    rdx = t37;

    // 0x141eecf7d: mov rdi, rdx
    rdi = v3799;

    // 0x141eecf8a: mov rsi, r15
    rsi = v3383;

    // 0x141eecf8d: xor rsi, rdx
    rsi = t38;

    // 0x141eecf90: imul rsi, rdx
    rsi = t39;

    // 0x141eecf94: mov rcx, rsi
    rcx = v3814;

    // 0x141eecf97: shr rcx, 0x3c
    rcx = t40;

    // 0x141eecf9b: mov r9, rsi
    r9 = v3814;

    // 0x141eecf9e: shr r9, 0x20
    r9 = t41;

    // 0x141eecfa2: shr r9, cl
    r9 = t42;

    // 0x141eecfaf: xor r9, rsi
    r9 = t43;

    // 0x141eecfb2: imul r9, rdx
    r9 = t44;

    // 0x141eecfb6: xor r9, rax
    r9 = t45;

    // 0x141eecfbd: mov r10, r8
    r10 = v3685;

    // 0x141eecfc0: sub r10, rbx
    r10 = v3892;

    // 0x141eecfcd: add r11, r9
    r11 = t46;

    // 0x141eecfd0: add r11, r10
    r11 = v3904;

    // 0x141eecfd7: mov rax, r10
    rax = v3894;

    // 0x141eecfda: sub rax, r11
    rax = v3924;

    // 0x141eecfe7: add r14, rax
    r14 = v3934;

    // 0x141eecff4: mov rsi, r15
    rsi = v3383;

    // 0x141eecff7: xor rsi, rdx
    rsi = t47;

    // 0x141eecffa: imul rsi, rdx
    rsi = t48;

    // 0x141eecffe: mov rcx, rsi
    rcx = v3955;

    // 0x141eed001: shr rcx, 0x3c
    rcx = t49;

    // 0x141eed005: mov rax, rsi
    rax = v3955;

    // 0x141eed008: shr rax, 0x20
    rax = t50;

    // 0x141eed00c: shr rax, cl
    rax = t51;

    // 0x141eed00f: xor rax, rsi
    rax = t52;

    // 0x141eed01c: mov r8, r15
    r8 = v3383;

    // 0x141eed01f: xor r8, r9
    r8 = t53;

    // 0x141eed022: imul r8, r9
    r8 = t54;

    // 0x141eed026: mov rcx, r8
    rcx = v4002;

    // 0x141eed029: shr rcx, 0x3c
    rcx = t55;

    // 0x141eed02d: mov rsi, r8
    rsi = v4002;

    // 0x141eed030: shr rsi, 0x20
    rsi = t56;

    // 0x141eed034: shr rsi, cl
    rsi = t57;

    // 0x141eed037: imul rax, rdx
    rax = t58;

    // 0x141eed03b: xor rsi, r8
    rsi = t59;

    // 0x141eed03e: imul rsi, r9
    rsi = t60;

    // 0x141eed042: xor rsi, rax
    rsi = t61;

    // 0x141eed04f: mov r8, r15
    r8 = v3383;

    // 0x141eed052: xor r8, rdx
    r8 = t62;

    // 0x141eed055: imul r8, rdx
    r8 = t63;

    // 0x141eed059: mov rcx, r8
    rcx = v4064;

    // 0x141eed05c: shr rcx, 0x3c
    rcx = t64;

    // 0x141eed060: mov r9, r8
    r9 = v4064;

    // 0x141eed063: shr r9, 0x20
    r9 = t65;

    // 0x141eed067: shr r9, cl
    r9 = t66;

    // 0x141eed074: xor rcx, rsi
    rcx = t67;

    // 0x141eed077: xor r9, r8
    r9 = t68;

    // 0x141eed07a: imul r9, rdx
    r9 = t69;

    // 0x141eed07e: xor r9, rax
    r9 = t70;

    // 0x141eed08b: xor rdx, r9
    rdx = t71;

    // 0x141eed08e: lea rsi, [rbx + r12]
    rsi = v3672;

    // 0x141eed092: add rsi, r11
    rsi = v4129;

    // 0x141eed095: mov r8, qword ptr [rbp - 0x20]
    r8 = v2805;

    // 0x141eed0ab: add rsi, r14
    rsi = v4131;

    // 0x141eed0ae: or rdx, rcx
    rdx = t72;

    // 0x141eed0b1: sete bl
    rbx = t73;

    // 0x141eed0be: mov r9, r15
    r9 = v3383;

    // 0x141eed0c1: xor r9, rdx
    r9 = t74;

    // 0x141eed0c4: imul r9, rdx
    r9 = t75;

    // 0x141eed0c8: mov rcx, r9
    rcx = v4186;

    // 0x141eed0cb: shr rcx, 0x3c
    rcx = t76;

    // 0x141eed0cf: mov r8, r9
    r8 = v4186;

    // 0x141eed0d2: shr r8, 0x20
    r8 = t77;

    // 0x141eed0d6: shr r8, cl
    r8 = t78;

    // 0x141eed0d9: xor r8, r9
    r8 = t79;

    // 0x141eed0dc: imul r8, rdx
    r8 = t80;

    // 0x141eed0e3: xor r8, rax
    r8 = t81;

    // 0x141eed0f6: sete r9b
    r9 = t82;

    // 0x141eed104: xor r15, r8
    r15 = t83;

    // 0x141eed107: imul r15, r8
    r15 = t84;

    // 0x141eed10b: mov rcx, r15
    rcx = v4268;

    // 0x141eed10e: shr rcx, 0x3c
    rcx = t85;

    // 0x141eed112: mov rdx, r15
    rdx = v4268;

    // 0x141eed115: shr rdx, 0x20
    rdx = t86;

    // 0x141eed119: shr rdx, cl
    rdx = t87;

    // 0x141eed122: xor rdx, r15
    rdx = t88;

    // 0x141eed125: imul rdx, r8
    rdx = t89;

    // 0x141eed129: xor rdx, rax
    rdx = t90;

    // 0x141eed12c: add r10, rdx
    r10 = v4317;

    // 0x141eed12f: sub r10, r11
    r10 = v4324;

    // 0x141eed132: sub r10, r14
    r10 = v4332;

    // 0x141eed13f: add rax, r10
    rax = t91;

    // 0x141eed146: add rax, rsi
    rax = v4158;

    // 0x141eed149: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3007;

    // 0x141eed14d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3033;

    // 0x141eed151: mov rcx, qword ptr [rsi + rcx]
    rcx = v2945;

    // 0x141eed15f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2792;

    // 0x141eed167: or r13, qword ptr [rbp - 0x28]
    r13 = v3845;

    // 0x141eed16b: mov rdi, r13
    rdi = v4384;

    // 0x141eed180: add rsi, r8
    rsi = v4380;

    // 0x141eed183: mov r8, qword ptr [rbp - 0x18]
    r8 = v3370;

    // 0x141eed187: mov r15, qword ptr [rbp - 0x10]
    r15 = v3685;

    // 0x141eed19c: mov r14, qword ptr [rbp - 0x20]
    r14 = v2805;

    // 0x141eed1bb: add r8, rdx
    r8 = t92;

    // 0x141eed1c2: sub r8, r10
    r8 = v4482;

    // 0x141eed1cf: add rdx, r8
    rdx = t93;

    // 0x141eed1d6: mov r8, r9
    r8 = v4299;

    // 0x141eed1d9: or r8, r12
    r8 = v4152;

    // 0x141eed1f8: add rbx, r9
    rbx = v4527;

    // 0x141eed1ff: add rbx, rsi
    rbx = v4403;

    // 0x141eed202: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x141eed253: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3092;

    // 0x141eed26d: add r9, rdi
    r9 = v4627;

    // 0x141eed28c: add rbx, rdi
    rbx = v4651;

    // 0x141eed293: add rbx, r9
    rbx = v4641;

    // 0x141eed2af: sub rdi, rsi
    rdi = v4701;

    // 0x141eed2bf: add rsi, qword ptr [rbp - 0x38]
    rsi = v3672;

    // 0x141eed2d4: add rdi, r9
    rdi = v4737;

    // 0x141eed2df: add r10, r11
    r10 = v4438;

    // 0x141eed2ef: add rsi, rdx
    rsi = v4778;

    // 0x141eed304: add rdx, qword ptr [rbp - 0x40]
    rdx = t94;

    // 0x141eed317: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4445;

    // 0x141eed31e: add rdi, rdx
    rdi = v4823;

    // 0x141eed333: add rdx, r15
    rdx = v4850;

    // 0x141eed33a: add rcx, qword ptr [rbp - 0x30]
    rcx = v3385;

    // 0x141eed33e: add rcx, rdx
    rcx = v4864;

    // 0x141eed352: pop rbp
    rbp = v2057;

    // 0x141eecc26: mov rbp, rsp
    rbp = v4911;

    // 0x141eecc2d: mov rax, qword ptr [r12 + 0xa8]
    rax = v4549;

    // 0x141eecc39: mov r9, qword ptr [r12 + 0x198]
    r9 = v4749;

    // 0x141eecc53: mov rbx, rcx
    rbx = v4950;

    // 0x141eecc8c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v4673;

    // 0x141eecce7: mov rsi, r8
    rsi = v5094;

    // 0x141eecd18: mov r9, r11
    r9 = v5022;

    // 0x141eecd1b: xor r11, rdi
    r11 = v5189;

    // 0x141eecd22: mov rcx, r11
    rcx = v5200;

    // 0x141eecd29: mov r8, r11
    r8 = v5200;

    // 0x141eecd3d: mov r14, r9
    r14 = v5191;

    // 0x141eecd40: mov r15, r9
    r15 = v5191;

    // 0x141eecd43: xor r14, rbx
    r14 = v5229;

    // 0x141eecd4a: mov rcx, r14
    rcx = v5242;

    // 0x141eecd51: mov r9, r14
    r9 = v5242;

    // 0x141eecd58: shr r9, cl
    r9 = v5257;

    // 0x141eecd83: mov r11, r15
    r11 = v5233;

    // 0x141eecd86: xor r11, r8
    r11 = v5310;

    // 0x141eecd8d: mov rcx, r11
    rcx = v5321;

    // 0x141eecd94: mov rbx, r11
    rbx = v5321;

    // 0x141eecdbf: mov rbx, r15
    rbx = v5233;

    // 0x141eecdc6: xor rbx, r11
    rbx = v5377;

    // 0x141eecdcd: mov rcx, rbx
    rcx = v5399;

    // 0x141eecdd4: mov r14, rbx
    r14 = v5399;

    // 0x141eece07: mov r14, r15
    r14 = v5233;

    // 0x141eece0a: xor r14, r8
    r14 = v5471;

    // 0x141eece11: mov rcx, r14
    rcx = v5482;

    // 0x141eece18: mov r13, r14
    r13 = v5482;

    // 0x141eece22: mov r11, qword ptr [r12]
    r11 = v4362;

    // 0x141eece2a: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x141eece2f: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141eece6b: mov rsi, r15
    rsi = v5524;

    // 0x141eece6e: xor rsi, rax
    rsi = t95;

    // 0x141eece71: imul rsi, rax
    rsi = t96;

    // 0x141eece75: mov rcx, rsi
    rcx = v5609;

    // 0x141eece78: shr rcx, 0x3c
    rcx = t97;

    // 0x141eece7c: mov rdx, rsi
    rdx = v5609;

    // 0x141eece7f: shr rdx, 0x20
    rdx = t98;

    // 0x141eece83: shr rdx, cl
    rdx = t99;

    // 0x141eece8d: xor rdx, rsi
    rdx = t100;

    // 0x141eece90: imul rdx, rax
    rdx = t101;

    // 0x141eece9e: mov rdi, r15
    rdi = v5524;

    // 0x141eecea1: xor rdi, rsi
    rdi = t102;

    // 0x141eecea4: imul rdi, rsi
    rdi = t103;

    // 0x141eecea8: mov rcx, rdi
    rcx = v5671;

    // 0x141eeceab: shr rcx, 0x3c
    rcx = t104;

    // 0x141eeceaf: mov rax, rdi
    rax = v5671;

    // 0x141eeceb2: shr rax, 0x20
    rax = t105;

    // 0x141eeceb6: shr rax, cl
    rax = t106;

    // 0x141eeceb9: xor rax, rdi
    rax = t107;

    // 0x141eecebc: imul rax, rsi
    rax = t108;

    // 0x141eecec0: xor rdx, rax
    rdx = t109;

    // 0x141eececd: mov rdi, r15
    rdi = v5524;

    // 0x141eeced0: xor rdi, rsi
    rdi = t110;

    // 0x141eeced3: imul rdi, rsi
    rdi = t111;

    // 0x141eeced7: mov rcx, rdi
    rcx = v5729;

    // 0x141eeceda: shr rcx, 0x3c
    rcx = t112;

    // 0x141eecede: mov r9, rdi
    r9 = v5729;

    // 0x141eecee1: shr r9, 0x20
    r9 = t113;

    // 0x141eecee5: shr r9, cl
    r9 = t114;

    // 0x141eecef2: xor rcx, rdx
    rcx = t115;

    // 0x141eecef5: xor r9, rdi
    r9 = t116;

    // 0x141eecef8: imul r9, rsi
    r9 = t117;

    // 0x141eecefc: xor r9, rax
    r9 = t118;

    // 0x141eecf09: xor rdx, r9
    rdx = t119;

    // 0x141eecf0c: mov r13, qword ptr [rbp - 0x20]
    r13 = v4946;

    // 0x141eecf1d: sub rbx, r8
    rbx = v5803;

    // 0x141eecf20: lea r12, [r8 + r11]
    r12 = v5511;

    // 0x141eecf2f: imul rbx, r13
    rbx = v5805;

    // 0x141eecf33: or rdx, rcx
    rdx = t120;

    // 0x141eecf36: sete dl
    rdx = t121;

    // 0x141eecf43: mov rdi, r15
    rdi = v5524;

    // 0x141eecf46: xor rdi, rsi
    rdi = t122;

    // 0x141eecf49: imul rdi, rsi
    rdi = t123;

    // 0x141eecf4d: mov rcx, rdi
    rcx = v5869;

    // 0x141eecf50: shr rcx, 0x3c
    rcx = t124;

    // 0x141eecf54: mov r9, rdi
    r9 = v5869;

    // 0x141eecf57: shr r9, 0x20
    r9 = t125;

    // 0x141eecf5b: shr r9, cl
    r9 = t126;

    // 0x141eecf5e: xor r9, rdi
    r9 = t127;

    // 0x141eecf61: imul r9, rsi
    r9 = t128;

    // 0x141eecf65: and r10b, dl
    r10 = t129;

    // 0x141eecf68: xor r9, rax
    r9 = t130;

    // 0x141eecf7a: sete dl
    rdx = t131;

    // 0x141eecf7d: mov rdi, rdx
    rdi = v5940;

    // 0x141eecf8a: mov rsi, r15
    rsi = v5524;

    // 0x141eecf8d: xor rsi, rdx
    rsi = t132;

    // 0x141eecf90: imul rsi, rdx
    rsi = t133;

    // 0x141eecf94: mov rcx, rsi
    rcx = v5955;

    // 0x141eecf97: shr rcx, 0x3c
    rcx = t134;

    // 0x141eecf9b: mov r9, rsi
    r9 = v5955;

    // 0x141eecf9e: shr r9, 0x20
    r9 = t135;

    // 0x141eecfa2: shr r9, cl
    r9 = t136;

    // 0x141eecfa5: movzx ecx, r10b
    rcx = t137;

    // 0x141eecfa9: and edi, ecx
    rdi = t138;

    // 0x141eecfaf: xor r9, rsi
    r9 = t139;

    // 0x141eecfb2: imul r9, rdx
    r9 = t140;

    // 0x141eecfb6: xor r9, rax
    r9 = t141;

    // 0x141eecfbd: mov r10, r8
    r10 = v5826;

    // 0x141eecfcd: add r11, r9
    r11 = t142;

    // 0x141eecfd0: add r11, r10
    r11 = t143;

    // 0x141eecfd3: imul r11, rdi
    r11 = t144;

    // 0x141eecfd7: mov rax, r10
    rax = v6038;

    // 0x141eecfda: sub rax, r11
    rax = t145;

    // 0x141eecfe7: add r14, rax
    r14 = t146;

    // 0x141eecff4: mov rsi, r15
    rsi = v5524;

    // 0x141eecff7: xor rsi, rdx
    rsi = t147;

    // 0x141eecffa: imul rsi, rdx
    rsi = t148;

    // 0x141eecffe: mov rcx, rsi
    rcx = v6099;

    // 0x141eed001: shr rcx, 0x3c
    rcx = t149;

    // 0x141eed005: mov rax, rsi
    rax = v6099;

    // 0x141eed008: shr rax, 0x20
    rax = t150;

    // 0x141eed00c: shr rax, cl
    rax = t151;

    // 0x141eed00f: xor rax, rsi
    rax = t152;

    // 0x141eed01c: mov r8, r15
    r8 = v5524;

    // 0x141eed01f: xor r8, r9
    r8 = t153;

    // 0x141eed022: imul r8, r9
    r8 = t154;

    // 0x141eed026: mov rcx, r8
    rcx = v6146;

    // 0x141eed029: shr rcx, 0x3c
    rcx = t155;

    // 0x141eed02d: mov rsi, r8
    rsi = v6146;

    // 0x141eed030: shr rsi, 0x20
    rsi = t156;

    // 0x141eed034: shr rsi, cl
    rsi = t157;

    // 0x141eed037: imul rax, rdx
    rax = t158;

    // 0x141eed03b: xor rsi, r8
    rsi = t159;

    // 0x141eed03e: imul rsi, r9
    rsi = t160;

    // 0x141eed042: xor rsi, rax
    rsi = t161;

    // 0x141eed04f: mov r8, r15
    r8 = v5524;

    // 0x141eed052: xor r8, rdx
    r8 = t162;

    // 0x141eed055: imul r8, rdx
    r8 = t163;

    // 0x141eed059: mov rcx, r8
    rcx = v6208;

    // 0x141eed05c: shr rcx, 0x3c
    rcx = t164;

    // 0x141eed060: mov r9, r8
    r9 = v6208;

    // 0x141eed063: shr r9, 0x20
    r9 = t165;

    // 0x141eed067: shr r9, cl
    r9 = t166;

    // 0x141eed074: xor rcx, rsi
    rcx = t167;

    // 0x141eed077: xor r9, r8
    r9 = t168;

    // 0x141eed07a: imul r9, rdx
    r9 = t169;

    // 0x141eed07e: xor r9, rax
    r9 = t170;

    // 0x141eed08b: xor rdx, r9
    rdx = t171;

    // 0x141eed092: add rsi, r11
    rsi = t172;

    // 0x141eed095: mov r8, qword ptr [rbp - 0x20]
    r8 = v4946;

    // 0x141eed09c: mov dil, byte ptr [rbp - 1]
    rdi = t173;

    // 0x141eed0ab: add rsi, r14
    rsi = v6275;

    // 0x141eed0ae: or rdx, rcx
    rdx = t174;

    // 0x141eed0b1: sete bl
    rbx = t175;

    // 0x141eed0be: mov r9, r15
    r9 = v5524;

    // 0x141eed0c1: xor r9, rdx
    r9 = t176;

    // 0x141eed0c4: imul r9, rdx
    r9 = t177;

    // 0x141eed0c8: mov rcx, r9
    rcx = v6330;

    // 0x141eed0cb: shr rcx, 0x3c
    rcx = t178;

    // 0x141eed0cf: mov r8, r9
    r8 = v6330;

    // 0x141eed0d2: shr r8, 0x20
    r8 = t179;

    // 0x141eed0d6: shr r8, cl
    r8 = t180;

    // 0x141eed0d9: xor r8, r9
    r8 = t181;

    // 0x141eed0dc: imul r8, rdx
    r8 = t182;

    // 0x141eed0e3: xor r8, rax
    r8 = t183;

    // 0x141eed0f6: sete r9b
    r9 = t184;

    // 0x141eed104: xor r15, r8
    r15 = t185;

    // 0x141eed107: imul r15, r8
    r15 = t186;

    // 0x141eed10b: mov rcx, r15
    rcx = v6412;

    // 0x141eed10e: shr rcx, 0x3c
    rcx = t187;

    // 0x141eed112: mov rdx, r15
    rdx = v6412;

    // 0x141eed115: shr rdx, 0x20
    rdx = t188;

    // 0x141eed119: shr rdx, cl
    rdx = t189;

    // 0x141eed122: xor rdx, r15
    rdx = t190;

    // 0x141eed125: imul rdx, r8
    rdx = t191;

    // 0x141eed129: xor rdx, rax
    rdx = t192;

    // 0x141eed12c: add r10, rdx
    r10 = t193;

    // 0x141eed12f: sub r10, r11
    r10 = t194;

    // 0x141eed132: sub r10, r14
    r10 = v6476;

    // 0x141eed13f: add rax, r10
    rax = t195;

    // 0x141eed146: add rax, rsi
    rax = v6302;

    // 0x141eed149: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5148;

    // 0x141eed14d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5174;

    // 0x141eed15f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4933;

    // 0x141eed167: or r13, qword ptr [rbp - 0x28]
    r13 = t196;

    // 0x141eed16b: mov rdi, r13
    rdi = v6528;

    // 0x141eed16e: imul rdi, rbx
    rdi = t197;

    // 0x141eed17c: imul rsi, rdi
    rsi = t198;

    // 0x141eed180: add rsi, r8
    rsi = t199;

    // 0x141eed183: mov r8, qword ptr [rbp - 0x18]
    r8 = v5511;

    // 0x141eed187: mov r15, qword ptr [rbp - 0x10]
    r15 = v5826;

    // 0x141eed19c: mov r14, qword ptr [rbp - 0x20]
    r14 = v4946;

    // 0x141eed1bb: add r8, rdx
    r8 = t200;

    // 0x141eed1c2: sub r8, r10
    r8 = v6626;

    // 0x141eed1cf: add rdx, r8
    rdx = t201;

    // 0x141eed1d6: mov r8, r9
    r8 = v6443;

    // 0x141eed1d9: or r8, r12
    r8 = v6296;

    // 0x141eed1f4: imul rbx, rdi
    rbx = t202;

    // 0x141eed1f8: add rbx, r9
    rbx = t203;

    // 0x141eed1ff: add rbx, rsi
    rbx = v6547;

    // 0x141eed202: mov r12, qword ptr [rbp - 0x48]
    r12 = v4557;

    // 0x141eed212: add rcx, r15
    rcx = v6559;

    // 0x141eed222: imul rsi, r13
    rsi = t204;

    // 0x141eed230: imul rcx, r13
    rcx = t205;

    // 0x141eed245: imul r15, r13
    r15 = t206;

    // 0x141eed253: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5233;

    // 0x141eed26d: add r9, rdi
    r9 = v6771;

    // 0x141eed28c: add rbx, rdi
    rbx = v6795;

    // 0x141eed293: add rbx, r9
    rbx = v6785;

    // 0x141eed2af: sub rdi, rsi
    rdi = t207;

    // 0x141eed2bc: add r9, rdi
    r9 = t208;

    // 0x141eed2bf: add rsi, qword ptr [rbp - 0x38]
    rsi = t209;

    // 0x141eed2cd: add rdi, rsi
    rdi = t210;

    // 0x141eed2d4: add rdi, r9
    rdi = v6881;

    // 0x141eed2df: add r10, r11
    r10 = v6582;

    // 0x141eed2ef: add rsi, rdx
    rsi = v6922;

    // 0x141eed304: add rdx, qword ptr [rbp - 0x40]
    rdx = t211;

    // 0x141eed308: imul rdx, qword ptr [rbp - 0x28]
    rdx = t212;

    // 0x141eed317: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6589;

    // 0x141eed31e: add rdi, rdx
    rdi = t213;

    // 0x141eed333: add rdx, r15
    rdx = t214;

    // 0x141eed33a: add rcx, qword ptr [rbp - 0x30]
    rcx = t215;

    // 0x141eed33e: add rcx, rdx
    rcx = v7008;

    // 0x141eed341: add rcx, rax
    rcx = t216;

    // 0x141eed344: lea rax, [rsi + rcx]
    rax = t217;

    // 0x141eed348: add rax, 0x8e1c2
    rax = t218;

    // 0x141eed352: pop rbp
    rbp = v4906;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6930;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6975;

    // 0x14038d65a: mov rsp, r12
    rsp = v6701;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t219;
    zmm0 = t220;
    zmm0 = t221;
    zmm0 = t222;
    zmm0 = t223;
    zmm0 = t224;
    zmm0 = t225;
    zmm0 = t226;
    zmm0 = t227;
    zmm0 = t228;
    zmm0 = t229;
    zmm0 = t230;

    // 0x14038d691: mov r12, rsp
    r12 = v7864;

    // 0x14016d8e5: mov rax, qword ptr [r12]
    rax = v6506;

    // 0x14016d8f3: add rcx, rax
    rcx = t231;

    // 0x14016d904: add rdx, rax
    rdx = t232;

    // 0x14016d90f: add rcx, qword ptr [r12 + 0xc0]
    rcx = t233;

    // 0x14016d921: add rax, rcx
    rax = t234;

    // 0x141127b3e: mov rbp, rsp
    rbp = v7956;

    // 0x141127b48: mov rax, qword ptr [r12]
    rax = v7896;

    // 0x141127b50: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141127b59: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141127b65: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v6693;

    // 0x141127b88: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v7917;

    // 0x141127b9f: seta dl
    rdx = t235;

    // 0x141127ba2: mov r8, rdx
    r8 = v8064;

    // 0x141127bac: mov r11, rcx
    r11 = v8017;

    // 0x141127baf: mov r9, rcx
    r9 = v8017;

    // 0x141127bb6: sub r11, r10
    r11 = t236;

    // 0x141127bc3: xor rcx, r13
    rcx = t237;

    // 0x141127bc6: add rcx, r11
    rcx = t238;

    // 0x141127bd3: add rdx, rcx
    rdx = t239;

    // 0x141127bd6: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141127be2: imul rdx, r8
    rdx = t240;

    // 0x141127be6: mov rbx, r8
    rbx = v8066;

    // 0x141127be9: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x141127bf1: mov rcx, qword ptr [r12 + 0x198]
    rcx = v6893;

    // 0x141127c0b: xor rcx, r13
    rcx = t241;

    // 0x141127c18: add rdx, rcx
    rdx = t242;

    // 0x141127c25: xor rcx, r13
    rcx = t243;

    // 0x141127c28: lea rsi, [r11 + rcx]
    rsi = t244;

    // 0x141127c36: add rsi, r8
    rsi = t245;

    // 0x141127c39: imul rsi, rbx
    rsi = t246;

    // 0x141127c4f: xor rdx, r13
    rdx = t247;

    // 0x141127c52: mov rsi, rdi
    rsi = v8019;

    // 0x141127c58: add rsi, rdx
    rsi = t248;

    // 0x141127c65: add rdx, rsi
    rdx = t249;

    // 0x141127c68: add r8, r9
    r8 = t250;

    // 0x141127c6b: add r8, rcx
    r8 = t251;

    // 0x141127c75: imul rdx, rbx
    rdx = t252;

    // 0x141127c7d: mov rsi, r10
    rsi = v8068;

    // 0x141127ca1: seta r15b
    r15 = t253;

    // 0x141127cb3: xor rcx, r13
    rcx = t254;

    // 0x141127cb6: add rcx, r11
    rcx = t255;

    // 0x141127cc3: add rdx, rcx
    rdx = t256;

    // 0x141127cd0: mov r8, r14
    r8 = v8139;

    // 0x141127cd3: xor r8, rdi
    r8 = t257;

    // 0x141127cd6: imul r8, rdi
    r8 = t258;

    // 0x141127cda: mov rcx, r8
    rcx = v8394;

    // 0x141127cdd: shr rcx, 0x3c
    rcx = t259;

    // 0x141127ce1: mov rax, r8
    rax = v8394;

    // 0x141127ce4: shr rax, 0x20
    rax = t260;

    // 0x141127ce8: shr rax, cl
    rax = t261;

    // 0x141127cf5: mov r10, r14
    r10 = v8139;

    // 0x141127cf8: xor r10, r9
    r10 = t262;

    // 0x141127cfb: imul r10, r9
    r10 = t263;

    // 0x141127cff: mov rcx, r10
    rcx = v8434;

    // 0x141127d02: shr rcx, 0x3c
    rcx = t264;

    // 0x141127d06: mov rbx, r10
    rbx = v8434;

    // 0x141127d09: shr rbx, 0x20
    rbx = t265;

    // 0x141127d0d: shr rbx, cl
    rbx = t266;

    // 0x141127d10: xor rax, r8
    rax = t267;

    // 0x141127d13: imul rax, rdi
    rax = t268;

    // 0x141127d17: xor rbx, r10
    rbx = t269;

    // 0x141127d1a: imul rbx, r9
    rbx = t270;

    // 0x141127d1e: xor rbx, rax
    rbx = t271;

    // 0x141127d2b: xor r8, rbx
    r8 = t272;

    // 0x141127d38: mov r9, r14
    r9 = v8139;

    // 0x141127d3b: xor r9, rdi
    r9 = t273;

    // 0x141127d3e: imul r9, rdi
    r9 = t274;

    // 0x141127d42: mov rcx, r9
    rcx = v8512;

    // 0x141127d45: shr rcx, 0x3c
    rcx = t275;

    // 0x141127d49: mov r10, r9
    r10 = v8512;

    // 0x141127d4c: shr r10, 0x20
    r10 = t276;

    // 0x141127d50: shr r10, cl
    r10 = t277;

    // 0x141127d53: xor r10, r9
    r10 = t278;

    // 0x141127d56: imul r10, rdi
    r10 = t279;

    // 0x141127d5a: xor r10, rax
    r10 = t280;

    // 0x141127d6e: xor rcx, r10
    rcx = t281;

    // 0x141127d71: imul rdx, r15
    rdx = t282;

    // 0x141127d75: add rsi, rdx
    rsi = t283;

    // 0x141127d83: sub rdi, qword ptr [rbp - 0x60]
    rdi = t284;

    // 0x141127d87: add rdi, 0x50
    rdi = t285;

    // 0x141127d8d: or rcx, r8
    rcx = t286;

    // 0x141127d90: sete bl
    rbx = t287;

    // 0x141127d9d: mov r9, r14
    r9 = v8139;

    // 0x141127da0: xor r9, r8
    r9 = t288;

    // 0x141127da3: imul r9, r8
    r9 = t289;

    // 0x141127da7: mov rcx, r9
    rcx = v8647;

    // 0x141127daa: shr rcx, 0x3c
    rcx = t290;

    // 0x141127dae: mov r10, r9
    r10 = v8647;

    // 0x141127db1: shr r10, 0x20
    r10 = t291;

    // 0x141127db5: shr r10, cl
    r10 = t292;

    // 0x141127db8: xor r10, r9
    r10 = t293;

    // 0x141127dbb: imul r10, r8
    r10 = t294;

    // 0x141127dbf: xor r10, rax
    r10 = t295;

    // 0x141127dd4: sete al
    rax = t296;

    // 0x141127dd7: and eax, ebx
    rax = t297;

    // 0x141127ddd: sub r11, rdx
    r11 = t298;

    // 0x141127de0: imul rdi, rax
    rdi = t299;

    // 0x141127de4: add r11, rdi
    r11 = t300;

    // 0x141127de7: add r11, -0x50
    r11 = t301;

    // 0x141127df5: xor rax, r13
    rax = t302;

    // 0x141127e02: xor rcx, r13
    rcx = t303;

    // 0x141127e05: sub rcx, rax
    rcx = t304;

    // 0x141127e12: add rdx, rcx
    rdx = t305;

    // 0x141127e15: add rax, qword ptr [rbp - 0x68]
    rax = t306;

    // 0x141127e23: add rcx, rax
    rcx = t307;

    // 0x141127e26: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8137;

    // 0x141127e2a: imul rdx, rbx
    rdx = t308;

    // 0x141127e2e: add rcx, rdx
    rcx = t309;

    // 0x141127e3f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8141;

    // 0x141127e43: mov rdi, rsi
    rdi = v8836;

    // 0x141127e46: xor rdi, rdx
    rdi = t310;

    // 0x141127e49: imul rdi, rdx
    rdi = t311;

    // 0x141127e4d: mov rcx, rdi
    rcx = v8847;

    // 0x141127e50: shr rcx, 0x3c
    rcx = t312;

    // 0x141127e54: mov rax, rdi
    rax = v8847;

    // 0x141127e57: shr rax, 0x20
    rax = t313;

    // 0x141127e5b: shr rax, cl
    rax = t314;

    // 0x141127e5e: xor rax, rdi
    rax = t315;

    // 0x141127e6b: mov r9, rsi
    r9 = v8836;

    // 0x141127e6e: xor r9, rdi
    r9 = t316;

    // 0x141127e71: imul r9, rdi
    r9 = t317;

    // 0x141127e75: mov rcx, r9
    rcx = v8894;

    // 0x141127e78: shr rcx, 0x3c
    rcx = t318;

    // 0x141127e7c: mov r8, r9
    r8 = v8894;

    // 0x141127e7f: shr r8, 0x20
    r8 = t319;

    // 0x141127e83: shr r8, cl
    r8 = t320;

    // 0x141127e86: imul rax, rdx
    rax = t321;

    // 0x141127e8a: xor r8, r9
    r8 = t322;

    // 0x141127e8d: imul r8, rdi
    r8 = t323;

    // 0x141127e91: xor r8, rax
    r8 = t324;

    // 0x141127e9e: mov r9, rsi
    r9 = v8836;

    // 0x141127ea1: xor r9, rdx
    r9 = t325;

    // 0x141127ea4: imul r9, rdx
    r9 = t326;

    // 0x141127ea8: mov rcx, r9
    rcx = v8956;

    // 0x141127eab: shr rcx, 0x3c
    rcx = t327;

    // 0x141127eaf: mov r10, r9
    r10 = v8956;

    // 0x141127eb2: shr r10, 0x20
    r10 = t328;

    // 0x141127eb6: shr r10, cl
    r10 = t329;

    // 0x141127ec3: add rdi, r8
    rdi = t330;

    // 0x141127ec6: xor r10, r9
    r10 = t331;

    // 0x141127ec9: imul r10, rdx
    r10 = t332;

    // 0x141127ecd: xor r10, rax
    r10 = t333;

    // 0x141127eda: xor rdx, r10
    rdx = t334;

    // 0x141127ee7: mov r9, rsi
    r9 = v8836;

    // 0x141127eea: xor r9, r8
    r9 = t335;

    // 0x141127eed: imul r9, r8
    r9 = t336;

    // 0x141127ef1: mov rcx, r9
    rcx = v9033;

    // 0x141127ef4: shr rcx, 0x3c
    rcx = t337;

    // 0x141127ef8: mov r10, r9
    r10 = v9033;

    // 0x141127efb: shr r10, 0x20
    r10 = t338;

    // 0x141127eff: shr r10, cl
    r10 = t339;

    // 0x141127f02: xor r10, r9
    r10 = t340;

    // 0x141127f05: imul r10, r8
    r10 = t341;

    // 0x141127f09: xor r10, rax
    r10 = t342;

    // 0x141127f16: xor rcx, r10
    rcx = t343;

    // 0x141127f19: imul r11, rbx
    r11 = t344;

    // 0x141127f27: or rcx, rdx
    rcx = t345;

    // 0x141127f2a: sete r8b
    r8 = t346;

    // 0x141127f38: mov r9, rsi
    r9 = v8836;

    // 0x141127f3b: xor r9, rdx
    r9 = t347;

    // 0x141127f3e: imul r9, rdx
    r9 = t348;

    // 0x141127f42: mov rcx, r9
    rcx = v9131;

    // 0x141127f45: shr rcx, 0x3c
    rcx = t349;

    // 0x141127f49: mov r10, r9
    r10 = v9131;

    // 0x141127f4c: shr r10, 0x20
    r10 = t350;

    // 0x141127f50: shr r10, cl
    r10 = t351;

    // 0x141127f53: xor r10, r9
    r10 = t352;

    // 0x141127f56: imul r10, rdx
    r10 = t353;

    // 0x141127f5a: xor r10, rax
    r10 = t354;

    // 0x141127f6c: sete bl
    rbx = t355;

    // 0x141127f79: mov r10, qword ptr [rbp - 0x18]
    r10 = v8120;

    // 0x141127f7d: mov r9, r10
    r9 = v9199;

    // 0x141127f80: xor r9, rax
    r9 = t356;

    // 0x141127f83: imul r9, rax
    r9 = t357;

    // 0x141127f87: mov rcx, r9
    rcx = v9210;

    // 0x141127f8a: shr rcx, 0x3c
    rcx = t358;

    // 0x141127f8e: mov rdx, r9
    rdx = v9210;

    // 0x141127f91: shr rdx, 0x20
    rdx = t359;

    // 0x141127f95: shr rdx, cl
    rdx = t360;

    // 0x141127f98: and ebx, r8d
    rbx = t361;

    // 0x141127f9b: imul rbx, rdi
    rbx = t362;

    // 0x141127f9f: xor rdx, r9
    rdx = t363;

    // 0x141127fa2: imul rdx, rax
    rdx = t364;

    // 0x141127fb0: mov r8, r10
    r8 = v9199;

    // 0x141127fb3: xor r8, rdi
    r8 = t365;

    // 0x141127fb6: imul r8, rdi
    r8 = t366;

    // 0x141127fba: mov rcx, r8
    rcx = v9273;

    // 0x141127fbd: shr rcx, 0x3c
    rcx = t367;

    // 0x141127fc1: mov rax, r8
    rax = v9273;

    // 0x141127fc4: shr rax, 0x20
    rax = t368;

    // 0x141127fc8: shr rax, cl
    rax = t369;

    // 0x141127fcb: xor rax, r8
    rax = t370;

    // 0x141127fce: imul rax, rdi
    rax = t371;

    // 0x141127fd2: xor rax, rdx
    rax = t372;

    // 0x141127fdf: mov r8, r10
    r8 = v9199;

    // 0x141127fe2: xor r8, rdi
    r8 = t373;

    // 0x141127fe5: imul r8, rdi
    r8 = t374;

    // 0x141127fe9: mov rcx, r8
    rcx = v9331;

    // 0x141127fec: shr rcx, 0x3c
    rcx = t375;

    // 0x141127ff0: mov r9, r8
    r9 = v9331;

    // 0x141127ff3: shr r9, 0x20
    r9 = t376;

    // 0x141127ff7: shr r9, cl
    r9 = t377;

    // 0x141128004: xor rcx, rax
    rcx = t378;

    // 0x14112800e: xor r9, r8
    r9 = t379;

    // 0x141128011: imul r9, rdi
    r9 = t380;

    // 0x141128015: xor r9, rdx
    r9 = t381;

    // 0x141128022: xor rax, r9
    rax = t382;

    // 0x141128025: mov rsi, rax
    rsi = v9400;

    // 0x141128033: mov eax, r13d
    rax = t383;

    // 0x141128036: mov r11, qword ptr [rbp - 0x20]
    r11 = v8343;

    // 0x14112803a: and eax, r11d
    rax = t384;

    // 0x14112804b: sub rdi, rbx
    rdi = t385;

    // 0x14112804e: add rdi, 0xbf216
    rdi = t386;

    // 0x141128055: imul rdi, rax
    rdi = t387;

    // 0x141128059: mov rax, rcx
    rax = v9362;

    // 0x14112805c: or rax, rsi
    rax = t388;

    // 0x14112805f: sete al
    rax = t389;

    // 0x14112806c: mov r9, r10
    r9 = v9199;

    // 0x14112806f: xor r9, r8
    r9 = t390;

    // 0x141128072: imul r9, r8
    r9 = t391;

    // 0x141128076: mov rcx, r9
    rcx = v9499;

    // 0x141128079: shr rcx, 0x3c
    rcx = t392;

    // 0x141128084: mov r12, r9
    r12 = v9499;

    // 0x141128087: shr r12, 0x20
    r12 = t393;

    // 0x14112808b: shr r12, cl
    r12 = t394;

    // 0x14112808e: xor r12, r9
    r12 = t395;

    // 0x141128091: imul r12, r8
    r12 = t396;

    // 0x141128095: mov rcx, r11
    rcx = v9434;

    // 0x141128098: and cl, al
    rcx = t397;

    // 0x14112809a: xor r12, rdx
    r12 = t398;

    // 0x1411280a7: xor rax, r12
    rax = t399;

    // 0x1411280b6: sete sil
    rsi = t400;

    // 0x1411280ba: movzx eax, cl
    rax = t401;

    // 0x1411280bd: and esi, eax
    rsi = t402;

    // 0x1411280bf: mov r12, rsi
    r12 = v9595;

    // 0x1411280d0: mov r8, r10
    r8 = v9199;

    // 0x1411280d3: xor r8, rax
    r8 = t403;

    // 0x1411280d6: imul r8, rax
    r8 = t404;

    // 0x1411280da: mov rcx, r8
    rcx = v9626;

    // 0x1411280dd: shr rcx, 0x3c
    rcx = t405;

    // 0x1411280e1: mov rsi, r8
    rsi = v9626;

    // 0x1411280e4: shr rsi, 0x20
    rsi = t406;

    // 0x1411280e8: shr rsi, cl
    rsi = t407;

    // 0x1411280eb: xor rsi, r8
    rsi = t408;

    // 0x1411280ee: imul rsi, rax
    rsi = t409;

    // 0x1411280f2: xor rsi, rdx
    rsi = t410;

    // 0x1411280f5: add rdi, rbx
    rdi = t411;

    // 0x1411280f8: sub rsi, rdi
    rsi = t412;

    // 0x141128105: mov r9, r14
    r9 = v8139;

    // 0x141128108: xor r9, rdx
    r9 = t413;

    // 0x14112810b: imul r9, rdx
    r9 = t414;

    // 0x14112810f: mov rcx, r9
    rcx = v9700;

    // 0x141128112: shr rcx, 0x3c
    rcx = t415;

    // 0x141128116: mov rax, r9
    rax = v9700;

    // 0x141128119: shr rax, 0x20
    rax = t416;

    // 0x14112811d: shr rax, cl
    rax = t417;

    // 0x14112812a: add r8, rsi
    r8 = t418;

    // 0x14112812d: xor rax, r9
    rax = t419;

    // 0x141128130: imul rax, rdx
    rax = t420;

    // 0x14112813e: mov r9, r14
    r9 = v8139;

    // 0x141128141: xor r9, rsi
    r9 = t421;

    // 0x141128144: imul r9, rsi
    r9 = t422;

    // 0x141128148: mov rcx, r9
    rcx = v9761;

    // 0x14112814b: shr rcx, 0x3c
    rcx = t423;

    // 0x14112814f: mov rdx, r9
    rdx = v9761;

    // 0x141128152: shr rdx, 0x20
    rdx = t424;

    // 0x141128156: shr rdx, cl
    rdx = t425;

    // 0x141128159: xor rdx, r9
    rdx = t426;

    // 0x14112815c: imul rdx, rsi
    rdx = t427;

    // 0x141128160: xor rdx, rax
    rdx = t428;

    // 0x14112816d: mov r9, r14
    r9 = v8139;

    // 0x141128170: xor r9, rsi
    r9 = t429;

    // 0x141128173: imul r9, rsi
    r9 = t430;

    // 0x141128177: mov rcx, r9
    rcx = v9819;

    // 0x14112817a: shr rcx, 0x3c
    rcx = t431;

    // 0x14112817e: mov r11, r9
    r11 = v9819;

    // 0x141128181: shr r11, 0x20
    r11 = t432;

    // 0x141128185: shr r11, cl
    r11 = t433;

    // 0x141128192: xor rcx, rdx
    rcx = t434;

    // 0x141128195: xor r11, r9
    r11 = t435;

    // 0x141128198: imul r11, rsi
    r11 = t436;

    // 0x14112819c: xor r11, rax
    r11 = t437;

    // 0x1411281a9: xor r9, r11
    r9 = t438;

    // 0x1411281ac: imul r8, r12
    r8 = t439;

    // 0x1411281b0: mov ebx, r13d
    rbx = t440;

    // 0x1411281b3: mov r10, qword ptr [rbp - 0x10]
    r10 = v8137;

    // 0x1411281b7: and bl, r10b
    rbx = t441;

    // 0x1411281ba: lea rdx, [rdi + r8]
    rdx = t442;

    // 0x1411281c8: sub rsi, rdx
    rsi = t443;

    // 0x1411281cb: movzx r11d, bl
    r11 = t444;

    // 0x1411281d3: imul rsi, r11
    rsi = t445;

    // 0x1411281d7: or r9, rcx
    r9 = t446;

    // 0x1411281da: sete r9b
    r9 = t447;

    // 0x1411281e8: mov rbx, r14
    rbx = v8139;

    // 0x1411281eb: xor rbx, r11
    rbx = t448;

    // 0x1411281ee: imul rbx, r11
    rbx = t449;

    // 0x1411281f2: mov rcx, rbx
    rcx = v9951;

    // 0x1411281f5: shr rcx, 0x3c
    rcx = t450;

    // 0x1411281f9: mov r12, rbx
    r12 = v9951;

    // 0x1411281fc: shr r12, 0x20
    r12 = t451;

    // 0x141128200: shr r12, cl
    r12 = t452;

    // 0x141128203: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8583;

    // 0x141128207: mov r15, qword ptr [rbp - 0x30]
    r15 = v8815;

    // 0x14112820b: mov r13, qword ptr [rbp - 0x88]
    r13 = v9089;

    // 0x141128217: xor r12, rbx
    r12 = t453;

    // 0x14112821a: imul r12, r11
    r12 = t454;

    // 0x14112821e: and r9b, r10b
    r9 = t455;

    // 0x141128221: xor r12, rax
    r12 = t456;

    // 0x141128237: sete r11b
    r11 = t457;

    // 0x14112823b: movzx ecx, r9b
    rcx = t458;

    // 0x14112823f: and r11d, ecx
    r11 = t459;

    // 0x141128242: mov rbx, r11
    rbx = v10041;

    // 0x141128253: mov r15, r14
    r15 = v8139;

    // 0x141128256: xor r15, r11
    r15 = t460;

    // 0x141128259: imul r15, r11
    r15 = t461;

    // 0x14112825d: mov rcx, r15
    rcx = v10072;

    // 0x141128260: shr rcx, 0x3c
    rcx = t462;

    // 0x141128264: mov r9, r15
    r9 = v10072;

    // 0x141128267: shr r9, 0x20
    r9 = t463;

    // 0x14112826b: shr r9, cl
    r9 = t464;

    // 0x14112826e: xor r9, r15
    r9 = t465;

    // 0x141128271: imul r9, r11
    r9 = t466;

    // 0x141128275: xor r9, rax
    r9 = t467;

    // 0x14112827c: mov rcx, r9
    rcx = v10112;

    // 0x14112827f: sub rcx, rdi
    rcx = t468;

    // 0x141128282: sub rcx, r8
    rcx = t469;

    // 0x141128285: sub rcx, rsi
    rcx = t470;

    // 0x141128292: add rax, rcx
    rax = t471;

    // 0x14112829f: xor r14, r11
    r14 = t472;

    // 0x1411282a2: imul r14, r11
    r14 = t473;

    // 0x1411282a6: mov rcx, r14
    rcx = v10175;

    // 0x1411282a9: shr rcx, 0x3c
    rcx = t474;

    // 0x1411282ad: mov r15, r14
    r15 = v10175;

    // 0x1411282b0: shr r15, 0x20
    r15 = t475;

    // 0x1411282b4: shr r15, cl
    r15 = t476;

    // 0x1411282b7: mov r9, qword ptr [rbp - 0x28]
    r9 = v8709;

    // 0x1411282bb: and r9d, r10d
    r9 = t477;

    // 0x1411282be: xor r15, r14
    r15 = t478;

    // 0x1411282c1: imul r15, r11
    r15 = t479;

    // 0x1411282c5: xor r15, qword ptr [rbp - 0xb0]
    r15 = t480;

    // 0x1411282cc: mov rcx, r15
    rcx = v10225;

    // 0x1411282cf: sub rcx, rdi
    rcx = t481;

    // 0x1411282d2: sub rcx, r8
    rcx = t482;

    // 0x1411282d5: imul rax, rbx
    rax = t483;

    // 0x1411282d9: sub rcx, rsi
    rcx = t484;

    // 0x1411282dc: sub rcx, rax
    rcx = t485;

    // 0x1411282e9: add rdi, rcx
    rdi = t486;

    // 0x1411282ec: add rdx, qword ptr [rbp - 0x78]
    rdx = t487;

    // 0x1411282f0: add rdx, rsi
    rdx = t488;

    // 0x1411282f3: add rdx, rax
    rdx = t489;

    // 0x141128300: add rax, rdx
    rax = t490;

    // 0x141128303: imul rdi, r9
    rdi = t491;

    // 0x14112830b: add rax, rdi
    rax = t492;

    // 0x14112831c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8045;

    // 0x141128320: xor rax, rsi
    rax = t493;

    // 0x141128323: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7991;

    // 0x141128327: sub rax, rdx
    rax = t494;

    // 0x141128334: add rcx, rax
    rcx = t495;

    // 0x141128337: mov r14, qword ptr [rbp - 0x20]
    r14 = v9595;

    // 0x14112833b: or r14, qword ptr [rbp - 0x80]
    r14 = t496;

    // 0x14112833f: imul rcx, r14
    rcx = t497;

    // 0x141128343: mov rdi, r14
    rdi = v10381;

    // 0x141128354: xor rax, rsi
    rax = t498;

    // 0x141128357: sub rax, rdx
    rax = t499;

    // 0x14112835a: sub rax, rcx
    rax = t500;

    // 0x141128367: add r14, rax
    r14 = t501;

    // 0x14112836a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9914;

    // 0x14112836e: imul r14, rsi
    r14 = t502;

    // 0x141128372: add r14, rcx
    r14 = t503;

    // 0x141128375: add rdx, r14
    rdx = t504;

    // 0x141128378: mov rax, rbx
    rax = v10048;

    // 0x14112837f: or rax, r9
    rax = t505;

    // 0x141128382: neg r14
    r14 = t506;

    // 0x141128385: imul r14, rax
    r14 = t507;

    // 0x141128389: mov r9, rax
    r9 = v10475;

    // 0x141128390: add r14, rdx
    r14 = t508;

    // 0x141128393: mov r13, qword ptr [rbp - 0x70]
    r13 = v8004;

    // 0x141128397: mov rax, qword ptr [rbp - 0x58]
    rax = v8141;

    // 0x14112839b: sub r13, rax
    r13 = t509;

    // 0x14112839e: mov rcx, rdi
    rcx = v10392;

    // 0x1411283a1: imul rcx, r13
    rcx = t510;

    // 0x1411283a5: mov r8, qword ptr [rbp - 0x48]
    r8 = v8139;

    // 0x1411283a9: mov rdx, r8
    rdx = v10533;

    // 0x1411283ac: sub rdx, rax
    rdx = t511;

    // 0x1411283af: add rax, rcx
    rax = t512;

    // 0x1411283b2: sub rdx, rcx
    rdx = t513;

    // 0x1411283b5: sub r13, rcx
    r13 = t514;

    // 0x1411283b8: imul rdx, rsi
    rdx = t515;

    // 0x1411283bc: add rax, rdx
    rax = t516;

    // 0x1411283bf: sub r13, rdx
    r13 = t517;

    // 0x1411283cc: mov rdi, r8
    rdi = v10533;

    // 0x1411283cf: xor rdi, rdx
    rdi = t518;

    // 0x1411283d2: imul rdi, rdx
    rdi = t519;

    // 0x1411283d6: mov rcx, rdi
    rcx = v10600;

    // 0x1411283d9: shr rcx, 0x3c
    rcx = t520;

    // 0x1411283dd: mov rsi, rdi
    rsi = v10600;

    // 0x1411283e0: shr rsi, 0x20
    rsi = t521;

    // 0x1411283e4: shr rsi, cl
    rsi = t522;

    // 0x1411283e7: imul r13, r9
    r13 = t523;

    // 0x1411283eb: add r13, rax
    r13 = t524;

    // 0x1411283ee: xor rsi, rdi
    rsi = t525;

    // 0x1411283f1: imul rsi, rdx
    rsi = t526;

    // 0x1411283ff: mov rdi, r8
    rdi = v10533;

    // 0x141128402: xor rdi, rax
    rdi = t527;

    // 0x141128405: imul rdi, rax
    rdi = t528;

    // 0x141128409: mov rcx, rdi
    rcx = v10663;

    // 0x14112840c: shr rcx, 0x3c
    rcx = t529;

    // 0x141128410: mov rdx, rdi
    rdx = v10663;

    // 0x141128413: shr rdx, 0x20
    rdx = t530;

    // 0x141128417: shr rdx, cl
    rdx = t531;

    // 0x14112841a: xor rdx, rdi
    rdx = t532;

    // 0x14112841d: imul rdx, rax
    rdx = t533;

    // 0x141128421: xor rdx, rsi
    rdx = t534;

    // 0x14112842e: xor rax, rdx
    rax = t535;

    // 0x14112843b: add rdi, rax
    rdi = t536;

    // 0x14112843e: mov r9, rbx
    r9 = v10048;

    // 0x141128441: mov r10, qword ptr [rbp - 0x60]
    r10 = v8017;

    // 0x141128445: imul r9, r10
    r9 = t537;

    // 0x141128453: imul r8, r9
    r8 = t538;

    // 0x141128461: imul r9, rsi
    r9 = t539;

    // 0x141128465: add r9, r10
    r9 = t540;

    // 0x141128468: sub r8, r10
    r8 = t541;

    // 0x141128475: mov rcx, r10
    rcx = v10731;

    // 0x141128478: and rcx, r12
    rcx = t542;

    // 0x14112847b: lea rax, [rdi + r10]
    rax = t543;

    // 0x14112847f: and rax, r12
    rax = t544;

    // 0x141128482: mov r11, r10
    r11 = v10731;

    // 0x141128485: shr r11, 0x28
    r11 = t545;

    // 0x141128489: shr rdi, 0x28
    rdi = t546;

    // 0x141128490: adc edi, r11d
    rdi = t547;

    // 0x141128493: shl rdi, 0x28
    rdi = t548;

    // 0x141128497: or rdi, rax
    rdi = t549;

    // 0x14112849d: imul rsi, rdi
    rsi = t550;

    // 0x1411284a1: add rsi, r8
    rsi = t551;

    // 0x1411284a4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10207;

    // 0x1411284a8: imul rsi, rbx
    rsi = t552;

    // 0x1411284ac: add rsi, r9
    rsi = t553;

    // 0x1411284af: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8032;

    // 0x1411284b6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8276;

    // 0x1411284bd: sub rcx, r8
    rcx = v10867;

    // 0x1411284c0: imul rcx, qword ptr [rbp - 0x18]
    rcx = t554;

    // 0x1411284c5: lea rax, [rcx + r8]
    rax = v10877;

    // 0x1411284d7: sub r8, rcx
    r8 = t555;

    // 0x1411284da: imul r8, qword ptr [rbp - 0x30]
    r8 = t556;

    // 0x1411284df: add r8, rax
    r8 = t557;

    // 0x1411284ec: xor rax, rdx
    rax = t558;

    // 0x1411284f9: add rcx, rax
    rcx = t559;

    // 0x1411284fc: mov rax, rcx
    rax = v10920;

    // 0x1411284ff: and rax, r12
    rax = t560;

    // 0x141128502: add r10, rcx
    r10 = t561;

    // 0x141128505: and r10, r12
    r10 = t562;

    // 0x141128508: shr rcx, 0x28
    rcx = t563;

    // 0x14112850f: adc ecx, r11d
    rcx = t564;

    // 0x141128512: shl rcx, 0x28
    rcx = t565;

    // 0x141128516: or rcx, r10
    rcx = t566;

    // 0x14112851c: imul rdi, rcx
    rdi = t567;

    // 0x141128520: sub rdi, r8
    rdi = t568;

    // 0x141128523: imul rdi, rbx
    rdi = t569;

    // 0x141128527: add rdi, r8
    rdi = t570;

    // 0x14112852a: mov rax, qword ptr [rbp - 0x90]
    rax = v9568;

    // 0x141128531: or rax, qword ptr [rbp - 0xa0]
    rax = t571;

    // 0x141128538: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8045;

    // 0x14112853c: mov edx, ecx
    rdx = t572;

    // 0x14112853e: not dl
    rdx = t573;

    // 0x141128540: mov r8, qword ptr [rbp - 0x70]
    r8 = v8004;

    // 0x141128544: mov rbx, qword ptr [rbp - 0x48]
    rbx = v8139;

    // 0x141128548: sub rbx, r8
    rbx = t574;

    // 0x14112854b: mov r9b, byte ptr [rbp - 1]
    r9 = t575;

    // 0x14112854f: or dl, r9b
    rdx = t576;

    // 0x141128552: or rax, qword ptr [rbp - 0xa8]
    rax = t577;

    // 0x141128559: mov r12, qword ptr [rbp - 0x98]
    r12 = v7873;

    // 0x141128560: mov rax, qword ptr [rbp - 0x10]
    rax = v10329;

    // 0x141128585: setne al
    rax = t578;

    // 0x141128592: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10381;

    // 0x141128596: imul rcx, rdi
    rcx = t579;

    // 0x1411285a4: imul rdi, rsi
    rdi = t580;

    // 0x1411285b2: add rsi, rdi
    rsi = t581;

    // 0x1411285b5: mov r11, qword ptr [rbp - 0x18]
    r11 = v9914;

    // 0x1411285b9: imul rsi, r11
    rsi = t582;

    // 0x1411285bd: sub rdi, rsi
    rdi = t583;

    // 0x1411285c0: mov r10, rdi
    r10 = v11156;

    // 0x1411285cd: add rdi, r10
    rdi = t584;

    // 0x1411285d0: mov r10, qword ptr [rbp - 0x40]
    r10 = v10475;

    // 0x1411285d4: imul rdi, r10
    rdi = t585;

    // 0x1411285d8: or r10, r11
    r10 = t586;

    // 0x1411285db: or al, r9b
    rax = t587;

    // 0x1411285de: and al, dl
    rax = t588;

    // 0x1411285e0: movzx eax, al
    rax = t589;

    // 0x1411285e3: or r10, rax
    r10 = t590;

    // 0x1411285e6: imul r10, rbx
    r10 = t591;

    // 0x1411285ea: add r10, r8
    r10 = t592;

    // 0x1411285f5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10112;

    // 0x1411285f9: sub r15, rdx
    r15 = t593;

    // 0x141128606: add rax, r15
    rax = t594;

    // 0x141128609: imul rax, qword ptr [rbp - 0x28]
    rax = t595;

    // 0x14112860e: add rdx, qword ptr [rbp - 0x78]
    rdx = t596;

    // 0x141128612: mov r8, rdx
    r8 = v11261;

    // 0x14112861f: add rdx, r8
    rdx = t597;

    // 0x141128622: add rdx, rax
    rdx = t598;

    // 0x14112862d: add rcx, qword ptr [rbp - 0x68]
    rcx = t599;

    // 0x141128631: add rcx, rsi
    rcx = t600;

    // 0x141128634: add rcx, rdi
    rcx = t601;

    // 0x141128641: add rax, rcx
    rax = t602;

    // 0x141128644: add rax, qword ptr [rbp - 0x10]
    rax = t603;

    // 0x14112864f: pop rbp
    rbp = v7050;

    // 0x1403ae23d: mov rsp, r12
    rsp = v11065;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10507;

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
    rsi = v10633;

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
    rax = v11013;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11218;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ae24d: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t604;
    *(uint8_t*)0x7fff001fee4e = t605;
    *(uint8_t*)0x7fff001fee4d = t606;
    *(uint8_t*)0x7fff001fee4c = t607;
    *(uint8_t*)0x7fff001fee4b = t608;
    *(uint8_t*)0x7fff001fee4a = t609;
    *(uint8_t*)0x7fff001fee49 = t610;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t611;
    *(uint8_t*)0x7fff001fee76 = t612;
    *(uint8_t*)0x7fff001fee75 = t613;
    *(uint8_t*)0x7fff001fee74 = t614;
    *(uint8_t*)0x7fff001fee73 = t615;
    *(uint8_t*)0x7fff001fee72 = t616;
    *(uint8_t*)0x7fff001fee71 = t617;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t618;
    *(uint8_t*)0x7fff001fee96 = t619;
    *(uint8_t*)0x7fff001fee95 = t620;
    *(uint8_t*)0x7fff001fee94 = t621;
    *(uint8_t*)0x7fff001fee93 = t622;
    *(uint8_t*)0x7fff001fee92 = t623;
    *(uint8_t*)0x7fff001fee91 = t624;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t625;
    *(uint8_t*)0x7fff001feece = t626;
    *(uint8_t*)0x7fff001feecd = t627;
    *(uint8_t*)0x7fff001feecc = t628;
    *(uint8_t*)0x7fff001feecb = t629;
    *(uint8_t*)0x7fff001feeca = t630;
    *(uint8_t*)0x7fff001feec9 = t631;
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
    *(uint8_t*)0x7fff001fee27 = t632;
    *(uint8_t*)0x7fff001fee26 = t633;
    *(uint8_t*)0x7fff001fee25 = t634;
    *(uint8_t*)0x7fff001fee24 = t635;
    *(uint8_t*)0x7fff001fee23 = t636;
    *(uint8_t*)0x7fff001fee22 = t637;
    *(uint8_t*)0x7fff001fee21 = t638;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t639;
    *(uint8_t*)0x7fff001fef2e = t640;
    *(uint8_t*)0x7fff001fef2d = t641;
    *(uint8_t*)0x7fff001fef2c = t642;
    *(uint8_t*)0x7fff001fef2b = t643;
    *(uint8_t*)0x7fff001fef2a = t644;
    *(uint8_t*)0x7fff001fef29 = t645;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t646;
    *(uint8_t*)0x7fff001fef3e = t647;
    *(uint8_t*)0x7fff001fef3d = t648;
    *(uint8_t*)0x7fff001fef3c = t649;
    *(uint8_t*)0x7fff001fef3b = t650;
    *(uint8_t*)0x7fff001fef3a = t651;
    *(uint8_t*)0x7fff001fef39 = t652;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t653;
    *(uint8_t*)0x7fff001fef46 = t654;
    *(uint8_t*)0x7fff001fef45 = t655;
    *(uint8_t*)0x7fff001fef44 = t656;
    *(uint8_t*)0x7fff001fef43 = t657;
    *(uint8_t*)0x7fff001fef42 = t658;
    *(uint8_t*)0x7fff001fef41 = t659;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t660;
    *(uint8_t*)0x7fff001fef66 = t661;
    *(uint8_t*)0x7fff001fef65 = t662;
    *(uint8_t*)0x7fff001fef64 = t663;
    *(uint8_t*)0x7fff001fef63 = t664;
    *(uint8_t*)0x7fff001fef62 = t665;
    *(uint8_t*)0x7fff001fef61 = t666;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t667;
    *(uint8_t*)0x7fff001fef96 = t668;
    *(uint8_t*)0x7fff001fef95 = t669;
    *(uint8_t*)0x7fff001fef94 = t670;
    *(uint8_t*)0x7fff001fef93 = t671;
    *(uint8_t*)0x7fff001fef92 = t672;
    *(uint8_t*)0x7fff001fef91 = t673;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t674;
    *(uint8_t*)0x7fff001fef9e = t675;
    *(uint8_t*)0x7fff001fef9d = t676;
    *(uint8_t*)0x7fff001fef9c = t677;
    *(uint8_t*)0x7fff001fef9b = t678;
    *(uint8_t*)0x7fff001fef9a = t679;
    *(uint8_t*)0x7fff001fef99 = t680;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t681;
    *(uint8_t*)0x7fff001fefb6 = t682;
    *(uint8_t*)0x7fff001fefb5 = t683;
    *(uint8_t*)0x7fff001fefb4 = t684;
    *(uint8_t*)0x7fff001fefb3 = t685;
    *(uint8_t*)0x7fff001fefb2 = t686;
    *(uint8_t*)0x7fff001fefb1 = t687;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14046d47e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14131530b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14131531c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141eecc25: push rbp
    *(uint8_t*)0x7fff001fee37 = t660;
    *(uint8_t*)0x7fff001fee36 = t661;
    *(uint8_t*)0x7fff001fee35 = t662;
    *(uint8_t*)0x7fff001fee34 = t663;
    *(uint8_t*)0x7fff001fee33 = t664;
    *(uint8_t*)0x7fff001fee32 = t665;
    *(uint8_t*)0x7fff001fee31 = t666;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141eecc35: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x141eecc67: cmp rdx, 0x48
    *(bytes<0>*)<sym> = 0x3a9ae59000;

    // 0x141eecc81: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x71da6e38ef56c864;

    // 0x141eecca1: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xc2278e754bbe0bb2;

    // 0x141eeccb2: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xc2278e754bbe0bb1;

    // 0x141eeccb5: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x141eeccf1: cmp rcx, 0x50
    *(bytes<0>*)<sym> = 0x3a9ae59000;

    // 0x141eeccff: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3007;

    // 0x141eecd0a: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3033;

    // 0x141eecdc2: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3092;

    // 0x141eece26: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3370;

    // 0x141eece37: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3385;

    // 0x141eece3b: mov qword ptr [rsi + rax], rdx
    *(uint64_t*)0x7fff001fedc0 = v2945;

    // 0x141eece53: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x141eece5a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9e8ee95ce48a0a53;

    // 0x141eecf24: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3672;

    // 0x141eecf2b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3685;

    // 0x141eecf77: cmp r9, rcx
    *(bytes<0>*)<sym> = t688;

    // 0x141eecfab: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3845;

    // 0x141eecfb9: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t689;
    *(uint8_t*)0x7fff001fedf6 = t690;
    *(uint8_t*)0x7fff001fedf5 = t691;
    *(uint8_t*)0x7fff001fedf4 = t692;
    *(uint8_t*)0x7fff001fedf3 = t693;
    *(uint8_t*)0x7fff001fedf2 = t694;
    *(uint8_t*)0x7fff001fedf1 = t695;
    *(uint64_t*)0x7fff001fedf0 = v3874;

    // 0x141eed0f3: cmp r8, rcx
    *(bytes<0>*)<sym> = t696;

    // 0x141eed18e: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4415;

    // 0x141eed1a7: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4445;

    // 0x141eed206: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v4362;

    // 0x141eed20a: mov qword ptr [r12 + 0xa8], rbx
    *(uint64_t*)0x7fff001feee8 = v4549;

    // 0x141eed296: mov qword ptr [r12 + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v4673;

    // 0x141eed2d7: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v4749;

    // 0x141eed2f2: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v4786;

    // 0x141eed321: mov qword ptr [r12 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v4831;

    // 0x141eecc25: push rbp
    *(uint8_t*)0x7fff001fee37 = t697;
    *(uint8_t*)0x7fff001fee36 = t698;
    *(uint8_t*)0x7fff001fee35 = t699;
    *(uint8_t*)0x7fff001fee34 = t700;
    *(uint8_t*)0x7fff001fee33 = t701;
    *(uint8_t*)0x7fff001fee32 = t702;
    *(uint8_t*)0x7fff001fee31 = t703;
    *(uint64_t*)0x7fff001fee30 = v4906;

    // 0x141eecc35: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4933;

    // 0x141eecc67: cmp rdx, 0x48
    *(bytes<0>*)<sym> = 0x3f001ff000;

    // 0x141eecc81: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xb54fc2a71e3b1850;

    // 0x141eecca1: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x59ce2e37aa25b9e;

    // 0x141eeccb2: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x59ce2e37aa25b9d;

    // 0x141eeccb5: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4946;

    // 0x141eeccf1: cmp rcx, 0x50
    *(bytes<0>*)<sym> = 0x3f001ff000;

    // 0x141eeccff: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5148;

    // 0x141eecd0a: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v5174;

    // 0x141eecdc2: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v5233;

    // 0x141eece26: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5511;

    // 0x141eece37: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5526;

    // 0x141eece3b: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v5086;

    // 0x141eece53: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v4557;

    // 0x141eece5a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9e8ee95ce48a0a53;

    // 0x141eecf24: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v5813;

    // 0x141eecf2b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5826;

    // 0x141eecf77: cmp r9, rcx
    *(bytes<0>*)<sym> = t704;

    // 0x141eecfa5: movzx ecx, r10b
    *(bytes<0>*)<sym> = t705;
    *(bytes<0>*)<sym> = t706;

    // 0x141eecfa9: and edi, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x141eecfab: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t708;
    *(uint8_t*)0x7fff001fee0e = t709;
    *(uint8_t*)0x7fff001fee0d = t710;
    *(uint8_t*)0x7fff001fee0c = t711;
    *(uint8_t*)0x7fff001fee0b = t712;
    *(uint8_t*)0x7fff001fee0a = t713;
    *(uint8_t*)0x7fff001fee09 = t714;
    *(uint64_t*)0x7fff001fee08 = v5989;

    // 0x141eecfb9: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t715;
    *(uint8_t*)0x7fff001fedf6 = t716;
    *(uint8_t*)0x7fff001fedf5 = t717;
    *(uint8_t*)0x7fff001fedf4 = t718;
    *(uint8_t*)0x7fff001fedf3 = t719;
    *(uint8_t*)0x7fff001fedf2 = t720;
    *(uint8_t*)0x7fff001fedf1 = t721;
    *(uint64_t*)0x7fff001fedf0 = v6018;

    // 0x141eed0f3: cmp r8, rcx
    *(bytes<0>*)<sym> = t722;

    // 0x141eed18e: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v6559;

    // 0x141eed1a7: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6589;

    // 0x141eed206: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t723;
    *(uint8_t*)0x7fff001fee46 = t724;
    *(uint8_t*)0x7fff001fee45 = t725;
    *(uint8_t*)0x7fff001fee44 = t726;
    *(uint8_t*)0x7fff001fee43 = t727;
    *(uint8_t*)0x7fff001fee42 = t728;
    *(uint8_t*)0x7fff001fee41 = t729;
    *(uint64_t*)0x7fff001fee40 = v6506;

    // 0x141eed20a: mov qword ptr [r12 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t730;
    *(uint8_t*)0x7fff001feeee = t731;
    *(uint8_t*)0x7fff001feeed = t732;
    *(uint8_t*)0x7fff001feeec = t733;
    *(uint8_t*)0x7fff001feeeb = t734;
    *(uint8_t*)0x7fff001feeea = t735;
    *(uint8_t*)0x7fff001feee9 = t736;
    *(uint64_t*)0x7fff001feee8 = v6693;

    // 0x141eed296: mov qword ptr [r12 + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v6817;

    // 0x141eed2d7: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t737;
    *(uint8_t*)0x7fff001fefde = t738;
    *(uint8_t*)0x7fff001fefdd = t739;
    *(uint8_t*)0x7fff001fefdc = t740;
    *(uint8_t*)0x7fff001fefdb = t741;
    *(uint8_t*)0x7fff001fefda = t742;
    *(uint8_t*)0x7fff001fefd9 = t743;
    *(uint64_t*)0x7fff001fefd8 = v6893;

    // 0x141eed2f2: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6930;

    // 0x141eed321: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = t744;
    *(uint8_t*)0x7fff001fefee = t745;
    *(uint8_t*)0x7fff001fefed = t746;
    *(uint8_t*)0x7fff001fefec = t747;
    *(uint8_t*)0x7fff001fefeb = t748;
    *(uint8_t*)0x7fff001fefea = t749;
    *(uint8_t*)0x7fff001fefe9 = t750;
    *(uint64_t*)0x7fff001fefe8 = v6975;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v7054;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t751;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v6902;
    *(uint8_t*)0x7fff001ff036 = v6903;
    *(uint8_t*)0x7fff001ff035 = v6904;
    *(uint8_t*)0x7fff001ff034 = v6905;
    *(uint8_t*)0x7fff001ff033 = v6906;
    *(uint8_t*)0x7fff001ff032 = v6907;
    *(uint8_t*)0x7fff001ff031 = v6908;
    *(uint8_t*)0x7fff001ff02f = v2655;
    *(uint8_t*)0x7fff001ff02e = v2656;
    *(uint8_t*)0x7fff001ff02d = v2657;
    *(uint8_t*)0x7fff001ff02c = v2658;
    *(uint8_t*)0x7fff001ff02b = v2659;
    *(uint8_t*)0x7fff001ff02a = v2660;
    *(uint8_t*)0x7fff001ff029 = v2661;
    *(uint128_t*)0x7fff001ff028 = v7080;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t752;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v2625;
    *(uint8_t*)0x7fff001ff00e = v2626;
    *(uint8_t*)0x7fff001ff00d = v2627;
    *(uint8_t*)0x7fff001ff00c = v2628;
    *(uint8_t*)0x7fff001ff00b = v2629;
    *(uint8_t*)0x7fff001ff00a = v2630;
    *(uint8_t*)0x7fff001ff009 = v2631;
    *(uint128_t*)0x7fff001ff008 = v7141;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t753;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v7202;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t754;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v7293;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t755;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v7354;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t756;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v6826;
    *(uint8_t*)0x7fff001fef8e = v6827;
    *(uint8_t*)0x7fff001fef8d = v6828;
    *(uint8_t*)0x7fff001fef8c = v6829;
    *(uint8_t*)0x7fff001fef8b = v6830;
    *(uint8_t*)0x7fff001fef8a = v6831;
    *(uint8_t*)0x7fff001fef89 = v6832;
    *(uint128_t*)0x7fff001fef88 = v7385;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t757;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v7416;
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
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t758;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v6715;
    *(uint8_t*)0x7fff001fef46 = v6716;
    *(uint8_t*)0x7fff001fef45 = v6717;
    *(uint8_t*)0x7fff001fef44 = v6718;
    *(uint8_t*)0x7fff001fef43 = v6719;
    *(uint8_t*)0x7fff001fef42 = v6720;
    *(uint8_t*)0x7fff001fef41 = v6721;
    *(uint8_t*)0x7fff001fef3f = v2285;
    *(uint8_t*)0x7fff001fef3e = v2286;
    *(uint8_t*)0x7fff001fef3d = v2287;
    *(uint8_t*)0x7fff001fef3c = v2288;
    *(uint8_t*)0x7fff001fef3b = v2289;
    *(uint8_t*)0x7fff001fef3a = v2290;
    *(uint8_t*)0x7fff001fef39 = v2291;
    *(uint128_t*)0x7fff001fef38 = v7537;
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
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t759;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2233;
    *(uint8_t*)0x7fff001fef26 = v2234;
    *(uint8_t*)0x7fff001fef25 = v2235;
    *(uint8_t*)0x7fff001fef24 = v2236;
    *(uint8_t*)0x7fff001fef23 = v2237;
    *(uint8_t*)0x7fff001fef22 = v2238;
    *(uint8_t*)0x7fff001fef21 = v2239;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v7598;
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
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t760;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v7689;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t761;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v7750;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t762;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v2075;
    *(uint8_t*)0x7fff001feea6 = v2076;
    *(uint8_t*)0x7fff001feea5 = v2077;
    *(uint8_t*)0x7fff001feea4 = v2078;
    *(uint8_t*)0x7fff001feea3 = v2079;
    *(uint8_t*)0x7fff001feea2 = v2080;
    *(uint8_t*)0x7fff001feea1 = v2081;
    *(uint8_t*)0x7fff001fee9f = v6704;
    *(uint8_t*)0x7fff001fee9e = v6705;
    *(uint8_t*)0x7fff001fee9d = v6706;
    *(uint8_t*)0x7fff001fee9c = v6707;
    *(uint8_t*)0x7fff001fee9b = v6708;
    *(uint8_t*)0x7fff001fee9a = v6709;
    *(uint8_t*)0x7fff001fee99 = v6710;
    *(uint128_t*)0x7fff001fee98 = v7841;

    // 0x14016d8f6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t763;
    *(uint8_t*)0x7fff001fee9e = t764;
    *(uint8_t*)0x7fff001fee9d = t765;
    *(uint8_t*)0x7fff001fee9c = t766;
    *(uint8_t*)0x7fff001fee9b = t767;
    *(uint8_t*)0x7fff001fee9a = t768;
    *(uint8_t*)0x7fff001fee99 = t769;
    *(uint64_t*)0x7fff001fee98 = v7896;

    // 0x14016d907: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t770;
    *(uint8_t*)0x7fff001ff03e = t771;
    *(uint8_t*)0x7fff001ff03d = t772;
    *(uint8_t*)0x7fff001ff03c = t773;
    *(uint8_t*)0x7fff001ff03b = t774;
    *(uint8_t*)0x7fff001ff03a = t775;
    *(uint8_t*)0x7fff001ff039 = t776;
    *(uint64_t*)0x7fff001ff038 = v7917;

    // 0x141127b3d: push rbp
    *(uint8_t*)0x7fff001fee87 = t777;
    *(uint8_t*)0x7fff001fee86 = t778;
    *(uint8_t*)0x7fff001fee85 = t779;
    *(uint8_t*)0x7fff001fee84 = t780;
    *(uint8_t*)0x7fff001fee83 = t781;
    *(uint8_t*)0x7fff001fee82 = t782;
    *(uint8_t*)0x7fff001fee81 = t783;
    *(uint64_t*)0x7fff001fee80 = v7050;

    // 0x141127b4c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee0f = t784;
    *(uint8_t*)0x7fff001fee0e = t785;
    *(uint8_t*)0x7fff001fee0d = t786;
    *(uint8_t*)0x7fff001fee0c = t787;
    *(uint8_t*)0x7fff001fee0b = t788;
    *(uint8_t*)0x7fff001fee0a = t789;
    *(uint8_t*)0x7fff001fee09 = t790;
    *(uint64_t*)0x7fff001fee08 = v7978;

    // 0x141127b55: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee47 = t791;
    *(uint8_t*)0x7fff001fee46 = t792;
    *(uint8_t*)0x7fff001fee45 = t793;
    *(uint8_t*)0x7fff001fee44 = t794;
    *(uint8_t*)0x7fff001fee43 = t795;
    *(uint8_t*)0x7fff001fee42 = t796;
    *(uint8_t*)0x7fff001fee41 = t797;
    *(uint64_t*)0x7fff001fee40 = v7991;

    // 0x141127b61: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fee17 = t798;
    *(uint8_t*)0x7fff001fee16 = t799;
    *(uint8_t*)0x7fff001fee15 = t800;
    *(uint8_t*)0x7fff001fee14 = t801;
    *(uint8_t*)0x7fff001fee13 = t802;
    *(uint8_t*)0x7fff001fee12 = t803;
    *(uint8_t*)0x7fff001fee11 = t804;
    *(uint64_t*)0x7fff001fee10 = v8004;

    // 0x141127b75: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x3d;
    *(uint64_t*)0x7fff001fee18 = v8019;

    // 0x141127b81: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8032;

    // 0x141127b9c: cmp r13, rax
    *(bytes<0>*)<sym> = t805;

    // 0x141127bb2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee27 = t806;
    *(uint8_t*)0x7fff001fee26 = t807;
    *(uint8_t*)0x7fff001fee25 = t808;
    *(uint8_t*)0x7fff001fee24 = t809;
    *(uint8_t*)0x7fff001fee23 = t810;
    *(uint8_t*)0x7fff001fee22 = t811;
    *(uint8_t*)0x7fff001fee21 = t812;
    *(uint64_t*)0x7fff001fee20 = v8017;

    // 0x141127bde: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee6f = t813;
    *(uint8_t*)0x7fff001fee6e = t814;
    *(uint8_t*)0x7fff001fee6d = t815;
    *(uint8_t*)0x7fff001fee6c = t816;
    *(uint8_t*)0x7fff001fee6b = t817;
    *(uint8_t*)0x7fff001fee6a = t818;
    *(uint8_t*)0x7fff001fee69 = t819;
    *(uint64_t*)0x7fff001fee68 = v8120;

    // 0x141127bf9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee2f = t820;
    *(uint8_t*)0x7fff001fee2e = t821;
    *(uint8_t*)0x7fff001fee2d = t822;
    *(uint8_t*)0x7fff001fee2c = t823;
    *(uint8_t*)0x7fff001fee2b = t824;
    *(uint8_t*)0x7fff001fee2a = t825;
    *(uint8_t*)0x7fff001fee29 = t826;
    *(uint64_t*)0x7fff001fee28 = v8141;

    // 0x141127bfd: mov qword ptr [rdx + r10], rsi
    *(uint8_t*)0x7fff001fedb7 = t798;
    *(uint8_t*)0x7fff001fedb6 = t799;
    *(uint8_t*)0x7fff001fedb5 = t800;
    *(uint8_t*)0x7fff001fedb4 = t801;
    *(uint8_t*)0x7fff001fedb3 = t802;
    *(uint8_t*)0x7fff001fedb2 = t803;
    *(uint8_t*)0x7fff001fedb1 = t804;
    *(uint64_t*)0x7fff001fedb0 = v8004;

    // 0x141127c3d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee70 = v8137;

    // 0x141127c41: mov qword ptr [rsi + r10], rdx
    *(uint8_t*)0x7fff001fedb7 = t827;
    *(uint8_t*)0x7fff001fedb6 = t828;
    *(uint8_t*)0x7fff001fedb5 = t829;
    *(uint8_t*)0x7fff001fedb4 = t830;
    *(uint8_t*)0x7fff001fedb3 = t831;
    *(uint8_t*)0x7fff001fedb2 = t832;
    *(uint8_t*)0x7fff001fedb1 = t833;
    *(uint64_t*)0x7fff001fedb0 = v8176;

    // 0x141127c6e: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fedcf = t834;
    *(uint8_t*)0x7fff001fedce = t835;
    *(uint8_t*)0x7fff001fedcd = t836;
    *(uint8_t*)0x7fff001fedcc = t837;
    *(uint8_t*)0x7fff001fedcb = t838;
    *(uint8_t*)0x7fff001fedca = t839;
    *(uint8_t*)0x7fff001fedc9 = t840;
    *(uint64_t*)0x7fff001fedc8 = v8276;

    // 0x141127c79: mov qword ptr [rdx + r10], r8
    *(uint8_t*)0x7fff001fedb7 = t834;
    *(uint8_t*)0x7fff001fedb6 = t835;
    *(uint8_t*)0x7fff001fedb5 = t836;
    *(uint8_t*)0x7fff001fedb4 = t837;
    *(uint8_t*)0x7fff001fedb3 = t838;
    *(uint8_t*)0x7fff001fedb2 = t839;
    *(uint8_t*)0x7fff001fedb1 = t840;
    *(uint64_t*)0x7fff001fedb0 = v8276;

    // 0x141127c8a: cmp r13, rcx
    *(bytes<0>*)<sym> = t841;

    // 0x141127c8d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee7f = t842;
    *(uint8_t*)0x7fff001fee7f = t842;

    // 0x141127c9e: cmp r13, rcx
    *(bytes<0>*)<sym> = t843;

    // 0x141127ca5: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee60 = v8343;

    // 0x141127d5d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fedd7 = t844;
    *(uint8_t*)0x7fff001fedd6 = t845;
    *(uint8_t*)0x7fff001fedd5 = t846;
    *(uint8_t*)0x7fff001fedd4 = t847;
    *(uint8_t*)0x7fff001fedd3 = t848;
    *(uint8_t*)0x7fff001fedd2 = t849;
    *(uint8_t*)0x7fff001fedd1 = t850;
    *(uint64_t*)0x7fff001fedd0 = v8470;

    // 0x141127d78: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fee4f = t851;
    *(uint8_t*)0x7fff001fee4e = t852;
    *(uint8_t*)0x7fff001fee4d = t853;
    *(uint8_t*)0x7fff001fee4c = t854;
    *(uint8_t*)0x7fff001fee4b = t855;
    *(uint8_t*)0x7fff001fee4a = t856;
    *(uint8_t*)0x7fff001fee49 = t857;
    *(uint64_t*)0x7fff001fee48 = v8583;

    // 0x141127dcc: cmp r10, rcx
    *(bytes<0>*)<sym> = t858;

    // 0x141127dd7: and eax, ebx
    *(bytes<0>*)<sym> = t859;

    // 0x141127dd9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t860;
    *(uint8_t*)0x7fff001fee5e = t861;
    *(uint8_t*)0x7fff001fee5d = t862;
    *(uint8_t*)0x7fff001fee5c = t863;
    *(uint8_t*)0x7fff001fee5b = t864;
    *(uint8_t*)0x7fff001fee5a = t865;
    *(uint8_t*)0x7fff001fee59 = t866;
    *(uint64_t*)0x7fff001fee58 = v8709;

    // 0x141127e31: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee57 = t867;
    *(uint8_t*)0x7fff001fee56 = t868;
    *(uint8_t*)0x7fff001fee55 = t869;
    *(uint8_t*)0x7fff001fee54 = t870;
    *(uint8_t*)0x7fff001fee53 = t871;
    *(uint8_t*)0x7fff001fee52 = t872;
    *(uint8_t*)0x7fff001fee51 = t873;
    *(uint64_t*)0x7fff001fee50 = v8815;

    // 0x141127f1d: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedff = t874;
    *(uint8_t*)0x7fff001fedfe = t875;
    *(uint8_t*)0x7fff001fedfd = t876;
    *(uint8_t*)0x7fff001fedfc = t877;
    *(uint8_t*)0x7fff001fedfb = t878;
    *(uint8_t*)0x7fff001fedfa = t879;
    *(uint8_t*)0x7fff001fedf9 = t880;
    *(uint64_t*)0x7fff001fedf8 = v9089;

    // 0x141127f69: cmp r10, rax
    *(bytes<0>*)<sym> = t881;

    // 0x141127f98: and ebx, r8d
    *(bytes<0>*)<sym> = t882;

    // 0x141128007: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fede7 = t883;
    *(uint8_t*)0x7fff001fede6 = t884;
    *(uint8_t*)0x7fff001fede5 = t885;
    *(uint8_t*)0x7fff001fede4 = t886;
    *(uint8_t*)0x7fff001fede3 = t887;
    *(uint8_t*)0x7fff001fede2 = t888;
    *(uint8_t*)0x7fff001fede1 = t889;
    *(uint64_t*)0x7fff001fede0 = v9362;

    // 0x141128028: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001feddf = t890;
    *(uint8_t*)0x7fff001fedde = t891;
    *(uint8_t*)0x7fff001feddd = t892;
    *(uint8_t*)0x7fff001feddc = t893;
    *(uint8_t*)0x7fff001feddb = t894;
    *(uint8_t*)0x7fff001fedda = t895;
    *(uint8_t*)0x7fff001fedd9 = t896;
    *(uint64_t*)0x7fff001fedd8 = v9400;

    // 0x14112802f: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fee37 = t897;
    *(uint8_t*)0x7fff001fee36 = t898;
    *(uint8_t*)0x7fff001fee35 = t899;
    *(uint8_t*)0x7fff001fee34 = t900;
    *(uint8_t*)0x7fff001fee33 = t901;
    *(uint8_t*)0x7fff001fee32 = t902;
    *(uint8_t*)0x7fff001fee31 = t903;
    *(uint64_t*)0x7fff001fee30 = v8045;

    // 0x141128033: mov eax, r13d
    *(bytes<0>*)<sym> = t904;

    // 0x14112803a: and eax, r11d
    *(bytes<0>*)<sym> = t905;

    // 0x14112803d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee07 = t906;
    *(uint8_t*)0x7fff001fee06 = t907;
    *(uint8_t*)0x7fff001fee05 = t908;
    *(uint8_t*)0x7fff001fee04 = t909;
    *(uint8_t*)0x7fff001fee03 = t910;
    *(uint8_t*)0x7fff001fee02 = t911;
    *(uint8_t*)0x7fff001fee01 = t912;
    *(uint64_t*)0x7fff001fee00 = v9437;

    // 0x14112807d: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v7873;

    // 0x1411280aa: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fedf7 = t913;
    *(uint8_t*)0x7fff001fedf6 = t914;
    *(uint8_t*)0x7fff001fedf5 = t915;
    *(uint8_t*)0x7fff001fedf4 = t916;
    *(uint8_t*)0x7fff001fedf3 = t917;
    *(uint8_t*)0x7fff001fedf2 = t918;
    *(uint8_t*)0x7fff001fedf1 = t919;
    *(uint64_t*)0x7fff001fedf0 = v9568;

    // 0x1411280ba: movzx eax, cl
    *(bytes<0>*)<sym> = t920;
    *(bytes<0>*)<sym> = t921;

    // 0x1411280bd: and esi, eax
    *(bytes<0>*)<sym> = t922;

    // 0x1411280c2: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee67 = t923;
    *(uint8_t*)0x7fff001fee66 = t924;
    *(uint8_t*)0x7fff001fee65 = t925;
    *(uint8_t*)0x7fff001fee64 = t926;
    *(uint8_t*)0x7fff001fee63 = t927;
    *(uint8_t*)0x7fff001fee62 = t928;
    *(uint8_t*)0x7fff001fee61 = t929;
    *(uint64_t*)0x7fff001fee60 = v9595;

    // 0x1411281b0: mov ebx, r13d
    *(bytes<0>*)<sym> = t904;

    // 0x1411281cb: movzx r11d, bl
    *(bytes<0>*)<sym> = t930;
    *(bytes<0>*)<sym> = t931;

    // 0x1411281cf: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee6f = t932;
    *(uint8_t*)0x7fff001fee6e = t933;
    *(uint8_t*)0x7fff001fee6d = t934;
    *(uint8_t*)0x7fff001fee6c = t935;
    *(uint8_t*)0x7fff001fee6b = t936;
    *(uint8_t*)0x7fff001fee6a = t937;
    *(uint8_t*)0x7fff001fee69 = t938;
    *(uint64_t*)0x7fff001fee68 = v9914;

    // 0x141128212: mov qword ptr [r13 + rcx], r15
    *(uint8_t*)0x7fff001fedb7 = t939;
    *(uint8_t*)0x7fff001fedb6 = t940;
    *(uint8_t*)0x7fff001fedb5 = t941;
    *(uint8_t*)0x7fff001fedb4 = t942;
    *(uint8_t*)0x7fff001fedb3 = t943;
    *(uint8_t*)0x7fff001fedb2 = t944;
    *(uint8_t*)0x7fff001fedb1 = t945;
    *(uint64_t*)0x7fff001fedb0 = v9982;

    // 0x14112822e: cmp r12, rcx
    *(bytes<0>*)<sym> = t946;

    // 0x14112823b: movzx ecx, r9b
    *(bytes<0>*)<sym> = t947;
    *(bytes<0>*)<sym> = t948;

    // 0x14112823f: and r11d, ecx
    *(bytes<0>*)<sym> = t949;

    // 0x14112824f: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fee3f = t950;
    *(uint8_t*)0x7fff001fee3e = t951;
    *(uint8_t*)0x7fff001fee3d = t952;
    *(uint8_t*)0x7fff001fee3c = t953;
    *(uint8_t*)0x7fff001fee3b = t954;
    *(uint8_t*)0x7fff001fee3a = t955;
    *(uint8_t*)0x7fff001fee39 = t956;
    *(uint64_t*)0x7fff001fee38 = v8139;

    // 0x141128278: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fee4f = t957;
    *(uint8_t*)0x7fff001fee4e = t958;
    *(uint8_t*)0x7fff001fee4d = t959;
    *(uint8_t*)0x7fff001fee4c = t960;
    *(uint8_t*)0x7fff001fee4b = t961;
    *(uint8_t*)0x7fff001fee4a = t962;
    *(uint8_t*)0x7fff001fee49 = t963;
    *(uint64_t*)0x7fff001fee48 = v10112;

    // 0x1411282bb: and r9d, r10d
    *(bytes<0>*)<sym> = t964;

    // 0x141128307: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee5f = t965;
    *(uint8_t*)0x7fff001fee5e = t966;
    *(uint8_t*)0x7fff001fee5d = t967;
    *(uint8_t*)0x7fff001fee5c = t968;
    *(uint8_t*)0x7fff001fee5b = t969;
    *(uint8_t*)0x7fff001fee5a = t970;
    *(uint8_t*)0x7fff001fee59 = t971;
    *(uint64_t*)0x7fff001fee58 = v10207;

    // 0x14112830e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee77 = t972;
    *(uint8_t*)0x7fff001fee76 = t973;
    *(uint8_t*)0x7fff001fee75 = t974;
    *(uint8_t*)0x7fff001fee74 = t975;
    *(uint8_t*)0x7fff001fee73 = t976;
    *(uint8_t*)0x7fff001fee72 = t977;
    *(uint8_t*)0x7fff001fee71 = t978;
    *(uint64_t*)0x7fff001fee70 = v10329;

    // 0x141128346: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee67 = t979;
    *(uint8_t*)0x7fff001fee66 = t980;
    *(uint8_t*)0x7fff001fee65 = t981;
    *(uint8_t*)0x7fff001fee64 = t982;
    *(uint8_t*)0x7fff001fee63 = t983;
    *(uint8_t*)0x7fff001fee62 = t984;
    *(uint8_t*)0x7fff001fee61 = t985;
    *(uint64_t*)0x7fff001fee60 = v10381;

    // 0x14112837b: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee57 = t986;
    *(uint8_t*)0x7fff001fee56 = t987;
    *(uint8_t*)0x7fff001fee55 = t988;
    *(uint8_t*)0x7fff001fee54 = t989;
    *(uint8_t*)0x7fff001fee53 = t990;
    *(uint8_t*)0x7fff001fee52 = t991;
    *(uint8_t*)0x7fff001fee51 = t992;
    *(uint64_t*)0x7fff001fee50 = v10048;

    // 0x14112838c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee47 = t993;
    *(uint8_t*)0x7fff001fee46 = t994;
    *(uint8_t*)0x7fff001fee45 = t995;
    *(uint8_t*)0x7fff001fee44 = t996;
    *(uint8_t*)0x7fff001fee43 = t997;
    *(uint8_t*)0x7fff001fee42 = t998;
    *(uint8_t*)0x7fff001fee41 = t999;
    *(uint64_t*)0x7fff001fee40 = v10475;

    // 0x14112848d: cmp rax, rcx
    *(bytes<0>*)<sym> = t1000;

    // 0x141128490: adc edi, r11d
    *(bytes<0>*)<sym> = t1001;

    // 0x14112850c: cmp r10, rax
    *(bytes<0>*)<sym> = t1002;

    // 0x14112850f: adc ecx, r11d
    *(bytes<0>*)<sym> = t1003;

    // 0x14112853c: mov edx, ecx
    *(bytes<0>*)<sym> = t1004;

    // 0x141128564: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee9f = t1005;
    *(uint8_t*)0x7fff001fee9e = t1006;
    *(uint8_t*)0x7fff001fee9d = t1007;
    *(uint8_t*)0x7fff001fee9c = t1008;
    *(uint8_t*)0x7fff001fee9b = t1009;
    *(uint8_t*)0x7fff001fee9a = t1010;
    *(uint8_t*)0x7fff001fee99 = t1011;
    *(uint64_t*)0x7fff001fee98 = v11067;

    // 0x141128568: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001feea7 = t1012;
    *(uint8_t*)0x7fff001feea6 = t1013;
    *(uint8_t*)0x7fff001feea5 = t1014;
    *(uint8_t*)0x7fff001feea4 = t1015;
    *(uint8_t*)0x7fff001feea3 = t1016;
    *(uint8_t*)0x7fff001feea2 = t1017;
    *(uint8_t*)0x7fff001feea1 = t1018;
    *(uint64_t*)0x7fff001feea0 = v10507;

    // 0x14112856d: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001fef27 = t1019;
    *(uint8_t*)0x7fff001fef26 = t1020;
    *(uint8_t*)0x7fff001fef25 = t1021;
    *(uint8_t*)0x7fff001fef24 = t1022;
    *(uint8_t*)0x7fff001fef23 = t1023;
    *(uint8_t*)0x7fff001fef22 = t1024;
    *(uint8_t*)0x7fff001fef21 = t1025;
    *(uint64_t*)0x7fff001fef20 = v10633;

    // 0x141128575: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001fef47 = t1026;
    *(uint8_t*)0x7fff001fef46 = t1027;
    *(uint8_t*)0x7fff001fef45 = t1028;
    *(uint8_t*)0x7fff001fef44 = t1029;
    *(uint8_t*)0x7fff001fef43 = t1030;
    *(uint8_t*)0x7fff001fef42 = t1031;
    *(uint8_t*)0x7fff001fef41 = t1032;
    *(uint64_t*)0x7fff001fef40 = v10857;

    // 0x14112857d: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef8f = t1033;
    *(uint8_t*)0x7fff001fef8e = t1034;
    *(uint8_t*)0x7fff001fef8d = t1035;
    *(uint8_t*)0x7fff001fef8c = t1036;
    *(uint8_t*)0x7fff001fef8b = t1037;
    *(uint8_t*)0x7fff001fef8a = t1038;
    *(uint8_t*)0x7fff001fef89 = t1039;
    *(uint64_t*)0x7fff001fef88 = v11013;

    // 0x1411285e0: movzx eax, al
    *(bytes<0>*)<sym> = t1040;
    *(bytes<0>*)<sym> = t1041;

    // 0x1411285ed: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001ff00f = t1042;
    *(uint8_t*)0x7fff001ff00e = t1043;
    *(uint8_t*)0x7fff001ff00d = t1044;
    *(uint8_t*)0x7fff001ff00c = t1045;
    *(uint8_t*)0x7fff001ff00b = t1046;
    *(uint8_t*)0x7fff001ff00a = t1047;
    *(uint8_t*)0x7fff001ff009 = t1048;
    *(uint64_t*)0x7fff001ff008 = v11218;

    // 0x141128625: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff037 = t1049;
    *(uint8_t*)0x7fff001ff036 = t1050;
    *(uint8_t*)0x7fff001ff035 = t1051;
    *(uint8_t*)0x7fff001ff034 = t1052;
    *(uint8_t*)0x7fff001ff033 = t1053;
    *(uint8_t*)0x7fff001ff032 = t1054;
    *(uint8_t*)0x7fff001ff031 = t1055;
    *(uint64_t*)0x7fff001ff030 = v11281;

    // 0x1403ae240: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x3a;
    *(uint8_t*)0x7fff001fee91 = 0xe2;
    *(uint64_t*)0x7fff001fee90 = 0x1403ae245;
```
