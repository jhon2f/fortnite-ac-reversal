# Devirtualized pseudocode — chain driver_1403b55fb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b55fb` |
| seed | `0x7c692201bccb880a` |
| insns_emulated | `1824` |
| expected_insns | `1676` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1642 |
| raw mem_writes | 1639 |
| stmts after lifting | 3281 |
| constant-only writes before fold | 1471 |
| constant-only writes after fold  | 1471 |
| byte-stores coalesced | 161 |
| stmts killed by DCE | 963 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3024 ^ v3022)
    t2 = (v3028 * v3022)
    t3 = (v3039 >> 0x3c)
    t4 = (v3048 >> 0x20)
    t5 = (v3050 >> (zext<64>(extract<7:0>(v3041)) & 0x3f))
    t6 = (v3057 ^ v3035)
    t7 = (v3064 * v3022)
    t8 = (v3077 ^ v3075)
    t9 = (v3079 * v3075)
   t10 = (v3090 >> 0x3c)
   t11 = (v3099 >> 0x20)
   t12 = (v3101 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
   t13 = (v3108 ^ v3086)
   t14 = (v3115 * v3075)
   t15 = (v3071 ^ v3122)
   t16 = (v3135 ^ v3133)
   t17 = (v3148 * v3133)
   t18 = (v3159 >> 0x3c)
   t19 = (v3168 >> 0x20)
   t20 = (v3170 >> (zext<64>(extract<7:0>(v3161)) & 0x3f))
   t21 = (v3184 ^ v3126)
   t22 = (v3177 ^ v3155)
   t23 = (v3193 * v3133)
   t24 = (v3200 ^ v3122)
   t25 = (v3222 ^ v3204)
   t26 = (v3224 | v3186)
   t27 = concat(extract<63:8>(v3155), ((v3236 == 1) ? 0x1 : 0x0))
   t28 = (v3242 ^ v3240)
   t29 = (v3244 * v3240)
   t30 = (v3255 >> 0x3c)
   t31 = (v3264 >> 0x20)
   t32 = (v3266 >> (zext<64>(extract<7:0>(v3257)) & 0x3f))
   t33 = (v3273 ^ v3251)
   t34 = (v3280 * v3240)
   t35 = concat(extract<63:8>(v3155), (((v3236 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v3287 ^ v3122)
   t37 = concat(0x0, ((v3324 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3331)
   t39 = zext<?>(v3334)
   t40 = (v3391 * v3384)
   t41 = (v3397 + v3393)
   t42 = (v3399 * 0x600000000400)
   t43 = (v3871 ^ v3869)
   t44 = (v3873 * v3869)
   t45 = (v3884 >> 0x3c)
   t46 = (v3893 >> 0x20)
   t47 = (v3895 >> (zext<64>(extract<7:0>(v3886)) & 0x3f))
   t48 = (v3902 ^ v3880)
   t49 = (v3918 ^ v3916)
   t50 = (v3920 * v3916)
   t51 = (v3931 >> 0x3c)
   t52 = (v3940 >> 0x20)
   t53 = (v3942 >> (zext<64>(extract<7:0>(v3933)) & 0x3f))
   t54 = (v3909 * v3869)
   t55 = (v3949 ^ v3927)
   t56 = (v3960 * v3916)
   t57 = (v3973 ^ v3971)
   t58 = (v3975 * v3971)
   t59 = (v3986 >> 0x3c)
   t60 = (v3995 >> 0x20)
   t61 = (v3997 >> (zext<64>(extract<7:0>(v3988)) & 0x3f))
   t62 = (v4004 ^ v3982)
   t63 = (v4011 * v3971)
   t64 = (v4018 ^ v3967)
   t65 = (v4029 ^ v4022)
   t66 = (v4040 ^ v4038)
   t67 = (v4042 * v4038)
   t68 = (v4053 >> 0x3c)
   t69 = (v4062 >> 0x20)
   t70 = (v4064 >> (zext<64>(extract<7:0>(v4055)) & 0x3f))
   t71 = (v4071 ^ v4049)
   t72 = (v4078 * v4038)
   t73 = (v4085 ^ v3967)
   t74 = (v4096 ^ v4089)
   t75 = (v3956 ^ v3967)
   t76 = (v4123 + v4105)
   t77 = (v4098 | v4031)
   t78 = concat(0x0, ((v4145 == 1) ? 0x1 : 0x0))
   t79 = (v4151 ^ v4149)
   t80 = (v4153 * v4149)
   t81 = (v4164 >> 0x3c)
   t82 = (v4173 >> 0x20)
   t83 = (v4175 >> (zext<64>(extract<7:0>(v4166)) & 0x3f))
   t84 = (v4182 ^ v4160)
   t85 = (v4189 * v4149)
   t86 = (v4196 ^ v3967)
   t87 = concat(0x0, ((v4215 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4221)
   t89 = (v4125 * v4229)
   t90 = (v4455 - v4429)
   t91 = (v4465 + v4429)
   t92 = (v4650 - v4642)
   t93 = (v4660 + v4652)
   t94 = (v4684 ^ v4682)
   t95 = (v4686 * v4682)
   t96 = (v4697 >> 0x3c)
   t97 = (v4706 >> 0x20)
   t98 = (v4708 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
   t99 = (v4715 ^ v4693)
  t100 = (v4731 ^ v4729)
  t101 = (v4733 * v4729)
  t102 = (v4744 >> 0x3c)
  t103 = (v4753 >> 0x20)
  t104 = (v4755 >> (zext<64>(extract<7:0>(v4746)) & 0x3f))
  t105 = (v4722 * v4682)
  t106 = (v4762 ^ v4740)
  t107 = (v4773 * v4729)
  t108 = (v4780 ^ v4769)
  t109 = (v4793 ^ v4791)
  t110 = (v4795 * v4791)
  t111 = (v4806 >> 0x3c)
  t112 = (v4815 >> 0x20)
  t113 = (v4817 >> (zext<64>(extract<7:0>(v4808)) & 0x3f))
  t114 = (v4831 ^ v4784)
  t115 = (v4824 ^ v4802)
  t116 = (v4840 * v4791)
  t117 = (v4847 ^ v4769)
  t118 = (v4858 ^ v4851)
  t119 = (v4876 - v4674)
  t120 = (v4860 | v4833)
  t121 = concat(extract<63:8>(v4903), ((v4908 == 1) ? 0x1 : 0x0))
  t122 = concat(extract<63:8>(v4903), (((v4908 == 1) ? 0x1 : 0x0) & 0x1))
  t123 = (v4921 ^ v4919)
  t124 = (v4923 * v4919)
  t125 = (v4934 >> 0x3c)
  t126 = (v4943 >> 0x20)
  t127 = (v4945 >> (zext<64>(extract<7:0>(v4936)) & 0x3f))
  t128 = (v4952 ^ v4930)
  t129 = (v4959 * v4919)
  t130 = (v4966 ^ v4769)
  t131 = concat(0x0, ((v4985 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v4992)
  t133 = zext<?>(v4995)
  t134 = (v3461 ^ v5016)
  t135 = (v5018 * v5016)
  t136 = (v5029 >> 0x3c)
  t137 = (v5038 >> 0x20)
  t138 = (v5040 >> (zext<64>(extract<7:0>(v5031)) & 0x3f))
  t139 = (v5047 ^ v5025)
  t140 = (v5054 * v5016)
  t141 = (v5061 ^ v4769)
  t142 = (v5072 - v4674)
  t143 = (v5074 - v4899)
  t144 = (v5090 + v5082)
  t145 = (v5102 ^ v5100)
  t146 = (v5104 * v5100)
  t147 = (v5115 >> 0x3c)
  t148 = (v5124 >> 0x20)
  t149 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
  t150 = (v5133 ^ v5111)
  t151 = (v5140 * v5100)
  t152 = (v5147 ^ v3122)
  t153 = (v5092 * v5003)
  t154 = (v4899 + v5158)
  t155 = (v5162 + v4674)
  t156 = (v5172 - v4674)
  t157 = (v5174 - v4899)
  t158 = (v5182 - v5158)
  t159 = (v5220 - v5164)
  t160 = (v5190 - v5230)
  t161 = (v5242 + v5234)
  t162 = (v5164 + v3422)
  t163 = (v5252 + v5230)
  t164 = (v5268 + v5260)
  t165 = (v5244 * v5278)
  t166 = (v5270 + v5280)
  t167 = (v5371 - v5363)
  t168 = (v5373 + v5349)
  t169 = (v5440 | v5207)
  t170 = (v5449 | v5278)
  t171 = (v5458 | v5442)
  t172 = (v5442 | v5456)
  t173 = (v5483 - v5434)
  t174 = (v5491 * v5474)
  t175 = (v5521 + v5499)
  t176 = (v5563 - v5565)
  t177 = (v5567 * v5575)
  t178 = (v5582 + v5565)
  t179 = (v5618 & v5628)
  t180 = (v5607 >> 0x29)
  t181 = zext<?>(v5662)
  t182 = zext<?>(v5678)
  t183 = zext<?>(v5702)
  t184 = (v5703 << 0x29)
  t185 = (v5738 - v5731)
  t186 = (v5740 * v5575)
  t187 = (v5748 + v5731)
  t188 = (v5775 * v5575)
  t189 = (v4635 - v5806)
  t190 = (v5816 + v5808)
  t191 = (v5065 - v5832)
  t192 = (v5842 + v5834)
  t193 = (v5844 * v5438)
  t194 = (v5832 + v5856)
  t195 = (v5858 + v5852)
  t196 = (v5868 - v5860)
  t197 = (v5151 - v5832)
  t198 = (v5878 - v5852)
  t199 = (v5892 - v5888)
  t200 = (v5908 + v5900)
  t201 = (v5918 + v5856)
  t202 = (v5930 + v5852)
  t203 = (v5938 + v5888)
  t204 = (v5954 + v5946)
  t205 = (v5910 * v5964)
  t206 = (v5956 + v5966)
  t207 = (v6010 * v6012)
  t208 = (v6018 * v6012)
  t209 = (v6024 + v6020)
  t210 = (v6020 - v6034)
  t211 = (v6046 + v6038)
  t212 = (v6068 + v6060)
  t213 = (v6060 - v6078)
  t214 = (v6090 + v6082)
  t215 = (v6092 * v5438)
  t216 = (v6082 - v6100)
  t217 = (v6112 + v6104)
  t218 = (v6104 - v6122)
  t219 = (v6134 + v6126)
  t220 = (v6136 * v5964)
  t221 = (v6014 + v2835)
  t222 = (v6148 + v6034)
  t223 = (v6164 + v6078)
  t224 = (v6172 + v6100)
  t225 = (v6180 + v6122)
  t226 = (v6188 + v6144)
  t227 = (v6204 + v6196)
  t228 = (v6206 + v5284)
  t229 = zext<?>(v6352)
  t230 = zext<?>(v6355)
  t231 = zext<?>(v6363)
  t232 = (v6373 ^ v6371)
  t233 = (v6377 * v6371)
  t234 = (v6388 >> 0x3c)
  t235 = (v6397 >> 0x20)
  t236 = (v6399 >> (zext<64>(extract<7:0>(v6390)) & 0x3f))
  t237 = (v6415 ^ v6413)
  t238 = (v6419 * v6413)
  t239 = (v6430 >> 0x3c)
  t240 = (v6439 >> 0x20)
  t241 = (v6441 >> (zext<64>(extract<7:0>(v6432)) & 0x3f))
  t242 = (v6406 ^ v6384)
  t243 = (v6455 * v6371)
  t244 = (v6448 ^ v6426)
  t245 = (v6466 * v6413)
  t246 = (v6475 ^ v6462)
  t247 = concat(0x0, ((v6509 == 1) ? 0x1 : 0x0))
  t248 = (v6515 ^ v6513)
  t249 = (v6528 * v6513)
  t250 = (v6539 >> 0x3c)
  t251 = (v6548 >> 0x20)
  t252 = (v6550 >> (zext<64>(extract<7:0>(v6541)) & 0x3f))
  t253 = (v6557 ^ v6535)
  t254 = (v6564 * v6513)
  t255 = (v6571 ^ v6462)
  t256 = concat(0x0, ((v6608 == 1) ? 0x1 : 0x0))
  t257 = (v6614 ^ v6612)
  t258 = (v6616 * v6612)
  t259 = (v6627 >> 0x3c)
  t260 = (v6636 >> 0x20)
  t261 = (v6638 >> (zext<64>(extract<7:0>(v6629)) & 0x3f))
  t262 = zext<?>(v6652)
  t263 = (v6645 ^ v6623)
  t264 = (v6667 * v6612)
  t265 = (v6674 ^ v6462)
  t266 = concat(0x0, ((v6693 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v6708)
  t268 = (v6344 * v6709)
  t269 = (v6716 + v6479)
  t270 = (v6764 + v6756)
  t271 = (v6756 + v2057)
  t272 = (v6845 + v6826)
  t273 = (v7153 * v6709)
  t274 = (v7183 + v7161)
  t275 = (v7370 * v6709)
  t276 = (v7412 + v7378)
  t277 = (v7471 & v7467)
  t278 = (v7509 >> 0x1a)
  t279 = (v7511 & v7467)
  t280 = (v7469 >> 0x34)
  t281 = (v7659 & v7657)
  t282 = (v7643 & v7657)
  t283 = (v7686 >> 0x27)
  t284 = (v7688 >> 0x26)
  t285 = zext<?>(v7837)
  t286 = (v7645 & v7854)
  t287 = (v7871 << 0x27)
  t288 = (v7879 | v7856)
  t289 = (v7914 - v7886)
  t290 = (v7906 + v7916)
  t291 = (v7953 + v7916)
  t292 = (v7960 - v7947)
  t293 = (v7976 + v7968)
  t294 = (v7988 + v7916)
  t295 = (v7995 - v7947)
  t296 = (v7947 + v7924)
  t297 = (v8011 + v8019)
  t298 = (v8003 - v8019)
  t299 = (v8039 + v8031)
  t300 = (v8065 ^ v8061)
  t301 = (v8067 * v8061)
  t302 = (v8078 >> 0x3c)
  t303 = (v8087 >> 0x20)
  t304 = (v8089 >> (zext<64>(extract<7:0>(v8080)) & 0x3f))
  t305 = (v8105 ^ v8103)
  t306 = (v8109 * v8103)
  t307 = (v8120 >> 0x3c)
  t308 = (v8129 >> 0x20)
  t309 = (v8131 >> (zext<64>(extract<7:0>(v8122)) & 0x3f))
  t310 = (v8096 ^ v8074)
  t311 = (v8145 * v8061)
  t312 = (v8138 ^ v8116)
  t313 = (v8156 * v8103)
  t314 = (v8169 ^ v8167)
  t315 = (v8171 * v8167)
  t316 = (v8182 >> 0x3c)
  t317 = (v8191 >> 0x20)
  t318 = (v8193 >> (zext<64>(extract<7:0>(v8184)) & 0x3f))
  t319 = (v8200 ^ v8178)
  t320 = (v8207 * v8167)
  t321 = (v8214 ^ v8163)
  t322 = (v8227 ^ v8225)
  t323 = (v8229 * v8225)
  t324 = (v8240 >> 0x3c)
  t325 = (v8249 >> 0x20)
  t326 = (v8251 >> (zext<64>(extract<7:0>(v8242)) & 0x3f))
  t327 = (v8265 ^ v8218)
  t328 = (v8258 ^ v8236)
  t329 = (v8274 * v8225)
  t330 = (v8281 ^ v8163)
  t331 = (v8292 ^ v8285)
  t332 = (v8152 ^ v8163)
  t333 = (v8319 + v8301)
  t334 = (v8294 | v8267)
  t335 = concat(0x0, ((v8341 == 1) ? 0x1 : 0x0))
  t336 = (v8347 ^ v8345)
  t337 = (v8349 * v8345)
  t338 = (v8360 >> 0x3c)
  t339 = (v8369 >> 0x20)
  t340 = (v8371 >> (zext<64>(extract<7:0>(v8362)) & 0x3f))
  t341 = (v8378 ^ v8356)
  t342 = (v8385 * v8345)
  t343 = (v8392 ^ v8163)
  t344 = concat(0x0, ((v8418 == 1) ? 0x1 : 0x0))
  t345 = zext<?>(v8466)
  t346 = (v8321 * v8474)
  t347 = (v8660 - v8636)
  t348 = (v8670 + v8636)
  t349 = (v8884 - v8876)
  t350 = (v8894 + v8886)
  t351 = (v8918 * v6892)
  t352 = (v8926 ^ v8924)
  t353 = (v8930 * v8924)
  t354 = (v8941 >> 0x3c)
  t355 = (v8950 >> 0x20)
  t356 = (v8952 >> (zext<64>(extract<7:0>(v8943)) & 0x3f))
  t357 = (v8968 ^ v8966)
  t358 = (v8970 * v8966)
  t359 = (v8981 >> 0x3c)
  t360 = (v8990 >> 0x20)
  t361 = (v8992 >> (zext<64>(extract<7:0>(v8983)) & 0x3f))
  t362 = (v8959 ^ v8937)
  t363 = (v9006 * v8924)
  t364 = (v8999 ^ v8977)
  t365 = (v9017 * v8966)
  t366 = (v9013 ^ v9024)
  t367 = (v9035 ^ v9028)
  t368 = (v9046 ^ v9044)
  t369 = (v9048 * v9044)
  t370 = (v9059 >> 0x3c)
  t371 = (v9068 >> 0x20)
  t372 = (v9070 >> (zext<64>(extract<7:0>(v9061)) & 0x3f))
  t373 = (v9077 ^ v9055)
  t374 = (v9084 * v9044)
  t375 = (v9091 ^ v9024)
  t376 = (v9102 ^ v9095)
  t377 = (v9113 ^ v9111)
  t378 = (v9126 * v9111)
  t379 = (v9137 >> 0x3c)
  t380 = (v9146 >> 0x20)
  t381 = (v9148 >> (zext<64>(extract<7:0>(v9139)) & 0x3f))
  t382 = (v9104 | v9037)
  t383 = (v9155 ^ v9133)
  t384 = (v9169 * v9111)
  t385 = (v9176 ^ v9024)
  t386 = (v9187 ^ v9180)
  t387 = (v9209 - v8908)
  t388 = (v9189 | v9162)
  t389 = concat(0x0, ((v9248 == 1) ? 0x1 : 0x0))
  t390 = (v9260 ^ v9258)
  t391 = (v9262 * v9258)
  t392 = (v9273 >> 0x3c)
  t393 = (v9282 >> 0x20)
  t394 = (v9284 >> (zext<64>(extract<7:0>(v9275)) & 0x3f))
  t395 = zext<?>(v9298)
  t396 = (v9291 ^ v9269)
  t397 = (v9319 * v9258)
  t398 = (v9326 ^ v9024)
  t399 = (v9348 - v8908)
  t400 = (v9350 - v9232)
  t401 = (v9406 + v9358)
  t402 = (v9408 * v9306)
  t403 = (v9232 + v9646)
  t404 = (v9663 + v8908)
  t405 = (v9673 - v9665)
  t406 = (v9727 ^ v9725)
  t407 = (v9729 * v9725)
  t408 = (v9740 >> 0x3c)
  t409 = (v9749 >> 0x20)
  t410 = (v9751 >> (zext<64>(extract<7:0>(v9742)) & 0x3f))
  t411 = (v9758 ^ v9736)
  t412 = (v9779 * v9725)
  t413 = (v9786 ^ v6462)
  t414 = (v9790 - v8908)
  t415 = (v9797 - v9232)
  t416 = (v9805 - v9646)
  t417 = (v9829 + v9821)
  t418 = (v9665 + v6866)
  t419 = (v9855 + v9847)
  t420 = (v9890 - v9888)
  t421 = (v9902 * v9892)
  t422 = (v9888 + v9904)
  t423 = -(v9908)
  t424 = (v9904 + v9922)
  t425 = (v9892 - v9926)
  t426 = (v8916 * v9888)
  t427 = (v9942 - v9926)
  t428 = (v9926 + v9888)
  t429 = -(v9975)
  t430 = (v10013 - v10009)
  t431 = (v9922 + v9908)
  t432 = (v9934 - v10021)
  t433 = (v10037 + v10021)
  t434 = (v10045 * v10067)
  t435 = (v10029 - v10085)
  t436 = (v10053 + v10085)
  t437 = (v10124 | v9900)
  t438 = (v10131 | v10061)
  t439 = (v10167 * v10158)
  t440 = (v10173 - v10169)
  t441 = (v10169 + v6736)
  t442 = (v10191 + v10183)
  t443 = (v10235 * v9888)
  t444 = concat(extract<63:8>(v10183), 0x0)
  t445 = concat(extract<63:8>(v10216), ((v9248 == 0) ? 0x1 : 0x0))
  t446 = concat(extract<63:8>(v10216), (((v9248 == 0) ? 0x1 : 0x0) & 0x3a))
  t447 = zext<?>(v10287)
  t448 = (v10237 * v10290)
  t449 = (v10297 + v8928)
  t450 = (v10158 * v6847)
  t451 = zext<?>(v10319)
  t452 = zext<?>(v10327)
  t453 = zext<?>(v10351)
  t454 = (v10366 >> 0x1c)
  t455 = zext<?>(v10393)
  t456 = zext<?>(v10396)
  t457 = concat(0x0, (((~(v10413) & ~(v10417)) == 1) ? 0x1 : 0x0))
  t458 = concat(0x0, (((~(v10430) & ~(v10434)) == 1) ? 0x1 : 0x0))
  t459 = zext<?>(v10438)
  t460 = zext<?>(v10449)
  t461 = zext<?>(v10457)
  t462 = zext<?>(v10466)
  t463 = zext<?>(v10475)
  t464 = (v10467 << 0x1c)
  t465 = (v10317 >> 0x38)
  t466 = concat(0x0, extract<7:0>(v10504))
  t467 = concat(0x0, (((~(v10522) & ~(v10526)) == 1) ? 0x1 : 0x0))
  t468 = zext<?>(v10530)
  t469 = concat(extract<63:8>(v10531), ((v10544 == 1) ? 0x1 : 0x0))
  t470 = concat(0x0, ((((~(v10413) & ~(v10417)) == 1) ? 0x1 : 0x0) & ((v10544 == 1) ? 0x1 : 0x0)))
  t471 = concat(0x0, (((((~(v10413) & ~(v10417)) == 1) ? 0x1 : 0x0) & ((v10544 == 1) ? 0x1 : 0x0)) | (((~(v10522) & ~(v10526)) == 1) ? 0x1 : 0x0)))
  t472 = concat(0x7fff001fee, (((~(v10564) & ~(v10568)) == 1) ? 0x1 : 0x0))
  t473 = zext<?>(v10624)
  t474 = zext<?>(v10633)
  t475 = concat(extract<63:8>(v10634), ((v10647 == 1) ? 0x1 : 0x0))
  t476 = concat(0x0, (extract<7:0>(v10504) + (((((~(v10413) & ~(v10417)) == 1) ? 0x1 : 0x0) & ((v10544 == 1) ? 0x1 : 0x0)) | (((~(v10522) & ~(v10526)) == 1) ? 0x1 : 0x0))))
  t477 = concat(0x0, ((((~(v10430) & ~(v10434)) == 1) ? 0x1 : 0x0) & ((v10647 == 1) ? 0x1 : 0x0)))
  t478 = concat(0x0, (((((~(v10430) & ~(v10434)) == 1) ? 0x1 : 0x0) & ((v10647 == 1) ? 0x1 : 0x0)) | (((~(v10564) & ~(v10568)) == 1) ? 0x1 : 0x0)))
  t479 = concat(0x0, ((((((~(v10430) & ~(v10434)) == 1) ? 0x1 : 0x0) & ((v10647 == 1) ? 0x1 : 0x0)) | (((~(v10564) & ~(v10568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10504)))
  t480 = concat(0x0, ((extract<7:0>(v10504) + (((((~(v10413) & ~(v10417)) == 1) ? 0x1 : 0x0) & ((v10544 == 1) ? 0x1 : 0x0)) | (((~(v10522) & ~(v10526)) == 1) ? 0x1 : 0x0))) - ((((((~(v10430) & ~(v10434)) == 1) ? 0x1 : 0x0) & ((v10647 == 1) ? 0x1 : 0x0)) | (((~(v10564) & ~(v10568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10504))))
  t481 = (v10697 & v10490)
  t482 = zext<?>(v10707)
  t483 = (v10708 << 0x38)
  t484 = (v10699 + v10717)
  t485 = (v10719 - v10309)
  t486 = (v10727 + v10710)
  t487 = (v10309 + v10753)
  t488 = -(v10790)
  t489 = (v10792 * v10138)
  t490 = (v10804 - v10790)
  t491 = (v10790 + v10800)
  t492 = (v10806 - v10800)
  t493 = (v10853 - v10751)
  t494 = (v10857 + v10865)
  t495 = (v10867 * v10869)
  t496 = (v10855 + v10871)
  t497 = (v10883 - v10875)
  t498 = (v10885 + v10865)
  t499 = (v10857 - v10871)
  t500 = (v10901 - v10897)
  t501 = (v10909 + v10865)
  t502 = (v10885 + v10925)
  t503 = (v10925 + v10909)
  t504 = (v10949 - v10897)
  t505 = (v10957 - v10871)
  t506 = (v10871 + v10753)
  t507 = (v10933 - v10897)
  t508 = (v10973 + v10897)
  t509 = (v10965 - v10999)
  t510 = (v10941 - v10999)
  t511 = (v11019 + v10999)
  t512 = (v11027 * v11043)
  t513 = (v11011 - v11045)
  t514 = (v11035 + v11045)
  t515 = (v11090 - v11088)
  t516 = (v11100 + v11092)
  t517 = (v11122 - v11114)
  t518 = (v11132 + v11124)
  t519 = (v11134 * v9299)
  t520 = (v11142 + v11114)
  t521 = (v11154 - v11146)
  t522 = (v11146 + v6866)
  t523 = (v11176 + v11168)
  t524 = (v11207 * v10869)
  t525 = (v11221 + v11217)
  t526 = (v11217 - v11231)
  t527 = (v11243 + v11235)
  t528 = (v11265 + v11257)
  t529 = (v11215 * v11279)
  t530 = (v11257 - v11275)
  t531 = (v11279 + v11285)
  t532 = (v11293 * v11043)
  t533 = (v11285 - v11301)
  t534 = (v11315 + v11313)
  t535 = (v11281 + v6257)
  t536 = (v11329 + v11231)
  t537 = (v11345 + v11275)
  t538 = (v11353 + v11301)
  t539 = (v11369 + v9869)
  t540 = (v11385 + v11377)
  t541 = (v11563 * v11561)
  t542 = (v11569 >> 0x20)
  t543 = (v11578 >> 0x3c)
  t544 = (v11571 >> (zext<64>(extract<7:0>(v11580)) & 0x3f))
  t545 = (v11565 ^ v11587)
  t546 = (v11602 * v11561)
  t547 = (v11609 ^ v11557)
  t548 = concat(v1087, v1085, v1083, v1081, v1079, v1077, v1075, v1073)
  t549 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t550 = (v11613 * v11649)
  t551 = (v11655 ^ v11651)
  t552 = concat(extract<63:8>(v11657), 0x0)
  t553 = concat(extract<63:8>(v11657), 0x8)
  t554 = extract<63:56>(v2048)
  t555 = extract<55:48>(v2048)
  t556 = extract<47:40>(v2048)
  t557 = extract<39:32>(v2048)
  t558 = extract<31:24>(v2048)
  t559 = extract<23:16>(v2048)
  t560 = extract<15:8>(v2048)
  t561 = extract<63:56>(v2050)
  t562 = extract<55:48>(v2050)
  t563 = extract<47:40>(v2050)
  t564 = extract<39:32>(v2050)
  t565 = extract<31:24>(v2050)
  t566 = extract<23:16>(v2050)
  t567 = extract<15:8>(v2050)
  t568 = extract<63:56>(v2054)
  t569 = extract<55:48>(v2054)
  t570 = extract<47:40>(v2054)
  t571 = extract<39:32>(v2054)
  t572 = extract<31:24>(v2054)
  t573 = extract<23:16>(v2054)
  t574 = extract<15:8>(v2054)
  t575 = extract<63:56>(v2058)
  t576 = extract<55:48>(v2058)
  t577 = extract<47:40>(v2058)
  t578 = extract<39:32>(v2058)
  t579 = extract<31:24>(v2058)
  t580 = extract<23:16>(v2058)
  t581 = extract<15:8>(v2058)
  t582 = extract<63:56>(v2056)
  t583 = extract<55:48>(v2056)
  t584 = extract<47:40>(v2056)
  t585 = extract<39:32>(v2056)
  t586 = extract<31:24>(v2056)
  t587 = extract<23:16>(v2056)
  t588 = extract<15:8>(v2056)
  t589 = extract<63:56>(v2051)
  t590 = extract<55:48>(v2051)
  t591 = extract<47:40>(v2051)
  t592 = extract<39:32>(v2051)
  t593 = extract<31:24>(v2051)
  t594 = extract<23:16>(v2051)
  t595 = extract<15:8>(v2051)
  t596 = extract<63:56>(v2053)
  t597 = extract<55:48>(v2053)
  t598 = extract<47:40>(v2053)
  t599 = extract<39:32>(v2053)
  t600 = extract<31:24>(v2053)
  t601 = extract<23:16>(v2053)
  t602 = extract<15:8>(v2053)
  t603 = extract<63:56>(v2055)
  t604 = extract<55:48>(v2055)
  t605 = extract<47:40>(v2055)
  t606 = extract<39:32>(v2055)
  t607 = extract<31:24>(v2055)
  t608 = extract<23:16>(v2055)
  t609 = extract<15:8>(v2055)
  t610 = extract<63:56>(v2057)
  t611 = extract<55:48>(v2057)
  t612 = extract<47:40>(v2057)
  t613 = extract<39:32>(v2057)
  t614 = extract<31:24>(v2057)
  t615 = extract<23:16>(v2057)
  t616 = extract<15:8>(v2057)
  t617 = extract<63:56>(v2403)
  t618 = extract<55:48>(v2403)
  t619 = extract<47:40>(v2403)
  t620 = extract<39:32>(v2403)
  t621 = extract<31:24>(v2403)
  t622 = extract<23:16>(v2403)
  t623 = extract<15:8>(v2403)
  t624 = extract<63:56>(v2059)
  t625 = extract<55:48>(v2059)
  t626 = extract<47:40>(v2059)
  t627 = extract<39:32>(v2059)
  t628 = extract<31:24>(v2059)
  t629 = extract<23:16>(v2059)
  t630 = extract<15:8>(v2059)
  t631 = extract<63:56>(v2049)
  t632 = extract<55:48>(v2049)
  t633 = extract<47:40>(v2049)
  t634 = extract<39:32>(v2049)
  t635 = extract<31:24>(v2049)
  t636 = extract<23:16>(v2049)
  t637 = extract<15:8>(v2049)
  t638 = extract<63:56>(v3026)
  t639 = extract<55:48>(v3026)
  t640 = extract<47:40>(v3026)
  t641 = extract<39:32>(v3026)
  t642 = extract<31:24>(v3026)
  t643 = extract<23:16>(v3026)
  t644 = extract<15:8>(v3026)
  t645 = extract<63:56>(v3122)
  t646 = extract<55:48>(v3122)
  t647 = extract<47:40>(v3122)
  t648 = extract<39:32>(v3122)
  t649 = extract<31:24>(v3122)
  t650 = extract<23:16>(v3122)
  t651 = extract<15:8>(v3122)
  t652 = (v3309 - v3316)
  t653 = (((v3236 == 1) ? 0x1 : 0x0) & 0x1)
  t654 = zext<?>(v3330)
  t655 = (extract<31:0>(v3328) & v3331)
  t656 = extract<63:56>(v3335)
  t657 = extract<55:48>(v3335)
  t658 = extract<47:40>(v3335)
  t659 = extract<39:32>(v3335)
  t660 = extract<31:24>(v3334)
  t661 = extract<23:16>(v3334)
  t662 = extract<15:8>(v3334)
  t663 = extract<63:56>(v3407)
  t664 = extract<55:48>(v3407)
  t665 = extract<47:40>(v3407)
  t666 = extract<39:32>(v3407)
  t667 = extract<31:24>(v3407)
  t668 = extract<23:16>(v3407)
  t669 = extract<15:8>(v3407)
  t670 = extract<63:56>(v3435)
  t671 = extract<55:48>(v3435)
  t672 = extract<47:40>(v3435)
  t673 = extract<39:32>(v3435)
  t674 = extract<31:24>(v3435)
  t675 = extract<23:16>(v3435)
  t676 = extract<15:8>(v3435)
  t677 = extract<63:56>(v3448)
  t678 = extract<55:48>(v3448)
  t679 = extract<47:40>(v3448)
  t680 = extract<39:32>(v3448)
  t681 = extract<31:24>(v3448)
  t682 = extract<23:16>(v3448)
  t683 = extract<15:8>(v3448)
  t684 = extract<63:56>(v3465)
  t685 = extract<55:48>(v3465)
  t686 = extract<47:40>(v3465)
  t687 = extract<39:32>(v3465)
  t688 = extract<31:24>(v3465)
  t689 = extract<23:16>(v3465)
  t690 = extract<15:8>(v3465)
  t691 = extract<63:56>(v3478)
  t692 = extract<55:48>(v3478)
  t693 = extract<47:40>(v3478)
  t694 = extract<39:32>(v3478)
  t695 = extract<31:24>(v3478)
  t696 = extract<23:16>(v3478)
  t697 = extract<15:8>(v3478)
  t698 = extract<63:56>(v3491)
  t699 = extract<55:48>(v3491)
  t700 = extract<47:40>(v3491)
  t701 = extract<39:32>(v3491)
  t702 = extract<31:24>(v3491)
  t703 = extract<23:16>(v3491)
  t704 = extract<15:8>(v3491)
  t705 = extract<63:56>(v4105)
  t706 = extract<55:48>(v4105)
  t707 = extract<47:40>(v4105)
  t708 = extract<39:32>(v4105)
  t709 = extract<31:24>(v4105)
  t710 = extract<23:16>(v4105)
  t711 = extract<15:8>(v4105)
  t712 = (v4200 - v4207)
  t713 = (extract<31:0>(v4219) & extract<31:0>(v4147))
  t714 = extract<63:56>(v4222)
  t715 = extract<55:48>(v4222)
  t716 = extract<47:40>(v4222)
  t717 = extract<39:32>(v4222)
  t718 = extract<31:24>(v4221)
  t719 = extract<23:16>(v4221)
  t720 = extract<15:8>(v4221)
  t721 = (v4970 - v4977)
  t722 = (((v4908 == 1) ? 0x1 : 0x0) & 0x1)
  t723 = zext<?>(v4991)
  t724 = (extract<31:0>(v4989) & v4992)
  t725 = extract<63:56>(v4996)
  t726 = extract<55:48>(v4996)
  t727 = extract<47:40>(v4996)
  t728 = extract<39:32>(v4996)
  t729 = extract<31:24>(v4995)
  t730 = extract<23:16>(v4995)
  t731 = extract<15:8>(v4995)
  t732 = extract<63:56>(v5284)
  t733 = extract<55:48>(v5284)
  t734 = extract<47:40>(v5284)
  t735 = extract<39:32>(v5284)
  t736 = extract<31:24>(v5284)
  t737 = extract<23:16>(v5284)
  t738 = extract<15:8>(v5284)
  t739 = extract<63:56>(v5539)
  t740 = extract<55:48>(v5539)
  t741 = extract<47:40>(v5539)
  t742 = extract<39:32>(v5539)
  t743 = extract<31:24>(v5539)
  t744 = extract<23:16>(v5539)
  t745 = extract<15:8>(v5539)
  t746 = extract<63:56>(v5529)
  t747 = extract<55:48>(v5529)
  t748 = extract<47:40>(v5529)
  t749 = extract<39:32>(v5529)
  t750 = extract<31:24>(v5529)
  t751 = extract<23:16>(v5529)
  t752 = extract<15:8>(v5529)
  t753 = extract<63:56>(v5586)
  t754 = extract<55:48>(v5586)
  t755 = extract<47:40>(v5586)
  t756 = extract<39:32>(v5586)
  t757 = extract<31:24>(v5586)
  t758 = extract<23:16>(v5586)
  t759 = extract<15:8>(v5586)
  t760 = extract<31:0>(v5653)
  t761 = (extract<31:0>(v5653) + zext<?>(v5672))
  t762 = (v5678 - (v5662 + zext<?>(v5696)))
  t763 = extract<63:56>(v5711)
  t764 = extract<55:48>(v5711)
  t765 = extract<47:40>(v5711)
  t766 = extract<39:32>(v5711)
  t767 = extract<31:24>(v5711)
  t768 = extract<23:16>(v5711)
  t769 = extract<15:8>(v5711)
  t770 = extract<63:56>(v5752)
  t771 = extract<55:48>(v5752)
  t772 = extract<47:40>(v5752)
  t773 = extract<39:32>(v5752)
  t774 = extract<31:24>(v5752)
  t775 = extract<23:16>(v5752)
  t776 = extract<15:8>(v5752)
  t777 = extract<63:56>(v5787)
  t778 = extract<55:48>(v5787)
  t779 = extract<47:40>(v5787)
  t780 = extract<39:32>(v5787)
  t781 = extract<31:24>(v5787)
  t782 = extract<23:16>(v5787)
  t783 = extract<15:8>(v5787)
  t784 = extract<63:56>(v5970)
  t785 = extract<55:48>(v5970)
  t786 = extract<47:40>(v5970)
  t787 = extract<39:32>(v5970)
  t788 = extract<31:24>(v5970)
  t789 = extract<23:16>(v5970)
  t790 = extract<15:8>(v5970)
  t791 = extract<63:56>(v6230)
  t792 = extract<55:48>(v6230)
  t793 = extract<47:40>(v6230)
  t794 = extract<39:32>(v6230)
  t795 = extract<31:24>(v6230)
  t796 = extract<23:16>(v6230)
  t797 = extract<15:8>(v6230)
  t798 = extract<63:56>(v6291)
  t799 = extract<55:48>(v6291)
  t800 = extract<47:40>(v6291)
  t801 = extract<39:32>(v6291)
  t802 = extract<31:24>(v6291)
  t803 = extract<23:16>(v6291)
  t804 = extract<15:8>(v6291)
  t805 = extract<31:0>(v6291)
  t806 = (v6352 >> 0x1)
  t807 = (v6355 & 0x7f)
  t808 = (v6487 - v6494)
  t809 = extract<63:56>(v6417)
  t810 = extract<55:48>(v6417)
  t811 = extract<47:40>(v6417)
  t812 = extract<39:32>(v6417)
  t813 = extract<31:24>(v6363)
  t814 = extract<23:16>(v6363)
  t815 = extract<15:8>(v6363)
  t816 = extract<63:56>(v6462)
  t817 = extract<55:48>(v6462)
  t818 = extract<47:40>(v6462)
  t819 = extract<39:32>(v6462)
  t820 = extract<31:24>(v6462)
  t821 = extract<23:16>(v6462)
  t822 = extract<15:8>(v6462)
  t823 = (v6586 - v6593)
  t824 = (extract<31:0>(v6610) & extract<31:0>(v6511))
  t825 = extract<31:24>(v6652)
  t826 = extract<23:16>(v6652)
  t827 = extract<15:8>(v6652)
  t828 = (v6678 - v6685)
  t829 = ((v6693 == 1) ? 0x1 : 0x0)
  t830 = extract<31:0>(v6697)
  t831 = (v6652 & extract<31:0>(v6697))
  t832 = extract<63:56>(v6766)
  t833 = extract<55:48>(v6766)
  t834 = extract<47:40>(v6766)
  t835 = extract<39:32>(v6766)
  t836 = extract<31:24>(v6766)
  t837 = extract<23:16>(v6766)
  t838 = extract<15:8>(v6766)
  t839 = extract<63:56>(v6785)
  t840 = extract<55:48>(v6785)
  t841 = extract<47:40>(v6785)
  t842 = extract<39:32>(v6785)
  t843 = extract<31:24>(v6785)
  t844 = extract<23:16>(v6785)
  t845 = extract<15:8>(v6785)
  t846 = extract<63:56>(v6847)
  t847 = extract<55:48>(v6847)
  t848 = extract<47:40>(v6847)
  t849 = extract<39:32>(v6847)
  t850 = extract<31:24>(v6847)
  t851 = extract<23:16>(v6847)
  t852 = extract<15:8>(v6847)
  t853 = extract<63:56>(v6866)
  t854 = extract<55:48>(v6866)
  t855 = extract<47:40>(v6866)
  t856 = extract<39:32>(v6866)
  t857 = extract<31:24>(v6866)
  t858 = extract<23:16>(v6866)
  t859 = extract<15:8>(v6866)
  t860 = extract<63:56>(v6879)
  t861 = extract<55:48>(v6879)
  t862 = extract<47:40>(v6879)
  t863 = extract<39:32>(v6879)
  t864 = extract<31:24>(v6879)
  t865 = extract<23:16>(v6879)
  t866 = extract<15:8>(v6879)
  t867 = extract<63:56>(v6892)
  t868 = extract<55:48>(v6892)
  t869 = extract<47:40>(v6892)
  t870 = extract<39:32>(v6892)
  t871 = extract<31:24>(v6892)
  t872 = extract<23:16>(v6892)
  t873 = extract<15:8>(v6892)
  t874 = extract<63:56>(v6905)
  t875 = extract<55:48>(v6905)
  t876 = extract<47:40>(v6905)
  t877 = extract<39:32>(v6905)
  t878 = extract<31:24>(v6905)
  t879 = extract<23:16>(v6905)
  t880 = extract<15:8>(v6905)
  t881 = extract<63:56>(v6918)
  t882 = extract<55:48>(v6918)
  t883 = extract<47:40>(v6918)
  t884 = extract<39:32>(v6918)
  t885 = extract<31:24>(v6918)
  t886 = extract<23:16>(v6918)
  t887 = extract<15:8>(v6918)
  t888 = extract<63:56>(v6946)
  t889 = extract<55:48>(v6946)
  t890 = extract<47:40>(v6946)
  t891 = extract<39:32>(v6946)
  t892 = extract<31:24>(v6946)
  t893 = extract<23:16>(v6946)
  t894 = extract<15:8>(v6946)
  t895 = extract<63:56>(v6959)
  t896 = extract<55:48>(v6959)
  t897 = extract<47:40>(v6959)
  t898 = extract<39:32>(v6959)
  t899 = extract<31:24>(v6959)
  t900 = extract<23:16>(v6959)
  t901 = extract<15:8>(v6959)
  t902 = extract<63:56>(v6972)
  t903 = extract<55:48>(v6972)
  t904 = extract<47:40>(v6972)
  t905 = extract<39:32>(v6972)
  t906 = extract<31:24>(v6972)
  t907 = extract<23:16>(v6972)
  t908 = extract<15:8>(v6972)
  t909 = extract<63:56>(v7661)
  t910 = extract<55:48>(v7661)
  t911 = extract<47:40>(v7661)
  t912 = extract<39:32>(v7661)
  t913 = extract<31:24>(v7661)
  t914 = extract<23:16>(v7661)
  t915 = extract<15:8>(v7661)
  t916 = (v7679 - v7661)
  t917 = (extract<31:0>(v7690) + zext<?>(v7831))
  t918 = extract<63:56>(v7886)
  t919 = extract<55:48>(v7886)
  t920 = extract<47:40>(v7886)
  t921 = extract<39:32>(v7886)
  t922 = extract<31:24>(v7886)
  t923 = extract<23:16>(v7886)
  t924 = extract<15:8>(v7886)
  t925 = extract<63:56>(v8301)
  t926 = extract<55:48>(v8301)
  t927 = extract<47:40>(v8301)
  t928 = extract<39:32>(v8301)
  t929 = extract<31:24>(v8301)
  t930 = extract<23:16>(v8301)
  t931 = extract<15:8>(v8301)
  t932 = (v8396 - v8403)
  t933 = (extract<31:0>(v8422) & extract<31:0>(v8343))
  t934 = extract<63:56>(v8467)
  t935 = extract<55:48>(v8467)
  t936 = extract<47:40>(v8467)
  t937 = extract<39:32>(v8467)
  t938 = extract<31:24>(v8466)
  t939 = extract<23:16>(v8466)
  t940 = extract<15:8>(v8466)
  t941 = extract<63:56>(v8053)
  t942 = extract<55:48>(v8053)
  t943 = extract<47:40>(v8053)
  t944 = extract<39:32>(v8053)
  t945 = extract<31:24>(v8053)
  t946 = extract<23:16>(v8053)
  t947 = extract<15:8>(v8053)
  t948 = extract<63:56>(v8928)
  t949 = extract<55:48>(v8928)
  t950 = extract<47:40>(v8928)
  t951 = extract<39:32>(v8928)
  t952 = extract<31:24>(v8928)
  t953 = extract<23:16>(v8928)
  t954 = extract<15:8>(v8928)
  t955 = ((v9248 == 0) ? 0x1 : 0x0)
  t956 = (extract<31:0>(v9252) & 0x1)
  t957 = extract<63:56>(v9299)
  t958 = extract<55:48>(v9299)
  t959 = extract<47:40>(v9299)
  t960 = extract<39:32>(v9299)
  t961 = extract<31:24>(v9298)
  t962 = extract<23:16>(v9298)
  t963 = extract<15:8>(v9298)
  t964 = extract<63:56>(v9330)
  t965 = extract<55:48>(v9330)
  t966 = extract<47:40>(v9330)
  t967 = extract<39:32>(v9330)
  t968 = extract<31:24>(v9330)
  t969 = extract<23:16>(v9330)
  t970 = extract<15:8>(v9330)
  t971 = extract<63:56>(v9869)
  t972 = extract<55:48>(v9869)
  t973 = extract<47:40>(v9869)
  t974 = extract<39:32>(v9869)
  t975 = extract<31:24>(v9869)
  t976 = extract<23:16>(v9869)
  t977 = extract<15:8>(v9869)
  t978 = extract<63:56>(v10067)
  t979 = extract<55:48>(v10067)
  t980 = extract<47:40>(v10067)
  t981 = extract<39:32>(v10067)
  t982 = extract<63:56>(v10138)
  t983 = extract<55:48>(v10138)
  t984 = extract<47:40>(v10138)
  t985 = extract<39:32>(v10138)
  t986 = extract<31:24>(v10138)
  t987 = extract<23:16>(v10138)
  t988 = extract<15:8>(v10138)
  t989 = extract<63:56>(v10216)
  t990 = extract<55:48>(v10216)
  t991 = extract<47:40>(v10216)
  t992 = extract<39:32>(v10216)
  t993 = extract<31:24>(v10216)
  t994 = extract<23:16>(v10216)
  t995 = extract<15:8>(v10216)
  t996 = (((v9248 == 0) ? 0x1 : 0x0) & 0x3a)
  t997 = zext<?>(v10286)
  t998 = extract<31:0>(v10317)
  t999 = (v10327 & 0xfffffff)
  t1000 = extract<31:0>(v10368)
  t1001 = -(v10351)
  t1002 = (v10393 + extract<31:0>(v10419))
  t1003 = (v10438 & 0xfffffff)
  t1004 = (v10438 - v10396)
  t1005 = (v10457 - extract<31:0>(v10436))
  t1006 = (0xfffffff & v10466)
  t1007 = -(v10449)
  t1008 = (extract<31:0>(v10368) + extract<31:0>(v10419))
  t1009 = (v10530 & 0xfffffff)
  t1010 = (v10475 - v10449)
  t1011 = extract<63:56>(v10572)
  t1012 = extract<55:48>(v10572)
  t1013 = extract<47:40>(v10572)
  t1014 = extract<39:32>(v10572)
  t1015 = extract<31:24>(v10572)
  t1016 = extract<23:16>(v10572)
  t1017 = extract<15:8>(v10572)
  t1018 = extract<63:56>(v10109)
  t1019 = extract<55:48>(v10109)
  t1020 = extract<47:40>(v10109)
  t1021 = extract<39:32>(v10109)
  t1022 = extract<31:24>(v10109)
  t1023 = extract<23:16>(v10109)
  t1024 = extract<15:8>(v10109)
  t1025 = extract<63:56>(v10596)
  t1026 = extract<55:48>(v10596)
  t1027 = extract<47:40>(v10596)
  t1028 = extract<39:32>(v10596)
  t1029 = extract<31:24>(v10596)
  t1030 = extract<23:16>(v10596)
  t1031 = extract<15:8>(v10596)
  t1032 = extract<63:56>(v10301)
  t1033 = extract<55:48>(v10301)
  t1034 = extract<47:40>(v10301)
  t1035 = extract<39:32>(v10301)
  t1036 = extract<31:24>(v10301)
  t1037 = extract<23:16>(v10301)
  t1038 = extract<15:8>(v10301)
  t1039 = (v10396 + extract<31:0>(v10436))
  t1040 = -(v10624)
  t1041 = (v10633 & 0xfffffff)
  t1042 = ((extract<7:0>(v10504) + (((((~(v10413) & ~(v10417)) == 1) ? 0x1 : 0x0) & ((v10544 == 1) ? 0x1 : 0x0)) | (((~(v10522) & ~(v10526)) == 1) ? 0x1 : 0x0))) - ((((((~(v10430) & ~(v10434)) == 1) ? 0x1 : 0x0) & ((v10647 == 1) ? 0x1 : 0x0)) | (((~(v10564) & ~(v10568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10504)))
  t1043 = zext<?>(v10706)
  t1044 = extract<63:56>(v10769)
  t1045 = extract<55:48>(v10769)
  t1046 = extract<47:40>(v10769)
  t1047 = extract<39:32>(v10769)
  t1048 = extract<31:24>(v10769)
  t1049 = extract<23:16>(v10769)
  t1050 = extract<15:8>(v10769)
  t1051 = extract<63:56>(v10834)
  t1052 = extract<55:48>(v10834)
  t1053 = extract<47:40>(v10834)
  t1054 = extract<39:32>(v10834)
  t1055 = extract<31:24>(v10834)
  t1056 = extract<23:16>(v10834)
  t1057 = extract<15:8>(v10834)
  t1058 = extract<63:56>(v11069)
  t1059 = extract<55:48>(v11069)
  t1060 = extract<47:40>(v11069)
  t1061 = extract<39:32>(v11069)
  t1062 = extract<31:24>(v11069)
  t1063 = extract<23:16>(v11069)
  t1064 = extract<15:8>(v11069)
  t1065 = extract<63:56>(v11186)
  t1066 = extract<55:48>(v11186)
  t1067 = extract<47:40>(v11186)
  t1068 = extract<39:32>(v11186)
  t1069 = extract<31:24>(v11186)
  t1070 = extract<23:16>(v11186)
  t1071 = extract<15:8>(v11186)
  t1072 = extract<63:56>(v11435)
  t1073 = extract<55:48>(v11435)
  t1074 = extract<47:40>(v11435)
  t1075 = extract<39:32>(v11435)
  t1076 = extract<31:24>(v11435)
  t1077 = extract<23:16>(v11435)
  t1078 = extract<15:8>(v11435)
  t1079 = extract<63:56>(v11443)
  t1080 = extract<55:48>(v11443)
  t1081 = extract<47:40>(v11443)
  t1082 = extract<39:32>(v11443)
  t1083 = extract<31:24>(v11443)
  t1084 = extract<23:16>(v11443)
  t1085 = extract<15:8>(v11443)
  t1086 = extract<63:56>(v11475)
  t1087 = extract<55:48>(v11475)
  t1088 = extract<47:40>(v11475)
  t1089 = extract<39:32>(v11475)
  t1090 = extract<31:24>(v11475)
  t1091 = extract<23:16>(v11475)
  t1092 = extract<15:8>(v11475)
  t1093 = extract<63:56>(v11473)
  t1094 = extract<55:48>(v11473)
  t1095 = extract<47:40>(v11473)
  t1096 = extract<39:32>(v11473)
  t1097 = extract<31:24>(v11473)
  t1098 = extract<23:16>(v11473)
  t1099 = extract<15:8>(v11473)
  t1100 = (v11657 - 0x40)
  t1101 = (v11657 - 0x320)
  t1102 = extract<63:56>(v11684)
  t1103 = extract<55:48>(v11684)
  t1104 = extract<47:40>(v11684)
  t1105 = extract<39:32>(v11684)
  t1106 = extract<31:24>(v11684)
  t1107 = extract<23:16>(v11684)
  t1108 = extract<15:8>(v11684)
  t1109 = extract<63:56>(v11657)
  t1110 = extract<55:48>(v11657)
  t1111 = extract<47:40>(v11657)
  t1112 = extract<39:32>(v11657)
  t1113 = extract<31:24>(v11657)
  t1114 = extract<23:16>(v11657)
  t1115 = extract<15:8>(v11657)
  t1116 = extract<63:56>(v11664)
  t1117 = extract<55:48>(v11664)
  t1118 = extract<47:40>(v11664)
  t1119 = extract<39:32>(v11664)
  t1120 = extract<31:24>(v11664)
  t1121 = extract<23:16>(v11664)
  t1122 = extract<15:8>(v11664)
  t1123 = extract<63:56>(v11694)
  t1124 = extract<55:48>(v11694)
  t1125 = extract<47:40>(v11694)
  t1126 = extract<39:32>(v11694)
  t1127 = extract<31:24>(v11694)
  t1128 = extract<23:16>(v11694)
  t1129 = extract<15:8>(v11694)
  t1130 = extract<63:56>(v11681)
  t1131 = extract<55:48>(v11681)
  t1132 = extract<47:40>(v11681)
  t1133 = extract<39:32>(v11681)
  t1134 = extract<31:24>(v11681)
  t1135 = extract<23:16>(v11681)
  t1136 = extract<15:8>(v11681)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a8995f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410bc957: mov rbp, rsp
    rbp = v2770;

    // 0x1410bc961: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1410bc988: mov r8, rdx
    r8 = v2820;

    // 0x1410bc98f: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1410bc9c1: mov rdx, rcx
    rdx = v2792;

    // 0x1410bc9cf: or r13, r8
    r13 = v2822;

    // 0x1410bc9d2: mov r8, r13
    r8 = v2910;

    // 0x1410bc9e0: mov r10, r13
    r10 = v2930;

    // 0x1410bc9e6: mov rax, r10
    rax = v2934;

    // 0x1410bc9f9: imul rcx, r8
    rcx = v2954;

    // 0x1410bca25: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1410bca3b: mov rbx, rcx
    rbx = v3018;

    // 0x1410bca3e: mov r9, rcx
    r9 = v3018;

    // 0x1410bca41: xor rbx, r8
    rbx = t1;

    // 0x1410bca44: imul rbx, r8
    rbx = t2;

    // 0x1410bca48: mov rcx, rbx
    rcx = v3035;

    // 0x1410bca4b: shr rcx, 0x3c
    rcx = t3;

    // 0x1410bca4f: mov rdi, rbx
    rdi = v3035;

    // 0x1410bca52: shr rdi, 0x20
    rdi = t4;

    // 0x1410bca56: shr rdi, cl
    rdi = t5;

    // 0x1410bca59: xor rdi, rbx
    rdi = t6;

    // 0x1410bca5c: imul rdi, r8
    rdi = t7;

    // 0x1410bca6a: mov rbx, r9
    rbx = v3026;

    // 0x1410bca6d: xor rbx, r8
    rbx = t8;

    // 0x1410bca70: imul rbx, r8
    rbx = t9;

    // 0x1410bca74: mov rcx, rbx
    rcx = v3086;

    // 0x1410bca77: shr rcx, 0x3c
    rcx = t10;

    // 0x1410bca7b: mov r11, rbx
    r11 = v3086;

    // 0x1410bca7e: shr r11, 0x20
    r11 = t11;

    // 0x1410bca82: shr r11, cl
    r11 = t12;

    // 0x1410bca85: xor r11, rbx
    r11 = t13;

    // 0x1410bca88: imul r11, r8
    r11 = t14;

    // 0x1410bca8c: xor rdi, r11
    rdi = t15;

    // 0x1410bca99: mov rbx, r9
    rbx = v3026;

    // 0x1410bcaa0: xor rbx, r8
    rbx = t16;

    // 0x1410bcaa3: imul rbx, r8
    rbx = t17;

    // 0x1410bcaa7: mov rcx, rbx
    rcx = v3155;

    // 0x1410bcaaa: shr rcx, 0x3c
    rcx = t18;

    // 0x1410bcaae: mov r14, rbx
    r14 = v3155;

    // 0x1410bcab1: shr r14, 0x20
    r14 = t19;

    // 0x1410bcab5: shr r14, cl
    r14 = t20;

    // 0x1410bcac2: xor rcx, rdi
    rcx = t21;

    // 0x1410bcac5: xor r14, rbx
    r14 = t22;

    // 0x1410bcac8: imul r14, r8
    r14 = t23;

    // 0x1410bcacc: xor r14, r11
    r14 = t24;

    // 0x1410bcadd: xor rdi, r14
    rdi = t25;

    // 0x1410bcae0: or rdi, rcx
    rdi = t26;

    // 0x1410bcae3: sete bl
    rbx = t27;

    // 0x1410bcaf0: mov r8, r9
    r8 = v3026;

    // 0x1410bcaf3: xor r8, rdi
    r8 = t28;

    // 0x1410bcaf6: imul r8, rdi
    r8 = t29;

    // 0x1410bcafa: mov rcx, r8
    rcx = v3251;

    // 0x1410bcafd: shr rcx, 0x3c
    rcx = t30;

    // 0x1410bcb01: mov r14, r8
    r14 = v3251;

    // 0x1410bcb04: shr r14, 0x20
    r14 = t31;

    // 0x1410bcb08: shr r14, cl
    r14 = t32;

    // 0x1410bcb0b: xor r14, r8
    r14 = t33;

    // 0x1410bcb0e: imul r14, rdi
    r14 = t34;

    // 0x1410bcb16: and bl, r15b
    rbx = t35;

    // 0x1410bcb19: xor r14, r11
    r14 = t36;

    // 0x1410bcb2e: sete dil
    rdi = t37;

    // 0x1410bcb32: movzx ecx, bl
    rcx = t38;

    // 0x1410bcb35: and edi, ecx
    rdi = t39;

    // 0x1410bcb49: or rax, rcx
    rax = v3359;

    // 0x1410bcb4c: or rax, rdi
    rax = v3335;

    // 0x1410bcb59: imul rcx, rax
    rcx = t40;

    // 0x1410bcb67: add rax, rcx
    rax = t41;

    // 0x1410bcb6a: imul rax, qword ptr [r12 + 0x48]
    rax = t42;

    // 0x1410bcb77: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410bcb7f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1410bcb88: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410bcb94: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1410bcb99: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1410bcba1: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1410bcbb0: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1410bcbbf: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1410bcc01: imul rsi, qword ptr [rbp - 0x20]
    rsi = v3549;

    // 0x1410bcc06: mov r8, qword ptr [rbp - 0x50]
    r8 = v2835;

    // 0x1410bcc4f: mov r14, qword ptr [rbp - 0x18]
    r14 = v2865;

    // 0x1410bcc53: imul rax, r14
    rax = v3622;

    // 0x1410bcc77: mov r10, qword ptr [rbp - 0x28]
    r10 = v2820;

    // 0x1410bcc7b: imul rdi, r10
    rdi = v3663;

    // 0x1410bcc9b: imul rsi, r15
    rsi = v3703;

    // 0x1410bccac: mov r12, rdx
    r12 = v2895;

    // 0x1410bcccf: imul rsi, r14
    rsi = v3769;

    // 0x1410bcd06: imul rdi, r10
    rdi = v3808;

    // 0x1410bcd0a: mov r15, r10
    r15 = v3671;

    // 0x1410bcd28: mov rax, r9
    rax = v3461;

    // 0x1410bcd2b: xor rax, rdx
    rax = t43;

    // 0x1410bcd2e: imul rax, rdx
    rax = t44;

    // 0x1410bcd32: mov rcx, rax
    rcx = v3880;

    // 0x1410bcd35: shr rcx, 0x3c
    rcx = t45;

    // 0x1410bcd39: mov rsi, rax
    rsi = v3880;

    // 0x1410bcd3c: shr rsi, 0x20
    rsi = t46;

    // 0x1410bcd40: shr rsi, cl
    rsi = t47;

    // 0x1410bcd43: xor rsi, rax
    rsi = t48;

    // 0x1410bcd50: mov r10, r9
    r10 = v3461;

    // 0x1410bcd53: xor r10, rdi
    r10 = t49;

    // 0x1410bcd56: imul r10, rdi
    r10 = t50;

    // 0x1410bcd5a: mov rcx, r10
    rcx = v3927;

    // 0x1410bcd5d: shr rcx, 0x3c
    rcx = t51;

    // 0x1410bcd61: mov rax, r10
    rax = v3927;

    // 0x1410bcd64: shr rax, 0x20
    rax = t52;

    // 0x1410bcd68: shr rax, cl
    rax = t53;

    // 0x1410bcd6b: imul rsi, rdx
    rsi = t54;

    // 0x1410bcd6f: xor rax, r10
    rax = t55;

    // 0x1410bcd72: imul rax, rdi
    rax = t56;

    // 0x1410bcd80: mov rdi, r9
    rdi = v3461;

    // 0x1410bcd83: xor rdi, rdx
    rdi = t57;

    // 0x1410bcd86: imul rdi, rdx
    rdi = t58;

    // 0x1410bcd8a: mov rcx, rdi
    rcx = v3982;

    // 0x1410bcd8d: shr rcx, 0x3c
    rcx = t59;

    // 0x1410bcd91: mov rbx, rdi
    rbx = v3982;

    // 0x1410bcd94: shr rbx, 0x20
    rbx = t60;

    // 0x1410bcd98: shr rbx, cl
    rbx = t61;

    // 0x1410bcd9b: xor rbx, rdi
    rbx = t62;

    // 0x1410bcd9e: imul rbx, rdx
    rbx = t63;

    // 0x1410bcda2: xor rbx, rax
    rbx = t64;

    // 0x1410bcdaf: xor r10, rbx
    r10 = t65;

    // 0x1410bcdbc: mov rdi, r9
    rdi = v3461;

    // 0x1410bcdbf: xor rdi, rdx
    rdi = t66;

    // 0x1410bcdc2: imul rdi, rdx
    rdi = t67;

    // 0x1410bcdc6: mov rcx, rdi
    rcx = v4049;

    // 0x1410bcdc9: shr rcx, 0x3c
    rcx = t68;

    // 0x1410bcdcd: mov rbx, rdi
    rbx = v4049;

    // 0x1410bcdd0: shr rbx, 0x20
    rbx = t69;

    // 0x1410bcdd4: shr rbx, cl
    rbx = t70;

    // 0x1410bcdd7: xor rbx, rdi
    rbx = t71;

    // 0x1410bcdda: imul rbx, rdx
    rbx = t72;

    // 0x1410bcdde: xor rbx, rax
    rbx = t73;

    // 0x1410bcdeb: xor rcx, rbx
    rcx = t74;

    // 0x1410bcdee: xor rsi, rax
    rsi = t75;

    // 0x1410bcdff: add r8, rsi
    r8 = t76;

    // 0x1410bce04: or rcx, r10
    rcx = t77;

    // 0x1410bce07: sete dil
    rdi = t78;

    // 0x1410bce15: mov rbx, r9
    rbx = v3461;

    // 0x1410bce18: xor rbx, r10
    rbx = t79;

    // 0x1410bce1b: imul rbx, r10
    rbx = t80;

    // 0x1410bce1f: mov rcx, rbx
    rcx = v4160;

    // 0x1410bce22: shr rcx, 0x3c
    rcx = t81;

    // 0x1410bce26: mov r13, rbx
    r13 = v4160;

    // 0x1410bce29: shr r13, 0x20
    r13 = t82;

    // 0x1410bce2d: shr r13, cl
    r13 = t83;

    // 0x1410bce30: xor r13, rbx
    r13 = t84;

    // 0x1410bce33: imul r13, r10
    r13 = t85;

    // 0x1410bce37: xor r13, rax
    r13 = t86;

    // 0x1410bce4c: sete al
    rax = t87;

    // 0x1410bce4f: and eax, edi
    rax = t88;

    // 0x1410bce51: mov r11, rax
    r11 = v4222;

    // 0x1410bce62: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3517;

    // 0x1410bce66: mov rax, rdx
    rax = v4244;

    // 0x1410bce69: xor rax, r10
    rax = v4242;

    // 0x1410bce70: mov rcx, rax
    rcx = v4255;

    // 0x1410bce77: mov rdi, rax
    rdi = v4255;

    // 0x1410bce8e: mov r13, rdx
    r13 = v4244;

    // 0x1410bce91: xor r13, rbx
    r13 = v4291;

    // 0x1410bce98: mov rcx, r13
    rcx = v4302;

    // 0x1410bce9f: mov rax, r13
    rax = v4302;

    // 0x1410bcec1: mov rbx, rdx
    rbx = v4244;

    // 0x1410bcec4: xor rbx, r10
    rbx = v4353;

    // 0x1410bcecb: mov rcx, rbx
    rcx = v4364;

    // 0x1410bced2: mov r13, rbx
    r13 = v4364;

    // 0x1410bcf00: imul r8, r11
    r8 = t89;

    // 0x1410bcf07: mov r11, r14
    r11 = v3630;

    // 0x1410bcf1b: sub rdi, r8
    rdi = t90;

    // 0x1410bcf1e: imul rdi, rsi
    rdi = v4457;

    // 0x1410bcf32: mov r14, rdx
    r14 = v4244;

    // 0x1410bcf35: xor r14, r10
    r14 = v4478;

    // 0x1410bcf3c: mov rcx, r14
    rcx = v4489;

    // 0x1410bcf43: mov r13, r14
    r13 = v4489;

    // 0x1410bcf4a: shr r13, cl
    r13 = v4504;

    // 0x1410bcf54: mov rsi, r11
    rsi = v4435;

    // 0x1410bcf71: mov rbx, r10
    rbx = v4562;

    // 0x1410bcf82: xor rdx, r14
    rdx = v4568;

    // 0x1410bcf89: mov rcx, rdx
    rcx = v4577;

    // 0x1410bcf90: mov r11, rdx
    r11 = v4577;

    // 0x1410bcfab: add rdi, r8
    rdi = t91;

    // 0x1410bcfae: mov rax, r11
    rax = v4635;

    // 0x1410bcfb1: sub rax, rdi
    rax = t92;

    // 0x1410bcfbe: add r13, rax
    r13 = t93;

    // 0x1410bcfc5: add r13, rdi
    r13 = v4642;

    // 0x1410bcfd2: mov rdi, r9
    rdi = v3461;

    // 0x1410bcfd5: xor rdi, rdx
    rdi = t94;

    // 0x1410bcfd8: imul rdi, rdx
    rdi = t95;

    // 0x1410bcfdc: mov rcx, rdi
    rcx = v4693;

    // 0x1410bcfdf: shr rcx, 0x3c
    rcx = t96;

    // 0x1410bcfe3: mov rax, rdi
    rax = v4693;

    // 0x1410bcfe6: shr rax, 0x20
    rax = t97;

    // 0x1410bcfea: shr rax, cl
    rax = t98;

    // 0x1410bcfed: xor rax, rdi
    rax = t99;

    // 0x1410bcffa: mov r14, r9
    r14 = v3461;

    // 0x1410bcffd: xor r14, r10
    r14 = t100;

    // 0x1410bd000: imul r14, r10
    r14 = t101;

    // 0x1410bd004: mov rcx, r14
    rcx = v4740;

    // 0x1410bd007: shr rcx, 0x3c
    rcx = t102;

    // 0x1410bd00b: mov rdi, r14
    rdi = v4740;

    // 0x1410bd00e: shr rdi, 0x20
    rdi = t103;

    // 0x1410bd012: shr rdi, cl
    rdi = t104;

    // 0x1410bd015: imul rax, rdx
    rax = t105;

    // 0x1410bd019: xor rdi, r14
    rdi = t106;

    // 0x1410bd01c: imul rdi, r10
    rdi = t107;

    // 0x1410bd020: xor rdi, rax
    rdi = t108;

    // 0x1410bd02d: mov r10, r9
    r10 = v3461;

    // 0x1410bd030: xor r10, rdx
    r10 = t109;

    // 0x1410bd033: imul r10, rdx
    r10 = t110;

    // 0x1410bd037: mov rcx, r10
    rcx = v4802;

    // 0x1410bd03a: shr rcx, 0x3c
    rcx = t111;

    // 0x1410bd03e: mov r14, r10
    r14 = v4802;

    // 0x1410bd041: shr r14, 0x20
    r14 = t112;

    // 0x1410bd045: shr r14, cl
    r14 = t113;

    // 0x1410bd052: xor rcx, rdi
    rcx = t114;

    // 0x1410bd055: xor r14, r10
    r14 = t115;

    // 0x1410bd058: imul r14, rdx
    r14 = t116;

    // 0x1410bd05c: xor r14, rax
    r14 = t117;

    // 0x1410bd069: xor rdi, r14
    rdi = t118;

    // 0x1410bd07c: sub rdx, r13
    rdx = t119;

    // 0x1410bd087: imul rdx, r8
    rdx = v4878;

    // 0x1410bd08b: or rdi, rcx
    rdi = t120;

    // 0x1410bd08e: sete dil
    rdi = t121;

    // 0x1410bd092: and dil, r15b
    rdi = t122;

    // 0x1410bd09f: mov r8, r9
    r8 = v3461;

    // 0x1410bd0a2: xor r8, r10
    r8 = t123;

    // 0x1410bd0a5: imul r8, r10
    r8 = t124;

    // 0x1410bd0a9: mov rcx, r8
    rcx = v4930;

    // 0x1410bd0ac: shr rcx, 0x3c
    rcx = t125;

    // 0x1410bd0b0: mov r14, r8
    r14 = v4930;

    // 0x1410bd0b3: shr r14, 0x20
    r14 = t126;

    // 0x1410bd0b7: shr r14, cl
    r14 = t127;

    // 0x1410bd0ba: xor r14, r8
    r14 = t128;

    // 0x1410bd0bd: imul r14, r10
    r14 = t129;

    // 0x1410bd0c1: xor r14, rax
    r14 = t130;

    // 0x1410bd0d6: sete sil
    rsi = t131;

    // 0x1410bd0da: movzx ecx, dil
    rcx = t132;

    // 0x1410bd0de: and esi, ecx
    rsi = t133;

    // 0x1410bd0e0: mov rdi, rsi
    rdi = v4996;

    // 0x1410bd0f1: xor r9, r8
    r9 = t134;

    // 0x1410bd0f4: imul r9, r8
    r9 = t135;

    // 0x1410bd0f8: mov rcx, r9
    rcx = v5025;

    // 0x1410bd0fb: shr rcx, 0x3c
    rcx = t136;

    // 0x1410bd0ff: mov r10, r9
    r10 = v5025;

    // 0x1410bd102: shr r10, 0x20
    r10 = t137;

    // 0x1410bd106: shr r10, cl
    r10 = t138;

    // 0x1410bd109: xor r10, r9
    r10 = t139;

    // 0x1410bd10c: imul r10, r8
    r10 = t140;

    // 0x1410bd110: xor r10, rax
    r10 = t141;

    // 0x1410bd113: mov rax, r10
    rax = v5065;

    // 0x1410bd116: sub rax, r13
    rax = t142;

    // 0x1410bd119: sub rax, rdx
    rax = t143;

    // 0x1410bd126: add r8, rax
    r8 = t144;

    // 0x1410bd133: mov r14, qword ptr [rbp - 0x40]
    r14 = v3026;

    // 0x1410bd137: xor r14, r9
    r14 = t145;

    // 0x1410bd13a: imul r14, r9
    r14 = t146;

    // 0x1410bd13e: mov rcx, r14
    rcx = v5111;

    // 0x1410bd141: shr rcx, 0x3c
    rcx = t147;

    // 0x1410bd145: mov rsi, r14
    rsi = v5111;

    // 0x1410bd148: shr rsi, 0x20
    rsi = t148;

    // 0x1410bd14c: shr rsi, cl
    rsi = t149;

    // 0x1410bd14f: xor rsi, r14
    rsi = t150;

    // 0x1410bd152: imul rsi, r9
    rsi = t151;

    // 0x1410bd156: xor rsi, qword ptr [rbp - 0x10]
    rsi = t152;

    // 0x1410bd15a: imul r8, rdi
    r8 = t153;

    // 0x1410bd15e: lea rcx, [rdx + r8]
    rcx = t154;

    // 0x1410bd162: add rcx, r13
    rcx = t155;

    // 0x1410bd165: mov r9, rsi
    r9 = v5151;

    // 0x1410bd168: sub r9, r13
    r9 = t156;

    // 0x1410bd16b: sub r9, rdx
    r9 = t157;

    // 0x1410bd16e: sub r9, r8
    r9 = t158;

    // 0x1410bd171: mov rdx, qword ptr [rbp - 8]
    rdx = v3020;

    // 0x1410bd189: sub rdx, rcx
    rdx = t159;

    // 0x1410bd18c: imul rdx, rax
    rdx = v5222;

    // 0x1410bd190: sub r9, rdx
    r9 = t160;

    // 0x1410bd19d: add r8, r9
    r8 = t161;

    // 0x1410bd1a0: add rcx, qword ptr [rbp - 0x58]
    rcx = t162;

    // 0x1410bd1a4: add rcx, rdx
    rcx = t163;

    // 0x1410bd1b1: add rax, rcx
    rax = t164;

    // 0x1410bd1b4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3335;

    // 0x1410bd1b8: imul r8, rdi
    r8 = t165;

    // 0x1410bd1bc: add rax, r8
    rax = t166;

    // 0x1410bd1e3: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3517;

    // 0x1410bd1e7: mov r8, rbx
    r8 = v5330;

    // 0x1410bd1fd: imul r8, qword ptr [rbp - 0x20]
    r8 = v5351;

    // 0x1410bd205: mov r12, qword ptr [rbp - 0x70]
    r12 = v3435;

    // 0x1410bd209: sub r12, r8
    r12 = t167;

    // 0x1410bd20c: add r12, rcx
    r12 = t168;

    // 0x1410bd20f: mov rax, qword ptr [rbp - 0x18]
    rax = v4606;

    // 0x1410bd213: mov rcx, rax
    rcx = v5389;

    // 0x1410bd21d: sub r14, rcx
    r14 = v5397;

    // 0x1410bd22d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2897;

    // 0x1410bd234: or rdx, qword ptr [rbp - 0x78]
    rdx = v3359;

    // 0x1410bd238: mov r15, qword ptr [rbp - 0x30]
    r15 = v4886;

    // 0x1410bd23c: imul r9, r15
    r9 = v5415;

    // 0x1410bd240: mov r13, qword ptr [rbp - 0x28]
    r13 = v4996;

    // 0x1410bd244: mov r14, r13
    r14 = v5438;

    // 0x1410bd247: or r14, qword ptr [rbp - 8]
    r14 = t169;

    // 0x1410bd24b: or rdx, r15
    rdx = v5432;

    // 0x1410bd24e: mov r15, rdi
    r15 = v5278;

    // 0x1410bd251: or rdx, rdi
    rdx = t170;

    // 0x1410bd254: or rdx, r14
    rdx = t171;

    // 0x1410bd257: mov rdi, rdx
    rdi = v5465;

    // 0x1410bd25a: or r14, r15
    r14 = t172;

    // 0x1410bd25d: mov rdx, r12
    rdx = v5381;

    // 0x1410bd260: sub rdx, rcx
    rdx = v5481;

    // 0x1410bd263: sub rdx, r9
    rdx = t173;

    // 0x1410bd266: imul rdx, r14
    rdx = t174;

    // 0x1410bd26a: add rcx, r8
    rcx = v5363;

    // 0x1410bd27d: add r8, rdx
    r8 = t175;

    // 0x1410bd280: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x1410bd284: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5284;

    // 0x1410bd291: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3448;

    // 0x1410bd298: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3478;

    // 0x1410bd29f: sub rcx, rdx
    rcx = t176;

    // 0x1410bd2a2: or rdi, rax
    rdi = v5472;

    // 0x1410bd2a5: imul rcx, rdi
    rcx = t177;

    // 0x1410bd2a9: add rcx, rdx
    rcx = t178;

    // 0x1410bd2b1: mov r8, rbx
    r8 = v5330;

    // 0x1410bd2b4: mov r9, qword ptr [rbp - 0x40]
    r9 = v3026;

    // 0x1410bd2b8: or r8, r9
    r8 = v5607;

    // 0x1410bd2bb: lea rcx, [rbx + r9]
    rcx = v5607;

    // 0x1410bd2bf: mov rax, rcx
    rax = v5616;

    // 0x1410bd2cf: mov rdx, rbx
    rdx = v5330;

    // 0x1410bd2d5: and rax, r8
    rax = t179;

    // 0x1410bd2dc: shr r9, 0x29
    r9 = t180;

    // 0x1410bd2e3: or r15d, r9d
    r15 = t181;

    // 0x1410bd2e9: adc ebx, r9d
    rbx = t182;

    // 0x1410bd2f2: sbb ebx, r15d
    rbx = t183;

    // 0x1410bd2f5: mov rax, qword ptr [rbp - 0xa0]
    rax = v3407;

    // 0x1410bd301: shl rbx, 0x29
    rbx = t184;

    // 0x1410bd305: or rbx, rcx
    rbx = v5724;

    // 0x1410bd308: mov rax, qword ptr [rbp - 0xa8]
    rax = v3465;

    // 0x1410bd30f: sub rax, rbx
    rax = t185;

    // 0x1410bd312: imul rax, rdi
    rax = t186;

    // 0x1410bd316: add rax, rbx
    rax = t187;

    // 0x1410bd321: mov rax, qword ptr [rbp - 0xb0]
    rax = v3491;

    // 0x1410bd328: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3581;

    // 0x1410bd32f: sub rax, rcx
    rax = v5771;

    // 0x1410bd332: imul rax, rdi
    rax = t188;

    // 0x1410bd336: add rax, rcx
    rax = v5783;

    // 0x1410bd341: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4105;

    // 0x1410bd345: sub r11, rdx
    r11 = t189;

    // 0x1410bd352: add rcx, r11
    rcx = t190;

    // 0x1410bd355: mov r14, qword ptr [rbp - 0x18]
    r14 = v4606;

    // 0x1410bd35d: lea r9, [rdx + rcx]
    r9 = v5806;

    // 0x1410bd361: sub r10, r9
    r10 = t191;

    // 0x1410bd36e: add r8, r10
    r8 = t192;

    // 0x1410bd371: imul r8, r13
    r8 = t193;

    // 0x1410bd375: mov rax, qword ptr [rbp - 0x58]
    rax = v3422;

    // 0x1410bd379: lea rdi, [r9 + rax]
    rdi = t194;

    // 0x1410bd37d: add rdi, r8
    rdi = t195;

    // 0x1410bd38a: sub r11, rdi
    r11 = t196;

    // 0x1410bd38d: sub rsi, r9
    rsi = t197;

    // 0x1410bd390: mov rbx, qword ptr [rbp - 8]
    rbx = v5207;

    // 0x1410bd394: imul r11, rbx
    r11 = v5870;

    // 0x1410bd398: sub rsi, r8
    rsi = t198;

    // 0x1410bd39b: sub rsi, r11
    rsi = t199;

    // 0x1410bd3a8: add rdi, rsi
    rdi = t200;

    // 0x1410bd3ab: mov rsi, rdx
    rsi = v5806;

    // 0x1410bd3ae: add rsi, rax
    rsi = t201;

    // 0x1410bd3b1: mov rdx, rax
    rdx = v5856;

    // 0x1410bd3b4: add rsi, rcx
    rsi = v5920;

    // 0x1410bd3b7: add rsi, r8
    rsi = t202;

    // 0x1410bd3ba: add rsi, r11
    rsi = t203;

    // 0x1410bd3c7: add rax, rsi
    rax = t204;

    // 0x1410bd3ca: mov r15, qword ptr [rbp - 0x48]
    r15 = v3335;

    // 0x1410bd3ce: imul rdi, r15
    rdi = t205;

    // 0x1410bd3d2: add rax, rdi
    rax = t206;

    // 0x1410bd3fc: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4222;

    // 0x1410bd400: imul rax, rcx
    rax = t207;

    // 0x1410bd40e: imul rsi, rcx
    rsi = t208;

    // 0x1410bd41c: add rcx, rsi
    rcx = t209;

    // 0x1410bd41f: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6026;

    // 0x1410bd424: sub rsi, rcx
    rsi = t210;

    // 0x1410bd431: add rdi, rsi
    rdi = t211;

    // 0x1410bd438: sub rsi, rdi
    rsi = v6038;

    // 0x1410bd445: add r8, rsi
    r8 = t212;

    // 0x1410bd448: imul r8, qword ptr [rbp - 0x30]
    r8 = v6070;

    // 0x1410bd44d: sub rsi, r8
    rsi = t213;

    // 0x1410bd45a: add r9, rsi
    r9 = t214;

    // 0x1410bd45d: imul r9, r13
    r9 = t215;

    // 0x1410bd461: sub rsi, r9
    rsi = t216;

    // 0x1410bd46e: add r10, rsi
    r10 = t217;

    // 0x1410bd471: imul r10, rbx
    r10 = v6114;

    // 0x1410bd475: sub rsi, r10
    rsi = t218;

    // 0x1410bd482: add r11, rsi
    r11 = t219;

    // 0x1410bd485: imul r11, r15
    r11 = t220;

    // 0x1410bd489: add rax, qword ptr [rbp - 0x50]
    rax = t221;

    // 0x1410bd48d: add rax, rcx
    rax = t222;

    // 0x1410bd490: add rax, rdi
    rax = v6156;

    // 0x1410bd493: add rax, r8
    rax = t223;

    // 0x1410bd496: add rax, r9
    rax = t224;

    // 0x1410bd499: add rax, r10
    rax = t225;

    // 0x1410bd49c: add rax, r11
    rax = t226;

    // 0x1410bd4a9: add rcx, rax
    rcx = t227;

    // 0x1410bd4ac: add rcx, qword ptr [rbp - 0x10]
    rcx = t228;

    // 0x1410bd4b7: pop rbp
    rbp = v2057;

    // 0x140bb733a: mov rbp, rsp
    rbp = v6235;

    // 0x140bb7344: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140bb7350: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v5991;

    // 0x140bb736c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v5970;

    // 0x140bb73a6: mov ecx, edx
    rcx = t229;

    // 0x140bb73a8: shr ecx, 1
    rcx = t230;

    // 0x140bb73aa: and ecx, 0x7f
    rcx = t231;

    // 0x140bb73b7: mov rdi, rcx
    rdi = v6364;

    // 0x140bb73ba: mov rbx, rcx
    rbx = v6364;

    // 0x140bb73bd: xor rdi, rdx
    rdi = t232;

    // 0x140bb73c0: imul rdi, rdx
    rdi = t233;

    // 0x140bb73c4: mov rcx, rdi
    rcx = v6384;

    // 0x140bb73c7: shr rcx, 0x3c
    rcx = t234;

    // 0x140bb73cb: mov rsi, rdi
    rsi = v6384;

    // 0x140bb73ce: shr rsi, 0x20
    rsi = t235;

    // 0x140bb73d2: shr rsi, cl
    rsi = t236;

    // 0x140bb73df: mov r10, rbx
    r10 = v6375;

    // 0x140bb73e2: mov r15, rbx
    r15 = v6375;

    // 0x140bb73e5: xor r10, r9
    r10 = t237;

    // 0x140bb73e8: imul r10, r9
    r10 = t238;

    // 0x140bb73ec: mov rcx, r10
    rcx = v6426;

    // 0x140bb73ef: shr rcx, 0x3c
    rcx = t239;

    // 0x140bb73f3: mov rbx, r10
    rbx = v6426;

    // 0x140bb73f6: shr rbx, 0x20
    rbx = t240;

    // 0x140bb73fa: shr rbx, cl
    rbx = t241;

    // 0x140bb73fd: xor rsi, rdi
    rsi = t242;

    // 0x140bb7400: imul rsi, rdx
    rsi = t243;

    // 0x140bb7404: xor rbx, r10
    rbx = t244;

    // 0x140bb740e: imul rbx, r9
    rbx = t245;

    // 0x140bb7415: xor rbx, rsi
    rbx = t246;

    // 0x140bb7427: sete dil
    rdi = t247;

    // 0x140bb7435: mov r10, r15
    r10 = v6417;

    // 0x140bb743c: xor r10, r9
    r10 = t248;

    // 0x140bb743f: imul r10, r9
    r10 = t249;

    // 0x140bb7443: mov rcx, r10
    rcx = v6535;

    // 0x140bb7446: shr rcx, 0x3c
    rcx = t250;

    // 0x140bb744a: mov rbx, r10
    rbx = v6535;

    // 0x140bb744d: shr rbx, 0x20
    rbx = t251;

    // 0x140bb7451: shr rbx, cl
    rbx = t252;

    // 0x140bb7454: xor rbx, r10
    rbx = t253;

    // 0x140bb7457: imul rbx, r9
    rbx = t254;

    // 0x140bb745f: xor rbx, rsi
    rbx = t255;

    // 0x140bb7471: sete dl
    rdx = t256;

    // 0x140bb747e: mov r10, r15
    r10 = v6417;

    // 0x140bb7481: xor r10, r9
    r10 = t257;

    // 0x140bb7484: imul r10, r9
    r10 = t258;

    // 0x140bb7488: mov rcx, r10
    rcx = v6623;

    // 0x140bb748b: shr rcx, 0x3c
    rcx = t259;

    // 0x140bb748f: mov rbx, r10
    rbx = v6623;

    // 0x140bb7492: shr rbx, 0x20
    rbx = t260;

    // 0x140bb7496: shr rbx, cl
    rbx = t261;

    // 0x140bb7499: and edx, edi
    rdx = t262;

    // 0x140bb749e: xor rbx, r10
    rbx = t263;

    // 0x140bb74a1: imul rbx, r9
    rbx = t264;

    // 0x140bb74a5: xor rbx, rsi
    rbx = t265;

    // 0x140bb74ba: sete cl
    rcx = t266;

    // 0x140bb74c0: mov r10d, edx
    r10 = t262;

    // 0x140bb74c3: and r10d, ecx
    r10 = t267;

    // 0x140bb74c6: imul rax, r10
    rax = t268;

    // 0x140bb74ca: add rax, r8
    rax = t269;

    // 0x140bb74cd: mov r15, r14
    r15 = v6289;

    // 0x140bb74f2: mov rdx, qword ptr [r12 + 0x30]
    rdx = v5586;

    // 0x140bb74f7: add rdx, rcx
    rdx = t270;

    // 0x140bb7501: add rcx, qword ptr [r12 + 0x120]
    rcx = t271;

    // 0x140bb7538: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v5752;

    // 0x140bb7540: add rdx, rcx
    rdx = t272;

    // 0x140bb754a: mov rcx, qword ptr [r12]
    rcx = v5539;

    // 0x140bb7555: mov rcx, qword ptr [r12 + 8]
    rcx = v5529;

    // 0x140bb7561: mov rcx, qword ptr [r12 + 0x48]
    rcx = v5711;

    // 0x140bb756a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140bb7573: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140bb757f: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140bb7587: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140bb7593: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140bb75a2: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140bb75b1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v5787;

    // 0x140bb75e2: mov r14, qword ptr [rbp - 0x78]
    r14 = v6257;

    // 0x140bb7644: imul rax, r11
    rax = v7027;

    // 0x140bb7666: imul rdx, r10
    rdx = t273;

    // 0x140bb767a: add r9, rdx
    r9 = t274;

    // 0x140bb767d: mov rcx, r8
    rcx = v7000;

    // 0x140bb768e: add rcx, r9
    rcx = v7209;

    // 0x140bb76c6: imul rdx, rsi
    rdx = v7290;

    // 0x140bb76dd: mov rsi, rdx
    rsi = v7302;

    // 0x140bb76fa: mov rdx, rbx
    rdx = v6931;

    // 0x140bb76fd: mov r9, r11
    r9 = v7165;

    // 0x140bb7713: imul rcx, r10
    rcx = t275;

    // 0x140bb7717: imul rax, rdi
    rax = v7331;

    // 0x140bb7731: add rdx, rcx
    rdx = t276;

    // 0x140bb773e: add rsi, rdx
    rsi = v7436;

    // 0x140bb774a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6918;

    // 0x140bb774e: mov rsi, rdi
    rsi = v7469;

    // 0x140bb7751: and rsi, rax
    rsi = t277;

    // 0x140bb7754: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6933;

    // 0x140bb7758: mov rdx, rcx
    rdx = v7480;

    // 0x140bb775e: mov r10, rcx
    r10 = v7480;

    // 0x140bb7761: mov r15, rcx
    r15 = v7480;

    // 0x140bb776b: mov r9, rdi
    r9 = v7469;

    // 0x140bb776e: shr r9, 0x1a
    r9 = t278;

    // 0x140bb7772: and r9, rax
    r9 = t279;

    // 0x140bb777d: shr rdi, 0x34
    rdi = t280;

    // 0x140bb7784: mov rcx, rdx
    rcx = v7484;

    // 0x140bb778f: mov rax, rsi
    rax = v7553;

    // 0x140bb77a1: mov r12, rcx
    r12 = v7566;

    // 0x140bb77a8: add r12, rdx
    r12 = v7549;

    // 0x140bb77ab: mov r8, r12
    r8 = v7590;

    // 0x140bb77ae: add r12, rax
    r12 = v7559;

    // 0x140bb77c1: mov rax, qword ptr [rbp - 0x40]
    rax = v6905;

    // 0x140bb77c5: lea rbx, [r12 + rax]
    rbx = v7624;

    // 0x140bb77cc: add r12, r12
    r12 = v7628;

    // 0x140bb77cf: mov r14, rbx
    r14 = v7626;

    // 0x140bb77d2: sub rbx, r12
    rbx = v7626;

    // 0x140bb77e3: mov r12, rax
    r12 = v7624;

    // 0x140bb77e6: and r12, r9
    r12 = t281;

    // 0x140bb77ed: and r14, r9
    r14 = t282;

    // 0x140bb77f0: mov r13, rax
    r13 = v7624;

    // 0x140bb77f3: mov r9, rax
    r9 = v7624;

    // 0x140bb77f6: shr r13, 0x27
    r13 = t283;

    // 0x140bb77fa: mov r12, r11
    r12 = v7617;

    // 0x140bb782c: shr r9, 0x26
    r9 = t284;

    // 0x140bb783a: adc r12d, r13d
    r12 = t285;

    // 0x140bb783d: add r12d, ecx
    r12 = t285;

    // 0x140bb784a: and rbx, rax
    rbx = t286;

    // 0x140bb7850: sbb r12d, r11d
    r12 = t285;

    // 0x140bb7853: shl r12, 0x27
    r12 = t287;

    // 0x140bb7857: or r12, rbx
    r12 = t288;

    // 0x140bb7864: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6270;

    // 0x140bb787b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6257;

    // 0x140bb787f: sub rcx, r12
    rcx = t289;

    // 0x140bb7882: mov r9, r12
    r9 = v7886;

    // 0x140bb788c: add rax, rcx
    rax = t290;

    // 0x140bb788f: mov r12, qword ptr [rbp - 0x28]
    r12 = v7085;

    // 0x140bb7893: imul rax, r12
    rax = v7937;

    // 0x140bb78a4: add rdx, rcx
    rdx = t291;

    // 0x140bb78a7: sub rdx, rax
    rdx = t292;

    // 0x140bb78b4: add rsi, rdx
    rsi = t293;

    // 0x140bb78c4: add rdx, rcx
    rdx = t294;

    // 0x140bb78c7: sub rdx, rax
    rdx = t295;

    // 0x140bb78ca: add rax, r9
    rax = t296;

    // 0x140bb78cd: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7978;

    // 0x140bb78d2: add rax, rsi
    rax = t297;

    // 0x140bb78d5: sub rdx, rsi
    rdx = t298;

    // 0x140bb78e2: add rsi, rdx
    rsi = t299;

    // 0x140bb78ea: add rsi, rax
    rsi = v8023;

    // 0x140bb78f7: mov r9, qword ptr [rbp - 0x90]
    r9 = v6959;

    // 0x140bb78fe: mov rdx, r9
    rdx = v8063;

    // 0x140bb7901: xor rdx, rax
    rdx = t300;

    // 0x140bb7904: imul rdx, rax
    rdx = t301;

    // 0x140bb7908: mov rcx, rdx
    rcx = v8074;

    // 0x140bb790b: shr rcx, 0x3c
    rcx = t302;

    // 0x140bb790f: mov r10, rdx
    r10 = v8074;

    // 0x140bb7912: shr r10, 0x20
    r10 = t303;

    // 0x140bb7916: shr r10, cl
    r10 = t304;

    // 0x140bb7923: mov r8, r9
    r8 = v8063;

    // 0x140bb7926: mov r11, r9
    r11 = v8063;

    // 0x140bb7929: xor r8, rdi
    r8 = t305;

    // 0x140bb792c: imul r8, rdi
    r8 = t306;

    // 0x140bb7930: mov rcx, r8
    rcx = v8116;

    // 0x140bb7933: shr rcx, 0x3c
    rcx = t307;

    // 0x140bb7937: mov r9, r8
    r9 = v8116;

    // 0x140bb793a: shr r9, 0x20
    r9 = t308;

    // 0x140bb793e: shr r9, cl
    r9 = t309;

    // 0x140bb7941: xor r10, rdx
    r10 = t310;

    // 0x140bb7944: imul r10, rax
    r10 = t311;

    // 0x140bb7948: xor r9, r8
    r9 = t312;

    // 0x140bb794b: imul r9, rdi
    r9 = t313;

    // 0x140bb7959: mov rdi, r11
    rdi = v8107;

    // 0x140bb795c: xor rdi, rdx
    rdi = t314;

    // 0x140bb795f: imul rdi, rdx
    rdi = t315;

    // 0x140bb7963: mov rcx, rdi
    rcx = v8178;

    // 0x140bb7966: shr rcx, 0x3c
    rcx = t316;

    // 0x140bb796a: mov rax, rdi
    rax = v8178;

    // 0x140bb796d: shr rax, 0x20
    rax = t317;

    // 0x140bb7971: shr rax, cl
    rax = t318;

    // 0x140bb7974: xor rax, rdi
    rax = t319;

    // 0x140bb7977: imul rax, rdx
    rax = t320;

    // 0x140bb797b: xor rax, r9
    rax = t321;

    // 0x140bb7988: mov rdi, r11
    rdi = v8107;

    // 0x140bb798b: xor rdi, rdx
    rdi = t322;

    // 0x140bb798e: imul rdi, rdx
    rdi = t323;

    // 0x140bb7992: mov rcx, rdi
    rcx = v8236;

    // 0x140bb7995: shr rcx, 0x3c
    rcx = t324;

    // 0x140bb7999: mov r8, rdi
    r8 = v8236;

    // 0x140bb799c: shr r8, 0x20
    r8 = t325;

    // 0x140bb79a0: shr r8, cl
    r8 = t326;

    // 0x140bb79ad: xor rcx, rax
    rcx = t327;

    // 0x140bb79b0: xor r8, rdi
    r8 = t328;

    // 0x140bb79b3: imul r8, rdx
    r8 = t329;

    // 0x140bb79b7: xor r8, r9
    r8 = t330;

    // 0x140bb79c4: xor rax, r8
    rax = t331;

    // 0x140bb79c7: xor r10, r9
    r10 = t332;

    // 0x140bb79db: add rdi, r10
    rdi = t333;

    // 0x140bb79e0: or rax, rcx
    rax = t334;

    // 0x140bb79e3: sete bl
    rbx = t335;

    // 0x140bb79f0: mov rdx, r11
    rdx = v8107;

    // 0x140bb79f3: xor rdx, rax
    rdx = t336;

    // 0x140bb79f6: imul rdx, rax
    rdx = t337;

    // 0x140bb79fa: mov rcx, rdx
    rcx = v8356;

    // 0x140bb79fd: shr rcx, 0x3c
    rcx = t338;

    // 0x140bb7a01: mov r8, rdx
    r8 = v8356;

    // 0x140bb7a04: shr r8, 0x20
    r8 = t339;

    // 0x140bb7a08: shr r8, cl
    r8 = t340;

    // 0x140bb7a0b: xor r8, rdx
    r8 = t341;

    // 0x140bb7a0e: imul r8, rax
    r8 = t342;

    // 0x140bb7a12: xor r8, r9
    r8 = t343;

    // 0x140bb7a24: sete cl
    rcx = t344;

    // 0x140bb7a27: mov r9, rcx
    r9 = v8420;

    // 0x140bb7a34: mov r8, qword ptr [rbp - 0x70]
    r8 = v6933;

    // 0x140bb7a38: mov rdx, r8
    rdx = v8426;

    // 0x140bb7a3b: xor rdx, rax
    rdx = v8424;

    // 0x140bb7a42: mov rcx, rdx
    rcx = v8437;

    // 0x140bb7a49: mov r10, rdx
    r10 = v8437;

    // 0x140bb7a53: and r9d, ebx
    r9 = t345;

    // 0x140bb7a56: mov r11, r9
    r11 = v8467;

    // 0x140bb7a6e: mov rdx, r8
    rdx = v8426;

    // 0x140bb7a71: mov r9, r8
    r9 = v8426;

    // 0x140bb7a74: xor rdx, rax
    rdx = v8498;

    // 0x140bb7a7b: mov rcx, rdx
    rcx = v8511;

    // 0x140bb7a82: mov r8, rdx
    r8 = v8511;

    // 0x140bb7aad: mov r8, r9
    r8 = v8502;

    // 0x140bb7ab0: mov rbx, r9
    rbx = v8502;

    // 0x140bb7ab3: xor r8, rdx
    r8 = v8567;

    // 0x140bb7aba: mov rcx, r8
    rcx = v8580;

    // 0x140bb7ac1: mov r9, r8
    r9 = v8580;

    // 0x140bb7ae2: imul rdi, r11
    rdi = t346;

    // 0x140bb7afa: sub r9, rdi
    r9 = t347;

    // 0x140bb7afd: imul r9, rdx
    r9 = v8662;

    // 0x140bb7b0e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7232;

    // 0x140bb7b23: mov r8, rbx
    r8 = v8571;

    // 0x140bb7b26: xor r8, rdx
    r8 = v8689;

    // 0x140bb7b2d: mov rcx, r8
    rcx = v8700;

    // 0x140bb7b34: mov r11, r8
    r11 = v8700;

    // 0x140bb7b48: mov r13, qword ptr [rbp - 0x30]
    r13 = v7448;

    // 0x140bb7b57: mov rdx, r12
    rdx = v7945;

    // 0x140bb7b79: mov r8, rcx
    r8 = v8787;

    // 0x140bb7b8a: mov rdx, rbx
    rdx = v8571;

    // 0x140bb7b8d: xor rdx, rax
    rdx = v8807;

    // 0x140bb7b94: mov rcx, rdx
    rcx = v8818;

    // 0x140bb7b9b: mov rsi, rdx
    rsi = v8818;

    // 0x140bb7bb6: add r9, rdi
    r9 = t348;

    // 0x140bb7bb9: mov rax, rsi
    rax = v8858;

    // 0x140bb7bbc: sub rax, r9
    rax = t349;

    // 0x140bb7bc9: add rdi, rax
    rdi = t350;

    // 0x140bb7bd0: add rdi, r9
    rdi = v8876;

    // 0x140bb7be1: imul rax, qword ptr [rbp - 0x48]
    rax = t351;

    // 0x140bb7bf0: mov r9, rax
    r9 = v8920;

    // 0x140bb7bf3: mov rbx, rax
    rbx = v8920;

    // 0x140bb7bf6: xor r9, rdx
    r9 = t352;

    // 0x140bb7bf9: imul r9, rdx
    r9 = t353;

    // 0x140bb7bfd: mov rcx, r9
    rcx = v8937;

    // 0x140bb7c00: shr rcx, 0x3c
    rcx = t354;

    // 0x140bb7c04: mov rsi, r9
    rsi = v8937;

    // 0x140bb7c07: shr rsi, 0x20
    rsi = t355;

    // 0x140bb7c0b: shr rsi, cl
    rsi = t356;

    // 0x140bb7c18: mov r11, rax
    r11 = v8920;

    // 0x140bb7c1b: xor r11, r10
    r11 = t357;

    // 0x140bb7c1e: imul r11, r10
    r11 = t358;

    // 0x140bb7c22: mov rcx, r11
    rcx = v8977;

    // 0x140bb7c25: shr rcx, 0x3c
    rcx = t359;

    // 0x140bb7c29: mov rax, r11
    rax = v8977;

    // 0x140bb7c2c: shr rax, 0x20
    rax = t360;

    // 0x140bb7c30: shr rax, cl
    rax = t361;

    // 0x140bb7c33: xor rsi, r9
    rsi = t362;

    // 0x140bb7c36: imul rsi, rdx
    rsi = t363;

    // 0x140bb7c3a: xor rax, r11
    rax = t364;

    // 0x140bb7c3d: imul rax, r10
    rax = t365;

    // 0x140bb7c41: xor rsi, rax
    rsi = t366;

    // 0x140bb7c4e: xor rdx, rsi
    rdx = t367;

    // 0x140bb7c5b: mov r9, rbx
    r9 = v8928;

    // 0x140bb7c5e: xor r9, rsi
    r9 = t368;

    // 0x140bb7c61: imul r9, rsi
    r9 = t369;

    // 0x140bb7c65: mov rcx, r9
    rcx = v9055;

    // 0x140bb7c68: shr rcx, 0x3c
    rcx = t370;

    // 0x140bb7c6c: mov r10, r9
    r10 = v9055;

    // 0x140bb7c6f: shr r10, 0x20
    r10 = t371;

    // 0x140bb7c73: shr r10, cl
    r10 = t372;

    // 0x140bb7c76: xor r10, r9
    r10 = t373;

    // 0x140bb7c79: imul r10, rsi
    r10 = t374;

    // 0x140bb7c7d: xor r10, rax
    r10 = t375;

    // 0x140bb7c8a: xor r9, r10
    r9 = t376;

    // 0x140bb7c97: mov r10, rbx
    r10 = v8928;

    // 0x140bb7ca1: xor r10, rsi
    r10 = t377;

    // 0x140bb7ca4: imul r10, rsi
    r10 = t378;

    // 0x140bb7ca8: mov rcx, r10
    rcx = v9133;

    // 0x140bb7cab: shr rcx, 0x3c
    rcx = t379;

    // 0x140bb7caf: mov r11, r10
    r11 = v9133;

    // 0x140bb7cb2: shr r11, 0x20
    r11 = t380;

    // 0x140bb7cb6: shr r11, cl
    r11 = t381;

    // 0x140bb7cb9: or r9, rdx
    r9 = t382;

    // 0x140bb7cbc: xor r11, r10
    r11 = t383;

    // 0x140bb7cbf: imul r11, rsi
    r11 = t384;

    // 0x140bb7cc3: xor r11, rax
    r11 = t385;

    // 0x140bb7cd0: xor rcx, r11
    rcx = t386;

    // 0x140bb7cd3: mov r12, r14
    r12 = v7895;

    // 0x140bb7cd9: mov r10, qword ptr [rbp - 0x18]
    r10 = v7066;

    // 0x140bb7cea: sub rsi, rdi
    rsi = t387;

    // 0x140bb7cf4: imul rsi, rdx
    rsi = v9211;

    // 0x140bb7cfa: or rcx, r9
    rcx = t388;

    // 0x140bb7cfd: sete dl
    rdx = t389;

    // 0x140bb7d00: mov r14, rdx
    r14 = v9250;

    // 0x140bb7d11: mov r9, rbx
    r9 = v8928;

    // 0x140bb7d14: xor r9, rdx
    r9 = t390;

    // 0x140bb7d17: imul r9, rdx
    r9 = t391;

    // 0x140bb7d1b: mov rcx, r9
    rcx = v9269;

    // 0x140bb7d1e: shr rcx, 0x3c
    rcx = t392;

    // 0x140bb7d22: mov r11, r9
    r11 = v9269;

    // 0x140bb7d25: shr r11, 0x20
    r11 = t393;

    // 0x140bb7d29: shr r11, cl
    r11 = t394;

    // 0x140bb7d2c: and r14d, r10d
    r14 = t395;

    // 0x140bb7d2f: mov r13, r14
    r13 = v9299;

    // 0x140bb7d36: xor r11, r9
    r11 = t396;

    // 0x140bb7d39: imul r11, rdx
    r11 = t397;

    // 0x140bb7d3d: xor r11, rax
    r11 = t398;

    // 0x140bb7d47: mov rdx, r11
    rdx = v9330;

    // 0x140bb7d4a: sub rdx, rdi
    rdx = t399;

    // 0x140bb7d4d: sub rdx, rsi
    rdx = t400;

    // 0x140bb7d5a: mov r11, r15
    r11 = v8685;

    // 0x140bb7d5d: xor r11, r9
    r11 = v9366;

    // 0x140bb7d64: mov rcx, r11
    rcx = v9377;

    // 0x140bb7d6b: mov r10, r11
    r10 = v9377;

    // 0x140bb7d7f: add rax, rdx
    rax = t401;

    // 0x140bb7d93: mov r11, r15
    r11 = v8685;

    // 0x140bb7d96: xor r11, r9
    r11 = v9427;

    // 0x140bb7d9d: mov rcx, r11
    rcx = v9438;

    // 0x140bb7da4: mov rdx, r11
    rdx = v9438;

    // 0x140bb7dcf: mov r14, r15
    r14 = v8685;

    // 0x140bb7dd6: xor r14, r11
    r14 = v9494;

    // 0x140bb7ddd: mov rcx, r14
    rcx = v9516;

    // 0x140bb7de4: mov r10, r14
    r10 = v9516;

    // 0x140bb7e02: mov r14, r15
    r14 = v8685;

    // 0x140bb7e05: xor r14, r11
    r14 = v9563;

    // 0x140bb7e0c: mov rcx, r14
    rcx = v9574;

    // 0x140bb7e13: mov r15, r14
    r15 = v9574;

    // 0x140bb7e44: imul rax, r13
    rax = t402;

    // 0x140bb7e48: mov r15, qword ptr [rbp - 0x50]
    r15 = v6728;

    // 0x140bb7e4f: mov rbx, r12
    rbx = v9196;

    // 0x140bb7e55: lea rdx, [rsi + rax]
    rdx = t403;

    // 0x140bb7e59: add rdx, rdi
    rdx = t404;

    // 0x140bb7e66: sub r10, rdx
    r10 = t405;

    // 0x140bb7e86: mov r12, r15
    r12 = v9716;

    // 0x140bb7e93: mov r13, qword ptr [rbp - 0x58]
    r13 = v6417;

    // 0x140bb7e97: xor r13, r9
    r13 = t406;

    // 0x140bb7e9a: imul r13, r9
    r13 = t407;

    // 0x140bb7e9e: mov rcx, r13
    rcx = v9736;

    // 0x140bb7ea1: shr rcx, 0x3c
    rcx = t408;

    // 0x140bb7ea5: mov r14, r13
    r14 = v9736;

    // 0x140bb7ea8: shr r14, 0x20
    r14 = t409;

    // 0x140bb7eac: shr r14, cl
    r14 = t410;

    // 0x140bb7eb6: xor r14, r13
    r14 = t411;

    // 0x140bb7eb9: imul r14, r9
    r14 = t412;

    // 0x140bb7ebd: xor r14, qword ptr [rbp - 0x60]
    r14 = t413;

    // 0x140bb7ec1: sub r14, rdi
    r14 = t414;

    // 0x140bb7ec4: sub r14, rsi
    r14 = t415;

    // 0x140bb7ec7: sub r14, rax
    r14 = t416;

    // 0x140bb7eca: sub r14, r10
    r14 = v9813;

    // 0x140bb7ed7: add rax, r14
    rax = t417;

    // 0x140bb7eda: add rdx, qword ptr [rbp - 0x98]
    rdx = t418;

    // 0x140bb7ee1: add rdx, r10
    rdx = v9839;

    // 0x140bb7eee: add rcx, rdx
    rcx = t419;

    // 0x140bb7ef5: add rcx, rax
    rcx = v9857;

    // 0x140bb7efc: mov r11, qword ptr [rbp - 0x48]
    r11 = v6892;

    // 0x140bb7f00: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6879;

    // 0x140bb7f07: sub r10, r11
    r10 = t420;

    // 0x140bb7f0a: mov r15, qword ptr [rbp - 0x10]
    r15 = v8467;

    // 0x140bb7f0e: mov rsi, r15
    rsi = v9900;

    // 0x140bb7f11: imul rsi, r10
    rsi = t421;

    // 0x140bb7f15: lea rdx, [r11 + rsi]
    rdx = t422;

    // 0x140bb7f19: mov r13, qword ptr [rbp - 0x38]
    r13 = v8685;

    // 0x140bb7f1d: sub r13, rdx
    r13 = t423;

    // 0x140bb7f20: mov r14, qword ptr [rbp - 0x40]
    r14 = v8642;

    // 0x140bb7f24: imul r13, r14
    r13 = v9912;

    // 0x140bb7f28: add rsi, r13
    rsi = t424;

    // 0x140bb7f2b: sub r10, rsi
    r10 = t425;

    // 0x140bb7f2e: imul r8, r11
    r8 = t426;

    // 0x140bb7f32: sub r8, rsi
    r8 = t427;

    // 0x140bb7f35: mov rcx, rbx
    rcx = v9654;

    // 0x140bb7f3b: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6985;

    // 0x140bb7f42: mov rdi, r9
    rdi = v9964;

    // 0x140bb7f48: add rsi, r11
    rsi = t428;

    // 0x140bb7f4b: sub rdi, rsi
    rdi = t429;

    // 0x140bb7f4e: mov rcx, r10
    rcx = v9934;

    // 0x140bb7f51: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8787;

    // 0x140bb7f59: sub r8, rcx
    r8 = v9946;

    // 0x140bb7f5c: mov rax, qword ptr [rbp - 0x20]
    rax = v9219;

    // 0x140bb7f60: imul r8, rax
    r8 = v9999;

    // 0x140bb7f64: sub rdi, rcx
    rdi = v9983;

    // 0x140bb7f67: add rcx, r8
    rcx = v10009;

    // 0x140bb7f6a: sub rdi, r8
    rdi = t430;

    // 0x140bb7f6d: add r13, rdx
    r13 = t431;

    // 0x140bb7f70: sub r10, rcx
    r10 = t432;

    // 0x140bb7f73: add r13, rcx
    r13 = t433;

    // 0x140bb7f76: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9299;

    // 0x140bb7f7a: mov r8, rcx
    r8 = v10061;

    // 0x140bb7f7d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9683;

    // 0x140bb7f84: or r8, rdx
    r8 = v10063;

    // 0x140bb7f8b: imul r10, r8
    r10 = t434;

    // 0x140bb7f8f: sub rdi, r10
    rdi = t435;

    // 0x140bb7f92: add r13, r10
    r13 = t436;

    // 0x140bb7f99: add r13, rdi
    r13 = v10097;

    // 0x140bb7f9c: or rax, r14
    rax = v10007;

    // 0x140bb7f9f: or rax, rsi
    rax = v10117;

    // 0x140bb7fa2: or rax, r15
    rax = t437;

    // 0x140bb7fa5: or rax, rcx
    rax = t438;

    // 0x140bb7fac: mov r10, rax
    r10 = v10138;

    // 0x140bb7faf: or r10, rdx
    r10 = v10156;

    // 0x140bb7fb2: mov rsi, rdx
    rsi = v10065;

    // 0x140bb7fb5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6766;

    // 0x140bb7fbc: imul rcx, r10
    rcx = t439;

    // 0x140bb7fc0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6785;

    // 0x140bb7fc7: sub rdx, rcx
    rdx = t440;

    // 0x140bb7fca: add rcx, qword ptr [rbp - 0x68]
    rcx = t441;

    // 0x140bb7fd8: add rax, rcx
    rax = t442;

    // 0x140bb7fe3: add rax, rdx
    rax = v10193;

    // 0x140bb7ff4: imul r8, r11
    r8 = t443;

    // 0x140bb7ffa: mov cl, byte ptr [rbp - 2]
    rcx = t444;

    // 0x140bb7fff: mov al, byte ptr [rbp - 1]
    rax = t445;

    // 0x140bb8002: or al, cl
    rax = t445;

    // 0x140bb8004: and al, bl
    rax = t446;

    // 0x140bb8006: or r12, rsi
    r12 = v10165;

    // 0x140bb800d: movzx eax, al
    rax = t447;

    // 0x140bb8010: or rax, r12
    rax = v10288;

    // 0x140bb8013: imul r8, rax
    r8 = t448;

    // 0x140bb8017: add r8, qword ptr [rbp - 0xa8]
    r8 = t449;

    // 0x140bb801e: imul r10, qword ptr [rbp - 0xf8]
    r10 = t450;

    // 0x140bb8026: mov r11, r9
    r11 = v9964;

    // 0x140bb802c: mov r15, qword ptr [rbp - 0x90]
    r15 = v6959;

    // 0x140bb8033: or eax, r15d
    rax = t451;

    // 0x140bb8036: lea ebx, [r9 + r15]
    rbx = t452;

    // 0x140bb803a: mov esi, ebx
    rsi = t452;

    // 0x140bb8049: and esi, edx
    rsi = t453;

    // 0x140bb804d: mov rcx, r15
    rcx = v10317;

    // 0x140bb8050: shr rcx, 0x1c
    rcx = t454;

    // 0x140bb8054: mov rax, r9
    rax = v9964;

    // 0x140bb8061: lea edi, [rax + rcx]
    rdi = t455;

    // 0x140bb8064: or eax, ecx
    rax = t456;

    // 0x140bb806c: seta r14b
    r14 = t457;

    // 0x140bb8075: seta r12b
    r12 = t458;

    // 0x140bb8079: add edi, r14d
    rdi = t459;

    // 0x140bb807c: mov esi, edi
    rsi = t459;

    // 0x140bb807e: and esi, edx
    rsi = t460;

    // 0x140bb8080: sub edi, eax
    rdi = t461;

    // 0x140bb8082: sub edi, r12d
    rdi = t462;

    // 0x140bb8085: and edx, edi
    rdx = t463;

    // 0x140bb8087: shl rdi, 0x1c
    rdi = t464;

    // 0x140bb808b: or rbx, rdi
    rbx = v10483;

    // 0x140bb8092: shr r15, 0x38
    r15 = t465;

    // 0x140bb8099: or dil, r15b
    rdi = t466;

    // 0x140bb809f: seta r9b
    r9 = t467;

    // 0x140bb80a3: add ecx, r14d
    rcx = t468;

    // 0x140bb80ac: sete cl
    rcx = t469;

    // 0x140bb80af: and r14b, cl
    r14 = t470;

    // 0x140bb80b2: or r14b, r9b
    r14 = t471;

    // 0x140bb80b7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5537;

    // 0x140bb80be: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9869;

    // 0x140bb80c9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10216;

    // 0x140bb80d5: mov r13, rcx
    r13 = v10570;

    // 0x140bb80d8: seta cl
    rcx = t472;

    // 0x140bb80db: add eax, r12d
    rax = t473;

    // 0x140bb80de: neg eax
    rax = t474;

    // 0x140bb80e5: sete al
    rax = t475;

    // 0x140bb80e8: add r11b, r15b
    r11 = t466;

    // 0x140bb80eb: add r11b, r14b
    r11 = t476;

    // 0x140bb80ee: and r12b, al
    r12 = t477;

    // 0x140bb80f1: or r12b, cl
    r12 = t478;

    // 0x140bb80f4: add r12b, dil
    r12 = t479;

    // 0x140bb80f7: sub r11b, r12b
    r11 = t480;

    // 0x140bb8104: and rcx, rbx
    rcx = t481;

    // 0x140bb8107: movzx eax, r11b
    rax = t482;

    // 0x140bb810b: shl rax, 0x38
    rax = t483;

    // 0x140bb810f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6826;

    // 0x140bb8116: add rcx, rdi
    rcx = t484;

    // 0x140bb8119: sub rcx, r10
    rcx = t485;

    // 0x140bb811c: add rcx, rax
    rcx = t486;

    // 0x140bb811f: mov r15, qword ptr [rbp - 0x50]
    r15 = v9772;

    // 0x140bb8131: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6806;

    // 0x140bb813b: add r10, rax
    r10 = t487;

    // 0x140bb813e: add r10, rcx
    r10 = v10761;

    // 0x140bb8148: mov r8, qword ptr [rbp - 0x70]
    r8 = v6933;

    // 0x140bb814c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7886;

    // 0x140bb8153: sub r8, rcx
    r8 = t488;

    // 0x140bb8156: imul r8, qword ptr [rbp - 0x58]
    r8 = t489;

    // 0x140bb815b: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6291;

    // 0x140bb8162: sub rdx, rcx
    rdx = t490;

    // 0x140bb8165: add rcx, r8
    rcx = t491;

    // 0x140bb8168: sub rdx, r8
    rdx = t492;

    // 0x140bb8170: add rdx, rcx
    rdx = v10814;

    // 0x140bb817a: mov r10, qword ptr [rbp - 0x110]
    r10 = v6972;

    // 0x140bb8181: mov rdx, rsi
    rdx = v10751;

    // 0x140bb8184: sub r10, rsi
    r10 = t493;

    // 0x140bb8191: lea rcx, [r10 + r8]
    rcx = t494;

    // 0x140bb8195: mov r14, qword ptr [rbp - 0x10]
    r14 = v8467;

    // 0x140bb8199: imul rcx, r14
    rcx = t495;

    // 0x140bb819d: add rdx, rcx
    rdx = t496;

    // 0x140bb81a0: mov r9, qword ptr [rbp - 0x118]
    r9 = v6946;

    // 0x140bb81a7: sub r9, rdx
    r9 = t497;

    // 0x140bb81aa: lea rdx, [r9 + r8]
    rdx = t498;

    // 0x140bb81ae: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8642;

    // 0x140bb81b2: imul rdx, rbx
    rdx = v10893;

    // 0x140bb81b6: sub r10, rcx
    r10 = t499;

    // 0x140bb81b9: sub r10, rdx
    r10 = t500;

    // 0x140bb81bc: lea rsi, [r10 + r8]
    rsi = t501;

    // 0x140bb81c0: mov r11, qword ptr [rbp - 0x30]
    r11 = v8787;

    // 0x140bb81c8: sub r8, rsi
    r8 = v10865;

    // 0x140bb81cb: add r9, r8
    r9 = t502;

    // 0x140bb81ce: add r8, r10
    r8 = t503;

    // 0x140bb81d1: add rdi, qword ptr [rbp - 0x38]
    rdi = v10717;

    // 0x140bb81d5: sub rdi, rdx
    rdi = t504;

    // 0x140bb81d8: sub rdi, rcx
    rdi = t505;

    // 0x140bb81db: add rcx, rax
    rcx = t506;

    // 0x140bb81de: sub r9, rdx
    r9 = t507;

    // 0x140bb81e1: add rcx, rdx
    rcx = t508;

    // 0x140bb81e4: mov r10, qword ptr [rbp - 0x20]
    r10 = v9219;

    // 0x140bb81e8: imul r9, r10
    r9 = v10981;

    // 0x140bb81ec: sub rdi, r9
    rdi = t509;

    // 0x140bb81ef: sub rdi, rsi
    rdi = v11003;

    // 0x140bb81f2: add rcx, rsi
    rcx = v10989;

    // 0x140bb81f5: sub r8, r9
    r8 = t510;

    // 0x140bb81f8: add rcx, r9
    rcx = t511;

    // 0x140bb81fb: mov r9, qword ptr [rbp - 0x60]
    r9 = v10067;

    // 0x140bb81ff: imul r8, r9
    r8 = t512;

    // 0x140bb8203: sub rdi, r8
    rdi = t513;

    // 0x140bb8206: add rcx, r8
    rcx = t514;

    // 0x140bb820d: add rcx, rdi
    rcx = v11057;

    // 0x140bb8217: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8301;

    // 0x140bb821e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8858;

    // 0x140bb8225: sub rdx, rcx
    rdx = t515;

    // 0x140bb8232: add rax, rdx
    rax = t516;

    // 0x140bb8239: add rax, rcx
    rax = v11088;

    // 0x140bb823c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9330;

    // 0x140bb8243: sub rdx, rax
    rdx = t517;

    // 0x140bb8250: add rcx, rdx
    rcx = t518;

    // 0x140bb8253: imul rcx, qword ptr [rbp - 0x28]
    rcx = t519;

    // 0x140bb8258: add rcx, rax
    rcx = t520;

    // 0x140bb8265: sub rax, rcx
    rax = t521;

    // 0x140bb8270: add rcx, qword ptr [rbp - 0x98]
    rcx = t522;

    // 0x140bb8281: add rdx, rcx
    rdx = t523;

    // 0x140bb8284: add rdx, rax
    rdx = v11178;

    // 0x140bb829f: mov rdx, r14
    rdx = v10869;

    // 0x140bb82a2: imul r8, r14
    r8 = t524;

    // 0x140bb82b0: add rax, r8
    rax = t525;

    // 0x140bb82b3: imul rax, rbx
    rax = v11223;

    // 0x140bb82b7: sub r8, rax
    r8 = t526;

    // 0x140bb82c4: add rcx, r8
    rcx = t527;

    // 0x140bb82cb: sub r8, rcx
    r8 = v11235;

    // 0x140bb82d8: add rsi, r8
    rsi = t528;

    // 0x140bb82db: imul rsi, r10
    rsi = v11267;

    // 0x140bb82e9: imul rdx, rdi
    rdx = t529;

    // 0x140bb82ed: sub r8, rsi
    r8 = t530;

    // 0x140bb82f0: add rdi, r8
    rdi = t531;

    // 0x140bb82f3: imul rdi, r9
    rdi = t532;

    // 0x140bb82f7: sub r8, rdi
    r8 = t533;

    // 0x140bb82fa: mov r9, r8
    r9 = v11305;

    // 0x140bb8307: add r8, r9
    r8 = t534;

    // 0x140bb830e: add rdx, qword ptr [rbp - 0x78]
    rdx = t535;

    // 0x140bb8312: add rdx, rax
    rdx = t536;

    // 0x140bb8315: add rdx, rcx
    rdx = v11337;

    // 0x140bb8318: add rdx, rsi
    rdx = t537;

    // 0x140bb831b: add rdx, rdi
    rdx = t538;

    // 0x140bb831e: add rdx, r8
    rdx = v11361;

    // 0x140bb8321: add rdx, qword ptr [rbp - 0x18]
    rdx = t539;

    // 0x140bb832f: add rax, rdx
    rax = t540;

    // 0x140bb8332: mov r12, r13
    r12 = v10620;

    // 0x140bb833c: pop rbp
    rbp = v6230;

    // 0x14048f77f: mov rsp, r12
    rsp = v11395;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10109;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10596;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10301;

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
    r9 = v10769;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10834;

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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11069;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c7aa2: mov rdi, rdx
    rdi = v11479;

    // 0x1401c7aa5: mov rsi, rcx
    rsi = v11423;

    // 0x1401c7ab2: mov r14, rdx
    r14 = v11479;

    // 0x1401c7ab5: imul r14, rax
    r14 = t541;

    // 0x1401c7ab9: mov rdx, r14
    rdx = v11565;

    // 0x1401c7abc: shr rdx, 0x20
    rdx = t542;

    // 0x1401c7ac0: mov rcx, r14
    rcx = v11565;

    // 0x1401c7ac3: shr rcx, 0x3c
    rcx = t543;

    // 0x1401c7ac7: shr rdx, cl
    rdx = t544;

    // 0x1401c7ad3: xor r14, rdx
    r14 = t545;

    // 0x1401c7ad6: imul r14, rax
    r14 = t546;

    // 0x1401c7ada: xor r14, rdi
    r14 = t547;

    // 0x1401c7b31: mov rdx, qword ptr [rsi + 0x18]
    rdx = t548;

    // 0x1401c7b9c: mov rbx, qword ptr [rsi]
    rbx = t549;

    // 0x1401c7c7a: imul r14, rax
    r14 = t550;

    // 0x1401c7c88: xor r8, r14
    r8 = t551;

    // 0x1401c7c8b: mov rcx, rsi
    rcx = v11559;

    // 0x1401c7c94: pop rbx
    rbx = v11473;

    // 0x1401c7c95: pop rdi
    rdi = v11475;

    // 0x1401c7c96: pop rsi
    rsi = v11443;

    // 0x1401c7c97: pop r14
    r14 = v11435;

    // 0x14027c200: mov rax, rcx
    rax = v11664;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef70;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t552;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t553;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t554;
    *(uint8_t*)0x7fff001fee4e = t555;
    *(uint8_t*)0x7fff001fee4d = t556;
    *(uint8_t*)0x7fff001fee4c = t557;
    *(uint8_t*)0x7fff001fee4b = t558;
    *(uint8_t*)0x7fff001fee4a = t559;
    *(uint8_t*)0x7fff001fee49 = t560;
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
    *(uint8_t*)0x7fff001fee77 = t561;
    *(uint8_t*)0x7fff001fee76 = t562;
    *(uint8_t*)0x7fff001fee75 = t563;
    *(uint8_t*)0x7fff001fee74 = t564;
    *(uint8_t*)0x7fff001fee73 = t565;
    *(uint8_t*)0x7fff001fee72 = t566;
    *(uint8_t*)0x7fff001fee71 = t567;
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
    *(uint8_t*)0x7fff001fee97 = t568;
    *(uint8_t*)0x7fff001fee96 = t569;
    *(uint8_t*)0x7fff001fee95 = t570;
    *(uint8_t*)0x7fff001fee94 = t571;
    *(uint8_t*)0x7fff001fee93 = t572;
    *(uint8_t*)0x7fff001fee92 = t573;
    *(uint8_t*)0x7fff001fee91 = t574;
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
    *(uint8_t*)0x7fff001feecf = t575;
    *(uint8_t*)0x7fff001feece = t576;
    *(uint8_t*)0x7fff001feecd = t577;
    *(uint8_t*)0x7fff001feecc = t578;
    *(uint8_t*)0x7fff001feecb = t579;
    *(uint8_t*)0x7fff001feeca = t580;
    *(uint8_t*)0x7fff001feec9 = t581;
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
    *(uint8_t*)0x7fff001fee27 = t582;
    *(uint8_t*)0x7fff001fee26 = t583;
    *(uint8_t*)0x7fff001fee25 = t584;
    *(uint8_t*)0x7fff001fee24 = t585;
    *(uint8_t*)0x7fff001fee23 = t586;
    *(uint8_t*)0x7fff001fee22 = t587;
    *(uint8_t*)0x7fff001fee21 = t588;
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
    *(uint8_t*)0x7fff001fef2f = t589;
    *(uint8_t*)0x7fff001fef2e = t590;
    *(uint8_t*)0x7fff001fef2d = t591;
    *(uint8_t*)0x7fff001fef2c = t592;
    *(uint8_t*)0x7fff001fef2b = t593;
    *(uint8_t*)0x7fff001fef2a = t594;
    *(uint8_t*)0x7fff001fef29 = t595;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t596;
    *(uint8_t*)0x7fff001fef3e = t597;
    *(uint8_t*)0x7fff001fef3d = t598;
    *(uint8_t*)0x7fff001fef3c = t599;
    *(uint8_t*)0x7fff001fef3b = t600;
    *(uint8_t*)0x7fff001fef3a = t601;
    *(uint8_t*)0x7fff001fef39 = t602;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t603;
    *(uint8_t*)0x7fff001fef46 = t604;
    *(uint8_t*)0x7fff001fef45 = t605;
    *(uint8_t*)0x7fff001fef44 = t606;
    *(uint8_t*)0x7fff001fef43 = t607;
    *(uint8_t*)0x7fff001fef42 = t608;
    *(uint8_t*)0x7fff001fef41 = t609;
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
    *(uint8_t*)0x7fff001fef67 = t610;
    *(uint8_t*)0x7fff001fef66 = t611;
    *(uint8_t*)0x7fff001fef65 = t612;
    *(uint8_t*)0x7fff001fef64 = t613;
    *(uint8_t*)0x7fff001fef63 = t614;
    *(uint8_t*)0x7fff001fef62 = t615;
    *(uint8_t*)0x7fff001fef61 = t616;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t617;
    *(uint8_t*)0x7fff001fef96 = t618;
    *(uint8_t*)0x7fff001fef95 = t619;
    *(uint8_t*)0x7fff001fef94 = t620;
    *(uint8_t*)0x7fff001fef93 = t621;
    *(uint8_t*)0x7fff001fef92 = t622;
    *(uint8_t*)0x7fff001fef91 = t623;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t624;
    *(uint8_t*)0x7fff001fef9e = t625;
    *(uint8_t*)0x7fff001fef9d = t626;
    *(uint8_t*)0x7fff001fef9c = t627;
    *(uint8_t*)0x7fff001fef9b = t628;
    *(uint8_t*)0x7fff001fef9a = t629;
    *(uint8_t*)0x7fff001fef99 = t630;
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
    *(uint8_t*)0x7fff001fefb7 = t631;
    *(uint8_t*)0x7fff001fefb6 = t632;
    *(uint8_t*)0x7fff001fefb5 = t633;
    *(uint8_t*)0x7fff001fefb4 = t634;
    *(uint8_t*)0x7fff001fefb3 = t635;
    *(uint8_t*)0x7fff001fefb2 = t636;
    *(uint8_t*)0x7fff001fefb1 = t637;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b5612: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a89970: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a89981: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410bc956: push rbp
    *(uint8_t*)0x7fff001fee37 = t610;
    *(uint8_t*)0x7fff001fee36 = t611;
    *(uint8_t*)0x7fff001fee35 = t612;
    *(uint8_t*)0x7fff001fee34 = t613;
    *(uint8_t*)0x7fff001fee33 = t614;
    *(uint8_t*)0x7fff001fee32 = t615;
    *(uint8_t*)0x7fff001fee31 = t616;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410bc982: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x923c2f73ec244098;

    // 0x1410bc98b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x1410bc997: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2835;

    // 0x1410bc9a7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa82c582bc2bc042c;

    // 0x1410bc9ad: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x1410bc9be: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa82c582bc2bc042b;

    // 0x1410bc9c8: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v2897;

    // 0x1410bc9d5: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2910;

    // 0x1410bca0f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4726c92c704b681f;

    // 0x1410bca22: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4726c92c704b6820;

    // 0x1410bca9c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t638;
    *(uint8_t*)0x7fff001fedf6 = t639;
    *(uint8_t*)0x7fff001fedf5 = t640;
    *(uint8_t*)0x7fff001fedf4 = t641;
    *(uint8_t*)0x7fff001fedf3 = t642;
    *(uint8_t*)0x7fff001fedf2 = t643;
    *(uint8_t*)0x7fff001fedf1 = t644;
    *(uint64_t*)0x7fff001fedf0 = v3026;

    // 0x1410bcacf: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t645;
    *(uint8_t*)0x7fff001fee26 = t646;
    *(uint8_t*)0x7fff001fee25 = t647;
    *(uint8_t*)0x7fff001fee24 = t648;
    *(uint8_t*)0x7fff001fee23 = t649;
    *(uint8_t*)0x7fff001fee22 = t650;
    *(uint8_t*)0x7fff001fee21 = t651;
    *(uint64_t*)0x7fff001fee20 = v3122;

    // 0x1410bcb12: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3020;

    // 0x1410bcb26: cmp r14, rcx
    *(bytes<0>*)<sym> = t652;

    // 0x1410bcb32: movzx ecx, bl
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x1410bcb35: and edi, ecx
    *(bytes<0>*)<sym> = t655;

    // 0x1410bcb37: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t656;
    *(uint8_t*)0x7fff001fedee = t657;
    *(uint8_t*)0x7fff001feded = t658;
    *(uint8_t*)0x7fff001fedec = t659;
    *(uint8_t*)0x7fff001fedeb = t660;
    *(uint8_t*)0x7fff001fedea = t661;
    *(uint8_t*)0x7fff001fede9 = t662;
    *(uint64_t*)0x7fff001fede8 = v3335;

    // 0x1410bcb45: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3359;

    // 0x1410bcb70: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t663;
    *(uint8_t*)0x7fff001fed96 = t664;
    *(uint8_t*)0x7fff001fed95 = t665;
    *(uint8_t*)0x7fff001fed94 = t666;
    *(uint8_t*)0x7fff001fed93 = t667;
    *(uint8_t*)0x7fff001fed92 = t668;
    *(uint8_t*)0x7fff001fed91 = t669;
    *(uint64_t*)0x7fff001fed90 = v3407;

    // 0x1410bcb7b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3422;

    // 0x1410bcb84: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t670;
    *(uint8_t*)0x7fff001fedc6 = t671;
    *(uint8_t*)0x7fff001fedc5 = t672;
    *(uint8_t*)0x7fff001fedc4 = t673;
    *(uint8_t*)0x7fff001fedc3 = t674;
    *(uint8_t*)0x7fff001fedc2 = t675;
    *(uint8_t*)0x7fff001fedc1 = t676;
    *(uint64_t*)0x7fff001fedc0 = v3435;

    // 0x1410bcb8d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t677;
    *(uint8_t*)0x7fff001feda6 = t678;
    *(uint8_t*)0x7fff001feda5 = t679;
    *(uint8_t*)0x7fff001feda4 = t680;
    *(uint8_t*)0x7fff001feda3 = t681;
    *(uint8_t*)0x7fff001feda2 = t682;
    *(uint8_t*)0x7fff001feda1 = t683;
    *(uint64_t*)0x7fff001feda0 = v3448;

    // 0x1410bcba9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t684;
    *(uint8_t*)0x7fff001fed8e = t685;
    *(uint8_t*)0x7fff001fed8d = t686;
    *(uint8_t*)0x7fff001fed8c = t687;
    *(uint8_t*)0x7fff001fed8b = t688;
    *(uint8_t*)0x7fff001fed8a = t689;
    *(uint8_t*)0x7fff001fed89 = t690;
    *(uint64_t*)0x7fff001fed88 = v3465;

    // 0x1410bcbb8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t691;
    *(uint8_t*)0x7fff001fedae = t692;
    *(uint8_t*)0x7fff001fedad = t693;
    *(uint8_t*)0x7fff001fedac = t694;
    *(uint8_t*)0x7fff001fedab = t695;
    *(uint8_t*)0x7fff001fedaa = t696;
    *(uint8_t*)0x7fff001feda9 = t697;
    *(uint64_t*)0x7fff001feda8 = v3478;

    // 0x1410bcbc7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t698;
    *(uint8_t*)0x7fff001fed86 = t699;
    *(uint8_t*)0x7fff001fed85 = t700;
    *(uint8_t*)0x7fff001fed84 = t701;
    *(uint8_t*)0x7fff001fed83 = t702;
    *(uint8_t*)0x7fff001fed82 = t703;
    *(uint8_t*)0x7fff001fed81 = t704;
    *(uint64_t*)0x7fff001fed80 = v3491;

    // 0x1410bcbd8: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1410bcbe0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3517;

    // 0x1410bcc1e: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3581;

    // 0x1410bcd1a: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed70 = v3848;

    // 0x1410bcdf1: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t705;
    *(uint8_t*)0x7fff001fedce = t706;
    *(uint8_t*)0x7fff001fedcd = t707;
    *(uint8_t*)0x7fff001fedcc = t708;
    *(uint8_t*)0x7fff001fedcb = t709;
    *(uint8_t*)0x7fff001fedca = t710;
    *(uint8_t*)0x7fff001fedc9 = t711;
    *(uint64_t*)0x7fff001fedc8 = v4105;

    // 0x1410bce44: cmp r13, rax
    *(bytes<0>*)<sym> = t712;

    // 0x1410bce4f: and eax, edi
    *(bytes<0>*)<sym> = t713;

    // 0x1410bce54: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t714;
    *(uint8_t*)0x7fff001fedd6 = t715;
    *(uint8_t*)0x7fff001fedd5 = t716;
    *(uint8_t*)0x7fff001fedd4 = t717;
    *(uint8_t*)0x7fff001fedd3 = t718;
    *(uint8_t*)0x7fff001fedd2 = t719;
    *(uint8_t*)0x7fff001fedd1 = t720;
    *(uint64_t*)0x7fff001fedd0 = v4222;

    // 0x1410bcf0d: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4437;

    // 0x1410bcf6a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x28b0a19aec90904a;

    // 0x1410bcf9d: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4606;

    // 0x1410bd083: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4886;

    // 0x1410bd0ce: cmp r14, rcx
    *(bytes<0>*)<sym> = t721;

    // 0x1410bd0da: movzx ecx, dil
    *(bytes<0>*)<sym> = t722;
    *(bytes<0>*)<sym> = t723;

    // 0x1410bd0de: and esi, ecx
    *(bytes<0>*)<sym> = t724;

    // 0x1410bd0e3: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t725;
    *(uint8_t*)0x7fff001fee0e = t726;
    *(uint8_t*)0x7fff001fee0d = t727;
    *(uint8_t*)0x7fff001fee0c = t728;
    *(uint8_t*)0x7fff001fee0b = t729;
    *(uint8_t*)0x7fff001fee0a = t730;
    *(uint8_t*)0x7fff001fee09 = t731;
    *(uint64_t*)0x7fff001fee08 = v4996;

    // 0x1410bd17b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5207;

    // 0x1410bd1bf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t732;
    *(uint8_t*)0x7fff001fee26 = t733;
    *(uint8_t*)0x7fff001fee25 = t734;
    *(uint8_t*)0x7fff001fee24 = t735;
    *(uint8_t*)0x7fff001fee23 = t736;
    *(uint8_t*)0x7fff001fee22 = t737;
    *(uint8_t*)0x7fff001fee21 = t738;
    *(uint64_t*)0x7fff001fee20 = v5284;

    // 0x1410bd288: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t739;
    *(uint8_t*)0x7fff001fee46 = t740;
    *(uint8_t*)0x7fff001fee45 = t741;
    *(uint8_t*)0x7fff001fee44 = t742;
    *(uint8_t*)0x7fff001fee43 = t743;
    *(uint8_t*)0x7fff001fee42 = t744;
    *(uint8_t*)0x7fff001fee41 = t745;
    *(uint64_t*)0x7fff001fee40 = v5539;

    // 0x1410bd28c: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t746;
    *(uint8_t*)0x7fff001fee4e = t747;
    *(uint8_t*)0x7fff001fee4d = t748;
    *(uint8_t*)0x7fff001fee4c = t749;
    *(uint8_t*)0x7fff001fee4b = t750;
    *(uint8_t*)0x7fff001fee4a = t751;
    *(uint8_t*)0x7fff001fee49 = t752;
    *(uint64_t*)0x7fff001fee48 = v5529;

    // 0x1410bd2ac: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t753;
    *(uint8_t*)0x7fff001fee76 = t754;
    *(uint8_t*)0x7fff001fee75 = t755;
    *(uint8_t*)0x7fff001fee74 = t756;
    *(uint8_t*)0x7fff001fee73 = t757;
    *(uint8_t*)0x7fff001fee72 = t758;
    *(uint8_t*)0x7fff001fee71 = t759;
    *(uint64_t*)0x7fff001fee70 = v5586;

    // 0x1410bd2e3: or r15d, r9d
    *(bytes<0>*)<sym> = t760;

    // 0x1410bd2e6: cmp rax, rdx
    *(bytes<0>*)<sym> = v5639;

    // 0x1410bd2e9: adc ebx, r9d
    *(bytes<0>*)<sym> = t761;

    // 0x1410bd2ef: cmp rax, rcx
    *(bytes<0>*)<sym> = v5639;

    // 0x1410bd2f2: sbb ebx, r15d
    *(bytes<0>*)<sym> = t762;

    // 0x1410bd2fc: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t763;
    *(uint8_t*)0x7fff001fee8e = t764;
    *(uint8_t*)0x7fff001fee8d = t765;
    *(uint8_t*)0x7fff001fee8c = t766;
    *(uint8_t*)0x7fff001fee8b = t767;
    *(uint8_t*)0x7fff001fee8a = t768;
    *(uint8_t*)0x7fff001fee89 = t769;
    *(uint64_t*)0x7fff001fee88 = v5711;

    // 0x1410bd319: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t770;
    *(uint8_t*)0x7fff001fef2e = t771;
    *(uint8_t*)0x7fff001fef2d = t772;
    *(uint8_t*)0x7fff001fef2c = t773;
    *(uint8_t*)0x7fff001fef2b = t774;
    *(uint8_t*)0x7fff001fef2a = t775;
    *(uint8_t*)0x7fff001fef29 = t776;
    *(uint64_t*)0x7fff001fef28 = v5752;

    // 0x1410bd339: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t777;
    *(uint8_t*)0x7fff001fefb6 = t778;
    *(uint8_t*)0x7fff001fefb5 = t779;
    *(uint8_t*)0x7fff001fefb4 = t780;
    *(uint8_t*)0x7fff001fefb3 = t781;
    *(uint8_t*)0x7fff001fefb2 = t782;
    *(uint8_t*)0x7fff001fefb1 = t783;
    *(uint64_t*)0x7fff001fefb0 = v5787;

    // 0x1410bd3d5: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t784;
    *(uint8_t*)0x7fff001fefde = t785;
    *(uint8_t*)0x7fff001fefdd = t786;
    *(uint8_t*)0x7fff001fefdc = t787;
    *(uint8_t*)0x7fff001fefdb = t788;
    *(uint8_t*)0x7fff001fefda = t789;
    *(uint8_t*)0x7fff001fefd9 = t790;
    *(uint64_t*)0x7fff001fefd8 = v5970;

    // 0x1410bd3ea: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5991;

    // 0x140bb7339: push rbp
    *(uint8_t*)0x7fff001fee37 = t791;
    *(uint8_t*)0x7fff001fee36 = t792;
    *(uint8_t*)0x7fff001fee35 = t793;
    *(uint8_t*)0x7fff001fee34 = t794;
    *(uint8_t*)0x7fff001fee33 = t795;
    *(uint8_t*)0x7fff001fee32 = t796;
    *(uint8_t*)0x7fff001fee31 = t797;
    *(uint64_t*)0x7fff001fee30 = v6230;

    // 0x140bb734c: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v6257;

    // 0x140bb7365: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcf71939cf8139a22;

    // 0x140bb7374: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t798;
    *(uint8_t*)0x7fff001fed16 = t799;
    *(uint8_t*)0x7fff001fed15 = t800;
    *(uint8_t*)0x7fff001fed14 = t801;
    *(uint8_t*)0x7fff001fed13 = t802;
    *(uint8_t*)0x7fff001fed12 = t803;
    *(uint8_t*)0x7fff001fed11 = t804;
    *(uint64_t*)0x7fff001fed10 = v6291;

    // 0x140bb7385: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6306;

    // 0x140bb73a6: mov ecx, edx
    *(bytes<0>*)<sym> = t805;

    // 0x140bb73a8: shr ecx, 1
    *(bytes<0>*)<sym> = t806;

    // 0x140bb73aa: and ecx, 0x7f
    *(bytes<0>*)<sym> = t807;

    // 0x140bb7424: cmp rbx, rcx
    *(bytes<0>*)<sym> = t808;

    // 0x140bb7438: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t809;
    *(uint8_t*)0x7fff001fedde = t810;
    *(uint8_t*)0x7fff001feddd = t811;
    *(uint8_t*)0x7fff001feddc = t812;
    *(uint8_t*)0x7fff001feddb = t813;
    *(uint8_t*)0x7fff001fedda = t814;
    *(uint8_t*)0x7fff001fedd9 = t815;
    *(uint64_t*)0x7fff001fedd8 = v6417;

    // 0x140bb745b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t816;
    *(uint8_t*)0x7fff001fedd6 = t817;
    *(uint8_t*)0x7fff001fedd5 = t818;
    *(uint8_t*)0x7fff001fedd4 = t819;
    *(uint8_t*)0x7fff001fedd3 = t820;
    *(uint8_t*)0x7fff001fedd2 = t821;
    *(uint8_t*)0x7fff001fedd1 = t822;
    *(uint64_t*)0x7fff001fedd0 = v6462;

    // 0x140bb746e: cmp rbx, rcx
    *(bytes<0>*)<sym> = t823;

    // 0x140bb7499: and edx, edi
    *(bytes<0>*)<sym> = t824;

    // 0x140bb749b: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = t825;
    *(uint8_t*)0x7fff001fedb2 = t826;
    *(uint8_t*)0x7fff001fedb1 = t827;
    *(uint32_t*)0x7fff001fedb0 = v6652;

    // 0x140bb74b2: cmp rbx, rcx
    *(bytes<0>*)<sym> = t828;

    // 0x140bb74bd: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t829;
    *(uint32_t*)0x7fff001fedb4 = t830;

    // 0x140bb74c3: and r10d, ecx
    *(bytes<0>*)<sym> = t831;

    // 0x140bb74e1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v6736;

    // 0x140bb74fa: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t832;
    *(uint8_t*)0x7fff001fed4e = t833;
    *(uint8_t*)0x7fff001fed4d = t834;
    *(uint8_t*)0x7fff001fed4c = t835;
    *(uint8_t*)0x7fff001fed4b = t836;
    *(uint8_t*)0x7fff001fed4a = t837;
    *(uint8_t*)0x7fff001fed49 = t838;
    *(uint64_t*)0x7fff001fed48 = v6766;

    // 0x140bb7509: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t839;
    *(uint8_t*)0x7fff001fed46 = t840;
    *(uint8_t*)0x7fff001fed45 = t841;
    *(uint8_t*)0x7fff001fed44 = t842;
    *(uint8_t*)0x7fff001fed43 = t843;
    *(uint8_t*)0x7fff001fed42 = t844;
    *(uint8_t*)0x7fff001fed41 = t845;
    *(uint64_t*)0x7fff001fed40 = v6785;

    // 0x140bb751d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x82;
    *(uint8_t*)0x7fff001fed2e = 0x3b;
    *(uint8_t*)0x7fff001fed2d = 0xa8;
    *(uint8_t*)0x7fff001fed2c = 0xae;
    *(uint8_t*)0x7fff001fed2b = 0xc6;
    *(uint8_t*)0x7fff001fed2a = 0x36;
    *(uint8_t*)0x7fff001fed29 = 0xcb;
    *(uint64_t*)0x7fff001fed28 = v6806;

    // 0x140bb7531: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x26;
    *(uint8_t*)0x7fff001fed36 = 0xee;
    *(uint8_t*)0x7fff001fed35 = 0x6;
    *(uint8_t*)0x7fff001fed34 = 0xae;
    *(uint8_t*)0x7fff001fed33 = 0xe;
    *(uint8_t*)0x7fff001fed32 = 0x3e;
    *(uint8_t*)0x7fff001fed31 = 0x6a;
    *(uint64_t*)0x7fff001fed30 = v6826;

    // 0x140bb7543: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t846;
    *(uint8_t*)0x7fff001fed3e = t847;
    *(uint8_t*)0x7fff001fed3d = t848;
    *(uint8_t*)0x7fff001fed3c = t849;
    *(uint8_t*)0x7fff001fed3b = t850;
    *(uint8_t*)0x7fff001fed3a = t851;
    *(uint8_t*)0x7fff001fed39 = t852;
    *(uint64_t*)0x7fff001fed38 = v6847;

    // 0x140bb754e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t853;
    *(uint8_t*)0x7fff001fed9e = t854;
    *(uint8_t*)0x7fff001fed9d = t855;
    *(uint8_t*)0x7fff001fed9c = t856;
    *(uint8_t*)0x7fff001fed9b = t857;
    *(uint8_t*)0x7fff001fed9a = t858;
    *(uint8_t*)0x7fff001fed99 = t859;
    *(uint64_t*)0x7fff001fed98 = v6866;

    // 0x140bb755a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t860;
    *(uint8_t*)0x7fff001fed5e = t861;
    *(uint8_t*)0x7fff001fed5d = t862;
    *(uint8_t*)0x7fff001fed5c = t863;
    *(uint8_t*)0x7fff001fed5b = t864;
    *(uint8_t*)0x7fff001fed5a = t865;
    *(uint8_t*)0x7fff001fed59 = t866;
    *(uint64_t*)0x7fff001fed58 = v6879;

    // 0x140bb7566: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t867;
    *(uint8_t*)0x7fff001fedee = t868;
    *(uint8_t*)0x7fff001feded = t869;
    *(uint8_t*)0x7fff001fedec = t870;
    *(uint8_t*)0x7fff001fedeb = t871;
    *(uint8_t*)0x7fff001fedea = t872;
    *(uint8_t*)0x7fff001fede9 = t873;
    *(uint64_t*)0x7fff001fede8 = v6892;

    // 0x140bb756f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t874;
    *(uint8_t*)0x7fff001fedf6 = t875;
    *(uint8_t*)0x7fff001fedf5 = t876;
    *(uint8_t*)0x7fff001fedf4 = t877;
    *(uint8_t*)0x7fff001fedf3 = t878;
    *(uint8_t*)0x7fff001fedf2 = t879;
    *(uint8_t*)0x7fff001fedf1 = t880;
    *(uint64_t*)0x7fff001fedf0 = v6905;

    // 0x140bb757b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t881;
    *(uint8_t*)0x7fff001fee16 = t882;
    *(uint8_t*)0x7fff001fee15 = t883;
    *(uint8_t*)0x7fff001fee14 = t884;
    *(uint8_t*)0x7fff001fee13 = t885;
    *(uint8_t*)0x7fff001fee12 = t886;
    *(uint8_t*)0x7fff001fee11 = t887;
    *(uint64_t*)0x7fff001fee10 = v6918;

    // 0x140bb758f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6933;

    // 0x140bb759b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t888;
    *(uint8_t*)0x7fff001fed1e = t889;
    *(uint8_t*)0x7fff001fed1d = t890;
    *(uint8_t*)0x7fff001fed1c = t891;
    *(uint8_t*)0x7fff001fed1b = t892;
    *(uint8_t*)0x7fff001fed1a = t893;
    *(uint8_t*)0x7fff001fed19 = t894;
    *(uint64_t*)0x7fff001fed18 = v6946;

    // 0x140bb75aa: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t895;
    *(uint8_t*)0x7fff001feda6 = t896;
    *(uint8_t*)0x7fff001feda5 = t897;
    *(uint8_t*)0x7fff001feda4 = t898;
    *(uint8_t*)0x7fff001feda3 = t899;
    *(uint8_t*)0x7fff001feda2 = t900;
    *(uint8_t*)0x7fff001feda1 = t901;
    *(uint64_t*)0x7fff001feda0 = v6959;

    // 0x140bb75b9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t902;
    *(uint8_t*)0x7fff001fed26 = t903;
    *(uint8_t*)0x7fff001fed25 = t904;
    *(uint8_t*)0x7fff001fed24 = t905;
    *(uint8_t*)0x7fff001fed23 = t906;
    *(uint8_t*)0x7fff001fed22 = t907;
    *(uint8_t*)0x7fff001fed21 = t908;
    *(uint64_t*)0x7fff001fed20 = v6972;

    // 0x140bb75c4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6985;

    // 0x140bb75f9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfa1077c33b0612b;

    // 0x140bb75fc: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140bb760c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfa1077c33b0612c;

    // 0x140bb761f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2258167881536606;

    // 0x140bb7626: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7085;

    // 0x140bb7634: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2258167881536605;

    // 0x140bb763d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7066;

    // 0x140bb7686: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v6728;

    // 0x140bb7691: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7232;

    // 0x140bb76af: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xa9;
    *(uint8_t*)0x7fff001fed96 = 0xda;
    *(uint8_t*)0x7fff001fed95 = 0xaf;
    *(uint8_t*)0x7fff001fed94 = 0xe9;
    *(uint8_t*)0x7fff001fed93 = 0xb8;
    *(uint8_t*)0x7fff001fed92 = 0x22;
    *(uint8_t*)0x7fff001fed91 = 0xaa;
    *(uint64_t*)0x7fff001fed90 = v6270;

    // 0x140bb7741: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7448;

    // 0x140bb779a: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v5537;

    // 0x140bb77e9: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t909;
    *(uint8_t*)0x7fff001fee26 = t910;
    *(uint8_t*)0x7fff001fee25 = t911;
    *(uint8_t*)0x7fff001fee24 = t912;
    *(uint8_t*)0x7fff001fee23 = t913;
    *(uint8_t*)0x7fff001fee22 = t914;
    *(uint8_t*)0x7fff001fee21 = t915;
    *(uint64_t*)0x7fff001fee20 = v7661;

    // 0x140bb780b: cmp rdx, r8
    *(bytes<0>*)<sym> = v7549;

    // 0x140bb781b: cmp r11, r8
    *(bytes<0>*)<sym> = v7617;

    // 0x140bb7836: cmp r14, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t916;

    // 0x140bb783a: adc r12d, r13d
    *(bytes<0>*)<sym> = t917;

    // 0x140bb784d: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb7885: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t918;
    *(uint8_t*)0x7fff001fed6e = t919;
    *(uint8_t*)0x7fff001fed6d = t920;
    *(uint8_t*)0x7fff001fed6c = t921;
    *(uint8_t*)0x7fff001fed6b = t922;
    *(uint8_t*)0x7fff001fed6a = t923;
    *(uint8_t*)0x7fff001fed69 = t924;
    *(uint64_t*)0x7fff001fed68 = v7886;

    // 0x140bb79ca: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t925;
    *(uint8_t*)0x7fff001fed76 = t926;
    *(uint8_t*)0x7fff001fed75 = t927;
    *(uint8_t*)0x7fff001fed74 = t928;
    *(uint8_t*)0x7fff001fed73 = t929;
    *(uint8_t*)0x7fff001fed72 = t930;
    *(uint8_t*)0x7fff001fed71 = t931;
    *(uint64_t*)0x7fff001fed70 = v8301;

    // 0x140bb7a21: cmp r8, rax
    *(bytes<0>*)<sym> = t932;

    // 0x140bb7a53: and r9d, ebx
    *(bytes<0>*)<sym> = t933;

    // 0x140bb7a59: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t934;
    *(uint8_t*)0x7fff001fee26 = t935;
    *(uint8_t*)0x7fff001fee25 = t936;
    *(uint8_t*)0x7fff001fee24 = t937;
    *(uint8_t*)0x7fff001fee23 = t938;
    *(uint8_t*)0x7fff001fee22 = t939;
    *(uint8_t*)0x7fff001fee21 = t940;
    *(uint64_t*)0x7fff001fee20 = v8467;

    // 0x140bb7aec: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8642;

    // 0x140bb7b4c: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001ff00f = t941;
    *(uint8_t*)0x7fff001ff00e = t942;
    *(uint8_t*)0x7fff001ff00d = t943;
    *(uint8_t*)0x7fff001ff00c = t944;
    *(uint8_t*)0x7fff001ff00b = t945;
    *(uint8_t*)0x7fff001ff00a = t946;
    *(uint8_t*)0x7fff001ff009 = t947;
    *(uint64_t*)0x7fff001ff008 = v8053;

    // 0x140bb7b69: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4e3c0703b5ed946f;

    // 0x140bb7b7c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8787;

    // 0x140bb7baf: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xd9;
    *(uint8_t*)0x7fff001fed7e = 0x49;
    *(uint8_t*)0x7fff001fed7d = 0x69;
    *(uint8_t*)0x7fff001fed7c = 0x1f;
    *(uint8_t*)0x7fff001fed7b = 0x62;
    *(uint8_t*)0x7fff001fed7a = 0xbf;
    *(uint8_t*)0x7fff001fed79 = 0xc3;
    *(uint64_t*)0x7fff001fed78 = v8858;

    // 0x140bb7c9a: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t948;
    *(uint8_t*)0x7fff001fed8e = t949;
    *(uint8_t*)0x7fff001fed8d = t950;
    *(uint8_t*)0x7fff001fed8c = t951;
    *(uint8_t*)0x7fff001fed8b = t952;
    *(uint8_t*)0x7fff001fed8a = t953;
    *(uint8_t*)0x7fff001fed89 = t954;
    *(uint64_t*)0x7fff001fed88 = v8928;

    // 0x140bb7cf0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9219;

    // 0x140bb7d03: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t955;
    *(uint8_t*)0x7fff001fee2f = t955;

    // 0x140bb7d2c: and r14d, r10d
    *(bytes<0>*)<sym> = t956;

    // 0x140bb7d32: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t957;
    *(uint8_t*)0x7fff001fee0e = t958;
    *(uint8_t*)0x7fff001fee0d = t959;
    *(uint8_t*)0x7fff001fee0c = t960;
    *(uint8_t*)0x7fff001fee0b = t961;
    *(uint8_t*)0x7fff001fee0a = t962;
    *(uint8_t*)0x7fff001fee09 = t963;
    *(uint64_t*)0x7fff001fee08 = v9299;

    // 0x140bb7d40: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t964;
    *(uint8_t*)0x7fff001fed86 = t965;
    *(uint8_t*)0x7fff001fed85 = t966;
    *(uint8_t*)0x7fff001fed84 = t967;
    *(uint8_t*)0x7fff001fed83 = t968;
    *(uint8_t*)0x7fff001fed82 = t969;
    *(uint8_t*)0x7fff001fed81 = t970;
    *(uint64_t*)0x7fff001fed80 = v9330;

    // 0x140bb7dd2: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8685;

    // 0x140bb7e6d: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9683;

    // 0x140bb7ef8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t971;
    *(uint8_t*)0x7fff001fee1e = t972;
    *(uint8_t*)0x7fff001fee1d = t973;
    *(uint8_t*)0x7fff001fee1c = t974;
    *(uint8_t*)0x7fff001fee1b = t975;
    *(uint8_t*)0x7fff001fee1a = t976;
    *(uint8_t*)0x7fff001fee19 = t977;
    *(uint64_t*)0x7fff001fee18 = v9869;

    // 0x140bb7f87: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t978;
    *(uint8_t*)0x7fff001fedd6 = t979;
    *(uint8_t*)0x7fff001fedd5 = t980;
    *(uint8_t*)0x7fff001fedd4 = t981;
    *(uint8_t*)0x7fff001fedd3 = t961;
    *(uint8_t*)0x7fff001fedd2 = t962;
    *(uint8_t*)0x7fff001fedd1 = t963;
    *(uint64_t*)0x7fff001fedd0 = v10067;

    // 0x140bb7fa8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t982;
    *(uint8_t*)0x7fff001fedde = t983;
    *(uint8_t*)0x7fff001feddd = t984;
    *(uint8_t*)0x7fff001feddc = t985;
    *(uint8_t*)0x7fff001feddb = t986;
    *(uint8_t*)0x7fff001fedda = t987;
    *(uint8_t*)0x7fff001fedd9 = t988;
    *(uint64_t*)0x7fff001fedd8 = v10138;

    // 0x140bb7fdb: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9772;

    // 0x140bb7fe6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t989;
    *(uint8_t*)0x7fff001fedce = t990;
    *(uint8_t*)0x7fff001fedcd = t991;
    *(uint8_t*)0x7fff001fedcc = t992;
    *(uint8_t*)0x7fff001fedcb = t993;
    *(uint8_t*)0x7fff001fedca = t994;
    *(uint8_t*)0x7fff001fedc9 = t995;
    *(uint64_t*)0x7fff001fedc8 = v10216;

    // 0x140bb8009: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10268;

    // 0x140bb800d: movzx eax, al
    *(bytes<0>*)<sym> = t996;
    *(bytes<0>*)<sym> = t997;

    // 0x140bb8033: or eax, r15d
    *(bytes<0>*)<sym> = t998;

    // 0x140bb8036: lea ebx, [r9 + r15]
    *(bytes<0>*)<sym> = t998;

    // 0x140bb8049: and esi, edx
    *(bytes<0>*)<sym> = t999;

    // 0x140bb8061: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t1000;

    // 0x140bb8064: or eax, ecx
    *(bytes<0>*)<sym> = t1000;

    // 0x140bb8069: cmp r12d, esi
    *(bytes<0>*)<sym> = t1001;

    // 0x140bb8073: cmp ebx, esi
    *(bytes<0>*)<sym> = t1001;

    // 0x140bb8079: add edi, r14d
    *(bytes<0>*)<sym> = t1002;

    // 0x140bb807e: and esi, edx
    *(bytes<0>*)<sym> = t1003;

    // 0x140bb8080: sub edi, eax
    *(bytes<0>*)<sym> = t1004;

    // 0x140bb8082: sub edi, r12d
    *(bytes<0>*)<sym> = t1005;

    // 0x140bb8085: and edx, edi
    *(bytes<0>*)<sym> = t1006;

    // 0x140bb809c: cmp r9d, esi
    *(bytes<0>*)<sym> = t1007;

    // 0x140bb80a3: add ecx, r14d
    *(bytes<0>*)<sym> = t1008;

    // 0x140bb80a6: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t1009;

    // 0x140bb80b5: cmp edx, esi
    *(bytes<0>*)<sym> = t1010;

    // 0x140bb80c2: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t1011;
    *(uint8_t*)0x7fff001fee46 = t1012;
    *(uint8_t*)0x7fff001fee45 = t1013;
    *(uint8_t*)0x7fff001fee44 = t1014;
    *(uint8_t*)0x7fff001fee43 = t1015;
    *(uint8_t*)0x7fff001fee42 = t1016;
    *(uint8_t*)0x7fff001fee41 = t1017;
    *(uint64_t*)0x7fff001fee40 = v10572;

    // 0x140bb80c5: mov qword ptr [rcx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t1018;
    *(uint8_t*)0x7fff001fee4e = t1019;
    *(uint8_t*)0x7fff001fee4d = t1020;
    *(uint8_t*)0x7fff001fee4c = t1021;
    *(uint8_t*)0x7fff001fee4b = t1022;
    *(uint8_t*)0x7fff001fee4a = t1023;
    *(uint8_t*)0x7fff001fee49 = t1024;
    *(uint64_t*)0x7fff001fee48 = v10109;

    // 0x140bb80cd: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t1025;
    *(uint8_t*)0x7fff001fee76 = t1026;
    *(uint8_t*)0x7fff001fee75 = t1027;
    *(uint8_t*)0x7fff001fee74 = t1028;
    *(uint8_t*)0x7fff001fee73 = t1029;
    *(uint8_t*)0x7fff001fee72 = t1030;
    *(uint8_t*)0x7fff001fee71 = t1031;
    *(uint64_t*)0x7fff001fee70 = v10596;

    // 0x140bb80d1: mov qword ptr [rcx + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t1032;
    *(uint8_t*)0x7fff001fee8e = t1033;
    *(uint8_t*)0x7fff001fee8d = t1034;
    *(uint8_t*)0x7fff001fee8c = t1035;
    *(uint8_t*)0x7fff001fee8b = t1036;
    *(uint8_t*)0x7fff001fee8a = t1037;
    *(uint8_t*)0x7fff001fee89 = t1038;
    *(uint64_t*)0x7fff001fee88 = v10301;

    // 0x140bb80db: add eax, r12d
    *(bytes<0>*)<sym> = t1039;

    // 0x140bb80de: neg eax
    *(bytes<0>*)<sym> = t1040;

    // 0x140bb80e0: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t1041;

    // 0x140bb8107: movzx eax, r11b
    *(bytes<0>*)<sym> = t1042;
    *(bytes<0>*)<sym> = t1043;

    // 0x140bb8141: mov qword ptr [r13 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t1044;
    *(uint8_t*)0x7fff001fef2e = t1045;
    *(uint8_t*)0x7fff001fef2d = t1046;
    *(uint8_t*)0x7fff001fef2c = t1047;
    *(uint8_t*)0x7fff001fef2b = t1048;
    *(uint8_t*)0x7fff001fef2a = t1049;
    *(uint8_t*)0x7fff001fef29 = t1050;
    *(uint64_t*)0x7fff001fef28 = v10769;

    // 0x140bb8173: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t1051;
    *(uint8_t*)0x7fff001fef36 = t1052;
    *(uint8_t*)0x7fff001fef35 = t1053;
    *(uint8_t*)0x7fff001fef34 = t1054;
    *(uint8_t*)0x7fff001fef33 = t1055;
    *(uint8_t*)0x7fff001fef32 = t1056;
    *(uint8_t*)0x7fff001fef31 = t1057;
    *(uint64_t*)0x7fff001fef30 = v10834;

    // 0x140bb8210: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1058;
    *(uint8_t*)0x7fff001fefb6 = t1059;
    *(uint8_t*)0x7fff001fefb5 = t1060;
    *(uint8_t*)0x7fff001fefb4 = t1061;
    *(uint8_t*)0x7fff001fefb3 = t1062;
    *(uint8_t*)0x7fff001fefb2 = t1063;
    *(uint8_t*)0x7fff001fefb1 = t1064;
    *(uint64_t*)0x7fff001fefb0 = v11069;

    // 0x140bb8287: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1065;
    *(uint8_t*)0x7fff001fefde = t1066;
    *(uint8_t*)0x7fff001fefdd = t1067;
    *(uint8_t*)0x7fff001fefdc = t1068;
    *(uint8_t*)0x7fff001fefdb = t1069;
    *(uint8_t*)0x7fff001fefda = t1070;
    *(uint8_t*)0x7fff001fefd9 = t1071;
    *(uint64_t*)0x7fff001fefd8 = v11186;

    // 0x14048f782: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x14048f787;

    // 0x14048f78f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x14048f793;

    // 0x1401c7a99: push r14
    *(uint8_t*)0x7fff001feff7 = t1072;
    *(uint8_t*)0x7fff001feff6 = t1073;
    *(uint8_t*)0x7fff001feff5 = t1074;
    *(uint8_t*)0x7fff001feff4 = t1075;
    *(uint8_t*)0x7fff001feff3 = t1076;
    *(uint8_t*)0x7fff001feff2 = t1077;
    *(uint8_t*)0x7fff001feff1 = t1078;
    *(uint64_t*)0x7fff001feff0 = v11435;

    // 0x1401c7a9b: push rsi
    *(uint8_t*)0x7fff001fefef = t1079;
    *(uint8_t*)0x7fff001fefee = t1080;
    *(uint8_t*)0x7fff001fefed = t1081;
    *(uint8_t*)0x7fff001fefec = t1082;
    *(uint8_t*)0x7fff001fefeb = t1083;
    *(uint8_t*)0x7fff001fefea = t1084;
    *(uint8_t*)0x7fff001fefe9 = t1085;
    *(uint64_t*)0x7fff001fefe8 = v11443;

    // 0x1401c7a9c: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1086;
    *(uint8_t*)0x7fff001fefe6 = t1087;
    *(uint8_t*)0x7fff001fefe5 = t1088;
    *(uint8_t*)0x7fff001fefe4 = t1089;
    *(uint8_t*)0x7fff001fefe3 = t1090;
    *(uint8_t*)0x7fff001fefe2 = t1091;
    *(uint8_t*)0x7fff001fefe1 = t1092;
    *(uint64_t*)0x7fff001fefe0 = v11475;

    // 0x1401c7a9d: push rbx
    *(uint8_t*)0x7fff001fefdf = t1093;
    *(uint8_t*)0x7fff001fefde = t1094;
    *(uint8_t*)0x7fff001fefdd = t1095;
    *(uint8_t*)0x7fff001fefdc = t1096;
    *(uint8_t*)0x7fff001fefdb = t1097;
    *(uint8_t*)0x7fff001fefda = t1098;
    *(uint8_t*)0x7fff001fefd9 = t1099;
    *(uint64_t*)0x7fff001fefd8 = v11473;

    // 0x1401c7aca: test rsi, rsi
    *(bytes<0>*)<sym> = v11559;

    // 0x1401c7add: cmp byte ptr [rsi + 8], 0
    *(bytes<0>*)<sym> = vip_ctx_208;

    // 0x1401c7b35: test rdx, rdx
    *(bytes<0>*)<sym> = v11629;

    // 0x1401c7b9f: test rbx, rbx
    *(bytes<0>*)<sym> = v11639;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1100;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1101;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001feff7 = t1102;
    *(uint8_t*)0x7fff001feff6 = t1103;
    *(uint8_t*)0x7fff001feff5 = t1104;
    *(uint8_t*)0x7fff001feff4 = t1105;
    *(uint8_t*)0x7fff001feff3 = t1106;
    *(uint8_t*)0x7fff001feff2 = t1107;
    *(uint8_t*)0x7fff001feff1 = t1108;
    *(uint64_t*)0x7fff001feff0 = v11684;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x27;
    *(uint8_t*)0x7fff001fefe9 = 0xc3;
    *(uint64_t*)0x7fff001fefe8 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fefe7 = 0x1;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x1;
    *(uint8_t*)0x7fff001fefe2 = 0x1;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v11698;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fefdf = t1109;
    *(uint8_t*)0x7fff001fefde = t1110;
    *(uint8_t*)0x7fff001fefdd = t1111;
    *(uint8_t*)0x7fff001fefdc = t1112;
    *(uint8_t*)0x7fff001fefdb = t1113;
    *(uint8_t*)0x7fff001fefda = t1114;
    *(uint8_t*)0x7fff001fefd9 = t1115;
    *(uint64_t*)0x7fff001fefd8 = v11657;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v11700;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fefcf = t1116;
    *(uint8_t*)0x7fff001fefce = t1117;
    *(uint8_t*)0x7fff001fefcd = t1118;
    *(uint8_t*)0x7fff001fefcc = t1119;
    *(uint8_t*)0x7fff001fefcb = t1120;
    *(uint8_t*)0x7fff001fefca = t1121;
    *(uint8_t*)0x7fff001fefc9 = t1122;
    *(uint64_t*)0x7fff001fefc8 = v11664;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fefc7 = t1123;
    *(uint8_t*)0x7fff001fefc6 = t1124;
    *(uint8_t*)0x7fff001fefc5 = t1125;
    *(uint8_t*)0x7fff001fefc4 = t1126;
    *(uint8_t*)0x7fff001fefc3 = t1127;
    *(uint8_t*)0x7fff001fefc2 = t1128;
    *(uint8_t*)0x7fff001fefc1 = t1129;
    *(uint64_t*)0x7fff001fefc0 = v11694;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x27;
    *(uint8_t*)0x7fff001fef89 = 0xc3;
    *(uint64_t*)0x7fff001fef88 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef87 = t1130;
    *(uint8_t*)0x7fff001fef86 = t1131;
    *(uint8_t*)0x7fff001fef85 = t1132;
    *(uint8_t*)0x7fff001fef84 = t1133;
    *(uint8_t*)0x7fff001fef83 = t1134;
    *(uint8_t*)0x7fff001fef82 = t1135;
    *(uint8_t*)0x7fff001fef81 = t1136;
    *(uint64_t*)0x7fff001fef80 = v11681;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x3;
    *(uint8_t*)0x7fff001fef71 = 0x6;
    *(uint32_t*)0x7fff001fef70 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef77 = 0x2;
    *(uint8_t*)0x7fff001fef76 = 0x10;
    *(uint8_t*)0x7fff001fef75 = 0x8;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint32_t*)0x7fff001fef74 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xba;
    *(uint8_t*)0x7fff001fef79 = 0xe3;
    *(uint8_t*)0x7fff001fef78 = 0xff;
    *(uint32_t*)0x7fff001fef78 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef7f = 0xbf;
    *(uint8_t*)0x7fff001fef7e = 0xeb;
    *(uint8_t*)0x7fff001fef7d = 0xfb;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint32_t*)0x7fff001fef7c = 0xbfebfbff;
```
