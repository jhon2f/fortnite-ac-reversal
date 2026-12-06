# Devirtualized pseudocode — chain driver_1403b79a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b79a2` |
| seed | `0x7d2b47c010bd9a3a` |
| insns_emulated | `1974` |
| expected_insns | `1810` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1753 |
| raw mem_writes | 1911 |
| stmts after lifting | 3664 |
| constant-only writes before fold | 1868 |
| constant-only writes after fold  | 1868 |
| byte-stores coalesced | 210 |
| stmts killed by DCE | 1266 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2831 * v2805)
    t2 = (v2934 * v2805)
    t3 = (0xfffffffffffffe98 + v2936)
    t4 = (v2940 + v2782)
    t5 = (v2942 - v2824)
    t6 = (v2958 + v2950)
    t7 = (v2824 + v2833)
    t8 = (v2994 + v2990)
    t9 = (v3838 & v3836)
   t10 = (v3718 + v3630)
   t11 = (v3849 & v3836)
   t12 = zext<?>(v3858)
   t13 = zext<?>(v3861)
   t14 = zext<?>(v3870)
   t15 = (v3887 >> 0x21)
   t16 = (v3879 - v3718)
   t17 = (v3929 & v3836)
   t18 = zext<?>(v3946)
   t19 = zext<?>(v3963)
   t20 = (v3903 + v3980)
   t21 = (v3982 & v3836)
   t22 = zext<?>(v4007)
   t23 = zext<?>(v4016)
   t24 = zext<?>(v4024)
   t25 = (v3630 >> 0x21)
   t26 = zext<?>(v4047)
   t27 = (v3972 << 0x21)
   t28 = (v4056 | v3931)
   t29 = zext<?>(v4070)
   t30 = zext<?>(v4078)
   t31 = (v4088 ^ v4086)
   t32 = (v4090 * v4086)
   t33 = (v4101 >> 0x3c)
   t34 = (v4110 >> 0x20)
   t35 = (v4112 >> (zext<64>(extract<7:0>(v4103)) & 0x3f))
   t36 = concat(extract<63:8>(v4126), (extract<7:0>(v4078) & extract<7:0>(v4024)))
   t37 = concat(extract<63:8>(v4126), ((extract<7:0>(v4078) & extract<7:0>(v4024)) ^ extract<7:0>(v4024)))
   t38 = (v4119 ^ v4097)
   t39 = (v4142 * v4086)
   t40 = (v4155 ^ v4153)
   t41 = (v4157 * v4153)
   t42 = (v4168 >> 0x3c)
   t43 = (v4177 >> 0x20)
   t44 = (v4179 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t45 = (v4186 ^ v4164)
   t46 = (v4193 * v4153)
   t47 = (v4149 ^ v4200)
   t48 = (v4213 ^ v4211)
   t49 = (v4215 * v4211)
   t50 = (v4226 >> 0x3c)
   t51 = (v4235 >> 0x20)
   t52 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t53 = (v4251 ^ v4204)
   t54 = (v4244 ^ v4222)
   t55 = (v4260 * v4211)
   t56 = (v4267 ^ v4200)
   t57 = (v4063 ^ v4278)
   t58 = (v4280 * v4278)
   t59 = (v4291 >> 0x3c)
   t60 = (v4300 >> 0x20)
   t61 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
   t62 = (v4316 ^ v4271)
   t63 = (v4318 | v4253)
   t64 = (v4309 ^ v4287)
   t65 = (v4332 * v4278)
   t66 = (v4339 ^ v4200)
   t67 = (v4350 ^ v4343)
   t68 = (v4352 | v4325)
   t69 = concat(extract<63:8>(v4359), ((v4364 == 0) ? 0x1 : 0x0))
   t70 = concat(extract<63:8>(v4126), ~(((extract<7:0>(v4078) & extract<7:0>(v4024)) ^ extract<7:0>(v4024))))
   t71 = concat(extract<63:8>(v4359), (((v4364 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4078) & extract<7:0>(v4024)) ^ extract<7:0>(v4024)))))
   t72 = concat(extract<63:8>(v4079), (extract<7:0>(v4078) & (((v4364 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4078) & extract<7:0>(v4024)) ^ extract<7:0>(v4024))))))
   t73 = concat(extract<63:8>(v4079), ((extract<7:0>(v4078) & (((v4364 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4078) & extract<7:0>(v4024)) ^ extract<7:0>(v4024))))) ^ (((v4364 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4078) & extract<7:0>(v4024)) ^ extract<7:0>(v4024))))))
   t74 = zext<?>(v4433)
   t75 = zext<?>(v4436)
   t76 = zext<?>(v4452)
   t77 = zext<?>(v4461)
   t78 = (v4829 ^ v4825)
   t79 = (v4831 * v4825)
   t80 = (v4842 >> 0x3c)
   t81 = (v4851 >> 0x20)
   t82 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
   t83 = (v4860 ^ v4838)
   t84 = (v4896 * v4825)
   t85 = (v4909 ^ v4907)
   t86 = (v4913 * v4907)
   t87 = (v4924 >> 0x3c)
   t88 = (v4933 >> 0x20)
   t89 = (v4935 >> (zext<64>(extract<7:0>(v4926)) & 0x3f))
   t90 = (v4942 ^ v4920)
   t91 = (v4949 * v4907)
   t92 = (v4903 ^ v4956)
   t93 = (v4969 ^ v4967)
   t94 = (v4971 * v4967)
   t95 = (v4982 >> 0x3c)
   t96 = (v4991 >> 0x20)
   t97 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
   t98 = (v5007 + v4960)
   t99 = (v5000 ^ v4978)
  t100 = (v5017 * v4967)
  t101 = (v5024 ^ v4956)
  t102 = (v5037 ^ v5035)
  t103 = (v5039 * v5035)
  t104 = (v5050 >> 0x3c)
  t105 = (v5059 >> 0x20)
  t106 = (v5061 >> (zext<64>(extract<7:0>(v5052)) & 0x3f))
  t107 = (v5075 ^ v5028)
  t108 = (v5068 ^ v5046)
  t109 = (v5084 * v5035)
  t110 = (v5091 ^ v4956)
  t111 = (v5102 ^ v5095)
  t112 = zext<?>(v5111)
  t113 = (v5104 | v5077)
  t114 = concat(0x0, ((v5143 == 1) ? 0x1 : 0x0))
  t115 = (v5149 ^ v5147)
  t116 = (v5151 * v5147)
  t117 = (v5162 >> 0x3c)
  t118 = (v5171 >> 0x20)
  t119 = (v5173 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
  t120 = (v5180 ^ v5158)
  t121 = (v5187 * v5147)
  t122 = (v5194 ^ v4956)
  t123 = concat(0x0, ((v5213 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5219)
  t125 = (v5009 * v5220)
  t126 = (v5381 - v5238)
  t127 = zext<?>(v5441)
  t128 = (v5748 - v5740)
  t129 = (v5758 + v5750)
  t130 = (v5991 - v5799)
  t131 = (v6244 - v5799)
  t132 = (v6280 + v6272)
  t133 = (v6294 ^ v6290)
  t134 = (v6296 * v6290)
  t135 = (v6307 >> 0x3c)
  t136 = (v6316 >> 0x20)
  t137 = (v6318 >> (zext<64>(extract<7:0>(v6309)) & 0x3f))
  t138 = (v6325 ^ v6303)
  t139 = (v6341 ^ v6339)
  t140 = (v6343 * v6339)
  t141 = (v6354 >> 0x3c)
  t142 = (v6363 >> 0x20)
  t143 = (v6365 >> (zext<64>(extract<7:0>(v6356)) & 0x3f))
  t144 = (v6332 * v6290)
  t145 = (v6372 ^ v6350)
  t146 = (v6383 * v6339)
  t147 = (v6417 - v6409)
  t148 = (v6379 ^ v6390)
  t149 = (v6467 ^ v6465)
  t150 = (v6469 * v6465)
  t151 = (v6480 >> 0x3c)
  t152 = (v6489 >> 0x20)
  t153 = (v6491 >> (zext<64>(extract<7:0>(v6482)) & 0x3f))
  t154 = (v6498 ^ v6476)
  t155 = (v6505 * v6465)
  t156 = (v6512 ^ v6390)
  t157 = concat(0xb0350d6a3943e9, ((v6531 == 1) ? 0x1 : 0x0))
  t158 = (v6541 ^ v6539)
  t159 = (v6543 * v6539)
  t160 = (v6554 >> 0x3c)
  t161 = (v6563 >> 0x20)
  t162 = (v6565 >> (zext<64>(extract<7:0>(v6556)) & 0x3f))
  t163 = (v6572 ^ v6550)
  t164 = (v6579 * v6539)
  t165 = (v6586 ^ v6390)
  t166 = concat(0x2635bacbb2a531, ((v6605 == 1) ? 0x1 : 0x0))
  t167 = (v6621 ^ v6619)
  t168 = (v6623 * v6619)
  t169 = (v6634 >> 0x3c)
  t170 = (v6643 >> 0x20)
  t171 = (v6645 >> (zext<64>(extract<7:0>(v6636)) & 0x3f))
  t172 = (v6652 ^ v6630)
  t173 = (v6693 * v6619)
  t174 = (v6700 ^ v6390)
  t175 = (v6722 - v5799)
  t176 = (v6756 + v6748)
  t177 = (v6409 + v2792)
  t178 = concat(0xb0350d6a3943e9, (((v6531 == 1) ? 0x1 : 0x0) & ((v6459 == 1) ? 0x1 : 0x0)))
  t179 = concat(0xb0350d6a3943e9, ((((v6531 == 1) ? 0x1 : 0x0) & ((v6459 == 1) ? 0x1 : 0x0)) & ((v6605 == 1) ? 0x1 : 0x0)))
  t180 = zext<?>(v6797)
  t181 = -(v6851)
  t182 = (v6967 - v6969)
  t183 = (v7014 - v7007)
  t184 = (v7024 + v7016)
  t185 = (v7076 - v7070)
  t186 = (v7094 + v7092)
  t187 = (v7026 - v7070)
  t188 = (v7178 + v6969)
  t189 = (v7070 + v7007)
  t190 = (v7217 + v7209)
  t191 = (v7267 & v7279)
  t192 = (v7250 >> 0x21)
  t193 = zext<?>(v7311)
  t194 = zext<?>(v7327)
  t195 = zext<?>(v7351)
  t196 = (v7580 + v7582)
  t197 = (v7584 + 0x40e49)
  t198 = (v7352 << 0x21)
  t199 = (v7677 - v7670)
  t200 = (v7689 + v7670)
  t201 = concat(0x0, ((v6605 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, (((v6605 == 1) ? 0x1 : 0x0) & ((v6459 == 1) ? 0x1 : 0x0)))
  t203 = concat(0x0, ((((v6605 == 1) ? 0x1 : 0x0) & ((v6459 == 1) ? 0x1 : 0x0)) & ((v6531 == 1) ? 0x1 : 0x0)))
  t204 = zext<?>(v7940)
  t205 = concat(extract<63:8>(v7941), 0x0)
  t206 = zext<?>(v7951)
  t207 = (v7965 + v6704)
  t208 = (v7983 - v7793)
  t209 = (v7973 >> 0x38)
  t210 = concat(extract<63:8>(v8115), (extract<7:0>(v8115) - 0x34))
  t211 = zext<?>(v8130)
  t212 = concat(extract<63:16>(v8131), 0x0)
  t213 = concat(extract<63:8>(v8133), 0x34)
  t214 = (v8190 * v8192)
  t215 = (v8198 * v8192)
  t216 = (v8204 + v8200)
  t217 = (v8226 + v8218)
  t218 = (v8248 + v8240)
  t219 = (v8272 + v8262)
  t220 = (v8294 + v8286)
  t221 = (v8316 + v8308)
  t222 = (v8194 + v8095)
  t223 = (v8386 + v8378)
  t224 = (v8388 + v7592)
  t225 = (v8650 ^ v8648)
  t226 = (v8652 * v8648)
  t227 = (v8663 >> 0x3c)
  t228 = (v8672 >> 0x20)
  t229 = (v8674 >> (zext<64>(extract<7:0>(v8665)) & 0x3f))
  t230 = (v8681 ^ v8659)
  t231 = (v8697 ^ v8695)
  t232 = (v8701 * v8695)
  t233 = (v8712 >> 0x3c)
  t234 = (v8721 >> 0x20)
  t235 = (v8723 >> (zext<64>(extract<7:0>(v8714)) & 0x3f))
  t236 = (v8688 * v8648)
  t237 = (v8730 ^ v8708)
  t238 = (v8741 * v8695)
  t239 = (v8756 ^ v8754)
  t240 = (v8771 * v8754)
  t241 = (v8782 >> 0x3c)
  t242 = (v8791 >> 0x20)
  t243 = (v8793 >> (zext<64>(extract<7:0>(v8784)) & 0x3f))
  t244 = (v8800 ^ v8778)
  t245 = (v8758 ^ v8814)
  t246 = (v8816 * v8814)
  t247 = (v8827 >> 0x3c)
  t248 = (v8836 >> 0x20)
  t249 = (v8838 >> (zext<64>(extract<7:0>(v8829)) & 0x3f))
  t250 = (v8807 * v8754)
  t251 = (v8845 ^ v8823)
  t252 = (v8856 * v8814)
  t253 = (v8737 ^ v8752)
  t254 = (v8852 ^ v8752)
  t255 = (v8863 ^ v8752)
  t256 = concat(0x0, ((v8921 == 0) ? 0x1 : 0x0))
  t257 = concat(0x0, ((v8921 == 1) ? 0x1 : 0x0))
  t258 = (v8940 ^ v8885)
  t259 = concat(0x0, ((v8954 == 0) ? 0x1 : 0x0))
  t260 = (v8969 ^ v8878)
  t261 = concat(0x0, ((v8983 == 0) ? 0x1 : 0x0))
  t262 = (v8978 | v8949)
  t263 = concat(extract<63:8>(v8949), ((v9003 == 1) ? 0x1 : 0x0))
  t264 = concat(0x0, (0x1 & ((v9003 == 1) ? 0x1 : 0x0)))
  t265 = zext<?>(v9017)
  t266 = zext<?>(v9020)
  t267 = (v9032 ^ v9030)
  t268 = (v9034 * v9030)
  t269 = (v9045 >> 0x3c)
  t270 = (v9054 >> 0x20)
  t271 = (v9056 >> (zext<64>(extract<7:0>(v9047)) & 0x3f))
  t272 = (v9063 ^ v9041)
  t273 = (v9081 ^ v9079)
  t274 = (v9083 * v9079)
  t275 = (v9094 >> 0x3c)
  t276 = (v9103 >> 0x20)
  t277 = (v9105 >> (zext<64>(extract<7:0>(v9096)) & 0x3f))
  t278 = (v9077 * v9030)
  t279 = (v9112 ^ v9090)
  t280 = (v9123 * v9079)
  t281 = (v9130 ^ v9119)
  t282 = (v9145 ^ v9143)
  t283 = (v9158 * v9143)
  t284 = (v9169 >> 0x3c)
  t285 = (v9178 >> 0x20)
  t286 = (v9180 >> (zext<64>(extract<7:0>(v9171)) & 0x3f))
  t287 = (v9194 ^ v9134)
  t288 = (v9187 ^ v9165)
  t289 = (v9216 * v9143)
  t290 = (v9223 ^ v9141)
  t291 = (v9245 ^ v9227)
  t292 = (v9269 ^ v9267)
  t293 = (v9271 * v9267)
  t294 = (v9282 >> 0x3c)
  t295 = (v9291 >> 0x20)
  t296 = (v9293 >> (zext<64>(extract<7:0>(v9284)) & 0x3f))
  t297 = (v9300 ^ v9278)
  t298 = (v9307 * v9267)
  t299 = (v9314 ^ v9141)
  t300 = (v9325 ^ v9318)
  t301 = (v9367 | v9203)
  t302 = (v9369 | v9327)
  t303 = concat(0x0, ((v9388 == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v9603)
  t305 = (v9811 | v9604)
  t306 = (v9845 | v9021)
  t307 = (v9870 * v9863)
  t308 = (v9876 + v9872)
  t309 = (v9878 * v7693)
  t310 = concat(extract<63:8>(v9818), 0xd6)
  t311 = (0x10 + v9993)
  t312 = (v9997 & v9995)
  t313 = (v10008 * v9925)
  t314 = (v10045 * v10015)
  t315 = (v10028 * v10051)
  t316 = (v10047 + v10053)
  t317 = (v9981 + v10057)
  t318 = (v10084 >> 0x22)
  t319 = zext<?>(v10101)
  t320 = (v10102 << 0x22)
  t321 = (v10110 | v9999)
  t322 = (v10163 - v10117)
  t323 = (v10057 + 0xd4a4b83053f45dd6)
  t324 = (v10352 ^ v10350)
  t325 = (v10354 * v10350)
  t326 = (v10365 >> 0x3c)
  t327 = (v10374 >> 0x20)
  t328 = (v10376 >> (zext<64>(extract<7:0>(v10367)) & 0x3f))
  t329 = (v10383 ^ v10361)
  t330 = (v10399 ^ v10397)
  t331 = (v10403 * v10397)
  t332 = (v10414 >> 0x3c)
  t333 = (v10423 >> 0x20)
  t334 = (v10425 >> (zext<64>(extract<7:0>(v10416)) & 0x3f))
  t335 = (v10390 * v10350)
  t336 = (v10432 ^ v10410)
  t337 = (v10443 * v10397)
  t338 = (v10450 ^ v10439)
  t339 = (v10463 ^ v10461)
  t340 = (v10465 * v10461)
  t341 = (v10476 >> 0x3c)
  t342 = (v10485 >> 0x20)
  t343 = (v10487 >> (zext<64>(extract<7:0>(v10478)) & 0x3f))
  t344 = (v10501 + v10454)
  t345 = (v10494 ^ v10472)
  t346 = (v10511 * v10461)
  t347 = (v10518 ^ v10439)
  t348 = (v10529 ^ v10522)
  t349 = (v10540 ^ v10538)
  t350 = (v10542 * v10538)
  t351 = (v10553 >> 0x3c)
  t352 = (v10562 >> 0x20)
  t353 = (v10564 >> (zext<64>(extract<7:0>(v10555)) & 0x3f))
  t354 = (v10571 ^ v10549)
  t355 = (v10578 * v10538)
  t356 = (v10585 ^ v10439)
  t357 = (v10596 ^ v10589)
  t358 = (v10598 | v10531)
  t359 = concat(0x0, ((v10617 == 1) ? 0x1 : 0x0))
  t360 = (v10623 ^ v10621)
  t361 = (v10625 * v10621)
  t362 = (v10636 >> 0x3c)
  t363 = (v10645 >> 0x20)
  t364 = (v10647 >> (zext<64>(extract<7:0>(v10638)) & 0x3f))
  t365 = (v10654 ^ v10632)
  t366 = (v10661 * v10621)
  t367 = (v10668 ^ v10439)
  t368 = concat(0x0, ((v10687 == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v10693)
  t370 = (v10734 ^ v10732)
  t371 = (v10736 * v10732)
  t372 = (v10747 >> 0x3c)
  t373 = (v10756 >> 0x20)
  t374 = (v10758 >> (zext<64>(extract<7:0>(v10749)) & 0x3f))
  t375 = (v10765 ^ v10743)
  t376 = (v10772 * v10732)
  t377 = (v10779 ^ v8752)
  t378 = (v10503 * v10701)
  t379 = (v10794 - v10790)
  t380 = (v10804 + v10790)
  t381 = (v10816 - v10808)
  t382 = (v10826 + v10818)
  t383 = (v10836 | v8956)
  t384 = (v10845 | v10838)
  t385 = (v10856 | v9818)
  t386 = (v10872 * v10870)
  t387 = (v10878 + v10874)
  t388 = (v10880 * v10401)
  t389 = (v10888 ^ v10894)
  t390 = (v10896 * v10894)
  t391 = (v10907 >> 0x3c)
  t392 = (v10916 >> 0x20)
  t393 = (v10918 >> (zext<64>(extract<7:0>(v10909)) & 0x3f))
  t394 = (v10828 * v10932)
  t395 = (v10934 + v10808)
  t396 = (v10925 ^ v10903)
  t397 = (v10946 * v10894)
  t398 = (v10953 ^ v9141)
  t399 = (v10964 - v10938)
  t400 = (v10957 - v10938)
  t401 = (v10980 - v10976)
  t402 = (v10996 + v10988)
  t403 = (v10998 * v11064)
  t404 = (v10976 + v11066)
  t405 = (v11070 + v10938)
  t406 = (v11057 - v10938)
  t407 = (v11080 - v10976)
  t408 = (v11088 - v11066)
  t409 = (v11104 - v11072)
  t410 = (v11096 - v11116)
  t411 = (v11128 + v11120)
  t412 = (v11072 + v9912)
  t413 = (v11138 + v11116)
  t414 = (v11154 + v11146)
  t415 = (v11191 * v11198)
  t416 = (v11206 * v11208)
  t417 = (v11210 + v11204)
  t418 = (v11198 * v11208)
  t419 = (v10053 - v11228)
  t420 = (v11232 + v11224)
  t421 = (v11248 - v11228)
  t422 = (v11228 + v11222)
  t423 = (v11266 * v11064)
  t424 = (v11250 - v11270)
  t425 = (v11240 - v11270)
  t426 = (v11258 + v11270)
  t427 = (v11282 - v11298)
  t428 = (v11290 + v11298)
  t429 = (v11336 * v11338)
  t430 = (v11344 * v11340)
  t431 = (v11346 + v11338)
  t432 = (v11358 * v11338)
  t433 = (v11364 * v11340)
  t434 = (v11370 | v10974)
  t435 = (v11360 + v11366)
  t436 = (v11381 * v11374)
  t437 = (v11350 + v11389)
  t438 = (v11366 - v11389)
  t439 = (v11418 + v11393)
  t440 = (v11430 | v9247)
  t441 = (v11432 | v9196)
  t442 = concat(extract<63:8>(v11505), ((v11455 == 0) ? 0x1 : 0x0))
  t443 = concat(0x0, ((v11455 == 0) ? 0x1 : 0x0))
  t444 = zext<?>(v11530)
  t445 = (v11580 - v11582)
  t446 = (v11594 * v11584)
  t447 = (v11605 - v11582)
  t448 = (v11582 + v11601)
  t449 = (v11607 - v11601)
  t450 = (v11584 - v11601)
  t451 = (v11615 + v11639)
  t452 = (v11651 - v11639)
  t453 = (v11694 + v10783)
  t454 = (v11712 + v9912)
  t455 = (v11724 + v11716)
  t456 = (v11702 * v11334)
  t457 = (v11726 + v11734)
  t458 = (v11757 * v11759)
  t459 = (v11765 * v11759)
  t460 = (v11771 + v11767)
  t461 = (v11767 - v11781)
  t462 = (v11793 + v11785)
  t463 = (v11795 * v11334)
  t464 = (v11785 - v11803)
  t465 = (v11815 + v11807)
  t466 = (v11807 - v11825)
  t467 = (v11837 + v11829)
  t468 = (v11839 * v11372)
  t469 = (v11829 - v11847)
  t470 = (v11859 + v11851)
  t471 = (v11851 - v11869)
  t472 = (v11881 + v11873)
  t473 = (v11761 + v8439)
  t474 = (v11895 + v11781)
  t475 = (v11903 + v11803)
  t476 = (v11911 + v11825)
  t477 = (v11919 + v11847)
  t478 = (v11927 + v11869)
  t479 = (v11951 + v11943)
  t480 = (v11953 + v11459)
  t481 = (v12145 * v12143)
  t482 = (v12151 >> 0x20)
  t483 = (v12160 >> 0x3c)
  t484 = (v12169 >> (zext<64>(extract<7:0>(v12162)) & 0x3f))
  t485 = (v12171 ^ v12147)
  t486 = (v12186 * v12143)
  t487 = (v12193 ^ v12141)
  t488 = (v12153 >> (zext<64>(extract<7:0>(v12162)) & 0x3f))
  t489 = (v12204 ^ v12147)
  t490 = (v12211 * v12143)
  t491 = (v12218 ^ v12141)
  t492 = (v12229 * v12222)
  t493 = (v12235 ^ v12231)
  t494 = (v12261 * v12197)
  t495 = -(v12263)
  t496 = (v12294 * v12222)
  t497 = (v12300 ^ v12296)
  t498 = (v12309 * v12197)
  t499 = -(v12311)
  t500 = (v12237 + v12051)
  t501 = (v12346 * v12222)
  t502 = (v12352 ^ v12348)
  t503 = concat(extract<63:8>(v12361), 0x0)
  t504 = concat(extract<63:8>(v12361), 0x8)
  t505 = extract<63:56>(v2048)
  t506 = extract<55:48>(v2048)
  t507 = extract<47:40>(v2048)
  t508 = extract<39:32>(v2048)
  t509 = extract<31:24>(v2048)
  t510 = extract<23:16>(v2048)
  t511 = extract<15:8>(v2048)
  t512 = extract<63:56>(v2050)
  t513 = extract<55:48>(v2050)
  t514 = extract<47:40>(v2050)
  t515 = extract<39:32>(v2050)
  t516 = extract<31:24>(v2050)
  t517 = extract<23:16>(v2050)
  t518 = extract<15:8>(v2050)
  t519 = extract<63:56>(v2054)
  t520 = extract<55:48>(v2054)
  t521 = extract<47:40>(v2054)
  t522 = extract<39:32>(v2054)
  t523 = extract<31:24>(v2054)
  t524 = extract<23:16>(v2054)
  t525 = extract<15:8>(v2054)
  t526 = extract<63:56>(v2058)
  t527 = extract<55:48>(v2058)
  t528 = extract<47:40>(v2058)
  t529 = extract<39:32>(v2058)
  t530 = extract<31:24>(v2058)
  t531 = extract<23:16>(v2058)
  t532 = extract<15:8>(v2058)
  t533 = extract<63:56>(v2056)
  t534 = extract<55:48>(v2056)
  t535 = extract<47:40>(v2056)
  t536 = extract<39:32>(v2056)
  t537 = extract<31:24>(v2056)
  t538 = extract<23:16>(v2056)
  t539 = extract<15:8>(v2056)
  t540 = extract<63:56>(v2051)
  t541 = extract<55:48>(v2051)
  t542 = extract<47:40>(v2051)
  t543 = extract<39:32>(v2051)
  t544 = extract<31:24>(v2051)
  t545 = extract<23:16>(v2051)
  t546 = extract<15:8>(v2051)
  t547 = extract<63:56>(v2053)
  t548 = extract<55:48>(v2053)
  t549 = extract<47:40>(v2053)
  t550 = extract<39:32>(v2053)
  t551 = extract<31:24>(v2053)
  t552 = extract<23:16>(v2053)
  t553 = extract<15:8>(v2053)
  t554 = extract<63:56>(v2055)
  t555 = extract<55:48>(v2055)
  t556 = extract<47:40>(v2055)
  t557 = extract<39:32>(v2055)
  t558 = extract<31:24>(v2055)
  t559 = extract<23:16>(v2055)
  t560 = extract<15:8>(v2055)
  t561 = extract<63:56>(v2057)
  t562 = extract<55:48>(v2057)
  t563 = extract<47:40>(v2057)
  t564 = extract<39:32>(v2057)
  t565 = extract<31:24>(v2057)
  t566 = extract<23:16>(v2057)
  t567 = extract<15:8>(v2057)
  t568 = extract<63:56>(v2403)
  t569 = extract<55:48>(v2403)
  t570 = extract<47:40>(v2403)
  t571 = extract<39:32>(v2403)
  t572 = extract<31:24>(v2403)
  t573 = extract<23:16>(v2403)
  t574 = extract<15:8>(v2403)
  t575 = extract<63:56>(v2059)
  t576 = extract<55:48>(v2059)
  t577 = extract<47:40>(v2059)
  t578 = extract<39:32>(v2059)
  t579 = extract<31:24>(v2059)
  t580 = extract<23:16>(v2059)
  t581 = extract<15:8>(v2059)
  t582 = extract<63:56>(v2049)
  t583 = extract<55:48>(v2049)
  t584 = extract<47:40>(v2049)
  t585 = extract<39:32>(v2049)
  t586 = extract<31:24>(v2049)
  t587 = extract<23:16>(v2049)
  t588 = extract<15:8>(v2049)
  t589 = extract<63:56>(v2807)
  t590 = extract<55:48>(v2807)
  t591 = extract<47:40>(v2807)
  t592 = extract<39:32>(v2807)
  t593 = extract<31:24>(v2807)
  t594 = extract<23:16>(v2807)
  t595 = extract<15:8>(v2807)
  t596 = extract<63:56>(v2805)
  t597 = extract<55:48>(v2805)
  t598 = extract<47:40>(v2805)
  t599 = extract<39:32>(v2805)
  t600 = extract<31:24>(v2805)
  t601 = extract<23:16>(v2805)
  t602 = extract<15:8>(v2805)
  t603 = extract<63:56>(v3010)
  t604 = extract<55:48>(v3010)
  t605 = extract<47:40>(v3010)
  t606 = extract<39:32>(v3010)
  t607 = extract<31:24>(v3010)
  t608 = extract<23:16>(v3010)
  t609 = extract<15:8>(v3010)
  t610 = extract<63:56>(v3049)
  t611 = extract<55:48>(v3049)
  t612 = extract<47:40>(v3049)
  t613 = extract<39:32>(v3049)
  t614 = extract<31:24>(v3049)
  t615 = extract<23:16>(v3049)
  t616 = extract<15:8>(v3049)
  t617 = extract<63:56>(v3075)
  t618 = extract<55:48>(v3075)
  t619 = extract<47:40>(v3075)
  t620 = extract<39:32>(v3075)
  t621 = extract<31:24>(v3075)
  t622 = extract<23:16>(v3075)
  t623 = extract<15:8>(v3075)
  t624 = extract<63:56>(v3088)
  t625 = extract<55:48>(v3088)
  t626 = extract<47:40>(v3088)
  t627 = extract<39:32>(v3088)
  t628 = extract<31:24>(v3088)
  t629 = extract<23:16>(v3088)
  t630 = extract<15:8>(v3088)
  t631 = extract<63:56>(v3101)
  t632 = extract<55:48>(v3101)
  t633 = extract<47:40>(v3101)
  t634 = extract<39:32>(v3101)
  t635 = extract<31:24>(v3101)
  t636 = extract<23:16>(v3101)
  t637 = extract<15:8>(v3101)
  t638 = extract<31:0>(v3847)
  t639 = (v3858 - 0xe062d1e9)
  t640 = (v3861 + 0x2a39)
  t641 = (v3931 - v3896)
  t642 = (extract<31:0>(v3889) + zext<?>(v3940))
  t643 = (v3946 + 0xffffffff)
  t644 = (v3990 - v3980)
  t645 = (v3963 + zext<?>(v3999))
  t646 = (v4007 >> 0x1e)
  t647 = (v4016 & 0x1)
  t648 = (v3851 - v3840)
  t649 = (extract<31:0>(v4032) + zext<?>(v4041))
  t650 = (v4047 >> 0x1e)
  t651 = (v4070 & 0x1)
  t652 = ((extract<7:0>(v4078) & (((v4364 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4078) & extract<7:0>(v4024)) ^ extract<7:0>(v4024))))) ^ (((v4364 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4078) & extract<7:0>(v4024)) ^ extract<7:0>(v4024)))))
  t653 = zext<?>(v4432)
  t654 = (v3870 * v4433)
  t655 = extract<63:56>(v4437)
  t656 = extract<55:48>(v4437)
  t657 = extract<47:40>(v4437)
  t658 = extract<39:32>(v4437)
  t659 = extract<31:24>(v4436)
  t660 = extract<23:16>(v4436)
  t661 = extract<15:8>(v4436)
  t662 = (extract<31:0>(v3847) + 0x10004)
  t663 = (v4452 * v4433)
  t664 = (v4461 + 0xfffffffe)
  t665 = extract<63:56>(v5112)
  t666 = extract<55:48>(v5112)
  t667 = extract<47:40>(v5112)
  t668 = extract<39:32>(v5112)
  t669 = extract<31:24>(v5111)
  t670 = extract<23:16>(v5111)
  t671 = extract<15:8>(v5111)
  t672 = (v5198 - v5205)
  t673 = (extract<31:0>(v5217) & extract<31:0>(v5145))
  t674 = extract<63:56>(v5220)
  t675 = extract<55:48>(v5220)
  t676 = extract<47:40>(v5220)
  t677 = extract<39:32>(v5220)
  t678 = extract<31:24>(v5219)
  t679 = extract<23:16>(v5219)
  t680 = extract<15:8>(v5219)
  t681 = extract<31:0>((0xffffffffffffd5c7 + (v5437 + v5439)))
  t682 = extract<15:8>((0xffffffffffffd5c7 + (v5437 + v5439)))
  t683 = extract<15:0>((0xffffffffffffd5c7 + (v5437 + v5439)))
  t684 = extract<15:0>(v5111)
  t685 = (v6444 - v6451)
  t686 = (v6516 - v6523)
  t687 = (v6590 - v6597)
  t688 = extract<63:56>(v6704)
  t689 = extract<55:48>(v6704)
  t690 = extract<47:40>(v6704)
  t691 = extract<39:32>(v6704)
  t692 = extract<31:24>(v6704)
  t693 = extract<23:16>(v6704)
  t694 = extract<15:8>(v6704)
  t695 = ((((v6531 == 1) ? 0x1 : 0x0) & ((v6459 == 1) ? 0x1 : 0x0)) & ((v6605 == 1) ? 0x1 : 0x0))
  t696 = zext<?>(v6796)
  t697 = extract<63:56>(v6824)
  t698 = extract<55:48>(v6824)
  t699 = extract<47:40>(v6824)
  t700 = extract<39:32>(v6824)
  t701 = extract<31:24>(v6824)
  t702 = extract<23:16>(v6824)
  t703 = extract<15:8>(v6824)
  t704 = extract<63:56>(v6948)
  t705 = extract<55:48>(v6948)
  t706 = extract<47:40>(v6948)
  t707 = extract<39:32>(v6948)
  t708 = extract<31:24>(v6948)
  t709 = extract<23:16>(v6948)
  t710 = extract<15:8>(v6948)
  t711 = extract<63:56>(v7182)
  t712 = extract<55:48>(v7182)
  t713 = extract<47:40>(v7182)
  t714 = extract<39:32>(v7182)
  t715 = extract<31:24>(v7182)
  t716 = extract<23:16>(v7182)
  t717 = extract<15:8>(v7182)
  t718 = extract<63:56>(v7227)
  t719 = extract<55:48>(v7227)
  t720 = extract<47:40>(v7227)
  t721 = extract<39:32>(v7227)
  t722 = extract<31:24>(v7227)
  t723 = extract<23:16>(v7227)
  t724 = extract<15:8>(v7227)
  t725 = extract<31:0>(v7302)
  t726 = (extract<31:0>(v7302) + zext<?>(v7321))
  t727 = (v7327 - (v7311 + zext<?>(v7345)))
  t728 = extract<63:56>(v7592)
  t729 = extract<55:48>(v7592)
  t730 = extract<47:40>(v7592)
  t731 = extract<39:32>(v7592)
  t732 = extract<31:24>(v7592)
  t733 = extract<23:16>(v7592)
  t734 = extract<15:8>(v7592)
  t735 = extract<63:56>(v7624)
  t736 = extract<55:48>(v7624)
  t737 = extract<47:40>(v7624)
  t738 = extract<39:32>(v7624)
  t739 = extract<31:24>(v7624)
  t740 = extract<23:16>(v7624)
  t741 = extract<15:8>(v7624)
  t742 = extract<63:56>(v7637)
  t743 = extract<55:48>(v7637)
  t744 = extract<47:40>(v7637)
  t745 = extract<39:32>(v7637)
  t746 = extract<31:24>(v7637)
  t747 = extract<23:16>(v7637)
  t748 = extract<15:8>(v7637)
  t749 = extract<63:56>(v7650)
  t750 = extract<55:48>(v7650)
  t751 = extract<47:40>(v7650)
  t752 = extract<39:32>(v7650)
  t753 = extract<31:24>(v7650)
  t754 = extract<23:16>(v7650)
  t755 = extract<15:8>(v7650)
  t756 = extract<63:56>(v7693)
  t757 = extract<55:48>(v7693)
  t758 = extract<47:40>(v7693)
  t759 = extract<39:32>(v7693)
  t760 = extract<31:24>(v7693)
  t761 = extract<23:16>(v7693)
  t762 = extract<15:8>(v7693)
  t763 = extract<63:56>(v7728)
  t764 = extract<55:48>(v7728)
  t765 = extract<47:40>(v7728)
  t766 = extract<39:32>(v7728)
  t767 = extract<31:24>(v7728)
  t768 = extract<23:16>(v7728)
  t769 = extract<15:8>(v7728)
  t770 = extract<31:0>(v7933)
  t771 = ((((v6605 == 1) ? 0x1 : 0x0) & ((v6459 == 1) ? 0x1 : 0x0)) & ((v6531 == 1) ? 0x1 : 0x0))
  t772 = zext<?>(v7950)
  t773 = extract<31:0>(v7943)
  t774 = extract<63:56>(v8412)
  t775 = extract<55:48>(v8412)
  t776 = extract<47:40>(v8412)
  t777 = extract<39:32>(v8412)
  t778 = extract<31:24>(v8412)
  t779 = extract<23:16>(v8412)
  t780 = extract<15:8>(v8412)
  t781 = extract<63:56>(v8699)
  t782 = extract<55:48>(v8699)
  t783 = extract<47:40>(v8699)
  t784 = extract<39:32>(v8699)
  t785 = extract<31:24>(v8699)
  t786 = extract<23:16>(v8699)
  t787 = extract<15:8>(v8699)
  t788 = extract<63:56>(v8752)
  t789 = extract<55:48>(v8752)
  t790 = extract<47:40>(v8752)
  t791 = extract<39:32>(v8752)
  t792 = extract<31:24>(v8752)
  t793 = extract<23:16>(v8752)
  t794 = extract<15:8>(v8752)
  t795 = (v8892 - v8899)
  t796 = (0x1 & ((v9003 == 1) ? 0x1 : 0x0))
  t797 = zext<?>(v9016)
  t798 = (extract<31:0>(v8938) & v9017)
  t799 = extract<63:56>(v9028)
  t800 = extract<55:48>(v9028)
  t801 = extract<47:40>(v9028)
  t802 = extract<39:32>(v9028)
  t803 = extract<31:24>(v9028)
  t804 = extract<23:16>(v9028)
  t805 = extract<15:8>(v9028)
  t806 = extract<63:56>(v9196)
  t807 = extract<55:48>(v9196)
  t808 = extract<47:40>(v9196)
  t809 = extract<39:32>(v9196)
  t810 = extract<31:24>(v9196)
  t811 = extract<23:16>(v9196)
  t812 = extract<15:8>(v9196)
  t813 = extract<63:56>(v9141)
  t814 = extract<55:48>(v9141)
  t815 = extract<47:40>(v9141)
  t816 = extract<39:32>(v9141)
  t817 = extract<31:24>(v9141)
  t818 = extract<23:16>(v9141)
  t819 = extract<15:8>(v9141)
  t820 = extract<63:56>(v9247)
  t821 = extract<55:48>(v9247)
  t822 = extract<47:40>(v9247)
  t823 = extract<39:32>(v9247)
  t824 = extract<31:24>(v9247)
  t825 = extract<23:16>(v9247)
  t826 = extract<15:8>(v9247)
  t827 = extract<63:56>(v9327)
  t828 = extract<55:48>(v9327)
  t829 = extract<47:40>(v9327)
  t830 = extract<39:32>(v9327)
  t831 = extract<31:24>(v9327)
  t832 = extract<23:16>(v9327)
  t833 = extract<15:8>(v9327)
  t834 = (extract<31:0>(v9390) & 0x1)
  t835 = extract<63:56>(v9604)
  t836 = extract<55:48>(v9604)
  t837 = extract<47:40>(v9604)
  t838 = extract<39:32>(v9604)
  t839 = extract<31:24>(v9603)
  t840 = extract<23:16>(v9603)
  t841 = extract<15:8>(v9603)
  t842 = extract<63:56>(v9818)
  t843 = extract<55:48>(v9818)
  t844 = extract<47:40>(v9818)
  t845 = extract<39:32>(v9818)
  t846 = extract<31:24>(v9818)
  t847 = extract<23:16>(v9818)
  t848 = extract<15:8>(v9818)
  t849 = extract<63:56>(v9021)
  t850 = extract<55:48>(v9021)
  t851 = extract<47:40>(v9021)
  t852 = extract<39:32>(v9021)
  t853 = extract<31:24>(v9020)
  t854 = extract<23:16>(v9020)
  t855 = extract<15:8>(v9020)
  t856 = extract<63:56>(v9897)
  t857 = extract<55:48>(v9897)
  t858 = extract<47:40>(v9897)
  t859 = extract<39:32>(v9897)
  t860 = extract<31:24>(v9897)
  t861 = extract<23:16>(v9897)
  t862 = extract<15:8>(v9897)
  t863 = extract<63:56>(v9912)
  t864 = extract<55:48>(v9912)
  t865 = extract<47:40>(v9912)
  t866 = extract<39:32>(v9912)
  t867 = extract<31:24>(v9912)
  t868 = extract<23:16>(v9912)
  t869 = extract<15:8>(v9912)
  t870 = extract<63:56>(v9940)
  t871 = extract<55:48>(v9940)
  t872 = extract<47:40>(v9940)
  t873 = extract<39:32>(v9940)
  t874 = extract<31:24>(v9940)
  t875 = extract<23:16>(v9940)
  t876 = extract<15:8>(v9940)
  t877 = extract<63:56>(v9955)
  t878 = extract<55:48>(v9955)
  t879 = extract<47:40>(v9955)
  t880 = extract<39:32>(v9955)
  t881 = extract<31:24>(v9955)
  t882 = extract<23:16>(v9955)
  t883 = extract<15:8>(v9955)
  t884 = extract<63:56>(v9968)
  t885 = extract<55:48>(v9968)
  t886 = extract<47:40>(v9968)
  t887 = extract<39:32>(v9968)
  t888 = extract<31:24>(v9968)
  t889 = extract<23:16>(v9968)
  t890 = extract<15:8>(v9968)
  t891 = extract<63:56>(v9925)
  t892 = extract<55:48>(v9925)
  t893 = extract<47:40>(v9925)
  t894 = extract<39:32>(v9925)
  t895 = extract<31:24>(v9925)
  t896 = extract<23:16>(v9925)
  t897 = extract<15:8>(v9925)
  t898 = extract<63:56>(v10028)
  t899 = extract<55:48>(v10028)
  t900 = extract<47:40>(v10028)
  t901 = extract<39:32>(v10028)
  t902 = extract<31:24>(v10028)
  t903 = extract<23:16>(v10028)
  t904 = extract<15:8>(v10028)
  t905 = extract<63:56>(v10065)
  t906 = extract<55:48>(v10065)
  t907 = extract<47:40>(v10065)
  t908 = extract<39:32>(v10065)
  t909 = extract<31:24>(v10065)
  t910 = extract<23:16>(v10065)
  t911 = extract<15:8>(v10065)
  t912 = (v9999 - 0x10)
  t913 = (extract<31:0>(v10086) + zext<?>(v10095))
  t914 = (v10672 - v10679)
  t915 = (extract<31:0>(v10691) & extract<31:0>(v10619))
  t916 = extract<63:56>(v10694)
  t917 = extract<55:48>(v10694)
  t918 = extract<47:40>(v10694)
  t919 = extract<39:32>(v10694)
  t920 = extract<31:24>(v10693)
  t921 = extract<23:16>(v10693)
  t922 = extract<15:8>(v10693)
  t923 = extract<63:56>(v11170)
  t924 = extract<55:48>(v11170)
  t925 = extract<47:40>(v11170)
  t926 = extract<39:32>(v11170)
  t927 = extract<31:24>(v11170)
  t928 = extract<23:16>(v11170)
  t929 = extract<15:8>(v11170)
  t930 = extract<63:56>(v11459)
  t931 = extract<55:48>(v11459)
  t932 = extract<47:40>(v11459)
  t933 = extract<39:32>(v11459)
  t934 = extract<31:24>(v11459)
  t935 = extract<23:16>(v11459)
  t936 = extract<15:8>(v11459)
  t937 = extract<63:56>(v11326)
  t938 = extract<55:48>(v11326)
  t939 = extract<47:40>(v11326)
  t940 = extract<39:32>(v11326)
  t941 = extract<31:24>(v11326)
  t942 = extract<23:16>(v11326)
  t943 = extract<15:8>(v11326)
  t944 = extract<63:56>(v10890)
  t945 = extract<55:48>(v10890)
  t946 = extract<47:40>(v10890)
  t947 = extract<39:32>(v10890)
  t948 = extract<31:24>(v10890)
  t949 = extract<23:16>(v10890)
  t950 = extract<15:8>(v10890)
  t951 = extract<63:56>(v11422)
  t952 = extract<55:48>(v11422)
  t953 = extract<47:40>(v11422)
  t954 = extract<39:32>(v11422)
  t955 = extract<31:24>(v11422)
  t956 = extract<23:16>(v11422)
  t957 = extract<15:8>(v11422)
  t958 = extract<63:56>(v11505)
  t959 = extract<55:48>(v11505)
  t960 = extract<47:40>(v11505)
  t961 = extract<39:32>(v11505)
  t962 = extract<31:24>(v11505)
  t963 = extract<23:16>(v11505)
  t964 = extract<15:8>(v11505)
  t965 = ((v11455 == 0) ? 0x1 : 0x0)
  t966 = zext<?>(v11529)
  t967 = extract<63:56>(v11665)
  t968 = extract<55:48>(v11665)
  t969 = extract<47:40>(v11665)
  t970 = extract<39:32>(v11665)
  t971 = extract<31:24>(v11665)
  t972 = extract<23:16>(v11665)
  t973 = extract<15:8>(v11665)
  t974 = extract<63:56>(v11738)
  t975 = extract<55:48>(v11738)
  t976 = extract<47:40>(v11738)
  t977 = extract<39:32>(v11738)
  t978 = extract<31:24>(v11738)
  t979 = extract<23:16>(v11738)
  t980 = extract<15:8>(v11738)
  t981 = extract<63:56>(v12031)
  t982 = extract<55:48>(v12031)
  t983 = extract<47:40>(v12031)
  t984 = extract<39:32>(v12031)
  t985 = extract<31:24>(v12031)
  t986 = extract<23:16>(v12031)
  t987 = extract<15:8>(v12031)
  t988 = extract<63:56>(v12007)
  t989 = extract<55:48>(v12007)
  t990 = extract<47:40>(v12007)
  t991 = extract<39:32>(v12007)
  t992 = extract<31:24>(v12007)
  t993 = extract<23:16>(v12007)
  t994 = extract<15:8>(v12007)
  t995 = extract<63:56>(v12015)
  t996 = extract<55:48>(v12015)
  t997 = extract<47:40>(v12015)
  t998 = extract<39:32>(v12015)
  t999 = extract<31:24>(v12015)
  t1000 = extract<23:16>(v12015)
  t1001 = extract<15:8>(v12015)
  t1002 = extract<63:56>(v12047)
  t1003 = extract<55:48>(v12047)
  t1004 = extract<47:40>(v12047)
  t1005 = extract<39:32>(v12047)
  t1006 = extract<31:24>(v12047)
  t1007 = extract<23:16>(v12047)
  t1008 = extract<15:8>(v12047)
  t1009 = extract<63:56>(v12045)
  t1010 = extract<55:48>(v12045)
  t1011 = extract<47:40>(v12045)
  t1012 = extract<39:32>(v12045)
  t1013 = extract<31:24>(v12045)
  t1014 = extract<23:16>(v12045)
  t1015 = extract<15:8>(v12045)
  t1016 = extract<63:56>(-(v12302))
  t1017 = extract<55:48>(-(v12302))
  t1018 = extract<47:40>(-(v12302))
  t1019 = extract<39:32>(-(v12302))
  t1020 = extract<31:24>(-(v12302))
  t1021 = extract<23:16>(-(v12302))
  t1022 = extract<15:8>(-(v12302))
  t1023 = -(v12302)
  t1024 = (v12361 - 0x40)
  t1025 = (v12361 - 0x320)
  t1026 = extract<63:56>(v12342)
  t1027 = extract<55:48>(v12342)
  t1028 = extract<47:40>(v12342)
  t1029 = extract<39:32>(v12342)
  t1030 = extract<31:24>(v12342)
  t1031 = extract<23:16>(v12342)
  t1032 = extract<15:8>(v12342)
  t1033 = extract<63:56>(v12361)
  t1034 = extract<55:48>(v12361)
  t1035 = extract<47:40>(v12361)
  t1036 = extract<39:32>(v12361)
  t1037 = extract<31:24>(v12361)
  t1038 = extract<23:16>(v12361)
  t1039 = extract<15:8>(v12361)
  t1040 = extract<63:56>(v12369)
  t1041 = extract<55:48>(v12369)
  t1042 = extract<47:40>(v12369)
  t1043 = extract<39:32>(v12369)
  t1044 = extract<31:24>(v12369)
  t1045 = extract<23:16>(v12369)
  t1046 = extract<15:8>(v12369)
  t1047 = extract<63:56>(v12390)
  t1048 = extract<55:48>(v12390)
  t1049 = extract<47:40>(v12390)
  t1050 = extract<39:32>(v12390)
  t1051 = extract<31:24>(v12390)
  t1052 = extract<23:16>(v12390)
  t1053 = extract<15:8>(v12390)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f53f2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e804d8: mov rbp, rsp
    rbp = v2770;

    // 0x140e804e2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e804ed: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x140e804f2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140e804fe: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140e8051d: imul r8, r9
    r8 = t1;

    // 0x140e80569: mov rdx, rsi
    rdx = v2919;

    // 0x140e8057d: imul r13, r9
    r13 = t2;

    // 0x140e80581: lea rcx, [r13 - 0x168]
    rcx = t3;

    // 0x140e80589: add rcx, rbp
    rcx = t4;

    // 0x140e8058c: sub rcx, rax
    rcx = t5;

    // 0x140e80599: add rsi, rcx
    rsi = t6;

    // 0x140e805a8: imul rsi, rcx
    rsi = v2960;

    // 0x140e805ac: add rax, r8
    rax = t7;

    // 0x140e805af: add rax, rsi
    rax = t8;

    // 0x140e805b2: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140e805bb: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140e805c7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140e805d6: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140e805e5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140e805f1: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140e80600: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140e8060f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140e80657: mov rdi, rcx
    rdi = v3116;

    // 0x140e8065a: mov r9, rcx
    r9 = v3116;

    // 0x140e8065d: xor rdi, rsi
    rdi = v3156;

    // 0x140e80664: mov rcx, rdi
    rcx = v3169;

    // 0x140e8066b: mov rdx, rdi
    rdx = v3169;

    // 0x140e80693: mov rsi, r9
    rsi = v3160;

    // 0x140e80696: mov r10, r9
    r10 = v3160;

    // 0x140e80699: xor rsi, rax
    rsi = v3219;

    // 0x140e806a0: mov rcx, rsi
    rcx = v3232;

    // 0x140e806a7: mov rdi, rsi
    rdi = v3232;

    // 0x140e806bb: mov r9, rdx
    r9 = v3215;

    // 0x140e806e6: mov rdi, r10
    rdi = v3223;

    // 0x140e806e9: xor rdi, rsi
    rdi = v3320;

    // 0x140e806f0: mov rcx, rdi
    rcx = v3331;

    // 0x140e806f7: mov rbx, rdi
    rbx = v3331;

    // 0x140e80743: mov rsi, r10
    rsi = v3223;

    // 0x140e80746: xor rsi, rax
    rsi = v3437;

    // 0x140e8074d: mov rcx, rsi
    rcx = v3448;

    // 0x140e80754: mov rdi, rsi
    rdi = v3448;

    // 0x140e80799: mov rsi, r15
    rsi = v2820;

    // 0x140e807be: mov rbx, r10
    rbx = v3223;

    // 0x140e807c1: xor rbx, rdi
    rbx = v3573;

    // 0x140e807c8: mov rcx, rbx
    rcx = v3595;

    // 0x140e807cf: mov rax, rbx
    rax = v3595;

    // 0x140e807d9: mov r15, qword ptr [rbp - 0x20]
    r15 = v3062;

    // 0x140e807e1: add r9, r8
    r9 = v2833;

    // 0x140e807f5: mov r8, r10
    r8 = v3223;

    // 0x140e807f8: xor r8, rdi
    r8 = v3649;

    // 0x140e807ff: mov rcx, r8
    rcx = v3660;

    // 0x140e80806: mov rbx, r8
    rbx = v3660;

    // 0x140e80846: mov r11, r14
    r11 = v3200;

    // 0x140e80849: imul r11, rbx
    r11 = v3745;

    // 0x140e8086c: imul rdx, qword ptr [rbp - 0x18]
    rdx = v3774;

    // 0x140e8088e: mov rdi, r9
    rdi = v3630;

    // 0x140e80891: and rdi, rsi
    rdi = t9;

    // 0x140e80894: lea r14, [rcx + r9]
    r14 = t10;

    // 0x140e80898: mov r8, r14
    r8 = v3847;

    // 0x140e8089b: and r8, rsi
    r8 = t11;

    // 0x140e8089e: mov r11d, r14d
    r11 = t12;

    // 0x140e808a1: sub r11d, edx
    r11 = t13;

    // 0x140e808a4: add r11d, 0x2a39
    r11 = t14;

    // 0x140e808ab: add r13, r15
    r13 = v2936;

    // 0x140e808ae: mov rdx, r13
    rdx = v3879;

    // 0x140e808b1: shr rdx, 0x21
    rdx = t15;

    // 0x140e808b8: sub r13, rcx
    r13 = t16;

    // 0x140e808c6: mov r12, r13
    r12 = v3903;

    // 0x140e808c9: and r12, rsi
    r12 = t17;

    // 0x140e808cf: adc edx, 0
    rdx = t18;

    // 0x140e808d6: adc edx, -1
    rdx = t19;

    // 0x140e808d9: sub edx, ecx
    rdx = t19;

    // 0x140e808e0: add r13, rax
    r13 = t20;

    // 0x140e808e3: and r13, rsi
    r13 = t21;

    // 0x140e808e9: mov esi, edx
    rsi = t19;

    // 0x140e808eb: adc esi, 0
    rsi = t22;

    // 0x140e808ee: shr esi, 0x1e
    rsi = t23;

    // 0x140e808f1: and esi, 1
    rsi = t24;

    // 0x140e808f4: shr r9, 0x21
    r9 = t25;

    // 0x140e808fb: adc r9d, ecx
    r9 = t26;

    // 0x140e808fe: shl rdx, 0x21
    rdx = t27;

    // 0x140e80902: or rdx, r12
    rdx = t28;

    // 0x140e80905: shr r9d, 0x1e
    r9 = t29;

    // 0x140e80909: and r9d, 1
    r9 = t30;

    // 0x140e80917: mov r8, rdx
    r8 = v4063;

    // 0x140e8091a: xor r8, rdi
    r8 = t31;

    // 0x140e8091d: imul r8, rdi
    r8 = t32;

    // 0x140e80921: mov rcx, r8
    rcx = v4097;

    // 0x140e80924: shr rcx, 0x3c
    rcx = t33;

    // 0x140e80928: mov rax, r8
    rax = v4097;

    // 0x140e8092b: shr rax, 0x20
    rax = t34;

    // 0x140e8092f: shr rax, cl
    rax = t35;

    // 0x140e80932: mov r12d, r9d
    r12 = t30;

    // 0x140e80935: and r12b, sil
    r12 = t36;

    // 0x140e80938: xor r12b, sil
    r12 = t37;

    // 0x140e8093b: xor rax, r8
    rax = t38;

    // 0x140e8093e: imul rax, rdi
    rax = t39;

    // 0x140e8094c: mov r8, rdx
    r8 = v4063;

    // 0x140e8094f: xor r8, rdi
    r8 = t40;

    // 0x140e80952: imul r8, rdi
    r8 = t41;

    // 0x140e80956: mov rcx, r8
    rcx = v4164;

    // 0x140e80959: shr rcx, 0x3c
    rcx = t42;

    // 0x140e8095d: mov rsi, r8
    rsi = v4164;

    // 0x140e80960: shr rsi, 0x20
    rsi = t43;

    // 0x140e80964: shr rsi, cl
    rsi = t44;

    // 0x140e80967: xor rsi, r8
    rsi = t45;

    // 0x140e8096a: imul rsi, rdi
    rsi = t46;

    // 0x140e8096e: xor rax, rsi
    rax = t47;

    // 0x140e8097b: mov r13, rdx
    r13 = v4063;

    // 0x140e8097e: xor r13, r10
    r13 = t48;

    // 0x140e80981: imul r13, r10
    r13 = t49;

    // 0x140e80985: mov rcx, r13
    rcx = v4222;

    // 0x140e80988: shr rcx, 0x3c
    rcx = t50;

    // 0x140e8098c: mov rdi, r13
    rdi = v4222;

    // 0x140e8098f: shr rdi, 0x20
    rdi = t51;

    // 0x140e80993: shr rdi, cl
    rdi = t52;

    // 0x140e809a0: xor r8, rax
    r8 = t53;

    // 0x140e809a3: xor rdi, r13
    rdi = t54;

    // 0x140e809a6: imul rdi, r10
    rdi = t55;

    // 0x140e809aa: xor rdi, rsi
    rdi = t56;

    // 0x140e809b7: xor rdx, rax
    rdx = t57;

    // 0x140e809ba: imul rdx, rax
    rdx = t58;

    // 0x140e809be: mov rcx, rdx
    rcx = v4287;

    // 0x140e809c1: shr rcx, 0x3c
    rcx = t59;

    // 0x140e809c5: mov r10, rdx
    r10 = v4287;

    // 0x140e809c8: shr r10, 0x20
    r10 = t60;

    // 0x140e809cc: shr r10, cl
    r10 = t61;

    // 0x140e809d9: xor rcx, rdi
    rcx = t62;

    // 0x140e809dc: or rcx, r8
    rcx = t63;

    // 0x140e809df: xor r10, rdx
    r10 = t64;

    // 0x140e809e2: imul r10, rax
    r10 = t65;

    // 0x140e809e6: xor r10, rsi
    r10 = t66;

    // 0x140e809f3: xor rax, r10
    rax = t67;

    // 0x140e809f6: or rax, rcx
    rax = t68;

    // 0x140e809f9: setne al
    rax = t69;

    // 0x140e80a06: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2820;

    // 0x140e80a0d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3023;

    // 0x140e80a2b: not r12b
    r12 = t70;

    // 0x140e80a2e: and al, r12b
    rax = t71;

    // 0x140e80a31: and r9b, al
    r9 = t72;

    // 0x140e80a34: xor r9b, al
    r9 = t73;

    // 0x140e80a37: movzx eax, r9b
    rax = t74;

    // 0x140e80a3b: imul r11d, eax
    r11 = t75;

    // 0x140e80a46: add r14d, 0x10004
    r14 = t76;

    // 0x140e80a4d: imul r14d, eax
    r14 = t77;

    // 0x140e80a51: mov r13, r14
    r13 = v4462;

    // 0x140e80a71: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3036;

    // 0x140e80a78: mov rcx, r9
    rcx = v4495;

    // 0x140e80a9b: mov r8, rax
    r8 = v4526;

    // 0x140e80ad8: imul r15, rbx
    r15 = v4401;

    // 0x140e80adc: imul r14, rbx
    r14 = v4487;

    // 0x140e80ae0: imul r8, rbx
    r8 = v4534;

    // 0x140e80ae4: imul rax, rbx
    rax = v4555;

    // 0x140e80ae8: imul rsi, rbx
    rsi = v4582;

    // 0x140e80aec: mov r11, qword ptr [rbp - 0x28]
    r11 = v3755;

    // 0x140e80af0: mov rcx, r11
    rcx = v4610;

    // 0x140e80af6: mov rbx, rcx
    rbx = v4614;

    // 0x140e80af9: mov rcx, r10
    rcx = v4381;

    // 0x140e80aff: mov rdi, r11
    rdi = v4610;

    // 0x140e80b05: mov r10, rdi
    r10 = v4636;

    // 0x140e80b0b: mov rdi, r11
    rdi = v4610;

    // 0x140e80b18: mov r8, r11
    r8 = v4610;

    // 0x140e80b32: mov rax, qword ptr [rbp - 0x18]
    rax = v2977;

    // 0x140e80b36: imul rbx, rax
    rbx = v4622;

    // 0x140e80b3e: imul r10, rax
    r10 = v4644;

    // 0x140e80b46: imul rdi, rax
    rdi = v4656;

    // 0x140e80b51: imul r8, rax
    r8 = v4685;

    // 0x140e80b5c: imul r11, rax
    r11 = v4731;

    // 0x140e80b7b: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3088;

    // 0x140e80b82: mov r8, r12
    r8 = v4827;

    // 0x140e80b85: xor r8, rdi
    r8 = t78;

    // 0x140e80b88: imul r8, rdi
    r8 = t79;

    // 0x140e80b8c: mov rcx, r8
    rcx = v4838;

    // 0x140e80b8f: shr rcx, 0x3c
    rcx = t80;

    // 0x140e80b93: mov r10, r8
    r10 = v4838;

    // 0x140e80b96: shr r10, 0x20
    r10 = t81;

    // 0x140e80b9a: shr r10, cl
    r10 = t82;

    // 0x140e80bb4: xor r10, r8
    r10 = t83;

    // 0x140e80bb7: imul r10, rdi
    r10 = t84;

    // 0x140e80bc5: mov rdi, r12
    rdi = v4827;

    // 0x140e80bc8: mov rax, r12
    rax = v4827;

    // 0x140e80bcb: xor rdi, rsi
    rdi = t85;

    // 0x140e80bce: imul rdi, rsi
    rdi = t86;

    // 0x140e80bd2: mov rcx, rdi
    rcx = v4920;

    // 0x140e80bd5: shr rcx, 0x3c
    rcx = t87;

    // 0x140e80bd9: mov r12, rdi
    r12 = v4920;

    // 0x140e80bdc: shr r12, 0x20
    r12 = t88;

    // 0x140e80be0: shr r12, cl
    r12 = t89;

    // 0x140e80be3: xor r12, rdi
    r12 = t90;

    // 0x140e80be6: imul r12, rsi
    r12 = t91;

    // 0x140e80bea: xor r10, r12
    r10 = t92;

    // 0x140e80bf7: mov r9, rax
    r9 = v4911;

    // 0x140e80bfa: xor r9, r8
    r9 = t93;

    // 0x140e80bfd: imul r9, r8
    r9 = t94;

    // 0x140e80c01: mov rcx, r9
    rcx = v4978;

    // 0x140e80c04: shr rcx, 0x3c
    rcx = t95;

    // 0x140e80c08: mov rdi, r9
    rdi = v4978;

    // 0x140e80c0b: shr rdi, 0x20
    rdi = t96;

    // 0x140e80c0f: shr rdi, cl
    rdi = t97;

    // 0x140e80c1c: add r11, r10
    r11 = t98;

    // 0x140e80c1f: xor rdi, r9
    rdi = t99;

    // 0x140e80c22: imul rdi, r8
    rdi = t100;

    // 0x140e80c26: xor rdi, r12
    rdi = t101;

    // 0x140e80c33: mov r9, rax
    r9 = v4911;

    // 0x140e80c36: xor r9, r8
    r9 = t102;

    // 0x140e80c39: imul r9, r8
    r9 = t103;

    // 0x140e80c3d: mov rcx, r9
    rcx = v5046;

    // 0x140e80c40: shr rcx, 0x3c
    rcx = t104;

    // 0x140e80c44: mov r10, r9
    r10 = v5046;

    // 0x140e80c47: shr r10, 0x20
    r10 = t105;

    // 0x140e80c4b: shr r10, cl
    r10 = t106;

    // 0x140e80c58: xor rcx, rdi
    rcx = t107;

    // 0x140e80c5b: xor r10, r9
    r10 = t108;

    // 0x140e80c5e: imul r10, r8
    r10 = t109;

    // 0x140e80c62: xor r10, r12
    r10 = t110;

    // 0x140e80c6f: xor r8, r10
    r8 = t111;

    // 0x140e80c72: add r13d, -2
    r13 = t112;

    // 0x140e80c7c: or r8, rcx
    r8 = t113;

    // 0x140e80c7f: sete dil
    rdi = t114;

    // 0x140e80c8d: mov r9, rax
    r9 = v4911;

    // 0x140e80c90: xor r9, r8
    r9 = t115;

    // 0x140e80c93: imul r9, r8
    r9 = t116;

    // 0x140e80c97: mov rcx, r9
    rcx = v5158;

    // 0x140e80c9a: shr rcx, 0x3c
    rcx = t117;

    // 0x140e80c9e: mov r10, r9
    r10 = v5158;

    // 0x140e80ca1: shr r10, 0x20
    r10 = t118;

    // 0x140e80ca5: shr r10, cl
    r10 = t119;

    // 0x140e80ca8: xor r10, r9
    r10 = t120;

    // 0x140e80cab: imul r10, r8
    r10 = t121;

    // 0x140e80caf: xor r10, r12
    r10 = t122;

    // 0x140e80cc4: sete cl
    rcx = t123;

    // 0x140e80cc7: and ecx, edi
    rcx = t124;

    // 0x140e80cd0: imul r11, rcx
    r11 = t125;

    // 0x140e80cf4: mov rax, rdx
    rax = v4370;

    // 0x140e80d05: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3062;

    // 0x140e80d09: mov r8, rdx
    r8 = v5279;

    // 0x140e80d0c: xor r8, rdi
    r8 = v5277;

    // 0x140e80d13: mov rcx, r8
    rcx = v5290;

    // 0x140e80d1a: mov r12, r8
    r12 = v5290;

    // 0x140e80d35: mov r8, rdx
    r8 = v5279;

    // 0x140e80d38: xor r8, rdi
    r8 = v5330;

    // 0x140e80d3f: mov rcx, r8
    rcx = v5341;

    // 0x140e80d46: mov r9, r8
    r9 = v5341;

    // 0x140e80d61: sub r13, r11
    r13 = t126;

    // 0x140e80d84: mov rax, qword ptr [rbp - 0xa0]
    rax = v3818;

    // 0x140e80d8b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4437;

    // 0x140e80d92: lea edi, [rax + rcx - 0x2a39]
    rdi = t127;

    // 0x140e80dac: mov r9, rdx
    r9 = v5279;

    // 0x140e80daf: xor r9, r8
    r9 = v5450;

    // 0x140e80db6: mov rcx, r9
    rcx = v5461;

    // 0x140e80dbd: mov r10, r9
    r10 = v5461;

    // 0x140e80dc7: mov rax, qword ptr [rbp - 0x48]
    rax = v3782;

    // 0x140e80dcb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3801;

    // 0x140e80e01: mov r10, rdx
    r10 = v5279;

    // 0x140e80e04: mov r8, rdx
    r8 = v5279;

    // 0x140e80e07: xor r8, rax
    r8 = v5547;

    // 0x140e80e0e: mov rcx, r8
    rcx = v5560;

    // 0x140e80e15: mov r9, r8
    r9 = v5560;

    // 0x140e80e1f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4741;

    // 0x140e80e23: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5112;

    // 0x140e80e2c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4756;

    // 0x140e80e65: mov rsi, r10
    rsi = v5549;

    // 0x140e80e68: xor rsi, rax
    rsi = v5671;

    // 0x140e80e6f: mov rcx, rsi
    rcx = v5682;

    // 0x140e80e76: mov r8, rsi
    r8 = v5682;

    // 0x140e80e8e: add r13, r11
    r13 = v5238;

    // 0x140e80e91: mov rcx, r8
    rcx = v5722;

    // 0x140e80e94: sub rcx, r13
    rcx = t128;

    // 0x140e80ea1: add r12, rcx
    r12 = t129;

    // 0x140e80eb4: add r12, r13
    r12 = v5740;

    // 0x140e80ec1: mov r11, qword ptr [rbp - 0x90]
    r11 = v3223;

    // 0x140e80ec8: mov rdi, r11
    rdi = v5809;

    // 0x140e80ecb: xor rdi, rdx
    rdi = v5807;

    // 0x140e80ed2: mov rcx, rdi
    rcx = v5820;

    // 0x140e80ed9: mov rsi, rdi
    rsi = v5820;

    // 0x140e80eed: mov r9, r11
    r9 = v5809;

    // 0x140e80ef0: xor r9, r8
    r9 = v5849;

    // 0x140e80ef7: mov rcx, r9
    rcx = v5860;

    // 0x140e80efe: mov r10, r9
    r10 = v5860;

    // 0x140e80f30: mov r8, r11
    r8 = v5809;

    // 0x140e80f33: xor r8, rdx
    r8 = v5927;

    // 0x140e80f3a: mov rcx, r8
    rcx = v5938;

    // 0x140e80f41: mov r10, r8
    r10 = v5938;

    // 0x140e80f52: mov r8, qword ptr [rbp - 0x60]
    r8 = v2820;

    // 0x140e80f68: sub rdx, r12
    rdx = t130;

    // 0x140e80f76: mov r13, rdx
    r13 = v6014;

    // 0x140e80f9f: mov r14, r11
    r14 = v5809;

    // 0x140e80fa2: xor r14, r10
    r14 = v6056;

    // 0x140e80fa9: mov rcx, r14
    rcx = v6067;

    // 0x140e80fb0: mov r15, r14
    r15 = v6067;

    // 0x140e80ff1: mov rdx, rdi
    rdx = v6173;

    // 0x140e81002: mov r10, r11
    r10 = v5809;

    // 0x140e81005: xor r10, rdi
    r10 = v6193;

    // 0x140e8100c: mov rcx, r10
    rcx = v6204;

    // 0x140e81013: mov r9, r10
    r9 = v6204;

    // 0x140e81028: sub r9, r12
    r9 = t131;

    // 0x140e8102b: mov rax, r13
    rax = v6018;

    // 0x140e81035: sub r9, r13
    r9 = v6251;

    // 0x140e81042: add rdi, r9
    rdi = t132;

    // 0x140e8104f: mov r13, qword ptr [rbp - 0x58]
    r13 = v3010;

    // 0x140e81053: mov r10, r13
    r10 = v6292;

    // 0x140e81056: xor r10, r9
    r10 = t133;

    // 0x140e81059: imul r10, r9
    r10 = t134;

    // 0x140e8105d: mov rcx, r10
    rcx = v6303;

    // 0x140e81060: shr rcx, 0x3c
    rcx = t135;

    // 0x140e81064: mov r11, r10
    r11 = v6303;

    // 0x140e81067: shr r11, 0x20
    r11 = t136;

    // 0x140e8106b: shr r11, cl
    r11 = t137;

    // 0x140e8106e: xor r11, r10
    r11 = t138;

    // 0x140e8107b: mov r15, r13
    r15 = v6292;

    // 0x140e8107e: xor r15, r14
    r15 = t139;

    // 0x140e81081: imul r15, r14
    r15 = t140;

    // 0x140e81085: mov rcx, r15
    rcx = v6350;

    // 0x140e81088: shr rcx, 0x3c
    rcx = t141;

    // 0x140e8108c: mov r10, r15
    r10 = v6350;

    // 0x140e8108f: shr r10, 0x20
    r10 = t142;

    // 0x140e81093: shr r10, cl
    r10 = t143;

    // 0x140e81096: imul r11, r9
    r11 = t144;

    // 0x140e8109a: xor r10, r15
    r10 = t145;

    // 0x140e8109d: imul r10, r14
    r10 = t146;

    // 0x140e810af: add rdx, r12
    rdx = v5799;

    // 0x140e810bc: sub r9, rdx
    r9 = t147;

    // 0x140e810ca: xor r11, r10
    r11 = t148;

    // 0x140e810e8: mov r14, r13
    r14 = v6292;

    // 0x140e810eb: xor r14, r11
    r14 = t149;

    // 0x140e810ee: imul r14, r11
    r14 = t150;

    // 0x140e810f2: mov rcx, r14
    rcx = v6476;

    // 0x140e810f5: shr rcx, 0x3c
    rcx = t151;

    // 0x140e810f9: mov r15, r14
    r15 = v6476;

    // 0x140e810fc: shr r15, 0x20
    r15 = t152;

    // 0x140e81100: shr r15, cl
    r15 = t153;

    // 0x140e81103: xor r15, r14
    r15 = t154;

    // 0x140e81106: imul r15, r11
    r15 = t155;

    // 0x140e8110a: xor r15, r10
    r15 = t156;

    // 0x140e8111a: sete sil
    rsi = t157;

    // 0x140e8112f: mov r14, r13
    r14 = v6292;

    // 0x140e81132: xor r14, r11
    r14 = t158;

    // 0x140e81135: imul r14, r11
    r14 = t159;

    // 0x140e81139: mov rcx, r14
    rcx = v6550;

    // 0x140e8113c: shr rcx, 0x3c
    rcx = t160;

    // 0x140e81140: mov r15, r14
    r15 = v6550;

    // 0x140e81143: shr r15, 0x20
    r15 = t161;

    // 0x140e81147: shr r15, cl
    r15 = t162;

    // 0x140e8114a: xor r15, r14
    r15 = t163;

    // 0x140e8114d: imul r15, r11
    r15 = t164;

    // 0x140e81151: xor r15, r10
    r15 = t165;

    // 0x140e81161: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4664;

    // 0x140e81165: mov r8, qword ptr [rbp - 0x110]
    r8 = v4771;

    // 0x140e8116c: mov rbx, qword ptr [r8 + rcx]
    rbx = v5549;

    // 0x140e81170: sete r11b
    r11 = t166;

    // 0x140e81182: mov r15, r13
    r15 = v6292;

    // 0x140e81185: xor r15, r14
    r15 = t167;

    // 0x140e81188: imul r15, r14
    r15 = t168;

    // 0x140e8118c: mov rcx, r15
    rcx = v6630;

    // 0x140e8118f: shr rcx, 0x3c
    rcx = t169;

    // 0x140e81193: mov rax, r15
    rax = v6630;

    // 0x140e81196: shr rax, 0x20
    rax = t170;

    // 0x140e8119a: shr rax, cl
    rax = t171;

    // 0x140e8119d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4693;

    // 0x140e811a4: mov r8, qword ptr [rbp - 0x118]
    r8 = v4786;

    // 0x140e811ab: mov rcx, qword ptr [r8 + rcx]
    rcx = v5549;

    // 0x140e811b6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4712;

    // 0x140e811ba: mov r8, qword ptr [rbp - 0x28]
    r8 = v4801;

    // 0x140e811be: mov r13, qword ptr [rbp - 0x108]
    r13 = v4877;

    // 0x140e811c9: xor rax, r15
    rax = t172;

    // 0x140e811cc: imul rax, r14
    rax = t173;

    // 0x140e811d0: xor rax, r10
    rax = t174;

    // 0x140e811da: mov rcx, rax
    rcx = v6704;

    // 0x140e811dd: sub rcx, r12
    rcx = t175;

    // 0x140e811e0: sub rcx, qword ptr [rbp - 0xf0]
    rcx = v6724;

    // 0x140e811e7: sub rcx, rdi
    rcx = v6732;

    // 0x140e811ea: sub rcx, r9
    rcx = v6740;

    // 0x140e811f7: add rax, rcx
    rax = t176;

    // 0x140e811fa: add rdx, qword ptr [rbp - 0xc8]
    rdx = t177;

    // 0x140e81201: add rdx, r9
    rdx = v6766;

    // 0x140e81204: and sil, byte ptr [rbp - 0x40]
    rsi = t178;

    // 0x140e81208: and sil, r11b
    rsi = t179;

    // 0x140e8120b: movzx ecx, sil
    rcx = t180;

    // 0x140e81216: mov r10, rcx
    r10 = v6800;

    // 0x140e8121d: add rdx, rax
    rdx = v6774;

    // 0x140e8122e: mov r11, qword ptr [rbp - 0x30]
    r11 = v6001;

    // 0x140e81236: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2805;

    // 0x140e8123d: add rdx, rcx
    rdx = v6851;

    // 0x140e8124e: mov rax, rsi
    rax = v6863;

    // 0x140e81251: sub rax, rcx
    rax = t181;

    // 0x140e81254: mov r14, qword ptr [rbp - 0x60]
    r14 = v2820;

    // 0x140e81261: mov rdi, rbx
    rdi = v6611;

    // 0x140e81267: add rax, rdi
    rax = v6869;

    // 0x140e8126a: mov r8, qword ptr [rbp - 0x38]
    r8 = v6173;

    // 0x140e81272: add rdx, rax
    rdx = v6853;

    // 0x140e81275: sub rsi, rax
    rsi = v6863;

    // 0x140e81278: mov rax, r10
    rax = v6811;

    // 0x140e8127b: or rax, qword ptr [rbp - 0x20]
    rax = v6427;

    // 0x140e81283: add rsi, rdx
    rsi = v6919;

    // 0x140e8128d: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2807;

    // 0x140e81294: mov r12, qword ptr [rbp - 0x148]
    r12 = v3075;

    // 0x140e8129b: sub r10, r12
    r10 = t182;

    // 0x140e812ab: mov r13, qword ptr [rbp - 0x100]
    r13 = v6043;

    // 0x140e812c2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3010;

    // 0x140e812c6: sub rsi, rdx
    rsi = t183;

    // 0x140e812d3: add rcx, rsi
    rcx = t184;

    // 0x140e812ed: or rsi, qword ptr [rbp - 0x18]
    rsi = v7056;

    // 0x140e812f1: imul rsi, rcx
    rsi = v7026;

    // 0x140e812f5: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3127;

    // 0x140e812ff: sub rdi, rsi
    rdi = t185;

    // 0x140e81302: mov r9, rdi
    r9 = v7084;

    // 0x140e8130f: add rdi, r9
    rdi = t186;

    // 0x140e81316: sub rcx, rsi
    rcx = t187;

    // 0x140e81319: sub rcx, rdi
    rcx = v7108;

    // 0x140e81320: or rax, qword ptr [rbp - 0xb8]
    rax = v2919;

    // 0x140e81327: or rax, qword ptr [rbp - 0x130]
    rax = v7128;

    // 0x140e8132e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3305;

    // 0x140e81335: or r8, qword ptr [rbp - 0x140]
    r8 = v3406;

    // 0x140e8133c: or r8, rax
    r8 = v7135;

    // 0x140e8133f: or r8, r13
    r8 = v7151;

    // 0x140e81349: mov rax, r10
    rax = v6971;

    // 0x140e8134c: imul rax, r8
    rax = v7176;

    // 0x140e81350: add rax, r12
    rax = t188;

    // 0x140e8135a: add rsi, rdx
    rsi = t189;

    // 0x140e8135d: add rsi, rdi
    rsi = v7201;

    // 0x140e8136a: add rax, rsi
    rax = t190;

    // 0x140e8136d: add rax, rcx
    rax = v7219;

    // 0x140e81377: mov r15, rbx
    r15 = v6611;

    // 0x140e8137a: mov rax, rbx
    rax = v6611;

    // 0x140e8137d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3088;

    // 0x140e81384: or rax, rsi
    rax = v7250;

    // 0x140e81387: add rbx, rsi
    rbx = v7250;

    // 0x140e8138a: mov rcx, rbx
    rcx = v7259;

    // 0x140e81390: mov rax, r15
    rax = v7246;

    // 0x140e813a0: and rcx, rdi
    rcx = t191;

    // 0x140e813a7: shr rsi, 0x21
    rsi = t192;

    // 0x140e813ae: or edx, esi
    rdx = t193;

    // 0x140e813b3: adc r15d, esi
    r15 = t194;

    // 0x140e813bc: sbb r15d, edx
    r15 = t195;

    // 0x140e813ea: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2792;

    // 0x140e8147d: mov rax, qword ptr [rbp - 0x80]
    rax = v6824;

    // 0x140e81481: add rcx, rax
    rcx = t196;

    // 0x140e81484: add rcx, 0x40e49
    rcx = t197;

    // 0x140e8148f: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x140e8149a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6948;

    // 0x140e814a6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7182;

    // 0x140e814b2: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7227;

    // 0x140e814be: shl r15, 0x21
    r15 = t198;

    // 0x140e814c2: or r15, rbx
    r15 = v7663;

    // 0x140e814c5: mov rax, qword ptr [rbp - 0x160]
    rax = v3049;

    // 0x140e814cc: sub rax, r15
    rax = t199;

    // 0x140e814cf: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7158;

    // 0x140e814d6: imul rax, rcx
    rax = v7679;

    // 0x140e814da: add rax, r15
    rax = t200;

    // 0x140e814e5: mov rax, qword ptr [rbp - 0x158]
    rax = v3101;

    // 0x140e814ec: mov r10, qword ptr [rbp - 0x88]
    r10 = v6663;

    // 0x140e814f3: sub rax, r10
    rax = v7712;

    // 0x140e814f6: imul rax, rcx
    rax = v7716;

    // 0x140e814fa: add rax, r10
    rax = v7724;

    // 0x140e8151a: mov r14, qword ptr [rbp - 0x120]
    r14 = v5391;

    // 0x140e81525: add r9, r11
    r9 = v7765;

    // 0x140e81537: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5534;

    // 0x140e81553: sub rdx, r8
    rdx = v7854;

    // 0x140e81556: mov r11, qword ptr [rbp - 0x30]
    r11 = v6001;

    // 0x140e81565: sub rsi, r8
    rsi = v7883;

    // 0x140e8156c: sub rsi, rdx
    rsi = v7891;

    // 0x140e81572: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2820;

    // 0x140e8157c: mov dil, byte ptr [rbp - 0x78]
    rdi = t201;

    // 0x140e81580: and dil, byte ptr [rbp - 0x40]
    rdi = t202;

    // 0x140e81584: and dil, byte ptr [rbp - 0x90]
    rdi = t203;

    // 0x140e8158b: mov ebx, edi
    rbx = t204;

    // 0x140e8158d: and bl, dl
    rbx = t205;

    // 0x140e8158f: movzx r8d, dil
    r8 = t206;

    // 0x140e815a0: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2792;

    // 0x140e815aa: add rdx, qword ptr [rbp - 0xa8]
    rdx = t207;

    // 0x140e815b1: mov rdi, rdx
    rdi = v7973;

    // 0x140e815b4: sub rdi, rax
    rdi = v7981;

    // 0x140e815b7: add rax, r9
    rax = v7793;

    // 0x140e815ba: sub rdi, r9
    rdi = t208;

    // 0x140e815bd: add rax, rsi
    rax = v7991;

    // 0x140e815c0: sub rdi, rsi
    rdi = v7999;

    // 0x140e815c7: add rdi, rax
    rdi = v8007;

    // 0x140e815dc: mov rax, rdi
    rax = v8027;

    // 0x140e81600: mov rax, rcx
    rax = v7963;

    // 0x140e81603: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3036;

    // 0x140e8161a: shr rdx, 0x38
    rdx = t209;

    // 0x140e8161e: sub dl, cl
    rdx = t210;

    // 0x140e81620: mov eax, ebx
    rax = t211;

    // 0x140e81622: mul dl
    rax = t212;

    // 0x140e81624: add al, cl
    rax = t213;

    // 0x140e8162e: mov rax, rcx
    rax = v8107;

    // 0x140e8163d: mov rax, rcx
    rax = v8107;

    // 0x140e81663: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5220;

    // 0x140e8166a: imul rax, rcx
    rax = t214;

    // 0x140e81678: imul rdx, rcx
    rdx = t215;

    // 0x140e81686: add rcx, rdx
    rcx = t216;

    // 0x140e8168d: sub rdx, rcx
    rdx = v8200;

    // 0x140e8169a: add rsi, rdx
    rsi = t217;

    // 0x140e816a2: sub rdx, rsi
    rdx = v8218;

    // 0x140e816af: add rdi, rdx
    rdi = t218;

    // 0x140e816b6: sub rdx, rdi
    rdx = v8240;

    // 0x140e816b9: mov r11, rdi
    r11 = v8258;

    // 0x140e816c6: add rdi, rdx
    rdi = t219;

    // 0x140e816ce: sub rdx, rdi
    rdx = v8262;

    // 0x140e816db: add r8, rdx
    r8 = t220;

    // 0x140e816e3: sub rdx, r8
    rdx = v8286;

    // 0x140e816f0: add r9, rdx
    r9 = t221;

    // 0x140e816f8: add rax, r10
    rax = t222;

    // 0x140e816fb: add rax, rcx
    rax = v8330;

    // 0x140e816fe: add rax, rsi
    rax = v8338;

    // 0x140e81701: add rax, r11
    rax = v8346;

    // 0x140e81704: add rax, rdi
    rax = v8354;

    // 0x140e81707: add rax, r8
    rax = v8362;

    // 0x140e8170a: add rax, r9
    rax = v8370;

    // 0x140e81717: add rcx, rax
    rcx = t223;

    // 0x140e8171a: add rcx, qword ptr [rbp - 0x58]
    rcx = t224;

    // 0x140e81725: pop rbp
    rbp = v2057;

    // 0x1417901f0: mov rbp, rsp
    rbp = v8417;

    // 0x1417901fa: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141790206: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x141790267: imul rdi, rsi
    rdi = v8534;

    // 0x14179026b: mov rax, rsi
    rax = v8512;

    // 0x1417902b7: mov r8, r10
    r8 = v8452;

    // 0x1417902ba: xor r8, rdi
    r8 = t225;

    // 0x1417902bd: imul r8, rdi
    r8 = t226;

    // 0x1417902c1: mov rcx, r8
    rcx = v8659;

    // 0x1417902c4: shr rcx, 0x3c
    rcx = t227;

    // 0x1417902c8: mov rsi, r8
    rsi = v8659;

    // 0x1417902cb: shr rsi, 0x20
    rsi = t228;

    // 0x1417902cf: shr rsi, cl
    rsi = t229;

    // 0x1417902d2: xor rsi, r8
    rsi = t230;

    // 0x1417902df: mov r9, r10
    r9 = v8452;

    // 0x1417902e2: mov r11, r10
    r11 = v8452;

    // 0x1417902e5: xor r9, r8
    r9 = t231;

    // 0x1417902e8: imul r9, r8
    r9 = t232;

    // 0x1417902ec: mov rcx, r9
    rcx = v8708;

    // 0x1417902ef: shr rcx, 0x3c
    rcx = t233;

    // 0x1417902f3: mov r10, r9
    r10 = v8708;

    // 0x1417902f6: shr r10, 0x20
    r10 = t234;

    // 0x1417902fa: shr r10, cl
    r10 = t235;

    // 0x1417902fd: imul rsi, rdi
    rsi = t236;

    // 0x141790301: xor r10, r9
    r10 = t237;

    // 0x141790304: imul r10, r8
    r10 = t238;

    // 0x141790308: mov r14, r10
    r14 = v8748;

    // 0x141790315: mov r9, r11
    r9 = v8699;

    // 0x141790318: mov r10, r11
    r10 = v8699;

    // 0x141790322: xor r9, r8
    r9 = t239;

    // 0x141790325: imul r9, r8
    r9 = t240;

    // 0x141790329: mov rcx, r9
    rcx = v8778;

    // 0x14179032c: shr rcx, 0x3c
    rcx = t241;

    // 0x141790330: mov rdi, r9
    rdi = v8778;

    // 0x141790333: shr rdi, 0x20
    rdi = t242;

    // 0x141790337: shr rdi, cl
    rdi = t243;

    // 0x14179033a: xor rdi, r9
    rdi = t244;

    // 0x141790347: xor r10, r9
    r10 = t245;

    // 0x14179034a: imul r10, r9
    r10 = t246;

    // 0x14179034e: mov rcx, r10
    rcx = v8823;

    // 0x141790351: shr rcx, 0x3c
    rcx = t247;

    // 0x141790355: mov r11, r10
    r11 = v8823;

    // 0x141790358: shr r11, 0x20
    r11 = t248;

    // 0x14179035c: shr r11, cl
    r11 = t249;

    // 0x14179035f: imul rdi, r8
    rdi = t250;

    // 0x141790363: xor r11, r10
    r11 = t251;

    // 0x141790366: imul r11, r9
    r11 = t252;

    // 0x141790371: xor rsi, r14
    rsi = t253;

    // 0x141790374: xor rdi, r14
    rdi = t254;

    // 0x141790377: xor r11, r14
    r11 = t255;

    // 0x14179038d: setne r9b
    r9 = t256;

    // 0x141790398: sete r8b
    r8 = t257;

    // 0x14179039c: mov r14, r8
    r14 = v8936;

    // 0x1417903ac: xor rcx, rdi
    rcx = t258;

    // 0x1417903af: setne r8b
    r8 = t259;

    // 0x1417903c7: xor rdi, rsi
    rdi = t260;

    // 0x1417903ca: setne r8b
    r8 = t261;

    // 0x1417903d5: or rdi, rcx
    rdi = t262;

    // 0x1417903d8: sete cl
    rcx = t263;

    // 0x1417903dd: and sil, cl
    rsi = t264;

    // 0x1417903e0: movzx ecx, sil
    rcx = t265;

    // 0x1417903e4: and r14d, ecx
    r14 = t266;

    // 0x1417903e7: mov rax, qword ptr [r12 + 0x50]
    rax = v7650;

    // 0x1417903f6: mov rdi, rax
    rdi = v9028;

    // 0x1417903f9: xor rdi, rsi
    rdi = t267;

    // 0x1417903fc: imul rdi, rsi
    rdi = t268;

    // 0x141790400: mov rcx, rdi
    rcx = v9041;

    // 0x141790403: shr rcx, 0x3c
    rcx = t269;

    // 0x141790407: mov r8, rdi
    r8 = v9041;

    // 0x14179040a: shr r8, 0x20
    r8 = t270;

    // 0x14179040e: shr r8, cl
    r8 = t271;

    // 0x141790411: xor r8, rdi
    r8 = t272;

    // 0x141790414: mov r10, r8
    r10 = v9070;

    // 0x141790421: mov r9, rax
    r9 = v9028;

    // 0x141790424: xor r9, r8
    r9 = t273;

    // 0x141790427: imul r9, r8
    r9 = t274;

    // 0x14179042b: mov rcx, r9
    rcx = v9090;

    // 0x14179042e: shr rcx, 0x3c
    rcx = t275;

    // 0x141790432: mov rdi, r9
    rdi = v9090;

    // 0x141790435: shr rdi, 0x20
    rdi = t276;

    // 0x141790439: shr rdi, cl
    rdi = t277;

    // 0x14179043c: imul r10, rsi
    r10 = t278;

    // 0x141790440: xor rdi, r9
    rdi = t279;

    // 0x141790443: imul rdi, r8
    rdi = t280;

    // 0x141790447: xor rdi, r10
    rdi = t281;

    // 0x14179044a: mov r11, r10
    r11 = v9119;

    // 0x141790457: mov r8, rax
    r8 = v9028;

    // 0x14179045e: xor r8, rsi
    r8 = t282;

    // 0x141790461: imul r8, rsi
    r8 = t283;

    // 0x141790465: mov rcx, r8
    rcx = v9165;

    // 0x141790468: shr rcx, 0x3c
    rcx = t284;

    // 0x14179046c: mov r9, r8
    r9 = v9165;

    // 0x14179046f: shr r9, 0x20
    r9 = t285;

    // 0x141790473: shr r9, cl
    r9 = t286;

    // 0x141790480: xor rcx, rdi
    rcx = t287;

    // 0x141790483: mov r10, rcx
    r10 = v9196;

    // 0x14179048d: xor r9, r8
    r9 = t288;

    // 0x141790490: imul r9, rsi
    r9 = t289;

    // 0x141790494: xor r9, r11
    r9 = t290;

    // 0x1417904a8: xor rcx, r9
    rcx = t291;

    // 0x1417904ab: mov r9, rcx
    r9 = v9247;

    // 0x1417904bf: mov rdi, rax
    rdi = v9028;

    // 0x1417904c2: xor rdi, rsi
    rdi = t292;

    // 0x1417904c5: imul rdi, rsi
    rdi = t293;

    // 0x1417904c9: mov rcx, rdi
    rcx = v9278;

    // 0x1417904cc: shr rcx, 0x3c
    rcx = t294;

    // 0x1417904d0: mov r8, rdi
    r8 = v9278;

    // 0x1417904d3: shr r8, 0x20
    r8 = t295;

    // 0x1417904d7: shr r8, cl
    r8 = t296;

    // 0x1417904da: xor r8, rdi
    r8 = t297;

    // 0x1417904dd: imul r8, rsi
    r8 = t298;

    // 0x1417904e1: xor r8, r11
    r8 = t299;

    // 0x1417904ee: xor r11, r8
    r11 = t300;

    // 0x1417904f8: mov rax, rdx
    rax = v8646;

    // 0x141790504: mov rcx, r9
    rcx = v9254;

    // 0x141790507: or rcx, r10
    rcx = t301;

    // 0x14179050c: or rcx, r11
    rcx = t302;

    // 0x14179050f: sete sil
    rsi = t303;

    // 0x141790513: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141790525: mov r8, rdx
    r8 = v9392;

    // 0x141790528: xor r8, rdi
    r8 = v9394;

    // 0x14179052f: mov rcx, r8
    rcx = v9405;

    // 0x141790536: mov r11, r8
    r11 = v9405;

    // 0x141790551: mov r9, rdx
    r9 = v9392;

    // 0x141790554: xor r9, r8
    r9 = v9445;

    // 0x14179055b: mov rcx, r9
    rcx = v9456;

    // 0x141790562: mov rdi, r9
    rdi = v9456;

    // 0x141790569: shr rdi, cl
    rdi = v9471;

    // 0x141790580: mov r9, rdx
    r9 = v9392;

    // 0x141790587: xor r9, r8
    r9 = v9503;

    // 0x14179058e: mov rcx, r9
    rcx = v9525;

    // 0x141790595: mov r10, r9
    r10 = v9525;

    // 0x1417905b6: mov r9, r11
    r9 = v9441;

    // 0x1417905cd: and esi, eax
    rsi = t304;

    // 0x1417905d6: mov rax, qword ptr [rbp - 0x10]
    rax = v8616;

    // 0x1417905ee: xor rdx, r15
    rdx = v9642;

    // 0x1417905f5: mov rcx, rdx
    rcx = v9651;

    // 0x1417905fc: mov r11, rdx
    r11 = v9651;

    // 0x141790610: mov r15, rax
    r15 = v9624;

    // 0x141790643: mov r10, rcx
    r10 = v9747;

    // 0x141790646: mov rax, rcx
    rax = v9747;

    // 0x141790650: mov rdx, qword ptr [rbp - 8]
    rdx = v8482;

    // 0x141790654: or r10, rdx
    r10 = v9769;

    // 0x141790662: or rdx, rcx
    rdx = v9778;

    // 0x14179066f: or rdx, rsi
    rdx = t305;

    // 0x141790676: mov rcx, rax
    rcx = v9756;

    // 0x141790679: or rcx, r9
    rcx = v9723;

    // 0x14179067c: or rcx, rdx
    rcx = v9818;

    // 0x141790683: or rcx, r14
    rcx = t306;

    // 0x141790690: imul rsi, rcx
    rsi = t307;

    // 0x14179069e: add rax, rsi
    rax = t308;

    // 0x1417906a8: imul rax, qword ptr [r12 + 0xe8]
    rax = t309;

    // 0x1417906b8: mov rcx, qword ptr [r12]
    rcx = v7592;

    // 0x1417906c0: mov r8, qword ptr [r12 + 8]
    r8 = v7624;

    // 0x1417906d1: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1417906e0: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1417906e8: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1417906f7: mov rax, qword ptr [r12 + 0x170]
    rax = v7728;

    // 0x141790706: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141790718: mov rax, qword ptr [rbp - 0x20]
    rax = v8559;

    // 0x14179071c: mov dl, byte ptr [rbp - 0x18]
    rdx = t310;

    // 0x141790722: mov r9, qword ptr [rbp - 0x58]
    r9 = v9028;

    // 0x141790726: lea rax, [r9 + 0x10]
    rax = t311;

    // 0x141790734: and rdx, rax
    rdx = t312;

    // 0x141790737: mov r12, r10
    r12 = v9771;

    // 0x14179073a: or r12, r14
    r12 = v9021;

    // 0x14179073d: mov rsi, r8
    rsi = v9925;

    // 0x141790744: imul r12, r8
    r12 = t313;

    // 0x14179075a: imul r10, rsi
    r10 = t314;

    // 0x141790768: imul r12, rax
    r12 = t315;

    // 0x14179076c: add r10, r12
    r10 = t316;

    // 0x14179076f: add rdi, r10
    rdi = t317;

    // 0x141790776: mov rax, r9
    rax = v9993;

    // 0x141790779: shr rax, 0x22
    rax = t318;

    // 0x141790781: adc eax, 0
    rax = t319;

    // 0x141790784: shl rax, 0x22
    rax = t320;

    // 0x141790788: or rax, rdx
    rax = t321;

    // 0x1417907a2: or rdi, r15
    rdi = v9698;

    // 0x1417907ac: mov rdx, rsi
    rdx = v10161;

    // 0x1417907af: sub rdx, rax
    rdx = t322;

    // 0x1417907b2: imul rdx, rdi
    rdx = v10165;

    // 0x1417907b6: add r10, qword ptr [rdx + rax]
    r10 = t323;

    // 0x1417907da: imul rdx, qword ptr [rbp - 0x50]
    rdx = v10212;

    // 0x14179081c: mov rbx, r13
    rbx = v8454;

    // 0x14179082f: imul rcx, r15
    rcx = v10259;

    // 0x141790833: imul rdi, r15
    rdi = v10297;

    // 0x141790859: mov rdi, r9
    rdi = v9993;

    // 0x14179085c: xor rdi, r8
    rdi = t324;

    // 0x14179085f: imul rdi, r8
    rdi = t325;

    // 0x141790863: mov rcx, rdi
    rcx = v10361;

    // 0x141790866: shr rcx, 0x3c
    rcx = t326;

    // 0x14179086a: mov rdx, rdi
    rdx = v10361;

    // 0x14179086d: shr rdx, 0x20
    rdx = t327;

    // 0x141790871: shr rdx, cl
    rdx = t328;

    // 0x141790874: xor rdx, rdi
    rdx = t329;

    // 0x141790881: mov rax, r9
    rax = v9993;

    // 0x141790884: mov r13, r9
    r13 = v9993;

    // 0x141790887: xor rax, rsi
    rax = t330;

    // 0x14179088a: imul rax, rsi
    rax = t331;

    // 0x14179088e: mov rcx, rax
    rcx = v10410;

    // 0x141790891: shr rcx, 0x3c
    rcx = t332;

    // 0x141790895: mov rdi, rax
    rdi = v10410;

    // 0x141790898: shr rdi, 0x20
    rdi = t333;

    // 0x14179089c: shr rdi, cl
    rdi = t334;

    // 0x14179089f: imul rdx, r8
    rdx = t335;

    // 0x1417908a3: xor rdi, rax
    rdi = t336;

    // 0x1417908a6: imul rdi, rsi
    rdi = t337;

    // 0x1417908aa: xor rdi, rdx
    rdi = t338;

    // 0x1417908b7: mov rax, r13
    rax = v10401;

    // 0x1417908ba: xor rax, r9
    rax = t339;

    // 0x1417908bd: imul rax, r9
    rax = t340;

    // 0x1417908c1: mov rcx, rax
    rcx = v10472;

    // 0x1417908c4: shr rcx, 0x3c
    rcx = t341;

    // 0x1417908c8: mov rsi, rax
    rsi = v10472;

    // 0x1417908cb: shr rsi, 0x20
    rsi = t342;

    // 0x1417908cf: shr rsi, cl
    rsi = t343;

    // 0x1417908dc: add r8, rdi
    r8 = t344;

    // 0x1417908df: xor rsi, rax
    rsi = t345;

    // 0x1417908e2: imul rsi, r9
    rsi = t346;

    // 0x1417908e6: xor rsi, rdx
    rsi = t347;

    // 0x1417908f3: xor rax, rsi
    rax = t348;

    // 0x141790900: mov rdi, r13
    rdi = v10401;

    // 0x141790903: xor rdi, rsi
    rdi = t349;

    // 0x141790906: imul rdi, rsi
    rdi = t350;

    // 0x14179090a: mov rcx, rdi
    rcx = v10549;

    // 0x14179090d: shr rcx, 0x3c
    rcx = t351;

    // 0x141790911: mov r9, rdi
    r9 = v10549;

    // 0x141790914: shr r9, 0x20
    r9 = t352;

    // 0x141790918: shr r9, cl
    r9 = t353;

    // 0x14179091b: xor r9, rdi
    r9 = t354;

    // 0x14179091e: imul r9, rsi
    r9 = t355;

    // 0x141790922: xor r9, rdx
    r9 = t356;

    // 0x14179092f: xor rcx, r9
    rcx = t357;

    // 0x141790934: or rcx, rax
    rcx = t358;

    // 0x141790937: sete dil
    rdi = t359;

    // 0x141790945: mov rsi, r13
    rsi = v10401;

    // 0x141790948: xor rsi, rax
    rsi = t360;

    // 0x14179094b: imul rsi, rax
    rsi = t361;

    // 0x14179094f: mov rcx, rsi
    rcx = v10632;

    // 0x141790952: shr rcx, 0x3c
    rcx = t362;

    // 0x141790956: mov r9, rsi
    r9 = v10632;

    // 0x141790959: shr r9, 0x20
    r9 = t363;

    // 0x14179095d: shr r9, cl
    r9 = t364;

    // 0x141790960: xor r9, rsi
    r9 = t365;

    // 0x141790963: imul r9, rax
    r9 = t366;

    // 0x141790967: xor r9, rdx
    r9 = t367;

    // 0x14179097c: sete al
    rax = t368;

    // 0x14179097f: and eax, edi
    rax = t369;

    // 0x141790981: mov rsi, rax
    rsi = v10694;

    // 0x141790999: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8699;

    // 0x1417909a0: xor rdx, rax
    rdx = t370;

    // 0x1417909a3: imul rdx, rax
    rdx = t371;

    // 0x1417909a7: mov rcx, rdx
    rcx = v10743;

    // 0x1417909aa: shr rcx, 0x3c
    rcx = t372;

    // 0x1417909ae: mov r11, rdx
    r11 = v10743;

    // 0x1417909b1: shr r11, 0x20
    r11 = t373;

    // 0x1417909b5: shr r11, cl
    r11 = t374;

    // 0x1417909b8: xor r11, rdx
    r11 = t375;

    // 0x1417909bb: imul r11, rax
    r11 = t376;

    // 0x1417909bf: xor r11, qword ptr [rbp - 0xb8]
    r11 = t377;

    // 0x1417909c6: imul r8, rsi
    r8 = t378;

    // 0x1417909d4: sub rax, r8
    rax = t379;

    // 0x1417909d7: imul rax, rbx
    rax = v10796;

    // 0x1417909db: add rax, r8
    rax = t380;

    // 0x1417909de: mov rcx, r11
    rcx = v10783;

    // 0x1417909e1: sub rcx, rax
    rcx = t381;

    // 0x1417909ee: add rbx, rcx
    rbx = t382;

    // 0x1417909f1: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8985;

    // 0x1417909f8: or rdx, qword ptr [rbp - 0xf0]
    rdx = t383;

    // 0x1417909ff: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8923;

    // 0x141790a06: or rcx, rdx
    rcx = t384;

    // 0x141790a09: mov r14, qword ptr [rbp - 0x68]
    r14 = v9723;

    // 0x141790a0d: or rcx, r14
    rcx = v10847;

    // 0x141790a10: or rcx, qword ptr [rbp - 8]
    rcx = t385;

    // 0x141790a14: mov rdx, rcx
    rdx = v10863;

    // 0x141790a21: imul rcx, rdx
    rcx = t386;

    // 0x141790a2f: add rdi, rcx
    rdi = t387;

    // 0x141790a32: mov rsi, r13
    rsi = v10401;

    // 0x141790a35: imul rdi, r13
    rdi = t388;

    // 0x141790a43: xor rsi, r8
    rsi = t389;

    // 0x141790a46: imul rsi, r8
    rsi = t390;

    // 0x141790a4a: mov rcx, rsi
    rcx = v10903;

    // 0x141790a4d: shr rcx, 0x3c
    rcx = t391;

    // 0x141790a51: mov r9, rsi
    r9 = v10903;

    // 0x141790a54: shr r9, 0x20
    r9 = t392;

    // 0x141790a58: shr r9, cl
    r9 = t393;

    // 0x141790a5b: mov r15, qword ptr [rbp - 0x60]
    r15 = v9021;

    // 0x141790a5f: imul rbx, r15
    rbx = t394;

    // 0x141790a63: add rbx, rax
    rbx = t395;

    // 0x141790a66: xor r9, rsi
    r9 = t396;

    // 0x141790a69: imul r9, r8
    r9 = t397;

    // 0x141790a6d: xor r9, qword ptr [rbp - 0xe0]
    r9 = t398;

    // 0x141790a7e: sub rdx, rbx
    rdx = t399;

    // 0x141790a81: mov r13, qword ptr [rbp - 0x30]
    r13 = v9798;

    // 0x141790a85: imul rdx, r13
    rdx = v10966;

    // 0x141790a89: sub r9, rbx
    r9 = t400;

    // 0x141790a8c: sub r9, rdx
    r9 = t401;

    // 0x141790a99: add rsi, r9
    rsi = t402;

    // 0x141790aa6: mov rax, qword ptr [rbp - 0x40]
    rax = v9392;

    // 0x141790aaa: xor rax, r8
    rax = v11006;

    // 0x141790ab1: mov rcx, rax
    rcx = v11017;

    // 0x141790ab8: mov r9, rax
    r9 = v11017;

    // 0x141790abf: shr r9, cl
    r9 = v11032;

    // 0x141790ad0: mov r8, qword ptr [rbp - 0x80]
    r8 = v9604;

    // 0x141790ad4: imul rsi, r8
    rsi = t403;

    // 0x141790ad8: lea rax, [rdx + rsi]
    rax = t404;

    // 0x141790adc: add rax, rbx
    rax = t405;

    // 0x141790adf: sub r9, rbx
    r9 = t406;

    // 0x141790ae2: sub r9, rdx
    r9 = t407;

    // 0x141790ae5: sub r9, rsi
    r9 = t408;

    // 0x141790af2: sub rcx, rax
    rcx = t409;

    // 0x141790af5: mov rbx, qword ptr [rbp - 0x90]
    rbx = v9778;

    // 0x141790afc: imul rcx, rbx
    rcx = v11106;

    // 0x141790b00: sub r9, rcx
    r9 = t410;

    // 0x141790b0d: add rdx, r9
    rdx = t411;

    // 0x141790b10: add rax, qword ptr [rbp - 0x38]
    rax = t412;

    // 0x141790b14: add rax, rcx
    rax = t413;

    // 0x141790b21: add rcx, rax
    rcx = t414;

    // 0x141790b24: mov rsi, r14
    rsi = v10854;

    // 0x141790b2b: add rcx, rdx
    rcx = v11156;

    // 0x141790b3f: mov rax, qword ptr [rbp - 0x78]
    rax = v9925;

    // 0x141790b43: imul rdx, rax
    rdx = t415;

    // 0x141790b47: mov r9, rdx
    r9 = v11200;

    // 0x141790b4a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10028;

    // 0x141790b58: imul rdx, r14
    rdx = t416;

    // 0x141790b5c: add rdx, r9
    rdx = t417;

    // 0x141790b5f: mov r9, rdx
    r9 = v11214;

    // 0x141790b62: imul rax, r14
    rax = t418;

    // 0x141790b66: imul r10, r13
    r10 = v10177;

    // 0x141790b6a: sub r12, r10
    r12 = t419;

    // 0x141790b6d: add r12, rax
    r12 = t420;

    // 0x141790b70: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10065;

    // 0x141790b74: sub rdx, r10
    rdx = t421;

    // 0x141790b77: add r10, r9
    r10 = t422;

    // 0x141790b7a: mov rax, r12
    rax = v11240;

    // 0x141790b7d: mov r9, r8
    r9 = v11064;

    // 0x141790b80: imul rax, r8
    rax = t423;

    // 0x141790b84: sub rdx, rax
    rdx = t424;

    // 0x141790b87: sub r12, rax
    r12 = t425;

    // 0x141790b8a: add r10, rax
    r10 = t426;

    // 0x141790b8d: imul rdx, rbx
    rdx = v11274;

    // 0x141790b91: mov r14, rbx
    r14 = v11114;

    // 0x141790b94: sub r12, rdx
    r12 = t427;

    // 0x141790b97: add r10, rdx
    r10 = t428;

    // 0x141790b9e: mov rcx, rsi
    rcx = v11164;

    // 0x141790ba1: add r10, r12
    r10 = v11312;

    // 0x141790ba4: mov rbx, r15
    rbx = v10932;

    // 0x141790ba7: mov rdx, r15
    rdx = v10932;

    // 0x141790baa: mov rax, qword ptr [rbp - 0x98]
    rax = v9940;

    // 0x141790bb1: imul rdx, rax
    rdx = t429;

    // 0x141790bbf: imul r8, rdx
    r8 = t430;

    // 0x141790bc3: add r8, rax
    r8 = t431;

    // 0x141790bd0: imul rsi, rax
    rsi = t432;

    // 0x141790bde: imul rax, rdx
    rax = t433;

    // 0x141790be2: mov rdx, r9
    rdx = v11268;

    // 0x141790be5: mov r15, r9
    r15 = v11268;

    // 0x141790be8: or rdx, r13
    rdx = t434;

    // 0x141790beb: add rsi, rax
    rsi = t435;

    // 0x141790bee: imul rsi, rdx
    rsi = t436;

    // 0x141790bf2: add r8, rsi
    r8 = t437;

    // 0x141790bf5: sub rax, rsi
    rax = t438;

    // 0x141790bf8: mov r9, rcx
    r9 = v11324;

    // 0x141790bfb: or r9, r14
    r9 = v11302;

    // 0x141790bfe: imul rax, r9
    rax = v11401;

    // 0x141790c02: add rax, r8
    rax = t439;

    // 0x141790c05: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9327;

    // 0x141790c0c: or rdx, qword ptr [rbp - 0x108]
    rdx = t440;

    // 0x141790c13: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9747;

    // 0x141790c1a: mov r8, qword ptr [rbp - 0x20]
    r8 = v10141;

    // 0x141790c1e: or rsi, r8
    rsi = v11441;

    // 0x141790c21: or rdx, qword ptr [rbp - 0x110]
    rdx = t441;

    // 0x141790c28: mov r12, qword ptr [rbp - 0x88]
    r12 = v7611;

    // 0x141790c2f: mov r13, qword ptr [rbp - 8]
    r13 = v11170;

    // 0x141790c49: mov rax, qword ptr [rbp - 0xa8]
    rax = v9897;

    // 0x141790c58: setne al
    rax = t442;

    // 0x141790c5b: mov rdx, r8
    rdx = v11441;

    // 0x141790c5e: or dl, al
    rdx = t443;

    // 0x141790c60: movzx eax, dl
    rax = t444;

    // 0x141790c67: or rdx, r9
    rdx = v11411;

    // 0x141790c74: imul rax, rdx
    rax = v11549;

    // 0x141790c92: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v9968;

    // 0x141790c99: mov rax, qword ptr [rbp - 0xd0]
    rax = v9955;

    // 0x141790ca0: sub rdi, rax
    rdi = t445;

    // 0x141790ca3: mov rdx, rsi
    rdx = v11443;

    // 0x141790ca6: or rdx, r15
    rdx = v11372;

    // 0x141790ca9: imul rdx, rdi
    rdx = t446;

    // 0x141790cad: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v9927;

    // 0x141790cb4: sub rsi, rax
    rsi = t447;

    // 0x141790cb7: add rax, rdx
    rax = t448;

    // 0x141790cba: sub rsi, rdx
    rsi = t449;

    // 0x141790cbd: sub rdi, rdx
    rdi = t450;

    // 0x141790cc0: imul rsi, r14
    rsi = v11623;

    // 0x141790cc4: add rax, rsi
    rax = t451;

    // 0x141790cc7: mov rdx, rdi
    rdx = v11631;

    // 0x141790cca: sub rdx, rsi
    rdx = t452;

    // 0x141790cd1: add rdx, rax
    rdx = v11643;

    // 0x141790ce6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10714;

    // 0x141790cea: imul rax, rdi
    rax = v11684;

    // 0x141790cfb: add rdx, r11
    rdx = t453;

    // 0x141790d08: imul rax, rdi
    rax = v11710;

    // 0x141790d0c: add rax, qword ptr [rbp - 0x38]
    rax = t454;

    // 0x141790d1a: add rsi, rax
    rsi = t455;

    // 0x141790d1d: imul rdx, rbx
    rdx = t456;

    // 0x141790d21: add rsi, rdx
    rsi = t457;

    // 0x141790d36: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10694;

    // 0x141790d3a: imul rax, rdx
    rax = t458;

    // 0x141790d48: imul rsi, rdx
    rsi = t459;

    // 0x141790d56: add rdx, rsi
    rdx = t460;

    // 0x141790d59: imul rdx, rdi
    rdx = v11773;

    // 0x141790d5d: sub rsi, rdx
    rsi = t461;

    // 0x141790d6a: add rdi, rsi
    rdi = t462;

    // 0x141790d6d: imul rdi, rbx
    rdi = t463;

    // 0x141790d71: sub rsi, rdi
    rsi = t464;

    // 0x141790d7e: add r8, rsi
    r8 = t465;

    // 0x141790d81: imul r8, qword ptr [rbp - 0x30]
    r8 = v11817;

    // 0x141790d86: sub rsi, r8
    rsi = t466;

    // 0x141790d93: add r9, rsi
    r9 = t467;

    // 0x141790d96: imul r9, r15
    r9 = t468;

    // 0x141790d9a: sub rsi, r9
    rsi = t469;

    // 0x141790da7: add r10, rsi
    r10 = t470;

    // 0x141790daa: imul r10, r14
    r10 = v11861;

    // 0x141790dae: sub rsi, r10
    rsi = t471;

    // 0x141790dbb: add r11, rsi
    r11 = t472;

    // 0x141790dc2: add rax, qword ptr [rbp - 0x48]
    rax = t473;

    // 0x141790dc6: add rax, rdx
    rax = t474;

    // 0x141790dc9: add rax, rdi
    rax = t475;

    // 0x141790dcc: add rax, r8
    rax = t476;

    // 0x141790dcf: add rax, r9
    rax = t477;

    // 0x141790dd2: add rax, r10
    rax = t478;

    // 0x141790dd5: add rax, r11
    rax = v11935;

    // 0x141790de2: add rdx, rax
    rdx = t479;

    // 0x141790de5: add rdx, r13
    rdx = t480;

    // 0x141790def: pop rbp
    rbp = v8412;

    // 0x1404543c9: mov rsp, r12
    rsp = v11457;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11326;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7637;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10890;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11422;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11505;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11565;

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
    rdx = v11665;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v11995;

    // 0x1401b0df3: mov r8, rcx
    r8 = v11995;

    // 0x1401b0df6: imul r8, rax
    r8 = t481;

    // 0x1401b0dfa: mov r14, r8
    r14 = v12147;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t482;

    // 0x1401b0e01: mov rcx, r8
    rcx = v12147;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t483;

    // 0x1401b0e08: mov r15, r14
    r15 = v12153;

    // 0x1401b0e0b: shr r15, cl
    r15 = t484;

    // 0x1401b0e17: xor r15, r8
    r15 = t485;

    // 0x1401b0e1a: imul r15, rax
    r15 = t486;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t487;

    // 0x1401b0e21: shr r14, cl
    r14 = t488;

    // 0x1401b0e24: xor r14, r8
    r14 = t489;

    // 0x1401b0e27: imul r14, rax
    r14 = t490;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t491;

    // 0x1401b0e38: imul rcx, r14
    rcx = t492;

    // 0x1401b0e46: xor rax, rcx
    rax = t493;

    // 0x1401b0e51: sub r8, rcx
    r8 = v12246;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t494;

    // 0x1401b0e69: neg rcx
    rcx = t495;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t496;

    // 0x1401b0e89: xor r8, rcx
    r8 = t497;

    // 0x1401b0e96: imul rcx, r15
    rcx = t498;

    // 0x1401b0ea1: neg rcx
    rcx = t499;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t500;

    // 0x1401b0eba: imul rcx, r14
    rcx = t501;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t502;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v12354;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v12342;

    // 0x14027c200: mov rax, rcx
    rax = v12369;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t503;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t504;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t505;
    *(uint8_t*)0x7fff001fee4e = t506;
    *(uint8_t*)0x7fff001fee4d = t507;
    *(uint8_t*)0x7fff001fee4c = t508;
    *(uint8_t*)0x7fff001fee4b = t509;
    *(uint8_t*)0x7fff001fee4a = t510;
    *(uint8_t*)0x7fff001fee49 = t511;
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
    *(uint8_t*)0x7fff001fee77 = t512;
    *(uint8_t*)0x7fff001fee76 = t513;
    *(uint8_t*)0x7fff001fee75 = t514;
    *(uint8_t*)0x7fff001fee74 = t515;
    *(uint8_t*)0x7fff001fee73 = t516;
    *(uint8_t*)0x7fff001fee72 = t517;
    *(uint8_t*)0x7fff001fee71 = t518;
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
    *(uint8_t*)0x7fff001fee97 = t519;
    *(uint8_t*)0x7fff001fee96 = t520;
    *(uint8_t*)0x7fff001fee95 = t521;
    *(uint8_t*)0x7fff001fee94 = t522;
    *(uint8_t*)0x7fff001fee93 = t523;
    *(uint8_t*)0x7fff001fee92 = t524;
    *(uint8_t*)0x7fff001fee91 = t525;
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
    *(uint8_t*)0x7fff001feecf = t526;
    *(uint8_t*)0x7fff001feece = t527;
    *(uint8_t*)0x7fff001feecd = t528;
    *(uint8_t*)0x7fff001feecc = t529;
    *(uint8_t*)0x7fff001feecb = t530;
    *(uint8_t*)0x7fff001feeca = t531;
    *(uint8_t*)0x7fff001feec9 = t532;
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
    *(uint8_t*)0x7fff001fee27 = t533;
    *(uint8_t*)0x7fff001fee26 = t534;
    *(uint8_t*)0x7fff001fee25 = t535;
    *(uint8_t*)0x7fff001fee24 = t536;
    *(uint8_t*)0x7fff001fee23 = t537;
    *(uint8_t*)0x7fff001fee22 = t538;
    *(uint8_t*)0x7fff001fee21 = t539;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t540;
    *(uint8_t*)0x7fff001fef2e = t541;
    *(uint8_t*)0x7fff001fef2d = t542;
    *(uint8_t*)0x7fff001fef2c = t543;
    *(uint8_t*)0x7fff001fef2b = t544;
    *(uint8_t*)0x7fff001fef2a = t545;
    *(uint8_t*)0x7fff001fef29 = t546;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t547;
    *(uint8_t*)0x7fff001fef3e = t548;
    *(uint8_t*)0x7fff001fef3d = t549;
    *(uint8_t*)0x7fff001fef3c = t550;
    *(uint8_t*)0x7fff001fef3b = t551;
    *(uint8_t*)0x7fff001fef3a = t552;
    *(uint8_t*)0x7fff001fef39 = t553;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t554;
    *(uint8_t*)0x7fff001fef46 = t555;
    *(uint8_t*)0x7fff001fef45 = t556;
    *(uint8_t*)0x7fff001fef44 = t557;
    *(uint8_t*)0x7fff001fef43 = t558;
    *(uint8_t*)0x7fff001fef42 = t559;
    *(uint8_t*)0x7fff001fef41 = t560;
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
    *(uint8_t*)0x7fff001fef67 = t561;
    *(uint8_t*)0x7fff001fef66 = t562;
    *(uint8_t*)0x7fff001fef65 = t563;
    *(uint8_t*)0x7fff001fef64 = t564;
    *(uint8_t*)0x7fff001fef63 = t565;
    *(uint8_t*)0x7fff001fef62 = t566;
    *(uint8_t*)0x7fff001fef61 = t567;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t568;
    *(uint8_t*)0x7fff001fef96 = t569;
    *(uint8_t*)0x7fff001fef95 = t570;
    *(uint8_t*)0x7fff001fef94 = t571;
    *(uint8_t*)0x7fff001fef93 = t572;
    *(uint8_t*)0x7fff001fef92 = t573;
    *(uint8_t*)0x7fff001fef91 = t574;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t575;
    *(uint8_t*)0x7fff001fef9e = t576;
    *(uint8_t*)0x7fff001fef9d = t577;
    *(uint8_t*)0x7fff001fef9c = t578;
    *(uint8_t*)0x7fff001fef9b = t579;
    *(uint8_t*)0x7fff001fef9a = t580;
    *(uint8_t*)0x7fff001fef99 = t581;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t582;
    *(uint8_t*)0x7fff001fefb6 = t583;
    *(uint8_t*)0x7fff001fefb5 = t584;
    *(uint8_t*)0x7fff001fefb4 = t585;
    *(uint8_t*)0x7fff001fefb3 = t586;
    *(uint8_t*)0x7fff001fefb2 = t587;
    *(uint8_t*)0x7fff001fefb1 = t588;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b79b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f5403: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f5414: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e804d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t561;
    *(uint8_t*)0x7fff001fee36 = t562;
    *(uint8_t*)0x7fff001fee35 = t563;
    *(uint8_t*)0x7fff001fee34 = t564;
    *(uint8_t*)0x7fff001fee33 = t565;
    *(uint8_t*)0x7fff001fee32 = t566;
    *(uint8_t*)0x7fff001fee31 = t567;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e804e6: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x140e804f7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t589;
    *(uint8_t*)0x7fff001fed5e = t590;
    *(uint8_t*)0x7fff001fed5d = t591;
    *(uint8_t*)0x7fff001fed5c = t592;
    *(uint8_t*)0x7fff001fed5b = t593;
    *(uint8_t*)0x7fff001fed5a = t594;
    *(uint8_t*)0x7fff001fed59 = t595;
    *(uint64_t*)0x7fff001fed58 = v2807;

    // 0x140e80521: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t596;
    *(uint8_t*)0x7fff001fed86 = t597;
    *(uint8_t*)0x7fff001fed85 = t598;
    *(uint8_t*)0x7fff001fed84 = t599;
    *(uint8_t*)0x7fff001fed83 = t600;
    *(uint8_t*)0x7fff001fed82 = t601;
    *(uint8_t*)0x7fff001fed81 = t602;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x140e80534: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x57c6f363a7060116;

    // 0x140e8053d: mov dword ptr [rbp - 0xc], esi
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x140e8054c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x97ff174f25a9b48c;

    // 0x140e80553: mov dword ptr [rbp - 8], esi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140e80562: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x97ff174f25a9b48b;

    // 0x140e8056c: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v2919;

    // 0x140e805a4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2977;

    // 0x140e805b7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t603;
    *(uint8_t*)0x7fff001fedde = t604;
    *(uint8_t*)0x7fff001feddd = t605;
    *(uint8_t*)0x7fff001feddc = t606;
    *(uint8_t*)0x7fff001feddb = t607;
    *(uint8_t*)0x7fff001fedda = t608;
    *(uint8_t*)0x7fff001fedd9 = t609;
    *(uint64_t*)0x7fff001fedd8 = v3010;

    // 0x140e805c3: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3023;

    // 0x140e805cf: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3036;

    // 0x140e805de: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t610;
    *(uint8_t*)0x7fff001fecd6 = t611;
    *(uint8_t*)0x7fff001fecd5 = t612;
    *(uint8_t*)0x7fff001fecd4 = t613;
    *(uint8_t*)0x7fff001fecd3 = t614;
    *(uint8_t*)0x7fff001fecd2 = t615;
    *(uint8_t*)0x7fff001fecd1 = t616;
    *(uint64_t*)0x7fff001fecd0 = v3049;

    // 0x140e805ed: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3062;

    // 0x140e805f9: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t617;
    *(uint8_t*)0x7fff001fecee = t618;
    *(uint8_t*)0x7fff001feced = t619;
    *(uint8_t*)0x7fff001fecec = t620;
    *(uint8_t*)0x7fff001feceb = t621;
    *(uint8_t*)0x7fff001fecea = t622;
    *(uint8_t*)0x7fff001fece9 = t623;
    *(uint64_t*)0x7fff001fece8 = v3075;

    // 0x140e80608: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t624;
    *(uint8_t*)0x7fff001fed56 = t625;
    *(uint8_t*)0x7fff001fed55 = t626;
    *(uint8_t*)0x7fff001fed54 = t627;
    *(uint8_t*)0x7fff001fed53 = t628;
    *(uint8_t*)0x7fff001fed52 = t629;
    *(uint8_t*)0x7fff001fed51 = t630;
    *(uint64_t*)0x7fff001fed50 = v3088;

    // 0x140e80617: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t631;
    *(uint8_t*)0x7fff001fecde = t632;
    *(uint8_t*)0x7fff001fecdd = t633;
    *(uint8_t*)0x7fff001fecdc = t634;
    *(uint8_t*)0x7fff001fecdb = t635;
    *(uint8_t*)0x7fff001fecda = t636;
    *(uint8_t*)0x7fff001fecd9 = t637;
    *(uint64_t*)0x7fff001fecd8 = v3101;

    // 0x140e8063c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x91;
    *(uint8_t*)0x7fff001fece6 = 0x7f;
    *(uint8_t*)0x7fff001fece5 = 0x48;
    *(uint8_t*)0x7fff001fece4 = 0x4b;
    *(uint8_t*)0x7fff001fece3 = 0xa9;
    *(uint8_t*)0x7fff001fece2 = 0x9f;
    *(uint8_t*)0x7fff001fece1 = 0x44;
    *(uint64_t*)0x7fff001fece0 = v3127;

    // 0x140e806cc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e806d2: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3305;

    // 0x140e8070b: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3279;

    // 0x140e8071b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e80721: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3406;

    // 0x140e80735: mov dword ptr [rbp - 0x38], r11d
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x140e80776: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e8077c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3519;

    // 0x140e80786: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x140e8079c: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x140e807b7: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3223;

    // 0x140e8085e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3755;

    // 0x140e80868: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3782;

    // 0x140e80871: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3801;

    // 0x140e8087d: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3818;

    // 0x140e8089e: mov r11d, r14d
    *(bytes<0>*)<sym> = t638;

    // 0x140e808a1: sub r11d, edx
    *(bytes<0>*)<sym> = t639;

    // 0x140e808a4: add r11d, 0x2a39
    *(bytes<0>*)<sym> = t640;

    // 0x140e808bf: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x140e808cc: cmp r12, rax
    *(bytes<0>*)<sym> = t641;

    // 0x140e808cf: adc edx, 0
    *(bytes<0>*)<sym> = t642;

    // 0x140e808d2: cmp rax, 1
    *(bytes<0>*)<sym> = 0x1fffffffd;

    // 0x140e808d6: adc edx, -1
    *(bytes<0>*)<sym> = t643;

    // 0x140e808e6: cmp r13, rax
    *(bytes<0>*)<sym> = t644;

    // 0x140e808eb: adc esi, 0
    *(bytes<0>*)<sym> = t645;

    // 0x140e808ee: shr esi, 0x1e
    *(bytes<0>*)<sym> = t646;

    // 0x140e808f1: and esi, 1
    *(bytes<0>*)<sym> = t647;

    // 0x140e808f8: cmp r8, rdi
    *(bytes<0>*)<sym> = t648;

    // 0x140e808fb: adc r9d, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x140e80905: shr r9d, 0x1e
    *(bytes<0>*)<sym> = t650;

    // 0x140e80909: and r9d, 1
    *(bytes<0>*)<sym> = t651;

    // 0x140e80a37: movzx eax, r9b
    *(bytes<0>*)<sym> = t652;
    *(bytes<0>*)<sym> = t653;

    // 0x140e80a3b: imul r11d, eax
    *(bytes<0>*)<sym> = t654;

    // 0x140e80a3f: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t655;
    *(uint8_t*)0x7fff001fed9e = t656;
    *(uint8_t*)0x7fff001fed9d = t657;
    *(uint8_t*)0x7fff001fed9c = t658;
    *(uint8_t*)0x7fff001fed9b = t659;
    *(uint8_t*)0x7fff001fed9a = t660;
    *(uint8_t*)0x7fff001fed99 = t661;
    *(uint64_t*)0x7fff001fed98 = v4437;

    // 0x140e80a46: add r14d, 0x10004
    *(bytes<0>*)<sym> = t662;

    // 0x140e80a4d: imul r14d, eax
    *(bytes<0>*)<sym> = t663;

    // 0x140e80b14: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4664;

    // 0x140e80b21: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4693;

    // 0x140e80b2b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4712;

    // 0x140e80b3a: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4741;

    // 0x140e80b42: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4756;

    // 0x140e80b4a: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v4771;

    // 0x140e80b55: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0xd4;
    *(uint8_t*)0x7fff001fed1e = 0xa4;
    *(uint8_t*)0x7fff001fed1d = 0xb8;
    *(uint8_t*)0x7fff001fed1c = 0x30;
    *(uint8_t*)0x7fff001fed1b = 0x53;
    *(uint8_t*)0x7fff001fed1a = 0xf4;
    *(uint8_t*)0x7fff001fed19 = 0x5d;
    *(uint64_t*)0x7fff001fed18 = v4786;

    // 0x140e80b60: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4801;

    // 0x140e80bad: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4877;

    // 0x140e80c72: add r13d, -2
    *(bytes<0>*)<sym> = t664;

    // 0x140e80c76: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t665;
    *(uint8_t*)0x7fff001fee1e = t666;
    *(uint8_t*)0x7fff001fee1d = t667;
    *(uint8_t*)0x7fff001fee1c = t668;
    *(uint8_t*)0x7fff001fee1b = t669;
    *(uint8_t*)0x7fff001fee1a = t670;
    *(uint8_t*)0x7fff001fee19 = t671;
    *(uint64_t*)0x7fff001fee18 = v5112;

    // 0x140e80cbc: cmp r10, rcx
    *(bytes<0>*)<sym> = t672;

    // 0x140e80cc7: and ecx, edi
    *(bytes<0>*)<sym> = t673;

    // 0x140e80cc9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t674;
    *(uint8_t*)0x7fff001fed0e = t675;
    *(uint8_t*)0x7fff001fed0d = t676;
    *(uint8_t*)0x7fff001fed0c = t677;
    *(uint8_t*)0x7fff001fed0b = t678;
    *(uint8_t*)0x7fff001fed0a = t679;
    *(uint8_t*)0x7fff001fed09 = t680;
    *(uint64_t*)0x7fff001fed08 = v5220;

    // 0x140e80cde: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbe816f3d9542e817;

    // 0x140e80cf1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbe816f3d9542e818;

    // 0x140e80d66: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5391;

    // 0x140e80d6d: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140e80d81: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb5ec22f2a14ff3cb;

    // 0x140e80d92: lea edi, [rax + rcx - 0x2a39]
    *(bytes<0>*)<sym> = t681;

    // 0x140e80dcf: mov word ptr [rcx + rax], di
    *(uint8_t*)0x7fff001fecc9 = t682;
    *(uint16_t*)0x7fff001fecc8 = t683;

    // 0x140e80de9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6131a6f4965254a2;

    // 0x140e80df0: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v5534;

    // 0x140e80e27: mov word ptr [rcx + r15], dx
    *(uint8_t*)0x7fff001fecc9 = t671;
    *(uint16_t*)0x7fff001fecc8 = t684;

    // 0x140e80e30: mov qword ptr [rcx + r14], r10
    *(uint64_t*)0x7fff001fecc8 = v5549;

    // 0x140e80e50: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1fb72e2e97ac9f65;

    // 0x140e80e58: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140e80e8a: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5722;

    // 0x140e80ea7: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140e80eac: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5777;

    // 0x140e80f6e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6001;

    // 0x140e80f8e: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v6043;

    // 0x140e80fd4: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v6123;

    // 0x140e80ff4: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6173;

    // 0x140e8102e: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v6018;

    // 0x140e810c2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6427;

    // 0x140e810d7: cmp r11, rcx
    *(bytes<0>*)<sym> = t685;

    // 0x140e81117: cmp r15, rcx
    *(bytes<0>*)<sym> = t686;

    // 0x140e8115e: cmp r15, rcx
    *(bytes<0>*)<sym> = t687;

    // 0x140e811af: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6663;

    // 0x140e811c5: mov qword ptr [r8 + rcx], r13
    *(uint8_t*)0x7fff001feccf = 0xe4;
    *(uint8_t*)0x7fff001fecce = 0xe3;
    *(uint8_t*)0x7fff001feccd = 0xc7;
    *(uint8_t*)0x7fff001feccc = 0x35;
    *(uint8_t*)0x7fff001feccb = 0xab;
    *(uint8_t*)0x7fff001fecca = 0xfb;
    *(uint8_t*)0x7fff001fecc9 = 0x75;
    *(uint64_t*)0x7fff001fecc8 = v6680;

    // 0x140e811d3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t688;
    *(uint8_t*)0x7fff001fed8e = t689;
    *(uint8_t*)0x7fff001fed8d = t690;
    *(uint8_t*)0x7fff001fed8c = t691;
    *(uint8_t*)0x7fff001fed8b = t692;
    *(uint8_t*)0x7fff001fed8a = t693;
    *(uint8_t*)0x7fff001fed89 = t694;
    *(uint64_t*)0x7fff001fed88 = v6704;

    // 0x140e8120b: movzx ecx, sil
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x140e81219: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6800;

    // 0x140e81220: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t697;
    *(uint8_t*)0x7fff001fedb6 = t698;
    *(uint8_t*)0x7fff001fedb5 = t699;
    *(uint8_t*)0x7fff001fedb4 = t700;
    *(uint8_t*)0x7fff001fedb3 = t701;
    *(uint8_t*)0x7fff001fedb2 = t702;
    *(uint8_t*)0x7fff001fedb1 = t703;
    *(uint64_t*)0x7fff001fedb0 = v6824;

    // 0x140e81286: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t704;
    *(uint8_t*)0x7fff001fed86 = t705;
    *(uint8_t*)0x7fff001fed85 = t706;
    *(uint8_t*)0x7fff001fed84 = t707;
    *(uint8_t*)0x7fff001fed83 = t708;
    *(uint8_t*)0x7fff001fed82 = t709;
    *(uint8_t*)0x7fff001fed81 = t710;
    *(uint64_t*)0x7fff001fed80 = v6948;

    // 0x140e812a0: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v6123;

    // 0x140e81342: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v7158;

    // 0x140e81353: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t711;
    *(uint8_t*)0x7fff001fed5e = t712;
    *(uint8_t*)0x7fff001fed5d = t713;
    *(uint8_t*)0x7fff001fed5c = t714;
    *(uint8_t*)0x7fff001fed5b = t715;
    *(uint8_t*)0x7fff001fed5a = t716;
    *(uint8_t*)0x7fff001fed59 = t717;
    *(uint64_t*)0x7fff001fed58 = v7182;

    // 0x140e81370: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t718;
    *(uint8_t*)0x7fff001fed7e = t719;
    *(uint8_t*)0x7fff001fed7d = t720;
    *(uint8_t*)0x7fff001fed7c = t721;
    *(uint8_t*)0x7fff001fed7b = t722;
    *(uint8_t*)0x7fff001fed7a = t723;
    *(uint8_t*)0x7fff001fed79 = t724;
    *(uint64_t*)0x7fff001fed78 = v7227;

    // 0x140e813ae: or edx, esi
    *(bytes<0>*)<sym> = t725;

    // 0x140e813b0: cmp rcx, rax
    *(bytes<0>*)<sym> = v7288;

    // 0x140e813b3: adc r15d, esi
    *(bytes<0>*)<sym> = t726;

    // 0x140e813b9: cmp rcx, rbx
    *(bytes<0>*)<sym> = v7288;

    // 0x140e813bc: sbb r15d, edx
    *(bytes<0>*)<sym> = t727;

    // 0x140e8148b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t728;
    *(uint8_t*)0x7fff001fedde = t729;
    *(uint8_t*)0x7fff001feddd = t730;
    *(uint8_t*)0x7fff001feddc = t731;
    *(uint8_t*)0x7fff001feddb = t732;
    *(uint8_t*)0x7fff001fedda = t733;
    *(uint8_t*)0x7fff001fedd9 = t734;
    *(uint64_t*)0x7fff001fedd8 = v7592;

    // 0x140e81496: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t728;
    *(uint8_t*)0x7fff001fee46 = t729;
    *(uint8_t*)0x7fff001fee45 = t730;
    *(uint8_t*)0x7fff001fee44 = t731;
    *(uint8_t*)0x7fff001fee43 = t732;
    *(uint8_t*)0x7fff001fee42 = t733;
    *(uint8_t*)0x7fff001fee41 = t734;
    *(uint64_t*)0x7fff001fee40 = v7592;

    // 0x140e814a1: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t735;
    *(uint8_t*)0x7fff001fee4e = t736;
    *(uint8_t*)0x7fff001fee4d = t737;
    *(uint8_t*)0x7fff001fee4c = t738;
    *(uint8_t*)0x7fff001fee4b = t739;
    *(uint8_t*)0x7fff001fee4a = t740;
    *(uint8_t*)0x7fff001fee49 = t741;
    *(uint64_t*)0x7fff001fee48 = v7624;

    // 0x140e814ad: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t742;
    *(uint8_t*)0x7fff001fee76 = t743;
    *(uint8_t*)0x7fff001fee75 = t744;
    *(uint8_t*)0x7fff001fee74 = t745;
    *(uint8_t*)0x7fff001fee73 = t746;
    *(uint8_t*)0x7fff001fee72 = t747;
    *(uint8_t*)0x7fff001fee71 = t748;
    *(uint64_t*)0x7fff001fee70 = v7637;

    // 0x140e814b9: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t749;
    *(uint8_t*)0x7fff001fee96 = t750;
    *(uint8_t*)0x7fff001fee95 = t751;
    *(uint8_t*)0x7fff001fee94 = t752;
    *(uint8_t*)0x7fff001fee93 = t753;
    *(uint8_t*)0x7fff001fee92 = t754;
    *(uint8_t*)0x7fff001fee91 = t755;
    *(uint64_t*)0x7fff001fee90 = v7650;

    // 0x140e814dd: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t756;
    *(uint8_t*)0x7fff001fef2e = t757;
    *(uint8_t*)0x7fff001fef2d = t758;
    *(uint8_t*)0x7fff001fef2c = t759;
    *(uint8_t*)0x7fff001fef2b = t760;
    *(uint8_t*)0x7fff001fef2a = t761;
    *(uint8_t*)0x7fff001fef29 = t762;
    *(uint64_t*)0x7fff001fef28 = v7693;

    // 0x140e814fd: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t763;
    *(uint8_t*)0x7fff001fefb6 = t764;
    *(uint8_t*)0x7fff001fefb5 = t765;
    *(uint8_t*)0x7fff001fefb4 = t766;
    *(uint8_t*)0x7fff001fefb3 = t767;
    *(uint8_t*)0x7fff001fefb2 = t768;
    *(uint8_t*)0x7fff001fefb1 = t769;
    *(uint64_t*)0x7fff001fefb0 = v7728;

    // 0x140e8158b: mov ebx, edi
    *(bytes<0>*)<sym> = t770;

    // 0x140e8158f: movzx r8d, dil
    *(bytes<0>*)<sym> = t771;
    *(bytes<0>*)<sym> = t772;

    // 0x140e815eb: mov dword ptr [r12 + 0x199], edi
    *(uint32_t*)0x7fff001fefd9 = 0xe8d3bde;

    // 0x140e815f7: mov word ptr [r12 + 0x19d], di
    *(uint16_t*)0x7fff001fefdd = 0xce4a;

    // 0x140e81620: mov eax, ebx
    *(bytes<0>*)<sym> = t773;

    // 0x140e81648: mov word ptr [r12 + 0x1a5], cx
    *(uint16_t*)0x7fff001fefe5 = 0x0;

    // 0x140e81651: mov dword ptr [r12 + 0x1a1], eax
    *(uint32_t*)0x7fff001fefe1 = 0x1403d2b;

    // 0x1417901ef: push rbp
    *(uint8_t*)0x7fff001fee37 = t774;
    *(uint8_t*)0x7fff001fee36 = t775;
    *(uint8_t*)0x7fff001fee35 = t776;
    *(uint8_t*)0x7fff001fee34 = t777;
    *(uint8_t*)0x7fff001fee33 = t778;
    *(uint8_t*)0x7fff001fee32 = t779;
    *(uint8_t*)0x7fff001fee31 = t780;
    *(uint64_t*)0x7fff001fee30 = v8412;

    // 0x141790202: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v8439;

    // 0x14179022f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4654f59f4ce4aa6f;

    // 0x141790236: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v8482;

    // 0x141790246: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4654f59f4ce4aa70;

    // 0x14179026e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8512;

    // 0x141790275: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8559;

    // 0x141790291: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6abf2ad0ba4772a;

    // 0x141790297: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8616;

    // 0x1417902a7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x242d9dd6518b1936;

    // 0x14179031b: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t781;
    *(uint8_t*)0x7fff001fed76 = t782;
    *(uint8_t*)0x7fff001fed75 = t783;
    *(uint8_t*)0x7fff001fed74 = t784;
    *(uint8_t*)0x7fff001fed73 = t785;
    *(uint8_t*)0x7fff001fed72 = t786;
    *(uint8_t*)0x7fff001fed71 = t787;
    *(uint64_t*)0x7fff001fed70 = v8699;

    // 0x14179036a: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t788;
    *(uint8_t*)0x7fff001fed7e = t789;
    *(uint8_t*)0x7fff001fed7d = t790;
    *(uint8_t*)0x7fff001fed7c = t791;
    *(uint8_t*)0x7fff001fed7b = t792;
    *(uint8_t*)0x7fff001fed7a = t793;
    *(uint8_t*)0x7fff001fed79 = t794;
    *(uint64_t*)0x7fff001fed78 = v8752;

    // 0x14179038a: cmp r11, rcx
    *(bytes<0>*)<sym> = t795;

    // 0x141790391: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8923;

    // 0x1417903b3: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8956;

    // 0x1417903ce: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8985;

    // 0x1417903e0: movzx ecx, sil
    *(bytes<0>*)<sym> = t796;
    *(bytes<0>*)<sym> = t797;

    // 0x1417903e4: and r14d, ecx
    *(bytes<0>*)<sym> = t798;

    // 0x14179045a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t799;
    *(uint8_t*)0x7fff001fedde = t800;
    *(uint8_t*)0x7fff001feddd = t801;
    *(uint8_t*)0x7fff001feddc = t802;
    *(uint8_t*)0x7fff001feddb = t803;
    *(uint8_t*)0x7fff001fedda = t804;
    *(uint8_t*)0x7fff001fedd9 = t805;
    *(uint64_t*)0x7fff001fedd8 = v9028;

    // 0x141790486: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t806;
    *(uint8_t*)0x7fff001fed26 = t807;
    *(uint8_t*)0x7fff001fed25 = t808;
    *(uint8_t*)0x7fff001fed24 = t809;
    *(uint8_t*)0x7fff001fed23 = t810;
    *(uint8_t*)0x7fff001fed22 = t811;
    *(uint8_t*)0x7fff001fed21 = t812;
    *(uint64_t*)0x7fff001fed20 = v9196;

    // 0x141790497: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t813;
    *(uint8_t*)0x7fff001fed56 = t814;
    *(uint8_t*)0x7fff001fed55 = t815;
    *(uint8_t*)0x7fff001fed54 = t816;
    *(uint8_t*)0x7fff001fed53 = t817;
    *(uint8_t*)0x7fff001fed52 = t818;
    *(uint8_t*)0x7fff001fed51 = t819;
    *(uint64_t*)0x7fff001fed50 = v9141;

    // 0x1417904ae: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t820;
    *(uint8_t*)0x7fff001fed2e = t821;
    *(uint8_t*)0x7fff001fed2d = t822;
    *(uint8_t*)0x7fff001fed2c = t823;
    *(uint8_t*)0x7fff001fed2b = t824;
    *(uint8_t*)0x7fff001fed2a = t825;
    *(uint8_t*)0x7fff001fed29 = t826;
    *(uint64_t*)0x7fff001fed28 = v9247;

    // 0x1417904f1: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t827;
    *(uint8_t*)0x7fff001fed36 = t828;
    *(uint8_t*)0x7fff001fed35 = t829;
    *(uint8_t*)0x7fff001fed34 = t830;
    *(uint8_t*)0x7fff001fed33 = t831;
    *(uint8_t*)0x7fff001fed32 = t832;
    *(uint8_t*)0x7fff001fed31 = t833;
    *(uint64_t*)0x7fff001fed30 = v9327;

    // 0x1417904fb: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8646;

    // 0x141790583: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9392;

    // 0x1417905b9: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x79;
    *(uint8_t*)0x7fff001fed96 = 0x79;
    *(uint8_t*)0x7fff001fed95 = 0x2f;
    *(uint8_t*)0x7fff001fed94 = 0x5b;
    *(uint8_t*)0x7fff001fed93 = 0x2a;
    *(uint8_t*)0x7fff001fed92 = 0xd6;
    *(uint8_t*)0x7fff001fed91 = 0xcf;
    *(uint64_t*)0x7fff001fed90 = v9441;

    // 0x1417905cd: and esi, eax
    *(bytes<0>*)<sym> = t834;

    // 0x1417905cf: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t835;
    *(uint8_t*)0x7fff001fedb6 = t836;
    *(uint8_t*)0x7fff001fedb5 = t837;
    *(uint8_t*)0x7fff001fedb4 = t838;
    *(uint8_t*)0x7fff001fedb3 = t839;
    *(uint8_t*)0x7fff001fedb2 = t840;
    *(uint8_t*)0x7fff001fedb1 = t841;
    *(uint64_t*)0x7fff001fedb0 = v9604;

    // 0x141790620: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd1ae88849e0ceab7;

    // 0x141790634: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9723;

    // 0x141790649: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9747;

    // 0x14179065b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9778;

    // 0x141790668: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9798;

    // 0x141790672: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t842;
    *(uint8_t*)0x7fff001fee2e = t843;
    *(uint8_t*)0x7fff001fee2d = t844;
    *(uint8_t*)0x7fff001fee2c = t845;
    *(uint8_t*)0x7fff001fee2b = t846;
    *(uint8_t*)0x7fff001fee2a = t847;
    *(uint8_t*)0x7fff001fee29 = t848;
    *(uint64_t*)0x7fff001fee28 = v9818;

    // 0x14179067f: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t849;
    *(uint8_t*)0x7fff001fedd6 = t850;
    *(uint8_t*)0x7fff001fedd5 = t851;
    *(uint8_t*)0x7fff001fedd4 = t852;
    *(uint8_t*)0x7fff001fedd3 = t853;
    *(uint8_t*)0x7fff001fedd2 = t854;
    *(uint8_t*)0x7fff001fedd1 = t855;
    *(uint64_t*)0x7fff001fedd0 = v9021;

    // 0x1417906a1: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v7611;

    // 0x1417906b1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t856;
    *(uint8_t*)0x7fff001fed8e = t857;
    *(uint8_t*)0x7fff001fed8d = t858;
    *(uint8_t*)0x7fff001fed8c = t859;
    *(uint8_t*)0x7fff001fed8b = t860;
    *(uint8_t*)0x7fff001fed8a = t861;
    *(uint8_t*)0x7fff001fed89 = t862;
    *(uint64_t*)0x7fff001fed88 = v9897;

    // 0x1417906bc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t863;
    *(uint8_t*)0x7fff001fedfe = t864;
    *(uint8_t*)0x7fff001fedfd = t865;
    *(uint8_t*)0x7fff001fedfc = t866;
    *(uint8_t*)0x7fff001fedfb = t867;
    *(uint8_t*)0x7fff001fedfa = t868;
    *(uint8_t*)0x7fff001fedf9 = t869;
    *(uint64_t*)0x7fff001fedf8 = v9912;

    // 0x1417906ca: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v9927;

    // 0x1417906d9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t870;
    *(uint8_t*)0x7fff001fed9e = t871;
    *(uint8_t*)0x7fff001fed9d = t872;
    *(uint8_t*)0x7fff001fed9c = t873;
    *(uint8_t*)0x7fff001fed9b = t874;
    *(uint8_t*)0x7fff001fed9a = t875;
    *(uint8_t*)0x7fff001fed99 = t876;
    *(uint64_t*)0x7fff001fed98 = v9940;

    // 0x1417906f0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t877;
    *(uint8_t*)0x7fff001fed66 = t878;
    *(uint8_t*)0x7fff001fed65 = t879;
    *(uint8_t*)0x7fff001fed64 = t880;
    *(uint8_t*)0x7fff001fed63 = t881;
    *(uint8_t*)0x7fff001fed62 = t882;
    *(uint8_t*)0x7fff001fed61 = t883;
    *(uint64_t*)0x7fff001fed60 = v9955;

    // 0x1417906ff: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t884;
    *(uint8_t*)0x7fff001fed6e = t885;
    *(uint8_t*)0x7fff001fed6d = t886;
    *(uint8_t*)0x7fff001fed6c = t887;
    *(uint8_t*)0x7fff001fed6b = t888;
    *(uint8_t*)0x7fff001fed6a = t889;
    *(uint8_t*)0x7fff001fed69 = t890;
    *(uint64_t*)0x7fff001fed68 = v9968;

    // 0x141790740: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t891;
    *(uint8_t*)0x7fff001fedbe = t892;
    *(uint8_t*)0x7fff001fedbd = t893;
    *(uint8_t*)0x7fff001fedbc = t894;
    *(uint8_t*)0x7fff001fedbb = t895;
    *(uint8_t*)0x7fff001fedba = t896;
    *(uint8_t*)0x7fff001fedb9 = t897;
    *(uint64_t*)0x7fff001fedb8 = v9925;

    // 0x141790748: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t898;
    *(uint8_t*)0x7fff001fedc6 = t899;
    *(uint8_t*)0x7fff001fedc5 = t900;
    *(uint8_t*)0x7fff001fedc4 = t901;
    *(uint8_t*)0x7fff001fedc3 = t902;
    *(uint8_t*)0x7fff001fedc2 = t903;
    *(uint8_t*)0x7fff001fedc1 = t904;
    *(uint64_t*)0x7fff001fedc0 = v10028;

    // 0x141790772: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t905;
    *(uint8_t*)0x7fff001fee1e = t906;
    *(uint8_t*)0x7fff001fee1d = t907;
    *(uint8_t*)0x7fff001fee1c = t908;
    *(uint8_t*)0x7fff001fee1b = t909;
    *(uint8_t*)0x7fff001fee1a = t910;
    *(uint8_t*)0x7fff001fee19 = t911;
    *(uint64_t*)0x7fff001fee18 = v10065;

    // 0x14179077d: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t912;

    // 0x141790781: adc eax, 0
    *(bytes<0>*)<sym> = t913;

    // 0x141790797: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x242d9dd6518b1935;

    // 0x14179079e: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10141;

    // 0x14179084b: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v10331;

    // 0x141790974: cmp r9, rax
    *(bytes<0>*)<sym> = t914;

    // 0x14179097f: and eax, edi
    *(bytes<0>*)<sym> = t915;

    // 0x141790984: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t916;
    *(uint8_t*)0x7fff001fee26 = t917;
    *(uint8_t*)0x7fff001fee25 = t918;
    *(uint8_t*)0x7fff001fee24 = t919;
    *(uint8_t*)0x7fff001fee23 = t920;
    *(uint8_t*)0x7fff001fee22 = t921;
    *(uint8_t*)0x7fff001fee21 = t922;
    *(uint64_t*)0x7fff001fee20 = v10694;

    // 0x14179098b: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10714;

    // 0x141790b2e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t923;
    *(uint8_t*)0x7fff001fee2e = t924;
    *(uint8_t*)0x7fff001fee2d = t925;
    *(uint8_t*)0x7fff001fee2c = t926;
    *(uint8_t*)0x7fff001fee2b = t927;
    *(uint8_t*)0x7fff001fee2a = t928;
    *(uint8_t*)0x7fff001fee29 = t929;
    *(uint64_t*)0x7fff001fee28 = v11170;

    // 0x141790c33: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t930;
    *(uint8_t*)0x7fff001fee46 = t931;
    *(uint8_t*)0x7fff001fee45 = t932;
    *(uint8_t*)0x7fff001fee44 = t933;
    *(uint8_t*)0x7fff001fee43 = t934;
    *(uint8_t*)0x7fff001fee42 = t935;
    *(uint8_t*)0x7fff001fee41 = t936;
    *(uint64_t*)0x7fff001fee40 = v11459;

    // 0x141790c37: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t937;
    *(uint8_t*)0x7fff001fee4e = t938;
    *(uint8_t*)0x7fff001fee4d = t939;
    *(uint8_t*)0x7fff001fee4c = t940;
    *(uint8_t*)0x7fff001fee4b = t941;
    *(uint8_t*)0x7fff001fee4a = t942;
    *(uint8_t*)0x7fff001fee49 = t943;
    *(uint64_t*)0x7fff001fee48 = v11326;

    // 0x141790c3c: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t944;
    *(uint8_t*)0x7fff001fee96 = t945;
    *(uint8_t*)0x7fff001fee95 = t946;
    *(uint8_t*)0x7fff001fee94 = t947;
    *(uint8_t*)0x7fff001fee93 = t948;
    *(uint8_t*)0x7fff001fee92 = t949;
    *(uint8_t*)0x7fff001fee91 = t950;
    *(uint64_t*)0x7fff001fee90 = v10890;

    // 0x141790c41: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t951;
    *(uint8_t*)0x7fff001feece = t952;
    *(uint8_t*)0x7fff001feecd = t953;
    *(uint8_t*)0x7fff001feecc = t954;
    *(uint8_t*)0x7fff001feecb = t955;
    *(uint8_t*)0x7fff001feeca = t956;
    *(uint8_t*)0x7fff001feec9 = t957;
    *(uint64_t*)0x7fff001feec8 = v11422;

    // 0x141790c50: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t958;
    *(uint8_t*)0x7fff001fef2e = t959;
    *(uint8_t*)0x7fff001fef2d = t960;
    *(uint8_t*)0x7fff001fef2c = t961;
    *(uint8_t*)0x7fff001fef2b = t962;
    *(uint8_t*)0x7fff001fef2a = t963;
    *(uint8_t*)0x7fff001fef29 = t964;
    *(uint64_t*)0x7fff001fef28 = v11505;

    // 0x141790c60: movzx eax, dl
    *(bytes<0>*)<sym> = t965;
    *(bytes<0>*)<sym> = t966;

    // 0x141790c8a: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v11565;

    // 0x141790cd4: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t967;
    *(uint8_t*)0x7fff001fefb6 = t968;
    *(uint8_t*)0x7fff001fefb5 = t969;
    *(uint8_t*)0x7fff001fefb4 = t970;
    *(uint8_t*)0x7fff001fefb3 = t971;
    *(uint8_t*)0x7fff001fefb2 = t972;
    *(uint8_t*)0x7fff001fefb1 = t973;
    *(uint64_t*)0x7fff001fefb0 = v11665;

    // 0x141790d24: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t974;
    *(uint8_t*)0x7fff001fefde = t975;
    *(uint8_t*)0x7fff001fefdd = t976;
    *(uint8_t*)0x7fff001fefdc = t977;
    *(uint8_t*)0x7fff001fefdb = t978;
    *(uint8_t*)0x7fff001fefda = t979;
    *(uint8_t*)0x7fff001fefd9 = t980;
    *(uint64_t*)0x7fff001fefd8 = v11738;

    // 0x1404543cc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x43;
    *(uint64_t*)0x7fff001fee38 = 0x1404543d1;

    // 0x1404543d9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x43;
    *(uint64_t*)0x7fff001feff8 = 0x1404543dd;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t981;
    *(uint8_t*)0x7fff001feff6 = t982;
    *(uint8_t*)0x7fff001feff5 = t983;
    *(uint8_t*)0x7fff001feff4 = t984;
    *(uint8_t*)0x7fff001feff3 = t985;
    *(uint8_t*)0x7fff001feff2 = t986;
    *(uint8_t*)0x7fff001feff1 = t987;
    *(uint64_t*)0x7fff001feff0 = v12031;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t988;
    *(uint8_t*)0x7fff001fefee = t989;
    *(uint8_t*)0x7fff001fefed = t990;
    *(uint8_t*)0x7fff001fefec = t991;
    *(uint8_t*)0x7fff001fefeb = t992;
    *(uint8_t*)0x7fff001fefea = t993;
    *(uint8_t*)0x7fff001fefe9 = t994;
    *(uint64_t*)0x7fff001fefe8 = v12007;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t995;
    *(uint8_t*)0x7fff001fefe6 = t996;
    *(uint8_t*)0x7fff001fefe5 = t997;
    *(uint8_t*)0x7fff001fefe4 = t998;
    *(uint8_t*)0x7fff001fefe3 = t999;
    *(uint8_t*)0x7fff001fefe2 = t1000;
    *(uint8_t*)0x7fff001fefe1 = t1001;
    *(uint64_t*)0x7fff001fefe0 = v12015;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t1002;
    *(uint8_t*)0x7fff001fefde = t1003;
    *(uint8_t*)0x7fff001fefdd = t1004;
    *(uint8_t*)0x7fff001fefdc = t1005;
    *(uint8_t*)0x7fff001fefdb = t1006;
    *(uint8_t*)0x7fff001fefda = t1007;
    *(uint8_t*)0x7fff001fefd9 = t1008;
    *(uint64_t*)0x7fff001fefd8 = v12047;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1009;
    *(uint8_t*)0x7fff001fefd6 = t1010;
    *(uint8_t*)0x7fff001fefd5 = t1011;
    *(uint8_t*)0x7fff001fefd4 = t1012;
    *(uint8_t*)0x7fff001fefd3 = t1013;
    *(uint8_t*)0x7fff001fefd2 = t1014;
    *(uint8_t*)0x7fff001fefd1 = t1015;
    *(uint64_t*)0x7fff001fefd0 = v12045;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v12051;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x6ce765acb79cbefe = 0x0;
    *(uint8_t*)0x6ce765acb79cbefd = 0x0;
    *(uint8_t*)0x6ce765acb79cbefc = 0x0;
    *(uint8_t*)0x6ce765acb79cbefb = 0x0;
    *(uint8_t*)0x6ce765acb79cbefa = 0x0;
    *(uint8_t*)0x6ce765acb79cbef9 = 0x0;
    *(uint8_t*)0x6ce765acb79cbef8 = 0x0;
    *(uint64_t*)0x6ce765acb79cbef7 = v12253;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbd3692db420d234e = t1016;
    *(uint8_t*)0xbd3692db420d234d = t1017;
    *(uint8_t*)0xbd3692db420d234c = t1018;
    *(uint8_t*)0xbd3692db420d234b = t1019;
    *(uint8_t*)0xbd3692db420d234a = t1020;
    *(uint8_t*)0xbd3692db420d2349 = t1021;
    *(uint8_t*)0xbd3692db420d2348 = t1022;
    *(uint64_t*)0xbd3692db420d2347 = t1023;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1024;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1025;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t1026;
    *(uint8_t*)0x7fff001fefa6 = t1027;
    *(uint8_t*)0x7fff001fefa5 = t1028;
    *(uint8_t*)0x7fff001fefa4 = t1029;
    *(uint8_t*)0x7fff001fefa3 = t1030;
    *(uint8_t*)0x7fff001fefa2 = t1031;
    *(uint8_t*)0x7fff001fefa1 = t1032;
    *(uint64_t*)0x7fff001fefa0 = v12342;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v12394;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t1033;
    *(uint8_t*)0x7fff001fef8e = t1034;
    *(uint8_t*)0x7fff001fef8d = t1035;
    *(uint8_t*)0x7fff001fef8c = t1036;
    *(uint8_t*)0x7fff001fef8b = t1037;
    *(uint8_t*)0x7fff001fef8a = t1038;
    *(uint8_t*)0x7fff001fef89 = t1039;
    *(uint64_t*)0x7fff001fef88 = v12361;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v12396;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t1040;
    *(uint8_t*)0x7fff001fef7e = t1041;
    *(uint8_t*)0x7fff001fef7d = t1042;
    *(uint8_t*)0x7fff001fef7c = t1043;
    *(uint8_t*)0x7fff001fef7b = t1044;
    *(uint8_t*)0x7fff001fef7a = t1045;
    *(uint8_t*)0x7fff001fef79 = t1046;
    *(uint64_t*)0x7fff001fef78 = v12369;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t1047;
    *(uint8_t*)0x7fff001fef76 = t1048;
    *(uint8_t*)0x7fff001fef75 = t1049;
    *(uint8_t*)0x7fff001fef74 = t1050;
    *(uint8_t*)0x7fff001fef73 = t1051;
    *(uint8_t*)0x7fff001fef72 = t1052;
    *(uint8_t*)0x7fff001fef71 = t1053;
    *(uint64_t*)0x7fff001fef70 = v12390;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12344;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
