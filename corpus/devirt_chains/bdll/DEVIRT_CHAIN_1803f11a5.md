# Devirtualized pseudocode — chain bdll_1803f11a5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f11a5` |
| seed | `0x274d0942af2bdf92` |
| insns_emulated | `1313` |
| expected_insns | `1252` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803e4dec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1137 |
| raw mem_writes | 1623 |
| stmts after lifting | 2760 |
| constant-only writes before fold | 1213 |
| constant-only writes after fold  | 1213 |
| byte-stores coalesced | 177 |
| stmts killed by DCE | 852 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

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
    t1 = (v3416 ^ v3414)
    t2 = (v3418 * v3414)
    t3 = (v3429 >> 0x3c)
    t4 = (v3438 >> 0x20)
    t5 = (v3440 >> (zext<64>(extract<7:0>(v3431)) & 0x3f))
    t6 = (v3447 ^ v3425)
    t7 = (v3454 * v3414)
    t8 = (v3467 ^ v3465)
    t9 = (v3469 * v3465)
   t10 = (v3480 >> 0x3c)
   t11 = (v3489 >> 0x20)
   t12 = (v3491 >> (zext<64>(extract<7:0>(v3482)) & 0x3f))
   t13 = (v3498 ^ v3476)
   t14 = (v3505 * v3465)
   t15 = (v3461 ^ v3512)
   t16 = (v3525 ^ v3523)
   t17 = (v3527 * v3523)
   t18 = (v3538 >> 0x3c)
   t19 = (v3547 >> 0x20)
   t20 = (v3549 >> (zext<64>(extract<7:0>(v3540)) & 0x3f))
   t21 = (v3563 ^ v3516)
   t22 = (v3556 ^ v3534)
   t23 = (v3572 * v3523)
   t24 = (v3579 ^ v3512)
   t25 = (v3590 ^ v3583)
   t26 = (v3592 | v3565)
   t27 = concat(extract<63:8>(v3649), ((v3654 == 1) ? 0x1 : 0x0))
   t28 = (v3675 ^ v3658)
   t29 = (v3677 * v3658)
   t30 = (v3688 >> 0x3c)
   t31 = (v3697 >> 0x20)
   t32 = (v3699 >> (zext<64>(extract<7:0>(v3690)) & 0x3f))
   t33 = (v3706 ^ v3684)
   t34 = (v3791 * v3658)
   t35 = concat(0x0, (0x1 & ((v3654 == 1) ? 0x1 : 0x0)))
   t36 = (v3798 ^ v3512)
   t37 = concat(0x0, ((v3824 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3831)
   t39 = zext<?>(v3834)
   t40 = (v3857 ^ v3855)
   t41 = (v3859 * v3855)
   t42 = (v3870 >> 0x3c)
   t43 = (v3879 >> 0x20)
   t44 = (v3881 >> (zext<64>(extract<7:0>(v3872)) & 0x3f))
   t45 = (v3888 ^ v3866)
   t46 = (v3895 * v3855)
   t47 = (v3902 ^ v3512)
   t48 = (v3932 - v3924)
   t49 = (v3942 + v3934)
   t50 = (v3944 * v3842)
   t51 = (v3958 ^ v3956)
   t52 = (v3960 * v3956)
   t53 = (v3971 >> 0x3c)
   t54 = (v3980 >> 0x20)
   t55 = (v3982 >> (zext<64>(extract<7:0>(v3973)) & 0x3f))
   t56 = (v3952 + v3924)
   t57 = (v3989 ^ v3967)
   t58 = (v4004 * v3956)
   t59 = (v4017 ^ v4015)
   t60 = (v4019 * v4015)
   t61 = (v4030 >> 0x3c)
   t62 = (v4039 >> 0x20)
   t63 = (v4041 >> (zext<64>(extract<7:0>(v4032)) & 0x3f))
   t64 = (v4048 ^ v4026)
   t65 = (v4055 * v4015)
   t66 = (v4011 ^ v4062)
   t67 = (v4073 ^ v4066)
   t68 = (v4084 ^ v4082)
   t69 = (v4088 * v4082)
   t70 = (v4099 >> 0x3c)
   t71 = (v4108 >> 0x20)
   t72 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
   t73 = (v4117 ^ v4095)
   t74 = (v4124 * v4082)
   t75 = (v4131 ^ v4062)
   t76 = (v4142 ^ v4135)
   t77 = (v4173 - v3996)
   t78 = (v4144 | v4075)
   t79 = concat(extract<63:8>(v4075), ((v4194 == 1) ? 0x1 : 0x0))
   t80 = (v4200 ^ v4198)
   t81 = (v4215 * v4198)
   t82 = (v4226 >> 0x3c)
   t83 = (v4235 >> 0x20)
   t84 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t85 = (v4244 ^ v4222)
   t86 = (v4251 * v4198)
   t87 = concat(0x0, (0x1 & ((v4194 == 1) ? 0x1 : 0x0)))
   t88 = (v4258 ^ v4062)
   t89 = concat(0x0, ((v4291 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4298)
   t91 = (v4303 ^ v4301)
   t92 = (v4305 * v4301)
   t93 = (v4316 >> 0x3c)
   t94 = (v4325 >> 0x20)
   t95 = (v4327 >> (zext<64>(extract<7:0>(v4318)) & 0x3f))
   t96 = zext<?>(v4341)
   t97 = (v4334 ^ v4312)
   t98 = (v4362 * v4301)
   t99 = (v4369 ^ v4062)
  t100 = (v4373 - v3996)
  t101 = (v4380 - v4187)
  t102 = (v4407 + v4388)
  t103 = (v4409 * v4349)
  t104 = concat(extract<63:8>(v4349), 0x1)
  t105 = zext<?>(v4610)
  t106 = concat(extract<63:8>(v4611), 0x1)
  t107 = (v4187 + v4604)
  t108 = (v4620 + v3996)
  t109 = (v4630 - v4622)
  t110 = concat(extract<63:8>(v4202), 0x0)
  t111 = (v4832 - v3996)
  t112 = (v4834 - v4187)
  t113 = (v4842 - v4604)
  t114 = (v4850 - v4653)
  t115 = (v4866 + v4858)
  t116 = (v4622 + v3724)
  t117 = (v4876 + v4653)
  t118 = (v4892 + v4884)
  t119 = (v4938 - v4931)
  t120 = (v4948 + v4940)
  t121 = (v5003 + v3906)
  t122 = (v5005 * v5013)
  t123 = (v5019 - v5015)
  t124 = (v4825 - v5015)
  t125 = (v5035 - v5031)
  t126 = (v5051 + v5043)
  t127 = (v5084 | v5065)
  t128 = (v4950 * v5091)
  t129 = (v5074 + v5098)
  t130 = (v5136 - v5138)
  t131 = (v5140 * v5091)
  t132 = (v5148 + v5138)
  t133 = (v5138 - v5134)
  t134 = (v5171 * v5091)
  t135 = (v5179 + v5134)
  t136 = (v5206 - v4960)
  t137 = (v5216 + v5208)
  t138 = (v5218 * v5091)
  t139 = (v5228 + v5236)
  t140 = -(v5193)
  t141 = (v5261 * v5091)
  t142 = (v5269 + v5193)
  t143 = (v5349 + v5015)
  t144 = (v5357 + v5031)
  t145 = (v5375 + v5373)
  t146 = (v5013 | v3617)
  t147 = (v5082 | v4155)
  t148 = (v5418 * v5404)
  t149 = (v5426 * v5404)
  t150 = (v5438 + v5434)
  t151 = (v5440 * v5411)
  t152 = (v5434 - v5448)
  t153 = (v5462 + v5460)
  t154 = (v5420 + v5345)
  t155 = (v5476 + v5448)
  t156 = (v5484 + v5472)
  t157 = (v5500 + v5492)
  t158 = (v5502 + v4906)
  t159 = zext<?>(v5618)
  t160 = zext<?>(v5739)
  t161 = zext<?>(v5770)
  t162 = zext<?>(v5861)
  t163 = zext<?>(v5952)
  t164 = zext<?>(v5983)
  t165 = zext<?>(v6014)
  t166 = zext<?>(v6075)
  t167 = zext<?>(v6106)
  t168 = zext<?>(v6227)
  t169 = zext<?>(v6318)
  t170 = (v6371 + v6369)
  t171 = (v6392 + v6369)
  t172 = (v6373 + 0x17fffb669)
  t173 = (v6421 + v6413)
  t174 = (v6461 ^ v6459)
  t175 = concat(extract<63:8>(v6423), (((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((~(v6497) & ~(v6501)) == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, ((v6516 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6537)
  t179 = concat(extract<63:8>(v6538), (((v6516 == 1) ? 0x1 : 0x0) | (((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0)))
  t180 = zext<?>(v6548)
  t181 = (v6561 - v6463)
  t182 = (v6571 + v6563)
  t183 = (v6573 * v6549)
  t184 = (v6463 + v6455)
  t185 = (v6585 + v6581)
  t186 = (v6601 ^ v6459)
  t187 = (v6610 + v6603)
  t188 = (v6620 ^ v6459)
  t189 = (v6553 - v6622)
  t190 = (v6637 + v6629)
  t191 = (v6639 * v6549)
  t192 = (v6622 + v6455)
  t193 = (v6651 + v6647)
  t194 = (v6682 ^ v6678)
  t195 = (v6684 * v6678)
  t196 = (v6695 >> 0x3c)
  t197 = (v6704 >> 0x20)
  t198 = (v6706 >> (zext<64>(extract<7:0>(v6697)) & 0x3f))
  t199 = (v6457 ^ v6720)
  t200 = (v6722 * v6720)
  t201 = (v6733 >> 0x3c)
  t202 = (v6742 >> 0x20)
  t203 = (v6744 >> (zext<64>(extract<7:0>(v6735)) & 0x3f))
  t204 = (v6713 ^ v6691)
  t205 = (v6758 * v6678)
  t206 = (v6751 ^ v6729)
  t207 = (v6769 * v6720)
  t208 = (v6776 ^ v6765)
  t209 = (v6787 + v6780)
  t210 = (v6799 ^ v6797)
  t211 = (v6801 * v6797)
  t212 = (v6812 >> 0x3c)
  t213 = (v6821 >> 0x20)
  t214 = (v6823 >> (zext<64>(extract<7:0>(v6814)) & 0x3f))
  t215 = (v6830 ^ v6808)
  t216 = (v6837 * v6797)
  t217 = (v6844 ^ v6765)
  t218 = (v6855 ^ v6848)
  t219 = (v6866 ^ v6864)
  t220 = (v6879 * v6864)
  t221 = (v6890 >> 0x3c)
  t222 = (v6899 >> 0x20)
  t223 = (v6901 >> (zext<64>(extract<7:0>(v6892)) & 0x3f))
  t224 = (v6908 ^ v6886)
  t225 = (v6915 * v6864)
  t226 = (v6922 ^ v6765)
  t227 = (v6933 ^ v6926)
  t228 = (v6935 | v6857)
  t229 = concat(0x0, ((v6954 == 1) ? 0x1 : 0x0))
  t230 = (v6960 ^ v6958)
  t231 = (v6962 * v6958)
  t232 = (v6973 >> 0x3c)
  t233 = (v6982 >> 0x20)
  t234 = (v6984 >> (zext<64>(extract<7:0>(v6975)) & 0x3f))
  t235 = (v6991 ^ v6969)
  t236 = (v6998 * v6958)
  t237 = (v7005 ^ v6765)
  t238 = concat(0x0, ((v7031 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v7037)
  t240 = (v7038 * v6789)
  t241 = concat(0x0, (((~(v7073) & ~(v7077)) == 1) ? 0x1 : 0x0))
  t242 = (v7083 ^ v7081)
  t243 = (v7085 * v7081)
  t244 = (v7096 >> 0x3c)
  t245 = (v7105 >> 0x20)
  t246 = (v7107 >> (zext<64>(extract<7:0>(v7098)) & 0x3f))
  t247 = (v7114 ^ v7092)
  t248 = (v7121 * v7081)
  t249 = (v7134 ^ v7132)
  t250 = (v7136 * v7132)
  t251 = (v7147 >> 0x3c)
  t252 = (v7156 >> 0x20)
  t253 = (v7158 >> (zext<64>(extract<7:0>(v7149)) & 0x3f))
  t254 = (v7165 ^ v7143)
  t255 = (v7172 * v7132)
  t256 = (v7128 ^ v7179)
  t257 = (v7192 ^ v7190)
  t258 = (v7194 * v7190)
  t259 = (v7205 >> 0x3c)
  t260 = (v7214 >> 0x20)
  t261 = (v7216 >> (zext<64>(extract<7:0>(v7207)) & 0x3f))
  t262 = (v7230 ^ v7183)
  t263 = (v7223 ^ v7201)
  t264 = (v7239 * v7190)
  t265 = (v7246 ^ v7179)
  t266 = (v7257 ^ v7250)
  t267 = zext<?>(v7266)
  t268 = zext<?>(v7285)
  t269 = (v7304 - v7045)
  t270 = (v7306 * v7286)
  t271 = (v7259 | v7232)
  t272 = concat(extract<63:8>(v7318), ((v7323 == 1) ? 0x1 : 0x0))
  t273 = (v7344 ^ v7327)
  t274 = (v7346 * v7327)
  t275 = (v7357 >> 0x3c)
  t276 = (v7366 >> 0x20)
  t277 = (v7368 >> (zext<64>(extract<7:0>(v7359)) & 0x3f))
  t278 = (v7375 ^ v7353)
  t279 = (v7460 * v7327)
  t280 = concat(0x0, ((((~(v7073) & ~(v7077)) == 1) ? 0x1 : 0x0) & ((v7323 == 1) ? 0x1 : 0x0)))
  t281 = (v7467 ^ v7179)
  t282 = concat(0x0, ((v7493 == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v7500)
  t284 = zext<?>(v7503)
  t285 = (v7526 ^ v7524)
  t286 = (v7528 * v7524)
  t287 = (v7539 >> 0x3c)
  t288 = (v7548 >> 0x20)
  t289 = (v7550 >> (zext<64>(extract<7:0>(v7541)) & 0x3f))
  t290 = (v7557 ^ v7535)
  t291 = (v7564 * v7524)
  t292 = (v7571 ^ v7179)
  t293 = (v7314 + v7045)
  t294 = (v7601 - v7593)
  t295 = (v7611 + v7603)
  t296 = (v7613 * v7511)
  t297 = (v7627 ^ v7625)
  t298 = (v7629 * v7625)
  t299 = (v7640 >> 0x3c)
  t300 = (v7649 >> 0x20)
  t301 = (v7651 >> (zext<64>(extract<7:0>(v7642)) & 0x3f))
  t302 = (v7621 + v7593)
  t303 = (v7658 ^ v7636)
  t304 = (v7673 * v7625)
  t305 = (v7686 ^ v7684)
  t306 = (v7688 * v7684)
  t307 = (v7699 >> 0x3c)
  t308 = (v7708 >> 0x20)
  t309 = (v7710 >> (zext<64>(extract<7:0>(v7701)) & 0x3f))
  t310 = (v7717 ^ v7695)
  t311 = (v7724 * v7684)
  t312 = (v7680 ^ v7731)
  t313 = (v7742 ^ v7735)
  t314 = (v7753 ^ v7751)
  t315 = (v7757 * v7751)
  t316 = (v7768 >> 0x3c)
  t317 = (v7777 >> 0x20)
  t318 = (v7779 >> (zext<64>(extract<7:0>(v7770)) & 0x3f))
  t319 = (v7786 ^ v7764)
  t320 = (v7793 * v7751)
  t321 = (v7800 ^ v7731)
  t322 = (v7811 ^ v7804)
  t323 = zext<?>(v7822)
  t324 = zext<?>(v7825)
  t325 = (v7844 - v7665)
  t326 = (v7846 * v7826)
  t327 = (v7813 | v7744)
  t328 = concat(extract<63:8>(v7744), ((v7865 == 1) ? 0x1 : 0x0))
  t329 = (v7871 ^ v7869)
  t330 = (v7886 * v7869)
  t331 = (v7897 >> 0x3c)
  t332 = (v7906 >> 0x20)
  t333 = (v7908 >> (zext<64>(extract<7:0>(v7899)) & 0x3f))
  t334 = (v7915 ^ v7893)
  t335 = (v7922 * v7869)
  t336 = concat(extract<63:8>(v7823), ((((~(v6497) & ~(v6501)) == 1) ? 0x1 : 0x0) & ((v7865 == 1) ? 0x1 : 0x0)))
  t337 = (v7929 ^ v7731)
  t338 = concat(0x0, ((v7962 == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v7969)
  t340 = (v7974 ^ v7972)
  t341 = (v7976 * v7972)
  t342 = (v7987 >> 0x3c)
  t343 = (v7996 >> 0x20)
  t344 = (v7998 >> (zext<64>(extract<7:0>(v7989)) & 0x3f))
  t345 = zext<?>(v8012)
  t346 = (v8005 ^ v7983)
  t347 = (v8033 * v7972)
  t348 = (v8040 ^ v7731)
  t349 = (v8044 - v7665)
  t350 = (v8051 - v7858)
  t351 = (v8078 + v8059)
  t352 = (v8092 ^ v8088)
  t353 = (v8094 * v8088)
  t354 = (v8105 >> 0x3c)
  t355 = (v8114 >> 0x20)
  t356 = (v8116 >> (zext<64>(extract<7:0>(v8107)) & 0x3f))
  t357 = (v8132 ^ v8130)
  t358 = (v8134 * v8130)
  t359 = (v8145 >> 0x3c)
  t360 = (v8154 >> 0x20)
  t361 = (v8156 >> (zext<64>(extract<7:0>(v8147)) & 0x3f))
  t362 = (v8123 ^ v8101)
  t363 = (v8170 * v8088)
  t364 = (v8163 ^ v8141)
  t365 = (v8181 * v8130)
  t366 = (v8188 ^ v8177)
  t367 = (v8199 ^ v8192)
  t368 = (v8210 ^ v8208)
  t369 = (v8212 * v8208)
  t370 = (v8223 >> 0x3c)
  t371 = (v8232 >> 0x20)
  t372 = (v8234 >> (zext<64>(extract<7:0>(v8225)) & 0x3f))
  t373 = (v8241 ^ v8219)
  t374 = (v8248 * v8208)
  t375 = (v8255 ^ v8177)
  t376 = (v8266 ^ v8259)
  t377 = (v8080 * v8020)
  t378 = concat(extract<63:8>(v8020), (((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0))
  t379 = zext<?>(v8281)
  t380 = concat(extract<63:8>(v8282), ((((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0) & v7068))
  t381 = (v7858 + v8275)
  t382 = (v8291 + v7665)
  t383 = (v8301 - v8293)
  t384 = zext<?>(v8312)
  t385 = (v8303 * v8313)
  t386 = (v8268 | v8201)
  t387 = concat(extract<63:8>(v7873), ((v8335 == 1) ? 0x1 : 0x0))
  t388 = (v8341 ^ v8339)
  t389 = (v8343 * v8339)
  t390 = (v8354 >> 0x3c)
  t391 = (v8363 >> 0x20)
  t392 = (v8365 >> (zext<64>(extract<7:0>(v8356)) & 0x3f))
  t393 = (v8372 ^ v8350)
  t394 = (v8396 * v8339)
  t395 = concat(extract<63:8>(v7873), (((v8335 == 1) ? 0x1 : 0x0) & (((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0)))
  t396 = (v8403 ^ v8177)
  t397 = concat(0x0, ((v8436 == 1) ? 0x1 : 0x0))
  t398 = zext<?>(v8441)
  t399 = zext<?>(v8444)
  t400 = (v8090 ^ v8452)
  t401 = (v8454 * v8452)
  t402 = (v8465 >> 0x3c)
  t403 = (v8474 >> 0x20)
  t404 = (v8476 >> (zext<64>(extract<7:0>(v8467)) & 0x3f))
  t405 = (v8483 ^ v8461)
  t406 = (v8490 * v8452)
  t407 = (v8497 ^ v8177)
  t408 = (v8508 - v7665)
  t409 = (v8510 - v7858)
  t410 = (v8518 - v8275)
  t411 = (v8526 - v8326)
  t412 = (v8542 + v8534)
  t413 = (v8293 + v7393)
  t414 = (v8552 + v8326)
  t415 = (v8568 + v8560)
  t416 = (v8544 * v8445)
  t417 = (v8570 + v8578)
  t418 = (v8603 ^ v8605)
  t419 = (v8614 - v8607)
  t420 = (v8624 + v8616)
  t421 = (v8634 ^ v8605)
  t422 = (v8643 ^ v8605)
  t423 = (v8652 ^ v8605)
  t424 = concat(extract<63:8>(v8605), ~(extract<7:0>(v8605)))
  t425 = zext<?>(v8664)
  t426 = zext<?>(v8667)
  t427 = (v8668 | v6524)
  t428 = (v8682 + v7575)
  t429 = (v8684 * v8692)
  t430 = (v8698 - v8694)
  t431 = (v8700 * v8708)
  t432 = (v8501 - v8694)
  t433 = (v8714 - v8710)
  t434 = (v8730 + v8722)
  t435 = (v8732 * v8445)
  t436 = (v8445 | v8708)
  t437 = (v8751 + v8607)
  t438 = (v8675 | v8761)
  t439 = (v8763 | v8744)
  t440 = (v8626 * v8770)
  t441 = (v8753 + v8777)
  t442 = (v8815 - v8817)
  t443 = (v8819 * v8770)
  t444 = (v8827 + v8817)
  t445 = (v8817 - v8813)
  t446 = (v8850 * v8770)
  t447 = (v8858 + v8813)
  t448 = (v8885 - v8636)
  t449 = (v8895 + v8887)
  t450 = (v8905 + v8636)
  t451 = (v8897 * v8770)
  t452 = (v8907 + v8915)
  t453 = (v8938 - v8872)
  t454 = (v8940 * v8770)
  t455 = (v8948 + v8872)
  t456 = (v8654 - v8645)
  t457 = (v8981 + v8973)
  t458 = (v8991 + v8645)
  t459 = (v8983 * v8744)
  t460 = (v8993 + v9001)
  t461 = (v9026 + v9024)
  t462 = (v9028 + v8694)
  t463 = (v9036 + v8710)
  t464 = (v9054 + v9052)
  t465 = (v9056 + v8740)
  t466 = (v8692 | v7286)
  t467 = (v8761 | v7826)
  t468 = (v9097 * v9083)
  t469 = (v9105 * v9083)
  t470 = (v9117 + v9113)
  t471 = (v9119 * v9090)
  t472 = (v9113 - v9127)
  t473 = (v9141 + v9139)
  t474 = (v9143 * v8744)
  t475 = (v9099 + v9024)
  t476 = (v9155 + v9127)
  t477 = (v9163 + v9151)
  t478 = (v9179 + v9171)
  t479 = (v9181 + v8582)
  t480 = extract<63:56>(v2059)
  t481 = extract<55:48>(v2059)
  t482 = extract<47:40>(v2059)
  t483 = extract<39:32>(v2059)
  t484 = extract<31:24>(v2059)
  t485 = extract<23:16>(v2059)
  t486 = extract<15:8>(v2059)
  t487 = extract<63:56>(v2050)
  t488 = extract<55:48>(v2050)
  t489 = extract<47:40>(v2050)
  t490 = extract<39:32>(v2050)
  t491 = extract<31:24>(v2050)
  t492 = extract<23:16>(v2050)
  t493 = extract<15:8>(v2050)
  t494 = extract<63:56>(v2056)
  t495 = extract<55:48>(v2056)
  t496 = extract<47:40>(v2056)
  t497 = extract<39:32>(v2056)
  t498 = extract<31:24>(v2056)
  t499 = extract<23:16>(v2056)
  t500 = extract<15:8>(v2056)
  t501 = extract<63:56>(v2048)
  t502 = extract<55:48>(v2048)
  t503 = extract<47:40>(v2048)
  t504 = extract<39:32>(v2048)
  t505 = extract<31:24>(v2048)
  t506 = extract<23:16>(v2048)
  t507 = extract<15:8>(v2048)
  t508 = extract<63:56>(v2049)
  t509 = extract<55:48>(v2049)
  t510 = extract<47:40>(v2049)
  t511 = extract<39:32>(v2049)
  t512 = extract<31:24>(v2049)
  t513 = extract<23:16>(v2049)
  t514 = extract<15:8>(v2049)
  t515 = extract<63:56>(v2055)
  t516 = extract<55:48>(v2055)
  t517 = extract<47:40>(v2055)
  t518 = extract<39:32>(v2055)
  t519 = extract<31:24>(v2055)
  t520 = extract<23:16>(v2055)
  t521 = extract<15:8>(v2055)
  t522 = extract<63:56>(v2054)
  t523 = extract<55:48>(v2054)
  t524 = extract<47:40>(v2054)
  t525 = extract<39:32>(v2054)
  t526 = extract<31:24>(v2054)
  t527 = extract<23:16>(v2054)
  t528 = extract<15:8>(v2054)
  t529 = extract<63:56>(v2051)
  t530 = extract<55:48>(v2051)
  t531 = extract<47:40>(v2051)
  t532 = extract<39:32>(v2051)
  t533 = extract<31:24>(v2051)
  t534 = extract<23:16>(v2051)
  t535 = extract<15:8>(v2051)
  t536 = extract<63:56>(v2247)
  t537 = extract<55:48>(v2247)
  t538 = extract<47:40>(v2247)
  t539 = extract<39:32>(v2247)
  t540 = extract<31:24>(v2247)
  t541 = extract<23:16>(v2247)
  t542 = extract<15:8>(v2247)
  t543 = extract<63:56>(v2058)
  t544 = extract<55:48>(v2058)
  t545 = extract<47:40>(v2058)
  t546 = extract<39:32>(v2058)
  t547 = extract<31:24>(v2058)
  t548 = extract<23:16>(v2058)
  t549 = extract<15:8>(v2058)
  t550 = extract<63:56>(v2053)
  t551 = extract<55:48>(v2053)
  t552 = extract<47:40>(v2053)
  t553 = extract<39:32>(v2053)
  t554 = extract<31:24>(v2053)
  t555 = extract<23:16>(v2053)
  t556 = extract<15:8>(v2053)
  t557 = extract<63:56>(v2057)
  t558 = extract<55:48>(v2057)
  t559 = extract<47:40>(v2057)
  t560 = extract<39:32>(v2057)
  t561 = extract<31:24>(v2057)
  t562 = extract<23:16>(v2057)
  t563 = extract<15:8>(v2057)
  t564 = extract<63:56>(v3367)
  t565 = extract<55:48>(v3367)
  t566 = extract<47:40>(v3367)
  t567 = extract<39:32>(v3367)
  t568 = extract<31:24>(v3367)
  t569 = extract<23:16>(v3367)
  t570 = extract<15:8>(v3367)
  t571 = extract<63:56>(v3737)
  t572 = extract<55:48>(v3737)
  t573 = extract<47:40>(v3737)
  t574 = extract<39:32>(v3737)
  t575 = extract<31:24>(v3737)
  t576 = extract<23:16>(v3737)
  t577 = extract<15:8>(v3737)
  t578 = extract<63:56>(v3763)
  t579 = extract<55:48>(v3763)
  t580 = extract<47:40>(v3763)
  t581 = extract<39:32>(v3763)
  t582 = extract<31:24>(v3763)
  t583 = extract<23:16>(v3763)
  t584 = extract<15:8>(v3763)
  t585 = (v3809 - v3816)
  t586 = (0x1 & ((v3654 == 1) ? 0x1 : 0x0))
  t587 = zext<?>(v3830)
  t588 = (extract<31:0>(v3828) & v3831)
  t589 = extract<63:56>(v3835)
  t590 = extract<55:48>(v3835)
  t591 = extract<47:40>(v3835)
  t592 = extract<39:32>(v3835)
  t593 = extract<31:24>(v3834)
  t594 = extract<23:16>(v3834)
  t595 = extract<15:8>(v3834)
  t596 = extract<63:56>(v3906)
  t597 = extract<55:48>(v3906)
  t598 = extract<47:40>(v3906)
  t599 = extract<39:32>(v3906)
  t600 = extract<31:24>(v3906)
  t601 = extract<23:16>(v3906)
  t602 = extract<15:8>(v3906)
  t603 = extract<63:56>(v4086)
  t604 = extract<55:48>(v4086)
  t605 = extract<47:40>(v4086)
  t606 = extract<39:32>(v4086)
  t607 = extract<31:24>(v4086)
  t608 = extract<23:16>(v4086)
  t609 = extract<15:8>(v4086)
  t610 = (v4269 - v4276)
  t611 = (0x1 & ((v4194 == 1) ? 0x1 : 0x0))
  t612 = zext<?>(v4297)
  t613 = (extract<31:0>(v4295) & v4298)
  t614 = extract<63:56>(v4342)
  t615 = extract<55:48>(v4342)
  t616 = extract<47:40>(v4342)
  t617 = extract<39:32>(v4342)
  t618 = extract<31:24>(v4341)
  t619 = extract<23:16>(v4341)
  t620 = extract<15:8>(v4341)
  t621 = extract<63:56>(v4187)
  t622 = extract<55:48>(v4187)
  t623 = extract<47:40>(v4187)
  t624 = extract<39:32>(v4187)
  t625 = extract<31:24>(v4187)
  t626 = extract<23:16>(v4187)
  t627 = extract<15:8>(v4187)
  t628 = extract<31:0>(v4608)
  t629 = extract<63:56>(v4710)
  t630 = extract<55:48>(v4710)
  t631 = extract<47:40>(v4710)
  t632 = extract<39:32>(v4710)
  t633 = extract<31:24>(v4710)
  t634 = extract<23:16>(v4710)
  t635 = extract<15:8>(v4710)
  t636 = extract<63:56>(v4906)
  t637 = extract<55:48>(v4906)
  t638 = extract<47:40>(v4906)
  t639 = extract<39:32>(v4906)
  t640 = extract<31:24>(v4906)
  t641 = extract<23:16>(v4906)
  t642 = extract<15:8>(v4906)
  t643 = extract<63:56>(v4914)
  t644 = extract<55:48>(v4914)
  t645 = extract<47:40>(v4914)
  t646 = extract<39:32>(v4914)
  t647 = extract<31:24>(v4914)
  t648 = extract<23:16>(v4914)
  t649 = extract<15:8>(v4914)
  t650 = extract<63:56>(v5102)
  t651 = extract<55:48>(v5102)
  t652 = extract<47:40>(v5102)
  t653 = extract<39:32>(v5102)
  t654 = extract<31:24>(v5102)
  t655 = extract<23:16>(v5102)
  t656 = extract<15:8>(v5102)
  t657 = extract<63:56>(v5152)
  t658 = extract<55:48>(v5152)
  t659 = extract<47:40>(v5152)
  t660 = extract<39:32>(v5152)
  t661 = extract<31:24>(v5152)
  t662 = extract<23:16>(v5152)
  t663 = extract<15:8>(v5152)
  t664 = extract<63:56>(v5191)
  t665 = extract<55:48>(v5191)
  t666 = extract<47:40>(v5191)
  t667 = extract<39:32>(v5191)
  t668 = extract<31:24>(v5191)
  t669 = extract<23:16>(v5191)
  t670 = extract<15:8>(v5191)
  t671 = extract<63:56>(v5240)
  t672 = extract<55:48>(v5240)
  t673 = extract<47:40>(v5240)
  t674 = extract<39:32>(v5240)
  t675 = extract<31:24>(v5240)
  t676 = extract<23:16>(v5240)
  t677 = extract<15:8>(v5240)
  t678 = extract<63:56>(v5273)
  t679 = extract<55:48>(v5273)
  t680 = extract<47:40>(v5273)
  t681 = extract<39:32>(v5273)
  t682 = extract<31:24>(v5273)
  t683 = extract<23:16>(v5273)
  t684 = extract<15:8>(v5273)
  t685 = extract<63:56>(v5385)
  t686 = extract<55:48>(v5385)
  t687 = extract<47:40>(v5385)
  t688 = extract<39:32>(v5385)
  t689 = extract<31:24>(v5385)
  t690 = extract<23:16>(v5385)
  t691 = extract<15:8>(v5385)
  t692 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5282, v5283, v5284, v5285, v5286, v5287, v5288, v5289)
  t693 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t694 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t695 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t696 = concat(v5249, v5250, v5251, v5252, v5253, v5254, v5255, v5256, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t697 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t698 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t699 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5196, v5197, v5198, v5199, v5200, v5201, v5202, v5203)
  t700 = concat(v5161, v5162, v5163, v5164, v5165, v5166, v5167, v5168, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t701 = concat(v5124, v5125, v5126, v5127, v5128, v5129, v5130, v5131, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t702 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5113, v5114, v5115, v5116, v5117, v5118, v5119, v5120)
  t703 = extract<63:56>(v6373)
  t704 = extract<55:48>(v6373)
  t705 = extract<47:40>(v6373)
  t706 = extract<39:32>(v6373)
  t707 = extract<31:24>(v6373)
  t708 = extract<23:16>(v6373)
  t709 = extract<15:8>(v6373)
  t710 = extract<63:56>(v6394)
  t711 = extract<55:48>(v6394)
  t712 = extract<47:40>(v6394)
  t713 = extract<39:32>(v6394)
  t714 = extract<31:24>(v6394)
  t715 = extract<23:16>(v6394)
  t716 = extract<15:8>(v6394)
  t717 = extract<63:56>(v5528)
  t718 = extract<55:48>(v5528)
  t719 = extract<47:40>(v5528)
  t720 = extract<39:32>(v5528)
  t721 = extract<31:24>(v5528)
  t722 = extract<23:16>(v5528)
  t723 = extract<15:8>(v5528)
  t724 = (v6459 - v6470)
  t725 = (v6459 - v6486)
  t726 = extract<31:0>(v6503)
  t727 = (v6459 - v6512)
  t728 = extract<31:0>(v6524)
  t729 = (((v6516 == 1) ? 0x1 : 0x0) | (((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0))
  t730 = zext<?>(v6547)
  t731 = extract<63:56>(v6659)
  t732 = extract<55:48>(v6659)
  t733 = extract<47:40>(v6659)
  t734 = extract<39:32>(v6659)
  t735 = extract<31:24>(v6659)
  t736 = extract<23:16>(v6659)
  t737 = extract<15:8>(v6659)
  t738 = extract<63:56>(v6680)
  t739 = extract<55:48>(v6680)
  t740 = extract<47:40>(v6680)
  t741 = extract<39:32>(v6680)
  t742 = extract<31:24>(v6680)
  t743 = extract<23:16>(v6680)
  t744 = extract<15:8>(v6680)
  t745 = (v7009 - v7016)
  t746 = (extract<31:0>(v7035) & extract<31:0>(v6956))
  t747 = extract<63:56>(v6459)
  t748 = extract<55:48>(v6459)
  t749 = extract<47:40>(v6459)
  t750 = extract<39:32>(v6459)
  t751 = extract<31:24>(v6459)
  t752 = extract<23:16>(v6459)
  t753 = extract<15:8>(v6459)
  t754 = (v6459 - v7049)
  t755 = (extract<31:0>(v7058) & 0xff)
  t756 = extract<63:56>(v7267)
  t757 = extract<55:48>(v7267)
  t758 = extract<47:40>(v7267)
  t759 = extract<39:32>(v7267)
  t760 = extract<31:24>(v7266)
  t761 = extract<23:16>(v7266)
  t762 = extract<15:8>(v7266)
  t763 = (v7266 & extract<31:0>(v7079))
  t764 = extract<63:56>(v7286)
  t765 = extract<55:48>(v7286)
  t766 = extract<47:40>(v7286)
  t767 = extract<39:32>(v7286)
  t768 = extract<31:24>(v7285)
  t769 = extract<23:16>(v7285)
  t770 = extract<15:8>(v7285)
  t771 = extract<63:56>(v7033)
  t772 = extract<55:48>(v7033)
  t773 = extract<47:40>(v7033)
  t774 = extract<39:32>(v7033)
  t775 = extract<31:24>(v7033)
  t776 = extract<23:16>(v7033)
  t777 = extract<15:8>(v7033)
  t778 = extract<63:56>(v7393)
  t779 = extract<55:48>(v7393)
  t780 = extract<47:40>(v7393)
  t781 = extract<39:32>(v7393)
  t782 = extract<31:24>(v7393)
  t783 = extract<23:16>(v7393)
  t784 = extract<15:8>(v7393)
  t785 = extract<63:56>(v7406)
  t786 = extract<55:48>(v7406)
  t787 = extract<47:40>(v7406)
  t788 = extract<39:32>(v7406)
  t789 = extract<31:24>(v7406)
  t790 = extract<23:16>(v7406)
  t791 = extract<15:8>(v7406)
  t792 = extract<63:56>(v7432)
  t793 = extract<55:48>(v7432)
  t794 = extract<47:40>(v7432)
  t795 = extract<39:32>(v7432)
  t796 = extract<31:24>(v7432)
  t797 = extract<23:16>(v7432)
  t798 = extract<15:8>(v7432)
  t799 = extract<63:56>(v6612)
  t800 = extract<55:48>(v6612)
  t801 = extract<47:40>(v6612)
  t802 = extract<39:32>(v6612)
  t803 = extract<31:24>(v6612)
  t804 = extract<23:16>(v6612)
  t805 = extract<15:8>(v6612)
  t806 = (v7478 - v7485)
  t807 = ((((~(v7073) & ~(v7077)) == 1) ? 0x1 : 0x0) & ((v7323 == 1) ? 0x1 : 0x0))
  t808 = zext<?>(v7499)
  t809 = (extract<31:0>(v7497) & v7500)
  t810 = extract<63:56>(v7504)
  t811 = extract<55:48>(v7504)
  t812 = extract<47:40>(v7504)
  t813 = extract<39:32>(v7504)
  t814 = extract<31:24>(v7503)
  t815 = extract<23:16>(v7503)
  t816 = extract<15:8>(v7503)
  t817 = extract<63:56>(v7575)
  t818 = extract<55:48>(v7575)
  t819 = extract<47:40>(v7575)
  t820 = extract<39:32>(v7575)
  t821 = extract<31:24>(v7575)
  t822 = extract<23:16>(v7575)
  t823 = extract<15:8>(v7575)
  t824 = (v7266 & v7822)
  t825 = extract<63:56>(v7826)
  t826 = extract<55:48>(v7826)
  t827 = extract<47:40>(v7826)
  t828 = extract<39:32>(v7826)
  t829 = extract<31:24>(v7825)
  t830 = extract<23:16>(v7825)
  t831 = extract<15:8>(v7825)
  t832 = extract<63:56>(v7755)
  t833 = extract<55:48>(v7755)
  t834 = extract<47:40>(v7755)
  t835 = extract<39:32>(v7755)
  t836 = extract<31:24>(v7755)
  t837 = extract<23:16>(v7755)
  t838 = extract<15:8>(v7755)
  t839 = (v7940 - v7947)
  t840 = ((((~(v6497) & ~(v6501)) == 1) ? 0x1 : 0x0) & ((v7865 == 1) ? 0x1 : 0x0))
  t841 = zext<?>(v7968)
  t842 = (extract<31:0>(v7966) & v7969)
  t843 = extract<63:56>(v8013)
  t844 = extract<55:48>(v8013)
  t845 = extract<47:40>(v8013)
  t846 = extract<39:32>(v8013)
  t847 = extract<31:24>(v8012)
  t848 = extract<23:16>(v8012)
  t849 = extract<15:8>(v8012)
  t850 = extract<63:56>(v7858)
  t851 = extract<55:48>(v7858)
  t852 = extract<47:40>(v7858)
  t853 = extract<39:32>(v7858)
  t854 = extract<31:24>(v7858)
  t855 = extract<23:16>(v7858)
  t856 = extract<15:8>(v7858)
  t857 = extract<31:0>(v8279)
  t858 = ((((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0) & v7068)
  t859 = zext<?>(v8311)
  t860 = extract<63:56>(v8313)
  t861 = extract<55:48>(v8313)
  t862 = extract<47:40>(v8313)
  t863 = extract<39:32>(v8313)
  t864 = extract<31:24>(v8312)
  t865 = extract<23:16>(v8312)
  t866 = extract<15:8>(v8312)
  t867 = extract<63:56>(v8383)
  t868 = extract<55:48>(v8383)
  t869 = extract<47:40>(v8383)
  t870 = extract<39:32>(v8383)
  t871 = extract<31:24>(v8383)
  t872 = extract<23:16>(v8383)
  t873 = extract<15:8>(v8383)
  t874 = (v8414 - v8421)
  t875 = (((v8335 == 1) ? 0x1 : 0x0) & (((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0))
  t876 = zext<?>(v8440)
  t877 = (extract<31:0>(v8438) & v8441)
  t878 = extract<63:56>(v8582)
  t879 = extract<55:48>(v8582)
  t880 = extract<47:40>(v8582)
  t881 = extract<39:32>(v8582)
  t882 = extract<31:24>(v8582)
  t883 = extract<23:16>(v8582)
  t884 = extract<15:8>(v8582)
  t885 = ~(extract<7:0>(v8605))
  t886 = zext<?>(v8663)
  t887 = (v8664 & 0x1)
  t888 = extract<63:56>(v8590)
  t889 = extract<55:48>(v8590)
  t890 = extract<47:40>(v8590)
  t891 = extract<39:32>(v8590)
  t892 = extract<31:24>(v8590)
  t893 = extract<23:16>(v8590)
  t894 = extract<15:8>(v8590)
  t895 = extract<63:56>(v8781)
  t896 = extract<55:48>(v8781)
  t897 = extract<47:40>(v8781)
  t898 = extract<39:32>(v8781)
  t899 = extract<31:24>(v8781)
  t900 = extract<23:16>(v8781)
  t901 = extract<15:8>(v8781)
  t902 = extract<63:56>(v8831)
  t903 = extract<55:48>(v8831)
  t904 = extract<47:40>(v8831)
  t905 = extract<39:32>(v8831)
  t906 = extract<31:24>(v8831)
  t907 = extract<23:16>(v8831)
  t908 = extract<15:8>(v8831)
  t909 = extract<63:56>(v8870)
  t910 = extract<55:48>(v8870)
  t911 = extract<47:40>(v8870)
  t912 = extract<39:32>(v8870)
  t913 = extract<31:24>(v8870)
  t914 = extract<23:16>(v8870)
  t915 = extract<15:8>(v8870)
  t916 = extract<63:56>(v8919)
  t917 = extract<55:48>(v8919)
  t918 = extract<47:40>(v8919)
  t919 = extract<39:32>(v8919)
  t920 = extract<31:24>(v8919)
  t921 = extract<23:16>(v8919)
  t922 = extract<15:8>(v8919)
  t923 = extract<63:56>(v8952)
  t924 = extract<55:48>(v8952)
  t925 = extract<47:40>(v8952)
  t926 = extract<39:32>(v8952)
  t927 = extract<31:24>(v8952)
  t928 = extract<23:16>(v8952)
  t929 = extract<15:8>(v8952)
  t930 = extract<63:56>(v9005)
  t931 = extract<55:48>(v9005)
  t932 = extract<47:40>(v9005)
  t933 = extract<39:32>(v9005)
  t934 = extract<31:24>(v9005)
  t935 = extract<23:16>(v9005)
  t936 = extract<15:8>(v9005)
  t937 = extract<63:56>(v9064)
  t938 = extract<55:48>(v9064)
  t939 = extract<47:40>(v9064)
  t940 = extract<39:32>(v9064)
  t941 = extract<31:24>(v9064)
  t942 = extract<23:16>(v9064)
  t943 = extract<15:8>(v9064)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18128f8da: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d12fbe: mov rbp, rsp
    rbp = v2770;

    // 0x180d12fc8: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180d12fd0: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180d12fd8: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180d13043: mov r8, rdi
    r8 = v2887;

    // 0x180d13056: imul r9, rsi
    r9 = v2907;

    // 0x180d13097: imul r8, rsi
    r8 = v2973;

    // 0x180d130b2: mov rax, r11
    rax = v2794;

    // 0x180d130b5: mov r8, r11
    r8 = v2794;

    // 0x180d130b8: xor r8, rsi
    r8 = v3012;

    // 0x180d130bf: mov rcx, r8
    rcx = v3025;

    // 0x180d130c6: mov rdi, r8
    rdi = v3025;

    // 0x180d130cd: shr rdi, cl
    rdi = v3040;

    // 0x180d130da: xor r11, r10
    r11 = v3054;

    // 0x180d130e1: mov rcx, r11
    rcx = v3063;

    // 0x180d130e8: mov rbx, r11
    rbx = v3063;

    // 0x180d1311a: mov r10, rax
    r10 = v3014;

    // 0x180d1311d: xor r10, r8
    r10 = v3131;

    // 0x180d13124: mov rcx, r10
    rcx = v3142;

    // 0x180d1312b: mov r11, r10
    r11 = v3142;

    // 0x180d13156: mov r11, rax
    r11 = v3014;

    // 0x180d1315d: xor r11, r10
    r11 = v3198;

    // 0x180d13164: mov rcx, r11
    rcx = v3220;

    // 0x180d1316b: mov rbx, r11
    rbx = v3220;

    // 0x180d1319e: mov r10, rax
    r10 = v3014;

    // 0x180d131a1: xor r10, r8
    r10 = v3292;

    // 0x180d131a8: mov rcx, r10
    rcx = v3303;

    // 0x180d131af: mov r11, r10
    r11 = v3303;

    // 0x180d131d3: mov r13, qword ptr [r12 + 0xc8]
    r13 = v2051;

    // 0x180d131f2: mov rax, r15
    rax = v2796;

    // 0x180d1320a: mov r11, r13
    r11 = v3367;

    // 0x180d1320d: xor r11, r10
    r11 = t1;

    // 0x180d13210: imul r11, r10
    r11 = t2;

    // 0x180d13214: mov rcx, r11
    rcx = v3425;

    // 0x180d13217: shr rcx, 0x3c
    rcx = t3;

    // 0x180d1321b: mov rsi, r11
    rsi = v3425;

    // 0x180d1321e: shr rsi, 0x20
    rsi = t4;

    // 0x180d13222: shr rsi, cl
    rsi = t5;

    // 0x180d13225: xor rsi, r11
    rsi = t6;

    // 0x180d13228: imul rsi, r10
    rsi = t7;

    // 0x180d13236: mov rbx, r13
    rbx = v3367;

    // 0x180d13239: xor rbx, r10
    rbx = t8;

    // 0x180d1323c: imul rbx, r10
    rbx = t9;

    // 0x180d13240: mov rcx, rbx
    rcx = v3476;

    // 0x180d13243: shr rcx, 0x3c
    rcx = t10;

    // 0x180d13247: mov r11, rbx
    r11 = v3476;

    // 0x180d1324a: shr r11, 0x20
    r11 = t11;

    // 0x180d1324e: shr r11, cl
    r11 = t12;

    // 0x180d13251: xor r11, rbx
    r11 = t13;

    // 0x180d13254: imul r11, r10
    r11 = t14;

    // 0x180d13258: xor rsi, r11
    rsi = t15;

    // 0x180d13265: mov rbx, r13
    rbx = v3367;

    // 0x180d13268: xor rbx, r10
    rbx = t16;

    // 0x180d1326b: imul rbx, r10
    rbx = t17;

    // 0x180d1326f: mov rcx, rbx
    rcx = v3534;

    // 0x180d13272: shr rcx, 0x3c
    rcx = t18;

    // 0x180d13276: mov r15, rbx
    r15 = v3534;

    // 0x180d13279: shr r15, 0x20
    r15 = t19;

    // 0x180d1327d: shr r15, cl
    r15 = t20;

    // 0x180d1328a: xor rcx, rsi
    rcx = t21;

    // 0x180d1328d: xor r15, rbx
    r15 = t22;

    // 0x180d13290: imul r15, r10
    r15 = t23;

    // 0x180d13294: xor r15, r11
    r15 = t24;

    // 0x180d132a1: xor r10, r15
    r10 = t25;

    // 0x180d132c0: sub rsi, r8
    rsi = v3635;

    // 0x180d132c3: imul rsi, rax
    rsi = v3637;

    // 0x180d132c7: or r10, rcx
    r10 = t26;

    // 0x180d132ca: sete r10b
    r10 = t27;

    // 0x180d132d8: mov rax, r12
    rax = v2673;

    // 0x180d132db: mov rbx, r13
    rbx = v3367;

    // 0x180d132e2: mov r12, r13
    r12 = v3367;

    // 0x180d132e5: xor r12, r15
    r12 = t28;

    // 0x180d132e8: imul r12, r15
    r12 = t29;

    // 0x180d132ec: mov rcx, r12
    rcx = v3684;

    // 0x180d132ef: shr rcx, 0x3c
    rcx = t30;

    // 0x180d132f3: mov r13, r12
    r13 = v3684;

    // 0x180d132f6: shr r13, 0x20
    r13 = t31;

    // 0x180d132fa: shr r13, cl
    r13 = t32;

    // 0x180d13301: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x180d13308: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180d13310: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x180d13318: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180d13320: mov rdx, qword ptr [rax + 0x80]
    rdx = v2049;

    // 0x180d13335: xor r13, r12
    r13 = t33;

    // 0x180d13338: imul r13, r15
    r13 = t34;

    // 0x180d1333c: and dil, r10b
    rdi = t35;

    // 0x180d1333f: xor r13, r11
    r13 = t36;

    // 0x180d13354: sete cl
    rcx = t37;

    // 0x180d13357: movzx eax, dil
    rax = t38;

    // 0x180d1335b: and ecx, eax
    rcx = t39;

    // 0x180d1335d: mov r10, rcx
    r10 = v3835;

    // 0x180d1336e: mov rdi, rbx
    rdi = v3662;

    // 0x180d13371: xor rdi, rax
    rdi = t40;

    // 0x180d13374: imul rdi, rax
    rdi = t41;

    // 0x180d13378: mov rcx, rdi
    rcx = v3866;

    // 0x180d1337b: shr rcx, 0x3c
    rcx = t42;

    // 0x180d1337f: mov r9, rdi
    r9 = v3866;

    // 0x180d13382: shr r9, 0x20
    r9 = t43;

    // 0x180d13386: shr r9, cl
    r9 = t44;

    // 0x180d13389: xor r9, rdi
    r9 = t45;

    // 0x180d1338c: imul r9, rax
    r9 = t46;

    // 0x180d13390: xor r9, r11
    r9 = t47;

    // 0x180d13397: add rsi, r8
    rsi = v3645;

    // 0x180d1339a: mov rax, r9
    rax = v3906;

    // 0x180d1339d: sub rax, rsi
    rax = t48;

    // 0x180d133aa: add r9, rax
    r9 = t49;

    // 0x180d133ad: imul r9, r10
    r9 = t50;

    // 0x180d133bb: mov r8, rdx
    r8 = v3776;

    // 0x180d133be: xor r8, rax
    r8 = t51;

    // 0x180d133c1: imul r8, rax
    r8 = t52;

    // 0x180d133c5: mov rcx, r8
    rcx = v3967;

    // 0x180d133c8: shr rcx, 0x3c
    rcx = t53;

    // 0x180d133cc: mov rdi, r8
    rdi = v3967;

    // 0x180d133cf: shr rdi, 0x20
    rdi = t54;

    // 0x180d133d3: shr rdi, cl
    rdi = t55;

    // 0x180d133d6: add r9, rsi
    r9 = t56;

    // 0x180d133d9: xor rdi, r8
    rdi = t57;

    // 0x180d133dc: imul rdi, rax
    rdi = t58;

    // 0x180d133ea: mov r8, rdx
    r8 = v3776;

    // 0x180d133ed: xor r8, rsi
    r8 = t59;

    // 0x180d133f0: imul r8, rsi
    r8 = t60;

    // 0x180d133f4: mov rcx, r8
    rcx = v4026;

    // 0x180d133f7: shr rcx, 0x3c
    rcx = t61;

    // 0x180d133fb: mov rax, r8
    rax = v4026;

    // 0x180d133fe: shr rax, 0x20
    rax = t62;

    // 0x180d13402: shr rax, cl
    rax = t63;

    // 0x180d13405: xor rax, r8
    rax = t64;

    // 0x180d13408: imul rax, rsi
    rax = t65;

    // 0x180d1340c: xor rdi, rax
    rdi = t66;

    // 0x180d13419: xor rsi, rdi
    rsi = t67;

    // 0x180d13426: mov r8, rdx
    r8 = v3776;

    // 0x180d13429: mov r11, rdx
    r11 = v3776;

    // 0x180d1342c: xor r8, rdi
    r8 = t68;

    // 0x180d1342f: imul r8, rdi
    r8 = t69;

    // 0x180d13433: mov rcx, r8
    rcx = v4095;

    // 0x180d13436: shr rcx, 0x3c
    rcx = t70;

    // 0x180d1343a: mov r10, r8
    r10 = v4095;

    // 0x180d1343d: shr r10, 0x20
    r10 = t71;

    // 0x180d13441: shr r10, cl
    r10 = t72;

    // 0x180d13444: xor r10, r8
    r10 = t73;

    // 0x180d13447: imul r10, rdi
    r10 = t74;

    // 0x180d1344b: xor r10, rax
    r10 = t75;

    // 0x180d13458: xor rcx, r10
    rcx = t76;

    // 0x180d1345b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3599;

    // 0x180d13472: sub r8, r9
    r8 = t77;

    // 0x180d13475: imul r8, rdi
    r8 = v4175;

    // 0x180d13479: mov r10, r8
    r10 = v4183;

    // 0x180d1347c: or rcx, rsi
    rcx = t78;

    // 0x180d1347f: sete sil
    rsi = t79;

    // 0x180d1348d: mov r8, r11
    r8 = v4086;

    // 0x180d13490: mov rbx, r11
    rbx = v4086;

    // 0x180d13497: xor r8, rdi
    r8 = t80;

    // 0x180d1349a: imul r8, rdi
    r8 = t81;

    // 0x180d1349e: mov rcx, r8
    rcx = v4222;

    // 0x180d134a1: shr rcx, 0x3c
    rcx = t82;

    // 0x180d134a5: mov r11, r8
    r11 = v4222;

    // 0x180d134a8: shr r11, 0x20
    r11 = t83;

    // 0x180d134ac: shr r11, cl
    r11 = t84;

    // 0x180d134af: xor r11, r8
    r11 = t85;

    // 0x180d134b2: imul r11, rdi
    r11 = t86;

    // 0x180d134b6: and dl, sil
    rdx = t87;

    // 0x180d134b9: xor r11, rax
    r11 = t88;

    // 0x180d134cb: sete sil
    rsi = t89;

    // 0x180d134cf: mov r8, rsi
    r8 = v4293;

    // 0x180d134d2: movzx edx, dl
    rdx = t90;

    // 0x180d134df: mov rdi, rbx
    rdi = v4202;

    // 0x180d134e2: xor rdi, rsi
    rdi = t91;

    // 0x180d134e5: imul rdi, rsi
    rdi = t92;

    // 0x180d134e9: mov rcx, rdi
    rcx = v4312;

    // 0x180d134ec: shr rcx, 0x3c
    rcx = t93;

    // 0x180d134f0: mov r11, rdi
    r11 = v4312;

    // 0x180d134f3: shr r11, 0x20
    r11 = t94;

    // 0x180d134f7: shr r11, cl
    r11 = t95;

    // 0x180d134fa: and r8d, edx
    r8 = t96;

    // 0x180d134fd: mov r14, r8
    r14 = v4342;

    // 0x180d13504: xor r11, rdi
    r11 = t97;

    // 0x180d13507: imul r11, rsi
    r11 = t98;

    // 0x180d1350b: xor r11, rax
    r11 = t99;

    // 0x180d1350e: sub r11, r9
    r11 = t100;

    // 0x180d13511: sub r11, r10
    r11 = t101;

    // 0x180d13522: add r8, r11
    r8 = t102;

    // 0x180d1352f: mov r15, qword ptr [rbp - 0x28]
    r15 = v3014;

    // 0x180d13533: mov rsi, r15
    rsi = v4419;

    // 0x180d13536: xor rsi, rax
    rsi = v4417;

    // 0x180d1353d: mov rcx, rsi
    rcx = v4430;

    // 0x180d13544: mov rdx, rsi
    rdx = v4430;

    // 0x180d13558: mov r11, r15
    r11 = v4419;

    // 0x180d1355b: xor r11, rdi
    r11 = v4459;

    // 0x180d13562: mov rcx, r11
    rcx = v4470;

    // 0x180d13569: mov r13, r11
    r13 = v4470;

    // 0x180d1359b: mov rdi, r15
    rdi = v4419;

    // 0x180d1359e: xor rdi, rsi
    rdi = v4537;

    // 0x180d135a5: mov rcx, rdi
    rcx = v4548;

    // 0x180d135ac: mov r11, rdi
    r11 = v4548;

    // 0x180d135cd: imul r8, r14
    r8 = t103;

    // 0x180d135d1: mov r14b, byte ptr [rbp - 0x10]
    r14 = t104;

    // 0x180d135d5: mov r11d, r14d
    r11 = t105;

    // 0x180d135d8: and r11b, byte ptr [rbp - 0x30]
    r11 = t106;

    // 0x180d135dc: lea rsi, [r10 + r8]
    rsi = t107;

    // 0x180d135e0: add rsi, r9
    rsi = t108;

    // 0x180d135ed: sub rdi, rsi
    rdi = t109;

    // 0x180d135f8: imul rdi, r10
    rdi = v4632;

    // 0x180d135ff: sete bl
    rbx = t110;

    // 0x180d1360c: mov rax, r15
    rax = v4419;

    // 0x180d1360f: xor rax, r11
    rax = v4666;

    // 0x180d13616: mov rcx, rax
    rcx = v4677;

    // 0x180d1361d: mov r13, rax
    r13 = v4677;

    // 0x180d13631: mov r12, qword ptr [rbp - 0x88]
    r12 = v2993;

    // 0x180d13638: mov r10, qword ptr [rbp - 0x20]
    r10 = v3737;

    // 0x180d13647: and bl, r14b
    rbx = t110;

    // 0x180d13671: xor r15, r11
    r15 = v4776;

    // 0x180d13678: mov rcx, r15
    rcx = v4785;

    // 0x180d1367f: mov rax, r15
    rax = v4785;

    // 0x180d13693: mov rcx, rax
    rcx = v4825;

    // 0x180d13696: sub rcx, r9
    rcx = t111;

    // 0x180d13699: sub rcx, qword ptr [rbp - 0x40]
    rcx = t112;

    // 0x180d1369d: sub rcx, r8
    rcx = t113;

    // 0x180d136a0: sub rcx, rdi
    rcx = t114;

    // 0x180d136ad: add rdx, rcx
    rdx = t115;

    // 0x180d136b0: add rsi, qword ptr [rbp - 0x38]
    rsi = t116;

    // 0x180d136b4: add rsi, rdi
    rsi = t117;

    // 0x180d136c1: add rcx, rsi
    rcx = t118;

    // 0x180d136c8: add rcx, rdx
    rcx = v4894;

    // 0x180d136cb: mov r12, rcx
    r12 = v4906;

    // 0x180d136dc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2796;

    // 0x180d136e3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3737;

    // 0x180d136e7: sub rdi, rdx
    rdi = t119;

    // 0x180d136f4: add rsi, rdi
    rsi = t120;

    // 0x180d13728: or r10, qword ptr [rbp - 0x98]
    r10 = v2861;

    // 0x180d13739: add r13, qword ptr [rbp - 0x58]
    r13 = t121;

    // 0x180d1373d: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3835;

    // 0x180d13741: imul r13, rbx
    r13 = t122;

    // 0x180d1374c: sub r15, r13
    r15 = t123;

    // 0x180d1374f: mov r11, qword ptr [rbp - 0x48]
    r11 = v4640;

    // 0x180d13753: imul r15, r11
    r15 = v5021;

    // 0x180d13757: sub rax, r13
    rax = t124;

    // 0x180d1375a: sub rax, r15
    rax = t125;

    // 0x180d13767: add rcx, rax
    rcx = t126;

    // 0x180d1376e: or r14, r11
    r14 = v5029;

    // 0x180d1377e: mov r11, qword ptr [rbp - 8]
    r11 = v4342;

    // 0x180d13782: or r10, r11
    r10 = v5082;

    // 0x180d13785: or r10, r14
    r10 = t127;

    // 0x180d13788: imul rsi, r10
    rsi = t128;

    // 0x180d1378c: add rax, rsi
    rax = t129;

    // 0x180d1378f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3660;

    // 0x180d1379a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3763;

    // 0x180d1379e: mov rax, rdx
    rax = v5134;

    // 0x180d137a1: mov r12, qword ptr [rbp - 0x50]
    r12 = v4086;

    // 0x180d137a5: sub rax, r12
    rax = t130;

    // 0x180d137a8: imul rax, r10
    rax = t131;

    // 0x180d137ac: add rax, r12
    rax = t132;

    // 0x180d137b3: sub r12, rdx
    r12 = t133;

    // 0x180d137b6: imul r12, r10
    r12 = t134;

    // 0x180d137ba: add r12, rdx
    r12 = t135;

    // 0x180d137bd: mov rax, r12
    rax = v5183;

    // 0x180d137c0: mov r12, rdx
    r12 = v5134;

    // 0x180d137ca: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3367;

    // 0x180d137ce: sub rdx, rdi
    rdx = t136;

    // 0x180d137db: add rax, rdx
    rax = t137;

    // 0x180d137eb: imul rax, r10
    rax = t138;

    // 0x180d137ef: add rdx, rax
    rdx = t139;

    // 0x180d137f9: mov rax, qword ptr [rbp - 0x28]
    rax = v3014;

    // 0x180d137fd: sub rax, r12
    rax = t140;

    // 0x180d13800: imul rax, r10
    rax = t141;

    // 0x180d13804: add rax, r12
    rax = t142;

    // 0x180d1380e: mov rdi, rsi
    rdi = v5110;

    // 0x180d1382e: imul rax, r14
    rax = v5304;

    // 0x180d1383c: mov r8, qword ptr [rbp - 0x80]
    r8 = v3750;

    // 0x180d13840: mov rax, qword ptr [rbp - 0x38]
    rax = v3724;

    // 0x180d13847: add rax, r13
    rax = t143;

    // 0x180d1384a: add rax, r15
    rax = t144;

    // 0x180d1384d: mov rdx, rax
    rdx = v5365;

    // 0x180d1385a: add rax, rdx
    rax = t145;

    // 0x180d1385d: add rax, rcx
    rax = v5377;

    // 0x180d13867: or rbx, qword ptr [rbp - 0x90]
    rbx = t146;

    // 0x180d1386e: or r11, qword ptr [rbp - 0x18]
    r11 = t147;

    // 0x180d1387c: imul rax, rbx
    rax = t148;

    // 0x180d13891: imul rdx, rbx
    rdx = t149;

    // 0x180d1389f: add rcx, rdx
    rcx = t150;

    // 0x180d138a2: imul rcx, r11
    rcx = t151;

    // 0x180d138a6: sub rdx, rcx
    rdx = t152;

    // 0x180d138a9: mov rsi, rdx
    rsi = v5452;

    // 0x180d138b6: add rdx, rsi
    rdx = t153;

    // 0x180d138b9: imul rdx, r14
    rdx = v5464;

    // 0x180d138bd: add rax, r8
    rax = t154;

    // 0x180d138c0: add rax, rcx
    rax = t155;

    // 0x180d138c3: add rax, rdx
    rax = t156;

    // 0x180d138d0: add rcx, rax
    rcx = t157;

    // 0x180d138d3: add rcx, qword ptr [rbp - 0x10]
    rcx = t158;

    // 0x180d138d7: mov r12, rdi
    r12 = v5292;

    // 0x180d138e1: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5326;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5385;

    // 0x18039059f: mov rsp, r12
    rsp = v5518;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;
    zmm0 = t164;
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;

    // 0x1803905d6: mov r12, rsp
    r12 = v6341;

    // 0x18088d7d4: mov rax, qword ptr [r12]
    rax = v4914;

    // 0x18088d7e2: add rcx, rax
    rcx = t170;

    // 0x18088d7f3: add rdx, rax
    rdx = t171;

    // 0x18088d7fe: add rcx, qword ptr [r12 + 0x50]
    rcx = t172;

    // 0x18088d80d: add rax, rcx
    rax = t173;

    // 0x180d12fbe: mov rbp, rsp
    rbp = v6433;

    // 0x180d12fd0: mov r11, qword ptr [r12 + 0x170]
    r11 = v5273;

    // 0x180d12fd8: mov r15, qword ptr [r12 + 0x198]
    r15 = v6394;

    // 0x180d12fea: xor r14, r15
    r14 = t174;

    // 0x180d12ffa: seta al
    rax = t175;

    // 0x180d1300f: seta dl
    rdx = t176;

    // 0x180d13027: setb sil
    rsi = t177;

    // 0x180d13032: mov ebx, esi
    rbx = t178;

    // 0x180d13034: or bl, al
    rbx = t179;

    // 0x180d13036: movzx esi, bl
    rsi = t180;

    // 0x180d13043: mov r8, rdi
    r8 = v6553;

    // 0x180d13046: sub r8, r14
    r8 = t181;

    // 0x180d13053: add r9, r8
    r9 = t182;

    // 0x180d13056: imul r9, rsi
    r9 = t183;

    // 0x180d1305a: add r14, rcx
    r14 = t184;

    // 0x180d1305d: add r14, r9
    r14 = t185;

    // 0x180d1306a: xor r8, r15
    r8 = t186;

    // 0x180d13077: add r9, r8
    r9 = t187;

    // 0x180d13084: xor rax, r15
    rax = t188;

    // 0x180d13087: sub rdi, rax
    rdi = t189;

    // 0x180d13094: add r8, rdi
    r8 = t190;

    // 0x180d13097: imul r8, rsi
    r8 = t191;

    // 0x180d1309b: add rax, rcx
    rax = t192;

    // 0x180d1309e: add rax, r8
    rax = t193;

    // 0x180d130b2: mov rax, r11
    rax = v6457;

    // 0x180d130b5: mov r8, r11
    r8 = v6457;

    // 0x180d130b8: xor r8, rsi
    r8 = t194;

    // 0x180d130bb: imul r8, rsi
    r8 = t195;

    // 0x180d130bf: mov rcx, r8
    rcx = v6691;

    // 0x180d130c2: shr rcx, 0x3c
    rcx = t196;

    // 0x180d130c6: mov rdi, r8
    rdi = v6691;

    // 0x180d130c9: shr rdi, 0x20
    rdi = t197;

    // 0x180d130cd: shr rdi, cl
    rdi = t198;

    // 0x180d130da: xor r11, r10
    r11 = t199;

    // 0x180d130dd: imul r11, r10
    r11 = t200;

    // 0x180d130e1: mov rcx, r11
    rcx = v6729;

    // 0x180d130e4: shr rcx, 0x3c
    rcx = t201;

    // 0x180d130e8: mov rbx, r11
    rbx = v6729;

    // 0x180d130eb: shr rbx, 0x20
    rbx = t202;

    // 0x180d130ef: shr rbx, cl
    rbx = t203;

    // 0x180d130f2: xor rdi, r8
    rdi = t204;

    // 0x180d130f5: imul rdi, rsi
    rdi = t205;

    // 0x180d130f9: xor rbx, r11
    rbx = t206;

    // 0x180d130fc: imul rbx, r10
    rbx = t207;

    // 0x180d13100: xor rbx, rdi
    rbx = t208;

    // 0x180d1310d: add rsi, rbx
    rsi = t209;

    // 0x180d1311a: mov r10, rax
    r10 = v6680;

    // 0x180d1311d: xor r10, r8
    r10 = t210;

    // 0x180d13120: imul r10, r8
    r10 = t211;

    // 0x180d13124: mov rcx, r10
    rcx = v6808;

    // 0x180d13127: shr rcx, 0x3c
    rcx = t212;

    // 0x180d1312b: mov r11, r10
    r11 = v6808;

    // 0x180d1312e: shr r11, 0x20
    r11 = t213;

    // 0x180d13132: shr r11, cl
    r11 = t214;

    // 0x180d13135: xor r11, r10
    r11 = t215;

    // 0x180d13138: imul r11, r8
    r11 = t216;

    // 0x180d1313c: xor r11, rdi
    r11 = t217;

    // 0x180d13149: xor r8, r11
    r8 = t218;

    // 0x180d13156: mov r11, rax
    r11 = v6680;

    // 0x180d1315d: xor r11, r10
    r11 = t219;

    // 0x180d13160: imul r11, r10
    r11 = t220;

    // 0x180d13164: mov rcx, r11
    rcx = v6886;

    // 0x180d13167: shr rcx, 0x3c
    rcx = t221;

    // 0x180d1316b: mov rbx, r11
    rbx = v6886;

    // 0x180d1316e: shr rbx, 0x20
    rbx = t222;

    // 0x180d13172: shr rbx, cl
    rbx = t223;

    // 0x180d13175: xor rbx, r11
    rbx = t224;

    // 0x180d13178: imul rbx, r10
    rbx = t225;

    // 0x180d1317c: xor rbx, rdi
    rbx = t226;

    // 0x180d13189: xor rcx, rbx
    rcx = t227;

    // 0x180d1318e: or rcx, r8
    rcx = t228;

    // 0x180d13191: sete bl
    rbx = t229;

    // 0x180d1319e: mov r10, rax
    r10 = v6680;

    // 0x180d131a1: xor r10, r8
    r10 = t230;

    // 0x180d131a4: imul r10, r8
    r10 = t231;

    // 0x180d131a8: mov rcx, r10
    rcx = v6969;

    // 0x180d131ab: shr rcx, 0x3c
    rcx = t232;

    // 0x180d131af: mov r11, r10
    r11 = v6969;

    // 0x180d131b2: shr r11, 0x20
    r11 = t233;

    // 0x180d131b6: shr r11, cl
    r11 = t234;

    // 0x180d131b9: xor r11, r10
    r11 = t235;

    // 0x180d131bc: imul r11, r8
    r11 = t236;

    // 0x180d131c0: xor r11, rdi
    r11 = t237;

    // 0x180d131d3: mov r13, qword ptr [r12 + 0xc8]
    r13 = v5240;

    // 0x180d131db: sete r8b
    r8 = t238;

    // 0x180d131df: and r8d, ebx
    r8 = t239;

    // 0x180d131e2: imul r8, rsi
    r8 = t240;

    // 0x180d131f2: mov rax, r15
    rax = v6459;

    // 0x180d131fc: seta dil
    rdi = t241;

    // 0x180d1320a: mov r11, r13
    r11 = v7033;

    // 0x180d1320d: xor r11, r10
    r11 = t242;

    // 0x180d13210: imul r11, r10
    r11 = t243;

    // 0x180d13214: mov rcx, r11
    rcx = v7092;

    // 0x180d13217: shr rcx, 0x3c
    rcx = t244;

    // 0x180d1321b: mov rsi, r11
    rsi = v7092;

    // 0x180d1321e: shr rsi, 0x20
    rsi = t245;

    // 0x180d13222: shr rsi, cl
    rsi = t246;

    // 0x180d13225: xor rsi, r11
    rsi = t247;

    // 0x180d13228: imul rsi, r10
    rsi = t248;

    // 0x180d13236: mov rbx, r13
    rbx = v7033;

    // 0x180d13239: xor rbx, r10
    rbx = t249;

    // 0x180d1323c: imul rbx, r10
    rbx = t250;

    // 0x180d13240: mov rcx, rbx
    rcx = v7143;

    // 0x180d13243: shr rcx, 0x3c
    rcx = t251;

    // 0x180d13247: mov r11, rbx
    r11 = v7143;

    // 0x180d1324a: shr r11, 0x20
    r11 = t252;

    // 0x180d1324e: shr r11, cl
    r11 = t253;

    // 0x180d13251: xor r11, rbx
    r11 = t254;

    // 0x180d13254: imul r11, r10
    r11 = t255;

    // 0x180d13258: xor rsi, r11
    rsi = t256;

    // 0x180d13265: mov rbx, r13
    rbx = v7033;

    // 0x180d13268: xor rbx, r10
    rbx = t257;

    // 0x180d1326b: imul rbx, r10
    rbx = t258;

    // 0x180d1326f: mov rcx, rbx
    rcx = v7201;

    // 0x180d13272: shr rcx, 0x3c
    rcx = t259;

    // 0x180d13276: mov r15, rbx
    r15 = v7201;

    // 0x180d13279: shr r15, 0x20
    r15 = t260;

    // 0x180d1327d: shr r15, cl
    r15 = t261;

    // 0x180d1328a: xor rcx, rsi
    rcx = t262;

    // 0x180d1328d: xor r15, rbx
    r15 = t263;

    // 0x180d13290: imul r15, r10
    r15 = t264;

    // 0x180d13294: xor r15, r11
    r15 = t265;

    // 0x180d132a1: xor r10, r15
    r10 = t266;

    // 0x180d132a4: and eax, 0xff
    rax = t267;

    // 0x180d132ad: and eax, edi
    rax = t268;

    // 0x180d132c0: sub rsi, r8
    rsi = t269;

    // 0x180d132c3: imul rsi, rax
    rsi = t270;

    // 0x180d132c7: or r10, rcx
    r10 = t271;

    // 0x180d132ca: sete r10b
    r10 = t272;

    // 0x180d132d8: mov rax, r12
    rax = v6350;

    // 0x180d132db: mov rbx, r13
    rbx = v7033;

    // 0x180d132e2: mov r12, r13
    r12 = v7033;

    // 0x180d132e5: xor r12, r15
    r12 = t273;

    // 0x180d132e8: imul r12, r15
    r12 = t274;

    // 0x180d132ec: mov rcx, r12
    rcx = v7353;

    // 0x180d132ef: shr rcx, 0x3c
    rcx = t275;

    // 0x180d132f3: mov r13, r12
    r13 = v7353;

    // 0x180d132f6: shr r13, 0x20
    r13 = t276;

    // 0x180d132fa: shr r13, cl
    r13 = t277;

    // 0x180d13301: mov rcx, qword ptr [rax]
    rcx = v6373;

    // 0x180d13308: mov rcx, qword ptr [rax + 0x38]
    rcx = v5102;

    // 0x180d13318: mov rcx, qword ptr [rax + 0x78]
    rcx = v5152;

    // 0x180d13320: mov rdx, qword ptr [rax + 0x80]
    rdx = v5191;

    // 0x180d13335: xor r13, r12
    r13 = t278;

    // 0x180d13338: imul r13, r15
    r13 = t279;

    // 0x180d1333c: and dil, r10b
    rdi = t280;

    // 0x180d1333f: xor r13, r11
    r13 = t281;

    // 0x180d13354: sete cl
    rcx = t282;

    // 0x180d13357: movzx eax, dil
    rax = t283;

    // 0x180d1335b: and ecx, eax
    rcx = t284;

    // 0x180d1335d: mov r10, rcx
    r10 = v7504;

    // 0x180d1336e: mov rdi, rbx
    rdi = v7331;

    // 0x180d13371: xor rdi, rax
    rdi = t285;

    // 0x180d13374: imul rdi, rax
    rdi = t286;

    // 0x180d13378: mov rcx, rdi
    rcx = v7535;

    // 0x180d1337b: shr rcx, 0x3c
    rcx = t287;

    // 0x180d1337f: mov r9, rdi
    r9 = v7535;

    // 0x180d13382: shr r9, 0x20
    r9 = t288;

    // 0x180d13386: shr r9, cl
    r9 = t289;

    // 0x180d13389: xor r9, rdi
    r9 = t290;

    // 0x180d1338c: imul r9, rax
    r9 = t291;

    // 0x180d13390: xor r9, r11
    r9 = t292;

    // 0x180d13397: add rsi, r8
    rsi = t293;

    // 0x180d1339a: mov rax, r9
    rax = v7575;

    // 0x180d1339d: sub rax, rsi
    rax = t294;

    // 0x180d133aa: add r9, rax
    r9 = t295;

    // 0x180d133ad: imul r9, r10
    r9 = t296;

    // 0x180d133bb: mov r8, rdx
    r8 = v7445;

    // 0x180d133be: xor r8, rax
    r8 = t297;

    // 0x180d133c1: imul r8, rax
    r8 = t298;

    // 0x180d133c5: mov rcx, r8
    rcx = v7636;

    // 0x180d133c8: shr rcx, 0x3c
    rcx = t299;

    // 0x180d133cc: mov rdi, r8
    rdi = v7636;

    // 0x180d133cf: shr rdi, 0x20
    rdi = t300;

    // 0x180d133d3: shr rdi, cl
    rdi = t301;

    // 0x180d133d6: add r9, rsi
    r9 = t302;

    // 0x180d133d9: xor rdi, r8
    rdi = t303;

    // 0x180d133dc: imul rdi, rax
    rdi = t304;

    // 0x180d133ea: mov r8, rdx
    r8 = v7445;

    // 0x180d133ed: xor r8, rsi
    r8 = t305;

    // 0x180d133f0: imul r8, rsi
    r8 = t306;

    // 0x180d133f4: mov rcx, r8
    rcx = v7695;

    // 0x180d133f7: shr rcx, 0x3c
    rcx = t307;

    // 0x180d133fb: mov rax, r8
    rax = v7695;

    // 0x180d133fe: shr rax, 0x20
    rax = t308;

    // 0x180d13402: shr rax, cl
    rax = t309;

    // 0x180d13405: xor rax, r8
    rax = t310;

    // 0x180d13408: imul rax, rsi
    rax = t311;

    // 0x180d1340c: xor rdi, rax
    rdi = t312;

    // 0x180d13419: xor rsi, rdi
    rsi = t313;

    // 0x180d13426: mov r8, rdx
    r8 = v7445;

    // 0x180d13429: mov r11, rdx
    r11 = v7445;

    // 0x180d1342c: xor r8, rdi
    r8 = t314;

    // 0x180d1342f: imul r8, rdi
    r8 = t315;

    // 0x180d13433: mov rcx, r8
    rcx = v7764;

    // 0x180d13436: shr rcx, 0x3c
    rcx = t316;

    // 0x180d1343a: mov r10, r8
    r10 = v7764;

    // 0x180d1343d: shr r10, 0x20
    r10 = t317;

    // 0x180d13441: shr r10, cl
    r10 = t318;

    // 0x180d13444: xor r10, r8
    r10 = t319;

    // 0x180d13447: imul r10, rdi
    r10 = t320;

    // 0x180d1344b: xor r10, rax
    r10 = t321;

    // 0x180d13458: xor rcx, r10
    rcx = t322;

    // 0x180d1345b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7267;

    // 0x180d1345f: mov edx, dword ptr [rbp - 8]
    rdx = t323;

    // 0x180d13462: and edi, edx
    rdi = t324;

    // 0x180d13472: sub r8, r9
    r8 = t325;

    // 0x180d13475: imul r8, rdi
    r8 = t326;

    // 0x180d13479: mov r10, r8
    r10 = v7854;

    // 0x180d1347c: or rcx, rsi
    rcx = t327;

    // 0x180d1347f: sete sil
    rsi = t328;

    // 0x180d1348d: mov r8, r11
    r8 = v7755;

    // 0x180d13490: mov rbx, r11
    rbx = v7755;

    // 0x180d13497: xor r8, rdi
    r8 = t329;

    // 0x180d1349a: imul r8, rdi
    r8 = t330;

    // 0x180d1349e: mov rcx, r8
    rcx = v7893;

    // 0x180d134a1: shr rcx, 0x3c
    rcx = t331;

    // 0x180d134a5: mov r11, r8
    r11 = v7893;

    // 0x180d134a8: shr r11, 0x20
    r11 = t332;

    // 0x180d134ac: shr r11, cl
    r11 = t333;

    // 0x180d134af: xor r11, r8
    r11 = t334;

    // 0x180d134b2: imul r11, rdi
    r11 = t335;

    // 0x180d134b6: and dl, sil
    rdx = t336;

    // 0x180d134b9: xor r11, rax
    r11 = t337;

    // 0x180d134cb: sete sil
    rsi = t338;

    // 0x180d134cf: mov r8, rsi
    r8 = v7964;

    // 0x180d134d2: movzx edx, dl
    rdx = t339;

    // 0x180d134df: mov rdi, rbx
    rdi = v7873;

    // 0x180d134e2: xor rdi, rsi
    rdi = t340;

    // 0x180d134e5: imul rdi, rsi
    rdi = t341;

    // 0x180d134e9: mov rcx, rdi
    rcx = v7983;

    // 0x180d134ec: shr rcx, 0x3c
    rcx = t342;

    // 0x180d134f0: mov r11, rdi
    r11 = v7983;

    // 0x180d134f3: shr r11, 0x20
    r11 = t343;

    // 0x180d134f7: shr r11, cl
    r11 = t344;

    // 0x180d134fa: and r8d, edx
    r8 = t345;

    // 0x180d134fd: mov r14, r8
    r14 = v8013;

    // 0x180d13504: xor r11, rdi
    r11 = t346;

    // 0x180d13507: imul r11, rsi
    r11 = t347;

    // 0x180d1350b: xor r11, rax
    r11 = t348;

    // 0x180d1350e: sub r11, r9
    r11 = t349;

    // 0x180d13511: sub r11, r10
    r11 = t350;

    // 0x180d13522: add r8, r11
    r8 = t351;

    // 0x180d1352f: mov r15, qword ptr [rbp - 0x28]
    r15 = v6680;

    // 0x180d13533: mov rsi, r15
    rsi = v8090;

    // 0x180d13536: xor rsi, rax
    rsi = t352;

    // 0x180d13539: imul rsi, rax
    rsi = t353;

    // 0x180d1353d: mov rcx, rsi
    rcx = v8101;

    // 0x180d13540: shr rcx, 0x3c
    rcx = t354;

    // 0x180d13544: mov rdx, rsi
    rdx = v8101;

    // 0x180d13547: shr rdx, 0x20
    rdx = t355;

    // 0x180d1354b: shr rdx, cl
    rdx = t356;

    // 0x180d13558: mov r11, r15
    r11 = v8090;

    // 0x180d1355b: xor r11, rdi
    r11 = t357;

    // 0x180d1355e: imul r11, rdi
    r11 = t358;

    // 0x180d13562: mov rcx, r11
    rcx = v8141;

    // 0x180d13565: shr rcx, 0x3c
    rcx = t359;

    // 0x180d13569: mov r13, r11
    r13 = v8141;

    // 0x180d1356c: shr r13, 0x20
    r13 = t360;

    // 0x180d13570: shr r13, cl
    r13 = t361;

    // 0x180d13573: xor rdx, rsi
    rdx = t362;

    // 0x180d13576: imul rdx, rax
    rdx = t363;

    // 0x180d1357a: xor r13, r11
    r13 = t364;

    // 0x180d1357d: imul r13, rdi
    r13 = t365;

    // 0x180d13581: xor r13, rdx
    r13 = t366;

    // 0x180d1358e: xor rax, r13
    rax = t367;

    // 0x180d1359b: mov rdi, r15
    rdi = v8090;

    // 0x180d1359e: xor rdi, rsi
    rdi = t368;

    // 0x180d135a1: imul rdi, rsi
    rdi = t369;

    // 0x180d135a5: mov rcx, rdi
    rcx = v8219;

    // 0x180d135a8: shr rcx, 0x3c
    rcx = t370;

    // 0x180d135ac: mov r11, rdi
    r11 = v8219;

    // 0x180d135af: shr r11, 0x20
    r11 = t371;

    // 0x180d135b3: shr r11, cl
    r11 = t372;

    // 0x180d135b6: xor r11, rdi
    r11 = t373;

    // 0x180d135b9: imul r11, rsi
    r11 = t374;

    // 0x180d135bd: xor r11, rdx
    r11 = t375;

    // 0x180d135ca: xor rcx, r11
    rcx = t376;

    // 0x180d135cd: imul r8, r14
    r8 = t377;

    // 0x180d135d1: mov r14b, byte ptr [rbp - 0x10]
    r14 = t378;

    // 0x180d135d5: mov r11d, r14d
    r11 = t379;

    // 0x180d135d8: and r11b, byte ptr [rbp - 0x30]
    r11 = t380;

    // 0x180d135dc: lea rsi, [r10 + r8]
    rsi = t381;

    // 0x180d135e0: add rsi, r9
    rsi = t382;

    // 0x180d135ed: sub rdi, rsi
    rdi = t383;

    // 0x180d135f0: movzx r10d, r11b
    r10 = t384;

    // 0x180d135f8: imul rdi, r10
    rdi = t385;

    // 0x180d135fc: or rcx, rax
    rcx = t386;

    // 0x180d135ff: sete bl
    rbx = t387;

    // 0x180d1360c: mov rax, r15
    rax = v8090;

    // 0x180d1360f: xor rax, r11
    rax = t388;

    // 0x180d13612: imul rax, r11
    rax = t389;

    // 0x180d13616: mov rcx, rax
    rcx = v8350;

    // 0x180d13619: shr rcx, 0x3c
    rcx = t390;

    // 0x180d1361d: mov r13, rax
    r13 = v8350;

    // 0x180d13620: shr r13, 0x20
    r13 = t391;

    // 0x180d13624: shr r13, cl
    r13 = t392;

    // 0x180d13631: mov r12, qword ptr [rbp - 0x88]
    r12 = v6659;

    // 0x180d13638: mov r10, qword ptr [rbp - 0x20]
    r10 = v7406;

    // 0x180d13640: xor r13, rax
    r13 = t393;

    // 0x180d13643: imul r13, r11
    r13 = t394;

    // 0x180d13647: and bl, r14b
    rbx = t395;

    // 0x180d1364a: xor r13, rdx
    r13 = t396;

    // 0x180d1365d: sete r14b
    r14 = t397;

    // 0x180d13661: movzx eax, bl
    rax = t398;

    // 0x180d13664: and r14d, eax
    r14 = t399;

    // 0x180d13671: xor r15, r11
    r15 = t400;

    // 0x180d13674: imul r15, r11
    r15 = t401;

    // 0x180d13678: mov rcx, r15
    rcx = v8461;

    // 0x180d1367b: shr rcx, 0x3c
    rcx = t402;

    // 0x180d1367f: mov rax, r15
    rax = v8461;

    // 0x180d13682: shr rax, 0x20
    rax = t403;

    // 0x180d13686: shr rax, cl
    rax = t404;

    // 0x180d13689: xor rax, r15
    rax = t405;

    // 0x180d1368c: imul rax, r11
    rax = t406;

    // 0x180d13690: xor rax, rdx
    rax = t407;

    // 0x180d13693: mov rcx, rax
    rcx = v8501;

    // 0x180d13696: sub rcx, r9
    rcx = t408;

    // 0x180d13699: sub rcx, qword ptr [rbp - 0x40]
    rcx = t409;

    // 0x180d1369d: sub rcx, r8
    rcx = t410;

    // 0x180d136a0: sub rcx, rdi
    rcx = t411;

    // 0x180d136ad: add rdx, rcx
    rdx = t412;

    // 0x180d136b0: add rsi, qword ptr [rbp - 0x38]
    rsi = t413;

    // 0x180d136b4: add rsi, rdi
    rsi = t414;

    // 0x180d136c1: add rcx, rsi
    rcx = t415;

    // 0x180d136c4: imul rdx, r14
    rdx = t416;

    // 0x180d136c8: add rcx, rdx
    rcx = t417;

    // 0x180d136cb: mov r12, rcx
    r12 = v8582;

    // 0x180d136dc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6459;

    // 0x180d136e0: xor rdx, rcx
    rdx = t418;

    // 0x180d136e3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7406;

    // 0x180d136e7: sub rdi, rdx
    rdi = t419;

    // 0x180d136f4: add rsi, rdi
    rsi = t420;

    // 0x180d13701: xor rdi, rcx
    rdi = t421;

    // 0x180d1370e: xor r8, rcx
    r8 = t422;

    // 0x180d1371b: xor r9, rcx
    r9 = t423;

    // 0x180d1371e: not cl
    rcx = t424;

    // 0x180d13720: movzx r10d, cl
    r10 = t425;

    // 0x180d13724: and r10d, 1
    r10 = t426;

    // 0x180d13728: or r10, qword ptr [rbp - 0x98]
    r10 = t427;

    // 0x180d13739: add r13, qword ptr [rbp - 0x58]
    r13 = t428;

    // 0x180d1373d: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7504;

    // 0x180d13741: imul r13, rbx
    r13 = t429;

    // 0x180d1374c: sub r15, r13
    r15 = t430;

    // 0x180d1374f: mov r11, qword ptr [rbp - 0x48]
    r11 = v8313;

    // 0x180d13753: imul r15, r11
    r15 = t431;

    // 0x180d13757: sub rax, r13
    rax = t432;

    // 0x180d1375a: sub rax, r15
    rax = t433;

    // 0x180d13767: add rcx, rax
    rcx = t434;

    // 0x180d1376a: imul rcx, r14
    rcx = t435;

    // 0x180d1376e: or r14, r11
    r14 = t436;

    // 0x180d1377b: add rax, rdx
    rax = t437;

    // 0x180d1377e: mov r11, qword ptr [rbp - 8]
    r11 = v8013;

    // 0x180d13782: or r10, r11
    r10 = t438;

    // 0x180d13785: or r10, r14
    r10 = t439;

    // 0x180d13788: imul rsi, r10
    rsi = t440;

    // 0x180d1378c: add rax, rsi
    rax = t441;

    // 0x180d1378f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7329;

    // 0x180d1379a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7432;

    // 0x180d1379e: mov rax, rdx
    rax = v8813;

    // 0x180d137a1: mov r12, qword ptr [rbp - 0x50]
    r12 = v7755;

    // 0x180d137a5: sub rax, r12
    rax = t442;

    // 0x180d137a8: imul rax, r10
    rax = t443;

    // 0x180d137ac: add rax, r12
    rax = t444;

    // 0x180d137b3: sub r12, rdx
    r12 = t445;

    // 0x180d137b6: imul r12, r10
    r12 = t446;

    // 0x180d137ba: add r12, rdx
    r12 = t447;

    // 0x180d137bd: mov rax, r12
    rax = v8862;

    // 0x180d137c0: mov r12, rdx
    r12 = v8813;

    // 0x180d137ca: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7033;

    // 0x180d137ce: sub rdx, rdi
    rdx = t448;

    // 0x180d137db: add rax, rdx
    rax = t449;

    // 0x180d137e8: add rdx, rdi
    rdx = t450;

    // 0x180d137eb: imul rax, r10
    rax = t451;

    // 0x180d137ef: add rdx, rax
    rdx = t452;

    // 0x180d137f9: mov rax, qword ptr [rbp - 0x28]
    rax = v6680;

    // 0x180d137fd: sub rax, r12
    rax = t453;

    // 0x180d13800: imul rax, r10
    rax = t454;

    // 0x180d13804: add rax, r12
    rax = t455;

    // 0x180d1380e: mov rdi, rsi
    rdi = v8789;

    // 0x180d13811: sub r9, r8
    r9 = t456;

    // 0x180d1381e: add rax, r9
    rax = t457;

    // 0x180d1382b: add rdx, r8
    rdx = t458;

    // 0x180d1382e: imul rax, r14
    rax = t459;

    // 0x180d13832: add rdx, rax
    rdx = t460;

    // 0x180d1383c: mov r8, qword ptr [rbp - 0x80]
    r8 = v7419;

    // 0x180d13840: mov rax, qword ptr [rbp - 0x38]
    rax = v7393;

    // 0x180d13844: add rax, r8
    rax = t461;

    // 0x180d13847: add rax, r13
    rax = t462;

    // 0x180d1384a: add rax, r15
    rax = t463;

    // 0x180d1384d: mov rdx, rax
    rdx = v9044;

    // 0x180d1385a: add rax, rdx
    rax = t464;

    // 0x180d1385d: add rax, rcx
    rax = t465;

    // 0x180d13867: or rbx, qword ptr [rbp - 0x90]
    rbx = t466;

    // 0x180d1386e: or r11, qword ptr [rbp - 0x18]
    r11 = t467;

    // 0x180d1387c: imul rax, rbx
    rax = t468;

    // 0x180d13891: imul rdx, rbx
    rdx = t469;

    // 0x180d1389f: add rcx, rdx
    rcx = t470;

    // 0x180d138a2: imul rcx, r11
    rcx = t471;

    // 0x180d138a6: sub rdx, rcx
    rdx = t472;

    // 0x180d138a9: mov rsi, rdx
    rsi = v9131;

    // 0x180d138b6: add rdx, rsi
    rdx = t473;

    // 0x180d138b9: imul rdx, r14
    rdx = t474;

    // 0x180d138bd: add rax, r8
    rax = t475;

    // 0x180d138c0: add rax, rcx
    rax = t476;

    // 0x180d138c3: add rax, rdx
    rax = t477;

    // 0x180d138d0: add rcx, rax
    rcx = t478;

    // 0x180d138d3: add rcx, qword ptr [rbp - 0x10]
    rcx = t479;

    // 0x180d138d7: mov r12, rdi
    r12 = v8971;

    // 0x180d138e1: pop rbp
    rbp = v5528;

    // 0x1803e4ddc: mov rsp, r12
    rsp = v9197;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8781;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8831;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8870;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8919;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v8952;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e4dec: ret
    rsp = 0x7fff001ff040;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t480;
    *(uint8_t*)0x7fff001fee4e = t481;
    *(uint8_t*)0x7fff001fee4d = t482;
    *(uint8_t*)0x7fff001fee4c = t483;
    *(uint8_t*)0x7fff001fee4b = t484;
    *(uint8_t*)0x7fff001fee4a = t485;
    *(uint8_t*)0x7fff001fee49 = t486;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t487;
    *(uint8_t*)0x7fff001fee7e = t488;
    *(uint8_t*)0x7fff001fee7d = t489;
    *(uint8_t*)0x7fff001fee7c = t490;
    *(uint8_t*)0x7fff001fee7b = t491;
    *(uint8_t*)0x7fff001fee7a = t492;
    *(uint8_t*)0x7fff001fee79 = t493;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t494;
    *(uint8_t*)0x7fff001fee26 = t495;
    *(uint8_t*)0x7fff001fee25 = t496;
    *(uint8_t*)0x7fff001fee24 = t497;
    *(uint8_t*)0x7fff001fee23 = t498;
    *(uint8_t*)0x7fff001fee22 = t499;
    *(uint8_t*)0x7fff001fee21 = t500;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t501;
    *(uint8_t*)0x7fff001feebe = t502;
    *(uint8_t*)0x7fff001feebd = t503;
    *(uint8_t*)0x7fff001feebc = t504;
    *(uint8_t*)0x7fff001feebb = t505;
    *(uint8_t*)0x7fff001feeba = t506;
    *(uint8_t*)0x7fff001feeb9 = t507;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t508;
    *(uint8_t*)0x7fff001feec6 = t509;
    *(uint8_t*)0x7fff001feec5 = t510;
    *(uint8_t*)0x7fff001feec4 = t511;
    *(uint8_t*)0x7fff001feec3 = t512;
    *(uint8_t*)0x7fff001feec2 = t513;
    *(uint8_t*)0x7fff001feec1 = t514;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t515;
    *(uint8_t*)0x7fff001feee6 = t516;
    *(uint8_t*)0x7fff001feee5 = t517;
    *(uint8_t*)0x7fff001feee4 = t518;
    *(uint8_t*)0x7fff001feee3 = t519;
    *(uint8_t*)0x7fff001feee2 = t520;
    *(uint8_t*)0x7fff001feee1 = t521;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t522;
    *(uint8_t*)0x7fff001feefe = t523;
    *(uint8_t*)0x7fff001feefd = t524;
    *(uint8_t*)0x7fff001feefc = t525;
    *(uint8_t*)0x7fff001feefb = t526;
    *(uint8_t*)0x7fff001feefa = t527;
    *(uint8_t*)0x7fff001feef9 = t528;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t529;
    *(uint8_t*)0x7fff001fef0e = t530;
    *(uint8_t*)0x7fff001fef0d = t531;
    *(uint8_t*)0x7fff001fef0c = t532;
    *(uint8_t*)0x7fff001fef0b = t533;
    *(uint8_t*)0x7fff001fef0a = t534;
    *(uint8_t*)0x7fff001fef09 = t535;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t536;
    *(uint8_t*)0x7fff001fef36 = t537;
    *(uint8_t*)0x7fff001fef35 = t538;
    *(uint8_t*)0x7fff001fef34 = t539;
    *(uint8_t*)0x7fff001fef33 = t540;
    *(uint8_t*)0x7fff001fef32 = t541;
    *(uint8_t*)0x7fff001fef31 = t542;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t543;
    *(uint8_t*)0x7fff001fef66 = t544;
    *(uint8_t*)0x7fff001fef65 = t545;
    *(uint8_t*)0x7fff001fef64 = t546;
    *(uint8_t*)0x7fff001fef63 = t547;
    *(uint8_t*)0x7fff001fef62 = t548;
    *(uint8_t*)0x7fff001fef61 = t549;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t550;
    *(uint8_t*)0x7fff001fef7e = t551;
    *(uint8_t*)0x7fff001fef7d = t552;
    *(uint8_t*)0x7fff001fef7c = t553;
    *(uint8_t*)0x7fff001fef7b = t554;
    *(uint8_t*)0x7fff001fef7a = t555;
    *(uint8_t*)0x7fff001fef79 = t556;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t557;
    *(uint8_t*)0x7fff001fefbe = t558;
    *(uint8_t*)0x7fff001fefbd = t559;
    *(uint8_t*)0x7fff001fefbc = t560;
    *(uint8_t*)0x7fff001fefbb = t561;
    *(uint8_t*)0x7fff001fefba = t562;
    *(uint8_t*)0x7fff001fefb9 = t563;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f11bc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18128f8eb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18128f8fc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d12fbd: push rbp
    *(uint8_t*)0x7fff001fee37 = t557;
    *(uint8_t*)0x7fff001fee36 = t558;
    *(uint8_t*)0x7fff001fee35 = t559;
    *(uint8_t*)0x7fff001fee34 = t560;
    *(uint8_t*)0x7fff001fee33 = t561;
    *(uint8_t*)0x7fff001fee32 = t562;
    *(uint8_t*)0x7fff001fee31 = t563;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d12ff7: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x35e190edf888aae0;

    // 0x180d1300c: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x93344007eb4c3d5c;

    // 0x180d13012: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x180d1301f: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x93344007eb4c3d5b;

    // 0x180d1302b: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2861;

    // 0x180d130a1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xb7;
    *(uint8_t*)0x7fff001fedae = 0x80;
    *(uint8_t*)0x7fff001fedad = 0xed;
    *(uint8_t*)0x7fff001fedac = 0x62;
    *(uint8_t*)0x7fff001fedab = 0x18;
    *(uint8_t*)0x7fff001fedaa = 0x59;
    *(uint8_t*)0x7fff001feda9 = 0x2a;
    *(uint64_t*)0x7fff001feda8 = v2993;

    // 0x180d13159: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3014;

    // 0x180d131d0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x61446531127b55b4;

    // 0x180d131f5: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x180d131f9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaf60067f7ed1ad74;

    // 0x180d132a9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3599;

    // 0x180d132af: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3617;

    // 0x180d132de: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t564;
    *(uint8_t*)0x7fff001fedce = t565;
    *(uint8_t*)0x7fff001fedcd = t566;
    *(uint8_t*)0x7fff001fedcc = t567;
    *(uint8_t*)0x7fff001fedcb = t568;
    *(uint8_t*)0x7fff001fedca = t569;
    *(uint8_t*)0x7fff001fedc9 = t570;
    *(uint64_t*)0x7fff001fedc8 = v3367;

    // 0x180d132fd: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3660;

    // 0x180d13304: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3724;

    // 0x180d1330c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t571;
    *(uint8_t*)0x7fff001fee16 = t572;
    *(uint8_t*)0x7fff001fee15 = t573;
    *(uint8_t*)0x7fff001fee14 = t574;
    *(uint8_t*)0x7fff001fee13 = t575;
    *(uint8_t*)0x7fff001fee12 = t576;
    *(uint8_t*)0x7fff001fee11 = t577;
    *(uint64_t*)0x7fff001fee10 = v3737;

    // 0x180d13314: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v3750;

    // 0x180d1331c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t578;
    *(uint8_t*)0x7fff001fedbe = t579;
    *(uint8_t*)0x7fff001fedbd = t580;
    *(uint8_t*)0x7fff001fedbc = t581;
    *(uint8_t*)0x7fff001fedbb = t582;
    *(uint8_t*)0x7fff001fedba = t583;
    *(uint8_t*)0x7fff001fedb9 = t584;
    *(uint64_t*)0x7fff001fedb8 = v3763;

    // 0x180d13331: mov qword ptr [rcx + r14], r9
    *(uint64_t*)0x7fff001fed90 = v2946;

    // 0x180d1334c: cmp r13, rax
    *(bytes<0>*)<sym> = t585;

    // 0x180d13357: movzx eax, dil
    *(bytes<0>*)<sym> = t586;
    *(bytes<0>*)<sym> = t587;

    // 0x180d1335b: and ecx, eax
    *(bytes<0>*)<sym> = t588;

    // 0x180d13360: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t589;
    *(uint8_t*)0x7fff001fedd6 = t590;
    *(uint8_t*)0x7fff001fedd5 = t591;
    *(uint8_t*)0x7fff001fedd4 = t592;
    *(uint8_t*)0x7fff001fedd3 = t593;
    *(uint8_t*)0x7fff001fedd2 = t594;
    *(uint8_t*)0x7fff001fedd1 = t595;
    *(uint64_t*)0x7fff001fedd0 = v3835;

    // 0x180d13393: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t596;
    *(uint8_t*)0x7fff001fedde = t597;
    *(uint8_t*)0x7fff001feddd = t598;
    *(uint8_t*)0x7fff001feddc = t599;
    *(uint8_t*)0x7fff001feddb = t600;
    *(uint8_t*)0x7fff001fedda = t601;
    *(uint8_t*)0x7fff001fedd9 = t602;
    *(uint64_t*)0x7fff001fedd8 = v3906;

    // 0x180d13464: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4155;

    // 0x180d13493: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t603;
    *(uint8_t*)0x7fff001fede6 = t604;
    *(uint8_t*)0x7fff001fede5 = t605;
    *(uint8_t*)0x7fff001fede4 = t606;
    *(uint8_t*)0x7fff001fede3 = t607;
    *(uint8_t*)0x7fff001fede2 = t608;
    *(uint8_t*)0x7fff001fede1 = t609;
    *(uint64_t*)0x7fff001fede0 = v4086;

    // 0x180d134c8: cmp r11, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x180d134d2: movzx edx, dl
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x180d134fa: and r8d, edx
    *(bytes<0>*)<sym> = t613;

    // 0x180d13500: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t614;
    *(uint8_t*)0x7fff001fee2e = t615;
    *(uint8_t*)0x7fff001fee2d = t616;
    *(uint8_t*)0x7fff001fee2c = t617;
    *(uint8_t*)0x7fff001fee2b = t618;
    *(uint8_t*)0x7fff001fee2a = t619;
    *(uint8_t*)0x7fff001fee29 = t620;
    *(uint64_t*)0x7fff001fee28 = v4342;

    // 0x180d13514: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t621;
    *(uint8_t*)0x7fff001fedf6 = t622;
    *(uint8_t*)0x7fff001fedf5 = t623;
    *(uint8_t*)0x7fff001fedf4 = t624;
    *(uint8_t*)0x7fff001fedf3 = t625;
    *(uint8_t*)0x7fff001fedf2 = t626;
    *(uint8_t*)0x7fff001fedf1 = t627;
    *(uint64_t*)0x7fff001fedf0 = v4187;

    // 0x180d135d5: mov r11d, r14d
    *(bytes<0>*)<sym> = t628;

    // 0x180d135f4: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4640;

    // 0x180d1363c: mov qword ptr [rcx + r12], r10
    *(uint8_t*)0x7fff001fed97 = t629;
    *(uint8_t*)0x7fff001fed96 = t630;
    *(uint8_t*)0x7fff001fed95 = t631;
    *(uint8_t*)0x7fff001fed94 = t632;
    *(uint8_t*)0x7fff001fed93 = t633;
    *(uint8_t*)0x7fff001fed92 = t634;
    *(uint8_t*)0x7fff001fed91 = t635;
    *(uint64_t*)0x7fff001fed90 = v4710;

    // 0x180d1365a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9aee6c53e5f79db8;

    // 0x180d136ce: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t636;
    *(uint8_t*)0x7fff001fee26 = t637;
    *(uint8_t*)0x7fff001fee25 = t638;
    *(uint8_t*)0x7fff001fee24 = t639;
    *(uint8_t*)0x7fff001fee23 = t640;
    *(uint8_t*)0x7fff001fee22 = t641;
    *(uint8_t*)0x7fff001fee21 = t642;
    *(uint64_t*)0x7fff001fee20 = v4906;

    // 0x180d13793: mov qword ptr [rsi], r12
    *(uint8_t*)0x7fff001fee47 = t643;
    *(uint8_t*)0x7fff001fee46 = t644;
    *(uint8_t*)0x7fff001fee45 = t645;
    *(uint8_t*)0x7fff001fee44 = t646;
    *(uint8_t*)0x7fff001fee43 = t647;
    *(uint8_t*)0x7fff001fee42 = t648;
    *(uint8_t*)0x7fff001fee41 = t649;
    *(uint64_t*)0x7fff001fee40 = v4914;

    // 0x180d13796: mov qword ptr [rsi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t650;
    *(uint8_t*)0x7fff001fee7e = t651;
    *(uint8_t*)0x7fff001fee7d = t652;
    *(uint8_t*)0x7fff001fee7c = t653;
    *(uint8_t*)0x7fff001fee7b = t654;
    *(uint8_t*)0x7fff001fee7a = t655;
    *(uint8_t*)0x7fff001fee79 = t656;
    *(uint64_t*)0x7fff001fee78 = v5102;

    // 0x180d137af: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t657;
    *(uint8_t*)0x7fff001feebe = t658;
    *(uint8_t*)0x7fff001feebd = t659;
    *(uint8_t*)0x7fff001feebc = t660;
    *(uint8_t*)0x7fff001feebb = t661;
    *(uint8_t*)0x7fff001feeba = t662;
    *(uint8_t*)0x7fff001feeb9 = t663;
    *(uint64_t*)0x7fff001feeb8 = v5152;

    // 0x180d137c3: mov qword ptr [rsi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t664;
    *(uint8_t*)0x7fff001feec6 = t665;
    *(uint8_t*)0x7fff001feec5 = t666;
    *(uint8_t*)0x7fff001feec4 = t667;
    *(uint8_t*)0x7fff001feec3 = t668;
    *(uint8_t*)0x7fff001feec2 = t669;
    *(uint8_t*)0x7fff001feec1 = t670;
    *(uint64_t*)0x7fff001feec0 = v5191;

    // 0x180d137f2: mov qword ptr [rsi + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t671;
    *(uint8_t*)0x7fff001fef0e = t672;
    *(uint8_t*)0x7fff001fef0d = t673;
    *(uint8_t*)0x7fff001fef0c = t674;
    *(uint8_t*)0x7fff001fef0b = t675;
    *(uint8_t*)0x7fff001fef0a = t676;
    *(uint8_t*)0x7fff001fef09 = t677;
    *(uint64_t*)0x7fff001fef08 = v5240;

    // 0x180d13807: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t678;
    *(uint8_t*)0x7fff001fefb6 = t679;
    *(uint8_t*)0x7fff001fefb5 = t680;
    *(uint8_t*)0x7fff001fefb4 = t681;
    *(uint8_t*)0x7fff001fefb3 = t682;
    *(uint8_t*)0x7fff001fefb2 = t683;
    *(uint8_t*)0x7fff001fefb1 = t684;
    *(uint64_t*)0x7fff001fefb0 = v5273;

    // 0x180d13835: mov qword ptr [rsi + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5326;

    // 0x180d13860: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t685;
    *(uint8_t*)0x7fff001fefe6 = t686;
    *(uint8_t*)0x7fff001fefe5 = t687;
    *(uint8_t*)0x7fff001fefe4 = t688;
    *(uint8_t*)0x7fff001fefe3 = t689;
    *(uint8_t*)0x7fff001fefe2 = t690;
    *(uint8_t*)0x7fff001fefe1 = t691;
    *(uint64_t*)0x7fff001fefe0 = v5385;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5532;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x380000000000000000;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t692;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2633;
    *(uint8_t*)0x7fff001feff6 = v2634;
    *(uint8_t*)0x7fff001feff5 = v2635;
    *(uint8_t*)0x7fff001feff4 = v2636;
    *(uint8_t*)0x7fff001feff3 = v2637;
    *(uint8_t*)0x7fff001feff2 = v2638;
    *(uint8_t*)0x7fff001feff1 = v2639;
    *(uint8_t*)0x7fff001feff0 = v2640;
    *(uint8_t*)0x7fff001fefef = v5282;
    *(uint8_t*)0x7fff001fefee = v5283;
    *(uint8_t*)0x7fff001fefed = v5284;
    *(uint8_t*)0x7fff001fefec = v5285;
    *(uint8_t*)0x7fff001fefeb = v5286;
    *(uint8_t*)0x7fff001fefea = v5287;
    *(uint8_t*)0x7fff001fefe9 = v5288;
    *(uint128_t*)0x7fff001fefe8 = v5618;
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
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t693;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2554;
    *(uint8_t*)0x7fff001fefb6 = v2555;
    *(uint8_t*)0x7fff001fefb5 = v2556;
    *(uint8_t*)0x7fff001fefb4 = v2557;
    *(uint8_t*)0x7fff001fefb3 = v2558;
    *(uint8_t*)0x7fff001fefb2 = v2559;
    *(uint8_t*)0x7fff001fefb1 = v2560;
    *(uint8_t*)0x7fff001fefaf = v2535;
    *(uint8_t*)0x7fff001fefae = v2536;
    *(uint8_t*)0x7fff001fefad = v2537;
    *(uint8_t*)0x7fff001fefac = v2538;
    *(uint8_t*)0x7fff001fefab = v2539;
    *(uint8_t*)0x7fff001fefaa = v2540;
    *(uint8_t*)0x7fff001fefa9 = v2541;
    *(uint128_t*)0x7fff001fefa8 = v5739;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t694;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2543;
    *(uint8_t*)0x7fff001fefa6 = v2544;
    *(uint8_t*)0x7fff001fefa5 = v2545;
    *(uint8_t*)0x7fff001fefa4 = v2546;
    *(uint8_t*)0x7fff001fefa3 = v2547;
    *(uint8_t*)0x7fff001fefa2 = v2548;
    *(uint8_t*)0x7fff001fefa1 = v2549;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5770;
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
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t695;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2475;
    *(uint8_t*)0x7fff001fef76 = v2476;
    *(uint8_t*)0x7fff001fef75 = v2477;
    *(uint8_t*)0x7fff001fef74 = v2478;
    *(uint8_t*)0x7fff001fef73 = v2479;
    *(uint8_t*)0x7fff001fef72 = v2480;
    *(uint8_t*)0x7fff001fef71 = v2481;
    *(uint8_t*)0x7fff001fef70 = v2482;
    *(uint8_t*)0x7fff001fef6f = v2464;
    *(uint8_t*)0x7fff001fef6e = v2465;
    *(uint8_t*)0x7fff001fef6d = v2466;
    *(uint8_t*)0x7fff001fef6c = v2467;
    *(uint8_t*)0x7fff001fef6b = v2468;
    *(uint8_t*)0x7fff001fef6a = v2469;
    *(uint8_t*)0x7fff001fef69 = v2470;
    *(uint128_t*)0x7fff001fef68 = v5861;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t696;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v5249;
    *(uint8_t*)0x7fff001fef46 = v5250;
    *(uint8_t*)0x7fff001fef45 = v5251;
    *(uint8_t*)0x7fff001fef44 = v5252;
    *(uint8_t*)0x7fff001fef43 = v5253;
    *(uint8_t*)0x7fff001fef42 = v5254;
    *(uint8_t*)0x7fff001fef41 = v5255;
    *(uint8_t*)0x7fff001fef3f = v2401;
    *(uint8_t*)0x7fff001fef3e = v2402;
    *(uint8_t*)0x7fff001fef3d = v2403;
    *(uint8_t*)0x7fff001fef3c = v2404;
    *(uint8_t*)0x7fff001fef3b = v2405;
    *(uint8_t*)0x7fff001fef3a = v2406;
    *(uint8_t*)0x7fff001fef39 = v2407;
    *(uint128_t*)0x7fff001fef38 = v5952;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t697;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2376;
    *(uint8_t*)0x7fff001fef36 = v2377;
    *(uint8_t*)0x7fff001fef35 = v2378;
    *(uint8_t*)0x7fff001fef34 = v2379;
    *(uint8_t*)0x7fff001fef33 = v2380;
    *(uint8_t*)0x7fff001fef32 = v2381;
    *(uint8_t*)0x7fff001fef31 = v2382;
    *(uint8_t*)0x7fff001fef2f = v2357;
    *(uint8_t*)0x7fff001fef2e = v2358;
    *(uint8_t*)0x7fff001fef2d = v2359;
    *(uint8_t*)0x7fff001fef2c = v2360;
    *(uint8_t*)0x7fff001fef2b = v2361;
    *(uint8_t*)0x7fff001fef2a = v2362;
    *(uint8_t*)0x7fff001fef29 = v2363;
    *(uint128_t*)0x7fff001fef28 = v5983;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t698;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2365;
    *(uint8_t*)0x7fff001fef26 = v2366;
    *(uint8_t*)0x7fff001fef25 = v2367;
    *(uint8_t*)0x7fff001fef24 = v2368;
    *(uint8_t*)0x7fff001fef23 = v2369;
    *(uint8_t*)0x7fff001fef22 = v2370;
    *(uint8_t*)0x7fff001fef21 = v2371;
    *(uint8_t*)0x7fff001fef1f = v2346;
    *(uint8_t*)0x7fff001fef1e = v2347;
    *(uint8_t*)0x7fff001fef1d = v2348;
    *(uint8_t*)0x7fff001fef1c = v2349;
    *(uint8_t*)0x7fff001fef1b = v2350;
    *(uint8_t*)0x7fff001fef1a = v2351;
    *(uint8_t*)0x7fff001fef19 = v2352;
    *(uint128_t*)0x7fff001fef18 = v6014;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t699;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2316;
    *(uint8_t*)0x7fff001fef06 = v2317;
    *(uint8_t*)0x7fff001fef05 = v2318;
    *(uint8_t*)0x7fff001fef04 = v2319;
    *(uint8_t*)0x7fff001fef03 = v2320;
    *(uint8_t*)0x7fff001fef02 = v2321;
    *(uint8_t*)0x7fff001fef01 = v2322;
    *(uint8_t*)0x7fff001feeff = v5196;
    *(uint8_t*)0x7fff001feefe = v5197;
    *(uint8_t*)0x7fff001feefd = v5198;
    *(uint8_t*)0x7fff001feefc = v5199;
    *(uint8_t*)0x7fff001feefb = v5200;
    *(uint8_t*)0x7fff001feefa = v5201;
    *(uint8_t*)0x7fff001feef9 = v5202;
    *(uint128_t*)0x7fff001feef8 = v6075;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t700;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v5161;
    *(uint8_t*)0x7fff001feef6 = v5162;
    *(uint8_t*)0x7fff001feef5 = v5163;
    *(uint8_t*)0x7fff001feef4 = v5164;
    *(uint8_t*)0x7fff001feef3 = v5165;
    *(uint8_t*)0x7fff001feef2 = v5166;
    *(uint8_t*)0x7fff001feef1 = v5167;
    *(uint8_t*)0x7fff001feeef = v2275;
    *(uint8_t*)0x7fff001feeee = v2276;
    *(uint8_t*)0x7fff001feeed = v2277;
    *(uint8_t*)0x7fff001feeec = v2278;
    *(uint8_t*)0x7fff001feeeb = v2279;
    *(uint8_t*)0x7fff001feeea = v2280;
    *(uint8_t*)0x7fff001feee9 = v2281;
    *(uint128_t*)0x7fff001feee8 = v6106;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;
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
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x7f;
    *(uint8_t*)0x7fff001feeca = 0xff;
    *(uint8_t*)0x7fff001feec9 = 0xb6;
    *(uint128_t*)0x7fff001feec8 = 0x17fffb669;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t701;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v5124;
    *(uint8_t*)0x7fff001feeb6 = v5125;
    *(uint8_t*)0x7fff001feeb5 = v5126;
    *(uint8_t*)0x7fff001feeb4 = v5127;
    *(uint8_t*)0x7fff001feeb3 = v5128;
    *(uint8_t*)0x7fff001feeb2 = v5129;
    *(uint8_t*)0x7fff001feeb1 = v5130;
    *(uint8_t*)0x7fff001feeaf = v2146;
    *(uint8_t*)0x7fff001feeae = v2147;
    *(uint8_t*)0x7fff001feead = v2148;
    *(uint8_t*)0x7fff001feeac = v2149;
    *(uint8_t*)0x7fff001feeab = v2150;
    *(uint8_t*)0x7fff001feeaa = v2151;
    *(uint8_t*)0x7fff001feea9 = v2152;
    *(uint128_t*)0x7fff001feea8 = v6227;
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
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t702;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v5113;
    *(uint8_t*)0x7fff001fee7e = v5114;
    *(uint8_t*)0x7fff001fee7d = v5115;
    *(uint8_t*)0x7fff001fee7c = v5116;
    *(uint8_t*)0x7fff001fee7b = v5117;
    *(uint8_t*)0x7fff001fee7a = v5118;
    *(uint8_t*)0x7fff001fee79 = v5119;
    *(uint128_t*)0x7fff001fee78 = v6318;

    // 0x18088d7e5: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t703;
    *(uint8_t*)0x7fff001fee7e = t704;
    *(uint8_t*)0x7fff001fee7d = t705;
    *(uint8_t*)0x7fff001fee7c = t706;
    *(uint8_t*)0x7fff001fee7b = t707;
    *(uint8_t*)0x7fff001fee7a = t708;
    *(uint8_t*)0x7fff001fee79 = t709;
    *(uint64_t*)0x7fff001fee78 = v6373;

    // 0x18088d7f6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t710;
    *(uint8_t*)0x7fff001ff016 = t711;
    *(uint8_t*)0x7fff001ff015 = t712;
    *(uint8_t*)0x7fff001ff014 = t713;
    *(uint8_t*)0x7fff001ff013 = t714;
    *(uint8_t*)0x7fff001ff012 = t715;
    *(uint8_t*)0x7fff001ff011 = t716;
    *(uint64_t*)0x7fff001ff010 = v6394;

    // 0x180d12fbd: push rbp
    *(uint8_t*)0x7fff001fee67 = t717;
    *(uint8_t*)0x7fff001fee66 = t718;
    *(uint8_t*)0x7fff001fee65 = t719;
    *(uint8_t*)0x7fff001fee64 = t720;
    *(uint8_t*)0x7fff001fee63 = t721;
    *(uint8_t*)0x7fff001fee62 = t722;
    *(uint8_t*)0x7fff001fee61 = t723;
    *(uint64_t*)0x7fff001fee60 = v5528;

    // 0x180d12ff7: cmp r15, rdx
    *(bytes<0>*)<sym> = t724;

    // 0x180d1300c: cmp r15, rsi
    *(bytes<0>*)<sym> = t725;

    // 0x180d13012: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee58 = t726;

    // 0x180d1301f: cmp r15, rsi
    *(bytes<0>*)<sym> = t727;

    // 0x180d1302b: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6524;

    // 0x180d13032: mov ebx, esi
    *(bytes<0>*)<sym> = t728;

    // 0x180d13036: movzx esi, bl
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x180d130a1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001feddf = t731;
    *(uint8_t*)0x7fff001fedde = t732;
    *(uint8_t*)0x7fff001feddd = t733;
    *(uint8_t*)0x7fff001feddc = t734;
    *(uint8_t*)0x7fff001feddb = t735;
    *(uint8_t*)0x7fff001fedda = t736;
    *(uint8_t*)0x7fff001fedd9 = t737;
    *(uint64_t*)0x7fff001fedd8 = v6659;

    // 0x180d13159: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee3f = t738;
    *(uint8_t*)0x7fff001fee3e = t739;
    *(uint8_t*)0x7fff001fee3d = t740;
    *(uint8_t*)0x7fff001fee3c = t741;
    *(uint8_t*)0x7fff001fee3b = t742;
    *(uint8_t*)0x7fff001fee3a = t743;
    *(uint8_t*)0x7fff001fee39 = t744;
    *(uint64_t*)0x7fff001fee38 = v6680;

    // 0x180d131d0: cmp r11, rcx
    *(bytes<0>*)<sym> = t745;

    // 0x180d131df: and r8d, ebx
    *(bytes<0>*)<sym> = t746;

    // 0x180d131f5: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee37 = t747;
    *(uint8_t*)0x7fff001fee36 = t748;
    *(uint8_t*)0x7fff001fee35 = t749;
    *(uint8_t*)0x7fff001fee34 = t750;
    *(uint8_t*)0x7fff001fee33 = t751;
    *(uint8_t*)0x7fff001fee32 = t752;
    *(uint8_t*)0x7fff001fee31 = t753;
    *(uint64_t*)0x7fff001fee30 = v6459;

    // 0x180d131f9: cmp r15, rcx
    *(bytes<0>*)<sym> = t754;

    // 0x180d132a4: and eax, 0xff
    *(bytes<0>*)<sym> = t755;

    // 0x180d132a9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee4f = t756;
    *(uint8_t*)0x7fff001fee4e = t757;
    *(uint8_t*)0x7fff001fee4d = t758;
    *(uint8_t*)0x7fff001fee4c = t759;
    *(uint8_t*)0x7fff001fee4b = t760;
    *(uint8_t*)0x7fff001fee4a = t761;
    *(uint8_t*)0x7fff001fee49 = t762;
    *(uint64_t*)0x7fff001fee48 = v7267;

    // 0x180d132ad: and eax, edi
    *(bytes<0>*)<sym> = t763;

    // 0x180d132af: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fedd7 = t764;
    *(uint8_t*)0x7fff001fedd6 = t765;
    *(uint8_t*)0x7fff001fedd5 = t766;
    *(uint8_t*)0x7fff001fedd4 = t767;
    *(uint8_t*)0x7fff001fedd3 = t768;
    *(uint8_t*)0x7fff001fedd2 = t769;
    *(uint8_t*)0x7fff001fedd1 = t770;
    *(uint64_t*)0x7fff001fedd0 = v7286;

    // 0x180d132de: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedff = t771;
    *(uint8_t*)0x7fff001fedfe = t772;
    *(uint8_t*)0x7fff001fedfd = t773;
    *(uint8_t*)0x7fff001fedfc = t774;
    *(uint8_t*)0x7fff001fedfb = t775;
    *(uint8_t*)0x7fff001fedfa = t776;
    *(uint8_t*)0x7fff001fedf9 = t777;
    *(uint64_t*)0x7fff001fedf8 = v7033;

    // 0x180d132fd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v7329;

    // 0x180d13304: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee2f = t778;
    *(uint8_t*)0x7fff001fee2e = t779;
    *(uint8_t*)0x7fff001fee2d = t780;
    *(uint8_t*)0x7fff001fee2c = t781;
    *(uint8_t*)0x7fff001fee2b = t782;
    *(uint8_t*)0x7fff001fee2a = t783;
    *(uint8_t*)0x7fff001fee29 = t784;
    *(uint64_t*)0x7fff001fee28 = v7393;

    // 0x180d1330c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee47 = t785;
    *(uint8_t*)0x7fff001fee46 = t786;
    *(uint8_t*)0x7fff001fee45 = t787;
    *(uint8_t*)0x7fff001fee44 = t788;
    *(uint8_t*)0x7fff001fee43 = t789;
    *(uint8_t*)0x7fff001fee42 = t790;
    *(uint8_t*)0x7fff001fee41 = t791;
    *(uint64_t*)0x7fff001fee40 = v7406;

    // 0x180d13314: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xb6;
    *(uint64_t*)0x7fff001fede0 = v7419;

    // 0x180d1331c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedef = t792;
    *(uint8_t*)0x7fff001fedee = t793;
    *(uint8_t*)0x7fff001feded = t794;
    *(uint8_t*)0x7fff001fedec = t795;
    *(uint8_t*)0x7fff001fedeb = t796;
    *(uint8_t*)0x7fff001fedea = t797;
    *(uint8_t*)0x7fff001fede9 = t798;
    *(uint64_t*)0x7fff001fede8 = v7432;

    // 0x180d13331: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x7fff001fedc7 = t799;
    *(uint8_t*)0x7fff001fedc6 = t800;
    *(uint8_t*)0x7fff001fedc5 = t801;
    *(uint8_t*)0x7fff001fedc4 = t802;
    *(uint8_t*)0x7fff001fedc3 = t803;
    *(uint8_t*)0x7fff001fedc2 = t804;
    *(uint8_t*)0x7fff001fedc1 = t805;
    *(uint64_t*)0x7fff001fedc0 = v6612;

    // 0x180d1334c: cmp r13, rax
    *(bytes<0>*)<sym> = t806;

    // 0x180d13357: movzx eax, dil
    *(bytes<0>*)<sym> = t807;
    *(bytes<0>*)<sym> = t808;

    // 0x180d1335b: and ecx, eax
    *(bytes<0>*)<sym> = t809;

    // 0x180d13360: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee07 = t810;
    *(uint8_t*)0x7fff001fee06 = t811;
    *(uint8_t*)0x7fff001fee05 = t812;
    *(uint8_t*)0x7fff001fee04 = t813;
    *(uint8_t*)0x7fff001fee03 = t814;
    *(uint8_t*)0x7fff001fee02 = t815;
    *(uint8_t*)0x7fff001fee01 = t816;
    *(uint64_t*)0x7fff001fee00 = v7504;

    // 0x180d13393: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001fee0f = t817;
    *(uint8_t*)0x7fff001fee0e = t818;
    *(uint8_t*)0x7fff001fee0d = t819;
    *(uint8_t*)0x7fff001fee0c = t820;
    *(uint8_t*)0x7fff001fee0b = t821;
    *(uint8_t*)0x7fff001fee0a = t822;
    *(uint8_t*)0x7fff001fee09 = t823;
    *(uint64_t*)0x7fff001fee08 = v7575;

    // 0x180d1345f: mov edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t726;

    // 0x180d13462: and edi, edx
    *(bytes<0>*)<sym> = t824;

    // 0x180d13464: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee4f = t825;
    *(uint8_t*)0x7fff001fee4e = t826;
    *(uint8_t*)0x7fff001fee4d = t827;
    *(uint8_t*)0x7fff001fee4c = t828;
    *(uint8_t*)0x7fff001fee4b = t829;
    *(uint8_t*)0x7fff001fee4a = t830;
    *(uint8_t*)0x7fff001fee49 = t831;
    *(uint64_t*)0x7fff001fee48 = v7826;

    // 0x180d13493: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fee17 = t832;
    *(uint8_t*)0x7fff001fee16 = t833;
    *(uint8_t*)0x7fff001fee15 = t834;
    *(uint8_t*)0x7fff001fee14 = t835;
    *(uint8_t*)0x7fff001fee13 = t836;
    *(uint8_t*)0x7fff001fee12 = t837;
    *(uint8_t*)0x7fff001fee11 = t838;
    *(uint64_t*)0x7fff001fee10 = v7755;

    // 0x180d134c8: cmp r11, rcx
    *(bytes<0>*)<sym> = t839;

    // 0x180d134d2: movzx edx, dl
    *(bytes<0>*)<sym> = t840;
    *(bytes<0>*)<sym> = t841;

    // 0x180d134fa: and r8d, edx
    *(bytes<0>*)<sym> = t842;

    // 0x180d13500: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee5f = t843;
    *(uint8_t*)0x7fff001fee5e = t844;
    *(uint8_t*)0x7fff001fee5d = t845;
    *(uint8_t*)0x7fff001fee5c = t846;
    *(uint8_t*)0x7fff001fee5b = t847;
    *(uint8_t*)0x7fff001fee5a = t848;
    *(uint8_t*)0x7fff001fee59 = t849;
    *(uint64_t*)0x7fff001fee58 = v8013;

    // 0x180d13514: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fee27 = t850;
    *(uint8_t*)0x7fff001fee26 = t851;
    *(uint8_t*)0x7fff001fee25 = t852;
    *(uint8_t*)0x7fff001fee24 = t853;
    *(uint8_t*)0x7fff001fee23 = t854;
    *(uint8_t*)0x7fff001fee22 = t855;
    *(uint8_t*)0x7fff001fee21 = t856;
    *(uint64_t*)0x7fff001fee20 = v7858;

    // 0x180d135d5: mov r11d, r14d
    *(bytes<0>*)<sym> = t857;

    // 0x180d135f0: movzx r10d, r11b
    *(bytes<0>*)<sym> = t858;
    *(bytes<0>*)<sym> = t859;

    // 0x180d135f4: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fee1f = t860;
    *(uint8_t*)0x7fff001fee1e = t861;
    *(uint8_t*)0x7fff001fee1d = t862;
    *(uint8_t*)0x7fff001fee1c = t863;
    *(uint8_t*)0x7fff001fee1b = t864;
    *(uint8_t*)0x7fff001fee1a = t865;
    *(uint8_t*)0x7fff001fee19 = t866;
    *(uint64_t*)0x7fff001fee18 = v8313;

    // 0x180d1363c: mov qword ptr [rcx + r12], r10
    *(uint8_t*)0x7fff001fedc7 = t867;
    *(uint8_t*)0x7fff001fedc6 = t868;
    *(uint8_t*)0x7fff001fedc5 = t869;
    *(uint8_t*)0x7fff001fedc4 = t870;
    *(uint8_t*)0x7fff001fedc3 = t871;
    *(uint8_t*)0x7fff001fedc2 = t872;
    *(uint8_t*)0x7fff001fedc1 = t873;
    *(uint64_t*)0x7fff001fedc0 = v8383;

    // 0x180d1365a: cmp r13, rax
    *(bytes<0>*)<sym> = t874;

    // 0x180d13661: movzx eax, bl
    *(bytes<0>*)<sym> = t875;
    *(bytes<0>*)<sym> = t876;

    // 0x180d13664: and r14d, eax
    *(bytes<0>*)<sym> = t877;

    // 0x180d136ce: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = t878;
    *(uint8_t*)0x7fff001fee56 = t879;
    *(uint8_t*)0x7fff001fee55 = t880;
    *(uint8_t*)0x7fff001fee54 = t881;
    *(uint8_t*)0x7fff001fee53 = t882;
    *(uint8_t*)0x7fff001fee52 = t883;
    *(uint8_t*)0x7fff001fee51 = t884;
    *(uint64_t*)0x7fff001fee50 = v8582;

    // 0x180d13720: movzx r10d, cl
    *(bytes<0>*)<sym> = t885;
    *(bytes<0>*)<sym> = t886;

    // 0x180d13724: and r10d, 1
    *(bytes<0>*)<sym> = t887;

    // 0x180d13793: mov qword ptr [rsi], r12
    *(uint8_t*)0x7fff001fee7f = t888;
    *(uint8_t*)0x7fff001fee7e = t889;
    *(uint8_t*)0x7fff001fee7d = t890;
    *(uint8_t*)0x7fff001fee7c = t891;
    *(uint8_t*)0x7fff001fee7b = t892;
    *(uint8_t*)0x7fff001fee7a = t893;
    *(uint8_t*)0x7fff001fee79 = t894;
    *(uint64_t*)0x7fff001fee78 = v8590;

    // 0x180d13796: mov qword ptr [rsi + 0x38], rax
    *(uint8_t*)0x7fff001feeb7 = t895;
    *(uint8_t*)0x7fff001feeb6 = t896;
    *(uint8_t*)0x7fff001feeb5 = t897;
    *(uint8_t*)0x7fff001feeb4 = t898;
    *(uint8_t*)0x7fff001feeb3 = t899;
    *(uint8_t*)0x7fff001feeb2 = t900;
    *(uint8_t*)0x7fff001feeb1 = t901;
    *(uint64_t*)0x7fff001feeb0 = v8781;

    // 0x180d137af: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001feef7 = t902;
    *(uint8_t*)0x7fff001feef6 = t903;
    *(uint8_t*)0x7fff001feef5 = t904;
    *(uint8_t*)0x7fff001feef4 = t905;
    *(uint8_t*)0x7fff001feef3 = t906;
    *(uint8_t*)0x7fff001feef2 = t907;
    *(uint8_t*)0x7fff001feef1 = t908;
    *(uint64_t*)0x7fff001feef0 = v8831;

    // 0x180d137c3: mov qword ptr [rsi + 0x80], rax
    *(uint8_t*)0x7fff001feeff = t909;
    *(uint8_t*)0x7fff001feefe = t910;
    *(uint8_t*)0x7fff001feefd = t911;
    *(uint8_t*)0x7fff001feefc = t912;
    *(uint8_t*)0x7fff001feefb = t913;
    *(uint8_t*)0x7fff001feefa = t914;
    *(uint8_t*)0x7fff001feef9 = t915;
    *(uint64_t*)0x7fff001feef8 = v8870;

    // 0x180d137f2: mov qword ptr [rsi + 0xc8], rdx
    *(uint8_t*)0x7fff001fef47 = t916;
    *(uint8_t*)0x7fff001fef46 = t917;
    *(uint8_t*)0x7fff001fef45 = t918;
    *(uint8_t*)0x7fff001fef44 = t919;
    *(uint8_t*)0x7fff001fef43 = t920;
    *(uint8_t*)0x7fff001fef42 = t921;
    *(uint8_t*)0x7fff001fef41 = t922;
    *(uint64_t*)0x7fff001fef40 = v8919;

    // 0x180d13807: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefef = t923;
    *(uint8_t*)0x7fff001fefee = t924;
    *(uint8_t*)0x7fff001fefed = t925;
    *(uint8_t*)0x7fff001fefec = t926;
    *(uint8_t*)0x7fff001fefeb = t927;
    *(uint8_t*)0x7fff001fefea = t928;
    *(uint8_t*)0x7fff001fefe9 = t929;
    *(uint64_t*)0x7fff001fefe8 = v8952;

    // 0x180d13835: mov qword ptr [rsi + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t930;
    *(uint8_t*)0x7fff001ff016 = t931;
    *(uint8_t*)0x7fff001ff015 = t932;
    *(uint8_t*)0x7fff001ff014 = t933;
    *(uint8_t*)0x7fff001ff013 = t934;
    *(uint8_t*)0x7fff001ff012 = t935;
    *(uint8_t*)0x7fff001ff011 = t936;
    *(uint64_t*)0x7fff001ff010 = v9005;

    // 0x180d13860: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t937;
    *(uint8_t*)0x7fff001ff01e = t938;
    *(uint8_t*)0x7fff001ff01d = t939;
    *(uint8_t*)0x7fff001ff01c = t940;
    *(uint8_t*)0x7fff001ff01b = t941;
    *(uint8_t*)0x7fff001ff01a = t942;
    *(uint8_t*)0x7fff001ff019 = t943;
    *(uint64_t*)0x7fff001ff018 = v9064;

    // 0x1803e4ddf: call 0x180390039
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x3e;
    *(uint8_t*)0x7fff001fee71 = 0x4d;
    *(uint64_t*)0x7fff001fee70 = 0x1803e4de4;
```
