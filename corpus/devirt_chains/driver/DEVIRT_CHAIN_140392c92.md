# Devirtualized pseudocode — chain driver_140392c92

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140392c92` |
| seed | `0x5db6b3b89de30e0e` |
| insns_emulated | `1343` |
| expected_insns | `1282` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403c1665` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1167 |
| raw mem_writes | 1594 |
| stmts after lifting | 2761 |
| constant-only writes before fold | 1460 |
| constant-only writes after fold  | 1460 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 1034 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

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
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3563 ^ v3561)
    t3 = (v3565 * v3561)
    t4 = (v3576 >> 0x3c)
    t5 = (v3585 >> 0x20)
    t6 = (v3587 >> (zext<64>(extract<7:0>(v3578)) & 0x3f))
    t7 = (v3603 ^ v3601)
    t8 = (v3605 * v3601)
    t9 = (v3616 >> 0x3c)
   t10 = (v3625 >> 0x20)
   t11 = (v3627 >> (zext<64>(extract<7:0>(v3618)) & 0x3f))
   t12 = (v3594 ^ v3572)
   t13 = (v3641 * v3561)
   t14 = (v3634 ^ v3612)
   t15 = (v3652 * v3601)
   t16 = (v3648 ^ v3659)
   t17 = (v3670 ^ v3663)
   t18 = (v3681 ^ v3679)
   t19 = (v3683 * v3679)
   t20 = (v3694 >> 0x3c)
   t21 = (v3703 >> 0x20)
   t22 = (v3705 >> (zext<64>(extract<7:0>(v3696)) & 0x3f))
   t23 = (v3712 ^ v3690)
   t24 = (v3719 * v3679)
   t25 = (v3726 ^ v3659)
   t26 = (v3737 ^ v3730)
   t27 = (v3739 | v3672)
   t28 = concat(extract<63:8>(v3730), ((v3787 == 1) ? 0x1 : 0x0))
   t29 = (v3793 ^ v3791)
   t30 = (v3795 * v3791)
   t31 = (v3806 >> 0x3c)
   t32 = (v3815 >> 0x20)
   t33 = (v3817 >> (zext<64>(extract<7:0>(v3808)) & 0x3f))
   t34 = (v3824 ^ v3802)
   t35 = (v3844 * v3791)
   t36 = (v3851 ^ v3659)
   t37 = concat(0x0, ((v3877 == 1) ? 0x1 : 0x0))
   t38 = (v3907 ^ v3905)
   t39 = (v3909 * v3905)
   t40 = (v3920 >> 0x3c)
   t41 = (v3929 >> 0x20)
   t42 = (v3931 >> (zext<64>(extract<7:0>(v3922)) & 0x3f))
   t43 = (v3938 ^ v3916)
   t44 = (v3945 * v3905)
   t45 = (v3952 ^ v3659)
   t46 = (v3992 + v3984)
   t47 = (v4004 ^ v4002)
   t48 = (v4006 * v4002)
   t49 = (v4017 >> 0x3c)
   t50 = (v4026 >> 0x20)
   t51 = (v4028 >> (zext<64>(extract<7:0>(v4019)) & 0x3f))
   t52 = (v4044 ^ v4042)
   t53 = (v4046 * v4042)
   t54 = (v4057 >> 0x3c)
   t55 = (v4066 >> 0x20)
   t56 = (v4068 >> (zext<64>(extract<7:0>(v4059)) & 0x3f))
   t57 = (v4035 ^ v4013)
   t58 = (v4082 * v4002)
   t59 = (v4075 ^ v4053)
   t60 = (v4093 * v4042)
   t61 = (v4089 ^ v4100)
   t62 = (v4111 ^ v4104)
   t63 = (v4122 ^ v4120)
   t64 = (v4124 * v4120)
   t65 = (v4135 >> 0x3c)
   t66 = (v4144 >> 0x20)
   t67 = (v4146 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t68 = (v4153 ^ v4131)
   t69 = (v4160 * v4120)
   t70 = (v4167 ^ v4100)
   t71 = (v4178 ^ v4171)
   t72 = (v4180 | v4113)
   t73 = concat(extract<63:8>(v4113), ((v4259 == 1) ? 0x1 : 0x0))
   t74 = (v4265 ^ v4263)
   t75 = (v4280 * v4263)
   t76 = (v4291 >> 0x3c)
   t77 = (v4300 >> 0x20)
   t78 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
   t79 = (v4309 ^ v4287)
   t80 = (v4316 * v4263)
   t81 = (v4323 ^ v4100)
   t82 = concat(0x0, ((v4358 == 1) ? 0x1 : 0x0))
   t83 = (v4368 ^ v4366)
   t84 = (v4370 * v4366)
   t85 = (v4381 >> 0x3c)
   t86 = (v4390 >> 0x20)
   t87 = (v4392 >> (zext<64>(extract<7:0>(v4383)) & 0x3f))
   t88 = (v4399 ^ v4377)
   t89 = (v4426 * v4366)
   t90 = (v4433 ^ v4100)
   t91 = (v4515 + v4465)
   t92 = (v5089 - v5091)
   t93 = (v5101 + v5091)
   t94 = (v5091 - v5113)
   t95 = (v5123 + v5113)
   t96 = (v5113 - v5087)
   t97 = (v5165 + v5087)
   t98 = -(v5087)
   t99 = (v5198 + v5087)
  t100 = (v5221 - v5010)
  t101 = (v5231 + v5223)
  t102 = (v5247 + v5241)
  t103 = (v5316 + v5308)
  t104 = (v5341 + v4437)
  t105 = (v5371 + v5369)
  t106 = zext<?>(v5697)
  t107 = zext<?>(v5758)
  t108 = zext<?>(v5849)
  t109 = zext<?>(v5910)
  t110 = zext<?>(v5941)
  t111 = zext<?>(v5972)
  t112 = zext<?>(v6153)
  t113 = zext<?>(v6244)
  t114 = zext<?>(v6305)
  t115 = zext<?>(v6396)
  t116 = (v6909 ^ v6907)
  t117 = (v6911 * v6907)
  t118 = (v6922 >> 0x3c)
  t119 = (v6931 >> 0x20)
  t120 = (v6933 >> (zext<64>(extract<7:0>(v6924)) & 0x3f))
  t121 = (v6949 ^ v6947)
  t122 = (v6951 * v6947)
  t123 = (v6962 >> 0x3c)
  t124 = (v6971 >> 0x20)
  t125 = (v6973 >> (zext<64>(extract<7:0>(v6964)) & 0x3f))
  t126 = (v6940 ^ v6918)
  t127 = (v6987 * v6907)
  t128 = (v6980 ^ v6958)
  t129 = (v6998 * v6947)
  t130 = (v7005 ^ v6994)
  t131 = (v7016 + v7009)
  t132 = (v7028 ^ v7026)
  t133 = (v7030 * v7026)
  t134 = (v7041 >> 0x3c)
  t135 = (v7050 >> 0x20)
  t136 = (v7052 >> (zext<64>(extract<7:0>(v7043)) & 0x3f))
  t137 = (v7059 ^ v7037)
  t138 = (v7066 * v7026)
  t139 = (v7073 ^ v6994)
  t140 = (v7084 ^ v7077)
  t141 = (v7095 ^ v7093)
  t142 = (v7108 * v7093)
  t143 = (v7119 >> 0x3c)
  t144 = (v7128 >> 0x20)
  t145 = (v7130 >> (zext<64>(extract<7:0>(v7121)) & 0x3f))
  t146 = (v7137 ^ v7115)
  t147 = (v7144 * v7093)
  t148 = (v7151 ^ v6994)
  t149 = (v7162 ^ v7155)
  t150 = (v7164 | v7086)
  t151 = concat(0x0, ((v7183 == 1) ? 0x1 : 0x0))
  t152 = (v7189 ^ v7187)
  t153 = (v7191 * v7187)
  t154 = (v7202 >> 0x3c)
  t155 = (v7211 >> 0x20)
  t156 = (v7213 >> (zext<64>(extract<7:0>(v7204)) & 0x3f))
  t157 = (v7220 ^ v7198)
  t158 = (v7236 * v7187)
  t159 = (v7243 ^ v6994)
  t160 = concat(0x0, ((v7262 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v7268)
  t162 = (v7269 * v7018)
  t163 = (v7305 ^ v7303)
  t164 = (v7307 * v7303)
  t165 = (v7318 >> 0x3c)
  t166 = (v7327 >> 0x20)
  t167 = (v7329 >> (zext<64>(extract<7:0>(v7320)) & 0x3f))
  t168 = (v7345 ^ v7343)
  t169 = (v7347 * v7343)
  t170 = (v7358 >> 0x3c)
  t171 = (v7367 >> 0x20)
  t172 = (v7369 >> (zext<64>(extract<7:0>(v7360)) & 0x3f))
  t173 = (v7336 ^ v7314)
  t174 = (v7383 * v7303)
  t175 = (v7376 ^ v7354)
  t176 = (v7394 * v7343)
  t177 = (v7390 ^ v7401)
  t178 = (v7412 ^ v7405)
  t179 = (v7423 ^ v7421)
  t180 = (v7425 * v7421)
  t181 = (v7436 >> 0x3c)
  t182 = (v7445 >> 0x20)
  t183 = (v7447 >> (zext<64>(extract<7:0>(v7438)) & 0x3f))
  t184 = (v7454 ^ v7432)
  t185 = (v7461 * v7421)
  t186 = (v7468 ^ v7401)
  t187 = (v7479 ^ v7472)
  t188 = (v7508 - v7280)
  t189 = (v7481 | v7414)
  t190 = concat(extract<63:8>(v7472), ((v7529 == 1) ? 0x1 : 0x0))
  t191 = (v7535 ^ v7533)
  t192 = (v7537 * v7533)
  t193 = (v7548 >> 0x3c)
  t194 = (v7557 >> 0x20)
  t195 = (v7559 >> (zext<64>(extract<7:0>(v7550)) & 0x3f))
  t196 = (v7566 ^ v7544)
  t197 = (v7586 * v7533)
  t198 = concat(0x0, (0x1 & ((v7529 == 1) ? 0x1 : 0x0)))
  t199 = (v7593 ^ v7401)
  t200 = concat(0x0, ((v7619 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v7626)
  t202 = zext<?>(v7629)
  t203 = (v7652 ^ v7650)
  t204 = (v7654 * v7650)
  t205 = (v7665 >> 0x3c)
  t206 = (v7674 >> 0x20)
  t207 = (v7676 >> (zext<64>(extract<7:0>(v7667)) & 0x3f))
  t208 = (v7683 ^ v7661)
  t209 = (v7690 * v7650)
  t210 = (v7697 ^ v7401)
  t211 = (v7701 - v7510)
  t212 = (v7727 - v7520)
  t213 = (v7737 + v7729)
  t214 = (v7749 ^ v7747)
  t215 = (v7751 * v7747)
  t216 = (v7762 >> 0x3c)
  t217 = (v7771 >> 0x20)
  t218 = (v7773 >> (zext<64>(extract<7:0>(v7764)) & 0x3f))
  t219 = (v7789 ^ v7787)
  t220 = (v7791 * v7787)
  t221 = (v7802 >> 0x3c)
  t222 = (v7811 >> 0x20)
  t223 = (v7813 >> (zext<64>(extract<7:0>(v7804)) & 0x3f))
  t224 = (v7780 ^ v7758)
  t225 = (v7827 * v7747)
  t226 = (v7820 ^ v7798)
  t227 = (v7838 * v7787)
  t228 = (v7834 ^ v7845)
  t229 = (v7856 ^ v7849)
  t230 = (v7867 ^ v7865)
  t231 = (v7869 * v7865)
  t232 = (v7880 >> 0x3c)
  t233 = (v7889 >> 0x20)
  t234 = (v7891 >> (zext<64>(extract<7:0>(v7882)) & 0x3f))
  t235 = (v7898 ^ v7876)
  t236 = (v7905 * v7865)
  t237 = (v7912 ^ v7845)
  t238 = (v7923 ^ v7916)
  t239 = (v7932 * v7637)
  t240 = (v7510 + v7520)
  t241 = (v7973 + v7934)
  t242 = (v7983 - v7975)
  t243 = (v7925 | v7858)
  t244 = concat(extract<63:8>(v7858), ((v8004 == 1) ? 0x1 : 0x0))
  t245 = (v8010 ^ v8008)
  t246 = (v8025 * v8008)
  t247 = (v8036 >> 0x3c)
  t248 = (v8045 >> 0x20)
  t249 = (v8047 >> (zext<64>(extract<7:0>(v8038)) & 0x3f))
  t250 = (v8054 ^ v8032)
  t251 = (v8061 * v8008)
  t252 = concat(0x0, (0x1 & ((v8004 == 1) ? 0x1 : 0x0)))
  t253 = (v8068 ^ v7845)
  t254 = concat(0x0, ((v8103 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v8110)
  t256 = (v8115 ^ v8113)
  t257 = (v8117 * v8113)
  t258 = (v8128 >> 0x3c)
  t259 = (v8137 >> 0x20)
  t260 = (v8139 >> (zext<64>(extract<7:0>(v8130)) & 0x3f))
  t261 = zext<?>(v8153)
  t262 = (v8146 ^ v8124)
  t263 = (v8174 * v8113)
  t264 = (v8181 ^ v7845)
  t265 = (v8192 - v7993)
  t266 = (v8194 - v7995)
  t267 = (v8225 ^ v8221)
  t268 = (v8227 * v8221)
  t269 = (v8238 >> 0x3c)
  t270 = (v8247 >> 0x20)
  t271 = (v8249 >> (zext<64>(extract<7:0>(v8240)) & 0x3f))
  t272 = (v8263 + v8213)
  t273 = (v8265 * v8161)
  t274 = (v7995 + v8273)
  t275 = (v8277 + v7993)
  t276 = (v8298 - v8290)
  t277 = (v8256 ^ v8234)
  t278 = (v8308 * v8221)
  t279 = (v8321 ^ v8319)
  t280 = (v8325 * v8319)
  t281 = (v8336 >> 0x3c)
  t282 = (v8345 >> 0x20)
  t283 = (v8347 >> (zext<64>(extract<7:0>(v8338)) & 0x3f))
  t284 = (v8354 ^ v8332)
  t285 = (v8361 * v8319)
  t286 = (v8315 ^ v8368)
  t287 = (v8392 ^ v8379)
  t288 = (v8394 * v8379)
  t289 = (v8405 >> 0x3c)
  t290 = (v8414 >> 0x20)
  t291 = (v8416 >> (zext<64>(extract<7:0>(v8407)) & 0x3f))
  t292 = (v8430 ^ v8372)
  t293 = (v8423 ^ v8401)
  t294 = (v8439 * v8379)
  t295 = (v8446 ^ v8368)
  t296 = (v8457 ^ v8450)
  t297 = (v8459 | v8432)
  t298 = concat(0x0, ((v8499 == 1) ? 0x1 : 0x0))
  t299 = (v8505 ^ v8503)
  t300 = (v8507 * v8503)
  t301 = (v8518 >> 0x3c)
  t302 = (v8527 >> 0x20)
  t303 = (v8529 >> (zext<64>(extract<7:0>(v8520)) & 0x3f))
  t304 = (v8536 ^ v8514)
  t305 = (v8543 * v8503)
  t306 = concat(0x0, (((v8499 == 1) ? 0x1 : 0x0) & 0x1))
  t307 = (v8550 ^ v8368)
  t308 = concat(0x0, ((v8583 == 1) ? 0x1 : 0x0))
  t309 = (v8323 ^ v8587)
  t310 = (v8589 * v8587)
  t311 = (v8600 >> 0x3c)
  t312 = (v8609 >> 0x20)
  t313 = (v8611 >> (zext<64>(extract<7:0>(v8602)) & 0x3f))
  t314 = zext<?>(v8626)
  t315 = zext<?>(v8629)
  t316 = (v8618 ^ v8596)
  t317 = (v8637 * v8587)
  t318 = (v8644 ^ v8368)
  t319 = (v8648 - v7993)
  t320 = (v8655 - v7995)
  t321 = (v8663 - v8273)
  t322 = (v8671 - v8490)
  t323 = (v8687 + v8679)
  t324 = (v8699 + v8697)
  t325 = (v7520 + v8701)
  t326 = (v8703 + v7934)
  t327 = (v8711 + v8277)
  t328 = (v8719 + v8490)
  t329 = (v8689 * v8630)
  t330 = (v8727 + v8739)
  t331 = (v8741 + v8735)
  t332 = (v8630 | v8477)
  t333 = (v8824 | v8804)
  t334 = (v8840 - v8842)
  t335 = (v8844 * v8831)
  t336 = (v8852 + v8842)
  t337 = (v8842 - v8864)
  t338 = (v8866 * v8831)
  t339 = (v8874 + v8864)
  t340 = (v8864 - v8838)
  t341 = (v8908 * v8831)
  t342 = (v8916 + v8838)
  t343 = (v8939 - v8838)
  t344 = (v8941 * v8831)
  t345 = (v8949 + v8838)
  t346 = (v8972 - v8761)
  t347 = (v8982 + v8974)
  t348 = (v8984 * v8831)
  t349 = (v8998 + v8992)
  t350 = (v9043 - v7510)
  t351 = (v7708 - v9055)
  t352 = (v9067 + v9059)
  t353 = (v9069 * v9077)
  t354 = (v9077 | v9053)
  t355 = (v9092 + v8185)
  t356 = (v9035 * v9083)
  t357 = (v9100 - v9108)
  t358 = (v9122 + v9120)
  t359 = (v9108 + v8770)
  t360 = (v9140 + v9132)
  t361 = (v9124 * v9150)
  t362 = (v9142 + v9152)
  t363 = (v8701 + v9175)
  t364 = (v9177 + v9055)
  t365 = (v9193 + v9185)
  t366 = (v9195 + v9079)
  t367 = (v9222 * v9083)
  t368 = (v9083 * v9228)
  t369 = (v9234 + v9230)
  t370 = (v9230 - v9244)
  t371 = (v9256 + v9248)
  t372 = (v9258 + 0xc50ba)
  t373 = (v9266 * v9150)
  t374 = (v9248 - v9274)
  t375 = (v9286 + v9278)
  t376 = (v9288 * v8804)
  t377 = (v9224 + v9175)
  t378 = (v9300 + v9244)
  t379 = (v9308 + v9274)
  t380 = (v9316 + v9296)
  t381 = (v9332 + v9324)
  t382 = (v9334 + v8749)
  t383 = extract<63:56>(v2048)
  t384 = extract<55:48>(v2048)
  t385 = extract<47:40>(v2048)
  t386 = extract<39:32>(v2048)
  t387 = extract<31:24>(v2048)
  t388 = extract<23:16>(v2048)
  t389 = extract<15:8>(v2048)
  t390 = extract<63:56>(v2050)
  t391 = extract<55:48>(v2050)
  t392 = extract<47:40>(v2050)
  t393 = extract<39:32>(v2050)
  t394 = extract<31:24>(v2050)
  t395 = extract<23:16>(v2050)
  t396 = extract<15:8>(v2050)
  t397 = extract<63:56>(v2054)
  t398 = extract<55:48>(v2054)
  t399 = extract<47:40>(v2054)
  t400 = extract<39:32>(v2054)
  t401 = extract<31:24>(v2054)
  t402 = extract<23:16>(v2054)
  t403 = extract<15:8>(v2054)
  t404 = extract<63:56>(v2058)
  t405 = extract<55:48>(v2058)
  t406 = extract<47:40>(v2058)
  t407 = extract<39:32>(v2058)
  t408 = extract<31:24>(v2058)
  t409 = extract<23:16>(v2058)
  t410 = extract<15:8>(v2058)
  t411 = extract<63:56>(v2056)
  t412 = extract<55:48>(v2056)
  t413 = extract<47:40>(v2056)
  t414 = extract<39:32>(v2056)
  t415 = extract<31:24>(v2056)
  t416 = extract<23:16>(v2056)
  t417 = extract<15:8>(v2056)
  t418 = extract<63:56>(v2051)
  t419 = extract<55:48>(v2051)
  t420 = extract<47:40>(v2051)
  t421 = extract<39:32>(v2051)
  t422 = extract<31:24>(v2051)
  t423 = extract<23:16>(v2051)
  t424 = extract<15:8>(v2051)
  t425 = extract<63:56>(v2053)
  t426 = extract<55:48>(v2053)
  t427 = extract<47:40>(v2053)
  t428 = extract<39:32>(v2053)
  t429 = extract<31:24>(v2053)
  t430 = extract<23:16>(v2053)
  t431 = extract<15:8>(v2053)
  t432 = extract<63:56>(v2055)
  t433 = extract<55:48>(v2055)
  t434 = extract<47:40>(v2055)
  t435 = extract<39:32>(v2055)
  t436 = extract<31:24>(v2055)
  t437 = extract<23:16>(v2055)
  t438 = extract<15:8>(v2055)
  t439 = extract<63:56>(v2057)
  t440 = extract<55:48>(v2057)
  t441 = extract<47:40>(v2057)
  t442 = extract<39:32>(v2057)
  t443 = extract<31:24>(v2057)
  t444 = extract<23:16>(v2057)
  t445 = extract<15:8>(v2057)
  t446 = extract<63:56>(v2403)
  t447 = extract<55:48>(v2403)
  t448 = extract<47:40>(v2403)
  t449 = extract<39:32>(v2403)
  t450 = extract<31:24>(v2403)
  t451 = extract<23:16>(v2403)
  t452 = extract<15:8>(v2403)
  t453 = extract<63:56>(v2059)
  t454 = extract<55:48>(v2059)
  t455 = extract<47:40>(v2059)
  t456 = extract<39:32>(v2059)
  t457 = extract<31:24>(v2059)
  t458 = extract<23:16>(v2059)
  t459 = extract<15:8>(v2059)
  t460 = extract<63:56>(v2049)
  t461 = extract<55:48>(v2049)
  t462 = extract<47:40>(v2049)
  t463 = extract<39:32>(v2049)
  t464 = extract<31:24>(v2049)
  t465 = extract<23:16>(v2049)
  t466 = extract<15:8>(v2049)
  t467 = extract<63:56>(v2805)
  t468 = extract<55:48>(v2805)
  t469 = extract<47:40>(v2805)
  t470 = extract<39:32>(v2805)
  t471 = extract<31:24>(v2805)
  t472 = extract<23:16>(v2805)
  t473 = extract<15:8>(v2805)
  t474 = extract<63:56>(v2976)
  t475 = extract<55:48>(v2976)
  t476 = extract<47:40>(v2976)
  t477 = extract<39:32>(v2976)
  t478 = extract<31:24>(v2976)
  t479 = extract<23:16>(v2976)
  t480 = extract<15:8>(v2976)
  t481 = extract<63:56>(v3006)
  t482 = extract<55:48>(v3006)
  t483 = extract<47:40>(v3006)
  t484 = extract<39:32>(v3006)
  t485 = extract<31:24>(v3006)
  t486 = extract<23:16>(v3006)
  t487 = extract<15:8>(v3006)
  t488 = extract<31:0>(v3006)
  t489 = (v3862 - v3869)
  t490 = extract<63:56>(v3002)
  t491 = extract<55:48>(v3002)
  t492 = extract<47:40>(v3002)
  t493 = extract<39:32>(v3002)
  t494 = extract<31:24>(v3002)
  t495 = extract<23:16>(v3002)
  t496 = extract<15:8>(v3002)
  t497 = (v4336 - v4343)
  t498 = extract<63:56>(v5127)
  t499 = extract<55:48>(v5127)
  t500 = extract<47:40>(v5127)
  t501 = extract<39:32>(v5127)
  t502 = extract<31:24>(v5127)
  t503 = extract<23:16>(v5127)
  t504 = extract<15:8>(v5127)
  t505 = extract<63:56>(v5105)
  t506 = extract<55:48>(v5105)
  t507 = extract<47:40>(v5105)
  t508 = extract<39:32>(v5105)
  t509 = extract<31:24>(v5105)
  t510 = extract<23:16>(v5105)
  t511 = extract<15:8>(v5105)
  t512 = extract<63:56>(v5169)
  t513 = extract<55:48>(v5169)
  t514 = extract<47:40>(v5169)
  t515 = extract<39:32>(v5169)
  t516 = extract<31:24>(v5169)
  t517 = extract<23:16>(v5169)
  t518 = extract<15:8>(v5169)
  t519 = extract<63:56>(v5202)
  t520 = extract<55:48>(v5202)
  t521 = extract<47:40>(v5202)
  t522 = extract<39:32>(v5202)
  t523 = extract<31:24>(v5202)
  t524 = extract<23:16>(v5202)
  t525 = extract<15:8>(v5202)
  t526 = extract<63:56>(v5255)
  t527 = extract<55:48>(v5255)
  t528 = extract<47:40>(v5255)
  t529 = extract<39:32>(v5255)
  t530 = extract<31:24>(v5255)
  t531 = extract<23:16>(v5255)
  t532 = extract<15:8>(v5255)
  t533 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5264, v5265, v5266, v5267, v5268, v5269, v5270, v5271)
  t534 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t535 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t536 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t537 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5211, v5212, v5213, v5214, v5215, v5216, v5217, v5218)
  t538 = concat(v5178, v5179, v5180, v5181, v5182, v5183, v5184, v5185, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t539 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t540 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t541 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5147, v5148, v5149, v5150, v5151, v5152, v5153, v5154)
  t542 = concat(v5136, v5137, v5138, v5139, v5140, v5141, v5142, v5143, v5063, v5064, v5065, v5066, v5067, v5068, v5069, v5070)
  t543 = extract<63:56>(v5607)
  t544 = extract<55:48>(v5607)
  t545 = extract<47:40>(v5607)
  t546 = extract<39:32>(v5607)
  t547 = extract<31:24>(v5607)
  t548 = extract<23:16>(v5607)
  t549 = extract<15:8>(v5607)
  t550 = extract<63:56>(v6546)
  t551 = extract<55:48>(v6546)
  t552 = extract<47:40>(v6546)
  t553 = extract<39:32>(v6546)
  t554 = extract<31:24>(v6546)
  t555 = extract<23:16>(v6546)
  t556 = extract<15:8>(v6546)
  t557 = extract<63:56>(v6717)
  t558 = extract<55:48>(v6717)
  t559 = extract<47:40>(v6717)
  t560 = extract<39:32>(v6717)
  t561 = extract<31:24>(v6717)
  t562 = extract<23:16>(v6717)
  t563 = extract<15:8>(v6717)
  t564 = extract<63:56>(v6747)
  t565 = extract<55:48>(v6747)
  t566 = extract<47:40>(v6747)
  t567 = extract<39:32>(v6747)
  t568 = extract<31:24>(v6747)
  t569 = extract<23:16>(v6747)
  t570 = extract<15:8>(v6747)
  t571 = extract<63:56>(v6745)
  t572 = extract<55:48>(v6745)
  t573 = extract<47:40>(v6745)
  t574 = extract<39:32>(v6745)
  t575 = extract<31:24>(v6745)
  t576 = extract<23:16>(v6745)
  t577 = extract<15:8>(v6745)
  t578 = extract<31:0>(v6747)
  t579 = (v7247 - v7254)
  t580 = (extract<31:0>(v7266) & extract<31:0>(v7185))
  t581 = (v7604 - v7611)
  t582 = (0x1 & ((v7529 == 1) ? 0x1 : 0x0))
  t583 = zext<?>(v7625)
  t584 = (extract<31:0>(v7623) & v7626)
  t585 = extract<63:56>(v7630)
  t586 = extract<55:48>(v7630)
  t587 = extract<47:40>(v7630)
  t588 = extract<39:32>(v7630)
  t589 = extract<31:24>(v7629)
  t590 = extract<23:16>(v7629)
  t591 = extract<15:8>(v7629)
  t592 = extract<63:56>(v7510)
  t593 = extract<55:48>(v7510)
  t594 = extract<47:40>(v7510)
  t595 = extract<39:32>(v7510)
  t596 = extract<31:24>(v7510)
  t597 = extract<23:16>(v7510)
  t598 = extract<15:8>(v7510)
  t599 = extract<63:56>(v7934)
  t600 = extract<55:48>(v7934)
  t601 = extract<47:40>(v7934)
  t602 = extract<39:32>(v7934)
  t603 = extract<31:24>(v7934)
  t604 = extract<23:16>(v7934)
  t605 = extract<15:8>(v7934)
  t606 = extract<63:56>(v6743)
  t607 = extract<55:48>(v6743)
  t608 = extract<47:40>(v6743)
  t609 = extract<39:32>(v6743)
  t610 = extract<31:24>(v6743)
  t611 = extract<23:16>(v6743)
  t612 = extract<15:8>(v6743)
  t613 = (v8081 - v8088)
  t614 = (0x1 & ((v8004 == 1) ? 0x1 : 0x0))
  t615 = zext<?>(v8109)
  t616 = (extract<31:0>(v8107) & v8110)
  t617 = extract<63:56>(v8154)
  t618 = extract<55:48>(v8154)
  t619 = extract<47:40>(v8154)
  t620 = extract<39:32>(v8154)
  t621 = extract<31:24>(v8153)
  t622 = extract<23:16>(v8153)
  t623 = extract<15:8>(v8153)
  t624 = extract<63:56>(v7993)
  t625 = extract<55:48>(v7993)
  t626 = extract<47:40>(v7993)
  t627 = extract<39:32>(v7993)
  t628 = extract<31:24>(v7993)
  t629 = extract<23:16>(v7993)
  t630 = extract<15:8>(v7993)
  t631 = extract<63:56>(v8277)
  t632 = extract<55:48>(v8277)
  t633 = extract<47:40>(v8277)
  t634 = extract<39:32>(v8277)
  t635 = extract<31:24>(v8277)
  t636 = extract<23:16>(v8277)
  t637 = extract<15:8>(v8277)
  t638 = (v8561 - v8568)
  t639 = (((v8499 == 1) ? 0x1 : 0x0) & 0x1)
  t640 = zext<?>(v8625)
  t641 = (extract<31:0>(v8585) & v8626)
  t642 = extract<63:56>(v8749)
  t643 = extract<55:48>(v8749)
  t644 = extract<47:40>(v8749)
  t645 = extract<39:32>(v8749)
  t646 = extract<31:24>(v8749)
  t647 = extract<23:16>(v8749)
  t648 = extract<15:8>(v8749)
  t649 = extract<63:56>(v8878)
  t650 = extract<55:48>(v8878)
  t651 = extract<47:40>(v8878)
  t652 = extract<39:32>(v8878)
  t653 = extract<31:24>(v8878)
  t654 = extract<23:16>(v8878)
  t655 = extract<15:8>(v8878)
  t656 = extract<63:56>(v8856)
  t657 = extract<55:48>(v8856)
  t658 = extract<47:40>(v8856)
  t659 = extract<39:32>(v8856)
  t660 = extract<31:24>(v8856)
  t661 = extract<23:16>(v8856)
  t662 = extract<15:8>(v8856)
  t663 = extract<63:56>(v8920)
  t664 = extract<55:48>(v8920)
  t665 = extract<47:40>(v8920)
  t666 = extract<39:32>(v8920)
  t667 = extract<31:24>(v8920)
  t668 = extract<23:16>(v8920)
  t669 = extract<15:8>(v8920)
  t670 = extract<63:56>(v8953)
  t671 = extract<55:48>(v8953)
  t672 = extract<47:40>(v8953)
  t673 = extract<39:32>(v8953)
  t674 = extract<31:24>(v8953)
  t675 = extract<23:16>(v8953)
  t676 = extract<15:8>(v8953)
  t677 = extract<63:56>(v9006)
  t678 = extract<55:48>(v9006)
  t679 = extract<47:40>(v9006)
  t680 = extract<39:32>(v9006)
  t681 = extract<31:24>(v9006)
  t682 = extract<23:16>(v9006)
  t683 = extract<15:8>(v9006)
  t684 = extract<63:56>(v9156)
  t685 = extract<55:48>(v9156)
  t686 = extract<47:40>(v9156)
  t687 = extract<39:32>(v9156)
  t688 = extract<31:24>(v9156)
  t689 = extract<23:16>(v9156)
  t690 = extract<15:8>(v9156)
  t691 = extract<63:56>(v9203)
  t692 = extract<55:48>(v9203)
  t693 = extract<47:40>(v9203)
  t694 = extract<39:32>(v9203)
  t695 = extract<31:24>(v9203)
  t696 = extract<23:16>(v9203)
  t697 = extract<15:8>(v9203)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421a3e2d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420cdffc: mov rbp, rsp
    rbp = v2770;

    // 0x1420ce006: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1420ce00e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1420ce01a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1420ce022: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1420ce044: seta bl
    rbx = t1;

    // 0x1420ce08b: mov rsi, rdi
    rsi = v2909;

    // 0x1420ce09e: imul r9, rdx
    r9 = v2929;

    // 0x1420ce0c2: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1420ce0ce: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1420ce0dd: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1420ce0e5: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1420ce0ed: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x1420ce114: mov rax, rdi
    rax = v2909;

    // 0x1420ce127: imul r9, rdx
    r9 = v3053;

    // 0x1420ce152: imul r9, rdx
    r9 = v3111;

    // 0x1420ce183: mov r10, r15
    r10 = v3004;

    // 0x1420ce186: xor r10, r9
    r10 = v3166;

    // 0x1420ce18d: mov rcx, r10
    rcx = v3177;

    // 0x1420ce194: mov rdi, r10
    rdi = v3177;

    // 0x1420ce1a8: mov rbx, r15
    rbx = v3004;

    // 0x1420ce1ab: xor rbx, r11
    rbx = v3206;

    // 0x1420ce1b2: mov rcx, rbx
    rcx = v3217;

    // 0x1420ce1b9: mov r13, rbx
    r13 = v3217;

    // 0x1420ce1eb: mov r11, r15
    r11 = v3004;

    // 0x1420ce1ee: xor r11, r10
    r11 = v3285;

    // 0x1420ce1f5: mov rcx, r11
    rcx = v3296;

    // 0x1420ce1fc: mov rbx, r11
    rbx = v3296;

    // 0x1420ce227: mov rbx, r15
    rbx = v3004;

    // 0x1420ce22e: xor rbx, r11
    rbx = v3352;

    // 0x1420ce235: mov rcx, rbx
    rcx = v3374;

    // 0x1420ce23c: mov r13, rbx
    r13 = v3374;

    // 0x1420ce26f: mov r11, r15
    r11 = v3004;

    // 0x1420ce272: xor r11, r10
    r11 = v3446;

    // 0x1420ce279: mov rcx, r11
    rcx = v3457;

    // 0x1420ce280: mov r13, r11
    r13 = v3457;

    // 0x1420ce2bd: mov r15, rcx
    r15 = v3534;

    // 0x1420ce2cc: mov r14, qword ptr [rbp - 0x18]
    r14 = v2820;

    // 0x1420ce2e1: mov r11, r8
    r11 = v3002;

    // 0x1420ce2e4: xor r11, r10
    r11 = t2;

    // 0x1420ce2e7: imul r11, r10
    r11 = t3;

    // 0x1420ce2eb: mov rcx, r11
    rcx = v3572;

    // 0x1420ce2ee: shr rcx, 0x3c
    rcx = t4;

    // 0x1420ce2f2: mov rdi, r11
    rdi = v3572;

    // 0x1420ce2f5: shr rdi, 0x20
    rdi = t5;

    // 0x1420ce2f9: shr rdi, cl
    rdi = t6;

    // 0x1420ce306: mov r13, r8
    r13 = v3002;

    // 0x1420ce309: xor r13, rbx
    r13 = t7;

    // 0x1420ce30c: imul r13, rbx
    r13 = t8;

    // 0x1420ce310: mov rcx, r13
    rcx = v3612;

    // 0x1420ce313: shr rcx, 0x3c
    rcx = t9;

    // 0x1420ce317: mov r9, r13
    r9 = v3612;

    // 0x1420ce31a: shr r9, 0x20
    r9 = t10;

    // 0x1420ce31e: shr r9, cl
    r9 = t11;

    // 0x1420ce321: xor rdi, r11
    rdi = t12;

    // 0x1420ce324: imul rdi, r10
    rdi = t13;

    // 0x1420ce328: xor r9, r13
    r9 = t14;

    // 0x1420ce32b: imul r9, rbx
    r9 = t15;

    // 0x1420ce32f: xor rdi, r9
    rdi = t16;

    // 0x1420ce33c: xor r10, rdi
    r10 = t17;

    // 0x1420ce349: mov r11, r8
    r11 = v3002;

    // 0x1420ce34c: xor r11, rdi
    r11 = t18;

    // 0x1420ce34f: imul r11, rdi
    r11 = t19;

    // 0x1420ce353: mov rcx, r11
    rcx = v3690;

    // 0x1420ce356: shr rcx, 0x3c
    rcx = t20;

    // 0x1420ce35a: mov rbx, r11
    rbx = v3690;

    // 0x1420ce35d: shr rbx, 0x20
    rbx = t21;

    // 0x1420ce361: shr rbx, cl
    rbx = t22;

    // 0x1420ce364: xor rbx, r11
    rbx = t23;

    // 0x1420ce367: imul rbx, rdi
    rbx = t24;

    // 0x1420ce36b: xor rbx, r9
    rbx = t25;

    // 0x1420ce378: xor rcx, rbx
    rcx = t26;

    // 0x1420ce38e: mov r14, r15
    r14 = v3538;

    // 0x1420ce391: sub r13, r15
    r13 = v3766;

    // 0x1420ce398: or rcx, r10
    rcx = t27;

    // 0x1420ce39b: sete bl
    rbx = t28;

    // 0x1420ce3a8: mov r10, r8
    r10 = v3002;

    // 0x1420ce3ab: xor r10, rdi
    r10 = t29;

    // 0x1420ce3ae: imul r10, rdi
    r10 = t30;

    // 0x1420ce3b2: mov rcx, r10
    rcx = v3802;

    // 0x1420ce3b5: shr rcx, 0x3c
    rcx = t31;

    // 0x1420ce3b9: mov r11, r10
    r11 = v3802;

    // 0x1420ce3bc: shr r11, 0x20
    r11 = t32;

    // 0x1420ce3c0: shr r11, cl
    r11 = t33;

    // 0x1420ce3d1: xor r11, r10
    r11 = t34;

    // 0x1420ce3d4: imul r11, rdi
    r11 = t35;

    // 0x1420ce3db: xor r11, r9
    r11 = t36;

    // 0x1420ce3f0: sete cl
    rcx = t37;

    // 0x1420ce3f9: mov r10, rcx
    r10 = v3885;

    // 0x1420ce40a: mov rdx, r8
    rdx = v3002;

    // 0x1420ce40d: xor rdx, rax
    rdx = t38;

    // 0x1420ce410: imul rdx, rax
    rdx = t39;

    // 0x1420ce414: mov rcx, rdx
    rcx = v3916;

    // 0x1420ce417: shr rcx, 0x3c
    rcx = t40;

    // 0x1420ce41b: mov r15, rdx
    r15 = v3916;

    // 0x1420ce41e: shr r15, 0x20
    r15 = t41;

    // 0x1420ce422: shr r15, cl
    r15 = t42;

    // 0x1420ce425: xor r15, rdx
    r15 = t43;

    // 0x1420ce428: imul r15, rax
    r15 = t44;

    // 0x1420ce42c: xor r15, r9
    r15 = t45;

    // 0x1420ce42f: sub r15, r14
    r15 = v3956;

    // 0x1420ce436: mov rax, r15
    rax = v3963;

    // 0x1420ce439: sub rax, r13
    rax = v3982;

    // 0x1420ce446: add rbx, rax
    rbx = t46;

    // 0x1420ce453: mov rdi, r8
    rdi = v3002;

    // 0x1420ce456: xor rdi, rdx
    rdi = t47;

    // 0x1420ce459: imul rdi, rdx
    rdi = t48;

    // 0x1420ce45d: mov rcx, rdi
    rcx = v4013;

    // 0x1420ce460: shr rcx, 0x3c
    rcx = t49;

    // 0x1420ce464: mov rsi, rdi
    rsi = v4013;

    // 0x1420ce467: shr rsi, 0x20
    rsi = t50;

    // 0x1420ce46b: shr rsi, cl
    rsi = t51;

    // 0x1420ce478: mov r11, r8
    r11 = v3002;

    // 0x1420ce47b: xor r11, r9
    r11 = t52;

    // 0x1420ce47e: imul r11, r9
    r11 = t53;

    // 0x1420ce482: mov rcx, r11
    rcx = v4053;

    // 0x1420ce485: shr rcx, 0x3c
    rcx = t54;

    // 0x1420ce489: mov rax, r11
    rax = v4053;

    // 0x1420ce48c: shr rax, 0x20
    rax = t55;

    // 0x1420ce490: shr rax, cl
    rax = t56;

    // 0x1420ce493: xor rsi, rdi
    rsi = t57;

    // 0x1420ce496: imul rsi, rdx
    rsi = t58;

    // 0x1420ce49a: xor rax, r11
    rax = t59;

    // 0x1420ce49d: imul rax, r9
    rax = t60;

    // 0x1420ce4a1: xor rsi, rax
    rsi = t61;

    // 0x1420ce4ae: xor rdx, rsi
    rdx = t62;

    // 0x1420ce4bb: mov rdi, r8
    rdi = v3002;

    // 0x1420ce4be: xor rdi, rsi
    rdi = t63;

    // 0x1420ce4c1: imul rdi, rsi
    rdi = t64;

    // 0x1420ce4c5: mov rcx, rdi
    rcx = v4131;

    // 0x1420ce4c8: shr rcx, 0x3c
    rcx = t65;

    // 0x1420ce4cc: mov r9, rdi
    r9 = v4131;

    // 0x1420ce4cf: shr r9, 0x20
    r9 = t66;

    // 0x1420ce4d3: shr r9, cl
    r9 = t67;

    // 0x1420ce4d6: xor r9, rdi
    r9 = t68;

    // 0x1420ce4d9: imul r9, rsi
    r9 = t69;

    // 0x1420ce4dd: xor r9, rax
    r9 = t70;

    // 0x1420ce4ea: xor rcx, r9
    rcx = t71;

    // 0x1420ce4ed: mov rdi, rbx
    rdi = v3994;

    // 0x1420ce4f8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2820;

    // 0x1420ce50d: add r9, rdi
    r9 = v4189;

    // 0x1420ce51a: sub r14, r9
    r14 = v4238;

    // 0x1420ce51d: mov r11, r9
    r11 = v4230;

    // 0x1420ce524: or rcx, rdx
    rcx = t72;

    // 0x1420ce527: sete dl
    rdx = t73;

    // 0x1420ce534: mov rdi, r8
    rdi = v3002;

    // 0x1420ce537: mov r10, r8
    r10 = v3002;

    // 0x1420ce53e: xor rdi, rsi
    rdi = t74;

    // 0x1420ce541: imul rdi, rsi
    rdi = t75;

    // 0x1420ce545: mov rcx, rdi
    rcx = v4287;

    // 0x1420ce548: shr rcx, 0x3c
    rcx = t76;

    // 0x1420ce54c: mov r9, rdi
    r9 = v4287;

    // 0x1420ce54f: shr r9, 0x20
    r9 = t77;

    // 0x1420ce553: shr r9, cl
    r9 = t78;

    // 0x1420ce556: xor r9, rdi
    r9 = t79;

    // 0x1420ce559: imul r9, rsi
    r9 = t80;

    // 0x1420ce562: xor r9, rax
    r9 = t81;

    // 0x1420ce574: sete dl
    rdx = t82;

    // 0x1420ce577: mov r8, rdx
    r8 = v4360;

    // 0x1420ce588: mov rdi, r10
    rdi = v4267;

    // 0x1420ce58b: xor rdi, rsi
    rdi = t83;

    // 0x1420ce58e: imul rdi, rsi
    rdi = t84;

    // 0x1420ce592: mov rcx, rdi
    rcx = v4377;

    // 0x1420ce595: shr rcx, 0x3c
    rcx = t85;

    // 0x1420ce599: mov rbx, rdi
    rbx = v4377;

    // 0x1420ce59c: shr rbx, 0x20
    rbx = t86;

    // 0x1420ce5a0: shr rbx, cl
    rbx = t87;

    // 0x1420ce5a6: mov rdx, r8
    rdx = v4406;

    // 0x1420ce5ad: xor rbx, rdi
    rbx = t88;

    // 0x1420ce5b0: imul rbx, rsi
    rbx = t89;

    // 0x1420ce5b4: xor rbx, rax
    rbx = t90;

    // 0x1420ce5b7: mov r8, rbx
    r8 = v4437;

    // 0x1420ce5ba: sub r8, r11
    r8 = v4444;

    // 0x1420ce5c1: sub r8, r14
    r8 = v4446;

    // 0x1420ce5ce: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3004;

    // 0x1420ce5d2: mov rdi, rsi
    rdi = v4475;

    // 0x1420ce5d5: xor rdi, r10
    rdi = v4473;

    // 0x1420ce5dc: mov rcx, rdi
    rcx = v4486;

    // 0x1420ce5e3: mov rax, rdi
    rax = v4486;

    // 0x1420ce5f7: add r9, r8
    r9 = t91;

    // 0x1420ce606: add rcx, r11
    rcx = v4248;

    // 0x1420ce613: sub r8, rcx
    r8 = v4550;

    // 0x1420ce627: mov rdx, rsi
    rdx = v4475;

    // 0x1420ce62a: mov r11, rsi
    r11 = v4475;

    // 0x1420ce62d: xor rdx, rdi
    rdx = v4571;

    // 0x1420ce634: mov rcx, rdx
    rcx = v4584;

    // 0x1420ce63b: mov rsi, rdx
    rsi = v4584;

    // 0x1420ce65d: mov r12, r11
    r12 = v4575;

    // 0x1420ce660: xor r12, rdx
    r12 = v4631;

    // 0x1420ce667: mov rcx, r12
    rcx = v4653;

    // 0x1420ce66e: mov rdi, r12
    rdi = v4653;

    // 0x1420ce69c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2820;

    // 0x1420ce6c2: mov rdi, r11
    rdi = v4575;

    // 0x1420ce6c5: xor rdi, rax
    rdi = v4755;

    // 0x1420ce6cc: mov rcx, rdi
    rcx = v4766;

    // 0x1420ce6d3: mov r12, rdi
    r12 = v4766;

    // 0x1420ce708: xor r11, rdi
    r11 = v4839;

    // 0x1420ce70f: mov rcx, r11
    rcx = v4848;

    // 0x1420ce716: mov r12, r11
    r12 = v4848;

    // 0x1420ce730: sub r12, qword ptr [rbp - 0x38]
    r12 = v4897;

    // 0x1420ce734: sub r12, r14
    r12 = v4904;

    // 0x1420ce737: sub r12, r9
    r12 = v4912;

    // 0x1420ce73a: sub r12, r8
    r12 = v4920;

    // 0x1420ce74a: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x1420ce74e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3768;

    // 0x1420ce752: lea r14, [rcx + rax]
    r14 = v4946;

    // 0x1420ce756: add r13, r14
    r13 = v4950;

    // 0x1420ce759: add r13, qword ptr [rbp - 0x58]
    r13 = v4952;

    // 0x1420ce75d: add r13, qword ptr [rbp - 0x40]
    r13 = v4960;

    // 0x1420ce761: add r13, r8
    r13 = v4968;

    // 0x1420ce775: add r13, rdx
    r13 = v4990;

    // 0x1420ce782: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2820;

    // 0x1420ce7ad: or rdi, qword ptr [rbp - 0x90]
    rdi = v2885;

    // 0x1420ce7b4: or r10, qword ptr [rbp - 0x48]
    r10 = v4729;

    // 0x1420ce7b8: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x1420ce7c0: or rdi, qword ptr [rbp - 0x10]
    rdi = v5046;

    // 0x1420ce7c4: or rdi, r10
    rdi = v5073;

    // 0x1420ce7c7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2976;

    // 0x1420ce7ce: mov r9, rcx
    r9 = v5087;

    // 0x1420ce7d1: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2805;

    // 0x1420ce7d8: sub r9, r11
    r9 = t92;

    // 0x1420ce7db: imul r9, rdi
    r9 = v5093;

    // 0x1420ce7df: add r9, r11
    r9 = t93;

    // 0x1420ce7e2: mov rax, qword ptr [rbp - 0x60]
    rax = v3002;

    // 0x1420ce7e6: sub r11, rax
    r11 = t94;

    // 0x1420ce7e9: imul r11, rdi
    r11 = v5115;

    // 0x1420ce7ed: add r11, rax
    r11 = t95;

    // 0x1420ce7fa: sub rax, rcx
    rax = t96;

    // 0x1420ce7fd: imul rax, rdi
    rax = v5157;

    // 0x1420ce801: add rax, rcx
    rax = t97;

    // 0x1420ce80c: mov r11, qword ptr [rbp - 0x28]
    r11 = v3004;

    // 0x1420ce810: sub r11, rcx
    r11 = t98;

    // 0x1420ce813: imul r11, rdi
    r11 = v5190;

    // 0x1420ce817: add r11, rcx
    r11 = t99;

    // 0x1420ce822: mov r11, qword ptr [rbp - 0x80]
    r11 = v3006;

    // 0x1420ce826: sub r11, rsi
    r11 = t100;

    // 0x1420ce833: add r9, r11
    r9 = t101;

    // 0x1420ce836: imul r9, rdi
    r9 = v5233;

    // 0x1420ce847: add rdi, r9
    rdi = t102;

    // 0x1420ce869: sub r11, qword ptr [rbp - 0x20]
    r11 = v5292;

    // 0x1420ce86d: mov rax, qword ptr [rbp - 0x78]
    rax = v3748;

    // 0x1420ce875: sub r15, r11
    r15 = v3963;

    // 0x1420ce882: add rdi, r15
    rdi = t103;

    // 0x1420ce885: mov r8, qword ptr [rbp - 0x68]
    r8 = v3885;

    // 0x1420ce88d: or r8, rax
    r8 = v5302;

    // 0x1420ce890: mov r9, qword ptr [rbp - 0x30]
    r9 = v2792;

    // 0x1420ce897: add r9, rbx
    r9 = t104;

    // 0x1420ce89e: sub r9, rsi
    r9 = v5349;

    // 0x1420ce8a1: mov rbx, r9
    rbx = v5361;

    // 0x1420ce8ae: add r9, rbx
    r9 = t105;

    // 0x1420ce8b1: add rsi, rdx
    rsi = v5019;

    // 0x1420ce8c1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4406;

    // 0x1420ce8c9: add rdx, r9
    rdx = v5391;

    // 0x1420ce8d4: mov r9, qword ptr [rbp - 0x98]
    r9 = v2989;

    // 0x1420ce8de: add r14, r11
    r14 = v5426;

    // 0x1420ce8ee: add rdx, rdi
    rdx = v5444;

    // 0x1420ce91f: add rdx, r8
    rdx = v5483;

    // 0x1420ce927: sub r8, rdx
    r8 = v5479;

    // 0x1420ce934: add rcx, r8
    rcx = v5505;

    // 0x1420ce942: sub r8, rcx
    r8 = v5497;

    // 0x1420ce94f: add rsi, r8
    rsi = v5535;

    // 0x1420ce956: add rax, r9
    rax = v5424;

    // 0x1420ce959: add rax, rdx
    rax = v5549;

    // 0x1420ce95c: add rax, rcx
    rax = v5557;

    // 0x1420ce95f: add rax, rsi
    rax = v5565;

    // 0x1420ce979: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5405;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5452;

    // 0x14038d534: mov rsp, r12
    rsp = v5060;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t106;
    zmm0 = t107;
    zmm0 = t108;
    zmm0 = t109;
    zmm0 = t110;
    zmm0 = t111;
    zmm0 = t112;
    zmm0 = t113;
    zmm0 = t114;
    zmm0 = t115;

    // 0x14038d56b: mov r12, rsp
    r12 = v6419;

    // 0x1420cdffc: mov rbp, rsp
    rbp = v6511;

    // 0x1420ce006: mov rax, qword ptr [r12]
    rax = v6451;

    // 0x1420ce00e: mov rax, qword ptr [r12 + 8]
    rax = v5127;

    // 0x1420ce022: mov r11, qword ptr [r12 + 0x198]
    r11 = v6472;

    // 0x1420ce08b: mov rsi, rdi
    rsi = v6650;

    // 0x1420ce09e: imul r9, rdx
    r9 = v6670;

    // 0x1420ce0c2: mov rsi, qword ptr [r12 + 0x30]
    rsi = v5105;

    // 0x1420ce0dd: mov r8, qword ptr [r12 + 0xe8]
    r8 = v5169;

    // 0x1420ce0e5: mov r15, qword ptr [r12 + 0xf0]
    r15 = v5202;

    // 0x1420ce0ed: mov r14, qword ptr [r12 + 0x170]
    r14 = v5255;

    // 0x1420ce114: mov rax, rdi
    rax = v6650;

    // 0x1420ce127: imul r9, rdx
    r9 = v6794;

    // 0x1420ce152: imul r9, rdx
    r9 = v6852;

    // 0x1420ce183: mov r10, r15
    r10 = v6745;

    // 0x1420ce186: xor r10, r9
    r10 = t116;

    // 0x1420ce189: imul r10, r9
    r10 = t117;

    // 0x1420ce18d: mov rcx, r10
    rcx = v6918;

    // 0x1420ce190: shr rcx, 0x3c
    rcx = t118;

    // 0x1420ce194: mov rdi, r10
    rdi = v6918;

    // 0x1420ce197: shr rdi, 0x20
    rdi = t119;

    // 0x1420ce19b: shr rdi, cl
    rdi = t120;

    // 0x1420ce1a8: mov rbx, r15
    rbx = v6745;

    // 0x1420ce1ab: xor rbx, r11
    rbx = t121;

    // 0x1420ce1ae: imul rbx, r11
    rbx = t122;

    // 0x1420ce1b2: mov rcx, rbx
    rcx = v6958;

    // 0x1420ce1b5: shr rcx, 0x3c
    rcx = t123;

    // 0x1420ce1b9: mov r13, rbx
    r13 = v6958;

    // 0x1420ce1bc: shr r13, 0x20
    r13 = t124;

    // 0x1420ce1c0: shr r13, cl
    r13 = t125;

    // 0x1420ce1c3: xor rdi, r10
    rdi = t126;

    // 0x1420ce1c6: imul rdi, r9
    rdi = t127;

    // 0x1420ce1ca: xor r13, rbx
    r13 = t128;

    // 0x1420ce1cd: imul r13, r11
    r13 = t129;

    // 0x1420ce1d1: xor r13, rdi
    r13 = t130;

    // 0x1420ce1de: add r9, r13
    r9 = t131;

    // 0x1420ce1eb: mov r11, r15
    r11 = v6745;

    // 0x1420ce1ee: xor r11, r10
    r11 = t132;

    // 0x1420ce1f1: imul r11, r10
    r11 = t133;

    // 0x1420ce1f5: mov rcx, r11
    rcx = v7037;

    // 0x1420ce1f8: shr rcx, 0x3c
    rcx = t134;

    // 0x1420ce1fc: mov rbx, r11
    rbx = v7037;

    // 0x1420ce1ff: shr rbx, 0x20
    rbx = t135;

    // 0x1420ce203: shr rbx, cl
    rbx = t136;

    // 0x1420ce206: xor rbx, r11
    rbx = t137;

    // 0x1420ce209: imul rbx, r10
    rbx = t138;

    // 0x1420ce20d: xor rbx, rdi
    rbx = t139;

    // 0x1420ce21a: xor r10, rbx
    r10 = t140;

    // 0x1420ce227: mov rbx, r15
    rbx = v6745;

    // 0x1420ce22e: xor rbx, r11
    rbx = t141;

    // 0x1420ce231: imul rbx, r11
    rbx = t142;

    // 0x1420ce235: mov rcx, rbx
    rcx = v7115;

    // 0x1420ce238: shr rcx, 0x3c
    rcx = t143;

    // 0x1420ce23c: mov r13, rbx
    r13 = v7115;

    // 0x1420ce23f: shr r13, 0x20
    r13 = t144;

    // 0x1420ce243: shr r13, cl
    r13 = t145;

    // 0x1420ce246: xor r13, rbx
    r13 = t146;

    // 0x1420ce249: imul r13, r11
    r13 = t147;

    // 0x1420ce24d: xor r13, rdi
    r13 = t148;

    // 0x1420ce25a: xor rcx, r13
    rcx = t149;

    // 0x1420ce25f: or rcx, r10
    rcx = t150;

    // 0x1420ce262: sete bl
    rbx = t151;

    // 0x1420ce26f: mov r11, r15
    r11 = v6745;

    // 0x1420ce272: xor r11, r10
    r11 = t152;

    // 0x1420ce275: imul r11, r10
    r11 = t153;

    // 0x1420ce279: mov rcx, r11
    rcx = v7198;

    // 0x1420ce27c: shr rcx, 0x3c
    rcx = t154;

    // 0x1420ce280: mov r13, r11
    r13 = v7198;

    // 0x1420ce283: shr r13, 0x20
    r13 = t155;

    // 0x1420ce287: shr r13, cl
    r13 = t156;

    // 0x1420ce298: xor r13, r11
    r13 = t157;

    // 0x1420ce29b: imul r13, r10
    r13 = t158;

    // 0x1420ce29f: xor r13, rdi
    r13 = t159;

    // 0x1420ce2b4: sete cl
    rcx = t160;

    // 0x1420ce2b7: and ecx, ebx
    rcx = t161;

    // 0x1420ce2b9: imul rcx, r9
    rcx = t162;

    // 0x1420ce2bd: mov r15, rcx
    r15 = v7276;

    // 0x1420ce2cc: mov r14, qword ptr [rbp - 0x18]
    r14 = v6561;

    // 0x1420ce2e1: mov r11, r8
    r11 = v6743;

    // 0x1420ce2e4: xor r11, r10
    r11 = t163;

    // 0x1420ce2e7: imul r11, r10
    r11 = t164;

    // 0x1420ce2eb: mov rcx, r11
    rcx = v7314;

    // 0x1420ce2ee: shr rcx, 0x3c
    rcx = t165;

    // 0x1420ce2f2: mov rdi, r11
    rdi = v7314;

    // 0x1420ce2f5: shr rdi, 0x20
    rdi = t166;

    // 0x1420ce2f9: shr rdi, cl
    rdi = t167;

    // 0x1420ce306: mov r13, r8
    r13 = v6743;

    // 0x1420ce309: xor r13, rbx
    r13 = t168;

    // 0x1420ce30c: imul r13, rbx
    r13 = t169;

    // 0x1420ce310: mov rcx, r13
    rcx = v7354;

    // 0x1420ce313: shr rcx, 0x3c
    rcx = t170;

    // 0x1420ce317: mov r9, r13
    r9 = v7354;

    // 0x1420ce31a: shr r9, 0x20
    r9 = t171;

    // 0x1420ce31e: shr r9, cl
    r9 = t172;

    // 0x1420ce321: xor rdi, r11
    rdi = t173;

    // 0x1420ce324: imul rdi, r10
    rdi = t174;

    // 0x1420ce328: xor r9, r13
    r9 = t175;

    // 0x1420ce32b: imul r9, rbx
    r9 = t176;

    // 0x1420ce32f: xor rdi, r9
    rdi = t177;

    // 0x1420ce33c: xor r10, rdi
    r10 = t178;

    // 0x1420ce349: mov r11, r8
    r11 = v6743;

    // 0x1420ce34c: xor r11, rdi
    r11 = t179;

    // 0x1420ce34f: imul r11, rdi
    r11 = t180;

    // 0x1420ce353: mov rcx, r11
    rcx = v7432;

    // 0x1420ce356: shr rcx, 0x3c
    rcx = t181;

    // 0x1420ce35a: mov rbx, r11
    rbx = v7432;

    // 0x1420ce35d: shr rbx, 0x20
    rbx = t182;

    // 0x1420ce361: shr rbx, cl
    rbx = t183;

    // 0x1420ce364: xor rbx, r11
    rbx = t184;

    // 0x1420ce367: imul rbx, rdi
    rbx = t185;

    // 0x1420ce36b: xor rbx, r9
    rbx = t186;

    // 0x1420ce378: xor rcx, rbx
    rcx = t187;

    // 0x1420ce38e: mov r14, r15
    r14 = v7280;

    // 0x1420ce391: sub r13, r15
    r13 = t188;

    // 0x1420ce394: imul r13, rdi
    r13 = v7512;

    // 0x1420ce398: or rcx, r10
    rcx = t189;

    // 0x1420ce39b: sete bl
    rbx = t190;

    // 0x1420ce3a8: mov r10, r8
    r10 = v6743;

    // 0x1420ce3ab: xor r10, rdi
    r10 = t191;

    // 0x1420ce3ae: imul r10, rdi
    r10 = t192;

    // 0x1420ce3b2: mov rcx, r10
    rcx = v7544;

    // 0x1420ce3b5: shr rcx, 0x3c
    rcx = t193;

    // 0x1420ce3b9: mov r11, r10
    r11 = v7544;

    // 0x1420ce3bc: shr r11, 0x20
    r11 = t194;

    // 0x1420ce3c0: shr r11, cl
    r11 = t195;

    // 0x1420ce3d1: xor r11, r10
    r11 = t196;

    // 0x1420ce3d4: imul r11, rdi
    r11 = t197;

    // 0x1420ce3d8: and sil, bl
    rsi = t198;

    // 0x1420ce3db: xor r11, r9
    r11 = t199;

    // 0x1420ce3f0: sete cl
    rcx = t200;

    // 0x1420ce3f3: movzx eax, sil
    rax = t201;

    // 0x1420ce3f7: and ecx, eax
    rcx = t202;

    // 0x1420ce3f9: mov r10, rcx
    r10 = v7630;

    // 0x1420ce40a: mov rdx, r8
    rdx = v6743;

    // 0x1420ce40d: xor rdx, rax
    rdx = t203;

    // 0x1420ce410: imul rdx, rax
    rdx = t204;

    // 0x1420ce414: mov rcx, rdx
    rcx = v7661;

    // 0x1420ce417: shr rcx, 0x3c
    rcx = t205;

    // 0x1420ce41b: mov r15, rdx
    r15 = v7661;

    // 0x1420ce41e: shr r15, 0x20
    r15 = t206;

    // 0x1420ce422: shr r15, cl
    r15 = t207;

    // 0x1420ce425: xor r15, rdx
    r15 = t208;

    // 0x1420ce428: imul r15, rax
    r15 = t209;

    // 0x1420ce42c: xor r15, r9
    r15 = t210;

    // 0x1420ce42f: sub r15, r14
    r15 = t211;

    // 0x1420ce436: mov rax, r15
    rax = v7708;

    // 0x1420ce439: sub rax, r13
    rax = t212;

    // 0x1420ce446: add rbx, rax
    rbx = t213;

    // 0x1420ce453: mov rdi, r8
    rdi = v6743;

    // 0x1420ce456: xor rdi, rdx
    rdi = t214;

    // 0x1420ce459: imul rdi, rdx
    rdi = t215;

    // 0x1420ce45d: mov rcx, rdi
    rcx = v7758;

    // 0x1420ce460: shr rcx, 0x3c
    rcx = t216;

    // 0x1420ce464: mov rsi, rdi
    rsi = v7758;

    // 0x1420ce467: shr rsi, 0x20
    rsi = t217;

    // 0x1420ce46b: shr rsi, cl
    rsi = t218;

    // 0x1420ce478: mov r11, r8
    r11 = v6743;

    // 0x1420ce47b: xor r11, r9
    r11 = t219;

    // 0x1420ce47e: imul r11, r9
    r11 = t220;

    // 0x1420ce482: mov rcx, r11
    rcx = v7798;

    // 0x1420ce485: shr rcx, 0x3c
    rcx = t221;

    // 0x1420ce489: mov rax, r11
    rax = v7798;

    // 0x1420ce48c: shr rax, 0x20
    rax = t222;

    // 0x1420ce490: shr rax, cl
    rax = t223;

    // 0x1420ce493: xor rsi, rdi
    rsi = t224;

    // 0x1420ce496: imul rsi, rdx
    rsi = t225;

    // 0x1420ce49a: xor rax, r11
    rax = t226;

    // 0x1420ce49d: imul rax, r9
    rax = t227;

    // 0x1420ce4a1: xor rsi, rax
    rsi = t228;

    // 0x1420ce4ae: xor rdx, rsi
    rdx = t229;

    // 0x1420ce4bb: mov rdi, r8
    rdi = v6743;

    // 0x1420ce4be: xor rdi, rsi
    rdi = t230;

    // 0x1420ce4c1: imul rdi, rsi
    rdi = t231;

    // 0x1420ce4c5: mov rcx, rdi
    rcx = v7876;

    // 0x1420ce4c8: shr rcx, 0x3c
    rcx = t232;

    // 0x1420ce4cc: mov r9, rdi
    r9 = v7876;

    // 0x1420ce4cf: shr r9, 0x20
    r9 = t233;

    // 0x1420ce4d3: shr r9, cl
    r9 = t234;

    // 0x1420ce4d6: xor r9, rdi
    r9 = t235;

    // 0x1420ce4d9: imul r9, rsi
    r9 = t236;

    // 0x1420ce4dd: xor r9, rax
    r9 = t237;

    // 0x1420ce4ea: xor rcx, r9
    rcx = t238;

    // 0x1420ce4ed: mov rdi, rbx
    rdi = v7739;

    // 0x1420ce4f0: imul rdi, r10
    rdi = t239;

    // 0x1420ce4f8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6561;

    // 0x1420ce509: lea r9, [r14 + r13]
    r9 = t240;

    // 0x1420ce50d: add r9, rdi
    r9 = t241;

    // 0x1420ce51a: sub r14, r9
    r14 = t242;

    // 0x1420ce51d: mov r11, r9
    r11 = v7975;

    // 0x1420ce520: imul r14, rsi
    r14 = v7985;

    // 0x1420ce524: or rcx, rdx
    rcx = t243;

    // 0x1420ce527: sete dl
    rdx = t244;

    // 0x1420ce534: mov rdi, r8
    rdi = v6743;

    // 0x1420ce537: mov r10, r8
    r10 = v6743;

    // 0x1420ce53e: xor rdi, rsi
    rdi = t245;

    // 0x1420ce541: imul rdi, rsi
    rdi = t246;

    // 0x1420ce545: mov rcx, rdi
    rcx = v8032;

    // 0x1420ce548: shr rcx, 0x3c
    rcx = t247;

    // 0x1420ce54c: mov r9, rdi
    r9 = v8032;

    // 0x1420ce54f: shr r9, 0x20
    r9 = t248;

    // 0x1420ce553: shr r9, cl
    r9 = t249;

    // 0x1420ce556: xor r9, rdi
    r9 = t250;

    // 0x1420ce559: imul r9, rsi
    r9 = t251;

    // 0x1420ce55f: and sil, dl
    rsi = t252;

    // 0x1420ce562: xor r9, rax
    r9 = t253;

    // 0x1420ce574: sete dl
    rdx = t254;

    // 0x1420ce577: mov r8, rdx
    r8 = v8105;

    // 0x1420ce57a: movzx edx, sil
    rdx = t255;

    // 0x1420ce588: mov rdi, r10
    rdi = v8012;

    // 0x1420ce58b: xor rdi, rsi
    rdi = t256;

    // 0x1420ce58e: imul rdi, rsi
    rdi = t257;

    // 0x1420ce592: mov rcx, rdi
    rcx = v8124;

    // 0x1420ce595: shr rcx, 0x3c
    rcx = t258;

    // 0x1420ce599: mov rbx, rdi
    rbx = v8124;

    // 0x1420ce59c: shr rbx, 0x20
    rbx = t259;

    // 0x1420ce5a0: shr rbx, cl
    rbx = t260;

    // 0x1420ce5a3: and r8d, edx
    r8 = t261;

    // 0x1420ce5a6: mov rdx, r8
    rdx = v8154;

    // 0x1420ce5ad: xor rbx, rdi
    rbx = t262;

    // 0x1420ce5b0: imul rbx, rsi
    rbx = t263;

    // 0x1420ce5b4: xor rbx, rax
    rbx = t264;

    // 0x1420ce5b7: mov r8, rbx
    r8 = v8185;

    // 0x1420ce5ba: sub r8, r11
    r8 = t265;

    // 0x1420ce5c1: sub r8, r14
    r8 = t266;

    // 0x1420ce5ce: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6745;

    // 0x1420ce5d2: mov rdi, rsi
    rdi = v8223;

    // 0x1420ce5d5: xor rdi, r10
    rdi = t267;

    // 0x1420ce5d8: imul rdi, r10
    rdi = t268;

    // 0x1420ce5dc: mov rcx, rdi
    rcx = v8234;

    // 0x1420ce5df: shr rcx, 0x3c
    rcx = t269;

    // 0x1420ce5e3: mov rax, rdi
    rax = v8234;

    // 0x1420ce5e6: shr rax, 0x20
    rax = t270;

    // 0x1420ce5ea: shr rax, cl
    rax = t271;

    // 0x1420ce5f7: add r9, r8
    r9 = t272;

    // 0x1420ce5fa: imul r9, rdx
    r9 = t273;

    // 0x1420ce5fe: lea rcx, [r14 + r9]
    rcx = t274;

    // 0x1420ce606: add rcx, r11
    rcx = t275;

    // 0x1420ce613: sub r8, rcx
    r8 = t276;

    // 0x1420ce616: xor rax, rdi
    rax = t277;

    // 0x1420ce619: imul rax, r10
    rax = t278;

    // 0x1420ce627: mov rdx, rsi
    rdx = v8223;

    // 0x1420ce62a: mov r11, rsi
    r11 = v8223;

    // 0x1420ce62d: xor rdx, rdi
    rdx = t279;

    // 0x1420ce630: imul rdx, rdi
    rdx = t280;

    // 0x1420ce634: mov rcx, rdx
    rcx = v8332;

    // 0x1420ce637: shr rcx, 0x3c
    rcx = t281;

    // 0x1420ce63b: mov rsi, rdx
    rsi = v8332;

    // 0x1420ce63e: shr rsi, 0x20
    rsi = t282;

    // 0x1420ce642: shr rsi, cl
    rsi = t283;

    // 0x1420ce645: xor rsi, rdx
    rsi = t284;

    // 0x1420ce648: imul rsi, rdi
    rsi = t285;

    // 0x1420ce64c: xor rax, rsi
    rax = t286;

    // 0x1420ce65d: mov r12, r11
    r12 = v8323;

    // 0x1420ce660: xor r12, rdx
    r12 = t287;

    // 0x1420ce663: imul r12, rdx
    r12 = t288;

    // 0x1420ce667: mov rcx, r12
    rcx = v8401;

    // 0x1420ce66a: shr rcx, 0x3c
    rcx = t289;

    // 0x1420ce66e: mov rdi, r12
    rdi = v8401;

    // 0x1420ce671: shr rdi, 0x20
    rdi = t290;

    // 0x1420ce675: shr rdi, cl
    rdi = t291;

    // 0x1420ce682: xor rcx, rax
    rcx = t292;

    // 0x1420ce685: xor rdi, r12
    rdi = t293;

    // 0x1420ce688: imul rdi, rdx
    rdi = t294;

    // 0x1420ce68c: xor rdi, rsi
    rdi = t295;

    // 0x1420ce699: xor rax, rdi
    rax = t296;

    // 0x1420ce69c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6561;

    // 0x1420ce6ae: imul r8, rdx
    r8 = v8300;

    // 0x1420ce6b2: or rax, rcx
    rax = t297;

    // 0x1420ce6b5: sete dl
    rdx = t298;

    // 0x1420ce6c2: mov rdi, r11
    rdi = v8323;

    // 0x1420ce6c5: xor rdi, rax
    rdi = t299;

    // 0x1420ce6c8: imul rdi, rax
    rdi = t300;

    // 0x1420ce6cc: mov rcx, rdi
    rcx = v8514;

    // 0x1420ce6cf: shr rcx, 0x3c
    rcx = t301;

    // 0x1420ce6d3: mov r12, rdi
    r12 = v8514;

    // 0x1420ce6d6: shr r12, 0x20
    r12 = t302;

    // 0x1420ce6da: shr r12, cl
    r12 = t303;

    // 0x1420ce6dd: xor r12, rdi
    r12 = t304;

    // 0x1420ce6e0: imul r12, rax
    r12 = t305;

    // 0x1420ce6e4: and dl, r10b
    rdx = t306;

    // 0x1420ce6e7: xor r12, rsi
    r12 = t307;

    // 0x1420ce6fa: sete r10b
    r10 = t308;

    // 0x1420ce708: xor r11, rdi
    r11 = t309;

    // 0x1420ce70b: imul r11, rdi
    r11 = t310;

    // 0x1420ce70f: mov rcx, r11
    rcx = v8596;

    // 0x1420ce712: shr rcx, 0x3c
    rcx = t311;

    // 0x1420ce716: mov r12, r11
    r12 = v8596;

    // 0x1420ce719: shr r12, 0x20
    r12 = t312;

    // 0x1420ce71d: shr r12, cl
    r12 = t313;

    // 0x1420ce720: movzx ecx, dl
    rcx = t314;

    // 0x1420ce723: and r10d, ecx
    r10 = t315;

    // 0x1420ce726: xor r12, r11
    r12 = t316;

    // 0x1420ce729: imul r12, rdi
    r12 = t317;

    // 0x1420ce72d: xor r12, rsi
    r12 = t318;

    // 0x1420ce730: sub r12, qword ptr [rbp - 0x38]
    r12 = t319;

    // 0x1420ce734: sub r12, r14
    r12 = t320;

    // 0x1420ce737: sub r12, r9
    r12 = t321;

    // 0x1420ce73a: sub r12, r8
    r12 = t322;

    // 0x1420ce747: add rdx, r12
    rdx = t323;

    // 0x1420ce74a: mov rax, qword ptr [rbp - 0x30]
    rax = v6533;

    // 0x1420ce74e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7510;

    // 0x1420ce752: lea r14, [rcx + rax]
    r14 = t324;

    // 0x1420ce756: add r13, r14
    r13 = t325;

    // 0x1420ce759: add r13, qword ptr [rbp - 0x58]
    r13 = t326;

    // 0x1420ce75d: add r13, qword ptr [rbp - 0x40]
    r13 = t327;

    // 0x1420ce761: add r13, r8
    r13 = t328;

    // 0x1420ce764: imul rdx, r10
    rdx = t329;

    // 0x1420ce772: add r13, rax
    r13 = t330;

    // 0x1420ce775: add r13, rdx
    r13 = t331;

    // 0x1420ce782: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6561;

    // 0x1420ce7ad: or rdi, qword ptr [rbp - 0x90]
    rdi = v6626;

    // 0x1420ce7b4: or r10, qword ptr [rbp - 0x48]
    r10 = t332;

    // 0x1420ce7b8: mov r12, qword ptr [rbp - 0x50]
    r12 = v6428;

    // 0x1420ce7c0: or rdi, qword ptr [rbp - 0x10]
    rdi = v8154;

    // 0x1420ce7c4: or rdi, r10
    rdi = t333;

    // 0x1420ce7c7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6717;

    // 0x1420ce7ce: mov r9, rcx
    r9 = v8838;

    // 0x1420ce7d1: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6546;

    // 0x1420ce7d8: sub r9, r11
    r9 = t334;

    // 0x1420ce7db: imul r9, rdi
    r9 = t335;

    // 0x1420ce7df: add r9, r11
    r9 = t336;

    // 0x1420ce7e2: mov rax, qword ptr [rbp - 0x60]
    rax = v6743;

    // 0x1420ce7e6: sub r11, rax
    r11 = t337;

    // 0x1420ce7e9: imul r11, rdi
    r11 = t338;

    // 0x1420ce7ed: add r11, rax
    r11 = t339;

    // 0x1420ce7fa: sub rax, rcx
    rax = t340;

    // 0x1420ce7fd: imul rax, rdi
    rax = t341;

    // 0x1420ce801: add rax, rcx
    rax = t342;

    // 0x1420ce80c: mov r11, qword ptr [rbp - 0x28]
    r11 = v6745;

    // 0x1420ce810: sub r11, rcx
    r11 = t343;

    // 0x1420ce813: imul r11, rdi
    r11 = t344;

    // 0x1420ce817: add r11, rcx
    r11 = t345;

    // 0x1420ce822: mov r11, qword ptr [rbp - 0x80]
    r11 = v6747;

    // 0x1420ce826: sub r11, rsi
    r11 = t346;

    // 0x1420ce833: add r9, r11
    r9 = t347;

    // 0x1420ce836: imul r9, rdi
    r9 = t348;

    // 0x1420ce847: add rdi, r9
    rdi = t349;

    // 0x1420ce869: sub r11, qword ptr [rbp - 0x20]
    r11 = t350;

    // 0x1420ce86d: mov rax, qword ptr [rbp - 0x78]
    rax = v7490;

    // 0x1420ce871: imul r11, rax
    r11 = v9045;

    // 0x1420ce875: sub r15, r11
    r15 = t351;

    // 0x1420ce882: add rdi, r15
    rdi = t352;

    // 0x1420ce885: mov r8, qword ptr [rbp - 0x68]
    r8 = v7630;

    // 0x1420ce889: imul rdi, r8
    rdi = t353;

    // 0x1420ce88d: or r8, rax
    r8 = t354;

    // 0x1420ce890: mov r9, qword ptr [rbp - 0x30]
    r9 = v6533;

    // 0x1420ce897: add r9, rbx
    r9 = t355;

    // 0x1420ce89a: imul rsi, r8
    rsi = t356;

    // 0x1420ce89e: sub r9, rsi
    r9 = t357;

    // 0x1420ce8a1: mov rbx, r9
    rbx = v9112;

    // 0x1420ce8ae: add r9, rbx
    r9 = t358;

    // 0x1420ce8b1: add rsi, rdx
    rsi = t359;

    // 0x1420ce8be: add rdx, rsi
    rdx = t360;

    // 0x1420ce8c1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8154;

    // 0x1420ce8c5: imul r9, rsi
    r9 = t361;

    // 0x1420ce8c9: add rdx, r9
    rdx = t362;

    // 0x1420ce8d4: mov r9, qword ptr [rbp - 0x98]
    r9 = v6730;

    // 0x1420ce8db: add r14, r9
    r14 = t363;

    // 0x1420ce8de: add r14, r11
    r14 = t364;

    // 0x1420ce8eb: add rdx, r14
    rdx = t365;

    // 0x1420ce8ee: add rdx, rdi
    rdx = t366;

    // 0x1420ce903: imul rax, r8
    rax = t367;

    // 0x1420ce911: imul r8, rcx
    r8 = t368;

    // 0x1420ce91f: add rdx, r8
    rdx = t369;

    // 0x1420ce922: imul rdx, qword ptr [rbp - 0x70]
    rdx = v9236;

    // 0x1420ce927: sub r8, rdx
    r8 = t370;

    // 0x1420ce934: add rcx, r8
    rcx = t371;

    // 0x1420ce937: add rcx, 0xc50ba
    rcx = t372;

    // 0x1420ce93e: imul rcx, rsi
    rcx = t373;

    // 0x1420ce942: sub r8, rcx
    r8 = t374;

    // 0x1420ce94f: add rsi, r8
    rsi = t375;

    // 0x1420ce952: imul rsi, r10
    rsi = t376;

    // 0x1420ce956: add rax, r9
    rax = t377;

    // 0x1420ce959: add rax, rdx
    rax = t378;

    // 0x1420ce95c: add rax, rcx
    rax = t379;

    // 0x1420ce95f: add rax, rsi
    rax = t380;

    // 0x1420ce96c: add rcx, rax
    rcx = t381;

    // 0x1420ce96f: add rcx, r13
    rcx = t382;

    // 0x1420ce979: pop rbp
    rbp = v5607;

    // 0x1403c1655: mov rsp, r12
    rsp = v8811;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8878;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8856;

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
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8920;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8953;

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
    rdx = v9006;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c1665: ret
    rsp = 0x7fff001ff040;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t390;
    *(uint8_t*)0x7fff001fee76 = t391;
    *(uint8_t*)0x7fff001fee75 = t392;
    *(uint8_t*)0x7fff001fee74 = t393;
    *(uint8_t*)0x7fff001fee73 = t394;
    *(uint8_t*)0x7fff001fee72 = t395;
    *(uint8_t*)0x7fff001fee71 = t396;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t397;
    *(uint8_t*)0x7fff001fee96 = t398;
    *(uint8_t*)0x7fff001fee95 = t399;
    *(uint8_t*)0x7fff001fee94 = t400;
    *(uint8_t*)0x7fff001fee93 = t401;
    *(uint8_t*)0x7fff001fee92 = t402;
    *(uint8_t*)0x7fff001fee91 = t403;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t404;
    *(uint8_t*)0x7fff001feece = t405;
    *(uint8_t*)0x7fff001feecd = t406;
    *(uint8_t*)0x7fff001feecc = t407;
    *(uint8_t*)0x7fff001feecb = t408;
    *(uint8_t*)0x7fff001feeca = t409;
    *(uint8_t*)0x7fff001feec9 = t410;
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
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t418;
    *(uint8_t*)0x7fff001fef2e = t419;
    *(uint8_t*)0x7fff001fef2d = t420;
    *(uint8_t*)0x7fff001fef2c = t421;
    *(uint8_t*)0x7fff001fef2b = t422;
    *(uint8_t*)0x7fff001fef2a = t423;
    *(uint8_t*)0x7fff001fef29 = t424;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t425;
    *(uint8_t*)0x7fff001fef3e = t426;
    *(uint8_t*)0x7fff001fef3d = t427;
    *(uint8_t*)0x7fff001fef3c = t428;
    *(uint8_t*)0x7fff001fef3b = t429;
    *(uint8_t*)0x7fff001fef3a = t430;
    *(uint8_t*)0x7fff001fef39 = t431;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t432;
    *(uint8_t*)0x7fff001fef46 = t433;
    *(uint8_t*)0x7fff001fef45 = t434;
    *(uint8_t*)0x7fff001fef44 = t435;
    *(uint8_t*)0x7fff001fef43 = t436;
    *(uint8_t*)0x7fff001fef42 = t437;
    *(uint8_t*)0x7fff001fef41 = t438;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t439;
    *(uint8_t*)0x7fff001fef66 = t440;
    *(uint8_t*)0x7fff001fef65 = t441;
    *(uint8_t*)0x7fff001fef64 = t442;
    *(uint8_t*)0x7fff001fef63 = t443;
    *(uint8_t*)0x7fff001fef62 = t444;
    *(uint8_t*)0x7fff001fef61 = t445;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t446;
    *(uint8_t*)0x7fff001fef96 = t447;
    *(uint8_t*)0x7fff001fef95 = t448;
    *(uint8_t*)0x7fff001fef94 = t449;
    *(uint8_t*)0x7fff001fef93 = t450;
    *(uint8_t*)0x7fff001fef92 = t451;
    *(uint8_t*)0x7fff001fef91 = t452;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t453;
    *(uint8_t*)0x7fff001fef9e = t454;
    *(uint8_t*)0x7fff001fef9d = t455;
    *(uint8_t*)0x7fff001fef9c = t456;
    *(uint8_t*)0x7fff001fef9b = t457;
    *(uint8_t*)0x7fff001fef9a = t458;
    *(uint8_t*)0x7fff001fef99 = t459;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t460;
    *(uint8_t*)0x7fff001fefb6 = t461;
    *(uint8_t*)0x7fff001fefb5 = t462;
    *(uint8_t*)0x7fff001fefb4 = t463;
    *(uint8_t*)0x7fff001fefb3 = t464;
    *(uint8_t*)0x7fff001fefb2 = t465;
    *(uint8_t*)0x7fff001fefb1 = t466;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140392ca9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421a3e3e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421a3e4f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420cdffb: push rbp
    *(uint8_t*)0x7fff001fee37 = t439;
    *(uint8_t*)0x7fff001fee36 = t440;
    *(uint8_t*)0x7fff001fee35 = t441;
    *(uint8_t*)0x7fff001fee34 = t442;
    *(uint8_t*)0x7fff001fee33 = t443;
    *(uint8_t*)0x7fff001fee32 = t444;
    *(uint8_t*)0x7fff001fee31 = t445;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420ce00a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1420ce013: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t467;
    *(uint8_t*)0x7fff001fed96 = t468;
    *(uint8_t*)0x7fff001fed95 = t469;
    *(uint8_t*)0x7fff001fed94 = t470;
    *(uint8_t*)0x7fff001fed93 = t471;
    *(uint8_t*)0x7fff001fed92 = t472;
    *(uint8_t*)0x7fff001fed91 = t473;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1420ce041: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x9a9a31dc43a06022;

    // 0x1420ce056: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xdb93c54934aa869e;

    // 0x1420ce05d: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1420ce06a: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xdb93c54934aa869d;

    // 0x1420ce075: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2885;

    // 0x1420ce0c7: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t474;
    *(uint8_t*)0x7fff001fedae = t475;
    *(uint8_t*)0x7fff001fedad = t476;
    *(uint8_t*)0x7fff001fedac = t477;
    *(uint8_t*)0x7fff001fedab = t478;
    *(uint8_t*)0x7fff001fedaa = t479;
    *(uint8_t*)0x7fff001feda9 = t480;
    *(uint64_t*)0x7fff001feda8 = v2976;

    // 0x1420ce0d6: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2989;

    // 0x1420ce0f5: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t481;
    *(uint8_t*)0x7fff001fedb6 = t482;
    *(uint8_t*)0x7fff001fedb5 = t483;
    *(uint8_t*)0x7fff001fedb4 = t484;
    *(uint8_t*)0x7fff001fedb3 = t485;
    *(uint8_t*)0x7fff001fedb2 = t486;
    *(uint8_t*)0x7fff001fedb1 = t487;
    *(uint64_t*)0x7fff001fedb0 = v3006;

    // 0x1420ce103: mov qword ptr [rsi + rax], r9
    *(uint64_t*)0x7fff001fed88 = v2968;

    // 0x1420ce13b: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x1420ce22a: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3004;

    // 0x1420ce294: mov dword ptr [rcx + rsi], r14d
    *(uint8_t*)0x7fff001fed8b = t485;
    *(uint8_t*)0x7fff001fed8a = t486;
    *(uint8_t*)0x7fff001fed89 = t487;
    *(uint32_t*)0x7fff001fed88 = t488;

    // 0x1420ce2ac: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc8ed8ca7083f1a34;

    // 0x1420ce2d0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe9ea8f44a2bbeabe;

    // 0x1420ce380: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3748;

    // 0x1420ce3cd: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed8f = 0x3f;
    *(uint8_t*)0x7fff001fed8e = 0x3f;
    *(uint8_t*)0x7fff001fed8d = 0x3a;
    *(uint8_t*)0x7fff001fed8c = 0xd2;
    *(uint8_t*)0x7fff001fed8b = 0xe8;
    *(uint8_t*)0x7fff001fed8a = 0xd6;
    *(uint8_t*)0x7fff001fed89 = 0x7;
    *(uint64_t*)0x7fff001fed88 = v3158;

    // 0x1420ce3e8: cmp r11, rax
    *(bytes<0>*)<sym> = t489;

    // 0x1420ce3fc: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3885;

    // 0x1420ce432: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3768;

    // 0x1420ce4f4: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4189;

    // 0x1420ce505: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4215;

    // 0x1420ce53a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t490;
    *(uint8_t*)0x7fff001fedd6 = t491;
    *(uint8_t*)0x7fff001fedd5 = t492;
    *(uint8_t*)0x7fff001fedd4 = t493;
    *(uint8_t*)0x7fff001fedd3 = t494;
    *(uint8_t*)0x7fff001fedd2 = t495;
    *(uint8_t*)0x7fff001fedd1 = t496;
    *(uint64_t*)0x7fff001fedd0 = v3002;

    // 0x1420ce571: cmp r9, rcx
    *(bytes<0>*)<sym> = t497;

    // 0x1420ce5a9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4406;

    // 0x1420ce5bd: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4248;

    // 0x1420ce602: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4529;

    // 0x1420ce659: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1420ce6aa: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4729;

    // 0x1420ce6f7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc38373722c9262b5;

    // 0x1420ce7bc: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v4998;

    // 0x1420ce7f0: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t498;
    *(uint8_t*)0x7fff001fee4e = t499;
    *(uint8_t*)0x7fff001fee4d = t500;
    *(uint8_t*)0x7fff001fee4c = t501;
    *(uint8_t*)0x7fff001fee4b = t502;
    *(uint8_t*)0x7fff001fee4a = t503;
    *(uint8_t*)0x7fff001fee49 = t504;
    *(uint64_t*)0x7fff001fee48 = v5127;

    // 0x1420ce7f5: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t505;
    *(uint8_t*)0x7fff001fee76 = t506;
    *(uint8_t*)0x7fff001fee75 = t507;
    *(uint8_t*)0x7fff001fee74 = t508;
    *(uint8_t*)0x7fff001fee73 = t509;
    *(uint8_t*)0x7fff001fee72 = t510;
    *(uint8_t*)0x7fff001fee71 = t511;
    *(uint64_t*)0x7fff001fee70 = v5105;

    // 0x1420ce804: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t512;
    *(uint8_t*)0x7fff001fef2e = t513;
    *(uint8_t*)0x7fff001fef2d = t514;
    *(uint8_t*)0x7fff001fef2c = t515;
    *(uint8_t*)0x7fff001fef2b = t516;
    *(uint8_t*)0x7fff001fef2a = t517;
    *(uint8_t*)0x7fff001fef29 = t518;
    *(uint64_t*)0x7fff001fef28 = v5169;

    // 0x1420ce81a: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t519;
    *(uint8_t*)0x7fff001fef36 = t520;
    *(uint8_t*)0x7fff001fef35 = t521;
    *(uint8_t*)0x7fff001fef34 = t522;
    *(uint8_t*)0x7fff001fef33 = t523;
    *(uint8_t*)0x7fff001fef32 = t524;
    *(uint8_t*)0x7fff001fef31 = t525;
    *(uint64_t*)0x7fff001fef30 = v5202;

    // 0x1420ce84a: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t526;
    *(uint8_t*)0x7fff001fefb6 = t527;
    *(uint8_t*)0x7fff001fefb5 = t528;
    *(uint8_t*)0x7fff001fefb4 = t529;
    *(uint8_t*)0x7fff001fefb3 = t530;
    *(uint8_t*)0x7fff001fefb2 = t531;
    *(uint8_t*)0x7fff001fefb1 = t532;
    *(uint64_t*)0x7fff001fefb0 = v5255;

    // 0x1420ce8cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5405;

    // 0x1420ce8f1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5452;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5611;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t533;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2644;
    *(uint8_t*)0x7fff001feff6 = v2645;
    *(uint8_t*)0x7fff001feff5 = v2646;
    *(uint8_t*)0x7fff001feff4 = v2647;
    *(uint8_t*)0x7fff001feff3 = v2648;
    *(uint8_t*)0x7fff001feff2 = v2649;
    *(uint8_t*)0x7fff001feff1 = v2650;
    *(uint8_t*)0x7fff001feff0 = v2651;
    *(uint8_t*)0x7fff001fefef = v5264;
    *(uint8_t*)0x7fff001fefee = v5265;
    *(uint8_t*)0x7fff001fefed = v5266;
    *(uint8_t*)0x7fff001fefec = v5267;
    *(uint8_t*)0x7fff001fefeb = v5268;
    *(uint8_t*)0x7fff001fefea = v5269;
    *(uint8_t*)0x7fff001fefe9 = v5270;
    *(uint128_t*)0x7fff001fefe8 = v5697;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t534;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2595;
    *(uint8_t*)0x7fff001fefd6 = v2596;
    *(uint8_t*)0x7fff001fefd5 = v2597;
    *(uint8_t*)0x7fff001fefd4 = v2598;
    *(uint8_t*)0x7fff001fefd3 = v2599;
    *(uint8_t*)0x7fff001fefd2 = v2600;
    *(uint8_t*)0x7fff001fefd1 = v2601;
    *(uint8_t*)0x7fff001fefd0 = v2602;
    *(uint8_t*)0x7fff001fefcf = v2584;
    *(uint8_t*)0x7fff001fefce = v2585;
    *(uint8_t*)0x7fff001fefcd = v2586;
    *(uint8_t*)0x7fff001fefcc = v2587;
    *(uint8_t*)0x7fff001fefcb = v2588;
    *(uint8_t*)0x7fff001fefca = v2589;
    *(uint8_t*)0x7fff001fefc9 = v2590;
    *(uint128_t*)0x7fff001fefc8 = v5758;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t535;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2535;
    *(uint8_t*)0x7fff001fefa6 = v2536;
    *(uint8_t*)0x7fff001fefa5 = v2537;
    *(uint8_t*)0x7fff001fefa4 = v2538;
    *(uint8_t*)0x7fff001fefa3 = v2539;
    *(uint8_t*)0x7fff001fefa2 = v2540;
    *(uint8_t*)0x7fff001fefa1 = v2541;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5849;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t536;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2494;
    *(uint8_t*)0x7fff001fef86 = v2495;
    *(uint8_t*)0x7fff001fef85 = v2496;
    *(uint8_t*)0x7fff001fef84 = v2497;
    *(uint8_t*)0x7fff001fef83 = v2498;
    *(uint8_t*)0x7fff001fef82 = v2499;
    *(uint8_t*)0x7fff001fef81 = v2500;
    *(uint8_t*)0x7fff001fef7f = v2483;
    *(uint8_t*)0x7fff001fef7e = v2484;
    *(uint8_t*)0x7fff001fef7d = v2485;
    *(uint8_t*)0x7fff001fef7c = v2486;
    *(uint8_t*)0x7fff001fef7b = v2487;
    *(uint8_t*)0x7fff001fef7a = v2488;
    *(uint8_t*)0x7fff001fef79 = v2489;
    *(uint128_t*)0x7fff001fef78 = v5910;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t537;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2472;
    *(uint8_t*)0x7fff001fef76 = v2473;
    *(uint8_t*)0x7fff001fef75 = v2474;
    *(uint8_t*)0x7fff001fef74 = v2475;
    *(uint8_t*)0x7fff001fef73 = v2476;
    *(uint8_t*)0x7fff001fef72 = v2477;
    *(uint8_t*)0x7fff001fef71 = v2478;
    *(uint8_t*)0x7fff001fef6f = v5211;
    *(uint8_t*)0x7fff001fef6e = v5212;
    *(uint8_t*)0x7fff001fef6d = v5213;
    *(uint8_t*)0x7fff001fef6c = v5214;
    *(uint8_t*)0x7fff001fef6b = v5215;
    *(uint8_t*)0x7fff001fef6a = v5216;
    *(uint8_t*)0x7fff001fef69 = v5217;
    *(uint128_t*)0x7fff001fef68 = v5941;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t538;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5178;
    *(uint8_t*)0x7fff001fef66 = v5179;
    *(uint8_t*)0x7fff001fef65 = v5180;
    *(uint8_t*)0x7fff001fef64 = v5181;
    *(uint8_t*)0x7fff001fef63 = v5182;
    *(uint8_t*)0x7fff001fef62 = v5183;
    *(uint8_t*)0x7fff001fef61 = v5184;
    *(uint8_t*)0x7fff001fef5f = v2431;
    *(uint8_t*)0x7fff001fef5e = v2432;
    *(uint8_t*)0x7fff001fef5d = v2433;
    *(uint8_t*)0x7fff001fef5c = v2434;
    *(uint8_t*)0x7fff001fef5b = v2435;
    *(uint8_t*)0x7fff001fef5a = v2436;
    *(uint8_t*)0x7fff001fef59 = v2437;
    *(uint128_t*)0x7fff001fef58 = v5972;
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
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x3d;
    *(uint128_t*)0x7fff001fef38 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xf0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef08 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t539;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2233;
    *(uint8_t*)0x7fff001fef06 = v2234;
    *(uint8_t*)0x7fff001fef05 = v2235;
    *(uint8_t*)0x7fff001fef04 = v2236;
    *(uint8_t*)0x7fff001fef03 = v2237;
    *(uint8_t*)0x7fff001fef02 = v2238;
    *(uint8_t*)0x7fff001fef01 = v2239;
    *(uint8_t*)0x7fff001feeff = v2214;
    *(uint8_t*)0x7fff001feefe = v2215;
    *(uint8_t*)0x7fff001feefd = v2216;
    *(uint8_t*)0x7fff001feefc = v2217;
    *(uint8_t*)0x7fff001feefb = v2218;
    *(uint8_t*)0x7fff001feefa = v2219;
    *(uint8_t*)0x7fff001feef9 = v2220;
    *(uint128_t*)0x7fff001feef8 = v6153;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t540;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2184;
    *(uint8_t*)0x7fff001feed6 = v2185;
    *(uint8_t*)0x7fff001feed5 = v2186;
    *(uint8_t*)0x7fff001feed4 = v2187;
    *(uint8_t*)0x7fff001feed3 = v2188;
    *(uint8_t*)0x7fff001feed2 = v2189;
    *(uint8_t*)0x7fff001feed1 = v2190;
    *(uint8_t*)0x7fff001feecf = v2165;
    *(uint8_t*)0x7fff001feece = v2166;
    *(uint8_t*)0x7fff001feecd = v2167;
    *(uint8_t*)0x7fff001feecc = v2168;
    *(uint8_t*)0x7fff001feecb = v2169;
    *(uint8_t*)0x7fff001feeca = v2170;
    *(uint8_t*)0x7fff001feec9 = v2171;
    *(uint128_t*)0x7fff001feec8 = v6244;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t541;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2143;
    *(uint8_t*)0x7fff001feeb6 = v2144;
    *(uint8_t*)0x7fff001feeb5 = v2145;
    *(uint8_t*)0x7fff001feeb4 = v2146;
    *(uint8_t*)0x7fff001feeb3 = v2147;
    *(uint8_t*)0x7fff001feeb2 = v2148;
    *(uint8_t*)0x7fff001feeb1 = v2149;
    *(uint8_t*)0x7fff001feeb0 = v2150;
    *(uint8_t*)0x7fff001feeaf = v5147;
    *(uint8_t*)0x7fff001feeae = v5148;
    *(uint8_t*)0x7fff001feead = v5149;
    *(uint8_t*)0x7fff001feeac = v5150;
    *(uint8_t*)0x7fff001feeab = v5151;
    *(uint8_t*)0x7fff001feeaa = v5152;
    *(uint8_t*)0x7fff001feea9 = v5153;
    *(uint128_t*)0x7fff001feea8 = v6305;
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
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t542;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v5136;
    *(uint8_t*)0x7fff001fee86 = v5137;
    *(uint8_t*)0x7fff001fee85 = v5138;
    *(uint8_t*)0x7fff001fee84 = v5139;
    *(uint8_t*)0x7fff001fee83 = v5140;
    *(uint8_t*)0x7fff001fee82 = v5141;
    *(uint8_t*)0x7fff001fee81 = v5142;
    *(uint8_t*)0x7fff001fee7f = v5063;
    *(uint8_t*)0x7fff001fee7e = v5064;
    *(uint8_t*)0x7fff001fee7d = v5065;
    *(uint8_t*)0x7fff001fee7c = v5066;
    *(uint8_t*)0x7fff001fee7b = v5067;
    *(uint8_t*)0x7fff001fee7a = v5068;
    *(uint8_t*)0x7fff001fee79 = v5069;
    *(uint128_t*)0x7fff001fee78 = v6396;

    // 0x1401b69a9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee78 = v6451;

    // 0x1401b69ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff010 = v6472;

    // 0x1420cdffb: push rbp
    *(uint8_t*)0x7fff001fee67 = t543;
    *(uint8_t*)0x7fff001fee66 = t544;
    *(uint8_t*)0x7fff001fee65 = t545;
    *(uint8_t*)0x7fff001fee64 = t546;
    *(uint8_t*)0x7fff001fee63 = t547;
    *(uint8_t*)0x7fff001fee62 = t548;
    *(uint8_t*)0x7fff001fee61 = t549;
    *(uint64_t*)0x7fff001fee60 = v5607;

    // 0x1420ce00a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee37 = 0x43;
    *(uint8_t*)0x7fff001fee36 = 0xb6;
    *(uint8_t*)0x7fff001fee35 = 0xc6;
    *(uint8_t*)0x7fff001fee34 = 0xf2;
    *(uint8_t*)0x7fff001fee33 = 0x2f;
    *(uint8_t*)0x7fff001fee32 = 0xd6;
    *(uint8_t*)0x7fff001fee31 = 0xaf;
    *(uint64_t*)0x7fff001fee30 = v6533;

    // 0x1420ce013: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fedc7 = t550;
    *(uint8_t*)0x7fff001fedc6 = t551;
    *(uint8_t*)0x7fff001fedc5 = t552;
    *(uint8_t*)0x7fff001fedc4 = t553;
    *(uint8_t*)0x7fff001fedc3 = t554;
    *(uint8_t*)0x7fff001fedc2 = t555;
    *(uint8_t*)0x7fff001fedc1 = t556;
    *(uint64_t*)0x7fff001fedc0 = v6546;

    // 0x1420ce041: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xc07884a7e688836;

    // 0x1420ce047: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee5f = 0x1;

    // 0x1420ce056: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x4d011bb76f72aeb2;

    // 0x1420ce05d: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee50 = 0x1;

    // 0x1420ce06a: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x4d011bb76f72aeb1;

    // 0x1420ce075: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6626;

    // 0x1420ce0c7: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001feddf = t557;
    *(uint8_t*)0x7fff001fedde = t558;
    *(uint8_t*)0x7fff001feddd = t559;
    *(uint8_t*)0x7fff001feddc = t560;
    *(uint8_t*)0x7fff001feddb = t561;
    *(uint8_t*)0x7fff001fedda = t562;
    *(uint8_t*)0x7fff001fedd9 = t563;
    *(uint64_t*)0x7fff001fedd8 = v6717;

    // 0x1420ce0d6: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v6730;

    // 0x1420ce0f5: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fede7 = t564;
    *(uint8_t*)0x7fff001fede6 = t565;
    *(uint8_t*)0x7fff001fede5 = t566;
    *(uint8_t*)0x7fff001fede4 = t567;
    *(uint8_t*)0x7fff001fede3 = t568;
    *(uint8_t*)0x7fff001fede2 = t569;
    *(uint8_t*)0x7fff001fede1 = t570;
    *(uint64_t*)0x7fff001fede0 = v6747;

    // 0x1420ce103: mov qword ptr [rsi + rax], r9
    *(uint64_t*)0x7fff001fedb8 = v6709;

    // 0x1420ce13b: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee4f = 0xfc;
    *(uint8_t*)0x7fff001fee4e = 0x7b;
    *(uint8_t*)0x7fff001fee4d = 0x8e;
    *(uint8_t*)0x7fff001fee4c = 0xb2;
    *(uint8_t*)0x7fff001fee4b = 0x4e;
    *(uint8_t*)0x7fff001fee4a = 0x5;
    *(uint8_t*)0x7fff001fee49 = 0xc3;
    *(uint64_t*)0x7fff001fee48 = v6561;

    // 0x1420ce22a: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee3f = t571;
    *(uint8_t*)0x7fff001fee3e = t572;
    *(uint8_t*)0x7fff001fee3d = t573;
    *(uint8_t*)0x7fff001fee3c = t574;
    *(uint8_t*)0x7fff001fee3b = t575;
    *(uint8_t*)0x7fff001fee3a = t576;
    *(uint8_t*)0x7fff001fee39 = t577;
    *(uint64_t*)0x7fff001fee38 = v6745;

    // 0x1420ce294: mov dword ptr [rcx + rsi], r14d
    *(uint8_t*)0x7fff001fedbb = t568;
    *(uint8_t*)0x7fff001fedba = t569;
    *(uint8_t*)0x7fff001fedb9 = t570;
    *(uint32_t*)0x7fff001fedb8 = t578;

    // 0x1420ce2ac: cmp r13, rcx
    *(bytes<0>*)<sym> = t579;

    // 0x1420ce2b7: and ecx, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x1420ce2d0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5b57e5b2dd8412d2;

    // 0x1420ce380: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7490;

    // 0x1420ce3cd: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fedbf = 0x10;
    *(uint8_t*)0x7fff001fedbe = 0x51;
    *(uint8_t*)0x7fff001fedbd = 0xcc;
    *(uint8_t*)0x7fff001fedbc = 0xa5;
    *(uint8_t*)0x7fff001fedbb = 0xb;
    *(uint8_t*)0x7fff001fedba = 0xce;
    *(uint8_t*)0x7fff001fedb9 = 0x5f;
    *(uint64_t*)0x7fff001fedb8 = v6899;

    // 0x1420ce3e8: cmp r11, rax
    *(bytes<0>*)<sym> = t581;

    // 0x1420ce3f3: movzx eax, sil
    *(bytes<0>*)<sym> = t582;
    *(bytes<0>*)<sym> = t583;

    // 0x1420ce3f7: and ecx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x1420ce3fc: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedff = t585;
    *(uint8_t*)0x7fff001fedfe = t586;
    *(uint8_t*)0x7fff001fedfd = t587;
    *(uint8_t*)0x7fff001fedfc = t588;
    *(uint8_t*)0x7fff001fedfb = t589;
    *(uint8_t*)0x7fff001fedfa = t590;
    *(uint8_t*)0x7fff001fedf9 = t591;
    *(uint64_t*)0x7fff001fedf8 = v7630;

    // 0x1420ce432: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee47 = t592;
    *(uint8_t*)0x7fff001fee46 = t593;
    *(uint8_t*)0x7fff001fee45 = t594;
    *(uint8_t*)0x7fff001fee44 = t595;
    *(uint8_t*)0x7fff001fee43 = t596;
    *(uint8_t*)0x7fff001fee42 = t597;
    *(uint8_t*)0x7fff001fee41 = t598;
    *(uint64_t*)0x7fff001fee40 = v7510;

    // 0x1420ce4f4: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001fee0f = t599;
    *(uint8_t*)0x7fff001fee0e = t600;
    *(uint8_t*)0x7fff001fee0d = t601;
    *(uint8_t*)0x7fff001fee0c = t602;
    *(uint8_t*)0x7fff001fee0b = t603;
    *(uint8_t*)0x7fff001fee0a = t604;
    *(uint8_t*)0x7fff001fee09 = t605;
    *(uint64_t*)0x7fff001fee08 = v7934;

    // 0x1420ce505: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7960;

    // 0x1420ce53a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fee07 = t606;
    *(uint8_t*)0x7fff001fee06 = t607;
    *(uint8_t*)0x7fff001fee05 = t608;
    *(uint8_t*)0x7fff001fee04 = t609;
    *(uint8_t*)0x7fff001fee03 = t610;
    *(uint8_t*)0x7fff001fee02 = t611;
    *(uint8_t*)0x7fff001fee01 = t612;
    *(uint64_t*)0x7fff001fee00 = v6743;

    // 0x1420ce571: cmp r9, rcx
    *(bytes<0>*)<sym> = t613;

    // 0x1420ce57a: movzx edx, sil
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x1420ce5a3: and r8d, edx
    *(bytes<0>*)<sym> = t616;

    // 0x1420ce5a9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee57 = t617;
    *(uint8_t*)0x7fff001fee56 = t618;
    *(uint8_t*)0x7fff001fee55 = t619;
    *(uint8_t*)0x7fff001fee54 = t620;
    *(uint8_t*)0x7fff001fee53 = t621;
    *(uint8_t*)0x7fff001fee52 = t622;
    *(uint8_t*)0x7fff001fee51 = t623;
    *(uint64_t*)0x7fff001fee50 = v8154;

    // 0x1420ce5bd: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fee2f = t624;
    *(uint8_t*)0x7fff001fee2e = t625;
    *(uint8_t*)0x7fff001fee2d = t626;
    *(uint8_t*)0x7fff001fee2c = t627;
    *(uint8_t*)0x7fff001fee2b = t628;
    *(uint8_t*)0x7fff001fee2a = t629;
    *(uint8_t*)0x7fff001fee29 = t630;
    *(uint64_t*)0x7fff001fee28 = v7993;

    // 0x1420ce602: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee27 = t631;
    *(uint8_t*)0x7fff001fee26 = t632;
    *(uint8_t*)0x7fff001fee25 = t633;
    *(uint8_t*)0x7fff001fee24 = t634;
    *(uint8_t*)0x7fff001fee23 = t635;
    *(uint8_t*)0x7fff001fee22 = t636;
    *(uint8_t*)0x7fff001fee21 = t637;
    *(uint64_t*)0x7fff001fee20 = v8277;

    // 0x1420ce659: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v6428;

    // 0x1420ce6aa: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8477;

    // 0x1420ce6f7: cmp r12, rcx
    *(bytes<0>*)<sym> = t638;

    // 0x1420ce720: movzx ecx, dl
    *(bytes<0>*)<sym> = t639;
    *(bytes<0>*)<sym> = t640;

    // 0x1420ce723: and r10d, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x1420ce7bc: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee7f = t642;
    *(uint8_t*)0x7fff001fee7e = t643;
    *(uint8_t*)0x7fff001fee7d = t644;
    *(uint8_t*)0x7fff001fee7c = t645;
    *(uint8_t*)0x7fff001fee7b = t646;
    *(uint8_t*)0x7fff001fee7a = t647;
    *(uint8_t*)0x7fff001fee79 = t648;
    *(uint64_t*)0x7fff001fee78 = v8749;

    // 0x1420ce7f0: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee87 = t649;
    *(uint8_t*)0x7fff001fee86 = t650;
    *(uint8_t*)0x7fff001fee85 = t651;
    *(uint8_t*)0x7fff001fee84 = t652;
    *(uint8_t*)0x7fff001fee83 = t653;
    *(uint8_t*)0x7fff001fee82 = t654;
    *(uint8_t*)0x7fff001fee81 = t655;
    *(uint64_t*)0x7fff001fee80 = v8878;

    // 0x1420ce7f5: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001feeaf = t656;
    *(uint8_t*)0x7fff001feeae = t657;
    *(uint8_t*)0x7fff001feead = t658;
    *(uint8_t*)0x7fff001feeac = t659;
    *(uint8_t*)0x7fff001feeab = t660;
    *(uint8_t*)0x7fff001feeaa = t661;
    *(uint8_t*)0x7fff001feea9 = t662;
    *(uint64_t*)0x7fff001feea8 = v8856;

    // 0x1420ce804: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef67 = t663;
    *(uint8_t*)0x7fff001fef66 = t664;
    *(uint8_t*)0x7fff001fef65 = t665;
    *(uint8_t*)0x7fff001fef64 = t666;
    *(uint8_t*)0x7fff001fef63 = t667;
    *(uint8_t*)0x7fff001fef62 = t668;
    *(uint8_t*)0x7fff001fef61 = t669;
    *(uint64_t*)0x7fff001fef60 = v8920;

    // 0x1420ce81a: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef6f = t670;
    *(uint8_t*)0x7fff001fef6e = t671;
    *(uint8_t*)0x7fff001fef6d = t672;
    *(uint8_t*)0x7fff001fef6c = t673;
    *(uint8_t*)0x7fff001fef6b = t674;
    *(uint8_t*)0x7fff001fef6a = t675;
    *(uint8_t*)0x7fff001fef69 = t676;
    *(uint64_t*)0x7fff001fef68 = v8953;

    // 0x1420ce84a: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefef = t677;
    *(uint8_t*)0x7fff001fefee = t678;
    *(uint8_t*)0x7fff001fefed = t679;
    *(uint8_t*)0x7fff001fefec = t680;
    *(uint8_t*)0x7fff001fefeb = t681;
    *(uint8_t*)0x7fff001fefea = t682;
    *(uint8_t*)0x7fff001fefe9 = t683;
    *(uint64_t*)0x7fff001fefe8 = v9006;

    // 0x1420ce8cc: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t684;
    *(uint8_t*)0x7fff001ff016 = t685;
    *(uint8_t*)0x7fff001ff015 = t686;
    *(uint8_t*)0x7fff001ff014 = t687;
    *(uint8_t*)0x7fff001ff013 = t688;
    *(uint8_t*)0x7fff001ff012 = t689;
    *(uint8_t*)0x7fff001ff011 = t690;
    *(uint64_t*)0x7fff001ff010 = v9156;

    // 0x1420ce8f1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff01f = t691;
    *(uint8_t*)0x7fff001ff01e = t692;
    *(uint8_t*)0x7fff001ff01d = t693;
    *(uint8_t*)0x7fff001ff01c = t694;
    *(uint8_t*)0x7fff001ff01b = t695;
    *(uint8_t*)0x7fff001ff01a = t696;
    *(uint8_t*)0x7fff001ff019 = t697;
    *(uint64_t*)0x7fff001ff018 = v9203;

    // 0x1403c1658: call 0x14038d18e
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x3c;
    *(uint8_t*)0x7fff001fee71 = 0x16;
    *(uint64_t*)0x7fff001fee70 = 0x1403c165d;
```
