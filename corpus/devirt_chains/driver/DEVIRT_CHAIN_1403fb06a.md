# Devirtualized pseudocode — chain driver_1403fb06a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fb06a` |
| seed | `0xdc05156aebc5ad93` |
| insns_emulated | `1395` |
| expected_insns | `1334` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14043b98d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1212 |
| raw mem_writes | 1670 |
| stmts after lifting | 2882 |
| constant-only writes before fold | 1485 |
| constant-only writes after fold  | 1485 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 1039 |
| CSE duplicate RHS avoided | 30 |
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
    t1 = (v3190 - v2874)
    t2 = (v3182 - v3200)
    t3 = (v3212 + v3204)
    t4 = (v3200 + v2874)
    t5 = (v3786 ^ v3784)
    t6 = (v3788 * v3784)
    t7 = (v3799 >> 0x3c)
    t8 = (v3808 >> 0x20)
    t9 = (v3810 >> (zext<64>(extract<7:0>(v3801)) & 0x3f))
   t10 = (v3817 ^ v3795)
   t11 = (v3833 ^ v3831)
   t12 = (v3835 * v3831)
   t13 = (v3846 >> 0x3c)
   t14 = (v3855 >> 0x20)
   t15 = (v3857 >> (zext<64>(extract<7:0>(v3848)) & 0x3f))
   t16 = (v3824 * v3784)
   t17 = (v3864 ^ v3842)
   t18 = (v3875 * v3831)
   t19 = (v3871 ^ v3882)
   t20 = (v3895 ^ v3893)
   t21 = (v3897 * v3893)
   t22 = (v3908 >> 0x3c)
   t23 = (v3917 >> 0x20)
   t24 = (v3919 >> (zext<64>(extract<7:0>(v3910)) & 0x3f))
   t25 = (v3933 ^ v3886)
   t26 = (v3926 ^ v3904)
   t27 = (v3942 * v3893)
   t28 = (v3949 ^ v3882)
   t29 = (v3960 ^ v3953)
   t30 = (v3962 | v3935)
   t31 = concat(0x0, ((v4008 == 1) ? 0x1 : 0x0))
   t32 = (v4014 ^ v4012)
   t33 = (v4016 * v4012)
   t34 = (v4027 >> 0x3c)
   t35 = (v4036 >> 0x20)
   t36 = (v4038 >> (zext<64>(extract<7:0>(v4029)) & 0x3f))
   t37 = (v4045 ^ v4023)
   t38 = (v4052 * v4012)
   t39 = concat(0x0, (0x1 & ((v4008 == 1) ? 0x1 : 0x0)))
   t40 = (v4059 ^ v3882)
   t41 = concat(0x0, ((v4085 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4092)
   t43 = zext<?>(v4095)
   t44 = (v2831 ^ v4114)
   t45 = (v4116 * v4114)
   t46 = (v4127 >> 0x3c)
   t47 = (v4136 >> 0x20)
   t48 = (v4138 >> (zext<64>(extract<7:0>(v4129)) & 0x3f))
   t49 = (v4145 ^ v4123)
   t50 = (v4152 * v4114)
   t51 = (v4159 ^ v3882)
   t52 = (v4189 - v4181)
   t53 = (v4199 + v4191)
   t54 = (v4201 * v4096)
   t55 = (v4249 + v4181)
   t56 = (v4419 - v4253)
   t57 = (v4634 - v4253)
   t58 = (v4636 - v4442)
   t59 = (v4652 + v4644)
   t60 = (v4666 ^ v4662)
   t61 = (v4668 * v4662)
   t62 = (v4679 >> 0x3c)
   t63 = (v4688 >> 0x20)
   t64 = (v4690 >> (zext<64>(extract<7:0>(v4681)) & 0x3f))
   t65 = (v4706 ^ v4704)
   t66 = (v4708 * v4704)
   t67 = (v4719 >> 0x3c)
   t68 = (v4728 >> 0x20)
   t69 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
   t70 = (v4697 ^ v4675)
   t71 = (v4744 * v4662)
   t72 = (v4737 ^ v4715)
   t73 = (v4755 * v4704)
   t74 = (v4762 ^ v4751)
   t75 = (v4773 ^ v4766)
   t76 = (v4784 ^ v4782)
   t77 = (v4786 * v4782)
   t78 = (v4797 >> 0x3c)
   t79 = (v4806 >> 0x20)
   t80 = (v4808 >> (zext<64>(extract<7:0>(v4799)) & 0x3f))
   t81 = (v4815 ^ v4793)
   t82 = (v4822 * v4782)
   t83 = (v4829 ^ v4751)
   t84 = (v4840 ^ v4833)
   t85 = (v4864 + v4253)
   t86 = (v4874 - v4866)
   t87 = (v4842 | v4775)
   t88 = concat(0x0, ((v4906 == 1) ? 0x1 : 0x0))
   t89 = (v4919 ^ v4917)
   t90 = (v4921 * v4917)
   t91 = (v4932 >> 0x3c)
   t92 = (v4941 >> 0x20)
   t93 = (v4943 >> (zext<64>(extract<7:0>(v4934)) & 0x3f))
   t94 = (v4950 ^ v4928)
   t95 = (v4957 * v4917)
   t96 = (v4964 ^ v4751)
   t97 = concat(0x0, ((v4990 == 1) ? 0x1 : 0x0))
   t98 = (v4664 ^ v5011)
   t99 = (v5013 * v5011)
  t100 = (v5024 >> 0x3c)
  t101 = (v5033 >> 0x20)
  t102 = (v5035 >> (zext<64>(extract<7:0>(v5026)) & 0x3f))
  t103 = (v5042 ^ v5020)
  t104 = (v5058 * v5011)
  t105 = (v5065 ^ v4751)
  t106 = (v5069 - v4253)
  t107 = (v5076 - v4442)
  t108 = (v5108 + v5100)
  t109 = (v4866 + v2805)
  t110 = (v5134 + v5126)
  t111 = (v5178 - v5171)
  t112 = (v5188 + v5180)
  t113 = (v5200 + v5262)
  t114 = (v5298 - v5300)
  t115 = (v5310 | v5312)
  t116 = (v5330 * v5314)
  t117 = (v5338 * v5314)
  t118 = (v5314 | v5323)
  t119 = (v5350 * v5302)
  t120 = (v5300 + v5357)
  t121 = (v5363 - v5357)
  t122 = (v5302 - v5357)
  t123 = (v5568 + v4163)
  t124 = (v5570 * v5312)
  t125 = (v5578 + v5586)
  t126 = (v5228 - v5594)
  t127 = (v5610 + v5602)
  t128 = (v5620 + v5594)
  t129 = (v5632 + v5624)
  t130 = (v5634 + 0x74487)
  t131 = (v5696 + v5346)
  t132 = (v5346 - v5706)
  t133 = (v5725 + v5717)
  t134 = (v5332 + v5584)
  t135 = (v5739 + v5706)
  t136 = (v5763 + v5755)
  t137 = (v5765 + v5148)
  t138 = (v5274 + v5793)
  t139 = zext<?>(v5879)
  t140 = zext<?>(v5940)
  t141 = zext<?>(v6031)
  t142 = zext<?>(v6092)
  t143 = zext<?>(v6123)
  t144 = zext<?>(v6154)
  t145 = zext<?>(v6335)
  t146 = zext<?>(v6426)
  t147 = zext<?>(v6487)
  t148 = zext<?>(v6578)
  t149 = (v5799 + v5793)
  t150 = (v6601 & 0xfffffffffffffff0)
  t151 = (v6612 - 0x8)
  t152 = (v6631 + v6629)
  t153 = (v6652 + v6629)
  t154 = (v6633 + 0x140003dc3)
  t155 = (v6681 + v6673)
  t156 = (v6619 - 0x8)
  t157 = (v6693 - 0xa8)
  t158 = concat(0x0, (((~(v6776) & ~(v6780)) == 1) ? 0x1 : 0x0))
  t159 = (0xffffffffffffff58 + v6705)
  t160 = (v6786 - v6784)
  t161 = (v6796 ^ v6749)
  t162 = (v6798 + v6788)
  t163 = (v6813 + v6805)
  t164 = (v6815 * v6782)
  t165 = (v6890 ^ v6749)
  t166 = (v6901 + v6892)
  t167 = (v6919 ^ v6749)
  t168 = (v6928 + v6921)
  t169 = (v6938 - v6784)
  t170 = (v6951 * v6782)
  t171 = (v6974 ^ v6749)
  t172 = (v6983 - v6784)
  t173 = (v6998 + v6976)
  t174 = (v7014 + v7006)
  t175 = (v7016 * v6782)
  t176 = concat(extract<63:8>(v6917), ((v7043 == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0))
  t178 = (v7083 ^ v6749)
  t179 = (v7085 + v6788)
  t180 = (v7100 - v6784)
  t181 = (v7102 * v7070)
  t182 = (v7092 - v7110)
  t183 = (v7122 + v7114)
  t184 = (v7132 ^ v6749)
  t185 = (v7141 ^ v6749)
  t186 = (v7143 + v6985)
  t187 = (v7150 - v7134)
  t188 = (v7166 + v7158)
  t189 = (v7176 + v7134)
  t190 = (v7168 * v6782)
  t191 = (v7178 + v7186)
  t192 = (v7110 + v6784)
  t193 = (v7206 ^ v6749)
  t194 = (v6784 - v6745)
  t195 = (v7226 - v7208)
  t196 = (v7242 + v7234)
  t197 = concat(extract<63:8>(v6917), (((v7043 == 1) ? 0x1 : 0x0) | (((~(v6776) & ~(v6780)) == 1) ? 0x1 : 0x0)))
  t198 = zext<?>(v7271)
  t199 = (v7244 * v7272)
  t200 = (v7208 + v6745)
  t201 = (v7278 + v7274)
  t202 = (v7124 * v6782)
  t203 = concat(0x0, (((~(v7688) & ~(v7692)) == 1) ? 0x1 : 0x0))
  t204 = (v7698 ^ v7696)
  t205 = (v7700 * v7696)
  t206 = (v7711 >> 0x3c)
  t207 = (v7720 >> 0x20)
  t208 = (v7722 >> (zext<64>(extract<7:0>(v7713)) & 0x3f))
  t209 = (v7729 ^ v7707)
  t210 = (v7745 ^ v7743)
  t211 = (v7747 * v7743)
  t212 = (v7758 >> 0x3c)
  t213 = (v7767 >> 0x20)
  t214 = (v7769 >> (zext<64>(extract<7:0>(v7760)) & 0x3f))
  t215 = (v7736 * v7696)
  t216 = (v7776 ^ v7754)
  t217 = (v7787 * v7743)
  t218 = (v7783 ^ v7794)
  t219 = (v7807 ^ v7805)
  t220 = (v7809 * v7805)
  t221 = (v7820 >> 0x3c)
  t222 = (v7829 >> 0x20)
  t223 = (v7831 >> (zext<64>(extract<7:0>(v7822)) & 0x3f))
  t224 = (v7845 ^ v7798)
  t225 = (v7838 ^ v7816)
  t226 = (v7854 * v7805)
  t227 = (v7861 ^ v7794)
  t228 = (v7872 ^ v7865)
  t229 = zext<?>(v7881)
  t230 = zext<?>(v7884)
  t231 = (v7905 * v7885)
  t232 = (v7874 | v7847)
  t233 = concat(0x0, ((v7922 == 1) ? 0x1 : 0x0))
  t234 = (v7928 ^ v7926)
  t235 = (v7930 * v7926)
  t236 = (v7941 >> 0x3c)
  t237 = (v7950 >> 0x20)
  t238 = (v7952 >> (zext<64>(extract<7:0>(v7943)) & 0x3f))
  t239 = (v7959 ^ v7937)
  t240 = (v7966 * v7926)
  t241 = concat(0x0, ((((~(v7688) & ~(v7692)) == 1) ? 0x1 : 0x0) & ((v7922 == 1) ? 0x1 : 0x0)))
  t242 = (v7973 ^ v7794)
  t243 = concat(0x0, ((v7999 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v8006)
  t245 = zext<?>(v8009)
  t246 = (v6741 ^ v8028)
  t247 = (v8030 * v8028)
  t248 = (v8041 >> 0x3c)
  t249 = (v8050 >> 0x20)
  t250 = (v8052 >> (zext<64>(extract<7:0>(v8043)) & 0x3f))
  t251 = (v8059 ^ v8037)
  t252 = (v8066 * v8028)
  t253 = (v8073 ^ v7794)
  t254 = (v8103 - v8095)
  t255 = (v8113 + v8105)
  t256 = (v8115 * v8010)
  t257 = (v8163 + v8095)
  t258 = zext<?>(v8324)
  t259 = concat(extract<63:8>(v8325), ((((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6749)))
  t260 = (v8334 - v8167)
  t261 = zext<?>(v8345)
  t262 = (v8336 * v8346)
  t263 = (v8551 - v8167)
  t264 = (v8553 - v8359)
  t265 = (v8569 + v8561)
  t266 = (v8583 ^ v8579)
  t267 = (v8585 * v8579)
  t268 = (v8596 >> 0x3c)
  t269 = (v8605 >> 0x20)
  t270 = (v8607 >> (zext<64>(extract<7:0>(v8598)) & 0x3f))
  t271 = (v8623 ^ v8621)
  t272 = (v8625 * v8621)
  t273 = (v8636 >> 0x3c)
  t274 = (v8645 >> 0x20)
  t275 = (v8647 >> (zext<64>(extract<7:0>(v8638)) & 0x3f))
  t276 = (v8614 ^ v8592)
  t277 = (v8661 * v8579)
  t278 = (v8654 ^ v8632)
  t279 = (v8672 * v8621)
  t280 = (v8679 ^ v8668)
  t281 = (v8690 ^ v8683)
  t282 = (v8701 ^ v8699)
  t283 = (v8703 * v8699)
  t284 = (v8714 >> 0x3c)
  t285 = (v8723 >> 0x20)
  t286 = (v8725 >> (zext<64>(extract<7:0>(v8716)) & 0x3f))
  t287 = (v8732 ^ v8710)
  t288 = (v8739 * v8699)
  t289 = (v8746 ^ v8668)
  t290 = (v8757 ^ v8750)
  t291 = zext<?>(v8772)
  t292 = concat(extract<63:8>(v8773), ((((~(v6776) & ~(v6780)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6749)))
  t293 = (v8782 + v8167)
  t294 = (v8792 - v8784)
  t295 = zext<?>(v8803)
  t296 = (v8794 * v8804)
  t297 = (v8759 | v8692)
  t298 = concat(extract<63:8>(v8773), ((v8826 == 1) ? 0x1 : 0x0))
  t299 = concat(extract<63:8>(v8773), (((v8826 == 1) ? 0x1 : 0x0) & (((~(v6776) & ~(v6780)) == 1) ? 0x1 : 0x0)))
  t300 = (v8839 ^ v8837)
  t301 = (v8841 * v8837)
  t302 = (v8852 >> 0x3c)
  t303 = (v8861 >> 0x20)
  t304 = (v8863 >> (zext<64>(extract<7:0>(v8854)) & 0x3f))
  t305 = (v8870 ^ v8848)
  t306 = (v8877 * v8837)
  t307 = (v8884 ^ v8668)
  t308 = concat(0x0, ((v8910 == 1) ? 0x1 : 0x0))
  t309 = (v8581 ^ v8931)
  t310 = (v8933 * v8931)
  t311 = (v8944 >> 0x3c)
  t312 = (v8953 >> 0x20)
  t313 = (v8955 >> (zext<64>(extract<7:0>(v8946)) & 0x3f))
  t314 = zext<?>(v8970)
  t315 = zext<?>(v8973)
  t316 = (v8962 ^ v8940)
  t317 = (v8981 * v8931)
  t318 = (v8988 ^ v8668)
  t319 = (v8992 - v8167)
  t320 = (v8999 - v8359)
  t321 = (v9015 - v8817)
  t322 = (v9031 + v9023)
  t323 = (v8784 + v6715)
  t324 = (v9041 + v8817)
  t325 = (v9057 + v9049)
  t326 = (v9033 * v8974)
  t327 = (v9059 + v9067)
  t328 = (v9092 ^ v6749)
  t329 = (v9101 - v9094)
  t330 = (v9111 + v9103)
  t331 = (v9121 + v9094)
  t332 = (v9131 ^ v6749)
  t333 = (v9140 ^ v6749)
  t334 = (v9149 ^ v6749)
  t335 = zext<?>(v9158)
  t336 = concat(extract<63:8>(v9159), ~(extract<7:0>(v6749)))
  t337 = concat(extract<63:8>(v9159), (~(extract<7:0>(v6749)) | ((v6755 == 1) ? 0x1 : 0x0)))
  t338 = zext<?>(v9171)
  t339 = zext<?>(v9174)
  t340 = (v9175 | v8974)
  t341 = (v9113 * v9182)
  t342 = (v9123 + v9189)
  t343 = (v9237 | v9239)
  t344 = (v9257 * v9241)
  t345 = (v9265 * v9241)
  t346 = (v9241 | v9250)
  t347 = (v9277 * v9229)
  t348 = (v9290 - v9284)
  t349 = (v9229 - v9284)
  t350 = (v9306 * v9324)
  t351 = (v9298 + v9326)
  t352 = (v9322 - v9326)
  t353 = (v9338 * v8974)
  t354 = (v9346 + v9330)
  t355 = (v9373 - v9133)
  t356 = (v9391 + v9389)
  t357 = (v9393 * v9182)
  t358 = (v9133 + v9371)
  t359 = (v9413 + v9405)
  t360 = (v9415 + v9401)
  t361 = (v9442 - v9142)
  t362 = (v9452 + v9444)
  t363 = (v9462 + v9142)
  t364 = (v9454 * v9250)
  t365 = (v9464 + v9472)
  t366 = (v9495 + v8077)
  t367 = (v9497 * v9239)
  t368 = (v9509 + v9511)
  t369 = (v9505 + v9513)
  t370 = (v9151 - v9521)
  t371 = (v9537 + v9529)
  t372 = (v9539 * v9250)
  t373 = (v9547 + v9521)
  t374 = (v9559 + v9551)
  t375 = (v9561 + 0x74487)
  t376 = (v9513 + v9559)
  t377 = (v9623 + v9273)
  t378 = (v9625 * v9250)
  t379 = (v8974 | v9324)
  t380 = (v9273 - v9633)
  t381 = (v9652 + v9644)
  t382 = (v9654 * v9637)
  t383 = (v9259 + v9511)
  t384 = (v9666 + v9633)
  t385 = (v9674 + v9662)
  t386 = (v9690 + v9682)
  t387 = (v9692 + v9071)
  t388 = (v6707 + 0xa8)
  t389 = (v9708 + 0x8)
  t390 = (v9720 - 0x8)
  t391 = (v9722 + 0x8)
  t392 = (0x1c0 + v9797)
  t393 = (v9798 + 0x8)
  t394 = extract<63:56>(v2048)
  t395 = extract<55:48>(v2048)
  t396 = extract<47:40>(v2048)
  t397 = extract<39:32>(v2048)
  t398 = extract<31:24>(v2048)
  t399 = extract<23:16>(v2048)
  t400 = extract<15:8>(v2048)
  t401 = extract<63:56>(v2050)
  t402 = extract<55:48>(v2050)
  t403 = extract<47:40>(v2050)
  t404 = extract<39:32>(v2050)
  t405 = extract<31:24>(v2050)
  t406 = extract<23:16>(v2050)
  t407 = extract<15:8>(v2050)
  t408 = extract<63:56>(v2054)
  t409 = extract<55:48>(v2054)
  t410 = extract<47:40>(v2054)
  t411 = extract<39:32>(v2054)
  t412 = extract<31:24>(v2054)
  t413 = extract<23:16>(v2054)
  t414 = extract<15:8>(v2054)
  t415 = extract<63:56>(v2058)
  t416 = extract<55:48>(v2058)
  t417 = extract<47:40>(v2058)
  t418 = extract<39:32>(v2058)
  t419 = extract<31:24>(v2058)
  t420 = extract<23:16>(v2058)
  t421 = extract<15:8>(v2058)
  t422 = extract<63:56>(v2056)
  t423 = extract<55:48>(v2056)
  t424 = extract<47:40>(v2056)
  t425 = extract<39:32>(v2056)
  t426 = extract<31:24>(v2056)
  t427 = extract<23:16>(v2056)
  t428 = extract<15:8>(v2056)
  t429 = extract<63:56>(v2051)
  t430 = extract<55:48>(v2051)
  t431 = extract<47:40>(v2051)
  t432 = extract<39:32>(v2051)
  t433 = extract<31:24>(v2051)
  t434 = extract<23:16>(v2051)
  t435 = extract<15:8>(v2051)
  t436 = extract<63:56>(v2053)
  t437 = extract<55:48>(v2053)
  t438 = extract<47:40>(v2053)
  t439 = extract<39:32>(v2053)
  t440 = extract<31:24>(v2053)
  t441 = extract<23:16>(v2053)
  t442 = extract<15:8>(v2053)
  t443 = extract<63:56>(v2055)
  t444 = extract<55:48>(v2055)
  t445 = extract<47:40>(v2055)
  t446 = extract<39:32>(v2055)
  t447 = extract<31:24>(v2055)
  t448 = extract<23:16>(v2055)
  t449 = extract<15:8>(v2055)
  t450 = extract<63:56>(v2057)
  t451 = extract<55:48>(v2057)
  t452 = extract<47:40>(v2057)
  t453 = extract<39:32>(v2057)
  t454 = extract<31:24>(v2057)
  t455 = extract<23:16>(v2057)
  t456 = extract<15:8>(v2057)
  t457 = extract<63:56>(v2403)
  t458 = extract<55:48>(v2403)
  t459 = extract<47:40>(v2403)
  t460 = extract<39:32>(v2403)
  t461 = extract<31:24>(v2403)
  t462 = extract<23:16>(v2403)
  t463 = extract<15:8>(v2403)
  t464 = extract<63:56>(v2059)
  t465 = extract<55:48>(v2059)
  t466 = extract<47:40>(v2059)
  t467 = extract<39:32>(v2059)
  t468 = extract<31:24>(v2059)
  t469 = extract<23:16>(v2059)
  t470 = extract<15:8>(v2059)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<63:56>(v2818)
  t479 = extract<55:48>(v2818)
  t480 = extract<47:40>(v2818)
  t481 = extract<39:32>(v2818)
  t482 = extract<31:24>(v2818)
  t483 = extract<23:16>(v2818)
  t484 = extract<15:8>(v2818)
  t485 = extract<63:56>(v2930)
  t486 = extract<55:48>(v2930)
  t487 = extract<47:40>(v2930)
  t488 = extract<39:32>(v2930)
  t489 = extract<31:24>(v2930)
  t490 = extract<23:16>(v2930)
  t491 = extract<15:8>(v2930)
  t492 = extract<63:56>(v2833)
  t493 = extract<55:48>(v2833)
  t494 = extract<47:40>(v2833)
  t495 = extract<39:32>(v2833)
  t496 = extract<31:24>(v2833)
  t497 = extract<23:16>(v2833)
  t498 = extract<15:8>(v2833)
  t499 = (v4070 - v4077)
  t500 = (0x1 & ((v4008 == 1) ? 0x1 : 0x0))
  t501 = zext<?>(v4091)
  t502 = (extract<31:0>(v4089) & v4092)
  t503 = extract<63:56>(v4096)
  t504 = extract<55:48>(v4096)
  t505 = extract<47:40>(v4096)
  t506 = extract<39:32>(v4096)
  t507 = extract<31:24>(v4095)
  t508 = extract<23:16>(v4095)
  t509 = extract<15:8>(v4095)
  t510 = extract<63:56>(v4163)
  t511 = extract<55:48>(v4163)
  t512 = extract<47:40>(v4163)
  t513 = extract<39:32>(v4163)
  t514 = extract<31:24>(v4163)
  t515 = extract<23:16>(v4163)
  t516 = extract<15:8>(v4163)
  t517 = (v4968 - v4975)
  t518 = extract<63:56>(v5148)
  t519 = extract<55:48>(v5148)
  t520 = extract<47:40>(v5148)
  t521 = extract<39:32>(v5148)
  t522 = extract<31:24>(v5148)
  t523 = extract<23:16>(v5148)
  t524 = extract<15:8>(v5148)
  t525 = extract<63:56>(v5156)
  t526 = extract<55:48>(v5156)
  t527 = extract<47:40>(v5156)
  t528 = extract<39:32>(v5156)
  t529 = extract<31:24>(v5156)
  t530 = extract<23:16>(v5156)
  t531 = extract<15:8>(v5156)
  t532 = extract<63:56>(v5266)
  t533 = extract<55:48>(v5266)
  t534 = extract<47:40>(v5266)
  t535 = extract<39:32>(v5266)
  t536 = extract<31:24>(v5266)
  t537 = extract<23:16>(v5266)
  t538 = extract<15:8>(v5266)
  t539 = extract<63:56>(v5423)
  t540 = extract<55:48>(v5423)
  t541 = extract<47:40>(v5423)
  t542 = extract<39:32>(v5423)
  t543 = extract<31:24>(v5423)
  t544 = extract<23:16>(v5423)
  t545 = extract<15:8>(v5423)
  t546 = extract<63:56>(v5636)
  t547 = extract<55:48>(v5636)
  t548 = extract<47:40>(v5636)
  t549 = extract<39:32>(v5636)
  t550 = extract<31:24>(v5636)
  t551 = extract<23:16>(v5636)
  t552 = extract<15:8>(v5636)
  t553 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t554 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t555 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t556 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t557 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5505, v5506, v5507, v5508, v5509, v5510, v5511, v5512)
  t558 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t559 = concat(v5432, v5433, v5434, v5435, v5436, v5437, v5438, v5439, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t560 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t561 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t562 = concat(v5288, v5289, v5290, v5291, v5292, v5293, v5294, v5295, v5277, v5278, v5279, v5280, v5281, v5282, v5283, v5284)
  t563 = extract<63:56>(v6633)
  t564 = extract<55:48>(v6633)
  t565 = extract<47:40>(v6633)
  t566 = extract<39:32>(v6633)
  t567 = extract<31:24>(v6633)
  t568 = extract<23:16>(v6633)
  t569 = extract<15:8>(v6633)
  t570 = extract<63:56>(v6654)
  t571 = extract<55:48>(v6654)
  t572 = extract<47:40>(v6654)
  t573 = extract<39:32>(v6654)
  t574 = extract<31:24>(v6654)
  t575 = extract<23:16>(v6654)
  t576 = extract<15:8>(v6654)
  t577 = extract<63:56>(v5789)
  t578 = extract<55:48>(v5789)
  t579 = extract<47:40>(v5789)
  t580 = extract<39:32>(v5789)
  t581 = extract<31:24>(v5789)
  t582 = extract<23:16>(v5789)
  t583 = extract<15:8>(v5789)
  t584 = extract<63:56>(v6715)
  t585 = extract<55:48>(v6715)
  t586 = extract<47:40>(v6715)
  t587 = extract<39:32>(v6715)
  t588 = extract<31:24>(v6715)
  t589 = extract<23:16>(v6715)
  t590 = extract<15:8>(v6715)
  t591 = extract<63:56>(v6728)
  t592 = extract<55:48>(v6728)
  t593 = extract<47:40>(v6728)
  t594 = extract<39:32>(v6728)
  t595 = extract<31:24>(v6728)
  t596 = extract<23:16>(v6728)
  t597 = extract<15:8>(v6728)
  t598 = (v6749 - v6751)
  t599 = ((v6755 == 1) ? 0x1 : 0x0)
  t600 = (v6749 - v6765)
  t601 = extract<63:56>(v6747)
  t602 = extract<55:48>(v6747)
  t603 = extract<47:40>(v6747)
  t604 = extract<39:32>(v6747)
  t605 = extract<31:24>(v6747)
  t606 = extract<23:16>(v6747)
  t607 = extract<15:8>(v6747)
  t608 = extract<63:56>(v6840)
  t609 = extract<55:48>(v6840)
  t610 = extract<47:40>(v6840)
  t611 = extract<39:32>(v6840)
  t612 = extract<31:24>(v6840)
  t613 = extract<23:16>(v6840)
  t614 = extract<15:8>(v6840)
  t615 = extract<63:56>(v6743)
  t616 = extract<55:48>(v6743)
  t617 = extract<47:40>(v6743)
  t618 = extract<39:32>(v6743)
  t619 = extract<31:24>(v6743)
  t620 = extract<23:16>(v6743)
  t621 = extract<15:8>(v6743)
  t622 = extract<63:56>(v6917)
  t623 = extract<55:48>(v6917)
  t624 = extract<47:40>(v6917)
  t625 = extract<39:32>(v6917)
  t626 = extract<31:24>(v6917)
  t627 = extract<23:16>(v6917)
  t628 = extract<15:8>(v6917)
  t629 = extract<63:56>(v6930)
  t630 = extract<55:48>(v6930)
  t631 = extract<47:40>(v6930)
  t632 = extract<39:32>(v6930)
  t633 = extract<31:24>(v6930)
  t634 = extract<23:16>(v6930)
  t635 = extract<15:8>(v6930)
  t636 = (v6749 - v7039)
  t637 = (v6749 - v7051)
  t638 = (((v7043 == 1) ? 0x1 : 0x0) | (((~(v6776) & ~(v6780)) == 1) ? 0x1 : 0x0))
  t639 = zext<?>(v7270)
  t640 = extract<63:56>(v7286)
  t641 = extract<55:48>(v7286)
  t642 = extract<47:40>(v7286)
  t643 = extract<39:32>(v7286)
  t644 = extract<31:24>(v7286)
  t645 = extract<23:16>(v7286)
  t646 = extract<15:8>(v7286)
  t647 = extract<63:56>(v7190)
  t648 = extract<55:48>(v7190)
  t649 = extract<47:40>(v7190)
  t650 = extract<39:32>(v7190)
  t651 = extract<31:24>(v7190)
  t652 = extract<23:16>(v7190)
  t653 = extract<15:8>(v7190)
  t654 = (v6749 - v7677)
  t655 = extract<31:0>(v6749)
  t656 = (v7881 & extract<31:0>(v7694))
  t657 = extract<63:56>(v7885)
  t658 = extract<55:48>(v7885)
  t659 = extract<47:40>(v7885)
  t660 = extract<39:32>(v7885)
  t661 = extract<31:24>(v7884)
  t662 = extract<23:16>(v7884)
  t663 = extract<15:8>(v7884)
  t664 = (v7984 - v7991)
  t665 = ((((~(v7688) & ~(v7692)) == 1) ? 0x1 : 0x0) & ((v7922 == 1) ? 0x1 : 0x0))
  t666 = zext<?>(v8005)
  t667 = (extract<31:0>(v8003) & v8006)
  t668 = extract<63:56>(v8010)
  t669 = extract<55:48>(v8010)
  t670 = extract<47:40>(v8010)
  t671 = extract<39:32>(v8010)
  t672 = extract<31:24>(v8009)
  t673 = extract<23:16>(v8009)
  t674 = extract<15:8>(v8009)
  t675 = extract<63:56>(v8077)
  t676 = extract<55:48>(v8077)
  t677 = extract<47:40>(v8077)
  t678 = extract<39:32>(v8077)
  t679 = extract<31:24>(v8077)
  t680 = extract<23:16>(v8077)
  t681 = extract<15:8>(v8077)
  t682 = extract<31:0>(v8322)
  t683 = ((((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6749))
  t684 = zext<?>(v8344)
  t685 = extract<63:56>(v8346)
  t686 = extract<55:48>(v8346)
  t687 = extract<47:40>(v8346)
  t688 = extract<39:32>(v8346)
  t689 = extract<31:24>(v8345)
  t690 = extract<23:16>(v8345)
  t691 = extract<15:8>(v8345)
  t692 = extract<31:0>(v8770)
  t693 = ((((~(v6776) & ~(v6780)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6749))
  t694 = zext<?>(v8802)
  t695 = extract<63:56>(v8804)
  t696 = extract<55:48>(v8804)
  t697 = extract<47:40>(v8804)
  t698 = extract<39:32>(v8804)
  t699 = extract<31:24>(v8803)
  t700 = extract<23:16>(v8803)
  t701 = extract<15:8>(v8803)
  t702 = (v8888 - v8895)
  t703 = extract<63:56>(v8916)
  t704 = extract<55:48>(v8916)
  t705 = extract<47:40>(v8916)
  t706 = extract<39:32>(v8916)
  t707 = extract<31:24>(v8916)
  t708 = extract<23:16>(v8916)
  t709 = extract<15:8>(v8916)
  t710 = (((v8826 == 1) ? 0x1 : 0x0) & (((~(v6776) & ~(v6780)) == 1) ? 0x1 : 0x0))
  t711 = zext<?>(v8969)
  t712 = (extract<31:0>(v8929) & v8970)
  t713 = extract<63:56>(v9071)
  t714 = extract<55:48>(v9071)
  t715 = extract<47:40>(v9071)
  t716 = extract<39:32>(v9071)
  t717 = extract<31:24>(v9071)
  t718 = extract<23:16>(v9071)
  t719 = extract<15:8>(v9071)
  t720 = (~(extract<7:0>(v6749)) | ((v6755 == 1) ? 0x1 : 0x0))
  t721 = zext<?>(v9170)
  t722 = (v9171 & 0x1)
  t723 = extract<63:56>(v9079)
  t724 = extract<55:48>(v9079)
  t725 = extract<47:40>(v9079)
  t726 = extract<39:32>(v9079)
  t727 = extract<31:24>(v9079)
  t728 = extract<23:16>(v9079)
  t729 = extract<15:8>(v9079)
  t730 = extract<63:56>(v9193)
  t731 = extract<55:48>(v9193)
  t732 = extract<47:40>(v9193)
  t733 = extract<39:32>(v9193)
  t734 = extract<31:24>(v9193)
  t735 = extract<23:16>(v9193)
  t736 = extract<15:8>(v9193)
  t737 = extract<63:56>(v9350)
  t738 = extract<55:48>(v9350)
  t739 = extract<47:40>(v9350)
  t740 = extract<39:32>(v9350)
  t741 = extract<31:24>(v9350)
  t742 = extract<23:16>(v9350)
  t743 = extract<15:8>(v9350)
  t744 = extract<63:56>(v9423)
  t745 = extract<55:48>(v9423)
  t746 = extract<47:40>(v9423)
  t747 = extract<39:32>(v9423)
  t748 = extract<31:24>(v9423)
  t749 = extract<23:16>(v9423)
  t750 = extract<15:8>(v9423)
  t751 = extract<63:56>(v9476)
  t752 = extract<55:48>(v9476)
  t753 = extract<47:40>(v9476)
  t754 = extract<39:32>(v9476)
  t755 = extract<31:24>(v9476)
  t756 = extract<23:16>(v9476)
  t757 = extract<15:8>(v9476)
  t758 = extract<63:56>(v9563)
  t759 = extract<55:48>(v9563)
  t760 = extract<47:40>(v9563)
  t761 = extract<39:32>(v9563)
  t762 = extract<31:24>(v9563)
  t763 = extract<23:16>(v9563)
  t764 = extract<15:8>(v9563)
  t765 = extract<63:56>(v9604)
  t766 = extract<55:48>(v9604)
  t767 = extract<47:40>(v9604)
  t768 = extract<39:32>(v9604)
  t769 = extract<31:24>(v9604)
  t770 = extract<23:16>(v9604)
  t771 = extract<15:8>(v9604)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424d4162: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418ffbd1: mov rbp, rsp
    rbp = v2783;

    // 0x1418ffbdb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1418ffbe3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1418ffbec: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1418ffbf1: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1418ffbf9: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1418ffc01: mov r8, r12
    r8 = v2673;

    // 0x1418ffc04: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x1418ffc38: mov rax, r11
    rax = v2835;

    // 0x1418ffc62: mov r9, qword ptr [r8 + 0xc0]
    r9 = v2390;

    // 0x1418ffc6d: mov rsi, qword ptr [r8 + 0xe8]
    rsi = v2051;

    // 0x1418ffc78: mov r14, qword ptr [r8 + 0xf0]
    r14 = v2406;

    // 0x1418ffc7f: mov rsi, qword ptr [r8 + 0x198]
    rsi = v2729;

    // 0x1418ffcb2: mov r8, rdi
    r8 = v2999;

    // 0x1418ffccf: mov rsi, r8
    rsi = v3007;

    // 0x1418ffcf1: mov rdi, r9
    rdi = v2924;

    // 0x1418ffcf4: mov r10, r9
    r10 = v2924;

    // 0x1418ffd3d: mov rsi, rdi
    rsi = v3158;

    // 0x1418ffd54: mov rax, rbx
    rax = v2833;

    // 0x1418ffd57: sub rax, rcx
    rax = t1;

    // 0x1418ffd5a: imul rax, rsi
    rax = v3192;

    // 0x1418ffd5e: sub rdi, rax
    rdi = t2;

    // 0x1418ffd6b: add rsi, rdi
    rsi = t3;

    // 0x1418ffdac: add rdi, r10
    rdi = v3276;

    // 0x1418ffdaf: add rax, rcx
    rax = t4;

    // 0x1418ffde8: add r10, r9
    r10 = v3366;

    // 0x1418ffdf9: mov r8, r14
    r8 = v2943;

    // 0x1418ffdfc: xor r8, r9
    r8 = v3393;

    // 0x1418ffe03: mov rcx, r8
    rcx = v3404;

    // 0x1418ffe0a: mov r10, r8
    r10 = v3404;

    // 0x1418ffe21: mov rbx, r14
    rbx = v2943;

    // 0x1418ffe24: xor rbx, r11
    rbx = v3440;

    // 0x1418ffe2b: mov rcx, rbx
    rcx = v3451;

    // 0x1418ffe32: mov r8, rbx
    r8 = v3451;

    // 0x1418ffe54: mov rbx, r14
    rbx = v2943;

    // 0x1418ffe57: xor rbx, r11
    rbx = v3502;

    // 0x1418ffe5e: mov rcx, rbx
    rcx = v3513;

    // 0x1418ffe65: mov r15, rbx
    r15 = v3513;

    // 0x1418ffe6c: shr r15, cl
    r15 = v3528;

    // 0x1418ffe9d: mov rbx, r14
    rbx = v2943;

    // 0x1418ffea0: xor rbx, r11
    rbx = v3579;

    // 0x1418ffea7: mov rcx, rbx
    rcx = v3590;

    // 0x1418ffeae: mov r15, rbx
    r15 = v3590;

    // 0x1418ffee5: mov r11, r14
    r11 = v2943;

    // 0x1418ffee8: xor r11, r10
    r11 = v3666;

    // 0x1418ffeef: mov rcx, r11
    rcx = v3677;

    // 0x1418ffef6: mov r15, r11
    r15 = v3677;

    // 0x1418fff43: mov rdi, rdx
    rdi = v2831;

    // 0x1418fff46: xor rdi, r9
    rdi = t5;

    // 0x1418fff49: imul rdi, r9
    rdi = t6;

    // 0x1418fff4d: mov rcx, rdi
    rcx = v3795;

    // 0x1418fff50: shr rcx, 0x3c
    rcx = t7;

    // 0x1418fff54: mov r8, rdi
    r8 = v3795;

    // 0x1418fff57: shr r8, 0x20
    r8 = t8;

    // 0x1418fff5b: shr r8, cl
    r8 = t9;

    // 0x1418fff5e: xor r8, rdi
    r8 = t10;

    // 0x1418fff6b: mov r11, rdx
    r11 = v2831;

    // 0x1418fff6e: xor r11, r10
    r11 = t11;

    // 0x1418fff71: imul r11, r10
    r11 = t12;

    // 0x1418fff75: mov rcx, r11
    rcx = v3842;

    // 0x1418fff78: shr rcx, 0x3c
    rcx = t13;

    // 0x1418fff7c: mov rdi, r11
    rdi = v3842;

    // 0x1418fff7f: shr rdi, 0x20
    rdi = t14;

    // 0x1418fff83: shr rdi, cl
    rdi = t15;

    // 0x1418fff86: imul r8, r9
    r8 = t16;

    // 0x1418fff8a: xor rdi, r11
    rdi = t17;

    // 0x1418fff8d: imul rdi, r10
    rdi = t18;

    // 0x1418fff91: xor r8, rdi
    r8 = t19;

    // 0x1418fff9e: mov r10, rdx
    r10 = v2831;

    // 0x1418fffa1: xor r10, r9
    r10 = t20;

    // 0x1418fffa4: imul r10, r9
    r10 = t21;

    // 0x1418fffa8: mov rcx, r10
    rcx = v3904;

    // 0x1418fffab: shr rcx, 0x3c
    rcx = t22;

    // 0x1418fffaf: mov r11, r10
    r11 = v3904;

    // 0x1418fffb2: shr r11, 0x20
    r11 = t23;

    // 0x1418fffb6: shr r11, cl
    r11 = t24;

    // 0x1418fffc3: xor rcx, r8
    rcx = t25;

    // 0x1418fffc6: xor r11, r10
    r11 = t26;

    // 0x1418fffc9: imul r11, r9
    r11 = t27;

    // 0x1418fffcd: xor r11, rdi
    r11 = t28;

    // 0x1418fffda: xor r9, r11
    r9 = t29;

    // 0x1418ffff1: sub r8, rax
    r8 = v3989;

    // 0x1418ffff4: imul r8, r10
    r8 = v3991;

    // 0x1418ffff8: or r9, rcx
    r9 = t30;

    // 0x1418ffffb: sete bl
    rbx = t31;

    // 0x141900008: mov r10, rdx
    r10 = v2831;

    // 0x14190000b: xor r10, r9
    r10 = t32;

    // 0x14190000e: imul r10, r9
    r10 = t33;

    // 0x141900012: mov rcx, r10
    rcx = v4023;

    // 0x141900015: shr rcx, 0x3c
    rcx = t34;

    // 0x141900019: mov r11, r10
    r11 = v4023;

    // 0x14190001c: shr r11, 0x20
    r11 = t35;

    // 0x141900020: shr r11, cl
    r11 = t36;

    // 0x141900023: xor r11, r10
    r11 = t37;

    // 0x141900026: imul r11, r9
    r11 = t38;

    // 0x14190002a: and sil, bl
    rsi = t39;

    // 0x14190002d: xor r11, rdi
    r11 = t40;

    // 0x141900043: sete r9b
    r9 = t41;

    // 0x141900047: movzx ecx, sil
    rcx = t42;

    // 0x14190004b: and r9d, ecx
    r9 = t43;

    // 0x14190005c: xor rdx, rsi
    rdx = t44;

    // 0x14190005f: imul rdx, rsi
    rdx = t45;

    // 0x141900063: mov rcx, rdx
    rcx = v4123;

    // 0x141900066: shr rcx, 0x3c
    rcx = t46;

    // 0x14190006a: mov r10, rdx
    r10 = v4123;

    // 0x14190006d: shr r10, 0x20
    r10 = t47;

    // 0x141900071: shr r10, cl
    r10 = t48;

    // 0x141900074: xor r10, rdx
    r10 = t49;

    // 0x141900077: imul r10, rsi
    r10 = t50;

    // 0x14190007b: xor r10, rdi
    r10 = t51;

    // 0x141900082: add r8, rax
    r8 = v3999;

    // 0x141900085: mov rax, r10
    rax = v4163;

    // 0x141900088: sub rax, r8
    rax = t52;

    // 0x141900095: add r15, rax
    r15 = t53;

    // 0x1419000a2: mov rsi, r14
    rsi = v2943;

    // 0x1419000a5: xor rsi, rax
    rsi = v4209;

    // 0x1419000ac: mov rcx, rsi
    rcx = v4220;

    // 0x1419000b3: mov rdx, rsi
    rdx = v4220;

    // 0x1419000bd: imul r15, r9
    r15 = t54;

    // 0x1419000c1: add r15, r8
    r15 = t55;

    // 0x1419000d5: mov r8, r14
    r8 = v2943;

    // 0x1419000d8: mov rdi, r14
    rdi = v2943;

    // 0x1419000db: xor r8, rsi
    r8 = v4272;

    // 0x1419000e2: mov rcx, r8
    rcx = v4285;

    // 0x1419000e9: mov rax, r8
    rax = v4285;

    // 0x141900107: mov r8, r14
    r8 = v2943;

    // 0x14190010a: xor r8, rsi
    r8 = v4332;

    // 0x141900111: mov rcx, r8
    rcx = v4343;

    // 0x141900118: mov r9, r8
    r9 = v4343;

    // 0x141900146: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3158;

    // 0x141900159: sub r14, r15
    r14 = t56;

    // 0x141900164: imul r14, r8
    r14 = v4421;

    // 0x14190017f: mov r8, rdi
    r8 = v4276;

    // 0x141900182: xor r8, rsi
    r8 = v4462;

    // 0x141900189: mov rcx, r8
    rcx = v4484;

    // 0x141900190: mov r9, r8
    r9 = v4484;

    // 0x1419001cf: mov rsi, rdi
    rsi = v4276;

    // 0x1419001d2: xor rsi, rdx
    rsi = v4565;

    // 0x1419001d9: mov rcx, rsi
    rcx = v4576;

    // 0x1419001e0: mov rdi, rsi
    rdi = v4576;

    // 0x1419001f8: mov rax, rdi
    rax = v4616;

    // 0x1419001fb: sub rax, r15
    rax = t57;

    // 0x1419001fe: sub rax, r14
    rax = t58;

    // 0x14190020b: add r10, rax
    r10 = t59;

    // 0x141900218: mov r11, qword ptr [rbp - 0x20]
    r11 = v2930;

    // 0x14190021c: mov r8, r11
    r8 = v4664;

    // 0x14190021f: xor r8, rdi
    r8 = t60;

    // 0x141900222: imul r8, rdi
    r8 = t61;

    // 0x141900226: mov rcx, r8
    rcx = v4675;

    // 0x141900229: shr rcx, 0x3c
    rcx = t62;

    // 0x14190022d: mov rdx, r8
    rdx = v4675;

    // 0x141900230: shr rdx, 0x20
    rdx = t63;

    // 0x141900234: shr rdx, cl
    rdx = t64;

    // 0x141900241: mov rax, r11
    rax = v4664;

    // 0x141900244: xor rax, r9
    rax = t65;

    // 0x141900247: imul rax, r9
    rax = t66;

    // 0x14190024b: mov rcx, rax
    rcx = v4715;

    // 0x14190024e: shr rcx, 0x3c
    rcx = t67;

    // 0x141900252: mov rbx, rax
    rbx = v4715;

    // 0x141900255: shr rbx, 0x20
    rbx = t68;

    // 0x141900259: shr rbx, cl
    rbx = t69;

    // 0x14190025c: xor rdx, r8
    rdx = t70;

    // 0x14190025f: imul rdx, rdi
    rdx = t71;

    // 0x141900263: xor rbx, rax
    rbx = t72;

    // 0x141900266: imul rbx, r9
    rbx = t73;

    // 0x14190026a: xor rbx, rdx
    rbx = t74;

    // 0x141900277: xor r9, rbx
    r9 = t75;

    // 0x141900284: mov rdi, r11
    rdi = v4664;

    // 0x141900287: xor rdi, rax
    rdi = t76;

    // 0x14190028a: imul rdi, rax
    rdi = t77;

    // 0x14190028e: mov rcx, rdi
    rcx = v4793;

    // 0x141900291: shr rcx, 0x3c
    rcx = t78;

    // 0x141900295: mov r8, rdi
    r8 = v4793;

    // 0x141900298: shr r8, 0x20
    r8 = t79;

    // 0x14190029c: shr r8, cl
    r8 = t80;

    // 0x14190029f: xor r8, rdi
    r8 = t81;

    // 0x1419002a2: imul r8, rax
    r8 = t82;

    // 0x1419002a6: xor r8, rdx
    r8 = t83;

    // 0x1419002b3: xor rcx, r8
    rcx = t84;

    // 0x1419002ba: mov rax, qword ptr [rbp - 0x50]
    rax = v2872;

    // 0x1419002c3: lea r8, [r14 + r10]
    r8 = v4442;

    // 0x1419002c7: add r8, r15
    r8 = t85;

    // 0x1419002d4: sub rsi, r8
    rsi = t86;

    // 0x1419002e2: or rcx, r9
    rcx = t87;

    // 0x1419002e5: sete bl
    rbx = t88;

    // 0x1419002f4: mov r13, r11
    r13 = v4664;

    // 0x1419002f7: xor r13, rdi
    r13 = t89;

    // 0x1419002fa: imul r13, rdi
    r13 = t90;

    // 0x1419002fe: mov rcx, r13
    rcx = v4928;

    // 0x141900301: shr rcx, 0x3c
    rcx = t91;

    // 0x141900305: mov r9, r13
    r9 = v4928;

    // 0x141900308: shr r9, 0x20
    r9 = t92;

    // 0x14190030c: shr r9, cl
    r9 = t93;

    // 0x14190030f: xor r9, r13
    r9 = t94;

    // 0x141900312: imul r9, rdi
    r9 = t95;

    // 0x141900316: xor r9, rdx
    r9 = t96;

    // 0x141900333: mov rax, qword ptr [rbp - 0x18]
    rax = v3374;

    // 0x14190033f: sete r13b
    r13 = t97;

    // 0x14190034d: xor r11, rdi
    r11 = t98;

    // 0x141900350: imul r11, rdi
    r11 = t99;

    // 0x141900354: mov rcx, r11
    rcx = v5020;

    // 0x141900357: shr rcx, 0x3c
    rcx = t100;

    // 0x14190035b: mov r9, r11
    r9 = v5020;

    // 0x14190035e: shr r9, 0x20
    r9 = t101;

    // 0x141900362: shr r9, cl
    r9 = t102;

    // 0x14190036b: xor r9, r11
    r9 = t103;

    // 0x14190036e: imul r9, rdi
    r9 = t104;

    // 0x141900372: xor r9, rdx
    r9 = t105;

    // 0x141900375: sub r9, r15
    r9 = t106;

    // 0x141900378: sub r9, r14
    r9 = t107;

    // 0x14190037b: sub r9, r10
    r9 = v5084;

    // 0x14190037e: sub r9, rsi
    r9 = v5092;

    // 0x14190038b: add rcx, r9
    rcx = t108;

    // 0x14190038e: add r8, qword ptr [rbp - 0x28]
    r8 = t109;

    // 0x141900392: add r8, rsi
    r8 = v5118;

    // 0x14190039f: add rax, r8
    rax = t110;

    // 0x1419003a6: add rax, rcx
    rax = v5136;

    // 0x1419003a9: mov r9, rax
    r9 = v5148;

    // 0x1419003bd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2818;

    // 0x1419003c1: sub rcx, rax
    rcx = t111;

    // 0x1419003ce: add rdx, rcx
    rdx = t112;

    // 0x141900413: or rsi, r13
    rsi = v5248;

    // 0x141900416: imul rdx, rsi
    rdx = v5190;

    // 0x14190041a: add r8, rdx
    r8 = t113;

    // 0x14190041d: mov r12, qword ptr [rbp - 0x90]
    r12 = v2837;

    // 0x14190042d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2833;

    // 0x141900431: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2945;

    // 0x141900438: sub rbx, r9
    rbx = t114;

    // 0x14190043b: mov r8, qword ptr [rbp - 0x60]
    r8 = v3971;

    // 0x14190043f: mov r15, qword ptr [rbp - 0x58]
    r15 = v4096;

    // 0x141900443: or r8, r15
    r8 = t115;

    // 0x141900446: mov r11, qword ptr [rbp - 0x38]
    r11 = v4429;

    // 0x14190044a: or r11, qword ptr [rbp - 0x10]
    r11 = v5321;

    // 0x141900458: imul rdx, r8
    rdx = t116;

    // 0x14190046d: imul r14, r8
    r14 = t117;

    // 0x141900471: or r8, r11
    r8 = t118;

    // 0x141900474: imul r8, rbx
    r8 = t119;

    // 0x141900478: mov rax, qword ptr [rbp - 0x98]
    rax = v3007;

    // 0x141900482: add r9, r8
    r9 = t120;

    // 0x141900485: sub rax, r8
    rax = t121;

    // 0x141900488: sub rbx, r8
    rbx = t122;

    // 0x14190048b: mov r8, rbx
    r8 = v5387;

    // 0x14190048e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4884;

    // 0x141900496: add r9, rax
    r9 = v5371;

    // 0x141900499: sub r8, rax
    r8 = v5395;

    // 0x1419004a0: add r8, r9
    r8 = v5403;

    // 0x1419004ab: mov r8, qword ptr [rbp - 0x40]
    r8 = v4276;

    // 0x1419004af: mov rax, qword ptr [rbp - 0x78]
    rax = v2835;

    // 0x1419004b9: mov r9, r8
    r9 = v5454;

    // 0x1419004c9: imul r8, rsi
    r8 = v5466;

    // 0x1419004e8: mov rax, qword ptr [rbp - 0x18]
    rax = v4996;

    // 0x141900509: imul rcx, r11
    rcx = v5527;

    // 0x141900522: add rcx, qword ptr [rbp - 0x68]
    rcx = t123;

    // 0x141900526: imul rcx, r15
    rcx = t124;

    // 0x14190052a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2805;

    // 0x14190052e: mov r8, qword ptr [rbp - 0x88]
    r8 = v2924;

    // 0x141900538: add rcx, rdi
    rcx = t125;

    // 0x14190053b: sub r10, rcx
    r10 = t126;

    // 0x141900548: add rsi, r10
    rsi = t127;

    // 0x14190054b: imul rsi, r11
    rsi = v5612;

    // 0x14190054f: add rsi, rcx
    rsi = t128;

    // 0x14190055c: lea rcx, [rax + rsi]
    rcx = t129;

    // 0x141900560: add rcx, 0x74487
    rcx = t130;

    // 0x141900585: add rdi, rcx
    rdi = v5669;

    // 0x14190059a: add rax, r14
    rax = t131;

    // 0x14190059d: imul rax, r11
    rax = v5698;

    // 0x1419005a1: or r13, rbx
    r13 = v5397;

    // 0x1419005a4: sub r14, rax
    r14 = t132;

    // 0x1419005b1: add rcx, r14
    rcx = t133;

    // 0x1419005b8: add rdx, r8
    rdx = t134;

    // 0x1419005bb: add rdx, rax
    rdx = t135;

    // 0x1419005be: add rdx, rcx
    rdx = v5747;

    // 0x1419005cb: add rax, rdx
    rax = t136;

    // 0x1419005ce: add rax, qword ptr [rbp - 0x20]
    rax = t137;

    // 0x1419005d9: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5636;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5677;

    // 0x14038d65a: mov rsp, r12
    rsp = v5274;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t138;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t139;
    zmm0 = t140;
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;
    zmm0 = t147;
    zmm0 = t148;

    // 0x14038d675: add rsp, rax
    rsp = t149;

    // 0x14038d691: mov r12, rsp
    r12 = v6601;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t150;

    // 0x14038d698: sub rsp, 8
    rsp = t151;

    // 0x14140cac1: mov rax, qword ptr [r12]
    rax = v5156;

    // 0x14140cacf: add rcx, rax
    rcx = t152;

    // 0x14140cae0: add rdx, rax
    rdx = t153;

    // 0x14140caeb: add rcx, qword ptr [r12 + 0xc0]
    rcx = t154;

    // 0x14140cafd: add rax, rcx
    rax = t155;

    // 0x1418ffbd0: push rbp
    rsp = t156;

    // 0x1418ffbd1: mov rbp, rsp
    rbp = v6693;

    // 0x1418ffbd4: sub rsp, 0xa8
    rsp = t157;

    // 0x1418ffbdb: mov rax, qword ptr [r12]
    rax = v6633;

    // 0x1418ffbe3: mov rax, qword ptr [r12 + 8]
    rax = v5266;

    // 0x1418ffbec: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1418ffbf1: mov rbx, qword ptr [r12 + 0x88]
    rbx = v5423;

    // 0x1418ffc01: mov r8, r12
    r8 = v6610;

    // 0x1418ffc04: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v6654;

    // 0x1418ffc2d: seta r13b
    r13 = t158;

    // 0x1418ffc31: lea rcx, [rbp - 0xa8]
    rcx = t159;

    // 0x1418ffc38: mov rax, r11
    rax = v6745;

    // 0x1418ffc3b: sub rax, rcx
    rax = t160;

    // 0x1418ffc48: xor rsi, r12
    rsi = t161;

    // 0x1418ffc4b: add rsi, rax
    rsi = t162;

    // 0x1418ffc58: add rdi, rsi
    rdi = t163;

    // 0x1418ffc69: imul rdi, r13
    rdi = t164;

    // 0x1418ffc6d: mov rsi, qword ptr [r8 + 0xe8]
    rsi = v2051;

    // 0x1418ffc9f: xor rsi, r12
    rsi = t165;

    // 0x1418ffcaf: add rdi, rsi
    rdi = t166;

    // 0x1418ffcb2: mov r8, rdi
    r8 = v6909;

    // 0x1418ffcbf: xor rsi, r12
    rsi = t167;

    // 0x1418ffccc: add rdi, rsi
    rdi = t168;

    // 0x1418ffccf: mov rsi, r8
    rsi = v6917;

    // 0x1418ffcd9: sub rsi, rcx
    rsi = t169;

    // 0x1418ffcdc: imul rsi, r13
    rsi = t170;

    // 0x1418ffcee: xor rsi, r12
    rsi = t171;

    // 0x1418ffcf1: mov rdi, r9
    rdi = v6834;

    // 0x1418ffcf4: mov r10, r9
    r10 = v6834;

    // 0x1418ffcfe: sub rdi, rcx
    rdi = t172;

    // 0x1418ffd01: add rdi, rsi
    rdi = t173;

    // 0x1418ffd0e: add rsi, rdi
    rsi = t174;

    // 0x1418ffd11: imul rsi, r13
    rsi = t175;

    // 0x1418ffd26: setb r8b
    r8 = t176;

    // 0x1418ffd39: seta dil
    rdi = t177;

    // 0x1418ffd3d: mov rsi, rdi
    rsi = v7068;

    // 0x1418ffd4e: xor rdi, r12
    rdi = t178;

    // 0x1418ffd51: add rdi, rax
    rdi = t179;

    // 0x1418ffd54: mov rax, rbx
    rax = v6743;

    // 0x1418ffd57: sub rax, rcx
    rax = t180;

    // 0x1418ffd5a: imul rax, rsi
    rax = t181;

    // 0x1418ffd5e: sub rdi, rax
    rdi = t182;

    // 0x1418ffd6b: add rsi, rdi
    rsi = t183;

    // 0x1418ffd78: xor r9, r12
    r9 = t184;

    // 0x1418ffd85: xor rdi, r12
    rdi = t185;

    // 0x1418ffd88: add rdi, r10
    rdi = t186;

    // 0x1418ffd8b: sub rdi, r9
    rdi = t187;

    // 0x1418ffd98: add r10, rdi
    r10 = t188;

    // 0x1418ffda5: add rdi, r9
    rdi = t189;

    // 0x1418ffda8: imul r10, r13
    r10 = t190;

    // 0x1418ffdac: add rdi, r10
    rdi = t191;

    // 0x1418ffdaf: add rax, rcx
    rax = t192;

    // 0x1418ffdbc: xor r10, r12
    r10 = t193;

    // 0x1418ffdc3: sub rcx, r11
    rcx = t194;

    // 0x1418ffdc6: sub rcx, r10
    rcx = t195;

    // 0x1418ffdd3: add r9, rcx
    r9 = t196;

    // 0x1418ffdd6: or r8b, r13b
    r8 = t197;

    // 0x1418ffddd: movzx ecx, r8b
    rcx = t198;

    // 0x1418ffde1: imul r9, rcx
    r9 = t199;

    // 0x1418ffde5: add r10, r11
    r10 = t200;

    // 0x1418ffde8: add r10, r9
    r10 = t201;

    // 0x1418ffdf9: mov r8, r14
    r8 = v6853;

    // 0x1418ffdfc: xor r8, r9
    r8 = v7305;

    // 0x1418ffe03: mov rcx, r8
    rcx = v7316;

    // 0x1418ffe0a: mov r10, r8
    r10 = v7316;

    // 0x1418ffe21: mov rbx, r14
    rbx = v6853;

    // 0x1418ffe24: xor rbx, r11
    rbx = v7352;

    // 0x1418ffe2b: mov rcx, rbx
    rcx = v7363;

    // 0x1418ffe32: mov r8, rbx
    r8 = v7363;

    // 0x1418ffe54: mov rbx, r14
    rbx = v6853;

    // 0x1418ffe57: xor rbx, r11
    rbx = v7414;

    // 0x1418ffe5e: mov rcx, rbx
    rcx = v7425;

    // 0x1418ffe65: mov r15, rbx
    r15 = v7425;

    // 0x1418ffe6c: shr r15, cl
    r15 = v7440;

    // 0x1418ffe9d: mov rbx, r14
    rbx = v6853;

    // 0x1418ffea0: xor rbx, r11
    rbx = v7491;

    // 0x1418ffea7: mov rcx, rbx
    rcx = v7502;

    // 0x1418ffeae: mov r15, rbx
    r15 = v7502;

    // 0x1418ffecf: imul rsi, r13
    rsi = t202;

    // 0x1418ffee5: mov r11, r14
    r11 = v6853;

    // 0x1418ffee8: xor r11, r10
    r11 = v7578;

    // 0x1418ffeef: mov rcx, r11
    rcx = v7589;

    // 0x1418ffef6: mov r15, r11
    r15 = v7589;

    // 0x1418fff35: seta sil
    rsi = t203;

    // 0x1418fff43: mov rdi, rdx
    rdi = v6741;

    // 0x1418fff46: xor rdi, r9
    rdi = t204;

    // 0x1418fff49: imul rdi, r9
    rdi = t205;

    // 0x1418fff4d: mov rcx, rdi
    rcx = v7707;

    // 0x1418fff50: shr rcx, 0x3c
    rcx = t206;

    // 0x1418fff54: mov r8, rdi
    r8 = v7707;

    // 0x1418fff57: shr r8, 0x20
    r8 = t207;

    // 0x1418fff5b: shr r8, cl
    r8 = t208;

    // 0x1418fff5e: xor r8, rdi
    r8 = t209;

    // 0x1418fff6b: mov r11, rdx
    r11 = v6741;

    // 0x1418fff6e: xor r11, r10
    r11 = t210;

    // 0x1418fff71: imul r11, r10
    r11 = t211;

    // 0x1418fff75: mov rcx, r11
    rcx = v7754;

    // 0x1418fff78: shr rcx, 0x3c
    rcx = t212;

    // 0x1418fff7c: mov rdi, r11
    rdi = v7754;

    // 0x1418fff7f: shr rdi, 0x20
    rdi = t213;

    // 0x1418fff83: shr rdi, cl
    rdi = t214;

    // 0x1418fff86: imul r8, r9
    r8 = t215;

    // 0x1418fff8a: xor rdi, r11
    rdi = t216;

    // 0x1418fff8d: imul rdi, r10
    rdi = t217;

    // 0x1418fff91: xor r8, rdi
    r8 = t218;

    // 0x1418fff9e: mov r10, rdx
    r10 = v6741;

    // 0x1418fffa1: xor r10, r9
    r10 = t219;

    // 0x1418fffa4: imul r10, r9
    r10 = t220;

    // 0x1418fffa8: mov rcx, r10
    rcx = v7816;

    // 0x1418fffab: shr rcx, 0x3c
    rcx = t221;

    // 0x1418fffaf: mov r11, r10
    r11 = v7816;

    // 0x1418fffb2: shr r11, 0x20
    r11 = t222;

    // 0x1418fffb6: shr r11, cl
    r11 = t223;

    // 0x1418fffc3: xor rcx, r8
    rcx = t224;

    // 0x1418fffc6: xor r11, r10
    r11 = t225;

    // 0x1418fffc9: imul r11, r9
    r11 = t226;

    // 0x1418fffcd: xor r11, rdi
    r11 = t227;

    // 0x1418fffda: xor r9, r11
    r9 = t228;

    // 0x1418fffdd: mov r10d, r12d
    r10 = t229;

    // 0x1418fffe0: and r10d, esi
    r10 = t230;

    // 0x1418ffff1: sub r8, rax
    r8 = v7903;

    // 0x1418ffff4: imul r8, r10
    r8 = t231;

    // 0x1418ffff8: or r9, rcx
    r9 = t232;

    // 0x1418ffffb: sete bl
    rbx = t233;

    // 0x141900008: mov r10, rdx
    r10 = v6741;

    // 0x14190000b: xor r10, r9
    r10 = t234;

    // 0x14190000e: imul r10, r9
    r10 = t235;

    // 0x141900012: mov rcx, r10
    rcx = v7937;

    // 0x141900015: shr rcx, 0x3c
    rcx = t236;

    // 0x141900019: mov r11, r10
    r11 = v7937;

    // 0x14190001c: shr r11, 0x20
    r11 = t237;

    // 0x141900020: shr r11, cl
    r11 = t238;

    // 0x141900023: xor r11, r10
    r11 = t239;

    // 0x141900026: imul r11, r9
    r11 = t240;

    // 0x14190002a: and sil, bl
    rsi = t241;

    // 0x14190002d: xor r11, rdi
    r11 = t242;

    // 0x141900043: sete r9b
    r9 = t243;

    // 0x141900047: movzx ecx, sil
    rcx = t244;

    // 0x14190004b: and r9d, ecx
    r9 = t245;

    // 0x14190005c: xor rdx, rsi
    rdx = t246;

    // 0x14190005f: imul rdx, rsi
    rdx = t247;

    // 0x141900063: mov rcx, rdx
    rcx = v8037;

    // 0x141900066: shr rcx, 0x3c
    rcx = t248;

    // 0x14190006a: mov r10, rdx
    r10 = v8037;

    // 0x14190006d: shr r10, 0x20
    r10 = t249;

    // 0x141900071: shr r10, cl
    r10 = t250;

    // 0x141900074: xor r10, rdx
    r10 = t251;

    // 0x141900077: imul r10, rsi
    r10 = t252;

    // 0x14190007b: xor r10, rdi
    r10 = t253;

    // 0x141900082: add r8, rax
    r8 = v7913;

    // 0x141900085: mov rax, r10
    rax = v8077;

    // 0x141900088: sub rax, r8
    rax = t254;

    // 0x141900095: add r15, rax
    r15 = t255;

    // 0x1419000a2: mov rsi, r14
    rsi = v6853;

    // 0x1419000a5: xor rsi, rax
    rsi = v8123;

    // 0x1419000ac: mov rcx, rsi
    rcx = v8134;

    // 0x1419000b3: mov rdx, rsi
    rdx = v8134;

    // 0x1419000bd: imul r15, r9
    r15 = t256;

    // 0x1419000c1: add r15, r8
    r15 = t257;

    // 0x1419000d5: mov r8, r14
    r8 = v6853;

    // 0x1419000d8: mov rdi, r14
    rdi = v6853;

    // 0x1419000db: xor r8, rsi
    r8 = v8186;

    // 0x1419000e2: mov rcx, r8
    rcx = v8199;

    // 0x1419000e9: mov rax, r8
    rax = v8199;

    // 0x141900107: mov r8, r14
    r8 = v6853;

    // 0x14190010a: xor r8, rsi
    r8 = v8246;

    // 0x141900111: mov rcx, r8
    rcx = v8257;

    // 0x141900118: mov r9, r8
    r9 = v8257;

    // 0x141900146: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7068;

    // 0x14190014a: mov ebx, esi
    rbx = t258;

    // 0x14190014c: and bl, r12b
    rbx = t259;

    // 0x141900159: sub r14, r15
    r14 = t260;

    // 0x14190015c: movzx r8d, bl
    r8 = t261;

    // 0x141900164: imul r14, r8
    r14 = t262;

    // 0x14190017f: mov r8, rdi
    r8 = v8190;

    // 0x141900182: xor r8, rsi
    r8 = v8379;

    // 0x141900189: mov rcx, r8
    rcx = v8401;

    // 0x141900190: mov r9, r8
    r9 = v8401;

    // 0x1419001cf: mov rsi, rdi
    rsi = v8190;

    // 0x1419001d2: xor rsi, rdx
    rsi = v8482;

    // 0x1419001d9: mov rcx, rsi
    rcx = v8493;

    // 0x1419001e0: mov rdi, rsi
    rdi = v8493;

    // 0x1419001f8: mov rax, rdi
    rax = v8533;

    // 0x1419001fb: sub rax, r15
    rax = t263;

    // 0x1419001fe: sub rax, r14
    rax = t264;

    // 0x14190020b: add r10, rax
    r10 = t265;

    // 0x141900218: mov r11, qword ptr [rbp - 0x20]
    r11 = v6840;

    // 0x14190021c: mov r8, r11
    r8 = v8581;

    // 0x14190021f: xor r8, rdi
    r8 = t266;

    // 0x141900222: imul r8, rdi
    r8 = t267;

    // 0x141900226: mov rcx, r8
    rcx = v8592;

    // 0x141900229: shr rcx, 0x3c
    rcx = t268;

    // 0x14190022d: mov rdx, r8
    rdx = v8592;

    // 0x141900230: shr rdx, 0x20
    rdx = t269;

    // 0x141900234: shr rdx, cl
    rdx = t270;

    // 0x141900241: mov rax, r11
    rax = v8581;

    // 0x141900244: xor rax, r9
    rax = t271;

    // 0x141900247: imul rax, r9
    rax = t272;

    // 0x14190024b: mov rcx, rax
    rcx = v8632;

    // 0x14190024e: shr rcx, 0x3c
    rcx = t273;

    // 0x141900252: mov rbx, rax
    rbx = v8632;

    // 0x141900255: shr rbx, 0x20
    rbx = t274;

    // 0x141900259: shr rbx, cl
    rbx = t275;

    // 0x14190025c: xor rdx, r8
    rdx = t276;

    // 0x14190025f: imul rdx, rdi
    rdx = t277;

    // 0x141900263: xor rbx, rax
    rbx = t278;

    // 0x141900266: imul rbx, r9
    rbx = t279;

    // 0x14190026a: xor rbx, rdx
    rbx = t280;

    // 0x141900277: xor r9, rbx
    r9 = t281;

    // 0x141900284: mov rdi, r11
    rdi = v8581;

    // 0x141900287: xor rdi, rax
    rdi = t282;

    // 0x14190028a: imul rdi, rax
    rdi = t283;

    // 0x14190028e: mov rcx, rdi
    rcx = v8710;

    // 0x141900291: shr rcx, 0x3c
    rcx = t284;

    // 0x141900295: mov r8, rdi
    r8 = v8710;

    // 0x141900298: shr r8, 0x20
    r8 = t285;

    // 0x14190029c: shr r8, cl
    r8 = t286;

    // 0x14190029f: xor r8, rdi
    r8 = t287;

    // 0x1419002a2: imul r8, rax
    r8 = t288;

    // 0x1419002a6: xor r8, rdx
    r8 = t289;

    // 0x1419002b3: xor rcx, r8
    rcx = t290;

    // 0x1419002ba: mov rax, qword ptr [rbp - 0x50]
    rax = v6782;

    // 0x1419002be: mov ebx, eax
    rbx = t291;

    // 0x1419002c0: and bl, r12b
    rbx = t292;

    // 0x1419002c3: lea r8, [r14 + r10]
    r8 = v8359;

    // 0x1419002c7: add r8, r15
    r8 = t293;

    // 0x1419002d4: sub rsi, r8
    rsi = t294;

    // 0x1419002d7: movzx edi, bl
    rdi = t295;

    // 0x1419002de: imul rsi, rdi
    rsi = t296;

    // 0x1419002e2: or rcx, r9
    rcx = t297;

    // 0x1419002e5: sete bl
    rbx = t298;

    // 0x1419002e8: and bl, al
    rbx = t299;

    // 0x1419002f4: mov r13, r11
    r13 = v8581;

    // 0x1419002f7: xor r13, rdi
    r13 = t300;

    // 0x1419002fa: imul r13, rdi
    r13 = t301;

    // 0x1419002fe: mov rcx, r13
    rcx = v8848;

    // 0x141900301: shr rcx, 0x3c
    rcx = t302;

    // 0x141900305: mov r9, r13
    r9 = v8848;

    // 0x141900308: shr r9, 0x20
    r9 = t303;

    // 0x14190030c: shr r9, cl
    r9 = t304;

    // 0x14190030f: xor r9, r13
    r9 = t305;

    // 0x141900312: imul r9, rdi
    r9 = t306;

    // 0x141900316: xor r9, rdx
    r9 = t307;

    // 0x141900333: mov rax, qword ptr [rbp - 0x18]
    rax = v7286;

    // 0x141900337: mov rax, qword ptr [rcx + rax]
    rax = v7190;

    // 0x14190033f: sete r13b
    r13 = t308;

    // 0x14190034d: xor r11, rdi
    r11 = t309;

    // 0x141900350: imul r11, rdi
    r11 = t310;

    // 0x141900354: mov rcx, r11
    rcx = v8940;

    // 0x141900357: shr rcx, 0x3c
    rcx = t311;

    // 0x14190035b: mov r9, r11
    r9 = v8940;

    // 0x14190035e: shr r9, 0x20
    r9 = t312;

    // 0x141900362: shr r9, cl
    r9 = t313;

    // 0x141900365: movzx ecx, bl
    rcx = t314;

    // 0x141900368: and r13d, ecx
    r13 = t315;

    // 0x14190036b: xor r9, r11
    r9 = t316;

    // 0x14190036e: imul r9, rdi
    r9 = t317;

    // 0x141900372: xor r9, rdx
    r9 = t318;

    // 0x141900375: sub r9, r15
    r9 = t319;

    // 0x141900378: sub r9, r14
    r9 = t320;

    // 0x14190037b: sub r9, r10
    r9 = v9007;

    // 0x14190037e: sub r9, rsi
    r9 = t321;

    // 0x14190038b: add rcx, r9
    rcx = t322;

    // 0x14190038e: add r8, qword ptr [rbp - 0x28]
    r8 = t323;

    // 0x141900392: add r8, rsi
    r8 = t324;

    // 0x14190039f: add rax, r8
    rax = t325;

    // 0x1419003a2: imul rcx, r13
    rcx = t326;

    // 0x1419003a6: add rax, rcx
    rax = t327;

    // 0x1419003a9: mov r9, rax
    r9 = v9071;

    // 0x1419003ba: xor rax, r12
    rax = t328;

    // 0x1419003bd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6728;

    // 0x1419003c1: sub rcx, rax
    rcx = t329;

    // 0x1419003ce: add rdx, rcx
    rdx = t330;

    // 0x1419003db: add r8, rax
    r8 = t331;

    // 0x1419003e8: xor rcx, r12
    rcx = t332;

    // 0x1419003f5: xor rdi, r12
    rdi = t333;

    // 0x141900402: xor r10, r12
    r10 = t334;

    // 0x141900405: mov ebx, r12d
    rbx = t335;

    // 0x141900408: not bl
    rbx = t336;

    // 0x14190040a: or bl, byte ptr [rbp - 1]
    rbx = t337;

    // 0x14190040d: movzx esi, bl
    rsi = t338;

    // 0x141900410: and esi, 1
    rsi = t339;

    // 0x141900413: or rsi, r13
    rsi = t340;

    // 0x141900416: imul rdx, rsi
    rdx = t341;

    // 0x14190041a: add r8, rdx
    r8 = t342;

    // 0x14190041d: mov r12, qword ptr [rbp - 0x90]
    r12 = v6747;

    // 0x14190042d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6743;

    // 0x141900431: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6855;

    // 0x141900438: sub rbx, r9
    rbx = v9225;

    // 0x14190043b: mov r8, qword ptr [rbp - 0x60]
    r8 = v7885;

    // 0x14190043f: mov r15, qword ptr [rbp - 0x58]
    r15 = v8010;

    // 0x141900443: or r8, r15
    r8 = t343;

    // 0x141900446: mov r11, qword ptr [rbp - 0x38]
    r11 = v8346;

    // 0x14190044a: or r11, qword ptr [rbp - 0x10]
    r11 = v9248;

    // 0x141900458: imul rdx, r8
    rdx = t344;

    // 0x14190046d: imul r14, r8
    r14 = t345;

    // 0x141900471: or r8, r11
    r8 = t346;

    // 0x141900474: imul r8, rbx
    r8 = t347;

    // 0x141900478: mov rax, qword ptr [rbp - 0x98]
    rax = v6917;

    // 0x14190047f: sub rax, r9
    rax = v9288;

    // 0x141900482: add r9, r8
    r9 = v9284;

    // 0x141900485: sub rax, r8
    rax = t348;

    // 0x141900488: sub rbx, r8
    rbx = t349;

    // 0x14190048b: mov r8, rbx
    r8 = v9314;

    // 0x14190048e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8804;

    // 0x141900492: imul rax, rbx
    rax = t350;

    // 0x141900496: add r9, rax
    r9 = t351;

    // 0x141900499: sub r8, rax
    r8 = t352;

    // 0x14190049c: imul r8, r13
    r8 = t353;

    // 0x1419004a0: add r8, r9
    r8 = t354;

    // 0x1419004ab: mov r8, qword ptr [rbp - 0x40]
    r8 = v8190;

    // 0x1419004af: mov rax, qword ptr [rbp - 0x78]
    rax = v6745;

    // 0x1419004b6: sub r8, rcx
    r8 = t355;

    // 0x1419004b9: mov r9, r8
    r9 = v9381;

    // 0x1419004c6: add r8, r9
    r8 = t356;

    // 0x1419004c9: imul r8, rsi
    r8 = t357;

    // 0x1419004cd: add rcx, rax
    rcx = t358;

    // 0x1419004da: add rsi, rcx
    rsi = t359;

    // 0x1419004dd: add rsi, r8
    rsi = t360;

    // 0x1419004e8: mov rax, qword ptr [rbp - 0x18]
    rax = v8916;

    // 0x1419004ec: sub rax, rdi
    rax = t361;

    // 0x1419004f9: add rcx, rax
    rcx = t362;

    // 0x141900506: add rsi, rdi
    rsi = t363;

    // 0x141900509: imul rcx, r11
    rcx = t364;

    // 0x14190050d: add rsi, rcx
    rsi = t365;

    // 0x141900522: add rcx, qword ptr [rbp - 0x68]
    rcx = t366;

    // 0x141900526: imul rcx, r15
    rcx = t367;

    // 0x14190052a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6715;

    // 0x14190052e: mov r8, qword ptr [rbp - 0x88]
    r8 = v6834;

    // 0x141900535: add rdi, r8
    rdi = t368;

    // 0x141900538: add rcx, rdi
    rcx = t369;

    // 0x14190053b: sub r10, rcx
    r10 = t370;

    // 0x141900548: add rsi, r10
    rsi = t371;

    // 0x14190054b: imul rsi, r11
    rsi = t372;

    // 0x14190054f: add rsi, rcx
    rsi = t373;

    // 0x14190055c: lea rcx, [rax + rsi]
    rcx = t374;

    // 0x141900560: add rcx, 0x74487
    rcx = t375;

    // 0x141900582: add rdi, rax
    rdi = t376;

    // 0x141900585: add rdi, rcx
    rdi = v9596;

    // 0x14190059a: add rax, r14
    rax = t377;

    // 0x14190059d: imul rax, r11
    rax = t378;

    // 0x1419005a1: or r13, rbx
    r13 = t379;

    // 0x1419005a4: sub r14, rax
    r14 = t380;

    // 0x1419005b1: add rcx, r14
    rcx = t381;

    // 0x1419005b4: imul rcx, r13
    rcx = t382;

    // 0x1419005b8: add rdx, r8
    rdx = t383;

    // 0x1419005bb: add rdx, rax
    rdx = t384;

    // 0x1419005be: add rdx, rcx
    rdx = t385;

    // 0x1419005cb: add rax, rdx
    rax = t386;

    // 0x1419005ce: add rax, qword ptr [rbp - 0x20]
    rax = t387;

    // 0x1419005d2: add rsp, 0xa8
    rsp = t388;

    // 0x1419005d9: pop rbp
    rbp = v5789;
    rsp = t389;

    // 0x14043b97d: mov rsp, r12
    rsp = v9201;

    // 0x14043b980: call 0x14038d18e
    rsp = t390;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9193;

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
    rsi = v9350;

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
    rax = v9423;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t391;

    // 0x14043b985: lea rsp, [rsp + 0x1c0]
    rsp = t392;

    // 0x14043b98d: ret
    rsp = t393;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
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
    *(uint8_t*)0x7fff001fee97 = t408;
    *(uint8_t*)0x7fff001fee96 = t409;
    *(uint8_t*)0x7fff001fee95 = t410;
    *(uint8_t*)0x7fff001fee94 = t411;
    *(uint8_t*)0x7fff001fee93 = t412;
    *(uint8_t*)0x7fff001fee92 = t413;
    *(uint8_t*)0x7fff001fee91 = t414;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t415;
    *(uint8_t*)0x7fff001feece = t416;
    *(uint8_t*)0x7fff001feecd = t417;
    *(uint8_t*)0x7fff001feecc = t418;
    *(uint8_t*)0x7fff001feecb = t419;
    *(uint8_t*)0x7fff001feeca = t420;
    *(uint8_t*)0x7fff001feec9 = t421;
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
    *(uint8_t*)0x7fff001fee27 = t422;
    *(uint8_t*)0x7fff001fee26 = t423;
    *(uint8_t*)0x7fff001fee25 = t424;
    *(uint8_t*)0x7fff001fee24 = t425;
    *(uint8_t*)0x7fff001fee23 = t426;
    *(uint8_t*)0x7fff001fee22 = t427;
    *(uint8_t*)0x7fff001fee21 = t428;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t429;
    *(uint8_t*)0x7fff001fef2e = t430;
    *(uint8_t*)0x7fff001fef2d = t431;
    *(uint8_t*)0x7fff001fef2c = t432;
    *(uint8_t*)0x7fff001fef2b = t433;
    *(uint8_t*)0x7fff001fef2a = t434;
    *(uint8_t*)0x7fff001fef29 = t435;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t436;
    *(uint8_t*)0x7fff001fef3e = t437;
    *(uint8_t*)0x7fff001fef3d = t438;
    *(uint8_t*)0x7fff001fef3c = t439;
    *(uint8_t*)0x7fff001fef3b = t440;
    *(uint8_t*)0x7fff001fef3a = t441;
    *(uint8_t*)0x7fff001fef39 = t442;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t443;
    *(uint8_t*)0x7fff001fef46 = t444;
    *(uint8_t*)0x7fff001fef45 = t445;
    *(uint8_t*)0x7fff001fef44 = t446;
    *(uint8_t*)0x7fff001fef43 = t447;
    *(uint8_t*)0x7fff001fef42 = t448;
    *(uint8_t*)0x7fff001fef41 = t449;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t450;
    *(uint8_t*)0x7fff001fef66 = t451;
    *(uint8_t*)0x7fff001fef65 = t452;
    *(uint8_t*)0x7fff001fef64 = t453;
    *(uint8_t*)0x7fff001fef63 = t454;
    *(uint8_t*)0x7fff001fef62 = t455;
    *(uint8_t*)0x7fff001fef61 = t456;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t457;
    *(uint8_t*)0x7fff001fef96 = t458;
    *(uint8_t*)0x7fff001fef95 = t459;
    *(uint8_t*)0x7fff001fef94 = t460;
    *(uint8_t*)0x7fff001fef93 = t461;
    *(uint8_t*)0x7fff001fef92 = t462;
    *(uint8_t*)0x7fff001fef91 = t463;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t464;
    *(uint8_t*)0x7fff001fef9e = t465;
    *(uint8_t*)0x7fff001fef9d = t466;
    *(uint8_t*)0x7fff001fef9c = t467;
    *(uint8_t*)0x7fff001fef9b = t468;
    *(uint8_t*)0x7fff001fef9a = t469;
    *(uint8_t*)0x7fff001fef99 = t470;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t471;
    *(uint8_t*)0x7fff001fefb6 = t472;
    *(uint8_t*)0x7fff001fefb5 = t473;
    *(uint8_t*)0x7fff001fefb4 = t474;
    *(uint8_t*)0x7fff001fefb3 = t475;
    *(uint8_t*)0x7fff001fefb2 = t476;
    *(uint8_t*)0x7fff001fefb1 = t477;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403fb081: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424d4173: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424d4181: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1424d4196: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1418ffbd0: push rbp
    *(uint8_t*)0x7fff001fee37 = t450;
    *(uint8_t*)0x7fff001fee36 = t451;
    *(uint8_t*)0x7fff001fee35 = t452;
    *(uint8_t*)0x7fff001fee34 = t453;
    *(uint8_t*)0x7fff001fee33 = t454;
    *(uint8_t*)0x7fff001fee32 = t455;
    *(uint8_t*)0x7fff001fee31 = t456;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418ffbdf: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x1418ffbe8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t478;
    *(uint8_t*)0x7fff001fedc6 = t479;
    *(uint8_t*)0x7fff001fedc5 = t480;
    *(uint8_t*)0x7fff001fedc4 = t481;
    *(uint8_t*)0x7fff001fedc3 = t482;
    *(uint8_t*)0x7fff001fedc2 = t483;
    *(uint8_t*)0x7fff001fedc1 = t484;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x1418ffc16: cmp r12, rax
    *(bytes<0>*)<sym> = 0xee73e9ae9e2afe93;

    // 0x1418ffc2a: cmp r12, rax
    *(bytes<0>*)<sym> = 0xee73e9ae9e2afe94;

    // 0x1418ffc5b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2837;

    // 0x1418ffc74: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t485;
    *(uint8_t*)0x7fff001fee16 = t486;
    *(uint8_t*)0x7fff001fee15 = t487;
    *(uint8_t*)0x7fff001fee14 = t488;
    *(uint8_t*)0x7fff001fee13 = t489;
    *(uint8_t*)0x7fff001fee12 = t490;
    *(uint8_t*)0x7fff001fee11 = t491;
    *(uint64_t*)0x7fff001fee10 = v2930;

    // 0x1418ffc86: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x6c;
    *(uint8_t*)0x7fff001fed96 = 0xea;
    *(uint8_t*)0x7fff001fed95 = 0xdd;
    *(uint8_t*)0x7fff001fed94 = 0xc4;
    *(uint8_t*)0x7fff001fed93 = 0xe4;
    *(uint8_t*)0x7fff001fed92 = 0x8a;
    *(uint8_t*)0x7fff001fed91 = 0xf8;
    *(uint64_t*)0x7fff001fed90 = v2945;

    // 0x1418ffc8d: mov qword ptr [rdi + rcx], rbx
    *(uint8_t*)0x7fff001fed8f = t492;
    *(uint8_t*)0x7fff001fed8e = t493;
    *(uint8_t*)0x7fff001fed8d = t494;
    *(uint8_t*)0x7fff001fed8c = t495;
    *(uint8_t*)0x7fff001fed8b = t496;
    *(uint8_t*)0x7fff001fed8a = t497;
    *(uint8_t*)0x7fff001fed89 = t498;
    *(uint64_t*)0x7fff001fed88 = v2833;

    // 0x1418ffc91: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t492;
    *(uint8_t*)0x7fff001fedb6 = t493;
    *(uint8_t*)0x7fff001fedb5 = t494;
    *(uint8_t*)0x7fff001fedb4 = t495;
    *(uint8_t*)0x7fff001fedb3 = t496;
    *(uint8_t*)0x7fff001fedb2 = t497;
    *(uint8_t*)0x7fff001fedb1 = t498;
    *(uint64_t*)0x7fff001fedb0 = v2833;

    // 0x1418ffcd2: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x6c;
    *(uint8_t*)0x7fff001fed9e = 0x42;
    *(uint8_t*)0x7fff001fed9d = 0x7e;
    *(uint8_t*)0x7fff001fed9c = 0x9e;
    *(uint8_t*)0x7fff001fed9b = 0x66;
    *(uint8_t*)0x7fff001fed9a = 0xf8;
    *(uint8_t*)0x7fff001fed99 = 0xac;
    *(uint64_t*)0x7fff001fed98 = v3007;

    // 0x1418ffce0: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fed88 = v3020;

    // 0x1418ffcf7: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2924;

    // 0x1418ffd15: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fed8f = 0x6c;
    *(uint8_t*)0x7fff001fed8e = 0x42;
    *(uint8_t*)0x7fff001fed8d = 0x7e;
    *(uint8_t*)0x7fff001fed8c = 0x9e;
    *(uint8_t*)0x7fff001fed8b = 0x66;
    *(uint8_t*)0x7fff001fed8a = 0xf8;
    *(uint8_t*)0x7fff001fed89 = 0xac;
    *(uint64_t*)0x7fff001fed88 = v3007;

    // 0x1418ffd23: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x5a8ab7873246b67;

    // 0x1418ffd36: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x5a8ab7873246b68;

    // 0x1418ffd40: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3158;

    // 0x1418ffdbf: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2835;

    // 0x1418ffdd9: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v2872;

    // 0x1418ffdeb: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3374;

    // 0x1418fff00: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3280;

    // 0x1418fff1a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x66fb7f3d91f3a0a4;

    // 0x1418fff32: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1fc7c412d4c494c6;

    // 0x1418fffe3: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3971;

    // 0x14190003a: cmp r11, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x141900047: movzx ecx, sil
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x14190004b: and r9d, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x14190004e: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t503;
    *(uint8_t*)0x7fff001fedde = t504;
    *(uint8_t*)0x7fff001feddd = t505;
    *(uint8_t*)0x7fff001feddc = t506;
    *(uint8_t*)0x7fff001feddb = t507;
    *(uint8_t*)0x7fff001fedda = t508;
    *(uint8_t*)0x7fff001fedd9 = t509;
    *(uint64_t*)0x7fff001fedd8 = v4096;

    // 0x14190007e: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t510;
    *(uint8_t*)0x7fff001fedce = t511;
    *(uint8_t*)0x7fff001fedcd = t512;
    *(uint8_t*)0x7fff001fedcc = t513;
    *(uint8_t*)0x7fff001fedcb = t514;
    *(uint8_t*)0x7fff001fedca = t515;
    *(uint8_t*)0x7fff001fedc9 = t516;
    *(uint64_t*)0x7fff001fedc8 = v4163;

    // 0x141900160: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4429;

    // 0x14190017b: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4276;

    // 0x1419001ae: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb9eb008815ae668f;

    // 0x1419001c1: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4547;

    // 0x1419001f4: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4616;

    // 0x1419002da: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4884;

    // 0x141900326: cmp r9, rcx
    *(bytes<0>*)<sym> = t517;

    // 0x14190033b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4996;

    // 0x1419003ac: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t518;
    *(uint8_t*)0x7fff001fee16 = t519;
    *(uint8_t*)0x7fff001fee15 = t520;
    *(uint8_t*)0x7fff001fee14 = t521;
    *(uint8_t*)0x7fff001fee13 = t522;
    *(uint8_t*)0x7fff001fee12 = t523;
    *(uint8_t*)0x7fff001fee11 = t524;
    *(uint64_t*)0x7fff001fee10 = v5148;

    // 0x141900424: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t525;
    *(uint8_t*)0x7fff001fee46 = t526;
    *(uint8_t*)0x7fff001fee45 = t527;
    *(uint8_t*)0x7fff001fee44 = t528;
    *(uint8_t*)0x7fff001fee43 = t529;
    *(uint8_t*)0x7fff001fee42 = t530;
    *(uint8_t*)0x7fff001fee41 = t531;
    *(uint64_t*)0x7fff001fee40 = v5156;

    // 0x141900428: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t532;
    *(uint8_t*)0x7fff001fee4e = t533;
    *(uint8_t*)0x7fff001fee4d = t534;
    *(uint8_t*)0x7fff001fee4c = t535;
    *(uint8_t*)0x7fff001fee4b = t536;
    *(uint8_t*)0x7fff001fee4a = t537;
    *(uint8_t*)0x7fff001fee49 = t538;
    *(uint64_t*)0x7fff001fee48 = v5266;

    // 0x1419004a3: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t539;
    *(uint8_t*)0x7fff001feece = t540;
    *(uint8_t*)0x7fff001feecd = t541;
    *(uint8_t*)0x7fff001feecc = t542;
    *(uint8_t*)0x7fff001feecb = t543;
    *(uint8_t*)0x7fff001feeca = t544;
    *(uint8_t*)0x7fff001feec9 = t545;
    *(uint64_t*)0x7fff001feec8 = v5423;

    // 0x1419004e0: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v5496;

    // 0x141900510: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5549;

    // 0x141900567: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t546;
    *(uint8_t*)0x7fff001fefe6 = t547;
    *(uint8_t*)0x7fff001fefe5 = t548;
    *(uint8_t*)0x7fff001fefe4 = t549;
    *(uint8_t*)0x7fff001fefe3 = t550;
    *(uint8_t*)0x7fff001fefe2 = t551;
    *(uint8_t*)0x7fff001fefe1 = t552;
    *(uint64_t*)0x7fff001fefe0 = v5636;

    // 0x141900588: mov qword ptr [r12 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v5677;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v5793;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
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
    *(bytes<0>*)<sym> = t553;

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
    *(uint128_t*)0x7fff001ff008 = v5879;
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
    *(bytes<0>*)<sym> = t554;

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
    *(uint128_t*)0x7fff001fefe8 = v5940;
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
    *(bytes<0>*)<sym> = t555;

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
    *(uint128_t*)0x7fff001fefb8 = v6031;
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
    *(bytes<0>*)<sym> = t556;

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
    *(uint128_t*)0x7fff001fef98 = v6092;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t557;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5505;
    *(uint8_t*)0x7fff001fef8e = v5506;
    *(uint8_t*)0x7fff001fef8d = v5507;
    *(uint8_t*)0x7fff001fef8c = v5508;
    *(uint8_t*)0x7fff001fef8b = v5509;
    *(uint8_t*)0x7fff001fef8a = v5510;
    *(uint8_t*)0x7fff001fef89 = v5511;
    *(uint128_t*)0x7fff001fef88 = v6123;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t558;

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
    *(uint128_t*)0x7fff001fef78 = v6154;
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
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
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
    *(bytes<0>*)<sym> = t559;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5432;
    *(uint8_t*)0x7fff001fef26 = v5433;
    *(uint8_t*)0x7fff001fef25 = v5434;
    *(uint8_t*)0x7fff001fef24 = v5435;
    *(uint8_t*)0x7fff001fef23 = v5436;
    *(uint8_t*)0x7fff001fef22 = v5437;
    *(uint8_t*)0x7fff001fef21 = v5438;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6335;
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
    *(bytes<0>*)<sym> = t560;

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
    *(uint128_t*)0x7fff001feee8 = v6426;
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
    *(bytes<0>*)<sym> = t561;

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
    *(uint128_t*)0x7fff001feec8 = v6487;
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
    *(bytes<0>*)<sym> = t562;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5288;
    *(uint8_t*)0x7fff001feea6 = v5289;
    *(uint8_t*)0x7fff001feea5 = v5290;
    *(uint8_t*)0x7fff001feea4 = v5291;
    *(uint8_t*)0x7fff001feea3 = v5292;
    *(uint8_t*)0x7fff001feea2 = v5293;
    *(uint8_t*)0x7fff001feea1 = v5294;
    *(uint8_t*)0x7fff001fee9f = v5277;
    *(uint8_t*)0x7fff001fee9e = v5278;
    *(uint8_t*)0x7fff001fee9d = v5279;
    *(uint8_t*)0x7fff001fee9c = v5280;
    *(uint8_t*)0x7fff001fee9b = v5281;
    *(uint8_t*)0x7fff001fee9a = v5282;
    *(uint8_t*)0x7fff001fee99 = v5283;
    *(uint128_t*)0x7fff001fee98 = v6578;

    // 0x14140cad2: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t563;
    *(uint8_t*)0x7fff001fee9e = t564;
    *(uint8_t*)0x7fff001fee9d = t565;
    *(uint8_t*)0x7fff001fee9c = t566;
    *(uint8_t*)0x7fff001fee9b = t567;
    *(uint8_t*)0x7fff001fee9a = t568;
    *(uint8_t*)0x7fff001fee99 = t569;
    *(uint64_t*)0x7fff001fee98 = v6633;

    // 0x14140cae3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t570;
    *(uint8_t*)0x7fff001ff03e = t571;
    *(uint8_t*)0x7fff001ff03d = t572;
    *(uint8_t*)0x7fff001ff03c = t573;
    *(uint8_t*)0x7fff001ff03b = t574;
    *(uint8_t*)0x7fff001ff03a = t575;
    *(uint8_t*)0x7fff001ff039 = t576;
    *(uint64_t*)0x7fff001ff038 = v6654;

    // 0x1418ffbd0: push rbp
    *(uint8_t*)0x7fff001fee87 = t577;
    *(uint8_t*)0x7fff001fee86 = t578;
    *(uint8_t*)0x7fff001fee85 = t579;
    *(uint8_t*)0x7fff001fee84 = t580;
    *(uint8_t*)0x7fff001fee83 = t581;
    *(uint8_t*)0x7fff001fee82 = t582;
    *(uint8_t*)0x7fff001fee81 = t583;
    *(uint64_t*)0x7fff001fee80 = v5789;

    // 0x1418ffbdf: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t584;
    *(uint8_t*)0x7fff001fee5e = t585;
    *(uint8_t*)0x7fff001fee5d = t586;
    *(uint8_t*)0x7fff001fee5c = t587;
    *(uint8_t*)0x7fff001fee5b = t588;
    *(uint8_t*)0x7fff001fee5a = t589;
    *(uint8_t*)0x7fff001fee59 = t590;
    *(uint64_t*)0x7fff001fee58 = v6715;

    // 0x1418ffbe8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee17 = t591;
    *(uint8_t*)0x7fff001fee16 = t592;
    *(uint8_t*)0x7fff001fee15 = t593;
    *(uint8_t*)0x7fff001fee14 = t594;
    *(uint8_t*)0x7fff001fee13 = t595;
    *(uint8_t*)0x7fff001fee12 = t596;
    *(uint8_t*)0x7fff001fee11 = t597;
    *(uint64_t*)0x7fff001fee10 = v6728;

    // 0x1418ffc16: cmp r12, rax
    *(bytes<0>*)<sym> = t598;

    // 0x1418ffc19: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee7f = t599;
    *(uint8_t*)0x7fff001fee7f = t599;

    // 0x1418ffc2a: cmp r12, rax
    *(bytes<0>*)<sym> = t600;

    // 0x1418ffc5b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001fedf7 = t601;
    *(uint8_t*)0x7fff001fedf6 = t602;
    *(uint8_t*)0x7fff001fedf5 = t603;
    *(uint8_t*)0x7fff001fedf4 = t604;
    *(uint8_t*)0x7fff001fedf3 = t605;
    *(uint8_t*)0x7fff001fedf2 = t606;
    *(uint8_t*)0x7fff001fedf1 = t607;
    *(uint64_t*)0x7fff001fedf0 = v6747;

    // 0x1418ffc74: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee67 = t608;
    *(uint8_t*)0x7fff001fee66 = t609;
    *(uint8_t*)0x7fff001fee65 = t610;
    *(uint8_t*)0x7fff001fee64 = t611;
    *(uint8_t*)0x7fff001fee63 = t612;
    *(uint8_t*)0x7fff001fee62 = t613;
    *(uint8_t*)0x7fff001fee61 = t614;
    *(uint64_t*)0x7fff001fee60 = v6840;

    // 0x1418ffc86: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6855;

    // 0x1418ffc8d: mov qword ptr [rdi + rcx], rbx
    *(uint8_t*)0x7fff001feddf = t615;
    *(uint8_t*)0x7fff001fedde = t616;
    *(uint8_t*)0x7fff001feddd = t617;
    *(uint8_t*)0x7fff001feddc = t618;
    *(uint8_t*)0x7fff001feddb = t619;
    *(uint8_t*)0x7fff001fedda = t620;
    *(uint8_t*)0x7fff001fedd9 = t621;
    *(uint64_t*)0x7fff001fedd8 = v6743;

    // 0x1418ffc91: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fee07 = t615;
    *(uint8_t*)0x7fff001fee06 = t616;
    *(uint8_t*)0x7fff001fee05 = t617;
    *(uint8_t*)0x7fff001fee04 = t618;
    *(uint8_t*)0x7fff001fee03 = t619;
    *(uint8_t*)0x7fff001fee02 = t620;
    *(uint8_t*)0x7fff001fee01 = t621;
    *(uint64_t*)0x7fff001fee00 = v6743;

    // 0x1418ffcd2: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fedef = t622;
    *(uint8_t*)0x7fff001fedee = t623;
    *(uint8_t*)0x7fff001feded = t624;
    *(uint8_t*)0x7fff001fedec = t625;
    *(uint8_t*)0x7fff001fedeb = t626;
    *(uint8_t*)0x7fff001fedea = t627;
    *(uint8_t*)0x7fff001fede9 = t628;
    *(uint64_t*)0x7fff001fede8 = v6917;

    // 0x1418ffce0: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001feddf = t629;
    *(uint8_t*)0x7fff001fedde = t630;
    *(uint8_t*)0x7fff001feddd = t631;
    *(uint8_t*)0x7fff001feddc = t632;
    *(uint8_t*)0x7fff001feddb = t633;
    *(uint8_t*)0x7fff001fedda = t634;
    *(uint8_t*)0x7fff001fedd9 = t635;
    *(uint64_t*)0x7fff001fedd8 = v6930;

    // 0x1418ffcf7: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v6834;

    // 0x1418ffd15: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001feddf = t622;
    *(uint8_t*)0x7fff001fedde = t623;
    *(uint8_t*)0x7fff001feddd = t624;
    *(uint8_t*)0x7fff001feddc = t625;
    *(uint8_t*)0x7fff001feddb = t626;
    *(uint8_t*)0x7fff001fedda = t627;
    *(uint8_t*)0x7fff001fedd9 = t628;
    *(uint64_t*)0x7fff001fedd8 = v6917;

    // 0x1418ffd23: cmp r12, rsi
    *(bytes<0>*)<sym> = t636;

    // 0x1418ffd36: cmp r12, rsi
    *(bytes<0>*)<sym> = t637;

    // 0x1418ffd40: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee70 = v7068;

    // 0x1418ffdbf: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v6745;

    // 0x1418ffdd9: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v6782;

    // 0x1418ffddd: movzx ecx, r8b
    *(bytes<0>*)<sym> = t638;
    *(bytes<0>*)<sym> = t639;

    // 0x1418ffdeb: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee6f = t640;
    *(uint8_t*)0x7fff001fee6e = t641;
    *(uint8_t*)0x7fff001fee6d = t642;
    *(uint8_t*)0x7fff001fee6c = t643;
    *(uint8_t*)0x7fff001fee6b = t644;
    *(uint8_t*)0x7fff001fee6a = t645;
    *(uint8_t*)0x7fff001fee69 = t646;
    *(uint64_t*)0x7fff001fee68 = v7286;

    // 0x1418fff00: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001feddf = t647;
    *(uint8_t*)0x7fff001fedde = t648;
    *(uint8_t*)0x7fff001feddd = t649;
    *(uint8_t*)0x7fff001feddc = t650;
    *(uint8_t*)0x7fff001feddb = t651;
    *(uint8_t*)0x7fff001fedda = t652;
    *(uint8_t*)0x7fff001fedd9 = t653;
    *(uint64_t*)0x7fff001fedd8 = v7190;

    // 0x1418fff1a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x66fb7f3d91f3a0a4;

    // 0x1418fff32: cmp r12, rcx
    *(bytes<0>*)<sym> = t654;

    // 0x1418fffdd: mov r10d, r12d
    *(bytes<0>*)<sym> = t655;

    // 0x1418fffe0: and r10d, esi
    *(bytes<0>*)<sym> = t656;

    // 0x1418fffe3: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fee27 = t657;
    *(uint8_t*)0x7fff001fee26 = t658;
    *(uint8_t*)0x7fff001fee25 = t659;
    *(uint8_t*)0x7fff001fee24 = t660;
    *(uint8_t*)0x7fff001fee23 = t661;
    *(uint8_t*)0x7fff001fee22 = t662;
    *(uint8_t*)0x7fff001fee21 = t663;
    *(uint64_t*)0x7fff001fee20 = v7885;

    // 0x14190003a: cmp r11, rcx
    *(bytes<0>*)<sym> = t664;

    // 0x141900047: movzx ecx, sil
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x14190004b: and r9d, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x14190004e: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001fee2f = t668;
    *(uint8_t*)0x7fff001fee2e = t669;
    *(uint8_t*)0x7fff001fee2d = t670;
    *(uint8_t*)0x7fff001fee2c = t671;
    *(uint8_t*)0x7fff001fee2b = t672;
    *(uint8_t*)0x7fff001fee2a = t673;
    *(uint8_t*)0x7fff001fee29 = t674;
    *(uint64_t*)0x7fff001fee28 = v8010;

    // 0x14190007e: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fee1f = t675;
    *(uint8_t*)0x7fff001fee1e = t676;
    *(uint8_t*)0x7fff001fee1d = t677;
    *(uint8_t*)0x7fff001fee1c = t678;
    *(uint8_t*)0x7fff001fee1b = t679;
    *(uint8_t*)0x7fff001fee1a = t680;
    *(uint8_t*)0x7fff001fee19 = t681;
    *(uint64_t*)0x7fff001fee18 = v8077;

    // 0x14190014a: mov ebx, esi
    *(bytes<0>*)<sym> = t682;

    // 0x14190015c: movzx r8d, bl
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x141900160: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fee4f = t685;
    *(uint8_t*)0x7fff001fee4e = t686;
    *(uint8_t*)0x7fff001fee4d = t687;
    *(uint8_t*)0x7fff001fee4c = t688;
    *(uint8_t*)0x7fff001fee4b = t689;
    *(uint8_t*)0x7fff001fee4a = t690;
    *(uint8_t*)0x7fff001fee49 = t691;
    *(uint64_t*)0x7fff001fee48 = v8346;

    // 0x14190017b: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v8190;

    // 0x1419001ae: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb9eb008815ae668f;

    // 0x1419001c1: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8464;

    // 0x1419001f4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fee3f = 0x88;
    *(uint8_t*)0x7fff001fee3e = 0x29;
    *(uint8_t*)0x7fff001fee3d = 0xef;
    *(uint8_t*)0x7fff001fee3c = 0x3e;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0xb0;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = v8533;

    // 0x1419002be: mov ebx, eax
    *(bytes<0>*)<sym> = t692;

    // 0x1419002d7: movzx edi, bl
    *(bytes<0>*)<sym> = t693;
    *(bytes<0>*)<sym> = t694;

    // 0x1419002da: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee57 = t695;
    *(uint8_t*)0x7fff001fee56 = t696;
    *(uint8_t*)0x7fff001fee55 = t697;
    *(uint8_t*)0x7fff001fee54 = t698;
    *(uint8_t*)0x7fff001fee53 = t699;
    *(uint8_t*)0x7fff001fee52 = t700;
    *(uint8_t*)0x7fff001fee51 = t701;
    *(uint64_t*)0x7fff001fee50 = v8804;

    // 0x141900326: cmp r9, rcx
    *(bytes<0>*)<sym> = t702;

    // 0x14190033b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee6f = t703;
    *(uint8_t*)0x7fff001fee6e = t704;
    *(uint8_t*)0x7fff001fee6d = t705;
    *(uint8_t*)0x7fff001fee6c = t706;
    *(uint8_t*)0x7fff001fee6b = t707;
    *(uint8_t*)0x7fff001fee6a = t708;
    *(uint8_t*)0x7fff001fee69 = t709;
    *(uint64_t*)0x7fff001fee68 = v8916;

    // 0x141900365: movzx ecx, bl
    *(bytes<0>*)<sym> = t710;
    *(bytes<0>*)<sym> = t711;

    // 0x141900368: and r13d, ecx
    *(bytes<0>*)<sym> = t712;

    // 0x1419003ac: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee67 = t713;
    *(uint8_t*)0x7fff001fee66 = t714;
    *(uint8_t*)0x7fff001fee65 = t715;
    *(uint8_t*)0x7fff001fee64 = t716;
    *(uint8_t*)0x7fff001fee63 = t717;
    *(uint8_t*)0x7fff001fee62 = t718;
    *(uint8_t*)0x7fff001fee61 = t719;
    *(uint64_t*)0x7fff001fee60 = v9071;

    // 0x141900405: mov ebx, r12d
    *(bytes<0>*)<sym> = t655;

    // 0x14190040d: movzx esi, bl
    *(bytes<0>*)<sym> = t720;
    *(bytes<0>*)<sym> = t721;

    // 0x141900410: and esi, 1
    *(bytes<0>*)<sym> = t722;

    // 0x141900424: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee9f = t723;
    *(uint8_t*)0x7fff001fee9e = t724;
    *(uint8_t*)0x7fff001fee9d = t725;
    *(uint8_t*)0x7fff001fee9c = t726;
    *(uint8_t*)0x7fff001fee9b = t727;
    *(uint8_t*)0x7fff001fee9a = t728;
    *(uint8_t*)0x7fff001fee99 = t729;
    *(uint64_t*)0x7fff001fee98 = v9079;

    // 0x141900428: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001feea7 = t730;
    *(uint8_t*)0x7fff001feea6 = t731;
    *(uint8_t*)0x7fff001feea5 = t732;
    *(uint8_t*)0x7fff001feea4 = t733;
    *(uint8_t*)0x7fff001feea3 = t734;
    *(uint8_t*)0x7fff001feea2 = t735;
    *(uint8_t*)0x7fff001feea1 = t736;
    *(uint64_t*)0x7fff001feea0 = v9193;

    // 0x1419004a3: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001fef27 = t737;
    *(uint8_t*)0x7fff001fef26 = t738;
    *(uint8_t*)0x7fff001fef25 = t739;
    *(uint8_t*)0x7fff001fef24 = t740;
    *(uint8_t*)0x7fff001fef23 = t741;
    *(uint8_t*)0x7fff001fef22 = t742;
    *(uint8_t*)0x7fff001fef21 = t743;
    *(uint64_t*)0x7fff001fef20 = v9350;

    // 0x1419004e0: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef8f = t744;
    *(uint8_t*)0x7fff001fef8e = t745;
    *(uint8_t*)0x7fff001fef8d = t746;
    *(uint8_t*)0x7fff001fef8c = t747;
    *(uint8_t*)0x7fff001fef8b = t748;
    *(uint8_t*)0x7fff001fef8a = t749;
    *(uint8_t*)0x7fff001fef89 = t750;
    *(uint64_t*)0x7fff001fef88 = v9423;

    // 0x141900510: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff037 = t751;
    *(uint8_t*)0x7fff001ff036 = t752;
    *(uint8_t*)0x7fff001ff035 = t753;
    *(uint8_t*)0x7fff001ff034 = t754;
    *(uint8_t*)0x7fff001ff033 = t755;
    *(uint8_t*)0x7fff001ff032 = t756;
    *(uint8_t*)0x7fff001ff031 = t757;
    *(uint64_t*)0x7fff001ff030 = v9476;

    // 0x141900567: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff03f = t758;
    *(uint8_t*)0x7fff001ff03e = t759;
    *(uint8_t*)0x7fff001ff03d = t760;
    *(uint8_t*)0x7fff001ff03c = t761;
    *(uint8_t*)0x7fff001ff03b = t762;
    *(uint8_t*)0x7fff001ff03a = t763;
    *(uint8_t*)0x7fff001ff039 = t764;
    *(uint64_t*)0x7fff001ff038 = v9563;

    // 0x141900588: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001ff047 = t765;
    *(uint8_t*)0x7fff001ff046 = t766;
    *(uint8_t*)0x7fff001ff045 = t767;
    *(uint8_t*)0x7fff001ff044 = t768;
    *(uint8_t*)0x7fff001ff043 = t769;
    *(uint8_t*)0x7fff001ff042 = t770;
    *(uint8_t*)0x7fff001ff041 = t771;
    *(uint64_t*)0x7fff001ff040 = v9604;

    // 0x14043b980: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x43;
    *(uint8_t*)0x7fff001fee91 = 0xb9;
    *(uint64_t*)0x7fff001fee90 = 0x14043b985;
```
