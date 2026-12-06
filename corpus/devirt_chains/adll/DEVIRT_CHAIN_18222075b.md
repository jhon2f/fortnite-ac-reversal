# Devirtualized pseudocode — chain adll_18222075b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18222075b` |
| seed | `0x86eaa71a5cfcb340` |
| insns_emulated | `1379` |
| expected_insns | `1318` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18221b905` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1201 |
| raw mem_writes | 1651 |
| stmts after lifting | 2852 |
| constant-only writes before fold | 1211 |
| constant-only writes after fold  | 1211 |
| byte-stores coalesced | 174 |
| stmts killed by DCE | 855 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3388 ^ v3386)
    t2 = (v3392 * v3386)
    t3 = (v3403 >> 0x3c)
    t4 = (v3412 >> 0x20)
    t5 = (v3414 >> (zext<64>(extract<7:0>(v3405)) & 0x3f))
    t6 = (v3421 ^ v3399)
    t7 = (v3432 * v3386)
    t8 = (v3445 ^ v3443)
    t9 = (v3447 * v3443)
   t10 = (v3458 >> 0x3c)
   t11 = (v3467 >> 0x20)
   t12 = (v3469 >> (zext<64>(extract<7:0>(v3460)) & 0x3f))
   t13 = (v3476 ^ v3454)
   t14 = (v3483 * v3443)
   t15 = (v3439 ^ v3490)
   t16 = (v3501 ^ v3494)
   t17 = (v3512 ^ v3510)
   t18 = (v3516 * v3510)
   t19 = (v3527 >> 0x3c)
   t20 = (v3536 >> 0x20)
   t21 = (v3538 >> (zext<64>(extract<7:0>(v3529)) & 0x3f))
   t22 = (v3545 ^ v3523)
   t23 = (v3552 * v3510)
   t24 = (v3559 ^ v3490)
   t25 = (v3570 ^ v3563)
   t26 = (v3572 | v3503)
   t27 = concat(0x0, ((v3628 == 1) ? 0x1 : 0x0))
   t28 = (v3634 ^ v3632)
   t29 = (v3647 * v3632)
   t30 = (v3658 >> 0x3c)
   t31 = (v3667 >> 0x20)
   t32 = (v3669 >> (zext<64>(extract<7:0>(v3660)) & 0x3f))
   t33 = (v3676 ^ v3654)
   t34 = (v3683 * v3632)
   t35 = concat(0x0, (0x1 & ((v3628 == 1) ? 0x1 : 0x0)))
   t36 = (v3690 ^ v3490)
   t37 = concat(0x0, ((v3723 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3730)
   t39 = (v3735 ^ v3733)
   t40 = (v3737 * v3733)
   t41 = (v3748 >> 0x3c)
   t42 = (v3768 >> 0x20)
   t43 = (v3770 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t44 = zext<?>(v3784)
   t45 = (v3777 ^ v3744)
   t46 = (v3803 * v3733)
   t47 = (v3810 ^ v3490)
   t48 = (v3840 - v3832)
   t49 = (v3850 + v3842)
   t50 = (v3852 * v3785)
   t51 = (v3860 + v3832)
   t52 = (v3878 ^ v3876)
   t53 = (v3882 * v3876)
   t54 = (v3893 >> 0x3c)
   t55 = (v3902 >> 0x20)
   t56 = (v3904 >> (zext<64>(extract<7:0>(v3895)) & 0x3f))
   t57 = (v3920 ^ v3918)
   t58 = (v3924 * v3918)
   t59 = (v3935 >> 0x3c)
   t60 = (v3944 >> 0x20)
   t61 = (v3946 >> (zext<64>(extract<7:0>(v3937)) & 0x3f))
   t62 = (v3911 ^ v3889)
   t63 = (v3960 * v3876)
   t64 = (v3953 ^ v3931)
   t65 = (v3971 * v3918)
   t66 = (v3967 ^ v3978)
   t67 = (v3989 ^ v3982)
   t68 = (v4000 ^ v3998)
   t69 = (v4002 * v3998)
   t70 = (v4013 >> 0x3c)
   t71 = (v4022 >> 0x20)
   t72 = (v4024 >> (zext<64>(extract<7:0>(v4015)) & 0x3f))
   t73 = (v4031 ^ v4009)
   t74 = (v4038 * v3998)
   t75 = (v4045 ^ v3978)
   t76 = (v4056 ^ v4049)
   t77 = (v4078 - v3872)
   t78 = (v4058 | v3991)
   t79 = concat(0x3e22de, ((v4110 == 1) ? 0x1 : 0x0))
   t80 = (v4116 ^ v4114)
   t81 = (v4129 * v4114)
   t82 = (v4140 >> 0x3c)
   t83 = (v4149 >> 0x20)
   t84 = (v4151 >> (zext<64>(extract<7:0>(v4142)) & 0x3f))
   t85 = (v4158 ^ v4136)
   t86 = (v4165 * v4114)
   t87 = concat(0x3e22de, (((v4110 == 1) ? 0x1 : 0x0) & 0x1))
   t88 = (v4172 ^ v3978)
   t89 = concat(0x0, ((v4198 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4205)
   t91 = zext<?>(v4208)
   t92 = (v4231 ^ v4229)
   t93 = (v4233 * v4229)
   t94 = (v4244 >> 0x3c)
   t95 = (v4253 >> 0x20)
   t96 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
   t97 = (v4262 ^ v4240)
   t98 = (v4269 * v4229)
   t99 = (v4276 ^ v3978)
  t100 = (v4287 - v3872)
  t101 = (v4289 - v4101)
  t102 = (v4329 + v4308)
  t103 = (v4331 * v4216)
  t104 = (v4316 + v4339)
  t105 = (v4635 + v3872)
  t106 = (v4645 - v4637)
  t107 = (v4860 - v3872)
  t108 = (v4862 - v4101)
  t109 = (v4870 - v4339)
  t110 = (v4878 - v4668)
  t111 = (v4894 + v4886)
  t112 = (v4637 + v4410)
  t113 = (v4904 + v4668)
  t114 = (v4912 + v4924)
  t115 = (v4953 - v4946)
  t116 = (v4963 + v4955)
  t117 = (v5037 | v5039)
  t118 = (v5059 | v3785)
  t119 = (v5066 | v5041)
  t120 = (v4965 * v5080)
  t121 = (v5029 + v5087)
  t122 = (v5123 - v5125)
  t123 = (v5127 * v5080)
  t124 = (v5135 + v5125)
  t125 = (v5149 - v5151)
  t126 = (v5153 * v5080)
  t127 = (v5161 + v5151)
  t128 = (v5151 - v4975)
  t129 = (v5192 + v5184)
  t130 = (v5194 * v5080)
  t131 = (v5204 + v5212)
  t132 = (v5272 * v5080)
  t133 = (v5294 + v5280)
  t134 = (v5323 + v5321)
  t135 = (v4993 - v5325)
  t136 = (v5341 + v5333)
  t137 = (v5351 + v4280)
  t138 = (v5353 * v5039)
  t139 = (v5365 - v5361)
  t140 = (v4853 - v5361)
  t141 = (v5381 - v5377)
  t142 = (v5397 + v5389)
  t143 = (v5343 * v5418)
  t144 = (v5002 - v5325)
  t145 = (v5424 - v5420)
  t146 = (v5440 + v5432)
  t147 = (v5420 + v5325)
  t148 = (v5458 + v5450)
  t149 = (v5460 + v5468)
  t150 = (v5493 + v5361)
  t151 = (v5501 + v5377)
  t152 = (v5517 + v5509)
  t153 = (v5570 * v3785)
  t154 = (v5556 - v5578)
  t155 = (v5590 + v5582)
  t156 = (v5592 * v5418)
  t157 = (v5582 - v5600)
  t158 = (v5614 + v5612)
  t159 = (v5628 + v5578)
  t160 = (v5636 + v5600)
  t161 = (v5644 + v5624)
  t162 = (v5660 + v5652)
  t163 = (v5662 + v4934)
  t164 = (v5678 + v5692)
  t165 = zext<?>(v5718)
  t166 = zext<?>(v5749)
  t167 = zext<?>(v5810)
  t168 = zext<?>(v5901)
  t169 = zext<?>(v5962)
  t170 = zext<?>(v6083)
  t171 = zext<?>(v6294)
  t172 = zext<?>(v6325)
  t173 = zext<?>(v6386)
  t174 = zext<?>(v6417)
  t175 = zext<?>(v6478)
  t176 = (v5698 + v5692)
  t177 = (v6501 & 0xfffffffffffffff0)
  t178 = (v6512 - 0x8)
  t179 = (v6531 + v6529)
  t180 = (v6552 + v6529)
  t181 = (v6533 + 0x17fffbd3d)
  t182 = (v6581 + v6573)
  t183 = (v6519 - 0x8)
  t184 = (v6593 - 0xa8)
  t185 = (v6619 ^ v6617)
  t186 = (0xffffffffffffff58 + v6605)
  t187 = (v6628 - v6615)
  t188 = (v6638 - v6621)
  t189 = (v6648 + v6640)
  t190 = concat(0x9362ed1fabb3b6, (((~(v6662) & ~(v6666)) == 1) ? 0x1 : 0x0))
  t191 = concat(0x0, (((~(v6685) & ~(v6689)) == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, ((v6699 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6720)
  t194 = concat(extract<63:8>(v6721), (((v6699 == 1) ? 0x1 : 0x0) | (((~(v6662) & ~(v6666)) == 1) ? 0x1 : 0x0)))
  t195 = zext<?>(v6731)
  t196 = (v6650 * v6732)
  t197 = (v6621 + v6615)
  t198 = (v6749 + v6734)
  t199 = (v6765 ^ v6617)
  t200 = (v6776 + v6769)
  t201 = (v6797 ^ v6617)
  t202 = (v6630 - v6799)
  t203 = (v6814 + v6806)
  t204 = (v6816 * v6732)
  t205 = (v6799 + v6615)
  t206 = (v6828 + v6824)
  t207 = (v6857 ^ v6855)
  t208 = (v6859 * v6855)
  t209 = (v6870 >> 0x3c)
  t210 = (v6879 >> 0x20)
  t211 = (v6881 >> (zext<64>(extract<7:0>(v6872)) & 0x3f))
  t212 = (v6888 ^ v6866)
  t213 = (v6904 ^ v6902)
  t214 = (v6908 * v6902)
  t215 = (v6919 >> 0x3c)
  t216 = (v6928 >> 0x20)
  t217 = (v6930 >> (zext<64>(extract<7:0>(v6921)) & 0x3f))
  t218 = (v6895 * v6855)
  t219 = (v6937 ^ v6915)
  t220 = (v6948 * v6902)
  t221 = (v6955 ^ v6944)
  t222 = (v6968 ^ v6966)
  t223 = (v6970 * v6966)
  t224 = (v6981 >> 0x3c)
  t225 = (v6990 >> 0x20)
  t226 = (v6992 >> (zext<64>(extract<7:0>(v6983)) & 0x3f))
  t227 = (v7006 + v6959)
  t228 = (v6999 ^ v6977)
  t229 = (v7016 * v6966)
  t230 = (v7023 ^ v6944)
  t231 = (v7034 ^ v7027)
  t232 = (v7045 ^ v7043)
  t233 = (v7047 * v7043)
  t234 = (v7058 >> 0x3c)
  t235 = (v7067 >> 0x20)
  t236 = (v7069 >> (zext<64>(extract<7:0>(v7060)) & 0x3f))
  t237 = (v7076 ^ v7054)
  t238 = (v7083 * v7043)
  t239 = (v7090 ^ v6944)
  t240 = (v7101 ^ v7094)
  t241 = (v7103 | v7036)
  t242 = concat(0x0, ((v7122 == 1) ? 0x1 : 0x0))
  t243 = (v7128 ^ v7126)
  t244 = (v7130 * v7126)
  t245 = (v7141 >> 0x3c)
  t246 = (v7150 >> 0x20)
  t247 = (v7152 >> (zext<64>(extract<7:0>(v7143)) & 0x3f))
  t248 = (v7159 ^ v7137)
  t249 = (v7166 * v7126)
  t250 = (v7173 ^ v6944)
  t251 = concat(0x0, ((v7199 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v7203)
  t253 = (v7215 ^ v7213)
  t254 = (v7219 * v7213)
  t255 = (v7230 >> 0x3c)
  t256 = (v7239 >> 0x20)
  t257 = (v7241 >> (zext<64>(extract<7:0>(v7232)) & 0x3f))
  t258 = (v7204 * v7008)
  t259 = (v7248 ^ v7226)
  t260 = (v7259 * v7213)
  t261 = (v7272 ^ v7270)
  t262 = (v7274 * v7270)
  t263 = (v7285 >> 0x3c)
  t264 = (v7294 >> 0x20)
  t265 = (v7296 >> (zext<64>(extract<7:0>(v7287)) & 0x3f))
  t266 = (v7303 ^ v7281)
  t267 = (v7310 * v7270)
  t268 = (v7266 ^ v7317)
  t269 = (v7328 ^ v7321)
  t270 = (v7339 ^ v7337)
  t271 = (v7343 * v7337)
  t272 = (v7354 >> 0x3c)
  t273 = (v7363 >> 0x20)
  t274 = (v7365 >> (zext<64>(extract<7:0>(v7356)) & 0x3f))
  t275 = (v7372 ^ v7350)
  t276 = (v7379 * v7337)
  t277 = (v7386 ^ v7317)
  t278 = (v7397 ^ v7390)
  t279 = zext<?>(v7406)
  t280 = zext<?>(v7409)
  t281 = zext<?>(v7418)
  t282 = (v7432 - v7255)
  t283 = (v7434 + 0x4e51)
  t284 = (v7442 * v7419)
  t285 = (v7399 | v7330)
  t286 = concat(extract<63:8>(v7410), ((v7459 == 1) ? 0x1 : 0x0))
  t287 = (v7465 ^ v7463)
  t288 = (v7478 * v7463)
  t289 = (v7489 >> 0x3c)
  t290 = (v7498 >> 0x20)
  t291 = (v7500 >> (zext<64>(extract<7:0>(v7491)) & 0x3f))
  t292 = (v7507 ^ v7485)
  t293 = (v7514 * v7463)
  t294 = concat(0x0, ((((~(v6685) & ~(v6689)) == 1) ? 0x1 : 0x0) & ((v7459 == 1) ? 0x1 : 0x0)))
  t295 = (v7521 ^ v7317)
  t296 = concat(0x0, ((v7554 == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v7561)
  t298 = (v7566 ^ v7564)
  t299 = (v7568 * v7564)
  t300 = (v7579 >> 0x3c)
  t301 = (v7599 >> 0x20)
  t302 = (v7601 >> (zext<64>(extract<7:0>(v7581)) & 0x3f))
  t303 = zext<?>(v7615)
  t304 = (v7608 ^ v7575)
  t305 = (v7634 * v7564)
  t306 = (v7641 ^ v7317)
  t307 = (v7450 + v7255)
  t308 = (v7671 - v7663)
  t309 = (v7681 + v7673)
  t310 = (v7683 * v7616)
  t311 = (v7691 + v7663)
  t312 = (v7709 ^ v7707)
  t313 = (v7713 * v7707)
  t314 = (v7724 >> 0x3c)
  t315 = (v7733 >> 0x20)
  t316 = (v7735 >> (zext<64>(extract<7:0>(v7726)) & 0x3f))
  t317 = (v7751 ^ v7749)
  t318 = (v7755 * v7749)
  t319 = (v7766 >> 0x3c)
  t320 = (v7775 >> 0x20)
  t321 = (v7777 >> (zext<64>(extract<7:0>(v7768)) & 0x3f))
  t322 = (v7742 ^ v7720)
  t323 = (v7791 * v7707)
  t324 = (v7784 ^ v7762)
  t325 = (v7802 * v7749)
  t326 = (v7798 ^ v7809)
  t327 = (v7820 ^ v7813)
  t328 = (v7831 ^ v7829)
  t329 = (v7833 * v7829)
  t330 = (v7844 >> 0x3c)
  t331 = (v7853 >> 0x20)
  t332 = (v7855 >> (zext<64>(extract<7:0>(v7846)) & 0x3f))
  t333 = (v7862 ^ v7840)
  t334 = (v7869 * v7829)
  t335 = (v7876 ^ v7809)
  t336 = (v7887 ^ v7880)
  t337 = zext<?>(v7898)
  t338 = concat(extract<63:8>(v6767), (((~(v6662) & ~(v6666)) == 1) ? 0x1 : 0x0))
  t339 = concat(extract<63:8>(v7899), (extract<7:0>(v7896) & (((~(v6662) & ~(v6666)) == 1) ? 0x1 : 0x0)))
  t340 = (v7910 - v7703)
  t341 = zext<?>(v7921)
  t342 = (v7912 * v7922)
  t343 = (v7889 | v7822)
  t344 = concat(extract<63:8>(v7899), ((v7944 == 1) ? 0x1 : 0x0))
  t345 = (v7950 ^ v7948)
  t346 = (v7963 * v7948)
  t347 = (v7974 >> 0x3c)
  t348 = (v7983 >> 0x20)
  t349 = (v7985 >> (zext<64>(extract<7:0>(v7976)) & 0x3f))
  t350 = (v7992 ^ v7970)
  t351 = (v7999 * v7948)
  t352 = concat(extract<63:8>(v7899), (((v7944 == 1) ? 0x1 : 0x0) & (((~(v6662) & ~(v6666)) == 1) ? 0x1 : 0x0)))
  t353 = (v8006 ^ v7809)
  t354 = concat(0x0, ((v8032 == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v8039)
  t356 = zext<?>(v8042)
  t357 = (v8065 ^ v8063)
  t358 = (v8067 * v8063)
  t359 = (v8078 >> 0x3c)
  t360 = (v8087 >> 0x20)
  t361 = (v8089 >> (zext<64>(extract<7:0>(v8080)) & 0x3f))
  t362 = (v8096 ^ v8074)
  t363 = (v8103 * v8063)
  t364 = (v8110 ^ v7809)
  t365 = (v8121 - v7703)
  t366 = (v8123 - v7935)
  t367 = (v8163 + v8142)
  t368 = (v8165 * v8050)
  t369 = concat(extract<63:8>(v7899), (((~(v8181) & ~(v8185)) == 1) ? 0x1 : 0x0))
  t370 = (v8204 ^ v8202)
  t371 = (v8206 * v8202)
  t372 = (v8217 >> 0x3c)
  t373 = (v8226 >> 0x20)
  t374 = (v8228 >> (zext<64>(extract<7:0>(v8219)) & 0x3f))
  t375 = (v8235 ^ v8213)
  t376 = (v8311 * v8202)
  t377 = (v8324 ^ v8322)
  t378 = (v8328 * v8322)
  t379 = (v8339 >> 0x3c)
  t380 = (v8348 >> 0x20)
  t381 = (v8350 >> (zext<64>(extract<7:0>(v8341)) & 0x3f))
  t382 = (v8357 ^ v8335)
  t383 = (v8364 * v8322)
  t384 = (v8318 ^ v8371)
  t385 = (v8384 ^ v8382)
  t386 = (v8388 * v8382)
  t387 = (v8399 >> 0x3c)
  t388 = (v8408 >> 0x20)
  t389 = (v8410 >> (zext<64>(extract<7:0>(v8401)) & 0x3f))
  t390 = (v8424 ^ v8375)
  t391 = (v8417 ^ v8395)
  t392 = (v8433 * v8382)
  t393 = (v8440 ^ v8371)
  t394 = (v8451 ^ v8444)
  t395 = zext<?>(v8460)
  t396 = concat(extract<63:8>(v8461), (extract<7:0>(v8187) & (((~(v8181) & ~(v8185)) == 1) ? 0x1 : 0x0)))
  t397 = (v8150 + v8173)
  t398 = (v8470 + v7703)
  t399 = (v8480 - v8472)
  t400 = zext<?>(v8491)
  t401 = (v8482 * v8492)
  t402 = (v8453 | v8426)
  t403 = concat(extract<63:8>(v8509), ((v8514 == 1) ? 0x1 : 0x0))
  t404 = (v8520 ^ v8518)
  t405 = (v8535 * v8518)
  t406 = (v8546 >> 0x3c)
  t407 = (v8555 >> 0x20)
  t408 = (v8557 >> (zext<64>(extract<7:0>(v8548)) & 0x3f))
  t409 = (v8564 ^ v8542)
  t410 = (v8588 * v8518)
  t411 = concat(extract<63:8>(v8509), (((v8514 == 1) ? 0x1 : 0x0) & (((~(v8181) & ~(v8185)) == 1) ? 0x1 : 0x0)))
  t412 = (v8595 ^ v8371)
  t413 = concat(0x0, ((v8628 == 1) ? 0x1 : 0x0))
  t414 = zext<?>(v8633)
  t415 = zext<?>(v8636)
  t416 = (v8522 ^ v8644)
  t417 = (v8646 * v8644)
  t418 = (v8657 >> 0x3c)
  t419 = (v8666 >> 0x20)
  t420 = (v8668 >> (zext<64>(extract<7:0>(v8659)) & 0x3f))
  t421 = (v8675 ^ v8653)
  t422 = (v8682 * v8644)
  t423 = (v8689 ^ v8371)
  t424 = (v8700 - v7703)
  t425 = (v8702 - v7935)
  t426 = (v8710 - v8173)
  t427 = (v8718 - v8505)
  t428 = (v8734 + v8726)
  t429 = (v8472 + v8244)
  t430 = (v8744 + v8505)
  t431 = (v8736 * v8637)
  t432 = (v8752 + v8764)
  t433 = (v8766 + v8760)
  t434 = (v8782 ^ v8784)
  t435 = (v8793 - v8786)
  t436 = (v8803 + v8795)
  t437 = (v8813 ^ v8784)
  t438 = (v8822 ^ v8784)
  t439 = (v8831 ^ v8784)
  t440 = (v8840 ^ v8784)
  t441 = concat(extract<63:8>(v8784), ~(extract<7:0>(v8784)))
  t442 = zext<?>(v8852)
  t443 = zext<?>(v8855)
  t444 = (v8856 | v6707)
  t445 = (v8870 + v8786)
  t446 = (v8880 | v8882)
  t447 = (v8863 | v8492)
  t448 = (v8902 | v7616)
  t449 = (v8909 | v8884)
  t450 = (v8916 | v8637)
  t451 = (v8805 * v8923)
  t452 = (v8872 + v8930)
  t453 = (v8966 - v8968)
  t454 = (v8970 * v8923)
  t455 = (v8978 + v8968)
  t456 = (v8992 - v8994)
  t457 = (v8996 * v8923)
  t458 = (v9004 + v8994)
  t459 = (v8994 - v8815)
  t460 = (v9035 + v9027)
  t461 = (v9045 + v8815)
  t462 = (v9037 * v8923)
  t463 = (v9047 + v9055)
  t464 = (v9093 - v9091)
  t465 = (v9095 - v8824)
  t466 = (v9113 + v9111)
  t467 = (v9115 * v8923)
  t468 = (v8824 + v9091)
  t469 = (v9135 + v9127)
  t470 = (v9137 + v9123)
  t471 = (v9166 + v9164)
  t472 = (v8833 - v9168)
  t473 = (v9184 + v9176)
  t474 = (v9194 + v8114)
  t475 = (v9196 * v8882)
  t476 = (v9208 - v9204)
  t477 = (v9210 * v9218)
  t478 = (v8693 - v9204)
  t479 = (v9224 - v9220)
  t480 = (v9240 + v9232)
  t481 = (v9242 * v8637)
  t482 = (v8637 | v9218)
  t483 = (v9186 * v9261)
  t484 = (v8842 - v9168)
  t485 = (v9267 - v9263)
  t486 = (v9283 + v9275)
  t487 = (v9263 + v9168)
  t488 = (v9301 + v9293)
  t489 = (v9285 * v9254)
  t490 = (v9303 + v9311)
  t491 = (v9164 + v9334)
  t492 = (v9336 + v9204)
  t493 = (v9344 + v9220)
  t494 = (v9360 + v9352)
  t495 = (v9362 + v9250)
  t496 = (v9389 * v9391)
  t497 = (v9391 * v9397)
  t498 = (v9403 + v9399)
  t499 = (v9405 + 0x8429)
  t500 = (v9413 * v7616)
  t501 = (v9399 - v9421)
  t502 = (v9433 + v9425)
  t503 = (v9435 * v9261)
  t504 = (v9425 - v9443)
  t505 = (v9457 + v9455)
  t506 = (v9459 * v9254)
  t507 = (v9393 + v9334)
  t508 = (v9471 + v9421)
  t509 = (v9479 + v9443)
  t510 = (v9487 + v9467)
  t511 = (v9503 + v9495)
  t512 = (v9505 + v8774)
  t513 = (v6607 + 0xa8)
  t514 = (v9523 + 0x8)
  t515 = (v9535 - 0x8)
  t516 = (v9537 + 0x8)
  t517 = (0x1c0 + v9612)
  t518 = (v9613 + 0x8)
  t519 = extract<63:56>(v2056)
  t520 = extract<55:48>(v2056)
  t521 = extract<47:40>(v2056)
  t522 = extract<39:32>(v2056)
  t523 = extract<31:24>(v2056)
  t524 = extract<23:16>(v2056)
  t525 = extract<15:8>(v2056)
  t526 = extract<63:56>(v2055)
  t527 = extract<55:48>(v2055)
  t528 = extract<47:40>(v2055)
  t529 = extract<39:32>(v2055)
  t530 = extract<31:24>(v2055)
  t531 = extract<23:16>(v2055)
  t532 = extract<15:8>(v2055)
  t533 = extract<63:56>(v2049)
  t534 = extract<55:48>(v2049)
  t535 = extract<47:40>(v2049)
  t536 = extract<39:32>(v2049)
  t537 = extract<31:24>(v2049)
  t538 = extract<23:16>(v2049)
  t539 = extract<15:8>(v2049)
  t540 = extract<63:56>(v2053)
  t541 = extract<55:48>(v2053)
  t542 = extract<47:40>(v2053)
  t543 = extract<39:32>(v2053)
  t544 = extract<31:24>(v2053)
  t545 = extract<23:16>(v2053)
  t546 = extract<15:8>(v2053)
  t547 = extract<63:56>(v2054)
  t548 = extract<55:48>(v2054)
  t549 = extract<47:40>(v2054)
  t550 = extract<39:32>(v2054)
  t551 = extract<31:24>(v2054)
  t552 = extract<23:16>(v2054)
  t553 = extract<15:8>(v2054)
  t554 = extract<63:56>(v2050)
  t555 = extract<55:48>(v2050)
  t556 = extract<47:40>(v2050)
  t557 = extract<39:32>(v2050)
  t558 = extract<31:24>(v2050)
  t559 = extract<23:16>(v2050)
  t560 = extract<15:8>(v2050)
  t561 = extract<63:56>(v2059)
  t562 = extract<55:48>(v2059)
  t563 = extract<47:40>(v2059)
  t564 = extract<39:32>(v2059)
  t565 = extract<31:24>(v2059)
  t566 = extract<23:16>(v2059)
  t567 = extract<15:8>(v2059)
  t568 = extract<63:56>(v2058)
  t569 = extract<55:48>(v2058)
  t570 = extract<47:40>(v2058)
  t571 = extract<39:32>(v2058)
  t572 = extract<31:24>(v2058)
  t573 = extract<23:16>(v2058)
  t574 = extract<15:8>(v2058)
  t575 = extract<63:56>(v2057)
  t576 = extract<55:48>(v2057)
  t577 = extract<47:40>(v2057)
  t578 = extract<39:32>(v2057)
  t579 = extract<31:24>(v2057)
  t580 = extract<23:16>(v2057)
  t581 = extract<15:8>(v2057)
  t582 = extract<63:56>(v2048)
  t583 = extract<55:48>(v2048)
  t584 = extract<47:40>(v2048)
  t585 = extract<39:32>(v2048)
  t586 = extract<31:24>(v2048)
  t587 = extract<23:16>(v2048)
  t588 = extract<15:8>(v2048)
  t589 = extract<63:56>(v2051)
  t590 = extract<55:48>(v2051)
  t591 = extract<47:40>(v2051)
  t592 = extract<39:32>(v2051)
  t593 = extract<31:24>(v2051)
  t594 = extract<23:16>(v2051)
  t595 = extract<15:8>(v2051)
  t596 = extract<63:56>(v3514)
  t597 = extract<55:48>(v3514)
  t598 = extract<47:40>(v3514)
  t599 = extract<39:32>(v3514)
  t600 = extract<31:24>(v3514)
  t601 = extract<23:16>(v3514)
  t602 = extract<15:8>(v3514)
  t603 = (v3701 - v3708)
  t604 = (0x1 & ((v3628 == 1) ? 0x1 : 0x0))
  t605 = zext<?>(v3729)
  t606 = (extract<31:0>(v3727) & v3730)
  t607 = extract<63:56>(v3785)
  t608 = extract<55:48>(v3785)
  t609 = extract<47:40>(v3785)
  t610 = extract<39:32>(v3785)
  t611 = extract<31:24>(v3784)
  t612 = extract<23:16>(v3784)
  t613 = extract<15:8>(v3784)
  t614 = extract<63:56>(v3814)
  t615 = extract<55:48>(v3814)
  t616 = extract<47:40>(v3814)
  t617 = extract<39:32>(v3814)
  t618 = extract<31:24>(v3814)
  t619 = extract<23:16>(v3814)
  t620 = extract<15:8>(v3814)
  t621 = extract<63:56>(v3922)
  t622 = extract<55:48>(v3922)
  t623 = extract<47:40>(v3922)
  t624 = extract<39:32>(v3922)
  t625 = extract<31:24>(v3922)
  t626 = extract<23:16>(v3922)
  t627 = extract<15:8>(v3922)
  t628 = (v4183 - v4190)
  t629 = (((v4110 == 1) ? 0x1 : 0x0) & 0x1)
  t630 = zext<?>(v4204)
  t631 = (extract<31:0>(v4202) & v4205)
  t632 = extract<63:56>(v4209)
  t633 = extract<55:48>(v4209)
  t634 = extract<47:40>(v4209)
  t635 = extract<39:32>(v4209)
  t636 = extract<31:24>(v4208)
  t637 = extract<23:16>(v4208)
  t638 = extract<15:8>(v4208)
  t639 = extract<63:56>(v3872)
  t640 = extract<55:48>(v3872)
  t641 = extract<47:40>(v3872)
  t642 = extract<39:32>(v3872)
  t643 = extract<31:24>(v3872)
  t644 = extract<23:16>(v3872)
  t645 = extract<15:8>(v3872)
  t646 = extract<63:56>(v4101)
  t647 = extract<55:48>(v4101)
  t648 = extract<47:40>(v4101)
  t649 = extract<39:32>(v4101)
  t650 = extract<31:24>(v4101)
  t651 = extract<23:16>(v4101)
  t652 = extract<15:8>(v4101)
  t653 = extract<63:56>(v4423)
  t654 = extract<55:48>(v4423)
  t655 = extract<47:40>(v4423)
  t656 = extract<39:32>(v4423)
  t657 = extract<31:24>(v4423)
  t658 = extract<23:16>(v4423)
  t659 = extract<15:8>(v4423)
  t660 = extract<63:56>(v4436)
  t661 = extract<55:48>(v4436)
  t662 = extract<47:40>(v4436)
  t663 = extract<39:32>(v4436)
  t664 = extract<31:24>(v4436)
  t665 = extract<23:16>(v4436)
  t666 = extract<15:8>(v4436)
  t667 = extract<63:56>(v4738)
  t668 = extract<55:48>(v4738)
  t669 = extract<47:40>(v4738)
  t670 = extract<39:32>(v4738)
  t671 = extract<31:24>(v4738)
  t672 = extract<23:16>(v4738)
  t673 = extract<15:8>(v4738)
  t674 = extract<63:56>(v5041)
  t675 = extract<55:48>(v5041)
  t676 = extract<47:40>(v5041)
  t677 = extract<39:32>(v5041)
  t678 = extract<31:24>(v5041)
  t679 = extract<23:16>(v5041)
  t680 = extract<15:8>(v5041)
  t681 = extract<63:56>(v4934)
  t682 = extract<55:48>(v4934)
  t683 = extract<47:40>(v4934)
  t684 = extract<39:32>(v4934)
  t685 = extract<31:24>(v4934)
  t686 = extract<23:16>(v4934)
  t687 = extract<15:8>(v4934)
  t688 = extract<63:56>(v5091)
  t689 = extract<55:48>(v5091)
  t690 = extract<47:40>(v5091)
  t691 = extract<39:32>(v5091)
  t692 = extract<31:24>(v5091)
  t693 = extract<23:16>(v5091)
  t694 = extract<15:8>(v5091)
  t695 = extract<63:56>(v5165)
  t696 = extract<55:48>(v5165)
  t697 = extract<47:40>(v5165)
  t698 = extract<39:32>(v5165)
  t699 = extract<31:24>(v5165)
  t700 = extract<23:16>(v5165)
  t701 = extract<15:8>(v5165)
  t702 = extract<63:56>(v5216)
  t703 = extract<55:48>(v5216)
  t704 = extract<47:40>(v5216)
  t705 = extract<39:32>(v5216)
  t706 = extract<31:24>(v5216)
  t707 = extract<23:16>(v5216)
  t708 = extract<15:8>(v5216)
  t709 = extract<63:56>(v5147)
  t710 = extract<55:48>(v5147)
  t711 = extract<47:40>(v5147)
  t712 = extract<39:32>(v5147)
  t713 = extract<31:24>(v5147)
  t714 = extract<23:16>(v5147)
  t715 = extract<15:8>(v5147)
  t716 = extract<63:56>(v5302)
  t717 = extract<55:48>(v5302)
  t718 = extract<47:40>(v5302)
  t719 = extract<39:32>(v5302)
  t720 = extract<31:24>(v5302)
  t721 = extract<23:16>(v5302)
  t722 = extract<15:8>(v5302)
  t723 = extract<63:56>(v5472)
  t724 = extract<55:48>(v5472)
  t725 = extract<47:40>(v5472)
  t726 = extract<39:32>(v5472)
  t727 = extract<31:24>(v5472)
  t728 = extract<23:16>(v5472)
  t729 = extract<15:8>(v5472)
  t730 = extract<63:56>(v5527)
  t731 = extract<55:48>(v5527)
  t732 = extract<47:40>(v5527)
  t733 = extract<39:32>(v5527)
  t734 = extract<31:24>(v5527)
  t735 = extract<23:16>(v5527)
  t736 = extract<15:8>(v5527)
  t737 = concat(v5481, v5482, v5483, v5484, v5485, v5486, v5487, v5488, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t738 = concat(v5311, v5312, v5313, v5314, v5315, v5316, v5317, v5318, v2588, v2589, v2590, v2591, v2592, v2593, v2594, v2595)
  t739 = concat(v5236, v5237, v5238, v5239, v5240, v5241, v5242, v5243, v5225, v5226, v5227, v5228, v5229, v5230, v5231, v5232)
  t740 = concat(v2462, v2463, v2464, v2465, v2466, v2467, v2468, v2469, v2443, v2444, v2445, v2446, v2447, v2448, v2449, v2450)
  t741 = concat(v2413, v2414, v2415, v2416, v2417, v2418, v2419, v2420, v2402, v2403, v2404, v2405, v2406, v2407, v2408, v2409)
  t742 = concat(v2334, v2335, v2336, v2337, v2338, v2339, v2340, v2341, v2315, v2316, v2317, v2318, v2319, v2320, v2321, v2322)
  t743 = concat(v5174, v5175, v5176, v5177, v5178, v5179, v5180, v5181, v2179, v2180, v2181, v2182, v2183, v2184, v2185, v2186)
  t744 = concat(v2187, v2188, v2189, v2190, v2191, v2192, v2193, v2194, v2168, v2169, v2170, v2171, v2172, v2173, v2174, v2175)
  t745 = concat(v2138, v2139, v2140, v2141, v2142, v2143, v2144, v2145, v5113, v5114, v5115, v5116, v5117, v5118, v5119, v5120)
  t746 = concat(v2116, v2117, v2118, v2119, v2120, v2121, v2122, v2123, v2097, v2098, v2099, v2100, v2101, v2102, v2103, v2104)
  t747 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5102, v5103, v5104, v5105, v5106, v5107, v5108, v5109)
  t748 = extract<63:56>(v6533)
  t749 = extract<55:48>(v6533)
  t750 = extract<47:40>(v6533)
  t751 = extract<39:32>(v6533)
  t752 = extract<31:24>(v6533)
  t753 = extract<23:16>(v6533)
  t754 = extract<15:8>(v6533)
  t755 = extract<63:56>(v6554)
  t756 = extract<55:48>(v6554)
  t757 = extract<47:40>(v6554)
  t758 = extract<39:32>(v6554)
  t759 = extract<31:24>(v6554)
  t760 = extract<23:16>(v6554)
  t761 = extract<15:8>(v6554)
  t762 = extract<63:56>(v5688)
  t763 = extract<55:48>(v5688)
  t764 = extract<47:40>(v5688)
  t765 = extract<39:32>(v5688)
  t766 = extract<31:24>(v5688)
  t767 = extract<23:16>(v5688)
  t768 = extract<15:8>(v5688)
  t769 = (v6617 - v6658)
  t770 = (v6617 - v6674)
  t771 = (v6617 - v6695)
  t772 = extract<31:0>(v6707)
  t773 = (((v6699 == 1) ? 0x1 : 0x0) | (((~(v6662) & ~(v6666)) == 1) ? 0x1 : 0x0))
  t774 = zext<?>(v6730)
  t775 = extract<63:56>(v6778)
  t776 = extract<55:48>(v6778)
  t777 = extract<47:40>(v6778)
  t778 = extract<39:32>(v6778)
  t779 = extract<31:24>(v6778)
  t780 = extract<23:16>(v6778)
  t781 = extract<15:8>(v6778)
  t782 = extract<63:56>(v6836)
  t783 = extract<55:48>(v6836)
  t784 = extract<47:40>(v6836)
  t785 = extract<39:32>(v6836)
  t786 = extract<31:24>(v6836)
  t787 = extract<23:16>(v6836)
  t788 = extract<15:8>(v6836)
  t789 = (v7177 - v7184)
  t790 = (extract<31:0>(v7201) & extract<31:0>(v7124))
  t791 = extract<31:0>(v6767)
  t792 = (v7406 & extract<31:0>(v6691))
  t793 = extract<7:0>(v7409)
  t794 = zext<?>(v7417)
  t795 = extract<63:56>(v7419)
  t796 = extract<55:48>(v7419)
  t797 = extract<47:40>(v7419)
  t798 = extract<39:32>(v7419)
  t799 = extract<31:24>(v7418)
  t800 = extract<23:16>(v7418)
  t801 = extract<15:8>(v7418)
  t802 = extract<63:56>(v7341)
  t803 = extract<55:48>(v7341)
  t804 = extract<47:40>(v7341)
  t805 = extract<39:32>(v7341)
  t806 = extract<31:24>(v7341)
  t807 = extract<23:16>(v7341)
  t808 = extract<15:8>(v7341)
  t809 = (v7532 - v7539)
  t810 = ((((~(v6685) & ~(v6689)) == 1) ? 0x1 : 0x0) & ((v7459 == 1) ? 0x1 : 0x0))
  t811 = zext<?>(v7560)
  t812 = extract<63:56>(v6510)
  t813 = extract<55:48>(v6510)
  t814 = extract<47:40>(v6510)
  t815 = extract<39:32>(v6510)
  t816 = extract<31:24>(v6510)
  t817 = extract<23:16>(v6510)
  t818 = extract<15:8>(v6510)
  t819 = (extract<31:0>(v7558) & v7561)
  t820 = extract<63:56>(v7616)
  t821 = extract<55:48>(v7616)
  t822 = extract<47:40>(v7616)
  t823 = extract<39:32>(v7616)
  t824 = extract<31:24>(v7615)
  t825 = extract<23:16>(v7615)
  t826 = extract<15:8>(v7615)
  t827 = extract<63:56>(v7645)
  t828 = extract<55:48>(v7645)
  t829 = extract<47:40>(v7645)
  t830 = extract<39:32>(v7645)
  t831 = extract<31:24>(v7645)
  t832 = extract<23:16>(v7645)
  t833 = extract<15:8>(v7645)
  t834 = extract<31:0>(v7896)
  t835 = (extract<7:0>(v7896) & (((~(v6662) & ~(v6666)) == 1) ? 0x1 : 0x0))
  t836 = zext<?>(v7920)
  t837 = extract<63:56>(v7922)
  t838 = extract<55:48>(v7922)
  t839 = extract<47:40>(v7922)
  t840 = extract<39:32>(v7922)
  t841 = extract<31:24>(v7921)
  t842 = extract<23:16>(v7921)
  t843 = extract<15:8>(v7921)
  t844 = extract<63:56>(v7753)
  t845 = extract<55:48>(v7753)
  t846 = extract<47:40>(v7753)
  t847 = extract<39:32>(v7753)
  t848 = extract<31:24>(v7753)
  t849 = extract<23:16>(v7753)
  t850 = extract<15:8>(v7753)
  t851 = (v8017 - v8024)
  t852 = (((v7944 == 1) ? 0x1 : 0x0) & (((~(v6662) & ~(v6666)) == 1) ? 0x1 : 0x0))
  t853 = zext<?>(v8038)
  t854 = (extract<31:0>(v8036) & v8039)
  t855 = extract<63:56>(v8043)
  t856 = extract<55:48>(v8043)
  t857 = extract<47:40>(v8043)
  t858 = extract<39:32>(v8043)
  t859 = extract<31:24>(v8042)
  t860 = extract<23:16>(v8042)
  t861 = extract<15:8>(v8042)
  t862 = extract<63:56>(v7703)
  t863 = extract<55:48>(v7703)
  t864 = extract<47:40>(v7703)
  t865 = extract<39:32>(v7703)
  t866 = extract<31:24>(v7703)
  t867 = extract<23:16>(v7703)
  t868 = extract<15:8>(v7703)
  t869 = extract<63:56>(v7935)
  t870 = extract<55:48>(v7935)
  t871 = extract<47:40>(v7935)
  t872 = extract<39:32>(v7935)
  t873 = extract<31:24>(v7935)
  t874 = extract<23:16>(v7935)
  t875 = extract<15:8>(v7935)
  t876 = (v7896 - v8177)
  t877 = extract<63:56>(v7896)
  t878 = extract<55:48>(v7896)
  t879 = extract<47:40>(v7896)
  t880 = extract<39:32>(v7896)
  t881 = extract<31:24>(v7896)
  t882 = extract<23:16>(v7896)
  t883 = extract<15:8>(v7896)
  t884 = extract<63:56>(v8244)
  t885 = extract<55:48>(v8244)
  t886 = extract<47:40>(v8244)
  t887 = extract<39:32>(v8244)
  t888 = extract<31:24>(v8244)
  t889 = extract<23:16>(v8244)
  t890 = extract<15:8>(v8244)
  t891 = extract<63:56>(v8257)
  t892 = extract<55:48>(v8257)
  t893 = extract<47:40>(v8257)
  t894 = extract<39:32>(v8257)
  t895 = extract<31:24>(v8257)
  t896 = extract<23:16>(v8257)
  t897 = extract<15:8>(v8257)
  t898 = extract<63:56>(v8270)
  t899 = extract<55:48>(v8270)
  t900 = extract<47:40>(v8270)
  t901 = extract<39:32>(v8270)
  t902 = extract<31:24>(v8270)
  t903 = extract<23:16>(v8270)
  t904 = extract<15:8>(v8270)
  t905 = extract<63:56>(v8298)
  t906 = extract<55:48>(v8298)
  t907 = extract<47:40>(v8298)
  t908 = extract<39:32>(v8298)
  t909 = extract<31:24>(v8298)
  t910 = extract<23:16>(v8298)
  t911 = extract<15:8>(v8298)
  t912 = extract<31:0>(v8187)
  t913 = (extract<7:0>(v8187) & (((~(v8181) & ~(v8185)) == 1) ? 0x1 : 0x0))
  t914 = zext<?>(v8490)
  t915 = extract<63:56>(v8492)
  t916 = extract<55:48>(v8492)
  t917 = extract<47:40>(v8492)
  t918 = extract<39:32>(v8492)
  t919 = extract<31:24>(v8491)
  t920 = extract<23:16>(v8491)
  t921 = extract<15:8>(v8491)
  t922 = extract<63:56>(v8386)
  t923 = extract<55:48>(v8386)
  t924 = extract<47:40>(v8386)
  t925 = extract<39:32>(v8386)
  t926 = extract<31:24>(v8386)
  t927 = extract<23:16>(v8386)
  t928 = extract<15:8>(v8386)
  t929 = extract<63:56>(v8575)
  t930 = extract<55:48>(v8575)
  t931 = extract<47:40>(v8575)
  t932 = extract<39:32>(v8575)
  t933 = extract<31:24>(v8575)
  t934 = extract<23:16>(v8575)
  t935 = extract<15:8>(v8575)
  t936 = (v8606 - v8613)
  t937 = (((v8514 == 1) ? 0x1 : 0x0) & (((~(v8181) & ~(v8185)) == 1) ? 0x1 : 0x0))
  t938 = zext<?>(v8632)
  t939 = (extract<31:0>(v8630) & v8633)
  t940 = ~(extract<7:0>(v8784))
  t941 = zext<?>(v8851)
  t942 = (v8852 & 0x1)
  t943 = extract<63:56>(v8884)
  t944 = extract<55:48>(v8884)
  t945 = extract<47:40>(v8884)
  t946 = extract<39:32>(v8884)
  t947 = extract<31:24>(v8884)
  t948 = extract<23:16>(v8884)
  t949 = extract<15:8>(v8884)
  t950 = extract<63:56>(v8774)
  t951 = extract<55:48>(v8774)
  t952 = extract<47:40>(v8774)
  t953 = extract<39:32>(v8774)
  t954 = extract<31:24>(v8774)
  t955 = extract<23:16>(v8774)
  t956 = extract<15:8>(v8774)
  t957 = extract<63:56>(v8934)
  t958 = extract<55:48>(v8934)
  t959 = extract<47:40>(v8934)
  t960 = extract<39:32>(v8934)
  t961 = extract<31:24>(v8934)
  t962 = extract<23:16>(v8934)
  t963 = extract<15:8>(v8934)
  t964 = extract<63:56>(v9008)
  t965 = extract<55:48>(v9008)
  t966 = extract<47:40>(v9008)
  t967 = extract<39:32>(v9008)
  t968 = extract<31:24>(v9008)
  t969 = extract<23:16>(v9008)
  t970 = extract<15:8>(v9008)
  t971 = extract<63:56>(v9059)
  t972 = extract<55:48>(v9059)
  t973 = extract<47:40>(v9059)
  t974 = extract<39:32>(v9059)
  t975 = extract<31:24>(v9059)
  t976 = extract<23:16>(v9059)
  t977 = extract<15:8>(v9059)
  t978 = extract<63:56>(v8990)
  t979 = extract<55:48>(v8990)
  t980 = extract<47:40>(v8990)
  t981 = extract<39:32>(v8990)
  t982 = extract<31:24>(v8990)
  t983 = extract<23:16>(v8990)
  t984 = extract<15:8>(v8990)
  t985 = extract<63:56>(v9145)
  t986 = extract<55:48>(v9145)
  t987 = extract<47:40>(v9145)
  t988 = extract<39:32>(v9145)
  t989 = extract<31:24>(v9145)
  t990 = extract<23:16>(v9145)
  t991 = extract<15:8>(v9145)
  t992 = extract<63:56>(v9315)
  t993 = extract<55:48>(v9315)
  t994 = extract<47:40>(v9315)
  t995 = extract<39:32>(v9315)
  t996 = extract<31:24>(v9315)
  t997 = extract<23:16>(v9315)
  t998 = extract<15:8>(v9315)
  t999 = extract<63:56>(v9370)
  t1000 = extract<55:48>(v9370)
  t1001 = extract<47:40>(v9370)
  t1002 = extract<39:32>(v9370)
  t1003 = extract<31:24>(v9370)
  t1004 = extract<23:16>(v9370)
  t1005 = extract<15:8>(v9370)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x180054ce6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822dbf7e: mov rbp, rsp
    rbp = v2770;

    // 0x1822dbf88: mov r8, qword ptr [r12 + 0x148]
    r8 = v2484;

    // 0x1822dbf90: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1822dbfaf: mov rax, rcx
    rax = v2807;

    // 0x1822dbfe7: mov r11, qword ptr [r12 + 0x188]
    r11 = v2598;

    // 0x1822dc013: imul rsi, rdi
    rsi = v2827;

    // 0x1822dc02e: mov rax, r9
    rax = v2794;

    // 0x1822dc062: imul rsi, rdi
    rsi = v2990;

    // 0x1822dc07d: mov r8, r11
    r8 = v2870;

    // 0x1822dc080: xor r8, rdi
    r8 = v3029;

    // 0x1822dc087: mov rcx, r8
    rcx = v3040;

    // 0x1822dc08e: mov rsi, r8
    rsi = v3040;

    // 0x1822dc0a5: mov r10, r11
    r10 = v2870;

    // 0x1822dc0a8: mov r13, r11
    r13 = v2870;

    // 0x1822dc0ab: xor r10, r9
    r10 = v3076;

    // 0x1822dc0b2: mov rcx, r10
    rcx = v3089;

    // 0x1822dc0b9: mov r8, r10
    r8 = v3089;

    // 0x1822dc0db: mov r10, r11
    r10 = v2870;

    // 0x1822dc0de: xor r10, r9
    r10 = v3140;

    // 0x1822dc0e5: mov rcx, r10
    rcx = v3151;

    // 0x1822dc0ec: mov r11, r10
    r11 = v3151;

    // 0x1822dc124: mov r10, r13
    r10 = v3080;

    // 0x1822dc127: xor r10, r9
    r10 = v3217;

    // 0x1822dc12e: mov rcx, r10
    rcx = v3228;

    // 0x1822dc135: mov r11, r10
    r11 = v3228;

    // 0x1822dc168: mov r9, r13
    r9 = v3080;

    // 0x1822dc16b: xor r9, r8
    r9 = v3300;

    // 0x1822dc172: mov rcx, r9
    rcx = v3311;

    // 0x1822dc179: mov r10, r9
    r10 = v3311;

    // 0x1822dc1a2: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x1822dc1b4: mov r10, rcx
    r10 = v3384;

    // 0x1822dc1b7: mov r11, rcx
    r11 = v3384;

    // 0x1822dc1ba: xor r10, r8
    r10 = t1;

    // 0x1822dc1bd: imul r10, r8
    r10 = t2;

    // 0x1822dc1c1: mov rcx, r10
    rcx = v3399;

    // 0x1822dc1c4: shr rcx, 0x3c
    rcx = t3;

    // 0x1822dc1c8: mov r9, r10
    r9 = v3399;

    // 0x1822dc1cb: shr r9, 0x20
    r9 = t4;

    // 0x1822dc1cf: shr r9, cl
    r9 = t5;

    // 0x1822dc1d6: xor r9, r10
    r9 = t6;

    // 0x1822dc1d9: imul r9, r8
    r9 = t7;

    // 0x1822dc1e7: mov r10, r11
    r10 = v3390;

    // 0x1822dc1ea: xor r10, r8
    r10 = t8;

    // 0x1822dc1ed: imul r10, r8
    r10 = t9;

    // 0x1822dc1f1: mov rcx, r10
    rcx = v3454;

    // 0x1822dc1f4: shr rcx, 0x3c
    rcx = t10;

    // 0x1822dc1f8: mov rdi, r10
    rdi = v3454;

    // 0x1822dc1fb: shr rdi, 0x20
    rdi = t11;

    // 0x1822dc1ff: shr rdi, cl
    rdi = t12;

    // 0x1822dc202: xor rdi, r10
    rdi = t13;

    // 0x1822dc205: imul rdi, r8
    rdi = t14;

    // 0x1822dc209: xor r9, rdi
    r9 = t15;

    // 0x1822dc216: xor r8, r9
    r8 = t16;

    // 0x1822dc223: mov r10, r11
    r10 = v3390;

    // 0x1822dc226: mov r14, r11
    r14 = v3390;

    // 0x1822dc229: xor r10, r9
    r10 = t17;

    // 0x1822dc22c: imul r10, r9
    r10 = t18;

    // 0x1822dc230: mov rcx, r10
    rcx = v3523;

    // 0x1822dc233: shr rcx, 0x3c
    rcx = t19;

    // 0x1822dc237: mov r11, r10
    r11 = v3523;

    // 0x1822dc23a: shr r11, 0x20
    r11 = t20;

    // 0x1822dc23e: shr r11, cl
    r11 = t21;

    // 0x1822dc241: xor r11, r10
    r11 = t22;

    // 0x1822dc244: imul r11, r9
    r11 = t23;

    // 0x1822dc248: xor r11, rdi
    r11 = t24;

    // 0x1822dc255: xor rcx, r11
    rcx = t25;

    // 0x1822dc271: sub r9, rsi
    r9 = v3601;

    // 0x1822dc27b: imul r9, r10
    r9 = v3611;

    // 0x1822dc27f: or rcx, r8
    rcx = t26;

    // 0x1822dc282: sete bl
    rbx = t27;

    // 0x1822dc28f: mov r10, r14
    r10 = v3514;

    // 0x1822dc296: xor r10, r8
    r10 = t28;

    // 0x1822dc299: imul r10, r8
    r10 = t29;

    // 0x1822dc29d: mov rcx, r10
    rcx = v3654;

    // 0x1822dc2a0: shr rcx, 0x3c
    rcx = t30;

    // 0x1822dc2a4: mov r11, r10
    r11 = v3654;

    // 0x1822dc2a7: shr r11, 0x20
    r11 = t31;

    // 0x1822dc2ab: shr r11, cl
    r11 = t32;

    // 0x1822dc2ae: xor r11, r10
    r11 = t33;

    // 0x1822dc2b1: imul r11, r8
    r11 = t34;

    // 0x1822dc2b5: and dl, bl
    rdx = t35;

    // 0x1822dc2b7: xor r11, rdi
    r11 = t36;

    // 0x1822dc2ca: sete r8b
    r8 = t37;

    // 0x1822dc2ce: mov r11, r8
    r11 = v3725;

    // 0x1822dc2d1: movzx edx, dl
    rdx = t38;

    // 0x1822dc2de: mov r10, r14
    r10 = v3514;

    // 0x1822dc2e1: xor r10, r8
    r10 = t39;

    // 0x1822dc2e4: imul r10, r8
    r10 = t40;

    // 0x1822dc2e8: mov rcx, r10
    rcx = v3744;

    // 0x1822dc2eb: shr rcx, 0x3c
    rcx = t41;

    // 0x1822dc2f3: mov rbx, r10
    rbx = v3744;

    // 0x1822dc2f6: shr rbx, 0x20
    rbx = t42;

    // 0x1822dc2fa: shr rbx, cl
    rbx = t43;

    // 0x1822dc2fd: and r11d, edx
    r11 = t44;

    // 0x1822dc304: xor rbx, r10
    rbx = t45;

    // 0x1822dc307: imul rbx, r8
    rbx = t46;

    // 0x1822dc30b: xor rbx, rdi
    rbx = t47;

    // 0x1822dc312: add r9, rsi
    r9 = v3619;

    // 0x1822dc315: mov rcx, rbx
    rcx = v3814;

    // 0x1822dc318: sub rcx, r9
    rcx = t48;

    // 0x1822dc325: add rdx, rcx
    rdx = t49;

    // 0x1822dc328: imul rdx, r11
    rdx = t50;

    // 0x1822dc32c: add rdx, r9
    rdx = t51;

    // 0x1822dc32f: mov r14, rdx
    r14 = v3864;

    // 0x1822dc332: mov rcx, qword ptr [r12 + 0x168]
    rcx = v2051;

    // 0x1822dc344: mov r9, rcx
    r9 = v3874;

    // 0x1822dc347: mov rdx, rcx
    rdx = v3874;

    // 0x1822dc34a: xor r9, rdi
    r9 = t52;

    // 0x1822dc34d: imul r9, rdi
    r9 = t53;

    // 0x1822dc351: mov rcx, r9
    rcx = v3889;

    // 0x1822dc354: shr rcx, 0x3c
    rcx = t54;

    // 0x1822dc358: mov rsi, r9
    rsi = v3889;

    // 0x1822dc35b: shr rsi, 0x20
    rsi = t55;

    // 0x1822dc35f: shr rsi, cl
    rsi = t56;

    // 0x1822dc36c: mov r11, rdx
    r11 = v3880;

    // 0x1822dc36f: mov r8, rdx
    r8 = v3880;

    // 0x1822dc372: xor r11, r10
    r11 = t57;

    // 0x1822dc375: imul r11, r10
    r11 = t58;

    // 0x1822dc379: mov rcx, r11
    rcx = v3931;

    // 0x1822dc37c: shr rcx, 0x3c
    rcx = t59;

    // 0x1822dc380: mov rdx, r11
    rdx = v3931;

    // 0x1822dc383: shr rdx, 0x20
    rdx = t60;

    // 0x1822dc387: shr rdx, cl
    rdx = t61;

    // 0x1822dc38a: xor rsi, r9
    rsi = t62;

    // 0x1822dc38d: imul rsi, rdi
    rsi = t63;

    // 0x1822dc391: xor rdx, r11
    rdx = t64;

    // 0x1822dc394: imul rdx, r10
    rdx = t65;

    // 0x1822dc398: xor rsi, rdx
    rsi = t66;

    // 0x1822dc3a5: xor rdi, rsi
    rdi = t67;

    // 0x1822dc3b2: mov r9, r8
    r9 = v3922;

    // 0x1822dc3b5: xor r9, rsi
    r9 = t68;

    // 0x1822dc3b8: imul r9, rsi
    r9 = t69;

    // 0x1822dc3bc: mov rcx, r9
    rcx = v4009;

    // 0x1822dc3bf: shr rcx, 0x3c
    rcx = t70;

    // 0x1822dc3c3: mov r10, r9
    r10 = v4009;

    // 0x1822dc3c6: shr r10, 0x20
    r10 = t71;

    // 0x1822dc3ca: shr r10, cl
    r10 = t72;

    // 0x1822dc3cd: xor r10, r9
    r10 = t73;

    // 0x1822dc3d0: imul r10, rsi
    r10 = t74;

    // 0x1822dc3d4: xor r10, rdx
    r10 = t75;

    // 0x1822dc3e1: xor rcx, r10
    rcx = t76;

    // 0x1822dc3e4: mov r11, rax
    r11 = v2941;

    // 0x1822dc3f9: sub r9, r14
    r9 = t77;

    // 0x1822dc403: imul r9, rsi
    r9 = v4080;

    // 0x1822dc407: or rcx, rdi
    rcx = t78;

    // 0x1822dc40a: sete bl
    rbx = t79;

    // 0x1822dc417: mov rdi, r8
    rdi = v3922;

    // 0x1822dc41e: xor rdi, rsi
    rdi = t80;

    // 0x1822dc421: imul rdi, rsi
    rdi = t81;

    // 0x1822dc425: mov rcx, rdi
    rcx = v4136;

    // 0x1822dc428: shr rcx, 0x3c
    rcx = t82;

    // 0x1822dc42c: mov r10, rdi
    r10 = v4136;

    // 0x1822dc42f: shr r10, 0x20
    r10 = t83;

    // 0x1822dc433: shr r10, cl
    r10 = t84;

    // 0x1822dc436: xor r10, rdi
    r10 = t85;

    // 0x1822dc439: imul r10, rsi
    r10 = t86;

    // 0x1822dc43d: and bl, al
    rbx = t87;

    // 0x1822dc43f: xor r10, rdx
    r10 = t88;

    // 0x1822dc454: sete cl
    rcx = t89;

    // 0x1822dc457: movzx eax, bl
    rax = t90;

    // 0x1822dc45a: and ecx, eax
    rcx = t91;

    // 0x1822dc45c: mov rdi, rcx
    rdi = v4209;

    // 0x1822dc46d: mov rsi, r8
    rsi = v3922;

    // 0x1822dc470: xor rsi, rax
    rsi = t92;

    // 0x1822dc473: imul rsi, rax
    rsi = t93;

    // 0x1822dc477: mov rcx, rsi
    rcx = v4240;

    // 0x1822dc47a: shr rcx, 0x3c
    rcx = t94;

    // 0x1822dc47e: mov r12, rsi
    r12 = v4240;

    // 0x1822dc481: shr r12, 0x20
    r12 = t95;

    // 0x1822dc485: shr r12, cl
    r12 = t96;

    // 0x1822dc488: xor r12, rsi
    r12 = t97;

    // 0x1822dc48b: imul r12, rax
    r12 = t98;

    // 0x1822dc48f: xor r12, rdx
    r12 = t99;

    // 0x1822dc492: mov rax, r12
    rax = v4280;

    // 0x1822dc495: sub rax, r14
    rax = t100;

    // 0x1822dc49c: sub rax, r9
    rax = t101;

    // 0x1822dc49f: mov r8, r9
    r8 = v4101;

    // 0x1822dc4b0: add r9, rax
    r9 = t102;

    // 0x1822dc4b3: imul r9, rdi
    r9 = t103;

    // 0x1822dc4c4: mov rsi, r11
    rsi = v4065;

    // 0x1822dc4d8: mov r11, r13
    r11 = v3080;

    // 0x1822dc4db: xor r11, rdi
    r11 = v4368;

    // 0x1822dc4e2: mov rcx, r11
    rcx = v4379;

    // 0x1822dc4e9: mov rdx, r11
    rdx = v4379;

    // 0x1822dc4f3: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x1822dc4f7: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1822dc4fe: mov rcx, qword ptr [rax + 0x30]
    rcx = v2049;

    // 0x1822dc506: mov rcx, qword ptr [rax + 0x68]
    rcx = v2050;

    // 0x1822dc50e: mov rcx, qword ptr [rax + 0x190]
    rcx = v2652;

    // 0x1822dc523: mov rax, qword ptr [rbp - 8]
    rax = v2952;

    // 0x1822dc53c: mov r11, r13
    r11 = v3080;

    // 0x1822dc53f: mov rax, r13
    rax = v3080;

    // 0x1822dc542: xor r11, rdi
    r11 = v4488;

    // 0x1822dc549: mov rcx, r11
    rcx = v4501;

    // 0x1822dc550: mov r13, r11
    r13 = v4501;

    // 0x1822dc56e: mov r11, rax
    r11 = v4492;

    // 0x1822dc571: mov r10, rax
    r10 = v4492;

    // 0x1822dc574: xor r11, rdi
    r11 = v4548;

    // 0x1822dc57b: mov rcx, r11
    rcx = v4561;

    // 0x1822dc582: mov r15, r11
    r15 = v4561;

    // 0x1822dc5b6: lea r15, [r8 + r9]
    r15 = t104;

    // 0x1822dc5ba: add r15, r14
    r15 = t105;

    // 0x1822dc5c7: sub rsi, r15
    rsi = t106;

    // 0x1822dc5d2: imul rsi, rax
    rsi = v4647;

    // 0x1822dc5e7: mov rdx, r10
    rdx = v4552;

    // 0x1822dc5ea: mov r8, r10
    r8 = v4552;

    // 0x1822dc5f1: xor rdx, r11
    rdx = v4681;

    // 0x1822dc5f8: mov rcx, rdx
    rcx = v4705;

    // 0x1822dc5ff: mov rax, rdx
    rax = v4705;

    // 0x1822dc613: mov r10, qword ptr [rbp - 0x88]
    r10 = v3010;

    // 0x1822dc61a: mov r14, qword ptr [rbp - 0x20]
    r14 = v4423;

    // 0x1822dc651: xor r8, rax
    r8 = v4804;

    // 0x1822dc658: mov rcx, r8
    rcx = v4813;

    // 0x1822dc65f: mov rdi, r8
    rdi = v4813;

    // 0x1822dc673: mov rax, rdi
    rax = v4853;

    // 0x1822dc676: sub rax, qword ptr [rbp - 0x38]
    rax = t107;

    // 0x1822dc67a: sub rax, qword ptr [rbp - 0x40]
    rax = t108;

    // 0x1822dc67e: sub rax, r9
    rax = t109;

    // 0x1822dc681: sub rax, rsi
    rax = t110;

    // 0x1822dc68e: add rdx, rax
    rdx = t111;

    // 0x1822dc691: add r15, qword ptr [rbp - 0x10]
    r15 = t112;

    // 0x1822dc695: add r15, rsi
    r15 = t113;

    // 0x1822dc6a6: add r15, rax
    r15 = t114;

    // 0x1822dc6a9: add r15, rdx
    r15 = v4926;

    // 0x1822dc6b6: mov rax, qword ptr [rbp - 0x48]
    rax = v4065;

    // 0x1822dc6bd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4423;

    // 0x1822dc6c1: sub rcx, r8
    rcx = t115;

    // 0x1822dc6ce: add rdx, rcx
    rdx = t116;

    // 0x1822dc70d: or rax, qword ptr [rbp - 0xa0]
    rax = v2884;

    // 0x1822dc721: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4088;

    // 0x1822dc725: mov r11, qword ptr [rbp - 0x60]
    r11 = v4209;

    // 0x1822dc729: or rcx, r11
    rcx = t117;

    // 0x1822dc730: or rax, qword ptr [rbp - 8]
    rax = v4655;

    // 0x1822dc734: or rax, qword ptr [rbp - 0x30]
    rax = t118;

    // 0x1822dc738: or rax, rcx
    rax = t119;

    // 0x1822dc73b: or rax, rbx
    rax = v5073;

    // 0x1822dc73e: imul rdx, rax
    rdx = t120;

    // 0x1822dc742: add r14, rdx
    r14 = t121;

    // 0x1822dc745: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x1822dc750: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3922;

    // 0x1822dc754: mov r8, qword ptr [rbp - 0x58]
    r8 = v4436;

    // 0x1822dc758: sub rdx, r8
    rdx = t122;

    // 0x1822dc75b: imul rdx, rax
    rdx = t123;

    // 0x1822dc75f: add rdx, r8
    rdx = t124;

    // 0x1822dc762: mov r14, rdx
    r14 = v5139;

    // 0x1822dc765: mov rdx, r8
    rdx = v5125;

    // 0x1822dc768: mov r8, qword ptr [rbp - 0x80]
    r8 = v3514;

    // 0x1822dc76c: sub rdx, r8
    rdx = t125;

    // 0x1822dc76f: imul rdx, rax
    rdx = t126;

    // 0x1822dc773: add rdx, r8
    rdx = t127;

    // 0x1822dc77a: sub r8, r10
    r8 = t128;

    // 0x1822dc787: add rdx, r8
    rdx = t129;

    // 0x1822dc797: imul rdx, rax
    rdx = t130;

    // 0x1822dc79b: add r8, rdx
    r8 = t131;

    // 0x1822dc7ac: mov r14, rcx
    r14 = v5099;

    // 0x1822dc7af: mov r8, qword ptr [rbp - 0x98]
    r8 = v2792;

    // 0x1822dc7b6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4552;

    // 0x1822dc7c0: mov r10, rdx
    r10 = v5260;

    // 0x1822dc7d0: imul rdx, rax
    rdx = t132;

    // 0x1822dc7e4: add rax, rdx
    rax = t133;

    // 0x1822dc7ee: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4410;

    // 0x1822dc7f2: mov r13, qword ptr [rbp - 0x78]
    r13 = v3814;

    // 0x1822dc7f6: add r13, rcx
    r13 = t134;

    // 0x1822dc7f9: sub rsi, r13
    rsi = t135;

    // 0x1822dc806: add rdx, rsi
    rdx = t136;

    // 0x1822dc813: add rsi, r12
    rsi = t137;

    // 0x1822dc816: imul rsi, r11
    rsi = t138;

    // 0x1822dc821: sub rax, rsi
    rax = t139;

    // 0x1822dc824: mov r10, qword ptr [rbp - 8]
    r10 = v4655;

    // 0x1822dc828: imul rax, r10
    rax = v5367;

    // 0x1822dc82c: sub rdi, rsi
    rdi = t140;

    // 0x1822dc82f: sub rdi, rax
    rdi = t141;

    // 0x1822dc83c: add r8, rdi
    r8 = t142;

    // 0x1822dc843: or rbx, r10
    rbx = v5375;

    // 0x1822dc846: mov r11, qword ptr [rbp - 0x18]
    r11 = v5041;

    // 0x1822dc84a: imul rdx, r11
    rdx = t143;

    // 0x1822dc84e: sub r9, r13
    r9 = t144;

    // 0x1822dc851: sub r9, rdx
    r9 = t145;

    // 0x1822dc85e: add r10, r9
    r10 = t146;

    // 0x1822dc861: add rdx, r13
    rdx = t147;

    // 0x1822dc86e: add r9, rdx
    r9 = t148;

    // 0x1822dc871: imul r10, rbx
    r10 = v5442;

    // 0x1822dc875: add r9, r10
    r9 = t149;

    // 0x1822dc87f: mov r9, qword ptr [rbp - 0x70]
    r9 = v4449;

    // 0x1822dc886: add rcx, rsi
    rcx = t150;

    // 0x1822dc889: add rcx, rax
    rcx = t151;

    // 0x1822dc896: add rax, rcx
    rax = t152;

    // 0x1822dc899: add rax, r8
    rax = v5519;

    // 0x1822dc8ad: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3588;

    // 0x1822dc8b4: imul rax, rsi
    rax = v5546;

    // 0x1822dc8c2: imul rsi, rdx
    rsi = v5554;

    // 0x1822dc8da: imul rcx, qword ptr [rbp - 0x30]
    rcx = t153;

    // 0x1822dc8df: sub rsi, rcx
    rsi = t154;

    // 0x1822dc8ec: add rdx, rsi
    rdx = t155;

    // 0x1822dc8ef: imul rdx, r11
    rdx = t156;

    // 0x1822dc8f3: sub rsi, rdx
    rsi = t157;

    // 0x1822dc8f6: mov r8, rsi
    r8 = v5604;

    // 0x1822dc903: add rsi, r8
    rsi = t158;

    // 0x1822dc906: imul rsi, rbx
    rsi = v5616;

    // 0x1822dc90d: add rax, rcx
    rax = t159;

    // 0x1822dc910: add rax, rdx
    rax = t160;

    // 0x1822dc913: add rax, rsi
    rax = t161;

    // 0x1822dc920: add rcx, rax
    rcx = t162;

    // 0x1822dc923: add rcx, r15
    rcx = t163;

    // 0x1822dc926: mov r12, r14
    r12 = v5246;

    // 0x1822dc930: pop rbp
    rbp = v2057;

    // 0x18221a1a8: mov rax, qword ptr [r12 + 0x198]
    rax = v5472;

    // 0x18221a1b0: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5527;

    // 0x18221a1bf: mov rsp, r12
    rsp = v5678;

    // 0x18221a1c2: lea rdx, [r12 + rax]
    rdx = t164;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;

    // 0x18221a1da: add rsp, rax
    rsp = t176;

    // 0x18221a1f6: mov r12, rsp
    r12 = v6501;

    // 0x18221a1f9: and rsp, 0xfffffffffffffff0
    rsp = t177;

    // 0x18221a1fd: sub rsp, 8
    rsp = t178;

    // 0x1822b1261: mov rax, qword ptr [r12]
    rax = v4934;

    // 0x1822b126f: add rcx, rax
    rcx = t179;

    // 0x1822b1280: add rdx, rax
    rdx = t180;

    // 0x1822b128b: add rcx, qword ptr [r12 + 0x190]
    rcx = t181;

    // 0x1822b129d: add rax, rcx
    rax = t182;

    // 0x1822dbf7d: push rbp
    rsp = t183;

    // 0x1822dbf7e: mov rbp, rsp
    rbp = v6593;

    // 0x1822dbf81: sub rsp, 0xa8
    rsp = t184;

    // 0x1822dbf90: mov r9, qword ptr [r12 + 0x198]
    r9 = v6554;

    // 0x1822dbfa2: xor r15, r9
    r15 = t185;

    // 0x1822dbfa5: lea rcx, [rbp - 0xa8]
    rcx = t186;

    // 0x1822dbfac: sub rcx, r8
    rcx = t187;

    // 0x1822dbfaf: mov rax, rcx
    rax = v6630;

    // 0x1822dbfb2: sub rax, r15
    rax = t188;

    // 0x1822dbfbf: add rsi, rax
    rsi = t189;

    // 0x1822dbfcf: seta al
    rax = t190;

    // 0x1822dbfe4: seta dl
    rdx = t191;

    // 0x1822dbfe7: mov r11, qword ptr [r12 + 0x188]
    r11 = v5302;

    // 0x1822dc001: setb dil
    rdi = t192;

    // 0x1822dc00c: mov ebx, edi
    rbx = t193;

    // 0x1822dc00e: or bl, al
    rbx = t194;

    // 0x1822dc010: movzx edi, bl
    rdi = t195;

    // 0x1822dc013: imul rsi, rdi
    rsi = t196;

    // 0x1822dc01e: add r15, r8
    r15 = t197;

    // 0x1822dc021: add r15, rsi
    r15 = t198;

    // 0x1822dc02e: mov rax, r9
    rax = v6617;

    // 0x1822dc031: xor rsi, r9
    rsi = t199;

    // 0x1822dc03e: add r10, rsi
    r10 = t200;

    // 0x1822dc04f: xor r10, r9
    r10 = t201;

    // 0x1822dc052: sub rcx, r10
    rcx = t202;

    // 0x1822dc05f: add rsi, rcx
    rsi = t203;

    // 0x1822dc062: imul rsi, rdi
    rsi = t204;

    // 0x1822dc066: add r10, r8
    r10 = t205;

    // 0x1822dc069: add r10, rsi
    r10 = t206;

    // 0x1822dc07d: mov r8, r11
    r8 = v6693;

    // 0x1822dc080: xor r8, rdi
    r8 = t207;

    // 0x1822dc083: imul r8, rdi
    r8 = t208;

    // 0x1822dc087: mov rcx, r8
    rcx = v6866;

    // 0x1822dc08a: shr rcx, 0x3c
    rcx = t209;

    // 0x1822dc08e: mov rsi, r8
    rsi = v6866;

    // 0x1822dc091: shr rsi, 0x20
    rsi = t210;

    // 0x1822dc095: shr rsi, cl
    rsi = t211;

    // 0x1822dc098: xor rsi, r8
    rsi = t212;

    // 0x1822dc0a5: mov r10, r11
    r10 = v6693;

    // 0x1822dc0a8: mov r13, r11
    r13 = v6693;

    // 0x1822dc0ab: xor r10, r9
    r10 = t213;

    // 0x1822dc0ae: imul r10, r9
    r10 = t214;

    // 0x1822dc0b2: mov rcx, r10
    rcx = v6915;

    // 0x1822dc0b5: shr rcx, 0x3c
    rcx = t215;

    // 0x1822dc0b9: mov r8, r10
    r8 = v6915;

    // 0x1822dc0bc: shr r8, 0x20
    r8 = t216;

    // 0x1822dc0c0: shr r8, cl
    r8 = t217;

    // 0x1822dc0c3: imul rsi, rdi
    rsi = t218;

    // 0x1822dc0c7: xor r8, r10
    r8 = t219;

    // 0x1822dc0ca: imul r8, r9
    r8 = t220;

    // 0x1822dc0ce: xor r8, rsi
    r8 = t221;

    // 0x1822dc0db: mov r10, r11
    r10 = v6693;

    // 0x1822dc0de: xor r10, r9
    r10 = t222;

    // 0x1822dc0e1: imul r10, r9
    r10 = t223;

    // 0x1822dc0e5: mov rcx, r10
    rcx = v6977;

    // 0x1822dc0e8: shr rcx, 0x3c
    rcx = t224;

    // 0x1822dc0ec: mov r11, r10
    r11 = v6977;

    // 0x1822dc0ef: shr r11, 0x20
    r11 = t225;

    // 0x1822dc0f3: shr r11, cl
    r11 = t226;

    // 0x1822dc100: add rdi, r8
    rdi = t227;

    // 0x1822dc103: xor r11, r10
    r11 = t228;

    // 0x1822dc106: imul r11, r9
    r11 = t229;

    // 0x1822dc10a: xor r11, rsi
    r11 = t230;

    // 0x1822dc117: xor r8, r11
    r8 = t231;

    // 0x1822dc124: mov r10, r13
    r10 = v6906;

    // 0x1822dc127: xor r10, r9
    r10 = t232;

    // 0x1822dc12a: imul r10, r9
    r10 = t233;

    // 0x1822dc12e: mov rcx, r10
    rcx = v7054;

    // 0x1822dc131: shr rcx, 0x3c
    rcx = t234;

    // 0x1822dc135: mov r11, r10
    r11 = v7054;

    // 0x1822dc138: shr r11, 0x20
    r11 = t235;

    // 0x1822dc13c: shr r11, cl
    r11 = t236;

    // 0x1822dc13f: xor r11, r10
    r11 = t237;

    // 0x1822dc142: imul r11, r9
    r11 = t238;

    // 0x1822dc146: xor r11, rsi
    r11 = t239;

    // 0x1822dc153: xor rcx, r11
    rcx = t240;

    // 0x1822dc158: or rcx, r8
    rcx = t241;

    // 0x1822dc15b: sete bl
    rbx = t242;

    // 0x1822dc168: mov r9, r13
    r9 = v6906;

    // 0x1822dc16b: xor r9, r8
    r9 = t243;

    // 0x1822dc16e: imul r9, r8
    r9 = t244;

    // 0x1822dc172: mov rcx, r9
    rcx = v7137;

    // 0x1822dc175: shr rcx, 0x3c
    rcx = t245;

    // 0x1822dc179: mov r10, r9
    r10 = v7137;

    // 0x1822dc17c: shr r10, 0x20
    r10 = t246;

    // 0x1822dc180: shr r10, cl
    r10 = t247;

    // 0x1822dc183: xor r10, r9
    r10 = t248;

    // 0x1822dc186: imul r10, r8
    r10 = t249;

    // 0x1822dc18a: xor r10, rsi
    r10 = t250;

    // 0x1822dc19c: sete sil
    rsi = t251;

    // 0x1822dc1a0: and esi, ebx
    rsi = t252;

    // 0x1822dc1a2: mov rcx, qword ptr [r12 + 0x160]
    rcx = v5216;

    // 0x1822dc1b4: mov r10, rcx
    r10 = v7211;

    // 0x1822dc1b7: mov r11, rcx
    r11 = v7211;

    // 0x1822dc1ba: xor r10, r8
    r10 = t253;

    // 0x1822dc1bd: imul r10, r8
    r10 = t254;

    // 0x1822dc1c1: mov rcx, r10
    rcx = v7226;

    // 0x1822dc1c4: shr rcx, 0x3c
    rcx = t255;

    // 0x1822dc1c8: mov r9, r10
    r9 = v7226;

    // 0x1822dc1cb: shr r9, 0x20
    r9 = t256;

    // 0x1822dc1cf: shr r9, cl
    r9 = t257;

    // 0x1822dc1d2: imul rsi, rdi
    rsi = t258;

    // 0x1822dc1d6: xor r9, r10
    r9 = t259;

    // 0x1822dc1d9: imul r9, r8
    r9 = t260;

    // 0x1822dc1e7: mov r10, r11
    r10 = v7217;

    // 0x1822dc1ea: xor r10, r8
    r10 = t261;

    // 0x1822dc1ed: imul r10, r8
    r10 = t262;

    // 0x1822dc1f1: mov rcx, r10
    rcx = v7281;

    // 0x1822dc1f4: shr rcx, 0x3c
    rcx = t263;

    // 0x1822dc1f8: mov rdi, r10
    rdi = v7281;

    // 0x1822dc1fb: shr rdi, 0x20
    rdi = t264;

    // 0x1822dc1ff: shr rdi, cl
    rdi = t265;

    // 0x1822dc202: xor rdi, r10
    rdi = t266;

    // 0x1822dc205: imul rdi, r8
    rdi = t267;

    // 0x1822dc209: xor r9, rdi
    r9 = t268;

    // 0x1822dc216: xor r8, r9
    r8 = t269;

    // 0x1822dc223: mov r10, r11
    r10 = v7217;

    // 0x1822dc226: mov r14, r11
    r14 = v7217;

    // 0x1822dc229: xor r10, r9
    r10 = t270;

    // 0x1822dc22c: imul r10, r9
    r10 = t271;

    // 0x1822dc230: mov rcx, r10
    rcx = v7350;

    // 0x1822dc233: shr rcx, 0x3c
    rcx = t272;

    // 0x1822dc237: mov r11, r10
    r11 = v7350;

    // 0x1822dc23a: shr r11, 0x20
    r11 = t273;

    // 0x1822dc23e: shr r11, cl
    r11 = t274;

    // 0x1822dc241: xor r11, r10
    r11 = t275;

    // 0x1822dc244: imul r11, r9
    r11 = t276;

    // 0x1822dc248: xor r11, rdi
    r11 = t277;

    // 0x1822dc255: xor rcx, r11
    rcx = t278;

    // 0x1822dc258: mov ebx, eax
    rbx = t279;

    // 0x1822dc25a: and ebx, edx
    rbx = t280;

    // 0x1822dc25c: movzx r10d, bl
    r10 = t281;

    // 0x1822dc271: sub r9, rsi
    r9 = t282;

    // 0x1822dc274: add r9, 0x4e51
    r9 = t283;

    // 0x1822dc27b: imul r9, r10
    r9 = t284;

    // 0x1822dc27f: or rcx, r8
    rcx = t285;

    // 0x1822dc282: sete bl
    rbx = t286;

    // 0x1822dc28f: mov r10, r14
    r10 = v7341;

    // 0x1822dc296: xor r10, r8
    r10 = t287;

    // 0x1822dc299: imul r10, r8
    r10 = t288;

    // 0x1822dc29d: mov rcx, r10
    rcx = v7485;

    // 0x1822dc2a0: shr rcx, 0x3c
    rcx = t289;

    // 0x1822dc2a4: mov r11, r10
    r11 = v7485;

    // 0x1822dc2a7: shr r11, 0x20
    r11 = t290;

    // 0x1822dc2ab: shr r11, cl
    r11 = t291;

    // 0x1822dc2ae: xor r11, r10
    r11 = t292;

    // 0x1822dc2b1: imul r11, r8
    r11 = t293;

    // 0x1822dc2b5: and dl, bl
    rdx = t294;

    // 0x1822dc2b7: xor r11, rdi
    r11 = t295;

    // 0x1822dc2ca: sete r8b
    r8 = t296;

    // 0x1822dc2ce: mov r11, r8
    r11 = v7556;

    // 0x1822dc2d1: movzx edx, dl
    rdx = t297;

    // 0x1822dc2de: mov r10, r14
    r10 = v7341;

    // 0x1822dc2e1: xor r10, r8
    r10 = t298;

    // 0x1822dc2e4: imul r10, r8
    r10 = t299;

    // 0x1822dc2e8: mov rcx, r10
    rcx = v7575;

    // 0x1822dc2eb: shr rcx, 0x3c
    rcx = t300;

    // 0x1822dc2f3: mov rbx, r10
    rbx = v7575;

    // 0x1822dc2f6: shr rbx, 0x20
    rbx = t301;

    // 0x1822dc2fa: shr rbx, cl
    rbx = t302;

    // 0x1822dc2fd: and r11d, edx
    r11 = t303;

    // 0x1822dc304: xor rbx, r10
    rbx = t304;

    // 0x1822dc307: imul rbx, r8
    rbx = t305;

    // 0x1822dc30b: xor rbx, rdi
    rbx = t306;

    // 0x1822dc312: add r9, rsi
    r9 = t307;

    // 0x1822dc315: mov rcx, rbx
    rcx = v7645;

    // 0x1822dc318: sub rcx, r9
    rcx = t308;

    // 0x1822dc325: add rdx, rcx
    rdx = t309;

    // 0x1822dc328: imul rdx, r11
    rdx = t310;

    // 0x1822dc32c: add rdx, r9
    rdx = t311;

    // 0x1822dc32f: mov r14, rdx
    r14 = v7695;

    // 0x1822dc332: mov rcx, qword ptr [r12 + 0x168]
    rcx = v5147;

    // 0x1822dc344: mov r9, rcx
    r9 = v7705;

    // 0x1822dc347: mov rdx, rcx
    rdx = v7705;

    // 0x1822dc34a: xor r9, rdi
    r9 = t312;

    // 0x1822dc34d: imul r9, rdi
    r9 = t313;

    // 0x1822dc351: mov rcx, r9
    rcx = v7720;

    // 0x1822dc354: shr rcx, 0x3c
    rcx = t314;

    // 0x1822dc358: mov rsi, r9
    rsi = v7720;

    // 0x1822dc35b: shr rsi, 0x20
    rsi = t315;

    // 0x1822dc35f: shr rsi, cl
    rsi = t316;

    // 0x1822dc36c: mov r11, rdx
    r11 = v7711;

    // 0x1822dc36f: mov r8, rdx
    r8 = v7711;

    // 0x1822dc372: xor r11, r10
    r11 = t317;

    // 0x1822dc375: imul r11, r10
    r11 = t318;

    // 0x1822dc379: mov rcx, r11
    rcx = v7762;

    // 0x1822dc37c: shr rcx, 0x3c
    rcx = t319;

    // 0x1822dc380: mov rdx, r11
    rdx = v7762;

    // 0x1822dc383: shr rdx, 0x20
    rdx = t320;

    // 0x1822dc387: shr rdx, cl
    rdx = t321;

    // 0x1822dc38a: xor rsi, r9
    rsi = t322;

    // 0x1822dc38d: imul rsi, rdi
    rsi = t323;

    // 0x1822dc391: xor rdx, r11
    rdx = t324;

    // 0x1822dc394: imul rdx, r10
    rdx = t325;

    // 0x1822dc398: xor rsi, rdx
    rsi = t326;

    // 0x1822dc3a5: xor rdi, rsi
    rdi = t327;

    // 0x1822dc3b2: mov r9, r8
    r9 = v7753;

    // 0x1822dc3b5: xor r9, rsi
    r9 = t328;

    // 0x1822dc3b8: imul r9, rsi
    r9 = t329;

    // 0x1822dc3bc: mov rcx, r9
    rcx = v7840;

    // 0x1822dc3bf: shr rcx, 0x3c
    rcx = t330;

    // 0x1822dc3c3: mov r10, r9
    r10 = v7840;

    // 0x1822dc3c6: shr r10, 0x20
    r10 = t331;

    // 0x1822dc3ca: shr r10, cl
    r10 = t332;

    // 0x1822dc3cd: xor r10, r9
    r10 = t333;

    // 0x1822dc3d0: imul r10, rsi
    r10 = t334;

    // 0x1822dc3d4: xor r10, rdx
    r10 = t335;

    // 0x1822dc3e1: xor rcx, r10
    rcx = t336;

    // 0x1822dc3e4: mov r11, rax
    r11 = v6767;

    // 0x1822dc3e7: mov ebx, r11d
    rbx = t337;

    // 0x1822dc3ea: mov al, byte ptr [rbp - 0x10]
    rax = t338;

    // 0x1822dc3ed: and bl, al
    rbx = t339;

    // 0x1822dc3f9: sub r9, r14
    r9 = t340;

    // 0x1822dc3fc: movzx esi, bl
    rsi = t341;

    // 0x1822dc403: imul r9, rsi
    r9 = t342;

    // 0x1822dc407: or rcx, rdi
    rcx = t343;

    // 0x1822dc40a: sete bl
    rbx = t344;

    // 0x1822dc417: mov rdi, r8
    rdi = v7753;

    // 0x1822dc41e: xor rdi, rsi
    rdi = t345;

    // 0x1822dc421: imul rdi, rsi
    rdi = t346;

    // 0x1822dc425: mov rcx, rdi
    rcx = v7970;

    // 0x1822dc428: shr rcx, 0x3c
    rcx = t347;

    // 0x1822dc42c: mov r10, rdi
    r10 = v7970;

    // 0x1822dc42f: shr r10, 0x20
    r10 = t348;

    // 0x1822dc433: shr r10, cl
    r10 = t349;

    // 0x1822dc436: xor r10, rdi
    r10 = t350;

    // 0x1822dc439: imul r10, rsi
    r10 = t351;

    // 0x1822dc43d: and bl, al
    rbx = t352;

    // 0x1822dc43f: xor r10, rdx
    r10 = t353;

    // 0x1822dc454: sete cl
    rcx = t354;

    // 0x1822dc457: movzx eax, bl
    rax = t355;

    // 0x1822dc45a: and ecx, eax
    rcx = t356;

    // 0x1822dc45c: mov rdi, rcx
    rdi = v8043;

    // 0x1822dc46d: mov rsi, r8
    rsi = v7753;

    // 0x1822dc470: xor rsi, rax
    rsi = t357;

    // 0x1822dc473: imul rsi, rax
    rsi = t358;

    // 0x1822dc477: mov rcx, rsi
    rcx = v8074;

    // 0x1822dc47a: shr rcx, 0x3c
    rcx = t359;

    // 0x1822dc47e: mov r12, rsi
    r12 = v8074;

    // 0x1822dc481: shr r12, 0x20
    r12 = t360;

    // 0x1822dc485: shr r12, cl
    r12 = t361;

    // 0x1822dc488: xor r12, rsi
    r12 = t362;

    // 0x1822dc48b: imul r12, rax
    r12 = t363;

    // 0x1822dc48f: xor r12, rdx
    r12 = t364;

    // 0x1822dc492: mov rax, r12
    rax = v8114;

    // 0x1822dc495: sub rax, r14
    rax = t365;

    // 0x1822dc49c: sub rax, r9
    rax = t366;

    // 0x1822dc49f: mov r8, r9
    r8 = v7935;

    // 0x1822dc4b0: add r9, rax
    r9 = t367;

    // 0x1822dc4b3: imul r9, rdi
    r9 = t368;

    // 0x1822dc4c4: mov rsi, r11
    rsi = v7896;

    // 0x1822dc4cb: seta bl
    rbx = t369;

    // 0x1822dc4d8: mov r11, r13
    r11 = v6906;

    // 0x1822dc4db: xor r11, rdi
    r11 = t370;

    // 0x1822dc4de: imul r11, rdi
    r11 = t371;

    // 0x1822dc4e2: mov rcx, r11
    rcx = v8213;

    // 0x1822dc4e5: shr rcx, 0x3c
    rcx = t372;

    // 0x1822dc4e9: mov rdx, r11
    rdx = v8213;

    // 0x1822dc4ec: shr rdx, 0x20
    rdx = t373;

    // 0x1822dc4f0: shr rdx, cl
    rdx = t374;

    // 0x1822dc4f3: mov rax, qword ptr [rbp - 0x28]
    rax = v6510;

    // 0x1822dc4f7: mov rcx, qword ptr [rax]
    rcx = v6533;

    // 0x1822dc4fe: mov rcx, qword ptr [rax + 0x30]
    rcx = v5091;

    // 0x1822dc506: mov rcx, qword ptr [rax + 0x68]
    rcx = v5165;

    // 0x1822dc523: mov rax, qword ptr [rbp - 8]
    rax = v6778;

    // 0x1822dc52b: xor rdx, r11
    rdx = t375;

    // 0x1822dc52e: imul rdx, rdi
    rdx = t376;

    // 0x1822dc53c: mov r11, r13
    r11 = v6906;

    // 0x1822dc53f: mov rax, r13
    rax = v6906;

    // 0x1822dc542: xor r11, rdi
    r11 = t377;

    // 0x1822dc545: imul r11, rdi
    r11 = t378;

    // 0x1822dc549: mov rcx, r11
    rcx = v8335;

    // 0x1822dc54c: shr rcx, 0x3c
    rcx = t379;

    // 0x1822dc550: mov r13, r11
    r13 = v8335;

    // 0x1822dc553: shr r13, 0x20
    r13 = t380;

    // 0x1822dc557: shr r13, cl
    r13 = t381;

    // 0x1822dc55a: xor r13, r11
    r13 = t382;

    // 0x1822dc55d: imul r13, rdi
    r13 = t383;

    // 0x1822dc561: xor rdx, r13
    rdx = t384;

    // 0x1822dc56e: mov r11, rax
    r11 = v8326;

    // 0x1822dc571: mov r10, rax
    r10 = v8326;

    // 0x1822dc574: xor r11, rdi
    r11 = t385;

    // 0x1822dc577: imul r11, rdi
    r11 = t386;

    // 0x1822dc57b: mov rcx, r11
    rcx = v8395;

    // 0x1822dc57e: shr rcx, 0x3c
    rcx = t387;

    // 0x1822dc582: mov r15, r11
    r15 = v8395;

    // 0x1822dc585: shr r15, 0x20
    r15 = t388;

    // 0x1822dc589: shr r15, cl
    r15 = t389;

    // 0x1822dc596: xor rcx, rdx
    rcx = t390;

    // 0x1822dc599: xor r15, r11
    r15 = t391;

    // 0x1822dc59c: imul r15, rdi
    r15 = t392;

    // 0x1822dc5a0: xor r15, r13
    r15 = t393;

    // 0x1822dc5ad: xor rdi, r15
    rdi = t394;

    // 0x1822dc5b0: mov r11d, esi
    r11 = t395;

    // 0x1822dc5b3: and r11b, bl
    r11 = t396;

    // 0x1822dc5b6: lea r15, [r8 + r9]
    r15 = t397;

    // 0x1822dc5ba: add r15, r14
    r15 = t398;

    // 0x1822dc5c7: sub rsi, r15
    rsi = t399;

    // 0x1822dc5ca: movzx eax, r11b
    rax = t400;

    // 0x1822dc5d2: imul rsi, rax
    rsi = t401;

    // 0x1822dc5d6: or rdi, rcx
    rdi = t402;

    // 0x1822dc5d9: sete dil
    rdi = t403;

    // 0x1822dc5e7: mov rdx, r10
    rdx = v8386;

    // 0x1822dc5ea: mov r8, r10
    r8 = v8386;

    // 0x1822dc5f1: xor rdx, r11
    rdx = t404;

    // 0x1822dc5f4: imul rdx, r11
    rdx = t405;

    // 0x1822dc5f8: mov rcx, rdx
    rcx = v8542;

    // 0x1822dc5fb: shr rcx, 0x3c
    rcx = t406;

    // 0x1822dc5ff: mov rax, rdx
    rax = v8542;

    // 0x1822dc602: shr rax, 0x20
    rax = t407;

    // 0x1822dc606: shr rax, cl
    rax = t408;

    // 0x1822dc613: mov r10, qword ptr [rbp - 0x88]
    r10 = v6836;

    // 0x1822dc61a: mov r14, qword ptr [rbp - 0x20]
    r14 = v8257;

    // 0x1822dc622: xor rax, rdx
    rax = t409;

    // 0x1822dc625: imul rax, r11
    rax = t410;

    // 0x1822dc629: and dil, bl
    rdi = t411;

    // 0x1822dc62c: xor rax, r13
    rax = t412;

    // 0x1822dc63e: sete bl
    rbx = t413;

    // 0x1822dc641: movzx eax, dil
    rax = t414;

    // 0x1822dc645: and ebx, eax
    rbx = t415;

    // 0x1822dc651: xor r8, rax
    r8 = t416;

    // 0x1822dc654: imul r8, rax
    r8 = t417;

    // 0x1822dc658: mov rcx, r8
    rcx = v8653;

    // 0x1822dc65b: shr rcx, 0x3c
    rcx = t418;

    // 0x1822dc65f: mov rdi, r8
    rdi = v8653;

    // 0x1822dc662: shr rdi, 0x20
    rdi = t419;

    // 0x1822dc666: shr rdi, cl
    rdi = t420;

    // 0x1822dc669: xor rdi, r8
    rdi = t421;

    // 0x1822dc66c: imul rdi, rax
    rdi = t422;

    // 0x1822dc670: xor rdi, r13
    rdi = t423;

    // 0x1822dc673: mov rax, rdi
    rax = v8693;

    // 0x1822dc676: sub rax, qword ptr [rbp - 0x38]
    rax = t424;

    // 0x1822dc67a: sub rax, qword ptr [rbp - 0x40]
    rax = t425;

    // 0x1822dc67e: sub rax, r9
    rax = t426;

    // 0x1822dc681: sub rax, rsi
    rax = t427;

    // 0x1822dc68e: add rdx, rax
    rdx = t428;

    // 0x1822dc691: add r15, qword ptr [rbp - 0x10]
    r15 = t429;

    // 0x1822dc695: add r15, rsi
    r15 = t430;

    // 0x1822dc698: imul rdx, rbx
    rdx = t431;

    // 0x1822dc6a6: add r15, rax
    r15 = t432;

    // 0x1822dc6a9: add r15, rdx
    r15 = t433;

    // 0x1822dc6b6: mov rax, qword ptr [rbp - 0x48]
    rax = v7896;

    // 0x1822dc6ba: xor r8, rax
    r8 = t434;

    // 0x1822dc6bd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8257;

    // 0x1822dc6c1: sub rcx, r8
    rcx = t435;

    // 0x1822dc6ce: add rdx, rcx
    rdx = t436;

    // 0x1822dc6db: xor r10, rax
    r10 = t437;

    // 0x1822dc6e8: xor r13, rax
    r13 = t438;

    // 0x1822dc6f5: xor rsi, rax
    rsi = t439;

    // 0x1822dc702: xor r9, rax
    r9 = t440;

    // 0x1822dc705: not al
    rax = t441;

    // 0x1822dc707: movzx eax, al
    rax = t442;

    // 0x1822dc70a: and eax, 1
    rax = t443;

    // 0x1822dc70d: or rax, qword ptr [rbp - 0xa0]
    rax = t444;

    // 0x1822dc71e: add r14, r8
    r14 = t445;

    // 0x1822dc721: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7922;

    // 0x1822dc725: mov r11, qword ptr [rbp - 0x60]
    r11 = v8043;

    // 0x1822dc729: or rcx, r11
    rcx = t446;

    // 0x1822dc730: or rax, qword ptr [rbp - 8]
    rax = t447;

    // 0x1822dc734: or rax, qword ptr [rbp - 0x30]
    rax = t448;

    // 0x1822dc738: or rax, rcx
    rax = t449;

    // 0x1822dc73b: or rax, rbx
    rax = t450;

    // 0x1822dc73e: imul rdx, rax
    rdx = t451;

    // 0x1822dc742: add r14, rdx
    r14 = t452;

    // 0x1822dc745: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6510;

    // 0x1822dc750: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7753;

    // 0x1822dc754: mov r8, qword ptr [rbp - 0x58]
    r8 = v8270;

    // 0x1822dc758: sub rdx, r8
    rdx = t453;

    // 0x1822dc75b: imul rdx, rax
    rdx = t454;

    // 0x1822dc75f: add rdx, r8
    rdx = t455;

    // 0x1822dc762: mov r14, rdx
    r14 = v8982;

    // 0x1822dc765: mov rdx, r8
    rdx = v8968;

    // 0x1822dc768: mov r8, qword ptr [rbp - 0x80]
    r8 = v7341;

    // 0x1822dc76c: sub rdx, r8
    rdx = t456;

    // 0x1822dc76f: imul rdx, rax
    rdx = t457;

    // 0x1822dc773: add rdx, r8
    rdx = t458;

    // 0x1822dc77a: sub r8, r10
    r8 = t459;

    // 0x1822dc787: add rdx, r8
    rdx = t460;

    // 0x1822dc794: add r8, r10
    r8 = t461;

    // 0x1822dc797: imul rdx, rax
    rdx = t462;

    // 0x1822dc79b: add r8, rdx
    r8 = t463;

    // 0x1822dc7ac: mov r14, rcx
    r14 = v8942;

    // 0x1822dc7af: mov r8, qword ptr [rbp - 0x98]
    r8 = v6615;

    // 0x1822dc7b6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8386;

    // 0x1822dc7ba: sub rdx, r8
    rdx = t464;

    // 0x1822dc7bd: sub rdx, r13
    rdx = t465;

    // 0x1822dc7c0: mov r10, rdx
    r10 = v9103;

    // 0x1822dc7cd: add rdx, r10
    rdx = t466;

    // 0x1822dc7d0: imul rdx, rax
    rdx = t467;

    // 0x1822dc7d4: add r13, r8
    r13 = t468;

    // 0x1822dc7e1: add rax, r13
    rax = t469;

    // 0x1822dc7e4: add rax, rdx
    rax = t470;

    // 0x1822dc7ee: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8244;

    // 0x1822dc7f2: mov r13, qword ptr [rbp - 0x78]
    r13 = v7645;

    // 0x1822dc7f6: add r13, rcx
    r13 = t471;

    // 0x1822dc7f9: sub rsi, r13
    rsi = t472;

    // 0x1822dc806: add rdx, rsi
    rdx = t473;

    // 0x1822dc813: add rsi, r12
    rsi = t474;

    // 0x1822dc816: imul rsi, r11
    rsi = t475;

    // 0x1822dc821: sub rax, rsi
    rax = t476;

    // 0x1822dc824: mov r10, qword ptr [rbp - 8]
    r10 = v8492;

    // 0x1822dc828: imul rax, r10
    rax = t477;

    // 0x1822dc82c: sub rdi, rsi
    rdi = t478;

    // 0x1822dc82f: sub rdi, rax
    rdi = t479;

    // 0x1822dc83c: add r8, rdi
    r8 = t480;

    // 0x1822dc83f: imul r8, rbx
    r8 = t481;

    // 0x1822dc843: or rbx, r10
    rbx = t482;

    // 0x1822dc846: mov r11, qword ptr [rbp - 0x18]
    r11 = v8884;

    // 0x1822dc84a: imul rdx, r11
    rdx = t483;

    // 0x1822dc84e: sub r9, r13
    r9 = t484;

    // 0x1822dc851: sub r9, rdx
    r9 = t485;

    // 0x1822dc85e: add r10, r9
    r10 = t486;

    // 0x1822dc861: add rdx, r13
    rdx = t487;

    // 0x1822dc86e: add r9, rdx
    r9 = t488;

    // 0x1822dc871: imul r10, rbx
    r10 = t489;

    // 0x1822dc875: add r9, r10
    r9 = t490;

    // 0x1822dc87f: mov r9, qword ptr [rbp - 0x70]
    r9 = v8283;

    // 0x1822dc883: add rcx, r9
    rcx = t491;

    // 0x1822dc886: add rcx, rsi
    rcx = t492;

    // 0x1822dc889: add rcx, rax
    rcx = t493;

    // 0x1822dc896: add rax, rcx
    rax = t494;

    // 0x1822dc899: add rax, r8
    rax = t495;

    // 0x1822dc8ad: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7419;

    // 0x1822dc8b4: imul rax, rsi
    rax = t496;

    // 0x1822dc8c2: imul rsi, rdx
    rsi = t497;

    // 0x1822dc8d0: add rcx, rsi
    rcx = t498;

    // 0x1822dc8d3: add rcx, 0x8429
    rcx = t499;

    // 0x1822dc8da: imul rcx, qword ptr [rbp - 0x30]
    rcx = t500;

    // 0x1822dc8df: sub rsi, rcx
    rsi = t501;

    // 0x1822dc8ec: add rdx, rsi
    rdx = t502;

    // 0x1822dc8ef: imul rdx, r11
    rdx = t503;

    // 0x1822dc8f3: sub rsi, rdx
    rsi = t504;

    // 0x1822dc8f6: mov r8, rsi
    r8 = v9447;

    // 0x1822dc903: add rsi, r8
    rsi = t505;

    // 0x1822dc906: imul rsi, rbx
    rsi = t506;

    // 0x1822dc90a: add rax, r9
    rax = t507;

    // 0x1822dc90d: add rax, rcx
    rax = t508;

    // 0x1822dc910: add rax, rdx
    rax = t509;

    // 0x1822dc913: add rax, rsi
    rax = t510;

    // 0x1822dc920: add rcx, rax
    rcx = t511;

    // 0x1822dc923: add rcx, r15
    rcx = t512;

    // 0x1822dc926: mov r12, r14
    r12 = v9089;

    // 0x1822dc929: add rsp, 0xa8
    rsp = t513;

    // 0x1822dc930: pop rbp
    rbp = v5688;
    rsp = t514;

    // 0x18221b8f5: mov rsp, r12
    rsp = v9521;

    // 0x18221b8f8: call 0x18221a20d
    rsp = t515;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v8934;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v9008;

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
    rcx = v9059;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v8990;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v9145;

    // 0x18221a2ec: ret
    rsp = t516;

    // 0x18221b8fd: lea rsp, [rsp + 0x1c0]
    rsp = t517;

    // 0x18221b905: ret
    rsp = t518;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t519;
    *(uint8_t*)0x7fff001fee4e = t520;
    *(uint8_t*)0x7fff001fee4d = t521;
    *(uint8_t*)0x7fff001fee4c = t522;
    *(uint8_t*)0x7fff001fee4b = t523;
    *(uint8_t*)0x7fff001fee4a = t524;
    *(uint8_t*)0x7fff001fee49 = t525;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t526;
    *(uint8_t*)0x7fff001fee6e = t527;
    *(uint8_t*)0x7fff001fee6d = t528;
    *(uint8_t*)0x7fff001fee6c = t529;
    *(uint8_t*)0x7fff001fee6b = t530;
    *(uint8_t*)0x7fff001fee6a = t531;
    *(uint8_t*)0x7fff001fee69 = t532;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t533;
    *(uint8_t*)0x7fff001fee76 = t534;
    *(uint8_t*)0x7fff001fee75 = t535;
    *(uint8_t*)0x7fff001fee74 = t536;
    *(uint8_t*)0x7fff001fee73 = t537;
    *(uint8_t*)0x7fff001fee72 = t538;
    *(uint8_t*)0x7fff001fee71 = t539;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t540;
    *(uint8_t*)0x7fff001fee7e = t541;
    *(uint8_t*)0x7fff001fee7d = t542;
    *(uint8_t*)0x7fff001fee7c = t543;
    *(uint8_t*)0x7fff001fee7b = t544;
    *(uint8_t*)0x7fff001fee7a = t545;
    *(uint8_t*)0x7fff001fee79 = t546;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t547;
    *(uint8_t*)0x7fff001fee96 = t548;
    *(uint8_t*)0x7fff001fee95 = t549;
    *(uint8_t*)0x7fff001fee94 = t550;
    *(uint8_t*)0x7fff001fee93 = t551;
    *(uint8_t*)0x7fff001fee92 = t552;
    *(uint8_t*)0x7fff001fee91 = t553;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t554;
    *(uint8_t*)0x7fff001feeae = t555;
    *(uint8_t*)0x7fff001feead = t556;
    *(uint8_t*)0x7fff001feeac = t557;
    *(uint8_t*)0x7fff001feeab = t558;
    *(uint8_t*)0x7fff001feeaa = t559;
    *(uint8_t*)0x7fff001feea9 = t560;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t561;
    *(uint8_t*)0x7fff001fef1e = t562;
    *(uint8_t*)0x7fff001fef1d = t563;
    *(uint8_t*)0x7fff001fef1c = t564;
    *(uint8_t*)0x7fff001fef1b = t565;
    *(uint8_t*)0x7fff001fef1a = t566;
    *(uint8_t*)0x7fff001fef19 = t567;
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
    *(uint8_t*)0x7fff001fef5f = t568;
    *(uint8_t*)0x7fff001fef5e = t569;
    *(uint8_t*)0x7fff001fef5d = t570;
    *(uint8_t*)0x7fff001fef5c = t571;
    *(uint8_t*)0x7fff001fef5b = t572;
    *(uint8_t*)0x7fff001fef5a = t573;
    *(uint8_t*)0x7fff001fef59 = t574;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t575;
    *(uint8_t*)0x7fff001fef76 = t576;
    *(uint8_t*)0x7fff001fef75 = t577;
    *(uint8_t*)0x7fff001fef74 = t578;
    *(uint8_t*)0x7fff001fef73 = t579;
    *(uint8_t*)0x7fff001fef72 = t580;
    *(uint8_t*)0x7fff001fef71 = t581;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t582;
    *(uint8_t*)0x7fff001fefa6 = t583;
    *(uint8_t*)0x7fff001fefa5 = t584;
    *(uint8_t*)0x7fff001fefa4 = t585;
    *(uint8_t*)0x7fff001fefa3 = t586;
    *(uint8_t*)0x7fff001fefa2 = t587;
    *(uint8_t*)0x7fff001fefa1 = t588;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t589;
    *(uint8_t*)0x7fff001fefae = t590;
    *(uint8_t*)0x7fff001fefad = t591;
    *(uint8_t*)0x7fff001fefac = t592;
    *(uint8_t*)0x7fff001fefab = t593;
    *(uint8_t*)0x7fff001fefaa = t594;
    *(uint8_t*)0x7fff001fefa9 = t595;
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
    *(uint8_t*)0x7fff001fee27 = t519;
    *(uint8_t*)0x7fff001fee26 = t520;
    *(uint8_t*)0x7fff001fee25 = t521;
    *(uint8_t*)0x7fff001fee24 = t522;
    *(uint8_t*)0x7fff001fee23 = t523;
    *(uint8_t*)0x7fff001fee22 = t524;
    *(uint8_t*)0x7fff001fee21 = t525;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182220772: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180054cf7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180054d08: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822dbf7d: push rbp
    *(uint8_t*)0x7fff001fee37 = t575;
    *(uint8_t*)0x7fff001fee36 = t576;
    *(uint8_t*)0x7fff001fee35 = t577;
    *(uint8_t*)0x7fff001fee34 = t578;
    *(uint8_t*)0x7fff001fee33 = t579;
    *(uint8_t*)0x7fff001fee32 = t580;
    *(uint8_t*)0x7fff001fee31 = t581;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822dbfcc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4a698efa926f28a2;

    // 0x1822dbfe1: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x98b0a8f281a7bce0;

    // 0x1822dbff9: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x98b0a8f281a7bcdf;

    // 0x1822dc005: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2884;

    // 0x1822dc017: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1822dc041: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2952;

    // 0x1822dc06c: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xd1;
    *(uint8_t*)0x7fff001fedae = 0x54;
    *(uint8_t*)0x7fff001fedad = 0x21;
    *(uint8_t*)0x7fff001fedac = 0x69;
    *(uint8_t*)0x7fff001fedab = 0x56;
    *(uint8_t*)0x7fff001fedaa = 0xb1;
    *(uint8_t*)0x7fff001feda9 = 0xa3;
    *(uint64_t*)0x7fff001feda8 = v3010;

    // 0x1822dc199: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaaf9d707955cc513;

    // 0x1822dc260: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3588;

    // 0x1822dc292: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t596;
    *(uint8_t*)0x7fff001fedb6 = t597;
    *(uint8_t*)0x7fff001fedb5 = t598;
    *(uint8_t*)0x7fff001fedb4 = t599;
    *(uint8_t*)0x7fff001fedb3 = t600;
    *(uint8_t*)0x7fff001fedb2 = t601;
    *(uint8_t*)0x7fff001fedb1 = t602;
    *(uint64_t*)0x7fff001fedb0 = v3514;

    // 0x1822dc2c7: cmp r11, rcx
    *(bytes<0>*)<sym> = t603;

    // 0x1822dc2d1: movzx edx, dl
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x1822dc2ef: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x1822dc2fd: and r11d, edx
    *(bytes<0>*)<sym> = t606;

    // 0x1822dc300: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t607;
    *(uint8_t*)0x7fff001fee06 = t608;
    *(uint8_t*)0x7fff001fee05 = t609;
    *(uint8_t*)0x7fff001fee04 = t610;
    *(uint8_t*)0x7fff001fee03 = t611;
    *(uint8_t*)0x7fff001fee02 = t612;
    *(uint8_t*)0x7fff001fee01 = t613;
    *(uint64_t*)0x7fff001fee00 = v3785;

    // 0x1822dc30e: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t614;
    *(uint8_t*)0x7fff001fedbe = t615;
    *(uint8_t*)0x7fff001fedbd = t616;
    *(uint8_t*)0x7fff001fedbc = t617;
    *(uint8_t*)0x7fff001fedbb = t618;
    *(uint8_t*)0x7fff001fedba = t619;
    *(uint8_t*)0x7fff001fedb9 = t620;
    *(uint64_t*)0x7fff001fedb8 = v3814;

    // 0x1822dc3ff: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4088;

    // 0x1822dc41a: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t621;
    *(uint8_t*)0x7fff001fedce = t622;
    *(uint8_t*)0x7fff001fedcd = t623;
    *(uint8_t*)0x7fff001fedcc = t624;
    *(uint8_t*)0x7fff001fedcb = t625;
    *(uint8_t*)0x7fff001fedca = t626;
    *(uint8_t*)0x7fff001fedc9 = t627;
    *(uint64_t*)0x7fff001fedc8 = v3922;

    // 0x1822dc44c: cmp r10, rax
    *(bytes<0>*)<sym> = t628;

    // 0x1822dc457: movzx eax, bl
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x1822dc45a: and ecx, eax
    *(bytes<0>*)<sym> = t631;

    // 0x1822dc45f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t632;
    *(uint8_t*)0x7fff001fedd6 = t633;
    *(uint8_t*)0x7fff001fedd5 = t634;
    *(uint8_t*)0x7fff001fedd4 = t635;
    *(uint8_t*)0x7fff001fedd3 = t636;
    *(uint8_t*)0x7fff001fedd2 = t637;
    *(uint8_t*)0x7fff001fedd1 = t638;
    *(uint64_t*)0x7fff001fedd0 = v4209;

    // 0x1822dc498: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t639;
    *(uint8_t*)0x7fff001fedfe = t640;
    *(uint8_t*)0x7fff001fedfd = t641;
    *(uint8_t*)0x7fff001fedfc = t642;
    *(uint8_t*)0x7fff001fedfb = t643;
    *(uint8_t*)0x7fff001fedfa = t644;
    *(uint8_t*)0x7fff001fedf9 = t645;
    *(uint64_t*)0x7fff001fedf8 = v3872;

    // 0x1822dc4a2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t646;
    *(uint8_t*)0x7fff001fedf6 = t647;
    *(uint8_t*)0x7fff001fedf5 = t648;
    *(uint8_t*)0x7fff001fedf4 = t649;
    *(uint8_t*)0x7fff001fedf3 = t650;
    *(uint8_t*)0x7fff001fedf2 = t651;
    *(uint8_t*)0x7fff001fedf1 = t652;
    *(uint64_t*)0x7fff001fedf0 = v4101;

    // 0x1822dc4c1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x208937565c464616;

    // 0x1822dc4c7: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4065;

    // 0x1822dc4fa: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4410;

    // 0x1822dc502: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t653;
    *(uint8_t*)0x7fff001fee16 = t654;
    *(uint8_t*)0x7fff001fee15 = t655;
    *(uint8_t*)0x7fff001fee14 = t656;
    *(uint8_t*)0x7fff001fee13 = t657;
    *(uint8_t*)0x7fff001fee12 = t658;
    *(uint8_t*)0x7fff001fee11 = t659;
    *(uint64_t*)0x7fff001fee10 = v4423;

    // 0x1822dc50a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t660;
    *(uint8_t*)0x7fff001fedde = t661;
    *(uint8_t*)0x7fff001feddd = t662;
    *(uint8_t*)0x7fff001feddc = t663;
    *(uint8_t*)0x7fff001feddb = t664;
    *(uint8_t*)0x7fff001fedda = t665;
    *(uint8_t*)0x7fff001fedd9 = t666;
    *(uint64_t*)0x7fff001fedd8 = v4436;

    // 0x1822dc515: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4449;

    // 0x1822dc527: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001fed88 = v4464;

    // 0x1822dc5ce: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4655;

    // 0x1822dc5ed: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4552;

    // 0x1822dc61e: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001fed8f = t667;
    *(uint8_t*)0x7fff001fed8e = t668;
    *(uint8_t*)0x7fff001fed8d = t669;
    *(uint8_t*)0x7fff001fed8c = t670;
    *(uint8_t*)0x7fff001fed8b = t671;
    *(uint8_t*)0x7fff001fed8a = t672;
    *(uint8_t*)0x7fff001fed89 = t673;
    *(uint64_t*)0x7fff001fed88 = v4738;

    // 0x1822dc63b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x676240591f915708;

    // 0x1822dc72c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t674;
    *(uint8_t*)0x7fff001fee1e = t675;
    *(uint8_t*)0x7fff001fee1d = t676;
    *(uint8_t*)0x7fff001fee1c = t677;
    *(uint8_t*)0x7fff001fee1b = t678;
    *(uint8_t*)0x7fff001fee1a = t679;
    *(uint8_t*)0x7fff001fee19 = t680;
    *(uint64_t*)0x7fff001fee18 = v5041;

    // 0x1822dc749: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = t681;
    *(uint8_t*)0x7fff001fee46 = t682;
    *(uint8_t*)0x7fff001fee45 = t683;
    *(uint8_t*)0x7fff001fee44 = t684;
    *(uint8_t*)0x7fff001fee43 = t685;
    *(uint8_t*)0x7fff001fee42 = t686;
    *(uint8_t*)0x7fff001fee41 = t687;
    *(uint64_t*)0x7fff001fee40 = v4934;

    // 0x1822dc74c: mov qword ptr [rcx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t688;
    *(uint8_t*)0x7fff001fee76 = t689;
    *(uint8_t*)0x7fff001fee75 = t690;
    *(uint8_t*)0x7fff001fee74 = t691;
    *(uint8_t*)0x7fff001fee73 = t692;
    *(uint8_t*)0x7fff001fee72 = t693;
    *(uint8_t*)0x7fff001fee71 = t694;
    *(uint64_t*)0x7fff001fee70 = v5091;

    // 0x1822dc776: mov qword ptr [rcx + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = t695;
    *(uint8_t*)0x7fff001feeae = t696;
    *(uint8_t*)0x7fff001feead = t697;
    *(uint8_t*)0x7fff001feeac = t698;
    *(uint8_t*)0x7fff001feeab = t699;
    *(uint8_t*)0x7fff001feeaa = t700;
    *(uint8_t*)0x7fff001feea9 = t701;
    *(uint64_t*)0x7fff001feea8 = v5165;

    // 0x1822dc79e: mov qword ptr [rcx + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = t702;
    *(uint8_t*)0x7fff001fefa6 = t703;
    *(uint8_t*)0x7fff001fefa5 = t704;
    *(uint8_t*)0x7fff001fefa4 = t705;
    *(uint8_t*)0x7fff001fefa3 = t706;
    *(uint8_t*)0x7fff001fefa2 = t707;
    *(uint8_t*)0x7fff001fefa1 = t708;
    *(uint64_t*)0x7fff001fefa0 = v5216;

    // 0x1822dc7a5: mov qword ptr [rcx + 0x168], r14
    *(uint8_t*)0x7fff001fefaf = t709;
    *(uint8_t*)0x7fff001fefae = t710;
    *(uint8_t*)0x7fff001fefad = t711;
    *(uint8_t*)0x7fff001fefac = t712;
    *(uint8_t*)0x7fff001fefab = t713;
    *(uint8_t*)0x7fff001fefaa = t714;
    *(uint8_t*)0x7fff001fefa9 = t715;
    *(uint64_t*)0x7fff001fefa8 = v5147;

    // 0x1822dc7e7: mov qword ptr [rcx + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t716;
    *(uint8_t*)0x7fff001fefce = t717;
    *(uint8_t*)0x7fff001fefcd = t718;
    *(uint8_t*)0x7fff001fefcc = t719;
    *(uint8_t*)0x7fff001fefcb = t720;
    *(uint8_t*)0x7fff001fefca = t721;
    *(uint8_t*)0x7fff001fefc9 = t722;
    *(uint64_t*)0x7fff001fefc8 = v5302;

    // 0x1822dc878: mov qword ptr [r14 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t723;
    *(uint8_t*)0x7fff001fefde = t724;
    *(uint8_t*)0x7fff001fefdd = t725;
    *(uint8_t*)0x7fff001fefdc = t726;
    *(uint8_t*)0x7fff001fefdb = t727;
    *(uint8_t*)0x7fff001fefda = t728;
    *(uint8_t*)0x7fff001fefd9 = t729;
    *(uint64_t*)0x7fff001fefd8 = v5472;

    // 0x1822dc89c: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t730;
    *(uint8_t*)0x7fff001fefe6 = t731;
    *(uint8_t*)0x7fff001fefe5 = t732;
    *(uint8_t*)0x7fff001fefe4 = t733;
    *(uint8_t*)0x7fff001fefe3 = t734;
    *(uint8_t*)0x7fff001fefe2 = t735;
    *(uint8_t*)0x7fff001fefe1 = t736;
    *(uint64_t*)0x7fff001fefe0 = v5527;

    // 0x18221a1c6: test rax, rax
    *(bytes<0>*)<sym> = v5692;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t737;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v5481;
    *(uint8_t*)0x7fff001ff016 = v5482;
    *(uint8_t*)0x7fff001ff015 = v5483;
    *(uint8_t*)0x7fff001ff014 = v5484;
    *(uint8_t*)0x7fff001ff013 = v5485;
    *(uint8_t*)0x7fff001ff012 = v5486;
    *(uint8_t*)0x7fff001ff011 = v5487;
    *(uint8_t*)0x7fff001ff00f = v2655;
    *(uint8_t*)0x7fff001ff00e = v2656;
    *(uint8_t*)0x7fff001ff00d = v2657;
    *(uint8_t*)0x7fff001ff00c = v2658;
    *(uint8_t*)0x7fff001ff00b = v2659;
    *(uint8_t*)0x7fff001ff00a = v2660;
    *(uint8_t*)0x7fff001ff009 = v2661;
    *(uint128_t*)0x7fff001ff008 = v5718;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t738;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v5311;
    *(uint8_t*)0x7fff001ff006 = v5312;
    *(uint8_t*)0x7fff001ff005 = v5313;
    *(uint8_t*)0x7fff001ff004 = v5314;
    *(uint8_t*)0x7fff001ff003 = v5315;
    *(uint8_t*)0x7fff001ff002 = v5316;
    *(uint8_t*)0x7fff001ff001 = v5317;
    *(uint8_t*)0x7fff001fefff = v2588;
    *(uint8_t*)0x7fff001feffe = v2589;
    *(uint8_t*)0x7fff001feffd = v2590;
    *(uint8_t*)0x7fff001feffc = v2591;
    *(uint8_t*)0x7fff001feffb = v2592;
    *(uint8_t*)0x7fff001feffa = v2593;
    *(uint8_t*)0x7fff001feff9 = v2594;
    *(uint128_t*)0x7fff001feff8 = v5749;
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

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t739;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v5236;
    *(uint8_t*)0x7fff001fefe6 = v5237;
    *(uint8_t*)0x7fff001fefe5 = v5238;
    *(uint8_t*)0x7fff001fefe4 = v5239;
    *(uint8_t*)0x7fff001fefe3 = v5240;
    *(uint8_t*)0x7fff001fefe2 = v5241;
    *(uint8_t*)0x7fff001fefe1 = v5242;
    *(uint8_t*)0x7fff001fefdf = v5225;
    *(uint8_t*)0x7fff001fefde = v5226;
    *(uint8_t*)0x7fff001fefdd = v5227;
    *(uint8_t*)0x7fff001fefdc = v5228;
    *(uint8_t*)0x7fff001fefdb = v5229;
    *(uint8_t*)0x7fff001fefda = v5230;
    *(uint8_t*)0x7fff001fefd9 = v5231;
    *(uint128_t*)0x7fff001fefd8 = v5810;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x7fff001ff0000000000000000000;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t740;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2462;
    *(uint8_t*)0x7fff001fefb6 = v2463;
    *(uint8_t*)0x7fff001fefb5 = v2464;
    *(uint8_t*)0x7fff001fefb4 = v2465;
    *(uint8_t*)0x7fff001fefb3 = v2466;
    *(uint8_t*)0x7fff001fefb2 = v2467;
    *(uint8_t*)0x7fff001fefb1 = v2468;
    *(uint8_t*)0x7fff001fefaf = v2443;
    *(uint8_t*)0x7fff001fefae = v2444;
    *(uint8_t*)0x7fff001fefad = v2445;
    *(uint8_t*)0x7fff001fefac = v2446;
    *(uint8_t*)0x7fff001fefab = v2447;
    *(uint8_t*)0x7fff001fefaa = v2448;
    *(uint8_t*)0x7fff001fefa9 = v2449;
    *(uint128_t*)0x7fff001fefa8 = v5901;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t741;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2413;
    *(uint8_t*)0x7fff001fef96 = v2414;
    *(uint8_t*)0x7fff001fef95 = v2415;
    *(uint8_t*)0x7fff001fef94 = v2416;
    *(uint8_t*)0x7fff001fef93 = v2417;
    *(uint8_t*)0x7fff001fef92 = v2418;
    *(uint8_t*)0x7fff001fef91 = v2419;
    *(uint8_t*)0x7fff001fef8f = v2402;
    *(uint8_t*)0x7fff001fef8e = v2403;
    *(uint8_t*)0x7fff001fef8d = v2404;
    *(uint8_t*)0x7fff001fef8c = v2405;
    *(uint8_t*)0x7fff001fef8b = v2406;
    *(uint8_t*)0x7fff001fef8a = v2407;
    *(uint8_t*)0x7fff001fef89 = v2408;
    *(uint128_t*)0x7fff001fef88 = v5962;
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

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t742;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2334;
    *(uint8_t*)0x7fff001fef56 = v2335;
    *(uint8_t*)0x7fff001fef55 = v2336;
    *(uint8_t*)0x7fff001fef54 = v2337;
    *(uint8_t*)0x7fff001fef53 = v2338;
    *(uint8_t*)0x7fff001fef52 = v2339;
    *(uint8_t*)0x7fff001fef51 = v2340;
    *(uint8_t*)0x7fff001fef4f = v2315;
    *(uint8_t*)0x7fff001fef4e = v2316;
    *(uint8_t*)0x7fff001fef4d = v2317;
    *(uint8_t*)0x7fff001fef4c = v2318;
    *(uint8_t*)0x7fff001fef4b = v2319;
    *(uint8_t*)0x7fff001fef4a = v2320;
    *(uint8_t*)0x7fff001fef49 = v2321;
    *(uint128_t*)0x7fff001fef48 = v6083;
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

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t743;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v5174;
    *(uint8_t*)0x7fff001feee6 = v5175;
    *(uint8_t*)0x7fff001feee5 = v5176;
    *(uint8_t*)0x7fff001feee4 = v5177;
    *(uint8_t*)0x7fff001feee3 = v5178;
    *(uint8_t*)0x7fff001feee2 = v5179;
    *(uint8_t*)0x7fff001feee1 = v5180;
    *(uint8_t*)0x7fff001feedf = v2179;
    *(uint8_t*)0x7fff001feede = v2180;
    *(uint8_t*)0x7fff001feedd = v2181;
    *(uint8_t*)0x7fff001feedc = v2182;
    *(uint8_t*)0x7fff001feedb = v2183;
    *(uint8_t*)0x7fff001feeda = v2184;
    *(uint8_t*)0x7fff001feed9 = v2185;
    *(uint128_t*)0x7fff001feed8 = v6294;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t744;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2187;
    *(uint8_t*)0x7fff001feed6 = v2188;
    *(uint8_t*)0x7fff001feed5 = v2189;
    *(uint8_t*)0x7fff001feed4 = v2190;
    *(uint8_t*)0x7fff001feed3 = v2191;
    *(uint8_t*)0x7fff001feed2 = v2192;
    *(uint8_t*)0x7fff001feed1 = v2193;
    *(uint8_t*)0x7fff001feecf = v2168;
    *(uint8_t*)0x7fff001feece = v2169;
    *(uint8_t*)0x7fff001feecd = v2170;
    *(uint8_t*)0x7fff001feecc = v2171;
    *(uint8_t*)0x7fff001feecb = v2172;
    *(uint8_t*)0x7fff001feeca = v2173;
    *(uint8_t*)0x7fff001feec9 = v2174;
    *(uint128_t*)0x7fff001feec8 = v6325;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t745;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2138;
    *(uint8_t*)0x7fff001feeb6 = v2139;
    *(uint8_t*)0x7fff001feeb5 = v2140;
    *(uint8_t*)0x7fff001feeb4 = v2141;
    *(uint8_t*)0x7fff001feeb3 = v2142;
    *(uint8_t*)0x7fff001feeb2 = v2143;
    *(uint8_t*)0x7fff001feeb1 = v2144;
    *(uint8_t*)0x7fff001feeaf = v5113;
    *(uint8_t*)0x7fff001feeae = v5114;
    *(uint8_t*)0x7fff001feead = v5115;
    *(uint8_t*)0x7fff001feeac = v5116;
    *(uint8_t*)0x7fff001feeab = v5117;
    *(uint8_t*)0x7fff001feeaa = v5118;
    *(uint8_t*)0x7fff001feea9 = v5119;
    *(uint128_t*)0x7fff001feea8 = v6386;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t746;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v2116;
    *(uint8_t*)0x7fff001feea6 = v2117;
    *(uint8_t*)0x7fff001feea5 = v2118;
    *(uint8_t*)0x7fff001feea4 = v2119;
    *(uint8_t*)0x7fff001feea3 = v2120;
    *(uint8_t*)0x7fff001feea2 = v2121;
    *(uint8_t*)0x7fff001feea1 = v2122;
    *(uint8_t*)0x7fff001feea0 = v2123;
    *(uint8_t*)0x7fff001fee9f = v2097;
    *(uint8_t*)0x7fff001fee9e = v2098;
    *(uint8_t*)0x7fff001fee9d = v2099;
    *(uint8_t*)0x7fff001fee9c = v2100;
    *(uint8_t*)0x7fff001fee9b = v2101;
    *(uint8_t*)0x7fff001fee9a = v2102;
    *(uint8_t*)0x7fff001fee99 = v2103;
    *(uint128_t*)0x7fff001fee98 = v6417;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint128_t*)0x7fff001fee88 = 0x600000000400;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t747;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v5102;
    *(uint8_t*)0x7fff001fee7e = v5103;
    *(uint8_t*)0x7fff001fee7d = v5104;
    *(uint8_t*)0x7fff001fee7c = v5105;
    *(uint8_t*)0x7fff001fee7b = v5106;
    *(uint8_t*)0x7fff001fee7a = v5107;
    *(uint8_t*)0x7fff001fee79 = v5108;
    *(uint128_t*)0x7fff001fee78 = v6478;

    // 0x1822b1272: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t748;
    *(uint8_t*)0x7fff001fee7e = t749;
    *(uint8_t*)0x7fff001fee7d = t750;
    *(uint8_t*)0x7fff001fee7c = t751;
    *(uint8_t*)0x7fff001fee7b = t752;
    *(uint8_t*)0x7fff001fee7a = t753;
    *(uint8_t*)0x7fff001fee79 = t754;
    *(uint64_t*)0x7fff001fee78 = v6533;

    // 0x1822b1283: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t755;
    *(uint8_t*)0x7fff001ff016 = t756;
    *(uint8_t*)0x7fff001ff015 = t757;
    *(uint8_t*)0x7fff001ff014 = t758;
    *(uint8_t*)0x7fff001ff013 = t759;
    *(uint8_t*)0x7fff001ff012 = t760;
    *(uint8_t*)0x7fff001ff011 = t761;
    *(uint64_t*)0x7fff001ff010 = v6554;

    // 0x1822dbf7d: push rbp
    *(uint8_t*)0x7fff001fee67 = t762;
    *(uint8_t*)0x7fff001fee66 = t763;
    *(uint8_t*)0x7fff001fee65 = t764;
    *(uint8_t*)0x7fff001fee64 = t765;
    *(uint8_t*)0x7fff001fee63 = t766;
    *(uint8_t*)0x7fff001fee62 = t767;
    *(uint8_t*)0x7fff001fee61 = t768;
    *(uint64_t*)0x7fff001fee60 = v5688;

    // 0x1822dbfcc: cmp r9, rax
    *(bytes<0>*)<sym> = t769;

    // 0x1822dbfe1: cmp r9, rdi
    *(bytes<0>*)<sym> = t770;

    // 0x1822dbff9: cmp r9, rdi
    *(bytes<0>*)<sym> = t771;

    // 0x1822dc005: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6707;

    // 0x1822dc00c: mov ebx, edi
    *(bytes<0>*)<sym> = t772;

    // 0x1822dc010: movzx edi, bl
    *(bytes<0>*)<sym> = t773;
    *(bytes<0>*)<sym> = t774;

    // 0x1822dc017: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v6615;

    // 0x1822dc041: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee5f = t775;
    *(uint8_t*)0x7fff001fee5e = t776;
    *(uint8_t*)0x7fff001fee5d = t777;
    *(uint8_t*)0x7fff001fee5c = t778;
    *(uint8_t*)0x7fff001fee5b = t779;
    *(uint8_t*)0x7fff001fee5a = t780;
    *(uint8_t*)0x7fff001fee59 = t781;
    *(uint64_t*)0x7fff001fee58 = v6778;

    // 0x1822dc06c: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001feddf = t782;
    *(uint8_t*)0x7fff001fedde = t783;
    *(uint8_t*)0x7fff001feddd = t784;
    *(uint8_t*)0x7fff001feddc = t785;
    *(uint8_t*)0x7fff001feddb = t786;
    *(uint8_t*)0x7fff001fedda = t787;
    *(uint8_t*)0x7fff001fedd9 = t788;
    *(uint64_t*)0x7fff001fedd8 = v6836;

    // 0x1822dc199: cmp r10, rcx
    *(bytes<0>*)<sym> = t789;

    // 0x1822dc1a0: and esi, ebx
    *(bytes<0>*)<sym> = t790;

    // 0x1822dc258: mov ebx, eax
    *(bytes<0>*)<sym> = t791;

    // 0x1822dc25a: and ebx, edx
    *(bytes<0>*)<sym> = t792;

    // 0x1822dc25c: movzx r10d, bl
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t794;

    // 0x1822dc260: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001fedd7 = t795;
    *(uint8_t*)0x7fff001fedd6 = t796;
    *(uint8_t*)0x7fff001fedd5 = t797;
    *(uint8_t*)0x7fff001fedd4 = t798;
    *(uint8_t*)0x7fff001fedd3 = t799;
    *(uint8_t*)0x7fff001fedd2 = t800;
    *(uint8_t*)0x7fff001fedd1 = t801;
    *(uint64_t*)0x7fff001fedd0 = v7419;

    // 0x1822dc292: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fede7 = t802;
    *(uint8_t*)0x7fff001fede6 = t803;
    *(uint8_t*)0x7fff001fede5 = t804;
    *(uint8_t*)0x7fff001fede4 = t805;
    *(uint8_t*)0x7fff001fede3 = t806;
    *(uint8_t*)0x7fff001fede2 = t807;
    *(uint8_t*)0x7fff001fede1 = t808;
    *(uint64_t*)0x7fff001fede0 = v7341;

    // 0x1822dc2c7: cmp r11, rcx
    *(bytes<0>*)<sym> = t809;

    // 0x1822dc2d1: movzx edx, dl
    *(bytes<0>*)<sym> = t810;
    *(bytes<0>*)<sym> = t811;

    // 0x1822dc2ef: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee3f = t812;
    *(uint8_t*)0x7fff001fee3e = t813;
    *(uint8_t*)0x7fff001fee3d = t814;
    *(uint8_t*)0x7fff001fee3c = t815;
    *(uint8_t*)0x7fff001fee3b = t816;
    *(uint8_t*)0x7fff001fee3a = t817;
    *(uint8_t*)0x7fff001fee39 = t818;
    *(uint64_t*)0x7fff001fee38 = v6510;

    // 0x1822dc2fd: and r11d, edx
    *(bytes<0>*)<sym> = t819;

    // 0x1822dc300: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee37 = t820;
    *(uint8_t*)0x7fff001fee36 = t821;
    *(uint8_t*)0x7fff001fee35 = t822;
    *(uint8_t*)0x7fff001fee34 = t823;
    *(uint8_t*)0x7fff001fee33 = t824;
    *(uint8_t*)0x7fff001fee32 = t825;
    *(uint8_t*)0x7fff001fee31 = t826;
    *(uint64_t*)0x7fff001fee30 = v7616;

    // 0x1822dc30e: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedef = t827;
    *(uint8_t*)0x7fff001fedee = t828;
    *(uint8_t*)0x7fff001feded = t829;
    *(uint8_t*)0x7fff001fedec = t830;
    *(uint8_t*)0x7fff001fedeb = t831;
    *(uint8_t*)0x7fff001fedea = t832;
    *(uint8_t*)0x7fff001fede9 = t833;
    *(uint64_t*)0x7fff001fede8 = v7645;

    // 0x1822dc3e7: mov ebx, r11d
    *(bytes<0>*)<sym> = t834;

    // 0x1822dc3fc: movzx esi, bl
    *(bytes<0>*)<sym> = t835;
    *(bytes<0>*)<sym> = t836;

    // 0x1822dc3ff: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee4f = t837;
    *(uint8_t*)0x7fff001fee4e = t838;
    *(uint8_t*)0x7fff001fee4d = t839;
    *(uint8_t*)0x7fff001fee4c = t840;
    *(uint8_t*)0x7fff001fee4b = t841;
    *(uint8_t*)0x7fff001fee4a = t842;
    *(uint8_t*)0x7fff001fee49 = t843;
    *(uint64_t*)0x7fff001fee48 = v7922;

    // 0x1822dc41a: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedff = t844;
    *(uint8_t*)0x7fff001fedfe = t845;
    *(uint8_t*)0x7fff001fedfd = t846;
    *(uint8_t*)0x7fff001fedfc = t847;
    *(uint8_t*)0x7fff001fedfb = t848;
    *(uint8_t*)0x7fff001fedfa = t849;
    *(uint8_t*)0x7fff001fedf9 = t850;
    *(uint64_t*)0x7fff001fedf8 = v7753;

    // 0x1822dc44c: cmp r10, rax
    *(bytes<0>*)<sym> = t851;

    // 0x1822dc457: movzx eax, bl
    *(bytes<0>*)<sym> = t852;
    *(bytes<0>*)<sym> = t853;

    // 0x1822dc45a: and ecx, eax
    *(bytes<0>*)<sym> = t854;

    // 0x1822dc45f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee07 = t855;
    *(uint8_t*)0x7fff001fee06 = t856;
    *(uint8_t*)0x7fff001fee05 = t857;
    *(uint8_t*)0x7fff001fee04 = t858;
    *(uint8_t*)0x7fff001fee03 = t859;
    *(uint8_t*)0x7fff001fee02 = t860;
    *(uint8_t*)0x7fff001fee01 = t861;
    *(uint64_t*)0x7fff001fee00 = v8043;

    // 0x1822dc498: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fee2f = t862;
    *(uint8_t*)0x7fff001fee2e = t863;
    *(uint8_t*)0x7fff001fee2d = t864;
    *(uint8_t*)0x7fff001fee2c = t865;
    *(uint8_t*)0x7fff001fee2b = t866;
    *(uint8_t*)0x7fff001fee2a = t867;
    *(uint8_t*)0x7fff001fee29 = t868;
    *(uint64_t*)0x7fff001fee28 = v7703;

    // 0x1822dc4a2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fee27 = t869;
    *(uint8_t*)0x7fff001fee26 = t870;
    *(uint8_t*)0x7fff001fee25 = t871;
    *(uint8_t*)0x7fff001fee24 = t872;
    *(uint8_t*)0x7fff001fee23 = t873;
    *(uint8_t*)0x7fff001fee22 = t874;
    *(uint8_t*)0x7fff001fee21 = t875;
    *(uint64_t*)0x7fff001fee20 = v7935;

    // 0x1822dc4c1: cmp r11, rax
    *(bytes<0>*)<sym> = t876;

    // 0x1822dc4c7: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fee1f = t877;
    *(uint8_t*)0x7fff001fee1e = t878;
    *(uint8_t*)0x7fff001fee1d = t879;
    *(uint8_t*)0x7fff001fee1c = t880;
    *(uint8_t*)0x7fff001fee1b = t881;
    *(uint8_t*)0x7fff001fee1a = t882;
    *(uint8_t*)0x7fff001fee19 = t883;
    *(uint64_t*)0x7fff001fee18 = v7896;

    // 0x1822dc4fa: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = t884;
    *(uint8_t*)0x7fff001fee56 = t885;
    *(uint8_t*)0x7fff001fee55 = t886;
    *(uint8_t*)0x7fff001fee54 = t887;
    *(uint8_t*)0x7fff001fee53 = t888;
    *(uint8_t*)0x7fff001fee52 = t889;
    *(uint8_t*)0x7fff001fee51 = t890;
    *(uint64_t*)0x7fff001fee50 = v8244;

    // 0x1822dc502: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee47 = t891;
    *(uint8_t*)0x7fff001fee46 = t892;
    *(uint8_t*)0x7fff001fee45 = t893;
    *(uint8_t*)0x7fff001fee44 = t894;
    *(uint8_t*)0x7fff001fee43 = t895;
    *(uint8_t*)0x7fff001fee42 = t896;
    *(uint8_t*)0x7fff001fee41 = t897;
    *(uint64_t*)0x7fff001fee40 = v8257;

    // 0x1822dc50a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee0f = t898;
    *(uint8_t*)0x7fff001fee0e = t899;
    *(uint8_t*)0x7fff001fee0d = t900;
    *(uint8_t*)0x7fff001fee0c = t901;
    *(uint8_t*)0x7fff001fee0b = t902;
    *(uint8_t*)0x7fff001fee0a = t903;
    *(uint8_t*)0x7fff001fee09 = t904;
    *(uint64_t*)0x7fff001fee08 = v8270;

    // 0x1822dc515: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xbd;
    *(uint64_t*)0x7fff001fedf0 = v8283;

    // 0x1822dc527: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001fedbf = t905;
    *(uint8_t*)0x7fff001fedbe = t906;
    *(uint8_t*)0x7fff001fedbd = t907;
    *(uint8_t*)0x7fff001fedbc = t908;
    *(uint8_t*)0x7fff001fedbb = t909;
    *(uint8_t*)0x7fff001fedba = t910;
    *(uint8_t*)0x7fff001fedb9 = t911;
    *(uint64_t*)0x7fff001fedb8 = v8298;

    // 0x1822dc5b0: mov r11d, esi
    *(bytes<0>*)<sym> = t912;

    // 0x1822dc5ca: movzx eax, r11b
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x1822dc5ce: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee5f = t915;
    *(uint8_t*)0x7fff001fee5e = t916;
    *(uint8_t*)0x7fff001fee5d = t917;
    *(uint8_t*)0x7fff001fee5c = t918;
    *(uint8_t*)0x7fff001fee5b = t919;
    *(uint8_t*)0x7fff001fee5a = t920;
    *(uint8_t*)0x7fff001fee59 = t921;
    *(uint64_t*)0x7fff001fee58 = v8492;

    // 0x1822dc5ed: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fee17 = t922;
    *(uint8_t*)0x7fff001fee16 = t923;
    *(uint8_t*)0x7fff001fee15 = t924;
    *(uint8_t*)0x7fff001fee14 = t925;
    *(uint8_t*)0x7fff001fee13 = t926;
    *(uint8_t*)0x7fff001fee12 = t927;
    *(uint8_t*)0x7fff001fee11 = t928;
    *(uint64_t*)0x7fff001fee10 = v8386;

    // 0x1822dc61e: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001fedbf = t929;
    *(uint8_t*)0x7fff001fedbe = t930;
    *(uint8_t*)0x7fff001fedbd = t931;
    *(uint8_t*)0x7fff001fedbc = t932;
    *(uint8_t*)0x7fff001fedbb = t933;
    *(uint8_t*)0x7fff001fedba = t934;
    *(uint8_t*)0x7fff001fedb9 = t935;
    *(uint64_t*)0x7fff001fedb8 = v8575;

    // 0x1822dc63b: cmp rax, rcx
    *(bytes<0>*)<sym> = t936;

    // 0x1822dc641: movzx eax, dil
    *(bytes<0>*)<sym> = t937;
    *(bytes<0>*)<sym> = t938;

    // 0x1822dc645: and ebx, eax
    *(bytes<0>*)<sym> = t939;

    // 0x1822dc707: movzx eax, al
    *(bytes<0>*)<sym> = t940;
    *(bytes<0>*)<sym> = t941;

    // 0x1822dc70a: and eax, 1
    *(bytes<0>*)<sym> = t942;

    // 0x1822dc72c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee4f = t943;
    *(uint8_t*)0x7fff001fee4e = t944;
    *(uint8_t*)0x7fff001fee4d = t945;
    *(uint8_t*)0x7fff001fee4c = t946;
    *(uint8_t*)0x7fff001fee4b = t947;
    *(uint8_t*)0x7fff001fee4a = t948;
    *(uint8_t*)0x7fff001fee49 = t949;
    *(uint64_t*)0x7fff001fee48 = v8884;

    // 0x1822dc749: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee7f = t950;
    *(uint8_t*)0x7fff001fee7e = t951;
    *(uint8_t*)0x7fff001fee7d = t952;
    *(uint8_t*)0x7fff001fee7c = t953;
    *(uint8_t*)0x7fff001fee7b = t954;
    *(uint8_t*)0x7fff001fee7a = t955;
    *(uint8_t*)0x7fff001fee79 = t956;
    *(uint64_t*)0x7fff001fee78 = v8774;

    // 0x1822dc74c: mov qword ptr [rcx + 0x30], r14
    *(uint8_t*)0x7fff001feeaf = t957;
    *(uint8_t*)0x7fff001feeae = t958;
    *(uint8_t*)0x7fff001feead = t959;
    *(uint8_t*)0x7fff001feeac = t960;
    *(uint8_t*)0x7fff001feeab = t961;
    *(uint8_t*)0x7fff001feeaa = t962;
    *(uint8_t*)0x7fff001feea9 = t963;
    *(uint64_t*)0x7fff001feea8 = v8934;

    // 0x1822dc776: mov qword ptr [rcx + 0x68], rdx
    *(uint8_t*)0x7fff001feee7 = t964;
    *(uint8_t*)0x7fff001feee6 = t965;
    *(uint8_t*)0x7fff001feee5 = t966;
    *(uint8_t*)0x7fff001feee4 = t967;
    *(uint8_t*)0x7fff001feee3 = t968;
    *(uint8_t*)0x7fff001feee2 = t969;
    *(uint8_t*)0x7fff001feee1 = t970;
    *(uint64_t*)0x7fff001feee0 = v9008;

    // 0x1822dc79e: mov qword ptr [rcx + 0x160], r8
    *(uint8_t*)0x7fff001fefdf = t971;
    *(uint8_t*)0x7fff001fefde = t972;
    *(uint8_t*)0x7fff001fefdd = t973;
    *(uint8_t*)0x7fff001fefdc = t974;
    *(uint8_t*)0x7fff001fefdb = t975;
    *(uint8_t*)0x7fff001fefda = t976;
    *(uint8_t*)0x7fff001fefd9 = t977;
    *(uint64_t*)0x7fff001fefd8 = v9059;

    // 0x1822dc7a5: mov qword ptr [rcx + 0x168], r14
    *(uint8_t*)0x7fff001fefe7 = t978;
    *(uint8_t*)0x7fff001fefe6 = t979;
    *(uint8_t*)0x7fff001fefe5 = t980;
    *(uint8_t*)0x7fff001fefe4 = t981;
    *(uint8_t*)0x7fff001fefe3 = t982;
    *(uint8_t*)0x7fff001fefe2 = t983;
    *(uint8_t*)0x7fff001fefe1 = t984;
    *(uint64_t*)0x7fff001fefe0 = v8990;

    // 0x1822dc7e7: mov qword ptr [rcx + 0x188], rax
    *(uint8_t*)0x7fff001ff007 = t985;
    *(uint8_t*)0x7fff001ff006 = t986;
    *(uint8_t*)0x7fff001ff005 = t987;
    *(uint8_t*)0x7fff001ff004 = t988;
    *(uint8_t*)0x7fff001ff003 = t989;
    *(uint8_t*)0x7fff001ff002 = t990;
    *(uint8_t*)0x7fff001ff001 = t991;
    *(uint64_t*)0x7fff001ff000 = v9145;

    // 0x1822dc878: mov qword ptr [r14 + 0x198], r9
    *(uint8_t*)0x7fff001ff017 = t992;
    *(uint8_t*)0x7fff001ff016 = t993;
    *(uint8_t*)0x7fff001ff015 = t994;
    *(uint8_t*)0x7fff001ff014 = t995;
    *(uint8_t*)0x7fff001ff013 = t996;
    *(uint8_t*)0x7fff001ff012 = t997;
    *(uint8_t*)0x7fff001ff011 = t998;
    *(uint64_t*)0x7fff001ff010 = v9315;

    // 0x1822dc89c: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t999;
    *(uint8_t*)0x7fff001ff01e = t1000;
    *(uint8_t*)0x7fff001ff01d = t1001;
    *(uint8_t*)0x7fff001ff01c = t1002;
    *(uint8_t*)0x7fff001ff01b = t1003;
    *(uint8_t*)0x7fff001ff01a = t1004;
    *(uint8_t*)0x7fff001ff019 = t1005;
    *(uint64_t*)0x7fff001ff018 = v9370;

    // 0x18221b8f8: call 0x18221a20d
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x82;
    *(uint8_t*)0x7fff001fee72 = 0x21;
    *(uint8_t*)0x7fff001fee71 = 0xb8;
    *(uint64_t*)0x7fff001fee70 = 0x18221b8fd;
```
