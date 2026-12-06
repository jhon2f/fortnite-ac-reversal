# Devirtualized pseudocode — chain driver_14042f391

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042f391` |
| seed | `0xf2465b625940ed79` |
| insns_emulated | `2136` |
| expected_insns | `2075` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403bb878` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1891 |
| raw mem_writes | 2215 |
| stmts after lifting | 4106 |
| constant-only writes before fold | 2219 |
| constant-only writes after fold  | 2219 |
| byte-stores coalesced | 230 |
| stmts killed by DCE | 1727 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3682 ^ v3680)
    t2 = (v3684 * v3680)
    t3 = (v3695 >> 0x3c)
    t4 = (v3704 >> 0x20)
    t5 = (v3706 >> (zext<64>(extract<7:0>(v3697)) & 0x3f))
    t6 = (v3713 ^ v3691)
    t7 = (v3738 * v3680)
    t8 = (v3751 ^ v3749)
    t9 = (v3755 * v3749)
   t10 = (v3766 >> 0x3c)
   t11 = (v3775 >> 0x20)
   t12 = (v3777 >> (zext<64>(extract<7:0>(v3768)) & 0x3f))
   t13 = (v3784 ^ v3762)
   t14 = (v3791 * v3749)
   t15 = (v3798 ^ v3745)
   t16 = (v3809 ^ v3802)
   t17 = (v3820 ^ v3818)
   t18 = (v3822 * v3818)
   t19 = (v3833 >> 0x3c)
   t20 = (v3842 >> 0x20)
   t21 = (v3844 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
   t22 = (v3851 ^ v3829)
   t23 = (v3858 * v3818)
   t24 = (v3865 ^ v3745)
   t25 = (v3876 ^ v3869)
   t26 = (v3878 | v3811)
   t27 = concat(extract<63:8>(v3811), ((v3940 == 1) ? 0x1 : 0x0))
   t28 = (v3753 ^ v3944)
   t29 = (v3959 * v3944)
   t30 = (v3970 >> 0x3c)
   t31 = (v3979 >> 0x20)
   t32 = (v3981 >> (zext<64>(extract<7:0>(v3972)) & 0x3f))
   t33 = (v3988 ^ v3966)
   t34 = (v3995 * v3944)
   t35 = (v4002 ^ v3745)
   t36 = concat(0x0, ((v4037 == 1) ? 0x1 : 0x0))
   t37 = (v4043 ^ v4041)
   t38 = (v4045 * v4041)
   t39 = (v4056 >> 0x3c)
   t40 = (v4065 >> 0x20)
   t41 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
   t42 = (v4074 ^ v4052)
   t43 = (v4101 * v4041)
   t44 = (v4108 ^ v3745)
   t45 = (v4138 - v4130)
   t46 = (v4148 + v4140)
   t47 = (v4728 ^ v4726)
   t48 = (v4730 * v4726)
   t49 = (v4741 >> 0x3c)
   t50 = (v4750 >> 0x20)
   t51 = (v4752 >> (zext<64>(extract<7:0>(v4743)) & 0x3f))
   t52 = (v4759 ^ v4737)
   t53 = (v4776 * v4726)
   t54 = (v4789 ^ v4787)
   t55 = (v4791 * v4787)
   t56 = (v4802 >> 0x3c)
   t57 = (v4811 >> 0x20)
   t58 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t59 = (v4820 ^ v4798)
   t60 = (v4827 * v4787)
   t61 = (v4783 ^ v4834)
   t62 = (v4847 ^ v4845)
   t63 = (v4849 * v4845)
   t64 = (v4860 >> 0x3c)
   t65 = (v4869 >> 0x20)
   t66 = (v4871 >> (zext<64>(extract<7:0>(v4862)) & 0x3f))
   t67 = (v4885 ^ v4838)
   t68 = (v4878 ^ v4856)
   t69 = (v4894 * v4845)
   t70 = (v4901 ^ v4834)
   t71 = (v4912 ^ v4905)
   t72 = (v4914 | v4887)
   t73 = (v4930 ^ v4928)
   t74 = (v4932 * v4928)
   t75 = (v4943 >> 0x3c)
   t76 = (v4952 >> 0x20)
   t77 = (v4954 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
   t78 = (v4961 ^ v4939)
   t79 = (v4968 * v4928)
   t80 = (v4975 ^ v4834)
   t81 = (v4986 ^ v4979)
   t82 = (v4988 | v4921)
   t83 = concat(0x0, ((v5076 == 1) ? 0x1 : 0x0))
   t84 = (v5122 * v4472)
   t85 = (v5130 ^ v5128)
   t86 = (v5132 * v5128)
   t87 = (v5143 >> 0x3c)
   t88 = (v5152 >> 0x20)
   t89 = (v5154 >> (zext<64>(extract<7:0>(v5145)) & 0x3f))
   t90 = (v5168 * v4472)
   t91 = (v5124 + v5185)
   t92 = (v5170 + v5185)
   t93 = (v5185 + v4472)
   t94 = (v5161 ^ v5139)
   t95 = (v5224 * v5128)
   t96 = (v5231 ^ v4834)
   t97 = (v5235 - v4370)
   t98 = (v5274 + v5266)
   t99 = (v5201 - v5361)
  t100 = (v5209 - v5361)
  t101 = (v5361 + v5176)
  t102 = (v5433 + v5425)
  t103 = (v5466 - v5459)
  t104 = (v5476 + v5468)
  t105 = (v5527 + v5535)
  t106 = (v5547 - v5549)
  t107 = (v5710 - v5703)
  t108 = (v5720 + v5712)
  t109 = (v5736 + v5730)
  t110 = (v5816 - v5808)
  t111 = (v5826 + v5818)
  t112 = (v7001 ^ v6999)
  t113 = (v7003 * v6999)
  t114 = (v7014 >> 0x3c)
  t115 = (v7023 >> 0x20)
  t116 = (v7025 >> (zext<64>(extract<7:0>(v7016)) & 0x3f))
  t117 = (v7032 ^ v7010)
  t118 = (v7057 * v6999)
  t119 = (v7070 ^ v7068)
  t120 = (v7074 * v7068)
  t121 = (v7085 >> 0x3c)
  t122 = (v7094 >> 0x20)
  t123 = (v7096 >> (zext<64>(extract<7:0>(v7087)) & 0x3f))
  t124 = (v7103 ^ v7081)
  t125 = (v7110 * v7068)
  t126 = (v7117 ^ v7064)
  t127 = (v7128 ^ v7121)
  t128 = (v7139 ^ v7137)
  t129 = (v7141 * v7137)
  t130 = (v7152 >> 0x3c)
  t131 = (v7161 >> 0x20)
  t132 = (v7163 >> (zext<64>(extract<7:0>(v7154)) & 0x3f))
  t133 = (v7170 ^ v7148)
  t134 = (v7177 * v7137)
  t135 = (v7184 ^ v7064)
  t136 = (v7195 ^ v7188)
  t137 = (v7197 | v7130)
  t138 = concat(extract<63:8>(v7130), ((v7259 == 1) ? 0x1 : 0x0))
  t139 = (v7072 ^ v7263)
  t140 = (v7278 * v7263)
  t141 = (v7289 >> 0x3c)
  t142 = (v7298 >> 0x20)
  t143 = (v7300 >> (zext<64>(extract<7:0>(v7291)) & 0x3f))
  t144 = (v7307 ^ v7285)
  t145 = (v7314 * v7263)
  t146 = concat(0x0, (0x1 & ((v7259 == 1) ? 0x1 : 0x0)))
  t147 = (v7321 ^ v7064)
  t148 = concat(0x0, ((v7356 == 1) ? 0x1 : 0x0))
  t149 = (v7362 ^ v7360)
  t150 = (v7364 * v7360)
  t151 = (v7375 >> 0x3c)
  t152 = (v7384 >> 0x20)
  t153 = (v7386 >> (zext<64>(extract<7:0>(v7377)) & 0x3f))
  t154 = zext<?>(v7401)
  t155 = zext<?>(v7404)
  t156 = (v7393 ^ v7371)
  t157 = (v7423 * v7360)
  t158 = (v7430 ^ v7064)
  t159 = (v7460 - v7452)
  t160 = (v7470 + v7462)
  t161 = (v7472 * v7405)
  t162 = (v7480 + v7452)
  t163 = (v7690 - v7492)
  t164 = (v8008 - v7692)
  t165 = (v8010 - v7715)
  t166 = (v8050 ^ v8048)
  t167 = (v8052 * v8048)
  t168 = (v8063 >> 0x3c)
  t169 = (v8072 >> 0x20)
  t170 = (v8074 >> (zext<64>(extract<7:0>(v8065)) & 0x3f))
  t171 = (v8088 + v8040)
  t172 = (v8081 ^ v8059)
  t173 = (v8098 * v8048)
  t174 = (v8111 ^ v8109)
  t175 = (v8113 * v8109)
  t176 = (v8124 >> 0x3c)
  t177 = (v8133 >> 0x20)
  t178 = (v8135 >> (zext<64>(extract<7:0>(v8126)) & 0x3f))
  t179 = (v8142 ^ v8120)
  t180 = (v8149 * v8109)
  t181 = (v8105 ^ v8156)
  t182 = (v8169 ^ v8167)
  t183 = (v8171 * v8167)
  t184 = (v8182 >> 0x3c)
  t185 = (v8191 >> 0x20)
  t186 = (v8193 >> (zext<64>(extract<7:0>(v8184)) & 0x3f))
  t187 = (v8207 ^ v8160)
  t188 = (v8200 ^ v8178)
  t189 = (v8216 * v8167)
  t190 = (v8223 ^ v8156)
  t191 = (v8234 ^ v8227)
  t192 = (v8236 | v8209)
  t193 = (v8252 ^ v8250)
  t194 = (v8254 * v8250)
  t195 = (v8265 >> 0x3c)
  t196 = (v8274 >> 0x20)
  t197 = (v8276 >> (zext<64>(extract<7:0>(v8267)) & 0x3f))
  t198 = (v8283 ^ v8261)
  t199 = (v8290 * v8250)
  t200 = (v8297 ^ v8156)
  t201 = (v8308 ^ v8301)
  t202 = (v8343 + v7692)
  t203 = (v8359 - v8351)
  t204 = (v8310 | v8243)
  t205 = concat(0x0, ((v8398 == 1) ? 0x1 : 0x0))
  t206 = (v8444 * v7794)
  t207 = (v8452 ^ v8450)
  t208 = (v8454 * v8450)
  t209 = (v8465 >> 0x3c)
  t210 = (v8474 >> 0x20)
  t211 = (v8476 >> (zext<64>(extract<7:0>(v8467)) & 0x3f))
  t212 = (v8490 * v7794)
  t213 = (v8446 + v8507)
  t214 = (v8492 + v8507)
  t215 = (v8507 + v7794)
  t216 = (v8483 ^ v8461)
  t217 = (v8546 * v8450)
  t218 = (v8553 ^ v8156)
  t219 = (v8557 - v7692)
  t220 = (v8564 - v7715)
  t221 = (v8596 + v8588)
  t222 = (v8351 + v7781)
  t223 = (v8614 + v8626)
  t224 = (v8628 + v8636)
  t225 = (v8663 | v8665)
  t226 = (v8667 | v8674)
  t227 = (v8515 * v8676)
  t228 = (v8523 - v8683)
  t229 = (v8531 - v8683)
  t230 = (v8683 + v8498)
  t231 = (v8695 - v8735)
  t232 = (v8703 + v8735)
  t233 = (v8755 + v8747)
  t234 = (v8788 - v8781)
  t235 = (v8798 + v8790)
  t236 = (v8826 | v8817)
  t237 = (v8833 | v8674)
  t238 = (v8800 * v8840)
  t239 = (v8849 + v8857)
  t240 = (v8869 - v8871)
  t241 = (v9032 - v9025)
  t242 = (v9042 + v9034)
  t243 = (v9044 * v8840)
  t244 = (v9058 + v9052)
  t245 = (v9138 - v9130)
  t246 = (v9148 + v9140)
  t247 = (v9150 * v7405)
  t248 = (v9171 - v9158)
  t249 = (v9181 - v9179)
  t250 = (v9197 + v9189)
  t251 = (v9207 + v9158)
  t252 = (v9223 + v9215)
  t253 = (v9225 + v9233)
  t254 = (v8626 * v8676)
  t255 = (v9313 * v8676)
  t256 = (v9329 + v9325)
  t257 = (v9325 - v9339)
  t258 = (v9353 + v9351)
  t259 = (v9321 + v9270)
  t260 = (v9367 + v9339)
  t261 = (v9391 + v9383)
  t262 = (v9393 + v8646)
  t263 = (v9409 + v9423)
  t264 = zext<?>(v9509)
  t265 = zext<?>(v9570)
  t266 = zext<?>(v9661)
  t267 = zext<?>(v9722)
  t268 = zext<?>(v9753)
  t269 = zext<?>(v9784)
  t270 = zext<?>(v9965)
  t271 = zext<?>(v10056)
  t272 = zext<?>(v10117)
  t273 = zext<?>(v10208)
  t274 = (v9429 + v9423)
  t275 = (v10231 & 0xfffffffffffffff0)
  t276 = (v10242 - 0x8)
  t277 = (v10261 + v10259)
  t278 = (v10282 + v10259)
  t279 = (v10263 + 0x140003dc3)
  t280 = (v10311 + v10303)
  t281 = (v10249 - 0x8)
  t282 = (v10323 - 0xe0)
  t283 = (v10362 ^ v10360)
  t284 = (0xffffffffffffff28 + v10335)
  t285 = (v10371 - v10345)
  t286 = (v10373 - v10364)
  t287 = (v10381 + v10389)
  t288 = concat(0x0, (((~(v10707) & ~(v10711)) == 1) ? 0x1 : 0x0))
  t289 = (0xffffffffffffff20 + v10335)
  t290 = (v10726 - v10345)
  t291 = (v10364 + v10692)
  t292 = (v10749 - v10747)
  t293 = (v10751 + v10389)
  t294 = (v10767 * v10713)
  t295 = concat(0x0, ((v10777 == 1) ? 0x1 : 0x0))
  t296 = concat(0x0, (((~(v10811) & ~(v10815)) == 1) ? 0x1 : 0x0))
  t297 = (v10819 ^ v10360)
  t298 = (v10821 - v10747)
  t299 = (v10828 - v10769)
  t300 = (v10844 + v10836)
  t301 = (v10846 * v10817)
  t302 = concat(0x0, (((~(v10869) & ~(v10873)) == 1) ? 0x1 : 0x0))
  t303 = (v10364 + v10345)
  t304 = (v10877 + v10692)
  t305 = (v10759 - v10769)
  t306 = (v10885 + v10769)
  t307 = (v10893 - v10854)
  t308 = (v10901 + v10854)
  t309 = (v10909 * v10875)
  t310 = (v10917 + v10925)
  t311 = (v10948 ^ v10360)
  t312 = (v10957 ^ v10360)
  t313 = (v10950 + v10968)
  t314 = (v10959 - v10981)
  t315 = (v10997 + v10989)
  t316 = (v11007 + v10981)
  t317 = (v10999 * v10817)
  t318 = (v11009 + v11017)
  t319 = (v11040 ^ v10360)
  t320 = (v11049 - v11042)
  t321 = (v11059 + v11051)
  t322 = concat(0x0, (((v10777 == 1) ? 0x1 : 0x0) | (((~(v10869) & ~(v10873)) == 1) ? 0x1 : 0x0)))
  t323 = zext<?>(v11077)
  t324 = (v11061 * v11078)
  t325 = (v11042 + v11084)
  t326 = (v11086 + v11080)
  t327 = (v11113 ^ v10360)
  t328 = (v10739 - v11115)
  t329 = (v11130 + v11122)
  t330 = (v11132 * v11078)
  t331 = (v11115 + v11084)
  t332 = (v11144 + v11140)
  t333 = zext<?>(v11441)
  t334 = zext<?>(v11446)
  t335 = zext<?>(v11903)
  t336 = concat(extract<63:8>(v11904), (extract<7:0>(v10360) & (((~(v10811) & ~(v10815)) == 1) ? 0x1 : 0x0)))
  t337 = zext<?>(v11926)
  t338 = (v11917 * v11927)
  t339 = (v12235 - v11940)
  t340 = (v12275 ^ v12273)
  t341 = (v12277 * v12273)
  t342 = (v12288 >> 0x3c)
  t343 = (v12297 >> 0x20)
  t344 = (v12299 >> (zext<64>(extract<7:0>(v12290)) & 0x3f))
  t345 = (v12313 + v12265)
  t346 = (v12306 ^ v12284)
  t347 = (v12323 * v12273)
  t348 = (v12336 ^ v12334)
  t349 = (v12338 * v12334)
  t350 = (v12349 >> 0x3c)
  t351 = (v12358 >> 0x20)
  t352 = (v12360 >> (zext<64>(extract<7:0>(v12351)) & 0x3f))
  t353 = (v12367 ^ v12345)
  t354 = (v12374 * v12334)
  t355 = (v12330 ^ v12381)
  t356 = (v12394 ^ v12392)
  t357 = (v12396 * v12392)
  t358 = (v12407 >> 0x3c)
  t359 = (v12416 >> 0x20)
  t360 = (v12418 >> (zext<64>(extract<7:0>(v12409)) & 0x3f))
  t361 = (v12432 ^ v12385)
  t362 = (v12425 ^ v12403)
  t363 = (v12441 * v12392)
  t364 = (v12448 ^ v12381)
  t365 = (v12459 ^ v12452)
  t366 = (v12461 | v12434)
  t367 = (v12477 ^ v12475)
  t368 = (v12479 * v12475)
  t369 = (v12490 >> 0x3c)
  t370 = (v12499 >> 0x20)
  t371 = (v12501 >> (zext<64>(extract<7:0>(v12492)) & 0x3f))
  t372 = (v12508 ^ v12486)
  t373 = (v12515 * v12475)
  t374 = (v12522 ^ v12381)
  t375 = (v12533 ^ v12526)
  t376 = zext<?>(v12559)
  t377 = concat(extract<63:8>(v12560), (extract<7:0>(v12546) & v10937))
  t378 = (v12569 + v11915)
  t379 = (v12585 - v12577)
  t380 = zext<?>(v12596)
  t381 = (v12587 * v12597)
  t382 = (v12535 | v12468)
  t383 = concat(0x0, ((v12626 == 1) ? 0x1 : 0x0))
  t384 = (v12649 + v12075)
  t385 = (v12672 * v12019)
  t386 = (v12680 ^ v12678)
  t387 = (v12682 * v12678)
  t388 = (v12693 >> 0x3c)
  t389 = (v12702 >> 0x20)
  t390 = (v12704 >> (zext<64>(extract<7:0>(v12695)) & 0x3f))
  t391 = (v12718 * v12019)
  t392 = (v12724 ^ v12546)
  t393 = (v12733 - v12726)
  t394 = (v12674 + v12735)
  t395 = (v12720 + v12735)
  t396 = (v12735 + v12019)
  t397 = zext<?>(v12767)
  t398 = (v12711 ^ v12689)
  t399 = (v12775 * v12678)
  t400 = (v12782 ^ v12381)
  t401 = (v12786 - v11915)
  t402 = (v12793 - v11940)
  t403 = (v12809 - v12610)
  t404 = (v12825 + v12817)
  t405 = (v12577 + v12006)
  t406 = (v12835 + v12610)
  t407 = (v12827 * v12768)
  t408 = (v12843 + v12855)
  t409 = (v12857 + v12865)
  t410 = (v12867 + v12851)
  t411 = (v12768 | v12597)
  t412 = (v12896 | v12903)
  t413 = (v12743 * v12905)
  t414 = (v12751 - v12912)
  t415 = (v12759 - v12912)
  t416 = (v12912 + v12726)
  t417 = (v12916 * v12946)
  t418 = (v12924 - v12964)
  t419 = (v12932 + v12964)
  t420 = (v12984 + v12976)
  t421 = (v12968 * v12883)
  t422 = (v12986 + v12994)
  t423 = (v13006 ^ v13008)
  t424 = (v13017 - v13010)
  t425 = (v13027 + v13019)
  t426 = (v13037 | v12894)
  t427 = (v13039 | v12883)
  t428 = (v13062 | v12903)
  t429 = (v13076 + v13010)
  t430 = (v13029 * v13069)
  t431 = (v13078 + v13086)
  t432 = -(v13100)
  t433 = (v13102 * v12883)
  t434 = (v13110 + v13100)
  t435 = zext<?>(v13122)
  t436 = concat(extract<63:8>(v13123), ~(extract<7:0>(v13008)))
  t437 = -(v13129)
  t438 = concat(extract<63:8>(v13123), (~(extract<7:0>(v13008)) | ((v10777 == 1) ? 0x1 : 0x0)))
  t439 = concat(extract<63:8>(v13157), 0x1)
  t440 = concat(extract<63:8>(v13157), (0x1 | ((v10777 == 1) ? 0x1 : 0x0)))
  t441 = concat(extract<63:8>(v13157), ((0x1 | ((v10777 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v13008)) | ((v10777 == 1) ? 0x1 : 0x0))))
  t442 = zext<?>(v13222)
  t443 = (v13223 | v12883)
  t444 = (v13225 * v13131)
  t445 = (v13232 + v13129)
  t446 = (v13255 ^ v13008)
  t447 = (v13264 - v13257)
  t448 = (v13274 + v13266)
  t449 = (v13276 * v13069)
  t450 = (v13288 + v13257)
  t451 = (v13290 + v13284)
  t452 = (v13317 * v13319)
  t453 = (v13325 + v13321)
  t454 = (v13394 ^ v13008)
  t455 = (v13396 - v13362)
  t456 = (v13413 - v13411)
  t457 = (v13429 + v13421)
  t458 = (v13362 + v13411)
  t459 = (v13455 + v13447)
  t460 = (v13431 * v13319)
  t461 = (v13457 + v13465)
  t462 = (v13411 + v13502)
  t463 = (v13512 + v13504)
  t464 = (v12855 * v12905)
  t465 = (v13545 * v12905)
  t466 = (v13561 + v13557)
  t467 = (v13563 * v13319)
  t468 = (v13557 - v13571)
  t469 = (v13585 + v13583)
  t470 = (v13587 * v12883)
  t471 = (v13553 + v13502)
  t472 = (v13599 + v13571)
  t473 = (v13607 + v13595)
  t474 = (v13623 + v13615)
  t475 = (v13625 + v12875)
  t476 = (v10337 + 0xe0)
  t477 = (v13643 + 0x8)
  t478 = (v13655 - 0x8)
  t479 = (v13657 + 0x8)
  t480 = (0x1c0 + v13732)
  t481 = (v13733 + 0x8)
  t482 = extract<63:56>(v2048)
  t483 = extract<55:48>(v2048)
  t484 = extract<47:40>(v2048)
  t485 = extract<39:32>(v2048)
  t486 = extract<31:24>(v2048)
  t487 = extract<23:16>(v2048)
  t488 = extract<15:8>(v2048)
  t489 = extract<63:56>(v2050)
  t490 = extract<55:48>(v2050)
  t491 = extract<47:40>(v2050)
  t492 = extract<39:32>(v2050)
  t493 = extract<31:24>(v2050)
  t494 = extract<23:16>(v2050)
  t495 = extract<15:8>(v2050)
  t496 = extract<63:56>(v2054)
  t497 = extract<55:48>(v2054)
  t498 = extract<47:40>(v2054)
  t499 = extract<39:32>(v2054)
  t500 = extract<31:24>(v2054)
  t501 = extract<23:16>(v2054)
  t502 = extract<15:8>(v2054)
  t503 = extract<63:56>(v2058)
  t504 = extract<55:48>(v2058)
  t505 = extract<47:40>(v2058)
  t506 = extract<39:32>(v2058)
  t507 = extract<31:24>(v2058)
  t508 = extract<23:16>(v2058)
  t509 = extract<15:8>(v2058)
  t510 = extract<63:56>(v2056)
  t511 = extract<55:48>(v2056)
  t512 = extract<47:40>(v2056)
  t513 = extract<39:32>(v2056)
  t514 = extract<31:24>(v2056)
  t515 = extract<23:16>(v2056)
  t516 = extract<15:8>(v2056)
  t517 = extract<63:56>(v2051)
  t518 = extract<55:48>(v2051)
  t519 = extract<47:40>(v2051)
  t520 = extract<39:32>(v2051)
  t521 = extract<31:24>(v2051)
  t522 = extract<23:16>(v2051)
  t523 = extract<15:8>(v2051)
  t524 = extract<63:56>(v2053)
  t525 = extract<55:48>(v2053)
  t526 = extract<47:40>(v2053)
  t527 = extract<39:32>(v2053)
  t528 = extract<31:24>(v2053)
  t529 = extract<23:16>(v2053)
  t530 = extract<15:8>(v2053)
  t531 = extract<63:56>(v2055)
  t532 = extract<55:48>(v2055)
  t533 = extract<47:40>(v2055)
  t534 = extract<39:32>(v2055)
  t535 = extract<31:24>(v2055)
  t536 = extract<23:16>(v2055)
  t537 = extract<15:8>(v2055)
  t538 = extract<63:56>(v2057)
  t539 = extract<55:48>(v2057)
  t540 = extract<47:40>(v2057)
  t541 = extract<39:32>(v2057)
  t542 = extract<31:24>(v2057)
  t543 = extract<23:16>(v2057)
  t544 = extract<15:8>(v2057)
  t545 = extract<63:56>(v2403)
  t546 = extract<55:48>(v2403)
  t547 = extract<47:40>(v2403)
  t548 = extract<39:32>(v2403)
  t549 = extract<31:24>(v2403)
  t550 = extract<23:16>(v2403)
  t551 = extract<15:8>(v2403)
  t552 = extract<63:56>(v2059)
  t553 = extract<55:48>(v2059)
  t554 = extract<47:40>(v2059)
  t555 = extract<39:32>(v2059)
  t556 = extract<31:24>(v2059)
  t557 = extract<23:16>(v2059)
  t558 = extract<15:8>(v2059)
  t559 = extract<63:56>(v2049)
  t560 = extract<55:48>(v2049)
  t561 = extract<47:40>(v2049)
  t562 = extract<39:32>(v2049)
  t563 = extract<31:24>(v2049)
  t564 = extract<23:16>(v2049)
  t565 = extract<15:8>(v2049)
  t566 = extract<63:56>(v3753)
  t567 = extract<55:48>(v3753)
  t568 = extract<47:40>(v3753)
  t569 = extract<39:32>(v3753)
  t570 = extract<31:24>(v3753)
  t571 = extract<23:16>(v3753)
  t572 = extract<15:8>(v3753)
  t573 = (v4015 - v4022)
  t574 = extract<63:56>(v4112)
  t575 = extract<55:48>(v4112)
  t576 = extract<47:40>(v4112)
  t577 = extract<39:32>(v4112)
  t578 = extract<31:24>(v4112)
  t579 = extract<23:16>(v4112)
  t580 = extract<15:8>(v4112)
  t581 = extract<63:56>(v4474)
  t582 = extract<55:48>(v4474)
  t583 = extract<47:40>(v4474)
  t584 = extract<39:32>(v4474)
  t585 = extract<31:24>(v4474)
  t586 = extract<23:16>(v4474)
  t587 = extract<15:8>(v4474)
  t588 = extract<63:56>(v4487)
  t589 = extract<55:48>(v4487)
  t590 = extract<47:40>(v4487)
  t591 = extract<39:32>(v4487)
  t592 = extract<31:24>(v4487)
  t593 = extract<23:16>(v4487)
  t594 = extract<15:8>(v4487)
  t595 = extract<63:56>(v4500)
  t596 = extract<55:48>(v4500)
  t597 = extract<47:40>(v4500)
  t598 = extract<39:32>(v4500)
  t599 = extract<31:24>(v4500)
  t600 = extract<23:16>(v4500)
  t601 = extract<15:8>(v4500)
  t602 = extract<63:56>(v5447)
  t603 = extract<55:48>(v5447)
  t604 = extract<47:40>(v5447)
  t605 = extract<39:32>(v5447)
  t606 = extract<31:24>(v5447)
  t607 = extract<23:16>(v5447)
  t608 = extract<15:8>(v5447)
  t609 = extract<63:56>(v5539)
  t610 = extract<55:48>(v5539)
  t611 = extract<47:40>(v5539)
  t612 = extract<39:32>(v5539)
  t613 = extract<31:24>(v5539)
  t614 = extract<23:16>(v5539)
  t615 = extract<15:8>(v5539)
  t616 = extract<63:56>(v5563)
  t617 = extract<55:48>(v5563)
  t618 = extract<47:40>(v5563)
  t619 = extract<39:32>(v5563)
  t620 = extract<31:24>(v5563)
  t621 = extract<23:16>(v5563)
  t622 = extract<15:8>(v5563)
  t623 = extract<63:56>(v5682)
  t624 = extract<55:48>(v5682)
  t625 = extract<47:40>(v5682)
  t626 = extract<39:32>(v5682)
  t627 = extract<31:24>(v5682)
  t628 = extract<23:16>(v5682)
  t629 = extract<15:8>(v5682)
  t630 = extract<63:56>(v5744)
  t631 = extract<55:48>(v5744)
  t632 = extract<47:40>(v5744)
  t633 = extract<39:32>(v5744)
  t634 = extract<31:24>(v5744)
  t635 = extract<23:16>(v5744)
  t636 = extract<15:8>(v5744)
  t637 = extract<63:56>(v6097)
  t638 = extract<55:48>(v6097)
  t639 = extract<47:40>(v6097)
  t640 = extract<39:32>(v6097)
  t641 = extract<31:24>(v6097)
  t642 = extract<23:16>(v6097)
  t643 = extract<15:8>(v6097)
  t644 = extract<63:56>(v7072)
  t645 = extract<55:48>(v7072)
  t646 = extract<47:40>(v7072)
  t647 = extract<39:32>(v7072)
  t648 = extract<31:24>(v7072)
  t649 = extract<23:16>(v7072)
  t650 = extract<15:8>(v7072)
  t651 = (v7334 - v7341)
  t652 = (0x1 & ((v7259 == 1) ? 0x1 : 0x0))
  t653 = zext<?>(v7400)
  t654 = (extract<31:0>(v7358) & v7401)
  t655 = extract<63:56>(v7405)
  t656 = extract<55:48>(v7405)
  t657 = extract<47:40>(v7405)
  t658 = extract<39:32>(v7405)
  t659 = extract<31:24>(v7404)
  t660 = extract<23:16>(v7404)
  t661 = extract<15:8>(v7404)
  t662 = extract<63:56>(v7434)
  t663 = extract<55:48>(v7434)
  t664 = extract<47:40>(v7434)
  t665 = extract<39:32>(v7434)
  t666 = extract<31:24>(v7434)
  t667 = extract<23:16>(v7434)
  t668 = extract<15:8>(v7434)
  t669 = extract<63:56>(v7796)
  t670 = extract<55:48>(v7796)
  t671 = extract<47:40>(v7796)
  t672 = extract<39:32>(v7796)
  t673 = extract<31:24>(v7796)
  t674 = extract<23:16>(v7796)
  t675 = extract<15:8>(v7796)
  t676 = extract<63:56>(v7809)
  t677 = extract<55:48>(v7809)
  t678 = extract<47:40>(v7809)
  t679 = extract<39:32>(v7809)
  t680 = extract<31:24>(v7809)
  t681 = extract<23:16>(v7809)
  t682 = extract<15:8>(v7809)
  t683 = extract<63:56>(v7822)
  t684 = extract<55:48>(v7822)
  t685 = extract<47:40>(v7822)
  t686 = extract<39:32>(v7822)
  t687 = extract<31:24>(v7822)
  t688 = extract<23:16>(v7822)
  t689 = extract<15:8>(v7822)
  t690 = extract<63:56>(v7692)
  t691 = extract<55:48>(v7692)
  t692 = extract<47:40>(v7692)
  t693 = extract<39:32>(v7692)
  t694 = extract<31:24>(v7692)
  t695 = extract<23:16>(v7692)
  t696 = extract<15:8>(v7692)
  t697 = extract<63:56>(v7715)
  t698 = extract<55:48>(v7715)
  t699 = extract<47:40>(v7715)
  t700 = extract<39:32>(v7715)
  t701 = extract<31:24>(v7715)
  t702 = extract<23:16>(v7715)
  t703 = extract<15:8>(v7715)
  t704 = extract<63:56>(v8646)
  t705 = extract<55:48>(v8646)
  t706 = extract<47:40>(v8646)
  t707 = extract<39:32>(v8646)
  t708 = extract<31:24>(v8646)
  t709 = extract<23:16>(v8646)
  t710 = extract<15:8>(v8646)
  t711 = extract<63:56>(v8769)
  t712 = extract<55:48>(v8769)
  t713 = extract<47:40>(v8769)
  t714 = extract<39:32>(v8769)
  t715 = extract<31:24>(v8769)
  t716 = extract<23:16>(v8769)
  t717 = extract<15:8>(v8769)
  t718 = extract<63:56>(v8861)
  t719 = extract<55:48>(v8861)
  t720 = extract<47:40>(v8861)
  t721 = extract<39:32>(v8861)
  t722 = extract<31:24>(v8861)
  t723 = extract<23:16>(v8861)
  t724 = extract<15:8>(v8861)
  t725 = extract<63:56>(v8885)
  t726 = extract<55:48>(v8885)
  t727 = extract<47:40>(v8885)
  t728 = extract<39:32>(v8885)
  t729 = extract<31:24>(v8885)
  t730 = extract<23:16>(v8885)
  t731 = extract<15:8>(v8885)
  t732 = extract<63:56>(v9066)
  t733 = extract<55:48>(v9066)
  t734 = extract<47:40>(v9066)
  t735 = extract<39:32>(v9066)
  t736 = extract<31:24>(v9066)
  t737 = extract<23:16>(v9066)
  t738 = extract<15:8>(v9066)
  t739 = extract<63:56>(v9237)
  t740 = extract<55:48>(v9237)
  t741 = extract<47:40>(v9237)
  t742 = extract<39:32>(v9237)
  t743 = extract<31:24>(v9237)
  t744 = extract<23:16>(v9237)
  t745 = extract<15:8>(v9237)
  t746 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v9075, v9076, v9077, v9078, v9079, v9080, v9081, v9082)
  t747 = concat(v9013, v9014, v9015, v9016, v9017, v9018, v9019, v9020, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t748 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t749 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t750 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v2461, v2462, v2463, v2464, v2465, v2466, v2467, v2468)
  t751 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t752 = concat(v8963, v8964, v8965, v8966, v8967, v8968, v8969, v8970, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t753 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t754 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v8952, v8953, v8954, v8955, v8956, v8957, v8958, v8959)
  t755 = concat(v8941, v8942, v8943, v8944, v8945, v8946, v8947, v8948, v8930, v8931, v8932, v8933, v8934, v8935, v8936, v8937)
  t756 = extract<63:56>(v10263)
  t757 = extract<55:48>(v10263)
  t758 = extract<47:40>(v10263)
  t759 = extract<39:32>(v10263)
  t760 = extract<31:24>(v10263)
  t761 = extract<23:16>(v10263)
  t762 = extract<15:8>(v10263)
  t763 = extract<63:56>(v10284)
  t764 = extract<55:48>(v10284)
  t765 = extract<47:40>(v10284)
  t766 = extract<39:32>(v10284)
  t767 = extract<31:24>(v10284)
  t768 = extract<23:16>(v10284)
  t769 = extract<15:8>(v10284)
  t770 = extract<63:56>(v9419)
  t771 = extract<55:48>(v9419)
  t772 = extract<47:40>(v9419)
  t773 = extract<39:32>(v9419)
  t774 = extract<31:24>(v9419)
  t775 = extract<23:16>(v9419)
  t776 = extract<15:8>(v9419)
  t777 = (v10360 - v10696)
  t778 = (v10360 - v10773)
  t779 = ((v10777 == 1) ? 0x1 : 0x0)
  t780 = extract<63:56>(v10240)
  t781 = extract<55:48>(v10240)
  t782 = extract<47:40>(v10240)
  t783 = extract<39:32>(v10240)
  t784 = extract<31:24>(v10240)
  t785 = extract<23:16>(v10240)
  t786 = extract<15:8>(v10240)
  t787 = (v10360 - v10800)
  t788 = (v10360 - v10858)
  t789 = extract<63:56>(v11021)
  t790 = extract<55:48>(v11021)
  t791 = extract<47:40>(v11021)
  t792 = extract<39:32>(v11021)
  t793 = extract<31:24>(v11021)
  t794 = extract<23:16>(v11021)
  t795 = extract<15:8>(v11021)
  t796 = (((v10777 == 1) ? 0x1 : 0x0) | (((~(v10869) & ~(v10873)) == 1) ? 0x1 : 0x0))
  t797 = zext<?>(v11076)
  t798 = extract<63:56>(v11094)
  t799 = extract<55:48>(v11094)
  t800 = extract<47:40>(v11094)
  t801 = extract<39:32>(v11094)
  t802 = extract<31:24>(v11094)
  t803 = extract<23:16>(v11094)
  t804 = extract<15:8>(v11094)
  t805 = extract<63:56>(v11190)
  t806 = extract<55:48>(v11190)
  t807 = extract<47:40>(v11190)
  t808 = extract<39:32>(v11190)
  t809 = extract<31:24>(v11190)
  t810 = extract<23:16>(v11190)
  t811 = extract<15:8>(v11190)
  t812 = extract<31:0>(v10360)
  t813 = (v11441 & extract<31:0>(v11444))
  t814 = extract<63:56>(v11447)
  t815 = extract<55:48>(v11447)
  t816 = extract<47:40>(v11447)
  t817 = extract<39:32>(v11447)
  t818 = extract<31:24>(v11446)
  t819 = extract<23:16>(v11446)
  t820 = extract<15:8>(v11446)
  t821 = (extract<7:0>(v10360) & (((~(v10811) & ~(v10815)) == 1) ? 0x1 : 0x0))
  t822 = zext<?>(v11925)
  t823 = extract<63:56>(v11927)
  t824 = extract<55:48>(v11927)
  t825 = extract<47:40>(v11927)
  t826 = extract<39:32>(v11927)
  t827 = extract<31:24>(v11926)
  t828 = extract<23:16>(v11926)
  t829 = extract<15:8>(v11926)
  t830 = extract<63:56>(v12006)
  t831 = extract<55:48>(v12006)
  t832 = extract<47:40>(v12006)
  t833 = extract<39:32>(v12006)
  t834 = extract<31:24>(v12006)
  t835 = extract<23:16>(v12006)
  t836 = extract<15:8>(v12006)
  t837 = extract<63:56>(v12021)
  t838 = extract<55:48>(v12021)
  t839 = extract<47:40>(v12021)
  t840 = extract<39:32>(v12021)
  t841 = extract<31:24>(v12021)
  t842 = extract<23:16>(v12021)
  t843 = extract<15:8>(v12021)
  t844 = extract<63:56>(v12034)
  t845 = extract<55:48>(v12034)
  t846 = extract<47:40>(v12034)
  t847 = extract<39:32>(v12034)
  t848 = extract<31:24>(v12034)
  t849 = extract<23:16>(v12034)
  t850 = extract<15:8>(v12034)
  t851 = extract<63:56>(v12047)
  t852 = extract<55:48>(v12047)
  t853 = extract<47:40>(v12047)
  t854 = extract<39:32>(v12047)
  t855 = extract<31:24>(v12047)
  t856 = extract<23:16>(v12047)
  t857 = extract<15:8>(v12047)
  t858 = extract<63:56>(v12075)
  t859 = extract<55:48>(v12075)
  t860 = extract<47:40>(v12075)
  t861 = extract<39:32>(v12075)
  t862 = extract<31:24>(v12075)
  t863 = extract<23:16>(v12075)
  t864 = extract<15:8>(v12075)
  t865 = extract<63:56>(v11940)
  t866 = extract<55:48>(v11940)
  t867 = extract<47:40>(v11940)
  t868 = extract<39:32>(v11940)
  t869 = extract<31:24>(v11940)
  t870 = extract<23:16>(v11940)
  t871 = extract<15:8>(v11940)
  t872 = extract<63:56>(v10360)
  t873 = extract<55:48>(v10360)
  t874 = extract<47:40>(v10360)
  t875 = extract<39:32>(v10360)
  t876 = extract<31:24>(v10360)
  t877 = extract<23:16>(v10360)
  t878 = extract<15:8>(v10360)
  t879 = extract<31:0>(v12546)
  t880 = (extract<7:0>(v12546) & v10937)
  t881 = zext<?>(v12595)
  t882 = extract<63:56>(v12597)
  t883 = extract<55:48>(v12597)
  t884 = extract<47:40>(v12597)
  t885 = extract<39:32>(v12597)
  t886 = extract<31:24>(v12596)
  t887 = extract<23:16>(v12596)
  t888 = extract<15:8>(v12596)
  t889 = extract<63:56>(v12632)
  t890 = extract<55:48>(v12632)
  t891 = extract<47:40>(v12632)
  t892 = extract<39:32>(v12632)
  t893 = extract<31:24>(v12632)
  t894 = extract<23:16>(v12632)
  t895 = extract<15:8>(v12632)
  t896 = extract<63:56>(v12653)
  t897 = extract<55:48>(v12653)
  t898 = extract<47:40>(v12653)
  t899 = extract<39:32>(v12653)
  t900 = extract<31:24>(v12653)
  t901 = extract<23:16>(v12653)
  t902 = extract<15:8>(v12653)
  t903 = (extract<31:0>(v12645) & concat(v10934, v10935, v10936, v10937))
  t904 = extract<63:56>(v12946)
  t905 = extract<55:48>(v12946)
  t906 = extract<47:40>(v12946)
  t907 = extract<39:32>(v12946)
  t908 = extract<31:0>(v13008)
  t909 = extract<63:56>(v12875)
  t910 = extract<55:48>(v12875)
  t911 = extract<47:40>(v12875)
  t912 = extract<39:32>(v12875)
  t913 = extract<31:24>(v12875)
  t914 = extract<23:16>(v12875)
  t915 = extract<15:8>(v12875)
  t916 = extract<63:56>(v12998)
  t917 = extract<55:48>(v12998)
  t918 = extract<47:40>(v12998)
  t919 = extract<39:32>(v12998)
  t920 = extract<31:24>(v12998)
  t921 = extract<23:16>(v12998)
  t922 = extract<15:8>(v12998)
  t923 = extract<63:56>(v13090)
  t924 = extract<55:48>(v13090)
  t925 = extract<47:40>(v13090)
  t926 = extract<39:32>(v13090)
  t927 = extract<31:24>(v13090)
  t928 = extract<23:16>(v13090)
  t929 = extract<15:8>(v13090)
  t930 = extract<63:56>(v13114)
  t931 = extract<55:48>(v13114)
  t932 = extract<47:40>(v13114)
  t933 = extract<39:32>(v13114)
  t934 = extract<31:24>(v13114)
  t935 = extract<23:16>(v13114)
  t936 = extract<15:8>(v13114)
  t937 = ((0x1 | ((v10777 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v13008)) | ((v10777 == 1) ? 0x1 : 0x0)))
  t938 = zext<?>(v13221)
  t939 = extract<63:56>(v13236)
  t940 = extract<55:48>(v13236)
  t941 = extract<47:40>(v13236)
  t942 = extract<39:32>(v13236)
  t943 = extract<31:24>(v13236)
  t944 = extract<23:16>(v13236)
  t945 = extract<15:8>(v13236)
  t946 = extract<63:56>(v13298)
  t947 = extract<55:48>(v13298)
  t948 = extract<47:40>(v13298)
  t949 = extract<39:32>(v13298)
  t950 = extract<31:24>(v13298)
  t951 = extract<23:16>(v13298)
  t952 = extract<15:8>(v13298)
  t953 = extract<63:56>(v13327)
  t954 = extract<55:48>(v13327)
  t955 = extract<47:40>(v13327)
  t956 = extract<39:32>(v13327)
  t957 = extract<31:24>(v13327)
  t958 = extract<23:16>(v13327)
  t959 = extract<15:8>(v13327)
  t960 = extract<63:56>(v13469)
  t961 = extract<55:48>(v13469)
  t962 = extract<47:40>(v13469)
  t963 = extract<39:32>(v13469)
  t964 = extract<31:24>(v13469)
  t965 = extract<23:16>(v13469)
  t966 = extract<15:8>(v13469)
  t967 = extract<63:56>(v13522)
  t968 = extract<55:48>(v13522)
  t969 = extract<47:40>(v13522)
  t970 = extract<39:32>(v13522)
  t971 = extract<31:24>(v13522)
  t972 = extract<23:16>(v13522)
  t973 = extract<15:8>(v13522)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141532df4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14011505d: mov rbp, rsp
    rbp = v2783;

    // 0x140115067: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14011506f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14011507b: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1401150b5: mov rbx, r9
    rbx = v2851;

    // 0x1401150b8: xor rbx, rdi
    rbx = v2853;

    // 0x1401150bf: mov rcx, rbx
    rcx = v2864;

    // 0x1401150c6: mov rdx, rbx
    rdx = v2864;

    // 0x1401150e4: mov r14, r9
    r14 = v2851;

    // 0x1401150e7: xor r14, rbx
    r14 = v2912;

    // 0x1401150ee: mov rcx, r14
    rcx = v2923;

    // 0x1401150f5: mov rdi, r14
    rdi = v2923;

    // 0x140115120: mov r14, r9
    r14 = v2851;

    // 0x140115123: xor r14, rdx
    r14 = v2979;

    // 0x14011512a: mov rcx, r14
    rcx = v2990;

    // 0x140115131: mov r15, r14
    r15 = v2990;

    // 0x140115154: or rcx, rbx
    rcx = v2972;

    // 0x140115164: mov r14, r9
    r14 = v2851;

    // 0x140115167: xor r14, rbx
    r14 = v3062;

    // 0x14011516e: mov rcx, r14
    rcx = v3073;

    // 0x140115175: mov r15, r14
    r15 = v3073;

    // 0x1401151a4: imul r10, rcx
    r10 = v2893;

    // 0x1401151d0: mov rbx, rcx
    rbx = v3199;

    // 0x1401151d9: mov r14, rbx
    r14 = v3219;

    // 0x14011521b: sub r12, r14
    r12 = v3288;

    // 0x140115247: sub rbx, r14
    rbx = v3219;

    // 0x14011524a: add rsi, r14
    rsi = v3345;

    // 0x14011524d: sub rbx, r15
    rbx = v3353;

    // 0x140115250: add rsi, r15
    rsi = v3361;

    // 0x14011525b: add rsi, rbx
    rsi = v3377;

    // 0x140115278: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x14011527c: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1401152af: add r8, r14
    r8 = v3469;

    // 0x1401152c3: mov r10, rcx
    r10 = v3199;

    // 0x1401152dc: imul r14, r10
    r14 = v3521;

    // 0x1401152e0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2805;

    // 0x14011530b: imul r14, r10
    r14 = v3590;

    // 0x14011531c: xor r9, r8
    r9 = v3610;

    // 0x140115323: mov rcx, r9
    rcx = v3619;

    // 0x14011532a: mov rdx, r9
    rdx = v3619;

    // 0x140115342: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140115354: mov r10, rax
    r10 = v3678;

    // 0x140115357: xor r10, r9
    r10 = t1;

    // 0x14011535a: imul r10, r9
    r10 = t2;

    // 0x14011535e: mov rcx, r10
    rcx = v3691;

    // 0x140115361: shr rcx, 0x3c
    rcx = t3;

    // 0x140115365: mov r8, r10
    r8 = v3691;

    // 0x140115368: shr r8, 0x20
    r8 = t4;

    // 0x14011536c: shr r8, cl
    r8 = t5;

    // 0x140115379: xor r8, r10
    r8 = t6;

    // 0x14011537c: imul r8, r9
    r8 = t7;

    // 0x14011538a: mov r9, rax
    r9 = v3678;

    // 0x14011538d: mov r15, rax
    r15 = v3678;

    // 0x140115390: xor r9, rdi
    r9 = t8;

    // 0x140115393: imul r9, rdi
    r9 = t9;

    // 0x140115397: mov rcx, r9
    rcx = v3762;

    // 0x14011539a: shr rcx, 0x3c
    rcx = t10;

    // 0x14011539e: mov r14, r9
    r14 = v3762;

    // 0x1401153a1: shr r14, 0x20
    r14 = t11;

    // 0x1401153a5: shr r14, cl
    r14 = t12;

    // 0x1401153a8: xor r14, r9
    r14 = t13;

    // 0x1401153ab: imul r14, rdi
    r14 = t14;

    // 0x1401153af: xor r14, r8
    r14 = t15;

    // 0x1401153bc: xor r10, r14
    r10 = t16;

    // 0x1401153c9: mov r9, rax
    r9 = v3678;

    // 0x1401153cc: xor r9, rdi
    r9 = t17;

    // 0x1401153cf: imul r9, rdi
    r9 = t18;

    // 0x1401153d3: mov rcx, r9
    rcx = v3829;

    // 0x1401153d6: shr rcx, 0x3c
    rcx = t19;

    // 0x1401153da: mov r14, r9
    r14 = v3829;

    // 0x1401153dd: shr r14, 0x20
    r14 = t20;

    // 0x1401153e1: shr r14, cl
    r14 = t21;

    // 0x1401153e4: xor r14, r9
    r14 = t22;

    // 0x1401153e7: imul r14, rdi
    r14 = t23;

    // 0x1401153eb: xor r14, r8
    r14 = t24;

    // 0x1401153f8: xor rcx, r14
    rcx = t25;

    // 0x140115408: imul r9, qword ptr [rbp - 0x58]
    r9 = v3887;

    // 0x140115410: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3173;

    // 0x14011542b: or rcx, r10
    rcx = t26;

    // 0x14011542e: sete r10b
    r10 = t27;

    // 0x14011543c: mov rax, r15
    rax = v3753;

    // 0x140115446: xor r15, r14
    r15 = t28;

    // 0x140115449: imul r15, r14
    r15 = t29;

    // 0x14011544d: mov rcx, r15
    rcx = v3966;

    // 0x140115450: shr rcx, 0x3c
    rcx = t30;

    // 0x140115454: mov r12, r15
    r12 = v3966;

    // 0x140115457: shr r12, 0x20
    r12 = t31;

    // 0x14011545b: shr r12, cl
    r12 = t32;

    // 0x14011545e: xor r12, r15
    r12 = t33;

    // 0x140115461: imul r12, r14
    r12 = t34;

    // 0x140115468: mov rbx, rdx
    rbx = v4006;

    // 0x14011546b: xor r12, r8
    r12 = t35;

    // 0x14011547d: sete dl
    rdx = t36;

    // 0x14011548a: mov r14, rax
    r14 = v3946;

    // 0x14011548d: xor r14, r10
    r14 = t37;

    // 0x140115490: imul r14, r10
    r14 = t38;

    // 0x140115494: mov rcx, r14
    rcx = v4052;

    // 0x140115497: shr rcx, 0x3c
    rcx = t39;

    // 0x14011549b: mov rax, r14
    rax = v4052;

    // 0x14011549e: shr rax, 0x20
    rax = t40;

    // 0x1401154a2: shr rax, cl
    rax = t41;

    // 0x1401154ae: xor rax, r14
    rax = t42;

    // 0x1401154b1: imul rax, r10
    rax = t43;

    // 0x1401154b5: xor rax, r8
    rax = t44;

    // 0x1401154bf: add rdi, r9
    rdi = v3895;

    // 0x1401154c2: mov rcx, rax
    rcx = v4112;

    // 0x1401154c5: sub rcx, rdi
    rcx = t45;

    // 0x1401154d2: add rax, rcx
    rax = t46;

    // 0x1401154d9: add rax, rdi
    rax = v4130;

    // 0x1401154dc: mov r15, rax
    r15 = v4162;

    // 0x1401154e9: mov r12, qword ptr [rbp - 0x10]
    r12 = v2807;

    // 0x1401154ed: mov r9, r12
    r9 = v4174;

    // 0x1401154f0: xor r9, r8
    r9 = v4172;

    // 0x1401154f7: mov rcx, r9
    rcx = v4185;

    // 0x1401154fe: mov rdi, r9
    rdi = v4185;

    // 0x140115512: mov r14, r12
    r14 = v4174;

    // 0x140115515: xor r14, r10
    r14 = v4214;

    // 0x14011551c: mov rcx, r14
    rcx = v4225;

    // 0x140115523: mov rdx, r14
    rdx = v4225;

    // 0x140115555: mov r9, r12
    r9 = v4174;

    // 0x140115558: xor r9, rdi
    r9 = v4292;

    // 0x14011555f: mov rcx, r9
    rcx = v4303;

    // 0x140115566: mov r10, r9
    r10 = v4303;

    // 0x140115597: mov r14, r15
    r14 = v4170;

    // 0x1401155c3: mov r9, r12
    r9 = v4174;

    // 0x1401155c6: xor r9, r8
    r9 = v4417;

    // 0x1401155cd: mov rcx, r9
    rcx = v4428;

    // 0x1401155d4: mov r10, r9
    r10 = v4428;

    // 0x1401155de: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x1401155e2: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1401155e9: mov r15, qword ptr [rcx + 8]
    r15 = v2048;

    // 0x1401155ed: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x1401155f5: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x140115603: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x140115611: mov rax, qword ptr [rcx + 0x198]
    rax = v2729;

    // 0x140115629: mov rax, qword ptr [rbp - 0x30]
    rax = v3481;

    // 0x140115657: mov r9, rax
    r9 = v4593;

    // 0x140115664: mov rsi, r12
    rsi = v4174;

    // 0x140115667: xor rsi, rax
    rsi = v4597;

    // 0x14011566e: mov rcx, rsi
    rcx = v4608;

    // 0x140115675: mov r8, rsi
    r8 = v4608;

    // 0x140115698: mov rdx, r8
    rdx = v4668;

    // 0x1401156a6: sub rdx, rbx
    rdx = v4688;

    // 0x1401156b3: mov rdi, r15
    rdi = v4472;

    // 0x1401156b6: xor rdi, rsi
    rdi = t47;

    // 0x1401156b9: imul rdi, rsi
    rdi = t48;

    // 0x1401156bd: mov rcx, rdi
    rcx = v4737;

    // 0x1401156c0: shr rcx, 0x3c
    rcx = t49;

    // 0x1401156c4: mov rax, rdi
    rax = v4737;

    // 0x1401156c7: shr rax, 0x20
    rax = t50;

    // 0x1401156cb: shr rax, cl
    rax = t51;

    // 0x1401156db: xor rax, rdi
    rax = t52;

    // 0x1401156de: imul rax, rsi
    rax = t53;

    // 0x1401156ec: mov rsi, r15
    rsi = v4472;

    // 0x1401156ef: xor rsi, rdx
    rsi = t54;

    // 0x1401156f2: imul rsi, rdx
    rsi = t55;

    // 0x1401156f6: mov rcx, rsi
    rcx = v4798;

    // 0x1401156f9: shr rcx, 0x3c
    rcx = t56;

    // 0x1401156fd: mov r8, rsi
    r8 = v4798;

    // 0x140115700: shr r8, 0x20
    r8 = t57;

    // 0x140115704: shr r8, cl
    r8 = t58;

    // 0x140115707: xor r8, rsi
    r8 = t59;

    // 0x14011570a: imul r8, rdx
    r8 = t60;

    // 0x14011570e: xor rax, r8
    rax = t61;

    // 0x14011571b: mov rsi, r15
    rsi = v4472;

    // 0x14011571e: xor rsi, rdx
    rsi = t62;

    // 0x140115721: imul rsi, rdx
    rsi = t63;

    // 0x140115725: mov rcx, rsi
    rcx = v4856;

    // 0x140115728: shr rcx, 0x3c
    rcx = t64;

    // 0x14011572c: mov rdi, rsi
    rdi = v4856;

    // 0x14011572f: shr rdi, 0x20
    rdi = t65;

    // 0x140115733: shr rdi, cl
    rdi = t66;

    // 0x140115740: xor rcx, rax
    rcx = t67;

    // 0x140115743: xor rdi, rsi
    rdi = t68;

    // 0x140115746: imul rdi, rdx
    rdi = t69;

    // 0x14011574a: xor rdi, r8
    rdi = t70;

    // 0x140115757: xor rax, rdi
    rax = t71;

    // 0x14011575a: or rax, rcx
    rax = t72;

    // 0x140115767: mov rsi, r15
    rsi = v4472;

    // 0x14011576a: xor rsi, rdx
    rsi = t73;

    // 0x14011576d: imul rsi, rdx
    rsi = t74;

    // 0x140115771: mov rcx, rsi
    rcx = v4939;

    // 0x140115774: shr rcx, 0x3c
    rcx = t75;

    // 0x140115778: mov rdi, rsi
    rdi = v4939;

    // 0x14011577b: shr rdi, 0x20
    rdi = t76;

    // 0x14011577f: shr rdi, cl
    rdi = t77;

    // 0x140115782: xor rdi, rsi
    rdi = t78;

    // 0x140115785: imul rdi, rdx
    rdi = t79;

    // 0x140115789: xor rdi, r8
    rdi = t80;

    // 0x140115796: xor rcx, rdi
    rcx = t81;

    // 0x14011579d: mov r12, r13
    r12 = v2820;

    // 0x1401157aa: add rbx, r10
    rbx = v4995;

    // 0x1401157ad: add rbx, r14
    rbx = v4370;

    // 0x1401157cb: or rcx, rax
    rcx = t82;

    // 0x1401157d8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3552;

    // 0x1401157e4: sete r13b
    r13 = t83;

    // 0x1401157fc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3648;

    // 0x140115800: add rdx, qword ptr [rax + rcx]
    rdx = v5099;

    // 0x140115812: imul rsi, r15
    rsi = t84;

    // 0x140115820: mov r14, r15
    r14 = v4472;

    // 0x140115823: xor r14, r11
    r14 = t85;

    // 0x140115826: imul r14, r11
    r14 = t86;

    // 0x14011582a: mov rcx, r14
    rcx = v5139;

    // 0x14011582d: shr rcx, 0x3c
    rcx = t87;

    // 0x140115831: mov rax, r14
    rax = v5139;

    // 0x140115834: shr rax, 0x20
    rax = t88;

    // 0x140115838: shr rax, cl
    rax = t89;

    // 0x140115845: imul rdx, r15
    rdx = t90;

    // 0x140115863: add rsi, rcx
    rsi = t91;

    // 0x140115866: add rdx, rcx
    rdx = t92;

    // 0x140115869: add rcx, r15
    rcx = t93;

    // 0x140115870: xor rax, r14
    rax = t94;

    // 0x140115873: imul rax, r11
    rax = t95;

    // 0x140115877: xor rax, r8
    rax = t96;

    // 0x14011587a: sub rax, qword ptr [rbp - 0x68]
    rax = t97;

    // 0x14011587e: sub rax, qword ptr [rbp - 0x70]
    rax = v5242;

    // 0x140115882: sub rax, r10
    rax = v5250;

    // 0x140115885: sub rax, r9
    rax = v5258;

    // 0x140115892: add r10, rax
    r10 = t98;

    // 0x140115899: add rbx, r9
    rbx = v5284;

    // 0x1401158b5: add rbx, r10
    rbx = v5316;

    // 0x1401158b8: or r13, qword ptr [rbp - 0x78]
    r13 = v5047;

    // 0x1401158bc: mov r9, qword ptr [rbp - 0x50]
    r9 = v4083;

    // 0x1401158c0: mov r12, r9
    r12 = v5339;

    // 0x1401158c3: mov rax, qword ptr [rbp - 0x20]
    rax = v3903;

    // 0x1401158c7: or r12, rax
    r12 = v5343;

    // 0x1401158ca: mov r15, qword ptr [rbp - 0x58]
    r15 = v3134;

    // 0x1401158ce: or r12, r15
    r12 = v5352;

    // 0x1401158d1: imul rsi, r12
    rsi = v5193;

    // 0x1401158d5: sub rdx, rsi
    rdx = t99;

    // 0x1401158d8: sub rcx, rsi
    rcx = t100;

    // 0x1401158db: add rsi, rdi
    rsi = t101;

    // 0x1401158de: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4639;

    // 0x1401158e2: mov r10, rdi
    r10 = v5389;

    // 0x1401158e5: mov r8, qword ptr [rbp - 0x88]
    r8 = v4380;

    // 0x1401158ec: or r10, r8
    r10 = v5393;

    // 0x1401158f7: sub rcx, rdx
    rcx = v5373;

    // 0x1401158fa: add rsi, rdx
    rsi = v5381;

    // 0x140115907: add r10, rsi
    r10 = t102;

    // 0x14011590e: add r10, rcx
    r10 = v5435;

    // 0x14011591b: mov r14, qword ptr [rbp - 0x60]
    r14 = v2820;

    // 0x140115922: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4474;

    // 0x140115926: sub rsi, rcx
    rsi = t103;

    // 0x140115933: add rdx, rsi
    rdx = t104;

    // 0x140115936: mov rsi, r8
    rsi = v5393;

    // 0x140115939: or rsi, rax
    rsi = v5343;

    // 0x14011593c: or rsi, r13
    rsi = v5332;

    // 0x14011593f: mov rax, rdi
    rax = v5389;

    // 0x140115942: or rax, r9
    rax = v5339;

    // 0x140115945: or rax, rsi
    rax = v5495;

    // 0x140115948: or rax, r15
    rax = v5352;

    // 0x140115958: imul rdx, rax
    rdx = v5478;

    // 0x14011595c: add rsi, rdx
    rsi = t105;

    // 0x14011595f: mov r9, qword ptr [rbp - 0x90]
    r9 = v4513;

    // 0x140115966: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4487;

    // 0x14011596d: sub r9, rdx
    r9 = t106;

    // 0x140115974: add r9, rdx
    r9 = v5549;

    // 0x14011597c: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3753;

    // 0x140115983: mov r8, qword ptr [rbp - 0x38]
    r8 = v5082;

    // 0x140115987: sub r15, r8
    r15 = v5575;

    // 0x140115991: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4575;

    // 0x14011599f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x1401159b5: mov r10, rdx
    r10 = v5605;

    // 0x1401159c3: or rcx, r13
    rcx = v5669;

    // 0x1401159c6: imul rcx, r15
    rcx = v5579;

    // 0x1401159ca: add rcx, r8
    rcx = v5678;

    // 0x1401159e1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4500;

    // 0x1401159e8: sub rsi, rcx
    rsi = t107;

    // 0x1401159f5: add rdx, rsi
    rdx = t108;

    // 0x1401159f8: imul rdx, rax
    rdx = v5722;

    // 0x140115a09: add rax, rdx
    rax = t109;

    // 0x140115a13: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5103;

    // 0x140115a17: mov r8, qword ptr [rbp - 0x28]
    r8 = v5395;

    // 0x140115a29: add rax, rcx
    rax = v5771;

    // 0x140115a3d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3720;

    // 0x140115a4c: add rax, rcx
    rax = v5794;

    // 0x140115a4f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4112;

    // 0x140115a56: sub rdx, rax
    rdx = t110;

    // 0x140115a63: add rcx, rdx
    rcx = t111;

    // 0x140115a7b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4459;

    // 0x140115a7f: sub rdx, rcx
    rdx = v5849;

    // 0x140115a95: add rax, rcx
    rax = v5885;

    // 0x140115aa9: add rcx, rsi
    rcx = v5903;

    // 0x140115ac6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3428;

    // 0x140115add: add rcx, rax
    rcx = v5960;

    // 0x140115af9: imul r11, r12
    r11 = v5304;

    // 0x140115afd: imul rcx, r12
    rcx = v5991;

    // 0x140115b12: sub rcx, rax
    rcx = v6003;

    // 0x140115b15: mov rsi, rcx
    rsi = v6021;

    // 0x140115b2c: add r11, rax
    r11 = v6045;

    // 0x140115b2f: add r11, rcx
    r11 = v6053;

    // 0x140115b42: mov r12, r10
    r12 = v5651;

    // 0x140115b4c: pop rbp
    rbp = v2057;

    // 0x14011505d: mov rbp, rsp
    rbp = v6102;

    // 0x140115067: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14011506f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14011507b: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v5915;

    // 0x1401150b5: mov rbx, r9
    rbx = v6170;

    // 0x1401150b8: xor rbx, rdi
    rbx = v6172;

    // 0x1401150bf: mov rcx, rbx
    rcx = v6183;

    // 0x1401150c6: mov rdx, rbx
    rdx = v6183;

    // 0x1401150e4: mov r14, r9
    r14 = v6170;

    // 0x1401150e7: xor r14, rbx
    r14 = v6231;

    // 0x1401150ee: mov rcx, r14
    rcx = v6242;

    // 0x1401150f5: mov rdi, r14
    rdi = v6242;

    // 0x140115120: mov r14, r9
    r14 = v6170;

    // 0x140115123: xor r14, rdx
    r14 = v6298;

    // 0x14011512a: mov rcx, r14
    rcx = v6309;

    // 0x140115131: mov r15, r14
    r15 = v6309;

    // 0x140115154: or rcx, rbx
    rcx = v6291;

    // 0x140115164: mov r14, r9
    r14 = v6170;

    // 0x140115167: xor r14, rbx
    r14 = v6381;

    // 0x14011516e: mov rcx, r14
    rcx = v6392;

    // 0x140115175: mov r15, r14
    r15 = v6392;

    // 0x1401151a4: imul r10, rcx
    r10 = v6212;

    // 0x1401151d0: mov rbx, rcx
    rbx = v6518;

    // 0x1401151d9: mov r14, rbx
    r14 = v6538;

    // 0x1401151dc: imul r14, rax
    r14 = v6546;

    // 0x14011522b: imul r15, r11
    r15 = v6625;

    // 0x14011525b: add rsi, rbx
    rsi = v6696;

    // 0x140115278: mov r12, qword ptr [rbp - 0x48]
    r12 = v6087;

    // 0x14011527c: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1401152ab: imul r14, r11
    r14 = v6778;

    // 0x1401152c3: mov r10, rcx
    r10 = v6518;

    // 0x1401152e0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6124;

    // 0x1401152e7: add r15, r14
    r15 = v6863;

    // 0x14011531c: xor r9, r8
    r9 = v6929;

    // 0x140115323: mov rcx, r9
    rcx = v6938;

    // 0x14011532a: mov rdx, r9
    rdx = v6938;

    // 0x140115334: add rax, r14
    rax = v6921;

    // 0x140115342: mov rax, qword ptr [r12 + 0x158]
    rax = v5682;

    // 0x140115354: mov r10, rax
    r10 = v6997;

    // 0x140115357: xor r10, r9
    r10 = t112;

    // 0x14011535a: imul r10, r9
    r10 = t113;

    // 0x14011535e: mov rcx, r10
    rcx = v7010;

    // 0x140115361: shr rcx, 0x3c
    rcx = t114;

    // 0x140115365: mov r8, r10
    r8 = v7010;

    // 0x140115368: shr r8, 0x20
    r8 = t115;

    // 0x14011536c: shr r8, cl
    r8 = t116;

    // 0x140115379: xor r8, r10
    r8 = t117;

    // 0x14011537c: imul r8, r9
    r8 = t118;

    // 0x14011538a: mov r9, rax
    r9 = v6997;

    // 0x14011538d: mov r15, rax
    r15 = v6997;

    // 0x140115390: xor r9, rdi
    r9 = t119;

    // 0x140115393: imul r9, rdi
    r9 = t120;

    // 0x140115397: mov rcx, r9
    rcx = v7081;

    // 0x14011539a: shr rcx, 0x3c
    rcx = t121;

    // 0x14011539e: mov r14, r9
    r14 = v7081;

    // 0x1401153a1: shr r14, 0x20
    r14 = t122;

    // 0x1401153a5: shr r14, cl
    r14 = t123;

    // 0x1401153a8: xor r14, r9
    r14 = t124;

    // 0x1401153ab: imul r14, rdi
    r14 = t125;

    // 0x1401153af: xor r14, r8
    r14 = t126;

    // 0x1401153bc: xor r10, r14
    r10 = t127;

    // 0x1401153c9: mov r9, rax
    r9 = v6997;

    // 0x1401153cc: xor r9, rdi
    r9 = t128;

    // 0x1401153cf: imul r9, rdi
    r9 = t129;

    // 0x1401153d3: mov rcx, r9
    rcx = v7148;

    // 0x1401153d6: shr rcx, 0x3c
    rcx = t130;

    // 0x1401153da: mov r14, r9
    r14 = v7148;

    // 0x1401153dd: shr r14, 0x20
    r14 = t131;

    // 0x1401153e1: shr r14, cl
    r14 = t132;

    // 0x1401153e4: xor r14, r9
    r14 = t133;

    // 0x1401153e7: imul r14, rdi
    r14 = t134;

    // 0x1401153eb: xor r14, r8
    r14 = t135;

    // 0x1401153f8: xor rcx, r14
    rcx = t136;

    // 0x140115408: imul r9, qword ptr [rbp - 0x58]
    r9 = v7206;

    // 0x140115410: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6492;

    // 0x14011542b: or rcx, r10
    rcx = t137;

    // 0x14011542e: sete r10b
    r10 = t138;

    // 0x14011543c: mov rax, r15
    rax = v7072;

    // 0x140115446: xor r15, r14
    r15 = t139;

    // 0x140115449: imul r15, r14
    r15 = t140;

    // 0x14011544d: mov rcx, r15
    rcx = v7285;

    // 0x140115450: shr rcx, 0x3c
    rcx = t141;

    // 0x140115454: mov r12, r15
    r12 = v7285;

    // 0x140115457: shr r12, 0x20
    r12 = t142;

    // 0x14011545b: shr r12, cl
    r12 = t143;

    // 0x14011545e: xor r12, r15
    r12 = t144;

    // 0x140115461: imul r12, r14
    r12 = t145;

    // 0x140115465: and dl, r10b
    rdx = t146;

    // 0x140115468: mov rbx, rdx
    rbx = v7325;

    // 0x14011546b: xor r12, r8
    r12 = t147;

    // 0x14011547d: sete dl
    rdx = t148;

    // 0x14011548a: mov r14, rax
    r14 = v7265;

    // 0x14011548d: xor r14, r10
    r14 = t149;

    // 0x140115490: imul r14, r10
    r14 = t150;

    // 0x140115494: mov rcx, r14
    rcx = v7371;

    // 0x140115497: shr rcx, 0x3c
    rcx = t151;

    // 0x14011549b: mov rax, r14
    rax = v7371;

    // 0x14011549e: shr rax, 0x20
    rax = t152;

    // 0x1401154a2: shr rax, cl
    rax = t153;

    // 0x1401154a5: movzx ecx, bl
    rcx = t154;

    // 0x1401154a8: and edx, ecx
    rdx = t155;

    // 0x1401154ae: xor rax, r14
    rax = t156;

    // 0x1401154b1: imul rax, r10
    rax = t157;

    // 0x1401154b5: xor rax, r8
    rax = t158;

    // 0x1401154bf: add rdi, r9
    rdi = v7214;

    // 0x1401154c2: mov rcx, rax
    rcx = v7434;

    // 0x1401154c5: sub rcx, rdi
    rcx = t159;

    // 0x1401154d2: add rax, rcx
    rax = t160;

    // 0x1401154d5: imul rax, rdx
    rax = t161;

    // 0x1401154d9: add rax, rdi
    rax = t162;

    // 0x1401154dc: mov r15, rax
    r15 = v7484;

    // 0x1401154e9: mov r12, qword ptr [rbp - 0x10]
    r12 = v6126;

    // 0x1401154ed: mov r9, r12
    r9 = v7496;

    // 0x1401154f0: xor r9, r8
    r9 = v7494;

    // 0x1401154f7: mov rcx, r9
    rcx = v7507;

    // 0x1401154fe: mov rdi, r9
    rdi = v7507;

    // 0x140115512: mov r14, r12
    r14 = v7496;

    // 0x140115515: xor r14, r10
    r14 = v7536;

    // 0x14011551c: mov rcx, r14
    rcx = v7547;

    // 0x140115523: mov rdx, r14
    rdx = v7547;

    // 0x140115555: mov r9, r12
    r9 = v7496;

    // 0x140115558: xor r9, rdi
    r9 = v7614;

    // 0x14011555f: mov rcx, r9
    rcx = v7625;

    // 0x140115566: mov r10, r9
    r10 = v7625;

    // 0x140115597: mov r14, r15
    r14 = v7492;

    // 0x14011559a: sub rbx, r15
    rbx = t163;

    // 0x1401155a7: imul rbx, rcx
    rbx = v7694;

    // 0x1401155c3: mov r9, r12
    r9 = v7496;

    // 0x1401155c6: xor r9, r8
    r9 = v7739;

    // 0x1401155cd: mov rcx, r9
    rcx = v7750;

    // 0x1401155d4: mov r10, r9
    r10 = v7750;

    // 0x1401155de: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6087;

    // 0x1401155e2: mov rax, qword ptr [rcx]
    rax = v5324;

    // 0x1401155e9: mov r15, qword ptr [rcx + 8]
    r15 = v5447;

    // 0x1401155ed: mov rax, qword ptr [rcx + 0x30]
    rax = v5539;

    // 0x1401155f5: mov rax, qword ptr [rcx + 0x88]
    rax = v5563;

    // 0x140115603: mov rax, qword ptr [rcx + 0x170]
    rax = v5744;

    // 0x140115611: mov rax, qword ptr [rcx + 0x198]
    rax = v5773;

    // 0x140115629: mov rax, qword ptr [rbp - 0x30]
    rax = v6800;

    // 0x140115657: mov r9, rax
    r9 = v7915;

    // 0x140115664: mov rsi, r12
    rsi = v7496;

    // 0x140115667: xor rsi, rax
    rsi = v7919;

    // 0x14011566e: mov rcx, rsi
    rcx = v7930;

    // 0x140115675: mov r8, rsi
    r8 = v7930;

    // 0x140115698: mov rdx, r8
    rdx = v7990;

    // 0x14011569b: sub rdx, r14
    rdx = t164;

    // 0x1401156a6: sub rdx, rbx
    rdx = t165;

    // 0x1401156b3: mov rdi, r15
    rdi = v7794;

    // 0x1401156b6: xor rdi, rsi
    rdi = t166;

    // 0x1401156b9: imul rdi, rsi
    rdi = t167;

    // 0x1401156bd: mov rcx, rdi
    rcx = v8059;

    // 0x1401156c0: shr rcx, 0x3c
    rcx = t168;

    // 0x1401156c4: mov rax, rdi
    rax = v8059;

    // 0x1401156c7: shr rax, 0x20
    rax = t169;

    // 0x1401156cb: shr rax, cl
    rax = t170;

    // 0x1401156d8: add r10, rdx
    r10 = t171;

    // 0x1401156db: xor rax, rdi
    rax = t172;

    // 0x1401156de: imul rax, rsi
    rax = t173;

    // 0x1401156ec: mov rsi, r15
    rsi = v7794;

    // 0x1401156ef: xor rsi, rdx
    rsi = t174;

    // 0x1401156f2: imul rsi, rdx
    rsi = t175;

    // 0x1401156f6: mov rcx, rsi
    rcx = v8120;

    // 0x1401156f9: shr rcx, 0x3c
    rcx = t176;

    // 0x1401156fd: mov r8, rsi
    r8 = v8120;

    // 0x140115700: shr r8, 0x20
    r8 = t177;

    // 0x140115704: shr r8, cl
    r8 = t178;

    // 0x140115707: xor r8, rsi
    r8 = t179;

    // 0x14011570a: imul r8, rdx
    r8 = t180;

    // 0x14011570e: xor rax, r8
    rax = t181;

    // 0x14011571b: mov rsi, r15
    rsi = v7794;

    // 0x14011571e: xor rsi, rdx
    rsi = t182;

    // 0x140115721: imul rsi, rdx
    rsi = t183;

    // 0x140115725: mov rcx, rsi
    rcx = v8178;

    // 0x140115728: shr rcx, 0x3c
    rcx = t184;

    // 0x14011572c: mov rdi, rsi
    rdi = v8178;

    // 0x14011572f: shr rdi, 0x20
    rdi = t185;

    // 0x140115733: shr rdi, cl
    rdi = t186;

    // 0x140115740: xor rcx, rax
    rcx = t187;

    // 0x140115743: xor rdi, rsi
    rdi = t188;

    // 0x140115746: imul rdi, rdx
    rdi = t189;

    // 0x14011574a: xor rdi, r8
    rdi = t190;

    // 0x140115757: xor rax, rdi
    rax = t191;

    // 0x14011575a: or rax, rcx
    rax = t192;

    // 0x140115767: mov rsi, r15
    rsi = v7794;

    // 0x14011576a: xor rsi, rdx
    rsi = t193;

    // 0x14011576d: imul rsi, rdx
    rsi = t194;

    // 0x140115771: mov rcx, rsi
    rcx = v8261;

    // 0x140115774: shr rcx, 0x3c
    rcx = t195;

    // 0x140115778: mov rdi, rsi
    rdi = v8261;

    // 0x14011577b: shr rdi, 0x20
    rdi = t196;

    // 0x14011577f: shr rdi, cl
    rdi = t197;

    // 0x140115782: xor rdi, rsi
    rdi = t198;

    // 0x140115785: imul rdi, rdx
    rdi = t199;

    // 0x140115789: xor rdi, r8
    rdi = t200;

    // 0x140115796: xor rcx, rdi
    rcx = t201;

    // 0x14011579d: mov r12, r13
    r12 = v6139;

    // 0x1401157aa: add rbx, r10
    rbx = v7715;

    // 0x1401157ad: add rbx, r14
    rbx = t202;

    // 0x1401157ba: sub r9, rbx
    r9 = t203;

    // 0x1401157cb: or rcx, rax
    rcx = t204;

    // 0x1401157d8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6871;

    // 0x1401157e4: sete r13b
    r13 = t205;

    // 0x1401157fc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6967;

    // 0x140115800: add rdx, qword ptr [rax + rcx]
    rdx = v8421;

    // 0x140115812: imul rsi, r15
    rsi = t206;

    // 0x140115820: mov r14, r15
    r14 = v7794;

    // 0x140115823: xor r14, r11
    r14 = t207;

    // 0x140115826: imul r14, r11
    r14 = t208;

    // 0x14011582a: mov rcx, r14
    rcx = v8461;

    // 0x14011582d: shr rcx, 0x3c
    rcx = t209;

    // 0x140115831: mov rax, r14
    rax = v8461;

    // 0x140115834: shr rax, 0x20
    rax = t210;

    // 0x140115838: shr rax, cl
    rax = t211;

    // 0x140115845: imul rdx, r15
    rdx = t212;

    // 0x140115863: add rsi, rcx
    rsi = t213;

    // 0x140115866: add rdx, rcx
    rdx = t214;

    // 0x140115869: add rcx, r15
    rcx = t215;

    // 0x140115870: xor rax, r14
    rax = t216;

    // 0x140115873: imul rax, r11
    rax = t217;

    // 0x140115877: xor rax, r8
    rax = t218;

    // 0x14011587a: sub rax, qword ptr [rbp - 0x68]
    rax = t219;

    // 0x14011587e: sub rax, qword ptr [rbp - 0x70]
    rax = t220;

    // 0x140115882: sub rax, r10
    rax = v8572;

    // 0x140115885: sub rax, r9
    rax = v8580;

    // 0x140115892: add r10, rax
    r10 = t221;

    // 0x140115895: add rbx, qword ptr [rbp - 0x18]
    rbx = t222;

    // 0x140115899: add rbx, r9
    rbx = v8606;

    // 0x1401158aa: add rbx, r11
    rbx = t223;

    // 0x1401158b2: add rbx, rax
    rbx = t224;

    // 0x1401158b5: add rbx, r10
    rbx = v8638;

    // 0x1401158b8: or r13, qword ptr [rbp - 0x78]
    r13 = v8369;

    // 0x1401158bc: mov r9, qword ptr [rbp - 0x50]
    r9 = v7405;

    // 0x1401158c0: mov r12, r9
    r12 = v8661;

    // 0x1401158c3: mov rax, qword ptr [rbp - 0x20]
    rax = v7222;

    // 0x1401158c7: or r12, rax
    r12 = t225;

    // 0x1401158ca: mov r15, qword ptr [rbp - 0x58]
    r15 = v6453;

    // 0x1401158ce: or r12, r15
    r12 = t226;

    // 0x1401158d1: imul rsi, r12
    rsi = t227;

    // 0x1401158d5: sub rdx, rsi
    rdx = t228;

    // 0x1401158d8: sub rcx, rsi
    rcx = t229;

    // 0x1401158db: add rsi, rdi
    rsi = t230;

    // 0x1401158de: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7961;

    // 0x1401158e2: mov r10, rdi
    r10 = v8711;

    // 0x1401158e5: mov r8, qword ptr [rbp - 0x88]
    r8 = v7702;

    // 0x1401158ec: or r10, r8
    r10 = v8715;

    // 0x1401158f3: imul rdx, r10
    rdx = v8687;

    // 0x1401158f7: sub rcx, rdx
    rcx = t231;

    // 0x1401158fa: add rsi, rdx
    rsi = t232;

    // 0x140115907: add r10, rsi
    r10 = t233;

    // 0x14011590e: add r10, rcx
    r10 = v8757;

    // 0x14011591b: mov r14, qword ptr [rbp - 0x60]
    r14 = v6139;

    // 0x140115922: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7796;

    // 0x140115926: sub rsi, rcx
    rsi = t234;

    // 0x140115933: add rdx, rsi
    rdx = t235;

    // 0x140115936: mov rsi, r8
    rsi = v8715;

    // 0x14011593c: or rsi, r13
    rsi = v8810;

    // 0x14011593f: mov rax, rdi
    rax = v8711;

    // 0x140115942: or rax, r9
    rax = v8661;

    // 0x140115945: or rax, rsi
    rax = t236;

    // 0x140115948: or rax, r15
    rax = t237;

    // 0x140115958: imul rdx, rax
    rdx = t238;

    // 0x14011595c: add rsi, rdx
    rsi = t239;

    // 0x14011595f: mov r9, qword ptr [rbp - 0x90]
    r9 = v7835;

    // 0x140115966: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7809;

    // 0x14011596d: sub r9, rdx
    r9 = t240;

    // 0x140115974: add r9, rdx
    r9 = v8871;

    // 0x14011597c: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7072;

    // 0x140115983: mov r8, qword ptr [rbp - 0x38]
    r8 = v8404;

    // 0x140115987: sub r15, r8
    r15 = v8897;

    // 0x140115991: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7897;

    // 0x14011599f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6087;

    // 0x1401159b5: mov r10, rdx
    r10 = v8927;

    // 0x1401159c3: or rcx, r13
    rcx = v8654;

    // 0x1401159ca: add rcx, r8
    rcx = v8899;

    // 0x1401159e1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7822;

    // 0x1401159e8: sub rsi, rcx
    rsi = t241;

    // 0x1401159f5: add rdx, rsi
    rdx = t242;

    // 0x1401159f8: imul rdx, rax
    rdx = t243;

    // 0x140115a09: add rax, rdx
    rax = t244;

    // 0x140115a13: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8425;

    // 0x140115a17: mov r8, qword ptr [rbp - 0x28]
    r8 = v8717;

    // 0x140115a1b: imul rcx, r8
    rcx = v9085;

    // 0x140115a3d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7039;

    // 0x140115a4c: add rax, rcx
    rax = v9116;

    // 0x140115a4f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7434;

    // 0x140115a56: sub rdx, rax
    rdx = t245;

    // 0x140115a63: add rcx, rdx
    rcx = t246;

    // 0x140115a66: imul rcx, qword ptr [rbp - 0x50]
    rcx = t247;

    // 0x140115a7b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7781;

    // 0x140115a7f: sub rdx, rcx
    rdx = t248;

    // 0x140115a82: sub rdx, rdi
    rdx = t249;

    // 0x140115a8f: add rsi, rdx
    rsi = t250;

    // 0x140115a95: add rax, rcx
    rax = t251;

    // 0x140115aa2: add rcx, rax
    rcx = t252;

    // 0x140115aa5: imul rsi, r8
    rsi = v9199;

    // 0x140115aa9: add rcx, rsi
    rcx = t253;

    // 0x140115ac6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6747;

    // 0x140115add: add rcx, rax
    rcx = v9282;

    // 0x140115af9: imul r11, r12
    r11 = t254;

    // 0x140115afd: imul rcx, r12
    rcx = t255;

    // 0x140115b0b: add rax, rcx
    rax = t256;

    // 0x140115b0e: imul rax, r8
    rax = v9331;

    // 0x140115b12: sub rcx, rax
    rcx = t257;

    // 0x140115b15: mov rsi, rcx
    rsi = v9343;

    // 0x140115b22: add rcx, rsi
    rcx = t258;

    // 0x140115b29: add r11, rdx
    r11 = t259;

    // 0x140115b2c: add r11, rax
    r11 = t260;

    // 0x140115b2f: add r11, rcx
    r11 = v9375;

    // 0x140115b3c: add rax, r11
    rax = t261;

    // 0x140115b3f: add rax, rbx
    rax = t262;

    // 0x140115b42: mov r12, r10
    r12 = v8973;

    // 0x140115b4c: pop rbp
    rbp = v6097;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9237;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9290;

    // 0x14038d65a: mov rsp, r12
    rsp = v9409;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t263;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t264;
    zmm0 = t265;
    zmm0 = t266;
    zmm0 = t267;
    zmm0 = t268;
    zmm0 = t269;
    zmm0 = t270;
    zmm0 = t271;
    zmm0 = t272;
    zmm0 = t273;

    // 0x14038d675: add rsp, rax
    rsp = t274;

    // 0x14038d691: mov r12, rsp
    r12 = v10231;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t275;

    // 0x14038d698: sub rsp, 8
    rsp = t276;

    // 0x14170ee06: mov rax, qword ptr [r12]
    rax = v8646;

    // 0x14170ee14: add rcx, rax
    rcx = t277;

    // 0x14170ee25: add rdx, rax
    rdx = t278;

    // 0x14170ee30: add rcx, qword ptr [r12 + 0xc0]
    rcx = t279;

    // 0x14170ee42: add rax, rcx
    rax = t280;

    // 0x14011505c: push rbp
    rsp = t281;

    // 0x14011505d: mov rbp, rsp
    rbp = v10323;

    // 0x140115060: sub rsp, 0xe0
    rsp = t282;

    // 0x14011507b: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v10284;

    // 0x14011508d: xor rsi, r13
    rsi = t283;

    // 0x140115090: lea r10, [rbp - 0xd8]
    r10 = t284;

    // 0x140115097: sub r10, r8
    r10 = t285;

    // 0x14011509a: sub r10, rsi
    r10 = t286;

    // 0x1401150b5: mov rbx, r9
    rbx = v10391;

    // 0x1401150b8: xor rbx, rdi
    rbx = v10393;

    // 0x1401150bf: mov rcx, rbx
    rcx = v10404;

    // 0x1401150c6: mov rdx, rbx
    rdx = v10404;

    // 0x1401150d0: add r10, r11
    r10 = t287;

    // 0x1401150e4: mov r14, r9
    r14 = v10391;

    // 0x1401150e7: xor r14, rbx
    r14 = v10452;

    // 0x1401150ee: mov rcx, r14
    rcx = v10463;

    // 0x1401150f5: mov rdi, r14
    rdi = v10463;

    // 0x140115120: mov r14, r9
    r14 = v10391;

    // 0x140115123: xor r14, rdx
    r14 = v10519;

    // 0x14011512a: mov rcx, r14
    rcx = v10530;

    // 0x140115131: mov r15, r14
    r15 = v10530;

    // 0x140115154: or rcx, rbx
    rcx = v10512;

    // 0x140115164: mov r14, r9
    r14 = v10391;

    // 0x140115167: xor r14, rbx
    r14 = v10602;

    // 0x14011516e: mov rcx, r14
    rcx = v10613;

    // 0x140115175: mov r15, r14
    r15 = v10613;

    // 0x1401151a4: imul r10, rcx
    r10 = v10433;

    // 0x1401151b7: seta al
    rax = t288;

    // 0x1401151be: lea rcx, [rbp - 0xe0]
    rcx = t289;

    // 0x1401151c9: sub rcx, r8
    rcx = t290;

    // 0x1401151cc: lea r15, [rsi + r10]
    r15 = t291;

    // 0x1401151d0: mov rbx, rcx
    rbx = v10739;

    // 0x1401151d3: sub rbx, r15
    rbx = t292;

    // 0x1401151d6: add rbx, r11
    rbx = t293;

    // 0x1401151d9: mov r14, rbx
    r14 = v10759;

    // 0x1401151dc: imul r14, rax
    r14 = t294;

    // 0x1401151ed: setb dl
    rdx = t295;

    // 0x140115207: seta r11b
    r11 = t296;

    // 0x140115215: xor r12, r13
    r12 = t297;

    // 0x140115218: sub r12, r15
    r12 = t298;

    // 0x14011521b: sub r12, r14
    r12 = t299;

    // 0x140115228: add r15, r12
    r15 = t300;

    // 0x14011522b: imul r15, r11
    r15 = t301;

    // 0x14011523e: seta al
    rax = t302;

    // 0x140115241: add rsi, r8
    rsi = t303;

    // 0x140115244: add rsi, r10
    rsi = t304;

    // 0x140115247: sub rbx, r14
    rbx = t305;

    // 0x14011524a: add rsi, r14
    rsi = t306;

    // 0x14011524d: sub rbx, r15
    rbx = t307;

    // 0x140115250: add rsi, r15
    rsi = t308;

    // 0x140115253: imul rbx, rax
    rbx = t309;

    // 0x14011525b: add rsi, rbx
    rsi = t310;

    // 0x140115268: xor r10, r13
    r10 = t311;

    // 0x140115275: xor rbx, r13
    rbx = t312;

    // 0x140115278: mov r12, qword ptr [rbp - 0x48]
    r12 = v10240;

    // 0x14011528b: add r10, r14
    r10 = t313;

    // 0x14011528e: sub rbx, r10
    rbx = t314;

    // 0x14011529b: add r14, rbx
    r14 = t315;

    // 0x1401152a8: add r8, r10
    r8 = t316;

    // 0x1401152ab: imul r14, r11
    r14 = t317;

    // 0x1401152af: add r8, r14
    r8 = t318;

    // 0x1401152c0: xor r15, r13
    r15 = t319;

    // 0x1401152c3: mov r10, rcx
    r10 = v10739;

    // 0x1401152c6: sub r10, r15
    r10 = t320;

    // 0x1401152d3: add r14, r10
    r14 = t321;

    // 0x1401152d6: or dl, al
    rdx = t322;

    // 0x1401152d8: movzx r10d, dl
    r10 = t323;

    // 0x1401152dc: imul r14, r10
    r14 = t324;

    // 0x1401152e0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10345;

    // 0x1401152e4: add r15, rdx
    r15 = t325;

    // 0x1401152e7: add r15, r14
    r15 = t326;

    // 0x1401152f8: xor rax, r13
    rax = t327;

    // 0x1401152fb: sub rcx, rax
    rcx = t328;

    // 0x140115308: add r14, rcx
    r14 = t329;

    // 0x14011530b: imul r14, r10
    r14 = t330;

    // 0x14011530f: add rax, rdx
    rax = t331;

    // 0x14011531c: xor r9, r8
    r9 = v11152;

    // 0x140115323: mov rcx, r9
    rcx = v11161;

    // 0x14011532a: mov rdx, r9
    rdx = v11161;

    // 0x140115334: add rax, r14
    rax = t332;

    // 0x140115354: mov r10, rax
    r10 = v11220;

    // 0x140115357: xor r10, r9
    r10 = v11222;

    // 0x14011535e: mov rcx, r10
    rcx = v11233;

    // 0x140115365: mov r8, r10
    r8 = v11233;

    // 0x14011538a: mov r9, rax
    r9 = v11220;

    // 0x14011538d: mov r15, rax
    r15 = v11220;

    // 0x140115390: xor r9, rdi
    r9 = v11291;

    // 0x140115397: mov rcx, r9
    rcx = v11304;

    // 0x14011539e: mov r14, r9
    r14 = v11304;

    // 0x1401153c9: mov r9, rax
    r9 = v11220;

    // 0x1401153cc: xor r9, rdi
    r9 = v11360;

    // 0x1401153d3: mov rcx, r9
    rcx = v11371;

    // 0x1401153da: mov r14, r9
    r14 = v11371;

    // 0x140115408: imul r9, qword ptr [rbp - 0x58]
    r9 = v11429;

    // 0x14011540d: mov eax, r13d
    rax = t333;

    // 0x140115410: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10713;

    // 0x140115414: and eax, edx
    rax = t334;

    // 0x14011543c: mov rax, r15
    rax = v11295;

    // 0x140115446: xor r15, r14
    r15 = v11488;

    // 0x14011544d: mov rcx, r15
    rcx = v11510;

    // 0x140115454: mov r12, r15
    r12 = v11510;

    // 0x140115468: mov rbx, rdx
    rbx = v11550;

    // 0x14011548a: mov r14, rax
    r14 = v11490;

    // 0x14011548d: xor r14, r10
    r14 = v11585;

    // 0x140115494: mov rcx, r14
    rcx = v11596;

    // 0x14011549b: mov rax, r14
    rax = v11596;

    // 0x1401154bf: add rdi, r9
    rdi = v11437;

    // 0x1401154c2: mov rcx, rax
    rcx = v11656;

    // 0x1401154d9: add rax, rdi
    rax = v11674;

    // 0x1401154dc: mov r15, rax
    r15 = v11706;

    // 0x1401154e9: mov r12, qword ptr [rbp - 0x10]
    r12 = v10347;

    // 0x1401154ed: mov r9, r12
    r9 = v11718;

    // 0x1401154f0: xor r9, r8
    r9 = v11716;

    // 0x1401154f7: mov rcx, r9
    rcx = v11729;

    // 0x1401154fe: mov rdi, r9
    rdi = v11729;

    // 0x140115512: mov r14, r12
    r14 = v11718;

    // 0x140115515: xor r14, r10
    r14 = v11758;

    // 0x14011551c: mov rcx, r14
    rcx = v11769;

    // 0x140115523: mov rdx, r14
    rdx = v11769;

    // 0x140115555: mov r9, r12
    r9 = v11718;

    // 0x140115558: xor r9, rdi
    r9 = v11836;

    // 0x14011555f: mov rcx, r9
    rcx = v11847;

    // 0x140115566: mov r10, r9
    r10 = v11847;

    // 0x140115587: mov ecx, r13d
    rcx = t335;

    // 0x14011558a: and cl, r11b
    rcx = t336;

    // 0x140115597: mov r14, r15
    r14 = v11714;

    // 0x14011559d: movzx ecx, cl
    rcx = t337;

    // 0x1401155a7: imul rbx, rcx
    rbx = t338;

    // 0x1401155c3: mov r9, r12
    r9 = v11718;

    // 0x1401155c6: xor r9, r8
    r9 = v11964;

    // 0x1401155cd: mov rcx, r9
    rcx = v11975;

    // 0x1401155d4: mov r10, r9
    r10 = v11975;

    // 0x1401155de: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10240;

    // 0x1401155e2: mov rax, qword ptr [rcx]
    rax = v10263;

    // 0x1401155e9: mov r15, qword ptr [rcx + 8]
    r15 = v8769;

    // 0x1401155ed: mov rax, qword ptr [rcx + 0x30]
    rax = v8861;

    // 0x1401155f5: mov rax, qword ptr [rcx + 0x88]
    rax = v8885;

    // 0x140115603: mov rax, qword ptr [rcx + 0x170]
    rax = v9066;

    // 0x140115629: mov rax, qword ptr [rbp - 0x30]
    rax = v11021;

    // 0x140115657: mov r9, rax
    r9 = v12140;

    // 0x140115664: mov rsi, r12
    rsi = v11718;

    // 0x140115667: xor rsi, rax
    rsi = v12144;

    // 0x14011566e: mov rcx, rsi
    rcx = v12155;

    // 0x140115675: mov r8, rsi
    r8 = v12155;

    // 0x140115698: mov rdx, r8
    rdx = v12215;

    // 0x1401156a6: sub rdx, rbx
    rdx = t339;

    // 0x1401156b3: mov rdi, r15
    rdi = v12019;

    // 0x1401156b6: xor rdi, rsi
    rdi = t340;

    // 0x1401156b9: imul rdi, rsi
    rdi = t341;

    // 0x1401156bd: mov rcx, rdi
    rcx = v12284;

    // 0x1401156c0: shr rcx, 0x3c
    rcx = t342;

    // 0x1401156c4: mov rax, rdi
    rax = v12284;

    // 0x1401156c7: shr rax, 0x20
    rax = t343;

    // 0x1401156cb: shr rax, cl
    rax = t344;

    // 0x1401156d8: add r10, rdx
    r10 = t345;

    // 0x1401156db: xor rax, rdi
    rax = t346;

    // 0x1401156de: imul rax, rsi
    rax = t347;

    // 0x1401156ec: mov rsi, r15
    rsi = v12019;

    // 0x1401156ef: xor rsi, rdx
    rsi = t348;

    // 0x1401156f2: imul rsi, rdx
    rsi = t349;

    // 0x1401156f6: mov rcx, rsi
    rcx = v12345;

    // 0x1401156f9: shr rcx, 0x3c
    rcx = t350;

    // 0x1401156fd: mov r8, rsi
    r8 = v12345;

    // 0x140115700: shr r8, 0x20
    r8 = t351;

    // 0x140115704: shr r8, cl
    r8 = t352;

    // 0x140115707: xor r8, rsi
    r8 = t353;

    // 0x14011570a: imul r8, rdx
    r8 = t354;

    // 0x14011570e: xor rax, r8
    rax = t355;

    // 0x14011571b: mov rsi, r15
    rsi = v12019;

    // 0x14011571e: xor rsi, rdx
    rsi = t356;

    // 0x140115721: imul rsi, rdx
    rsi = t357;

    // 0x140115725: mov rcx, rsi
    rcx = v12403;

    // 0x140115728: shr rcx, 0x3c
    rcx = t358;

    // 0x14011572c: mov rdi, rsi
    rdi = v12403;

    // 0x14011572f: shr rdi, 0x20
    rdi = t359;

    // 0x140115733: shr rdi, cl
    rdi = t360;

    // 0x140115740: xor rcx, rax
    rcx = t361;

    // 0x140115743: xor rdi, rsi
    rdi = t362;

    // 0x140115746: imul rdi, rdx
    rdi = t363;

    // 0x14011574a: xor rdi, r8
    rdi = t364;

    // 0x140115757: xor rax, rdi
    rax = t365;

    // 0x14011575a: or rax, rcx
    rax = t366;

    // 0x140115767: mov rsi, r15
    rsi = v12019;

    // 0x14011576a: xor rsi, rdx
    rsi = t367;

    // 0x14011576d: imul rsi, rdx
    rsi = t368;

    // 0x140115771: mov rcx, rsi
    rcx = v12486;

    // 0x140115774: shr rcx, 0x3c
    rcx = t369;

    // 0x140115778: mov rdi, rsi
    rdi = v12486;

    // 0x14011577b: shr rdi, 0x20
    rdi = t370;

    // 0x14011577f: shr rdi, cl
    rdi = t371;

    // 0x140115782: xor rdi, rsi
    rdi = t372;

    // 0x140115785: imul rdi, rdx
    rdi = t373;

    // 0x140115789: xor rdi, r8
    rdi = t374;

    // 0x140115796: xor rcx, rdi
    rcx = t375;

    // 0x14011579d: mov r12, r13
    r12 = v10360;

    // 0x1401157a4: mov edx, r12d
    rdx = t376;

    // 0x1401157a7: and dl, byte ptr [rbp - 0x28]
    rdx = t377;

    // 0x1401157aa: add rbx, r10
    rbx = v11940;

    // 0x1401157ad: add rbx, r14
    rbx = t378;

    // 0x1401157ba: sub r9, rbx
    r9 = t379;

    // 0x1401157bd: movzx edx, dl
    rdx = t380;

    // 0x1401157c4: imul r9, rdx
    r9 = t381;

    // 0x1401157cb: or rcx, rax
    rcx = t382;

    // 0x1401157d8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11094;

    // 0x1401157dc: mov rax, qword ptr [rax + rcx]
    rax = v12075;

    // 0x1401157e4: sete r13b
    r13 = t383;

    // 0x1401157fc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11190;

    // 0x140115800: add rdx, qword ptr [rax + rcx]
    rdx = t384;

    // 0x140115812: imul rsi, r15
    rsi = t385;

    // 0x140115820: mov r14, r15
    r14 = v12019;

    // 0x140115823: xor r14, r11
    r14 = t386;

    // 0x140115826: imul r14, r11
    r14 = t387;

    // 0x14011582a: mov rcx, r14
    rcx = v12689;

    // 0x14011582d: shr rcx, 0x3c
    rcx = t388;

    // 0x140115831: mov rax, r14
    rax = v12689;

    // 0x140115834: shr rax, 0x20
    rax = t389;

    // 0x140115838: shr rax, cl
    rax = t390;

    // 0x140115845: imul rdx, r15
    rdx = t391;

    // 0x140115853: xor rdi, r12
    rdi = t392;

    // 0x140115860: sub rcx, rdi
    rcx = t393;

    // 0x140115863: add rsi, rcx
    rsi = t394;

    // 0x140115866: add rdx, rcx
    rdx = t395;

    // 0x140115869: add rcx, r15
    rcx = t396;

    // 0x14011586c: and r13d, dword ptr [rbp - 0x28]
    r13 = t397;

    // 0x140115870: xor rax, r14
    rax = t398;

    // 0x140115873: imul rax, r11
    rax = t399;

    // 0x140115877: xor rax, r8
    rax = t400;

    // 0x14011587a: sub rax, qword ptr [rbp - 0x68]
    rax = t401;

    // 0x14011587e: sub rax, qword ptr [rbp - 0x70]
    rax = t402;

    // 0x140115882: sub rax, r10
    rax = v12801;

    // 0x140115885: sub rax, r9
    rax = t403;

    // 0x140115892: add r10, rax
    r10 = t404;

    // 0x140115895: add rbx, qword ptr [rbp - 0x18]
    rbx = t405;

    // 0x140115899: add rbx, r9
    rbx = t406;

    // 0x14011589c: imul r10, r13
    r10 = t407;

    // 0x1401158aa: add rbx, r11
    rbx = t408;

    // 0x1401158b2: add rbx, rax
    rbx = t409;

    // 0x1401158b5: add rbx, r10
    rbx = t410;

    // 0x1401158b8: or r13, qword ptr [rbp - 0x78]
    r13 = t411;

    // 0x1401158bc: mov r9, qword ptr [rbp - 0x50]
    r9 = v11627;

    // 0x1401158c0: mov r12, r9
    r12 = v12890;

    // 0x1401158c3: mov rax, qword ptr [rbp - 0x20]
    rax = v11447;

    // 0x1401158c7: or r12, rax
    r12 = v12894;

    // 0x1401158ca: mov r15, qword ptr [rbp - 0x58]
    r15 = v10674;

    // 0x1401158ce: or r12, r15
    r12 = t412;

    // 0x1401158d1: imul rsi, r12
    rsi = t413;

    // 0x1401158d5: sub rdx, rsi
    rdx = t414;

    // 0x1401158d8: sub rcx, rsi
    rcx = t415;

    // 0x1401158db: add rsi, rdi
    rsi = t416;

    // 0x1401158de: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12186;

    // 0x1401158e2: mov r10, rdi
    r10 = v12940;

    // 0x1401158e5: mov r8, qword ptr [rbp - 0x88]
    r8 = v11927;

    // 0x1401158ec: or r10, r8
    r10 = v12944;

    // 0x1401158f3: imul rdx, r10
    rdx = t417;

    // 0x1401158f7: sub rcx, rdx
    rcx = t418;

    // 0x1401158fa: add rsi, rdx
    rsi = t419;

    // 0x140115907: add r10, rsi
    r10 = t420;

    // 0x14011590a: imul rcx, r13
    rcx = t421;

    // 0x14011590e: add r10, rcx
    r10 = t422;

    // 0x14011591b: mov r14, qword ptr [rbp - 0x60]
    r14 = v10360;

    // 0x14011591f: xor rcx, r14
    rcx = t423;

    // 0x140115922: mov rsi, qword ptr [rbp - 0x80]
    rsi = v12021;

    // 0x140115926: sub rsi, rcx
    rsi = t424;

    // 0x140115933: add rdx, rsi
    rdx = t425;

    // 0x140115936: mov rsi, r8
    rsi = v12944;

    // 0x140115939: or rsi, rax
    rsi = t426;

    // 0x14011593c: or rsi, r13
    rsi = t427;

    // 0x14011593f: mov rax, rdi
    rax = v12940;

    // 0x140115942: or rax, r9
    rax = v12890;

    // 0x140115945: or rax, rsi
    rax = v13046;

    // 0x140115948: or rax, r15
    rax = t428;

    // 0x140115955: add rsi, rcx
    rsi = t429;

    // 0x140115958: imul rdx, rax
    rdx = t430;

    // 0x14011595c: add rsi, rdx
    rsi = t431;

    // 0x14011595f: mov r9, qword ptr [rbp - 0x90]
    r9 = v12060;

    // 0x140115966: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12034;

    // 0x14011596d: sub r9, rdx
    r9 = t432;

    // 0x140115970: imul r9, r13
    r9 = t433;

    // 0x140115974: add r9, rdx
    r9 = t434;

    // 0x140115977: mov ecx, r14d
    rcx = t435;

    // 0x14011597a: not cl
    rcx = t436;

    // 0x14011597c: mov r15, qword ptr [rbp - 0xb8]
    r15 = v11295;

    // 0x140115983: mov r8, qword ptr [rbp - 0x38]
    r8 = v12632;

    // 0x140115987: sub r15, r8
    r15 = t437;

    // 0x14011598a: mov dil, byte ptr [rbp - 1]
    rdi = t295;

    // 0x14011598e: or cl, dil
    rcx = t438;

    // 0x140115991: mov rdx, qword ptr [rbp - 0x98]
    rdx = v12122;

    // 0x14011599f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10240;

    // 0x1401159b5: mov r10, rdx
    r10 = v13157;

    // 0x1401159b8: setne dl
    rdx = t439;

    // 0x1401159bb: or dl, dil
    rdx = t440;

    // 0x1401159be: and dl, cl
    rdx = t441;

    // 0x1401159c0: movzx ecx, dl
    rcx = t442;

    // 0x1401159c3: or rcx, r13
    rcx = t443;

    // 0x1401159c6: imul rcx, r15
    rcx = t444;

    // 0x1401159ca: add rcx, r8
    rcx = t445;

    // 0x1401159de: xor rcx, r14
    rcx = t446;

    // 0x1401159e1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v12047;

    // 0x1401159e8: sub rsi, rcx
    rsi = t447;

    // 0x1401159f5: add rdx, rsi
    rdx = t448;

    // 0x1401159f8: imul rdx, rax
    rdx = t449;

    // 0x140115a06: add rax, rcx
    rax = t450;

    // 0x140115a09: add rax, rdx
    rax = t451;

    // 0x140115a13: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12653;

    // 0x140115a17: mov r8, qword ptr [rbp - 0x28]
    r8 = v12946;

    // 0x140115a1b: imul rcx, r8
    rcx = t452;

    // 0x140115a29: add rax, rcx
    rax = t453;

    // 0x140115a3d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11262;

    // 0x140115a4c: add rax, rcx
    rax = v13348;

    // 0x140115a4f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v11656;

    // 0x140115a75: xor rdx, r14
    rdx = t454;

    // 0x140115a78: sub rdx, rax
    rdx = t455;

    // 0x140115a7b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v12006;

    // 0x140115a7f: sub rdx, rcx
    rdx = v13403;

    // 0x140115a82: sub rdx, rdi
    rdx = t456;

    // 0x140115a8f: add rsi, rdx
    rsi = t457;

    // 0x140115a92: add rax, rdi
    rax = t458;

    // 0x140115a95: add rax, rcx
    rax = v13439;

    // 0x140115aa2: add rcx, rax
    rcx = t459;

    // 0x140115aa5: imul rsi, r8
    rsi = t460;

    // 0x140115aa9: add rcx, rsi
    rcx = t461;

    // 0x140115ac6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v10968;

    // 0x140115acd: add rdi, rdx
    rdi = t462;

    // 0x140115ada: add rcx, rdi
    rcx = t463;

    // 0x140115add: add rcx, rax
    rcx = v13514;

    // 0x140115af9: imul r11, r12
    r11 = t464;

    // 0x140115afd: imul rcx, r12
    rcx = t465;

    // 0x140115b0b: add rax, rcx
    rax = t466;

    // 0x140115b0e: imul rax, r8
    rax = t467;

    // 0x140115b12: sub rcx, rax
    rcx = t468;

    // 0x140115b15: mov rsi, rcx
    rsi = v13575;

    // 0x140115b22: add rcx, rsi
    rcx = t469;

    // 0x140115b25: imul rcx, r13
    rcx = t470;

    // 0x140115b29: add r11, rdx
    r11 = t471;

    // 0x140115b2c: add r11, rax
    r11 = t472;

    // 0x140115b2f: add r11, rcx
    r11 = t473;

    // 0x140115b3c: add rax, r11
    rax = t474;

    // 0x140115b3f: add rax, rbx
    rax = t475;

    // 0x140115b42: mov r12, r10
    r12 = v13203;

    // 0x140115b45: add rsp, 0xe0
    rsp = t476;

    // 0x140115b4c: pop rbp
    rbp = v9419;
    rsp = t477;

    // 0x1403bb868: mov rsp, r12
    rsp = v13641;

    // 0x1403bb86b: call 0x14038d18e
    rsp = t478;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12998;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13090;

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
    rsi = v13114;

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
    rdi = v13236;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13298;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t479;

    // 0x1403bb870: lea rsp, [rsp + 0x1c0]
    rsp = t480;

    // 0x1403bb878: ret
    rsp = t481;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t482;
    *(uint8_t*)0x7fff001fee4e = t483;
    *(uint8_t*)0x7fff001fee4d = t484;
    *(uint8_t*)0x7fff001fee4c = t485;
    *(uint8_t*)0x7fff001fee4b = t486;
    *(uint8_t*)0x7fff001fee4a = t487;
    *(uint8_t*)0x7fff001fee49 = t488;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t489;
    *(uint8_t*)0x7fff001fee76 = t490;
    *(uint8_t*)0x7fff001fee75 = t491;
    *(uint8_t*)0x7fff001fee74 = t492;
    *(uint8_t*)0x7fff001fee73 = t493;
    *(uint8_t*)0x7fff001fee72 = t494;
    *(uint8_t*)0x7fff001fee71 = t495;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t496;
    *(uint8_t*)0x7fff001fee96 = t497;
    *(uint8_t*)0x7fff001fee95 = t498;
    *(uint8_t*)0x7fff001fee94 = t499;
    *(uint8_t*)0x7fff001fee93 = t500;
    *(uint8_t*)0x7fff001fee92 = t501;
    *(uint8_t*)0x7fff001fee91 = t502;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t503;
    *(uint8_t*)0x7fff001feece = t504;
    *(uint8_t*)0x7fff001feecd = t505;
    *(uint8_t*)0x7fff001feecc = t506;
    *(uint8_t*)0x7fff001feecb = t507;
    *(uint8_t*)0x7fff001feeca = t508;
    *(uint8_t*)0x7fff001feec9 = t509;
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
    *(uint8_t*)0x7fff001fee27 = t510;
    *(uint8_t*)0x7fff001fee26 = t511;
    *(uint8_t*)0x7fff001fee25 = t512;
    *(uint8_t*)0x7fff001fee24 = t513;
    *(uint8_t*)0x7fff001fee23 = t514;
    *(uint8_t*)0x7fff001fee22 = t515;
    *(uint8_t*)0x7fff001fee21 = t516;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t517;
    *(uint8_t*)0x7fff001fef2e = t518;
    *(uint8_t*)0x7fff001fef2d = t519;
    *(uint8_t*)0x7fff001fef2c = t520;
    *(uint8_t*)0x7fff001fef2b = t521;
    *(uint8_t*)0x7fff001fef2a = t522;
    *(uint8_t*)0x7fff001fef29 = t523;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t524;
    *(uint8_t*)0x7fff001fef3e = t525;
    *(uint8_t*)0x7fff001fef3d = t526;
    *(uint8_t*)0x7fff001fef3c = t527;
    *(uint8_t*)0x7fff001fef3b = t528;
    *(uint8_t*)0x7fff001fef3a = t529;
    *(uint8_t*)0x7fff001fef39 = t530;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t531;
    *(uint8_t*)0x7fff001fef46 = t532;
    *(uint8_t*)0x7fff001fef45 = t533;
    *(uint8_t*)0x7fff001fef44 = t534;
    *(uint8_t*)0x7fff001fef43 = t535;
    *(uint8_t*)0x7fff001fef42 = t536;
    *(uint8_t*)0x7fff001fef41 = t537;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t538;
    *(uint8_t*)0x7fff001fef66 = t539;
    *(uint8_t*)0x7fff001fef65 = t540;
    *(uint8_t*)0x7fff001fef64 = t541;
    *(uint8_t*)0x7fff001fef63 = t542;
    *(uint8_t*)0x7fff001fef62 = t543;
    *(uint8_t*)0x7fff001fef61 = t544;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t545;
    *(uint8_t*)0x7fff001fef96 = t546;
    *(uint8_t*)0x7fff001fef95 = t547;
    *(uint8_t*)0x7fff001fef94 = t548;
    *(uint8_t*)0x7fff001fef93 = t549;
    *(uint8_t*)0x7fff001fef92 = t550;
    *(uint8_t*)0x7fff001fef91 = t551;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t552;
    *(uint8_t*)0x7fff001fef9e = t553;
    *(uint8_t*)0x7fff001fef9d = t554;
    *(uint8_t*)0x7fff001fef9c = t555;
    *(uint8_t*)0x7fff001fef9b = t556;
    *(uint8_t*)0x7fff001fef9a = t557;
    *(uint8_t*)0x7fff001fef99 = t558;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t559;
    *(uint8_t*)0x7fff001fefb6 = t560;
    *(uint8_t*)0x7fff001fefb5 = t561;
    *(uint8_t*)0x7fff001fefb4 = t562;
    *(uint8_t*)0x7fff001fefb3 = t563;
    *(uint8_t*)0x7fff001fefb2 = t564;
    *(uint8_t*)0x7fff001fefb1 = t565;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14042f3a8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141532e05: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141532e13: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141532e28: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14011505c: push rbp
    *(uint8_t*)0x7fff001fee37 = t538;
    *(uint8_t*)0x7fff001fee36 = t539;
    *(uint8_t*)0x7fff001fee35 = t540;
    *(uint8_t*)0x7fff001fee34 = t541;
    *(uint8_t*)0x7fff001fee33 = t542;
    *(uint8_t*)0x7fff001fee32 = t543;
    *(uint8_t*)0x7fff001fee31 = t544;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140115077: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x140115193: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401151a0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3134;

    // 0x1401151b4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdd64f3bc8f9a1614;

    // 0x1401151ba: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3173;

    // 0x1401151c5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1401151ea: cmp r13, r11
    *(bytes<0>*)<sym> = 0x7f2dba9c10eb9c71;

    // 0x1401151f3: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140115204: cmp r13, r12
    *(bytes<0>*)<sym> = 0x7f2dba9c10eb9c72;

    // 0x14011523b: cmp r13, r12
    *(bytes<0>*)<sym> = 0x2b1bc0dbc35e69ec;

    // 0x140115257: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3335;

    // 0x140115284: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v3428;

    // 0x1401152b2: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3481;

    // 0x1401152ea: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3552;

    // 0x140115337: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3648;

    // 0x140115372: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3720;

    // 0x140115416: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3903;

    // 0x14011543f: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t566;
    *(uint8_t*)0x7fff001fed7e = t567;
    *(uint8_t*)0x7fff001fed7d = t568;
    *(uint8_t*)0x7fff001fed7c = t569;
    *(uint8_t*)0x7fff001fed7b = t570;
    *(uint8_t*)0x7fff001fed7a = t571;
    *(uint8_t*)0x7fff001fed79 = t572;
    *(uint64_t*)0x7fff001fed78 = v3753;

    // 0x14011547a: cmp r12, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x1401154aa: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4083;

    // 0x1401154b8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t574;
    *(uint8_t*)0x7fff001fed76 = t575;
    *(uint8_t*)0x7fff001fed75 = t576;
    *(uint8_t*)0x7fff001fed74 = t577;
    *(uint8_t*)0x7fff001fed73 = t578;
    *(uint8_t*)0x7fff001fed72 = t579;
    *(uint8_t*)0x7fff001fed71 = t580;
    *(uint64_t*)0x7fff001fed70 = v4112;

    // 0x1401155a0: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4380;

    // 0x1401155ae: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4397;

    // 0x1401155e5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4459;

    // 0x1401155f1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t581;
    *(uint8_t*)0x7fff001fedb6 = t582;
    *(uint8_t*)0x7fff001fedb5 = t583;
    *(uint8_t*)0x7fff001fedb4 = t584;
    *(uint8_t*)0x7fff001fedb3 = t585;
    *(uint8_t*)0x7fff001fedb2 = t586;
    *(uint8_t*)0x7fff001fedb1 = t587;
    *(uint64_t*)0x7fff001fedb0 = v4474;

    // 0x1401155fc: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t588;
    *(uint8_t*)0x7fff001fed96 = t589;
    *(uint8_t*)0x7fff001fed95 = t590;
    *(uint8_t*)0x7fff001fed94 = t591;
    *(uint8_t*)0x7fff001fed93 = t592;
    *(uint8_t*)0x7fff001fed92 = t593;
    *(uint8_t*)0x7fff001fed91 = t594;
    *(uint64_t*)0x7fff001fed90 = v4487;

    // 0x14011560a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t595;
    *(uint8_t*)0x7fff001fed86 = t596;
    *(uint8_t*)0x7fff001fed85 = t597;
    *(uint8_t*)0x7fff001fed84 = t598;
    *(uint8_t*)0x7fff001fed83 = t599;
    *(uint8_t*)0x7fff001fed82 = t600;
    *(uint8_t*)0x7fff001fed81 = t601;
    *(uint64_t*)0x7fff001fed80 = v4500;

    // 0x140115618: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4513;

    // 0x14011562d: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0xc;
    *(uint8_t*)0x7fff001fed59 = 0xcd;
    *(uint64_t*)0x7fff001fed58 = v4528;

    // 0x14011564d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4575;

    // 0x140115686: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4639;

    // 0x140115694: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4668;

    // 0x14011569e: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4370;

    // 0x1401156a2: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4393;

    // 0x1401157a0: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x1401157c0: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5047;

    // 0x1401157e0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5082;

    // 0x140115804: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5103;

    // 0x1401158ef: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5395;

    // 0x1401159a3: mov qword ptr [rdx], rbx
    *(uint64_t*)0x7fff001fee40 = v5324;

    // 0x1401159a6: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t602;
    *(uint8_t*)0x7fff001fee4e = t603;
    *(uint8_t*)0x7fff001fee4d = t604;
    *(uint8_t*)0x7fff001fee4c = t605;
    *(uint8_t*)0x7fff001fee4b = t606;
    *(uint8_t*)0x7fff001fee4a = t607;
    *(uint8_t*)0x7fff001fee49 = t608;
    *(uint64_t*)0x7fff001fee48 = v5447;

    // 0x1401159aa: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t609;
    *(uint8_t*)0x7fff001fee76 = t610;
    *(uint8_t*)0x7fff001fee75 = t611;
    *(uint8_t*)0x7fff001fee74 = t612;
    *(uint8_t*)0x7fff001fee73 = t613;
    *(uint8_t*)0x7fff001fee72 = t614;
    *(uint8_t*)0x7fff001fee71 = t615;
    *(uint64_t*)0x7fff001fee70 = v5539;

    // 0x1401159ae: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t616;
    *(uint8_t*)0x7fff001feece = t617;
    *(uint8_t*)0x7fff001feecd = t618;
    *(uint8_t*)0x7fff001feecc = t619;
    *(uint8_t*)0x7fff001feecb = t620;
    *(uint8_t*)0x7fff001feeca = t621;
    *(uint8_t*)0x7fff001feec9 = t622;
    *(uint64_t*)0x7fff001feec8 = v5563;

    // 0x1401159cd: mov qword ptr [r10 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t623;
    *(uint8_t*)0x7fff001fef9e = t624;
    *(uint8_t*)0x7fff001fef9d = t625;
    *(uint8_t*)0x7fff001fef9c = t626;
    *(uint8_t*)0x7fff001fef9b = t627;
    *(uint8_t*)0x7fff001fef9a = t628;
    *(uint8_t*)0x7fff001fef99 = t629;
    *(uint64_t*)0x7fff001fef98 = v5682;

    // 0x140115a0c: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t630;
    *(uint8_t*)0x7fff001fefb6 = t631;
    *(uint8_t*)0x7fff001fefb5 = t632;
    *(uint8_t*)0x7fff001fefb4 = t633;
    *(uint8_t*)0x7fff001fefb3 = t634;
    *(uint8_t*)0x7fff001fefb2 = t635;
    *(uint8_t*)0x7fff001fefb1 = t636;
    *(uint64_t*)0x7fff001fefb0 = v5744;

    // 0x140115a2c: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5773;

    // 0x140115aac: mov qword ptr [r10 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5915;

    // 0x140115ae0: mov qword ptr [r10 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v5968;

    // 0x14011505c: push rbp
    *(uint8_t*)0x7fff001fee37 = t637;
    *(uint8_t*)0x7fff001fee36 = t638;
    *(uint8_t*)0x7fff001fee35 = t639;
    *(uint8_t*)0x7fff001fee34 = t640;
    *(uint8_t*)0x7fff001fee33 = t641;
    *(uint8_t*)0x7fff001fee32 = t642;
    *(uint8_t*)0x7fff001fee31 = t643;
    *(uint64_t*)0x7fff001fee30 = v6097;

    // 0x140115077: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6126;

    // 0x140115193: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401151a0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6453;

    // 0x1401151b4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x861657352fd36eee;

    // 0x1401151ba: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6492;

    // 0x1401151c5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6124;

    // 0x1401151ea: cmp r13, r11
    *(bytes<0>*)<sym> = 0x27df1e14b124f54b;

    // 0x1401151f3: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v6087;

    // 0x140115204: cmp r13, r12
    *(bytes<0>*)<sym> = 0x27df1e14b124f54c;

    // 0x14011523b: cmp r13, r12
    *(bytes<0>*)<sym> = 0xd3cd24546397c2c6;

    // 0x140115257: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6654;

    // 0x140115284: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v6747;

    // 0x1401152b2: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6800;

    // 0x1401152ea: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v6871;

    // 0x140115337: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6967;

    // 0x140115372: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x9e;
    *(uint8_t*)0x7fff001fed6e = 0x5a;
    *(uint8_t*)0x7fff001fed6d = 0x1a;
    *(uint8_t*)0x7fff001fed6c = 0x7b;
    *(uint8_t*)0x7fff001fed6b = 0x59;
    *(uint8_t*)0x7fff001fed6a = 0xc6;
    *(uint8_t*)0x7fff001fed69 = 0xb1;
    *(uint64_t*)0x7fff001fed68 = v7039;

    // 0x140115416: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7222;

    // 0x14011543f: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t644;
    *(uint8_t*)0x7fff001fed7e = t645;
    *(uint8_t*)0x7fff001fed7d = t646;
    *(uint8_t*)0x7fff001fed7c = t647;
    *(uint8_t*)0x7fff001fed7b = t648;
    *(uint8_t*)0x7fff001fed7a = t649;
    *(uint8_t*)0x7fff001fed79 = t650;
    *(uint64_t*)0x7fff001fed78 = v7072;

    // 0x14011547a: cmp r12, rcx
    *(bytes<0>*)<sym> = t651;

    // 0x1401154a5: movzx ecx, bl
    *(bytes<0>*)<sym> = t652;
    *(bytes<0>*)<sym> = t653;

    // 0x1401154a8: and edx, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x1401154aa: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t655;
    *(uint8_t*)0x7fff001fede6 = t656;
    *(uint8_t*)0x7fff001fede5 = t657;
    *(uint8_t*)0x7fff001fede4 = t658;
    *(uint8_t*)0x7fff001fede3 = t659;
    *(uint8_t*)0x7fff001fede2 = t660;
    *(uint8_t*)0x7fff001fede1 = t661;
    *(uint64_t*)0x7fff001fede0 = v7405;

    // 0x1401154b8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t662;
    *(uint8_t*)0x7fff001fed76 = t663;
    *(uint8_t*)0x7fff001fed75 = t664;
    *(uint8_t*)0x7fff001fed74 = t665;
    *(uint8_t*)0x7fff001fed73 = t666;
    *(uint8_t*)0x7fff001fed72 = t667;
    *(uint8_t*)0x7fff001fed71 = t668;
    *(uint64_t*)0x7fff001fed70 = v7434;

    // 0x1401155a0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7702;

    // 0x1401155ae: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb7;
    *(uint8_t*)0x7fff001fed8e = 0xbb;
    *(uint8_t*)0x7fff001fed8d = 0xb1;
    *(uint8_t*)0x7fff001fed8c = 0xbe;
    *(uint8_t*)0x7fff001fed8b = 0xf7;
    *(uint8_t*)0x7fff001fed8a = 0x3e;
    *(uint8_t*)0x7fff001fed89 = 0xf7;
    *(uint64_t*)0x7fff001fed88 = v7719;

    // 0x1401155e5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7781;

    // 0x1401155f1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t669;
    *(uint8_t*)0x7fff001fedb6 = t670;
    *(uint8_t*)0x7fff001fedb5 = t671;
    *(uint8_t*)0x7fff001fedb4 = t672;
    *(uint8_t*)0x7fff001fedb3 = t673;
    *(uint8_t*)0x7fff001fedb2 = t674;
    *(uint8_t*)0x7fff001fedb1 = t675;
    *(uint64_t*)0x7fff001fedb0 = v7796;

    // 0x1401155fc: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t676;
    *(uint8_t*)0x7fff001fed96 = t677;
    *(uint8_t*)0x7fff001fed95 = t678;
    *(uint8_t*)0x7fff001fed94 = t679;
    *(uint8_t*)0x7fff001fed93 = t680;
    *(uint8_t*)0x7fff001fed92 = t681;
    *(uint8_t*)0x7fff001fed91 = t682;
    *(uint64_t*)0x7fff001fed90 = v7809;

    // 0x14011560a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t683;
    *(uint8_t*)0x7fff001fed86 = t684;
    *(uint8_t*)0x7fff001fed85 = t685;
    *(uint8_t*)0x7fff001fed84 = t686;
    *(uint8_t*)0x7fff001fed83 = t687;
    *(uint8_t*)0x7fff001fed82 = t688;
    *(uint8_t*)0x7fff001fed81 = t689;
    *(uint64_t*)0x7fff001fed80 = v7822;

    // 0x140115618: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x4e;
    *(uint8_t*)0x7fff001feda6 = 0x27;
    *(uint8_t*)0x7fff001feda5 = 0x16;
    *(uint8_t*)0x7fff001feda4 = 0xec;
    *(uint8_t*)0x7fff001feda3 = 0x4a;
    *(uint8_t*)0x7fff001feda2 = 0xa2;
    *(uint8_t*)0x7fff001feda1 = 0x17;
    *(uint64_t*)0x7fff001feda0 = v7835;

    // 0x14011562d: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001ff060 = v7850;

    // 0x14011564d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x57;
    *(uint8_t*)0x7fff001fed9e = 0xd1;
    *(uint8_t*)0x7fff001fed9d = 0xd3;
    *(uint8_t*)0x7fff001fed9c = 0xbe;
    *(uint8_t*)0x7fff001fed9b = 0xa8;
    *(uint8_t*)0x7fff001fed9a = 0x6;
    *(uint8_t*)0x7fff001fed99 = 0x15;
    *(uint64_t*)0x7fff001fed98 = v7897;

    // 0x140115686: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7961;

    // 0x140115694: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v7990;

    // 0x14011569e: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t690;
    *(uint8_t*)0x7fff001fedce = t691;
    *(uint8_t*)0x7fff001fedcd = t692;
    *(uint8_t*)0x7fff001fedcc = t693;
    *(uint8_t*)0x7fff001fedcb = t694;
    *(uint8_t*)0x7fff001fedca = t695;
    *(uint8_t*)0x7fff001fedc9 = t696;
    *(uint64_t*)0x7fff001fedc8 = v7692;

    // 0x1401156a2: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t697;
    *(uint8_t*)0x7fff001fedc6 = t698;
    *(uint8_t*)0x7fff001fedc5 = t699;
    *(uint8_t*)0x7fff001fedc4 = t700;
    *(uint8_t*)0x7fff001fedc3 = t701;
    *(uint8_t*)0x7fff001fedc2 = t702;
    *(uint8_t*)0x7fff001fedc1 = t703;
    *(uint64_t*)0x7fff001fedc0 = v7715;

    // 0x1401157a0: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v6139;

    // 0x1401157c0: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8369;

    // 0x1401157e0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8404;

    // 0x140115804: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8425;

    // 0x1401158ef: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v8717;

    // 0x1401159a3: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = t704;
    *(uint8_t*)0x7fff001fee46 = t705;
    *(uint8_t*)0x7fff001fee45 = t706;
    *(uint8_t*)0x7fff001fee44 = t707;
    *(uint8_t*)0x7fff001fee43 = t708;
    *(uint8_t*)0x7fff001fee42 = t709;
    *(uint8_t*)0x7fff001fee41 = t710;
    *(uint64_t*)0x7fff001fee40 = v8646;

    // 0x1401159a6: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t711;
    *(uint8_t*)0x7fff001fee4e = t712;
    *(uint8_t*)0x7fff001fee4d = t713;
    *(uint8_t*)0x7fff001fee4c = t714;
    *(uint8_t*)0x7fff001fee4b = t715;
    *(uint8_t*)0x7fff001fee4a = t716;
    *(uint8_t*)0x7fff001fee49 = t717;
    *(uint64_t*)0x7fff001fee48 = v8769;

    // 0x1401159aa: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t718;
    *(uint8_t*)0x7fff001fee76 = t719;
    *(uint8_t*)0x7fff001fee75 = t720;
    *(uint8_t*)0x7fff001fee74 = t721;
    *(uint8_t*)0x7fff001fee73 = t722;
    *(uint8_t*)0x7fff001fee72 = t723;
    *(uint8_t*)0x7fff001fee71 = t724;
    *(uint64_t*)0x7fff001fee70 = v8861;

    // 0x1401159ae: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t725;
    *(uint8_t*)0x7fff001feece = t726;
    *(uint8_t*)0x7fff001feecd = t727;
    *(uint8_t*)0x7fff001feecc = t728;
    *(uint8_t*)0x7fff001feecb = t729;
    *(uint8_t*)0x7fff001feeca = t730;
    *(uint8_t*)0x7fff001feec9 = t731;
    *(uint64_t*)0x7fff001feec8 = v8885;

    // 0x1401159cd: mov qword ptr [r10 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v9004;

    // 0x140115a0c: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t732;
    *(uint8_t*)0x7fff001fefb6 = t733;
    *(uint8_t*)0x7fff001fefb5 = t734;
    *(uint8_t*)0x7fff001fefb4 = t735;
    *(uint8_t*)0x7fff001fefb3 = t736;
    *(uint8_t*)0x7fff001fefb2 = t737;
    *(uint8_t*)0x7fff001fefb1 = t738;
    *(uint64_t*)0x7fff001fefb0 = v9066;

    // 0x140115a2c: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9095;

    // 0x140115aac: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t739;
    *(uint8_t*)0x7fff001fefe6 = t740;
    *(uint8_t*)0x7fff001fefe5 = t741;
    *(uint8_t*)0x7fff001fefe4 = t742;
    *(uint8_t*)0x7fff001fefe3 = t743;
    *(uint8_t*)0x7fff001fefe2 = t744;
    *(uint8_t*)0x7fff001fefe1 = t745;
    *(uint64_t*)0x7fff001fefe0 = v9237;

    // 0x140115ae0: mov qword ptr [r10 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9290;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v9423;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t746;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v9075;
    *(uint8_t*)0x7fff001ff02e = v9076;
    *(uint8_t*)0x7fff001ff02d = v9077;
    *(uint8_t*)0x7fff001ff02c = v9078;
    *(uint8_t*)0x7fff001ff02b = v9079;
    *(uint8_t*)0x7fff001ff02a = v9080;
    *(uint8_t*)0x7fff001ff029 = v9081;
    *(uint128_t*)0x7fff001ff028 = v9509;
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
    *(bytes<0>*)<sym> = t747;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v9013;
    *(uint8_t*)0x7fff001ff016 = v9014;
    *(uint8_t*)0x7fff001ff015 = v9015;
    *(uint8_t*)0x7fff001ff014 = v9016;
    *(uint8_t*)0x7fff001ff013 = v9017;
    *(uint8_t*)0x7fff001ff012 = v9018;
    *(uint8_t*)0x7fff001ff011 = v9019;
    *(uint8_t*)0x7fff001ff00f = v2584;
    *(uint8_t*)0x7fff001ff00e = v2585;
    *(uint8_t*)0x7fff001ff00d = v2586;
    *(uint8_t*)0x7fff001ff00c = v2587;
    *(uint8_t*)0x7fff001ff00b = v2588;
    *(uint8_t*)0x7fff001ff00a = v2589;
    *(uint8_t*)0x7fff001ff009 = v2590;
    *(uint128_t*)0x7fff001ff008 = v9570;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t748;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v9661;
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
    *(bytes<0>*)<sym> = t749;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v2483;
    *(uint8_t*)0x7fff001fefbe = v2484;
    *(uint8_t*)0x7fff001fefbd = v2485;
    *(uint8_t*)0x7fff001fefbc = v2486;
    *(uint8_t*)0x7fff001fefbb = v2487;
    *(uint8_t*)0x7fff001fefba = v2488;
    *(uint8_t*)0x7fff001fefb9 = v2489;
    *(uint128_t*)0x7fff001fefb8 = v9722;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t750;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v2461;
    *(uint8_t*)0x7fff001fefae = v2462;
    *(uint8_t*)0x7fff001fefad = v2463;
    *(uint8_t*)0x7fff001fefac = v2464;
    *(uint8_t*)0x7fff001fefab = v2465;
    *(uint8_t*)0x7fff001fefaa = v2466;
    *(uint8_t*)0x7fff001fefa9 = v2467;
    *(uint128_t*)0x7fff001fefa8 = v9753;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t751;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2450;
    *(uint8_t*)0x7fff001fefa6 = v2451;
    *(uint8_t*)0x7fff001fefa5 = v2452;
    *(uint8_t*)0x7fff001fefa4 = v2453;
    *(uint8_t*)0x7fff001fefa3 = v2454;
    *(uint8_t*)0x7fff001fefa2 = v2455;
    *(uint8_t*)0x7fff001fefa1 = v2456;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v9784;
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
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef48 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t752;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v8963;
    *(uint8_t*)0x7fff001fef46 = v8964;
    *(uint8_t*)0x7fff001fef45 = v8965;
    *(uint8_t*)0x7fff001fef44 = v8966;
    *(uint8_t*)0x7fff001fef43 = v8967;
    *(uint8_t*)0x7fff001fef42 = v8968;
    *(uint8_t*)0x7fff001fef41 = v8969;
    *(uint8_t*)0x7fff001fef3f = v2214;
    *(uint8_t*)0x7fff001fef3e = v2215;
    *(uint8_t*)0x7fff001fef3d = v2216;
    *(uint8_t*)0x7fff001fef3c = v2217;
    *(uint8_t*)0x7fff001fef3b = v2218;
    *(uint8_t*)0x7fff001fef3a = v2219;
    *(uint8_t*)0x7fff001fef39 = v2220;
    *(uint128_t*)0x7fff001fef38 = v9965;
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
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t753;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2184;
    *(uint8_t*)0x7fff001fef16 = v2185;
    *(uint8_t*)0x7fff001fef15 = v2186;
    *(uint8_t*)0x7fff001fef14 = v2187;
    *(uint8_t*)0x7fff001fef13 = v2188;
    *(uint8_t*)0x7fff001fef12 = v2189;
    *(uint8_t*)0x7fff001fef11 = v2190;
    *(uint8_t*)0x7fff001fef10 = v2191;
    *(uint8_t*)0x7fff001fef0f = v2165;
    *(uint8_t*)0x7fff001fef0e = v2166;
    *(uint8_t*)0x7fff001fef0d = v2167;
    *(uint8_t*)0x7fff001fef0c = v2168;
    *(uint8_t*)0x7fff001fef0b = v2169;
    *(uint8_t*)0x7fff001fef0a = v2170;
    *(uint8_t*)0x7fff001fef09 = v2171;
    *(uint128_t*)0x7fff001fef08 = v10056;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t754;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v8952;
    *(uint8_t*)0x7fff001feeee = v8953;
    *(uint8_t*)0x7fff001feeed = v8954;
    *(uint8_t*)0x7fff001feeec = v8955;
    *(uint8_t*)0x7fff001feeeb = v8956;
    *(uint8_t*)0x7fff001feeea = v8957;
    *(uint8_t*)0x7fff001feee9 = v8958;
    *(uint128_t*)0x7fff001feee8 = v10117;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t755;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v8941;
    *(uint8_t*)0x7fff001feec6 = v8942;
    *(uint8_t*)0x7fff001feec5 = v8943;
    *(uint8_t*)0x7fff001feec4 = v8944;
    *(uint8_t*)0x7fff001feec3 = v8945;
    *(uint8_t*)0x7fff001feec2 = v8946;
    *(uint8_t*)0x7fff001feec1 = v8947;
    *(uint8_t*)0x7fff001feebf = v8930;
    *(uint8_t*)0x7fff001feebe = v8931;
    *(uint8_t*)0x7fff001feebd = v8932;
    *(uint8_t*)0x7fff001feebc = v8933;
    *(uint8_t*)0x7fff001feebb = v8934;
    *(uint8_t*)0x7fff001feeba = v8935;
    *(uint8_t*)0x7fff001feeb9 = v8936;
    *(uint128_t*)0x7fff001feeb8 = v10208;

    // 0x14170ee17: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t756;
    *(uint8_t*)0x7fff001feebe = t757;
    *(uint8_t*)0x7fff001feebd = t758;
    *(uint8_t*)0x7fff001feebc = t759;
    *(uint8_t*)0x7fff001feebb = t760;
    *(uint8_t*)0x7fff001feeba = t761;
    *(uint8_t*)0x7fff001feeb9 = t762;
    *(uint64_t*)0x7fff001feeb8 = v10263;

    // 0x14170ee28: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = t763;
    *(uint8_t*)0x7fff001ff05e = t764;
    *(uint8_t*)0x7fff001ff05d = t765;
    *(uint8_t*)0x7fff001ff05c = t766;
    *(uint8_t*)0x7fff001ff05b = t767;
    *(uint8_t*)0x7fff001ff05a = t768;
    *(uint8_t*)0x7fff001ff059 = t769;
    *(uint64_t*)0x7fff001ff058 = v10284;

    // 0x14011505c: push rbp
    *(uint8_t*)0x7fff001feea7 = t770;
    *(uint8_t*)0x7fff001feea6 = t771;
    *(uint8_t*)0x7fff001feea5 = t772;
    *(uint8_t*)0x7fff001feea4 = t773;
    *(uint8_t*)0x7fff001feea3 = t774;
    *(uint8_t*)0x7fff001feea2 = t775;
    *(uint8_t*)0x7fff001feea1 = t776;
    *(uint64_t*)0x7fff001feea0 = v9419;

    // 0x140115077: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee90 = v10347;

    // 0x140115193: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401151a0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10674;

    // 0x1401151b4: cmp r13, rcx
    *(bytes<0>*)<sym> = t777;

    // 0x1401151ba: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee88 = v10713;

    // 0x1401151c5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee80 = v10345;

    // 0x1401151ea: cmp r13, r11
    *(bytes<0>*)<sym> = t778;

    // 0x1401151f0: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee9f = t779;
    *(uint8_t*)0x7fff001fee9f = t779;

    // 0x1401151f3: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fee5f = t780;
    *(uint8_t*)0x7fff001fee5e = t781;
    *(uint8_t*)0x7fff001fee5d = t782;
    *(uint8_t*)0x7fff001fee5c = t783;
    *(uint8_t*)0x7fff001fee5b = t784;
    *(uint8_t*)0x7fff001fee5a = t785;
    *(uint8_t*)0x7fff001fee59 = t786;
    *(uint64_t*)0x7fff001fee58 = v10240;

    // 0x140115204: cmp r13, r12
    *(bytes<0>*)<sym> = t787;

    // 0x14011523b: cmp r13, r12
    *(bytes<0>*)<sym> = t788;

    // 0x140115257: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee78 = v10875;

    // 0x140115284: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v10968;

    // 0x1401152b2: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t789;
    *(uint8_t*)0x7fff001fee76 = t790;
    *(uint8_t*)0x7fff001fee75 = t791;
    *(uint8_t*)0x7fff001fee74 = t792;
    *(uint8_t*)0x7fff001fee73 = t793;
    *(uint8_t*)0x7fff001fee72 = t794;
    *(uint8_t*)0x7fff001fee71 = t795;
    *(uint64_t*)0x7fff001fee70 = v11021;

    // 0x1401152d8: movzx r10d, dl
    *(bytes<0>*)<sym> = t796;
    *(bytes<0>*)<sym> = t797;

    // 0x1401152ea: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fee6f = t798;
    *(uint8_t*)0x7fff001fee6e = t799;
    *(uint8_t*)0x7fff001fee6d = t800;
    *(uint8_t*)0x7fff001fee6c = t801;
    *(uint8_t*)0x7fff001fee6b = t802;
    *(uint8_t*)0x7fff001fee6a = t803;
    *(uint8_t*)0x7fff001fee69 = t804;
    *(uint64_t*)0x7fff001fee68 = v11094;

    // 0x140115337: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee67 = t805;
    *(uint8_t*)0x7fff001fee66 = t806;
    *(uint8_t*)0x7fff001fee65 = t807;
    *(uint8_t*)0x7fff001fee64 = t808;
    *(uint8_t*)0x7fff001fee63 = t809;
    *(uint8_t*)0x7fff001fee62 = t810;
    *(uint8_t*)0x7fff001fee61 = t811;
    *(uint64_t*)0x7fff001fee60 = v11190;

    // 0x140115372: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001feddf = 0x9e;
    *(uint8_t*)0x7fff001fedde = 0x5a;
    *(uint8_t*)0x7fff001feddd = 0x1a;
    *(uint8_t*)0x7fff001feddc = 0x7b;
    *(uint8_t*)0x7fff001feddb = 0x59;
    *(uint8_t*)0x7fff001fedda = 0xc6;
    *(uint8_t*)0x7fff001fedd9 = 0xb1;
    *(uint64_t*)0x7fff001fedd8 = v11262;

    // 0x14011540d: mov eax, r13d
    *(bytes<0>*)<sym> = t812;

    // 0x140115414: and eax, edx
    *(bytes<0>*)<sym> = t813;

    // 0x140115416: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee87 = t814;
    *(uint8_t*)0x7fff001fee86 = t815;
    *(uint8_t*)0x7fff001fee85 = t816;
    *(uint8_t*)0x7fff001fee84 = t817;
    *(uint8_t*)0x7fff001fee83 = t818;
    *(uint8_t*)0x7fff001fee82 = t819;
    *(uint8_t*)0x7fff001fee81 = t820;
    *(uint64_t*)0x7fff001fee80 = v11447;

    // 0x14011543f: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11295;

    // 0x14011547a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8028fe67906a3293;

    // 0x1401154aa: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v11627;

    // 0x1401154b8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fede7 = 0x19;
    *(uint8_t*)0x7fff001fede6 = 0x6e;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0x59;
    *(uint8_t*)0x7fff001fede3 = 0xbd;
    *(uint8_t*)0x7fff001fede2 = 0xf3;
    *(uint8_t*)0x7fff001fede1 = 0xa3;
    *(uint64_t*)0x7fff001fede0 = v11656;

    // 0x140115587: mov ecx, r13d
    *(bytes<0>*)<sym> = t812;

    // 0x14011559d: movzx ecx, cl
    *(bytes<0>*)<sym> = t821;
    *(bytes<0>*)<sym> = t822;

    // 0x1401155a0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee1f = t823;
    *(uint8_t*)0x7fff001fee1e = t824;
    *(uint8_t*)0x7fff001fee1d = t825;
    *(uint8_t*)0x7fff001fee1c = t826;
    *(uint8_t*)0x7fff001fee1b = t827;
    *(uint8_t*)0x7fff001fee1a = t828;
    *(uint8_t*)0x7fff001fee19 = t829;
    *(uint64_t*)0x7fff001fee18 = v11927;

    // 0x1401155ae: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fedff = 0xb7;
    *(uint8_t*)0x7fff001fedfe = 0xbb;
    *(uint8_t*)0x7fff001fedfd = 0xb1;
    *(uint8_t*)0x7fff001fedfc = 0xbe;
    *(uint8_t*)0x7fff001fedfb = 0xf7;
    *(uint8_t*)0x7fff001fedfa = 0x3e;
    *(uint8_t*)0x7fff001fedf9 = 0xf7;
    *(uint64_t*)0x7fff001fedf8 = v11944;

    // 0x1401155e5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee8f = t830;
    *(uint8_t*)0x7fff001fee8e = t831;
    *(uint8_t*)0x7fff001fee8d = t832;
    *(uint8_t*)0x7fff001fee8c = t833;
    *(uint8_t*)0x7fff001fee8b = t834;
    *(uint8_t*)0x7fff001fee8a = t835;
    *(uint8_t*)0x7fff001fee89 = t836;
    *(uint64_t*)0x7fff001fee88 = v12006;

    // 0x1401155f1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee27 = t837;
    *(uint8_t*)0x7fff001fee26 = t838;
    *(uint8_t*)0x7fff001fee25 = t839;
    *(uint8_t*)0x7fff001fee24 = t840;
    *(uint8_t*)0x7fff001fee23 = t841;
    *(uint8_t*)0x7fff001fee22 = t842;
    *(uint8_t*)0x7fff001fee21 = t843;
    *(uint64_t*)0x7fff001fee20 = v12021;

    // 0x1401155fc: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fee07 = t844;
    *(uint8_t*)0x7fff001fee06 = t845;
    *(uint8_t*)0x7fff001fee05 = t846;
    *(uint8_t*)0x7fff001fee04 = t847;
    *(uint8_t*)0x7fff001fee03 = t848;
    *(uint8_t*)0x7fff001fee02 = t849;
    *(uint8_t*)0x7fff001fee01 = t850;
    *(uint64_t*)0x7fff001fee00 = v12034;

    // 0x14011560a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fedf7 = t851;
    *(uint8_t*)0x7fff001fedf6 = t852;
    *(uint8_t*)0x7fff001fedf5 = t853;
    *(uint8_t*)0x7fff001fedf4 = t854;
    *(uint8_t*)0x7fff001fedf3 = t855;
    *(uint8_t*)0x7fff001fedf2 = t856;
    *(uint8_t*)0x7fff001fedf1 = t857;
    *(uint64_t*)0x7fff001fedf0 = v12047;

    // 0x140115618: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12060;

    // 0x14011562d: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fedc7 = t858;
    *(uint8_t*)0x7fff001fedc6 = t859;
    *(uint8_t*)0x7fff001fedc5 = t860;
    *(uint8_t*)0x7fff001fedc4 = t861;
    *(uint8_t*)0x7fff001fedc3 = t862;
    *(uint8_t*)0x7fff001fedc2 = t863;
    *(uint8_t*)0x7fff001fedc1 = t864;
    *(uint64_t*)0x7fff001fedc0 = v12075;

    // 0x14011564d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee0f = 0x57;
    *(uint8_t*)0x7fff001fee0e = 0xd1;
    *(uint8_t*)0x7fff001fee0d = 0xd3;
    *(uint8_t*)0x7fff001fee0c = 0xbe;
    *(uint8_t*)0x7fff001fee0b = 0xa8;
    *(uint8_t*)0x7fff001fee0a = 0x6;
    *(uint8_t*)0x7fff001fee09 = 0x15;
    *(uint64_t*)0x7fff001fee08 = v12122;

    // 0x140115686: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v12186;

    // 0x140115694: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee77 = 0x59;
    *(uint8_t*)0x7fff001fee76 = 0x80;
    *(uint8_t*)0x7fff001fee75 = 0x1e;
    *(uint8_t*)0x7fff001fee74 = 0xa3;
    *(uint8_t*)0x7fff001fee73 = 0x8e;
    *(uint8_t*)0x7fff001fee72 = 0xed;
    *(uint8_t*)0x7fff001fee71 = 0xbf;
    *(uint64_t*)0x7fff001fee70 = v12215;

    // 0x14011569e: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fee3f = 0x3d;
    *(uint8_t*)0x7fff001fee3e = 0x3f;
    *(uint8_t*)0x7fff001fee3d = 0xc2;
    *(uint8_t*)0x7fff001fee3c = 0xe6;
    *(uint8_t*)0x7fff001fee3b = 0xc4;
    *(uint8_t*)0x7fff001fee3a = 0xaa;
    *(uint8_t*)0x7fff001fee39 = 0x2b;
    *(uint64_t*)0x7fff001fee38 = v11915;

    // 0x1401156a2: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fee37 = t865;
    *(uint8_t*)0x7fff001fee36 = t866;
    *(uint8_t*)0x7fff001fee35 = t867;
    *(uint8_t*)0x7fff001fee34 = t868;
    *(uint8_t*)0x7fff001fee33 = t869;
    *(uint8_t*)0x7fff001fee32 = t870;
    *(uint8_t*)0x7fff001fee31 = t871;
    *(uint64_t*)0x7fff001fee30 = v11940;

    // 0x1401157a0: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fee47 = t872;
    *(uint8_t*)0x7fff001fee46 = t873;
    *(uint8_t*)0x7fff001fee45 = t874;
    *(uint8_t*)0x7fff001fee44 = t875;
    *(uint8_t*)0x7fff001fee43 = t876;
    *(uint8_t*)0x7fff001fee42 = t877;
    *(uint8_t*)0x7fff001fee41 = t878;
    *(uint64_t*)0x7fff001fee40 = v10360;

    // 0x1401157a4: mov edx, r12d
    *(bytes<0>*)<sym> = t879;

    // 0x1401157bd: movzx edx, dl
    *(bytes<0>*)<sym> = t880;
    *(bytes<0>*)<sym> = t881;

    // 0x1401157c0: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fee2f = t882;
    *(uint8_t*)0x7fff001fee2e = t883;
    *(uint8_t*)0x7fff001fee2d = t884;
    *(uint8_t*)0x7fff001fee2c = t885;
    *(uint8_t*)0x7fff001fee2b = t886;
    *(uint8_t*)0x7fff001fee2a = t887;
    *(uint8_t*)0x7fff001fee29 = t888;
    *(uint64_t*)0x7fff001fee28 = v12597;

    // 0x1401157e0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee6f = t889;
    *(uint8_t*)0x7fff001fee6e = t890;
    *(uint8_t*)0x7fff001fee6d = t891;
    *(uint8_t*)0x7fff001fee6c = t892;
    *(uint8_t*)0x7fff001fee6b = t893;
    *(uint8_t*)0x7fff001fee6a = t894;
    *(uint8_t*)0x7fff001fee69 = t895;
    *(uint64_t*)0x7fff001fee68 = v12632;

    // 0x140115804: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fee67 = t896;
    *(uint8_t*)0x7fff001fee66 = t897;
    *(uint8_t*)0x7fff001fee65 = t898;
    *(uint8_t*)0x7fff001fee64 = t899;
    *(uint8_t*)0x7fff001fee63 = t900;
    *(uint8_t*)0x7fff001fee62 = t901;
    *(uint8_t*)0x7fff001fee61 = t902;
    *(uint64_t*)0x7fff001fee60 = v12653;

    // 0x14011586c: and r13d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t903;

    // 0x1401158ef: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee7f = t904;
    *(uint8_t*)0x7fff001fee7e = t905;
    *(uint8_t*)0x7fff001fee7d = t906;
    *(uint8_t*)0x7fff001fee7c = t907;
    *(uint8_t*)0x7fff001fee7b = t827;
    *(uint8_t*)0x7fff001fee7a = t828;
    *(uint8_t*)0x7fff001fee79 = t829;
    *(uint64_t*)0x7fff001fee78 = v12946;

    // 0x140115977: mov ecx, r14d
    *(bytes<0>*)<sym> = t908;

    // 0x1401159a3: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001feebf = t909;
    *(uint8_t*)0x7fff001feebe = t910;
    *(uint8_t*)0x7fff001feebd = t911;
    *(uint8_t*)0x7fff001feebc = t912;
    *(uint8_t*)0x7fff001feebb = t913;
    *(uint8_t*)0x7fff001feeba = t914;
    *(uint8_t*)0x7fff001feeb9 = t915;
    *(uint64_t*)0x7fff001feeb8 = v12875;

    // 0x1401159a6: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001feec7 = t916;
    *(uint8_t*)0x7fff001feec6 = t917;
    *(uint8_t*)0x7fff001feec5 = t918;
    *(uint8_t*)0x7fff001feec4 = t919;
    *(uint8_t*)0x7fff001feec3 = t920;
    *(uint8_t*)0x7fff001feec2 = t921;
    *(uint8_t*)0x7fff001feec1 = t922;
    *(uint64_t*)0x7fff001feec0 = v12998;

    // 0x1401159aa: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001feeef = t923;
    *(uint8_t*)0x7fff001feeee = t924;
    *(uint8_t*)0x7fff001feeed = t925;
    *(uint8_t*)0x7fff001feeec = t926;
    *(uint8_t*)0x7fff001feeeb = t927;
    *(uint8_t*)0x7fff001feeea = t928;
    *(uint8_t*)0x7fff001feee9 = t929;
    *(uint64_t*)0x7fff001feee8 = v13090;

    // 0x1401159ae: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001fef47 = t930;
    *(uint8_t*)0x7fff001fef46 = t931;
    *(uint8_t*)0x7fff001fef45 = t932;
    *(uint8_t*)0x7fff001fef44 = t933;
    *(uint8_t*)0x7fff001fef43 = t934;
    *(uint8_t*)0x7fff001fef42 = t935;
    *(uint8_t*)0x7fff001fef41 = t936;
    *(uint64_t*)0x7fff001fef40 = v13114;

    // 0x1401159c0: movzx ecx, dl
    *(bytes<0>*)<sym> = t937;
    *(bytes<0>*)<sym> = t938;

    // 0x1401159cd: mov qword ptr [r10 + 0x158], rcx
    *(uint8_t*)0x7fff001ff017 = t939;
    *(uint8_t*)0x7fff001ff016 = t940;
    *(uint8_t*)0x7fff001ff015 = t941;
    *(uint8_t*)0x7fff001ff014 = t942;
    *(uint8_t*)0x7fff001ff013 = t943;
    *(uint8_t*)0x7fff001ff012 = t944;
    *(uint8_t*)0x7fff001ff011 = t945;
    *(uint64_t*)0x7fff001ff010 = v13236;

    // 0x140115a0c: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001ff02f = t946;
    *(uint8_t*)0x7fff001ff02e = t947;
    *(uint8_t*)0x7fff001ff02d = t948;
    *(uint8_t*)0x7fff001ff02c = t949;
    *(uint8_t*)0x7fff001ff02b = t950;
    *(uint8_t*)0x7fff001ff02a = t951;
    *(uint8_t*)0x7fff001ff029 = t952;
    *(uint64_t*)0x7fff001ff028 = v13298;

    // 0x140115a2c: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001ff057 = t953;
    *(uint8_t*)0x7fff001ff056 = t954;
    *(uint8_t*)0x7fff001ff055 = t955;
    *(uint8_t*)0x7fff001ff054 = t956;
    *(uint8_t*)0x7fff001ff053 = t957;
    *(uint8_t*)0x7fff001ff052 = t958;
    *(uint8_t*)0x7fff001ff051 = t959;
    *(uint64_t*)0x7fff001ff050 = v13327;

    // 0x140115aac: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff05f = t960;
    *(uint8_t*)0x7fff001ff05e = t961;
    *(uint8_t*)0x7fff001ff05d = t962;
    *(uint8_t*)0x7fff001ff05c = t963;
    *(uint8_t*)0x7fff001ff05b = t964;
    *(uint8_t*)0x7fff001ff05a = t965;
    *(uint8_t*)0x7fff001ff059 = t966;
    *(uint64_t*)0x7fff001ff058 = v13469;

    // 0x140115ae0: mov qword ptr [r10 + 0x1a8], rcx
    *(uint8_t*)0x7fff001ff067 = t967;
    *(uint8_t*)0x7fff001ff066 = t968;
    *(uint8_t*)0x7fff001ff065 = t969;
    *(uint8_t*)0x7fff001ff064 = t970;
    *(uint8_t*)0x7fff001ff063 = t971;
    *(uint8_t*)0x7fff001ff062 = t972;
    *(uint8_t*)0x7fff001ff061 = t973;
    *(uint64_t*)0x7fff001ff060 = v13522;

    // 0x1403bb86b: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x3b;
    *(uint8_t*)0x7fff001feeb1 = 0xb8;
    *(uint64_t*)0x7fff001feeb0 = 0x1403bb870;
```
